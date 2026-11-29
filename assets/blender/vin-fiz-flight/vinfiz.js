// The Vin Fiz flight: "The 84-Day Flight Across America". On This Day Short for 10 Dec 2026, wbt_kit.js + wbt_common.js, SKILL.md v1.2.
// A reconstruction: the plane, train, crowds and places are stylised; Cal Rodgers is a generic figure, not a likeness.
// Facts (Wikipedia "Calbraith Perry Rodgers", "Vin Fiz Flyer", read 29 Nov 2026): Wright Model EX biplane named after the Vin Fiz grape
//   soda (sponsor). Left Sheepshead Bay, Brooklyn, 17 Sep 1911; Hearst $50,000 prize for coast to coast in under 30 days. A three-car
//   special train followed with parts and mechanics. Around 70-75 stops, many crashes (one count 16). Pasadena (Tournament Park),
//   5 Nov 1911, 20,000 people, 19 days past the deadline. Long Beach, 10 Dec 1911, 84 days after setting off; taxied into the Pacific.
//   Only a few pieces of the original plane made the whole trip.
// Colour meaning: canvas cream = the plane's wings; grape purple = the Vin Fiz name; olive-green = the special train.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// A01 hook, WIDE (+16 deg, 56 deg FOV, follow pan). Location: farmland in the Midwest, autumn 1911.
//   Foreground: a split-rail fence, sunflowers. Hero: the Vin Fiz biplane flying. Midground: the special train on the line below,
//   telegraph poles, a farm with barn and windmill, haystacks, a wagon, cows, a farmer waving. Background: fields to the horizon,
//   tree belts, a grain elevator, a small town. Atmosphere: loco smoke, birds, crops moving.
// A02 the start, WIDE (+8 deg, 56 deg FOV, pan with the take-off). Location: Sheepshead Bay race track, Brooklyn, 17 Sep 1911.
//   Foreground: the rail of the track, a boater on a post. Hero: the plane lifting off. Midground: the crowd, grandstand, flags,
//   a motor car, photographers with tripods, a band stand. Background: the bay, sailboats, Brooklyn houses, chimneys.
//   Atmosphere: hats waved, flags, gulls, dust behind the plane.
// A03 the train, MEDIUM (+6 deg, 50 deg FOV, tracking alongside). Location: a prairie line, October 1911.
//   Foreground: telegraph pole, track ballast. Hero: the hangar car with spare wings and a mechanic. Midground: the locomotive,
//   coach, wheels, more mechanics, the plane overhead. Background: prairie, a farm, a water tower, hills. Atmosphere: smoke, steam.
// A04 the crashes, MEDIUM (+10 deg, 50 deg FOV, push-in). Location: a field after a crash.
//   Foreground: broken struts on the ground. Hero: the nosed-in biplane with a broken wing. Midground: mechanics carrying a new wing,
//   farmers watching, a horse and cart, the train beyond, a fence. Background: fields, barn, trees. Atmosphere: dust, a dog, birds.
// A05 Pasadena, WIDE (+12 deg, 56 deg FOV, slow push). Location: Tournament Park, Pasadena, 5 Nov 1911.
//   Foreground: palm trunk, a fence with bunting. Hero: the plane landing. Midground: the big crowd, motor cars, a grandstand,
//   flags, police on horses. Background: palms, the San Gabriel mountains, houses. Atmosphere: hats waved, dust, flags.
// A06 payoff, WIDE (+6 deg, 56 deg FOV, slow push). Location: Long Beach, 10 Dec 1911.
//   Foreground: sand, a beach umbrella pole. Hero: the plane rolling into the surf. Midground: crowd on the sand, the pier,
//   bathhouses, a lifeguard boat. Background: the ocean, ships, the coastline. Atmosphere: waves, gulls, hats waved.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, sky, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, prop, orbit, run, hero, atmo, composer } from './wbt_kit.js';
import { richSky, aim, skyFill, wideLight, contrast, texRows, ground, crows, pole, bareTree, evergreen, fence, barn, silo, farmhouse, hayBales, cow, elevator, woodM } from './wbt_common.js';

const S = SHOT;
window.SHOT_SIZE = { A01: 'wide', A02: 'wide', A03: 'medium', A04: 'medium', A05: 'wide', A06: 'wide' }[S] || 'wide';
let update = () => {}, overlay = () => {};
const sweep = [];
camera.near = 0.1; camera.far = 3000; camera.updateProjectionMatrix();
const CANVAS = '#F3E6C8', GRAPE = '#6B3A7A', TRAIN = '#4F6B3A';

