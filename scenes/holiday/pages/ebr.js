// EBR-I: "The Reactor That Lit Four Light Bulbs". On This Day Short for 20 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the building, rooms, machines and people are stylised.
// Facts (Wikipedia "Experimental Breeder Reactor I", ANS "Experimental Breeder Reactor I: a retrospective", read 7 Dec 2026): EBR-I stands in the
//   desert about 18 miles south-east of Arco, Idaho; at 1:50 p.m. on 20 December 1951 it made enough electricity to light four 200-watt light bulbs,
//   one of the world's first nuclear reactors to make electricity (X-10 at Oak Ridge made some in 1948); the staff present wrote their names in chalk
//   on the wall next to the generator, and the names can still be seen; output was later raised to power the building; it was the world's first
//   breeder reactor; NaK liquid-metal coolant; decommissioned 1964; National Historic Landmark 1965, dedicated 1966; summer museum tours since 1975.
//   Two aircraft nuclear-propulsion test reactors (HTRE) stand outside the museum.
// Colour meaning: warm bulb yellow = the electricity; reactor teal = the machine; chalk white = the crew; desert sage and snow = Idaho in December.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// E01 hook, CLOSE (+4 deg, 42 deg FOV, push-in). Location: the turbine room at EBR-I, Idaho, 1:50 p.m., 20 Dec 1951.
//   Hero: four bulbs hanging from a bar, glowing up. Midground: the generator housing, a gauge panel, a cable reel, a clipboard on a stool.
//   Background: the painted wall, pipes, the chalkboard. Atmosphere: the bulbs flickering up, dust in the light.
// E02 the place, WIDE (+16 deg, 56 deg FOV, slow push). Location: outside EBR-I in the Idaho desert, December 1951.
//   Foreground: a fence post with wire, sagebrush, a snow-dusted road sign. Hero: the reactor building with its tall stack. Midground: 1950s cars,
//   power poles, a guard hut, a water tank, workers walking. Background: buttes, mountains, sky. Atmosphere: steam from the stack, crows, sage swaying.
// E03 the switch, MEDIUM (+6 deg, 48 deg FOV, slow push). Location: the EBR-I control room, 20 Dec 1951.
//   Foreground: a chair back, a coffee mug on the desk. Hero: the control console with its power dial. Midground: three operators, instrument racks,
//   a clock at 1:50, a logbook. Background: a wall of meters, a chalkboard, a window onto snow. Atmosphere: the dial needle rising, lamps blinking.
// E04 the chalk, MEDIUM (+4 deg, 48 deg FOV, slow arc). Location: the turbine room, minutes later.
//   Foreground: a toolbox, a coiled cable. Hero: a scientist writing his name in chalk on the wall. Midground: the crew watching, the four lit bulbs,
//   the generator, a ladder. Background: pipes, a gantry, windows. Atmosphere: bulbs glowing, chalk dust, people turning.
// E05 still there, CLOSE (+4 deg, 40 deg FOV, slow push). Location: the same wall, EBR-I museum, today.
//   Hero: the wall of chalk names behind clear plastic. Midground: a brass rope stand, an information placard, a replica bulb bar.
//   Background: the generator, museum signs. Atmosphere: dust in the light, a visitor's shadow passing.
// E06 the landmark, WIDE (+14 deg, 54 deg FOV, slow arc). Location: EBR-I museum outside Arco, summer, today.
//   Foreground: a landmark sign, sagebrush. Hero: the EBR-I building. Midground: the two aircraft reactor test rigs on rail cars, tourists, a parked car,
//   a flagpole. Background: buttes, mountains, sky. Atmosphere: flag waving, tourists walking, crows.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, sitPose, walkPose, dog, dogSit, prop, run, hero, atmo, bloom } from './wbt_kit.js';
import { richSky, aim, wideLight, contrast, ground, crows } from './wbt_common.js';
import { shadowBox, folk, crowd, idlers, pick, puffs, vibrance, hills, flag } from './wbt_hol.js';
import { holedWall, windowOpen, tex, planks, tiles, paneled, wallpaper, room, indoorLight, windowLight, table, chair, papers, dust } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { E01: 'close', E02: 'wide', E03: 'medium', E04: 'medium', E05: 'close', E06: 'wide' }[S] || 'medium';
let update = () => {};
const sweep = [];
camera.near = 0.02; camera.far = 3000; camera.updateProjectionMatrix();

const scientist = (o = {}) => folk({ top: pick(['#F6F1E7', '#E8E4DA', '#8C847A', '#4A5A6A']), bottom: pick(['#33363B', '#4A4234', '#2A2A2E']), longHair: false, collar: '#F6F1E7', ...o });
const metalT = (base, rep = [1, 1]) => tex(128, 128, (g) => { g.fillStyle = base; g.fillRect(0, 0, 128, 128); g.fillStyle = 'rgba(0,0,0,0.35)'; for (let k = 0; k < 128; k += 32) { g.fillRect(k, 0, 2, 128); g.fillRect(0, k, 128, 2); } g.fillStyle = 'rgba(255,255,255,0.35)'; for (let x = 6; x < 128; x += 32) for (let y = 6; y < 128; y += 32) { g.beginPath(); g.arc(x, y, 2, 0, 7); g.fill(); g.beginPath(); g.arc(x + 20, y + 20, 2, 0, 7); g.fill(); } for (let i = 0; i < 500; i++) { g.fillStyle = pick(['rgba(0,0,0,0.15)', 'rgba(255,255,255,0.12)']); g.fillRect(rnd() * 128, rnd() * 128, 2, 2); } }, rep);
const dialT = (n = 6) => tex(256, 256, (g) => { g.fillStyle = '#3E6E6A'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < n * n; i++) { const x = 20 + (i % n) * (216 / (n - 1)) * 0.95, y = 20 + Math.floor(i / n) * (216 / (n - 1)) * 0.95; g.fillStyle = '#F6F1E7'; g.beginPath(); g.arc(x, y, 14, 0, 7); g.fill(); g.strokeStyle = '#1E2228'; g.lineWidth = 2; g.stroke(); g.beginPath(); g.moveTo(x, y); const a = rnd() * 3 + 3.5; g.lineTo(x + Math.cos(a) * 11, y + Math.sin(a) * 11); g.stroke(); g.fillStyle = pick(['#B65E48', '#F2B53A', '#7DBA4E']); g.fillRect(x - 3, y + 17, 6, 4); } });
const chalkT = (many) => tex(512, 384, (g) => { g.fillStyle = '#5A9A84'; g.fillRect(0, 0, 512, 384); for (let y = 0; y < 384; y += 24) { g.fillStyle = 'rgba(20,50,40,0.45)'; g.fillRect(0, y, 512, 2); for (let x = (y / 24) % 2 * 24; x < 512; x += 48) g.fillRect(x, y, 2, 24); } for (let i = 0; i < 60; i++) { g.fillStyle = pick(['rgba(30,70,55,0.35)', 'rgba(160,210,190,0.3)', 'rgba(90,70,40,0.25)']); g.beginPath(); g.ellipse(rnd() * 512, rnd() * 384, 10 + rnd() * 30, 6 + rnd() * 16, rnd() * 3, 0, 7); g.fill(); } for (let i = 0; i < 2500; i++) { g.fillStyle = pick(['rgba(0,0,0,0.18)', 'rgba(255,255,255,0.1)', 'rgba(200,230,210,0.12)']); g.fillRect(rnd() * 512, rnd() * 384, 2 + rnd() * 4, 2); }
  g.strokeStyle = 'rgba(250,248,240,0.95)'; g.lineWidth = 2.5; g.lineCap = 'round'; const n = many ? 28 : 6; for (let k = 0; k < n; k++) { let x = 20 + (k % 4) * 122 + rnd() * 20, y = 34 + Math.floor(k / 4) * 50 + rnd() * 12; g.beginPath(); g.moveTo(x, y); for (let s = 0; s < 14; s++) { x += 4 + rnd() * 4; g.lineTo(x, y + (rnd() - 0.5) * 18); } g.stroke(); g.beginPath(); g.moveTo(x - 60, y + 14); g.lineTo(x, y + 12); g.stroke(); }
  });

