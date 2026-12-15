// HMS Beagle: "The Passenger Who Wasn't on the Payroll". On This Day Short for 27 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the ship, harbour, islands, rooms and people are stylised.
// Facts (Wikipedia "Second voyage of HMS Beagle" and "HMS Beagle", read 7 Dec 2026): Beagle left Plymouth Sound on 27 December 1831;
//   Charles Darwin, 22, a recent Cambridge graduate, sailed as a self-funded guest with no official appointment; Captain Robert FitzRoy
//   wanted a gentleman companion and later said he nearly rejected Darwin over the shape of his nose (physiognomy); 22 chronometers were
//   kept in FitzRoy's cabin; Beagle was a Cherokee-class brig-sloop, 90.3 ft (27.5 m) long, 65 crew plus 9 supernumeraries; the offer said
//   two years, the voyage lasted almost five; about 3 years 3 months on land and 18 months at sea; Galapagos 15 Sept to 20 Oct 1835;
//   back at Falmouth on 2 October 1836. On the Origin of Species was published in 1859.
// Colour meaning: sea blue = the voyage; sail cream = the ship; lava black and cactus green = the islands; warm wood = the study.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// B01 hook, WIDE (+6 deg, 50 deg FOV, slow push). Location: the shore of Plymouth Sound, 27 Dec 1831, bright winter morning.
//   Foreground: the stone quay, bollards, rope coils, crates, a beached rowing boat, people waving. Hero: HMS Beagle under sail.
//   Midground: a ship at anchor, rowing boats, buoys, a fishing boat, Drake's Island with its fort. Background: the far shore,
//   Plymouth houses, the church tower, hills, a windmill. Atmosphere: waves, gulls wheeling, sails and flags moving, people waving.
// B02 the companion, MEDIUM (+4 deg, 46 deg FOV, slow push). Location: Beagle's quarterdeck, leaving the Sound.
//   Foreground: a rope coil, a barrel. Hero: Darwin at the rail. Midground: FitzRoy, the mainmast and sails, the capstan, a carronade,
//   sailors hauling, a hatch. Background: the foremast, the bowsprit, the Cornish coast, a headland, a fishing boat.
//   Atmosphere: sails billowing, sailors hauling, gulls, the deck rolling.
// B03 22 chronometers, CLOSE (+2 deg, 40 deg FOV, slow push). Location: FitzRoy's cabin.
//   Hero: the open case of chronometers. Midground: more chronometer boxes, the chart table and chart, dividers, a sextant, a barometer,
//   a lamp, books. Background: the stern windows, the sea and a far ship outside. Atmosphere: second hands ticking, the lamp swinging.
// B04 a small ship and a long trip, MEDIUM (+8 deg, 50 deg FOV, slow push, rolling). Location: Beagle on the open Atlantic.
//   Foreground: the wheel, the skylight. Hero: Darwin hunched at the rail, seasick. Midground: crew on deck and aloft, masts, guns, boats,
//   the capstan, barrels. Background: the bow, whitecaps, a squall cloud, a far ship, a far island. Atmosphere: the roll, spray, crew working.
// B05 the islands, WIDE (+6 deg, 52 deg FOV, slow pan). Location: a Galapagos shore, Sept 1835.
//   Foreground: lava rocks, a marine iguana, a specimen box. Hero: Darwin crouched by a giant tortoise.
//   Midground: more tortoises, tree cacti, finches, the ship's boat on the beach, sailors carrying specimens, sea lions.
//   Background: Beagle at anchor, volcanic cones, an islet, a sea stack. Atmosphere: finches hopping, waves, sailors walking.
// B06 payoff, MEDIUM (+4 deg, 44 deg FOV, slow push). Location: Darwin's study, 1859.
//   Foreground: a chair with books. Hero: Darwin writing at the desk. Midground: the manuscript, specimen jars, bird skins, a microscope,
//   a globe, bookshelves, a clock. Background: the garden through the windows, trees, a greenhouse, a wall. Atmosphere: the pen moving,
//   the clock pendulum, dust in the light.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, walkPose, sitPose, prop, run, hero, atmo, bloom } from './wbt_kit.js';
import { aim, contrast, richSky, wideLight, ground } from './wbt_common.js';
import { folk, crowd, idlers, pick, vibrance, shadowBox, townArc, leafyTree, hills } from './wbt_hol.js';
import { tex, planks, paneled, wallpaper, room, indoorLight, windowOpen, holedWall, table, chair, portrait, papers, bottleRow, dust } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { B01: 'wide', B02: 'medium', B03: 'close', B04: 'medium', B05: 'wide', B06: 'medium' }[S] || 'medium';
let update = () => {};
const sweep = [];
camera.near = 0.1; camera.far = 3000; camera.updateProjectionMatrix();
const SEA_Y = -2.4;

// ---------------------------------------------------------------- helpers
function line(a, b, r = 0.03, mat = M('#4A3A2A'), parent) { const d = b.clone().sub(a); const m = mesh(new THREE.CylinderGeometry(r, r, d.length(), 4), mat, 0, 0, 0, parent);
  m.position.copy(a).add(b).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); m.castShadow = false; return m; }
function sea(y = SEA_Y, col = '#2F7FA8', rough = false) { const t = tex(256, 256, (c) => { c.fillStyle = col; c.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 2600; i++) { c.fillStyle = pick(rough ? ['rgba(255,255,255,0.55)', 'rgba(10,30,60,0.4)', 'rgba(150,210,230,0.4)'] : ['rgba(255,255,255,0.35)', 'rgba(10,40,70,0.35)', 'rgba(140,210,230,0.35)']); c.fillRect(rnd() * 256, rnd() * 256, 4 + rnd() * 14, 1 + rnd() * 1.5); } }, [90, 90]);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.MeshStandardMaterial({ map: t, roughness: 0.32, metalness: 0.08 })); m.rotation.x = -Math.PI / 2; m.position.y = y; m.receiveShadow = true; world.add(m);
  atmo('waves rolling'); sweep.push((tt) => t.offset.set(tt * 0.003, tt * 0.008)); return m; }
const sailT = canvasTex(256, 256, (c) => { c.fillStyle = '#EFE3C6'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 2500; i++) { c.fillStyle = pick(['rgba(150,125,90,0.25)', 'rgba(255,255,245,0.4)']); c.fillRect(rnd() * 256, rnd() * 256, 1 + rnd() * 2, 3 + rnd() * 6); }
  c.fillStyle = 'rgba(110,90,60,0.55)'; for (let x = 0; x < 256; x += 10) c.fillRect(x, 0, 2, 256); for (const y of [56, 96, 136]) { c.fillStyle = 'rgba(90,70,50,0.6)'; c.fillRect(0, y, 256, 3); c.fillStyle = '#6A5236'; for (let x = 4; x < 256; x += 12) c.fillRect(x, y + 4, 2, 7); }
  for (let i = 0; i < 10; i++) { c.fillStyle = pick(['rgba(210,190,150,0.7)', 'rgba(180,160,120,0.6)']); const x = rnd() * 220, y = 150 + rnd() * 90; c.fillRect(x, y, 18 + rnd() * 16, 14 + rnd() * 12); c.strokeStyle = 'rgba(100,80,50,0.6)'; c.strokeRect(x, y, 18, 14); }
  c.fillStyle = '#8A7050'; c.fillRect(0, 0, 256, 5); c.fillRect(0, 251, 256, 5); c.fillRect(0, 0, 5, 256); c.fillRect(251, 0, 5, 256); for (let i = 0; i < 30; i++) { c.fillStyle = 'rgba(120,110,90,0.25)'; c.beginPath(); c.arc(rnd() * 256, 160 + rnd() * 96, 3 + rnd() * 10, 0, 7); c.fill(); } });
const SAILM = new THREE.MeshStandardMaterial({ map: sailT, side: THREE.DoubleSide, roughness: 0.95 });
function sail(parent, y0, y1, wb, wt, bul = 0.8) { const g = new THREE.PlaneGeometry(1, 1, 8, 6); const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const u = p.getX(i) + 0.5, v = p.getY(i) + 0.5; const w = mix(wb, wt, v); p.setXYZ(i, (u - 0.5) * w, mix(y0, y1, v), -bul * Math.sin(Math.PI * u) * (0.35 + 0.65 * Math.sin(Math.PI * Math.min(1, v * 1.15)))); }
  g.computeVertexNormals(); const m = mesh(g, SAILM, 0, 0, -0.45, parent); m.castShadow = false; return m; }
function tri(parent, a, b, c) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([...a.toArray(), ...b.toArray(), ...c.toArray()], 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, 1, 0, 0.5, 1], 2)); g.computeVertexNormals(); const m = mesh(g, SAILM, 0, 0, 0, parent); m.castShadow = false; return m; }
const hullShape = (k = 1) => { const s = new THREE.Shape(); s.moveTo(-3.0 * k, 12 * k); s.lineTo(3.0 * k, 12 * k); s.quadraticCurveTo(3.75 * k, 4 * k, 3.65 * k, -2 * k); s.quadraticCurveTo(3.4 * k, -11 * k, 0, -15.5 * k); s.quadraticCurveTo(-3.4 * k, -11 * k, -3.65 * k, -2 * k); s.quadraticCurveTo(-3.75 * k, 4 * k, -3.0 * k, 12 * k); return s; };
const ext = (shape, depth, mat, y, parent) => { const m = mesh(new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: false, curveSegments: 10 }), mat, 0, y, 0, parent); m.rotation.x = Math.PI / 2; return m; };
const deckT = (() => { const t = planks('#C9A878', [0.3, 0.3]); t.rotation = Math.PI / 2; return t; })();
function barrel(name, x, z, parent, y = 0) { const g = prop(name, x, z, rnd() * 3, y, parent); mesh(new THREE.CylinderGeometry(0.28, 0.24, 0.8, 10), new THREE.MeshStandardMaterial({ map: tex(32, 32, (c) => { c.fillStyle = '#8A5A34'; c.fillRect(0, 0, 32, 32); c.fillStyle = 'rgba(40,25,10,0.5)'; for (let x = 0; x < 32; x += 4) c.fillRect(x, 0, 1, 32); c.fillStyle = '#4A4A4E'; c.fillRect(0, 5, 32, 3); c.fillRect(0, 24, 32, 3); }) }), 0, 0.4, 0, g); return g; }
function coil(name, x, z, parent, y = 0) { const g = prop(name, x, z, 0, y, parent); for (let k = 0; k < 3; k++) { const t = mesh(new THREE.TorusGeometry(0.32 - k * 0.07, 0.04, 5, 14), M('#B89A6A'), 0, 0.04 + k * 0.07, 0, g); t.rotation.x = Math.PI / 2; } return g; }
function gun(name, x, z, side, parent) { const g = prop(name, x, z, side > 0 ? -Math.PI / 2 : Math.PI / 2, 0, parent); mesh(box(0.7, 0.35, 0.8), M('#9A6A44'), 0, 0.2, 0, g); const b = mesh(new THREE.CylinderGeometry(0.12, 0.16, 1.1, 10), M('#6E737C', { metalness: 0.4, roughness: 0.5 }), 0, 0.55, 0.25, g); b.rotation.x = Math.PI / 2; return g; }

