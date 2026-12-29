import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const $ = (selector) => document.querySelector(selector);
const loading = $('#loading');
const status = $('#load-status');
const progress = $('#progress');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
const modelBytes = 41843420;
let renderer, scene, camera, controls, model, bounds, center, radius;
let transition = null;
let lastFrame = 0;
let forceRender = true;
let loaded = false;
let noticeTimer;
const debug = { loaded: false, error: null };
window.__VILLA_DEBUG__ = debug;

function notice(message) {
  clearTimeout(noticeTimer);
  $('#notice').textContent = message;
  $('#notice').hidden = false;
  noticeTimer = setTimeout(() => { $('#notice').hidden = true; }, 4200);
}

function fail(error) {
  debug.error = String(error?.message || error);
  console.error('Villa viewer', error);
  status.textContent = loaded
    ? '三维显示已中断，请刷新页面重试。'
    : '暂时无法打开三维庭院，请检查网络并使用支持 WebGL 的浏览器。';
  $('#retry').hidden = false;
  loading.classList.remove('ready');
}
$('#retry').addEventListener('click', () => location.reload());

function setRotation(enabled) {
  if (!controls) return;
  controls.autoRotate = enabled;
  $('#rotate').setAttribute('aria-pressed', String(enabled));
  $('#rotate').setAttribute('aria-label', enabled ? '停止自动环绕' : '开始自动环绕');
}

function positionFor(view) {
  const aspect = innerWidth / innerHeight;
  const vertical = THREE.MathUtils.degToRad(camera.fov / 2);
  const limitingFov = Math.min(vertical, Math.atan(Math.tan(vertical) * aspect));
  const distance = radius / Math.sin(limitingFov) * 1.14;
  const directions = {
    front: new THREE.Vector3(1, 0.62, -0.95),
    rear: new THREE.Vector3(-1, 0.58, 1),
    aerial: new THREE.Vector3(0.48, 1.9, -0.55),
  };
  return center.clone().add(directions[view].normalize().multiplyScalar(distance));
}

function selectView(view, animate = true) {
  if (!loaded) return;
  setRotation(false);
  document.querySelectorAll('.view').forEach(button => {
    const selected = button.dataset.view === view;
    button.classList.toggle('active', selected);
    button.setAttribute('aria-pressed', String(selected));
  });
  const target = center.clone();
  const position = positionFor(view);
  if (animate && !reducedMotion) {
    transition = {
      start: performance.now(),
      fromPosition: camera.position.clone(),
      fromTarget: controls.target.clone(),
      position,
      target,
    };
  } else {
    transition = null;
    camera.position.copy(position);
    controls.target.copy(target);
    controls.update();
  }
  forceRender = true;
}

function resize() {
  if (!renderer) return;
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
  if (loaded) selectView('front', false);
  forceRender = true;
}

function frame(now) {
  requestAnimationFrame(frame);
  // Limit rendering on high refresh rate displays and pause while the page is hidden.
  if (document.hidden || now - lastFrame < 1000 / 45) return;
  lastFrame = now;
  if (transition) {
    const t = Math.min(1, (now - transition.start) / 1100);
    const eased = t * t * (3 - 2 * t);
    camera.position.lerpVectors(transition.fromPosition, transition.position, eased);
    controls.target.lerpVectors(transition.fromTarget, transition.target, eased);
    if (t === 1) transition = null;
    forceRender = true;
  }
  const moved = controls.update();
  if (forceRender || moved || controls.autoRotate) {
    renderer.render(scene, camera);
    forceRender = false;
    debug.calls = renderer.info.render.calls;
    debug.triangles = renderer.info.render.triangles;
  }
}

