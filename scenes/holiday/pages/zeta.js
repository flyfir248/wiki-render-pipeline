// Tropical Storm Zeta: "The Storm That Wouldn't Die". On This Day Short for 30 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the forecast office, boats, ships, shark, clouds and people are stylised; no real person is shown.
// Facts (Wikipedia "Tropical Storm Zeta (2005)", read 7 Dec 2026): about a month after the 2005 Atlantic season officially ended, a low in the
//   central Atlantic became Tropical Depression 31 on 30 Dec 2005 (advisories from 1700 UTC) and Tropical Storm Zeta, the season's record 28th storm,
//   the first Atlantic storm named with the Greek letter zeta; peak winds 65 mph on 3 Jan 2006; crews in the 2005 Atlantic Rowing Race met heavy seas,
//   winds up to 50 mph and swells up to 12 ft; one Welsh boat was blown 25 mi off course and then met a 12 ft shark that battered the boat;
//   forecasters kept predicting weakening (Pasch: "Although it seems as if Zeta will never die... the forecast insists on it doing so");
//   it dissipated southeast of Bermuda on 7 Jan 2006, one of only two Atlantic tropical cyclones to span two calendar years (with Alice, 1954-55).
// Colour meaning: storm white/grey = Zeta; warm desk lamps = the forecasters; orange = the rowers; teal sea = calm, slate sea = storm.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// Z01 hook, MEDIUM (+6 deg, 48 deg FOV, slow push). Location: a hurricane forecast office in Miami at night, 30 Dec 2005.
//   Foreground: a coffee mug, a stack of printouts. Hero: a forecaster at a desk watching a swirl appear on a satellite screen. Midground: monitors,
//   a second desk, an office chair, a small Christmas tree, a calendar. Background: a wall of map screens, a clock, a window with palms. Atmosphere: the swirl turning, the clock ticking.
// Z02 the record, WIDE (+10 deg, 52 deg FOV, slow orbit). Location: high above the open Atlantic.
//   Foreground: a cloud bank near the camera. Hero: the storm's spiral of clouds. Midground: a cargo ship, rain shafts, small cloud cells, seabirds.
//   Background: the horizon, towering clouds, the sun. Atmosphere: the spiral turning, rain falling, waves.
// Z03 the rowers, MEDIUM (+4 deg, 50 deg FOV, slow push). Location: the Atlantic in heavy swell.
//   Foreground: a wave crest and spray. Hero: an ocean rowing boat with two rowers. Midground: big swells, a second rowing boat, a buoy, petrels.
//   Background: dark storm clouds, a cargo ship on the horizon. Atmosphere: the boat pitching, rain, waves.
// Z04 the shark, CLOSE (+2 deg, 44 deg FOV, slow push). Location: beside the rowing boat in rough water.
//   Foreground: none. Hero: a shark bumping the hull. Midground: the boat hull, a rower leaning over, an oar, a water bottle.
//   Background: swells and the grey sky. Atmosphere: the shark circling, the boat rocking, spray.
// Z05 forecast again, MEDIUM (+6 deg, 48 deg FOV, slow push). Location: the forecast office in January 2006.
//   Foreground: a pile of advisories, mugs. Hero: a forecaster at the track map. Midground: a colleague with head in hands, a printer, desks, a calendar
//   turned to January. Background: the map wall, the clock, the window. Atmosphere: the printer feeding paper, the swirl still turning.
// Z06 payoff, WIDE (+8 deg, 52 deg FOV, slow push). Location: the sea southeast of Bermuda at sunrise, 7 Jan 2006.
//   Foreground: low waves. Hero: the last ragged swirl of cloud breaking apart. Midground: a cargo ship, small clouds, seabirds, a sailing yacht.
//   Background: a distant island with a lighthouse, the sunrise, the horizon. Atmosphere: the clouds drifting apart, the sun rising, waves.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, walkPose, sitPose, prop, run, hero, atmo, bloom } from './wbt_kit.js';
import { aim, contrast, richSky, wideLight, ground } from './wbt_common.js';
import { folk, idlers, pick, vibrance, shadowBox } from './wbt_hol.js';
import { tex, planks, tiles, paneled, wallpaper, room, indoorLight, table, chair, papers, lampDesk } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { Z01: 'medium', Z02: 'wide', Z03: 'medium', Z04: 'close', Z05: 'medium', Z06: 'wide' }[S] || 'medium';
let update = () => {};
const sweep = [];
camera.near = 0.05; camera.far = 30000; camera.updateProjectionMatrix();

// ---------------------------------------------------------------- helpers
function line(a, b, r = 0.03, mat = M('#4A3A2A'), parent) { const d = b.clone().sub(a); const m = mesh(new THREE.CylinderGeometry(r, r, d.length(), 5), mat, 0, 0, 0, parent); m.position.copy(a).add(b).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); m.castShadow = false; return m; }
function screen(name, x, y, z, ry, w, h, draw, res = 256, parent) { const g = prop(name, x, z, ry, y, parent); const cv = document.createElement('canvas'); cv.width = res; cv.height = Math.round(res * h / w); const c = cv.getContext('2d'); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  mesh(box(w + 0.06, h + 0.06, 0.05), M('#2E3036', { metalness: 0.3 }), 0, 0, -0.03, g); const sc = mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, toneMapped: false }), 0, 0, 0.001, g); sc.castShadow = false;
  const up = (tt) => { draw(c, tt, cv.width, cv.height); t.needsUpdate = true; }; up(0); sweep.push(up); return g; }
// satellite view: blue sea, a white spiral turning (counter-clockwise), a faint grid
function satDraw(str = 1, label = 'GOES-12  IR  30 DEC 2005') { const dots = Array.from({ length: 140 }, () => [rnd(), rnd(), rnd()]); return (c, t, w, h) => { c.fillStyle = '#123A6A'; c.fillRect(0, 0, w, h);
  c.strokeStyle = 'rgba(160,200,240,0.25)'; c.lineWidth = 1; for (let x = 0; x < w; x += w / 8) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); } for (let y = 0; y < h; y += h / 6) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
  c.fillStyle = '#C8A870'; c.beginPath(); c.moveTo(0, h * 0.15); c.quadraticCurveTo(w * 0.12, h * 0.3, w * 0.06, h * 0.55); c.lineTo(0, h * 0.6); c.fill(); c.beginPath(); c.moveTo(w, h * 0.7); c.quadraticCurveTo(w * 0.9, h * 0.8, w * 0.94, h); c.lineTo(w, h); c.fill();
  for (const [a, b, s] of dots) { c.fillStyle = `rgba(255,255,255,${0.15 + 0.2 * s})`; c.beginPath(); c.arc(a * w, b * h, 2 + s * 5, 0, 7); c.fill(); }
  const cx = w * 0.55, cy = h * 0.5, rot = -t * 0.5; for (let arm = 0; arm < 3; arm++) for (let k = 0; k < 60; k++) { const u = k / 60, ang = rot + arm * 2.09 + u * 4.2, r = (0.02 + u * 0.34) * Math.min(w, h) * 1.2 * str;
    c.fillStyle = `rgba(255,255,255,${0.85 - u * 0.6})`; c.beginPath(); c.arc(cx + Math.cos(ang) * r, cy + Math.sin(ang) * r * 0.9, (1 - u) * h * 0.06 * str + 2, 0, 7); c.fill(); }
  c.fillStyle = '#FFFFFF'; c.beginPath(); c.arc(cx, cy, h * 0.07 * str, 0, 7); c.fill(); c.fillStyle = '#F2E28A'; c.font = `bold ${Math.round(h * 0.09)}px Arial`; c.fillText(label, w * 0.04, h * 0.1); }; }