function daySky() { sky('day', 200, 2200); richSky(['#4E98DC', '#7DB6E8', '#B3D9F2', '#F2E2C4'], 900); wideLight(); contrast(0.85); }
const fields = (base = '#C9A66B', rep = 260) => texRows(base, 'rgba(120,90,50,0.45)', 12, rep);
function plane(name = 'Vin Fiz biplane') { const g = prop(name, 0, 0); const wingT = canvasTex(512, 64, (c) => { c.fillStyle = CANVAS; c.fillRect(0, 0, 512, 64); c.strokeStyle = 'rgba(150,120,80,0.6)'; c.lineWidth = 2; for (let x = 0; x < 512; x += 16) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 64); c.stroke(); } c.fillStyle = GRAPE; c.font = '900 40px Arial'; c.textAlign = 'center'; c.fillText('VIN FIZ', 256, 46); });
  const wm = new THREE.MeshStandardMaterial({ map: wingT, roughness: 0.8, side: THREE.DoubleSide });
  for (const y of [0.9, 2.5]) { const w = mesh(box(9.8, 0.06, 1.7), wm, 0, y, 0, g); }
  for (let k = -4; k <= 4; k += 1.6) for (const z of [-0.7, 0.7]) mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.6, 4), M(PAL.wood), k, 1.7, z, g);
  for (const s of [-1, 1]) { const pr = new THREE.Group(); pr.position.set(s * 1.4, 1.7, -1.1); g.add(pr); mesh(box(2.4, 0.12, 0.05), M(PAL.wood), 0, 0, 0, pr); g.userData['prop' + s] = pr; }
  for (const s of [-1, 1]) mesh(new THREE.CylinderGeometry(0.02, 0.02, 4.2, 4), M(PAL.wood), s * 0.6, 1.4, -2.9, g).rotation.x = Math.PI / 2;
  mesh(box(2.4, 0.05, 0.8), wm, 0, 1.4, -5.0, g); mesh(box(0.05, 1.0, 0.8), wm, 0, 1.9, -5.0, g);
  mesh(box(0.3, 0.05, 1.4), wm, 0, 1.0, 2.2, g); for (const s of [-1, 1]) mesh(box(0.06, 0.06, 3.0), M(PAL.wood), s * 0.6, 0.15, 0.4, g);
  for (const s of [-1, 1]) { const w = mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.08, 10), M(PAL.charcoal), s * 0.6, 0.22, 0.4, g); w.rotation.z = Math.PI / 2; }
  mesh(box(0.5, 0.5, 0.6), M('#6E6A66', { metalness: 0.5 }), 0.4, 1.2, -0.6, g);
  const pilot = person({ height: 1.75, skin: PAL.skin[1], hair: PAL.hair[2], top: '#A8703F', bottom: PAL.charcoal, parent: g }); pilot.position.set(-0.3, 0.95, 0.2); pilot.userData.legs.forEach((l) => { l.rotation.x = -1.45; l.scale.y = 0.55; }); pilot.userData.hips.position.y = 0.45; pilot.userData.body.position.y = 0.45;
  mesh(new THREE.CylinderGeometry(0.15, 0.17, 0.05, 10), M('#3B2A20'), 0, 0.2, 0.02, pilot.userData.hd);
  g.userData.spin = (t) => { g.userData['prop-1'].rotation.z = t * 40; g.userData['prop1'].rotation.z = -t * 40; }; return g; }
function loco(x, z, ry = 0) { const g = prop('locomotive', x, z, ry); const boiler = mesh(new THREE.CylinderGeometry(0.85, 0.85, 6, 12), M('#3E4A5C', { metalness: 0.4, roughness: 0.5 }), 0, 1.9, 0.5, g); boiler.rotation.x = Math.PI / 2;
  mesh(box(2.4, 2.4, 2.4), M('#3E4A5C'), 0, 2.2, -2.6, g); mesh(box(2.6, 0.2, 2.6), M(PAL.brick), 0, 3.5, -2.6, g); mesh(new THREE.CylinderGeometry(0.3, 0.4, 1.2, 8), M('#33363B'), 0, 3.2, 2.6, g); mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.5, 8), M(PAL.golden, { metalness: 0.6 }), 0, 2.9, 0.8, g);
  mesh(box(2.4, 0.3, 8.6), M(PAL.brick), 0, 0.9, 0, g); for (let k = 0; k < 3; k++) for (const s of [-1, 1]) { const w = mesh(new THREE.CylinderGeometry(0.65, 0.65, 0.15, 12), M(PAL.brick), s * 1.1, 0.7, 2 - k * 1.5, g); w.rotation.z = Math.PI / 2; }
  mesh(new THREE.ConeGeometry(0.9, 1.0, 4), M('#5E5A58'), 0, 0.5, 4.3, g).rotation.x = Math.PI / 2; return g; }
const plankM = {}; function planks(col) { return plankM[col] || (plankM[col] = new THREE.MeshStandardMaterial({ roughness: 0.85, map: canvasTex(256, 256, (c) => { c.fillStyle = col; c.fillRect(0, 0, 256, 256); for (let x = 0; x < 256; x += 16) { c.fillStyle = `rgba(0,0,0,${0.08 + rnd() * 0.14})`; c.fillRect(x, 0, 2, 256); c.fillStyle = `rgba(255,255,255,${rnd() * 0.1})`; c.fillRect(x + 3, 0, 10, 256); } for (let i = 0; i < 90; i++) { c.fillStyle = 'rgba(60,40,20,0.25)'; c.fillRect(rnd() * 256, rnd() * 256, 3, 1 + rnd() * 6); } c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(0, 0, 256, 6); c.fillRect(0, 250, 256, 6); }) })); }
function car(x, z, ry = 0, kind = 'coach') { const g = prop(kind === 'hangar' ? 'hangar car' : 'coach', x, z, ry); const L = 12;
  { const bm = planks(kind === 'hangar' ? '#C9A66B' : TRAIN); bm.map.wrapS = bm.map.wrapT = THREE.RepeatWrapping; bm.map.repeat.set(3, 1); mesh(box(2.8, 2.8, L), bm, 0, 2.4, 0, g); } mesh(box(3.0, 0.25, L + 0.2), M('#5E5A58'), 0, 3.9, 0, g);
  if (kind === 'hangar') { const t = canvasTex(512, 96, (c) => { c.fillStyle = '#C9A66B'; c.fillRect(0, 0, 512, 96); c.fillStyle = GRAPE; c.font = '900 64px Arial'; c.textAlign = 'center'; c.fillText('VIN FIZ', 256, 72); }); const sgn = new THREE.Mesh(new THREE.PlaneGeometry(6, 1.1), new THREE.MeshStandardMaterial({ map: t })); sgn.position.set(1.42, 2.9, 0); sgn.rotation.y = Math.PI / 2; g.add(sgn); mesh(box(0.05, 2, 3), planks('#8A6A4A'), 1.42, 2.0, -3.6, g); for (let k = 0; k < 5; k++) mesh(box(0.06, 0.08, 11.6), M('#5E4A3A'), 1.43, 1.2 + k * 0.6, 0, g); }
  else for (let k = 0; k < 6; k++) mesh(box(0.05, 0.7, 1.0), M('#BFD8F0', { roughness: 0.2 }), 1.42, 2.8, -4.5 + k * 1.8, g);
  for (const zz of [-L / 2 + 1.5, L / 2 - 1.5]) for (const s of [-1, 1]) { const w = mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.15, 10), M('#5E5A58'), s * 1.0, 0.5, zz, g); w.rotation.z = Math.PI / 2; } return g; }