async function start() {
  renderer = new THREE.WebGLRenderer({ antialias: devicePixelRatio < 2, alpha: true, powerPreference: 'default' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, innerWidth < 700 ? 1.5 : 1.75));
  renderer.setSize(innerWidth, innerHeight);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.12;
  renderer.setClearColor(0x000000, 0);
  renderer.domElement.setAttribute('aria-label', '别墅三维模型');
  renderer.domElement.addEventListener('webglcontextlost', event => {
    event.preventDefault();
    fail(new Error('WebGL context lost'));
  });
  $('#scene').appendChild(renderer.domElement);
  scene = new THREE.Scene();
  camera = new THREE.PerspectiveCamera(38, innerWidth / innerHeight, 0.1, 1200);
  controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.08;
  controls.maxPolarAngle = Math.PI / 2 - 0.025;
  controls.autoRotateSpeed = 0.65;
  controls.screenSpacePanning = true;
  controls.addEventListener('start', () => {
    transition = null;
    setRotation(false);
    document.querySelectorAll('.view').forEach(button => {
      button.classList.remove('active');
      button.setAttribute('aria-pressed', 'false');
    });
  });
  const pmrem = new THREE.PMREMGenerator(renderer);
  const room = new RoomEnvironment();
  const environment = pmrem.fromScene(room, 0.04);
  scene.environment = environment.texture;
  room.dispose();
  pmrem.dispose();
  scene.add(new THREE.HemisphereLight(0xc8dcf0, 0x8a7867, 2.2));
  const sun = new THREE.DirectionalLight(0xffecd6, 3.2);
  sun.position.set(30, 45, -25);
  scene.add(sun);
  const fill = new THREE.DirectionalLight(0xd8e6ff, 1.0);
  fill.position.set(-25, 15, 25);
  scene.add(fill);

  const gltf = await new GLTFLoader().loadAsync('/secondfloor/Weile_12_2F.glb', event => {
    if (event.loaded) {
      // Fetch reports decoded bytes, while gzip responses may advertise compressed length.
      const percent = Math.min(98, Math.round(event.loaded / modelBytes * 100));
      progress.style.width = `${percent}%`;
      status.textContent = percent > 94 ? '正在布置砖石与松影…' : `正在加载三维庭院 ${percent}%`;
    } else {
      status.textContent = `正在加载三维庭院 ${(event.loaded / 1048576).toFixed(1)} MB`;
    }
  });
  model = gltf.scene;
  // Preserve the author's root transform and all original model geometry.
  scene.add(model);
  model.traverse(object => {
    if (!object.isMesh) return;
    const materials = Array.isArray(object.material) ? object.material : [object.material];
    materials.forEach(material => {
      material.envMapIntensity = material.metalness > 0.5 ? 0.85 : 0.45;
      if (material.transparent) material.depthWrite = false;
    });
  });
  bounds = new THREE.Box3().setFromObject(model);
  center = bounds.getCenter(new THREE.Vector3());
  radius = bounds.getBoundingSphere(new THREE.Sphere()).radius;
  controls.minDistance = Math.max(2, radius * 0.12);
  controls.maxDistance = radius * 12;
  camera.far = Math.max(1200, radius * 30);
  camera.updateProjectionMatrix();
  loaded = true;
  debug.loaded = true;
  debug.bounds = { min: bounds.min.toArray(), max: bounds.max.toArray() };
  selectView('front', false);
  renderer.render(scene, camera);
  progress.style.width = '100%';
  status.textContent = '庭院已就绪';
  requestAnimationFrame(() => loading.classList.add('ready'));
  requestAnimationFrame(frame);
}

document.querySelectorAll('[data-view]').forEach(button => {
  button.addEventListener('click', () => selectView(button.dataset.view));
});
$('#reset').addEventListener('click', () => selectView('front'));
$('#rotate').addEventListener('click', () => {
  if (!loaded) return;
  transition = null;
  setRotation(!controls.autoRotate);
});
if (!document.fullscreenEnabled) $('#fullscreen').hidden = true;
$('#fullscreen').addEventListener('click', async () => {
  try {
    if (document.fullscreenElement) await document.exitFullscreen();
    else await document.documentElement.requestFullscreen();
  } catch {
    notice('当前浏览器暂不支持全屏显示。');
  }
});
document.addEventListener('fullscreenchange', () => {
  $('#fullscreen').setAttribute('aria-label', document.fullscreenElement ? '退出全屏' : '进入全屏');
  $('#fullscreen span').textContent = document.fullscreenElement ? '退出' : '全屏';
});
window.addEventListener('resize', resize);
start().catch(fail);
