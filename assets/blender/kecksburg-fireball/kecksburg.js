// Kecksburg: "The Fireball That Fell on Kecksburg". On This Day Short for 9 Dec 2026, wbt_kit.js + wbt_common.js, SKILL.md v1.2.
// A reconstruction: the village, woods and object are stylised. The acorn shape and markings are witness claims (shown in A04 only,
// while the narration says "some locals later said"). Nothing on screen claims an alien origin.
// Facts (Wikipedia "Kecksburg UFO incident", read 29 Nov 2026): 9 Dec 1965 about 4:43 pm EST; fireball seen in six US states and over
//   Detroit-Windsor, Canada. Kecksburg, Pennsylvania, about 30 miles SE of Pittsburgh: reports of something falling in the woods,
//   vibrations, a thump, blue smoke. Area roped off on Army and State Police orders; searchers "found absolutely nothing"; Air Force:
//   meteor. Witnesses (1990 TV episode): acorn-shaped, about the size of a VW Beetle, writing like hieroglyphs. NASA 2005: fragments of
//   a Soviet satellite, records lost; 2007 FOIA settlement, two boxes missing. A prop of the object from the TV episode is displayed
//   in the village.
// Colour meaning: hot white-gold = the fireball; blue-grey = the smoke; olive = the Army; bronze = the object and its replica.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// A01 hook, WIDE (+10 deg, 58 deg FOV, tilt with the streak). Location: farm hills of western Pennsylvania, 9 Dec 1965, dusk.
//   Foreground: a fence post and a mailbox. Hero: the farmer and child pointing at the fireball (the fireball and trail cross the sky). Midground: farmhouse, barn, silo, a 1960s car, a
//   farmer and child pointing, hay bales, bare trees, a tractor. Background: wooded ridges, a church spire, power poles, far farms.
//   Atmosphere: the streak and sparks, crows lifting, chimney smoke.
// A02 the landing, WIDE (+8 deg, 56 deg FOV, push-in). Location: Kecksburg village street, minutes later.
//   Foreground: a porch rail, a bicycle. Hero: the blue smoke rising out of the woods behind the houses. Midground: frame houses,
//   the fire hall, a general store, cars, villagers looking, a dog, a phone box, poles. Background: the wooded hill, ridges.
//   Atmosphere: smoke, people walking out, porch lights coming on.
// A03 the cordon, MEDIUM (+6 deg, 50 deg FOV, slow truck). Location: the edge of the woods, evening.
//   Foreground: the rope line on stakes. Hero: a soldier at the rope. Midground: Army trucks, a police cruiser with its light, more
//   soldiers, a searchlight, villagers held back, bare trees. Background: the dark woods, ridges, moon. Atmosphere: searchlight
//   sweeping, police light turning, breath steam.
// A04 the claim, CLOSE (+4 deg, 44 deg FOV, push-in). Location: in the ravine, night (navy, moonlit, torches).
//   Hero: the acorn-shaped object half in the creek bank, a band of markings. Midground: two witnesses with torches, fallen
//   branches, rocks. Background: tree trunks, the ridge line. Atmosphere: torch beams, faint steam, leaves.
// A05 the records, MEDIUM (+8 deg, 50 deg FOV, push-in). Location: a records room, decades later.
//   Foreground: a desk lamp and a file. Hero: the shelf gap where two boxes should be. Midground: shelves of boxes, a cart,
//   a clerk with a clipboard, a filing cabinet, a step stool. Background: more shelf rows, a window. Atmosphere: dust in the light.
// A06 payoff, WIDE (+10 deg, 54 deg FOV, slow arc). Location: Kecksburg today, by the fire hall, winter sun.
//   Foreground: a picnic bench, a sign. Hero: the big acorn replica on its stand. Midground: the fire hall, a fire engine, cars,
//   visitors taking photos, a flagpole, houses. Background: wooded hills, ridges. Atmosphere: visitors moving, flag, birds.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, sky, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, prop, orbit, run, hero, atmo, composer } from './wbt_kit.js';
import { richSky, aim, skyFill, wideLight, contrast, texRows, ground, crows, pole, bareTree, evergreen, fence, pickup, farmhouse, barn, silo, hayBales, tractor, mailbox, motes, woodM } from './wbt_common.js';

const S = SHOT;
window.SHOT_SIZE = { A01: 'wide', A02: 'wide', A03: 'medium', A04: 'close', A05: 'medium', A06: 'wide' }[S] || 'wide';
let update = () => {}, overlay = () => {};
const sweep = [];
camera.near = 0.1; camera.far = 3000; camera.updateProjectionMatrix();
const OLIVE = '#5E6B3A', BRONZE = '#B08A4A';

const winterGrass = (rep = 30) => texRows('#9C9A66', 'rgba(90,80,50,0.35)', 6, rep);
function dusk() { richSky(['#3A4D78', '#7E7BA0', '#B98A8F', '#F4B38A'], 360);
  scene.fog = new THREE.Fog(C('#D7A58A'), 200, 1600); hemi.intensity = 1.1; hemi.color.set('#F4C9A8'); hemi.groundColor.set('#6E6A66'); sun.intensity = 2.2; sun.color.set('#FFC48A'); sun.position.set(-30, 8, -20); fill.intensity = 0.5; fill.color.set('#9FB3D8'); renderer.toneMappingExposure = 1.05; }
