// Metallica in Antarctica: "Metallica's Silent Gig in Antarctica". On This Day Short for 8 Dec 2026, wbt_kit.js + wbt_common.js, SKILL.md v1.2.
// A reconstruction: the station, dome, ship and band are stylised; the musicians are generic figures, not likenesses.
// Facts (Guinness World Records news, 11 Dec 2013; Wikipedia "Metallica"): 8 Dec 2013, "Freeze 'Em All" at Carlini Station
//   (Argentina), King George Island, South Shetlands. 120 scientists and competition winners, in a transparent dome. No traditional
//   amplification because of the fragile environment: amplifiers in isolation cabinets, sound to the audience through headphones,
//   like a silent disco. Hour-long show, ten tracks. Winners came on a week-long cruise. First act to play all seven continents,
//   all in 2013.
// Colour meaning: orange-red = the station; warm amber light = the gig inside the dome; teal = headphones.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// A01 hook, MEDIUM (+8 deg, 50 deg FOV, push-in 8%). Location: outside the dome at Carlini, 8 Dec 2013, bright overcast.
//   Foreground: penguins on the snow, a snow-stake with a flag. Hero: the clear dome with the band lit inside.
//   Midground: station huts, fuel drums, a snowmobile, a sledge, crates, a flagpole, cable runs, a generator hut, people in parkas.
//   Background: Potter Cove with icebergs, a glacier front, snowy ridges, the cruise ship. Atmosphere: snow flurries, penguins
//   waddling, flag moving, skuas.
// A02 the crowd, WIDE (+14 deg, 58 deg FOV, slow pan). Location: Potter Cove, the landing beach.
//   Foreground: rocks and a rope on the shingle. Hero: a zodiac full of fans in red parkas. Midground: a second zodiac, the landing
//   beach, guides, penguins, life-jacket crates, a marker flag, station huts on the shore. Background: the cruise ship, icebergs,
//   glacier, ridges. Atmosphere: zodiacs moving, wake, penguins, skuas, light snow.
// A03 the place, WIDE (+30 deg, 56 deg FOV, slow orbit). Location: Carlini Station from the hillside above.
//   Foreground: rocks and a weather mast. Hero: the dome among the huts. Midground: orange huts, a lab block, fuel tanks, radio
//   mast, vehicles, tracks, crates. Background: the cove, icebergs, glacier, far islands. Atmosphere: snow, people walking, flags.
// A04 the trick, CLOSE (+4 deg, 42 deg FOV, push-in). Location: backstage inside the dome.
//   Hero: an amplifier sealed in its isolation cabinet. Midground: more cabinets, cables, a crew member with a torch, the drum kit.
//   Background: the dome wall with the snow outside, a hut. Atmosphere: stage light moving, cable swaying.
// A05 the gig, MEDIUM (+10 deg, 50 deg FOV, slow arc). Location: inside the dome, the audience.
//   Foreground: two fans in headphones from behind. Hero: the guitarist at the front of the stage. Midground: the crowd in
//   headphones headbanging, the drummer, bassist, light rigs, monitor cabinets. Background: the dome panels, the snowy outside,
//   huts. Atmosphere: lights sweeping, heads banging, fists up.
// A06 payoff, WIDE (+6 deg, 58 deg FOV, pull-back). Location: the shoreline below the dome, later.
//   Foreground: penguins and a rock. Hero: the dome glowing. Midground: huts, flagpole, people, sledges, fuel drums, zodiac
//   pulled up. Background: the ship, icebergs, glacier, ridges. Atmosphere: penguins, snow, skuas, flag.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, sky, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, prop, orbit, run, hero, atmo, composer } from './wbt_kit.js';
import { richSky, aim, skyFill, wideLight, contrast, texRows, ground, crows, pole, woodM } from './wbt_common.js';

const S = SHOT;
window.SHOT_SIZE = { A01: 'medium', A02: 'wide', A03: 'wide', A04: 'close', A05: 'medium', A06: 'wide' }[S] || 'wide';
let update = () => {}, overlay = () => {};
const sweep = [];
camera.near = 0.1; camera.far = 3000; camera.updateProjectionMatrix();
const HUT = '#D9542F', PARKA = '#C8432F', PHONES = PAL.teal;