// track map: an Atlantic sketch with a wandering track and the forecast cone
function trackDraw(head, sub, steps = 1) { return (c, t, w, h) => { c.fillStyle = '#1E4E7E'; c.fillRect(0, 0, w, h); c.fillStyle = '#C8B078'; c.beginPath(); c.moveTo(0, 0); c.lineTo(w * 0.22, 0); c.quadraticCurveTo(w * 0.16, h * 0.3, w * 0.26, h * 0.5); c.lineTo(w * 0.1, h); c.lineTo(0, h); c.fill();
  c.beginPath(); c.moveTo(w, h * 0.55); c.quadraticCurveTo(w * 0.88, h * 0.7, w * 0.92, h); c.lineTo(w, h); c.fill(); c.strokeStyle = 'rgba(255,255,255,0.18)'; for (let x = 0; x < w; x += w / 10) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); } for (let y = 0; y < h; y += h / 6) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
  c.fillStyle = '#F6F1E7'; c.beginPath(); c.arc(w * 0.33, h * 0.36, 4, 0, 7); c.fill(); c.font = `${Math.round(h * 0.06)}px Arial`; c.fillText('BERMUDA', w * 0.28, h * 0.3);
  const n = Math.floor(6 + steps * 10 * clamp(t / 7)); c.strokeStyle = '#FFD24A'; c.lineWidth = 3; c.beginPath(); for (let k = 0; k <= n; k++) { const x = w * (0.75 - k * 0.022), y = h * (0.62 - k * 0.012) + Math.sin(k * 0.9) * h * 0.03; k ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke();
  const ex = w * (0.75 - n * 0.022), ey = h * (0.62 - n * 0.012) + Math.sin(n * 0.9) * h * 0.03; c.fillStyle = 'rgba(255,255,255,0.28)'; c.beginPath(); c.moveTo(ex, ey); c.lineTo(ex - w * 0.22, ey - h * 0.2); c.lineTo(ex - w * 0.26, ey + h * 0.06); c.fill();
  c.fillStyle = '#FF6A4A'; c.beginPath(); c.arc(ex, ey, 7, 0, 7); c.fill(); c.fillStyle = '#F6F1E7'; c.font = `bold ${Math.round(h * 0.1)}px Arial`; c.fillText(head, w * 0.36, h * 0.88); c.font = `${Math.round(h * 0.065)}px Arial`; c.fillStyle = '#FFD24A'; c.fillText(sub, w * 0.36, h * 0.96); }; }
const calT = (month, days, start, mark) => canvasTex(128, 140, (c) => { c.fillStyle = '#F6F1E7'; c.fillRect(0, 0, 128, 140); c.fillStyle = '#B83A2E'; c.fillRect(0, 0, 128, 30); c.fillStyle = '#FFFFFF'; c.font = 'bold 16px Arial'; c.textAlign = 'center'; c.fillText(month, 64, 21);
  c.font = '11px Arial'; for (let d = 1; d <= days; d++) { const k = d - 1 + start, x = 10 + (k % 7) * 18, y = 46 + Math.floor(k / 7) * 18; c.fillStyle = '#2E3036'; c.fillText(String(d), x + 5, y); if (d === mark) { c.strokeStyle = '#B83A2E'; c.lineWidth = 2; c.beginPath(); c.arc(x + 5, y - 4, 8, 0, 7); c.stroke(); } } });
function clock(x, y, z, ry = 0) { const g = prop('wall clock', x, z, ry, y); mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.05, 24), M('#F6F1E7'), 0, 0, 0, g).rotation.x = Math.PI / 2; mesh(new THREE.TorusGeometry(0.28, 0.025, 6, 24), M('#2E3036'), 0, 0, 0, g);
  const hh = mesh(box(0.025, 0.15, 0.01), M('#2E3036'), 0, 0, 0.04, g), mh = mesh(box(0.018, 0.23, 0.01), M('#2E3036'), 0, 0, 0.045, g); hh.geometry.translate(0, 0.07, 0); mh.geometry.translate(0, 0.11, 0); hh.rotation.z = -2.9; atmo('the clock ticking'); sweep.push((t) => (mh.rotation.z = -0.4 - t * 0.12)); return g; }
function mug(parent, x, y, z, col) { const m = mesh(new THREE.CylinderGeometry(0.045, 0.04, 0.1, 10), M(col || pick(['#F6F1E7', '#B83A2E', '#2E5EA8', '#F2B53A'])), x, y + 0.05, z, parent); mesh(new THREE.TorusGeometry(0.03, 0.008, 5, 10), M('#F6F1E7'), x + 0.05, y + 0.05, z, parent); return m; }
function xmasTree(x, z) { const g = prop('small Christmas tree', x, z, 0); mesh(box(0.3, 0.3, 0.3), M('#B83A2E'), 0, 0.15, 0, g); for (let k = 0; k < 3; k++) mesh(new THREE.ConeGeometry(0.42 - k * 0.11, 0.5, 8), M('#2F7A4A'), 0, 0.5 + k * 0.3, 0, g);
  for (let i = 0; i < 14; i++) { const a = rnd() * 6.28, yy = 0.4 + rnd() * 0.8, r = (0.42 - (yy - 0.35) * 0.3); mesh(new THREE.SphereGeometry(0.035, 6, 5), E(pick(['#FFD24A', '#FF5A4A', '#6AC8FF', '#F6F1E7']), 1.2), Math.cos(a) * r, yy, Math.sin(a) * r, g); } mesh(new THREE.OctahedronGeometry(0.07), E('#FFD24A', 1.3), 0, 1.42, 0, g); return g; }
function desk(name, x, z, ry, o = {}) { const g = prop(name, x, z, ry); mesh(box(1.8, 0.05, 0.8), new THREE.MeshStandardMaterial({ map: planks('#B8A488', [2, 1]), roughness: 0.6 }), 0, 0.75, 0, g); for (const sx of [-0.85, 0.85]) mesh(box(0.05, 0.74, 0.72), M('#6E7078'), sx, 0.37, 0, g);
  const sats = []; for (let k = 0; k < (o.screens ?? 2); k++) { const s = screen('monitor', -0.45 + k * 0.9, 1.08, -0.22, 0, 0.62, 0.4, k === 0 ? satDraw(o.str ?? 0.6, o.label) : trackDraw('TD 31', 'ADVISORY 1', 0.3), 128, g); mesh(box(0.06, 0.25, 0.06), M('#2E3036'), 0, -0.3, -0.02, s); sats.push(s); }
  mesh(box(0.5, 0.02, 0.16), M('#2E3036'), 0, 0.785, 0.15, g); papers(g, 0.6, 0.78, 0.15, 4, 0.3); return g; }
function officeChair(name, x, z, ry) { const g = prop(name, x, z, ry); mesh(box(0.5, 0.08, 0.5), M('#2E3036'), 0, 0.46, 0, g); mesh(box(0.48, 0.6, 0.06), M('#2E3036'), 0, 0.8, -0.24, g); mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.4, 6), M('#8A8E96'), 0, 0.24, 0, g);
  for (let k = 0; k < 5; k++) { const a = k * 1.256; mesh(box(0.04, 0.04, 0.3), M('#8A8E96'), Math.sin(a) * 0.15, 0.04, Math.cos(a) * 0.15, g).rotation.y = a; } return g; }