// the yard outside, seen through the windows: snow or summer sage, the stack, tanks, poles, buttes (a ring so every view has a background)
function outside(today) { const gr = mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ map: tex(256, 256, (g) => { g.fillStyle = today ? '#B8A880' : '#E8ECEE'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 2500; i++) { g.fillStyle = pick(today ? ['#8A9478', '#A89870'] : ['#B8BCB0', '#FFFFFF', '#9AA08A']); g.fillRect(rnd() * 256, rnd() * 256, 3, 2); } }, [60, 60]) }), 0, -0.03, 0); gr.rotation.x = -Math.PI / 2; gr.castShadow = false;
  const items = [['reactor stack outside', 4, -30, 0], ['fuel oil tanks', -12, -24, 1], ['power poles outside', 14, -22, 2], ['water tank outside', -26, -30, 3], ['snow fence', -30, -4, 4], ['guard hut outside', -28, 12, 5], ['parked truck outside', 28, -6, 6], ['transformer yard', 30, 10, 1], ['far buttes', 0, -140, 7], ['reactor annex outside', -5, -42, 5], ['parked truck by the annex', 7, -36, 6], ['coal pile and fence', -2, -60, 4], ['far buttes to the west', -140, 0, 7], ['far buttes to the east', 140, -20, 7]];
  for (const [nm, x, z, k] of items) { const g = prop(nm, x, z, 0); const sn = today ? '#9A8A6A' : '#F6F6F2';
    if (k === 0) { mesh(new THREE.CylinderGeometry(1.0, 1.4, 34, 12), M('#B9BEC4'), 0, 17, 0, g); for (let q = 0; q < 4; q++) mesh(new THREE.CylinderGeometry(1.45 - q * 0.1, 1.45 - q * 0.1, 0.6, 12), M('#B65E48'), 0, 22 + q * 3.5, 0, g); }
    else if (k === 1) for (let q = 0; q < 3; q++) { const t = mesh(new THREE.CylinderGeometry(2, 2, 6, 14), M(['#C9C3B8', '#B65E48', '#E8E4DA'][q]), q * 5, 3, 0, g); t.rotation.z = k === 1 && nm.includes('transformer') ? 0 : 0; }
    else if (k === 2) for (let q = 0; q < 4; q++) { mesh(new THREE.CylinderGeometry(0.15, 0.2, 11, 6), M('#6E4A2E'), q * 8, 5.5, q * 3, g); mesh(box(2.4, 0.15, 0.15), M('#6E4A2E'), q * 8, 10.4, q * 3, g); }
    else if (k === 3) { mesh(new THREE.CylinderGeometry(3, 3, 4, 14), M('#C9C3B8'), 0, 15, 0, g); for (const [a2, b2] of [[-2, -2], [2, -2], [-2, 2], [2, 2]]) mesh(box(0.3, 13, 0.3), M('#6E747C'), a2, 6.5, b2, g); }
    else if (k === 4) for (let q = 0; q < 12; q++) mesh(box(0.12, 1.4, 0.12), M('#6E4A2E'), 0, 0.7, q * 2.5, g);
    else if (k === 5) { mesh(box(3, 3, 3), M('#E8E4DA'), 0, 1.5, 0, g); mesh(box(3.4, 0.25, 3.4), M('#8C3A2E'), 0, 3.1, 0, g); }
    else if (k === 6) { mesh(box(6, 2.2, 2.4), M('#2E4566'), 0, 1.3, 0, g); mesh(box(2, 1.4, 2.3), M('#3A4A5A'), 2.4, 2.8, 0, g); }
    else { for (let q = 0; q < 5; q++) { const m = mesh(blob(22, 1, 0.15), M(pick(today ? ['#9A8A6A', '#A89878'] : ['#C8C4BC', '#B8B4AC'])), (q - 2) * 40, -4, (q % 2) * 20, g); m.scale.set(1.6, 0.6, 1); m.castShadow = false; if (!today) { const c = mesh(blob(14, 1, 0.1), M(sn), (q - 2) * 40, 5, (q % 2) * 20, g); c.scale.set(1.5, 0.35, 0.9); c.castShadow = false; } } } }
}
function winWall(z, w, h, holes, wallMat, ry = 0) { const g = new THREE.Group(); world.add(g); const before = world.children.length; holedWall(0, w, h, holes, wallMat); const hw = world.children[world.children.length - 1]; world.remove(hw); g.add(hw); g.position.z = z; g.rotation.y = ry;
  holes.forEach(([cx, cy, ww, hh], k) => { const f = mesh(box(ww + 0.12, 0.1, 0.25), M('#5A6A70'), cx, cy - hh / 2, 0, g); mesh(box(0.08, hh, 0.08), M('#5A6A70'), cx, cy, 0, g); mesh(box(ww, 0.06, 0.06), M('#5A6A70'), cx, cy, 0, g); }); return g; }