function track(x0, z0, x1, z1) { const g = new THREE.Group(); world.add(g); const L = Math.hypot(x1 - x0, z1 - z0), a = Math.atan2(x1 - x0, z1 - z0); g.position.set((x0 + x1) / 2, 0, (z0 + z1) / 2); g.rotation.y = a;
  const bal = new THREE.Mesh(new THREE.PlaneGeometry(4, L), new THREE.MeshStandardMaterial({ map: texRows('#8C847A', 'rgba(60,55,50,0.4)', 4, Math.round(L / 6)), roughness: 0.95 })); bal.rotation.x = -Math.PI / 2; bal.position.y = 0.03; bal.receiveShadow = true; g.add(bal);
  for (const s of [-0.72, 0.72]) mesh(box(0.08, 0.12, L), M('#8C9AA6', { metalness: 0.6 }), s, 0.18, 0, g); const ties = new THREE.InstancedMesh(box(2.4, 0.1, 0.25), M('#6B4A2E'), Math.round(L / 0.8)); const o = new THREE.Object3D(); for (let i = 0; i < ties.count; i++) { o.position.set(0, 0.08, -L / 2 + i * 0.8); o.updateMatrix(); ties.setMatrixAt(i, o.matrix); } g.add(ties); return g; }
function smokePlume(src, n = 24, name = 'loco smoke') { const pf = []; for (let i = 0; i < n; i++) { const m = mesh(blob(0.6, 1, 0.25), M(i % 2 ? '#E8E4DA' : '#C9C3B8', { roughness: 1, transparent: true, opacity: 0.9 }), 0, 0, 0); m.castShadow = false; pf.push({ m, k: i / n }); } atmo(name);
  return (t, drift = V(0, 0, -6)) => pf.forEach((p) => { const a = (t * 0.5 + p.k) % 1; p.m.position.copy(src()).add(V(Math.sin(p.k * 9) * a, 1 + a * 5, 0)).add(drift.clone().multiplyScalar(a)); p.m.scale.setScalar(0.6 + a * 3); p.m.material.opacity = 0.9 * (1 - a); }); }
function folk1911(o = {}) { const woman = rnd() < 0.4; return person({ height: woman ? 1.6 : 1.72, skin: PAL.skin[Math.floor(rnd() * 4)], hair: PAL.hair[1 + Math.floor(rnd() * 4)], top: [PAL.offwhite, PAL.navy, '#6E8496', '#A8703F', '#B65E48', PAL.cream][Math.floor(rnd() * 6)], bottom: woman ? ['#2E4566', '#6B3A7A', '#5E5A58'][Math.floor(rnd() * 3)] : PAL.charcoal, longHair: woman, bun: woman, hat: woman ? undefined : (rnd() < 0.5 ? 'boater' : 'fedora'), hatCol: '#5E4A3A', ...o }); }
function crowd(n, cx, cz, w, d, face = Math.PI) { const out = []; for (let i = 0; i < n; i++) { const p = folk1911(); p.position.set(cx + (rnd() - 0.5) * w, 0, cz + (rnd() - 0.5) * d); p.rotation.y = face + (rnd() - 0.5) * 0.6; p.userData.ph = rnd() * 6; p.userData.wave = rnd() < 0.35; out.push(p); } atmo('hats waved'); return out; }
const animCrowd = (list, t) => list.forEach((p) => { standPose(p, t + p.userData.ph); if (p.userData.wave) p.userData.arms[1].rotation.x = -2.6 + 0.4 * Math.sin(t * 5 + p.userData.ph); });
function windmill(x, z) { const g = prop('windmill', x, z); for (const a of [0.8, 2.4, 3.9, 5.5]) { const l = mesh(new THREE.CylinderGeometry(0.06, 0.1, 9, 4), M(PAL.wood), Math.cos(a) * 0.8, 4.5, Math.sin(a) * 0.8, g); l.rotation.set(Math.sin(a) * 0.08, 0, -Math.cos(a) * 0.08); }
  const hub = new THREE.Group(); hub.position.set(0, 9.2, 0.4); g.add(hub); for (let k = 0; k < 12; k++) { const b = mesh(box(0.25, 1.6, 0.04), M(PAL.offwhite), 0, 0.9, 0, hub); b.geometry.translate(0, 0, 0); b.parent.rotation.z = 0; const p = new THREE.Group(); p.rotation.z = k * Math.PI / 6; hub.add(p); p.add(b); } sweep.push((t) => (hub.rotation.z = t * 1.2)); atmo('windmill turning'); return g; }
function palm(x, z, s = 1, name = 'palm') { const g = prop(name, x, z); g.scale.setScalar(s); mesh(new THREE.CylinderGeometry(0.22, 0.32, 9, 6), M('#8A6A4A'), 0, 4.5, 0, g); for (let k = 0; k < 8; k++) { const l = mesh(box(0.5, 0.06, 3.4), M(k % 2 ? PAL.forest : PAL.leaf), Math.cos(k * 0.8) * 1.3, 9, Math.sin(k * 0.8) * 1.3, g); l.rotation.y = -k * 0.8; l.rotation.x = 0.45; } return g; }
function mountains(at, n, d0, d1, col = '#8A8FA8') { for (let i = 0; i < n; i++) { const [x, z] = at(mix(d0, d1, rnd()), (rnd() - 0.5) * 3.2); const g = prop('mountain', x, z); const m = mesh(new THREE.ConeGeometry(160 + rnd() * 120, 180 + rnd() * 140, 6), M(col), 0, 60, 0, g); m.rotation.y = rnd(); } }