// ---------------------------------------------------------------- snow world
function snowTex(rep) { const t = canvasTex(512, 512, (g) => { g.fillStyle = '#AEC8E4'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 70; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '170,186,200' : '255,255,255'},${0.25 + rnd() * 0.3})`; g.beginPath(); g.ellipse(rnd() * 512, rnd() * 512, 30 + rnd() * 80, 10 + rnd() * 30, rnd() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${rnd() < 0.6 ? '110,140,175' : '255,255,255'},${0.15 + rnd() * 0.3})`; g.fillRect(rnd() * 512, rnd() * 512, 2 + rnd() * 5, 1 + rnd() * 2); }
  g.strokeStyle = 'rgba(120,150,185,0.45)'; g.lineWidth = 2; for (let k = 0; k < 60; k++) { g.beginPath(); const x = rnd() * 512, y = rnd() * 512; g.moveTo(x, y); g.bezierCurveTo(x + 30, y - 6, x + 60, y + 6, x + 90, y); g.stroke(); }
  g.strokeStyle = 'rgba(120,140,160,0.55)'; g.lineWidth = 5; for (let k = 0; k < 6; k++) { g.beginPath(); let x = rnd() * 512, y = 0; g.moveTo(x, y); while (y < 512) { y += 40; x += (rnd() - 0.5) * 40; g.lineTo(x, y); } g.stroke(); }
  g.fillStyle = 'rgba(100,120,140,0.55)'; for (let k = 0; k < 8; k++) { let x = rnd() * 512, y = rnd() * 512, a = rnd() * 6; for (let s = 0; s < 14; s++) { g.beginPath(); g.ellipse(x + (s % 2) * 4, y, 1.6, 2.6, a, 0, 7); g.fill(); x += Math.cos(a) * 14; y += Math.sin(a) * 14; } }
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(70,66,62,${0.4 + rnd() * 0.3})`; g.beginPath(); g.ellipse(rnd() * 512, rnd() * 512, 1.5 + rnd() * 3, 1 + rnd() * 2, rnd() * 3, 0, 7); g.fill(); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); t.anisotropy = 16; return t; }
const seaTex = canvasTex(512, 512, (g) => { g.fillStyle = '#2F6E8C'; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '200,230,240' : '20,60,80'},${0.15 + rnd() * 0.3})`; g.fillRect(rnd() * 512, rnd() * 512, 10 + rnd() * 30, 2 + rnd() * 2); } }); seaTex.wrapS = seaTex.wrapT = THREE.RepeatWrapping; seaTex.repeat.set(900, 450); seaTex.anisotropy = 16;
function seaPlane(z0 = -60) { const s = new THREE.Mesh(new THREE.PlaneGeometry(6000, 3000), new THREE.MeshStandardMaterial({ map: seaTex, roughness: 0.3, metalness: 0.1 })); s.rotation.x = -Math.PI / 2; s.position.set(0, -0.3, z0 - 1500); world.add(s); }
function berg(x, z, s = 1) { const g = prop('iceberg', x, z, rnd() * 6); const m = mesh(new THREE.DodecahedronGeometry(6 * s, 0), M('#DDEFF6', { roughness: 0.4 }), 0, 1.5 * s, 0, g); m.scale.set(1.6, 0.7, 1); mesh(new THREE.DodecahedronGeometry(6 * s, 0), M('#9FD3E6', { roughness: 0.3 }), 0, -0.5 * s, 0, g).scale.set(1.7, 0.3, 1.1); return g; }
function ridge(x, z, s, name = 'snowy ridge') { const g = prop(name, x, z); const m = mesh(blob(60 * s, 1, 0.3), M('#E9EFF2'), 0, -20 * s, 0, g); m.scale.set(1.6, 0.55, 1); const r = mesh(blob(40 * s, 1, 0.35), M('#5E5A58'), 18 * s, -12 * s, 20 * s, g); r.scale.set(1, 0.5, 0.6); return g; }
function glacier(x, z, w) { const g = prop('glacier front', x, z); mesh(box(w, 22, 40), M('#CDE7F1', { roughness: 0.4 }), 0, 11, 0, g); for (let k = 0; k < w / 8; k++) mesh(box(3, 22, 0.5), M('#9FD3E6'), -w / 2 + k * 8 + rnd() * 3, 11, 20.1, g); mesh(box(w, 8, 40), M('#F6F9FA'), 0, 25, -4, g); return g; }
function ship(x, z, ry = 0, s = 1) { const g = prop('cruise ship', x, z, ry); g.scale.setScalar(s); mesh(box(18, 8, 100), M(PAL.navy), 0, 2, 0, g); mesh(box(17, 1, 100), M(PAL.brick), 0, -1.5, 0, g);
  for (let k = 0; k < 4; k++) mesh(box(15 - k * 2, 3, 70 - k * 12), M(PAL.offwhite), 0, 7.5 + k * 3, -6 + k * 2, g); mesh(new THREE.CylinderGeometry(2, 2.4, 6, 10), M(PAL.golden), 0, 21, -14, g);
  for (let k = 0; k < 14; k++) mesh(box(15.2, 0.6, 1.2), M('#3A4B5C'), 0, 7.5, -36 + k * 5, g); return g; }
function hut(x, z, ry = 0, w = 6, d = 4, col = HUT, name = 'station hut') { const g = prop(name, x, z, ry); mesh(box(w, 2.8, d), M(col), 0, 1.9, 0, g); mesh(box(w + 0.4, 0.3, d + 0.4), M('#4A4E56'), 0, 3.45, 0, g);
  for (const sx of [-w / 2 + 0.4, w / 2 - 0.4]) for (const sz of [-d / 2 + 0.3, d / 2 - 0.3]) mesh(box(0.25, 0.6, 0.25), M(PAL.warmgrey), sx, 0.3, sz, g);
  for (let k = 0; k < Math.floor(w / 2); k++) { mesh(box(0.8, 0.7, 0.06), M('#BFD8F0', { roughness: 0.15 }), -w / 2 + 1 + k * 2, 2.2, d / 2 + 0.02, g); }
  mesh(box(0.9, 1.9, 0.08), M(PAL.offwhite), w / 2 - 0.8, 1.55, d / 2 + 0.03, g); return g; }
function penguin(x, z, ry = 0, s = 1) { const g = prop('penguin', x, z, ry); g.scale.setScalar(s); const b = mesh(new THREE.IcosahedronGeometry(0.22, 1), M('#3A3F48'), 0, 0.3, 0, g); b.scale.set(0.9, 1.4, 0.85);
  const f = mesh(new THREE.IcosahedronGeometry(0.2, 1), M('#F6F1E7'), 0, 0.28, 0.05, g); f.scale.set(0.8, 1.3, 0.8); mesh(new THREE.IcosahedronGeometry(0.12, 1), M('#3A3F48'), 0, 0.64, 0.02, g);
  for (const sx of [-1, 1]) mesh(box(0.05, 0.03, 0.03), M('#F6F1E7'), sx * 0.06, 0.68, 0.1, g); const bk = mesh(new THREE.ConeGeometry(0.03, 0.12, 4), M('#E08A2E'), 0, 0.62, 0.15, g); bk.rotation.x = Math.PI / 2;
  for (const sx of [-1, 1]) mesh(box(0.07, 0.03, 0.1), M('#E08A2E'), sx * 0.07, 0.015, 0.05, g); g.userData.ph = rnd() * 6; return g; }
