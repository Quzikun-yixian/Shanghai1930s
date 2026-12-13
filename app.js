import { SHOTS, frameCamera, batchStreet, createBakedLight } from './baked.js?v=cycles2';
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

/* ============================================================================
   DATA: Hero Pins, 7 Rendered Plates, 3 Panoramas, 6 Camera Presets, Landmarks
   ============================================================================ */

const HERO_PINS = {
  hsbc: {
    tag: 'THE BUND · NO. 12 · 1923',
    title: '汇丰银行大楼（HSBC）',
    desc: '公和洋行设计的新古典主义地标，场景完整还原了六根科林斯巨柱、青铜穹顶、山花石雕以及入口处镇守外滩的标志性铜狮。'
  },
  customs: {
    tag: 'THE BUND · NO. 13 · 1927',
    title: '江海关大钟楼（Customs House）',
    desc: '高耸的四面大钟塔楼定格于清晨六时二十分。钟面罗马数字、百叶窗檐口与下方多立克柱廊在低角度琥珀晨光下极具雕塑感。'
  },
  sassoon: {
    tag: 'THE BUND · NO. 20 · 1929',
    title: '沙逊大厦 · 华懋饭店',
    desc: '外滩北段标志性的 Art Deco 退台式摩天楼，墨绿铜皮金字塔屋顶耸立于南京路口，在薄雾晨光中勾勒出远东第一高楼的轮廓。'
  },
  pier: {
    tag: 'HUANGPU WATERFRONT',
    title: '江海关码头与趸船',
    desc: '沿防汛堤岸排布的木质护桩、浮桥与「江海關碼頭」趸船棚屋，晨灯初亮，与街边煤气灯柱及江面波光呼应。'
  },
  junk: {
    tag: 'HUANGPU RIVER TRAFFIC',
    title: '黄浦江传统帆船与客轮',
    desc: '中式硬帆沙船、双层蒸汽渡轮与摇橹舢板穿梭于微起波澜的江面，在近代西洋建筑群前构成 1935 年沪上特有的时空交错感。'
  }
};

const PLATES = [
  {
    id: '01',
    title: '江面全景',
    en: 'First Light',
    caption: '从黄浦江面遥望帆船、双层渡轮、汇丰银行铜绿穹顶与江海关大钟楼，晨光破云洒满万国建筑立面。',
    src: 'assets/renders/Bund_01.jpg',
    thumb: 'assets/thumbs/Bund_01.jpg',
    meta: '33mm · 3840×1728 · Cycles AgX',
    featured: true,
    isNew: false
  },
  {
    id: '02',
    title: '外滩电车',
    en: 'Tramlines',
    caption: '雨后湿润的外滩马路映出暖黄车灯与弧光，1 路「外滩—静安寺」有轨电车 216 号沿着架空线驶过汇丰银行门前。',
    src: 'assets/renders/Bund_02.jpg',
    thumb: 'assets/thumbs/Bund_02.jpg',
    meta: '33mm · 2304×1037 · 地面机位',
    featured: false,
    isNew: false
  },
  {
    id: '03',
    title: '沿江北望',
    en: 'Northbound',
    caption: '自钟楼南侧高空俯瞰蜿蜒向北的外滩大道、江滨花园、趸船浮桥与远方隐入晨雾的沙逊大厦。',
    src: 'assets/renders/Bund_03.jpg',
    thumb: 'assets/thumbs/Bund_03.jpg',
    meta: '32mm · 2304×1037 · 53m 高空',
    featured: false,
    isNew: false
  },
  {
    id: '04',
    title: '六时二十分',
    en: 'Clocktower',
    caption: '聚焦江海关四面大钟、铜绿穹顶与后方上海老城区的层叠屋顶与水箱，清晨海鸥掠过天际。',
    src: 'assets/renders/Bund_04.jpg',
    thumb: 'assets/thumbs/Bund_04.jpg',
    meta: '43mm · 2304×1037 · 长焦特写',
    featured: false,
    isNew: false
  },
  {
    id: '05',
    title: '南京路口',
    en: 'The Cathay',
    caption: '红砖石砌的汇中饭店与退台式沙逊大厦分立南京路两侧，金色逆光穿透云层照亮外滩北段。',
    src: 'assets/renders/Bund_05.jpg',
    thumb: 'assets/thumbs/Bund_05.jpg',
    meta: '26mm · 2304×1037 · 广角立面',
    featured: false,
    isNew: false
  },
  {
    id: '06',
    title: '码头仰望',
    en: 'Customs Pier',
    caption: '透过前景江船桅杆与缆索仰望江海关钟楼与汇丰银行立面，建筑石材纹理与晨灯窗影清晰可辨。',
    src: 'assets/renders/Bund_06.jpg',
    thumb: 'assets/thumbs/Bund_06.jpg',
    meta: '28mm · 2048×922 · 新增渲染机位',
    third: true,
    isNew: true
  },
  {
    id: '07',
    title: '晨雾俯瞰',
    en: 'Bund Skyline',
    caption: '72 米高空向西南俯瞰整段外滩岸线与江面船队，远景在合成器大气薄雾中自然消融。',
    src: 'assets/renders/Bund_07.jpg',
    thumb: 'assets/thumbs/Bund_07.jpg',
    meta: '28mm · 2048×922 · 新增鸟瞰机位',
    third: false,
    isNew: true
  }
];

