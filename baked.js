import * as THREE from 'three';

// Blender's horizontal sensor fit. Camera positions use glTF's Y-up coordinates.
// Keep these in sync with source/cinema.py and the extra aerial in source/bake_web.py.
export const SHOTS = [
  { name: '01 黄浦江上', pos: [-150, 12.8, 199], target: [2, 15, 0], lens: 33, shift: .048 },
  { name: '02 外滩电车', pos: [-88, 1.63, 26.5], target: [3, 4.58, -5], lens: 33, shift: .060 },
  { name: '03 沿江北望', pos: [-134, 53, 115], target: [97, 22, 0], lens: 32, shift: .040 },
  { name: '04 六时二十分', pos: [93, 56, 126], target: [11, 54, -10], lens: 43, shift: 0 },
  { name: '05 华懋饭店', pos: [139, 14, 112], target: [244, 24, 0], lens: 26, shift: .073 },
  { name: '06 鸟瞰全景', pos: [215, 76, 185], target: [15, 16, 0], lens: 28, shift: 0 }
];

// Use the actual surface position. A depth test in the *source* camera prevents
// foreground details (e.g. the junk's sails) from leaking onto distant buildings.
const vertex = `
  varying vec3 worldPos;
  varying vec3 worldN;
  void main() {
    vec4 p = vec4(position, 1.);
    vec3 n = normal;
    #ifdef USE_INSTANCING
      p = instanceMatrix * p;
      mat3 m = mat3(instanceMatrix);
      n = m * (n / vec3(dot(m[0],m[0]), dot(m[1],m[1]), dot(m[2],m[2])));
    #endif
    worldPos = (modelMatrix * p).xyz;
    worldN = normalize((vec4(normalMatrix * n, 0.) * viewMatrix).xyz);
    gl_Position = projectionMatrix * viewMatrix * vec4(worldPos, 1.);
  }
`;

const environment = `
  uniform sampler2D skyTex;
  vec3 sky(vec3 ray) {
    vec2 uv = vec2(atan(ray.x, -ray.z) / 6.2831853, asin(clamp(ray.y,-1.,1.)) / 3.14159265) + .5;
    return texture2D(skyTex, uv).rgb;
  }
`;

