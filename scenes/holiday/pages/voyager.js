// Rutan Voyager: "Around the World Without Landing". On This Day Short for 23 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the aircraft, airfield, cabin, museum and people are stylised.
// Facts (Wikipedia "Rutan Voyager", read 7 Dec 2026): designed by Burt Rutan; flown by Dick Rutan and Jeana Yeager; took off on 14 December 1986 from
//   Edwards Air Force Base's 15,000 ft runway, where the heavy wingtips scraped the runway and the winglets broke off; landed at Edwards on
//   23 December 1986 after 9 days, 3 minutes and 44 seconds; 40,212 km (24,986 mi), the first non-stop, non-refuelled flight around the world;
//   two engines, front and rear, the rear meant to run the whole way; extremely cramped quarters; 106 lb (48 kg) of fuel left, about 1.5% of the
//   fuel at takeoff; now at the National Air and Space Museum.
// Colour meaning: Voyager white = the aircraft; fuel red = the gauges; desert tan = Edwards; ocean blue = the long middle of the flight.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// V01 hook, CLOSE (+4 deg, 42 deg FOV, slow push). Location: the Voyager cockpit, 23 Dec 1986, near the end.
//   Hero: the fuel gauges reading almost empty. Midground: the control column, switches, a chart on a clipboard, the windscreen with the canard.
//   Background: sky and clouds through the windscreen. Atmosphere: needles flickering, cloud shadows passing, the airframe trembling.
// V02 takeoff, WIDE (+10 deg, 56 deg FOV, slow pan). Location: Edwards Air Force Base runway, California, 14 Dec 1986.
//   Foreground: runway edge lights, a windsock. Hero: the heavy Voyager rolling with its wingtips dragging. Midground: chase planes, fire trucks,
//   hangars, spectators, cars. Background: the dry lake bed, mountains, sky. Atmosphere: dust from the wingtips, sparks, people walking.
// V03 the long way round, MEDIUM (+6 deg, 50 deg FOV, slow orbit). Location: over the Pacific, December 1986.
//   Hero: Voyager in cruise, long wings flexed upward. Midground: cloud towers, a rain squall. Background: the ocean, the horizon, the sun.
//   Atmosphere: propeller spinning, clouds drifting, wing flexing.
// V04 nine days in a phone box, CLOSE (+2 deg, 40 deg FOV, slow push). Location: inside the cabin.
//   Hero: the two pilots, one flying, one lying in the narrow bunk. Midground: the instrument panel, water bottles, maps, a headset.
//   Background: the windscreen and sky. Atmosphere: needles moving, the light shifting, maps fluttering.
// V05 the landing, WIDE (+12 deg, 54 deg FOV, slow push). Location: Edwards, 23 Dec 1986.
//   Foreground: a crowd barrier, a camera tripod. Hero: Voyager touching down. Midground: crowds, chase planes, press vans, fire trucks.
//   Background: hangars, mountains, sky. Atmosphere: crowd waving, flags, dust.
// V06 today, MEDIUM (+10 deg, 50 deg FOV, slow tilt). Location: a museum hall, today.
//   Foreground: a display rail and placard. Hero: Voyager hanging from the ceiling. Midground: other aircraft, visitors, benches, info panels.
//   Background: the hall windows, banners. Atmosphere: visitors walking, light shafts, a child pointing.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, sitPose, walkPose, prop, run, hero, atmo } from './wbt_kit.js';
import { richSky, aim, wideLight, contrast, ground, crows, pickup, lightTower, generator, bowser } from './wbt_common.js';
import { shadowBox, folk, crowd, idlers, pick, puffs, vibrance, hills, flag } from './wbt_hol.js';
import { tex, planks, tiles, paneled, dust } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { V01: 'close', V02: 'wide', V03: 'medium', V04: 'close', V05: 'wide', V06: 'medium' }[S] || 'medium';
let update = () => {};
const sweep = [];
camera.near = (S === 'V01' || S === 'V04') ? 0.02 : 0.5; camera.far = 4000; camera.updateProjectionMatrix();

// ---------------------------------------------------------------- the Voyager: long thin wing, two booms, canard, pod with front and rear props (span ~34 m)
function voyager(name, flex = 0.12, s = 1) { const g = prop(name, 0, 0); const k = new THREE.Group(); k.scale.setScalar(s); g.add(k);
  const skin = new THREE.MeshStandardMaterial({ map: tex(128, 32, (c) => { c.fillStyle = '#F6F4EE'; c.fillRect(0, 0, 128, 32); c.fillStyle = 'rgba(0,0,0,0.12)'; for (let x = 0; x < 128; x += 16) c.fillRect(x, 0, 1, 32); c.fillStyle = 'rgba(120,130,150,0.25)'; c.fillRect(0, 26, 128, 6); }, [4, 1]) });
  const wing = new THREE.Group(); k.add(wing); const segs = 12;
  for (const sd of [-1, 1]) for (let i = 0; i < segs; i++) { const x0 = 1.0 + i * 1.33; const y0 = flex * (x0 / 17) ** 2 * 17 * 0.25; const seg = mesh(box(1.36, 0.2, 1.45 - i * 0.05), skin, sd * (x0 + 0.66), y0, -0.2, wing); seg.rotation.z = sd * flex * 0.5 * (x0 / 17); }
  for (const sd of [-1, 1]) { mesh(box(0.04, 0.5, 0.5), skin, sd * 17.0, flex * 4.2 + 0.25, -0.2, wing); }
  const pod = mesh(new THREE.CapsuleGeometry(0.55, 3.4, 8, 16), skin, 0, 0.1, 0.4, k); pod.rotation.x = Math.PI / 2;
  mesh(new THREE.SphereGeometry(0.42, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), M('#2E4566', { roughness: 0.2 }), 0, 0.45, 1.3, k).scale.set(0.9, 0.5, 1.2);
  for (const sd of [-1, 1]) { const b = mesh(new THREE.CapsuleGeometry(0.35, 7.5, 6, 12), skin, sd * 3.4, 0.0, 0.6, k); b.rotation.x = Math.PI / 2; const fin = mesh(box(0.06, 1.3, 0.9), skin, sd * 3.4, 0.6, -3.2, k); fin.rotation.x = -0.3; mesh(box(0.1, 0.35, 0.3), M('#B8322A'), sd * 3.4, 1.0, -3.4, k); }
  const can = mesh(box(7.6, 0.1, 0.7), skin, 0, 0.05, 4.4, k);
  const props = []; for (const [z, nm] of [[2.6, 'front'], [-1.9, 'rear']]) { const p = new THREE.Group(); p.position.set(0, 0.1, z); k.add(p); for (let q = 0; q < 2; q++) { const bl = mesh(box(1.7, 0.12, 0.04), M('#3B3F45'), 0, 0, 0, p); bl.rotation.z = q * Math.PI / 2; } mesh(new THREE.ConeGeometry(0.16, 0.3, 10), M('#B8322A'), 0, 0, z > 0 ? 0.1 : -0.1, p).rotation.x = z > 0 ? Math.PI / 2 : -Math.PI / 2; props.push(p); }
  mesh(box(0.08, 0.6, 0.08), M('#3B3F45'), 0, -0.6, 1.4, k); for (const sd of [-1, 1]) mesh(box(0.08, 0.5, 0.08), M('#3B3F45'), sd * 0.4, -0.55, -0.4, k);
  g.userData.props = props; g.userData.wing = wing; return g; }

