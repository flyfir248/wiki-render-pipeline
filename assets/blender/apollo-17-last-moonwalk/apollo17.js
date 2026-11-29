// Apollo 17: "The Last Time Anyone Walked on the Moon". On This Day Short for 11 Dec 2026, wbt_kit.js + wbt_common.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the valley, lander, rover, spacecraft and crew are stylised.
// Facts (Wikipedia "Apollo 17", read 29 Nov 2026): launched 7 Dec 1972; LM Challenger landed in Taurus-Littrow 11 Dec 1972, 19:54 UTC;
//   Cernan (commander) and Schmitt (geologist) on the surface, Evans in CSM America; three EVAs, about 22 h outside; LRV drove 35.7 km;
//   orange volcanic soil at Shorty crater; the Blue Marble photo was taken on the way out; Challenger lifted off 14 Dec 1972.
// Colour meaning: gold foil = the lander; orange = the volcanic soil; blue = Earth, home.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// A01 hook, WIDE (+8 deg, 54 deg FOV, slow push). Location: Taurus-Littrow valley floor beside Challenger, EVA 3.
//   Foreground: two rocks, a hand-tool carrier, a sample bag. Hero: Cernan by the flag.
//   Midground: Challenger, the rover, the experiment station and its instruments, Schmitt walking, boulders, a crater rim.
//   Background: the South Massif, the North Massif, Family Mountain, Earth low in the sky, stars. Atmosphere: dust kicked up, Earth turning.
// A02 the landing, WIDE (+6 deg, 56 deg FOV, tilt down with the lander). Location: the valley floor, 11 Dec 1972.
//   Foreground: boulders and a small crater rim. Hero: Challenger descending on its engine.
//   Midground: boulders, crater rims, a scarp ridge. Background: the massifs, Earth, stars. Atmosphere: dust sheet blowing out, engine glow.
// A03 the drive, MEDIUM (+6 deg, 50 deg FOV, tracking alongside). Location: the valley floor, EVA 2.
//   Foreground: rocks passing by. Hero: the rover with both astronauts. Midground: boulders, crater rims, Challenger far off.
//   Background: the massifs, Earth, stars. Atmosphere: dust arcs off the wheels, the antenna wobbling.
// A04 orange soil, MEDIUM (+10 deg, 48 deg FOV, push-in). Location: the rim of Shorty crater, EVA 2.
//   Foreground: a rock, the scoop tool. Hero: Schmitt kneeling at the orange trench.
//   Midground: Cernan with a camera, the parked rover, the crater bowl, boulders, a gnomon. Background: massifs, Earth, stars.
//   Atmosphere: soil trickling off the scoop, dust puffs.
// A05 the Blue Marble, CLOSE (+4 deg, 44 deg FOV, slow arc). Location: space, on the way out, 7 Dec 1972.
//   Hero: the command and service module America. Midground: the spent third stage, four drifting panels.
//   Background: the whole Earth, the Moon far off, the Sun, stars. Atmosphere: thruster puffs, panels tumbling, Earth turning.
// A06 payoff, WIDE (+6 deg, 54 deg FOV, tilt up). Location: the landing site, 14 Dec 1972, from the rover's TV camera.
//   Foreground: rocks, the rover's front. Hero: Challenger's top half lifting off.
//   Midground: the descent stage left behind, the flag, the experiment station, boulders. Background: massifs, Earth, stars.
//   Atmosphere: foil sparks flying, exhaust glow, dust.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, sitPose, prop, run, hero, atmo, composer } from './wbt_kit.js';
import { aim, contrast } from './wbt_common.js';

const S = SHOT;
window.SHOT_SIZE = { A01: 'wide', A02: 'wide', A03: 'medium', A04: 'medium', A05: 'close', A06: 'wide' }[S] || 'wide';
let update = () => {};
const sweep = [];
camera.near = 0.1; camera.far = 8000; camera.updateProjectionMatrix();
const SUIT = '#F2F0EA', FOIL = '#E0A93A', ORANGE = '#E07A2E', REG = '#CDB898';

// ---------------------------------------------------------------- the Moon
const regT = canvasTex(1024, 1024, (c) => { c.fillStyle = REG; c.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 26000; i++) { const x = rnd() * 1024, y = rnd() * 1024, w = 2 + rnd() * 7, h = 2 + rnd() * 5; c.fillStyle = `rgba(80,70,60,${0.35 + rnd() * 0.35})`; c.fillRect(x + 1, y + 1, w, h); c.fillStyle = `rgba(250,244,230,${0.35 + rnd() * 0.4})`; c.fillRect(x, y, w * 0.8, h * 0.6); }
  for (let i = 0; i < 90; i++) { const x = rnd() * 1024, y = rnd() * 1024, r = 8 + rnd() * 50; c.strokeStyle = 'rgba(60,52,44,0.55)'; c.lineWidth = 3 + r * 0.15; c.beginPath(); c.arc(x, y, r, 0.4, 3.6); c.stroke(); c.strokeStyle = 'rgba(255,250,240,0.6)'; c.beginPath(); c.arc(x, y, r, 3.6, 6.7); c.stroke(); } });
