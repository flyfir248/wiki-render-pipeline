// Wright Flyer: "The First Flight Was Shorter Than a Jumbo Jet's Wings". On This Day Short for 17 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the Flyer, the camp, the people and the 747 outline are stylised.
// Facts (Wikipedia "Wright Flyer" and "Wright brothers", read 7 Dec 2026): 17 Dec 1903, near Kitty Hawk, North Carolina, at what is now Kill Devil Hills;
//   wind averaging over 20 mph; Orville flew first: 120 ft (37 m) in 12 seconds, "shorter than the wingspan of a Boeing 747"; the brothers took turns;
//   the fourth flight, by Wilbur, went 852 ft (260 m) in 59 seconds; a gust then flipped the parked Flyer end over end and it never flew again;
//   the 60 ft launch rail of 2x4s was nicknamed the "Junction Railroad"; John T. Daniels of the lifesaving crew took the famous photo with Orville's
//   pre-positioned camera; five witnesses (Daniels, Adam Etheridge, Will Dough, W. C. Brinkley, Johnny Moore); 12 hp engine, span 40 ft 4 in (12.29 m);
//   the Flyer is now displayed at the National Air and Space Museum. Boeing 747 wingspan: 59.6 m (747-100).
// Colour meaning: muslin off-white = the Flyer; signal yellow = the liftoff point; orange = where the first flight ended.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// W01 hook, WIDE (+20 deg, 56 deg FOV, slow push). Location: the sand flats below Kill Devil Hill, 17 Dec 1903, about 10:35 am.
//   Foreground: sea-oat tufts, a stake with a yellow rag at the liftoff point, footprints, a coil of rope. Hero: the Flyer in the air, Orville aboard.
//   Midground: the launch rail, an orange flag where the flight ends, five witnesses, the camera on its tripod, the hangar and living shed, a water barrel,
//   crates, driftwood, sand fences. (The 747 comparison is carried by the narration and captions: a 60 m outline did not read in a 9:16 frame.) Background: Kill Devil Hill, the dune ridge, the lifesaving station, the Atlantic, clouds.
//   Atmosphere: blowing sand, gulls, the rag and flags snapping, propellers turning.
// W02 setup, MEDIUM (+6 deg, 50 deg FOV, slow arc). Location: the head of the launch rail.
//   Foreground: the anemometer stand, a toolbox. Hero: the Flyer on the rail, Orville lying on the lower wing, Wilbur holding the wing tip.
//   Midground: the rail, witnesses, the camera tripod, the sheds. Background: dunes, Kill Devil Hill, the station, clouds. Atmosphere: sand, props, gulls.
// W03 the photo, MEDIUM (+4 deg, 48 deg FOV, push-in). Location: beside the end of the rail.
//   Foreground: John T. Daniels at the tripod camera, sea oats. Hero: the Flyer lifting off. Midground: Wilbur running, the rail, witnesses.
//   Background: sheds, dunes, the hill. Atmosphere: sand, gulls, props.
// W04 the fourth flight, WIDE (+10 deg, 54 deg FOV, follow). Location: the flats toward the hill.
//   Foreground: a stake and flags at 120, 175 and 200 ft. Hero: the Flyer far out with Wilbur aboard. Midground: dunes, fences, the men watching.
//   Background: Kill Devil Hill, the station, the sea, clouds. Atmosphere: sand, gulls, flags.
// W05 the gust, MEDIUM (+8 deg, 52 deg FOV, handheld drift). Location: the landing spot of the fourth flight.
//   Foreground: sea oats, the rail sections. Hero: the Flyer tumbling end over end. Midground: men running to grab it, the camp. Background: dunes, hill.
//   Atmosphere: blowing sand, a hat blowing away, gulls.
// W06 today, MEDIUM (+12 deg, 50 deg FOV, slow tilt). Location: a museum hall in Washington, D.C.
//   Foreground: a rail with a plaque, a family. Hero: the Flyer hanging in the hall. Midground: visitors, info panels, benches, a second aircraft overhead.
//   Background: the far gallery, windows, banners. Atmosphere: visitors walking, light shafts, a child pointing.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, walkPose, prop, run, hero, atmo } from './wbt_kit.js';
import { richSky, aim, wideLight, contrast, texRows, ground, crows } from './wbt_common.js';
import { shadowBox, folk, crowd, idlers, pick, puffs, vibrance } from './wbt_hol.js';

const S = SHOT;
window.SHOT_SIZE = { W01: 'wide', W02: 'medium', W03: 'medium', W04: 'wide', W05: 'medium', W06: 'medium' }[S] || 'wide';
let update = () => {};
const sweep = [];
camera.far = 4000; camera.updateProjectionMatrix();