function night() { richSky(['#22335A', '#2E4066', '#3A4D78'], 300);
  scene.fog = new THREE.Fog(C('#3A4D78'), 30, 220); hemi.intensity = 1.6; hemi.color.set('#B8C8E8'); hemi.groundColor.set('#5E6478'); sun.intensity = 1.8; sun.color.set('#BFD8F0'); sun.position.set(20, 30, 10); fill.intensity = 0.8; fill.position.set(0, 6, 20); renderer.toneMappingExposure = S === 'A03' ? 1.62 : 1.5; }
function house(x, z, ry = 0, col = PAL.offwhite, roof = PAL.charcoal, name = 'frame house') { const g = prop(name, x, z, ry); mesh(box(6, 4.6, 7), M(col), 0, 2.3, 0, g); const r = mesh(new THREE.CylinderGeometry(0.01, 4.6, 2.6, 4, 1), M(roof), 0, 5.9, 0, g); r.rotation.y = Math.PI / 4; r.scale.set(1, 1, 1.15);
  for (const [wx, wy] of [[-1.6, 1.5], [1.6, 1.5], [-1.6, 3.5], [1.6, 3.5]]) { const w = mesh(box(0.9, 1.1, 0.06), M('#BFD8F0', { roughness: 0.15 }), wx, wy, 3.52, g); g.userData.win = (g.userData.win || []).concat(w); }
  mesh(box(1.0, 2.0, 0.06), M(PAL.wood), 0, 1.0, 3.52, g); mesh(box(6.6, 0.15, 2), M(PAL.warmgrey), 0, 2.4, 4.4, g); mesh(box(0.5, 1.4, 0.5), M(PAL.brick), 1.8, 6.6, -1, g); return g; }
function car60(x, z, ry = 0, col = '#6C8FD0', name = '1960s car') { const g = prop(name, x, z, ry); mesh(box(2.0, 0.7, 5.2), M(col, { roughness: 0.4 }), 0, 0.65, 0, g); mesh(box(1.8, 0.6, 2.4), M(col, { roughness: 0.4 }), 0, 1.3, -0.2, g);
  mesh(box(1.82, 0.42, 2.0), M('#3A4B5C', { roughness: 0.2 }), 0, 1.32, -0.2, g); mesh(box(2.02, 0.12, 5.25), M('#D9D2C5', { metalness: 0.6, roughness: 0.3 }), 0, 0.42, 0, g);
  for (const [wx, wz] of [[-0.95, 1.7], [0.95, 1.7], [-0.95, -1.7], [0.95, -1.7]]) { const w = mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.25, 10), M(PAL.charcoal), wx, 0.36, wz, g); w.rotation.z = Math.PI / 2; } return g; }
function armyTruck(x, z, ry = 0) { const g = prop('Army truck', x, z, ry); mesh(box(2.4, 1.6, 2.2), M(OLIVE), 0, 1.5, 2.6, g); mesh(box(2.4, 0.4, 5), M(OLIVE), 0, 1.1, -1.2, g); const c = mesh(new THREE.CylinderGeometry(1.25, 1.25, 4.8, 8, 1, false, 0, Math.PI), M('#6E7A44'), 0, 2.0, -1.2, g); c.rotation.x = Math.PI / 2; c.rotation.z = Math.PI / 2; c.scale.set(1, 1, 1);
  mesh(box(2.0, 0.7, 0.06), M('#3A4B5C', { roughness: 0.2 }), 0, 2.0, 3.72, g); mesh(box(0.5, 0.3, 0.06), M(PAL.offwhite), -0.6, 1.0, 3.72, g);
  for (const [wx, wz] of [[-1.15, 2.6], [1.15, 2.6], [-1.15, -0.8], [1.15, -0.8], [-1.15, -2.4], [1.15, -2.4]]) { const w = mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.35, 10), M(PAL.charcoal), wx, 0.5, wz, g); w.rotation.z = Math.PI / 2; } return g; }
function soldier(o = {}) { const p = person({ height: 1.76, skin: PAL.skin[Math.floor(rnd() * 4)], hair: PAL.hair[0], top: OLIVE, bottom: OLIVE, shoes: '#22252B', ...o }); const u = p.userData, h = u.h / 6.5;
  mesh(new THREE.SphereGeometry(h * 0.6, 8, 5, 0, Math.PI * 2, 0, 1.4), M('#4E5A30'), 0, h * 0.1, 0, u.hd); return p; }
function trooper(o = {}) { const p = person({ height: 1.8, skin: PAL.skin[1], hair: PAL.hair[1], top: '#8C847A', bottom: PAL.charcoal, shoes: '#22252B', hat: 'fedora', hatCol: '#5E5A58', ...o }); return p; }
function villager(o = {}) { return person({ height: 1.55 + rnd() * 0.3, skin: PAL.skin[Math.floor(rnd() * 3)], hair: PAL.hair[Math.floor(rnd() * 5)], top: ['#B65E48', PAL.navy, '#A8703F', '#6E8496', '#F2B53A', '#2F7A4A'][Math.floor(rnd() * 6)], bottom: PAL.charcoal, longHair: rnd() < 0.4, ...o }); }
function ridgeLine(n, d0, d1, at, col = '#6B5A4A', name = 'wooded ridge') { for (let i = 0; i < n; i++) { const [x, z] = at(mix(d0, d1, rnd()), (rnd() - 0.5) * 3); const g = prop(name, x, z); const m = mesh(blob(60 + rnd() * 50, 1, 0.3), M(col), 0, -30, 0, g); m.scale.set(1.6, 0.5, 1); } }
function woods(at, n, d0, d1, f0 = -1.3, f1 = 1.3, s = 1.6) { for (let i = 0; i < n; i++) { const [x, z] = at(mix(d0, d1, rnd()), mix(f0, f1, rnd())); (rnd() < 0.75 ? bareTree : evergreen)(x, z, s * (0.8 + rnd() * 0.5)); } }
function acorn(x, z, s = 1, name = 'acorn-shaped object', col = BRONZE) { const g = prop(name, x, z); g.scale.setScalar(s);
  const body = mesh(new THREE.SphereGeometry(1.0, 16, 12), M(col, { metalness: 0.55, roughness: 0.35 }), 0, 1.1, 0, g); body.scale.set(1, 1.35, 1);
  const cap = mesh(new THREE.SphereGeometry(1.08, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), M('#7A5A2E', { metalness: 0.5, roughness: 0.45 }), 0, 1.5, 0, g); cap.scale.set(1, 0.7, 1);
  const band = mesh(new THREE.CylinderGeometry(1.06, 1.06, 0.28, 16, 1, true), new THREE.MeshStandardMaterial({ map: canvasTex(512, 64, (c) => { c.fillStyle = '#8A6A3A'; c.fillRect(0, 0, 512, 64); c.strokeStyle = '#3B2A20'; c.lineWidth = 3; for (let k = 0; k < 30; k++) { const x = 8 + k * 17; c.beginPath(); c.moveTo(x, 14); c.lineTo(x + 6, 32); c.lineTo(x, 50); c.moveTo(x + 10, 14); c.lineTo(x + 10, 50); c.stroke(); } }), metalness: 0.5, roughness: 0.4 }), 0, 1.36, 0, g);
  return g; }