// the turbine room: generator, pipes, the chalk-name wall beside the generator, the four bulbs
function turbineRoom(today) {
  indoorLight({ hemi: 2.2, sun: 1.4, exp: 1.35, bg: today ? '#9FC8EA' : '#C8D6E2', sky: '#FFF3E0', ground: '#6A6A70' }); vibrance(1.1); sun.position.set(-4, 7, 5);
  const wallM = new THREE.MeshStandardMaterial({ map: wallpaper('#D8D0B8', 'rgba(70,90,80,0.4)', [12, 5]) });
  room(12, 12, 5.2, { wall: wallpaper('#D8D0B8', 'rgba(70,90,80,0.4)', [12, 5]), lower: paneled('#4E7A6E', [10, 1]), floor: tiles('#9A9A94', '#6E6E68', [30, 30]), ceil: metalT('#8C949C'), open: true, noBack: true });
  winWall(-6, 12, 5.2, [[-3.6, 3.0, 2.0, 1.8], [0.6, 3.0, 2.0, 1.8], [4.2, 3.0, 2.0, 1.8]], wallM); outside(today);
  const gen = prop('turbine generator', 1.6, -3.4, 0); const gm = new THREE.MeshStandardMaterial({ map: metalT('#4E8A82', [10, 5]) });
  { const c = mesh(new THREE.CylinderGeometry(0.75, 0.75, 3.0, 20), gm, 0, 1.05, 0, gen); c.rotation.z = Math.PI / 2; mesh(box(3.4, 0.3, 1.4), M('#3B3F45'), 0, 0.15, 0, gen); for (const sx of [-1.6, 1.6]) { const r = mesh(new THREE.CylinderGeometry(0.82, 0.82, 0.12, 20), M('#3B4A50'), sx, 1.05, 0, gen); r.rotation.z = Math.PI / 2; }
    const sh = mesh(new THREE.CylinderGeometry(0.12, 0.12, 1.2, 10), M('#8C949C', { metalness: 0.5 }), 2.1, 1.05, 0, gen); sh.rotation.z = Math.PI / 2; mesh(box(0.5, 0.35, 0.05), M('#C9A040', { emissive: C('#4A3A10'), emissiveIntensity: 0.4 }), 0, 1.15, 0.76, gen); }
  const pipes = prop('pipes along the wall', 0, -5.8, 0, 4.4); for (let k = 0; k < 3; k++) { const p = mesh(new THREE.CylinderGeometry(0.08 + k * 0.02, 0.08 + k * 0.02, 12, 10), M(['#B65E48', '#2E4566', '#F2B53A'][k]), 0, k * 0.28, 0.05 * k, pipes); p.rotation.z = Math.PI / 2; }
  // the chalk names: a wall section beside the generator
  const wall = prop('chalk-name wall', -2.4, -3.4, 0); mesh(box(2.8, 3.0, 0.25), M('#3E6E62'), 0, 1.5, -0.1, wall); mesh(new THREE.PlaneGeometry(2.7, 2.0), new THREE.MeshStandardMaterial({ map: chalkT(true) }), 0, 1.9, 0.03, wall); mesh(box(2.8, 0.9, 0.02), new THREE.MeshStandardMaterial({ map: paneled('#5A3A22', [3, 1]) }), 0, 0.45, 0.04, wall);
  if (today) mesh(box(2.7, 2.0, 0.03), new THREE.MeshPhysicalMaterial({ color: C('#DCECF2'), transparent: true, opacity: 0.1, roughness: 0.4 }), 0, 1.9, 0.08, wall);
  const panel = prop('gauge panel', 4.8, -5.6, 0); mesh(box(1.6, 2.0, 0.3), new THREE.MeshStandardMaterial({ map: dialT(5) }), 0, 1.0, 0, panel);
  const reel = prop('cable reel', 3.6, -1.6, 0.4); { const r = mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.4, 16), M('#8A5A34'), 0, 0.4, 0, reel); r.rotation.x = Math.PI / 2; mesh(new THREE.TorusGeometry(0.28, 0.08, 6, 18), M('#1E2228'), 0, 0.4, 0, reel); }
  const gantry = prop('overhead crane gantry', 0, -2.0, 0, 4.8); mesh(box(11.5, 0.3, 0.4), new THREE.MeshStandardMaterial({ map: metalT('#F2B53A', [24, 1]) }), 0, 0, 0, gantry); mesh(box(0.5, 0.5, 0.5), M('#3B3F45'), 1.5, -0.4, 0, gantry); mesh(new THREE.CylinderGeometry(0.02, 0.02, 1.4, 4), M('#1E2228'), 1.5, -1.3, 0, gantry);
  const bar = prop('the four light bulbs', 0.3, -1.6, 0.9, 2.35); mesh(box(1.3, 0.05, 0.05), M('#5A3A22'), 0, 0.3, 0, bar); mesh(new THREE.CylinderGeometry(0.008, 0.008, 2.2, 4), M('#1E2228'), -0.6, 1.4, 0, bar); mesh(new THREE.CylinderGeometry(0.008, 0.008, 2.2, 4), M('#1E2228'), 0.6, 1.4, 0, bar);
  const bulbs = []; for (let k = 0; k < 4; k++) { const x = -0.45 + k * 0.3; mesh(new THREE.CylinderGeometry(0.006, 0.006, 0.22, 4), M('#1E2228'), x, 0.18, 0, bar); mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.06, 10), M('#B08A3A', { metalness: 0.5 }), x, 0.06, 0, bar);
    const b = mesh(new THREE.SphereGeometry(0.07, 16, 12), new THREE.MeshStandardMaterial({ color: C('#FFF4D0'), emissive: C('#FFC860'), emissiveIntensity: 0.3, transparent: true, opacity: 0.45, depthWrite: false }), x, -0.04, 0, bar); b.scale.y = 1.25; b.castShadow = false; const fil = new THREE.Group(); fil.position.set(x, -0.04, 0); bar.add(fil); for (let q = 0; q < 6; q++) { const z = mesh(box(0.012, 0.003, 0.003), E('#FFE8A0', 1.6), -0.03 + q * 0.012, 0.01 * (q % 2), 0, fil); z.rotation.z = q % 2 ? 0.7 : -0.7; } for (const sx of [-0.035, 0.035]) mesh(box(0.003, 0.07, 0.003), M('#8C949C'), sx, 0.04, 0, fil); mesh(new THREE.CylinderGeometry(0.008, 0.015, 0.05, 6), M('#DCE8EE'), 0, 0.06, 0, fil); const pl = new THREE.PointLight(C('#FFD890'), 0, 4, 1.6); pl.position.set(x, -0.1, 0.1); bar.add(pl); bulbs.push([b, pl, fil]); }
  atmo(today ? 'museum lights' : 'bulbs flickering up');
  const setBulbs = (t, on) => bulbs.forEach(([b, pl, fil], k) => { const f = on * (0.85 + 0.15 * Math.sin(t * 23 + k * 2) * Math.sin(t * 7.1 + k)); b.material.emissiveIntensity = 0.15 + 0.35 * f; pl.intensity = 0.7 * f; fil.visible = f > 0.2; });
  return { gen, wall, bar, setBulbs };
}

// ---------------------------------------------------------------- E01: the four bulbs, close
if (S === 'E01') {
  const R = turbineRoom(false); hero(R.bar); renderer.toneMappingExposure = 1.2; bloom.strength = 0.12;
  const stool = prop('stool with a clipboard', 0.95, -2.3, 0.3); mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.05, 12), M('#5A3A22'), 0, 0.65, 0, stool); for (let k = 0; k < 3; k++) mesh(box(0.04, 0.65, 0.04), M('#3B2A20'), Math.cos(k * 2.1) * 0.13, 0.32, Math.sin(k * 2.1) * 0.13, stool); mesh(box(0.24, 0.02, 0.32), M('#A8703F'), 0, 0.69, 0, stool); papers(stool, 0, 0.71, 0, 2, 0.02);
  const meter = prop('portable voltmeter on the gantry', 0.0, -2.0, 0.2, 4.55); mesh(box(0.3, 0.2, 0.2), M('#1E2228'), 0, 0, 0, meter); mesh(new THREE.CircleGeometry(0.07, 14), M('#F6F1E7'), 0, 0.02, 0.101, meter);
  const sw = prop('knife switch box', -0.4, -2.6, 0.3, 2.3); mesh(box(0.35, 0.45, 0.12), new THREE.MeshStandardMaterial({ map: dialT(3) }), 0, 0, 0, sw); mesh(box(0.04, 0.22, 0.03), M('#C9A040', { metalness: 0.4 }), 0, 0.05, 0.08, sw).rotation.z = 0.4;
  const cab = prop('cable down from the gantry', 0.9, -2.0, 0, 2.6); mesh(new THREE.CylinderGeometry(0.015, 0.015, 2.2, 5), M('#1E2228'), 0, 1.0, 0, cab);
  sweep.push(dust([-0.6, 1.8, -2.4, 1.2, 2.9, -0.9], 50, 0.003));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); R.setBulbs(t, 0.4 + 0.6 * sm(0.6, 2.2, t));
    camera.position.set(mix(0.75, 0.68, e), mix(2.9, 2.85, e), mix(-0.05, -0.22, e)); camera.lookAt(0.3, 2.2, -1.6); camera.fov = 42; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- E04: chalking the names, medium