const fragment = environment + `
  varying vec3 worldPos;
  varying vec3 worldN;
  uniform vec3 albedo, emission;
  uniform float roughness, metallic, opacity, surface;
  uniform sampler2D sunDepth, facadeColor, facadeDepth, roofColor, roofDepth, viewColor, viewDepth;
  uniform mat4 projector;
  uniform vec3 eye;
  uniform float hasView;
  const vec3 SUN = normalize(vec3(.89, .247, .4));
  const vec3 HAZE = vec3(.547, .485, .410);

  float codeAt(sampler2D map, vec2 uv) {
    return dot(texture2D(map, uv).rg, vec2(65280., 255.));
  }
  float inside(vec2 uv) {
    vec2 nearest = min(uv, 1. - uv);
    return smoothstep(0., .023, min(nearest.x,nearest.y));
  }
  vec2 bankUV(vec2 xy) {
    return (xy - vec2(87.,39.)) / vec2(480.,90.) + .5;
  }
  float shadow(vec3 p, vec3 n, float facing) {
    vec3 right = normalize(cross(-SUN,vec3(0.,1.,0.)));
    vec3 up = cross(SUN,right);
    vec3 offset = p - vec3(80.,30.,0.) + .09 * n;
    vec2 uv = vec2(dot(offset,right)/320., dot(offset,up)/200.) + .5;
    float z = 640. - dot(offset, SUN) - .065;
    // One offline orthographic sun pass, shared by all six viewpoints.
    vec2 size = vec2(4096.,2560.);
    vec2 px = uv * size - .5;
    vec2 f = fract(px);
    vec2 a = (floor(px)+.5)/size;
    vec4 depths = vec4(codeAt(sunDepth,a),codeAt(sunDepth,a+vec2(1.,0.)/size),
                       codeAt(sunDepth,a+vec2(0.,1.)/size),codeAt(sunDepth,a+1./size))/48.;
    vec4 lit = smoothstep(vec4(z-.085/max(facing,.14)),vec4(z),depths);
    return mix(.88,mix(mix(lit.x,lit.y,f.x),mix(lit.z,lit.w,f.x),f.y),inside(uv));
  }

  float hash(vec2 p) {
    vec3 v = fract(p.xyx * vec3(.1031,.1030,.0973));
    v += dot(v, v.yzx + 33.33);
    return fract((v.x + v.y) * v.z);
  }
  float noise(vec2 p) {
    vec2 i = floor(p), f = fract(p);
    f = f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),
               mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);
  }
  vec3 reflection(vec3 p, vec3 ray, bool river) {
    vec2 st = p.xz * vec2(.77, 2.75);
    float ripple = noise(st)*.65 + noise(st*3.1)*.35 - .5;
    vec3 r = reflect(ray, normalize(vec3(.042*(noise(st*2.)-.5),1.,ripple*(river?.31:.057))));
    vec3 env = sky(r);
    if (r.z < -.035) {
      vec2 uv = bankUV(p.xy - p.z * r.xy / r.z);
      vec3 reflected = texture2D(facadeColor,uv,1.2).rgb;
      env = mix(env,reflected,.86*inside(uv));
    }
    float fresnel = pow(1.-clamp(-ray.y,0.,1.), 3.0);
    float wet = smoothstep(.25,.72,noise(p.xz*vec2(.32,.65))+.23*ripple);
    return mix(vec3(.035,.031,.028),env,river ? .093+.38*fresnel : .026+.37*wet*fresnel);
  }

  vec3 daylight(vec3 p, vec3 n, vec3 ray) {
    float d = length(cameraPosition-p);
    float nl = max(dot(SUN,n),0.);
    float direct = nl > 0. ? nl*shadow(p,n,nl) : 0.;
    vec3 lit = albedo * ((.79+.24*n.y) * vec3(.265,.291,.333)
               + vec3(1.23,.76,.41)*direct);
    vec3 halfAngle = normalize(SUN-ray);
    float gloss = pow(max(0.,dot(halfAngle,n)), mix(110.,7.,roughness));
    lit += vec3(1.,.71,.45) * gloss * direct * (.11+metallic*.69);
    lit += emission;
    vec3 color = pow(max(lit,vec3(0.)),vec3(1.17));
    color /= color+.845;
    if (surface > 1.5) {
      color = reflection(p,ray,true);
    } else if (surface > .5) {
      color = mix(color,reflection(p,ray,false),.74);
    } else {
      if (metallic>.3) color += sky(reflect(ray,n)) * (.045+.075*metallic)*(1.-roughness);
      // The north-south strip is an independent Cycles bake. Its orthographic
      // Z channel excludes the far side, recessed surfaces and passing traffic.
      vec2 uv = bankUV(p.xy);
      float offset = abs((9.-p.z)-codeAt(facadeDepth,uv)/48.);
      float k = (1.-smoothstep(.045,.19,offset)) * inside(uv)
              * smoothstep(.08,.67,n.z) * smoothstep(.0,.42,-ray.z);
      color = mix(color, texture2D(facadeColor,uv).rgb, .94*k);
    }
    if (surface < 1.5 && n.y > .2) {
      vec2 roofUV = (vec2(p.x,-p.z)-vec2(87.,12.))/vec2(480.,150.)+.5;
      float h = 200. - codeAt(roofDepth,roofUV)/48.;
      float weight = (1.-smoothstep(.04,.3,abs(p.y-h))) * inside(roofUV)
        * smoothstep(.2,.7,n.y) * smoothstep(.02,.35,-ray.y);
      color = mix(color, texture2D(roofColor,roofUV).rgb, .93*weight);
    }
    float fog = smoothstep(55.,1060.,d);
    return mix(color,HAZE,fog);
  }

  void main() {
    vec3 n = normalize(worldN) * (gl_FrontFacing ? 1. : -1.);
    vec3 ray = normalize(worldPos-cameraPosition);
    vec4 clip = projector * vec4(worldPos,1.);
    vec2 uv = clip.xy / max(clip.w,.01) * .5 + .5;
    float k = hasView * inside(uv) * step(.1,clip.w);
    float movement = length(cameraPosition-eye)/max(clip.w,1.);
    float fade = (surface > .5) ? .25 : .85;
    k *= 1.-smoothstep(.025,fade,movement);
    if (k > 0.) {
      float depth = exp2(codeAt(viewDepth,uv)/2048.-2.);
      float tolerance = .038 + .00125 * clip.w;
      float valid = 1.-smoothstep(tolerance,3.*tolerance,abs(depth-clip.w));
      // The web river is a simplified surface. Compare elevation at the
      // projected sample, since a few cm at grazing angles span metres in Z.
      if (surface > .5 && surface < 1.5) {
        float streetY = eye.y + (worldPos.y-eye.y) * depth / clip.w;
        valid = 1.-smoothstep(.05,.09,abs(streetY));
      }
      if (surface > 1.5) {
        float waterY = eye.y + (worldPos.y-eye.y) * depth / clip.w;
        valid = 1.-smoothstep(.22,.31,abs(waterY+2.89));
      }
      k *= valid;
    }
    // Tiny objects such as rails and rigging can fall between source samples.
    // At exactly the source viewpoint the rendered colour remains valid.
    k = max(k,hasView * inside(uv) * step(.1,clip.w) * (1.-smoothstep(.001,.025,movement)));
    vec3 color = texture2D(viewColor,uv).rgb;
    if (k < .9999) color = mix(daylight(worldPos,n,ray),color,k);
    gl_FragColor = vec4(color,mix(opacity,1.,k));
    #include <colorspace_fragment>
  }
`;