// ---------------------------------------------------------------- Edwards: dry lake bed, runway, hangars (V02, V05)
function edwards(CAM, TGT) { richSky(['#3A82CC', '#5A9ADC', '#8CBDE6', '#D6E6F0'], 900); scene.fog = new THREE.Fog(C('#E2E8EC'), 300, 2400); wideLight(); hemi.intensity = 1.2; renderer.toneMappingExposure = 0.95; contrast(0.5); vibrance(1.2);
  const at = aim(CAM, TGT); shadowBox(0, 0, 80, [0.5, 1, 0.6]);
  ground(tex(512, 512, (g) => { g.fillStyle = '#D8C4A0'; g.fillRect(0, 0, 512, 512); g.strokeStyle = 'rgba(140,110,80,0.55)'; g.lineWidth = 2; for (let i = 0; i < 140; i++) { let x = rnd() * 512, y = rnd() * 512; g.beginPath(); g.moveTo(x, y); for (let q = 0; q < 5; q++) { x += (rnd() - 0.5) * 60; y += (rnd() - 0.5) * 60; g.lineTo(x, y); } g.stroke(); } for (let i = 0; i < 14000; i++) { g.fillStyle = pick(['rgba(120,100,70,0.5)', 'rgba(250,240,220,0.55)', 'rgba(160,120,80,0.45)']); g.fillRect(rnd() * 512, rnd() * 512, 2 + rnd() * 3, 2 + rnd() * 2); } for (let i = 0; i < 260; i++) { g.fillStyle = pick(['#8A7A4E', '#9A8A5A', '#7A6A48']); const x = rnd() * 512, y = rnd() * 512; for (let q = 0; q < 6; q++) g.fillRect(x + (rnd() - 0.5) * 8, y + (rnd() - 0.5) * 6, 2, 3); } }, [160, 160]), 3000, 3000);
  const rw = mesh(new THREE.PlaneGeometry(60, 4600), new THREE.MeshStandardMaterial({ map: tex(128, 512, (g) => { g.fillStyle = '#6E6E70'; g.fillRect(0, 0, 128, 512); for (let i = 0; i < 9000; i++) { g.fillStyle = pick(['rgba(0,0,0,0.35)', 'rgba(255,255,255,0.28)', 'rgba(90,80,70,0.3)']); g.fillRect(rnd() * 128, rnd() * 512, 1 + rnd() * 2, 1 + rnd() * 3); } g.strokeStyle = 'rgba(20,20,20,0.35)'; g.lineWidth = 3; for (let i = 0; i < 16; i++) { const x = 30 + rnd() * 68, y = rnd() * 512; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (rnd() - 0.5) * 8, y + 60 + rnd() * 80); g.stroke(); } g.fillStyle = '#F6F4EE'; for (let y = 0; y < 512; y += 64) g.fillRect(62, y, 4, 36); g.fillRect(2, 0, 3, 512); g.fillRect(123, 0, 3, 512); }, [1, 40]) }), 0, 0.06, -1500); rw.rotation.x = -Math.PI / 2; rw.castShadow = false;
  for (let k = 0; k < 40; k++) for (const sx of [-31, 31]) mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.4, 6), E(k % 2 ? '#FFF1C8' : '#7DBA4E', 0.4), sx, 0.2, 40 - k * 60);
  const hangar = (nm, x, z, col) => { const g = prop(nm, x, z, 0); const h = mesh(new THREE.CylinderGeometry(14, 14, 40, 16, 1, false, 0, Math.PI), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = col; c.fillRect(0, 0, 64, 64); c.fillStyle = 'rgba(0,0,0,0.2)'; for (let k = 0; k < 64; k += 4) c.fillRect(k, 0, 1, 64); }, [8, 4]) }), 0, 0, 0, g); h.rotation.z = Math.PI / 2; h.rotation.y = Math.PI / 2; mesh(box(26, 12, 0.5), M('#5A6A70'), 0, 6, 20.2, g); return g; };
  hangar('hangar', 120, -60, '#C9C3B8'); hangar('second hangar', 160, -110, '#B9BEC4'); hangar('third hangar', 200, -160, '#C9C3B8');
  { const g = prop('control tower', 90, 30, 0); mesh(box(6, 24, 6), M('#E8E4DA'), 0, 12, 0, g); mesh(box(9, 4, 9), M('#3A4A5A'), 0, 26, 0, g); mesh(box(10, 0.6, 10), M('#B8322A'), 0, 28.3, 0, g); }
  hills(0, -1800, 700, 10, ['#A8907A', '#9A8A7A', '#B8A088'], 'desert mountains');
  { const [x, z] = at(1200, 0.4); const g = prop('far mesa', x, z, 0); const m = mesh(blob(120, 1, 0.12), M('#9A7E68', { flatShading: true }), 0, -20, 0, g); m.scale.set(2, 0.5, 1); m.castShadow = false; }
  { const n = 700; const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ color: C('#7A7A4A'), flatShading: true }), n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(); let k = 0;
    for (let i = 0; i < 4000 && k < n; i++) { const d = mix(90, 900, rnd() ** 0.7), [x, z] = at(d, (rnd() * 2 - 1) * 1.3); if (Math.abs(x) < 36) continue; const r = 0.6 + rnd() * 1.6; sc.set(r * 1.4, r * 0.6, r); m4.compose(V(x, r * 0.2, z), q, sc); im.setMatrixAt(k, m4); im.setColorAt(k++, C(pick(['#7A7A4A', '#8A8050', '#6A6E48', '#A08A60']))); }
    im.count = k; im.castShadow = false; world.add(im); }
  puffs(at, CAM.y, 0, 26, 600, 2000, 4, 40); return at; }
function chase(name, x, z, ry, y = 0, col = '#B8322A') { const g = prop(name, x, z, ry, y); mesh(new THREE.CapsuleGeometry(0.6, 6, 6, 12), M('#E8E4DA'), 0, 1.4, 0, g).rotation.x = Math.PI / 2; mesh(box(9, 0.15, 1.6), M(col), 0, 1.2, 0.4, g); mesh(box(3, 0.1, 0.9), M(col), 0, 1.5, -3, g); mesh(box(0.1, 1.4, 1.0), M(col), 0, 2.1, -3.2, g); mesh(new THREE.SphereGeometry(0.5, 10, 8), M('#3A4A5A'), 0, 1.9, 1.4, g).scale.set(0.8, 0.6, 1.4); return g; }
function truck(name, x, z, ry, col) { const g = prop(name, x, z, ry); mesh(box(2.4, 2.2, 7), M(col), 0, 1.6, 0, g); mesh(box(2.3, 1.2, 2), M('#3A4A5A'), 0, 2.4, 2.6, g); for (const [a, b] of [[-1.1, -2.4], [1.1, -2.4], [-1.1, 2.4], [1.1, 2.4]]) mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.35, 10), M('#1E2228'), a, 0.5, b, g).rotation.z = Math.PI / 2; return g; }