// the ship: deck at y = 0 in its own frame, bow toward local -z. o.furled: sails stowed. Returns { g, sails, flags }
function ship(x, z, ry, o = {}) { const g = new THREE.Group(); g.position.set(x, o.y ?? 0, z); g.rotation.y = ry; world.add(g); g.userData.root = true; if (o.name) { g.name = o.name; g.userData.prop = true; }
  const sails = [], flags = [];
  ext(hullShape(), 2.7, M('#4E5462', { roughness: 0.6 }), 0, g); ext(hullShape(1.012), 0.32, M('#E8DCB8'), -0.35, g); ext(hullShape(1.014), 0.4, M('#B8733A', { metalness: 0.3 }), -2.2, g);
  { const s = hullShape(); s.holes.push(new THREE.Path(hullShape(0.95).getPoints(30))); ext(s, 1.0, new THREE.MeshStandardMaterial({ map: planks('#C9A878', [0.25, 0.25]), roughness: 0.7, side: THREE.DoubleSide }), 1.0, g); }
  { const r = hullShape(1.0); const rail = new THREE.Shape(r.getPoints(40)); rail.holes.push(new THREE.Path(hullShape(0.955).getPoints(40))); ext(rail, 0.08, M('#C9A46A'), 1.05, g); }
  { const d = mesh(new THREE.ShapeGeometry(hullShape(0.955), 12), new THREE.MeshStandardMaterial({ map: deckT, side: THREE.DoubleSide, roughness: 0.85 }), 0, 0.02, 0, g); d.rotation.x = Math.PI / 2; d.castShadow = false; }
  { const p = mesh(new THREE.PlaneGeometry(5.6, 2.2), new THREE.MeshStandardMaterial({ map: canvasTex(128, 48, (c) => { c.fillStyle = '#2A2C32'; c.fillRect(0, 0, 128, 48); c.fillStyle = '#E8DCB8'; c.fillRect(0, 4, 128, 4); for (let k = 0; k < 5; k++) { c.fillStyle = '#F2D98A'; c.fillRect(8 + k * 24, 16, 14, 16); c.fillStyle = '#C9A46A'; c.fillRect(6 + k * 24, 14, 18, 2); } }) }), 0, -0.6, 12.02, g); }
  const RIG = M('#3B2E22');
  function mastRig(name, z, h, yards) { const mg = prop(name, 0, z, 0, 0, g);
    mesh(new THREE.CylinderGeometry(0.2, 0.3, h * 0.62, 10), M('#B08A5A'), 0, h * 0.31, 0, mg); mesh(new THREE.CylinderGeometry(0.08, 0.17, h * 0.48, 8), M('#B08A5A'), 0, h * 0.76, 0, mg);
    mesh(box(1.7, 0.14, 1.5), M('#8A6A48'), 0, h * 0.58, 0, mg); mesh(box(1.2, 0.08, 0.3), M('#8A6A48'), 0, h * 0.86, 0, mg);
    yards.forEach(([y, w], i) => { const yd = mesh(new THREE.CylinderGeometry(0.11, 0.11, w, 6), M('#8A6A48'), 0, y, -0.3, mg); yd.rotation.z = Math.PI / 2;
      if (o.furled) { const f = mesh(new THREE.CylinderGeometry(0.22, 0.22, w * 0.9, 8), M('#E8DCC0'), 0, y - 0.15, -0.35, mg); f.rotation.z = Math.PI / 2; }
      else sails.push(i === 0 ? sail(mg, y - 5.2, y - 0.1, w * 1.0, w * 0.96) : sail(mg, yards[i - 1][0] + 0.25, y - 0.1, yards[i - 1][0] ? w * 1.18 : w, w * 0.96)); });
    for (const s of [-1, 1]) { for (let k = 0; k < 4; k++) line(V(s * 0.3, h * 0.58, z), V(s * 3.45, 1.05, z + 0.8 + k * 0.7), 0.025, RIG, g); line(V(s * 0.12, h * 0.86, z), V(s * 0.8, h * 0.58, z + 0.3), 0.02, RIG, g); }
    const pen = mesh(new THREE.PlaneGeometry(2.4, 0.18), M('#C0392B', { side: THREE.DoubleSide }), 0, h + 0.1, 1.2, mg); pen.rotation.y = Math.PI / 2; pen.castShadow = false; flags.push(pen); return mg; }
  const fore = mastRig('foremast and sails', -8, 22, [[7.2, 14], [12.8, 11], [17.4, 8]]); const main = mastRig('mainmast and sails', -0.5, 24, [[7.6, 15], [13.6, 12], [18.6, 8.5]]);
  const miz = prop('mizzen mast and spanker', 0, 7, 0, 0, g); mesh(new THREE.CylinderGeometry(0.12, 0.24, 17, 8), M('#B08A5A'), 0, 8.5, 0, miz); mesh(box(1.2, 0.12, 1.0), M('#8A6A48'), 0, 10, 0, miz);
  line(V(0, 2.4, 7.2), V(0, 2.4, 13.6), 0.08, M('#8A6A48'), g); line(V(0, 12.5, 7.2), V(0, 11.2, 12.8), 0.07, M('#8A6A48'), g);
  if (!o.furled) { sails.push(tri(miz, V(0, 2.6, 0.25), V(0, 12.3, 0.25), V(0, 2.6, 6.4)), tri(miz, V(0, 12.3, 0.25), V(0, 11.2, 5.8), V(0, 2.6, 6.4))); }
  for (const s of [-1, 1]) for (let k = 0; k < 3; k++) line(V(s * 0.2, 10, 7), V(s * 3.1, 1.05, 7.6 + k * 0.8), 0.022, RIG, g);
  const bow = prop('bowsprit and jibs', 0, -15, 0, 0, g); line(V(0, 1.0, 0), V(0, 4.4, -9.5), 0.17, M('#B08A5A'), bow);
  if (!o.furled) { sails.push(tri(bow, V(0, 16.5, 7.0), V(0, 4.2, -9.0), V(0, 2.0, -0.6)), tri(bow, V(0, 14.2, 7.2), V(0, 3.2, -5.5), V(0, 1.6, 0.8))); }
  line(V(0, 22, -8), V(0, 4.4, -24.5), 0.03, RIG, g); line(V(0, 24, -0.5), V(0, 21, -8), 0.03, RIG, g); line(V(0, 17, 7), V(0, 22, -0.5), 0.03, RIG, g); line(V(0, 12.5, -8), V(0, 1.3, -15.2), 0.03, RIG, g);
  { const fp = prop('ensign at the stern', 0, 12.3, 0, 0, g); line(V(0, 0, 0), V(0, 5.0, 0.6), 0.05, M('#8A6A48'), fp); const f = mesh(new THREE.PlaneGeometry(2.2, 1.3), new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, map: canvasTex(66, 40, (c) => { c.fillStyle = '#C0392B'; c.fillRect(0, 0, 66, 40); c.fillStyle = '#F6F1E7'; c.fillRect(0, 0, 30, 20); c.fillStyle = '#C0392B'; c.fillRect(12, 0, 6, 20); c.fillRect(0, 7, 30, 6); }) }), 0, 4.3, 1.7, fp); f.rotation.y = Math.PI / 2; f.castShadow = false; flags.push(f); }
  if (!o.bare) {
    { const w = prop('ship\'s wheel', 0, 10.0, 0, 0, g); mesh(box(0.25, 1.0, 0.25), M('#6A4A2E'), 0, 0.5, 0, w); const wh = mesh(new THREE.TorusGeometry(0.55, 0.04, 6, 16), M('#8A5A34'), 0, 1.15, -0.18, w); for (let k = 0; k < 8; k++) { const sp = mesh(box(0.03, 1.35, 0.03), M('#8A5A34'), 0, 1.15, -0.18, w); sp.rotation.z = k * Math.PI / 8; } }
    { const c = prop('capstan', 0, 3.4, 0, 0, g); mesh(new THREE.CylinderGeometry(0.42, 0.5, 0.9, 10), M('#8A5A34'), 0, 0.45, 0, c); mesh(new THREE.CylinderGeometry(0.55, 0.55, 0.12, 10), M('#6A4A2E'), 0, 0.95, 0, c); }
    { const s = prop('skylight', 0, 6.2, 0, 0, g); mesh(box(1.4, 0.5, 1.0), M('#8A6A48'), 0, 0.25, 0, s); mesh(box(1.3, 0.05, 0.9), M('#BFE0F4', { roughness: 0.2, metalness: 0.2 }), 0, 0.52, 0, s); }
    for (const hz of [-3.4, -11]) { const h = prop('hatch grating', 0, hz, 0, 0, g); mesh(box(1.6, 0.3, 1.3), new THREE.MeshStandardMaterial({ map: tex(32, 32, (c) => { c.fillStyle = '#9A7A52'; c.fillRect(0, 0, 32, 32); c.fillStyle = '#3B2A20'; for (let a = 2; a < 32; a += 6) for (let b2 = 2; b2 < 32; b2 += 6) c.fillRect(a, b2, 3, 3); }) }), 0, 0.15, 0, h); }
    for (const s of [-1, 1]) for (const gz of [-9.5, -5.5, 1.5, 5.0]) gun(s > 0 ? 'carronade' : 'carronade to port', s * 2.9, gz, s, g);
    { const b = prop('ship\'s boat', 0, -6.6, 0, 0.5, g); mesh(box(1.3, 0.5, 3.6), M('#F1EEE6'), 0, 0.25, 0, b); mesh(box(1.1, 0.1, 3.3), M('#8A6A48'), 0, 0.42, 0, b); mesh(box(0.2, 0.5, 0.2), M('#6A4A2E'), 0, -0.25, -1, b); mesh(box(0.2, 0.5, 0.2), M('#6A4A2E'), 0, -0.25, 1, b); }
    { const bl = prop('ship\'s bell', 0.9, -12.6, 0, 0, g); mesh(box(0.1, 1.3, 0.1), M('#6A4A2E'), 0, 0.65, 0, bl); mesh(new THREE.CylinderGeometry(0.1, 0.16, 0.22, 10), M('#C9A040', { metalness: 0.7, roughness: 0.3 }), 0.12, 1.15, 0, bl); }
    for (const [bx, bz] of [[-2.6, -1.8], [-2.55, -1.2], [2.6, -7.5], [-2.6, 3.2]]) barrel('water cask', bx, bz, g);
    for (const s of [-1, 1]) { const d = prop('quarter boat on davits', s * 4.3, 8.6, 0, 1.4, g); mesh(box(1.1, 0.45, 3.2), M('#F1EEE6'), 0, 0, 0, d); mesh(box(0.08, 1.4, 0.08), M('#2E3034'), -s * 0.5, 0.5, -1.2, d); mesh(box(0.08, 1.4, 0.08), M('#2E3034'), -s * 0.5, 0.5, 1.2, d); }
  }
  sweep.push((t) => { sails.forEach((s, k) => (s.scale.z = 1 + 0.08 * Math.sin(t * 1.3 + k))); flags.forEach((f, k) => { f.rotation.x = 0.15 * Math.sin(t * 5 + k); f.scale.y = 1 + 0.06 * Math.sin(t * 7 + k); }); });
  atmo('sails billowing'); return { g, sails, flags, fore, main, miz, bow }; }