function parka(o = {}) { return person({ height: 1.6 + rnd() * 0.2, skin: PAL.skin[Math.floor(rnd() * 4)], hair: PAL.hair[1 + Math.floor(rnd() * 3)], top: o.top || PARKA, bottom: o.bottom || '#6E6A66', shoes: '#33363B', longHair: rnd() < 0.35, ...o }); }
function phones(p) { const u = p.userData, h = u.h / 6.5; const band = mesh(new THREE.TorusGeometry(h * 0.55, h * 0.06, 4, 10, Math.PI), M('#4A4E56'), 0, h * 0.05, 0, u.hd); band.rotation.z = 0; for (const s of [-1, 1]) mesh(new THREE.CylinderGeometry(h * 0.2, h * 0.2, h * 0.14, 10), M(PHONES), s * h * 0.52, -h * 0.02, 0, u.hd).rotation.z = Math.PI / 2; }
function beanie(p, col = PAL.signal) { const u = p.userData, h = u.h / 6.5; mesh(new THREE.SphereGeometry(h * 0.56, 8, 5, 0, Math.PI * 2, 0, 1.3), M(col), 0, h * 0.1, 0, u.hd); }
function drums(x, z) { const g = prop('fuel drums', x, z, rnd() * 6); for (const [dx, dz] of [[0, 0], [0.65, 0], [0.32, 0.55]]) { mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.9, 10), M(rnd() < 0.5 ? PAL.navy : PAL.golden, { roughness: 0.5 }), dx, 0.45, dz, g); } return g; }
function crate(x, z, ry = 0, name = 'crate') { const g = prop(name, x, z, ry); mesh(box(1.2, 0.9, 0.9), woodM(), 0, 0.45, 0, g); return g; }
function snowmobile(x, z, ry = 0) { const g = prop('snowmobile', x, z, ry); mesh(box(0.9, 0.5, 2.4), M(PAL.signal), 0, 0.55, 0, g); mesh(box(0.7, 0.3, 0.9), M('#4A4E56'), 0, 0.9, -0.3, g); for (const s of [-1, 1]) mesh(box(0.12, 0.08, 2.0), M('#4A4E56'), s * 0.4, 0.06, 0.4, g); return g; }
function sledge(x, z, ry = 0) { const g = prop('sledge', x, z, ry); mesh(box(1.0, 0.1, 2.4), woodM(), 0, 0.35, 0, g); for (const s of [-1, 1]) mesh(box(0.06, 0.06, 2.6), M('#4A4E56'), s * 0.45, 0.05, 0, g); mesh(box(0.8, 0.5, 0.8), M(PAL.teal), 0, 0.65, 0.3, g); return g; }
function flagpole(x, z) { const g = prop('flagpole', x, z); mesh(new THREE.CylinderGeometry(0.06, 0.08, 7, 6), M('#C9C3B8'), 0, 3.5, 0, g);
  const fl = new THREE.Group(); fl.position.set(0, 6.4, 0); g.add(fl); const tex = canvasTex(96, 64, (c) => { c.fillStyle = '#74ACDF'; c.fillRect(0, 0, 96, 64); c.fillStyle = '#FFFFFF'; c.fillRect(0, 21, 96, 22); c.fillStyle = '#F6B40E'; c.beginPath(); c.arc(48, 32, 7, 0, 7); c.fill(); });
  const f = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.0, 6, 1), new THREE.MeshStandardMaterial({ map: tex, side: THREE.DoubleSide, roughness: 0.8 })); f.position.x = 0.75; fl.add(f); atmo('flag moving');
  sweep.push((t) => { const p = f.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i) + 0.75; p.setZ(i, 0.12 * x * Math.sin(t * 5 - x * 3)); } p.needsUpdate = true; }); return g; }
function dome(x, z, r = 9) { const g = prop('concert dome', x, z); const shell = mesh(new THREE.SphereGeometry(r, 18, 9, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: C('#E8F4FA'), transparent: true, opacity: 0.32, roughness: 0.1, metalness: 0.1, side: THREE.DoubleSide, depthWrite: false, flatShading: true }), 0, 0, 0, g); shell.castShadow = false;
  const frame = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.SphereGeometry(r * 1.002, 40, 16, 0, Math.PI * 2, 0, Math.PI / 2)), new THREE.LineBasicMaterial({ color: C('#6E7C88') })); g.add(frame);
  mesh(new THREE.CylinderGeometry(r, r, 0.3, 18), M('#B8C2CB'), 0, 0.15, 0, g); return g; }
function stage(parent, dx, dz, ry) { const g = new THREE.Group(); g.position.set(dx, 0, dz); g.rotation.y = ry; parent.add(g);
  mesh(box(7, 0.8, 3.6), M('#5E5A58'), 0, 0.4, 0, g); for (let k = 0; k < 8; k++) mesh(box(0.05, 0.8, 0.05), M(PAL.golden), -3.4 + k * 0.97, 0.4, 1.81, g); mesh(box(7.4, 0.06, 3.8), M('#5E5A58'), 0, 0.82, 0, g);
  for (const sx of [-3.2, 3.2]) { mesh(box(0.15, 4.5, 0.15), M('#4A4E56'), sx, 3, -1.6, g); } mesh(box(6.6, 0.15, 0.15), M('#4A4E56'), 0, 5.2, -1.6, g);
  const lamps = []; for (let k = 0; k < 6; k++) { const l = mesh(new THREE.CylinderGeometry(0.12, 0.18, 0.3, 8), E(k % 2 ? '#FFD23F' : '#F4B38A', 1.3), -2.6 + k * 1.05, 5.0, -1.5, g); l.castShadow = false; lamps.push(l); }
  const spot = new THREE.PointLight(C('#FFC98A'), 26, 14, 1.4); spot.position.set(0, 4.5, 0.5); g.add(spot); return { g, lamps }; }
function guitar(p, col = '#3A3F48') { const u = p.userData; const gg = new THREE.Group(); gg.position.set(0, u.leg * 0.15 + 0.95, 0.18); u.body.parent.add(gg); gg.position.set(0, u.leg + 0.12, 0.16);
  mesh(box(0.34, 0.42, 0.06), M(col), 0, 0, 0, gg); const n = mesh(box(0.06, 0.06, 0.62), M('#6B4A2E'), 0.32, 0.12, 0, gg); n.rotation.z = -1.1; n.rotation.y = Math.PI / 2; n.position.set(0.3, 0.14, 0); gg.rotation.z = -0.5; return gg; }