const NHC_TOP = ['#F1EEE6', '#7A9AB8', '#C9B89A', '#5E7A98', '#E8D8B8'];
function forecaster(o = {}) { return folk({ top: o.top || pick(NHC_TOP), bottom: o.bottom || pick(['#4A4E58', '#3E4654', '#8C847A']), longHair: o.longHair ?? false, height: o.height || 1.74, ...o }); }
// the forecast office: room, window with palms at night, map wall. Returns nothing; the shot places its own people.
function office(o = {}) { indoorLight({ hemi: 1.7, sun: 1.3, exp: o.exp ?? 1.45, bg: '#16203A', sky: '#FFF2DC', ground: '#6E6A64', fill: 0.6 }); sun.position.set(2, 6, 5); vibrance(o.vib ?? 1.15); bloom.strength = 0.2; contrast(o.contrast ?? 0.6);
  M('#7A5A3A').color.set('#D8DCE0'); const paint = (col) => tex(128, 128, (c) => { c.fillStyle = col; c.fillRect(0, 0, 128, 128); for (let i = 0; i < 900; i++) { c.fillStyle = pick(['rgba(255,255,255,0.06)', 'rgba(0,0,0,0.05)']); c.fillRect(rnd() * 128, rnd() * 128, 2, 2); } }, [4, 2]);
  room(9, 10, 3.0, { wall: paint('#C8D4DA'), lower: paint('#3E6E8A'), floor: tiles('#8A9098', '#7A8088', [9, 10]), ceil: tiles('#E4E4E0', '#D0D0CC', [9, 10]), open: true });
  for (let k = -1; k <= 1; k++) screen('map screen', -1.2 + k * 1.7, 2.0, -4.94, 0, 1.6, 0.95, k === 0 ? satDraw(0.9, 'ATLANTIC  WIDE VIEW') : k < 0 ? trackDraw(o.mapHead || 'ZETA', o.mapSub || 'FORECAST: WEAKENING', 1) : satDraw(0.5, 'WATER VAPOUR'), 256);
  { const g = prop('banner and world clocks', 0, -4.95, 0, 2.75); mesh(new THREE.PlaneGeometry(4.6, 0.32), new THREE.MeshStandardMaterial({ map: canvasTex(460, 32, (c) => { c.fillStyle = '#1E3E6E'; c.fillRect(0, 0, 460, 32); c.fillStyle = '#F6F1E7'; c.font = 'bold 20px Arial'; c.fillText('TROPICAL ANALYSIS AND FORECAST', 60, 23); }) }), -0.8, 0, 0.01, g); }
  atmo('the swirl turning on the screens'); clock(2.4, 2.4, -4.95); { const g = prop('window to the night', 3.6, -4.96, 0, 1.6); mesh(box(1.2, 1.4, 0.06), M('#E8E6E0'), 0, 0, 0, g); mesh(new THREE.PlaneGeometry(1.1, 1.3), new THREE.MeshBasicMaterial({ map: canvasTex(128, 152, (c) => { const gr = c.createLinearGradient(0, 0, 0, 152); gr.addColorStop(0, '#1A2450'); gr.addColorStop(1, '#4A3A6A'); c.fillStyle = gr; c.fillRect(0, 0, 128, 152);
    for (let i = 0; i < 30; i++) { c.fillStyle = 'rgba(255,240,200,0.8)'; c.fillRect(rnd() * 128, rnd() * 70, 1, 1); } c.fillStyle = '#0E1428'; for (const px of [30, 90]) { c.fillRect(px, 70, 4, 82); for (let a = 0; a < 7; a++) { c.beginPath(); c.ellipse(px + 2 + Math.cos(a) * 14, 70 + Math.sin(a) * 5, 16, 4, a, 0, 7); c.fill(); } } c.fillStyle = '#FFD890'; for (let i = 0; i < 12; i++) c.fillRect(rnd() * 128, 120 + rnd() * 30, 3, 2); }), toneMapped: false }), 0, 0, 0.04, g); }
  const cal = prop('wall calendar', -3.6, -4.94, 0, 1.9); mesh(new THREE.PlaneGeometry(0.5, 0.55), new THREE.MeshStandardMaterial({ map: o.cal }), 0, 0, 0, cal);
  { const g = prop('filing cabinet', -4.1, -3.6, Math.PI / 2); mesh(box(0.8, 1.3, 0.6), M('#8A8E96', { metalness: 0.3 }), 0, 0.65, 0, g); for (let k = 0; k < 3; k++) mesh(box(0.6, 0.02, 0.02), M('#2E3036'), 0, 0.3 + k * 0.4, 0.31, g); }
  { const g = prop('whiteboard', 4.46, -2.6, -Math.PI / 2, 1.6); mesh(box(1.8, 1.1, 0.04), M('#F6F8FA'), 0, 0, 0, g); for (let k = 0; k < 6; k++) mesh(box(0.6 + rnd() * 0.8, 0.03, 0.01), M(pick(['#2E5EA8', '#B83A2E', '#2E3036'])), -0.4 + rnd() * 0.3, 0.4 - k * 0.14, 0.03, g); }
  { const g = prop('back desk row', -1.6, -3.9, 0); mesh(box(3.2, 0.05, 0.7), M('#B8A488'), 0, 0.75, 0, g); mesh(box(3.1, 0.72, 0.6), M('#6E7078'), 0, 0.36, 0, g); for (let k = 0; k < 3; k++) { mesh(box(0.55, 0.36, 0.04), M('#2E3036'), -1 + k, 1.05, -0.15, g); mesh(new THREE.PlaneGeometry(0.5, 0.31), E(pick(['#3A7ACA', '#2E8A9E', '#4A6ACA']), 1), -1 + k, 1.05, -0.125, g); } }
  { const g = prop('back desk row', 1.8, -3.9, 0); mesh(box(2.4, 0.05, 0.7), M('#B8A488'), 0, 0.75, 0, g); mesh(box(2.3, 0.72, 0.6), M('#6E7078'), 0, 0.36, 0, g); for (let k = 0; k < 2; k++) { mesh(box(0.55, 0.36, 0.04), M('#2E3036'), -0.5 + k, 1.05, -0.15, g); mesh(new THREE.PlaneGeometry(0.5, 0.31), E('#3A7ACA', 1), -0.5 + k, 1.05, -0.125, g); } }
  { const g = prop('ceiling lights', 0, 0, 0, 2.95); for (const [x, z] of [[-2, -3], [2, -3], [-2, 0.5], [2, 0.5]]) mesh(box(1.2, 0.03, 0.3), E('#FFF8E8', 1.2), x, 0, z, g).castShadow = false; } }

// --- ocean: a low-poly swell surface; H(x,z,t) is used to float boats
let AMP = 1.0; const WAVES = [[0.09, 0.0, 1.0, 1.1], [0.13, 0.9, 0.55, 1.5], [0.21, -0.7, 0.3, 2.1], [0.05, 0.3, 0.6, 0.7]];
const H = (x, z, t) => { let h = 0; for (const [k, a, amp, w] of WAVES) h += amp * AMP * Math.sin(k * (x * Math.cos(a) + z * Math.sin(a)) - w * t); return h; };
function swellSea(size, seg, cx, cz, col, foam = 0.5) { const g = new THREE.PlaneGeometry(size, size, seg, seg); g.rotateX(-Math.PI / 2); const pos = g.attributes.position; const base = Float32Array.from(pos.array);
  const t2 = tex(256, 256, (c) => { c.fillStyle = col; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 4200; i++) { c.fillStyle = pick([`rgba(255,255,255,${foam})`, 'rgba(10,30,50,0.35)', 'rgba(150,200,220,0.35)']); c.fillRect(rnd() * 256, rnd() * 256, 2 + rnd() * 7, 1); } }, [size / 7, size / 7]);
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: t2, roughness: 0.35, metalness: 0.06, flatShading: true })); m.position.set(cx, 0, cz); m.receiveShadow = true; world.add(m); atmo('waves rolling');
  sweep.push((t) => { for (let i = 0; i < pos.count; i++) pos.array[i * 3 + 1] = H(base[i * 3] + cx, base[i * 3 + 2] + cz, t); pos.needsUpdate = true; g.computeVertexNormals(); t2.offset.set(t * 0.002, t * 0.006); }); return m; }
