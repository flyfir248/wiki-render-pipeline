// The Christmas truce: "The Night the Guns Went Quiet". On This Day Short for 25 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the trenches, soldiers, uniforms and places are stylised.
// Facts (Wikipedia "Christmas truce", read 7 Dec 2026): 24-26 December 1914, mainly along the Western Front, about five months into the war;
//   roughly 100,000 British and German troops involved; Germans put candles on their trenches and on Christmas trees and sang carols, the British
//   answered with their own; small gifts exchanged (food, tobacco, alcohol, buttons, hats); artillery fell silent, burial parties recovered the dead;
//   football in no man's land in at least three or four places; a German order of 29 Dec 1914 forbade fraternisation as treason; far fewer truces in 1915.
// Colour meaning: candle gold = the truce; khaki = British; field grey = German; frost blue-white = winter and no man's land.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// T01 hook, CLOSE (+3 deg, 42 deg FOV, slow push). Location: the German parapet, Christmas Eve 1914, dusk.
//   Hero: a small Christmas tree with lit candles on the sandbags. Midground: sandbag piles, a rifle propped up, a spiked helmet, a lantern, a mess tin.
//   Background: no man's land, barbed wire, the British line, dusk sky. Atmosphere: candle flames flickering, frost drifting, breath.
// T02 the front, WIDE (+8 deg, 54 deg FOV, slow push). Location: the British parapet looking across no man's land.
//   Foreground: sandbags, a trench periscope, an ammunition crate. Hero: a British soldier climbing onto the parapet.
//   Midground: wire pickets, shell craters, tree stumps, a broken cart. Background: the German line with a row of lit trees, a ruined farm, poplars.
//   Atmosphere: candles flickering, frost drifting, soldiers peering.
// T03 handshake, MEDIUM (+6 deg, 48 deg FOV, slow arc). Location: no man's land, Christmas Day.
//   Foreground: a wire picket, a stump. Hero: a British and a German soldier shaking hands. Midground: other soldiers talking in groups,
//   craters, wire. Background: the German parapet with trees, the ruined farm, poplars. Atmosphere: soldiers walking over, breath, frost.
// T04 gifts, CLOSE (+2 deg, 40 deg FOV, slow push). Location: no man's land.
//   Hero: a tin of tobacco changing hands. Midground: the two soldiers, a bottle, a cap and a button held out. Background: soldiers, wire, the parapet.
//   Atmosphere: hands moving, breath, frost.
// T05 football, WIDE (+10 deg, 54 deg FOV, slow pan). Location: no man's land.
//   Foreground: a frozen puddle, a wire coil. Hero: the ball and the player kicking it. Midground: players running, caps as goalposts, spectators,
//   craters. Background: both parapets, the ruined farm, poplars. Atmosphere: players running, the ball bouncing, spectators cheering.
// T06 payoff, MEDIUM (+4 deg, 46 deg FOV, slow push). Location: a British trench, December 1915, snowing.
//   Foreground: a brazier. Hero: a sentry on the fire step. Midground: the posted order, sandbag walls, duckboards, a dugout door, a second sentry.
//   Background: the parapet edge, wire, sky. Atmosphere: snow falling, brazier smoke, the sentry's breath.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, walkPose, sitPose, prop, run, hero, atmo, bloom } from './wbt_kit.js';
import { aim, contrast, richSky, wideLight, ground } from './wbt_common.js';
import { folk, crowd, idlers, pick, vibrance, shadowBox, hills } from './wbt_hol.js';
import { tex, planks } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { T01: 'close', T02: 'wide', T03: 'medium', T04: 'close', T05: 'wide', T06: 'medium' }[S] || 'medium';
let update = () => {};
const sweep = [];
camera.near = 0.05; camera.far = 3000; camera.updateProjectionMatrix();
const KHAKI = '#8A7A4E', GREY = '#7A8274', CANDLE = '#FFD27A';
const ZG = 0, ZB = 70; // German parapet line, British parapet line

// ---------------------------------------------------------------- materials and pieces
const burlap = tex(64, 64, (c) => { c.fillStyle = '#B09A72'; c.fillRect(0, 0, 64, 64); for (let k = 0; k < 64; k += 2) { c.fillStyle = 'rgba(80,60,40,0.25)'; c.fillRect(k, 0, 1, 64); c.fillStyle = 'rgba(255,240,210,0.2)'; c.fillRect(0, k, 64, 1); } for (let i = 0; i < 80; i++) { c.fillStyle = pick(['rgba(60,45,30,0.35)', 'rgba(240,240,250,0.45)']); c.fillRect(rnd() * 64, rnd() * 64, 3, 2); } });
const bagM = new THREE.MeshStandardMaterial({ map: burlap, roughness: 0.95 });
function sandbags(name, x0, x1, z, h = 1.2, ry = 0, y0 = 0) { const g = prop(name, (x0 + x1) / 2, z, ry, y0); const n = Math.ceil((x1 - x0) / 0.62), rows = Math.round(h / 0.22);
  const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.6, 0.22, 0.36), bagM, n * rows); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(1, 1, 1); let k = 0;
  for (let r = 0; r < rows; r++) for (let i = 0; i < n; i++) { const x = -(x1 - x0) / 2 + i * 0.62 + (r % 2) * 0.31 + (rnd() - 0.5) * 0.05; q.setFromEuler(new THREE.Euler((rnd() - 0.5) * 0.1, (rnd() - 0.5) * 0.2, (rnd() - 0.5) * 0.1)); sc.set(1, 0.9 + rnd() * 0.2, 1); m4.compose(V(x, 0.11 + r * 0.21, (rnd() - 0.5) * 0.08 - r * 0.04), q, sc); im.setMatrixAt(k++, m4); }
  im.castShadow = im.receiveShadow = true; g.add(im); return g; }