const PANORAMAS = {
  river: {
    url: 'assets/panoramas/pano_river.jpg',
    label: '机位 01 · 黄浦江心（-75m, -138m, 9.5m）',
    initLon: 0,
    initLat: 4
  },
  tram: {
    url: 'assets/panoramas/pano_tram.jpg',
    label: '机位 02 · 外滩电车街口（-60m, -24m, 2.3m）',
    initLon: 8,
    initLat: 6
  },
  aerial: {
    url: 'assets/panoramas/pano_aerial.jpg',
    label: '机位 03 · 钟楼高空鸟瞰（-20m, -108m, 48m）',
    initLon: 0,
    initLat: -10
  }
};

const LANDMARKS_3D = [
  {
    name: '汇丰银行大楼',
    pos: [-48, 46, -24],
    camPos: [-112, 26, 72],
    camTarget: [-48, 24, -18],
    desc: '外滩 12 号（1923 年建），六柱科林斯廊柱与青铜绿穹顶，是外滩建筑群最庄重的古典核心。'
  },
  {
    name: '江海关大钟楼',
    pos: [30.5, 74, -9.83],
    camPos: [88, 52, 118],
    camTarget: [30.5, 51, -10],
    desc: '外滩 13 号（1927 年建），四面钟塔高耸入云，指针定格在清晨六时二十分。'
  },
  {
    name: '汇中饭店',
    pos: [214, 37, -5],
    camPos: [132, 18, 92],
    camTarget: [214, 22, -7],
    desc: '外滩 19 号（1908 年建），红砖石砌文艺复兴风格，矗立于南京路口南侧。'
  },
  {
    name: '沙逊大厦（华懋饭店）',
    pos: [268, 76, -15],
    camPos: [150, 28, 116],
    camTarget: [268, 38, -15],
    desc: '外滩 20 号（1929 年建），墨绿色金字塔顶 Art Deco 摩天楼，当年远东第一高楼。'
  },
  {
    name: '216 号有轨电车',
    pos: [-65, 5.5, 18.83],
    camPos: [-86, 2.2, 27],
    camTarget: [-65, 2.35, 18.83],
    desc: '上海英商电车 1 路「外滩—静安寺」，车侧带有「雙妹牌花露水」民国复古广告牌。'
  }
];

/* ============================================================================
   NAVBAR & HERO PINS
   ============================================================================ */

const topNav = document.getElementById('topNav');
window.addEventListener('scroll', () => {
  topNav.classList.toggle('scrolled', window.scrollY > 40);
}, { passive: true });