const loader = new THREE.TextureLoader();
async function loadTexture(path, depth = false) {
  const tex = await loader.loadAsync(path);
  if (depth) {
    // Never resample or apply gamma to packed numerical data.
    tex.minFilter = tex.magFilter = THREE.NearestFilter;
    tex.generateMipmaps = false;
  } else {
    tex.colorSpace = THREE.SRGBColorSpace;
  }
  return tex;
}

function projection(shot) {
  const camera = new THREE.PerspectiveCamera();
  camera.position.set(...shot.pos);
  camera.lookAt(...shot.target);
  camera.updateMatrixWorld();
  const ratio = shot === SHOTS[0] ? .45 : 922/2048;
  frameCamera(camera, shot.lens, shot.shift, 1/ratio);
  return new THREE.Matrix4().multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
}

export function frameCamera(camera, lens, shift, aspect) {
  // Extend at the top for taller screens, keeping the bottom of the frame
  // aligned with the baked river and tram tracks. Crop laterally on portrait.
  const gate = THREE.MathUtils.clamp(1/aspect,.4,.71);
  shift += .5 * Math.max(gate-.45,0);
  camera.aspect = aspect;
  camera.fov = THREE.MathUtils.radToDeg(2*Math.atan(18*gate/lens));
  camera.updateProjectionMatrix();
  camera.projectionMatrix.elements[9] = 2*shift/gate;
  camera.projectionMatrixInverse.copy(camera.projectionMatrix).invert();
}