function flat(y, col, size = 24000) { const m = mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshStandardMaterial({ map: tex(256, 256, (c) => { c.fillStyle = col; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 2600; i++) { c.fillStyle = pick(['rgba(255,255,255,0.3)', 'rgba(10,30,60,0.3)']); c.fillRect(rnd() * 256, rnd() * 256, 4 + rnd() * 14, 1); } }, [size / 30, size / 30]), roughness: 0.4 }), 0, y, 0); m.rotation.x = -Math.PI / 2; m.castShadow = false; return m; }
function float(g, x, z, t, k = 1) { const e = 3; const hb = H(x, z - e, t), hs = H(x, z + e, t), hc = H(x, z, t); g.position.y = (Math.max(hb, hs, hc) - 0.12) * k; g.rotation.x = Math.atan2(hs - hb, 2 * e) * -k; g.rotation.z = Math.atan2(H(x + 0.8, z, t) - H(x - 0.8, z, t), 1.6) * k; }
// a modern ocean rowing boat: white hull, cabins at both ends, two rowers on sliding seats
function rowBoat(name, col = '#F28A2E', rowers = 2) { const g = prop(name, 0, 0, 0); const r = new THREE.Group(); g.add(r); const hull = M('#F6F1E7');
  const hs = new THREE.Shape(); hs.moveTo(-0.85, 0); hs.lineTo(0.85, 0); hs.lineTo(0.65, -0.55); hs.lineTo(-0.65, -0.55); hs.closePath(); const hg = new THREE.ExtrudeGeometry(hs, { depth: 7, bevelEnabled: false }); hg.translate(0, 0.35, -3.5); mesh(hg, hull, 0, 0, 0, r);
  mesh(new THREE.ConeGeometry(0.78, 1.4, 4), hull, 0, 0.12, -4.1, r).rotation.set(-Math.PI / 2, Math.PI / 4, 0); mesh(box(1.72, 0.12, 7), M(col), 0, 0.32, 0, r);
  mesh(box(1.5, 0.05, 3.2), M('#C9B89A'), 0, 0.37, 0.2, r); const cab = (z, l, hgt) => { const c = mesh(box(1.5, hgt, l), hull, 0, 0.35 + hgt / 2, z, r); mesh(box(1.52, 0.1, l + 0.02), M(col), 0, 0.35 + hgt * 0.35, z, r); mesh(box(1.53, 0.05, l * 0.7), M('#2E3E5E'), 0, 0.35 + hgt * 0.55, z, r); for (const sx of [-0.77, 0.77]) { mesh(box(0.02, 0.3, 0.3), M('#5E8AB8'), sx, 0.35 + hgt * 0.68, z + l * 0.25, r); line(V(sx, 0.4 + hgt, z - l * 0.4), V(sx, 0.4 + hgt, z + l * 0.4), 0.015, M('#8A8E96'), r); } for (let k = 0; k < 4; k++) mesh(box(0.2, 0.06, 0.02), M(pick(['#F2B53A', '#B83A2E', '#2E8A9E'])), 0.77, 0.35 + hgt * 0.15, z - l * 0.3 + k * 0.25, r); mesh(box(1.3, 0.03, l * 0.8), M('#2E4E8A', { metalness: 0.3 }), 0, 0.36 + hgt, z, r); mesh(box(0.6, 0.3, 0.02), M('#5E8AB8'), 0, 0.35 + hgt * 0.6, z + (z > 0 ? -l / 2 - 0.01 : l / 2 + 0.01), r); return c; };
  cab(2.6, 1.8, 0.95); cab(-2.6, 1.6, 0.7); line(V(0, 1.3, 2.9), V(0, 2.6, 2.9), 0.02, M('#2E3036'), r); mesh(new THREE.SphereGeometry(0.06, 6, 5), M('#F28A2E'), 0, 2.6, 2.9, r);
  const ppl = [], oars = []; for (let k = 0; k < rowers; k++) { const p = folk({ top: col, bottom: '#2E3E5E', longHair: false, height: 1.75 }); r.add(p); p.position.set(0, 0.0, -0.6 + k * 1.3); p.rotation.y = 0; ppl.push(p);
    for (const s of [-1, 1]) { const o = new THREE.Group(); o.position.set(s * 0.82, 0.55, -0.6 + k * 1.3 - 0.4); r.add(o); mesh(new THREE.CylinderGeometry(0.025, 0.025, 2.9, 5), M('#2E3036'), s * 1.3, 0, 0, o).rotation.z = Math.PI / 2 + s * 0.25; mesh(box(0.06, 0.18, 0.5), M(col), s * 2.6, -0.32 * 1, 0, o); oars.push([o, s]); } }
  g.userData.rig = r; g.userData.rowers = ppl; g.userData.oars = oars; return g; }
function rowStroke(g, t, speed = 1.6) { const ph = t * speed; g.userData.rowers.forEach((p) => { sitPose(p, t); p.userData.body.rotation.x = 0.35 * Math.sin(ph); p.userData.arms.forEach((a) => (a.rotation.x = -1.3 + 0.5 * Math.sin(ph))); p.position.z = p.position.z * 0 + p.userData.z0 + 0.15 * Math.sin(ph); });
  g.userData.oars.forEach(([o, s]) => { o.rotation.y = s * 0.55 * Math.sin(ph); o.rotation.z = s * (-0.08 + 0.1 * Math.cos(ph)); }); }
function initRowers(g) { g.userData.rowers.forEach((p) => (p.userData.z0 = p.position.z)); }
function cargoShip(name, x, z, ry, s = 1, col = '#B83A2E') { const g = prop(name, x, z, ry); g.scale.setScalar(s); mesh(box(9, 4, 60), M('#2E3E5E'), 0, 1, 0, g); mesh(box(9.05, 1.2, 60.05), M(col), 0, -0.4, 0, g); mesh(new THREE.ConeGeometry(4.5, 10, 4), M('#2E3E5E'), 0, 1, 34, g).rotation.set(Math.PI / 2, Math.PI / 4, 0);
  for (let k = 0; k < 9; k++) for (let j = 0; j < 2; j++) mesh(box(8, 2.4, 5.6), M(pick(['#B65E48', '#2E8A9E', '#F2B53A', '#6E8496', '#2F7A4A', '#F6F1E7'])), 0, 4.2 + j * 2.4, 24 - k * 6.2, g); mesh(box(9, 8, 6), M('#F6F1E7'), 0, 7, -26, g); mesh(box(2, 4, 2), M('#B83A2E'), 0, 13, -27, g); return g; }
function yacht(name, x, z, ry, s = 1) { const g = prop(name, x, z, ry); g.scale.setScalar(s); mesh(box(2.4, 1, 10), M('#F6F1E7'), 0, 0.3, 0, g); mesh(new THREE.ConeGeometry(1.2, 2.4, 4), M('#F6F1E7'), 0, 0.3, 6, g).rotation.set(Math.PI / 2, Math.PI / 4, 0); line(V(0, 0.8, 1), V(0, 13, 1), 0.08, M('#8A8E96'), g);
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute([0, 1.4, 1, 0, 12.6, 1, 0, 1.4, -4], 3)); sg.computeVertexNormals(); mesh(sg, new THREE.MeshStandardMaterial({ color: C('#F6F1E7'), side: THREE.DoubleSide }), 0, 0, 0, g);
  const jg = new THREE.BufferGeometry(); jg.setAttribute('position', new THREE.Float32BufferAttribute([0, 1.2, 1.6, 0, 12, 1.2, 0, 1.2, 5.6], 3)); jg.computeVertexNormals(); mesh(jg, new THREE.MeshStandardMaterial({ color: C('#F2B53A'), side: THREE.DoubleSide }), 0, 0, 0, g); return g; }
function birds(n, cx, cy, cz, r, name = 'seabirds wheeling', s = 1) { const bs = []; for (let i = 0; i < n; i++) { const g = new THREE.Group(); world.add(g); const wm = M('#F6F1E7'); const wl = mesh(box(0.7 * s, 0.03, 0.18 * s), wm, -0.35 * s, 0, 0, g), wr = mesh(box(0.7 * s, 0.03, 0.18 * s), wm, 0.35 * s, 0, 0, g);
  mesh(box(0.12 * s, 0.1 * s, 0.4 * s), M('#E8E6E0'), 0, 0, 0, g); bs.push({ g, wl, wr, a: rnd() * 6.28, rr: r * (0.5 + rnd() * 0.5), h: cy + rnd() * r * 0.3, sp: 0.2 + rnd() * 0.2 }); } atmo(name);
  sweep.push((t) => bs.forEach((b) => { const a = b.a + t * b.sp; b.g.position.set(cx + Math.cos(a) * b.rr, b.h, cz + Math.sin(a) * b.rr); b.g.rotation.y = -a; const f = 0.4 * Math.sin(t * 6 + b.a); b.wl.rotation.z = f; b.wr.rotation.z = -f; })); return bs; }