regT.wrapS = regT.wrapT = THREE.RepeatWrapping; regT.repeat.set(300, 300); regT.anisotropy = 8;
function moonGround() { const g = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000), new THREE.MeshStandardMaterial({ map: regT, roughness: 0.97 })); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; world.add(g); }
function moonSky() { scene.fog = new THREE.Fog(C('#B9AE9C'), 600, 5200);
  scene.background = canvasTex(4, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#323E5C'); gr.addColorStop(0.7, '#4A5878'); gr.addColorStop(1, '#7A86A0'); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); });
  hemi.intensity = 1.25; hemi.color.set('#DCE6F7'); hemi.groundColor.set('#B8A88E'); sun.intensity = 3.0; sun.color.set('#FFF2DC'); sun.position.set(-30, 18, 20); fill.intensity = 0.9; fill.color.set('#C9D6F0'); renderer.toneMappingExposure = 1.12; }
function starfield(n = 40000, r = 6000) { const g = new THREE.Group(); world.add(g); const p = new Float32Array(n * 3), col = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const u = rnd() * 2 - 1, a = rnd() * 6.283, s = Math.sqrt(1 - u * u); p.set([Math.cos(a) * s * r, (S === 'A05' ? u : Math.abs(u)) * r, Math.sin(a) * s * r], i * 3); const c = C(rnd() < 0.2 ? '#FFE2B8' : rnd() < 0.3 ? '#BFD8F0' : '#FFFFFF').multiplyScalar(0.6 + rnd() * 0.6); col.set([c.r, c.g, c.b], i * 3); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(p, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  g.add(new THREE.Points(geo, new THREE.PointsMaterial({ size: 2.2, sizeAttenuation: false, vertexColors: true, fog: false }))); return g; }
const earthT = canvasTex(1024, 512, (c) => { c.fillStyle = '#4A82B4'; c.fillRect(0, 0, 1024, 512); const land = (x, y, w, h, col) => { c.fillStyle = col; c.beginPath(); for (let k = 0; k < 14; k++) { const a = k / 14 * 6.283, rr = 0.75 + 0.35 * Math.sin(k * 2.7 + x); c.lineTo(x + Math.cos(a) * w * rr, y + Math.sin(a) * h * rr); } c.fill(); };
  land(520, 210, 90, 120, '#A8814E'); land(540, 330, 50, 70, '#6E8F4A'); land(620, 120, 80, 40, '#C9A66B'); land(700, 300, 30, 50, '#8A6A4A'); land(300, 180, 60, 90, '#6E8F4A');
  c.fillStyle = '#F6F9FA'; c.fillRect(0, 470, 1024, 42); c.fillRect(0, 0, 1024, 20);
  for (let i = 0; i < 420; i++) { const x = rnd() * 1024, y = 30 + rnd() * 450, a = rnd() * 6.28; c.fillStyle = `rgba(255,255,255,${0.25 + rnd() * 0.4})`; c.beginPath(); c.ellipse(x, y, 10 + rnd() * 40, 4 + rnd() * 10, a * 0.15, 0, 6.283); c.fill(); } });
function earth(x, y, z, r, name = 'Earth') { const g = prop(name, x, z, 0, y); const m = mesh(new THREE.SphereGeometry(r, 32, 20), new THREE.MeshStandardMaterial({ map: earthT, emissive: C('#FFFFFF'), emissiveMap: earthT, emissiveIntensity: 0.35, roughness: 0.8, fog: false }), 0, 0, 0, g); m.castShadow = false; m.rotation.y = 1.4;
  const halo = mesh(new THREE.SphereGeometry(r * 1.04, 32, 20), new THREE.MeshBasicMaterial({ color: '#9FD0F5', transparent: true, opacity: 0.25, side: THREE.BackSide, fog: false }), 0, 0, 0, g); halo.castShadow = false;
  sweep.push((t) => (m.rotation.y = 1.4 + t * 0.03)); atmo('Earth turning'); return g; }
function massif(x, z, r, h, name, col = '#A99D8B') { const g = prop(name, x, z, rnd() * 6); const geo = new THREE.SphereGeometry(r, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2); const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) { const k = 0.85 + 0.3 * Math.sin(pos.getX(i) * 0.013 + pos.getZ(i) * 0.02) * Math.cos(pos.getZ(i) * 0.011); pos.setY(i, pos.getY(i) * k); } geo.computeVertexNormals();
  const mt = new THREE.MeshStandardMaterial({ map: regT.clone(), color: C(col), roughness: 1, flatShading: true }); mt.map.repeat.set(60, 24); mt.map.needsUpdate = true; const m = new THREE.Mesh(geo, mt); m.scale.y = h / r; m.receiveShadow = true; g.add(m); return g; }
function valley(at) { massif(-900, -1800, 900, 700, 'South Massif'); massif(1300, -1500, 800, 820, 'North Massif', '#B3A794'); massif(-1900, -500, 700, 420, 'Sculptured Hills', '#BBAE98'); massif(2400, -300, 600, 380, 'East Massif');
  massif(200, -2800, 700, 520, 'Family Mountain', '#9E9384'); for (let i = 0; i < 4; i++) { const [x, z] = at(mix(900, 1500, rnd()), (rnd() - 0.5) * 2.6); massif(x, z, 200 + rnd() * 200, 60 + rnd() * 60, 'ridge'); } }
const KEEP = (x, z) => S === 'A01' && x > -11 && x < 6 && z > -16 && z < -2; function rock(x, z, s = 1, name = 'boulder') { if (name === 'boulder' && KEEP(x, z)) return null; const g = prop(name, x, z, rnd() * 6); const m = mesh(new THREE.DodecahedronGeometry(s, 0), M(['#9A8F80', '#B1A590', '#8C8274', '#A89B86'][Math.floor(rnd() * 4)], { flatShading: true, roughness: 1 }), 0, s * 0.45, 0, g); m.scale.set(1, 0.6 + rnd() * 0.3, 0.8 + rnd() * 0.4); m.rotation.set(rnd(), rnd(), rnd()); return g; }
function craterRim(x, z, r, name = 'crater rim') { const g = prop(name, x, z); const m = mesh(new THREE.TorusGeometry(r, r * 0.16, 4, 22), M('#B6A891', { flatShading: true, roughness: 1 }), 0, 0, 0, g); m.rotation.x = -Math.PI / 2; m.scale.z = 0.5;
  const fl = new THREE.Mesh(new THREE.CircleGeometry(r * 0.95, 22), new THREE.MeshStandardMaterial({ color: '#A39580', roughness: 1 })); fl.rotation.x = -Math.PI / 2; fl.position.y = 0.02; g.add(fl); return g; }
function scatter(at, n, d0, d1, s0, s1, spread = 2.6) { for (let i = 0; i < n; i++) { const [x, z] = at(mix(d0, d1, rnd()), (rnd() - 0.5) * spread); rock(x, z, mix(s0, s1, rnd())); } }

// ---------------------------------------------------------------- the hardware
const foilT = canvasTex(256, 256, (c) => { c.fillStyle = FOIL; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 260; i++) { c.fillStyle = rnd() < 0.5 ? `rgba(255,235,170,${0.2 + rnd() * 0.4})` : `rgba(120,70,10,${0.15 + rnd() * 0.3})`; c.beginPath(); const x = rnd() * 256, y = rnd() * 256; c.moveTo(x, y); c.lineTo(x + rnd() * 30 - 15, y + rnd() * 30 - 15); c.lineTo(x + rnd() * 30 - 15, y + rnd() * 30 - 15); c.fill(); } });
const foilM = new THREE.MeshStandardMaterial({ map: foilT, metalness: 0.55, roughness: 0.4 });
const panelT = canvasTex(256, 256, (c) => { c.fillStyle = '#C3C1B8'; c.fillRect(0, 0, 256, 256); c.strokeStyle = 'rgba(60,60,60,0.45)'; c.lineWidth = 2; for (let x = 0; x < 256; x += 42) c.strokeRect(x + 2, 2 + (x % 84) * 0.5, 38, 120); for (let i = 0; i < 40; i++) { c.fillStyle = 'rgba(40,40,40,0.4)'; c.fillRect(rnd() * 256, rnd() * 256, 4, 4); } });
const panelM = new THREE.MeshStandardMaterial({ map: panelT, metalness: 0.35, roughness: 0.55 });
function lander(name = 'lunar module Challenger') { const g = prop(name, 0, 0); const desc = new THREE.Group(); g.add(desc);
  const oct = mesh(new THREE.CylinderGeometry(2.1, 2.1, 1.7, 8), foilM, 0, 2.1, 0, desc); oct.rotation.y = Math.PI / 8;
  for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + Math.PI / 4, lx = Math.cos(a), lz = Math.sin(a); const leg = mesh(new THREE.CylinderGeometry(0.09, 0.09, 3.4, 6), M('#D9C9A0', { metalness: 0.4 }), lx * 3.0, 1.4, lz * 3.0, desc); leg.rotation.set(lz * 0.5, 0, -lx * 0.5);
    mesh(new THREE.CylinderGeometry(0.45, 0.5, 0.15, 10), M('#D9C9A0', { metalness: 0.4 }), lx * 3.9, 0.08, lz * 3.9, desc); }
  mesh(box(0.8, 0.08, 1.4), M('#B8B2A4'), 2.6, 1.6, 0, desc).rotation.z = -0.5; mesh(new THREE.ConeGeometry(0.7, 1.0, 12, 1, true), M('#5E5A58', { side: THREE.DoubleSide }), 0, 0.9, 0, desc);
  const asc = new THREE.Group(); asc.position.y = 3.0; g.add(asc); const cab = mesh(new THREE.DodecahedronGeometry(1.6, 0), panelM, 0, 1.3, 0, asc); cab.scale.set(1.1, 0.85, 0.9);
  mesh(box(1.4, 0.9, 0.9), M('#33363B'), 0, 1.1, 1.3, asc); for (const s of [-1, 1]) mesh(box(0.4, 0.4, 0.05), M('#22252B', { roughness: 0.2 }), s * 0.35, 1.7, 1.55, asc).rotation.x = -0.4;
  mesh(new THREE.CylinderGeometry(0.6, 0.6, 0.7, 10), M('#9A988F', { metalness: 0.4 }), -1.2, 1.4, -0.5, asc); const dish = mesh(new THREE.SphereGeometry(0.5, 10, 6, 0, Math.PI * 2, 0, 1.0), M(PAL.offwhite, { side: THREE.DoubleSide }), 1.1, 2.9, -0.4, asc); dish.rotation.x = 0.8;
  mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 4), M('#9A988F'), 1.1, 2.4, -0.4, asc); mesh(box(0.6, 0.6, 0.5), foilM, 0, 0.6, -1.1, asc); for (const s of [-1, 1]) mesh(box(0.35, 0.35, 0.35), M('#5E5A58'), s * 1.5, 1.4, 0.4, asc);
  g.userData.asc = asc; g.userData.desc = desc; return g; }
