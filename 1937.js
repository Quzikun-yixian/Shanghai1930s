import * as T from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
import { SHOTS, batchStreet, createBakedLight } from './baked.js?v=cycles2';
import { backdrop, combustion, pulse } from './atmosphere.js?v=1';

const $=q=>document.querySelector(q);
const stage=$('#stage'), modal=$('dialog'), bar=$('#seek');
const buttons=Array.from(document.querySelectorAll('#shots button'));
const cameras=[0,2,3,5];
let running=!matchMedia('(prefers-reduced-motion: reduce)').matches, dragging=false;
let clock=0, dirty=true, still=true, previous=0, sound=null, active=0, loaded=false;
const frame=()=>{dirty=true;};
const change=()=>{still=true;frame();};
const paused=()=>!running||modal.open||dragging||document.hidden;
function play(yes) {
  running=yes;
  $('#play').setAttribute('aria-pressed',String(yes));
  $('#play').setAttribute('aria-label',yes?'暂停':'继续播放');
  previous=0;
  sound?.mute(paused());
  frame();
}
play(running);
$('#play').addEventListener('click',()=>play(!running));
$('#info').onclick=()=>{modal.showModal();sound?.mute(true);};
modal.onclose=()=>{previous=0;sound?.mute(paused());};
$('#loading button').onclick=()=>location.reload();
$('#full').onclick=async()=>{
  try {
    if(document.fullscreenElement)await document.exitFullscreen();
    else if(document.documentElement.requestFullscreen)await document.documentElement.requestFullscreen();
    else document.body.classList.toggle('cinema');
  } catch {document.body.classList.toggle('cinema');}
};
document.addEventListener('fullscreenchange',()=>{
  $('#full').setAttribute('aria-label', document.fullscreenElement?'退出全屏':'全屏');
});
document.addEventListener('visibilitychange',()=>{previous=0;sound?.mute(paused());frame();});
document.addEventListener('keydown',e=>{
  if(modal.open||!loaded||e.target.matches('input,button,a'))return;
  if(e.code==='Space'){e.preventDefault();play(!running);}
  if(e.code==='KeyR')$('#reset').click();
  if(/^[1-4]$/.test(e.key))buttons[Number(e.key)-1].click();
});
bar.onpointerdown=()=>{dragging=true;sound?.mute(true);};
for(const type of ['pointerup','pointercancel','blur'])window.addEventListener(type,()=>{
  if(!dragging)return;
  dragging=false;previous=0;sound?.mute(paused());
});
bar.oninput=()=>{clock=bar.valueAsNumber;frame();};
function timecode() {
  if(!dragging)bar.value=clock;
  bar.style.setProperty('--fill',clock/36*100+'%');
  const label='00:'+String(Math.floor(clock)).padStart(2,'0');
  if($('#clock').textContent!==label)$('#clock').textContent=label;
}

// Low wind, distant piston drone, and low-frequency rolls. Synthesis is
// explicitly opt-in and suspended along with playback.
function ambience(){
  const ctx=new AudioContext();
  const master=ctx.createGain();
  master.gain.value=0;
  master.connect(ctx.destination);
  function signal(input,gain) {
    const out=ctx.createGain();out.gain.value=gain;
    input.connect(out).connect(master);
    input.start();
    return out;
  }
  const hum=[];
  for(const f of [47,48.2,71,95,98,143,191,236]) {
    const tone=ctx.createOscillator();
    tone.type=f<100?'triangle':'sine';
    tone.frequency.value=f;
    const g=signal(tone,.013);
    hum.push({g,tone,f});
  }
  const wind=ctx.createBuffer(1,ctx.sampleRate*6,ctx.sampleRate);
  const data=wind.getChannelData(0);
  for(let i=0;i<data.length;i++)data[i]=Math.random()*2-1;
  function noise(freq,level) {
    const loop=ctx.createBufferSource(),filter=ctx.createBiquadFilter();
    loop.buffer=wind;loop.loop=true;loop.connect(filter);
    filter.type='lowpass';filter.frequency.value=freq;
    filter.Q.value=1;
    const bus=ctx.createGain();bus.gain.value=level;
    filter.connect(bus).connect(master);loop.start();return bus;
  }
  noise(680,.093);
  const rumble=noise(106,0);
  return {
    mute(yes) {master.gain.setTargetAtTime(yes?0:.64,ctx.currentTime,.05);},
    update(t,fires) {
      const near=(t+4.5)%9-4.5;
      const loud=1/(1+near*near*.4);
      for(const {g,tone,f} of hum){
        tone.frequency.setTargetAtTime(f*(1-.038*near*loud),ctx.currentTime,.12);
        g.gain.setTargetAtTime((.016+loud*.045)*Math.min(1,92/f),ctx.currentTime,.07);
      }
      rumble.gain.setTargetAtTime(fires.reduce((r,a)=>r+3.4*pulse((36+t-a[4])%36),.24),ctx.currentTime,.1);
    },
    ctx
  };
}
$('#sound').onclick=async()=>{
  try {
    if(sound){const old=sound;sound=null;await old.ctx.close();}
    else {sound=ambience();await sound.ctx.resume();sound.mute(paused());}
    $('#sound').setAttribute('aria-pressed',String(!!sound));
    $('#sound').setAttribute('aria-label',sound?'关闭环境音':'开启环境音');
  } catch {sound=null;$('#tip').textContent='此浏览器无法播放环境音';}
};