// ---------------------------------------------------------------- the Flyer (origin under the lower-wing centre, flying toward +x, span along z)
const muslin = canvasTex(256, 64, (g) => { g.fillStyle = '#EFE6CF'; g.fillRect(0, 0, 256, 64); g.fillStyle = 'rgba(150,120,80,0.45)'; for (let x = 4; x < 256; x += 8) g.fillRect(x, 0, 2, 64); g.fillStyle = 'rgba(255,255,255,0.4)'; for (let i = 0; i < 60; i++) g.fillRect(rnd() * 256, rnd() * 64, 6, 1); });
muslin.wrapS = THREE.RepeatWrapping; muslin.repeat.set(4, 1);
const clothM = new THREE.MeshStandardMaterial({ map: muslin, roughness: 0.85, side: THREE.DoubleSide }); const spruceM = M('#B88A55', { roughness: 0.7 }); const wireM = M('#5A5048');
function flyer(name = 'the Wright Flyer', pilot = 'orville') { const g = prop(name, 0, 0); const body = new THREE.Group(); g.add(body); body.position.y = 0.35;
  for (const y of [0, 1.9]) { const w = mesh(box(1.98, 0.06, 12.29), clothM, 0, y + 0.3, 0, body); w.rotation.x = 0; mesh(box(0.08, 0.08, 12.3), spruceM, 0.95, y + 0.3, 0, body); }
  for (let k = -6; k <= 6; k++) { if (k === 0) continue; const z = k * 0.95; for (const x of [0.9, -0.9]) mesh(box(0.04, 1.9, 0.04), spruceM, x, 1.25, z, body); }
  for (let k = -5; k <= 5; k += 2) { const a = mesh(box(0.015, 2.7, 0.015), wireM, 0, 1.25, k * 0.95, body); a.rotation.x = 0.7; }
  // canard elevator out front, twin rudders behind, skids
  mesh(box(0.05, 0.05, 3.4), spruceM, 1.0, 0.2, -0.6, body); mesh(box(0.05, 0.05, 3.4), spruceM, 1.0, 0.2, 0.6, body);
  for (const sd of [-0.6, 0.6]) { const r = mesh(box(3.2, 0.06, 0.06), spruceM, 2.6, 0.0, sd, body); mesh(box(3.2, 0.06, 0.06), spruceM, 2.4, 1.0, sd * 0.5, body).rotation.z = -0.25; }
  const elev = new THREE.Group(); elev.position.set(3.9, 0.55, 0); body.add(elev); for (const y of [0, 0.75]) mesh(box(0.8, 0.04, 4.0), clothM, 0, y, 0, elev); for (const z of [-1.8, 0, 1.8]) mesh(box(0.03, 0.75, 0.03), spruceM, 0, 0.37, z, elev);
  const rud = new THREE.Group(); rud.position.set(-3.0, 1.2, 0); body.add(rud); for (const z of [-0.3, 0.3]) mesh(box(0.6, 1.8, 0.04), clothM, 0, 0, z, rud); for (const sd of [-1, 1]) mesh(box(2.4, 0.04, 0.04), spruceM, 1.2, sd * 0.85, 0, rud);
  for (const z of [-0.9, 0.9]) mesh(box(4.6, 0.06, 0.08), spruceM, 1.0, -0.25, z, body);
  // engine, chain guides, propellers
  mesh(box(0.55, 0.45, 0.6), M('#4A4E54', { metalness: 0.5 }), -0.2, 0.55, 0.5, body); mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.4, 10), M('#8C847A', { metalness: 0.6 }), -0.25, 0.9, 0.5, body);
  mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.3, 10), M('#B65E48'), -0.2, 0.7, 0.95, body);
  const props = [-2.4, 2.4].map((z, k) => { const p = new THREE.Group(); p.position.set(-1.25, 1.25, z); body.add(p); for (let b = 0; b < 2; b++) { const bl = mesh(box(0.05, 1.3, 0.16), M('#C9A26B', { roughness: 0.5 }), 0, b ? -0.65 : 0.65, 0, p); bl.rotation.x = 0.2; } mesh(box(0.1, 0.12, 0.12), spruceM, 0, 0, 0, p);
    const ch = mesh(box(0.02, 0.02, Math.abs(z) - 0.5), wireM, -0.2, -0.6, -Math.sign(z) * (Math.abs(z) - 0.5) / 2 * 0, p); ch.position.z = -Math.sign(z) * (Math.abs(z) / 2 - 0.4); return p; });
  // the pilot, lying prone on the lower wing just left of centre, head toward the elevator
  const pl = person({ height: 1.75, skin: PAL.skin[0], hair: PAL.hair[1], top: '#3B3A3A', bottom: '#3B3A3A', hat: 'fedora', hatCol: '#2A2A2A', parent: body });
  pl.rotation.z = -Math.PI / 2; pl.rotation.y = 0; pl.position.set(0.95, 0.48, -0.45); pl.userData.hd.rotation.z = 1.2; pl.userData.arms.forEach((a) => (a.rotation.x = 0, a.rotation.z = 0));
  g.userData = { ...g.userData, body, props, elev, pilot: pl }; return g; }
const spin = (fl, t, rate = 1) => fl.userData.props.forEach((p, k) => (p.rotation.x = (k ? 1 : -1) * t * 28 * rate));

