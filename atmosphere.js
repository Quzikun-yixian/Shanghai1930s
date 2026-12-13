import * as T from 'three';

// Cache the colour AND depth of the Bund while the observer stands still.
// Reconstruct the first visible surface so the firelight follows masonry
// and reflections stay on the river as the camera moves.
export function backdrop(renderer, camera, fires) {
  const target = new T.WebGLRenderTarget(2,2,{
    colorSpace:T.SRGBColorSpace, minFilter:T.LinearFilter,
    depthTexture:new T.DepthTexture(2,2,T.UnsignedIntType),
    samples:matchMedia('(pointer:coarse)').matches ? 0 : Math.min(4,renderer.capabilities.maxSamples)
  });
  const points = fires.map(f=>new T.Vector4(...f.slice(0,4)));
  const intensity = new Float32Array(fires.length);
  const screen = new T.Scene();
  const inverse = new T.Matrix4();
  const rect = new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({
    depthFunc:T.AlwaysDepth, toneMapped:false,
    uniforms:{still:{value:target.texture}, distanceMap:{value:target.depthTexture},
      world:{value:inverse}, lamps:{value:points}, power:{value:intensity},
      sec:{value:0}},
    vertexShader:'varying vec2 v; void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
    fragmentShader: /* glsl */ `
    varying vec2 v;
    uniform sampler2D still,distanceMap;
    uniform mat4 world;
    uniform vec4 lamps[COUNT];
    uniform float power[COUNT],sec;
    float hash(vec2 p){ return fract(52.982*fract(dot(p,vec2(.06711,.005837)))); }
    void main(){
      float z=texture2D(distanceMap,v).x;
      gl_FragDepth=z;
      vec4 h=world*vec4(2.*v-1.,z*2.-1.,1.);
      vec3 p=h.xyz/h.w;
      vec3 dir=normalize(p-cameraPosition);
      vec3 c=texture2D(still,v).rgb;
      float l=dot(c,vec3(.28,.61,.11));
      vec3 dark=vec3(.70,.80,.86), sun=vec3(.96,.86,.695);
      c=mix(c,vec3(l),.42)*mix(dark,sun,smoothstep(.06,.65,l));
      c=pow(max(vec3(0.),c),vec3(1.16))*.93+vec3(.006,.011,.014);
      float water=(1.-smoothstep(.14,.39,abs(p.y+2.89)))*step(26.,p.z);
      float ripple=sin(p.z*3.6+sec*2.0944+4.*sin(p.x*.64+p.z*3.6))
                  +sin(p.z*1.6+sec*1.39626+sin(p.x+p.z));
      float warm=0.;
      if(z<1.){
        for(int i=0;i<COUNT;i++){
          vec3 d=p-lamps[i].xyz;
          float dist=dot(d,d);
          float glow=power[i]*lamps[i].w;
          warm+=glow*(.25/(1.+dist*.0028)+.78/(1.+dist*.023));
          if(water>0.){
            vec3 a=lamps[i].xyz-cameraPosition;
            float dx=dot(normalize(a.xz),vec2(-dir.z,dir.x))+.015*ripple;
            float side=max(dot(normalize(a.xz),dir.xz),0.);
            float off=abs(dir.y+(a.y+cameraPosition.y+16.)/length(a.xz));
            warm+=glow*water*side*max(0.,.47+.26*ripple)/(1.+dx*dx*750.+off*off*55.);
          }
        }
        c+=warm*vec3(.98,.235,.028)*(.34+min(l*2.,.86));
      }else{
        c=mix(c*vec3(.68,.78,.84),vec3(.44,.319,.213),.4*exp(-8.*abs(dir.y)));
      }
      c*=1.-.72*dot(v-.5,v-.5);
      c+=.033*sqrt(c)*(hash(gl_FragCoord.xy+floor(sec*12.))-.5);
      gl_FragColor=vec4(c,1.);
      #include <colorspace_fragment>
    }`.replaceAll('COUNT',fires.length)
  }));
  rect.frustumCulled=false;
  screen.add(rect);
  return {
    resize(w,h){target.setSize(w,h);},
    refresh(city){
      renderer.setRenderTarget(target);
      renderer.clear();
      renderer.render(city,camera);
      renderer.setRenderTarget(null);
      inverse.multiplyMatrices(camera.matrixWorld,camera.projectionMatrixInverse);
    },
    paint(t){
      for(let i=0;i<fires.length;i++) {
        const age=(36+t-fires[i][4])%36;
        intensity[i]=.26+.045*Math.sin(t*Math.PI*2+i*13)+pulse(age)*2.8;
      }
      renderer.clear();
      rect.material.uniforms.sec.value=t;
      renderer.render(screen,camera);
    }
  };
}