function picket(name, x, z, ry = 0, w = 4) { const g = prop(name, x, z, ry); for (const sx of [-w / 2, 0, w / 2]) { const p = mesh(box(0.07, 1.3, 0.07), M('#7A6048'), sx, 0.6, 0, g); p.rotation.z = (rnd() - 0.5) * 0.25; }
  for (let r = 0; r < 4; r++) { const wire = mesh(new THREE.CylinderGeometry(0.008, 0.008, w + 0.2, 3), M('#3B3A38', { metalness: 0.5 }), 0, 0.25 + r * 0.3, 0, g); wire.rotation.z = Math.PI / 2 + (rnd() - 0.5) * 0.06; }
  for (let k = 0; k < 3; k++) { const coil = mesh(new THREE.TorusGeometry(0.35, 0.01, 3, 16), M('#3B3A38', { metalness: 0.5 }), -w / 2 + k * w / 2, 0.35, 0.2, g); coil.rotation.y = Math.PI / 2 + rnd(); } return g; }
function crater(name, x, z, r) { const g = prop(name, x, z, rnd() * 6); const m = mesh(new THREE.TorusGeometry(r, r * 0.22, 5, 18), M('#6E6656', { flatShading: true }), 0, 0, 0, g); m.rotation.x = -Math.PI / 2; m.scale.z = 0.4;
  const w = mesh(new THREE.CircleGeometry(r * 0.85, 18), M('#8FA6B8', { roughness: 0.15, metalness: 0.2 }), 0, -0.02, 0, g); w.rotation.x = -Math.PI / 2; return g; }
function stump(name, x, z, h = 2.5) { const g = prop(name, x, z, rnd() * 6); const t = mesh(new THREE.CylinderGeometry(0.18, 0.3, h, 7), M('#6E5844', { flatShading: true }), 0, h / 2, 0, g); t.rotation.z = (rnd() - 0.5) * 0.2;
  for (let k = 0; k < 2; k++) { const b = mesh(new THREE.CylinderGeometry(0.04, 0.08, 1.1, 5), M('#6E5844'), 0, h * (0.6 + k * 0.25), 0, g); b.rotation.z = (k ? 1 : -1) * 0.9; b.position.x = (k ? 0.35 : -0.35); } return g; }
function poplar(name, x, z, h = 14) { const g = prop(name, x, z, rnd() * 6); mesh(new THREE.CylinderGeometry(0.15, 0.25, h, 6), M('#5A4A3C'), 0, h / 2, 0, g); for (let k = 0; k < 6; k++) { const b = mesh(new THREE.CylinderGeometry(0.02, 0.04, 2.5, 4), M('#5A4A3C'), 0, h * 0.4 + k * h * 0.09, 0, g); b.rotation.set(0, k * 1.1, 0.5); } return g; }
function farm(name, x, z, ry = 0) { const g = prop(name, x, z, ry); const wallT = tex(64, 64, (c) => { c.fillStyle = '#B0705A'; c.fillRect(0, 0, 64, 64); c.fillStyle = 'rgba(60,30,20,0.4)'; for (let y = 0; y < 64; y += 6) for (let x2 = (y % 12) / 2; x2 < 64; x2 += 12) c.fillRect(x2, y, 11, 1); for (let i = 0; i < 60; i++) { c.fillStyle = 'rgba(240,240,240,0.35)'; c.fillRect(rnd() * 64, rnd() * 64, 3, 2); } }, [4, 2]);
  mesh(box(12, 5, 7), new THREE.MeshStandardMaterial({ map: wallT }), 0, 2.5, 0, g); const r = mesh(box(6, 0.3, 7.6), M('#5A4A42'), -3, 5.6, 0, g); r.rotation.z = 0.5; mesh(box(0.25, 3, 7), M('#3B2A20'), 3, 5.8, 0, g); for (let k = 0; k < 4; k++) mesh(box(0.25, 2.2, 0.25), M('#3B2A20'), 1 + k * 1.2, 5.6, -2 + k, g).rotation.z = 0.3 * k;
  for (const sx of [-4, 0, 4]) mesh(box(1.2, 1.4, 0.1), M('#2A2420'), sx, 2.4, 3.52, g); return g; }