function drumKit(parent, x, z) { const g = prop('drum kit', x, z, 0, 0.82, parent); for (const [dx, dz, r, h] of [[0, 0, 0.35, 0.5], [-0.55, 0.25, 0.22, 0.25], [0.55, 0.25, 0.22, 0.25], [-0.3, 0.45, 0.18, 0.2], [0.3, 0.45, 0.18, 0.2]]) { const d = mesh(new THREE.CylinderGeometry(r, r, h, 12), M(PAL.offwhite), dx, 0.3 + (r < 0.3 ? 0.35 : 0), dz, g); if (r > 0.3) { d.rotation.x = Math.PI / 2; } }
  for (const dx of [-0.85, 0.85]) { mesh(new THREE.CylinderGeometry(0.01, 0.01, 1.1, 4), M('#4A4E56'), dx, 0.55, 0.1, g); mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.01, 12), M(PAL.golden, { metalness: 0.6, roughness: 0.3 }), dx, 1.1, 0.1, g); } return g; }
function cabinet(parent, x, z, ry = 0, name = 'isolation cabinet') { const g = prop(name, x, z, ry, 0.82, parent); mesh(box(0.9, 0.9, 0.8), M('#5E6B7A'), 0, 0.45, 0, g); for (let k = 0; k < 4; k++) mesh(box(0.92, 0.03, 0.82), M('#8C9AA6', { metalness: 0.4 }), 0, 0.15 + k * 0.2, 0, g); mesh(box(0.92, 0.06, 0.82), M('#8C9AA6', { metalness: 0.5 }), 0, 0.92, 0, g);
  for (const s of [-1, 1]) mesh(box(0.06, 0.12, 0.04), M('#C9C3B8', { metalness: 0.6 }), s * 0.3, 0.6, 0.41, g); mesh(box(0.5, 0.18, 0.02), M(PAL.signal), 0, 0.25, 0.41, g); return g; }
function flurries(n, cx, cy, cz, w, h) { const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.04, 0), E('#FFFFFF', 1.0), n); im.castShadow = false; world.add(im); const s = Array.from({ length: n }, () => [rnd(), rnd(), rnd(), rnd() * 6]); const o = new THREE.Object3D(); atmo('snow flurries');
  return (t) => { s.forEach(([a, b, c, p], i) => { o.position.set(cx + (a - 0.5) * w + Math.sin(t * 0.8 + p) * 0.5 + t * 0.6, cy + h - ((b * h + t * 0.9) % h), cz + (c - 0.5) * w); o.updateMatrix(); im.setMatrixAt(i, o.matrix); }); im.instanceMatrix.needsUpdate = true; }; }
function waddle(list) { atmo('penguins waddling'); return (t) => list.forEach((p, k) => { p.rotation.z = 0.12 * Math.sin(t * 5 + p.userData.ph); if (p.userData.walk) { p.position.x += p.userData.walk[0] / 30; p.position.z += p.userData.walk[1] / 30; } }); }
function bayDressing(at, d0 = 1) { seaPlane(-40); ship(-160, -520, 0.9, 1); for (const [x, z, s] of [[-60, -200, 1.4], [80, -320, 2], [200, -600, 3], [-260, -700, 2.6], [20, -120, 0.7]]) berg(x, z, s);
  glacier(140, -420, 220); for (const [x, z, s] of [[-500, -900, 4], [-100, -1100, 5], [400, -1000, 4.5], [800, -800, 3.5], [-900, -700, 3]]) ridge(x, z, s); }
function snowLight() { sky('overcast', 200, 2200); richSky(['#3A7CC2', '#609ED6', '#8DBBE2', '#BFD6EA'], 500);
  hemi.intensity = 1.0; hemi.color.set('#E6EEF4'); hemi.groundColor.set('#8C9AA6'); sun.intensity = 2.4; sun.color.set('#FFE2B8'); sun.position.set(-20, 16, 14); fill.position.set(10, 8, 30); fill.intensity = S === 'A01' ? 0.95 : 0.7; renderer.toneMappingExposure = S === 'A01' ? 0.84 : 0.8; contrast(1.0); if (S === 'A03') { contrast(0.6); const gr = new THREE.Color('#FFD9A8'); sun.color.copy(gr); hemi.color.set('#DCE8F4'); } }

// ---------------------------------------------------------------- the station (shared by A01, A03, A06)
function station(withDome = true) { ground(snowTex(160), 900, 900);
  for (const [x, z, r, w, c] of [[-16, -6, 0.3, 7, HUT], [16, -10, -0.4, 8, HUT], [-22, 10, 0.9, 6, '#E8B54A'], [24, 8, -1.0, 6, HUT], [4, -22, 0, 12, PAL.offwhite], [-8, -24, 0.2, 6, HUT]]) hut(x, z, r, w, 4, c);
  { const g = prop('fuel tanks', 30, -20); for (const dx of [0, 4]) { const t = mesh(new THREE.CylinderGeometry(1.4, 1.4, 5, 12), M(PAL.offwhite), dx, 1.6, 0, g); t.rotation.x = Math.PI / 2; } }
  { const g = prop('radio mast', -30, -18); mesh(new THREE.CylinderGeometry(0.12, 0.2, 18, 5), M(PAL.brick), 0, 9, 0, g); for (let y = 4; y < 18; y += 4) mesh(box(1.2, 0.08, 0.08), M(PAL.offwhite), 0, y, 0, g); }
  flagpole(-9, 6); drums(9, 7); drums(-12, -12); snowmobile(12, 12, 0.6); sledge(-6, 12, -0.3); crate(7, -12, 0.3); crate(-14, 2, 0.8, 'cable crate'); crate(13, 0, -0.2, 'generator hut');
  { const g = prop('cable run', 0, 6); mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(-6, 0.05, 0), V(-2, 0.05, 2), V(3, 0.05, 1), V(8, 0.05, 3)]), 30, 0.04, 5), M('#4A4E56'), 0, 0, 0, g); }
  const grav = texRows('#7A6A58', 'rgba(50,40,30,0.5)', 4, 4);
  for (let i = 0; i < 70; i++) { const a = rnd() * 6.283, r = 18 + rnd() * 90; const x = Math.cos(a) * r, z = Math.sin(a) * r - 10; const p2 = new THREE.Mesh(new THREE.CircleGeometry(1.2 + rnd() * 2.4, 7), new THREE.MeshStandardMaterial({ map: grav, roughness: 0.95 })); p2.rotation.x = -Math.PI / 2; p2.position.set(x, 0.02, z); p2.scale.set(1.6, 1, 1); p2.receiveShadow = true; world.add(p2); }
  for (let i = 0; i < 40; i++) { const a = rnd() * 6.283, r = 16 + rnd() * 80; const g = prop('rock outcrop', Math.cos(a) * r, Math.sin(a) * r - 10); const m = mesh(blob(0.8 + rnd() * 1.8, 1, 0.35), M(rnd() < 0.5 ? '#5E5A58' : '#7A6A58'), 0, 0.2, 0, g); m.scale.y = 0.5; }
  const d = withDome ? dome(0, 0, 9) : null; return d; }