// clouds: a puffy low-poly cluster
function puff(parent, x, y, z, r, col = '#F6F1E7') { const m = mesh(blob(r, 1, 0.22), M(col), x, y, z, parent); m.scale.y = 0.55; m.castShadow = false; return m; }
function cloudCell(name, x, y, z, s = 1, col) { const g = prop(name, x, z, rnd() * 6, y); g.scale.setScalar(s); for (let i = 0; i < 6; i++) puff(g, (rnd() - 0.5) * 14, rnd() * 4, (rnd() - 0.5) * 14, 5 + rnd() * 4, col); return g; }
function tower(name, x, z, s = 1, col = '#F6F1E7') { const g = prop(name, x, z, rnd() * 6, 0); g.scale.setScalar(s); for (let i = 0; i < 14; i++) { const u = i / 13; const p = puff(g, (rnd() - 0.5) * 16, 6 + u * 60, (rnd() - 0.5) * 16, 11 - u * 3, u > 0.6 ? '#FFFFFF' : col); p.scale.set(1, 0.85, 1); }
  for (let i = 0; i < 6; i++) { const p = puff(g, (rnd() - 0.5) * 46, 70 + rnd() * 4, (rnd() - 0.5) * 20, 10, '#FFFFFF'); p.scale.set(1.6, 0.35, 1.2); } return g; }
// the storm: spiral bands of cloud around a dense eye; rot() turns it counter-clockwise (seen from above)
function storm(name, x, z, R, o = {}) { const g = prop(name, x, z, 0, o.y ?? 30); const parts = []; const arms = o.arms ?? 4;
  for (let arm = 0; arm < arms; arm++) for (let k = 0; k < (o.n ?? 26); k++) { const u = k / (o.n ?? 26), ang = arm * 6.283 / arms + u * 4.6, r = R * (0.12 + u * 0.88); const p = puff(g, Math.cos(ang) * r, (1 - u) * R * 0.12 + rnd() * R * 0.03, Math.sin(ang) * r, R * (0.11 - u * 0.06) * (0.8 + rnd() * 0.4), pick(u > 0.6 ? ['#E8ECF0', '#C8D0DA', '#DDE3EA'] : ['#F6F8FA', '#DDE3EA', '#CAD2DC'])); parts.push({ p, ang, r, u }); }
  const eye = puff(g, 0, R * 0.14, 0, R * 0.16, '#FFFFFF'); eye.scale.y = 0.4; g.userData.parts = parts; atmo(o.atmo || 'the spiral turning'); return g; }
function rainShaft(name, x, z, h = 40, r = 6) { const g = prop(name, x, z, 0); const m = mesh(new THREE.CylinderGeometry(r * 0.7, r, h, 10, 1, true), new THREE.MeshBasicMaterial({ map: canvasTex(64, 64, (c) => { c.fillStyle = 'rgba(160,170,185,0.0)'; c.clearRect(0, 0, 64, 64); for (let i = 0; i < 90; i++) { c.fillStyle = 'rgba(200,210,225,0.55)'; c.fillRect(rnd() * 64, rnd() * 64, 1, 8); } }), transparent: true, depthWrite: false, side: THREE.DoubleSide }), 0, h / 2, 0, g); m.castShadow = false; return g; }
function rain(n, cx, cz, r, h, name = 'rain falling') { const geo = new THREE.BufferGeometry(); const pts = new Float32Array(n * 6); const seeds = []; for (let i = 0; i < n; i++) seeds.push([cx + (rnd() - 0.5) * r * 2, cz + (rnd() - 0.5) * r * 2, rnd() * h]); geo.setAttribute('position', new THREE.BufferAttribute(pts, 3));
  const ls = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color: C('#D8E0EA'), transparent: true, opacity: 0.55 })); world.add(ls); atmo(name);
  sweep.push((t) => { seeds.forEach(([x, z, y0], i) => { const y = h - ((y0 + t * 14) % h); pts.set([x, y, z, x - 0.15, y - 0.9, z], i * 6); }); geo.attributes.position.needsUpdate = true; }); return ls; }
function spray(n, name = 'spray flying') { const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.06, 0), M('#F6F8FA'), n); im.castShadow = false; world.add(im); const s = Array.from({ length: n }, () => [rnd() * 6.28, rnd(), rnd()]); const d = new THREE.Object3D(); atmo(name);
  return (t, at) => s.forEach(([a, r, ph], i) => { const u = (t * 0.9 + ph) % 1; d.position.set(at.x + Math.cos(a) * (0.5 + r * 2.2) * (0.4 + u), at.y + 0.3 + 2.2 * u - 3.2 * u * u, at.z + Math.sin(a) * (0.5 + r * 2.2) * (0.4 + u)); d.scale.setScalar(1 - u * 0.7); d.updateMatrix(); im.setMatrixAt(i, d.matrix); im.instanceMatrix.needsUpdate = true; }); }
function shark(name) { const g = prop(name, 0, 0, 0); const body = mesh(blob(0.5, 1, 0.06), M('#7E8E9E'), 0, 0, 0, g); body.scale.set(0.8, 0.75, 3.6); const belly = mesh(blob(0.45, 1, 0.05), M('#D8DCE0'), 0, -0.15, 0.1, g); belly.scale.set(0.75, 0.5, 3.2);
  const fin = new THREE.BufferGeometry(); fin.setAttribute('position', new THREE.Float32BufferAttribute([0, 0.25, 0.5, 0, 1.15, -0.25, 0, 0.25, -0.5], 3)); fin.computeVertexNormals(); mesh(fin, new THREE.MeshStandardMaterial({ color: C('#5E6E7E'), side: THREE.DoubleSide, flatShading: true }), 0, 0, 0.2, g);
  const tail = new THREE.Group(); tail.position.z = -1.7; g.add(tail); const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0.1, 0, 0.9, -0.7, 0, -0.5, -0.5], 3)); tg.computeVertexNormals(); mesh(tg, new THREE.MeshStandardMaterial({ color: C('#5E6E7E'), side: THREE.DoubleSide, flatShading: true }), 0, 0, 0, tail);
  for (const s of [-1, 1]) { const pf = mesh(box(0.9, 0.04, 0.35), M('#5E6E7E'), s * 0.6, -0.2, 0.5, g); pf.rotation.z = s * -0.4; pf.rotation.y = s * 0.3; } mesh(new THREE.SphereGeometry(0.05, 6, 5), M('#14161A'), 0.3, 0.1, 1.45, g); mesh(new THREE.SphereGeometry(0.05, 6, 5), M('#14161A'), -0.3, 0.1, 1.45, g);
  for (let k = 0; k < 4; k++) mesh(box(0.02, 0.22, 0.04), M('#4E5E6E'), 0.38, 0, 1.0 - k * 0.12, g); g.userData.tail = tail; return g; }
function buoy(name, x, z) { const g = prop(name, x, z, 0); mesh(new THREE.CylinderGeometry(0.5, 0.7, 1.2, 8), M('#F2B53A'), 0, 0.3, 0, g); line(V(0, 0.9, 0), V(0, 2.4, 0), 0.04, M('#2E3036'), g); mesh(new THREE.SphereGeometry(0.15, 8, 6), E('#FF5A4A', 1.2), 0, 2.5, 0, g); return g; }
function island(name, x, z, s = 1) { const g = prop(name, x, z, 0); g.scale.setScalar(s); const l = mesh(blob(30, 1, 0.25), M('#5E8A4A'), 0, -6, 0, g); l.scale.set(2.6, 0.35, 1); mesh(box(150, 1.2, 18), M('#E8D8B0'), 0, -0.4, 6, g);
  for (let i = 0; i < 26; i++) { const hx = (rnd() - 0.5) * 120, hz = (rnd() - 0.5) * 20; const hh = mesh(box(4, 3, 4), M(pick(['#F6F1E7', '#F4B38A', '#8AC8E0', '#F2D27A', '#F6F1E7'])), hx, 2 + rnd() * 3, hz, g); mesh(new THREE.ConeGeometry(3.2, 2, 4), M('#FFFFFF'), hx, 4.5 + hh.position.y - 2, hz, g).rotation.y = Math.PI / 4; }
  mesh(new THREE.CylinderGeometry(1.4, 2, 14, 8), M('#F6F1E7'), 70, 8, 0, g); mesh(new THREE.CylinderGeometry(1.6, 1.6, 2, 8), M('#B83A2E'), 70, 16, 0, g); return g; }

