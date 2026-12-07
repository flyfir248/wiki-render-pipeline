// Pisa: "The Tower They Fixed by Keeping the Lean". On This Day Short for 15 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the tower, piazza, builders and engineers are stylised.
// Facts (Wikipedia "Leaning Tower of Pisa", read 7 Dec 2026): foundations laid August 1173 in weak subsoil, a foundation about 3 m deep;
//   height 55.86 m (low side) to 56.67 m (high side); closed to the public 7 Jan 1990 with a tilt of 5.5 degrees; from 1993, 870 tonnes of lead
//   counterweights; soil removed from under the raised end (70 tonnes in total); cables round the third level anchored far away; tilt reduced
//   by 45 cm to 3.97 degrees, its 1838 position; reopened 15 Dec 2001; in May 2008 engineers said it had stopped moving for the first time.
// Colour meaning: cream marble = the tower; dark lead grey = the counterweights; signal yellow = the drill (evidence of the fix).
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// P01 hook, MEDIUM (+2 deg, 58 deg FOV, push-in 8%). Location: Piazza dei Miracoli, Pisa, Dec 2001, bright winter sun.
//   Foreground: a lamp post, a souvenir stall, tourists crossing close. Hero: the tower, leaning 3.97 deg.
//   Midground: tourists walking the paths, idlers with cameras, stalls, umbrella pines, benches, the cathedral apse behind, the Camposanto wall.
//   Background: the baptistery dome, the city wall, terracotta roofs, hills. Atmosphere: people walking, pigeons pecking, a flag on a stall.
// P02 1178, WIDE (+24 deg, 56 deg FOV, slow push). Location: the building site, 1178, bright day.
//   Foreground: a stack of cut marble blocks, a timber pile. Hero: the tower at two storeys, ragged top, a plumb line hanging off-true.
//   Midground: wooden scaffold poles, a treadwheel crane lifting a block, masons at benches, an ox cart, workers' huts, a forge with smoke,
//   the cathedral already standing. Background: medieval houses, a town wall, hills. Atmosphere: crane wheel turning, cart moving, smoke, birds.
// P03 1990, MEDIUM (+4 deg, 54 deg FOV, slow push). Location: the piazza, Jan 1990, the tower closed.
//   Foreground: a steel barrier fence with a CHIUSO sign. Hero: the tower at 5.5 deg. Midground: a guard, tourists photographing from the fence,
//   a service van, pines, the cathedral apse. Background: roofs, wall, hills. Atmosphere: people, pigeons.
// P04 the fix, MEDIUM (+8 deg, 52 deg FOV, push-in). Location: the base of the tower, 1990s works.
//   Foreground: a site fence, a cone. Hero: 870 t of lead ingots stacked on a concrete ring at the foot (largest thing on the first line).
//   Midground: the tower base, a yellow drill rig angled under the high side, soil cores in a skip, engineers in hard hats, a site cabin,
//   a theodolite on a tripod, the safety cables rising to the third level. Background: cathedral, pines, roofs. Atmosphere: auger turning, dust, people.
// P05 the result, WIDE (+6 deg, 58 deg FOV, locked off). Location: the piazza, side-on to the lean.
//   Foreground: a bench, a lamp. Hero: the tower easing back from 5.5 to 3.97 deg, a pale ghost of the old position stays.
//   Midground: tourists, pines, stalls, cathedral. Background: roofs, wall, hills. Atmosphere: people walking, pigeons.
// P06 payoff, MEDIUM (-6 deg low angle, 56 deg FOV, slow rise). Location: the lawn edge, golden afternoon, 2001 onward.
//   Foreground: tourists doing the "hold up the tower" pose. Hero: the tower with visitors on the top gallery.
//   Midground: a photographer crouching, crowd, stalls, pines. Background: cathedral, roofs, hills. Atmosphere: crowd, birds, flag.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, sky, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, walkPose, standPose, prop, run, hero, atmo } from './wbt_kit.js';
import { richSky, aim, skyFill, wideLight, contrast, texRows, ground, crows, motes, woodM, concM, hardhat, cone, generator } from './wbt_common.js';
import { shadowBox, folk, crowd, idlers, umbrellaPine, cypress, stall, townArc, hills, flag, pigeons, pick, puffs, vibrance } from './wbt_hol.js';

const S = SHOT;
window.SHOT_SIZE = { P01: 'medium', P02: 'wide', P03: 'medium', P04: 'medium', P05: 'wide', P06: 'medium' }[S] || 'wide';
let update = () => {}, overlay = () => {};
const sweep = [];
camera.near = 0.3; camera.far = 3000; camera.updateProjectionMatrix();