function liner(r = 8.85) { const t = canvasTex(1024, 256, (c) => { c.fillStyle = '#D9E2EA'; c.fillRect(0, 0, 1024, 256); for (let x = 0; x < 1024; x += 32) { const gr = c.createLinearGradient(x, 0, x + 32, 0); gr.addColorStop(0, 'rgba(90,110,130,0.45)'); gr.addColorStop(0.5, 'rgba(255,255,255,0.25)'); gr.addColorStop(1, 'rgba(90,110,130,0.45)'); c.fillStyle = gr; c.fillRect(x, 0, 32, 256); c.fillStyle = (x / 32) % 2 ? 'rgba(150,180,205,0.35)' : 'rgba(255,255,255,0.2)'; c.fillRect(x, 0, 32, 256); c.fillStyle = 'rgba(50,58,70,0.95)'; c.fillRect(x, 0, 5, 256); for (let y = 6; y < 256; y += 12) { c.fillStyle = 'rgba(40,50,60,0.6)'; c.fillRect(x + 6, y, 2, 2); c.fillRect(x + 24, y + 6, 2, 2); } }
  for (let y = 0; y < 256; y += 24) { c.fillStyle = 'rgba(50,58,70,0.75)'; c.fillRect(0, y, 1024, 4); } for (let i = 0; i < 1500; i++) { c.fillStyle = `rgba(70,80,95,${rnd() * 0.25})`; c.fillRect(rnd() * 1024, rnd() * 256, 3, 2); } });
  const m = new THREE.Mesh(new THREE.SphereGeometry(r, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ map: t, side: THREE.BackSide, roughness: 0.9 })); world.add(m); return m; }
function inside(d, crowdN = 0) { d = world; liner(); const st = stage(d, 0, -4.2, 0); const band = [];
  for (const [x, z, col] of [[-2.0, -3.6, '#3A3F48'], [2.0, -3.6, PAL.brick], [0, -3.4, '#3A3F48']]) { const p = person({ height: 1.78, skin: PAL.skin[1], hair: PAL.hair[rnd() < 0.5 ? 1 : 2], top: '#3A3F48', bottom: '#4A4E56', longHair: true, parent: d }); p.position.set(x, 0.82, z); guitar(p, col); band.push(p); }
  const dr = person({ height: 1.7, skin: PAL.skin[1], hair: PAL.hair[2], top: '#33363B', bottom: '#4A4E56', parent: d }); dr.position.set(0, 0.82, -5.0); drumKit(world, 0, -4.6); band.push(dr);
  const crowd = []; for (let i = 0; i < crowdN; i++) { const a = rnd() * 2.4 - 1.2, r = 1 + rnd() * 5.5; const p = parka({ parent: d, top: [PARKA, '#E08A2E', PAL.navy, PARKA, PAL.teal][i % 5] }); p.position.set(Math.sin(a) * r * 1.1, 0, -1 + Math.cos(a) * r * 0.9); p.rotation.y = Math.PI + Math.atan2(p.position.x, p.position.z + 4) * 0.3; phones(p); if (rnd() < 0.4) beanie(p, [PAL.signal, PAL.teal, PAL.brick][i % 3]); p.userData.ph = rnd() * 6; crowd.push(p); }
  return { st, band, crowd }; }
function animInside(o, t, loud = 1) { o.band.forEach((p, k) => { standPose(p, t); const u = p.userData; if (k < 3) { u.arms[1].rotation.x = -0.9 + 0.25 * Math.sin(t * 9 + k); u.arms[0].rotation.x = -1.2; u.hd.rotation.x = 0.25 * loud * Math.max(0, Math.sin(t * 8 + k)); } else { u.arms.forEach((a, j) => (a.rotation.x = -1.0 + 0.5 * Math.sin(t * 12 + j * Math.PI))); } });
  o.crowd.forEach((p) => { standPose(p, t); const u = p.userData; u.hd.rotation.x = 0.35 * loud * Math.max(0, Math.sin(t * 8 + u.ph)); u.arms[1].rotation.x = Math.sin(u.ph) > 0.3 ? -2.8 + 0.2 * Math.sin(t * 8 + u.ph) : -0.2; });
  o.st.lamps.forEach((l, k) => (l.material.color.setScalar(1).multiplyScalar(0.9 + 0.5 * Math.max(0, Math.sin(t * 6 + k))))); }