function astronaut(o = {}) { const p = person({ height: 1.8, top: SUIT, bottom: SUIT, skin: '#DCD8CE', shoes: '#C9C3B8', hair: '#BFB9AE', ...o }); const u = p.userData;
  const helm = mesh(new THREE.SphereGeometry(0.2, 14, 10), M(PAL.offwhite, { roughness: 0.3 }), 0, 0.02, 0, u.hd); const vis = mesh(new THREE.SphereGeometry(0.205, 14, 10, -1.1, 2.2, 0.6, 1.4), new THREE.MeshStandardMaterial({ color: '#E8B44A', metalness: 0.9, roughness: 0.15 }), 0, 0.02, 0.0, u.hd); vis.rotation.y = 0;
  mesh(box(0.46, 0.62, 0.26), M('#E9E6DE'), 0, 0.26, -0.24, u.body); mesh(box(0.38, 0.16, 0.22), M('#D9D5CC'), 0, 0.64, -0.24, u.body); mesh(box(0.22, 0.14, 0.12), M('#8C9AA6'), 0, 0.32, 0.17, u.body);
  if (o.commander) u.arms.forEach((a) => mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.06, 6), M('#C8312A'), 0, -0.12, 0, a)); mesh(box(0.16, 0.1, 0.02), M('#2E4566'), 0.1, 0.5, 0.155, u.body); return p; }