// ---------------------------------------------------------------- shots
if (S === 'A01') {
  dusk(); ground(winterGrass(260), 2000, 2000); renderer.toneMappingExposure = 1.3; hemi.intensity = 1.5; const CAM = V(0, 2.2, 30), TGT = V(10, 30, -100), at = aim(CAM, TGT);
  farmhouse(-12, 0, 0.4, 1); barn(14, -14, -0.3, 1); silo(22, -22, 1); hayBales(-4, -10, 0.3); tractor(6, 2, -0.6); car60(-2, 10, 1.2, '#7A9CC6', 'family car');
  for (const [x, z] of [[-24, -10], [26, 2], [-30, -30], [32, -40], [-8, -40]]) bareTree(x, z, 2.2);
  const farmer = villager({ top: '#A8703F', hat: 'fedora', hatCol: '#5E4A3A' }); hero(farmer); farmer.position.set(1.8, 0, 14); farmer.rotation.y = Math.PI + 0.3;
  const kid = villager({ height: 1.15, top: PAL.brick }); kid.position.set(0.6, 0, 14.4); kid.rotation.y = Math.PI + 0.1;
  { const [x, z] = at(4, -0.75); const g = prop('fence post', x, z); mesh(box(0.16, 1.3, 0.16), M(PAL.wood), 0, 0.65, 0, g); for (const y of [0.6, 1.0]) mesh(box(3, 0.03, 0.03), M(PAL.charcoal), 1.4, y, 0, g); }
  { const [x, z] = at(6, 0.75); mailbox(x, z, -0.3); }
  fence(-30, 20, 30, 20, 'field fence'); ridgeLine(8, 300, 900, at);
  for (const [d, f, name] of [[22, -0.2, 'woodpile'], [26, 0.6, 'chicken coop'], [30, -0.6, 'water trough'], [34, 0.2, 'feed shed']]) { const [x, z] = at(d, f); const g = prop(name, x, z, rnd()); if (name === 'woodpile') for (let k = 0; k < 8; k++) { const l = mesh(new THREE.CylinderGeometry(0.15, 0.15, 1.6, 6), M('#8A6A4A'), (k % 4) * 0.32 - 0.5, 0.15 + Math.floor(k / 4) * 0.28, 0, g); l.rotation.x = Math.PI / 2; } else if (name === 'water trough') mesh(box(2, 0.6, 0.8), M('#9AA2AA', { metalness: 0.5 }), 0, 0.3, 0, g); else { mesh(box(2.4, 1.8, 2), M(name === 'feed shed' ? PAL.wood : PAL.offwhite), 0, 0.9, 0, g); const r = mesh(new THREE.ConeGeometry(1.9, 0.9, 4), M(PAL.brick), 0, 2.2, 0, g); r.rotation.y = Math.PI / 4; } } woods(at, 26, 120, 280, -1.4, 1.4, 2.6);
  { const [x, z] = at(380, 0.4); const g = prop('church spire', x, z); mesh(box(8, 14, 10), M(PAL.offwhite), 0, 7, 0, g); mesh(new THREE.ConeGeometry(2.4, 14, 4), M(PAL.charcoal), 0, 21, 4, g); }
  for (let i = 0; i < 6; i++) { const [x, z] = at(60 + i * 12, -0.9); pole(x, z); } { const [x, z] = at(500, -0.6); farmhouse(x, z, 0.3, 3); } { const [x, z] = at(560, 0.8); barn(x, z, -0.2, 3); }
  skyFill(at, 2.2, 4, 18, 400, 1400, 6, 26);
  const fb = new THREE.Group(); world.add(fb); mesh(new THREE.IcosahedronGeometry(5, 1), E('#FFF6E0', 1.6), 0, 0, 0, fb).castShadow = false; mesh(new THREE.IcosahedronGeometry(9, 1), new THREE.MeshBasicMaterial({ color: C('#FFD23F'), transparent: true, opacity: 0.45, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }), 0, 0, 0, fb).castShadow = false;
  const trail = []; for (let k = 0; k < 40; k++) { const m = mesh(new THREE.IcosahedronGeometry(4.4 - k * 0.09, 0), new THREE.MeshBasicMaterial({ color: C(k < 8 ? '#FFE2A8' : '#F4B38A'), transparent: true, opacity: 0.8 - k * 0.018, depthWrite: false, fog: false, blending: THREE.AdditiveBlending }), 0, 0, 0, world); m.castShadow = false; trail.push(m); } atmo('fireball trail');
  const P0 = V(-160, 130, -260), P1 = V(170, 60, -240); const pos = (t) => P0.clone().lerp(P1, clamp(t / 7));
  sweep.push(crows(7, V(-10, 4, -20), V(-60, 30, -120), 2.0, 4, 0)); atmo('chimney smoke');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); fb.position.copy(pos(t)); trail.forEach((m, k) => { m.position.copy(pos(t - k * 0.05)).add(V(0, Math.sin(k * 1.7 + t * 9) * 0.8, 0)); m.visible = t - k * 0.05 > 0; });
    standPose(farmer, t); farmer.userData.arms[1].rotation.x = -2.2 + 0.1 * Math.sin(t); farmer.userData.hd.rotation.x = -0.4; standPose(kid, t + 1); kid.userData.hd.rotation.x = -0.5; kid.userData.arms[0].rotation.x = -0.4;
    camera.position.copy(CAM); camera.lookAt(mix(-20, 30, sm(0, 7, t)), 34, -100); camera.fov = 58; camera.updateProjectionMatrix(); };
}