const heroPinCard = document.getElementById('heroPinCard');
const pinCardTag = document.getElementById('pinCardTag');
const pinCardTitle = document.getElementById('pinCardTitle');
const pinCardDesc = document.getElementById('pinCardDesc');
const heroPins = document.querySelectorAll('.hero-pin');

function openHeroPin(key) {
  const data = HERO_PINS[key];
  if (!data) return;
  pinCardTag.textContent = data.tag;
  pinCardTitle.textContent = data.title;
  pinCardDesc.textContent = data.desc;
  heroPinCard.classList.add('open');
  heroPins.forEach(btn => btn.classList.toggle('active', btn.dataset.pin === key));
}

heroPins.forEach(btn => {
  btn.addEventListener('click', () => openHeroPin(btn.dataset.pin));
});

document.getElementById('pinCardClose').addEventListener('click', () => {
  heroPinCard.classList.remove('open');
  heroPins.forEach(btn => btn.classList.remove('active'));
});

/* ============================================================================
   DOCUMENTARY FILM CHAPTER SEEK
   ============================================================================ */

const introVideo = document.getElementById('introVideo');
const filmChapterBtns = document.querySelectorAll('#filmChapters .preset-btn');

if (introVideo && filmChapterBtns.length) {
  filmChapterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const sec = parseFloat(btn.dataset.seek || '0');
      introVideo.currentTime = sec;
      introVideo.play().catch(() => {});
      filmChapterBtns.forEach(b => b.classList.toggle('active', b === btn));
    });
  });

  introVideo.addEventListener('timeupdate', () => {
    const t = introVideo.currentTime;
    let activeBtn = filmChapterBtns[0];
    filmChapterBtns.forEach(btn => {
      if (t >= parseFloat(btn.dataset.seek || '0') - 0.15) activeBtn = btn;
    });
    filmChapterBtns.forEach(b => b.classList.toggle('active', b === activeBtn));
  });
}

/* ============================================================================
   GALLERY & FULLSCREEN LIGHTBOX
   ============================================================================ */

const galleryGrid = document.getElementById('galleryGrid');
PLATES.forEach((p, idx) => {
  const card = document.createElement('article');
  card.className = 'plate-card' + (p.featured ? ' featured' : '');
  card.innerHTML = `
    <div class="plate-media">
      <img src="${p.featured ? p.src : p.thumb}" alt="${p.title} · ${p.en}" loading="${p.featured ? 'eager' : 'lazy'}" />
      <span class="plate-badge ${p.isNew ? 'new-tag' : ''}">${p.isNew ? 'NEW · ' : ''}PLATE ${p.id}</span>
    </div>
    <div class="plate-body">
      <div>
        <div class="plate-title">${p.title}<span class="plate-en">${p.en}</span></div>
        <p class="plate-caption">${p.caption}</p>
      </div>
      <div class="plate-meta">${p.meta}</div>
    </div>
  `;
  card.addEventListener('click', () => openLightbox(idx));
  galleryGrid.appendChild(card);
});

const lightbox = document.getElementById('lightbox');
const lbImg = document.getElementById('lbImg');
const lbCounter = document.getElementById('lbCounter');
const lbTitle = document.getElementById('lbTitle');
const lbCaption = document.getElementById('lbCaption');
const lbMeta = document.getElementById('lbMeta');
const lbZoomBtn = document.getElementById('lbZoomBtn');
let lbIndex = 0;

function renderLightbox() {
  const p = PLATES[lbIndex];
  lbImg.classList.remove('zoomed');
  lbZoomBtn.textContent = '🔍 放大细节';
  lbImg.src = p.src;
  lbImg.alt = `${p.title} · ${p.en}`;
  lbCounter.textContent = `PLATE ${p.id} / 0${PLATES.length}`;
  lbTitle.textContent = `${p.title} · ${p.en}`;
  lbCaption.textContent = p.caption;
  lbMeta.textContent = p.meta;
}

function openLightbox(idx) {
  lbIndex = idx;
  renderLightbox();
  lightbox.classList.add('open');
  document.body.style.overflow = 'hidden';
}

function closeLightbox() {
  lightbox.classList.remove('open');
  document.body.style.overflow = '';
}