// ---------------------------------------------------------------- shots
if (S === 'A01' || S === 'A03' || S === 'A06') {
  snowLight(); const d = station(true); hero(d); const o = inside(d, 26); bayDressing();
  const pens = []; const ppos = S === 'A01' ? [[6.4, 20.6], [5.6, 21.2], [7.2, 21.6], [5.0, 20.2], [7.8, 20.4]] : S === 'A06' ? [[-4, 30.5], [-3.2, 31.6], [-4.8, 31.8], [-2.4, 30.8], [-5.6, 30.6], [-3.6, 29.6]] : [[18, 24], [19, 25], [17, 25.5]];
  ppos.forEach(([x, z]) => { const p = penguin(x, z, rnd() * 6, 1.1); p.userData.walk = rnd() < 0.5 ? [0.25, 0.05] : null; pens.push(p); });
  sweep.push(waddle(pens)); sweep.push(crows(3, V(-30, 14, -10), V(30, 16, 10), 0.5, 6, 0)); atmo('skuas');
  const people = []; for (const [x, z, r] of [[6, 9, 2.6], [-5, 9, 0.4], [10, -3, -1.2]]) { const p = parka(); p.position.set(x, 0, z); p.rotation.y = r; beanie(p); people.push(p); }
  const walkP = parka({ top: '#E08A2E' }); beanie(walkP, PAL.navy); sweep.push(walker(walkP, [[-18, 16], [-10, 10], [-4, 9.4]], 0.2, 0.9)); atmo('people walking');
  if (S === 'A01') { const g = prop('marker stake', 3.4, 21.0); mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.4, 5), M('#4A4E56'), 0, 0.7, 0, g); mesh(box(0.3, 0.2, 0.01), M(PAL.amber), 0.15, 1.3, 0, g); }
  if (S === 'A06') { { const g = prop('shore rock', 2.4, 30.4); mesh(blob(0.9, 1, 0.3), M('#5E5A58'), 0, 0.3, 0, g).scale.y = 0.6; } { const g = prop('zodiac pulled up', -10, 26, 0.6); mesh(box(2, 0.6, 4.4), M('#2E2E30'), 0, 0.3, 0, g); mesh(box(1.6, 0.3, 3.6), M('#5E5A58'), 0, 0.55, 0, g); } }
  sweep.push(flurries(500, 0, 0, S === 'A06' ? 22 : 12, 30, 12)); atmo('people walking');
  const at = aim(S === 'A03' ? V(30, 26, 60) : V(0, 1.6, 20), V(0, 4, 0)); skyFill(at, S === 'A03' ? 26 : 2, 2, 50, 400, 1600, 3, 40); if (S === 'A01') { skyFill(at, 2, 2, 50, 200, 600, 10, 50); for (let i = 0; i < 9; i++) { const c = mesh(blob(1, 1, 0.3), M('#FFFFFF', { roughness: 1 }), -160 + rnd() * 120, 60 + rnd() * 70, -200 - rnd() * 120); c.scale.set(22 + rnd() * 20, 6 + rnd() * 4, 12); c.castShadow = false; } }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); animInside(o, t, 1); people.forEach((p, k) => standPose(p, t + k));
    if (S === 'A01') { camera.position.set(mix(9.6, 9.0, e), 2.2, mix(26, 24, e)); camera.lookAt(-1, 1.6, 0); camera.fov = 50; }
    else if (S === 'A03') { const a = D(26 + 8 * e); camera.position.set(Math.sin(a) * 62, 24, Math.cos(a) * 62); camera.lookAt(0, 0, -6); camera.fov = 56; }
    else { camera.position.set(mix(-2.6, -3.2, e), 2.0, mix(34, 37, e)); camera.lookAt(0, 4, 0); camera.fov = 58; }
    camera.updateProjectionMatrix(); };
}