if (S === 'E04') {
  const R = turbineRoom(false);
  const writer = scientist({ top: '#F6F1E7', bottom: '#33363B', height: 1.78 }); hero(writer); writer.position.set(-2.7, 0, -2.95); writer.rotation.y = Math.PI;
  mesh(box(0.012, 0.012, 0.06), M('#FFFFFF'), 0, -0.05, 0.03, writer.userData.arms[1].userData.hand);
  const crew = idlers([[-1.3, -1.9, 3.6], [-0.5, -1.4, 3.9], [-3.6, -1.6, 2.6], [0.6, -0.9, 4.2], [-2.0, -0.6, 3.2]], { top: '#E8E4DA', bottom: '#33363B', longHair: false }); sweep.push(crew.upd); atmo('crew turning to watch');
  const lad = prop('step ladder', 3.6, -4.6, -0.3); for (const sx of [-0.25, 0.25]) mesh(box(0.05, 2.0, 0.05), M('#A8703F'), sx, 1.0, 0, lad).rotation.x = 0.12; for (let k = 0; k < 5; k++) mesh(box(0.5, 0.04, 0.1), M('#A8703F'), 0, 0.3 + k * 0.38, -0.02 * k, lad);
  const tb = prop('toolbox', -0.3, 0.6, 0.4); mesh(box(0.5, 0.22, 0.24), M('#B65E48'), 0, 0.11, 0, tb); mesh(box(0.3, 0.04, 0.04), M('#33363B'), 0, 0.26, 0, tb);
  const coil = prop('coiled cable', -1.0, 0.9); mesh(new THREE.TorusGeometry(0.22, 0.04, 6, 18), M('#1E2228'), 0, 0.04, 0, coil).rotation.x = Math.PI / 2;
  const cart = prop('instrument cart', -4.2, -2.4, 0.2); mesh(box(0.8, 0.05, 0.5), M('#8C949C'), 0, 0.85, 0, cart); mesh(box(0.8, 0.05, 0.5), M('#8C949C'), 0, 0.3, 0, cart); mesh(box(0.4, 0.3, 0.3), new THREE.MeshStandardMaterial({ map: dialT(3) }), 0, 1.03, 0, cart);
  { const g = prop('oil drum', -3.9, -1.2); mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.9, 14), M('#2E4566'), 0, 0.45, 0, g); mesh(new THREE.TorusGeometry(0.3, 0.02, 4, 16), M('#C9C3B8'), 0, 0.3, 0, g).rotation.x = Math.PI / 2; }
  { const g = prop('workbench with a vice', -4.7, -4.2, 0.2); mesh(box(1.6, 0.08, 0.7), M('#8A5A34'), 0, 0.9, 0, g); for (const [a2, b2] of [[-0.7, -0.3], [0.7, -0.3], [-0.7, 0.3], [0.7, 0.3]]) mesh(box(0.06, 0.9, 0.06), M('#3B3F45'), a2, 0.45, b2, g); mesh(box(0.2, 0.15, 0.15), M('#6E747C'), 0.5, 1.0, 0, g); }
  { const g = prop('hose reel on a stand', -1.25, -3.05, 0.3); mesh(box(0.06, 1.0, 0.06), M('#3B3F45'), 0, 0.5, 0, g); const h = mesh(new THREE.TorusGeometry(0.22, 0.06, 6, 16), M('#B65E48'), 0, 0.9, 0.05, g); }
  { const g = prop('second oil drum', -3.4, -0.6); mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.9, 14), M('#B65E48'), 0, 0.45, 0, g); }
  { const g = prop('fire extinguisher', -0.85, -3.3); mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.6, 10), M('#C8322A'), 0, 0.3, 0, g); mesh(box(0.05, 0.1, 0.05), M('#1E2228'), 0, 0.65, 0, g); }
  { const g = prop('clipboard on a nail', -1.05, -3.25, 0, 1.5); mesh(box(0.25, 0.33, 0.02), M('#A8703F'), 0, 0, 0, g); mesh(box(0.21, 0.27, 0.005), M('#FFF8EA'), 0, -0.01, 0.012, g); }
  const cd = []; for (let i = 0; i < 16; i++) { const d = mesh(box(0.008, 0.008, 0.008), M('#FFFFFF'), 0, 0, 0); d.castShadow = false; cd.push(d); } atmo('chalk dust');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); R.setBulbs(t, 1); standPose(writer, t); const arm = writer.userData.arms[1]; arm.rotation.x = -2.0 + 0.15 * Math.sin(t * 5); arm.rotation.z = 0.3 * Math.sin(t * 2.5);
    cd.forEach((d, k) => { const p = (t * 0.5 + k / 16) % 1; d.position.set(-2.65 + 0.2 * Math.sin(t * 2.5) + (k % 4) * 0.01, 2.05 - p * 1.6, -3.25); });
    const a = D(mix(-6, 10, e)); camera.position.set(-1.6 + Math.sin(a) * 4.4, 1.75, -2.8 + Math.cos(a) * 4.4); camera.lookAt(-1.6, 1.75, -2.8); camera.fov = 48; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- E05: the chalk names today, close, along the wall