async function silhouettes(scene,list) {
  const {scene:original}=await new GLTFLoader().loadAsync('assets/1937/silhouette.glb');
  const pieces=[];
  original.updateMatrixWorld(true);
  original.traverse(o=>{
    if(!o.isMesh)return;
    const geometry=o.geometry.clone().applyMatrix4(o.matrixWorld);
    const m=o.material;
    m.roughness=Math.max(.31,m.roughness);
    m.metalness*=.55;
    m.side=T.DoubleSide;
    const part=new T.InstancedMesh(geometry,m,list.length*2);
    part.frustumCulled=false;
    scene.add(part);pieces.push(part);
  });
  const blur=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,
    uniforms:{phase:{value:0}},
    vertexShader:`varying vec2 v;
      void main(){v=position.xy;gl_Position=projectionMatrix*viewMatrix*instanceMatrix*vec4(position,1.);}`,
    fragmentShader:`varying vec2 v; uniform float phase;
      void main(){
        float r=length(v), blade=pow(.5+.5*cos(atan(v.y,v.x)*3.+phase),5.);
        float edge=smoothstep(.96,.99,r);
        gl_FragColor=vec4(mix(vec3(.058),vec3(.55,.43,.26),edge),.15+.38*blade);
      }`
  });
  const fan=new T.InstancedMesh(new T.CircleGeometry(1,48),blur,4*list.length);
  fan.frustumCulled=false;
  scene.add(fan);
  const sides=[-1,1].map(s=>new T.Matrix4().makeRotationY(Math.PI*.5).scale(
    new T.Vector3(2.11,2.11,2.11)).setPosition(5.94,-.13,4.45*s));
  const model=new T.Object3D(), product=new T.Matrix4();
  return t=>{
    let n=0;
    for(const [x,y,z,scale,phase,tilt,bank] of list){
      for(const step of [-36,0,36]) {
        const age=t-phase+step;
        if(Math.abs(age)>=23)continue;
        const fade=T.MathUtils.smoothstep(23-Math.abs(age),0,6);
        model.position.set(x-16*age*Math.cos(tilt),y+1.6*Math.sin(age*.72+x),z+16*age*Math.sin(tilt));
        model.rotation.set(bank+.075*Math.sin(age*.63+y),Math.PI+tilt,.016*Math.sin(age+x),'YXZ');
        model.scale.setScalar(scale*fade);
        model.updateMatrix();
        for(const p of pieces)p.setMatrixAt(n,model.matrix);
        for(let k=0;k<2;k++)fan.setMatrixAt(n*2+k,product.multiplyMatrices(model.matrix,sides[k]));
        n++;
      }
    }
    for(const p of pieces){p.count=n;p.instanceMatrix.needsUpdate=true;}
    fan.count=2*n;fan.instanceMatrix.needsUpdate=true;
    blur.uniforms.phase.value=t*14*Math.PI;
  };
}