document.getElementById('lbCloseBtn').addEventListener('click', closeLightbox);
document.getElementById('lbPrev').addEventListener('click', () => {
  lbIndex = (lbIndex - 1 + PLATES.length) % PLATES.length;
  renderLightbox();
});
document.getElementById('lbNext').addEventListener('click', () => {
  lbIndex = (lbIndex + 1) % PLATES.length;
  renderLightbox();
});

function toggleZoom() {
  const z = lbImg.classList.toggle('zoomed');
  lbZoomBtn.textContent = z ? '🔎 还原比例' : '🔍 放大细节';
}
lbZoomBtn.addEventListener('click', toggleZoom);
lbImg.addEventListener('click', toggleZoom);

lightbox.addEventListener('click', (e) => {
  if (e.target === lightbox) closeLightbox();
});

window.addEventListener('keydown', (e) => {
  if (!lightbox.classList.contains('open')) return;
  if (e.key === 'Escape') closeLightbox();
  if (e.key === 'ArrowLeft') { lbIndex = (lbIndex - 1 + PLATES.length) % PLATES.length; renderLightbox(); }
  if (e.key === 'ArrowRight') { lbIndex = (lbIndex + 1) % PLATES.length; renderLightbox(); }
});

/* ============================================================================
   SECTION 1: 360° CYCLES PANORAMA VIEWER (Three.js Equirectangular Sphere)
   ============================================================================ */