function flag(x, z, ry = 0) { const g = prop('flag', x, z, ry); mesh(new THREE.CylinderGeometry(0.025, 0.025, 2.6, 6), M('#D9D5CC', { metalness: 0.5 }), 0, 1.3, 0, g); mesh(new THREE.CylinderGeometry(0.015, 0.015, 1.3, 4), M('#D9D5CC'), 0.65, 2.5, 0, g).rotation.z = Math.PI / 2;
  const ft = canvasTex(192, 104, (c) => { for (let k = 0; k < 13; k++) { c.fillStyle = k % 2 ? '#F6F1E7' : '#B8312F'; c.fillRect(0, k * 8, 192, 8); } c.fillStyle = '#2E4566'; c.fillRect(0, 0, 80, 56); c.fillStyle = '#F6F1E7'; for (let i = 0; i < 30; i++) c.fillRect(6 + (i % 6) * 12, 5 + Math.floor(i / 6) * 10, 3, 3); });
  const f = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 0.8, 8, 1), new THREE.MeshStandardMaterial({ map: ft, side: THREE.DoubleSide, roughness: 0.8 })); f.position.set(0.65, 2.08, 0); const pp = f.geometry.attributes.position; for (let i = 0; i < pp.count; i++) pp.setZ(i, 0.05 * Math.sin(pp.getX(i) * 6)); f.geometry.computeVertexNormals(); g.add(f); return g; }
function rover(name = 'lunar rover') { const g = prop(name, 0, 0); mesh(box(1.6, 0.18, 2.6), M('#B8B5AC', { metalness: 0.4 }), 0, 0.75, 0, g); mesh(box(1.5, 0.12, 0.6), M('#D9D5CC'), 0, 0.85, 1.4, g);
  for (const s of [-1, 1]) { const st = mesh(box(0.55, 0.12, 0.55), M('#6E8496'), s * 0.4, 0.95, -0.1, g); mesh(box(0.55, 0.5, 0.08), M('#6E8496'), s * 0.4, 1.2, -0.4, g); }
  const wheels = []; for (const [x, z] of [[-0.95, 1.05], [0.95, 1.05], [-0.95, -1.05], [0.95, -1.05]]) { const w = new THREE.Group(); w.position.set(x, 0.42, z); g.add(w); const tr = mesh(new THREE.TorusGeometry(0.36, 0.08, 6, 14), M('#6E6A66', { roughness: 0.9 }), 0, 0, 0, w); tr.rotation.y = Math.PI / 2; for (let k = 0; k < 3; k++) { const sp = mesh(box(0.04, 0.66, 0.06), M('#9A988F'), 0, 0, 0, w); sp.rotation.x = k * 1.05; } wheels.push(w);
    const fe = mesh(new THREE.CylinderGeometry(0.46, 0.46, 0.3, 10, 1, true, 0, Math.PI), M(z > 0 && x > 0 ? ORANGE : '#C9C3B8', { side: THREE.DoubleSide }), x, 0.45, z, g); fe.rotation.z = Math.PI / 2; fe.rotation.y = Math.PI / 2; }
  mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.4, 4), M('#9A988F'), 0.5, 1.5, 1.2, g); const um = mesh(new THREE.SphereGeometry(0.5, 12, 6, 0, Math.PI * 2, 0, 0.9), M(PAL.offwhite, { side: THREE.DoubleSide }), 0.5, 2.3, 1.2, g); um.rotation.x = -0.4;
  mesh(box(0.22, 0.18, 0.3), M('#D9D5CC'), -0.3, 1.5, 1.5, g); mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.6, 4), M('#9A988F'), -0.3, 1.2, 1.5, g); mesh(box(0.5, 0.4, 0.4), foilM, 0, 1.05, -1.2, g); mesh(box(0.7, 0.45, 0.3), M('#8C9AA6'), 0, 1.05, 1.2, g);
  g.userData.wheels = wheels; g.userData.dish = um; return g; }
function alsep(x, z) { const g = prop('experiment station', x, z, 0.4); mesh(box(0.7, 0.4, 0.5), foilM, 0, 0.3, 0, g); mesh(box(0.9, 0.04, 0.7), M(PAL.offwhite), 0, 0.55, 0, g); mesh(new THREE.ConeGeometry(0.3, 0.5, 10, 1, true), M('#D9D5CC', { side: THREE.DoubleSide }), 0.5, 0.7, 0, g).rotation.z = 2.4;
  for (const [dx, dz, nm] of [[3, 1, 'heat-flow probe'], [-2.5, 2, 'seismic charge'], [1.5, -3, 'gravimeter'], [-3, -1.6, 'mass spectrometer']]) { const h = prop(nm, x + dx, z + dz, rnd()); mesh(box(0.4, 0.35, 0.4), nm === 'gravimeter' ? foilM : M(['#E9E6DE', '#8C9AA6'][Math.floor(rnd() * 2)]), 0, 0.2, 0, h); mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.5, 4), M('#9A988F'), 0, 0.55, 0, h); } return g; }
function dustSheet(src, n = 80) { const pf = []; for (let i = 0; i < n; i++) { const m = mesh(blob(0.6, 1, 0.3), M(i % 2 ? '#D8CCB6' : '#C9BBA2', { transparent: true, opacity: 0.6, roughness: 1 }), 0, 0, 0); m.castShadow = false; pf.push({ m, a: rnd() * 6.283, k: rnd() }); }
  return (t, strength) => pf.forEach((p) => { const a = (t * 0.9 + p.k) % 1, r = 1 + a * 22; const c = src(); p.m.position.set(c.x + Math.cos(p.a) * r, 0.2 + a * 0.4, c.z + Math.sin(p.a) * r); p.m.scale.set(1 + a * 3, 0.3, 1 + a * 2); p.m.material.opacity = 0.65 * (1 - a) * strength; p.m.visible = strength > 0.02; }); }
function puffs(n, name) { const pf = []; for (let i = 0; i < n; i++) { const m = mesh(blob(0.15, 1, 0.3), M('#D8CCB6', { transparent: true, opacity: 0.7 }), 0, -5, 0); m.castShadow = false; pf.push({ m, k: i / n, s: rnd() - 0.5 }); } atmo(name);
  return (t, src, dir = V(0, 0, -1), rate = 1.2) => pf.forEach((p) => { const a = (t * rate + p.k) % 1; p.m.position.copy(src).add(dir.clone().multiplyScalar(a * 1.6)).add(V(p.s * 0.6, Math.sin(a * Math.PI) * 0.9, 0)); p.m.scale.setScalar(0.6 + a * 1.4); p.m.material.opacity = 0.7 * (1 - a); }); }