// ---------------------------------------------------------------- shots
if (S === 'A01' || S === 'A03') {
  daySky(); ground(fields(), 3000, 3000); const A1 = S === 'A01'; const CAM = A1 ? V(-6, 3.2, 40) : V(-20, 2.6, 2), TGT = A1 ? V(10, 9, -40) : V(0, 3, -2), at = aim(CAM, TGT);
  track(0, 400, 0, -800); const trainZ = (t) => (A1 ? -40 - t * 3.2 : -15.4 - t * 1.6); const lc = loco(0, 0, Math.PI); const c1 = car(0, 0, Math.PI, 'coach'); const c2 = car(0, 0, Math.PI, 'hangar'); if (!A1) hero(c2);
  const mech = folk1911({ top: PAL.navy, hat: 'fedora' }); mech.userData.prop = false; c2.add(mech); mech.position.set(1.0, 3.95, 3); mech.rotation.y = Math.PI / 2;
  { const g = new THREE.Group(); c2.add(g); for (let k = 0; k < 2; k++) { const w = mesh(box(0.1, 1.6, 5), M(CANVAS), 1.0 - k * 0.3, 4.9, -1, g); } }
  const pl = plane(); if (A1) hero(pl); const smoke = smokePlume(() => lc.position.clone().add(V(0, 3.6, -2.6)));
  for (let i = 0; i < 14; i++) pole(4.2, 120 - i * 30);
  barn(-40, -60, 0.4, 1); silo(-30, -72, 1); farmhouse(-55, -40, 0.6, 1); windmill(-24, -36); hayBales(30, -20, 0.2); hayBales(-20, 10, 1.1);
  { const g = prop('farm wagon', 22, 4, 0.5); mesh(box(1.8, 0.6, 3.6), woodM(), 0, 1.0, 0, g); for (const [x, z2] of [[-0.9, 1.2], [0.9, 1.2], [-0.9, -1.2], [0.9, -1.2]]) { const w = mesh(new THREE.TorusGeometry(0.5, 0.06, 4, 10), M('#5E4A3A'), x, 0.5, z2, g); w.rotation.y = Math.PI / 2; } }
  const cows = [[16, -14, 0.5], [19, -10, 2], [13, -9, -1]].map(([x, z, r], k) => cow(x, z, r, k % 2 ? '#3B2A20' : '#6B4A2E'));
  const farmer = folk1911({ top: '#6E8496', hat: 'boater' }); farmer.position.set(A1 ? -8 : 10, 0, A1 ? 22 : -10); farmer.rotation.y = A1 ? 2.4 : -1.2;
  for (let i = 0; i < 30; i++) { const [x, z] = at(mix(120, 500, rnd()), (rnd() - 0.5) * 3); (rnd() < 0.5 ? bareTree : evergreen)(x, z, 3 + rnd() * 2); }
  { const [x, z] = at(700, 0.3); elevator(x, z, 2.4); } for (let i = 0; i < 6; i++) { const [x, z] = at(600 + rnd() * 200, -1 + rnd() * 2); farmhouse(x, z, rnd(), 2.4); }
  skyFill(at, A1 ? 3.2 : 2.6, 4, 110, 160, 1400, 1, 48);
  if (A1) { { const [x, z] = at(5, -0.75); fence(x - 3, z, x + 3, z - 1, 'split-rail fence'); } { const [x, z] = at(6, 0.8); const g = prop('sunflowers', x, z); for (let k = 0; k < 6; k++) { mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.8, 4), M(PAL.leaf), k * 0.3, 0.9, (k % 2) * 0.3, g); mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.06, 10), M(PAL.golden), k * 0.3, 1.85, (k % 2) * 0.3 + 0.05, g).rotation.x = 1.2; } } }
  else { { const [x, z] = at(6, -0.35); fence(x - 1, z - 2, x + 1, z + 2, 'split-rail fence'); } { const [x, z] = at(8, 0.4); const g = prop('milk churns', x, z); for (let k = 0; k < 3; k++) mesh(new THREE.CylinderGeometry(0.25, 0.3, 0.9, 8), M('#B8C0C8', { metalness: 0.4 }), k * 0.6, 0.45, 0, g); }
    for (const [d, l, nm] of [[30, -0.5, 'water tower'], [34, 0.6, 'depot shed'], [40, 0.9, 'signal post'], [45, -0.9, 'freight wagon'], [28, 0.95, 'handcar']]) { const [x, z] = at(d, l); const g = prop(nm, x, z, rnd()); mesh(box(nm === 'signal post' ? 0.3 : 3, nm === 'water tower' ? 7 : (nm === 'signal post' ? 6 : 2.6), 3), M([PAL.brick, '#C9A66B', PAL.offwhite, TRAIN, '#8A6A4A'][Math.floor(d) % 5]), 0, nm === 'water tower' ? 3.5 : 1.3, 0, g); }
    for (let i = 0; i < 14; i++) (i % 3 ? evergreen : bareTree)(26 + rnd() * 20, -40 + i * 4.5, 2.6 + rnd()); for (let i = 0; i < 4; i++) hayBales(18 + rnd() * 8, -30 + i * 10, rnd());
    { const g = prop('crate stack', -9.2, -1.6, 0.3); for (let k = 0; k < 3; k++) mesh(box(0.9, 0.7, 0.9), planks('#A8703F'), (k % 2) * 0.95, 0.35 + (k > 1 ? 0.7 : 0), 0, g); }
    { const g = prop('telegraph pole', 4.2, 9.5); mesh(new THREE.CylinderGeometry(0.12, 0.16, 8, 6), M('#6B4A2E'), 0, 4, 0, g); mesh(box(1.8, 0.1, 0.1), M('#6B4A2E'), 0, 7.4, 0, g); } }
  sweep.push(crows(6, V(-40, 14, -20), V(40, 18, -40), 0.5, 6, 0)); atmo('crops moving');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const z = trainZ(t); lc.position.set(0, 0, z - 6); c1.position.set(0, 0, z + 6.5); c2.position.set(0, 0, z + 19);
    smoke(t, V(0, 1, 8)); standPose(mech, t); mech.userData.arms[1].rotation.x = -1.2; standPose(farmer, t); farmer.userData.arms[1].rotation.x = -2.6 + 0.4 * Math.sin(t * 5);
    pl.userData.spin(t); if (A1) { renderer.toneMappingExposure = 0.92; pl.position.set(mix(-30, 40, t / 7), 22 + Math.sin(t) * 0.5, -60 - t * 3); pl.rotation.set(0.04, -Math.PI / 2 - 0.2, 0.06 * Math.sin(t)); camera.position.copy(CAM); camera.lookAt(pl.position.clone().lerp(V(0, 6, -50), 0.45)); camera.fov = 56; }
    else { pl.position.set(3, 10, z + 14); pl.rotation.set(0.02, Math.PI, 0.03 * Math.sin(t)); camera.position.copy(CAM).lerp(V(-14, 2.4, 2), e); camera.lookAt(0, 5.2, z + 19); camera.fov = 50; }
    camera.updateProjectionMatrix(); };
}