// ---------------------------------------------------------------- the sand flats and the camp
function sandDay(k = 0.7, ex = 0.78, vib = 1.25) { richSky(['#2A72C2', '#4A90DA', '#7FB6E6', '#C4DEF0'], 700); scene.fog = new THREE.Fog(C('#D6E6EE'), 300, 1500); wideLight(); hemi.intensity = 0.9; renderer.toneMappingExposure = ex; contrast(k); vibrance(vib); }
const sandRef = {};
function sandSet(CAM, TGT) { const at = aim(CAM, TGT);
  const sandT = canvasTex(512, 512, (g) => { g.fillStyle = '#E2C690'; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 70; i++) { g.fillStyle = pick(['rgba(200,165,110,0.35)', 'rgba(245,225,180,0.4)', 'rgba(185,150,100,0.3)']); g.beginPath(); g.ellipse(rnd() * 512, rnd() * 512, 40 + rnd() * 90, 20 + rnd() * 40, rnd() * 3, 0, 7); g.fill(); }
    for (let y = 4; y < 512; y += 9) { g.strokeStyle = `rgba(150,115,70,${0.25 + rnd() * 0.2})`; g.lineWidth = 2; g.beginPath(); for (let x = 0; x <= 512; x += 16) { const yy = y + 4 * Math.sin(x * 0.03 + y * 0.2); x ? g.lineTo(x, yy) : g.moveTo(x, yy); } g.stroke(); g.strokeStyle = 'rgba(255,245,220,0.35)'; g.beginPath(); for (let x = 0; x <= 512; x += 16) { const yy = y + 2 + 4 * Math.sin(x * 0.03 + y * 0.2); x ? g.lineTo(x, yy) : g.moveTo(x, yy); } g.stroke(); }
    for (let i = 0; i < 2500; i++) { g.fillStyle = pick(['rgba(120,90,60,0.4)', 'rgba(255,250,235,0.5)']); g.fillRect(rnd() * 512, rnd() * 512, 2, 2); } }); sandT.wrapS = sandT.wrapT = THREE.RepeatWrapping; sandT.repeat.set(160, 160); sandRef.t = sandT; ground(sandT, 1600, 1600);
  // sea-oat tufts, scattered in the view and around the camp
  const tuft = new THREE.ConeGeometry(0.05, 0.7, 3); const im = new THREE.InstancedMesh(tuft, M('#A8A060', { flatShading: true }), 2600); world.add(im); const o = new THREE.Object3D();
  for (let i = 0; i < 2600; i++) { const [x, z] = i < 1600 ? at(3 + rnd() * 140, (rnd() - 0.5) * 2.6) : [(rnd() - 0.5) * 400, (rnd() - 0.5) * 400]; if (Math.abs(z) < 8 && x > -30 && x < 70) { o.scale.setScalar(0); } else o.scale.set(1, 0.6 + rnd() * 0.8, 1);
    o.position.set(x + (i % 5) * 0.2, 0.25, z); o.rotation.set((rnd() - 0.5) * 0.5, rnd() * 3, (rnd() - 0.5) * 0.5); o.updateMatrix(); im.setMatrixAt(i, o.matrix); }
  // dunes and the big hill
  const duneM = [M('#E6CF9E', { flatShading: true }), M('#D8BC86', { flatShading: true }), M('#EAD6AA', { flatShading: true })];
  for (let i = 0; i < 26; i++) { const [x, z] = at(60 + rnd() * 500, (rnd() - 0.5) * 3.4); if (Math.abs(z) < 12 && x > -40 && x < 300) continue; const g = prop('sand dune', x, z); const m = mesh(blob(8 + rnd() * 14, 1, 0.25), pick(duneM), 0, -2, 0, g); m.scale.set(2.2, 0.35 + rnd() * 0.3, 1.2); m.castShadow = false; }
  { const g = prop('Kill Devil Hill', 330, -120); const m = mesh(blob(60, 2, 0.15), M('#E9D3A2', { flatShading: true }), 0, -12, 0, g); m.scale.set(1.5, 0.55, 1.1); m.castShadow = false; for (let i = 0; i < 40; i++) { const t = mesh(blob(2.5, 0, 0.3), M('#9C9A5C'), (rnd() - 0.5) * 150, 4 + rnd() * 6, (rnd() - 0.5) * 100, g); t.scale.y = 0.4; } }
  { const sea = new THREE.Mesh(new THREE.PlaneGeometry(4000, 900), M('#3F86B8', { roughness: 0.3 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, 0.05, 1300); world.add(sea); const sea2 = sea.clone(); sea2.rotation.z = Math.PI / 2; sea2.position.set(1500, 0.05, 0); world.add(sea2); }
  // the camp: hangar and living shed (weathered boards), water barrel, crates, a hand pump
  const boards = (base) => canvasTex(256, 128, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 128); for (let x = 0; x < 256; x += 12) { g.fillStyle = `rgba(60,40,20,${0.25 + rnd() * 0.25})`; g.fillRect(x, 0, 2, 128); g.fillStyle = `rgba(255,240,210,${rnd() * 0.15})`; g.fillRect(x + 3, 0, 6, 128); } for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(60,40,20,0.4)'; g.fillRect(rnd() * 256, rnd() * 128, 2, 2); } });
  const shed = (x, z, ry, w, d, h, name, door) => { const g = prop(name, x, z, ry); mesh(box(w, h, d), new THREE.MeshStandardMaterial({ map: boards('#A88A62') }), 0, h / 2, 0, g);
    const r1 = mesh(box(w + 0.4, 0.12, d / 2 + 0.5), M('#6E5A44'), 0, h + 0.45, d / 4 + 0.1, g); r1.rotation.x = 0.45; const r2 = mesh(box(w + 0.4, 0.12, d / 2 + 0.5), M('#6E5A44'), 0, h + 0.45, -d / 4 - 0.1, g); r2.rotation.x = -0.45;
    if (door) mesh(box(door, h * 0.8, 0.05), M('#5A4632'), 0, h * 0.4, d / 2 + 0.03, g); else { mesh(box(0.9, 1.9, 0.05), M('#5A4632'), -w * 0.25, 0.95, d / 2 + 0.03, g); mesh(box(0.7, 0.6, 0.05), M('#9FC3D8'), w * 0.2, 1.5, d / 2 + 0.03, g); mesh(new THREE.CylinderGeometry(0.12, 0.12, 1.2, 8), M(PAL.charcoal), w * 0.3, h + 0.9, 0, g); }
    return g; };
  shed(-14, -26, 0.15, 13, 5, 2.8, 'Flyer hangar', 10); shed(4, -30, 0.1, 7, 5, 2.8, 'living shed');
  const barrel = (x, z) => { const g = prop('water barrel', x, z); mesh(new THREE.CylinderGeometry(0.35, 0.32, 0.9, 12), M('#8A6A44'), 0, 0.45, 0, g); for (const y of [0.15, 0.75]) mesh(new THREE.TorusGeometry(0.35, 0.02, 4, 16), M(PAL.charcoal), 0, y, 0, g).rotation.x = Math.PI / 2; };
  barrel(9, -26); barrel(-6, -22);
  const crate = (x, z, s = 1) => { const g = prop('wooden crate', x, z, rnd()); mesh(box(0.8 * s, 0.6 * s, 0.6 * s), new THREE.MeshStandardMaterial({ map: boards('#B89468') }), 0, 0.3 * s, 0, g); };
  crate(-4, -21); crate(-3.2, -20.4, 0.7); crate(11, -24);
  { const g = prop('lifesaving station', ...at(380, -0.7), 0.3); mesh(box(14, 5, 8), new THREE.MeshStandardMaterial({ map: boards('#C9B48C') }), 0, 2.5, 0, g); mesh(box(15, 0.4, 9), M('#8C3A2E'), 0, 5.6, 0, g); mesh(box(3, 4, 3), M('#C9B48C'), 4, 7.5, 0, g); mesh(box(3.4, 0.4, 3.4), M('#8C3A2E'), 4, 9.7, 0, g); }
  for (let k = 0; k < 9; k++) { const [x, z] = at(140 + k * 22, (k % 2 ? 1 : -1) * (0.6 + rnd() * 0.5)); const g = prop('sand fence', x, z, rnd() * 3); for (let q = 0; q < 6; q++) mesh(box(0.06, 0.9, 0.06), M('#8A6A44'), q * 0.6, 0.45, 0, g); mesh(box(3.2, 0.05, 0.03), M('#8A6A44'), 1.5, 0.7, 0, g); }
  const kinds = ['driftwood log', 'wooden crate', 'sand fence', 'scrub bush', 'stake', 'barrel', 'lumber pile'];
  for (let i = 0; i < 60; i++) { const [x, z] = at(5 + rnd() * 45, (rnd() - 0.5) * 2.2); if (Math.abs(z) < 8.5 && x > -22 && x < 45) continue; if (Math.hypot(x - CAM.x, z - CAM.z) < 3) continue; const k = kinds[i % kinds.length]; const g = prop(k, x, z, rnd() * 3);
    if (k === 'driftwood log') { const m = mesh(new THREE.CylinderGeometry(0.12, 0.16, 2.2, 7), M('#B8A88E'), 0, 0.12, 0, g); m.rotation.z = Math.PI / 2; }
    else if (k === 'wooden crate') mesh(box(0.7, 0.5, 0.5), new THREE.MeshStandardMaterial({ map: boards('#B89468') }), 0, 0.25, 0, g);
    else if (k === 'sand fence') { for (let q = 0; q < 5; q++) mesh(box(0.06, 0.9, 0.06), M('#8A6A44'), q * 0.5, 0.45, 0, g); mesh(box(2.2, 0.05, 0.03), M('#8A6A44'), 1.0, 0.7, 0, g); }
    else if (k === 'scrub bush') { for (let q = 0; q < 4; q++) mesh(blob(0.35, 0, 0.3), M(pick(['#7F8A4A', '#8C9A5A', '#6E7A40'])), (rnd() - 0.5) * 0.6, 0.25, (rnd() - 0.5) * 0.6, g); }
    else if (k === 'stake') { mesh(box(0.06, 1.0, 0.06), M('#8A6A44'), 0, 0.5, 0, g); mesh(box(0.3, 0.15, 0.02), M(pick(['#B65E48', '#F6F1E7'])), 0.15, 0.9, 0, g); }
    else if (k === 'barrel') mesh(new THREE.CylinderGeometry(0.3, 0.28, 0.8, 10), M('#8A6A44'), 0, 0.4, 0, g);
    else { for (let q = 0; q < 4; q++) mesh(box(2.4, 0.08, 0.15), M('#C9A26B'), 0, 0.05 + q * 0.08, q * 0.05, g); } }
  return at; }
// the launch rail: 60 ft of 2x4s laid along x from x0, with the starting truck
function rail(x0 = -18.3) { const g = prop('launch rail', x0 + 9.15, 0); mesh(box(18.3, 0.1, 0.1), M('#B89468'), 0, 0.15, 0, g); mesh(box(18.3, 0.03, 0.04), M('#6E747C', { metalness: 0.6 }), 0, 0.215, 0, g); for (let k = 0; k < 4; k++) mesh(box(0.15, 0.08, 1.2), M('#9A7650'), -9 + k * 6, 0.05, 0, g); return g; }
function witnesses(spots) { const looks = [{ top: '#3E434B', bottom: '#3E434B', hat: 'fedora', hatCol: '#2A2A2A' }, { top: '#2E4566', bottom: '#2E4566', hat: 'fedora', hatCol: '#2E4566' }, { top: '#6E5A44', bottom: '#3B2A20' }, { top: '#8C847A', bottom: '#3B2A20', hat: 'fedora', hatCol: '#5A4632' }, { top: '#A8703F', bottom: '#33363B', height: 1.5 }];
  const ps = spots.map(([x, z, ry], k) => { const p = folk({ ...looks[k % looks.length], longHair: false }); p.position.set(x, 0, z); p.rotation.y = ry; return p; });
  return { ps, upd: (t) => ps.forEach((p, k) => { standPose(p, t + k); p.userData.hd.rotation.y = 0.25 * Math.sin(t * 0.5 + k); }) }; }
function tripodCam(x, z, ry) { const g = prop('camera on its tripod', x, z, ry); for (let k = 0; k < 3; k++) { const l = mesh(box(0.03, 1.4, 0.03), M('#8A6A44'), Math.cos(k * 2.09) * 0.25, 0.68, Math.sin(k * 2.09) * 0.25, g); l.rotation.set(Math.sin(k * 2.09) * 0.18, 0, -Math.cos(k * 2.09) * 0.18); }
  mesh(box(0.3, 0.26, 0.36), M('#3B2A20'), 0, 1.45, 0, g); mesh(new THREE.CylinderGeometry(0.06, 0.07, 0.12, 10), M('#B9BEC4', { metalness: 0.6 }), 0, 1.45, 0.24, g).rotation.x = Math.PI / 2; return g; }
function sandBlow(cx, cz, w) { const n = 500; const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.25, 0.012, 0.012), M('#F2E2BC'), n); world.add(im); const o = new THREE.Object3D(); const s = Array.from({ length: n }, () => [rnd(), rnd() * 1.6, rnd(), rnd()]); atmo('sand blowing');
  return (t) => { s.forEach(([a, y, c, p], i) => { o.position.set(cx + ((a + t * 0.35) % 1 - 0.5) * w, 0.05 + y * (0.5 + 0.5 * Math.sin(t * 3 + p * 9)), cz + (c - 0.5) * w); o.updateMatrix(); im.setMatrixAt(i, o.matrix); }); im.instanceMatrix.needsUpdate = true; }; }