function sampleBits(at) { { const [x, z] = at(3.2, -0.45); const g = prop('hand-tool carrier', x, z, 0.6); mesh(box(0.5, 0.06, 0.3), M('#B8B5AC', { metalness: 0.4 }), 0, 0.6, 0, g); for (const s of [-1, 1]) mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.6, 4), M('#9A988F'), s * 0.2, 0.3, 0, g); mesh(new THREE.CylinderGeometry(0.015, 0.015, 1.0, 4), M('#9A988F'), 0.1, 0.95, 0.05, g).rotation.z = 0.2; mesh(box(0.12, 0.04, 0.2), M(ORANGE), 0.15, 1.42, 0.05, g); }
  { const [x, z] = at(3.8, 0.45); const g = prop('sample bag', x, z, 0.2); mesh(box(0.22, 0.28, 0.08), M('#E9E6DE'), 0, 0.14, 0, g); mesh(box(0.08, 0.05, 0.09), M('#C8312A'), 0, 0.22, 0, g); } }

// ---------------------------------------------------------------- shots
if (S !== 'A05') { moonSky(); moonGround(); starfield(); contrast(0.6); if (S === 'A02') renderer.toneMappingExposure = 1.25; }

if (S === 'A01' || S === 'A06') {
  const A1 = S === 'A01'; const CAM = A1 ? V(-2, 1.7, 6.5) : V(4, 1.8, 17), TGT = A1 ? V(1, 1.6, -4) : V(0, 4, -2), at = aim(CAM, TGT); valley(at);
  const lm = lander(); lm.position.set(A1 ? 6 : 0, 0, A1 ? -12 : -2); lm.rotation.y = 0.5; const ear = earth(A1 ? 380 : -280, A1 ? 560 : 820, -2600, 110);
  const flg = flag(A1 ? 0 : -6, A1 ? -2 : 2, 0.3); const st = alsep(A1 ? -8 : 10, A1 ? -16 : -10);
  const rv = rover(); rv.position.set(A1 ? -7 : 6.5, 0, A1 ? -6 : 9); rv.rotation.y = A1 ? 0.9 : Math.PI + 0.2; craterRim(A1 ? 12 : -12, A1 ? -30 : -18, 6);
  scatter(at, 22, 10, 60, 0.3, 1.4); scatter(at, 12, 60, 220, 1.2, 4); { const [x, z] = at(2.6, -0.3); rock(x, z, 0.35, 'rock'); } { const [x, z] = at(2.2, 0.35); rock(x, z, 0.25, 'pebble'); }
  if (A1) { sampleBits(at); rock(-1.6, 0.8, 0.22, 'rock'); rock(0.4, 1.2, 0.16, 'pebble'); rock(-0.7, 1.7, 0.2, 'rock'); rock(3.5, -9.5, 0.5, 'rock'); rock(0.5, -13, 0.6, 'rock'); rock(2, -3.5, 0.3, 'rock');
    for (const [x, z, nm] of [[5, -10, 'core tube rack'], [7, -4, 'gnomon'], [-8, -3, 'tool pallet'], [-10, -10, 'antenna mast'], [8, -15, 'sample box']]) { const g = prop(nm, x, z, rnd()); mesh(box(0.6, nm === 'antenna mast' ? 2.4 : 0.5, 0.4), nm === 'sample box' ? foilM : M(['#B8B5AC', '#E9E6DE', ORANGE][Math.floor(rnd() * 3)]), 0, nm === 'antenna mast' ? 1.2 : 0.25, 0, g); } const cer = astronaut({ commander: true }); hero(cer); cer.position.set(0.9, 0, -1.6); cer.rotation.y = 2.6;
    const sch = astronaut(); const go = walker(sch, [[-5, -14], [-1, -8], [3, -6]], 0, 0.75); const dust = puffs(12, 'dust kicked up');
    update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(cer, t); cer.userData.arms[0].rotation.x = -0.4; cer.userData.hd.rotation.y = 0.2 * Math.sin(t * 0.5); go(t); dust(t, sch.position.clone().add(V(0, 0.05, 0)), V(-0.6, 0, -0.8));
      camera.position.copy(CAM).lerp(V(-1.2, 1.6, 4.4), e); camera.lookAt(mix(0.8, 1.4, e), 1.9, -4); camera.fov = 54; camera.updateProjectionMatrix(); };
  } else { renderer.toneMappingExposure = 1.55; lm.userData.prop = false; lm.userData.desc.userData.prop = true; lm.userData.desc.name = 'descent stage left behind'; hero(lm.userData.asc);
    { const g = prop('rover front', CAM.x - 0.6, CAM.z - 2.4, 0.1); mesh(box(1.5, 0.12, 0.6), M('#D9D5CC'), 0, 0.35, 0, g); mesh(new THREE.CylinderGeometry(0.46, 0.46, 0.3, 10, 1, true, 0, Math.PI), M(ORANGE, { side: THREE.DoubleSide }), 0.9, 0.45, 0.2, g).rotation.set(0, Math.PI / 2, Math.PI / 2); }
    { const g = prop('plaque', -1.2, 0.4); mesh(box(0.4, 0.3, 0.03), M('#D9D5CC', { metalness: 0.6 }), 0, 1.2, 0, g); }
    const sparks = []; for (let i = 0; i < 70; i++) { const m = mesh(box(0.12, 0.02, 0.12), new THREE.MeshStandardMaterial({ color: FOIL, emissive: C('#FFD27A'), emissiveIntensity: 0.6, metalness: 0.6, roughness: 0.3 }), 0, -5, 0); m.castShadow = false; sparks.push({ m, a: rnd() * 6.283, v: 3 + rnd() * 6, up: 2 + rnd() * 6 }); } atmo('foil sparks flying');
    const glow = mesh(new THREE.ConeGeometry(0.8, 2.6, 12), new THREE.MeshBasicMaterial({ color: '#FFE2A8', transparent: true, opacity: 0.6 }), 0, 0, 0); glow.rotation.x = Math.PI; atmo('exhaust glow'); const dust = dustSheet(() => lm.position, 50); atmo('dust');
    update = (t, u, e) => { sweep.forEach((f) => f(t)); const lt = Math.max(0, t - 1.0), y = 3.0 + 0.3 * lt * lt; lm.userData.asc.position.y = y; lm.userData.asc.rotation.z = 0.02 * Math.sin(t * 3);
      glow.position.set(lm.position.x, lm.position.y + y - 0.6, lm.position.z); glow.visible = t > 0.9; glow.scale.setScalar(0.8 + 0.2 * Math.sin(t * 30));
      sparks.forEach((s) => { const a = Math.max(0, lt) * 0.9 % 1.5; s.m.position.set(lm.position.x + Math.cos(s.a) * s.v * a, Math.max(0.05, 3 + s.up * a - 1.6 * a * a * 3), lm.position.z + Math.sin(s.a) * s.v * a); s.m.rotation.set(t * s.v, t * 2, 0); s.m.visible = t > 1.0; }); dust(t, t > 1 ? 0.6 * (1 - sm(2, 5, t)) : 0);
      camera.position.copy(CAM); camera.lookAt(0, mix(3.4, 2 + y * 0.5, sm(1, 5, t)), -2); camera.fov = 54; camera.updateProjectionMatrix(); };
  }
}