if (S === 'A02' || S === 'A05') {
  daySky(); const B = S === 'A02'; ground(B ? texRows('#98A85C', 'rgba(70,90,40,0.3)', 8, 240) : fields('#C9B27A', 240), 3000, 3000);
  const CAM = B ? V(6, 2.0, 22) : V(-10, 2.4, 40), TGT = V(0, 4, -20), at = aim(CAM, TGT); if (B) contrast(0.6);
  { const g = new THREE.Group(); world.add(g); const tr = new THREE.Mesh(new THREE.RingGeometry(60, 70, 48), new THREE.MeshStandardMaterial({ map: texRows('#B89870', 'rgba(110,80,50,0.45)', 6, 30), roughness: 0.95 })); tr.rotation.x = -Math.PI / 2; tr.position.set(0, 0.02, -40); tr.receiveShadow = true; g.add(tr); }
  const pl = plane(); hero(pl); const people = crowd(B ? 46 : 70, B ? -16 : 0, B ? 6 : 4, B ? 22 : 44, 8, B ? Math.PI / 2 + 0.4 : Math.PI); if (B) { people.push(...crowd(30, 22, 2, 16, 6, -Math.PI / 2 - 0.4)); for (let i = 0; i < 30; i++) evergreen(-20 + i * 5 + rnd() * 3, -90 - rnd() * 50, 3 + rnd() * 2); for (let i = 0; i < 6; i++) { const g = prop('Brooklyn house', 20 + i * 14, -70 - rnd() * 20, rnd()); mesh(box(8, 9 + rnd() * 6, 7), M([PAL.brick, '#C9A66B', PAL.offwhite][i % 3]), 0, 5, 0, g); } }
  { const g = prop('grandstand', B ? -36 : 30, B ? -10 : -36, B ? Math.PI / 2 : -0.6); for (let k = 0; k < 6; k++) mesh(box(30, 0.8, 1.6), M(k % 2 ? PAL.offwhite : '#D9D2C5'), 0, 0.4 + k * 0.8, -k * 1.6, g); mesh(box(30, 0.3, 12), M(PAL.brick), 0, 7.4, -4, g); for (let k = 0; k < 7; k++) mesh(new THREE.CylinderGeometry(0.12, 0.12, 7, 6), M(PAL.offwhite), -15 + k * 5, 3.6, 0.5, g); for (let i = 0; i < 40; i++) { const p = folk1911(); p.userData.prop = false; g.add(p); p.position.set(-14 + rnd() * 28, 0.8 + (i % 6) * 0.8, -(i % 6) * 1.6); p.rotation.y = 0; } }
  for (const [x, z] of [[-6, -8], [6, -12], [16, -4]]) { const g = prop('bunting flagpole', x, z); mesh(new THREE.CylinderGeometry(0.06, 0.08, 7, 6), M(PAL.offwhite), 0, 3.5, 0, g); const f = mesh(box(1.4, 0.8, 0.02), M(rnd() < 0.5 ? PAL.brick : PAL.navy), 0.7, 6.4, 0, g); sweep.push((t) => (f.rotation.y = 0.25 * Math.sin(t * 3 + x))); } atmo('flags');
  { const g = prop('motor car', B ? 4 : -14, B ? 16 : 14, 0.6); mesh(box(1.7, 0.7, 3.6), planks(B ? '#B65E48' : PAL.navy), 0, 0.9, 0, g); mesh(box(1.75, 0.1, 3.65), M(PAL.golden, { metalness: 0.6 }), 0, 1.25, 0, g); mesh(box(1.5, 0.5, 1.2), planks('#5E3E22'), 0, 1.5, -0.8, g); for (let k = 0; k < 3; k++) mesh(box(1.4, 0.08, 0.1), M('#8A5A30'), 0, 1.35 + k * 0.15, -0.18, g); mesh(box(1.6, 0.05, 0.06), M(PAL.golden, { metalness: 0.6 }), 0, 2.0, 0.3, g); for (const sx of [-0.78, 0.78]) mesh(box(0.05, 0.8, 0.06), M(PAL.golden, { metalness: 0.6 }), sx, 1.6, 0.3, g); mesh(box(1.5, 0.7, 0.02), M('#BFD8F0', { transparent: true, opacity: 0.35, roughness: 0.1 }), 0, 1.6, 0.3, g); for (const [x, z2] of [[-0.85, 1.2], [0.85, 1.2], [-0.85, -1.2], [0.85, -1.2]]) { const w = mesh(new THREE.TorusGeometry(0.4, 0.08, 4, 12), M(PAL.charcoal), x, 0.45, z2, g); w.rotation.y = Math.PI / 2; } }
  { const g = prop('photographer with tripod', B ? 2 : -6, B ? 10 : 18, 0.4); for (const a of [0, 2.1, 4.2]) { const l = mesh(new THREE.CylinderGeometry(0.02, 0.02, 1.5, 4), M(PAL.wood), Math.cos(a) * 0.25, 0.7, Math.sin(a) * 0.25, g); l.rotation.set(Math.sin(a) * 0.2, 0, -Math.cos(a) * 0.2); } mesh(box(0.35, 0.3, 0.45), M('#3B2A20'), 0, 1.5, 0, g); }
  if (B) { const g = prop('band stand', 22, -14); mesh(new THREE.CylinderGeometry(3, 3, 0.8, 8), M(PAL.offwhite), 0, 0.4, 0, g); for (let k = 0; k < 8; k++) mesh(new THREE.CylinderGeometry(0.08, 0.08, 3, 5), M(PAL.offwhite), Math.cos(k * 0.785) * 2.8, 2.3, Math.sin(k * 0.785) * 2.8, g); const r = mesh(new THREE.ConeGeometry(3.4, 1.6, 8), M(PAL.brick), 0, 4.6, 0, g); }
  if (B) { const sea = new THREE.Mesh(new THREE.PlaneGeometry(4000, 1600), new THREE.MeshStandardMaterial({ map: texRows('#3F8FB8', 'rgba(220,240,250,0.35)', 30, 60), roughness: 0.3 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, 0.05, -1000); world.add(sea);
    for (let i = 0; i < 6; i++) { const [x, z] = at(260 + rnd() * 300, (rnd() - 0.5) * 2.6); const g = prop('sailboat', x, z); mesh(box(2, 1, 6), M(PAL.offwhite), 0, 0.5, 0, g); mesh(new THREE.ConeGeometry(2.4, 8, 3), M(PAL.cream), 0, 5, 0, g); }
    for (let i = 0; i < 10; i++) { const [x, z] = at(mix(120, 200, rnd()), (rnd() - 0.5) * 3); const g = prop('Brooklyn house', x, z, rnd()); mesh(box(8, 9 + rnd() * 6, 7), M([PAL.brick, '#C9A66B', PAL.offwhite][i % 3]), 0, 5, 0, g); mesh(box(0.8, 3, 0.8), M(PAL.brick), 2, 13, 0, g); } }
  else { mountains(at, 9, 700, 1400); for (let i = 0; i < 14; i++) { const [x, z] = at(mix(60, 180, rnd()), (rnd() - 0.5) * 3); palm(x, z, 1.3 + rnd() * 0.5, 'palm row'); } for (let i = 0; i < 8; i++) { const [x, z] = at(mix(200, 320, rnd()), (rnd() - 0.5) * 3); const g = prop('house', x, z, rnd()); mesh(box(9, 6, 8), M([PAL.offwhite, PAL.cream, PAL.sandstone][i % 3]), 0, 3, 0, g); const r = mesh(new THREE.ConeGeometry(7, 3, 4), M(PAL.brick), 0, 7.4, 0, g); r.rotation.y = Math.PI / 4; }
    const mounted = folk1911({ top: PAL.navy, hat: 'fedora' }); mounted.position.set(12, 0, 10); { const g = prop('police horse', 12, 10, 0.6); mesh(box(0.6, 0.8, 2.0), M('#6B4A2E'), 0, 1.4, 0, g); mesh(box(0.35, 0.8, 0.5), M('#6B4A2E'), 0, 2.0, 1.1, g); for (const [x, z] of [[-0.2, 0.8], [0.2, 0.8], [-0.2, -0.8], [0.2, -0.8]]) mesh(box(0.12, 1.0, 0.12), M('#5E3E22'), x, 0.5, z, g); } mounted.position.y = 1.0; mounted.userData.legs.forEach((l) => (l.rotation.x = -1.2)); }
  { const [x, z] = at(5, -0.8); const g = prop(B ? 'track rail' : 'bunting fence', x, z, 0.3); for (let k = 0; k < 6; k++) mesh(box(0.1, 1.1, 0.1), M(PAL.offwhite), k * 0.9, 0.55, 0, g); mesh(box(5, 0.08, 0.08), M(PAL.offwhite), 2.2, 1.05, 0, g); if (!B) for (let k = 0; k < 5; k++) mesh(new THREE.ConeGeometry(0.2, 0.35, 3), M([PAL.brick, PAL.offwhite, PAL.navy][k % 3]), k * 1.0, 0.85, 0.05, g).rotation.x = Math.PI; }
  { const [x, z] = at(7, 0.8); if (B) { const g = prop('post with a boater', x, z); mesh(new THREE.CylinderGeometry(0.06, 0.06, 1.3, 5), M(PAL.wood), 0, 0.65, 0, g); mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.03, 10), M('#E8D49A'), 0, 1.32, 0, g); } else palm(x - 2, z, 0.8, 'palm trunk'); }
  for (let i = 0; i < 8; i++) { const [x, z] = at(mix(36, 70, rnd()), (rnd() - 0.5) * 2.6); const g = prop(i % 2 ? 'canvas tent' : 'parked motor car', x, z, rnd()); if (i % 2) { mesh(new THREE.ConeGeometry(2.6, 3, 4), M([PAL.offwhite, '#F2E2C4'][i % 4 > 1 ? 1 : 0]), 0, 1.5, 0, g).rotation.y = Math.PI / 4; } else { mesh(box(1.7, 0.8, 3.6), M([PAL.navy, PAL.brick, '#2E5E4E'][i % 3]), 0, 0.9, 0, g); mesh(box(1.6, 0.7, 1.4), M('#3B3A38'), 0, 1.6, -0.4, g); } }
  for (let i = 0; i < 26; i++) { const [x, z] = at(mix(90, 160, rnd()), (rnd() - 0.5) * 3.4); (B ? evergreen : palm)(x, z, B ? 3 + rnd() * 2 : 1.2 + rnd() * 0.4); }
  for (let i = 0; i < 4; i++) { const [x, z] = at(mix(40, 70, rnd()), (rnd() - 0.5) * 2.4); const g = prop('horse carriage', x, z, rnd() * 6); mesh(box(1.6, 1.2, 2.6), planks(['#3B2A20', PAL.navy, '#6B3A7A'][i % 3]), 0, 1.3, 0, g); mesh(box(0.6, 0.8, 2.0), M('#8A5A30'), 0, 1.4, 2.8, g); }
  skyFill(at, 2.2, 4, 110, 160, 1400, 0.5, 48); sweep.push(crows(5, V(-40, 16, -30), V(40, 20, -10), 0.5, 6, 0));
  const dust = []; for (let k = 0; k < 14; k++) { const m = mesh(blob(0.4, 1, 0.2), M('#D8C08A', { transparent: true, opacity: 0.6 }), 0, 0, 0); m.castShadow = false; dust.push(m); } atmo('dust behind the plane');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); animCrowd(people, t); pl.userData.spin(t);
    if (B) { const x = mix(-20, 30, t / 7), y = Math.max(0, (t - 2.5) * 1.4) ** 1.4 * 0.6; pl.position.set(x, y, -6); pl.rotation.set(-Math.min(0.15, y * 0.05), Math.PI / 2, 0); }
    else { const k = t / 7; pl.position.set(mix(-24, 8, k), Math.max(0, 9 * (1 - k * 1.4)), -8); pl.rotation.set(0.05, Math.PI / 2, 0); }
    dust.forEach((m, k) => { const a = (t * 0.8 + k / 14) % 1; m.position.set(pl.position.x - 3 - a * 6, 0.3 + a, pl.position.z + (k % 3 - 1) * 0.6); m.scale.setScalar(0.5 + a * 2); m.material.opacity = 0.6 * (1 - a) * (pl.position.y < 1.5 ? 1 : 0); });
    if (B) renderer.toneMappingExposure = 0.9; camera.position.copy(CAM).lerp(V(0, 3, 0), 0.06 * e); camera.lookAt(mix(pl.position.x, 0, B ? 0.15 : 0.3), 3.4, -8); camera.fov = 56; camera.updateProjectionMatrix(); };
}