function dressing() {
  { const g = prop('water cooler', -1.7, -2.2, 0.3); mesh(box(0.4, 1.0, 0.4), M('#E8E6E0'), 0, 0.5, 0, g); mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.45, 10), M('#8AC8E8', { roughness: 0.2 }), 0, 1.23, 0, g); }
  { const g = prop('potted palm', -2.6, -1.0, 0); mesh(new THREE.CylinderGeometry(0.22, 0.17, 0.4, 8), M('#B65E48'), 0, 0.2, 0, g); for (let k = 0; k < 7; k++) { const l = mesh(box(0.08, 0.02, 0.7), M('#2F7A4A'), 0, 0.85, 0, g); l.position.set(Math.sin(k) * 0.25, 0.75 + k * 0.05, Math.cos(k) * 0.25); l.rotation.set(0.5, k * 0.9, 0); } line(V(0, 0.4, 0), V(0, 0.9, 0), 0.03, M('#6E4A2E'), g); }
  { const g = prop('shelf of binders', -4.3, -1.5, Math.PI / 2); mesh(box(1.6, 1.9, 0.35), M('#8A8E96'), 0, 0.95, 0, g); for (let r = 0; r < 4; r++) for (let k = 0; k < 10; k++) mesh(box(0.11, 0.36, 0.28), M(pick(['#B83A2E', '#2E5EA8', '#F2B53A', '#2F7A4A', '#F6F1E7'])), -0.7 + k * 0.155, 0.25 + r * 0.46, 0.02, g); }
  { const g = prop('coat stand with a raincoat', 2.9, -0.6, 0); line(V(0, 0, 0), V(0, 1.8, 0), 0.03, M('#2E3036'), g); const c = mesh(box(0.4, 0.9, 0.18), M('#F2B53A'), 0.1, 1.25, 0, g); c.rotation.z = 0.08; }
  { const g = prop('storm poster', -4.46, -3.3, Math.PI / 2, 1.8); mesh(new THREE.PlaneGeometry(1.4, 1.0), new THREE.MeshStandardMaterial({ map: canvasTex(140, 100, (c) => { c.fillStyle = '#F6F1E7'; c.fillRect(0, 0, 140, 100); c.fillStyle = '#B83A2E'; c.font = 'bold 12px Arial'; c.fillText('2005 ATLANTIC NAMES', 8, 16); c.font = '9px Arial'; c.fillStyle = '#2E3036';
    const n = ['Arlene', 'Bret', 'Cindy', 'Dennis', 'Emily', 'Franklin', 'Gert', 'Harvey', 'Irene', 'Jose', 'Katrina', 'Lee', 'Maria', 'Nate', 'Ophelia', 'Philippe', 'Rita', 'Stan', 'Tammy', 'Vince', 'Wilma', 'Alpha', 'Beta', 'Gamma', 'Delta', 'Epsilon', 'Zeta']; n.forEach((w, k) => c.fillText(w, 8 + Math.floor(k / 9) * 44, 30 + (k % 9) * 8)); }) }), 0, 0, 0, g); }
}
// ---------------------------------------------------------------- Z01: the swirl appears, 30 Dec 2005
if (S === 'Z01' || S === 'Z05') {
  const jan = S === 'Z05';
  office({ cal: jan ? calT('JANUARY 2006', 31, 0, 5) : calT('DECEMBER 2005', 31, 4, 30), mapHead: jan ? 'ZETA' : 'TD 31', mapSub: jan ? 'STILL A STORM. FORECAST: WEAKENING' : 'NEW DEPRESSION   30 DEC', exp: 1.5, vib: 1.3 });
  xmasTree(3.3, -3.2); { const g = prop('printer', 3.6, -1.6, -Math.PI / 2); mesh(box(0.7, 0.5, 0.6), M('#D8DCE0'), 0, 0.85, 0, g); mesh(box(0.6, 0.6, 0.5), M('#8A8E96'), 0, 0.3, 0, g); }
  if (!jan) {
    // near hero: the forecaster in profile at the desk; monitors face +z; the map wall is ~6 m behind
    const d1 = desk('forecast desk', 0.05, -0.25, 0, { str: 0.45, label: 'GOES-12  IR  30 DEC 2005' }); papers(d1, 0.3, 0.78, 0.25, 3, 0.2); mug(d1, -0.8, 0.775, 0.1, '#F2B53A');
    const fc = forecaster({ top: '#7A9AB8', hair: '#3B2A20' }); fc.position.set(0.2, 0, 0.5); fc.rotation.y = Math.PI; hero(fc); officeChair('chair', 0.2, 0.55, 0);
    { const g = prop('mug and printouts', 1.0, 1.05, 0.3); mesh(box(0.5, 0.72, 0.5), M('#6E7078'), 0, 0.36, 0, g); mug(g, 0.1, 0.72, 0.05, '#B83A2E'); papers(g, -0.1, 0.72, 0, 5, 0.1); }
    const d2 = desk('second desk', 1.6, -2.4, 0, { str: 0.6 }); officeChair('office chair', 1.6, -1.6, Math.PI); dressing();
    const col = forecaster({ top: '#C9B89A', longHair: true, hair: '#6E4A2E', height: 1.66 }); col.position.set(0.1, 0, -2.9); col.rotation.y = 0.3;
    update = (t, u, e) => { sweep.forEach((f) => f(t)); sitPose(fc, t, -1.0 * sm(3, 4.2, t)); fc.userData.body.rotation.x = 0.12 * sm(2, 4, t); fc.userData.arms.forEach((a, k) => (a.rotation.x = -1.1 + 0.05 * Math.sin(t * 9 + k * 2) * (1 - sm(2, 3, t))));
      standPose(col, t); col.userData.hd.rotation.y = 0.4 * sm(3, 5, t);
      camera.position.set(mix(1.0, 0.85, e), 1.4, mix(2.2, 1.9, e)); camera.lookAt(-0.5, 1.15, -3); camera.fov = 48; camera.updateProjectionMatrix(); };
  } else {
    // near hero: a tired forecaster with head in hands; a colleague points at the map wall behind
    const d1 = desk('forecast desk', -0.6, -0.9, 0.3, { str: 0.95, label: 'GOES-12  IR  05 JAN 2006' });
    const tired = forecaster({ top: '#E8D8B8', hair: '#6E6A64' }); tired.position.set(0.2, 0, 0.15); tired.rotation.y = 0.9; hero(tired); officeChair('chair', 0.2, 0.15, 0.9);
    const fc = forecaster({ top: '#5E7A98', hair: '#3B2A20', height: 1.78 }); fc.position.set(-1.4, 0, -4.2); fc.rotation.y = Math.PI * 0.8;
    const d2 = desk('second desk', 1.4, -2.4, 0, { str: 0.8 }); officeChair('office chair', 1.4, -1.6, Math.PI); dressing();
    { const g = prop('pile of advisories', 1.05, 1.0, 0.2); mesh(box(0.5, 0.72, 0.5), M('#6E7078'), 0, 0.36, 0, g); for (let k = 0; k < 4; k++) mug(g, -0.18 + k * 0.12, 0.72, 0.15 - (k % 2) * 0.1); for (let k = 0; k < 18; k++) mesh(box(0.22, 0.006, 0.3), M(pick(['#FFF8EA', '#F3E6C8'])), 0.05 + (rnd() - 0.5) * 0.04, 0.73 + k * 0.007, -0.08, g).rotation.y = (rnd() - 0.5) * 0.3; }
    { const g = prop('bin of crumpled forecasts', -0.5, -0.9, 0); mesh(new THREE.CylinderGeometry(0.18, 0.15, 0.4, 10), M('#5E6A78'), 0, 0.2, 0, g); for (let k = 0; k < 6; k++) mesh(new THREE.IcosahedronGeometry(0.06, 0), M('#FFF8EA'), (rnd() - 0.5) * 0.5, 0.03, (rnd() - 0.5) * 0.5 + (k < 3 ? 0 : 0.0), g); }
    const sheets = []; for (let k = 0; k < 4; k++) { const s = mesh(box(0.21, 0.004, 0.29), M('#FFF8EA'), 3.6, 1.11, -1.6, world); sheets.push(s); } atmo('the printer feeding paper');
    update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(fc, t); fc.userData.arms[1].rotation.x = -2.2 - 0.15 * Math.sin(t * 1.4); fc.userData.hd.rotation.y = 0.6 * sm(3, 4.5, t);
      sitPose(tired, t, 0); tired.userData.body.rotation.x = 0.45 + 0.04 * Math.sin(t * 0.8); tired.userData.arms.forEach((a) => (a.rotation.x = -1.35)); tired.userData.hd.rotation.x = 0.5;
      sheets.forEach((s, k) => { const v = clamp((t - k * 1.6) / 1.6); s.position.set(3.6 - 0.5 * v, 1.11 - 0.4 * v * v, -1.6 + 0.05 * k); s.rotation.z = 0.5 * v; });
      camera.position.set(mix(1.75, 1.6, e), 1.45, mix(2.1, 1.9, e)); camera.lookAt(-0.6, 1.15, -2.2); camera.fov = 48; camera.updateProjectionMatrix(); };
  }
}