// people
const topHat = (p, col = '#2A2A30') => { const hd = p.userData.hd, hh = p.userData.h / 6.5; mesh(new THREE.CylinderGeometry(hh * 0.6, hh * 0.6, hh * 0.04, 12), M(col), 0, hh * 0.38, 0, hd); mesh(new THREE.CylinderGeometry(hh * 0.4, hh * 0.38, hh * 0.6, 12), M(col), 0, hh * 0.68, 0, hd); };
function darwin(o = {}) { const p = folk({ top: '#3E5A44', bottom: '#C9B89A', hair: '#6E4A2E', longHair: false, height: 1.8, collar: '#F6F1E7', skin: PAL.skin[0], ...o }); if (o.hat !== false) topHat(p); return p; }
function fitzroy() { const p = folk({ top: '#34507E', bottom: '#F1EEE6', hair: '#3B2A20', longHair: false, height: 1.76, collar: '#F6F1E7', skin: PAL.skin[0] }); const hd = p.userData.hd, hh = p.userData.h / 6.5;
  for (const s of [-1, 1]) mesh(box(0.1, 0.03, 0.12), M('#D9B24A', { metalness: 0.6 }), s * 0.22, -0.03, 0, p.userData.arms[s > 0 ? 1 : 0]); const hat = mesh(new THREE.CylinderGeometry(hh * 0.15, hh * 0.15, hh * 1.3, 3), M('#1A1A22'), 0, hh * 0.45, 0, hd); hat.rotation.z = Math.PI / 2; hat.scale.set(1, 1, 2.2); return p; }
const SAILOR = { top: ['#F1EEE6', '#2E3E5E', '#F1EEE6', '#7A2E2E'], bottom: ['#F1EEE6', '#2E3E5E', '#C9B89A'] };
function sailor() { const p = folk({ top: pick(SAILOR.top), bottom: pick(SAILOR.bottom), longHair: false, height: 1.62 + rnd() * 0.16 }); if (rnd() < 0.5) mesh(new THREE.CylinderGeometry(0.15, 0.17, 0.08, 10), M(pick(['#2A2A30', '#E8D49A'])), 0, 0.11, 0, p.userData.hd); return p; }
function gulls(n, cx, cy, cz, r, name = 'gulls wheeling') { const bs = []; for (let i = 0; i < n; i++) { const g = new THREE.Group(); world.add(g); const wm = M('#F6F6F2');
    const a = mesh(box(0.7, 0.03, 0.18), wm, -0.35, 0, 0, g), b = mesh(box(0.7, 0.03, 0.18), wm, 0.35, 0, 0, g); mesh(box(0.14, 0.12, 0.4), wm, 0, 0, 0, g); a.castShadow = b.castShadow = false; bs.push({ g, a, b, k: rnd() * 6, rr: r * (0.5 + rnd() * 0.5), h: cy + rnd() * 6 }); }
  atmo(name); sweep.push((t) => bs.forEach((s) => { const an = t * 0.35 + s.k; s.g.position.set(cx + Math.cos(an) * s.rr, s.h + Math.sin(t + s.k) * 0.8, cz + Math.sin(an) * s.rr); s.g.rotation.y = -an; const f = 0.4 * Math.sin(t * 6 + s.k); s.a.rotation.z = f; s.b.rotation.z = -f; })); }
function rowboat(name, x, z, ry, y = SEA_Y, rowers = 0) { const g = prop(name, x, z, ry, y); mesh(box(1.4, 0.5, 4.2), M(pick(['#F1EEE6', '#2E5E8A', '#B65E48'])), 0, 0.15, 0, g); mesh(box(1.2, 0.1, 3.8), M('#8A6A48'), 0, 0.32, 0, g); mesh(new THREE.ConeGeometry(0.7, 1.0, 4), M('#F1EEE6'), 0, 0.15, -2.4, g).rotation.x = -Math.PI / 2;
  for (let k = 0; k < rowers; k++) { const p = sailor(); g.add(p); p.position.set(0, -0.4, -1 + k * 1.1); } return g; }
function smallShip(name, x, z, ry, s = 1, furled = true) { const g = prop(name, x, z, ry, SEA_Y); g.scale.setScalar(s); mesh(box(5, 2.2, 18), M('#3A3530'), 0, 1.0, 0, g); mesh(new THREE.ConeGeometry(2.5, 5, 4), M('#3A3530'), 0, 1.0, -11, g).rotation.x = -Math.PI / 2;
  for (const [mz, h] of [[-4, 16], [3, 17]]) { mesh(new THREE.CylinderGeometry(0.15, 0.25, h, 6), M('#B08A5A'), 0, 2 + h / 2, mz, g); for (const yy of [7, 11, 14]) { const y = mesh(new THREE.CylinderGeometry(furled ? 0.25 : 0.1, furled ? 0.25 : 0.1, 9 - yy * 0.3, 6), M(furled ? '#E8DCC0' : '#8A6A48'), 0, 2 + yy, mz, g); y.rotation.z = Math.PI / 2; }
    if (!furled) { const sm2 = mesh(box(8, 9, 0.1), SAILM, 0, 2 + 10, mz - 0.4, g); sm2.castShadow = false; } } return g; }
function fishing(name, x, z, ry) { const g = prop(name, x, z, ry, SEA_Y); mesh(box(2.2, 1.0, 7), M('#5A4A3A'), 0, 0.4, 0, g); mesh(new THREE.CylinderGeometry(0.08, 0.1, 7, 6), M('#8A6A48'), 0, 4, -0.5, g);
  const s = mesh(new THREE.PlaneGeometry(3.2, 4.6), M('#B8482E', { side: THREE.DoubleSide }), 0, 4.2, 0.9, g); s.rotation.y = Math.PI / 2; return g; }

// ---------------------------------------------------------------- outdoor light and land
function outdoor(o = {}) { richSky(o.sky || ['#5B8ED2', '#93BCE8', '#DCE6EC', '#F4E2C8'], o.streaks ?? 460); scene.fog = new THREE.Fog(C(o.fog || '#DCE4EA'), o.f0 ?? 120, o.f1 ?? 1400); wideLight();
  hemi.intensity = o.hemi ?? 1.3; sun.intensity = o.sun ?? 2.8; sun.position.set(...(o.sunAt || [-30, 22, 18])); renderer.toneMappingExposure = o.exp ?? 1.05; bloom.strength = 0.18; contrast(o.contrast ?? 0.5); vibrance(o.vib ?? 1.2); }
const grassT = (rep) => tex(256, 256, (c) => { c.fillStyle = '#7E9A5A'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 7000; i++) { c.fillStyle = pick(['rgba(50,80,30,0.45)', 'rgba(200,210,150,0.4)', 'rgba(120,100,60,0.35)']); c.fillRect(rnd() * 256, rnd() * 256, 1 + rnd() * 2, 2 + rnd() * 3); } }, rep);
const stoneT = (rep, base = '#A8A090') => tex(128, 128, (c) => { c.fillStyle = base; c.fillRect(0, 0, 128, 128); for (let y = 0; y < 128; y += 16) for (let x = (y / 16) % 2 ? 0 : 12; x < 128; x += 24) { c.fillStyle = pick(['rgba(255,255,255,0.18)', 'rgba(0,0,0,0.12)', 'rgba(140,110,80,0.2)']); c.fillRect(x + 1, y + 1, 22, 14); }
  c.fillStyle = 'rgba(50,45,40,0.5)'; for (let y = 0; y < 128; y += 16) c.fillRect(0, y, 128, 1); for (let y = 0; y < 128; y += 16) for (let x = (y / 16) % 2 ? 0 : 12; x < 128; x += 24) c.fillRect(x, y, 1, 16); }, rep);