if (S === 'A02') {
  const CAM = V(-6, 1.6, 34), at = aim(CAM, V(0, 6, -10)); valley(at); const lm = lander(); hero(lm); earth(-360, 640, -2600, 110);
  scatter(at, 26, 14, 80, 0.4, 1.8); scatter(at, 12, 80, 260, 1.5, 4); for (const [d, f, r] of [[8, -0.5, 1.2], [26, 0.6, 4], [44, -0.7, 6], [60, 0.3, 8], [90, 0.8, 12]]) { const [x, z] = at(d, f); craterRim(x, z, r); }
  { const [x, z] = at(4, 0.45); rock(x, z, 0.5, 'rock'); } { const [x, z] = at(5.5, -0.4); rock(x, z, 0.35, 'rock'); }
  for (let i = 0; i < 3; i++) { const [x, z] = at(mix(140, 260, rnd()), (rnd() - 0.5) * 2); massif(x, z, 60 + rnd() * 40, 14 + rnd() * 10, 'scarp ridge', '#B6A891'); }
  const dust = dustSheet(() => lm.position, 90); atmo('dust sheet blowing out'); const glow = mesh(new THREE.ConeGeometry(0.7, 2.2, 12), new THREE.MeshBasicMaterial({ color: '#FFE2A8', transparent: true, opacity: 0.55 }), 0, 0, 0); glow.rotation.x = Math.PI; atmo('engine glow');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const k = sm(0, 6.2, t), y = mix(18, 0, k); lm.position.set(mix(-4, 0, k), y, -4); lm.rotation.y = 0.5 + 0.1 * (1 - k);
    glow.position.set(lm.position.x, y + 0.2, -4); glow.visible = t < 6.2; dust(t, clamp(1.4 - y / 12, 0, 1) * (t < 6.4 ? 1 : 0.4));
    camera.position.copy(CAM); camera.lookAt(lm.position.x * 0.6, mix(9, 3.2, sm(0, 6.5, t)), -4); camera.fov = 56; camera.updateProjectionMatrix(); };
}

if (S === 'A03') {
  const CAM0 = V(-9, 2.4, 6), at = aim(CAM0, V(0, 1, -6)); valley(at); earth(-200, 700, -2600, 110); { const l = lander('Challenger, far off'); l.position.set(-60, 0, -160); l.scale.setScalar(1); }
  const rv = rover(); hero(rv); const cer = astronaut({ commander: true, parent: rv }); const sch = astronaut({ parent: rv }); for (const [p, s] of [[cer, -1], [sch, 1]]) { p.position.set(s * 0.4, 0.55, -0.1); sitPose(p, 0); p.userData.prop = false; }
  for (let i = 0; i < 50; i++) { const x = -6 + rnd() * 3, z = 30 - i * 2.2; rock(x, z, 0.2 + rnd() * 0.4, 'rock'); } for (let i = 0; i < 30; i++) rock(6 + rnd() * 30, 20 - i * 3.5, 0.4 + rnd() * 1.6);
  for (let i = 0; i < 6; i++) craterRim(10 + rnd() * 30, 10 - i * 14, 3 + rnd() * 5); for (let i = 0; i < 34; i++) rock(3 + rnd() * 12, 14 - i * 0.9, 0.3 + rnd() * 0.9, 'boulder'); for (let i = 0; i < 6; i++) craterRim(5 + rnd() * 8, 10 - i * 4, 1 + rnd() * 1.5); scatter(at, 12, 80, 300, 1.5, 4);
  const arcs = []; for (let i = 0; i < 40; i++) { const m = mesh(blob(0.12, 1, 0.3), M('#D8CCB6', { transparent: true, opacity: 0.7 }), 0, -5, 0); m.castShadow = false; arcs.push({ m, k: i / 40, w: i % 4 }); } atmo('dust arcs off the wheels'); atmo('antenna wobbling');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const z = 8 - t * 2.4; rv.position.set(0, 0.05 * Math.abs(Math.sin(t * 5)), z); rv.rotation.set(0.02 * Math.sin(t * 4), Math.PI, 0.02 * Math.sin(t * 3));
    rv.userData.wheels.forEach((w) => (w.rotation.x = -t * 6.6)); rv.userData.dish.rotation.z = 0.06 * Math.sin(t * 7); sitPose(cer, t, 0.1); sitPose(sch, t, -0.3 * Math.sin(t * 0.7));
    arcs.forEach((p) => { const a = (t * 1.6 + p.k) % 1; const wp = V(); rv.userData.wheels[p.w].getWorldPosition(wp); p.m.position.set(wp.x + (p.w % 2 ? 0.3 : -0.3) * a, wp.y + 1.6 * a - 1.8 * a * a, wp.z + a * 2.4); p.m.scale.setScalar(0.6 + a * 1.4); p.m.material.opacity = 0.7 * (1 - a); });
    camera.position.set(-8.5, 2.2, z + 3.5 - 1.2 * e); camera.lookAt(0, 1.0, z - 0.6); camera.fov = 50; camera.updateProjectionMatrix(); };
}