// ---------------------------------------------------------------- Z02: the 28th storm, from high above
if (S === 'Z02') {
  richSky(['#2E62B0', '#6E9ED6', '#B8D2E6', '#E8E4D8'], 90); scene.fog = new THREE.Fog(C('#B8CCDC'), 4000, 18000); wideLight(); hemi.intensity = 1.5; sun.intensity = 2.8; sun.position.set(-40, 60, 30); renderer.toneMappingExposure = 1.0; contrast(0.55); vibrance(0.95); bloom.strength = 0.15;
  world.add(flat(0, '#3A7298')); atmo('waves rolling'); shadowBox(0, -1800, 2600, [-0.4, 1, 0.5], 6000);
  const st = storm('the storm spiral', 0, -750, 560, { y: 40, n: 32 }); hero(st); st.traverse((m) => { if (m.isMesh) m.castShadow = true; });
  { const g = prop('cloud bank near the camera', -120, 160, 0, 150); for (let i = 0; i < 7; i++) puff(g, (rnd() - 0.5) * 120, rnd() * 10, (rnd() - 0.5) * 60, 30 + rnd() * 16); }
  cargoShip('cargo ship', 120, -60, 0.7, 1.6); cargoShip('bulk carrier', -90, 40, 2.2, 1.5, '#2F7A4A'); birds(6, 30, 230, 120, 30, 'seabirds wheeling', 3);
  // midground: the storm's outer cells and rain, ships in its path (1000 to 3900 m from the camera)
  for (const [x, z] of [[-480, -420], [470, -520], [-300, -1250], [420, -1300], [0, -1500]]) rainShaft('rain shaft', x, z, 160, 30);
  for (const [x, z, s] of [[-560, -700, 2.6], [560, -820, 2.8], [-380, -1450, 3], [300, -1700, 3.2], [-700, -1100, 2.4], [700, -1200, 2.6]]) cloudCell('outer cloud cell', x, 70, z, s);
  cargoShip('tanker', -360, -900, -0.4, 2.2, '#2E5E8A');
  { const g = prop('a field of small trade-wind clouds', 0, -3200, 0, 0); for (let i = 0; i < 110; i++) { const p = puff(g, (rnd() - 0.5) * 7000, 50 + rnd() * 40, (rnd() - 0.5) * 3800, 25 + rnd() * 40, pick(['#F6F8FA', '#E8ECF0'])); p.castShadow = true; } }
  for (const [x, z, s] of [[-900, -2200, 5], [-200, -2500, 5.5], [600, -2300, 5], [1100, -2900, 6], [-600, -3000, 6], [200, -3300, 6.5]]) { cloudCell('far cloud cell', x, 60, z, s); rainShaft('rain under a cell', x + 40, z, 260, 60); }
  // background: towering clouds on the horizon, the low sun
  for (const [x, z, s] of [[-2200, -3700, 8], [900, -5800, 11], [-1300, -6200, 10], [-3200, -4600, 9], [-700, -4300, 9], [1200, -4000, 9], [2600, -3600, 7], [300, -4900, 10], [-1600, -5000, 9]]) tower('towering cloud', x, z, s);
  { const g = prop('the sun low on the horizon', -2400, -9000, 0, 900); mesh(new THREE.SphereGeometry(260, 16, 12), E('#FFE6B0', 1.15), 0, 0, 0, g).castShadow = false; }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); st.rotation.y = t * 0.06; const a = mix(0.18, -0.05, e); const r = 1250, cx = 0, cz = -700;
    camera.position.set(cx + Math.sin(a) * r, mix(560, 520, e), cz + Math.cos(a) * r); camera.lookAt(0, 0, -1000); camera.fov = 52; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- Z03: rowers in the swell