function land(x0, x1, z0, z1, top, t, name) { const m = mesh(box(x1 - x0, top - SEA_Y + 3, z1 - z0), new THREE.MeshStandardMaterial({ map: t, roughness: 0.9 }), (x0 + x1) / 2, (top + SEA_Y - 3) / 2, (z0 + z1) / 2); m.castShadow = false; if (name) m.name = name; return m; }
function windmill(name, x, z, y = 0) { const g = prop(name, x, z, rnd() * 6, y); mesh(new THREE.CylinderGeometry(2.2, 3.2, 12, 8), M('#E8DCC0'), 0, 6, 0, g); mesh(new THREE.ConeGeometry(2.6, 3, 8), M('#6A4A3A'), 0, 13.5, 0, g);
  const hub = new THREE.Group(); hub.position.set(0, 12, 2.6); g.add(hub); for (let k = 0; k < 4; k++) { const b = mesh(box(1.2, 9, 0.15), M('#F1EEE6'), 0, 4.5, 0, hub); b.position.set(Math.sin(k * Math.PI / 2) * 4.5, Math.cos(k * Math.PI / 2) * 4.5, 0); b.rotation.z = -k * Math.PI / 2; } sweep.push((t) => (hub.rotation.z = t * 0.4)); return g; }
function church(name, x, z, y = 0) { const g = prop(name, x, z, rnd() * 6, y); mesh(box(8, 9, 18), new THREE.MeshStandardMaterial({ map: stoneT([2, 2], '#B8B0A0') }), 0, 4.5, 0, g); mesh(box(5, 24, 5), new THREE.MeshStandardMaterial({ map: stoneT([1, 4], '#B0A898') }), 0, 12, 10, g); for (const s of [-1, 1]) for (const q of [-1, 1]) mesh(new THREE.ConeGeometry(0.4, 2, 4), M('#8A8478'), s * 2.2, 25, 10 + q * 2.2, g); return g; }
function fort(name, x, z, y = 0, s = 1) { const g = prop(name, x, z, rnd() * 6, y); g.scale.setScalar(s); const r = mesh(blob(14, 1, 0.3), M('#7F8A6A'), 0, -4, 0, g); r.scale.set(1.6, 0.6, 1); mesh(box(18, 5, 10), new THREE.MeshStandardMaterial({ map: stoneT([3, 1], '#C9C0A8') }), 0, 5, 0, g); mesh(box(4, 4, 4), M('#B8B0A0'), 6, 9, 0, g); return g; }

// ---------------------------------------------------------------- B01: leaving Plymouth Sound
if (S === 'B01') {
  const CAM = V(4, 3.4, 34), TGT = V(-6, 7, -30); outdoor({ exp: 1.0 }); shadowBox(-6, -10, 60, [-0.7, 0.8, 0.5]); const at = aim(CAM, TGT); sea();
  land(-400, 400, 20, 120, 0, grassT([60, 20]), 'shore'); land(-400, 400, 17, 20, -0.3, stoneT([120, 1]), 'quay wall');
  { const q = mesh(box(800, 0.06, 3.2), new THREE.MeshStandardMaterial({ map: stoneT([240, 1], '#B8B0A0') }), 0, 0.03, 21.6); q.castShadow = false; }
  land(-1500, 1500, -1400, -330, 1.2, grassT([200, 60]), 'far shore');
  const sh = ship(-2, -22, 0.85); hero(sh.g);
  for (const [bx, bz] of [[-5, 22.6], [9, 22.6], [1.5, 22.6]]) { const b = prop('bollard', bx, bz, 0, 0); mesh(new THREE.CylinderGeometry(0.22, 0.28, 0.7, 10), M('#5E6168'), 0, 0.35, 0, b); }
  coil('rope coil', 3, 24.5); barrel('barrel on the quay', -1.5, 25.6); barrel('second barrel', -2.1, 26.1);
  { const c = prop('crates', 7.5, 26.8, 0.3, 0); mesh(box(1.0, 0.8, 0.8), new THREE.MeshStandardMaterial({ map: planks('#B08A5A', [1, 1]) }), 0, 0.4, 0, c); mesh(box(0.8, 0.6, 0.7), new THREE.MeshStandardMaterial({ map: planks('#9A7448', [1, 1]) }), 0.1, 1.1, 0, c); }
  rowboat('rowing boat pulled up', 12.5, 25.2, 1.1, 0);
  { const a = prop('anchor', -7.5, 25, 0.4, 0); mesh(box(0.12, 1.6, 0.12), M('#3A3A40'), 0, 0.8, 0, a); const ar = mesh(new THREE.TorusGeometry(0.55, 0.07, 5, 10, Math.PI), M('#3A3A40'), 0, 0.3, 0, a); ar.rotation.z = Math.PI; }
  const wavers = idlers([[...at(11.5, -0.7), Math.PI + 0.6], [...at(12.2, -0.35), Math.PI + 0.5], [...at(11.8, 0.55), Math.PI + 0.4]].map(([x, z, r]) => [x, z, r]), { longHair: false }).ps; atmo('people waving');
    const quayFolk = crowd([[-14, 28.5, 16, 28.5]], 2, 'people walking on the quay'); sweep.push(quayFolk);
  // midground on the water
  { const [x, z] = at(85, -0.75); smallShip('ship at anchor', x, z, 0.9, 0.8); } { const [x, z] = at(120, 0.8); smallShip('second ship at anchor', x, z, -0.6, 0.7); }
  { const [x, z] = at(48, 0.75); rowboat('rowing boat', x, z, 1.2, SEA_Y, 2); } { const [x, z] = at(60, -0.7); rowboat('second rowing boat', x, z, -0.4, SEA_Y, 2); }
  { const [x, z] = at(95, 0.3); fishing('fishing boat', x, z, 1.4); } { const [x, z] = at(140, -0.2); fishing('second fishing boat', x, z, 0.4); }
  for (const [d, f] of [[52, 0.25], [70, -0.35], [100, 0.55]]) { const [x, z] = at(d, f); const b = prop('mooring buoy', x, z, 0, SEA_Y); mesh(new THREE.SphereGeometry(0.6, 10, 8), M('#C0392B'), 0, 0.3, 0, b); }
  { const [x, z] = at(190, 0.45); fort("Drake's Island fort", x, z, SEA_Y, 1); }
  // background: the far shore
  townArc(0, 60, 420, 520, 245, 300, 36, 'Plymouth houses'); { const [x, z] = at(430, -0.15); church('church tower', x, z, 1.2); } { const [x, z] = at(470, 0.5); windmill('windmill', x, z, 1.2); }
  hills(0, -820, 260, 18); { const [x, z] = at(400, -0.7); fort('Citadel on the hoe', x, z, 1.2, 1.4); }
  gulls(7, -2, 12, -4, 22);
  update = (t, u, e) => { sweep.forEach((f) => f(t)); sh.g.position.x = -2 - t * 0.66; sh.g.position.z = -22 - t * 0.64; sh.g.position.y = 0.12 * Math.sin(t * 0.9); sh.g.rotation.z = 0.02 * Math.sin(t * 0.7);
    wavers.forEach((p, k) => { standPose(p, t + k); p.userData.arms[1].rotation.x = -2.6; p.userData.arms[1].rotation.z = 0.4 * Math.sin(t * 5 + k); });
    camera.position.set(mix(4, 2.5, e), 3.4, mix(34, 31, e)); camera.lookAt(-4 - t * 0.5, 8, -24 - t * 0.4); camera.fov = 50; camera.updateProjectionMatrix(); };
}
// ---------------------------------------------------------------- B02: Darwin and FitzRoy on the quarterdeck
if (S === 'B02') {
  const CAM = V(1.3, 1.75, 8.8), TGT = V(2.3, 1.45, 2.6); outdoor({ exp: 1.1, sunAt: [30, 26, 20] }); shadowBox(0, 0, 24, [0.7, 0.9, 0.5]); const at = aim(CAM, TGT); sea();
  const sh = ship(0, 0, 0);
  const dw = darwin(); hero(dw); dw.position.set(2.45, 0, 2.5); dw.rotation.y = -0.5; const fr = fitzroy(); fr.position.set(1.4, 0, 3.7); fr.rotation.y = 2.5;
  coil('rope coil', 2.2, 6.9, sh.g); barrel('barrel by the rail', 2.65, 7.4, sh.g);
  const haul = idlers([[-2.1, -1.6, 0.2], [-2.0, -2.5, 0.2], [-1.9, -3.4, 0.1]], { top: '#F1EEE6', bottom: '#2E3E5E', longHair: false }).ps; atmo('sailors hauling');
  sweep.push(crowd([[-1.7, 2.2, -1.7, -9.0], [1.7, -1.6, 1.7, -9.0]], 1, 'sailors walking', { top: '#2E3E5E', bottom: '#F1EEE6', longHair: false }));
  land(-3000, 3000, -3000, -700, 1.0, grassT([300, 200]), 'Cornish coast');
  for (const [d, f, nm] of [[260, 0.6, 'Rame Head headland'], [340, -0.4, 'cliffs'], [420, 0.1, 'far headland']]) { const [x, z] = at(d, f); const g = prop(nm, x, z, rnd() * 6, SEA_Y); const r = mesh(blob(40, 1, 0.3), M(pick(['#7F9A6A', '#8FA87A'])), 0, 0, 0, g); r.scale.set(1.4, 0.7, 1); r.castShadow = false; }
  { const [x, z] = at(120, 0.7); fishing('fishing boat', x, z, 0.6); } { const [x, z] = at(160, -0.6); smallShip('passing ship', x, z, -1.2, 0.8, false); } { const [x, z] = at(300, 0.35); church('chapel on the headland', x, z, 20); }
  gulls(4, 3, 10, -4, 10);
  update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(dw, t); dw.userData.hd.rotation.y = 0.25 * Math.sin(t * 0.5); standPose(fr, t + 1); fr.userData.arms[0].rotation.x = -0.9 - 0.2 * Math.sin(t * 1.2);
    haul.forEach((p, k) => { standPose(p, t + k); const pull = Math.sin(t * 2.0 + k * 0.4); p.userData.arms.forEach((a) => { a.rotation.x = -2.4 + 0.5 * pull; }); p.userData.body.rotation.x = -0.15 * pull; });
    const roll = 0.025 * Math.sin(t * 0.8); camera.position.set(mix(1.3, 1.45, e), 1.75 + 0.08 * Math.sin(t * 0.8), mix(8.8, 8.0, e)); camera.lookAt(2.2, 1.45, 2.6); camera.rotation.z += roll; camera.fov = 46; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- B03: the chronometers in FitzRoy's cabin
const dialT = canvasTex(64, 64, (c) => { c.fillStyle = '#F6F1E2'; c.beginPath(); c.arc(32, 32, 31, 0, 7); c.fill(); c.strokeStyle = '#2A2A30'; c.lineWidth = 1.5; c.beginPath(); c.arc(32, 32, 27, 0, 7); c.stroke();
  c.fillStyle = '#2A2A30'; for (let k = 0; k < 60; k++) { const a = k * Math.PI / 30, r0 = k % 5 ? 25 : 21; c.fillRect(32 + Math.cos(a) * r0 - 0.7, 32 + Math.sin(a) * r0 - 0.7, k % 5 ? 1.2 : 2.4, k % 5 ? 1.2 : 2.4); } c.beginPath(); c.arc(32, 46, 6, 0, 7); c.stroke(); c.fillRect(31, 16, 2, 16); c.fillRect(32, 31, 10, 2); });
function chrono(parent, x, y, z, hands) { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); mesh(box(0.2, 0.12, 0.2), new THREE.MeshStandardMaterial({ map: planks('#A8805C', [0.5, 0.5]) }), 0, 0.06, 0, g); mesh(box(0.21, 0.015, 0.21), M('#D8B860', { metalness: 0.25, roughness: 0.4 }), 0, 0.122, 0, g);
  mesh(new THREE.CylinderGeometry(0.075, 0.075, 0.02, 20), M('#D8B860', { metalness: 0.25, roughness: 0.4 }), 0, 0.135, 0, g); const d = mesh(new THREE.CircleGeometry(0.068, 24), new THREE.MeshStandardMaterial({ map: dialT, roughness: 0.4 }), 0, 0.146, 0, g); d.rotation.x = -Math.PI / 2;
  const h = mesh(box(0.003, 0.002, 0.02), M('#1A1A22'), 0, 0.149, 0, g); const piv = new THREE.Group(); piv.position.set(0, 0.149, 0.02); g.add(piv); const sh2 = mesh(box(0.0025, 0.002, 0.014), M('#B8312F'), 0, 0, -0.006, piv); hands.push({ piv, k: rnd() * 60 }); return g; }