const needleT = tex(64, 64, (c) => { c.fillStyle = '#FFFFFF'; c.fillRect(0, 0, 64, 64); for (let i = 0; i < 500; i++) { c.fillStyle = pick(['rgba(20,50,20,0.55)', 'rgba(200,240,200,0.5)', 'rgba(240,250,255,0.7)']); const x = rnd() * 64, y = rnd() * 64; c.fillRect(x, y, 1, 3 + rnd() * 3); } }, [3, 2]);
function xmasTree(name, x, y, z, s = 1) { const g = prop(name, x, z, rnd() * 6, y); g.scale.setScalar(s); mesh(new THREE.CylinderGeometry(0.03, 0.04, 0.2, 6), M('#5A3A22'), 0, 0.1, 0, g);
  for (let k = 0; k < 3; k++) mesh(new THREE.ConeGeometry(0.38 - k * 0.1, 0.4, 8), new THREE.MeshStandardMaterial({ map: needleT, color: C(['#4A8A54', '#5A9A60', '#3E7E4A'][k]), flatShading: true }), 0, 0.35 + k * 0.22, 0, g);
  const flames = []; for (let k = 0; k < 9; k++) { const a = k * 2.4, hh = 0.3 + (k % 3) * 0.22, rr = 0.3 - (k % 3) * 0.09; mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.05, 5), M('#F6F1E7'), Math.cos(a) * rr, hh, Math.sin(a) * rr, g); const f = mesh(new THREE.SphereGeometry(0.014, 6, 4), E(CANDLE, 2.0), Math.cos(a) * rr, hh + 0.04, Math.sin(a) * rr, g); f.scale.y = 1.6; f.castShadow = false; flames.push(f); }
  mesh(new THREE.OctahedronGeometry(0.05), E('#F2D23A', 0.8), 0, 1.02, 0, g); g.userData.flames = flames; return g; }
const treeFlicker = (trees) => { atmo('candle flames flickering'); return (t) => trees.forEach((tr, j) => tr.userData.flames.forEach((f, k) => { const s = 0.85 + 0.3 * Math.abs(Math.sin(t * 9 + k * 1.7 + j)); f.scale.set(s, 1.6 * s, s); })); };
function soldier(side, o = {}) { const brit = side === 'B'; const p = folk({ top: brit ? KHAKI : GREY, bottom: brit ? KHAKI : GREY, shoes: '#3B2A20', longHair: false, height: 1.72 + rnd() * 0.1, ...o }); const hd = p.userData.hd, hh = 0.265;
  if (brit) { mesh(new THREE.CylinderGeometry(hh * 0.52, hh * 0.5, hh * 0.2, 10), M('#7A6C44'), 0, hh * 0.44, 0, hd); mesh(box(hh * 0.7, hh * 0.04, hh * 0.4), M('#3B2A20'), 0, hh * 0.36, hh * 0.4, hd); }
  else if (o.spike) { mesh(new THREE.SphereGeometry(hh * 0.52, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), M('#8A8E80'), 0, hh * 0.3, 0, hd); mesh(new THREE.ConeGeometry(hh * 0.08, hh * 0.35, 6), M('#8A8E80'), 0, hh * 0.92, 0, hd); mesh(box(hh * 0.8, hh * 0.04, hh * 0.3), M('#1E2228'), 0, hh * 0.3, hh * 0.42, hd); }
  else { mesh(new THREE.CylinderGeometry(hh * 0.5, hh * 0.5, hh * 0.22, 10), M('#6E7666'), 0, hh * 0.44, 0, hd); mesh(new THREE.CylinderGeometry(hh * 0.505, hh * 0.505, hh * 0.07, 10), M('#B8312F'), 0, hh * 0.38, 0, hd); }
  mesh(box(0.3, 0.05, 0.22), M('#3B2A20'), 0, 0.02, 0, p.userData.body); for (let k = 0; k < 3; k++) mesh(new THREE.SphereGeometry(0.012, 5, 4), M(brit ? '#C9A040' : '#B9BEC4', { metalness: 0.6 }), 0, 0.12 + k * 0.1, 0.15, p.userData.body); return p; }