if (S === 'Z03' || S === 'Z04') {
  const sh = S === 'Z04'; AMP = sh ? 0.7 : 0.85;
  richSky(['#4A5E7A', '#7088A4', '#A8B8C8', '#D8D4C8'], 80); scene.fog = new THREE.Fog(C('#A8B4C2'), sh ? 40 : 60, sh ? 260 : 420); wideLight(); hemi.intensity = 1.7; sun.intensity = 2.0; sun.position.set(-20, 30, 25); renderer.toneMappingExposure = sh ? 1.3 : 1.15; contrast(0.55); vibrance(sh ? 0.85 : 1.0); bloom.strength = 0.12; shadowBox(0, 0, 30, [-0.5, 1, 0.7]);
  const shelf = (z0) => { const g = prop('dark storm clouds', 0, z0, 0, 0); for (let i = 0; i < 40; i++) puff(g, (rnd() - 0.5) * 420, 28 + rnd() * 18, (rnd() - 0.5) * 120, 14 + rnd() * 12, pick(['#6E7A8C', '#8A96A6', '#7A8698', '#A8B2C0'])); return g; };
  const SEA = swellSea(260, 130, 0, -60, '#3A6E84', sh ? 0.25 : 0.5);  world.add(flat(-1.6, '#2E6A86'));
  const B = rowBoat('ocean rowing boat', '#F28A2E'); initRowers(B); const BX = 0, BZ = 0; B.rotation.y = 0;
  const sp = spray(80);
  if (!sh) {
    hero(B);
    const B2 = rowBoat('second rowing boat', '#2E8A9E'); initRowers(B2); B2.position.set(-5, 0, -14); B2.rotation.y = 0.5;
    buoy('a buoy', -1.5, -10); birds(5, -2, 7, -10, 8, 'petrels gliding', 0.8); rain(500, 0, -5, 25, 22);
    { const g = prop('wave crest near the camera', 3.6, 5.4, 0.3, -0.6); for (let i = 0; i < 7; i++) { const p = puff(g, (i - 3) * 0.5, 0.3, rnd() * 0.4, 0.25 + rnd() * 0.15, '#E8F0F4'); p.scale.y = 0.3; } }
    for (const [x, z] of [[-4, -3], [3.5, -4], [-2, -6]]) { const g = prop('foam on a wave crest', x, z, rnd() * 3, -0.4); for (let i = 0; i < 6; i++) { const p = puff(g, (i - 2.5) * 0.6, 0.4, rnd() * 0.5, 0.35 + rnd() * 0.2, '#E8F0F4'); p.scale.y = 0.3; } }
    for (const [x, z] of [[1, -7], [-6, -9], [-2, -16], [-9, -19], [3, -12]]) { const g = prop('big swell', x, z, rnd(), -0.9); const m = mesh(blob(2.6, 1, 0.3), M('#3A7E98'), 0, 0, 0, g); m.scale.set(1.8, 0.35, 0.8); puff(g, 0, 1.4, 0, 1.6, '#E8F0F4').scale.y = 0.3; }
    cargoShip('cargo ship on the horizon', -60, -260, 1.2, 1.2); shelf(-260); shelf(-380);
    const crests = world.children.filter((g) => g.name === 'foam on a wave crest' || g.name === 'wave crest near the camera');
    update = (t, u, e) => { sweep.forEach((f) => f(t)); float(B, BX, BZ, t); crests.forEach((g) => (g.position.y = H(g.position.x, g.position.z, t) - 0.25)); rowStroke(B, t); float(B2, -5, -14, t); B2.position.x = -5; B2.position.z = -14; rowStroke(B2, t + 1); sp(t, V(0, H(0, 4, t), 4.2));
      camera.position.set(mix(5.5, 4.8, e), 2.4 + 0.3 * Math.sin(t * 0.8), mix(9.5, 8.4, e)); camera.lookAt(-1.0, 0.8, -0.5); camera.fov = 50; camera.updateProjectionMatrix(); };
  } else {
    const SH = shark('a twelve-foot shark'); hero(SH); atmo('the shark circling');
    const lean = B.userData.rowers[1]; const bottle = mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.28, 8), M('#2E8A9E'), 0.55, 0.52, 0.3, B.userData.rig);
    { const g = prop('loose oar', 0, 0, 0, 0, B.userData.rig); g.position.set(0.95, 0.45, -1.7); mesh(new THREE.CylinderGeometry(0.025, 0.025, 2.9, 5), M('#2E3036'), 0, 0, 0, g).rotation.x = Math.PI / 2; }
    shelf(-120); { const g = prop('lifebuoy ring', 2.4, -0.9, 0); mesh(new THREE.TorusGeometry(0.35, 0.1, 6, 14), M('#FF6A3A'), 0, 0, 0, g).rotation.x = Math.PI / 2; } { const g = prop('foam patches', 3.2, 1.8, 0); for (let i = 0; i < 9; i++) { const f = mesh(new THREE.CircleGeometry(0.12 + rnd() * 0.15, 7), new THREE.MeshBasicMaterial({ color: C('#DCE8EE'), transparent: true, opacity: 0.55 }), (rnd() - 0.5) * 3, 0, (rnd() - 0.5) * 3, g); f.rotation.x = -Math.PI / 2; } }
    const weed = []; for (const [x, z] of [[4.2, -1.8], [-1.2, -4.5], [3.0, 0.3], [1.9, 1.5], [3.8, -0.6], [2.0, -5.5]]) { const g = prop('a mat of sargassum weed', x, z, rnd() * 6); for (let i = 0; i < 14; i++) { const w = mesh(new THREE.IcosahedronGeometry(0.06 + rnd() * 0.06, 0), M(pick(['#B8902E', '#9A7A2A', '#C8A040'])), (rnd() - 0.5) * 1.6, 0, (rnd() - 0.5) * 1.0, g); w.scale.y = 0.4; } weed.push(g); }
    { const g = prop('drifting water bottle', 3.1, 0.7, 0.6); mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.28, 8), M('#2E8A9E'), 0, 0, 0, g).rotation.z = Math.PI / 2; }
    for (const [x, z] of [[-12, -22], [10, -26]]) { const g = prop('swell', x, z, rnd(), -0.6); const m = mesh(blob(4, 1, 0.3), M('#3A7E98'), 0, 0, 0, g); m.scale.set(1.8, 0.45, 0.8); }
    update = (t, u, e) => { sweep.forEach((f) => f(t)); const hit = Math.max(0, Math.sin(t * 1.1 - 1.2)) ** 6; float(B, 0, 0, t); B.rotation.z += 0.12 * hit; B.position.x = -0.15 * hit;
      B.userData.rowers.forEach((p) => { sitPose(p, t); p.position.z = p.userData.z0; }); lean.userData.body.rotation.z = -0.35; lean.userData.hd.rotation.y = -0.8; lean.userData.arms[0].rotation.x = -0.9; B.userData.oars.forEach(([o, s]) => (o.rotation.y = s * 0.6)); world.children.forEach((g) => { if (g.name === 'lifebuoy ring' || g.name === 'drifting water bottle' || g.name === 'foam patches' || g.name === 'a mat of sargassum weed') g.position.y = H(g.position.x, g.position.z, t) + 0.05; });
      const a = t * 0.9 + 0.6; const sz = -0.6 + 1.5 * Math.sin(t * 0.55), sx = 1.9 - 0.7 * hit; SH.position.set(sx, H(sx, sz, t) - 0.02 + 0.05 * Math.sin(t * 3), sz); SH.rotation.y = (Math.cos(t * 0.55) > 0 ? 0 : Math.PI) - 0.5 * hit * Math.sign(Math.cos(t * 0.55)); SH.userData.tail.rotation.y = 0.5 * Math.sin(t * 5); sp(t, V(1.0, H(1.0, sz, t) - 0.1, sz));
      camera.position.set(mix(6.0, 5.4, e), 2.9, mix(4.0, 3.6, e)); camera.lookAt(1.0, 0.35, -0.9); camera.fov = 44; camera.updateProjectionMatrix(); };
  }
}

// ---------------------------------------------------------------- Z06: the storm finally fades, 7 Jan 2006
if (S === 'Z06') {
  richSky(['#4E7EC8', '#8AB0DC', '#EAD4C0', '#F4B890'], 70); scene.fog = new THREE.Fog(C('#EED4C0'), 2500, 16000); wideLight(); hemi.intensity = 1.6; sun.intensity = 2.6; sun.position.set(-60, 30, -40); sun.color.set('#FFE2B8'); renderer.toneMappingExposure = 1.1; contrast(1.0); vibrance(0.85); bloom.strength = 0.18;
  world.add(flat(0, '#24708A')); atmo('waves rolling'); shadowBox(0, -900, 1800, [-0.6, 0.8, -0.4], 5000);
  const st = storm('the last ragged swirl', 0, -620, 380, { y: 40, n: 16, arms: 3, atmo: 'the clouds drifting apart' }); hero(st); st.traverse((m) => { if (m.isMesh) m.castShadow = true; });
  // foreground: a yacht and gulls below the camera
  yacht('a sailing yacht', 10, 0, 0.6, 3.5); yacht('a second yacht', -150, -80, 2.0, 3.2); birds(6, 20, 170, 180, 30, 'seabirds wheeling', 3);
  // midground (500 to 2100 m): ships, scattered small clouds
  cargoShip('cargo ship', -260, -380, -1.2, 2.2); cargoShip('tanker', 380, -900, 0.4, 2.4, '#2E5E8A'); cargoShip('far freighter', -520, -1700, 1.0, 2.6, '#2F7A4A'); cargoShip('far tanker', 260, -2200, -0.8, 2.6);
  { const g = prop('scattered small clouds', 0, -1300, 0, 0); for (let i = 0; i < 60; i++) { const p = puff(g, (rnd() - 0.5) * 3600, 50 + rnd() * 40, (rnd() - 0.5) * 1400, 22 + rnd() * 30, pick(['#F8EEE6', '#F6E2D4'])); p.castShadow = true; } }
  for (const [x, z, s] of [[-620, -500, 2.6], [600, -460, 2.4], [-420, -1100, 3], [500, -1300, 3.2], [-300, -1900, 3.4], [200, -1600, 3], [-700, -2400, 3.6], [450, -2700, 3.6]]) cloudCell('small cloud', x, 70, z, s, '#F8EEE6');
  // background: the island with a lighthouse, the sunrise, far cloud towers
  island('a distant island with a lighthouse', -500, -3300, 4); { const g = prop('the sunrise', -1800, -9000, 0, 500); mesh(new THREE.SphereGeometry(300, 16, 12), E('#FFE0A0', 1.2), 0, 0, 0, g).castShadow = false; }
  for (const [x, z, s] of [[1600, -4200, 8], [400, -5200, 9], [-900, -5000, 9], [700, -4600, 8], [-200, -6200, 10], [-2600, -4600, 8]]) tower('far cloud tower', x, z, s, '#F6E8E0');
  const p0 = st.userData.parts.map((q) => q.p.position.clone());
  update = (t, u, e) => { sweep.forEach((f) => f(t)); st.rotation.y = t * 0.05; st.userData.parts.forEach((q, i) => { const k = 1 + 0.4 * e * (0.5 + q.u); q.p.position.set(p0[i].x * k, p0[i].y, p0[i].z * k); q.p.scale.setScalar(1 - 0.4 * e * q.u); });
    camera.position.set(mix(120, 80, e), mix(420, 400, e), mix(560, 500, e)); camera.lookAt(-60, 0, -900); camera.fov = 52; camera.updateProjectionMatrix(); };
}

run(update);