export function pulse(age) {
  return (1-Math.exp(-age*5))*Math.exp(-age*1.34);
}

// All sprites occupy 3-D positions. Their atlas stores integrated light,
// front depth, density and transmittance of a noisy volume. Sort back-to-front
// again when the camera moves around the smoke, including during free orbit.
export async function combustion(scene, camera, fires) {
  const atlas=await new T.TextureLoader().loadAsync('assets/1937/soot.png');
  const geometry=new T.InstancedBufferGeometry().copy(new T.PlaneGeometry(1,1));
  const limit=1600, stream=new Float32Array(limit*12);
  const data=new T.InstancedInterleavedBuffer(stream,12).setUsage(T.DynamicDrawUsage);
  ['centre','shape','light'].forEach((name,i)=>geometry.setAttribute(name,new T.InterleavedBufferAttribute(data,4,i*4)));
  const shader=new T.ShaderMaterial({
    depthWrite:false,transparent:true,toneMapped:false,blending:T.CustomBlending,
    blendSrc:T.OneFactor, blendDst:T.OneMinusSrcAlphaFactor,
    uniforms:{atlas:{value:atlas},sec:{value:0}},
    vertexShader: /* glsl */ `
      attribute vec4 centre,shape,light;
      varying vec2 st;
      varying vec4 props;
      varying vec4 lum;
      void main() {
        st=uv; props=shape; lum=light;
        vec4 c=viewMatrix*vec4(centre.xyz,1.);
        float a=shape.y;
        c.xy+=mat2(cos(a),sin(a),-sin(a),cos(a))*position.xy*centre.w*vec2(1.,shape.z);
        gl_Position=projectionMatrix*c;
      }`,
    fragmentShader: /* glsl */ `
      uniform sampler2D atlas;
      uniform float sec;
      varying vec2 st;
      varying vec4 props,lum;
      void main(){
        vec2 xy=2.*st-1.;
        float r=dot(xy,xy);
        if(r>1.) discard;
        float kind=lum.x;
        if(kind>2.5){
          gl_FragColor=vec4(vec3(1.0,.455,.09)*lum.y*(1.-r),0.);
          return;
        }
        if(kind>1.5){
          float a=pow(1.-sqrt(r),3.);
          gl_FragColor=vec4(vec3(1.,.41,.103)*lum.y*a,0.);
          return;
        }
        vec2 q=st;
        float phase=lum.w;
        q.x+=.023*sin(q.y*14.+phase+sin(q.x*27.))+.009*sin(24.*q.y+phase*2.);
        q.y+=.018*sin(st.x*18.+phase+q.y*6.);
        q=clamp(q,.003,.997);
        vec4 d=texture2D(atlas,(q+vec2(mod(props.x,3.),floor(props.x/3.)))/vec2(3.,2.));
        float a=d.a*props.w;
        if(a<.002)discard;
        vec3 col;
        if(kind<.5){
          float key=d.r*.75+max(0.,1.-d.b)*.07+.26*(d.g-.5);
          float heat=lum.y*max(0.,1.04-st.y+.23*d.r);
          col=mix(vec3(.078,.085,.09),vec3(.47,.445,.4),clamp(key,0.,1.));
          col=mix(col,vec3(.62,.57,.50),lum.z);
          col+=vec3(.88,.241,.038)*heat*heat;
        } else {
          float k=clamp(.15+.78*d.b+.2*d.r+.36*(1.-st.y)+lum.y*.45,0.,1.5);
          col=mix(vec3(.52,.093,.014),vec3(1.,.53,.055),smoothstep(.3,.92,k));
          col=mix(col,vec3(1.35,1.18,.78),smoothstep(.88,1.38,k));
          a*=smoothstep(.16,.48,k);
        }
        gl_FragColor=vec4(col*a,a*(kind<.5 ? 1.:.80));
      }`
  });
  const mesh=new T.Mesh(geometry,shader);
  mesh.frustumCulled=false;
  mesh.renderOrder=8;
  scene.add(mesh);
  let seed=1937;
  const random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
  const specs=fires.map(()=>Array.from({length:119},()=>[random(),random(),random(),random(),random()]));
  const batch=Array.from({length:limit},()=>new Float32Array(13));
  let count=0;
  function puff(x,y,z,w,which,a,ratio,alpha,kind,hot,fog,phase) {
    const b=batch[count++], m=camera.matrixWorldInverse.elements;
    b[0]=x; b[1]=y; b[2]=z; b[3]=w;
    b[4]=which; b[5]=a; b[6]=ratio; b[7]=alpha;
    b[8]=kind; b[9]=hot; b[10]=fog; b[11]=phase;
    b[12]=x*m[2]+y*m[6]+z*m[10]+m[14];
  }
  const tau=Math.PI*2, turn=t=>t-Math.floor(t);
  return function frame(t) {
    count=0;
    for(let j=0;j<fires.length;j++){
      const [x,y,z,size,offset]=fires[j], age=(t-offset+36)%36;
      const light=pulse(age);
      const haze=.014+.30*T.MathUtils.smoothstep(camera.position.distanceTo(new T.Vector3(x,y,z)),150,620);
      const swell=age<7 ? Math.sin(Math.min(1,age/.65)*Math.PI*.5)*Math.pow(1-age/7,2) : 0;
      for(let k=0;k<specs[j].length;k++){
        const [a,b,c,d,e]=specs[j][k], cell=k%6;
        const phase=tau*(t/36+e);
        if(k<79) {
          const u=turn(t/18+(k+a)/79);
          const spread=5+u*24;
          const X=x+size*((b-.5)*spread*1.6+67*u*u+Math.sin(phase*2+u*9)*6);
          const Y=y+size*(6+u*138+(c-.5)*18);
          const Z=z+size*((d-.5)*spread+4*u);
          const w=size*(20+u*63)*(a*.53+.71);
          const fade=Math.min(1,u*12)*Math.pow(1-u,1.12);
          puff(X,Y,Z,w,cell,(b-.5)*1.3+Math.sin(phase)*.4,.88+c*.32,
            fade*.77,0,(.77+light*2.1)*Math.exp(-u*10),haze,phase*3);
        } else if(k<107){
          const u=turn(t/2.25+a), f=1-u;
          puff(x+size*((b-.5)*24+u*u*6),y+size*(u*18+4*c),z+size*((d-.5)*16+6),
               size*(6+9*d)*(.55+.7*f),cell,.34*(b-.5),1.22+.7*e,
               Math.min(1,u*7)*f*.79,1,f*.28+light,0,phase*35);
        } else if(age<7){
          puff(x+size*(b-.5)*age*8,y+size*(11+age*(6+c*5)),z+size*(8+d*8),
               size*(8+age*13),cell,b+age*.15,1.2,swell,0,swell*1.32,haze,age+e);
          if(age<1.9)puff(x+size*(b-.5)*age*9,y+size*(10+age*(6+c*4)),z+size*(9+d*8),
               size*(9+age*12),cell,b+age*.15,1.2,swell*(1-age/1.9),1,swell*1.14,haze,age+e);
        }
      }
      // Cinders rise in the same gust as the column, with gravity slowing the climb.
      for(let k=0;k<57;k++){
        const [a,b,c,d,e]=specs[j][k];
        const u=turn(a+t/4.5), ascend=u*(1.82-.82*u);
        const dx=(b-.5)*31+u*u*16+3*Math.sin(8*u+c*tau);
        const dy=6+ascend*(16+39*c);
        const glint=Math.min(1,u*8)*(1-u)*(.38+.62*e)*(.56+swell);
        puff(x+size*dx,y+size*dy,z+size*(d*12+12),size*(.26+.42*e),0,
             .32+.44*Math.sin(u*6.28+a*9),1.3+2*(1-u),1,3,glint,0,0);
      }
      puff(x,y+size*14,z+size*17,size*85,0,0,1,.8,2,.55+light*1.32,0,0);
      if(age<4)puff(x,y+size*(13+age*6),z+size*19,size*(61+age*17),0,0,.94,1,2,light*2.5,0,0);
    }
    const order=batch.slice(0,count).sort((a,b)=>a[12]-b[12]);
    for(let i=0;i<count;i++)stream.set(order[i].subarray(0,12),i*12);
    data.needsUpdate=true;
    geometry.instanceCount=count;
    shader.uniforms.sec.value=t;
  };
}