if (S === 'B03') {
  indoorLight({ hemi: 2.0, sun: 1.8, exp: 1.75, bg: '#BFD8EA', sky: '#FFF4E2', ground: '#8A6A4A' }); sun.position.set(1, 5, -6); vibrance(0.9); bloom.strength = 0.15;
  room(5.6, 4.6, 2.3, { wall: planks('#C9A878', [3, 1]), lower: paneled('#9A6A44', [4, 1]), floor: planks('#A88A68', [4, 4]), ceil: planks('#B08A5A', [3, 3]), open: true, noBack: true });
  const wallM = new THREE.MeshStandardMaterial({ map: planks('#C9A878', [3, 1]) }); holedWall(-2.3, 5.6, 2.3, [[-1.5, 1.45, 0.9, 0.7], [0, 1.45, 0.9, 0.7], [1.5, 1.45, 0.9, 0.7]], wallM);
  for (const x of [-1.5, 0, 1.5]) windowOpen(x, 1.45, -2.28, 0.9, 0.7, 0, x ? 'stern window' : 'centre stern window');
  sea(-3.0, '#3F8FB8'); { const g = smallShip('ship on the horizon', 40, -220, 0.8, 1.2, false); } { const g = prop('coastline', -60, -600, 0, -3); const r = mesh(blob(80, 1, 0.3), M('#8FA87A'), 0, 0, 0, g); r.scale.set(2, 0.35, 1); }
  { const g = prop('far island', 120, -900, 0, -3); const r = mesh(blob(70, 1, 0.3), M('#9DB08A'), 0, 0, 0, g); r.scale.set(1.5, 0.4, 1); } richSky(['#5B8ED2', '#93BCE8', '#DCE6EC', '#F4E2C8'], 420);
  const hands = [];
  const ct = table(0, -1.25, 2.4, 0.9, 0.8, 0, '#A8805C', 'chart table'); 
  const caseG = prop('open case of chronometers', -0.1, -1.4, 0.05, 0.8); hero(caseG); mesh(box(0.98, 0.08, 0.74), new THREE.MeshStandardMaterial({ map: planks('#9A7050', [1, 1]) }), 0, 0.04, 0, caseG); mesh(box(0.98, 0.5, 0.04), new THREE.MeshStandardMaterial({ map: planks('#9A7050', [1, 1]) }), 0, 0.3, -0.37, caseG);
  mesh(box(0.94, 0.02, 0.7), M('#2E5E4A'), 0, 0.085, 0, caseG); for (let r = 0; r < 3; r++) for (let q = 0; q < 4; q++) chrono(caseG, -0.33 + q * 0.22, 0.09, -0.22 + r * 0.22, hands);
  const box2 = prop('second case of chronometers', 0.95, -1.45, -0.25, 0.8); for (let r = 0; r < 2; r++) for (let q = 0; q < 3; q++) chrono(box2, -0.22 + q * 0.22, 0, -0.11 + r * 0.22, hands);
  const box3 = prop('chronometers on the shelf', -1.4, -2.1, 0, 1.0); mesh(box(1.3, 0.04, 0.35), M('#8A5A34'), 0, -0.02, 0, box3); for (let q = 0; q < 4; q++) chrono(box3, -0.45 + q * 0.3, 0, 0, hands); atmo('second hands ticking');
  { const c = prop('chart of the coast', 0.62, -0.95, 0.2, 0.805); mesh(box(0.7, 0.004, 0.5), new THREE.MeshStandardMaterial({ map: canvasTex(280, 200, (g) => { g.fillStyle = '#EFE4C8'; g.fillRect(0, 0, 280, 200); g.fillStyle = '#D8C89A'; g.beginPath(); g.moveTo(0, 0); let x = 0, y = 30; g.lineTo(0, y); const pts = []; for (let k = 0; k < 40; k++) { x += 7; y += (rnd() - 0.45) * 14; pts.push([x, y]); g.lineTo(x, y); } g.lineTo(280, 0); g.closePath(); g.fill();
    g.strokeStyle = '#2E4A6A'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(0, 30); pts.forEach(([a, b2]) => g.lineTo(a, b2)); g.stroke(); g.fillStyle = 'rgba(30,40,70,0.8)'; g.font = '9px serif'; for (let i = 0; i < 60; i++) g.fillText(String(Math.floor(rnd() * 40)), rnd() * 270, 80 + rnd() * 115);
    g.strokeStyle = 'rgba(150,60,40,0.7)'; g.lineWidth = 1; for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(0, 40 + k * 30); g.lineTo(280, 30 + k * 30); g.stroke(); g.beginPath(); g.moveTo(k * 50, 0); g.lineTo(k * 50 + 10, 200); g.stroke(); } g.strokeStyle = '#2E4A6A'; g.beginPath(); g.arc(220, 150, 30, 0, 7); g.stroke(); for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8; g.beginPath(); g.moveTo(220, 150); g.lineTo(220 + Math.cos(a) * 30, 150 + Math.sin(a) * 30); g.stroke(); } }) }), 0, 0, 0, c); }
  { const d = prop('dividers', 0.5, -0.9, 0.6, 0.81); line(V(0, 0.01, 0), V(0.12, 0.01, 0.04), 0.004, M('#C9A040', { metalness: 0.7 }), d); line(V(0, 0.01, 0), V(0.11, 0.01, -0.05), 0.004, M('#C9A040', { metalness: 0.7 }), d); }
  { const sx = prop('sextant', -0.85, -0.95, 0.8, 0.8); const a = mesh(new THREE.TorusGeometry(0.14, 0.012, 5, 12, Math.PI / 3), M('#D8B860', { metalness: 0.25, roughness: 0.4 }), 0, 0.02, 0, sx); a.rotation.x = -Math.PI / 2; line(V(0, 0.02, 0), V(0.14, 0.02, 0), 0.008, M('#C9A040', { metalness: 0.7 }), sx); line(V(0, 0.02, 0), V(0.07, 0.02, -0.12), 0.008, M('#C9A040', { metalness: 0.7 }), sx); }
  { const b = prop('barometer', 2.75, -1.2, -Math.PI / 2, 1.0); mesh(box(0.12, 0.9, 0.05), M('#7A4A2A'), 0, 0.45, 0, b); mesh(new THREE.CircleGeometry(0.1, 16), M('#F6F1E2'), 0, 0.82, 0.03, b); mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.55, 6), M('#C0C4CC'), 0, 0.35, 0.03, b); }
  { const l = prop('lamp swinging', 0.4, -0.6, 0, 2.3); const arm = new THREE.Group(); l.add(arm); line(V(0, 0, 0), V(0, -0.35, 0), 0.006, M('#3A3A40'), arm); mesh(new THREE.CylinderGeometry(0.06, 0.08, 0.16, 10), M('#C9A040', { metalness: 0.6 }), 0, -0.42, 0, arm); mesh(new THREE.SphereGeometry(0.03, 8, 6), E('#FFD27A', 1.6), 0, -0.42, 0, arm); l.userData.arm = arm; atmo('the lamp swinging'); sweep.push((t) => (arm.rotation.z = 0.12 * Math.sin(t * 0.9))); }
  { const g = prop('row of books', -1.4, -2.1, 0, 1.55); mesh(box(1.3, 0.04, 0.3), M('#8A5A34'), 0, -0.02, 0, g); for (let k = 0; k < 14; k++) mesh(box(0.07, 0.24 + rnd() * 0.06, 0.2), M(pick(['#7A2E2E', '#2E4A6A', '#3E5A44', '#8A6A3A', '#5A3A5A'])), -0.6 + k * 0.09, 0.13, 0, g); }
  { const g = prop('log book and inkwell', 0.75, -1.6, 0.1, 0.8); mesh(box(0.3, 0.05, 0.22), M('#5A3A22'), 0, 0.025, 0, g); mesh(new THREE.CylinderGeometry(0.04, 0.045, 0.06, 10), M('#2E3E5E'), 0.25, 0.03, 0, g); line(V(0.25, 0.06, 0), V(0.3, 0.26, -0.05), 0.004, M('#F1EEE6'), g); }
  chair(0.2, -0.3, Math.PI, '#6A4A2E', 'captain\'s chair'); { const h = prop('hammock slung overhead', -1.6, 0.4, 0.2, 1.9); const m = mesh(new THREE.CylinderGeometry(0.3, 0.3, 1.8, 10, 1, true, Math.PI, Math.PI), M('#E8DCC0', { side: THREE.DoubleSide }), 0, 0, 0, h); m.rotation.z = Math.PI / 2; }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); hands.forEach((h) => (h.piv.rotation.y = -Math.floor(t + h.k) * Math.PI / 30));
    camera.position.set(mix(1.0, 0.85, e), mix(1.85, 1.78, e), mix(1.0, 0.7, e)); camera.lookAt(0.05, 0.95, -1.4); camera.rotation.z += 0.015 * Math.sin(t * 0.9); camera.fov = 40; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- B04: a small ship on the open Atlantic