function front(CAM, TGT, o = {}) { richSky(['#5E78A8', '#8CA4CC', '#D8C0B4', '#F2D2B0'], 480); scene.fog = new THREE.Fog(C('#D8D4D4'), 60, 520); wideLight();
  hemi.intensity = 1.25; hemi.color.set('#CFDCF0'); hemi.groundColor.set('#8A8070'); sun.color.set('#FFD8A8'); sun.intensity = 2.4; sun.position.set(-40, 12, -10); renderer.toneMappingExposure = o.exp ?? 1.05; bloom.strength = 0.22; contrast(o.contrast ?? 0.55); vibrance(1.25);
  ground(tex(256, 256, (c) => { c.fillStyle = '#9A9686'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 9000; i++) { c.fillStyle = pick(['rgba(240,244,250,0.55)', 'rgba(90,80,62,0.45)', 'rgba(120,130,100,0.4)', 'rgba(70,60,48,0.4)']); c.fillRect(rnd() * 256, rnd() * 256, 1 + rnd() * 3, 1 + rnd() * 2); } c.strokeStyle = 'rgba(70,60,50,0.4)'; c.lineWidth = 2; for (let i = 0; i < 40; i++) { const x = rnd() * 256, y = rnd() * 256; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (rnd() - 0.5) * 40, y + (rnd() - 0.5) * 20); c.stroke(); } }, [90, 90]), 1200, 1200, 0, 35);
  shadowBox(TGT.x, TGT.z, 40, [-0.8, 0.5, -0.2]); const at = aim(CAM, TGT);
  // both lines: German at ZG, British at ZB
  for (let k = -6; k <= 6; k++) { sandbags(k === 0 ? 'German parapet' : 'German parapet section', k * 12 - 6, k * 12 + 6, ZG + (k % 2) * 1.2, 1.3, 0); sandbags(k === 0 ? 'British parapet' : 'British parapet section', k * 12 - 6, k * 12 + 6, ZB + (k % 2) * 1.0, 1.1, Math.PI); }
  const trees = []; if (o.trees !== false) for (let k = -5; k <= 5; k++) trees.push(xmasTree(k === 0 ? 'Christmas tree on the German line' : 'Christmas tree on the German line', k * 9 + (rnd() - 0.5) * 3, 1.3, ZG + (k % 2) * 1.2 + 0.1, 1.4));
  const clear = (x, z) => o.clear && x > o.clear[0] && x < o.clear[1] && z > o.clear[2] && z < o.clear[3];
  for (let i = 0; i < 26; i++) { const x = (rnd() - 0.5) * 140, z = 12 + rnd() * 48; if (clear(x, z)) continue; picket('barbed wire', x, z, (rnd() - 0.5) * 0.3, 3 + rnd() * 2); }
  for (let i = 0; i < 16; i++) { const x = (rnd() - 0.5) * 120, z = 10 + rnd() * 52; if (!clear(x, z)) crater('shell crater', x, z, 1.2 + rnd() * 2.5); }
  for (let i = 0; i < 10; i++) { const x = (rnd() - 0.5) * 150, z = 6 + rnd() * 60; if (!clear(x, z)) stump('shattered tree', x, z, 1.5 + rnd() * 3); }
  farm('ruined farm', -40, -40, 0.3); farm('second ruined farm', 60, -70, -0.4); for (let i = 0; i < 9; i++) poplar('poplar', -80 + i * 22 + rnd() * 5, -30 - rnd() * 30, 12 + rnd() * 5);
  hills(0, -700, 300, 8, ['#8C9480', '#9AA08A', '#A8AA94'], 'low hills');
  const frost = []; for (let i = 0; i < 160; i++) { const m = mesh(new THREE.IcosahedronGeometry(0.02, 0), new THREE.MeshBasicMaterial({ color: '#F6F9FF' }), 0, -9, 0); m.castShadow = false; frost.push({ m, a: rnd(), b: rnd(), c: rnd() }); } atmo('frost drifting');
  sweep.push((t) => frost.forEach((f) => { const y = (f.b * 6 - t * 0.25) % 6; f.m.position.set(TGT.x + (f.a - 0.5) * 16 + Math.sin(t * 0.5 + f.c * 6) * 0.4, (y + 6) % 6, TGT.z + (f.c - 0.5) * 16 + (CAM.z - TGT.z) * 0.3); }));
  sweep.push(treeFlicker(trees)); return { at, trees }; }

// small props
function rifle(name, x, y, z, ry = 0, lean = 0.3) { const g = prop(name, x, z, ry, y); const r = new THREE.Group(); r.rotation.z = lean; g.add(r); mesh(box(0.05, 1.1, 0.04), M('#6E4A2E'), 0, 0.55, 0, r); mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.5, 5), M('#2A2E34', { metalness: 0.6 }), 0, 1.3, 0, r); mesh(box(0.06, 0.08, 0.05), M('#2A2E34'), 0, 0.85, 0.02, r); return g; }
function spikeHelmet(name, x, y, z) { const g = prop(name, x, z, rnd() * 6, y); mesh(new THREE.SphereGeometry(0.14, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), M('#5A4A3C', { roughness: 0.4 }), 0, 0, 0, g); mesh(new THREE.ConeGeometry(0.02, 0.1, 6), M('#C9A040', { metalness: 0.6 }), 0, 0.18, 0, g); mesh(box(0.3, 0.012, 0.24), M('#3B2A20'), 0, 0.01, 0.02, g); return g; }
function lantern(name, x, y, z) { const g = prop(name, x, z, 0, y); mesh(box(0.12, 0.02, 0.12), M('#2A2E34'), 0, 0, 0, g); mesh(box(0.1, 0.16, 0.1), M('#FFE2A0', { transparent: true, opacity: 0.6 }), 0, 0.09, 0, g); mesh(new THREE.SphereGeometry(0.025, 6, 4), E(CANDLE, 1.6), 0, 0.09, 0, g); mesh(new THREE.ConeGeometry(0.08, 0.06, 4), M('#2A2E34'), 0, 0.2, 0, g); return g; }
function messTin(name, x, y, z) { const g = prop(name, x, z, rnd() * 6, y); mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.07, 12), M('#8C949C', { metalness: 0.6, roughness: 0.4 }), 0, 0.035, 0, g); mesh(box(0.14, 0.01, 0.02), M('#6E747A'), 0.1, 0.06, 0, g); return g; }
function tin(name) { const g = prop(name, 0, 0); mesh(box(0.12, 0.03, 0.08), M('#B8312F', { metalness: 0.5, roughness: 0.35 }), 0, 0, 0, g); mesh(box(0.08, 0.002, 0.05), M('#F2D23A'), 0, 0.016, 0, g); return g; }
function bottle(name) { const g = prop(name, 0, 0); mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.2, 10), M('#2F6A3A', { roughness: 0.2, transparent: true, opacity: 0.85 }), 0, 0, 0, g); mesh(new THREE.CylinderGeometry(0.012, 0.02, 0.07, 8), M('#2F6A3A'), 0, 0.13, 0, g); mesh(box(0.05, 0.06, 0.001), M('#F3EAD2'), 0, 0, 0.036, g); return g; }
const breath = (name, heads) => { const pf = []; heads.forEach((h, j) => { for (let i = 0; i < 5; i++) { const m = mesh(blob(0.05, 1, 0.3), M('#F6F9FF', { transparent: true, opacity: 0.4 }), 0, -9, 0); m.castShadow = false; pf.push({ m, h, k: i / 5 + j * 0.13 }); } }); atmo(name);
  return (t) => pf.forEach((p) => { const a = (t * 0.6 + p.k) % 1; const hp = V(0, 0.02, 0.14); p.h.localToWorld(hp); p.m.position.copy(hp).add(V(0, a * 0.15, 0)); p.m.scale.setScalar(0.6 + a * 2); p.m.material.opacity = 0.35 * (1 - a); }); };