if (S === 'E05') {
  const R = turbineRoom(true); hero(R.wall); R.setBulbs(0, 0.6); vibrance(1.35);
  const rs = prop('brass rope stand', -2.6, -2.4, 0); for (const sx of [-0.55, 0.55]) { mesh(new THREE.CylinderGeometry(0.03, 0.05, 0.9, 8), M('#C9A040', { metalness: 0.3, emissive: C('#4A3A10'), emissiveIntensity: 0.4 }), sx, 0.45, 0, rs); mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.03, 12), M('#C9A040', { metalness: 0.3 }), sx, 0.015, 0, rs); } { const r = mesh(new THREE.TorusGeometry(0.55, 0.025, 5, 20, Math.PI), M('#B8323A'), 0, 0.88, 0, rs); r.rotation.z = Math.PI; r.scale.y = 0.3; }
  const plac = (x, z, ry, y, nm, col) => { const g = prop(nm, x, z, ry, y); mesh(box(0.42, 0.3, 0.03), new THREE.MeshStandardMaterial({ map: canvasTex(128, 92, (c) => { c.fillStyle = col; c.fillRect(0, 0, 128, 92); c.fillStyle = '#F6F1E7'; c.fillRect(8, 8, 112, 14); for (let l = 0; l < 7; l++) c.fillRect(8, 30 + l * 8, 50 + (l * 37) % 60, 3); c.fillStyle = '#F2B53A'; c.fillRect(8, 84, 40, 4); }) }), 0, 0, 0, g); mesh(box(0.04, y, 0.04), M('#33363B'), 0, -y / 2, -0.03, g); };
  plac(-2.05, -2.95, -0.2, 1.15, 'information placard', '#2E4566');
  const rep = prop('replica bulb board', -3.1, -3.0, 0.2, 1.05); mesh(box(0.45, 0.26, 0.05), M('#7A5434'), 0, 0, 0, rep); for (let k = 0; k < 4; k++) mesh(new THREE.SphereGeometry(0.035, 10, 8), E('#FFE8A0', 0.8), -0.16 + k * 0.11, 0.04, 0.05, rep); mesh(box(0.05, 1.05, 0.05), M('#33363B'), 0, -0.52, 0, rep);
  const pq = prop('brass plaque', -2.6, -3.2, 0, 0.85); mesh(box(0.5, 0.2, 0.02), M('#C9A040', { metalness: 0.3, emissive: C('#4A3A10'), emissiveIntensity: 0.5 }), 0, 0, 0, pq);
  const shadowP = mesh(new THREE.PlaneGeometry(0.6, 1.6), new THREE.MeshBasicMaterial({ color: C('#000000'), transparent: true, opacity: 0.07, depthWrite: false }), 0, 1.6, -3.18); atmo('a visitor shadow passing');
  sweep.push(dust([-3.4, 1.0, -3.1, -1.8, 2.6, -2.0], 50, 0.003));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); shadowP.position.x = mix(-1.6, -3.6, sm(2, 6.5, t));
    camera.position.set(mix(-2.05, -2.2, e), 1.6, mix(-0.3, -0.6, e)); camera.lookAt(-2.6, 1.55, -3.3); camera.fov = 40; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- E03: the control room