function tent(name, x, z, ry, col) { const g = prop(name, x, z, ry); mesh(box(6, 0.1, 4), M('#F6F1E7'), 0, 3, 0, g); const r = mesh(new THREE.ConeGeometry(4.2, 1.6, 4), M(col), 0, 3.85, 0, g); r.rotation.y = Math.PI / 4; r.scale.set(1, 1, 0.7);
  for (const [a, b] of [[-2.9, -1.9], [2.9, -1.9], [-2.9, 1.9], [2.9, 1.9]]) mesh(box(0.1, 3, 0.1), M('#C9C3B8'), a, 1.5, b, g); mesh(box(2.4, 0.9, 0.8), M('#2E4566'), 0, 0.45, 0, g); return g; }
// midground dressing for the airfield: big readable items placed along the view, off the runway and clear of the hangars and tower
function airMid(at, n, d0, d1, fs = 0.8) { const kit = [(x, z, r) => chase('parked aircraft', x, z, r, 0, '#2E4566'), (x, z, r) => truck('fuel truck', x, z, r, '#F2D23A'), (x, z, r) => tent('press tent', x, z, r, '#B8322A'),
    (x, z, r) => pickup(x, z, r, '#E8E4DA', 'crew pickup'), (x, z, r) => lightTower(x, z), (x, z, r) => chase('parked trainer jet', x, z, r, 0, '#F6F1E7'), (x, z, r) => tent('crew tent', x, z, r, '#2A8C9A'), (x, z, r) => bowser(x, z, r), (x, z, r) => truck('ambulance', x, z, r, '#F6F1E7'), (x, z, r) => generator(x, z, r)];
  const keep = [[120, -60, 32], [160, -110, 32], [200, -160, 32], [90, 30, 12]]; const got = []; let i = 0, tries = 0;
  while (got.length < n && tries++ < 600) { const d = mix(d0, d1, rnd()), f = (rnd() * 2 - 1) * fs; const [x, z] = at(d, f);
    if (Math.abs(x) < 40 || keep.some(([a, b, r]) => Math.hypot(a - x, b - z) < r) || got.some(([a, b]) => Math.hypot(a - x, b - z) < 14)) continue; got.push([x, z]); kit[i++ % kit.length](x, z, rnd() * 6); } }

if (S === 'V02' || S === 'V05') {
  const land = S === 'V05';
  const CAM = land ? V(75, 22, -20) : V(-62, 14, 4), TGT = land ? V(0, 3, -45) : V(0, 1.5, -22); const at = edwards(CAM, TGT); const at2 = aim(CAM, land ? V(0, 4, -54) : V(0, 2.5, -28)); airMid(at2, 12, land ? 125 : 105, land ? 240 : 150, 0.85);
  for (const [nm, d, f, w, h, col] of [['distant hangar row', 340, -0.5, 60, 14, '#C9C3B8'], ['radar dish', 420, 0.35, 8, 18, '#F6F1E7'], ['water tower', 380, 0.7, 6, 26, '#B8322A'], ['distant fuel tanks', 460, -0.1, 30, 10, '#E8E4DA'], ['far hangar', 520, 0.2, 40, 16, '#B9BEC4'], ['far control building', 300, 0.05, 20, 8, '#D8C4A0']]) {
    const [x, z] = at2(d, f); if (Math.abs(x) < 40) continue; const g = prop(nm, x, z, rnd()); mesh(box(w, h, w * 0.5), M(col), 0, h / 2, 0, g); mesh(box(w * 1.02, h * 0.08, w * 0.52), M('#3A4A5A'), 0, h * 0.9, 0, g); } if (land) renderer.toneMappingExposure = 0.84;
  const vg = voyager('Voyager', land ? 0.12 : -0.08, 1); hero(vg); vg.position.set(0, 1.3, land ? -40 : -20); vg.rotation.y = land ? Math.PI : 0;
  chase(land ? 'chase plane landing behind' : 'chase plane on the taxiway', land ? 12 : -45, land ? -160 : -60, land ? Math.PI : 0.3, land ? 30 : 0, '#B8322A');
  chase('second chase plane', 48, -90, 1.2, 0, '#2E4566');
  { const [x, z] = land ? [-40, 10] : at(24, -0.85); truck('fire truck', x, z, 0.4, '#B8322A'); } truck('second fire truck', land ? 90 : 44, land ? -30 : -10, -0.3, '#F2D23A'); truck(land ? 'press van' : 'support van', land ? 66 : 52, land ? 14 : 30, 0.8, '#F6F1E7');
  for (let k = 0; k < 6; k++) { const g = prop('parked car', land ? 96 + k * 5 : 60 + k * 5, land ? 40 + (k % 2) * 4 : 50 + (k % 2) * 4, 0.3); mesh(box(4.6, 1.3, 1.9), M(pick(['#B65E48', '#2E4566', '#E8E4DA', '#2F7A4A', '#F2B53A'])), 0, 0.8, 0, g); }
  const spec = land ? [[...at(31, -0.95), ...at(31, -0.3)], [...at(33, -0.9), ...at(34, -0.2)], [...at(41, 0.3), ...at(41, 0.9)]] : [[...at(26, 0.3), ...at(26, 0.95)], [...at(28, 0.95), ...at(28, 0.35)]];
  sweep.push(crowd(spec, land ? 5 : 3, land ? 'crowd moving' : 'spectators walking'));
  const still = []; for (let k = 0; k < (land ? 20 : 14); k++) { if (land) { const [x, z] = at(36 + Math.floor(k / 8) * 2.4, 0.28 + (k % 8) * 0.09 + (Math.floor(k / 8) % 2) * 0.04); still.push([x, z, -2.0 + rnd() * 0.6]); } else { const [x, z] = at(23 + Math.floor(k / 7) * 1.8, 0.4 + (k % 7) * 0.08); still.push([x, z, 2.4]); } } const crowdS = idlers(still); sweep.push(crowdS.upd); atmo(land ? 'crowd waving' : 'spectators watching');
  { const [x, z] = at(land ? 28 : 18, land ? 0.55 : -0.5); const g = prop(land ? 'crowd barrier' : 'runway edge light', x, z, 0.4); if (land) { for (let k = 0; k < 6; k++) mesh(box(0.06, 1.1, 0.06), M('#C9C3B8'), k * 1.2, 0.55, 0, g); mesh(box(6.2, 0.08, 0.06), M('#B8322A'), 3, 1.0, 0, g); mesh(box(6.2, 0.08, 0.06), M('#F6F1E7'), 3, 0.6, 0, g); } else { mesh(new THREE.CylinderGeometry(0.15, 0.2, 0.6, 8), M('#F2D23A'), 0, 0.3, 0, g); mesh(new THREE.SphereGeometry(0.18, 8, 6), E('#FFF1C8', 1), 0, 0.7, 0, g); } }
  { const [x, z] = at(land ? 26 : 20, land ? -0.6 : 0.6); const g = prop(land ? 'camera tripod' : 'windsock', x, z, 0); if (land) { for (let q = 0; q < 3; q++) { const l = mesh(box(0.04, 1.5, 0.04), M('#1E2228'), Math.cos(q * 2.1) * 0.25, 0.7, Math.sin(q * 2.1) * 0.25, g); l.rotation.z = Math.cos(q * 2.1) * 0.2; } mesh(box(0.5, 0.35, 0.3), M('#1E2228'), 0, 1.55, 0, g); } else { mesh(new THREE.CylinderGeometry(0.06, 0.06, 5, 6), M('#C9C3B8'), 0, 2.5, 0, g); const sock = mesh(new THREE.CylinderGeometry(0.45, 0.2, 2.2, 10, 1, true), M('#F28A2E', { side: THREE.DoubleSide }), 1.1, 4.9, 0, g); sock.rotation.z = Math.PI / 2 - 0.15; g.userData.sock = sock; atmo('windsock flapping'); sweep.push((t) => (sock.rotation.x = 0.1 * Math.sin(t * 3))); } }
  if (!land) { const [a, b] = at(27, -0.45); const g = prop('tow tractor', a, b, 0.8); mesh(box(1.8, 1.0, 2.6), M('#F2D23A'), 0, 0.8, 0, g); mesh(box(1.2, 0.8, 0.9), M('#3A4A5A'), 0, 1.6, -0.6, g); const [c, d] = at(30, -0.8); const h = prop('tool cart', c, d, 0.2); mesh(box(1.2, 0.9, 0.7), M('#B8322A'), 0, 0.6, 0, h); mesh(box(1.3, 0.06, 0.8), M('#3B3F45'), 0, 1.08, 0, h); }
  sweep.push(flag(56, 40, 0, 8, ['#B8322A', '#F6F1E7', '#2E4566'], 'flags'));
  const dustP = []; for (let i = 0; i < 30; i++) { const d = mesh(blob(0.8, 1, 0.3), M('#E8DCC0', { transparent: true, opacity: 0.5 }), 0, 0, 0); d.castShadow = false; dustP.push(d); } atmo(land ? 'dust behind the wheels' : 'dust from the wingtips');
  const sparks = []; if (!land) { for (let i = 0; i < 24; i++) { const s = mesh(new THREE.SphereGeometry(0.06, 4, 3), E('#FFC860', 2), 0, 0, 0); s.castShadow = false; sparks.push(s); } atmo('sparks'); }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); vg.userData.props.forEach((p, k) => (p.rotation.z = t * (30 + k * 3)));
    if (land) { const z = -40 - t * 4; vg.position.set(0, mix(4.5, 1.3, sm(0, 3.5, t)), z); vg.rotation.x = mix(-0.06, 0, sm(0, 3.5, t)); } else vg.position.z = -20 - t * 2.2;
    dustP.forEach((d, k) => { const p = (t * 0.5 + k / 30) % 1; const sd = k % 2 ? 1 : -1; d.position.set(land ? sd * 1.2 : sd * 16.6, 0.3 + p * 1.5, vg.position.z + (land ? 2 : 1) + p * 6); d.scale.setScalar(0.4 + p * 2); d.material.opacity = 0.5 * (1 - p) * (land ? sm(3.2, 3.8, t) : 1); });
    sparks.forEach((s, k) => { const p = (t * 1.5 + k / 24) % 1; const sd = k % 2 ? 1 : -1; s.position.set(sd * (16.8 + p * 0.6), 0.1 + p * 0.4 * Math.sin(k), vg.position.z + 0.5 + p * 3); });
    camera.position.set(mix(CAM.x, CAM.x + (land ? -6 : 4), e), CAM.y, mix(CAM.z, CAM.z - 6, e)); camera.lookAt(TGT.x, TGT.y, mix(TGT.z, vg.position.z, 0.6)); camera.fov = land ? 54 : 56; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- V03: over the Pacific