if (S === 'A04') {
  contrast(0.4); const CAM = V(-4.2, 2.3, 6.4), at = aim(CAM, V(0, 0.6, -1)); valley(at); earth(220, 760, -2600, 110);
  { const g = prop('Shorty crater', 2, -14); const m = mesh(new THREE.TorusGeometry(10, 1.4, 5, 30), M('#B6A891', { flatShading: true }), 0, 0, 0, g); m.rotation.x = -Math.PI / 2; m.scale.z = 0.5; const fl = new THREE.Mesh(new THREE.CircleGeometry(9.4, 30), new THREE.MeshStandardMaterial({ color: '#8F8372', roughness: 1 })); fl.rotation.x = -Math.PI / 2; fl.position.y = -0.3; g.add(fl); for (let i = 0; i < 10; i++) rock(2 + Math.cos(i) * 7, -14 + Math.sin(i) * 6, 0.4 + rnd() * 0.8); }
  const soilT = canvasTex(256, 128, (c) => { c.fillStyle = ORANGE; c.fillRect(0, 0, 256, 128); for (let i = 0; i < 900; i++) { c.fillStyle = rnd() < 0.5 ? 'rgba(255,200,120,0.5)' : 'rgba(150,60,20,0.45)'; c.fillRect(rnd() * 256, rnd() * 128, 2 + rnd() * 3, 2); } });
  { const g = prop('orange soil trench', 0.2, -1.4, 0.3); const m = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.0), new THREE.MeshStandardMaterial({ map: soilT, roughness: 1 })); m.rotation.x = -Math.PI / 2; m.position.y = 0.03; g.add(m); for (const s of [-1, 1]) mesh(box(2.3, 0.12, 0.12), M('#B6A891'), 0, 0.05, s * 0.55, g); }
  const sch = astronaut(); hero(sch); sch.position.set(-0.6, 0, -0.6); sch.rotation.y = 2.3; sch.userData.hips.position.y = 0.55; sch.userData.legs[0].rotation.x = -1.4; sch.userData.legs[1].rotation.x = 0.2; sch.userData.legs[1].scale.y = 0.6;
  const scoop = new THREE.Group(); sch.userData.arms[1].userData.hand.add(scoop); mesh(new THREE.CylinderGeometry(0.015, 0.015, 1.0, 4), M('#9A988F'), 0, -0.45, 0, scoop); mesh(box(0.12, 0.05, 0.16), M('#B8B5AC', { metalness: 0.5 }), 0, -0.95, 0.04, scoop);
  const cer = astronaut({ commander: true }); cer.position.set(3.4, 0, -4.2); cer.rotation.y = -0.9; mesh(box(0.16, 0.12, 0.1), M('#33363B'), 0, 0.4, 0.2, cer.userData.body);
  const rv = rover('parked rover'); rv.position.set(-2.6, 0, -9); rv.rotation.y = 0.6; { const g = prop('gnomon', 1.8, -2.6); mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.5, 4), M('#33363B'), 0, 0.35, 0, g); for (let k = 0; k < 3; k++) mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.4, 3), M('#9A988F'), Math.cos(k * 2.1) * 0.15, 0.15, Math.sin(k * 2.1) * 0.15, g).rotation.z = 0.4; }
  { const [x, z] = at(2.4, -0.3); rock(x, z, 0.3, 'rock'); } { const [x, z] = at(2.0, 0.3); rock(x, z, 0.22, 'pebble'); } rock(-2.2, 0.8, 0.2, 'rock'); { const [x, z] = at(2.8, 0.4); const g = prop('sample tongs', x, z, 0.4); mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.8, 4), M('#9A988F'), 0, 0.04, 0, g).rotation.z = Math.PI / 2; }
  scatter(at, 16, 8, 40, 0.3, 1.2); scatter(at, 10, 40, 200, 1.2, 4);
  const trickle = []; for (let i = 0; i < 18; i++) { const m = mesh(box(0.03, 0.03, 0.03), M(ORANGE), 0, -5, 0); m.castShadow = false; trickle.push({ m, k: i / 18 }); } atmo('soil trickling off the scoop'); const dust = puffs(8, 'dust puffs');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const arm = sch.userData.arms[1]; arm.rotation.x = -0.9 - 0.35 * Math.sin(t * 1.4); sch.userData.arms[0].rotation.x = -0.5; sch.userData.hd.rotation.x = 0.35;
    const sp = V(); scoop.children[1].getWorldPosition(sp); trickle.forEach((p) => { const a = (t * 1.2 + p.k) % 1; p.m.position.set(sp.x + 0.02 * Math.sin(p.k * 30), sp.y - a * a * 1.2, sp.z); p.m.visible = sp.y - a * a * 1.2 > 0.02; });
    standPose(cer, t); cer.userData.arms.forEach((a) => (a.rotation.x = -1.1)); dust(t, V(0.4, 0.05, -1.2), V(0.6, 0, 0.3), 0.7);
    camera.position.copy(CAM).lerp(V(-2.6, 1.9, 3.8), e); camera.lookAt(-0.1, 0.6, -1.2); camera.fov = 48; camera.updateProjectionMatrix(); };
}