const heads = (ps) => ps.map((p) => p.userData.hd);

// ================================================================= shots
if (S === 'T01') {
  const CAM = V(0.6, 1.9, -1.95), TGT = V(0, 1.5, 70);
  front(CAM, TGT, { trees: false, exp: 1.55 });
  const tr = xmasTree('the candle-lit tree', 0, 1.27, 0.05, 0.75); hero(tr); sweep.push(treeFlicker([tr]));
  const far = []; for (const x of [-9, 8, 17, -18]) far.push(xmasTree('Christmas tree further along', x, 1.3, (x % 2 ? 1.2 : 0) + 0.1, 1.4)); sweep.push(treeFlicker(far));
  rifle('rifle propped on the sandbags', -0.32, 0.9, -0.15, 0, 0.35); spikeHelmet('spiked helmet', 0.28, 1.27, 0.02); lantern('lantern', -0.2, 1.27, 0.12); messTin('mess tin', 0.12, 1.27, -0.12);
  sandbags('sandbag pile', -0.6, 0.6, -0.4, 0.45); { const g = prop('ration box', -0.55, 0.3, 0.3, 1.27); mesh(box(0.3, 0.15, 0.2), new THREE.MeshStandardMaterial({ map: planks('#8A6034', [1, 1]) }), 0, 0.075, 0, g); }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); camera.position.set(mix(CAM.x, 0.45, e), mix(CAM.y, 1.82, e), mix(CAM.z, -1.6, e)); camera.lookAt(0, 1.55, 0.8); camera.fov = 42; camera.updateProjectionMatrix(); };
}

if (S === 'T02') {
  const CAM = V(2.6, 2.1, ZB + 3.5), TGT = V(-3, 1.4, ZB - 4);
  const { at } = front(CAM, TGT, { exp: 1.35 });
  const tommy = soldier('B'); hero(tommy); tommy.position.set(-0.1, 1.05, ZB - 0.2); tommy.rotation.y = Math.PI;
  const peer = []; for (const x of [3.0, -4.6, 5.5]) { const p = soldier('B'); p.position.set(x, 0, ZB + 0.5); p.rotation.y = Math.PI; peer.push(p); } atmo('soldiers peering');

  { const [x, z] = at(2.9, -0.5); const g = prop('ammunition crate stack', x, z, 0.3); for (let k = 0; k < 3; k++) { mesh(box(0.7, 0.35, 0.4), new THREE.MeshStandardMaterial({ map: planks('#8A6034', [1, 1]) }), 0, 0.18 + k * 0.36, 0, g).rotation.y = k * 0.2; mesh(box(0.3, 0.1, 0.001), M('#F6F1E7'), 0, 0.2 + k * 0.36, 0.201, g); } }
  { const [x, z] = at(2.8, 0.5); sandbags('firestep sandbags', x - 0.5, x + 0.5, z, 0.9, 0.6); }
  for (const [d, f] of [[6, -0.4], [8.5, 0.5], [11, -0.1]]) { const [x, z] = at(d, f); picket('wire in front of the British line', x, z, (rnd() - 0.5) * 0.4, 3); }
  for (const [d, f] of [[7, 0.7], [12, -0.5]]) { const [x, z] = at(d, f); stump('shattered stump', x, z, 1.8); }
  { const [x, z] = at(10, -0.7); const g = prop('broken cart', x, z, 0.7); mesh(box(1.4, 0.5, 2.4), new THREE.MeshStandardMaterial({ map: planks('#6E4A2E', [1, 1]) }), 0, 0.6, 0, g).rotation.z = 0.25; mesh(new THREE.TorusGeometry(0.5, 0.05, 5, 12), M('#3B2A20'), 0.8, 0.5, 0.5, g).rotation.y = Math.PI / 2; }
  { const [x, z] = at(12.5, 0.3); crater('shell hole', x, z, 1.6); }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const k = sm(0.5, 4, t); tommy.position.y = mix(0.4, 1.05, k); standPose(tommy, t); tommy.userData.arms[1].rotation.x = mix(-0.4, -2.8, sm(3.5, 5, t)); tommy.userData.arms[1].rotation.z = 0.2 * Math.sin(t * 5) * sm(4, 5, t);
    peer.forEach((p, j) => { standPose(p, t + j); p.userData.hd.rotation.y = 0.3 * Math.sin(t * 0.5 + j); });
    camera.position.set(CAM.x, mix(CAM.y, CAM.y + 0.1, e), mix(CAM.z, CAM.z - 0.4, e)); camera.lookAt(TGT.x, TGT.y, TGT.z); camera.fov = 54; camera.updateProjectionMatrix(); };
}