if (S === 'E03') {
  indoorLight({ hemi: 2.1, sun: 1.5, exp: 1.4, bg: '#C8D6E2', sky: '#FFF3E0', ground: '#6A6A70' }); vibrance(1.35); sun.position.set(4, 7, 5);
  const wallM = new THREE.MeshStandardMaterial({ map: wallpaper('#C9D4C8', 'rgba(60,90,80,0.45)', [10, 4]) });
  room(9, 8, 3.4, { wall: wallpaper('#C9D4C8', 'rgba(60,90,80,0.45)', [10, 4]), lower: paneled('#4E6E7A', [8, 1]), floor: tiles('#A8A49A', '#7E7A70', [10, 9]), ceil: metalT('#B8BCC0'), open: true, noBack: true });
  winWall(-4, 9, 3.4, [[-2.9, 2.2, 1.6, 1.2], [2.9, 2.2, 1.6, 1.2]], wallM); outside(false);
  const con = prop('control console', 0, -1.6, 0); hero(con); const cm = new THREE.MeshStandardMaterial({ map: metalT('#5E8A82') });
  mesh(box(3.0, 0.8, 0.8), cm, 0, 0.4, 0, con); const top = mesh(box(3.0, 0.06, 0.6), new THREE.MeshStandardMaterial({ map: dialT(8) }), 0, 0.92, -0.15, con); top.rotation.x = 0.5; mesh(box(3.0, 0.9, 0.12), new THREE.MeshStandardMaterial({ map: dialT(7) }), 0, 1.5, -0.45, con);
  const big = prop('main power dial', 0, -1.95, 0, 1.55); mesh(new THREE.CircleGeometry(0.2, 24), M('#F6F1E7'), 0, 0, 0.0, big); mesh(new THREE.TorusGeometry(0.2, 0.02, 6, 24), M('#C9A040', { metalness: 0.3 }), 0, 0, 0.0, big); const needle = mesh(box(0.012, 0.17, 0.01).translate(0, 0.08, 0), M('#B65E48'), 0, 0, 0.012, big);
  const lamps = []; for (let k = 0; k < 10; k++) lamps.push(mesh(new THREE.SphereGeometry(0.025, 8, 6), E(pick(['#FF5A3A', '#7DFF6A', '#FFD040']), 1.5), -1.4 + k * 0.31, 1.98, -1.95)); atmo('lamps blinking'); atmo('dial needle rising');
  const ops = [scientist({ top: '#F6F1E7' }), scientist({ top: '#8C847A' }), scientist({ top: '#4A5A6A', height: 1.82 })]; ops[0].position.set(-0.6, 0, -0.8); ops[0].rotation.y = Math.PI; ops[1].position.set(0.75, 0, -0.8); ops[1].rotation.y = Math.PI; chair(-0.6, -0.65, Math.PI, '#3B4A50', 'operator chair'); chair(0.75, -0.65, Math.PI, '#3B4A50', 'second operator chair'); ops[2].position.set(2.4, 0, -0.2); ops[2].rotation.y = -2.2;
  for (const [x, nm] of [[-3.9, 'instrument rack'], [3.9, 'second instrument rack']]) { const r = prop(nm, x, -2.6, 0); mesh(box(1.0, 2.4, 0.5), new THREE.MeshStandardMaterial({ map: dialT(4) }), 0, 1.2, 0, r); }
  const clock = prop('wall clock at 1:50', 0.9, -3.95, 0, 2.6); mesh(new THREE.CircleGeometry(0.22, 24), M('#F6F1E7'), 0, 0, 0, clock); mesh(new THREE.TorusGeometry(0.22, 0.025, 6, 24), M('#1E2228'), 0, 0, 0, clock); mesh(box(0.02, 0.12, 0.01).translate(0, 0.06, 0), M('#1E2228'), 0, 0, 0.01, clock).rotation.z = -1.0; mesh(box(0.015, 0.18, 0.01).translate(0, 0.09, 0), M('#1E2228'), 0, 0, 0.012, clock).rotation.z = 0.9;
  const cb = prop('chalkboard', -0.8, -3.95, 0, 2.4); mesh(new THREE.PlaneGeometry(1.2, 0.8), new THREE.MeshStandardMaterial({ map: chalkT(false) }), 0, 0, 0, cb);
  const tp = prop('teleprinter', -2.6, -1.2, 0.4); mesh(box(0.6, 0.8, 0.5), M('#8C847A'), 0, 0.4, 0, tp); mesh(box(0.5, 0.25, 0.4), M('#5A6A70'), 0, 0.92, 0, tp); mesh(box(0.3, 0.3, 0.01), M('#FFF8EA'), 0, 1.2, -0.1, tp);
  const fc = prop('filing cabinet', 3.4, -1.0, -0.5); mesh(box(0.5, 1.3, 0.6), M('#6E747C'), 0, 0.65, 0, fc); for (let k = 0; k < 4; k++) mesh(box(0.2, 0.03, 0.02), M('#C9C3B8'), 0, 0.2 + k * 0.32, 0.31, fc);
  const desk = table(-1.4, 0.7, 1.4, 0.7, 0.76, 0.2, '#6E4A2E', 'logbook desk'); papers(desk, 0, 0.79, 0, 3, 0.3); { const g = prop('coffee mug', -1.05, 0.85, 0, 0.79); mesh(new THREE.CylinderGeometry(0.045, 0.04, 0.1, 12), M('#F6F1E7'), 0, 0.05, 0, g); } { const g = prop('logbook', -1.6, 0.65, 0.3, 0.79); mesh(box(0.3, 0.03, 0.22), M('#2E4566'), 0, 0.015, 0, g); }
  chair(0.5, 1.6, Math.PI + 0.3, '#3B4A50', 'chair back'); { const g = prop('coat rack with a hat', 1.05, 1.0, 0); mesh(new THREE.CylinderGeometry(0.03, 0.05, 1.8, 8), M('#5A3A22'), 0, 0.9, 0, g); mesh(box(0.42, 0.75, 0.16), M('#8C3A2E'), 0.05, 1.3, 0.08, g); mesh(new THREE.CylinderGeometry(0.16, 0.18, 0.04, 12), M('#3B3A3A'), 0, 1.82, 0, g); mesh(new THREE.CylinderGeometry(0.1, 0.11, 0.12, 12), M('#3B3A3A'), 0, 1.9, 0, g); }
  update = (t, u, e) => { sitPose(ops[0], t); sitPose(ops[1], t + 1); standPose(ops[2], t + 2); ops[0].userData.arms[1].rotation.x = -1.1 - 0.3 * sm(1, 2, t); ops[2].userData.hd.rotation.y = 0.4 * Math.sin(t * 0.7); needle.rotation.z = mix(1.2, -0.7, sm(1.5, 5.5, t)) + 0.03 * Math.sin(t * 11);
    lamps.forEach((l, k) => (l.visible = Math.sin(t * (1.3 + k * 0.37) + k) > -0.3));
    camera.position.set(mix(0.9, 0.7, e), 2.0, mix(2.7, 2.2, e)); camera.lookAt(0, 1.3, -1.7); camera.fov = 48; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- E02 and E06: the building in the desert
function ebrBuilding(today) { const b = prop('the EBR-I building', 0, 0, 0); const brick = tex(256, 256, (g) => { g.fillStyle = today ? '#C9B89A' : '#BFAE90'; g.fillRect(0, 0, 256, 256); for (let y = 0; y < 256; y += 16) { g.fillStyle = 'rgba(90,70,50,0.45)'; g.fillRect(0, y, 256, 2); for (let x = (y / 16) % 2 * 16; x < 256; x += 32) g.fillRect(x, y, 2, 16); } for (let i = 0; i < 900; i++) { g.fillStyle = pick(['rgba(0,0,0,0.12)', 'rgba(255,255,255,0.15)']); g.fillRect(rnd() * 256, rnd() * 256, 3, 2); } }, [8, 3]);
  const bm = new THREE.MeshStandardMaterial({ map: brick }); mesh(box(30, 9, 16), bm, 0, 4.5, 0, b); mesh(box(14, 6, 12), bm, 18, 3, 1, b); mesh(box(30.6, 0.5, 16.6), M('#8C847A'), 0, 9.2, 0, b);
  for (let k = 0; k < 10; k++) { mesh(box(1.4, 2.0, 0.1), M('#3A4A5A'), -12.5 + k * 2.8, 6, 8.02, b); mesh(box(1.4, 2.0, 0.1), M('#3A4A5A'), -12.5 + k * 2.8, 2.6, 8.02, b); } mesh(box(3, 3.6, 0.1), M('#8C3A2E'), 18, 1.8, 7.05, b);
  const st = mesh(new THREE.CylinderGeometry(1.0, 1.4, 34, 14), new THREE.MeshStandardMaterial({ map: metalT('#B9BEC4') }), -10, 17, -3, b); for (let k = 0; k < 4; k++) mesh(new THREE.CylinderGeometry(1.45 - k * 0.1, 1.45 - k * 0.1, 0.6, 14), M('#B65E48'), -10, 22 + k * 3.5, -3, b);
  mesh(box(2.2, 1.6, 0.12), canvasTexM(), 6, 7.0, 8.08, b); return b; }
function canvasTexM() { return new THREE.MeshStandardMaterial({ map: canvasTex(128, 96, (c) => { c.fillStyle = '#2E4566'; c.fillRect(0, 0, 128, 96); c.fillStyle = '#F6F1E7'; c.font = 'bold 34px sans-serif'; c.fillText('EBR-I', 14, 58); c.fillRect(10, 72, 108, 6); }) }); }
function desertSet(CAM, TGT, today) { const at = aim(CAM, TGT);
  const gT = tex(512, 512, (g) => { g.fillStyle = today ? '#B8A880' : '#C8C0A8'; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 90; i++) { g.fillStyle = today ? pick(['rgba(150,130,90,0.4)', 'rgba(200,190,150,0.4)']) : pick(['rgba(250,250,255,0.75)', 'rgba(170,160,130,0.45)', 'rgba(255,255,255,0.6)']); g.beginPath(); g.ellipse(rnd() * 512, rnd() * 512, 30 + rnd() * 70, 14 + rnd() * 30, rnd() * 3, 0, 7); g.fill(); } for (let i = 0; i < 6000; i++) { g.fillStyle = pick(['rgba(90,90,60,0.5)', 'rgba(130,140,100,0.5)', 'rgba(255,255,255,0.5)', 'rgba(110,90,60,0.4)']); g.fillRect(rnd() * 512, rnd() * 512, 2 + rnd() * 3, 2); } }, [120, 120]); ground(gT, 1200, 1200);
  const sageM = M('#FFFFFF', { flatShading: true }); const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.5, 0), sageM, 3000); world.add(im); const o = new THREE.Object3D(); const sc = today ? [C('#6E8A52'), C('#9AA868'), C('#5A7244')] : [C('#6E7E5A'), C('#8A9A6A'), C('#5A6A4A')];
  for (let i = 0; i < 3000; i++) { const [x, z] = i < 2000 ? at(2 + rnd() * 160, (rnd() - 0.5) * 2.6) : [(rnd() - 0.5) * 600, (rnd() - 0.5) * 600]; if (Math.abs(x) < 24 && z > -12 && z < 14) { o.scale.setScalar(0); } else o.scale.set(0.35 + rnd() * 0.4, 0.3 + rnd() * 0.3, 0.35 + rnd() * 0.4); o.position.set(x, 0.12, z); o.rotation.set(rnd(), rnd() * 3, rnd()); o.updateMatrix(); im.setMatrixAt(i, o.matrix); im.setColorAt(i, sc[i % 3]); }
  atmo('sage swaying'); const road = mesh(new THREE.PlaneGeometry(6, 400), M(today ? '#4A4E54' : '#8C8A84'), 0, 0.02, 0); road.rotation.x = -Math.PI / 2; road.rotation.z = 0.5; road.position.set(30, 0.02, 30); road.castShadow = false;
  for (let k = 0; k < 9; k++) { const g = prop('power pole', -50 + k * 14, 26 - k * 2, 0); mesh(new THREE.CylinderGeometry(0.15, 0.2, 10, 6), M('#6E4A2E'), 0, 5, 0, g); mesh(box(2.4, 0.15, 0.15), M('#6E4A2E'), 0, 9.4, 0, g); }
  { const g = prop('water tank', 32, -18); mesh(new THREE.CylinderGeometry(3, 3, 4, 14), M('#C9C3B8'), 0, 14, 0, g); for (const [a, b2] of [[-2, -2], [2, -2], [-2, 2], [2, 2]]) mesh(box(0.3, 12, 0.3), M('#6E747C'), a, 6, b2, g); }
  { const g = prop('guard hut', 22, 18, 0.3); mesh(box(2.4, 2.6, 2.4), M('#E8E4DA'), 0, 1.3, 0, g); mesh(box(2.8, 0.2, 2.8), M('#8C3A2E'), 0, 2.7, 0, g); mesh(box(1.4, 0.8, 0.05), M('#3A4A5A'), 0, 1.7, 1.21, g); }
  hills(0, -240, 160, 9, today ? ['#9A8A6A', '#A89878', '#8C7E62'] : ['#B8B4AC', '#C8C4BC', '#A8A49A'], 'buttes');
  { const g = prop('Big Southern Butte', -180, -420); const m = mesh(blob(90, 2, 0.12), M(today ? '#8C7E62' : '#A8A4A0', { flatShading: true }), 0, -10, 0, g); m.scale.set(1.6, 0.5, 1); m.castShadow = false; if (!today) { const cap = mesh(blob(60, 1, 0.1), M('#F6F6F2', { flatShading: true }), 0, 22, 0, g); cap.scale.set(1.4, 0.35, 0.9); } }
  { const g = prop('far mountains', 200, -600); for (let k = 0; k < 6; k++) { const m = mesh(new THREE.ConeGeometry(70, 80, 5), M(pick(['#8C94A4', '#9AA2B0', '#7E8698']), { flatShading: true }), -200 + k * 90, 30, 0, g); m.castShadow = false; if (!today) { const c = mesh(new THREE.ConeGeometry(28, 32, 5), M('#F6F6F2', { flatShading: true }), -200 + k * 90, 56, 0, g); c.castShadow = false; } } }
  // midground and background along the view (SKILL.md 3A)
  const mids = today ? ['visitor shelter', 'picnic tables', 'interpretive kiosk', 'tour bus', 'restroom block', 'shade awning'] : ['tool shed', 'fuel trailer', 'transformer yard', 'workers hut', 'site bus', 'coal and gravel pile'];
  mids.forEach((nm, k) => { const [x, z] = at(70 + k * 16, (k % 2 ? 1 : -1) * (0.45 + 0.1 * (k % 3))); if (Math.abs(x) < 26 && z > -14 && z < 14) return; const g = prop(nm, x, z, rnd() * 3); const col = pick(['#E8E4DA', '#B65E48', '#2E4566', '#C9C3B8', '#F2B53A']);
    if (nm.includes('pile')) { const m = mesh(blob(3, 1, 0.3), M('#5A5650', { flatShading: true }), 0, 0, 0, g); m.scale.y = 0.5; } else if (nm.includes('bus') || nm.includes('trailer')) { mesh(box(9, 2.6, 2.5), M(col), 0, 1.7, 0, g); for (let q = 0; q < 5; q++) mesh(box(1.1, 0.8, 0.05), M('#3A4A5A'), -3.4 + q * 1.7, 2.2, 1.26, g); } else if (nm.includes('picnic') || nm.includes('awning')) { mesh(box(5, 0.15, 3), M(col), 0, 2.6, 0, g); for (const [a2, b2] of [[-2.3, -1.3], [2.3, -1.3], [-2.3, 1.3], [2.3, 1.3]]) mesh(box(0.15, 2.6, 0.15), M('#6E4A2E'), a2, 1.3, b2, g); } else { mesh(box(5, 3, 4), M(col), 0, 1.5, 0, g); mesh(box(5.4, 0.3, 4.4), M('#5A5650'), 0, 3.1, 0, g); mesh(box(1, 2, 0.05), M('#3B2A20'), 0, 1, 2.02, g); } });
  [['far ranch house', 260, -0.4], ['transmission towers', 330, 0.3], ['far water tower', 420, -0.1], ['distant butte', 520, 0.5], ['Big Southern Butte', 650, -0.45], ['far snowy range', 800, 0.1]].forEach(([nm, d, l]) => { const [x, z] = at(d, l); const g = prop(nm, x, z, 0);
    if (nm.includes('butte') || nm.includes('Butte') || nm.includes('range')) { const m = mesh(blob(40 + d * 0.06, 2, 0.12), M(pick(today ? ['#8C7E62', '#9A8A6A'] : ['#A8A4A0', '#B8B4AC']), { flatShading: true }), 0, -8, 0, g); m.scale.set(1.8, 0.5, 1); m.castShadow = false; if (!today) { const c = mesh(blob(28 + d * 0.04, 1, 0.1), M('#F6F6F2', { flatShading: true }), 0, 8 + d * 0.02, 0, g); c.scale.set(1.5, 0.35, 0.9); c.castShadow = false; } }
    else if (nm.includes('towers')) for (let q = 0; q < 4; q++) { mesh(new THREE.ConeGeometry(2.5, 22, 4), M('#8C949C'), q * 30, 11, 0, g); }
    else if (nm.includes('water')) { mesh(new THREE.CylinderGeometry(4, 4, 5, 12), M('#C9C3B8'), 0, 18, 0, g); mesh(new THREE.CylinderGeometry(0.6, 0.6, 16, 6), M('#6E747C'), 0, 8, 0, g); }
    else { mesh(box(10, 5, 8), M('#B65E48'), 0, 2.5, 0, g); mesh(box(11, 0.6, 9), M('#5A5650'), 0, 5.2, 0, g); } });
  puffs(at, CAM.y, 0, 30, 260, 900, 4, 40); return at; }