function gulls(n, from, to, dur) { const f = crows(n, from, to, 0, dur, 0); world.children.slice(-n).forEach((g) => g.traverse((m) => { if (m.isMesh) m.material = M('#F6F1E7'); })); return f; }
function rag(x, z, col, name) { const g = prop(name, x, z); mesh(box(0.06, 1.4, 0.06), M('#8A6A44'), 0, 0.7, 0, g); const c = mesh(box(0.5, 0.3, 0.02), M(col, { side: THREE.DoubleSide }), 0.27, 1.25, 0, g); atmo('flags snapping'); return (t) => { c.rotation.y = 0.4 * Math.sin(t * 9 + x); c.scale.x = 0.9 + 0.1 * Math.sin(t * 13 + z); }; }

// ---------------------------------------------------------------- shots on the sand
if (S !== 'W06') {
  sandDay(...({ W01: [0.8, 0.74], W04: [0.82, 0.74, 1.0], W05: [0.7, 0.84] }[S] || [0.7, 0.78]));
  const CAM = { W01: V(13, 3.2, 30), W02: V(-5, 2.2, 10), W03: V(12, 1.9, 15), W04: V(60, 6, 12), W05: V(4, 3.0, -13) }[S];
  const TGT = { W01: V(14, 3.4, 0), W02: V(-14.5, 1.4, 1), W03: V(0, 2.0, 0), W04: V(150, 3, -6), W05: V(11, 1.5, 0) }[S];
  const at = sandSet(CAM, TGT); shadowBox(0, -6, 50, [0.4, 1, 0.75]);
  const fl = flyer('the Wright Flyer'); hero(fl); const B = fl.userData.body;
  if (S !== 'W04' && S !== 'W05') rail(); else { const g = prop('rail sections', ...at(6, -0.55), 0.3); for (let k = 0; k < 3; k++) mesh(box(3, 0.1, 0.1), M('#B89468'), 0, 0.05, k * 0.35, g); }
  sweep.push(sandBlow(TGT.x, TGT.z, 60)); sweep.push(gulls(5, V(TGT.x - 40, 18, -40), V(TGT.x + 40, 24, 10), 8));
  sweep.push(rag(0, 1.5, PAL.signal, 'liftoff stake'));
  puffs(at, CAM.y, S === 'W01' ? -12 : 0, 34, 300, 1100, 3, 40);
  const wit = witnesses({ W01: [[4, 10, 0.4], [5.5, 11, 0.2], [2.5, 10.5, 0.6], [9, 12, -0.3], [10.5, 11.5, -0.5]], W02: [[-9, -9, 0.6], [-11, -10, 0.4], [-7.5, -10.5, 0.8], [-12.5, -9.5, 0.3], [-5.5, -9, 1.0]], W03: [[-9, 8, 2.4], [-11, 7, 2.2], [-7, 9.5, 2.6], [-13, 9, 2.1], [6, 9, 3.6]], W04: [[-4, 5, 1.5], [-2.5, 6.2, 1.6], [-6, 4, 1.4], [-1, 3.5, 1.5], [-3, 2.5, 1.7]], W05: [[3, 9, 2.6], [5, 10, 2.8], [18, 9.5, 3.6], [20, 7, 3.8], [16, 11, 3.2]] }[S]);
  sweep.push(wit.upd);
  const clump = (x, z, name = 'sea-oat clump') => { const g = prop(name, x, z); for (let q = 0; q < 16; q++) { const c = mesh(new THREE.ConeGeometry(0.05, 0.9, 3), M(pick(['#A8A060', '#8C8A40', '#B8AE6A'])), (rnd() - 0.5) * 0.8, 0.45, (rnd() - 0.5) * 0.8, g); c.rotation.z = (rnd() - 0.5) * 0.7; } return g; };
  if (S === 'W02') { const a2 = aim(V(CAM.x - 0.8, CAM.y, CAM.z - 1.2), TGT); clump(...a2(3.2, -0.55)); clump(...a2(3.6, 0.6)); }
  if (S === 'W04') for (let k = 0; k <= 8; k++) { const xx = mix(70, 100, k / 8); const cx = xx - 12 + 2 * (k / 8), cz = 8 - 1.5 * (k / 8); const d = V(18, 0, -12.5).normalize(); for (const [dd, off] of [[6, 1.0], [7.5, -1.2]]) clump(cx + d.x * dd - d.z * off, cz + d.z * dd + d.x * off); }
  const wilbur = person({ height: 1.78, skin: PAL.skin[0], hair: PAL.hair[1], top: '#3B3A3A', bottom: '#3B3A3A', hat: 'fedora', hatCol: '#2A2A2A' });
  if (S === 'W01') { // in the air, mid-flight, with the 747 outline above the whole 120 ft
    sweep.push(rag(36.6, 1.5, '#E08A2E', 'landing flag'));
    tripodCam(6, 9, 0.6); { const g = prop('dune ridge', ...at(140, 0.1)); const m = mesh(blob(30, 1, 0.2), M('#E6CF9E', { flatShading: true }), 0, -8, 0, g); m.scale.set(2.5, 0.5, 1); } { const g = prop('coil of rope', ...at(9, -0.6)); mesh(new THREE.TorusGeometry(0.35, 0.08, 6, 14), M('#C9A66B'), 0, 0.08, 0, g).rotation.x = Math.PI / 2; }
    wilbur.position.set(8, 0, 7); wilbur.rotation.y = Math.PI / 2;
    update = (t, u, e) => { const x = mix(6, 20, u); fl.position.set(x, 2.4 + 0.4 * Math.sin(t * 1.7), 0); B.rotation.z = 0.06 * Math.sin(t * 2.1); spin(fl, t); walkPose(wilbur, t * 2.2); wilbur.position.x = 8 + t * 1.4;
      sweep.forEach((f) => f(t)); camera.position.set(mix(CAM.x - 2, CAM.x + 2, e), CAM.y, mix(CAM.z, CAM.z - 3, e)); camera.lookAt(mix(TGT.x - 2, TGT.x + 3, e), TGT.y, TGT.z); camera.fov = 56; camera.updateProjectionMatrix(); };
  }
  if (S === 'W02') { // on the rail, engine running, Wilbur steadying the right wing tip
    fl.position.set(-15, 0, 0); { const g = prop('anemometer stand', ...at(3.2, -0.75)); mesh(box(0.05, 1.5, 0.05), M('#8A6A44'), 0, 0.75, 0, g); const cups = new THREE.Group(); cups.position.y = 1.55; g.add(cups); for (let k = 0; k < 4; k++) { const c = mesh(new THREE.SphereGeometry(0.06, 8, 6, 0, 6.28, 0, 1.6), M('#B9BEC4', { metalness: 0.5, side: THREE.DoubleSide }), Math.cos(k * 1.57) * 0.2, 0, Math.sin(k * 1.57) * 0.2, cups); } atmo('anemometer spinning'); sweep.push((t) => (cups.rotation.y = t * 9)); }
    { const g = prop('sea-oat clump', ...at(3.2, 0.2)); for (let q = 0; q < 14; q++) { const c = mesh(new THREE.ConeGeometry(0.04, 0.8, 3), M('#A8A060'), (rnd() - 0.5) * 0.6, 0.4, (rnd() - 0.5) * 0.6, g); c.rotation.z = (rnd() - 0.5) * 0.6; } }
    { const g = prop('toolbox', ...at(4, 0.6)); mesh(box(0.6, 0.3, 0.3), M('#8C3A2E'), 0, 0.15, 0, g); mesh(box(0.4, 0.04, 0.04), M(PAL.charcoal), 0, 0.33, 0, g); }
    tripodCam(-6, 9, 3.6); wilbur.position.set(-15, 0, 6.6); wilbur.rotation.y = -Math.PI / 2;
    update = (t, u, e) => { spin(fl, t); B.position.y = 0.35 + 0.01 * Math.sin(t * 30); standPose(wilbur, t); wilbur.userData.arms[0].rotation.x = -1.5; wilbur.userData.hd.rotation.y = 0.5;
      sweep.forEach((f) => f(t)); camera.position.set(mix(CAM.x, CAM.x - 0.8, e), CAM.y, mix(CAM.z, CAM.z - 1.2, e)); camera.lookAt(TGT); camera.fov = 50; camera.updateProjectionMatrix(); };
  }
  if (S === 'W03') { // John T. Daniels at the camera as the Flyer leaves the rail
    const [dx, dz] = at(4.6, -0.62); const dan = folk({ top: '#2E4566', bottom: '#2E4566', hat: 'fedora', hatCol: '#2E4566', height: 1.8 }); dan.position.set(dx, 0, dz); dan.rotation.y = Math.atan2(TGT.x - dx, TGT.z - dz);
    { const ry = Math.atan2(TGT.x - dx, TGT.z - dz); tripodCam(dx + Math.sin(ry) * 0.6, dz + Math.cos(ry) * 0.6, ry); } wilbur.position.set(-6, 0, 6.6); wilbur.rotation.y = Math.PI / 2;
    update = (t, u, e) => { const x = mix(-6, 7, u); fl.position.set(x, Math.max(0, (x + 0.5) * 0.28), 0); B.rotation.z = Math.max(0, x) * 0.012; spin(fl, t);
      const wx = mix(-6, 3.5, sm(0, 0.8, u)); wilbur.position.x = wx; walkPose(wilbur, t * 3.2); wilbur.userData.arms[0].rotation.x = -1.2 * (1 - sm(0.5, 0.8, u));
      standPose(dan, t); dan.userData.arms.forEach((a) => (a.rotation.x = -1.1)); dan.userData.hd.rotation.y = 0.3 * sm(0.3, 0.9, u);
      sweep.forEach((f) => f(t)); camera.position.set(mix(CAM.x, CAM.x - 1.2, e), CAM.y, mix(CAM.z, CAM.z - 1.6, e)); camera.lookAt(TGT.x + 2 * e, TGT.y, TGT.z); camera.fov = 48; camera.updateProjectionMatrix(); };
  }
  if (S === 'W04') { // the fourth flight, 852 ft: Wilbur far out over the sand, distance stakes in the foreground
    fl.userData.pilot.userData.hd.rotation.z = 1.1; for (const [d, col, nm] of [[36.6, '#E08A2E', '120 ft stake'], [53.3, '#B65E48', '175 ft stake'], [61, '#2E4566', '200 ft stake']]) sweep.push(rag(d, 3 + d * 0.05, col, nm));
    sweep.push(rag(259.7, -8, PAL.signal, '852 ft stake')); rail();
    const kinds2 = ['driftwood log', 'scrub bush', 'stake', 'sea-oat clump']; for (let i = 0; i < 70; i++) { const x = 50 + rnd() * 90, z = i % 3 === 0 ? 0.5 + rnd() * 3.5 : pick([-1, 1]) > 0 ? 3 + rnd() * 10 : -14 - rnd() * 14; const k = kinds2[i % 4]; const g = prop(k, x, z, rnd() * 3);
      if (k === 'driftwood log') { const m = mesh(new THREE.CylinderGeometry(0.12, 0.16, 2.2, 7), M('#B8A88E'), 0, 0.12, 0, g); m.rotation.z = Math.PI / 2; } else if (k === 'scrub bush') { for (let q = 0; q < 4; q++) mesh(blob(0.4, 0, 0.3), M(pick(['#7F8A4A', '#8C9A5A', '#6E7A40'])), (rnd() - 0.5) * 0.7, 0.3, (rnd() - 0.5) * 0.7, g); }
      else if (k === 'stake') { mesh(box(0.06, 1.0, 0.06), M('#8A6A44'), 0, 0.5, 0, g); } else { for (let q = 0; q < 10; q++) { const c = mesh(new THREE.ConeGeometry(0.04, 0.8, 3), M('#A8A060'), (rnd() - 0.5) * 0.6, 0.4, (rnd() - 0.5) * 0.6, g); c.rotation.z = (rnd() - 0.5) * 0.6; } } } tripodCam(-4, 6.5, 1.4); wilbur.visible = false;
    update = (t, u, e) => { const x = mix(70, 100, u); fl.position.set(x, 3.0 + 0.6 * Math.sin(t * 1.3), -4); B.rotation.z = 0.08 * Math.sin(t * 1.9); B.rotation.x = 0.05 * Math.sin(t * 1.1); spin(fl, t);
      sweep.forEach((f) => f(t)); camera.position.set(x - 12 + 2 * e, 5.5, 8 - 1.5 * e); camera.lookAt(x + 6, 3.2, -4.5); camera.fov = 54; camera.updateProjectionMatrix(); };
  }
  if (S === 'W05') { // the gust: the parked Flyer tumbles end over end, men run for it
    fl.position.set(8, 0, -2); fl.userData.pilot.visible = false;
    const run1 = [folk({ top: '#3E434B', bottom: '#3E434B', hat: 'fedora', hatCol: '#2A2A2A' }), folk({ top: '#2E4566', bottom: '#2E4566' })]; run1[0].position.set(1, 0, 4); run1[1].position.set(0, 0, 3);
    const hat = prop('hat blowing away', 4, 3, 0, 1.6); mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.03, 10), M('#2A2A2A'), 0, 0, 0, hat); mesh(new THREE.CylinderGeometry(0.1, 0.11, 0.1, 10), M('#2A2A2A'), 0, 0.06, 0, hat); atmo('hat blowing away');
    { const g = prop('sea-oat clump', ...at(3, -0.6)); for (let k = 0; k < 14; k++) { const c = mesh(new THREE.ConeGeometry(0.04, 0.8, 3), M('#A8A060'), (rnd() - 0.5) * 0.6, 0.4, (rnd() - 0.5) * 0.6, g); c.rotation.z = (rnd() - 0.5) * 0.6; } }
    wilbur.position.set(2, 0, 5);
    update = (t, u, e) => { const g = sm(0.1, 0.85, u); B.position.set(0, mix(0.35, 2.55, g) + Math.sin(g * Math.PI) * 2.2, 0); B.rotation.z = -g * Math.PI; B.rotation.x = 0.15 * Math.sin(g * 6); fl.position.x = 8 + g * 7;
      [wilbur, ...run1].forEach((p, k) => { const s = 3.4 + k * 0.3; p.position.x = mix(2 - k, 9 - k, sm(0.1, 1, u)); p.rotation.y = Math.PI / 2 - 0.2; walkPose(p, t * s); p.userData.arms.forEach((a) => (a.rotation.x = -1.4)); });
      hat.position.set(4 + u * 14, 1.6 + Math.sin(t * 4) * 0.6 + u * 2, 3 - u * 3); hat.rotation.set(t * 5, t * 3, 0);
      sweep.forEach((f) => f(t)); camera.position.set(CAM.x + 0.25 * Math.sin(t * 0.9), CAM.y + 0.1 * Math.sin(t * 1.3), CAM.z); camera.lookAt(mix(TGT.x, TGT.x + 4, e), TGT.y, TGT.z); camera.fov = 52; camera.updateProjectionMatrix(); };
  }
}