if (S === 'B04') {
  const CAM = V(15, 6.5, 15), TGT = V(1.5, 2.0, 0.0); outdoor({ sky: ['#6A88B8', '#9CB4D4', '#D4DCE4', '#E8E4DC'], fog: '#C8D4DE', f0: 80, f1: 900, exp: 1.12, sunAt: [-20, 30, 25], vib: 1.25 }); shadowBox(0, 0, 26, [-0.5, 1.0, 0.6]); const at = aim(CAM, TGT);
  sea(SEA_Y, '#2A6E98', true); const sh = ship(0, 0, 0);
  const dw = darwin({ hat: false }); hero(dw); dw.position.set(2.4, 0, 0.9); dw.rotation.y = Math.PI / 2 + 0.2;
  const crew = idlers([[-1.4, 4.6, 0.3], [1.2, 5.2, 2.8], [-1.0, -2.2, 0.1], [1.3, -4.2, 3.0], [-2.2, -5.2, 1.2], [2.0, -8.2, -1.5], [-1.4, -12.0, 0.4], [1.1, -12.6, 2.9], [0.6, 8.6, Math.PI]], { top: '#F1EEE6', bottom: '#2E3E5E', longHair: false }).ps; atmo('crew working');
  sweep.push(crowd([[-1.7, 2.2, -1.7, -9.0], [1.7, -1.6, 1.7, -9.0]], 2, 'sailors walking', { top: '#2E3E5E', bottom: '#F1EEE6', longHair: false }));
  const aloft = []; for (const [mz, y, xs] of [[-0.5, 7.0, [-4, -1.5, 2.5, 4.5]], [-8, 6.6, [-3.5, 1.0, 4.0]], [-0.5, 13.0, [-2.5, 2.8]]]) for (const x of xs) { const p = sailor(); p.position.set(x, y - 0.95, mz + 0.25); p.rotation.y = Math.PI; aloft.push(p); }
  for (const [mz, y] of [[-0.5, 7.0], [-8, 6.6], [-0.5, 13.0]]) line(V(-6, y - 0.95, mz + 0.25), V(6, y - 0.95, mz + 0.25), 0.025, M('#3B2E22'), sh.g);
  atmo('sailors aloft on the yards');
  for (const [d, f, nm, sz] of [[9, -0.45, 'wave crest', 1.2], [11, 0.5, 'wave crest', 1.4], [60, 0.5, 'whitecap', 3], [75, -0.6, 'whitecap', 4], [90, 0.1, 'whitecap', 4], [120, -0.3, 'breaking wave', 6], [150, 0.7, 'breaking wave', 6], [180, -0.8, 'whitecap', 6]]) { const [x, z] = at(d, f); if (Math.abs(x) < 9 && z > -30 && z < 18) continue; const g = prop(nm, x, z, rnd() * 6, SEA_Y); const w = mesh(blob(sz, 1, 0.3), M('#F1F4F6', { roughness: 0.6 }), 0, 0, 0, g); w.scale.set(2.2, 0.22, 0.7); w.castShadow = false; }
  { const [x, z] = at(320, 0.35); smallShip('far ship', x, z, 1.2, 1.3, false); } { const [x, z] = at(600, -0.4); const g = prop('far island', x, z, 0, SEA_Y); const r = mesh(blob(60, 1, 0.3), M('#8A9A8A'), 0, 0, 0, g); r.scale.set(1.8, 0.45, 1); r.castShadow = false; }
  { const [x, z] = at(700, 0.2); const g = prop('squall cloud', x, z, 0, 90); const c2 = mesh(blob(60, 1, 0.3), M('#9AA6B4', { roughness: 1 }), 0, 0, 0, g); c2.scale.set(2.2, 0.6, 1); c2.castShadow = false; for (let k = 0; k < 10; k++) { const r2 = mesh(box(2, 90, 2), M('#A8B4C0', { transparent: true, opacity: 0.35 }), -60 + k * 13, -45, 0, g); r2.castShadow = false; } }
  const spray = []; for (let i = 0; i < 30; i++) { const m = mesh(new THREE.SphereGeometry(0.06, 5, 4), M('#F1F4F6', { transparent: true, opacity: 0.7 }), 0, -9, 0); m.castShadow = false; spray.push({ m, k: rnd(), s: rnd() }); } atmo('spray over the bow');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const roll = 0.03 * Math.sin(t * 0.9), pitch = 0.01 * Math.sin(t * 0.6 + 1); sh.g.rotation.z = roll; sh.g.rotation.x = pitch;
    for (const p of [dw, ...crew, ...aloft]) { if (p.parent !== sh.g) sh.g.attach(p); }
    standPose(dw, t); dw.userData.body.rotation.x = 0.55 + 0.08 * Math.sin(t * 1.3); dw.userData.hd.rotation.x = 0.5; dw.userData.arms.forEach((a) => (a.rotation.x = -1.1));
    crew.forEach((p, k) => { standPose(p, t + k); const pull = Math.sin(t * 1.8 + k); if (k % 2) p.userData.arms.forEach((a) => (a.rotation.x = -2.2 + 0.5 * pull)); });
    aloft.forEach((p, k) => { standPose(p, t + k); p.userData.arms.forEach((a) => (a.rotation.x = -1.4 + 0.2 * Math.sin(t * 2 + k))); });
    spray.forEach((s2) => { const a = (t * 0.8 + s2.k) % 1; s2.m.position.set((s2.s - 0.5) * 6, 0.5 + a * 3 - a * a * 3, -16 + a * 4); });
    camera.position.set(mix(15, 13.5, e), 6.5 + 0.3 * Math.sin(t * 0.7), mix(15, 13.5, e)); camera.lookAt(1.2, 3.0, -1.0); camera.rotation.z += 0.015 * Math.sin(t * 0.7); camera.fov = 52; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- B05: the Galapagos, Sept 1835
const lavaT = (rep) => tex(256, 256, (c) => { c.fillStyle = '#6A625C'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 9000; i++) { c.fillStyle = pick(['rgba(20,18,16,0.65)', 'rgba(190,180,165,0.6)', 'rgba(140,90,60,0.5)', 'rgba(235,225,205,0.45)']); c.fillRect(rnd() * 256, rnd() * 256, 1 + rnd() * 3, 1 + rnd() * 3); }
  c.strokeStyle = 'rgba(30,26,24,0.5)'; c.lineWidth = 2; for (let i = 0; i < 40; i++) { c.beginPath(); let x = rnd() * 256, y = rnd() * 256; c.moveTo(x, y); for (let k = 0; k < 5; k++) { x += (rnd() - 0.5) * 30; y += (rnd() - 0.5) * 30; c.lineTo(x, y); } c.stroke(); } }, rep);
const shellT = tex(64, 64, (c) => { c.fillStyle = '#5E5446'; c.fillRect(0, 0, 64, 64); c.strokeStyle = '#3A3228'; c.lineWidth = 2; for (let y = 0; y < 64; y += 14) for (let x = (y / 14) % 2 ? 0 : 8; x < 64; x += 16) { c.beginPath(); for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; c.lineTo(x + Math.cos(a) * 7, y + Math.sin(a) * 7); } c.closePath(); c.stroke(); } }, [2, 2]);
function tortoise(name, x, z, ry, s = 1) { const g = prop(name, x, z, ry); g.scale.setScalar(s); const sh2 = mesh(new THREE.SphereGeometry(0.6, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ map: shellT, roughness: 0.8 }), 0, 0.28, 0, g); sh2.scale.set(1, 0.85, 1.25);
  const neck = new THREE.Group(); neck.position.set(0, 0.35, 0.7); g.add(neck); const n = mesh(new THREE.CylinderGeometry(0.09, 0.11, 0.45, 8), M('#7A705E'), 0, 0.12, 0.12, neck); n.rotation.x = 1.0; mesh(new THREE.SphereGeometry(0.12, 8, 6), M('#7A705E'), 0, 0.28, 0.3, neck);
  for (const [lx, lz] of [[-0.4, 0.45], [0.4, 0.45], [-0.4, -0.45], [0.4, -0.45]]) mesh(new THREE.CylinderGeometry(0.1, 0.12, 0.32, 7), M('#7A705E'), lx, 0.16, lz, g); g.userData.neck = neck; return g; }
function iguana(name, x, z, ry, y = 0) { const g = prop(name, x, z, ry, y); mesh(blob(0.12, 1, 0.1), M('#3A3A3E'), 0, 0.08, 0, g).scale.set(1, 0.6, 2.4); mesh(new THREE.SphereGeometry(0.07, 7, 5), M('#4A4A50'), 0, 0.1, 0.3, g); const t2 = mesh(new THREE.ConeGeometry(0.05, 0.6, 5), M('#3A3A3E'), 0, 0.05, -0.5, g); t2.rotation.x = -Math.PI / 2;
  for (let k = 0; k < 6; k++) mesh(new THREE.ConeGeometry(0.015, 0.06, 4), M('#7A8A6A'), 0, 0.16, 0.2 - k * 0.08, g); return g; }