// ---------------------------------------------------------------- the tower
const MARBLE = '#F0DCB0';
const arcTex = (n, dark, base = MARBLE) => { const t = canvasTex(1024, 128, (g) => { g.fillStyle = base; g.fillRect(0, 0, 1024, 128);
  for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '150,130,100' : '255,252,240'},${0.08 + rnd() * 0.12})`; g.fillRect(rnd() * 1024, rnd() * 128, 6 + rnd() * 20, 2 + rnd() * 3); }
  const w = 1024 / n; for (let i = 0; i < n; i++) { g.fillStyle = dark; g.beginPath(); g.moveTo(i * w + w * 0.18, 124); g.lineTo(i * w + w * 0.18, 52); g.arc(i * w + w / 2, 52, w * 0.32, Math.PI, 0); g.lineTo(i * w + w * 0.82, 124); g.fill();
    g.strokeStyle = 'rgba(120,100,80,0.5)'; g.lineWidth = 3; g.beginPath(); g.arc(i * w + w / 2, 52, w * 0.38, Math.PI, 0); g.stroke(); }
  g.fillStyle = 'rgba(120,105,85,0.35)'; g.fillRect(0, 0, 1024, 6); }); t.wrapS = THREE.RepeatWrapping; return t; };
const mGround = new THREE.MeshStandardMaterial({ map: arcTex(15, '#D9C7A4'), roughness: 0.72, flatShading: true });
const mGallery = new THREE.MeshStandardMaterial({ map: arcTex(30, '#7A6A58'), roughness: 0.72, flatShading: true });
const mBell = new THREE.MeshStandardMaterial({ map: arcTex(12, '#5E5246'), roughness: 0.72, flatShading: true });
const mMarble = M(MARBLE, { roughness: 0.7 }); const mBand = M('#E2D2B2', { roughness: 0.75 });
// levels: how many storeys (1..8); returns { root (lean pivot, put it at the base centre), body }
function tower(levels = 8, o = {}) { const root = prop(o.name || 'Leaning Tower', o.x || 0, o.z || 0); if (!o.ghost) hero(root);
  const body = new THREE.Group(); root.add(body); const mat = (m) => o.ghost ? o.ghost : m;
  mesh(new THREE.CylinderGeometry(8.3, 8.6, 1.0, 30), mat(M('#D9CCB0')), 0, 0.2, 0, body);     // plinth
  mesh(new THREE.CylinderGeometry(6.9, 6.9, 11, 30), mat(mGround), 0, 5.5, 0, body);
  mesh(new THREE.CylinderGeometry(7.7, 7.7, 0.5, 30), mat(mBand), 0, 11.1, 0, body);
  const cols = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.3, 0.33, 5.2, 6), mat(mMarble), 30 * 6 + 15); cols.castShadow = cols.receiveShadow = !o.ghost; body.add(cols); let ci = 0; const q = new THREE.Object3D();
  for (let k = 0; k < 15; k++) { const a = k / 15 * 6.283; q.position.set(Math.cos(a) * 7.0, 5.0, Math.sin(a) * 7.0); q.scale.set(1.2, 1.7, 1.2); q.updateMatrix(); cols.setMatrixAt(ci++, q.matrix); }
  let top = 11.35; const gal = Math.min(levels - 1, 6);
  for (let L = 0; L < gal; L++) { const y0 = 11.35 + L * 6.8; mesh(new THREE.CylinderGeometry(6.3, 6.3, 6.8, 30), mat(mGallery), 0, y0 + 3.4, 0, body);
    mesh(new THREE.CylinderGeometry(7.75, 7.75, 0.35, 30), mat(mMarble), 0, y0 + 0.2, 0, body);
    for (let k = 0; k < 30; k++) { const a = (k + 0.5) / 30 * 6.283; q.position.set(Math.cos(a) * 7.35, y0 + 3.0, Math.sin(a) * 7.35); q.scale.set(1, 1, 1); q.updateMatrix(); cols.setMatrixAt(ci++, q.matrix); }
    const band = mesh(new THREE.CylinderGeometry(7.65, 7.65, 1.4, 30, 1, true), mat(new THREE.MeshStandardMaterial({ map: arcTex(30, 'rgba(0,0,0,0)', MARBLE), roughness: 0.72, side: THREE.DoubleSide, transparent: true, alphaTest: 0.5 })), 0, y0 + 6.1, 0, body);
    top = y0 + 6.8; }
  for (let i = ci; i < cols.count; i++) { q.position.set(0, -100, 0); q.updateMatrix(); cols.setMatrixAt(i, q.matrix); }
  if (levels >= 8) { mesh(new THREE.CylinderGeometry(7.9, 7.9, 0.5, 30), mat(mBand), 0, top + 0.25, 0, body);
    mesh(new THREE.CylinderGeometry(4.9, 4.9, 5.2, 24), mat(mBell), 0, top + 2.9, 0, body); mesh(new THREE.CylinderGeometry(5.2, 5.2, 0.4, 24), mat(mBand), 0, top + 5.6, 0, body);
    for (let k = 0; k < 24; k++) { const a = k / 24 * 6.283; mesh(box(0.25, 0.9, 0.25), mat(mMarble), Math.cos(a) * 7.6, top + 0.95, Math.sin(a) * 7.6, body); }  // top-gallery railing posts
    top += 5.8; }
  else { // unfinished top: ragged courses of stone
    for (let k = 0; k < 18; k++) { const a = k / 18 * 6.283; const h = 0.5 + rnd() * 1.4; mesh(box(2.2, h, 0.9), mat(mMarble), Math.cos(a) * 6.3, top + h / 2, Math.sin(a) * 6.3, body).rotation.y = -a + Math.PI / 2; } }
  root.userData.top = top; root.userData.body = body; return root; }
// lean the tower about a horizontal axis across the view so the tilt reads on screen (axis = camera's forward on the ground)
function leanAxis(cam, tgt) { return V(tgt.x - cam.x, 0, tgt.z - cam.z).normalize(); }
const setLean = (root, axis, deg) => root.quaternion.setFromAxisAngle(axis, D(deg));

// ---------------------------------------------------------------- the piazza (P01, P03, P05, P06)
const lawn = () => texRows('#6FAE3E', 'rgba(60,90,40,0.18)', 7, 60);
const paving = () => texRows('#D8CCB4', 'rgba(120,110,95,0.35)', 10, 40);
const facade = (() => { const t = canvasTex(512, 256, (g) => { g.fillStyle = '#F1E4C6'; g.fillRect(0, 0, 512, 256); for (let y = 0; y < 256; y += 16) { g.fillStyle = 'rgba(140,130,110,0.35)'; g.fillRect(0, y, 512, 5); }
  for (const [y0, n, h] of [[150, 10, 90], [70, 16, 60], [10, 20, 46]]) { const w = 512 / n; for (let i = 0; i < n; i++) { g.fillStyle = '#B9A88A'; g.beginPath(); g.moveTo(i * w + w * 0.2, y0 + h); g.lineTo(i * w + w * 0.2, y0 + h * 0.4); g.arc(i * w + w / 2, y0 + h * 0.4, w * 0.3, Math.PI, 0); g.lineTo(i * w + w * 0.8, y0 + h); g.fill(); } } }); t.wrapS = THREE.RepeatWrapping; t.repeat.set(3, 1); return new THREE.MeshStandardMaterial({ map: t, roughness: 0.75, flatShading: true }); })();
function cathedral() { const g = prop('cathedral', -78, 8, 0); const marble = facade, stripe = M('#C9BFA8');
  mesh(box(95, 26, 30), marble, 0, 13, 0, g); mesh(box(95.4, 1.2, 30.4), stripe, 0, 8, 0, g); mesh(box(95.4, 1.2, 30.4), stripe, 0, 18, 0, g);
  const roof = mesh(new THREE.CylinderGeometry(0.01, 18, 8, 4, 1), M('#9AA2AA'), 0, 30, 0, g); roof.rotation.set(0, Math.PI / 4, Math.PI / 2); roof.scale.set(1, 6.6, 0.8);
  mesh(box(30, 24, 70), marble, 18, 12, 0, g);   // transept
  const dome = mesh(new THREE.SphereGeometry(9, 14, 7, 0, 6.283, 0, 1.6), M('#B9A88A'), 18, 32, 0, g); mesh(new THREE.CylinderGeometry(9, 9, 6, 14), marble, 18, 29, 0, g);
  const apse = mesh(new THREE.CylinderGeometry(11, 11, 24, 16, 1, false, 0, Math.PI), marble, 47.5, 12, 0, g); apse.rotation.y = -Math.PI / 2;
  const arcs = new THREE.MeshStandardMaterial({ map: (() => { const t = arcTex(18, '#C9B89A', '#F1E4C6'); t.repeat.set(4, 1); return t; })(), roughness: 0.75 });
  for (const s of [-1, 1]) { const p = mesh(new THREE.PlaneGeometry(94, 6), arcs, 0, 4, s * 15.05, g); if (s < 0) p.rotation.y = Math.PI; }
  return g; }
function baptistery() { const g = prop('baptistery', -175, 10); const marble = facade; mesh(new THREE.CylinderGeometry(18, 18, 22, 24), marble, 0, 11, 0, g);
  mesh(new THREE.CylinderGeometry(16, 18, 8, 24), M('#E2D2B2'), 0, 26, 0, g); mesh(new THREE.ConeGeometry(12, 16, 24), M('#C9C3B8'), 0, 38, 0, g); mesh(new THREE.SphereGeometry(4, 10, 6), M('#B9A88A'), 0, 46, 0, g); return g; }
function camposanto() { const g = prop('Camposanto wall', -100, -45); mesh(box(140, 11, 2), M('#E9DCC0'), 0, 5.5, 0, g); for (let k = 0; k < 20; k++) mesh(box(2.4, 6, 0.3), M('#CFC2A6'), -66 + k * 7, 5, 1.1, g); return g; }
function cityWall() { for (let i = 0; i < 14; i++) { const g = prop('city wall', -260 + i * 34, -110); mesh(box(34, 12, 4), M('#D8B58A'), 0, 6, 0, g); for (let k = 0; k < 6; k++) mesh(box(2.6, 1.6, 4), M('#D8B58A'), -14 + k * 5.6, 12.8, 0, g); }
  for (let i = 0; i < 6; i++) { const g = prop('city wall', 200, -100 + i * 34, Math.PI / 2); mesh(box(34, 12, 4), M('#D8B58A'), 0, 6, 0, g); } }
function lamp(x, z) { const g = prop('lamp post', x, z); mesh(new THREE.CylinderGeometry(0.07, 0.1, 4, 6), M(PAL.charcoal), 0, 2, 0, g); mesh(box(0.35, 0.45, 0.35), M('#F3E6C8'), 0, 4.15, 0, g); return g; }
function bench(x, z, ry = 0) { const g = prop('bench', x, z, ry); mesh(box(1.8, 0.08, 0.45), woodM(), 0, 0.45, 0, g); mesh(box(1.8, 0.4, 0.06), woodM(), 0, 0.75, -0.2, g); for (const s of [-0.75, 0.75]) mesh(box(0.08, 0.45, 0.4), M(PAL.charcoal), s, 0.22, 0, g); return g; }
function piazza(era, cam) { const far = (x, z) => !cam || Math.hypot(x - cam.x, z - cam.z) > 30;
  ground(lawn(), 700, 700); { const p = ground(paving(), 14, 260, 40, 0, 0.02); p.rotation.z = 0.0; } { const p = ground(paving(), 300, 12, -60, 40, 0.02); }
  ground(texRows('#D9CCB0', 'rgba(120,110,95,0.3)', 6, 6), 26, 26, 0, 0, 0.03);
  cathedral(); baptistery(); camposanto(); cityWall();
  townArc(0, 0, 260, 520, 0, 360, 90); hills(0, 0, 900, 14);
  for (const [x, z] of [[60, -60], [80, -30], [95, 10], [70, 60], [-20, 70], [-60, 75], [120, -70], [40, -90], [-140, 70], [140, 40]]) if (far(x, z)) umbrellaPine(x, z, 1.1);
  for (const [x, z] of [[100, -95], [-30, -80], [10, -85]]) cypress(x, z, 1.4);
  for (const [x, z] of [[33, 15], [33, 40], [47, 50], [20, 42], [-10, 34]]) if (far(x, z)) lamp(x, z);
  for (const [x, z, r] of [[-4, 36, 0]]) bench(x, z, r);
}
function sunnyDay(golden = false) { richSky(golden ? ['#6C8FD0', '#A9C0E0', '#F4C08A', '#F7C99A'] : ['#2F7CCB', '#4D96DE', '#7DB6E8', '#BFDDF0'], 1600); scene.fog = new THREE.Fog(C(golden ? '#F4D2A8' : '#D6E6EE'), 260, 1300);
  wideLight(); hemi.intensity = 1.0; renderer.toneMappingExposure = 0.86; contrast(0.55); vibrance(S === 'P03' ? 1.28 : 1.2); if (golden) { sun.color.set('#FFD8A8'); hemi.color.set('#FFE8C8'); } }

// ---------------------------------------------------------------- shots
if (['P01', 'P03', 'P05', 'P06'].includes(S)) {
  const era = S === 'P03' ? 1990 : 2001; sunnyDay(S === 'P06');
  const CAM = { P01: V(58, 1.6, 52), P03: V(56, 1.8, 50), P05: V(4, 4.0, 92), P06: V(70, 1.0, 74) }[S]; piazza(era, CAM);
  const TGT = { P01: V(0, 24, 0), P03: V(0, 22, 0), P05: V(-4, 22, 0), P06: V(0, 30, 0) }[S]; const at = aim(CAM, TGT);
  const axis = leanAxis(CAM, TGT); const tw = tower(8); shadowBox(10, 20, 110, [0.55, 1.0, 0.75]);
  const ghost = S === 'P05' ? tower(8, { name: 'old lean outline', ghost: new THREE.MeshBasicMaterial({ color: C('#F6F1E7'), transparent: true, opacity: 0.28, depthWrite: false, fog: false }) }) : null;
  if (ghost) { ghost.traverse((m) => { if (m.isMesh) m.castShadow = false; }); setLean(ghost, axis, 5.5); }
  setLean(tw, axis, S === 'P03' ? 5.5 : 3.97);
  puffs(at, CAM.y, 6, 32, 260, 900, 5, 46); sweep.push(crows(7, V(TGT.x - 60, 45, TGT.z + 10), V(TGT.x + 50, 60, TGT.z - 10), 0.0, 7, 0));
  // midground dressing in the view: stalls between the walking lanes, pines and lamps farther back
  if (era !== 1990) for (const [d, f] of [[18.5, -0.85], [18.5, 0.9], [28.5, -0.95], [28.5, 0.95], [41, 0.85]]) { const [x, z] = at(d, f); stall(x, z, Math.atan2(CAM.x - x, CAM.z - z), pick(['#B65E48', PAL.teal, '#2E4566'])); }
  for (const [d, f] of [[70, -0.9], [85, 0.95], [110, -0.7], [140, 0.8], [170, -0.85], [200, 0.6]]) { const [x, z] = at(d, f); if (Math.hypot(x, z) > 14) umbrellaPine(x, z, 1.1); }
  for (const [d, f] of [[60, 0.6], [62, -0.55], [95, 0.3]]) { const [x, z] = at(d, f); if (Math.hypot(x, z) > 12) lamp(x, z); }
  const peopleLanes = [];
  // lanes run across the view at several depths (kept on the paths and lawn, clear of stalls, benches and lamps)
  for (const [d, w] of [[S === 'P03' ? 16 : 13.5, 1.1], [23.5, 1.2], [34, 1.5], [48, 1.8]]) { const [x0, z0] = at(d, -w), [x1, z1] = at(d, w); peopleLanes.push([x0, z0, x1, z1]); }
  sweep.push(crowd(S === 'P06' ? peopleLanes.slice(1) : peopleLanes, S === 'P03' ? 1 : 3));
  const spots = []; for (let i = 0; i < 10; i++) { const [x, z] = at(26 + rnd() * 30, (rnd() - 0.5) * 2.2); spots.push([x, z, Math.atan2(TGT.x - x, TGT.z - z) + (rnd() - 0.5)]); }
  const idl = idlers(spots); sweep.push(idl.upd);
  { const pp = []; for (let i = 0; i < 9; i++) { const [x, z] = at(7 + rnd() * 6, (rnd() - 0.3) * 1.6); pp.push([x, z]); } sweep.push(pigeons(pp)); }
  if (S !== 'P03') sweep.push(flag(48, 30, 2.4, 2.2, [PAL.teal, '#F6F1E7', '#B65E48'], 'stall flag'));
  if (S === 'P01') { const [x, z] = at(9, 0.95); lamp(x, z); const [x2, z2] = at(16, -0.95); stall(x2, z2, 0.6, '#B65E48'); }
  if (S === 'P03') { // closed: barrier fence across the view with a sign, a guard, photographers at the fence, a service van
    const [fx, fz] = at(9, 0); const fen = prop('steel barrier fence', fx, fz, Math.atan2(TGT.x - CAM.x, TGT.z - CAM.z)); for (let k = -4; k <= 4; k++) { mesh(box(0.06, 1.1, 0.06), M('#9AA2AA', { metalness: 0.5 }), k * 1.2, 0.55, 0, fen); mesh(box(1.2, 0.05, 0.04), M('#9AA2AA', { metalness: 0.5 }), k * 1.2 + 0.6, 1.05, 0, fen); mesh(box(1.2, 0.05, 0.04), M('#9AA2AA', { metalness: 0.5 }), k * 1.2 + 0.6, 0.25, 0, fen); }
    const sg = mesh(box(1.1, 0.55, 0.03), new THREE.MeshStandardMaterial({ map: canvasTex(256, 128, (g) => { g.fillStyle = '#F6F1E7'; g.fillRect(0, 0, 256, 128); g.strokeStyle = '#B65E48'; g.lineWidth = 10; g.strokeRect(6, 6, 244, 116); g.fillStyle = '#1E2228'; g.font = '800 58px Arial'; g.textAlign = 'center'; g.fillText('CHIUSO', 128, 84); }) }), 0.6, 0.75, 0.05, fen);
    const [gx, gz] = at(26, 0.35); const guard = folk({ top: PAL.navy, bottom: PAL.navy, hat: 'fedora', hatCol: PAL.navy }); guard.position.set(gx, 0, gz); guard.rotation.y = Math.atan2(CAM.x - gx, CAM.z - gz);
    const ph = idlers([at(11, -0.5).concat([Math.atan2(TGT.x - CAM.x, TGT.z - CAM.z)]), at(11.5, 0.4).concat([Math.atan2(TGT.x - CAM.x, TGT.z - CAM.z)])]); ph.ps.forEach((p) => { p.userData.arms.forEach((a) => (a.rotation.x = -1.3)); mesh(box(0.14, 0.09, 0.08), M(PAL.charcoal), 0, 0, 0.06, p.userData.arms[1].userData.hand); });
    const [vx, vz] = at(40, -0.9); const van = prop('service van', vx, vz, 1.0); mesh(box(2, 2, 4.6), M('#F6F1E7'), 0, 1.3, 0, van); mesh(box(1.9, 0.7, 0.05), M('#3A4B5C', { roughness: 0.2 }), 0, 1.8, 2.31, van); for (const [a, b] of [[-0.9, 1.4], [0.9, 1.4], [-0.9, -1.4], [0.9, -1.4]]) { const w = mesh(new THREE.CylinderGeometry(0.35, 0.35, 0.25, 10), M(PAL.charcoal), a, 0.35, b, van); w.rotation.z = Math.PI / 2; }
    sweep.push((t) => { standPose(guard, t); guard.userData.hd.rotation.y = 0.4 * Math.sin(t * 0.5); ph.ps.forEach((p, k) => { p.userData.arms.forEach((a) => (a.rotation.x = -1.3 + 0.04 * Math.sin(t * 2 + k))); }); }); }
  if (S === 'P05') { const [bx, bz] = at(8, -0.7); bench(bx, bz, 0); const [lx, lz] = at(10, 0.85); lamp(lx, lz); }
  if (S === 'P06') { // visitors holding the tower up, a photographer, climbers on the top gallery
    const posers = []; for (let k = 0; k < 4; k++) { const [x, z] = at(6 + k * 1.2, -0.75 + k * 0.48); const p = folk(); p.position.set(x, 0, z); p.rotation.y = Math.atan2(TGT.x - x, TGT.z - z) + Math.PI * (k % 2 ? 1 : 0.15); posers.push(p); }
    const [cx, cz] = at(12, 0.55); const photog = folk({ top: '#E08A2E' }); photog.position.set(cx, -0.45, cz); photog.rotation.y = Math.atan2(posers[1].position.x - cx, posers[1].position.z - cz); mesh(box(0.16, 0.1, 0.1), M(PAL.charcoal), 0, 0, 0.07, photog.userData.arms[1].userData.hand);
    const top = tw.userData.top; for (let k = 0; k < 7; k++) { const a = k / 7 * 6.283 + 0.4; const p = folk({ height: 1.7 }); tw.userData.body.add(p); p.position.set(Math.cos(a) * 6.9, top - 5.8 + 0.25, Math.sin(a) * 6.9); p.rotation.y = -a + Math.PI / 2; }
    sweep.push(crows(6, V(-30, 40, -20), V(40, 55, 10), 0.5, 6, 0)); atmo('visitors posing');
    sweep.push((t) => { posers.forEach((p, k) => { standPose(p, t + k); const up = sm(0.2 + k * 0.25, 0.9 + k * 0.25, t); p.userData.arms.forEach((a, j) => { a.rotation.x = mix(0, -1.9 - 0.3 * (k % 2), up) + 0.04 * Math.sin(t * 3 + j); }); });
      standPose(photog, t); photog.userData.legs.forEach((l) => { l.rotation.x = -0.6; l.scale.y = 0.75; }); photog.userData.arms.forEach((a) => (a.rotation.x = -1.4)); }); }
  update = (t, u, e) => { sweep.forEach((f) => f(t));
    if (S === 'P05') setLean(tw, axis, mix(5.5, 3.97, sm(1.0, 5.2, t)));
    const k = S === 'P05' ? 0 : S === 'P06' ? 0.03 : 0.08; camera.position.copy(CAM).lerp(V(TGT.x, CAM.y, TGT.z), k * e); if (S === 'P06') camera.position.y = CAM.y + 0.3 * e;
    camera.lookAt(TGT); camera.fov = { P01: 58, P03: 54, P05: 58, P06: 56 }[S]; camera.updateProjectionMatrix(); };
}

if (S === 'P02') { // the building site, 1178
  sky('day', 260, 1300); richSky(['#4E98DC', '#7DB6E8', '#B3D9F2', '#F2E2C4'], 500); wideLight(); hemi.intensity = 1.1;
  const CAM = V(40, 15, 46), TGT = V(-2, 9, 0), at = aim(CAM, TGT); const axis = leanAxis(CAM, TGT);
  ground(lawn(), 900, 900); { const d = new THREE.Mesh(new THREE.CircleGeometry(48, 24), new THREE.MeshStandardMaterial({ map: texRows('#A8926A', 'rgba(90,70,45,0.3)', 4, 14), roughness: 0.95 })); d.rotation.x = -Math.PI / 2; d.position.set(14, 0.02, 16); d.receiveShadow = true; world.add(d); }
  puffs(at, CAM.y, -10, 22, 300, 900, 12, 40); contrast(0.6); renderer.toneMappingExposure = 0.92; hemi.intensity = 0.8; fill.intensity = 0.15; sun.intensity = 3.4;
  const tw = tower(3); setLean(tw, axis, 0.7); shadowBox(0, 10, 70, [0.55, 1.0, 0.75]); cathedral(); hills(0, 0, 900, 14);
  // plumb line from the top edge, hanging off-true
  { const pl = new THREE.Group(); tw.userData.body.add(pl); const topY = tw.userData.top; const dir = V(CAM.x, 0, CAM.z).normalize(); const r = V(-dir.z, 0, dir.x);
    pl.position.set(r.x * 7.9, topY - 0.2, r.z * 7.9); const cord = mesh(new THREE.CylinderGeometry(0.03, 0.03, topY - 1.5, 4), M('#6B4A2E'), 0, -(topY - 1.5) / 2, 0, pl); const bob = mesh(new THREE.ConeGeometry(0.25, 0.5, 6), M(PAL.charcoal), 0, -(topY - 1.2), 0, pl); bob.rotation.x = Math.PI;
    pl.quaternion.setFromAxisAngle(axis, D(-0.7)); sweep.push((t) => { pl.rotation.x += 0; cord.rotation.z = 0.01 * Math.sin(t * 2); }); }
  // scaffold: poles round the tower and ledger rails
  { const g = prop('wooden scaffold', 0, 0); const pm = M('#8A6A48'); for (let k = 0; k < 20; k++) { const a = k / 20 * 6.283; const pole = mesh(new THREE.CylinderGeometry(0.09, 0.11, 28, 5), pm, Math.cos(a) * 9.2, 14, Math.sin(a) * 9.2, g); }
    for (let y = 4; y < 27; y += 4) for (let k = 0; k < 20; k++) { const a = (k + 0.5) / 20 * 6.283; const r = mesh(box(2.9, 0.08, 0.08), pm, Math.cos(a) * 9.15, y, Math.sin(a) * 9.15, g); r.rotation.y = -a + Math.PI / 2; } }
  // treadwheel crane on the scaffold top, lifting a block
  const crane = prop('treadwheel crane', 12, 6); const wheel = new THREE.Group(); wheel.position.set(0, 3.2, 0); crane.add(wheel);
  for (const s of [-1, 1]) { const l = mesh(box(0.25, 7, 0.25), woodM(), s * 1.6, 3.5, 0, crane); l.rotation.z = s * 0.15; }
  { const rim = mesh(new THREE.TorusGeometry(2.8, 0.14, 4, 16), woodM(), 0, 0, 0, wheel); for (let k = 0; k < 8; k++) { const sp = mesh(box(0.1, 5.6, 0.1), woodM(), 0, 0, 0, wheel); sp.rotation.z = k * Math.PI / 8; } }
  const jib = mesh(box(0.3, 0.3, 14), woodM(), 0, 7.4, -5, crane); jib.rotation.x = -0.35; const rope = mesh(new THREE.CylinderGeometry(0.03, 0.03, 1, 4), M('#6B4A2E'), 0, 0, 0, crane); const block = mesh(box(1.4, 0.7, 0.8), mMarble, 0, 0, -11, crane);
  const treader = folk({ top: '#A8703F' }); treader.position.set(0, 0.8, 0); wheel.parent.add(treader); treader.rotation.y = Math.PI / 2; atmo('crane wheel turning');
  // masons at benches chiselling, workers carrying, an ox cart on the track
  const masons = []; for (let k = 0; k < 5; k++) { const [x, z] = at(24 + k * 2.4, k % 2 ? 0.7 : -0.55); const b = prop('mason bench', x, z, rnd()); mesh(box(1.6, 0.8, 0.8), woodM(), 0, 0.4, 0, b); mesh(box(0.9, 0.5, 0.6), mMarble, 0, 1.05, 0, b);
    const p = folk({ top: pick(['#A8703F', '#F3E6C8', '#6E8496', '#B65E48']), bottom: '#8C847A' }); p.position.set(x + 0.9, 0, z + 0.9); p.rotation.y = Math.atan2(-0.9, -0.9); masons.push(p); }
  const cart = prop('ox cart', 0, 0); { mesh(box(1.8, 0.4, 3), woodM(), 0, 0.9, 0, cart); for (const s of [-1, 1]) { const w = mesh(new THREE.CylinderGeometry(0.6, 0.6, 0.15, 10), woodM(), s * 1.0, 0.6, 0, cart); w.rotation.z = Math.PI / 2; } mesh(box(1.4, 0.6, 1.2), mMarble, 0, 1.4, 0.3, cart);
    const ox = new THREE.Group(); cart.add(ox); ox.position.z = 3.2; mesh(box(0.9, 1.0, 2.0), M('#D9C7A4'), 0, 1.2, 0, ox); mesh(box(0.6, 0.6, 0.6), M('#D9C7A4'), 0, 1.4, 1.2, ox); for (const s of [-1, 1]) mesh(new THREE.ConeGeometry(0.06, 0.4, 4), M('#F3E6C8'), s * 0.35, 1.8, 1.2, ox); }
  const cartPath = [at(29, -1.3), at(33, 0.4)]; const driver = folk({ top: '#7DBA4E', parent: cart }); driver.position.set(1.5, 0, 3.4); atmo('ox cart moving');
  // stacks of blocks, timber, huts, forge, houses
  for (let i = 0; i < 6; i++) { const [x, z] = at(12 + i * 4.2, i % 2 ? -0.95 : 1.0); const g = prop('stack of marble blocks', x, z, rnd()); for (let k = 0; k < 4; k++) mesh(box(1.4, 0.7, 0.8), mMarble, (k % 2) * 1.45 - 0.7, 0.35 + Math.floor(k / 2) * 0.72, 0, g); }
  { const [x, z] = at(10, 0.2); const g = prop('timber pile', x, z, 0.4); for (let k = 0; k < 7; k++) { const l = mesh(new THREE.CylinderGeometry(0.15, 0.15, 5, 6), woodM(), 0, 0.15 + Math.floor(k / 3) * 0.28, (k % 3) * 0.32, g); l.rotation.z = Math.PI / 2; } }
  for (const [x, z] of [[-30, 30], [-22, 40], [30, -30], [42, -18], [-40, -20], [-26, 14], [-18, -30]]) { const g = prop('workers hut', x, z, rnd() * 3); mesh(box(5, 2.8, 4), M('#C9B48A'), 0, 1.4, 0, g); const r = mesh(new THREE.CylinderGeometry(0.01, 4.2, 2.6, 4), M('#B89558'), 0, 4.1, 0, g); r.rotation.y = Math.PI / 4; r.scale.z = 0.8; }
  const forge = prop('forge', 24, -10); mesh(box(2, 1.2, 2), M('#8C847A'), 0, 0.6, 0, forge); const fire = mesh(new THREE.IcosahedronGeometry(0.4, 0), E('#FFB35A', 1.3), 0, 1.4, 0, forge);
  const smoke = []; for (let i = 0; i < 14; i++) { const m = mesh(blob(0.7, 1, 0.2), M('#D9D2C5', { transparent: true, opacity: 0.8 }), 24, 0, -10); m.castShadow = false; smoke.push([m, i / 14]); } atmo('forge smoke');
  townArc(0, 0, 70, 160, 150, 320, 40, 'medieval houses'); townArc(0, 0, 160, 400, 100, 360, 60, 'medieval houses');
  for (let i = 0; i < 6; i++) { const g = prop('town wall', -200 + i * 40, -160); mesh(box(40, 10, 4), M('#D8B58A'), 0, 5, 0, g); }
  for (const [x, z] of [[70, -40], [-60, 60], [90, 20], [-90, -60]]) umbrellaPine(x, z, 1.0);
  const workers = crowd([[at(19.5, -1.1)[0], at(19.5, -1.1)[1], at(19.5, 0.6)[0], at(19.5, 0.6)[1]], [at(42, -0.9)[0], at(42, -0.9)[1], at(43, 0.9)[0], at(43, 0.9)[1]]], 2, 'workers carrying', { top: '#A8703F', bottom: '#8C847A' }); sweep.push(workers);
  sweep.push(crows(5, V(-40, 40, -20), V(50, 46, 10), 0.4, 6, 0));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); wheel.rotation.z = -t * 0.5; walkPoseless(treader, t);
    const lift = sm(0.3, 6.5, t); const by = 2 + 22 * lift; block.position.y = by; rope.position.set(0, (by + 9.8) / 2, -11); rope.scale.y = Math.max(0.1, 9.8 - by + 0.5) / 1; rope.visible = by < 9.5;
    masons.forEach((p, k) => { standPose(p, t + k); const a = p.userData.arms; a[0].rotation.x = -1.1; a[1].rotation.x = -1.4 + 0.5 * Math.abs(Math.sin(t * 5 + k)); p.userData.hd.rotation.x = 0.35; });
    const cu = clamp(t / 7); const p0 = cartPath[0], p1 = cartPath[1]; cart.position.set(mix(p0[0], p1[0], cu * 0.45), 0, mix(p0[1], p1[1], cu * 0.45)); cart.rotation.y = Math.atan2(p1[0] - p0[0], p1[1] - p0[1]); walkPose(driver, Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) * cu * 0.45);
    fire.scale.setScalar(0.9 + 0.2 * Math.sin(t * 13)); smoke.forEach(([m, k]) => { const a = (t * 0.25 + k) % 1; m.position.set(24 + a * 4, 1.6 + a * 12, -10 - a * 2); m.scale.setScalar(0.5 + a * 2.2); m.material.opacity = 0.8 * (1 - a); });
    camera.position.copy(CAM).lerp(TGT, 0.07 * e); camera.lookAt(TGT); camera.fov = 56; camera.updateProjectionMatrix(); };
}
function walkPoseless(p, t) { const u = p.userData; u.legs.forEach((l, k) => { l.rotation.x = 0.5 * Math.sin(t * 3 + k * Math.PI); }); u.arms.forEach((a) => (a.rotation.x = -0.8)); }

if (S === 'P04') { // the fix: lead counterweights at the foot, a drill under the high side
  sunnyDay(); piazza(1990); const CAM = V(34, 4.5, 34), TGT = V(0, 7, 0), at = aim(CAM, TGT); const axis = leanAxis(CAM, TGT); puffs(at, CAM.y, 8, 12, 300, 900, 10, 40);
  const tw = tower(8); setLean(tw, axis, 5.2); shadowBox(0, 0, 60, [0.55, 1.0, 0.75]);
  // lead: a concrete ring segment on the low side with ingots stacked on it (the hero of the first line)
  const dir = V(CAM.x - TGT.x, 0, CAM.z - TGT.z).normalize(); const side = V(-dir.z, 0, dir.x); const lowSide = side.clone().multiplyScalar(-1);
  const leadAt = lowSide.clone().multiplyScalar(2).add(dir.clone().multiplyScalar(10.2));
  const LC = leadAt.clone().add(dir.clone().multiplyScalar(25)).add(side.clone().multiplyScalar(3)); CAM.set(LC.x, 5.5, LC.z); TGT.set(leadAt.x * 0.8, 5.5, leadAt.z * 0.8);
  const lead = prop('lead counterweights', leadAt.x, leadAt.z, Math.atan2(side.x, side.z) + Math.PI / 2); hero(lead);
  mesh(box(9, 0.9, 3.4), M('#C9C3B8'), 0, 0.45, 0, lead); const ing = new THREE.InstancedMesh(box(0.62, 0.2, 0.3), M('#8A8A90', { metalness: 0.55, roughness: 0.5 }), 600); ing.castShadow = ing.receiveShadow = true; lead.add(ing);
  { const o = new THREE.Object3D(); let i = 0; for (let y = 0; y < 7; y++) for (let x = 0; x < 13; x++) for (let z = 0; z < 3; z++) { if (i >= 600) break; const w = 8 - y * 0.25; if (x * 0.66 - 4 > w / 2 - 0.3) continue; o.position.set(-3.95 + x * 0.66 + (y % 2) * 0.1, 1.0 + y * 0.21, -1.0 + z * 1.0 + (y % 2 ? 0.15 : 0)); o.rotation.y = (y % 2) * 0.02; o.updateMatrix(); ing.setMatrixAt(i++, o.matrix); } ing.count = i; }
  sweep.push((t) => { /* stack stays put */ });
  // drill rig angled under the high side
  const hiSide = side.clone(); const rigAt = hiSide.clone().multiplyScalar(8).add(dir.clone().multiplyScalar(11));
  const rig = prop('drill rig', rigAt.x, rigAt.z, Math.atan2(-hiSide.x, -hiSide.z)); mesh(box(2.4, 1.0, 4), M(PAL.signal), 0, 0.9, 0, rig); for (const s of [-1, 1]) mesh(box(0.5, 0.6, 4.4), M(PAL.charcoal), s * 1.3, 0.3, 0, rig);
  const mast = new THREE.Group(); mast.position.set(0, 1.4, 1.6); rig.add(mast); mast.rotation.x = 0.95; mesh(box(0.4, 7, 0.4), M(PAL.signal), 0, 3.5, 0, mast); const auger = mesh(new THREE.CylinderGeometry(0.16, 0.16, 7.5, 6), M('#9AA2AA', { metalness: 0.6 }), 0, 0.5, 0.35, mast);
  const helix = []; for (let k = 0; k < 10; k++) { const f = mesh(box(0.5, 0.06, 0.12), M('#B9BEC4', { metalness: 0.6 }), 0, -2.5 + k * 0.6, 0.35, mast); helix.push(f); } atmo('auger turning');
  const skip = prop('skip with soil cores', rigAt.x + dir.x * 4, rigAt.z + dir.z * 4, 0.3); mesh(box(2.2, 1.0, 1.4), M(PAL.teal), 0, 0.5, 0, skip); for (let k = 0; k < 5; k++) { const c = mesh(new THREE.CylinderGeometry(0.15, 0.15, 1.2, 6), M('#8A6A48'), -0.7 + k * 0.35, 1.05, 0, skip); c.rotation.z = Math.PI / 2; }
  // cables from the third level to far anchors
  for (const s of [-1, 1]) { const top = V(0, 11.35 + 2 * 6.8, 0); const far = V(-dir.x * 120 + s * side.x * 60, 0, -dir.z * 120 + s * side.z * 60); const len = top.distanceTo(far); const c = mesh(new THREE.CylinderGeometry(0.08, 0.08, len, 4), M(PAL.charcoal), 0, 0, 0); c.position.copy(top).add(far).multiplyScalar(0.5); c.lookAt(far); c.rotateX(Math.PI / 2); c.castShadow = false; }
  { const g = prop('cable band', 0, 0); tw.userData.body.add(g); g.position.set(0, 0, 0); mesh(new THREE.TorusGeometry(7.8, 0.12, 4, 30), M(PAL.charcoal), 0, 11.35 + 2 * 6.8 + 0.4, 0, g).rotation.x = Math.PI / 2; }
  const eng = []; for (const [d, f, c] of [[16, -0.2, '#F6F1E7'], [24, 0.45, PAL.teal], [27, -0.95, '#E08A2E'], [21, 0.95, PAL.navy]]) { const [x, z] = at(d, f); const p = folk({ top: c }); hardhat(p, c === '#F6F1E7' ? PAL.signal : PAL.offwhite); p.position.set(x, 0, z); p.rotation.y = Math.atan2(TGT.x - x, TGT.z - z) + (rnd() - 0.5); eng.push(p); }
  mesh(box(0.25, 0.32, 0.02), M(PAL.paper), 0, -0.05, 0.05, eng[0].userData.arms[0].userData.hand);
  { const [x, z] = at(10, 0.75); const g = prop('theodolite', x, z); for (let k = 0; k < 3; k++) { const l = mesh(new THREE.CylinderGeometry(0.02, 0.02, 1.5, 4), M('#A8703F'), Math.cos(k * 2.1) * 0.25, 0.7, Math.sin(k * 2.1) * 0.25, g); l.rotation.set(Math.sin(k * 2.1) * 0.2, 0, -Math.cos(k * 2.1) * 0.2); } mesh(box(0.2, 0.25, 0.3), M(PAL.signal), 0, 1.5, 0, g); }
  { const [x, z] = at(6, -0.8); cone(x, z); const [x2, z2] = at(6.5, 0.9); cone(x2, z2); }
  { const [x, z] = at(5.5, 0.1); const g = prop('site fence', x, z, Math.atan2(TGT.x - CAM.x, TGT.z - CAM.z) + Math.PI / 2); for (let k = -3; k <= 3; k++) mesh(box(0.06, 1.8, 0.06), M('#9AA2AA'), 0, 0.9, k * 1.1, g); const mesh2 = mesh(box(0.02, 1.6, 6.6), M('#C9CDD2', { transparent: true, opacity: 0.55 }), 0, 0.9, 0, g); mesh2.castShadow = false; }
  { const [x, z] = at(44, -0.9); const g = prop('site cabin', x, z, 0.5); mesh(box(6, 2.6, 2.4), M('#F3E6C8'), 0, 1.3, 0, g); mesh(box(1.2, 0.8, 0.05), M('#3A4B5C', { roughness: 0.2 }), 1.5, 1.6, 1.23, g); }
  { const [x, z] = at(40, 1.0); generator(x, z, 0.4); } for (const [d, f] of [[52, -0.4], [58, 0.5], [70, -0.8], [75, 0.9]]) { const [x, z] = at(d, f); if (Math.hypot(x, z) > 12) umbrellaPine(x, z, 1.0); }
  { const [x, z] = at(34, -1.0); const g = prop('stacked lead ingots on pallets', x, z, 0.3); mesh(box(1.3, 0.14, 1.3), woodM(), 0, 0.07, 0, g); mesh(box(1.1, 0.6, 1.1), M('#6E6A66', { metalness: 0.7, roughness: 0.45 }), 0, 0.45, 0, g); }
  const dust = motes([rigAt.x - 3, 0.2, rigAt.z - 3, rigAt.x + 3, 2.5, rigAt.z + 3], 120); sweep.push(dust); atmo('engineers at work');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); auger.rotation.y = t * 9; helix.forEach((f, k) => { f.rotation.y = t * 9 + k * 0.7; f.position.y = -2.5 + ((k * 0.6 + t * 0.4) % 6); });
    eng.forEach((p, k) => { standPose(p, t + k); p.userData.hd.rotation.y = 0.3 * Math.sin(t * 0.7 + k); }); eng[1].userData.arms[1].rotation.x = mix(-0.2, -1.6, sm(2, 3, t)) ;
    camera.position.copy(CAM).lerp(V(TGT.x, CAM.y, TGT.z), 0.08 * e); camera.lookAt(TGT); camera.fov = 52; camera.updateProjectionMatrix(); };
}

run(update, overlay);