if (S === 'A04') {
  daySky(); ground(fields('#B89A60', 260), 3000, 3000); const CAM = V(4, 2.0, 12), at = aim(CAM, V(0, 1, 0));
  const pl = plane('crashed biplane'); hero(pl); pl.rotation.set(0.5, 0.6, 0.18); pl.position.set(0, -0.6, 0);
  { const wing = pl.children[1]; wing.rotation.z = 0.35; wing.position.x -= 0.4; }
  for (let k = 0; k < 6; k++) { const [x, z] = at(4 + rnd() * 6, (rnd() - 0.5) * 2); const g = prop('broken strut', x, z, rnd() * 6); mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.2 + rnd(), 4), M(PAL.wood), 0, 0.05, 0, g).rotation.z = Math.PI / 2; }
  { const [x, z] = at(3.4, -0.5); const g = prop('torn canvas', x, z, 0.4); const m = mesh(box(1.4, 0.03, 0.9), M(CANVAS), 0, 0.05, 0, g); m.rotation.z = 0.1; }
  const carriers = [0, 1].map((k) => { const p = folk1911({ top: PAL.navy, hat: 'fedora' }); return p; }); const newWing = prop('new wing', 0, 0); mesh(box(5, 0.06, 1.6), M(CANVAS), 0, 0, 0, newWing);
  const watchers = [[-5, -3, 0.8], [-6, -1.6, 1.0], [6.4, -4, -0.9]].map(([x, z, r]) => { const p = folk1911(); p.position.set(x, 0, z); p.rotation.y = r; return p; });
  { const g = prop('horse and cart', -9, -8, 0.4); mesh(box(0.6, 0.8, 2.0), M('#8A5A30'), 0, 1.4, 1.8, g); mesh(box(0.35, 0.8, 0.5), M('#8A5A30'), 0, 2.0, 3.0, g); for (const [x, z] of [[-0.2, 2.6], [0.2, 2.6], [-0.2, 1.0], [0.2, 1.0]]) mesh(box(0.12, 1.0, 0.12), M('#6B4A2E'), x, 0.5, z, g); mesh(box(1.8, 0.6, 2.4), woodM(), 0, 1.0, -0.6, g); for (const s of [-1, 1]) { const w = mesh(new THREE.TorusGeometry(0.55, 0.06, 4, 10), M('#5E4A3A'), s * 0.95, 0.55, -0.6, g); w.rotation.y = Math.PI / 2; } }
  track(-30, 200, -30, -400); const lc = loco(-30, -40, 0); const c2 = car(-30, -26, 0, 'hangar'); car(-30, -13, 0, 'coach'); fence(-60, -20, 60, -24, 'field fence');
  barn(30, -70, -0.4, 1); silo(42, -80, 1); for (let i = 0; i < 16; i++) { const [x, z] = at(mix(80, 300, rnd()), (rnd() - 0.5) * 3); (rnd() < 0.5 ? bareTree : evergreen)(x, z, 2.6); }
  { const g = prop('dog', 3.2, 3.6, -0.8); mesh(box(0.3, 0.35, 0.8), M('#D8B58A'), 0, 0.45, 0, g); mesh(box(0.25, 0.25, 0.3), M('#D8B58A'), 0, 0.7, 0.45, g); for (const [x, z] of [[-0.1, 0.3], [0.1, 0.3], [-0.1, -0.3], [0.1, -0.3]]) mesh(box(0.08, 0.3, 0.08), M('#A8703F'), x, 0.15, z, g); } atmo('dog');
  const smoke = smokePlume(() => lc.position.clone().add(V(0, 3.6, 2.6))); skyFill(at, 2, 4, 110, 160, 1400, 1, 48); sweep.push(crows(5, V(-30, 12, -40), V(30, 18, -60), 0.5, 6, 0));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); smoke(t, V(2, 1, 0)); const k = clamp(t / 7); const p0 = V(-12, 0, -14), p1 = V(-3.2, 0, -3.0);
    carriers.forEach((p, j) => { const q = p0.clone().lerp(p1, k).add(V(j ? 2.4 : -2.4, 0, j ? -0.8 : 0.8)); p.position.copy(q); p.rotation.y = Math.atan2(p1.x - p0.x, p1.z - p0.z); standPose(p, t); p.userData.arms.forEach((a) => (a.rotation.x = -2.8)); p.userData.legs[0].rotation.x = 0.3 * Math.sin(t * 6 + j); p.userData.legs[1].rotation.x = -0.3 * Math.sin(t * 6 + j); });
    newWing.position.copy(p0.clone().lerp(p1, k)).add(V(0, 2.1, 0)); newWing.rotation.y = Math.atan2(p1.x - p0.x, p1.z - p0.z) + Math.PI / 2;
    watchers.forEach((p, j) => { standPose(p, t + j); p.userData.hd.rotation.y = 0.2 * Math.sin(t * 0.6 + j); });
    camera.position.copy(CAM).lerp(V(0, 1.4, 0), 0.1 * e); camera.lookAt(-1.4, 1.0, -2); camera.fov = 50; camera.updateProjectionMatrix(); };
}