if (S === 'A02') {
  snowLight(); seaPlane(29); const CAM = V(4, 2.2, 32), at = aim(CAM, V(-8, 1, 0));
  ground(snowTex(30), 300, 120, 0, 96); { const g = prop('shingle beach', 0, 33); const b = new THREE.Mesh(new THREE.PlaneGeometry(200, 10), new THREE.MeshStandardMaterial({ map: texRows('#6E6A66', 'rgba(40,40,40,0.4)', 2, 16), roughness: 0.95 })); b.rotation.x = -Math.PI / 2; b.position.y = 0.02; b.receiveShadow = true; g.add(b); }
   for (const [x, z, r] of [[-40, 22, 0.6], [-46, 10, 0.9], [-38, 34, 0.3]]) hut(x, z, r, 6, 4, HUT);
  for (const [d, f, sc] of [[16, 0.5, 0.15], [20, -0.4, 0.15], [24, -0.9, 0.2], [30, 0.7, 0.25], [38, -0.3, 0.3], [46, 0.9, 0.35], [52, -0.75, 0.3]]) { const [x, z] = at(d, f); berg(x, z, sc); }
  for (const [d, f] of [[28, -0.5], [42, 0.4]]) { const [x, z] = at(d, f); const g = prop('ice floe with penguins', x, z); mesh(new THREE.CylinderGeometry(1.8, 2, 0.4, 7), M('#EEF4F7'), 0, 0, 0, g); for (let k = 0; k < 3; k++) { const p = penguin(0, 0, rnd() * 6, 1); world.remove(p); g.add(p); p.position.set(k * 0.5 - 0.5, 0.2, (k % 2) * 0.4); } }
  for (const [x, z] of [[-6, 6], [4, 2]]) { const g = prop('buoy', x, z); mesh(new THREE.SphereGeometry(0.35, 8, 6), M(PAL.amber), 0, 0, 0, g); }
  const zod = (x, z, n, name) => { const g = prop(name, x, z, 0.9); mesh(box(2.2, 0.6, 5), M('#2E2E30'), 0, 0.2, 0, g); mesh(box(1.8, 0.3, 4.2), M('#5E5A58'), 0, 0.35, 0, g); mesh(box(0.5, 0.7, 0.4), M('#4A4E56'), 0, 0.6, -2.4, g);
    const ps = []; for (let k = 0; k < n; k++) { const p = parka({ parent: g, height: 1.65 }); p.position.set(k % 2 ? 0.55 : -0.55, -0.3, -1.6 + Math.floor(k / 2) * 0.9); p.rotation.y = k % 2 ? -Math.PI / 2 : Math.PI / 2; beanie(p, [PAL.signal, PAL.teal, PAL.navy][k % 3]); ps.push(p); } g.userData.ps = ps; return g; };
  const z1 = zod(-4, 16, 8, 'zodiac of fans'); hero(z1); const z2 = zod(-30, -8, 6, 'second zodiac');
  for (const [x, z] of [[2, 31.5], [-6, 30.8]]) { const p = parka({ top: PAL.navy }); p.position.set(x, 0, z); p.rotation.y = Math.PI; beanie(p, PAL.signal); }
  crate(-1.5, 27.5, 0.3, 'life-jacket crate'); { const g = prop('marker flag', -10, 32); mesh(new THREE.CylinderGeometry(0.04, 0.04, 2, 5), M('#4A4E56'), 0, 1, 0, g); mesh(box(0.6, 0.4, 0.02), M(PAL.amber), 0.3, 1.8, 0, g); }
  const pens = [[12, 31], [13, 32], [14.2, 31.4], [11, 32.4]].map(([x, z]) => penguin(x, z, rnd() * 6, 1.1)); sweep.push(waddle(pens));
  { const [x, z] = at(4, 0.8); const g = prop('rocks and rope', x, z); g.scale.setScalar(0.6); mesh(blob(0.7, 1, 0.3), M('#5E5A58'), 0, 0.2, 0, g).scale.y = 0.6; mesh(blob(0.5, 1, 0.3), M('#6E6A66'), 0.9, 0.1, 0.3, g).scale.y = 0.6; mesh(new THREE.TorusGeometry(0.3, 0.04, 4, 12), M(PAL.golden), -0.6, 0.05, 0.2, g).rotation.x = Math.PI / 2; }
  ship(-120, -260, 0.6, 1); for (const [x, z, s] of [[60, -160, 1.8], [-40, -80, 0.8], [140, -380, 2.6], [-220, -500, 2.4], [30, -40, 0.5]]) berg(x, z, s);
  glacier(120, -460, 260); for (const [x, z, s] of [[-600, -900, 4], [-200, -1100, 5], [300, -1000, 4.5], [700, -900, 3.5]]) ridge(x, z, s); skyFill(at, 4, 2, 60, 400, 1600, 2, 40); renderer.toneMappingExposure = 0.9;
  const wake = prop('wake', 0, 0); const wk = []; for (let k = 0; k < 14; k++) { const m = mesh(new THREE.CircleGeometry(0.6, 7), M('#E8F4FA', { transparent: true, opacity: 0.7 }), 0, -0.25, 0, wake); m.rotation.x = -Math.PI / 2; m.castShadow = false; wk.push(m); } atmo('zodiac wake');
  sweep.push(crows(4, V(-40, 12, 0), V(40, 18, -20), 0.6, 6, 0)); atmo('skuas'); sweep.push(flurries(300, 0, 0, 30, 30, 10));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); z1.position.set(mix(-12, -2, e), 0.05 * Math.sin(t * 3), mix(6, 23, e)); z1.rotation.z = 0.03 * Math.sin(t * 2.3); z2.position.set(-30 + t * 1.2, 0, -8 + t * 1.5);
    wk.forEach((m, k) => { const a = (t * 2 + k * 0.5) % 7; m.position.set(z1.position.x - 0.9 * a, -0.25, z1.position.z - 2 * a); m.scale.setScalar(0.5 + a * 0.4); m.material.opacity = 0.7 * (1 - a / 7); });
    z1.userData.ps.forEach((p, k) => { standPose(p, t + k); p.userData.hd.rotation.y = 0.3 * Math.sin(t * 0.7 + k); }); z2.userData.ps.forEach((p, k) => standPose(p, t + k));
    camera.position.copy(CAM); camera.lookAt(mix(-10, -4, e), 1.2, 0); camera.fov = 58; camera.updateProjectionMatrix(); };
}

