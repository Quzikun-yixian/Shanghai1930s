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

// Blender (x, y, z) -> glTF Y-up (x, z, -y)
const PRESETS_3D = [
  { name: '01 黄浦江上', pos: [-150, 12.8, 199], target: [2, 15, 0], fov: 44 },
  { name: '02 外滩电车', pos: [-88, 1.8, 26.5], target: [3, 4.6, -5], fov: 44 },
  { name: '03 沿江北望', pos: [-134, 53, 115], target: [97, 22, 0], fov: 46 },
  { name: '04 六时二十分', pos: [93, 56, 126], target: [11, 54, -10], fov: 36 },
  { name: '05 华懋饭店', pos: [139, 14, 112], target: [244, 24, 0], fov: 52 },
  { name: '06 鸟瞰全景', pos: [215, 76, 185], target: [15, 16, 0], fov: 46 }
];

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
    pos: [12, 74, -22],
    camPos: [88, 52, 118],
    camTarget: [12, 50, -16],
    desc: '外滩 13 号（1927 年建），四面钟塔高耸入云，指针定格在清晨六时二十分。'
  },
  {
    name: '汇中饭店',
    pos: [188, 36, -24],
    camPos: [132, 18, 92],
    camTarget: [195, 22, -16],
    desc: '外滩 19 号（1908 年建），红砖石砌文艺复兴风格，矗立于南京路口南侧。'
  },
  {
    name: '沙逊大厦（华懋饭店）',
    pos: [248, 76, -26],
    camPos: [150, 28, 116],
    camTarget: [246, 38, -20],
    desc: '外滩 20 号（1929 年建），墨绿色金字塔顶 Art Deco 摩天楼，当年远东第一高楼。'
  },
  {
    name: '216 路有轨电车',
    pos: [-52, 5.5, 18],
    camPos: [-86, 2.2, 27],
    camTarget: [-45, 3.8, 12],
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

  let initialized = false;
  let visible = true;
  let showPins = true;
  let autoOrbit = false;
  let scene, camera, renderer, controls;
  let keySun, hemiLight, fillLight;
  let morningSkyTex = null;
  let morningEnvTex = null;
  let modelRoot = null;
  const origMaterials = new Map();
  const clayMaterial = new THREE.MeshStandardMaterial({
    color: 0xe3dccf,
    roughness: 0.86,
    metalness: 0.04
  });

  // Smooth camera fly-to animation state
  let flyAnim = null;
  const markerEls = [];

  function startFlyTo(posArr, targetArr, fov = 45, label = '') {
    if (!camera || !controls) return;
    flyAnim = {
      startTime: performance.now(),
      duration: 1150,
      fromPos: camera.position.clone(),
      toPos: new THREE.Vector3(...posArr),
      fromTarget: controls.target.clone(),
      toTarget: new THREE.Vector3(...targetArr),
      fromFov: camera.fov,
      toFov: fov
    };
    if (label) camLabel.textContent = `实时 3D · ${label}`;
  }

  function applyAtmosphere(mode) {
    if (!scene || !modelRoot) return;
    modeBtns.forEach(b => b.classList.toggle('active', b.dataset.mode === mode));

    if (mode === 'morning') {
      scene.background = morningSkyTex || new THREE.Color(0x9fb4c8);
      scene.environment = morningEnvTex;
      scene.environmentIntensity = 0.85;
      scene.fog = new THREE.FogExp2(0xcbbca9, 0.00105);
      renderer.toneMappingExposure = 1.04;
      keySun.intensity = 3.2;
      keySun.color.setHex(0xffb473);
      hemiLight.color.setHex(0xbad2ef);
      hemiLight.groundColor.setHex(0x6e5d4b);
      hemiLight.intensity = 0.95;
      fillLight.intensity = 0.55;
      restoreMaterials(1.0);
    } else if (mode === 'dusk') {
      scene.background = new THREE.Color(0x0f1626);
      scene.environment = morningEnvTex;
      scene.environmentIntensity = 0.18;
      scene.fog = new THREE.FogExp2(0x131c30, 0.00145);
      renderer.toneMappingExposure = 1.15;
      keySun.intensity = 0.45;
      keySun.color.setHex(0x7c9fe0);
      hemiLight.color.setHex(0x2d4370);
      hemiLight.groundColor.setHex(0x1e1611);
      hemiLight.intensity = 0.42;
      fillLight.intensity = 0.18;
      restoreMaterials(3.4); // Boost glowing windows & street lamps!
    } else if (mode === 'clay') {
      scene.background = new THREE.Color(0x1a1e24);
      scene.environment = null;
      scene.environmentIntensity = 0.0;
      scene.fog = new THREE.FogExp2(0x1a1e24, 0.0008);
      renderer.toneMappingExposure = 1.02;
      keySun.intensity = 2.4;
      keySun.color.setHex(0xfff5e8);
      hemiLight.color.setHex(0xdde6f2);
      hemiLight.groundColor.setHex(0x555860);
      hemiLight.intensity = 1.05;
      fillLight.intensity = 0.65;
      modelRoot.traverse(obj => {
        if (obj.isMesh) obj.material = clayMaterial;
      });
    }
  }

  function restoreMaterials(emissiveBoost = 1.0) {
    if (!modelRoot) return;
    modelRoot.traverse(obj => {
      if (!obj.isMesh) return;
      const orig = origMaterials.get(obj.uuid);
      if (!orig) return;
      obj.material = orig;
      const mats = Array.isArray(orig) ? orig : [orig];
      mats.forEach(m => {
        if (m && m.userData && typeof m.userData.baseEmissiveIntensity === 'number') {
          m.emissiveIntensity = m.userData.baseEmissiveIntensity * emissiveBoost;
        }
      });
    });
  }

  function setup3DMarkers() {
    markersContainer.innerHTML = '';
    markerEls.length = 0;
    LANDMARKS_3D.forEach(lm => {
      const btn = document.createElement('button');
      btn.className = 'marker-3d';
      btn.textContent = lm.name;
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        autoOrbit = false;
        orbitBtn.classList.remove('active');
        startFlyTo(lm.camPos, lm.camTarget, 42, lm.name);
        toastTitle.textContent = lm.name;
        toastDesc.textContent = lm.desc;
        toastEl.classList.add('show');
      });
      markersContainer.appendChild(btn);
      markerEls.push({ el: btn, worldPos: new THREE.Vector3(...lm.pos) });
    });
  }

  function update3DMarkers() {
    if (!camera || !markerEls.length) return;
    const w = wrap.clientWidth, h = wrap.clientHeight;
    const proj = new THREE.Vector3();
    for (const item of markerEls) {
      if (!showPins) {
        item.el.style.display = 'none';
        continue;
      }
      proj.copy(item.worldPos).project(camera);
      if (proj.z > 1 || proj.z < -1 || proj.x < -0.92 || proj.x > 0.92 || proj.y < -0.92 || proj.y > 0.92) {
        item.el.style.display = 'none';
      } else {
        const px = THREE.MathUtils.clamp((proj.x * 0.5 + 0.5) * w, 72, w - 72);
        const py = THREE.MathUtils.clamp((-proj.y * 0.5 + 0.5) * h, 68, h - 56);
        item.el.style.display = 'block';
        item.el.style.left = `${px}px`;
        item.el.style.top = `${py}px`;
      }
    }
  }

  function bootViewer() {
    if (initialized) return;
    initialized = true;
    loadBtn.style.display = 'none';
    progressTrack.style.display = 'block';
    statusEl.textContent = '初始化 WebGL 引擎与晨光天空...';

    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x8da4bb);
    scene.fog = new THREE.FogExp2(0xcbbca9, 0.00105);

    camera = new THREE.PerspectiveCamera(44, wrap.clientWidth / wrap.clientHeight, 0.5, 3200);
    camera.position.set(...PRESETS_3D[0].pos);

    renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.setSize(wrap.clientWidth, wrap.clientHeight);
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.08;
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    wrap.appendChild(renderer.domElement);

    controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.07;
    controls.maxPolarAngle = Math.PI * 0.495;
    controls.minDistance = 8;
    controls.maxDistance = 780;
    controls.target.set(...PRESETS_3D[0].target);
    controls.update();

    controls.addEventListener('start', () => {
      flyAnim = null;
      toastEl.classList.remove('show');
    });

    // Lighting matched to cinema.py (Low amber morning sun)
    keySun = new THREE.DirectionalLight(0xffb473, 3.2);
    // cinema.py sun dir (-0.89, 0.4, -0.247) in Blender -> light position in glTF Y-up: (+0.89, +0.247, +0.4)
    keySun.position.set(267, 74, 120);
    scene.add(keySun);

    hemiLight = new THREE.HemisphereLight(0xbad2ef, 0x6e5d4b, 1.05);
    scene.add(hemiLight);

    fillLight = new THREE.DirectionalLight(0x88b0dc, 0.65);
    fillLight.position.set(-180, 110, -140);
    scene.add(fillLight);

    // Load project's Kloppenheim morning skybox
    const pmrem = new THREE.PMREMGenerator(renderer);
    new THREE.TextureLoader().load('assets/sky_morning.jpg', (tex) => {
      tex.mapping = THREE.EquirectangularReflectionMapping;
      tex.colorSpace = THREE.SRGBColorSpace;
      morningSkyTex = tex;
      morningEnvTex = pmrem.fromEquirectangular(tex).texture;
      scene.background = morningSkyTex;
      scene.environment = morningEnvTex;
      pmrem.dispose();
    });

    // Load Draco-compressed GLB
    const dracoLoader = new DRACOLoader();
    dracoLoader.setDecoderPath('https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/libs/draco/gltf/');
    dracoLoader.setDecoderConfig({ type: 'wasm' });

    const gltfLoader = new GLTFLoader();
    gltfLoader.setDRACOLoader(dracoLoader);

    gltfLoader.load(
      'assets/models/Shanghai_1935_web.glb',
      (gltf) => {
        modelRoot = gltf.scene;
        modelRoot.traverse(obj => {
          if (obj.isMesh) {
            origMaterials.set(obj.uuid, obj.material);
            const mats = Array.isArray(obj.material) ? obj.material : [obj.material];
            mats.forEach(m => {
              if (!m) return;
              m.userData = m.userData || {};
              m.userData.baseEmissiveIntensity = m.emissiveIntensity ?? 1.0;
              if (m.name && m.name.includes('水')) {
                m.roughness = Math.min(m.roughness ?? 0.2, 0.18);
                m.metalness = Math.max(m.metalness ?? 0.2, 0.25);
              }
            });
          }
        });
        scene.add(modelRoot);
        setup3DMarkers();
        applyAtmosphere('morning');
        progressFill.style.width = '100%';
        statusEl.textContent = '场景加载完成';
        setTimeout(() => overlay.classList.add('hidden'), 260);
      },
      (xhr) => {
        if (xhr.lengthComputable) {
          const pct = Math.min(99, Math.round((xhr.loaded / xhr.total) * 100));
          const mb = (xhr.loaded / 1048576).toFixed(1);
          const totalMb = (xhr.total / 1048576).toFixed(1);
          progressFill.style.width = `${pct}%`;
          statusEl.textContent = `正在下载 3D 模型 ${mb} / ${totalMb} MB (${pct}%)`;
        } else {
          const mb = (xhr.loaded / 1048576).toFixed(1);
          statusEl.textContent = `正在加载 3D 模型 ${mb} MB...`;
        }
      },
      (err) => {
        console.error('GLB load error:', err);
        statusEl.textContent = '模型加载失败，请刷新页面或检查网络连接。';
        loadBtn.style.display = 'inline-flex';
        loadBtn.textContent = '重试加载 3D 模型';
        initialized = false;
      }
    );

    // Resize & visibility observers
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
    }, { threshold: 0.02 });
    io.observe(wrap);

    let frameTick = 0;
    function animate() {
      requestAnimationFrame(animate);
      if (!visible) return;

      if (flyAnim) {
        const t = Math.min(1, (performance.now() - flyAnim.startTime) / flyAnim.duration);
        const ease = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
        camera.position.lerpVectors(flyAnim.fromPos, flyAnim.toPos, ease);
        controls.target.lerpVectors(flyAnim.fromTarget, flyAnim.toTarget, ease);
        camera.fov = THREE.MathUtils.lerp(flyAnim.fromFov, flyAnim.toFov, ease);
        camera.updateProjectionMatrix();
        if (t >= 1) flyAnim = null;
      } else if (autoOrbit) {
        controls.autoRotate = true;
        controls.autoRotateSpeed = 0.55;
      } else {
        controls.autoRotate = false;
      }

      controls.update();
      renderer.render(scene, camera);
      update3DMarkers();

      if (++frameTick % 12 === 0) {
        const p = camera.position;
        telemetryEl.textContent = `CAM: (${Math.round(p.x)}, ${Math.round(p.y)}, ${Math.round(p.z)})`;
      }
    }
    animate();
  }

  // Controls bindings
  loadBtn.addEventListener('click', bootViewer);
  document.getElementById('heroStart3d').addEventListener('click', () => setTimeout(bootViewer, 350));
  document.getElementById('navJump3d').addEventListener('click', () => setTimeout(bootViewer, 350));

  // Auto-boot when scrolled into view so visitors immediately get live 3D without extra click
  const autoBootIO = new IntersectionObserver((entries) => {
    if (entries[0].isIntersecting) {
      bootViewer();
      autoBootIO.disconnect();
    }
  }, { rootMargin: '120px' });
  autoBootIO.observe(shell);

  presetBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      if (!initialized) bootViewer();
      const idx = Number(btn.dataset.preset);
      const p = PRESETS_3D[idx];
      if (!p) return;
      presetBtns.forEach(b => b.classList.toggle('active', b === btn));
      toastEl.classList.remove('show');
      startFlyTo(p.pos, p.target, p.fov, p.name);
    });
  });

  modeBtns.forEach(btn => {
    btn.addEventListener('click', () => applyAtmosphere(btn.dataset.mode));
  });

  pinsBtn.addEventListener('click', () => {
    showPins = !showPins;
    pinsBtn.classList.toggle('active', showPins);
    if (!showPins) toastEl.classList.remove('show');
  });

  orbitBtn.addEventListener('click', () => {
    autoOrbit = !autoOrbit;
    orbitBtn.classList.toggle('active', autoOrbit);
  });

  fullBtn.addEventListener('click', () => {
    if (!document.fullscreenElement) shell.requestFullscreen?.();
    else document.exitFullscreen?.();
  });
})();