if (S === 'A06') {
  daySky(); const CAM = V(-4, 5.5, 15), at = aim(CAM, V(0, 0, -30));
  const sandT = texRows('#E2C892', 'rgba(150,120,80,0.35)', 6, 200); ground(sandT, 3000, 3000);
  const seaT = texRows('#3F8FB8', 'rgba(230,245,250,0.45)', 40, 80); const sea = new THREE.Mesh(new THREE.PlaneGeometry(5000, 2500), new THREE.MeshStandardMaterial({ map: seaT, roughness: 0.3 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, 0.2, -1250 - 4); world.add(sea);
  const foam = []; for (let k = 0; k < 4; k++) { const f = mesh(box(400, 0.05, 0.8), M('#F6F9FA', { transparent: true, opacity: 0.85 }), 0, 0.25, -4 - k * 6); f.castShadow = false; foam.push(f); } atmo('waves');
  const pl = plane(); hero(pl); const people = [...crowd(14, -6, -6, 4, 5, 0.5), ...crowd(14, 6, -7, 4, 5, -0.5)];
  for (let i = 0; i < 12; i++) { const [x, z] = at(mix(14, 45, rnd()), (rnd() - 0.5) * 2.6); const k = i % 3; const g = prop(['bathing machine', 'rowing boat', 'deck chairs'][k], x, z, rnd()); if (k === 0) { mesh(box(2, 2.4, 2.6), planks(['#F2BCCB', '#BFD8F0', PAL.offwhite][i % 3]), 0, 1.7, 0, g); mesh(box(2.2, 0.2, 2.8), M(PAL.brick), 0, 3.0, 0, g); for (const s2 of [-1, 1]) { const w = mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.1, 10), M('#5E4A3A'), s2 * 1.05, 0.4, 0, g); w.rotation.z = Math.PI / 2; } } else if (k === 1) { mesh(box(1.2, 0.5, 4), planks('#B65E48'), 0, 0.25, 0, g); } else for (let j = 0; j < 3; j++) mesh(box(0.6, 0.8, 1.0), M(['#2E5E4E', PAL.brick, PAL.navy][j]), j * 0.8, 0.4, 0, g).rotation.x = -0.4; }
  { const g = prop('pier', 40, -40, 0); mesh(box(6, 0.4, 160), woodM(), 0, 4, 0, g); for (let k = 0; k < 20; k++) for (const s of [-2.6, 2.6]) mesh(new THREE.CylinderGeometry(0.2, 0.2, 5, 5), M('#6B4A2E'), s, 2, -78 + k * 8, g); for (let k = 0; k < 4; k++) mesh(box(5, 3, 5), M([PAL.offwhite, PAL.brick][k % 2]), 0, 5.7, -60 + k * 30, g); }
  for (let k = 0; k < 4; k++) { const g = prop('bathhouse', -40 + k * 9, 34, 0); mesh(box(7, 4, 5), M([PAL.offwhite, '#BFD8F0', PAL.cream, '#F2BCCB'][k]), 0, 2, 0, g); const r = mesh(new THREE.ConeGeometry(5.2, 2, 4), M(PAL.brick), 0, 5, 0, g); r.rotation.y = Math.PI / 4; }
  { const g = prop('lifeguard boat', -16, -2, 0.4); mesh(box(1.4, 0.6, 5), M(PAL.offwhite), 0, 0.3, 0, g); mesh(box(1.42, 0.15, 5), M(PAL.brick), 0, 0.5, 0, g); }
  for (let i = 0; i < 4; i++) { const [x, z] = at(400 + rnd() * 400, (rnd() - 0.5) * 2.6); const g = prop('steamship', x, z, rnd()); mesh(box(10, 6, 50), M(PAL.charcoal), 0, 3, 0, g); mesh(box(8, 5, 20), M(PAL.offwhite), 0, 8, 0, g); mesh(new THREE.CylinderGeometry(1.5, 1.5, 8, 10), M(PAL.brick), 0, 14, 0, g); }
  for (let i = 0; i < 4; i++) { const g = prop('headland', -900 + i * 600, -1600); const m = mesh(blob(260, 1, 0.3), M('#8FA36A'), 0, -100, 0, g); m.scale.set(1.6, 0.4, 1); }
  { const [x, z] = at(5, -0.75); const g = prop('beach umbrella', x, z); mesh(new THREE.CylinderGeometry(0.04, 0.04, 2.2, 5), M(PAL.wood), 0, 1.1, 0, g); mesh(new THREE.ConeGeometry(1.2, 0.5, 8), M('#B65E48'), 0, 2.3, 0, g); }
  { const [x, z] = at(7.5, 0.25); const g = prop('sand bucket and spade', x, z); mesh(new THREE.CylinderGeometry(0.18, 0.14, 0.3, 8), M('#3F8FB8'), 0, 0.15, 0, g); mesh(box(0.08, 0.6, 0.04), M(PAL.wood), 0.3, 0.3, 0, g).rotation.z = 0.3; }
  { const [x, z] = at(10, -0.4); const g = prop('picnic basket', x, z); mesh(box(0.6, 0.35, 0.4), woodM(), 0, 0.18, 0, g); }
  skyFill(at, 2, 4, 110, 160, 1400, 1, 48); sweep.push(crows(6, V(-30, 10, -10), V(30, 14, -30), 0.4, 6, 0)); atmo('gulls');
  const spray = []; for (let k = 0; k < 16; k++) { const m = mesh(blob(0.25, 1, 0.2), M('#F6F9FA', { transparent: true, opacity: 0.85 }), 0, 0, 0); m.castShadow = false; spray.push({ m, a: rnd() * 6, k: rnd() }); } atmo('surf spray');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); animCrowd(people, t); pl.userData.spin(t * 0.4); const k = sm(0, 6, t); pl.position.set(mix(1.2, -0.6, k), -0.25 * sm(3, 6, t), mix(3, -3, k)); pl.rotation.set(0, Math.PI + 0.3, 0);
    foam.forEach((f, j) => { f.position.z = -4 - ((j * 6 + t * 2) % 24); f.material.opacity = 0.85 * (1 - ((j * 6 + t * 2) % 24) / 24); });
    spray.forEach((s) => { const a = (t * 0.9 + s.k) % 1; s.m.visible = pl.position.z < -1; s.m.position.set(pl.position.x + Math.cos(s.a) * (1 + a * 2), a * 1.5 - a * a, pl.position.z + Math.sin(s.a) * 1.5); s.m.scale.setScalar(0.5 + a); });
    camera.position.copy(CAM).lerp(V(0, 2, 0), 0.08 * e); camera.lookAt(pl.position.x * 0.6, 0.6, -10); camera.fov = 56; camera.updateProjectionMatrix(); };
}

run(update, overlay);