if (S === 'A02' || S === 'A06') {
  if (S === 'A02') { dusk(); renderer.toneMappingExposure = 1.45; hemi.intensity = 1.6; } else { sky('day', 200, 1400); richSky(['#4E98DC', '#7DB6E8', '#B3D9F2', '#F2E2C4'], 900); wideLight(); contrast(0.6); }
  ground(winterGrass(260), 2000, 2000); const CAM = S === 'A02' ? V(4, 2.0, 34) : V(-8, 2.2, 30), TGT = V(0, 6, -40), at = aim(CAM, TGT);
  { const g = new THREE.Group(); g.position.set(0, 0, 8); world.add(g); const r = new THREE.Mesh(new THREE.PlaneGeometry(9, 200), new THREE.MeshStandardMaterial({ map: texRows('#7C7870', 'rgba(50,50,50,0.45)', 6, 40), roughness: 0.95 })); r.rotation.x = -Math.PI / 2; r.position.y = 0.03; r.receiveShadow = true; g.add(r); }
  const houses = []; for (const [x, z, r, c] of [[-12, 4, Math.PI / 2, PAL.offwhite], [-12, -10, Math.PI / 2, '#F3E6C8'], [12, -2, -Math.PI / 2, '#BFD8F0'], [12, -16, -Math.PI / 2, PAL.offwhite], [-12, -24, Math.PI / 2, '#D8B58A']]) houses.push(house(x, z, r, c));
  { const g = prop('fire hall', 13, 14, -Math.PI / 2); mesh(box(12, 6, 10), M(PAL.brick), 0, 3, 0, g); for (const dx of [-3, 3]) mesh(box(3.6, 4, 0.1), M(PAL.offwhite), dx, 2, 5.05, g); mesh(box(12.4, 0.5, 10.4), M(PAL.offwhite), 0, 6.2, 0, g); }
  { const g = prop('general store', -12, 18, Math.PI / 2); mesh(box(8, 5, 8), M('#A8703F'), 0, 2.5, 0, g); mesh(box(8.4, 1.0, 0.2), M(PAL.offwhite), 0, 4.6, 4.1, g); mesh(box(6, 1.6, 0.06), M('#BFD8F0', { roughness: 0.15 }), 0, 1.8, 4.05, g); }
  for (let i = 0; i < 6; i++) pole(5.5, 26 - i * 14);
  woods(at, 40, 60, 160, -1.3, 1.3, 2.4); ridgeLine(7, 280, 800, at); skyFill(at, 2, 4, 18, 400, 1400, 6, 26);
  { const [x, z] = at(5.5, -0.85); const g = prop(S === 'A02' ? 'porch rail' : 'picnic bench', x, z, 0.2); if (S === 'A02') { for (let k = 0; k < 5; k++) mesh(box(0.1, 1.0, 0.1), M(PAL.offwhite), k * 0.5, 0.5, 0, g); mesh(box(2.2, 0.1, 0.12), M(PAL.offwhite), 1, 1.0, 0, g); } else { mesh(box(2, 0.08, 0.7), woodM(), 0, 0.75, 0, g); for (const z2 of [-0.6, 0.6]) mesh(box(2, 0.06, 0.25), woodM(), 0, 0.45, z2, g); } }
  { const [x, z] = at(S === 'A02' ? 7 : 10, 0.75); const g = prop(S === 'A02' ? 'bicycle' : 'village sign', x, z, -0.4); if (S === 'A02') { for (const dz of [-0.5, 0.5]) { const w = mesh(new THREE.TorusGeometry(0.33, 0.03, 4, 14), M(PAL.charcoal), 0, 0.36, dz, g); w.rotation.y = Math.PI / 2; } mesh(box(0.04, 0.04, 1.0), M(PAL.brick), 0, 0.6, 0, g); } else { mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.6, 5), M(PAL.wood), -0.6, 0.8, 0, g); mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.6, 5), M(PAL.wood), 0.6, 0.8, 0, g); mesh(box(1.0, 0.5, 0.06), M(PAL.forest), 0, 1.5, 0, g); } }
  const folk = []; const spots = S === 'A02' ? [[-6, 10, Math.PI], [-4.4, 12, Math.PI - 0.3], [6, 6, Math.PI + 0.4], [2, 2, Math.PI], [-2, -2, Math.PI + 0.2]] : [[-1.8, 6, 0.6], [1.6, 7.4, -0.8], [3.2, 4.6, -1.6], [-4, 2, 0.3]];
  for (const [x, z, r] of spots) { const p = villager(); p.position.set(x, 0, z); p.rotation.y = r; folk.push(p); }
  const cars = S === 'A02' ? [[-4, 20, 0, '#7A9CC6'], [4, -6, Math.PI, '#B65E48'], [-3.5, -18, 0, '#E8E4DA']] : [[-3.2, 18, 0.1, '#6E8496'], [3.6, 10, Math.PI, PAL.signal], [-3.4, -8, 0, '#B65E48']]; cars.filter(([x, z]) => S === 'A02' || z < 15).forEach(([x, z, r, c]) => (S === 'A02' ? car60 : pickup)(x, z, r, c, 'parked car'));
  if (S === 'A06') { { const g = prop('trash bin', -4.6, 18.6); mesh(new THREE.CylinderGeometry(0.3, 0.26, 0.9, 10), M(PAL.forest), 0, 0.45, 0, g); } { const g = prop('fire hydrant', -6.0, 17.4); mesh(new THREE.CylinderGeometry(0.16, 0.2, 0.8, 8), M('#C8432F'), 0, 0.4, 0, g); mesh(new THREE.SphereGeometry(0.18, 8, 5), M('#C8432F'), 0, 0.85, 0, g); } }
  { const g = prop('phone box', 7.5, 24); mesh(box(1, 2.3, 1), M(PAL.offwhite), 0, 1.15, 0, g); mesh(box(0.8, 1.2, 0.05), M('#BFD8F0'), 0, 1.4, 0.51, g); }
  let smoke = null, walkers = [];
  if (S === 'A02') { smoke = prop('blue smoke from the woods', 4, -75); hero(smoke); const pf = []; for (let i = 0; i < 26; i++) { const m = mesh(blob(1, 1, 0.25), new THREE.MeshStandardMaterial({ color: C(i % 2 ? '#8FA3C4' : '#A9B9D2'), roughness: 1, transparent: true, opacity: 0.9, flatShading: true }), 0, 0, 0, smoke); m.castShadow = false; pf.push({ m, k: i / 26, a: rnd() * 6 }); }
    smoke.userData.upd = (t) => pf.forEach((p) => { const age = t + 2 - p.k * 3; p.m.visible = age > 0; const g = 1 - Math.exp(-Math.max(0, age) * 0.5); p.m.position.set(Math.cos(p.a) * 3 * g + age * 1.5, 4 + 26 * g * p.k + age, Math.sin(p.a) * 3); p.m.scale.setScalar(3 + 6 * g); }); atmo('blue smoke');
    const w = villager({ top: PAL.navy }); sweep.push(walker(w, [[-1.0, 28], [-1.0, 16], [-0.6, 8]], 0, 1)); atmo('people walking out'); atmo('porch lights');
    const dg = prop('dog', 1.2, 12); mesh(box(0.3, 0.35, 0.8), M('#A8703F'), 0, 0.45, 0, dg); mesh(box(0.25, 0.25, 0.3), M('#A8703F'), 0, 0.7, 0.45, dg); for (const [x, z] of [[-0.1, 0.3], [0.1, 0.3], [-0.1, -0.3], [0.1, -0.3]]) mesh(box(0.08, 0.3, 0.08), M('#8A5A30'), x, 0.15, z, dg); }
  else { const rep = acorn(0.6, 2, 1.1, 'the acorn replica', '#C8A050'); hero(rep); { const g = prop('replica stand', 0.6, 2); mesh(box(3.4, 0.5, 3.4), M('#8C847A'), 0, 0.25, 0, g); for (const [x, z] of [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]) mesh(new THREE.CylinderGeometry(0.08, 0.08, 4.2, 6), M(PAL.wood), x, 2.1, z, g); const r = mesh(new THREE.ConeGeometry(2.8, 1.4, 4), M(PAL.brick), 0, 4.8, 0, g); r.rotation.y = Math.PI / 4; }
    rep.position.y = 0.5; { const g = prop('fire engine', 9, 22, Math.PI); mesh(box(2.4, 2.4, 8), M('#C8432F'), 0, 1.6, 0, g); mesh(box(2.42, 0.2, 8.02), M(PAL.offwhite), 0, 1.2, 0, g); mesh(box(1.6, 0.3, 6), M('#C9C3B8', { metalness: 0.5 }), 0, 3.0, -0.5, g); }
    { const g = prop('flagpole', 7.5, 6); mesh(new THREE.CylinderGeometry(0.06, 0.08, 8, 6), M('#C9C3B8'), 0, 4, 0, g); const f = mesh(box(1.6, 1.0, 0.02), M(PAL.navy), 0.8, 7.3, 0, g); sweep.push((t) => (f.rotation.y = 0.2 * Math.sin(t * 3))); atmo('flag'); }
    const w = villager({ top: PAL.teal }); sweep.push(walker(w, [[-1, 16], [-1.5, 10], [-2.0, 5.5]], 0, 0.8)); atmo('visitors moving'); sweep.push(crows(5, V(-40, 20, -40), V(40, 24, -20), 0.5, 6, 0)); }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); if (smoke) smoke.userData.upd(t);
    folk.forEach((p, k) => { standPose(p, t + k); if (S === 'A02') { p.userData.hd.rotation.x = -0.15; if (k === 0) p.userData.arms[1].rotation.x = -2.0; } else if (k < 2) { p.userData.arms[1].rotation.x = -1.4; p.userData.arms[0].rotation.x = -1.3; } });
    if (S === 'A02') { houses.forEach((h, k) => h.userData.win.forEach((w) => w.material === undefined || 0)); camera.position.copy(CAM).lerp(V(0, 4, 0), 0.08 * e); camera.lookAt(6, 8, -40); camera.fov = 56; }
    else { const a = D(-14 + 10 * e); camera.position.set(Math.sin(a) * 30 + 0.6, 2.4, Math.cos(a) * 30 - 4); camera.lookAt(0.6, 2.8, -6); camera.fov = 54; }
    camera.updateProjectionMatrix(); };
}