(function initPanoramaViewer() {
  const wrap = document.getElementById('panoCanvasWrap');
  const shell = document.getElementById('panoShell');
  const labelEl = document.getElementById('panoLabel');
  const compassEl = document.getElementById('panoCompass');
  const autoBtn = document.getElementById('panoAutoBtn');
  const resetBtn = document.getElementById('panoResetBtn');
  const fullBtn = document.getElementById('panoFullBtn');
  const tabs = document.querySelectorAll('.pano-tab');

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(68, wrap.clientWidth / wrap.clientHeight, 0.1, 1200);
  const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.setSize(wrap.clientWidth, wrap.clientHeight);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  wrap.appendChild(renderer.domElement);

  const geo = new THREE.SphereGeometry(500, 64, 40);
  geo.scale(-1, 1, 1); // inward-facing sphere
  const mat = new THREE.MeshBasicMaterial({ color: 0xffffff });
  const sphere = new THREE.Mesh(geo, mat);
  // Rotate sphere so equirectangular u=0.5 faces +X (lon = 0)
  sphere.rotation.y = Math.PI;
  scene.add(sphere);

  const texLoader = new THREE.TextureLoader();
  const texCache = new Map();
  let currentKey = 'river';

  // Camera spherical coordinates
  let lon = 0, lat = 4, targetLon = 0, targetLat = 4;
  let fov = 68, targetFov = 68;
  let autoRotate = true;
  let isDragging = false;
  let startX = 0, startY = 0, startLon = 0, startLat = 0;
  let visible = true;

  function loadPano(key) {
    const cfg = PANORAMAS[key];
    if (!cfg) return;
    currentKey = key;
    labelEl.textContent = cfg.label;
    tabs.forEach(t => {
      const act = t.dataset.pano === key;
      t.classList.toggle('active', act);
      t.setAttribute('aria-selected', act ? 'true' : 'false');
    });

    const applyTex = (tex) => {
      tex.colorSpace = THREE.SRGBColorSpace;
      tex.minFilter = THREE.LinearFilter;
      mat.map = tex;
      mat.needsUpdate = true;
      targetLon = cfg.initLon;
      targetLat = cfg.initLat;
      targetFov = 68;
    };

    if (texCache.has(key)) {
      applyTex(texCache.get(key));
    } else {
      texLoader.load(cfg.url, (tex) => {
        texCache.set(key, tex);
        if (currentKey === key) applyTex(tex);
      });
    }
  }

  tabs.forEach(t => t.addEventListener('click', () => loadPano(t.dataset.pano)));

  autoBtn.addEventListener('click', () => {
    autoRotate = !autoRotate;
    autoBtn.classList.toggle('active', autoRotate);
  });

  resetBtn.addEventListener('click', () => {
    const cfg = PANORAMAS[currentKey];
    targetLon = cfg.initLon;
    targetLat = cfg.initLat;
    targetFov = 68;
  });

  fullBtn.addEventListener('click', () => {
    if (!document.fullscreenElement) shell.requestFullscreen?.();
    else document.exitFullscreen?.();
  });

  // Pointer drag + wheel zoom
  wrap.addEventListener('pointerdown', (e) => {
    if (e.target.closest('button')) return;
    isDragging = true;
    autoRotate = false;
    autoBtn.classList.remove('active');
    startX = e.clientX;
    startY = e.clientY;
    startLon = targetLon;
    startLat = targetLat;
    wrap.setPointerCapture(e.pointerId);
  });

  wrap.addEventListener('pointermove', (e) => {
    if (!isDragging) return;
    const scale = fov / 420;
    targetLon = startLon + (startX - e.clientX) * scale;
    targetLat = THREE.MathUtils.clamp(startLat + (e.clientY - startY) * scale, -80, 80);
  });

  const endDrag = () => { isDragging = false; };
  wrap.addEventListener('pointerup', endDrag);
  wrap.addEventListener('pointercancel', endDrag);

  wrap.addEventListener('wheel', (e) => {
    e.preventDefault();
    targetFov = THREE.MathUtils.clamp(targetFov + e.deltaY * 0.04, 34, 98);
  }, { passive: false });

  // Resize & visibility observer
  const ro = new ResizeObserver(() => {
    const w = wrap.clientWidth, h = wrap.clientHeight;
    if (!w || !h) return;
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    renderer.setSize(w, h);
  });
  ro.observe(wrap);

  const io = new IntersectionObserver((entries) => {
    visible = entries[0].isIntersecting;
  }, { threshold: 0.05 });
  io.observe(wrap);

  const lookTarget = new THREE.Vector3();
  let lastCompass = -1;

  function animate() {
    requestAnimationFrame(animate);
    if (!visible) return;
    if (autoRotate && !isDragging) {
      targetLon += 0.045;
    }
    lon += (targetLon - lon) * 0.1;
    lat += (targetLat - lat) * 0.1;
    fov += (targetFov - fov) * 0.12;
    if (Math.abs(camera.fov - fov) > 0.01) {
      camera.fov = fov;
      camera.updateProjectionMatrix();
    }

    const phi = THREE.MathUtils.degToRad(90 - lat);
    const theta = THREE.MathUtils.degToRad(lon);
    lookTarget.set(
      500 * Math.sin(phi) * Math.cos(theta),
      500 * Math.cos(phi),
      500 * Math.sin(phi) * Math.sin(theta)
    );
    camera.lookAt(lookTarget);
    renderer.render(scene, camera);

    const deg = (((Math.round(lon) % 360) + 360) % 360);
    if (deg !== lastCompass) {
      lastCompass = deg;
      const dirs = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'];
      const dir = dirs[Math.round(deg / 45) % 8];
      compassEl.textContent = `${dir} ${String(deg).padStart(3, '0')}°`;
    }
  }

  loadPano('river');
  animate();
})();

/* ============================================================================
   SECTION 2: REAL-TIME WEBGL 3D EXPLORER (Draco GLB + Camera Presets + Modes)
   ============================================================================ */