if (S === 'V03') {
  richSky(['#1E5FB0', '#3A80CC', '#6AA6DC', '#B4D4EC'], 1500); scene.fog = new THREE.Fog(C('#B4D4EC'), 1500, 6000); camera.far = 7000; wideLight(); hemi.intensity = 1.0; renderer.toneMappingExposure = 0.8; contrast(0.7); vibrance(1.25);
  const sea = mesh(new THREE.PlaneGeometry(14000, 14000), new THREE.MeshStandardMaterial({ map: tex(256, 256, (g) => { g.fillStyle = '#1E5E8A'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 1500; i++) { g.fillStyle = pick(['rgba(255,255,255,0.45)', 'rgba(10,40,70,0.45)', 'rgba(90,170,210,0.45)']); g.fillRect(rnd() * 256, rnd() * 256, 4 + rnd() * 10, 2); } }, [400, 400]), roughness: 0.3 }), 0, -420, 0); sea.rotation.x = -Math.PI / 2; sea.castShadow = false;
  const vg = voyager('Voyager in cruise', 0.32, 1); hero(vg);
  const CAM = V(Math.sin(D(135)) * 34, 9, Math.cos(D(135)) * 34); const at = aim(CAM, V(0, 0, 0));
  const shade = ['#FFFFFF', '#F6F1E7', '#E8EEF4'];
  const cloud = (nm, d, f, y, sz, col) => { const [x, z] = at(d, f); const g = prop(nm, x, z, 0, y); for (let k = 0; k < 9; k++) { const b = mesh(blob(sz * (0.5 + rnd() * 0.5), 1, 0.25), M(col || pick(shade), { flatShading: true, emissive: C(col ? '#3A4048' : '#A8B8C8'), emissiveIntensity: 0.35 }), (rnd() - 0.5) * sz * 2.2, (rnd() - 0.2) * sz * 1.2 + k * sz * 0.1, (rnd() - 0.5) * sz * 1.4, g); b.castShadow = false; } return g; };
  const cl = [];
  // midground: cloud towers and puffs 45-95 m out, around and below the aircraft
  for (const [nm, d, f, y, sz] of [['cloud tower', 60, -0.8, -16, 4.5], ['second cloud tower', 85, 0.75, -24, 6], ['cloud puff below', 50, 0.55, -26, 3], ['cloud puff above', 70, -0.3, 22, 3], ['near cloud', 45, 0.7, 4, 2.2], ['low cloud bank', 95, -0.6, -40, 7], ['cloud wisp', 55, -0.65, 18, 2.4]]) cl.push(cloud(nm, d, f, y, sz));
  cloud('wisp close by', 18, 0.3, -4.5, 0.9);
  // background: big cumulus lines, a rain squall, the sun
  for (const [nm, d, f, y, sz] of [['far cloud line', 400, -0.7, -60, 20], ['distant cloud tower', 700, 0.6, -70, 40], ['far cumulus', 1100, -0.3, -140, 55], ['horizon clouds', 1800, 0.4, -230, 80], ['second horizon clouds', 1600, -0.8, -220, 70]]) cloud(nm, d, f, y, sz);
  { const [x, z] = at(900, -0.75); const g = prop('rain squall', x, z, 0, -420); for (let k = 0; k < 20; k++) { const r = mesh(box(3, 300, 3), M('#7C8A98', { transparent: true, opacity: 0.3 }), (rnd() - 0.5) * 160, 150, (rnd() - 0.5) * 60, g); r.castShadow = false; } cloud('squall cloud', 900, -0.75, -130, 40, '#8C96A2'); }
  { const [x, z] = at(3000, -0.45); const g = prop('the sun', x, z, 0, 420); mesh(new THREE.SphereGeometry(90, 16, 12), E('#FFF1C8', 1.4), 0, 0, 0, g); }
  atmo('propeller spinning'); atmo('clouds drifting'); atmo('wing flexing');
  cl.forEach((c) => (c.userData.x0 = c.position.x));
  update = (t, u, e) => { vg.userData.props.forEach((p) => (p.rotation.z = t * 30)); vg.userData.wing.rotation.z = 0.01 * Math.sin(t * 0.9); vg.position.y = 0.3 * Math.sin(t * 0.5); cl.forEach((c) => (c.position.x = c.userData.x0 - t * 1.5));
    const a = D(mix(139, 131, e)); camera.position.set(Math.sin(a) * 34, 9, Math.cos(a) * 34); camera.lookAt(0, 0.5, 0); camera.fov = 50; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- the cabin (V01, V04)
if (S === 'V01' || S === 'V04') {
  richSky(['#2A72C2', '#4A90DA', '#7FB6E6', '#C4DEF0'], 900); scene.fog = new THREE.Fog(C('#CFE2EE'), 300, 2000); hemi.intensity = 2.3; hemi.color.set('#FFF6E8'); hemi.groundColor.set('#A89478'); sun.intensity = 1.8; sun.position.set(4, 6, 3); fill.intensity = 0.8; renderer.toneMappingExposure = S === 'V04' ? 1.2 : 1.55; vibrance(S === 'V04' ? 1.18 : 1.45);
  const cab = new THREE.Group(); world.add(cab);
  const shell = mesh((S === 'V04' ? new THREE.CylinderGeometry(0.62, 0.62, 3.6, 18, 1, true, Math.PI + 0.6, Math.PI * 1.5 - 1.55) : new THREE.CylinderGeometry(0.62, 0.62, 3.6, 18, 1, true)), new THREE.MeshStandardMaterial({ map: tex(128, 64, (c) => { c.fillStyle = '#E2CFA8'; c.fillRect(0, 0, 128, 64); c.fillStyle = 'rgba(120,80,40,0.3)'; for (let x = 0; x < 128; x += 16) c.fillRect(x, 0, 2, 64); for (let y = 0; y < 64; y += 16) c.fillRect(0, y, 128, 2); c.fillStyle = 'rgba(255,255,255,0.3)'; for (let x = 6; x < 128; x += 16) for (let y = 6; y < 64; y += 16) c.fillRect(x, y, 2, 2); }, [4, 3]), side: THREE.DoubleSide, emissive: C('#3A2A18'), emissiveIntensity: 0.35 }), 0, 0.62, -0.6, cab); shell.rotation.x = Math.PI / 2;
  const fl = mesh(box(1.0, 0.04, 3.6), new THREE.MeshStandardMaterial({ map: tiles('#8C6A4A', '#7A5A3E', [4, 12]) }), 0, 0.08, -0.6, cab);
  const ws = mesh(new THREE.SphereGeometry(0.6, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), M('#BFE0F4', { transparent: true, opacity: 0.15 }), 0, 0.75, 1.15, cab); ws.rotation.x = Math.PI / 2; ws.scale.set(1, 1, 0.7);
  const panel = prop('instrument panel', 0, 0.95, 0, 0.72); mesh(box(0.95, 0.04, 0.14), new THREE.MeshStandardMaterial({ map: canvasTex(128, 32, (c) => { c.fillStyle = '#4A3A30'; c.fillRect(0, 0, 128, 32); c.fillStyle = 'rgba(255,230,200,0.35)'; for (let x = 0; x < 128; x += 6) c.fillRect(x, 0, 1, 32); for (let y = 2; y < 32; y += 6) c.fillRect(0, y, 128, 1); c.fillStyle = 'rgba(0,0,0,0.3)'; for (let i = 0; i < 300; i++) c.fillRect(rnd() * 128, rnd() * 32, 1, 1); }) }), 0, 0.21, -0.05, panel); mesh(box(0.95, 0.4, 0.1), new THREE.MeshStandardMaterial({ map: canvasTex(256, 108, (c) => { c.fillStyle = '#5A6A7A'; c.fillRect(0, 0, 256, 108); c.fillStyle = '#4A5A6A'; for (let y = 0; y < 108; y += 12) c.fillRect(0, y, 256, 1); for (let i = 0; i < 900; i++) { c.fillStyle = pick(['rgba(255,255,255,0.22)', 'rgba(0,0,0,0.25)', 'rgba(242,210,58,0.5)']); c.fillRect(rnd() * 256, rnd() * 108, 1 + rnd() * 3, 1); } for (let i = 0; i < 40; i++) { c.fillStyle = pick(['#F6F1E7', '#F2D23A', '#C9C3B8']); c.fillRect(rnd() * 250, rnd() * 104, 6 + rnd() * 10, 2); } for (let i = 0; i < 12; i++) { const x = 20 + (i % 6) * 42, y = 28 + Math.floor(i / 6) * 50; c.fillStyle = '#2E3A46'; c.beginPath(); c.arc(x, y, 18, 0, 7); c.fill(); c.strokeStyle = '#C9C3B8'; c.lineWidth = 2; c.stroke(); c.strokeStyle = '#F6F1E7'; c.beginPath(); c.moveTo(x, y); const a = rnd() * 6; c.lineTo(x + Math.cos(a) * 14, y + Math.sin(a) * 14); c.stroke(); } c.fillStyle = '#F2D23A'; for (let k = 0; k < 8; k++) c.fillRect(8 + k * 30, 100, 10, 5); }) }), 0, 0, 0, panel);
  const gauges = prop('the fuel gauges', 0.15, 0.92, Math.PI, 0.8); const needles = []; for (let k = 0; k < 3; k++) { const x = -0.12 + k * 0.12; mesh(new THREE.CircleGeometry(0.05, 20), new THREE.MeshStandardMaterial({ map: canvasTex(64, 64, (c) => { c.fillStyle = '#F6F1E7'; c.beginPath(); c.arc(32, 32, 32, 0, 7); c.fill(); c.strokeStyle = '#B8322A'; c.lineWidth = 6; c.beginPath(); c.arc(32, 32, 26, Math.PI * 0.75, Math.PI * 1.05); c.stroke(); c.strokeStyle = '#1E2228'; c.lineWidth = 2; for (let q = 0; q < 9; q++) { const a = Math.PI * 0.75 + q * Math.PI * 0.1875; c.beginPath(); c.moveTo(32 + Math.cos(a) * 22, 32 + Math.sin(a) * 22); c.lineTo(32 + Math.cos(a) * 29, 32 + Math.sin(a) * 29); c.stroke(); } c.fillStyle = '#1E2228'; c.font = 'bold 12px sans-serif'; c.fillText('E', 8, 50); c.fillText('F', 50, 50); c.font = 'bold 8px sans-serif'; c.fillText('FUEL', 21, 20); c.fillStyle = '#2E4566'; c.fillText(['FWD', 'CTR', 'AFT'][k], 22, 46); c.font = '7px sans-serif'; c.fillStyle = '#3B3F45'; ['0', '1', '2', '3', '4'].forEach((n, q) => { const a = Math.PI * 0.75 + q * Math.PI * 0.375; c.fillText(n, 30 + Math.cos(a) * 17, 35 + Math.sin(a) * 17); }); c.fillStyle = 'rgba(46,69,102,0.25)'; c.beginPath(); c.arc(32, 32, 10, 0, 7); c.fill(); c.fillStyle = 'rgba(0,0,0,0.12)'; for (let q = 0; q < 60; q++) c.fillRect(8 + rnd() * 48, 8 + rnd() * 48, 1, 1); }) }), x, 0, 0.055, gauges); mesh(new THREE.TorusGeometry(0.05, 0.006, 6, 20), M('#8C949C', { metalness: 0.5 }), x, 0, 0.055, gauges); const n = mesh(box(0.004, 0.04, 0.003).translate(0, 0.02, 0), M('#B8322A', { emissive: C('#B8322A'), emissiveIntensity: 0.6 }), x, 0, 0.058, gauges); n.rotation.z = 1.9; needles.push(n); }
  atmo('needles flickering');
  const col = prop('control column', -0.2, 0.75, 0, 0.1); mesh(box(0.05, 0.55, 0.05), M('#3B3F45'), 0, 0.27, 0, col); mesh(box(0.22, 0.05, 0.05), M('#1E2228'), 0, 0.55, 0, col);
  const sw = prop('switch row', 0.02, 0.88, 0, 0.64); for (let k = 0; k < 8; k++) { mesh(box(0.02, 0.04, 0.03), M(pick(['#F6F1E7', '#B8322A', '#F2D23A'])), k * 0.04, 0, 0, sw); }
  const chart = prop('chart on a clipboard', 0.3, 0.55, 0.3, 0.45); mesh(box(0.22, 0.3, 0.01), M('#A8703F'), 0, 0, 0, chart).rotation.x = -0.6; mesh(new THREE.PlaneGeometry(0.2, 0.27), new THREE.MeshStandardMaterial({ map: canvasTex(64, 80, (c) => { c.fillStyle = '#F3EAD2'; c.fillRect(0, 0, 64, 80); c.strokeStyle = '#2E6E9A'; c.lineWidth = 2; c.beginPath(); c.ellipse(32, 40, 24, 30, 0, 0, 7); c.stroke(); c.strokeStyle = '#B8322A'; c.beginPath(); c.moveTo(10, 50); c.bezierCurveTo(20, 10, 44, 70, 54, 30); c.stroke(); }) }), 0, 0.01, 0.006, chart).rotation.x = -0.6;
  { const g = prop('canard seen through the windscreen', 0, 4.4, 0, 0.6); mesh(box(7.6, 0.1, 0.7), M('#F6F4EE'), 0, 0, 0, g); }
  { const g = prop('front propeller hub', 0, 2.6, 0, 0.72); mesh(new THREE.ConeGeometry(0.16, 0.3, 10), M('#B8322A'), 0, 0, 0, g).rotation.x = Math.PI / 2; }
  for (const [nm, x, y, z, s] of [['cloud on the horizon', -160, -60, 700, 40], ['far cloud bank', 200, -80, 900, 50]]) { const g = prop(nm, x, z, 0, y); for (let k = 0; k < 7; k++) mesh(blob(s * (0.5 + rnd() * 0.5), 1, 0.25), M('#FFFFFF', { flatShading: true }), (rnd() - 0.5) * s * 2, (rnd() - 0.2) * s, (rnd() - 0.5) * s, g).castShadow = false; }
  { const sea = mesh(new THREE.PlaneGeometry(9000, 9000), new THREE.MeshStandardMaterial({ map: tex(256, 256, (g) => { g.fillStyle = '#2E6E9A'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 1500; i++) { g.fillStyle = pick(['rgba(255,255,255,0.4)', 'rgba(20,50,80,0.4)']); g.fillRect(rnd() * 256, rnd() * 256, 6, 2); } }, [300, 300]) }), 0, -1500, 0); sea.rotation.x = -Math.PI / 2; }
  if (S === 'V01') { hero(gauges);
    { const g = prop('magnetic compass', 0.12, 0.86, 0, 0.98); mesh(box(0.08, 0.06, 0.06), M('#1E2228'), 0, 0, 0, g); mesh(new THREE.CircleGeometry(0.022, 16), M('#F2D23A'), 0, 0, -0.031, g).rotation.y = Math.PI; }
    { const g = prop('chronometer', -0.04, 0.89, Math.PI, 0.86); mesh(new THREE.CircleGeometry(0.04, 20), M('#F6F1E7'), 0, 0, 0, g); mesh(new THREE.TorusGeometry(0.04, 0.006, 6, 20), M('#B9BEC4', { metalness: 0.5 }), 0, 0, 0, g); mesh(box(0.004, 0.032, 0.003).translate(0, 0.016, 0), M('#1E2228'), 0, 0, 0.004, g).rotation.z = 0.8; }
    { const g = prop('fuel log card', 0.3, 0.885, Math.PI, 0.66); mesh(new THREE.PlaneGeometry(0.1, 0.13), new THREE.MeshStandardMaterial({ map: canvasTex(64, 84, (c) => { c.fillStyle = '#F3EAD2'; c.fillRect(0, 0, 64, 84); c.fillStyle = '#2E4566'; for (let l = 0; l < 9; l++) c.fillRect(6, 8 + l * 8, 30 + (l * 13) % 22, 2); c.fillStyle = '#B8322A'; c.fillRect(40, 64, 18, 10); }) }), 0, 0, 0, g); }
    { const g = prop('warning placard', 0.24, 0.89, Math.PI, 0.9); mesh(box(0.12, 0.03, 0.005), M('#F2B53A'), 0, 0, 0, g); }
    { const g = prop('water bottle', -0.32, 0.6, 0, 0.3); mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.2, 10), M('#9FC8EA', { transparent: true, opacity: 0.7 }), 0, 0.1, 0, g); mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.03, 8), M('#2E4566'), 0, 0.215, 0, g); }
    const hand = mesh(box(0.08, 0.05, 0.12), M(PAL.skin[1]), -0.2, 0.68, 0.72); atmo('the airframe trembling');
    update = (t, u, e) => { needles.forEach((n, k) => (n.rotation.z = 2.05 - 0.04 * k + 0.03 * Math.sin(t * 7 + k * 2))); cab.position.y = 0.003 * Math.sin(t * 17); hand.position.x = -0.2 + 0.01 * Math.sin(t * 1.3);
      camera.position.set(mix(0.12, 0.13, e), mix(1.0, 0.98, e), mix(0.1, 0.22, e)); camera.lookAt(0.12, 0.83, 0.92); camera.fov = 42; camera.updateProjectionMatrix(); };
  } else {
    const dick = folk({ top: '#2E4566', bottom: '#2E4566', longHair: false, height: 1.5 }); dick.position.set(-0.18, 0.08, 0.1); dick.rotation.y = 0; hero(dick);
    const jeana = folk({ top: '#B65E48', bottom: '#2E4566', longHair: true, height: 1.45 }); jeana.position.set(0.22, 0.38, -1.0); jeana.rotation.set(-Math.PI / 2 + 0.1, 0, 0); atmo('the light shifting');
    const plaid = (a, b) => new THREE.MeshStandardMaterial({ map: canvasTex(64, 64, (c) => { c.fillStyle = a; c.fillRect(0, 0, 64, 64); c.fillStyle = b; for (let k = 0; k < 64; k += 8) { c.fillRect(k, 0, 3, 64); c.fillRect(0, k, 64, 3); } c.fillStyle = 'rgba(255,255,255,0.35)'; for (let k = 4; k < 64; k += 16) { c.fillRect(k, 0, 1, 64); c.fillRect(0, k, 64, 1); } }) });
    const bunk = prop('narrow bunk', 0.22, -1.2, 0, 0.12); mesh(box(0.42, 0.22, 1.9), plaid('#8C3A2E', '#5A2A22'), 0, 0.1, 0, bunk);
    { const g = prop('sleeping bag', 0.22, -1.45, 0, 0.36); mesh(box(0.4, 0.14, 1.2), plaid('#2A8C9A', '#1E5E6A'), 0, 0.07, 0, g); }
    { const harness = new THREE.Group(); for (const sd of [-1, 1]) { const st = mesh(box(0.05, 0.62, 0.02), M('#F2B53A'), sd * 0.08, 0, 0, harness); st.rotation.z = sd * 0.35; } harness.position.set(-0.18, 0.95, 0.24); world.add(harness); } mesh(box(0.38, 0.06, 0.4), plaid('#C8BCA8', '#A89A88'), 0, 0.24, 0.7, bunk);
    { const g = prop('headset on a hook', 0.4, 0.2, 0, 1.0); mesh(new THREE.TorusGeometry(0.08, 0.012, 5, 14, Math.PI), M('#1E2228'), 0, 0, 0, g); for (const sx of [-0.08, 0.08]) mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.03, 10), M('#1E2228'), sx, -0.01, 0, g).rotation.z = Math.PI / 2; }
    { const g = prop('water bottles', -0.38, -0.4, 0, 0.12); for (let k = 0; k < 4; k++) mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.2, 10), M('#9FC8EA', { transparent: true, opacity: 0.7 }), 0, 0.1, k * 0.09, g); }
    { const g = prop('folded maps', -0.35, -1.1, 0.3, 0.12); for (let k = 0; k < 3; k++) mesh(box(0.22, 0.01, 0.3), M(pick(['#F3EAD2', '#E8DCC0'])), 0, k * 0.012, 0, g).rotation.y = k * 0.3; }
    { const g = prop('wing root outside', 3.4, -0.6, 0, 0.32); mesh(box(5.6, 0.14, 1.2), M('#F6F4EE'), 0, 0, 0, g); mesh(box(5.6, 0.02, 0.1), M('#B8322A'), 0, 0.08, 0.45, g); }
    { const g = prop('tail boom outside', 3.4, -2.0, 0, 0.32); mesh(new THREE.CapsuleGeometry(0.3, 4, 6, 12), M('#F6F4EE'), 0, 0, 0, g).rotation.x = Math.PI / 2; }
    for (const [nm, x, z, y, sz] of [['cloud deck below', -18, -40, -40, 8], ['clouds below', -6, -52, -48, 10], ['cloud below the wing', -30, -34, -44, 7]]) { const g = prop(nm, x, z, 0, y); for (let k = 0; k < 7; k++) mesh(blob(sz * (0.5 + rnd() * 0.5), 1, 0.25), M('#FFFFFF', { flatShading: true }), (rnd() - 0.5) * sz * 2, (rnd() - 0.2) * sz * 0.6, (rnd() - 0.5) * sz * 1.4, g).castShadow = false; }
    const mapF = mesh(new THREE.PlaneGeometry(0.2, 0.26), M('#F3EAD2', { side: THREE.DoubleSide }), -0.3, 0.5, -0.4); atmo('maps fluttering');
    update = (t, u, e) => { sitPose(dick, t); dick.userData.arms.forEach((a) => (a.rotation.x = -1.2)); dick.userData.hd.rotation.y = 0.15 * Math.sin(t * 0.4); jeana.userData.hd.rotation.y = 0.3 * Math.sin(t * 0.3);
      needles.forEach((n, k) => (n.rotation.z = 1.4 + 0.05 * Math.sin(t * 2 + k))); mapF.rotation.set(-0.4 + 0.1 * Math.sin(t * 3), 0.2, 0); sun.intensity = 1.8 + 0.3 * Math.sin(t * 0.6);
      camera.position.set(mix(0.25, 0.2, e), mix(2.45, 2.3, e), mix(1.1, 1.0, e)); camera.lookAt(-0.06, 0.55, -0.4); camera.fov = 40; camera.updateProjectionMatrix(); };
  }
}