if (S === 'T03' || S === 'T04') {
  const close = S === 'T04';
  const CAM = close ? V(-2.0, 1.75, 37.9) : V(-3.6, 1.7, 41.5), TGT = V(0, 1.2, 35);
  const { at } = front(CAM, TGT, { clear: [-12, 12, 26, 49], exp: 1.4 });
  const tom = soldier('B'), fritz = soldier('G', { spike: !close }); tom.position.set(0.36, 0, 35); tom.rotation.y = -Math.PI / 2; fritz.position.set(-0.36, 0, 35.05); fritz.rotation.y = Math.PI / 2;
  const groups = []; for (const [d, f, n] of [[10, -0.55, 3], [14, 0.5, 2], [18, -0.15, 3], [22, 0.75, 2]]) { const [x, z] = at(d, f); for (let k = 0; k < n; k++) { const p = soldier(k % 2 ? 'G' : 'B'); p.position.set(x + (k - n / 2) * 0.7, 0, z + (k % 2) * 0.6); p.rotation.y = (k % 2 ? 1 : -1) * Math.PI / 2 + (rnd() - 0.5); groups.push(p); } }
  sweep.push(crowd([[-8, 43, -4, 37], [8, 28, 4, 32], [-8, 28, -3, 33]], 1, 'soldiers walking over', { top: KHAKI, bottom: KHAKI, longHair: false }));
  const gift = tin('tin of tobacco'), bot = bottle('bottle of schnapps'); const cap = prop('cap held out', 0, 0); mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.06, 10), M('#6E7666'), 0, 0, 0, cap); mesh(new THREE.CylinderGeometry(0.132, 0.132, 0.02, 10), M('#B8312F'), 0, -0.01, 0, cap);
  if (close) { hero(gift); const [x, z] = at(4.2, -0.35); const p = soldier('B'); p.position.set(x, 0, z); p.rotation.y = 2.4; groups.push(p); }
  else { hero(tom); { const [x, z] = at(3.4, 0.95); picket('wire picket', x, z, 0.4, 1.5); } { const [x, z] = at(4.0, -0.9); picket('second wire picket', x, z, -0.3, 1.5); } }
  sweep.push(breath('breath in the cold', heads([tom, fritz])));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(tom, t); standPose(fritz, t + 1); groups.forEach((p, j) => { standPose(p, t + j); p.userData.hd.rotation.y = 0.4 * Math.sin(t * 0.7 + j); });
    const shake = 0.06 * Math.sin(t * 7) * (close ? 0 : 1);
    if (close) { tom.userData.arms[0].rotation.x = -1.0; fritz.userData.arms[1].rotation.x = mix(-0.9, -1.15, sm(1, 4, t)); fritz.userData.arms[0].rotation.x = -0.8; tom.userData.arms[1].rotation.x = -0.7;
      const k = sm(1.5, 4.5, t); gift.position.set(mix(0.12, -0.1, k), 1.02 + 0.03 * Math.sin(t * 2), 35.2); gift.rotation.set(0, 0.3, 0.1 * Math.sin(t)); bot.position.set(mix(-0.12, 0.08, k), 1.05, 34.85); bot.rotation.set(0, 0, 0.3);
      cap.position.set(-0.25, 1.15, 34.75); cap.rotation.set(0.6, 0, 0.3); tom.userData.hd.rotation.x = 0.35; fritz.userData.hd.rotation.x = 0.3; }
    else { tom.userData.arms[0].rotation.x = -1.1 + shake; fritz.userData.arms[1].rotation.x = -1.1 + shake; gift.position.set(-0.6, 0.93, 35.15); gift.rotation.set(0, 0, 0); bot.position.set(-0.55, 0.95, 34.9); cap.position.set(0.5, 0.95, 34.9); }
    if (close) { camera.position.set(mix(CAM.x, -1.7, e), mix(CAM.y, 1.65, e), mix(CAM.z, 37.4, e)); camera.lookAt(0, 1.15, 35); camera.fov = 40; }
    else { const a = D(mix(-28, -20, e)); camera.position.set(Math.sin(a) * 6.6, 1.7, 35 + Math.cos(a) * 6.6); camera.lookAt(0, 1.35, 35); camera.fov = 48; }
    camera.updateProjectionMatrix(); };
}