function car(x, z, ry, col, name) { const g = prop(name, x, z, ry); mesh(box(4.8, 0.8, 1.9), M(col), 0, 0.7, 0, g); const t = mesh(box(2.6, 0.7, 1.7), M(col), -0.2, 1.45, 0, g); mesh(box(2.4, 0.5, 1.72), M('#3A4A5A'), -0.2, 1.45, 0, g); for (const [a, b2] of [[-1.5, -0.95], [1.5, -0.95], [-1.5, 0.95], [1.5, 0.95]]) { const w = mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.25, 12), M('#1E2228'), a, 0.38, b2, g); w.rotation.x = Math.PI / 2; } mesh(box(0.1, 0.3, 1.6), M('#C9C3B8', { metalness: 0.6 }), 2.45, 0.6, 0, g); return g; }

if (S === 'E02' || S === 'E06') {
  const today = S === 'E06';
  richSky(today ? ['#2A72C2', '#4A90DA', '#7FB6E6', '#C4DEF0'] : ['#5A86B8', '#7A9EC8', '#A6BED8', '#DCE4EA'], 700); scene.fog = new THREE.Fog(C(today ? '#D6E6EE' : '#E2E8EC'), 200, 1100); wideLight(); hemi.intensity = today ? 1.1 : 1.25; renderer.toneMappingExposure = today ? 0.95 : 0.9; contrast(0.55); vibrance(today ? 1.2 : 1.3);
  const CAM = today ? V(28, 3.2, 52) : V(-26, 3.0, 50), TGT = today ? V(0, 7, 0) : V(0, 8, 0);
  const b = ebrBuilding(today); hero(b); const at = desertSet(CAM, TGT, today); shadowBox(0, 10, 60, [0.5, 1, 0.6]);
  if (!today) {
    car(14, 14, 0.2, '#2E4566', '1951 sedan'); car(8, 16, 0.1, '#7A2E3A', 'second sedan'); car(-16, 15, -0.2, '#4E6A4A', 'pickup truck');
    { const [x, z] = at(5.5, -0.42); const g = prop('fence post with wire', x, z, 0.4); mesh(box(0.15, 1.4, 0.15), M('#6E4A2E'), 0, 0.7, 0, g); for (const y of [0.5, 0.9, 1.25]) mesh(box(6, 0.015, 0.015), M('#8C949C'), 2.9, y, 0, g); }
    { const [x, z] = at(7.5, 0.4); const g = prop('road sign in the snow', x, z, -0.6); mesh(box(0.08, 2.0, 0.08), M('#6E747C'), 0, 1.0, 0, g); mesh(box(1.1, 0.7, 0.04), new THREE.MeshStandardMaterial({ map: canvasTex(64, 40, (c) => { c.fillStyle = '#F2D23A'; c.fillRect(0, 0, 64, 40); c.fillStyle = '#1E2228'; c.fillRect(6, 8, 52, 5); c.fillRect(6, 20, 36, 5); c.fillRect(6, 30, 44, 4); }) }), 0, 1.8, 0, g); }
    { const [x, z] = at(4.0, 0.1); const g = prop('sagebrush clump', x, z); for (let k = 0; k < 4; k++) mesh(new THREE.IcosahedronGeometry(0.35, 0), M(pick(['#8A9478', '#A8B09A']), { flatShading: true }), (k - 1.5) * 0.4, 0.25, (k % 2) * 0.3, g); }
    sweep.push(crowd([[-10, 12, 10, 12], [12, 6, 24, 6]], 2, 'workers walking', { top: '#4A5A6A', bottom: '#33363B', longHair: false, hat: 'fedora', hatCol: '#3B3A3A' }));
    const steam = []; for (let i = 0; i < 26; i++) { const s = mesh(blob(1.2, 1, 0.3), M('#F6F6F2', { transparent: true, opacity: 0.6, flatShading: true }), 0, 0, 0); s.castShadow = false; steam.push(s); } atmo('steam from the stack');
    sweep.push(crows(5, V(-60, 30, -40), V(40, 36, -10), 0.2, 7, 0));
    update = (t, u, e) => { sweep.forEach((f) => f(t)); steam.forEach((s, k) => { const p = (t * 0.12 + k / 26) % 1; s.position.set(-10 + p * 18, 35 + p * 10, -3 + p * 4); s.scale.setScalar(0.6 + p * 2.4); s.material.opacity = 0.6 * (1 - p); });
      camera.position.set(mix(CAM.x, CAM.x + 3, e), CAM.y, mix(CAM.z, CAM.z - 4, e)); camera.lookAt(TGT); camera.fov = 56; camera.updateProjectionMatrix(); };
  } else {
    for (const [x, z, nm] of [[-24, 14, 'aircraft reactor test rig HTRE-2'], [-6, 18, 'aircraft reactor test rig HTRE-3']]) { const g = prop(nm, x, z, 0.1); mesh(box(14, 0.8, 3), M('#33363B'), 0, 0.9, 0, g); for (let k = -2; k <= 2; k++) for (const sz of [-1.2, 1.2]) { const w = mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.2, 12), M('#1E2228'), k * 2.8, 0.45, sz, g); w.rotation.x = Math.PI / 2; }
      const c = mesh(new THREE.CylinderGeometry(2.0, 2.0, 9, 18), new THREE.MeshStandardMaterial({ map: metalT('#C9C3B8') }), 0, 3.6, 0, g); c.rotation.z = Math.PI / 2; mesh(new THREE.CylinderGeometry(1.4, 2.0, 2, 18), M('#B65E48'), 5.4, 3.6, 0, g).rotation.z = Math.PI / 2; for (const sx of [-3, 3]) mesh(box(0.4, 2, 2.6), M('#6E747C'), sx, 2.0, 0, g); }
    car(16, 22, 0.4, '#E8E4DA', 'parked car'); car(22, 26, 0.5, '#B65E48', 'second parked car');
    { const [x, z] = at(6.0, 0.45); const g = prop('National Historic Landmark sign', x, z, -0.5); mesh(box(0.1, 1.2, 0.1), M('#5A3A22'), -0.8, 0.6, 0, g); mesh(box(0.1, 1.2, 0.1), M('#5A3A22'), 0.8, 0.6, 0, g); mesh(box(2.0, 1.1, 0.08), new THREE.MeshStandardMaterial({ map: canvasTex(128, 70, (c) => { c.fillStyle = '#5A3A22'; c.fillRect(0, 0, 128, 70); c.fillStyle = '#F2D23A'; c.font = 'bold 15px sans-serif'; c.fillText('EBR-I', 44, 22); c.fillStyle = '#F6F1E7'; for (let l = 0; l < 4; l++) c.fillRect(12, 32 + l * 8, 104 - l * 14, 3); }) }), 0, 1.6, 0, g); }
    { const [x, z] = at(4.5, -0.3); const g = prop('sagebrush clump', x, z); for (let k = 0; k < 4; k++) mesh(new THREE.IcosahedronGeometry(0.4, 0), M(pick(['#7E8E6A', '#9AA888']), { flatShading: true }), (k - 1.5) * 0.45, 0.28, (k % 2) * 0.3, g); }
    sweep.push(crowd([[2, 12, 22, 14], [-18, 10, -2, 11], [6, 16, 11, 26]], 3, 'tourists walking'));
    const fam = idlers([[-12, 11, 0.5], [-11, 11.6, 0.2], [-3, 12, -0.3]]); sweep.push(fam.upd);
    sweep.push(flag(10, 12, 0, 9, ['#B65E48', '#F6F1E7', '#2E4566'], 'flag waving'));
    sweep.push(crows(5, V(-60, 30, -40), V(40, 36, -10), 0.2, 7, 0));
    update = (t, u, e) => { sweep.forEach((f) => f(t)); const a = D(mix(-4, 4, e)); const r = Math.hypot(CAM.x, CAM.z), a0 = Math.atan2(CAM.x, CAM.z); camera.position.set(Math.sin(a0 + a) * r, CAM.y, Math.cos(a0 + a) * r); camera.lookAt(TGT); camera.fov = 54; camera.updateProjectionMatrix(); };
  }
}

run(update);