export async function createBakedLight(scene, invalidate) {
  const [sky, sun, bank, bankZ, roof, roofZ] = await Promise.all([
    loadTexture('assets/baked/sky.jpg'), loadTexture('assets/baked/sun.png', true),
    loadTexture('assets/baked/bank.jpg'), loadTexture('assets/baked/bank-depth.png',true),
    loadTexture('assets/baked/roof.jpg'), loadTexture('assets/baked/roof-depth.png',true)
  ]);
  sky.wrapS = THREE.RepeatWrapping;
  const light = {
    skyTex: {value:sky}, sunDepth: {value:sun}, facadeColor: {value:bank}, facadeDepth: {value:bankZ},
    roofColor: {value:roof}, roofDepth: {value:roofZ},
    viewColor: {value:bank}, viewDepth: {value:bankZ}, eye: {value:new THREE.Vector3()},
    projector: {value:new THREE.Matrix4()}, hasView: {value:0}
  };
  const dome = new THREE.Mesh(new THREE.SphereGeometry(1,32,16),new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite:false, toneMapped:false, uniforms:{skyTex:light.skyTex},
    vertexShader: `varying vec3 ray;
      void main() {
        ray=position;
        gl_Position=(projectionMatrix * vec4(mat3(viewMatrix)*position,1.)).xyww;
      }`,
    fragmentShader: environment + `varying vec3 ray;
      void main() {
        gl_FragColor=vec4(sky(normalize(ray)),1.);
        #include <colorspace_fragment>
      }`
  }));
  dome.frustumCulled = false;
  dome.renderOrder = 2;
  dome.visible = false;
  scene.add(dome);

  const materials = new Map();
  function materialFor(base) {
    if (!materials.has(base)) {
      const shader = new THREE.ShaderMaterial({
        name: 'Cycles / '+base.name,
        side: base.side, transparent:base.transparent, depthWrite:base.depthWrite,
        vertexShader:vertex, fragmentShader:fragment, toneMapped:false,
        uniforms:{
          ...light,
          albedo:{value:base.color}, opacity:{value:base.opacity},
          emission:{value:base.emissive.clone().multiplyScalar(base.userData.baseEmissiveIntensity)},
          roughness:{value:base.roughness}, metallic:{value:base.metalness},
          surface:{value:base.name.startsWith('Huangpu') ? 2 : base.name.startsWith('Rain') ? 1 : 0}
        }
      });
      materials.set(base,shader);
    }
    return materials.get(base);
  }

  // Only the active plate pair occupies GPU memory. Reject late responses when
  // visitors click several viewpoints in quick succession.
  let generation = 0, active = -1;
  async function select(index) {
    const id = ++generation;
    if (active === index) return;
    const jpg = index===5 ? 'assets/baked/aerial.jpg' : `assets/renders/Bund_0${index+1}.jpg`;
    const pair = await Promise.allSettled([
      loadTexture(jpg),loadTexture(`assets/baked/depth-${index+1}.png`,true)
    ]);
    if (id !== generation || pair.some(p=>p.status==='rejected')) {
      pair.forEach(p=>p.value?.dispose());
      if (id===generation) throw new Error('Cycles view unavailable');
      return;
    }
    if (active !== -1) {
      light.viewColor.value.dispose();
      light.viewDepth.value.dispose();
    }
    active = index;
    light.viewColor.value = pair[0].value;
    light.viewDepth.value = pair[1].value;
    light.eye.value.fromArray(SHOTS[index].pos);
    light.projector.value.copy(projection(SHOTS[index]));
    light.hasView.value = 1;
    invalidate();
  }
  return {dome, materialFor, select};
}

// Each GLB passenger, tree and car is split by material. Batch identical parts
// in short sections of street to keep frustum culling and reduce draw calls.
export function batchStreet(root) {
  root.updateMatrixWorld(true);
  const groups = new Map();
  root.traverse(o => {
    if (!o.isMesh || o.isSkinnedMesh || o.children.length || Array.isArray(o.material) || o.material.transparent) return;
    const key = [o.geometry.id,o.material.id,Math.floor(o.matrixWorld.elements[12]/115)].join('/');
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(o);
  });
  const inverse = root.matrixWorld.clone().invert();
  for (const group of groups.values()) {
    if (group.length<2) continue;
    const part = group[0];
    const batch = new THREE.InstancedMesh(part.geometry,part.material,group.length);
    group.forEach((o,i) => {
      batch.setMatrixAt(i, new THREE.Matrix4().multiplyMatrices(inverse,o.matrixWorld));
      o.removeFromParent();
    });
    batch.computeBoundingSphere();
    root.add(batch);
  }
}