if (S === 'A03' || S === 'A04') {
  night(); ground(texRows('#6E6A4E', 'rgba(40,40,30,0.35)', 6, 30), 1200, 1200); const CAM = S === 'A03' ? V(1.5, 1.7, 9) : V(0.8, 1.2, 4.2), at = aim(CAM, V(0, 1, -20));
  const moon = prop('moon', 120, -500, 0, 160); mesh(new THREE.SphereGeometry(14, 16, 10), E('#F6F1E7', 1.2), 0, 0, 0, moon).castShadow = false;
  woods(at, 70, S === 'A03' ? 16 : 9, 90, -1.5, 1.5, 1.6); ridgeLine(6, 200, 600, at, '#2E3E55', 'dark ridge');
  for (let i = 0; i < 30; i++) { const [x, z] = at(mix(4, 30, rnd()), (rnd() - 0.5) * 2.6); const g = prop('fallen branch', x, z, rnd() * 6); const b = mesh(new THREE.CylinderGeometry(0.025, 0.04, 0.8 + rnd() * 1.0, 5), M('#8A6A4A'), 0, 0.05, 0, g); b.rotation.z = Math.PI / 2; }
  { const lt = texRows('#7A6A4A', 'rgba(60,45,30,0.5)', 8, 60); const gnd = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ map: lt, roughness: 0.95 })); gnd.rotation.x = -Math.PI / 2; gnd.position.y = 0.01; gnd.receiveShadow = true; world.add(gnd); }
  if (S === 'A03') {
    { const g = prop('rope line', -2, 5.4); for (let k = 0; k < 6; k++) mesh(new THREE.CylinderGeometry(0.04, 0.05, 1.1, 5), M(PAL.wood), k * 1.6, 0.55, 0, g); mesh(box(8, 0.03, 0.03), M('#E8D49A'), 4, 0.95, 0, g); }
    const sol = soldier(); sol.position.set(-0.4, 0, 3.8); sol.rotation.y = 0.4; hero(sol); const sols = [[3.4, 2.6, -0.4], [-3.6, 1.6, 0.6], [1.2, -3, 3.2]].map(([x, z, r]) => { const p = soldier(); p.position.set(x, 0, z); p.rotation.y = r; return p; });
    armyTruck(-6, -6, 0.5); armyTruck(5.5, -9, -0.4); const cr = car60(2.2, -1.2, -0.9, '#2E4566', 'police cruiser'); const beacon = mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.25, 8), E('#FF5A3C', 1.4), 0, 1.75, -0.2, cr); beacon.castShadow = false; const bl = new THREE.PointLight(C('#FF5A3C'), 8, 10, 1.4); bl.position.set(2.2, 2.2, -1.2); scene.add(bl); atmo('police light turning');
    const tpr = trooper(); tpr.position.set(4.4, 0, 0.8); tpr.rotation.y = -0.6;
    { const g = prop('searchlight', -3.2, -2.2, 0.6); mesh(box(1.2, 1.0, 1.6), M(OLIVE), 0, 0.5, 0, g); const h = mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.6, 12), M(PAL.charcoal), 0, 1.4, 0, g); h.rotation.x = Math.PI / 2 - 0.3; mesh(new THREE.CircleGeometry(0.38, 12), E('#FFF6E0', 1.5), 0, 1.5, 0.31, g).castShadow = false; }
    const beam = new THREE.Mesh(new THREE.ConeGeometry(3, 26, 12, 1, true), new THREE.MeshBasicMaterial({ color: C('#FFF1DC'), transparent: true, opacity: 0.14, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); world.add(beam); atmo('searchlight sweeping');
    const sl = new THREE.SpotLight(C('#FFF1DC'), 80, 60, 0.3, 0.5, 1.2); sl.position.set(-3.2, 1.6, -2.2); scene.add(sl, sl.target);
    const folk = [[-2.6, 6.6, Math.PI], [-1.2, 6.9, Math.PI + 0.3]].map(([x, z, r]) => { const p = villager(); p.position.set(x, 0, z); p.rotation.y = r; return p; });
    const key = new THREE.PointLight(C('#FFE2B8'), 14, 14, 1.4); key.position.set(1, 3, 6); scene.add(key); atmo('breath steam');
    update = (t, u, e) => { const a = -0.6 + 0.9 * Math.sin(t * 0.4); const dir = V(Math.sin(a), 0.25, -Math.cos(a)); beam.position.set(-3.2, 1.6, -2.2).add(dir.clone().multiplyScalar(13)); beam.lookAt(V(-3.2, 1.6, -2.2)); beam.rotateX(-Math.PI / 2); sl.target.position.copy(V(-3.2, 1.6, -2.2).add(dir.multiplyScalar(20)));
      beacon.material.color.setScalar(0.4 + 1.2 * Math.max(0, Math.sin(t * 8))); bl.intensity = 2 + 10 * Math.max(0, Math.sin(t * 8));
      standPose(sol, t); sol.userData.arms[0].rotation.x = -0.9; sol.userData.arms[0].rotation.z = 0.6 * sm(1, 2, t); sols.forEach((p, k) => standPose(p, t + k)); standPose(tpr, t + 2); folk.forEach((p, k) => standPose(p, t + k * 2));
      camera.position.set(mix(2.0, 0.8, e), 1.7, mix(9.4, 9.0, e)); camera.lookAt(0, 1.5, 0); camera.fov = 50; camera.updateProjectionMatrix(); };
  } else {
    { const g = prop('creek', 0, -2); const c = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 30), new THREE.MeshStandardMaterial({ map: texRows('#6E8C9E', 'rgba(220,235,245,0.6)', 18, 6), roughness: 0.3 })); c.rotation.x = -Math.PI / 2; c.rotation.z = 0.3; c.position.y = 0.02; g.add(c); }
    const ob = acorn(-0.4, -1.6, 0.75); hero(ob); ob.rotation.set(0.35, 0.4, -0.2); ob.position.y = -0.25;
    for (const [x, z] of [[1.4, -0.6], [-1.8, 0.2], [2.4, -2.8], [-2.2, -3.2]]) { const g = prop('creek rock', x, z); mesh(blob(0.35 + rnd() * 0.3, 1, 0.3), M('#6E6A66'), 0, 0.1, 0, g).scale.y = 0.6; }
    const wit = [[1.9, 1.0, -2.6], [-2.4, 1.6, 2.4]].map(([x, z, r]) => { const p = villager({ top: ['#A8703F', PAL.navy][x > 0 ? 0 : 1] }); p.position.set(x, 0, z); p.rotation.y = r; mesh(new THREE.CylinderGeometry(0.03, 0.04, 0.2, 6), M(PAL.charcoal), 0, -0.05, 0.08, p.userData.arms[1].userData.hand).rotation.x = Math.PI / 2; return p; });
    const torches = wit.map(() => { const s = new THREE.SpotLight(C('#FFE9B8'), 40, 14, 0.32, 0.5, 1.2); scene.add(s, s.target); return s; }); atmo('torch beams');
    const steam = prop('faint steam', -0.4, -1.6); const st = []; for (let i = 0; i < 12; i++) { const m = mesh(blob(0.18, 1, 0.2), M('#E8EEF2', { transparent: true, opacity: 0.45 }), 0, 0, 0, steam); m.castShadow = false; st.push({ m, k: rnd(), a: rnd() * 6 }); } atmo('steam');
    const key = new THREE.PointLight(C('#BFD8F0'), 6, 10, 1.4); key.position.set(0, 3, 3); scene.add(key);
    update = (t, u, e) => { wit.forEach((p, k) => { standPose(p, t + k); p.userData.arms[1].rotation.x = -1.3; const hand = V(); p.userData.arms[1].userData.hand.getWorldPosition(hand); torches[k].position.copy(hand); torches[k].target.position.set(-0.4 + 0.2 * Math.sin(t + k), 0.6, -1.6); });
      st.forEach((s2) => { const a = (t * 0.25 + s2.k) % 1; s2.m.position.set(Math.cos(s2.a) * 0.4, 1.2 + a * 1.6, Math.sin(s2.a) * 0.4); s2.m.scale.setScalar(0.4 + a * 1.0); s2.m.material.opacity = 0.3 * (1 - a); });
      camera.position.set(mix(1.0, 0.7, e), 1.3, mix(4.6, 3.8, e)); camera.lookAt(-0.4, 0.8, -1.6); camera.fov = 44; camera.updateProjectionMatrix(); };
  }
}