(function init3DExplorer() {
  const shell = document.getElementById('viewerShell');
  const wrap = document.getElementById('viewerCanvasWrap');
  const overlay = document.getElementById('viewerOverlay');
  const loadBtn = document.getElementById('load3dBtn');
  const progressTrack = document.getElementById('progressTrack');
  const progressFill = document.getElementById('progressFill');
  const statusEl = document.getElementById('viewerStatus');
  const camLabel = document.getElementById('cam3dLabel');
  const telemetryEl = document.getElementById('telemetry3d');
  const markersContainer = document.getElementById('markers3d');
  const toastEl = document.getElementById('info3dToast');
  const toastTitle = document.getElementById('info3dTitle');
  const toastDesc = document.getElementById('info3dDesc');
  const presetBtns = document.querySelectorAll('#presets3d .preset-btn');
  const modeBtns = document.querySelectorAll('.mode-btn');
  const pinsBtn = document.getElementById('pins3dBtn');
  const orbitBtn = document.getElementById('orbit3dBtn');
  const fullBtn = document.getElementById('full3dBtn');

  let visible = true, dirty = true, loading = false;
  let scene, camera, renderer, controls, modelRoot, baked;
  let keySun, hemiLight, fillLight, skyTex;
  let mode = 'baked', shot = 0, showPins = false, orbit = false, flight = null;
  let lens = SHOTS[0].lens, shift = SHOTS[0].shift;
  const parts = [], markers = [];
  const clay = new THREE.MeshStandardMaterial({color:0xe3dccf, roughness:.86, metalness:.04});
  const markDirty = () => { dirty = true; };
  function updateLens() {
    frameCamera(camera,lens,shift,wrap.clientWidth / Math.max(wrap.clientHeight,1));
    markDirty();
  }
  function activate(button, on) {
    button.classList.toggle('active', on);
    button.setAttribute('aria-pressed',String(on));
  }
  function setOrbit(on) {
    orbit = on;
    activate(orbitBtn,on);
    if (controls) controls.autoRotate = on;
  }
  function flyTo(p, name, index) {
    setOrbit(false);
    toastEl.classList.remove('show');
    presetBtns.forEach((btn,i)=>activate(btn, i===index));
    camLabel.textContent = name;
    flight = {
      start:performance.now(), from:camera.position.clone(), to:new THREE.Vector3(...p.pos),
      origin:controls.target.clone(), target:new THREE.Vector3(...p.target),
      fromLens:lens, lens:p.lens, fromShift:shift, shift:p.shift
    };
    // Clear residual drag velocities before flying to a precise lens position.
    controls.enableDamping = false;
    controls.update();
    controls.enableDamping = true;
    markDirty();
  }
  function setupMarkers() {
    LANDMARKS_3D.forEach(lm => {
      const el = document.createElement('button');
      el.className = 'marker-3d';
      el.textContent = lm.name;
      el.hidden = true;
      el.addEventListener('click', () => {
        flyTo({pos:lm.camPos,target:lm.camTarget,lens:42,shift:0},lm.name,-1);
        toastTitle.textContent = lm.name;
        toastDesc.textContent = lm.desc;
        toastEl.classList.add('show');
      });
      markersContainer.appendChild(el);
      markers.push({el, pos:new THREE.Vector3(...lm.pos)});
    });
  }
  const point = new THREE.Vector3();
  function positionMarkers() {
    const w = wrap.clientWidth, h = wrap.clientHeight;
    for (const {el,pos} of markers) {
      point.copy(pos).project(camera);
      el.hidden = !showPins || Math.abs(point.z)>1 || Math.abs(point.x)>.94 || Math.abs(point.y)>.94;
      if (!el.hidden) {
        el.style.left = THREE.MathUtils.clamp((point.x*.5+.5)*w,72,w-72)+'px';
        el.style.top = THREE.MathUtils.clamp((.5-point.y*.5)*h,65,h-54)+'px';
      }
    }
  }
  function showMode(next) {
    mode = next;
    const film = mode==='baked', night = mode==='dusk', white = mode==='clay';
    modeBtns.forEach(btn=>activate(btn,btn.dataset.mode===mode));
    if (baked) baked.dome.visible = film;
    scene.background = film ? null : night ? new THREE.Color(0x0f1626) : white
      ? new THREE.Color(0x1a1e24) : skyTex || new THREE.Color(0x9fb4c8);
    scene.environment = film || white ? null : skyTex;
    scene.environmentIntensity = night ? .18 : .85;
    scene.fog = film ? null : new THREE.FogExp2(
      night ? 0x131c30 : white ? 0x1a1e24 : 0xcbbca9,
      night ? .00145 : white ? .0008 : .00105
    );
    renderer.toneMappingExposure = night ? 1.15 : 1.04;
    keySun.intensity = night ? .45 : white ? 2.4 : 3.2;
    keySun.color.setHex(night ? 0x7c9fe0 : white ? 0xfff5e8 : 0xffb473);
    hemiLight.color.setHex(night ? 0x2d4370 : white ? 0xdde6f2 : 0xbad2ef);
    hemiLight.groundColor.setHex(night ? 0x1e1611 : white ? 0x555860 : 0x6e5d4b);
    hemiLight.intensity = night ? .42 : white ? 1.05 : .95;
    fillLight.intensity = night ? .18 : white ? .65 : .55;
    for (const {obj,base} of parts) {
      base.emissiveIntensity = base.userData.baseEmissiveIntensity * (night ? 3.4 : 1);
      obj.material = film ? baked.materialFor(base) : white ? clay : base;
    }
    markDirty();
  }
  let bakePromise;
  async function enableBake() {
    if (!bakePromise) bakePromise = createBakedLight(scene,markDirty);
    try {
      baked = await bakePromise;
      if (mode!=='baked') return;
      showMode('baked');
      await baked.select(shot);
    } catch (err) {
      if (!baked) bakePromise = null;
      if (mode!=='baked') return;
      console.warn('Cycles lighting unavailable',err);
      if (!baked) showMode('morning');
      camLabel.textContent = baked ? '使用立面烘焙 · 点击机位重试' : '使用实时晨光 · 点击光追烘焙重试';
    }
  }

  // Queue frames while moving, but leave the GPU idle on a still frame.
  function animate() {
    requestAnimationFrame(animate);
    if (!visible || !modelRoot) return;
    if (flight) {
      const t = Math.min(1,(performance.now()-flight.start)/1150);
      const f = t*t*(3-2*t);
      camera.position.lerpVectors(flight.from,flight.to,f);
      controls.target.lerpVectors(flight.origin,flight.target,f);
      lens = THREE.MathUtils.lerp(flight.fromLens,flight.lens,f);
      shift = THREE.MathUtils.lerp(flight.fromShift,flight.shift,f);
      updateLens();
      if (t>=1) flight = null;
    }
    // Keep the free orbit above the ground, including after a wheel zoom.
    controls.maxPolarAngle = Math.acos(THREE.MathUtils.clamp(
      (.58-controls.target.y)/Math.max(controls.getDistance(),1),-.97,.97));
    controls.update();
    if (!dirty) return;
    renderer.render(scene,camera);
    positionMarkers();
    telemetryEl.textContent = 'CAM: ('+camera.position.toArray().map(Math.round).join(', ')+')';
    dirty = false;
  }
  function setupScene() {
    renderer = new THREE.WebGLRenderer({antialias:true, powerPreference:'high-performance'});
    renderer.setPixelRatio(Math.min(window.devicePixelRatio,1.5));
    renderer.setSize(wrap.clientWidth,wrap.clientHeight);
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    wrap.appendChild(renderer.domElement);
    scene = new THREE.Scene();
    camera = new THREE.PerspectiveCamera(44,1,.22,3200);
    camera.position.set(...SHOTS[shot].pos);
    updateLens();
    controls = new OrbitControls(camera,renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = .28;
    controls.rotateSpeed = .44;
    controls.maxPolarAngle = Math.PI*.59;
    controls.minDistance = 3;
    controls.maxDistance = 780;
    controls.autoRotateSpeed = .55;
    controls.target.set(...SHOTS[shot].target);
    controls.update();
    controls.addEventListener('change',markDirty);
    controls.addEventListener('start',()=>{
      flight = null;
      setOrbit(false);
      toastEl.classList.remove('show');
    });
    keySun = new THREE.DirectionalLight(0xffb473,3.2);
    keySun.position.set(267,74,120);
    hemiLight = new THREE.HemisphereLight(0xbad2ef,0x6e5d4b,1.05);
    fillLight = new THREE.DirectionalLight(0x88b0dc,.65);
    fillLight.position.set(-180,110,-140);
    scene.add(keySun,hemiLight,fillLight);
    new THREE.TextureLoader().load('assets/sky_morning.jpg',tex=>{
      tex.mapping = THREE.EquirectangularReflectionMapping;
      tex.colorSpace = THREE.SRGBColorSpace;
      skyTex = tex;
      if (mode!=='baked') showMode(mode);
    });
    new ResizeObserver(()=>{
      if (!wrap.clientWidth || !wrap.clientHeight) return;
      renderer.setSize(wrap.clientWidth,wrap.clientHeight);
      updateLens();
    }).observe(wrap);
    new IntersectionObserver(([entry])=>{
      visible = entry.isIntersecting;
      markDirty();
    }).observe(wrap);
    setupMarkers();
    animate();
  }

  async function bootViewer() {
    if (loading || modelRoot) return;
    loading = true;
    loadBtn.style.display = 'none';
    progressTrack.style.display = 'block';
    statusEl.textContent = '正在加载模型、晨光与江面倒影…';
    const draco = new DRACOLoader();
    try {
      if (!renderer) setupScene();
      draco.setDecoderPath('assets/vendor/three-0.170.0/draco/');
      draco.setWorkerLimit(3);
      const loader = new GLTFLoader().setDRACOLoader(draco);
      const lighting = enableBake();
      const gltf = await loader.loadAsync('assets/models/Shanghai_1935_web.glb?v=18',xhr=>{
        if (xhr.lengthComputable) progressFill.style.width = Math.round(80*xhr.loaded/xhr.total)+'%';
      });
      batchStreet(gltf.scene);
      gltf.scene.traverse(obj=>{
        if (!obj.isMesh) return;
        const base = obj.material;
        base.userData.baseEmissiveIntensity = base.emissiveIntensity ?? 1;
        parts.push({obj,base});
      });
      statusEl.textContent = '正在对齐烘焙光影…';
      progressFill.style.width = '90%';
      await lighting;
      modelRoot = gltf.scene;
      scene.add(modelRoot);
      showMode(mode);
      renderer.render(scene,camera);
      progressFill.style.width = '100%';
      statusEl.textContent = '场景加载完成';
      overlay.classList.add('hidden');
    } catch (error) {
      console.error('Viewer failed',error);
      statusEl.textContent = '加载失败，请检查网络或 WebGL 支持后重试。';
      loadBtn.style.display = 'inline-flex';
      loadBtn.textContent = '重试加载';
      if (modelRoot) scene.remove(modelRoot);
      modelRoot = null;
      parts.length = 0;
    } finally {
      loading = false;
      draco.dispose();
    }
  }

  loadBtn.addEventListener('click',bootViewer);
  const observer = new IntersectionObserver(([entry])=>{
    if (entry.isIntersecting) {
      observer.disconnect();
      bootViewer();
    }
  },{rootMargin:'160px'});
  observer.observe(shell);
  presetBtns.forEach((btn,i)=>{
    activate(btn,i===shot);
    btn.addEventListener('click',()=>{
      if (!modelRoot) { bootViewer(); return; }
      shot = i;
      const target = SHOTS[shot];
      flyTo(target,target.name,i);
      if (mode==='baked') enableBake();
    });
  });
  modeBtns.forEach(btn=>{
    btn.addEventListener('click',()=>{
      if (!modelRoot) return;
      camLabel.textContent = SHOTS[shot].name;
      mode = btn.dataset.mode;
      if (mode==='baked') enableBake();
      else showMode(mode);
    });
  });
  pinsBtn.addEventListener('click',()=>{
    showPins = !showPins;
    activate(pinsBtn,showPins);
    if (!showPins) toastEl.classList.remove('show');
    markDirty();
  });
  orbitBtn.addEventListener('click',()=>setOrbit(!orbit));
  fullBtn.addEventListener('click',()=>{
    if (!document.fullscreenElement) shell.requestFullscreen?.();
    else document.exitFullscreen?.();
  });
})();