function treeCactus(name, x, z, s = 1) { const g = prop(name, x, z, rnd() * 6); g.scale.setScalar(s * (0.85 + rnd() * 0.3)); mesh(new THREE.CylinderGeometry(0.18, 0.25, 2.4, 7), M('#8A7A5A'), 0, 1.2, 0, g);
  const padM = new THREE.MeshStandardMaterial({ map: tex(32, 32, (c) => { c.fillStyle = '#5E8A3E'; c.fillRect(0, 0, 32, 32); c.fillStyle = 'rgba(240,240,200,0.7)'; for (let i = 0; i < 30; i++) c.fillRect(rnd() * 32, rnd() * 32, 1, 1); c.fillStyle = 'rgba(30,60,20,0.4)'; for (let i = 0; i < 20; i++) c.fillRect(rnd() * 32, rnd() * 32, 2, 2); }) });
  for (let k = 0; k < 9; k++) { const a = rnd() * 6.28, r = 0.2 + rnd() * 0.7; const p2 = mesh(new THREE.CylinderGeometry(0.32, 0.32, 0.07, 10), padM, Math.cos(a) * r, 2.3 + rnd() * 1.1, Math.sin(a) * r, g); p2.rotation.set(Math.PI / 2 + (rnd() - 0.5), a, (rnd() - 0.5) * 0.8); p2.scale.set(0.8, 1, 1.15); } return g; }
function finches(spots, name = 'finches hopping') { const bs = spots.map(([x, z, y]) => { const g = prop('finch', x, z, rnd() * 6, y); mesh(new THREE.SphereGeometry(0.06, 7, 5), M('#3A332E'), 0, 0.07, 0, g).scale.set(1, 0.9, 1.4); mesh(new THREE.ConeGeometry(0.025, 0.05, 5), M('#4A4040'), 0, 0.08, 0.09, g).rotation.x = Math.PI / 2; return { g, y, k: rnd() * 6 }; }); atmo(name);
  sweep.push((t) => bs.forEach((b) => { const h = Math.max(0, Math.sin(t * 3 + b.k)); b.g.position.y = b.y + 0.12 * h * h; b.g.rotation.y = b.k + Math.floor(t * 0.7 + b.k) * 0.9; })); }
function seaLion(name, x, z, ry) { const g = prop(name, x, z, ry); mesh(blob(0.35, 1, 0.1), M('#8A6E52'), 0, 0.25, 0, g).scale.set(0.9, 0.7, 2.4); mesh(new THREE.SphereGeometry(0.16, 8, 6), M('#8A6E52'), 0, 0.5, 0.75, g); return g; }
if (S === 'B05') {
  const CAM = V(5, 2.3, 8.5), TGT = V(-1, 0.8, -1); outdoor({ sky: ['#4E8AD6', '#86B8EA', '#D8E8EE', '#F6E8CC'], fog: '#E0E8EC', exp: 1.1, sunAt: [20, 30, 25], vib: 1.2, contrast: 0.6 }); shadowBox(-2, -6, 40, [0.5, 1.0, 0.6]); const at = aim(CAM, TGT);
  ground(lavaT([40, 40]), 400, 400, 0, 0, 0); sea(0.08, '#2E8AB8'); scene.children; { const land2 = mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ map: lavaT([40, 40]) }), 0, 0.12, 180); land2.rotation.x = -Math.PI / 2; land2.receiveShadow = true; land2.castShadow = false; }
  { const sand = mesh(new THREE.PlaneGeometry(400, 10), new THREE.MeshStandardMaterial({ map: tex(128, 32, (c) => { c.fillStyle = '#D8C8A4'; c.fillRect(0, 0, 128, 32); for (let i = 0; i < 1500; i++) { c.fillStyle = pick(['rgba(120,100,70,0.4)', 'rgba(255,250,235,0.5)', 'rgba(40,40,40,0.3)']); c.fillRect(rnd() * 128, rnd() * 32, 1, 1); } }, [60, 2]) }), 0, 0.14, -24); sand.rotation.x = -Math.PI / 2; sand.receiveShadow = true; sand.castShadow = false; }
  const dw = darwin(); hero(dw); dw.position.set(-1, 0.12, -1); dw.rotation.y = 0.9; const tt = tortoise('giant tortoise', 0.4, -0.2, -2.2, 1.0);
  { const [bx, bz] = at(3.6, 0.35); const b = prop('specimen box', bx, bz, 0.3, 0.12); mesh(box(0.6, 0.35, 0.4), new THREE.MeshStandardMaterial({ map: planks('#B08A5A', [1, 1]) }), 0, 0.17, 0, b); for (let k = 0; k < 4; k++) mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.16, 8), M('#BFE0F4', { transparent: true, opacity: 0.7 }), -0.2 + k * 0.13, 0.42, 0, b); }
  for (const [d, f, s2] of [[4.6, -0.75, 0.7], [5.2, 0.8, 0.6], [7.5, -0.2, 0.4]]) { const [x, z] = at(d, f); const r = prop('lava rock', x, z, rnd() * 6, 0.12); const m2 = mesh(blob(s2, 1, 0.3), new THREE.MeshStandardMaterial({ map: lavaT([1, 1]), flatShading: true }), 0, s2 * 0.3, 0, r); m2.scale.y = 0.6; }
  { const [x, z] = at(4.6, -0.75); iguana('marine iguana', x, z, 2.0, 0.45); } { const [x, z] = at(5.2, 0.8); iguana('second marine iguana', x, z, -0.6, 0.4); }
  for (const [x, z, r2, s2] of [[-4.5, -3.5, 0.8, 0.9], [3.6, -4.2, -2.5, 0.8], [-6.5, 1.5, 1.5, 1.1]]) tortoise('giant tortoise grazing', x, z, r2, s2);
  for (const [x, z] of [[-5.5, -7], [4.8, -11], [-9, -2], [6.5, -6.5], [-2.5, -11]]) treeCactus('tree cactus', x, z);
  finches([[-0.2, 1.8, 0.12], [0.8, 2.2, 0.12], [-1.8, 1.2, 0.12], [1.5, 0.6, 0.12], [-3.1, -1.1, 0.12]]);
  rowboat("ship's boat on the beach", -3, -20, 0.6, 0.12); seaLion('sea lion', 2.5, -22, 0.8); seaLion('second sea lion', 4.0, -23.5, -0.4);
  sweep.push(crowd([[-6, -17, 3, -8]], 2, 'sailors carrying specimens', { top: '#F1EEE6', bottom: '#2E3E5E', longHair: false }));
  const bshape = ship(-30, -90, 1.9, { furled: true, name: 'Beagle at anchor', y: 2.5 });
  for (const [d, f, nm, r2, h] of [[220, -0.4, 'volcanic cone', 70, 0.45], [300, 0.5, 'second volcanic cone', 90, 0.5], [180, 0.9, 'islet', 30, 0.5], [140, -1.0, 'sea stack', 12, 1.6], [420, 0.0, 'far island', 120, 0.3]]) { const [x, z] = at(d, f); const g = prop(nm, x, z, rnd() * 6, 0); const m2 = mesh(blob(r2, 1, 0.35), M(pick(['#7A7060', '#8A8A6A', '#6E7A5A'])), 0, 0, 0, g); m2.scale.y = nm.includes('cone') ? 0.42 : h; if (nm.includes('cone')) { const cr = mesh(new THREE.CylinderGeometry(r2 * 0.25, r2 * 0.3, r2 * 0.1, 12), M('#5A524A'), 0, r2 * 0.4, 0, g); cr.castShadow = false; } m2.castShadow = false; }
  gulls(3, -10, 14, -30, 20, 'frigatebirds circling');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(dw, t); dw.userData.body.rotation.x = 0.35; dw.userData.hd.rotation.x = 0.4; dw.userData.arms[1].rotation.x = -1.1 + 0.15 * Math.sin(t * 1.5); dw.userData.arms[0].rotation.x = -0.4;
    tt.userData.neck.rotation.x = -0.2 + 0.15 * Math.sin(t * 0.8); tt.position.z = -0.2 + Math.max(0, t - 2) * 0.04;
    camera.position.set(mix(5, 4.2, e), 2.3, mix(8.5, 7.8, e)); camera.lookAt(mix(-1, -1.4, e), 1.2, -2.5); camera.fov = 52; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- B06: the study, 1859