async function exhibit() {
  const renderer=new T.WebGLRenderer({alpha:false,antialias:true,powerPreference:'high-performance'});
  renderer.autoClear=false;
  stage.appendChild(renderer.domElement);
  const city=new T.Scene(), theatre=new T.Scene();
  const camera=new T.PerspectiveCamera(40,1,.32,3100);
  const controls=new OrbitControls(camera,renderer.domElement);
  controls.minDistance=7;controls.maxDistance=730;
  controls.rotateSpeed=.46;
  controls.addEventListener('change',change);
  controls.addEventListener('start',()=>$('#tip').textContent='点击机位名称可回到原构图');
  const key=new T.DirectionalLight(0xffd3a0,3.8);
  key.position.set(180,162,12);
  const edge=new T.DirectionalLight(0xbad7ee,1.5);edge.position.set(-175,86,-166);
  theatre.add(key,edge,new T.HemisphereLight(0xf2ece6,0x8d847e,1.58));
  theatre.fog=new T.FogExp2(0x998d7d,.0028);
  const request=await fetch('assets/1937/sequence.json');
  if(!request.ok)throw Error('Sequence unavailable');
  const sequence=await request.json();
  const plates=backdrop(renderer,camera,sequence.fires);
  function resize(){
    const w=stage.clientWidth,h=stage.clientHeight;
    renderer.setPixelRatio(Math.min(devicePixelRatio,1.65,Math.sqrt(2300000/(w*h))));
    renderer.setSize(w,h,false);
    const box=renderer.getDrawingBufferSize(new T.Vector2());
    plates.resize(box.x,box.y);
    const shot=SHOTS[cameras[active]];
    const aspect=w/h;
    const gate=T.MathUtils.clamp(1/aspect,.56,1.03);
    const lift=[.066,.053,.007,.023][active]+.33*(gate-.45);
    camera.aspect=aspect;
    camera.fov=T.MathUtils.radToDeg(2*Math.atan(18*gate/shot.lens));
    camera.updateProjectionMatrix();
    camera.projectionMatrix.elements[9]=2*lift/gate;
    camera.projectionMatrixInverse.copy(camera.projectionMatrix).invert();
    change();
  }
  const draco=new DRACOLoader();
  draco.setDecoderPath('assets/vendor/three-0.170.0/draco/');
  draco.setWorkerLimit(3);
  const gltf=new GLTFLoader().setDRACOLoader(draco);
  const [light,model,fly,smoke]=await Promise.all([
    createBakedLight(city,change),
    gltf.loadAsync('assets/models/Shanghai_1935_web.glb?v=18',e=>{
      if(e.lengthComputable)$('progress').value=9+68*e.loaded/e.total;
    }).finally(()=>draco.dispose()),
    silhouettes(theatre,sequence.air),combustion(theatre,camera,sequence.fires)
  ]);
  $('#status').textContent='正在合成烟火与江面光影…';
  $('progress').value=86;
  batchStreet(model.scene);
  model.scene.traverse(o=>{if(o.isMesh){
    o.material.userData.baseEmissiveIntensity=o.material.emissiveIntensity??1;
    o.material=light.materialFor(o.material);
  }});
  city.add(model.scene);light.dome.visible=true;
  async function select(i){
    const id=cameras[i], shot=SHOTS[id];
    active=i;
    camera.position.set(...shot.pos);
    controls.target.set(...shot.target);
    controls.maxPolarAngle=Math.PI*.59;
    controls.update();resize();
    buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===i)));
    $('#tip').textContent='拖动环视 · 滚轮或双指缩放';
    try {await light.select(id);} catch(err){
      if(!loaded)throw err;
      $('#tip').textContent='机位贴图加载失败，点击机位重试';
    }
    change();
  }
  await select(0);
  buttons.forEach((b,i)=>b.onclick=()=>select(i));
  $('#reset').onclick=()=>select(active);
  new ResizeObserver(resize).observe(stage);
  function draw(now) {
    if(!paused()&&previous)clock=(clock+(now-previous)/1000)%sequence.duration;
    previous=now;
    if(!document.hidden&&(dirty||!paused())){
      if(still){
        const dist=Math.max(controls.getDistance(),1);
        controls.maxPolarAngle=Math.acos(T.MathUtils.clamp((.95-controls.target.y)/dist,-.99,.99));
        controls.update();
        camera.updateMatrixWorld();
        plates.refresh(city);
        still=false;
      }
      timecode();
      fly(clock);smoke(clock);
      plates.paint(clock);
      renderer.render(theatre,camera);
      sound?.update(clock,sequence.fires);
      dirty=false;
    }
    requestAnimationFrame(draw);
  }
  draw(performance.now());
  previous=0;loaded=true;
  $('#loading').hidden=true;
  renderer.domElement.addEventListener('webglcontextlost',()=>{
    $('#loading').hidden=false;
    fail('图形设备已断开，请重新载入。');
  });
}
function fail(message){
  $('#status').textContent=message;
  $('progress').hidden=true;
  $('#loading button').hidden=false;
}
exhibit().catch(err=>{
  console.error(err);
  fail('3D 场景未能加载，请检查网络与 WebGL 2 支持。');
});