// ---------------------------------------------------------------- V06: the museum hall today
if (S === 'V06') {
  scene.background = C('#E8E4DA'); scene.fog = new THREE.Fog(C('#E8E4DA'), 80, 240); hemi.intensity = 1.7; hemi.color.set('#FFF6EA'); hemi.groundColor.set('#A89A88'); sun.intensity = 1.6; sun.position.set(-6, 20, 8); fill.intensity = 0.5; renderer.toneMappingExposure = 1.0; vibrance(1.4);
  shadowBox(0, 0, 40, [-0.3, 1, 0.4]);
  ground(tex(256, 256, (g) => { g.fillStyle = '#B8A88E'; g.fillRect(0, 0, 256, 256); for (let x = 0; x < 256; x += 64) for (let y = 0; y < 256; y += 64) { g.fillStyle = (x + y) % 128 ? '#C9B89A' : '#A8987E'; g.fillRect(x + 3, y + 3, 58, 58); g.fillStyle = 'rgba(60,50,40,0.35)'; g.fillRect(x + 8, y + 8, 48, 3); } for (let i = 0; i < 900; i++) { g.fillStyle = i % 2 ? 'rgba(80,70,60,0.35)' : 'rgba(250,240,220,0.35)'; g.fillRect(rnd() * 256, rnd() * 256, 3, 3); } }, [60, 90]), 120, 180, 0, -30);
  const wallT = tex(256, 256, (g) => { g.fillStyle = '#D8C4A0'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#B09A78'; for (let y = 0; y < 256; y += 32) g.fillRect(0, y, 256, 3); for (let x = 0; x < 256; x += 64) g.fillRect(x, 0, 3, 256); for (let i = 0; i < 6; i++) { g.fillStyle = pick(['#2E4566', '#8C3A2E', '#2A8C9A', '#A8703F']); const x = rnd() * 200, y = 60 + rnd() * 120; g.fillRect(x, y, 30 + rnd() * 20, 40 + rnd() * 20); g.fillStyle = '#F6F1E7'; g.fillRect(x + 4, y + 4, 22, 16); } }, [12, 3]);
  for (const [x, z, ry, w] of [[0, -70, 0, 80], [-24, -30, Math.PI / 2, 100], [24, -30, -Math.PI / 2, 100]]) { const m = mesh(new THREE.PlaneGeometry(w, 22), new THREE.MeshStandardMaterial({ map: wallT }), x, 11, z); m.rotation.y = ry; }
  { mesh(box(48, 0.2, 100), M('#BFD8F0', { emissive: C('#BFD8F0'), emissiveIntensity: 0.6 }), 0, 22, -30).castShadow = false; for (let k = -5; k <= 5; k++) mesh(box(0.3, 0.4, 100), M('#8C847A'), k * 4.4, 21.8, -30); for (let k = 0; k < 14; k++) mesh(box(48, 0.4, 0.3), M('#8C847A'), 0, 21.8, 20 - k * 7); }
  const vg = voyager('Voyager hanging in the hall', 0.18, 1); hero(vg); vg.position.set(0, 10, -8); vg.rotation.y = 0.35; for (const x of [-10, 10]) mesh(new THREE.CylinderGeometry(0.01, 0.01, 12, 3), M('#6E747C'), x * Math.cos(0.35), 16, -8 - x * Math.sin(0.35));
  { const g = prop('second aircraft overhead', -12, -24, 0.5, 14); mesh(new THREE.CapsuleGeometry(0.8, 8, 6, 12), M('#B9BEC4'), 0, 0, 0, g).rotation.x = Math.PI / 2; mesh(box(14, 0.2, 2), M('#B9BEC4'), 0, 0, 0.5, g); }
  { const g = prop('rocket on display', 14, -40, 0, 0); mesh(new THREE.CylinderGeometry(1.4, 1.4, 16, 14), M('#F6F1E7'), 0, 8, 0, g); mesh(new THREE.ConeGeometry(1.4, 3.5, 14), M('#B8322A'), 0, 17.7, 0, g); }
  { const g = prop('capsule on display', -14, -44, 0, 0); mesh(new THREE.ConeGeometry(2, 3, 12), M('#3B3F45'), 0, 1.5, 0, g); }
  { const g = prop('rail and placard', 3, 12, 0); for (let k = -3; k <= 3; k++) mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.9, 8), M('#B9BEC4', { metalness: 0.5 }), k * 1.2, 0.45, 0, g); mesh(box(7.4, 0.05, 0.05), M('#B9BEC4', { metalness: 0.5 }), 0, 0.9, 0, g); mesh(box(1.4, 0.8, 0.06), new THREE.MeshStandardMaterial({ map: canvasTex(128, 80, (c) => { c.fillStyle = '#2E4566'; c.fillRect(0, 0, 128, 80); c.fillStyle = '#F6F1E7'; c.fillRect(10, 10, 80, 8); for (let l = 0; l < 6; l++) c.fillRect(10, 28 + l * 8, 60 + (l * 23) % 40, 3); c.fillStyle = '#F2D23A'; c.fillRect(10, 72, 30, 4); }) }), 1.5, 0.75, 0.3, g).rotation.x = -0.5; }
  const panel = (x, z, ry, col) => { const g = prop('info panel', x, z, ry); mesh(box(2.2, 2.4, 0.1), new THREE.MeshStandardMaterial({ map: canvasTex(128, 140, (c) => { c.fillStyle = col; c.fillRect(0, 0, 128, 140); c.fillStyle = '#F6F1E7'; c.fillRect(10, 10, 108, 50); c.fillStyle = '#8C847A'; c.fillRect(16, 16, 96, 38); for (let l = 0; l < 8; l++) { c.fillStyle = '#F6F1E7'; c.fillRect(10, 70 + l * 8, 50 + (l * 31) % 58, 3); } }) }), 0, 1.6, 0, g); };
  { const at = aim(V(4, 0, 18), V(-0.5, 0, -8));
    const hang = (nm, d, f, y, col, span) => { const [x, z] = at(d, f); const g = prop(nm, x, z, rnd() * 6, y); mesh(new THREE.CapsuleGeometry(span * 0.06, span * 0.6, 6, 10), M(col), 0, 0, 0, g).rotation.x = Math.PI / 2; mesh(box(span, 0.12, span * 0.14), M(col), 0, 0, span * 0.05, g); mesh(box(span * 0.35, 0.1, span * 0.1), M(col), 0, 0, -span * 0.35, g); mesh(box(0.08, span * 0.12, span * 0.1), M('#B8322A'), 0, span * 0.06, -span * 0.38, g); return g; };
    hang('biplane hanging', 34, 0.55, 13, '#F2B53A', 8); hang('jet hanging', 52, -0.45, 15, '#B9BEC4', 11); hang('racing plane hanging', 44, 0.1, 18, '#B8322A', 7);
    { const [x, z] = at(30, -0.55); const g = prop('engine on a stand', x, z, 0.4); mesh(box(1.6, 0.8, 1.2), M(PAL.charcoal), 0, 0.4, 0, g); mesh(new THREE.CylinderGeometry(0.7, 0.8, 2.2, 14), M('#8C949C', { metalness: 0.5 }), 0, 1.5, 0, g).rotation.z = Math.PI / 2; }
    { const [x, z] = at(38, 0.4); const g = prop('display case', x, z, 0.2); mesh(box(2.4, 0.9, 1.2), M('#A8703F'), 0, 0.45, 0, g); mesh(box(2.3, 0.9, 1.1), M('#BFE0F4', { transparent: true, opacity: 0.35 }), 0, 1.35, 0, g); mesh(box(0.6, 0.3, 0.4), M('#B8322A'), 0, 1.05, 0, g); }
    { const [x, z] = at(48, -0.1); const g = prop('pedestal with a model', x, z, 0.5); mesh(new THREE.CylinderGeometry(0.6, 0.7, 1.1, 12), M('#F6F1E7'), 0, 0.55, 0, g); mesh(box(1.6, 0.06, 0.3), M('#2E4566'), 0, 1.3, 0, g); }
    { const [x, z] = at(60, 0.5); const g = prop('lunar rover replica', x, z, 1.0); mesh(box(2.4, 0.2, 1.6), M('#B9BEC4'), 0, 0.7, 0, g); for (const [a, b] of [[-1, -0.8], [1, -0.8], [-1, 0.8], [1, 0.8]]) mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.25, 12), M('#3B3F45'), a, 0.4, b, g).rotation.x = Math.PI / 2; } }
  panel(-9, -4, 0.6, '#2E4566'); panel(9, -6, -0.5, '#8C3A2E'); panel(-12, 4, 1.3, PAL.teal);
  for (const [x, z] of [[-5, 8], [5, 7], [-14, -12], [14, -12]]) { const g = prop('bench', x, z, 0); mesh(box(2.2, 0.08, 0.6), M('#A8703F'), 0, 0.45, 0, g); for (const sx of [-0.9, 0.9]) mesh(box(0.08, 0.45, 0.5), M(PAL.charcoal), sx, 0.22, 0, g); }
  for (let k = 0; k < 4; k++) { const g = prop('hanging banner', -18 + k * 12, -69, 0, 12); mesh(box(2.4, 6, 0.05), M([PAL.teal, '#B65E48', PAL.golden, '#2E4566'][k]), 0, 0, 0, g); }
  sweep.push(crowd([[-14, 10, 14, 10], [-14, 15, 14, 15], [-16, -18, 16, -18]], 3, 'visitors walking'));
  const fam = idlers([[1.0, 9.0, Math.PI], [2.0, 9.3, Math.PI - 0.2], [-2.5, 8.6, Math.PI + 0.2]]); sweep.push(fam.upd);
  const kid = folk({ height: 1.1, top: PAL.golden, bottom: PAL.navy }); kid.position.set(1.5, 0, 8.5); kid.rotation.y = Math.PI; atmo('a child pointing');
  for (let i = 0; i < 3; i++) { const sh = mesh(box(1.6, 24, 1.6), new THREE.MeshBasicMaterial({ color: C('#FFF6DC'), transparent: true, opacity: 0.08, depthWrite: false }), -8 + i * 8, 11, -6 + i); sh.rotation.z = 0.35; sh.castShadow = false; } atmo('light shafts');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(kid, t); kid.userData.arms[1].rotation.x = -2.6; vg.userData.props.forEach((p) => (p.rotation.z = 0));
    camera.position.set(4, mix(1.6, 2.0, e), mix(18, 16.5, e)); camera.lookAt(-0.5, mix(7.0, 8.6, e), -8); camera.fov = 50; camera.updateProjectionMatrix(); };
}

run(update);