if (S === 'B06') {
  indoorLight({ hemi: 2.2, sun: 2.0, exp: 1.5, bg: '#CFE0EA', sky: '#FFF4E2', ground: '#8A7A64' }); sun.position.set(-2, 6, -6); vibrance(1.05); bloom.strength = 0.15;
  room(7, 6, 3.0, { wall: wallpaper('#B8C4A8', 'rgba(60,80,50,0.3)', [7, 2]), lower: paneled('#8A6A48', [7, 1]), floor: planks('#9A7450', [6, 6]), ceil: '#EEE6D4', open: true, noBack: true });
  const wallM = new THREE.MeshStandardMaterial({ map: wallpaper('#B8C4A8', 'rgba(60,80,50,0.3)', [7, 2]) }); holedWall(-3, 7, 3.0, [[-1.6, 1.6, 1.2, 1.8], [1.6, 1.6, 1.2, 1.8]], wallM); windowOpen(-1.6, 1.6, -2.98, 1.2, 1.8, 0, 'study window'); windowOpen(1.6, 1.6, -2.98, 1.2, 1.8, 0, 'second study window');
  ground(grassT([30, 30]), 300, 300, 0, -153, -0.02); richSky(['#5B8ED2', '#93BCE8', '#DCE6EC', '#F4E2C8'], 420);
  for (const [x, z] of [[-8, -14], [6, -16], [-14, -24], [12, -26], [0, -30]]) leafyTree(x, z, 1.1); { const g = prop('greenhouse', -4, -20, 0.2); mesh(box(6, 3, 3.5), M('#DCECF6', { transparent: true, opacity: 0.55, roughness: 0.1 }), 0, 1.5, 0, g); mesh(box(6.2, 0.4, 3.7), M('#E8E4DA'), 0, 0.2, 0, g); }
  { const g = prop('garden wall', 0, -36, 0); mesh(box(60, 2, 0.5), new THREE.MeshStandardMaterial({ map: stoneT([20, 1], '#B0705A') }), 0, 1, 0, g); } { const g = prop('sand walk path', 6, -22, 0.4); const pth = mesh(new THREE.PlaneGeometry(2, 20), M('#D8C8A4'), 0, 0.01, 0, g); pth.rotation.x = -Math.PI / 2; }
  const desk = table(0.35, -1.6, 1.6, 0.8, 0.76, Math.PI / 2, '#7A4E2C', 'writing desk');
  const dw = darwin({ hat: false, hair: '#8A7A6A', top: '#2E3A34' }); hero(dw); dw.position.set(-0.45, 0, -1.6); dw.rotation.y = Math.PI / 2; chair(-0.55, -1.6, Math.PI / 2, '#5A3A22', 'desk chair');
  { const g = prop('manuscript', 0.12, -1.55, Math.PI / 2 + 0.1, 0.765); mesh(box(0.24, 0.03, 0.32), M('#EFE4C8'), 0, 0.015, 0, g); const tp = mesh(new THREE.PlaneGeometry(0.22, 0.3), new THREE.MeshStandardMaterial({ map: canvasTex(110, 150, (c) => { c.fillStyle = '#F6EEDA'; c.fillRect(0, 0, 110, 150); c.fillStyle = '#2A2A40'; c.font = 'bold 11px serif'; c.textAlign = 'center'; c.fillText('ON THE', 55, 30); c.fillText('ORIGIN', 55, 46); c.fillText('OF SPECIES', 55, 62); c.fillRect(30, 72, 50, 1); for (let l = 0; l < 6; l++) c.fillRect(15, 86 + l * 9, 80 - rnd() * 20, 1.5); }) }), 0, 0.032, 0, g); tp.rotation.x = -Math.PI / 2; }
  { const g = prop('specimen jars', 0.6, -1.95, Math.PI / 2, 0.765); for (let k = 0; k < 4; k++) { mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.2, 10), M('#DCECF6', { transparent: true, opacity: 0.5, roughness: 0.1 }), k * 0.14 - 0.2, 0.1, 0, g); mesh(new THREE.SphereGeometry(0.035, 7, 5), M(pick(['#3A332E', '#5A4A3A', '#6A5A40'])), k * 0.14 - 0.2, 0.07, 0, g); mesh(new THREE.CylinderGeometry(0.065, 0.065, 0.02, 10), M('#8A5A34'), k * 0.14 - 0.2, 0.21, 0, g); } }
  { const g = prop('tray of finch skins', 0.45, -1.05, 1.4, 0.765); mesh(box(0.4, 0.03, 0.28), M('#6A4A2E'), 0, 0.015, 0, g); for (let k = 0; k < 6; k++) { const f = mesh(new THREE.SphereGeometry(0.03, 7, 5), M(pick(['#3A332E', '#5A4A3A', '#7A6A50'])), -0.14 + (k % 3) * 0.14, 0.04, -0.06 + Math.floor(k / 3) * 0.12, g); f.scale.set(0.8, 0.6, 1.8); } }
  { const g = prop('microscope', 0.55, -2.25, 0.4, 0.765); mesh(box(0.12, 0.02, 0.12), M('#2E3034'), 0, 0.01, 0, g); line(V(0, 0.02, -0.03), V(0, 0.22, 0.02), 0.012, M('#C9A040', { metalness: 0.5 }), g); mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.12, 8), M('#C9A040', { metalness: 0.5 }), 0, 0.22, 0.03, g); }
  { const g = prop('quill and inkwell', 0.3, -1.85, 0, 0.765); mesh(new THREE.CylinderGeometry(0.03, 0.035, 0.05, 10), M('#2E3E5E'), 0, 0.025, 0, g); }
  const pen = mesh(new THREE.CylinderGeometry(0.003, 0.003, 0.2, 5), M('#F1EEE6'), 0, 0, 0); pen.castShadow = false; atmo('the pen moving');
  { const g = prop('globe', -2.4, -2.0, 0, 0); mesh(new THREE.CylinderGeometry(0.05, 0.2, 0.8, 8), M('#6A4A2E'), 0, 0.4, 0, g); const gl = mesh(new THREE.SphereGeometry(0.28, 16, 12), new THREE.MeshStandardMaterial({ map: canvasTex(128, 64, (c) => { c.fillStyle = '#C8D8C0'; c.fillRect(0, 0, 128, 64); c.fillStyle = '#D8B878'; for (let i = 0; i < 12; i++) { c.beginPath(); c.ellipse(rnd() * 128, 10 + rnd() * 44, 6 + rnd() * 12, 4 + rnd() * 10, rnd(), 0, 7); c.fill(); } c.strokeStyle = 'rgba(60,60,60,0.4)'; for (let x = 0; x < 128; x += 16) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 64); c.stroke(); } }) }), 0, 1.08, 0, g); }
  for (const [x, ry] of [[-3.3, Math.PI / 2], [3.3, -Math.PI / 2]]) { const g = prop('bookshelf', x, -0.6, ry); mesh(box(2.2, 2.4, 0.4), M('#6A4A2E'), 0, 1.2, 0, g); for (let r = 0; r < 5; r++) for (let k = 0; k < 18; k++) mesh(box(0.09, 0.3 + rnd() * 0.08, 0.26), M(pick(['#7A2E2E', '#2E4A6A', '#3E5A44', '#8A6A3A', '#5A3A5A', '#C9B48C'])), -0.95 + k * 0.11, 0.3 + r * 0.46, 0.06, g); }
  const clk = prop('long-case clock', 2.6, -2.6, 0, 0); mesh(box(0.5, 2.1, 0.3), M('#7A4E2C'), 0, 1.05, 0, clk); mesh(new THREE.CircleGeometry(0.17, 16), M('#F6F1E2'), 0, 1.8, 0.16, clk); const pend = new THREE.Group(); pend.position.set(0, 1.5, 0.16); clk.add(pend); line(V(0, 0, 0), V(0, -0.6, 0), 0.008, M('#C9A040'), pend); mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.02, 12), M('#C9A040', { metalness: 0.6 }), 0, -0.62, 0, pend).rotation.x = Math.PI / 2; atmo('the clock pendulum');
  { const g = prop('armchair with books', 1.9, 1.3, -2.4, 0); mesh(box(0.8, 0.45, 0.8), M('#7A2E2E'), 0, 0.3, 0, g); mesh(box(0.8, 0.6, 0.15), M('#7A2E2E'), 0, 0.75, -0.35, g); for (let k = 0; k < 3; k++) mesh(box(0.3, 0.06, 0.22), M(pick(['#2E4A6A', '#3E5A44', '#8A6A3A'])), 0, 0.56 + k * 0.06, 0.05, g); }
  portrait(0.05, 1.95, -2.94, 0, 0.7, 0.5, 'painting of the Beagle'); { const g = prop('map of the voyage', 0.95, -2.95, 0, 1.4); mesh(box(0.8, 0.55, 0.02), M('#6A4A2E'), 0, 0, 0, g); mesh(new THREE.PlaneGeometry(0.72, 0.47), new THREE.MeshStandardMaterial({ map: canvasTex(144, 94, (c) => { c.fillStyle = '#E8DCC0'; c.fillRect(0, 0, 144, 94); c.fillStyle = '#C8B48A'; for (const [x, y, w, h] of [[10, 10, 30, 40], [30, 50, 25, 40], [70, 8, 40, 30], [80, 40, 20, 35], [115, 55, 22, 18]]) { c.beginPath(); c.ellipse(x + w / 2, y + h / 2, w / 2, h / 2, 0.3, 0, 7); c.fill(); } c.strokeStyle = '#B8312F'; c.lineWidth = 1.5; c.setLineDash([3, 2]); c.beginPath(); c.moveTo(75, 20); c.lineTo(60, 45); c.lineTo(45, 60); c.lineTo(42, 85); c.lineTo(30, 70); c.lineTo(20, 40); c.lineTo(60, 75); c.lineTo(110, 70); c.lineTo(125, 62); c.lineTo(95, 50); c.lineTo(75, 20); c.stroke(); }) }), 0, 0, 0.012, g); }
  { const g = prop('stack of books on the floor', 0.85, -0.05, 0.3, 0); for (let k = 0; k < 5; k++) mesh(box(0.3 - k * 0.02, 0.07, 0.22), M(pick(['#7A2E2E', '#2E4A6A', '#3E5A44', '#8A6A3A', '#C9B48C'])), (rnd() - 0.5) * 0.04, 0.035 + k * 0.07, 0, g).rotation.y = (rnd() - 0.5) * 0.4; }
  { const g = prop('side table with a candle', 1.25, -0.55, 0, 0); mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.03, 12), M('#7A4E2C'), 0, 0.6, 0, g); mesh(new THREE.CylinderGeometry(0.03, 0.05, 0.6, 6), M('#6A4A2E'), 0, 0.3, 0, g); mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.14, 8), M('#F6F1E2'), 0, 0.69, 0, g); }
  dust(new THREE.Box3(V(-2, 0.5, -2.8), V(2, 2.6, 0.5)), 200); atmo('dust in the light');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); sitPose(dw, t, 0); dw.userData.hd.rotation.x = 0.4; dw.userData.arms[1].rotation.x = -1.2 + 0.05 * Math.sin(t * 6); dw.userData.arms[0].rotation.x = -1.0;
    const hp = new THREE.Vector3(); dw.userData.arms[1].userData.hand.getWorldPosition(hp); pen.position.copy(hp).add(V(0, 0.08, 0)); pen.rotation.z = 0.4;
    pend.rotation.z = 0.15 * Math.sin(t * Math.PI);
    camera.position.set(mix(1.55, 1.35, e), mix(1.6, 1.55, e), mix(0.75, 0.5, e)); camera.lookAt(-0.2, 1.0, -1.7); camera.fov = 44; camera.updateProjectionMatrix(); };
}

run(update);