if (S === 'T05') {
  const CAM = V(-15, 3.2, 47), TGT = V(0, 0.8, 34);
  const { at } = front(CAM, TGT, { clear: [-14, 14, 25, 50], exp: 1.0, contrast: 0.78 });
  const ball = prop('the football', 0, 35, 0, 0.12); mesh(new THREE.IcosahedronGeometry(0.12, 1), new THREE.MeshStandardMaterial({ map: canvasTex(64, 32, (c) => { c.fillStyle = '#8A5A34'; c.fillRect(0, 0, 64, 32); c.fillStyle = 'rgba(40,20,10,0.6)'; for (let x = 0; x < 64; x += 16) c.fillRect(x, 0, 2, 32); c.fillRect(0, 15, 64, 2); }), flatShading: true }), 0, 0, 0, ball); hero(ball);
  const players = []; const lanes = [[-8, 31, 8, 39], [8, 31, -8, 39], [-7, 38, 7, 31], [6, 37, -6, 32], [-5, 35, 5, 35]];
  lanes.forEach((l, j) => { const p = soldier(j % 2 ? 'G' : 'B'); players.push(walker(p, [[l[0], l[1]], [l[2], l[3]], [l[0], l[1]]], -j * 1.3, 1.6)); }); atmo('players running');
  for (const [x, z, nm] of [[-10, 33, 'cap goalpost'], [-10, 37.5, 'second cap goalpost'], [10, 33, 'cap goalpost far'], [10, 37.5, 'helmet goalpost']]) { const g = prop(nm, x, z, rnd()); mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.08, 10), M(nm.includes('helmet') ? '#5A4A3C' : '#7A6C44'), 0, 0.04, 0, g); }
  const fans = []; for (let k = 0; k < 18; k++) { const p = soldier(k % 3 ? 'B' : 'G'); const row = k < 9; p.position.set(-9 + (k % 9) * 2.2 + (rnd() - 0.5) * 0.6, 0, row ? 28.6 : 41.6); p.rotation.y = row ? 0 : Math.PI; fans.push(p); } atmo('spectators cheering');
  { const [x, z] = at(7, -0.5); crater('frozen puddle', x, z, 0.9); } { const [x, z] = at(8.5, 0.6); picket('wire coil', x, z, 0.3, 2); }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); players.forEach((f) => f(t));
    const bx = 6 * Math.sin(t * 0.7), bz = 35 + 3 * Math.sin(t * 1.1); ball.position.set(bx, 0.12 + Math.abs(Math.sin(t * 3.2)) * 1.2, bz); ball.rotation.set(t * 5, t * 3, 0);
    fans.forEach((p, j) => { standPose(p, t + j); const ch = Math.max(0, Math.sin(t * 2 + j)); p.userData.arms[1].rotation.x = -0.3 - 2.4 * ch * ch; });
    camera.position.set(mix(CAM.x, CAM.x + 2, e), CAM.y, mix(CAM.z, CAM.z - 1.5, e)); camera.lookAt(mix(-1, bx * 0.5, 0.6), 0.9, 34.5); camera.fov = 54; camera.updateProjectionMatrix(); };
}