// ---------------------------------------------------------------- W06: the museum hall today
if (S === 'W06') {
  scene.background = C('#E8E4DA'); scene.fog = new THREE.Fog(C('#E8E4DA'), 70, 220); hemi.intensity = 1.7; hemi.color.set('#FFF6EA'); hemi.groundColor.set('#A89A88'); sun.intensity = 1.6; sun.position.set(-6, 20, 8); fill.intensity = 0.5; renderer.toneMappingExposure = 1.0; vibrance(1.45);
  shadowBox(0, 0, 30, [-0.3, 1, 0.4]);
  const floorT = canvasTex(256, 256, (g) => { g.fillStyle = '#B8A88E'; g.fillRect(0, 0, 256, 256); for (let x = 0; x < 256; x += 64) for (let y = 0; y < 256; y += 64) { g.fillStyle = (x + y) % 128 ? '#C9B89A' : '#A8987E'; g.fillRect(x + 3, y + 3, 58, 58); g.fillStyle = 'rgba(60,50,40,0.35)'; g.fillRect(x + 8, y + 8, 48, 3); g.fillRect(x + 8, y + 8, 3, 48); } for (let i = 0; i < 900; i++) { g.fillStyle = i % 2 ? 'rgba(80,70,60,0.35)' : 'rgba(250,240,220,0.35)'; g.fillRect(rnd() * 256, rnd() * 256, 3, 3); } }); floorT.wrapS = floorT.wrapT = THREE.RepeatWrapping; floorT.repeat.set(40, 70);
  ground(floorT, 80, 140, 0, -22);
  const wallT = canvasTex(256, 256, (g) => { g.fillStyle = '#D8C4A0'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#B09A78'; for (let y = 0; y < 256; y += 32) g.fillRect(0, y, 256, 3); for (let x = 0; x < 256; x += 64) g.fillRect(x, 0, 3, 256); for (let i = 0; i < 6; i++) { g.fillStyle = pick(['#2E4566', '#8C3A2E', '#2A8C9A', '#A8703F']); const x = rnd() * 200, y = 60 + rnd() * 120; g.fillRect(x, y, 30 + rnd() * 20, 40 + rnd() * 20); g.fillStyle = '#F6F1E7'; g.fillRect(x + 4, y + 4, 22, 16); } for (let i = 0; i < 400; i++) { g.fillStyle = 'rgba(90,80,70,0.2)'; g.fillRect(rnd() * 256, rnd() * 256, 2, 2); } }); wallT.wrapS = wallT.wrapT = THREE.RepeatWrapping; wallT.repeat.set(10, 3);
  for (const [x, z, ry, w] of [[0, -62, 0, 60], [-18, -22, Math.PI / 2, 90], [18, -22, -Math.PI / 2, 90]]) { const m = mesh(new THREE.PlaneGeometry(w, 16), new THREE.MeshStandardMaterial({ map: wallT }), x, 8, z); m.rotation.y = ry; }
  { const sky = mesh(box(36, 0.2, 90), M('#BFD8F0', { emissive: C('#BFD8F0'), emissiveIntensity: 0.6 }), 0, 16, -22); sky.castShadow = false; for (let k = -4; k <= 4; k++) mesh(box(0.3, 0.4, 90), M('#8C847A'), k * 4, 15.8, -22); for (let k = 0; k < 12; k++) mesh(box(36, 0.4, 0.3), M('#8C847A'), 0, 15.8, 20 - k * 7); }
  const fl = flyer('the Wright Flyer on display', 'none'); hero(fl); fl.position.set(0, 4.2, -3); fl.rotation.y = 0.5; fl.userData.pilot.visible = true;
  for (const z of [-6, 6]) { const c = mesh(new THREE.CylinderGeometry(0.01, 0.01, 10, 3), M('#6E747C'), 0, 0, 0, fl); c.position.set(0, 7, z); }
  { const g = prop('display barrier', 0, 4.5); for (let k = -5; k <= 5; k++) { mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.9, 8), M('#B9BEC4', { metalness: 0.7 }), k * 1.4, 0.45, 0, g); } mesh(box(14, 0.05, 0.05), M('#B9BEC4', { metalness: 0.7 }), 0, 0.9, 0, g);
    mesh(box(1.4, 0.8, 0.06), new THREE.MeshStandardMaterial({ map: canvasTex(128, 80, (c) => { c.fillStyle = '#2E4566'; c.fillRect(0, 0, 128, 80); c.fillStyle = '#F6F1E7'; for (let l = 0; l < 6; l++) c.fillRect(10, 10 + l * 11, 60 + (l * 23) % 50, 4); }) }), 3, 0.7, 0.3, g).rotation.x = -0.5; }
  const panel = (x, z, ry, col) => { const g = prop('info panel', x, z, ry); mesh(box(2.2, 2.4, 0.1), new THREE.MeshStandardMaterial({ map: canvasTex(128, 140, (c) => { c.fillStyle = col; c.fillRect(0, 0, 128, 140); c.fillStyle = '#F6F1E7'; c.fillRect(10, 10, 108, 50); c.fillStyle = '#8C847A'; c.fillRect(16, 16, 96, 38); for (let l = 0; l < 8; l++) { c.fillStyle = '#F6F1E7'; c.fillRect(10, 70 + l * 8, 50 + (l * 31) % 58, 3); } }) }), 0, 1.6, 0, g); mesh(box(0.1, 0.4, 0.1), M(PAL.charcoal), 0, 0.2, 0, g); };
  panel(-9, -6, 0.6, '#2E4566'); panel(9, -8, -0.5, '#8C3A2E'); panel(-12, 2, 1.3, PAL.teal); panel(12, 0, -1.2, '#2E4566');
  { const g = prop('second aircraft overhead', 8, -10, -0.6, 9); mesh(new THREE.CylinderGeometry(0.6, 0.3, 8, 10), M('#B9BEC4', { metalness: 0.5 }), 0, 0, 0, g).rotation.x = Math.PI / 2; mesh(box(14, 0.15, 1.8), M('#B9BEC4', { metalness: 0.5 }), 0, 0, 0.5, g); mesh(box(4, 0.1, 1), M('#B9BEC4'), 0, 0, -3.5, g); }
  { const g = prop('third aircraft overhead', -9, -11, 0.4, 10.5); mesh(new THREE.CylinderGeometry(0.5, 0.4, 6, 10), M('#C9A26B'), 0, 0, 0, g).rotation.x = Math.PI / 2; mesh(box(12, 0.12, 1.6), M('#E8E4DA'), 0, 0, 0.6, g); }
  for (const [x, z] of [[-5, 9], [5, 9], [-14, -9], [14, -9]]) { const g = prop('bench', x, z, 0); mesh(box(2.2, 0.08, 0.6), M('#A8703F'), 0, 0.45, 0, g); for (const sx of [-0.9, 0.9]) mesh(box(0.08, 0.45, 0.5), M(PAL.charcoal), sx, 0.22, 0, g); }
  { const wt = canvasTex(256, 256, (g) => { g.fillStyle = '#8FBDE6'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 30; i++) { g.fillStyle = 'rgba(255,255,255,0.6)'; g.beginPath(); g.ellipse(rnd() * 256, rnd() * 160, 20 + rnd() * 30, 8 + rnd() * 10, 0, 0, 7); g.fill(); } g.fillStyle = '#7A8A6A'; g.fillRect(0, 200, 256, 56); g.fillStyle = '#4A4E54'; for (let x = 0; x < 256; x += 32) g.fillRect(x, 0, 5, 256); for (let y = 0; y < 256; y += 64) g.fillRect(0, y, 256, 5); }); wt.wrapS = THREE.RepeatWrapping; wt.repeat.set(4, 1); mesh(new THREE.PlaneGeometry(36, 15), new THREE.MeshBasicMaterial({ map: wt }), 0, 8, -61.8); }
  for (const [x, z, y, ry, col, nm] of [[-6, -38, 8, 0.3, '#B65E48', 'far biplane'], [7, -48, 10, -0.5, '#B9BEC4', 'far airliner nose'], [0, -56, 6, 0.1, '#F2B53A', 'far rocket'], [-12, -50, 3, 0.8, '#2E4566', 'far capsule'], [12, -36, 2, -0.4, '#8C3A2E', 'far display case']]) { const g = prop(nm, x, z, ry, y); if (nm === 'far rocket') { mesh(new THREE.CylinderGeometry(1.2, 1.2, 12, 12), M('#F6F1E7'), 0, 0, 0, g); mesh(new THREE.ConeGeometry(1.2, 3, 12), M(col), 0, 7.5, 0, g); } else if (nm.includes('capsule') || nm.includes('case')) mesh(box(3, 3, 3), M(col), 0, 1.5, 0, g); else { mesh(new THREE.CylinderGeometry(0.8, 0.6, 9, 10), M(col), 0, 0, 0, g).rotation.x = Math.PI / 2; mesh(box(12, 0.2, 1.8), M(col), 0, 0, 0.5, g); } }
  for (let k = 0; k < 4; k++) { const g = prop('hanging banner', -14 + k * 9.3, -61, 0, 9); mesh(box(2, 5, 0.05), M([PAL.teal, '#B65E48', PAL.golden, '#2E4566'][k]), 0, 0, 0, g); }
  const CAM = V(3.5, 1.5, 14), TGT = V(-0.5, 4.4, -3);
  const vis = []; const lanes = [[-12, 7, 12, 7], [-12, 11.2, 12, 11.2], [-14, -14, 14, -14], [-14, -30, 14, -30]]; sweep.push(crowd(lanes, 3, 'visitors walking'));
  const fam = idlers([[1.2, 6.4, Math.PI], [2.1, 6.6, Math.PI - 0.2], [-2.5, 6.3, Math.PI + 0.2], [-4.5, 5.6, Math.PI + 0.4], [5.5, 5.8, Math.PI - 0.5]]); sweep.push(fam.upd);
  const kid = folk({ height: 1.1, top: PAL.golden, bottom: PAL.navy }); kid.position.set(1.7, 0, 6.1); kid.rotation.y = Math.PI; atmo('a child pointing');
  for (let i = 0; i < 3; i++) { const sh = mesh(box(1.6, 18, 1.6), new THREE.MeshBasicMaterial({ color: C('#FFF6DC'), transparent: true, opacity: 0.08, depthWrite: false }), -6 + i * 6, 8, -4 + i); sh.rotation.z = 0.35; sh.castShadow = false; } atmo('light shafts');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(kid, t); kid.userData.arms[1].rotation.x = -2.6; spin(fl, 0);
    camera.position.set(CAM.x, mix(CAM.y, CAM.y + 0.4, e), mix(CAM.z, CAM.z - 1.5, e)); camera.lookAt(TGT.x, mix(TGT.y - 0.8, TGT.y + 0.3, e), TGT.z); camera.fov = 50; camera.updateProjectionMatrix(); };
}

run(update);