if (S === 'A04' || S === 'A05') {
  snowLight(); ground(snowTex(120), 600, 600); const d = dome(0, 0, 9); renderer.toneMappingExposure = 0.95; skyFill(aim(V(0, 2, 9), V(0, 2, -10)), 2, 2, 40, 300, 1400, 3, 40); const o = inside(d, S === 'A05' ? 34 : 0); hut(-16, -14, 0.4, 7, 4, HUT); hut(14, -16, -0.3, 6, 4, HUT); hut(18, 6, -1.2, 6, 4, '#E8B54A'); bayDressing();
  { const g = prop('radio mast', -24, -26); mesh(new THREE.CylinderGeometry(0.12, 0.2, 18, 5), M(PAL.brick), 0, 9, 0, g); }
  hemi.intensity = 1.0; fill.position.set(2, 6, 14); fill.intensity = 1.1; fill.color.set('#FFE8CC'); const warm = new THREE.PointLight(C('#FFC98A'), 18, 16, 1.4); warm.position.set(0, 6, 0); scene.add(warm);
  { const f = new THREE.Mesh(new THREE.CircleGeometry(8.9, 24), new THREE.MeshStandardMaterial({ map: texRows('#9C8E7C', 'rgba(60,50,40,0.6)', 16, 14), roughness: 0.9 })); f.rotation.x = -Math.PI / 2; f.position.y = 0.31; f.receiveShadow = true; world.add(f); }
  const cabs = []; if (S === 'A04') { const c0 = cabinet(world, -1.2, -1.8, 0.25, 'sealed amplifier cabinet'); hero(c0); cabs.push(c0); for (const [x, z, r] of [[1.4, -2.1, -0.2], [-3.1, -2.6, 0.5], [3.4, -2.8, -0.5]]) cabs.push(cabinet(world, x, z, r));  { const g = prop('truss tower with lamps', -0.6, -6.2); for (const [x, z] of [[-0.3, -0.3], [0.3, -0.3], [-0.3, 0.3], [0.3, 0.3]]) mesh(box(0.06, 4.2, 0.06), M('#8C9AA6', { metalness: 0.6 }), x, 2.1, z, g); for (let k = 0; k < 9; k++) { const b = mesh(box(0.85, 0.04, 0.04), M('#8C9AA6', { metalness: 0.6 }), 0, 0.3 + k * 0.45, 0.3, g); b.rotation.z = k % 2 ? 0.6 : -0.6; } for (let k = 0; k < 3; k++) mesh(new THREE.CylinderGeometry(0.12, 0.15, 0.25, 8), M(PAL.charcoal), -0.2 + k * 0.2, 4.0, 0.4, g); }
  { const g = prop('flight case stack', 1.8, -4.6, 0.3); for (let k = 0; k < 3; k++) { mesh(box(0.9, 0.6, 0.7), M(['#33363B', PAL.brick, '#33363B'][k]), 0, 0.3 + k * 0.62, 0, g); mesh(box(0.92, 0.06, 0.72), M('#B8C2CB', { metalness: 0.6 }), 0, 0.6 + k * 0.62, 0, g); } } }
  else for (const [x, z, r] of [[-3.0, -2.6, 0.3], [3.0, -2.6, -0.3]]) cabs.push(cabinet(world, x, z, r, 'monitor cabinet'));
  for (const c of cabs) { const g = new THREE.Group(); world.add(g); mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([c.position.clone().add(V(0, 0.4, 0.4)), c.position.clone().add(V(0.3, 0.84, 1.0)), V(0, 0.85, -3.2)]), 20, 0.025, 5), M('#4A4E56'), 0, 0, 0, g); }
  for (const s of [-1, 1]) { const g = prop('light rig', s * 4.2, -3.6); mesh(new THREE.CylinderGeometry(0.06, 0.06, 5, 6), M('#4A4E56'), 0, 2.5, 0, g); for (let k = 0; k < 3; k++) mesh(new THREE.CylinderGeometry(0.12, 0.16, 0.25, 8), E('#FFD23F', 1.2), 0, 3.6 + k * 0.5, 0.15, g).castShadow = false; }
  let crew; if (S === 'A04') { crew = parka({ top: '#33363B' }); crew.position.set(0.6, 0.82, -0.6); crew.rotation.y = -2.4; mesh(new THREE.CylinderGeometry(0.03, 0.04, 0.18, 6), M('#4A4E56'), 0, -0.05, 0.06, crew.userData.arms[1].userData.hand).rotation.x = Math.PI / 2; }
  let fans = []; if (S === 'A05') { for (const [x, z] of [[-0.7, 6.4], [0.6, 6.6]]) { const p = parka({ top: [PARKA, '#E08A2E'][fans.length] }); p.position.set(x, 0, z); p.rotation.y = Math.PI; phones(p); p.userData.ph = rnd() * 6; fans.push(p); } o.crowd.push(...fans); hero(o.band[0]); o.band[0].position.x = -1.2; }
  { const g = prop('backdrop banner', 0, -6.4); mesh(box(7.4, 3.2, 0.1), M('#2E4566'), 0, 2.6, 0, g); for (let k = 0; k < 7; k++) mesh(box(0.8, 0.8, 0.12), M([PAL.signal, PAL.brick, PAL.offwhite][k % 3]), -3 + k, 2.6 + (k % 2) * 0.6, 0.02, g); }
  for (const [x, z] of [[-3.6, -5.6], [3.6, -5.8]]) { const g = prop('flight cases', x, z, 0.2, 0.82); for (let k = 0; k < 3; k++) { mesh(box(1.1, 0.7, 0.7), M(['#5E6B7A', '#6E8496', '#5E5A58'][k]), 0, 0.35 + k * 0.72, 0, g); mesh(box(1.12, 0.06, 0.72), M('#C9C3B8', { metalness: 0.5 }), 0, 0.7 + k * 0.72, 0, g); } }
  for (const [y, z] of [[5.6, -1.0], [6.2, 1.6]]) { const g = prop('overhead truss', 0, z, 0, y); for (const dy of [0, 0.4]) for (const dz of [-0.2, 0.2]) mesh(box(9, 0.06, 0.06), M('#8C9AA6', { metalness: 0.5 }), 0, dy, dz, g); for (let k = 0; k < 18; k++) { const b = mesh(box(0.04, 0.45, 0.04), M('#8C9AA6'), -4.25 + k * 0.5, 0.2, 0, g); b.rotation.z = k % 2 ? 0.7 : -0.7; } for (let k = 0; k < 6; k++) mesh(new THREE.CylinderGeometry(0.12, 0.16, 0.28, 8), E(k % 2 ? '#FFD23F' : '#F4B38A', 1.2), -3.5 + k * 1.4, -0.2, 0, g).castShadow = false; }
  const beams = []; for (let k = 0; k < 3; k++) { const b = new THREE.Mesh(new THREE.ConeGeometry(1.2, 6, 10, 1, true), new THREE.MeshBasicMaterial({ color: C('#FFE2B8'), transparent: true, opacity: 0.12, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide })); b.position.set(-2 + k * 2, 2.6, -3.0); world.add(b); beams.push(b); } atmo('lights sweeping');
  sweep.push(flurries(260, 0, 0, -12, 40, 12)); atmo(S === 'A05' ? 'heads banging' : 'cable sway');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); animInside(o, t, S === 'A05' ? 1 : 0.4); beams.forEach((b, k) => { b.rotation.z = 0.5 * Math.sin(t * 0.9 + k * 2); b.rotation.x = 0.3 * Math.cos(t * 0.7 + k); });
    if (crew) { standPose(crew, t); crew.userData.arms[1].rotation.x = -1.1; crew.userData.hd.rotation.x = 0.3; }
    if (S === 'A04') { camera.position.set(mix(1.2, 1.05, e), 1.75, mix(3.1, 2.8, e)); camera.lookAt(-0.9, 1.3, -2.4); camera.fov = 44; }
    else { const a = D(-6 + 10 * e); camera.position.set(Math.sin(a) * 9.0, 2.0, Math.cos(a) * 9.0 - 0.6); camera.lookAt(-0.4, 1.9, -3.4); camera.fov = 50; }
    camera.updateProjectionMatrix(); };
}

run(update, overlay);