if (S === 'T06') {
  richSky(['#8C9CB4', '#A8B6C8', '#C8D0DA', '#E0E4EA'], 420); scene.fog = new THREE.Fog(C('#DCE0E6'), 20, 140); wideLight(); hemi.intensity = 1.5; hemi.color.set('#E8EEF6'); sun.intensity = 1.4; sun.position.set(10, 20, 8); renderer.toneMappingExposure = 1.1; contrast(0.6); vibrance(1.35);
  const snowT = tex(256, 256, (c) => { c.fillStyle = '#E8ECF0'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 6000; i++) { c.fillStyle = pick(['rgba(150,160,175,0.45)', 'rgba(255,255,255,0.8)', 'rgba(120,110,95,0.35)']); c.fillRect(rnd() * 256, rnd() * 256, 2, 2); } }, [40, 40]);
  for (const z of [-26, 26]) ground(snowT, 400, 49, 0, z, 2.2);
  const duck = prop('duckboards', 6, 0, 0); for (let k = 0; k < 60; k++) mesh(box(0.12, 0.06, 1.4), new THREE.MeshStandardMaterial({ map: planks('#7A5434', [1, 1]) }), -24 + k * 0.5, 0.03, 0, duck); for (const sz of [-0.55, 0.55]) mesh(box(30, 0.08, 0.1), M('#5A3A22'), 0, 0.0, sz, duck);
  ground(tex(64, 64, (c) => { c.fillStyle = '#6E5E4A'; c.fillRect(0, 0, 64, 64); for (let i = 0; i < 500; i++) { c.fillStyle = pick(['rgba(40,30,20,0.4)', 'rgba(230,230,235,0.5)']); c.fillRect(rnd() * 64, rnd() * 64, 2, 2); } }, [20, 2]), 80, 3, 0, 0, -0.01);
  sandbags('trench wall', -24, 30, -1.1, 2.3); sandbags('parados wall', -24, 30, 1.1, 2.3, Math.PI); sandbags('fire step', -24, 30, -0.75, 0.45);
  const sentry = soldier('B'); hero(sentry); sentry.position.set(1.6, 0.45, -0.72); sentry.rotation.y = Math.PI;
  const sentry2 = soldier('B'); sentry2.position.set(9, 0.45, -0.72); sentry2.rotation.y = Math.PI;
  rifle('rifle on the parapet', 1.9, 1.7, -1.0, Math.PI / 2, 1.3);
  { const g = prop('the order posted on a post', 4.2, 0.85, -Math.PI / 2 + 0.3); mesh(box(0.1, 2.0, 0.1), M('#5A3A22'), 0, 1.0, 0, g); mesh(new THREE.PlaneGeometry(0.3, 0.4), new THREE.MeshStandardMaterial({ map: canvasTex(64, 86, (c) => { c.fillStyle = '#F3EAD2'; c.fillRect(0, 0, 64, 86); c.fillStyle = '#1E2228'; c.fillRect(10, 6, 44, 5); for (let l = 0; l < 10; l++) c.fillRect(6, 18 + l * 6, 30 + (l * 13) % 24, 2); c.fillStyle = '#B8312F'; c.fillRect(40, 76, 18, 5); }) }), -0.06, 1.45, 0, g).rotation.y = -Math.PI / 2; }
  { const g = prop('dugout door', 6.5, 1.06, Math.PI); mesh(box(1.0, 1.7, 0.1), new THREE.MeshStandardMaterial({ map: planks('#5A3A22', [1, 2]) }), 0, 0.85, 0, g); mesh(box(1.2, 0.15, 0.2), M('#3B2A20'), 0, 1.75, 0, g); mesh(box(0.8, 1.2, 0.02), M('#6E6A5E'), 0.05, 0.7, -0.06, g); }
  const brz = prop('brazier', -1.6, 0.55, 0); mesh(new THREE.CylinderGeometry(0.22, 0.18, 0.45, 10), new THREE.MeshStandardMaterial({ map: tex(32, 32, (c) => { c.fillStyle = '#8A7E70'; c.fillRect(0, 0, 32, 32); c.fillStyle = '#2A2420'; for (let y = 3; y < 32; y += 6) for (let x = 2; x < 32; x += 6) c.fillRect(x, y, 3, 3); }, [3, 1]), metalness: 0.3 }), 0, 0.45, 0, brz); for (const [a, b] of [[-0.15, -0.15], [0.15, -0.15], [0, 0.18]]) mesh(box(0.03, 0.25, 0.03), M('#3B3A38'), a, 0.12, b, brz); const glow = mesh(new THREE.SphereGeometry(0.16, 8, 6), E('#FF8A3A', 1.4), 0, 0.62, 0, brz); glow.scale.y = 0.4;
  const smoke = []; for (let i = 0; i < 14; i++) { const m = mesh(blob(0.12, 1, 0.3), M('#B8B4B0', { transparent: true, opacity: 0.4 }), 0, -9, 0); m.castShadow = false; smoke.push({ m, k: i / 14 }); } atmo('brazier smoke');
  for (const [x, z, nm] of [[3.0, 0.75, 'crates by the wall'], [7.8, -0.75, 'sandbag pile on the step'], [11.5, 0.7, 'water cans']]) { const g = prop(nm, x, z, rnd()); for (let k = 0; k < 3; k++) mesh(box(0.4, 0.3, 0.3), nm.includes('water') ? M('#5E6E54') : new THREE.MeshStandardMaterial({ map: planks('#8A6034', [1, 1]) }), (k - 1) * 0.42, 0.15, 0, g); }
  { const g = prop('trench ladder', 5.4, -0.95, 0); for (const sx of [-0.2, 0.2]) mesh(box(0.05, 2.4, 0.05), M('#7A5434'), sx, 1.2, 0, g).rotation.x = 0.15; for (let k = 0; k < 7; k++) mesh(box(0.4, 0.04, 0.04), M('#7A5434'), 0, 0.3 + k * 0.3, 0.04 * k, g); }
  { const g = prop('hanging lantern', 2.4, 0.6, 0, 1.9); mesh(box(0.12, 0.16, 0.12), M('#FFE2A0', { transparent: true, opacity: 0.7 }), 0, 0, 0, g); mesh(new THREE.SphereGeometry(0.03, 6, 4), E(CANDLE, 1.4), 0, 0, 0, g); }
  for (const [x, nm] of [[14, 'wire on top'], [22, 'wire further on'], [30, 'far wire']]) { const g = picket(nm, x, -4, 0.2, 4); g.position.y = 2.2; }
  { const g = stump('dead tree above the trench', 26, -9, 4); g.position.y = 2.2; }
  { const g = prop('ruined church tower', 70, -40, 0.3, 2.2); mesh(box(6, 22, 6), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = '#9A8E80'; c.fillRect(0, 0, 64, 64); c.fillStyle = 'rgba(50,40,30,0.4)'; for (let y = 0; y < 64; y += 5) c.fillRect(0, y, 64, 1); c.fillStyle = '#3A3430'; c.fillRect(24, 10, 12, 18); }, [2, 6]) }), 0, 11, 0, g); mesh(box(6.4, 1, 6.4), M('#7A6E62'), 0, 22, 0, g); }
  for (let k = 0; k < 6; k++) { const g = stump('shattered trees on the skyline', 30 + k * 9, -20 - (k % 3) * 8, 5 + (k % 2) * 3); g.position.y = 2.2; } { const g = stump('second dead tree', 40, 6, 5); g.position.y = 2.2; }
  const snow = []; for (let i = 0; i < 900; i++) { const m = mesh(new THREE.IcosahedronGeometry(0.018, 0), new THREE.MeshBasicMaterial({ color: '#FFFFFF' }), 0, -9, 0); m.castShadow = false; snow.push({ m, a: rnd(), b: rnd(), c: rnd() }); } atmo('snow falling');
  sweep.push(breath('the sentry\'s breath', heads([sentry, sentry2])));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(sentry, t); standPose(sentry2, t + 2); sentry.userData.hd.rotation.y = 0.2 * Math.sin(t * 0.4); sentry2.userData.hd.rotation.x = -0.2;
    smoke.forEach((p) => { const a = (t * 0.3 + p.k) % 1; p.m.position.set(-1.6 + a * 0.4, 1.2 + a * 2.5, 0.55 + a * 0.2); p.m.scale.setScalar(0.6 + a * 3); p.m.material.opacity = 0.35 * (1 - a); }); glow.material.emissiveIntensity = 1.2 + 0.3 * Math.sin(t * 7);
    snow.forEach((f) => { const y = ((f.b * 5 - t * 0.6) % 5 + 5) % 5; f.m.position.set(-4 + f.a * 16 + Math.sin(t + f.c * 6) * 0.2, y, (f.c - 0.5) * 3); });
    camera.position.set(mix(-4.2, -3.6, e), 1.65, 0.35); camera.lookAt(3, 1.25, -0.3); camera.fov = 46; camera.updateProjectionMatrix(); };
}

run(update);