if (S === 'A05') {
  scene.background = C('#C9C3B8'); scene.fog = new THREE.Fog(C('#C9C3B8'), 20, 50); hemi.intensity = 1.4; hemi.color.set('#FFF1DC'); hemi.groundColor.set('#8C847A'); sun.intensity = 1.6; sun.position.set(8, 10, 6); fill.intensity = 0.5; renderer.toneMappingExposure = 1.22;
  const ft = canvasTex(256, 256, (g) => { g.fillStyle = '#A79C8C'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 1600; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '80,70,60' : '220,210,195'},${rnd() * 0.2})`; g.fillRect(rnd() * 256, rnd() * 256, 3, 3); } g.strokeStyle = 'rgba(70,60,50,0.4)'; for (let k = 0; k <= 256; k += 64) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 256); g.stroke(); g.beginPath(); g.moveTo(0, k); g.lineTo(256, k); g.stroke(); } }); ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(10, 10); ground(ft, 40, 40);
  const boxTex = canvasTex(128, 96, (g) => { g.fillStyle = '#D8B58A'; g.fillRect(0, 0, 128, 96); g.fillStyle = 'rgba(120,90,50,0.35)'; for (let i = 0; i < 200; i++) g.fillRect(rnd() * 128, rnd() * 96, 2, 2); g.fillStyle = PAL.paper; g.fillRect(34, 30, 60, 30); g.fillStyle = PAL.ink; for (let k = 0; k < 3; k++) g.fillRect(40, 36 + k * 8, 30 + rnd() * 18, 3); });
  const boxM = new THREE.MeshStandardMaterial({ map: boxTex, roughness: 0.85, flatShading: true });
  function shelf(x, z, gap = -1, name = 'shelf of boxes') { const g = prop(name, x, z); for (const sx of [-2, 2]) mesh(box(0.08, 2.6, 0.6), M('#6E8496', { metalness: 0.4 }), sx, 1.3, 0, g); for (let lv = 0; lv < 4; lv++) { mesh(box(4.1, 0.05, 0.62), M('#8C9AA6', { metalness: 0.4 }), 0, 0.1 + lv * 0.7, 0, g); for (let k = 0; k < 6; k++) { if (lv === 2 && (k === gap || k === gap + 1)) continue; mesh(box(0.6, 0.42, 0.5), boxM, -1.65 + k * 0.66, 0.33 + lv * 0.7, 0, g); } } return g; }
  const heroShelf = shelf(0, 0, 2, 'shelf with the gap'); hero(heroShelf); const gapGlow = mesh(box(1.2, 0.42, 0.02), M(PAL.signal, { emissive: C('#FFD23F'), emissiveIntensity: 0.25 }), 0.33, 1.73, -0.25); gapGlow.castShadow = false;
  for (const [x, z] of [[-4.6, 0], [4.6, 0], [-4.6, -3], [0, -3], [4.6, -3], [-4.6, -6], [0, -6], [4.6, -6], [0, -9]]) shelf(x, z);
  { const g = prop('archive cart', 2.4, 2.0, 0.4); mesh(box(1.1, 0.05, 0.6), M(PAL.charcoal), 0, 0.85, 0, g); mesh(box(1.1, 0.05, 0.6), M(PAL.charcoal), 0, 0.25, 0, g); mesh(box(0.6, 0.42, 0.5), boxM, -0.2, 1.1, 0, g); mesh(box(0.6, 0.42, 0.5), boxM, 0.2, 0.47, 0, g); }
  { const g = prop('filing cabinet', -2.8, 2.4, 0.2); mesh(box(0.6, 1.4, 0.7), M(PAL.bluegrey), 0, 0.7, 0, g); for (let k = 0; k < 3; k++) mesh(box(0.3, 0.04, 0.04), M('#C9C3B8'), 0, 0.3 + k * 0.42, 0.36, g); }
  { const g = prop('step stool', 1.4, 1.2); mesh(box(0.5, 0.5, 0.4), M(PAL.teal), 0, 0.25, 0, g); }
  const clerk = person({ height: 1.68, skin: PAL.skin[2], hair: PAL.hair[1], top: '#F3E6C8', bottom: PAL.navy, longHair: true, bun: true }); clerk.position.set(-1.3, 0, 1.3); clerk.rotation.y = 0.5; mesh(box(0.22, 0.3, 0.02), M(PAL.paper), 0, -0.05, 0.05, clerk.userData.arms[0].userData.hand);
  { const g = prop('desk lamp and file', 1.2, 4.4, -0.4); mesh(box(1.6, 0.75, 0.8), woodM(), 0, 0.375, 0, g); mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.4, 5), M(PAL.charcoal), 0.5, 0.95, 0, g); mesh(new THREE.ConeGeometry(0.14, 0.18, 8), M(PAL.forest), 0.5, 1.18, 0.05, g); mesh(box(0.3, 0.03, 0.4), M('#E8D49A'), -0.3, 0.77, 0, g); const l = new THREE.PointLight(C('#FFE2B8'), 3, 3, 1.4); l.position.set(0.5, 1.05, 0.05); g.add(l); }
  { const g = prop('high window', -2, -21.8, 0, 3.2); mesh(box(3, 1.4, 0.1), E('#EFF3E4', 1.0), 0, 0, 0, g); } { const w = new THREE.Mesh(new THREE.PlaneGeometry(30, 7), M('#B8AE9E')); w.position.set(0, 3.5, -22); world.add(w); }
  for (const [x, z] of [[-9, -3], [9, -3], [-9, -8], [9, -8], [-4.6, -16], [0, -16], [4.6, -16], [-2.3, -19], [2.3, -19]]) shelf(x, z, -1, 'far shelf row');
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.MeshStandardMaterial({ map: (() => { const t = canvasTex(128, 128, (g) => { g.fillStyle = '#D9D2C5'; g.fillRect(0, 0, 128, 128); g.strokeStyle = 'rgba(110,100,86,0.8)'; g.lineWidth = 3; for (let k = 0; k <= 128; k += 32) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 128); g.stroke(); g.beginPath(); g.moveTo(0, k); g.lineTo(128, k); g.stroke(); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(16, 16); return t; })(), side: THREE.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.y = 4.2; world.add(ceil);
  for (let k = 0; k < 6; k++) { mesh(box(0.4, 0.06, 2.4), E('#FFF8EA', 1.0), -3 + (k % 2) * 6, 4.15, -k * 3.5 + 3).castShadow = false; } { const d = mesh(new THREE.CylinderGeometry(0.3, 0.3, 30, 10), M('#B8C2CB', { metalness: 0.5 }), 2.5, 3.7, -5); d.rotation.x = Math.PI / 2; }
  const mt = motes([-3, 0.3, -6, 3, 3.5, 3], 220); contrast(0.9); const aide = person({ height: 1.75, skin: PAL.skin[0], hair: PAL.hair[3], top: PAL.teal, bottom: PAL.charcoal }); const aw = walker(aide, [[-6, -1.5], [3.5, -1.5]], 0, 0.6); atmo('clerk walking');
  update = (t, u, e) => { mt(t); aw(t); standPose(clerk, t); clerk.userData.arms[0].rotation.x = -0.9; clerk.userData.hd.rotation.y = mix(-0.3, 0.5, sm(2, 4, t)); gapGlow.material.emissiveIntensity = 0.15 + 0.1 * Math.sin(t * 2);
    camera.position.set(mix(1.8, 1.4, e), 1.6, mix(6.4, 5.4, e)); camera.lookAt(0.2, 1.3, 0); camera.fov = 50; camera.updateProjectionMatrix(); };
}

run(update, overlay);