if (S === 'A05') {
  scene.fog = null; scene.background = canvasTex(4, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#2A3550'); gr.addColorStop(1, '#3E4C6E'); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); });
  hemi.intensity = 0.9; hemi.color.set('#FFF2DC'); hemi.groundColor.set('#2A3A60'); sun.intensity = 3.2; sun.castShadow = false; sun.position.set(30, 20, 40); fill.intensity = 0.7; fill.color.set('#9FD0F5'); renderer.toneMappingExposure = 1.45; contrast(0.7);
  starfield(90000, 3000); scene.background = canvasTex(512, 1024, (g) => { const gr = g.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, '#2A3550'); gr.addColorStop(1, '#3E4C6E'); g.fillStyle = gr; g.fillRect(0, 0, 512, 1024); for (let i = 0; i < 14000; i++) { g.fillStyle = rnd() < 0.5 ? `rgba(255,255,255,${0.1 + rnd() * 0.35})` : `rgba(140,120,200,${0.1 + rnd() * 0.2})`; g.fillRect(rnd() * 512, rnd() * 1024, 1 + rnd() * 2, 1 + rnd() * 2); } for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(160,140,220,${0.04 + rnd() * 0.05})`; g.beginPath(); g.ellipse(rnd() * 512, rnd() * 1024, 40 + rnd() * 90, 10 + rnd() * 30, rnd() * 3, 0, 6.3); g.fill(); } }); const ea = earth(-40, -30, -520, 120, 'the whole Earth'); const moon = prop('the Moon', 900, -2600, 0, 700); mesh(new THREE.SphereGeometry(40, 20, 12), new THREE.MeshStandardMaterial({ map: regT.clone(), emissive: C('#D9D2C5'), emissiveIntensity: 0.4 }), 0, 0, 0, moon);
  { const g = prop('the Sun', 2400, 2600, 0, 1200); mesh(new THREE.SphereGeometry(40, 16, 10), E('#FFF6E0', 1.6), 0, 0, 0, g); }
  const csm = prop('command and service module America', 0, 0); hero(csm); const sm1 = mesh(new THREE.CylinderGeometry(1.95, 1.95, 7.5, 18), M('#E2E0DA', { metalness: 0.6, roughness: 0.35 }), 0, 0, 0, csm); sm1.rotation.x = Math.PI / 2;
  for (let k = 0; k < 6; k++) { const strip = mesh(box(0.3, 0.05, 7.4), M('#9A988F', { metalness: 0.6 }), Math.cos(k) * 1.96, Math.sin(k) * 1.96, 0, csm); strip.rotation.z = k + Math.PI / 2; }
  const cm = mesh(new THREE.ConeGeometry(1.95, 3.4, 18), M('#D9C9A0', { metalness: 0.8, roughness: 0.25 }), 0, 0, 5.45, csm); cm.rotation.x = Math.PI / 2; const nz = mesh(new THREE.ConeGeometry(1.1, 2.6, 14, 1, true), M('#5E5A58', { side: THREE.DoubleSide }), 0, 0, -5.0, csm); nz.rotation.x = Math.PI / 2;
  const hga = mesh(new THREE.SphereGeometry(0.5, 10, 6, 0, Math.PI * 2, 0, 1.0), M(PAL.offwhite, { side: THREE.DoubleSide }), 0, -3.4, -3.4, csm); mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.6, 4), M('#9A988F'), 0, -2.6, -3.4, csm);
  const quads = []; for (let k = 0; k < 4; k++) { const q = mesh(box(0.4, 0.4, 0.5), M('#9A988F'), Math.cos(k * Math.PI / 2 + 0.78) * 2.1, Math.sin(k * Math.PI / 2 + 0.78) * 2.1, 1.5, csm); quads.push(q); }
  const sivb = prop('spent third stage', 0, -30, 0, -6); { const m = mesh(new THREE.CylinderGeometry(3.3, 3.3, 18, 16), M(PAL.offwhite), 0, 0, 0, sivb); m.rotation.x = Math.PI / 2; mesh(box(6.7, 0.5, 2), M(PAL.charcoal), 0, 0, 4, sivb); mesh(new THREE.ConeGeometry(1.6, 2.4, 12), M('#5E5A58'), 0, 0, -10, sivb).rotation.x = -Math.PI / 2; }
  const panels = []; for (let k = 0; k < 4; k++) { const p = prop('drifting panel', 0, 0); mesh(box(4, 0.1, 8), M(k % 2 ? PAL.offwhite : '#E2E0DA', { metalness: 0.3 }), 0, 0, 0, p); panels.push(p); } atmo('panels tumbling');
  const puff = []; for (let i = 0; i < 12; i++) { const m = mesh(blob(0.2, 1, 0.3), M('#F6F9FA', { transparent: true, opacity: 0.7 }), 0, 0, 0); m.castShadow = false; puff.push({ m, k: i / 12 }); } atmo('thruster puffs');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); csm.position.set(4, 3, 6); csm.rotation.set(0.25, -0.5 + 0.04 * t, 0.1);
    sivb.position.set(-8 - t * 0.4, -4, -26 - t * 0.6); sivb.rotation.set(0.3 + t * 0.03, 0.6, 0);
    panels.forEach((p, k) => { const a = k * Math.PI / 2 + 0.5; p.position.set(-6 + Math.cos(a) * (8 + t * 1.2), -2 + Math.sin(a) * (6 + t), -22 + k * 2); p.rotation.set(t * 0.3 + k, t * 0.2, k); });
    const qp = V(); quads[1].getWorldPosition(qp); puff.forEach((p) => { const a = (t * 1.5 + p.k) % 1; p.m.position.copy(qp).add(V(a * 1.2, a * 0.8, 0)); p.m.scale.setScalar(0.5 + a * 2); p.m.material.opacity = 0.7 * (1 - a) * (Math.sin(t * 2) > 0 ? 1 : 0); });
    camera.position.set(mix(16, 12, e), mix(8, 6, e), 22); camera.lookAt(mix(-6, -10, e), -10, -60); camera.fov = 44; camera.updateProjectionMatrix(); };
}

run(update);
