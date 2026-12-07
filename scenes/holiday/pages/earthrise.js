// Apollo 8 Earthrise: "The Photo Nobody Scheduled". On This Day Short for 24 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the spacecraft, cabin, crew, Moon, street and people are stylised.
// Facts (Wikipedia "Earthrise", read 7 Dec 2026): taken 24 December 1968 at 16:39:39 UTC by astronaut William Anders on Apollo 8, the first crewed
//   voyage to orbit the Moon, on its fourth orbit; modified Hasselblad 500 EL, 70 mm custom Kodak Ektachrome film, 250 mm lens, 1/250 s at f/11;
//   Anders: "Oh my God! Look at that picture over there!"; Borman: "Hey, don't take that, it's not scheduled."; Anders took the colour shots;
//   cover of the Spring 1969 Whole Earth Catalog; 1969 US stamp with "In the beginning God..."; Galen Rowell called it "the most influential
//   environmental photograph ever taken"; Anders later: "We set out to explore the moon and instead discovered the Earth."
// Colour meaning: Earth blue = home; Moon grey-tan = the dead world; Hasselblad silver/black = the camera; warm 1969 street = back home.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// A01 hook, CLOSE (+2 deg, 40 deg FOV, slow push). Location: inside the Apollo 8 command module at a window, 24 Dec 1968.
//   Hero: the Hasselblad held up to the window. Midground: the window frame, a panel of switches, a floating checklist, a floating film magazine.
//   Background: the lunar horizon and the Earth through the window, stars. Atmosphere: the checklist and pencil drifting, Earth rising.
// A02 the fourth orbit, WIDE (+6 deg, 52 deg FOV, slow follow). Location: low over the lunar surface.
//   Foreground: two big boulders and a crater rim below the camera. Hero: the command and service module.
//   Midground: craters, boulder fields, ridges. Background: far highlands, the Earth on the horizon, stars. Atmosphere: thruster puffs, Earth rising.
// A03 "Look at that!", MEDIUM (+4 deg, 46 deg FOV, slow push). Location: inside the command module.
//   Foreground: a floating pencil and checklist. Hero: Anders at the window with the camera. Midground: Borman floating, Lovell at the panel,
//   the couches, the main panel, a second window. Background: Earth and Moon through the windows. Atmosphere: things floating, heads turning.
// A04 the photo, CLOSE (+0 deg, 30 deg FOV, slow push, long lens). Location: the lunar horizon from orbit.
//   Hero: the half-lit Earth rising. Midground: four ridges and crater rims on the horizon. Background: far highlands, stars.
//   Atmosphere: Earth rising, Earth turning.
// A05 back home, MEDIUM (+8 deg, 50 deg FOV, slow push). Location: a city street with a newsstand, 1969.
//   Foreground: a mailbox, a newspaper bundle. Hero: the magazine rack with the Earthrise cover. Midground: the kiosk vendor, a post office
//   window with the stamp poster, readers, a street lamp, cars, trees. Background: office blocks, sky. Atmosphere: people walking, pages flapping, pigeons.
// A06 payoff, WIDE (+6 deg, 54 deg FOV, slow pull back). Location: lunar orbit, heading for home.
//   Foreground: boulders on a crest below. Hero: the spacecraft. Midground: craters, ridges. Background: the Earth, far highlands, stars.
//   Atmosphere: thruster puffs, Earth turning.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, sitPose, prop, run, hero, atmo, composer } from './wbt_kit.js';
import { aim, contrast, richSky, wideLight } from './wbt_common.js';
import { folk, crowd, idlers, pick, vibrance, leafyTree, pigeons, shadowBox } from './wbt_hol.js';
import { tex, planks, holedWall, papers } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { A01: 'close', A02: 'wide', A03: 'medium', A04: 'close', A05: 'medium', A06: 'wide' }[S] || 'medium';
let update = () => {};
const sweep = [];
const SPACE = false, EARTH_GLOW = 0.14;
camera.near = (S === 'A01' || S === 'A03') ? 0.02 : 0.3; camera.far = 9000; camera.updateProjectionMatrix();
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
  for (let i = 0; i < n; i++) { const u = rnd() * 2 - 1, a = rnd() * 6.283, s = Math.sqrt(1 - u * u); p.set([Math.cos(a) * s * r, (SPACE ? u : Math.abs(u)) * r, Math.sin(a) * s * r], i * 3); const c = C(rnd() < 0.2 ? '#FFE2B8' : rnd() < 0.3 ? '#BFD8F0' : '#FFFFFF').multiplyScalar(0.6 + rnd() * 0.6); col.set([c.r, c.g, c.b], i * 3); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(p, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  g.add(new THREE.Points(geo, new THREE.PointsMaterial({ size: 2.2, sizeAttenuation: false, vertexColors: true, fog: false }))); return g; }
const earthT = canvasTex(1024, 512, (c) => { c.fillStyle = '#4A82B4'; c.fillRect(0, 0, 1024, 512); const land = (x, y, w, h, col) => { c.fillStyle = col; c.beginPath(); for (let k = 0; k < 14; k++) { const a = k / 14 * 6.283, rr = 0.75 + 0.35 * Math.sin(k * 2.7 + x); c.lineTo(x + Math.cos(a) * w * rr, y + Math.sin(a) * h * rr); } c.fill(); };
  land(520, 210, 90, 120, '#A8814E'); land(540, 330, 50, 70, '#6E8F4A'); land(620, 120, 80, 40, '#C9A66B'); land(700, 300, 30, 50, '#8A6A4A'); land(300, 180, 60, 90, '#6E8F4A');
  c.fillStyle = '#F6F9FA'; c.fillRect(0, 470, 1024, 42); c.fillRect(0, 0, 1024, 20);
  for (let i = 0; i < 420; i++) { const x = rnd() * 1024, y = 30 + rnd() * 450, a = rnd() * 6.28; c.fillStyle = `rgba(255,255,255,${0.25 + rnd() * 0.4})`; c.beginPath(); c.ellipse(x, y, 10 + rnd() * 40, 4 + rnd() * 10, a * 0.15, 0, 6.283); c.fill(); } });
function earth(x, y, z, r, name = 'Earth') { const g = prop(name, x, z, 0, y); const m = mesh(new THREE.SphereGeometry(r, 32, 20), new THREE.MeshStandardMaterial({ map: earthT, emissive: C('#FFFFFF'), emissiveMap: earthT, emissiveIntensity: EARTH_GLOW, roughness: 0.8, fog: false }), 0, 0, 0, g); m.castShadow = false; m.rotation.y = 1.4; g.userData.globe = m;
  const halo = mesh(new THREE.SphereGeometry(r * 1.04, 32, 20), new THREE.MeshBasicMaterial({ color: '#9FD0F5', transparent: true, opacity: 0.25, side: THREE.BackSide, fog: false }), 0, 0, 0, g); halo.castShadow = false;
  sweep.push((t) => (m.rotation.y = 1.4 + t * 0.03)); atmo('Earth turning'); return g; }
function massif(x, z, r, h, name, col = '#A99D8B') { const g = prop(name, x, z, rnd() * 6); const geo = new THREE.SphereGeometry(r, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2); const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) { const k = 0.85 + 0.3 * Math.sin(pos.getX(i) * 0.013 + pos.getZ(i) * 0.02) * Math.cos(pos.getZ(i) * 0.011); pos.setY(i, pos.getY(i) * k); } geo.computeVertexNormals();
  const mt = new THREE.MeshStandardMaterial({ map: regT.clone(), color: C(col), roughness: 1, flatShading: true }); mt.map.repeat.set(60, 24); mt.map.needsUpdate = true; const m = new THREE.Mesh(geo, mt); m.scale.y = h / r; m.receiveShadow = true; g.add(m); return g; }
function valley(at) { massif(-900, -1800, 900, 700, 'South Massif'); massif(1300, -1500, 800, 820, 'North Massif', '#B3A794'); massif(-1900, -500, 700, 420, 'Sculptured Hills', '#BBAE98'); massif(2400, -300, 600, 380, 'East Massif');
  massif(200, -2800, 700, 520, 'Family Mountain', '#9E9384'); for (let i = 0; i < 4; i++) { const [x, z] = at(mix(900, 1500, rnd()), (rnd() - 0.5) * 2.6); massif(x, z, 200 + rnd() * 200, 60 + rnd() * 60, 'ridge'); } }
const KEEP = (x, z) => S === 'A01' && x > -11 && x < 6 && z > -16 && z < -2; function rock(x, z, s = 1, name = 'boulder') { const g = prop(name, x, z, rnd() * 6); const m = mesh(new THREE.DodecahedronGeometry(s, 0), M(['#9A8F80', '#B1A590', '#8C8274', '#A89B86'][Math.floor(rnd() * 4)], { flatShading: true, roughness: 1 }), 0, s * 0.45, 0, g); m.scale.set(1, 0.6 + rnd() * 0.3, 0.8 + rnd() * 0.4); m.rotation.set(rnd(), rnd(), rnd()); return g; }
function craterRim(x, z, r, name = 'crater rim') { const g = prop(name, x, z); const m = mesh(new THREE.TorusGeometry(r, r * 0.16, 4, 22), M('#B6A891', { flatShading: true, roughness: 1 }), 0, 0, 0, g); m.rotation.x = -Math.PI / 2; m.scale.z = 0.5;
  const fl = new THREE.Mesh(new THREE.CircleGeometry(r * 0.95, 22), new THREE.MeshStandardMaterial({ color: '#A39580', roughness: 1 })); fl.rotation.x = -Math.PI / 2; fl.position.y = 0.02; g.add(fl); return g; }
function scatter(at, n, d0, d1, s0, s1, spread = 2.6) { for (let i = 0; i < n; i++) { const [x, z] = at(mix(d0, d1, rnd()), (rnd() - 0.5) * spread); rock(x, z, mix(s0, s1, rnd())); } }

// ---------------------------------------------------------------- the hardware
const foilT = canvasTex(256, 256, (c) => { c.fillStyle = FOIL; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 260; i++) { c.fillStyle = rnd() < 0.5 ? `rgba(255,235,170,${0.2 + rnd() * 0.4})` : `rgba(120,70,10,${0.15 + rnd() * 0.3})`; c.beginPath(); const x = rnd() * 256, y = rnd() * 256; c.moveTo(x, y); c.lineTo(x + rnd() * 30 - 15, y + rnd() * 30 - 15); c.lineTo(x + rnd() * 30 - 15, y + rnd() * 30 - 15); c.fill(); } });
const foilM = new THREE.MeshStandardMaterial({ map: foilT, metalness: 0.55, roughness: 0.4 });
const panelT = canvasTex(256, 256, (c) => { c.fillStyle = '#C3C1B8'; c.fillRect(0, 0, 256, 256); c.strokeStyle = 'rgba(60,60,60,0.45)'; c.lineWidth = 2; for (let x = 0; x < 256; x += 42) c.strokeRect(x + 2, 2 + (x % 84) * 0.5, 38, 120); for (let i = 0; i < 40; i++) { c.fillStyle = 'rgba(40,40,40,0.4)'; c.fillRect(rnd() * 256, rnd() * 256, 4, 4); } });
const panelM = new THREE.MeshStandardMaterial({ map: panelT, metalness: 0.35, roughness: 0.55 });
// ---------------------------------------------------------------- the command and service module (the 11 Dec page's model, as a function)
function csm(name = 'command and service module') { const g = prop(name, 0, 0); const k = new THREE.Group(); g.add(k);
  const sm1 = mesh(new THREE.CylinderGeometry(1.95, 1.95, 7.5, 18), M('#E2E0DA', { metalness: 0.6, roughness: 0.35 }), 0, 0, 0, k); sm1.rotation.x = Math.PI / 2;
  for (let q = 0; q < 6; q++) { const strip = mesh(box(0.3, 0.05, 7.4), M('#9A988F', { metalness: 0.6 }), Math.cos(q) * 1.96, Math.sin(q) * 1.96, 0, k); strip.rotation.z = q + Math.PI / 2; }
  const cm = mesh(new THREE.ConeGeometry(1.95, 3.4, 18), M('#D9C9A0', { metalness: 0.8, roughness: 0.25 }), 0, 0, 5.45, k); cm.rotation.x = Math.PI / 2; const nz = mesh(new THREE.ConeGeometry(1.1, 2.6, 14, 1, true), M('#5E5A58', { side: THREE.DoubleSide }), 0, 0, -5.0, k); nz.rotation.x = Math.PI / 2;
  for (const sd of [-1, 1]) mesh(box(0.35, 0.3, 0.05), M('#22252B', { roughness: 0.2 }), sd * 0.7, 0.9, 5.0, k).rotation.x = -0.5;
  mesh(new THREE.SphereGeometry(0.5, 10, 6, 0, Math.PI * 2, 0, 1.0), M(PAL.offwhite, { side: THREE.DoubleSide }), 0, -3.4, -3.4, k); mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.6, 4), M('#9A988F'), 0, -2.6, -3.4, k);
  const quads = []; for (let q = 0; q < 4; q++) quads.push(mesh(box(0.4, 0.4, 0.5), M('#9A988F'), Math.cos(q * Math.PI / 2 + 0.78) * 2.1, Math.sin(q * Math.PI / 2 + 0.78) * 2.1, 1.5, k));
  mesh(box(0.8, 0.02, 2.4), M('#B8312F'), 0, 1.96, -1.0, k); g.userData.quads = quads; return g; }
function thrusterPuffs(name = 'thruster puffs') { const puff = []; for (let i = 0; i < 12; i++) { const m = mesh(blob(0.2, 1, 0.3), M('#F6F9FA', { transparent: true, opacity: 0.7 }), 0, -50, 0); m.castShadow = false; puff.push({ m, k: i / 12 }); } atmo(name);
  return (t, q) => { const qp = V(); q.getWorldPosition(qp); puff.forEach((p) => { const a = (t * 1.5 + p.k) % 1; p.m.position.copy(qp).add(V(a * 1.2, a * 0.8, 0)); p.m.scale.setScalar(0.5 + a * 2); p.m.material.opacity = 0.7 * (1 - a) * (Math.sin(t * 2) > 0 ? 1 : 0); }); }; }

// ---------------------------------------------------------------- the lunar view from orbit: ground, crater rims, ridges on the horizon, Earth, stars
// eDir: [distance, f] of the Earth along the view; eY: Earth height; ridges: [d, f, r, h] list in the midground
function lunarView(CAM, TGT, o = {}) { moonSky(); moonGround(); starfield(); const at = aim(CAM, TGT);
  scene.fog = new THREE.Fog(C('#7A86A0'), 1500, 8000); sun.position.set(-30, 14, 22);
  for (const [d, f, r, h, nm] of o.ridges || []) { const [x, z] = at(d, f); massif(x, z, r, h, nm || 'ridge'); }
  for (const [d, f, r, h, nm] of o.far || []) { const [x, z] = at(d, f); massif(x, z, r, h, nm || 'far highlands', '#9E9384'); }
  for (const [d, f, r] of o.craters || []) { const [x, z] = at(d, f); craterRim(x, z, r); }
  if (o.rocks) scatter(at, ...o.rocks);
  const [ex, ez] = at(o.eD || 600, o.eF || 0); const ea = earth(ex, o.eY ?? 30, ez, o.eR || 40, 'the Earth rising'); return { at, ea }; }

// ---------------------------------------------------------------- the Hasselblad and the cabin pieces
function hasselblad(name = 'the Hasselblad') { const g = prop(name, 0, 0); const silver = M('#C9CDD2', { metalness: 0.6, roughness: 0.35 }), black = M('#33383F', { roughness: 0.5 });
  mesh(box(0.1, 0.1, 0.09), silver, 0, 0, 0, g); for (const sd of [-1, 1]) mesh(box(0.004, 0.09, 0.08), M('#2A2A2E'), sd * 0.051, 0, 0, g);
  mesh(box(0.1, 0.1, 0.05), black, 0, 0, 0.07, g); mesh(box(0.08, 0.02, 0.04), M('#8C949C', { metalness: 0.5 }), 0, 0.06, 0.07, g);
  const lens = mesh(new THREE.CylinderGeometry(0.035, 0.04, 0.2, 16), black, 0, 0, -0.145, g); lens.rotation.x = Math.PI / 2; mesh(new THREE.TorusGeometry(0.037, 0.004, 6, 16), silver, 0, 0, -0.2, g); mesh(new THREE.TorusGeometry(0.039, 0.004, 6, 16), silver, 0, 0, -0.1, g);
  mesh(new THREE.TorusGeometry(0.03, 0.003, 6, 16), M('#F2D23A'), 0, 0.075, -0.02, g).rotation.x = Math.PI / 2; mesh(box(0.03, 0.015, 0.015), M('#B8312F'), 0.035, 0.055, 0.02, g); return g; }
const cabinT = tex(256, 256, (c) => { c.fillStyle = S === 'A03' ? '#6EA2B4' : '#9AA3A8'; c.fillRect(0, 0, 256, 256); c.strokeStyle = 'rgba(40,46,52,0.55)'; c.lineWidth = 2; for (let x = 0; x < 256; x += 64) for (let y = 0; y < 256; y += 48) c.strokeRect(x + 2, y + 2, 60, 44);
  for (let i = 0; i < 900; i++) { c.fillStyle = pick(['rgba(255,255,255,0.3)', 'rgba(0,0,0,0.3)', 'rgba(242,210,58,0.5)']); c.fillRect(rnd() * 256, rnd() * 256, 2, 2); } for (let i = 0; i < 60; i++) { c.fillStyle = pick(['#F6F1E7', '#1E2228', '#B8312F', '#F2D23A']); c.fillRect(rnd() * 250, rnd() * 250, 3, 6); } }, [3, 3]);
const cabinM = new THREE.MeshStandardMaterial({ map: cabinT, roughness: 0.7 });
function switchPanel(name, x, y, z, w = 0.4, h = 0.25, ry = 0) { const g = prop(name, x, z, ry, y); mesh(box(w, h, 0.04), new THREE.MeshStandardMaterial({ map: canvasTex(128, 80, (c) => { c.fillStyle = '#4A5560'; c.fillRect(0, 0, 128, 80);
  for (let r = 0; r < 4; r++) for (let q = 0; q < 8; q++) { const xx = 8 + q * 15, yy = 8 + r * 18; c.fillStyle = '#2A2E34'; c.fillRect(xx, yy, 10, 10); c.fillStyle = pick(['#F6F1E7', '#F2D23A', '#B8312F', '#C9CDD2']); c.fillRect(xx + 4, yy + 1, 3, 7); c.fillStyle = '#F6F1E7'; c.fillRect(xx, yy + 12, 10, 2); } }) }), 0, 0, 0, g); return g; }
function checklist(name) { const g = prop(name, 0, 0); mesh(box(0.14, 0.2, 0.008), new THREE.MeshStandardMaterial({ map: canvasTex(64, 90, (c) => { c.fillStyle = '#F3EAD2'; c.fillRect(0, 0, 64, 90); c.fillStyle = '#2E4566'; for (let l = 0; l < 12; l++) c.fillRect(6, 8 + l * 6.5, 20 + (l * 17) % 34, 2); c.fillStyle = '#B8312F'; c.fillRect(6, 82, 24, 3); }) }), 0, 0, 0, g); mesh(box(0.01, 0.2, 0.012), M('#1E2228'), -0.07, 0, 0, g); return g; }
function filmMag(name) { const g = prop(name, 0, 0); mesh(box(0.1, 0.1, 0.05), M('#1E2228'), 0, 0, 0, g); mesh(box(0.08, 0.03, 0.002), M('#F2B53A'), 0, 0.02, 0.026, g); mesh(box(0.06, 0.012, 0.002), M('#F6F1E7'), 0, -0.02, 0.026, g); return g; }
function pencil(name) { const g = prop(name, 0, 0); const b = mesh(new THREE.CylinderGeometry(0.005, 0.005, 0.15, 6), M('#F2B53A'), 0, 0, 0, g); b.rotation.z = Math.PI / 2; mesh(new THREE.ConeGeometry(0.005, 0.02, 6), M('#D9B88A'), 0.085, 0, 0, g).rotation.z = -Math.PI / 2; return g; }
function windowFrame(name, x, y, z, s = 0.45) { const g = prop(name, x, z, 0, y); for (const [a, b, w, h] of [[0, s / 2, s + 0.08, 0.05], [0, -s / 2, s + 0.08, 0.05], [s / 2, 0, 0.05, s], [-s / 2, 0, 0.05, s]]) mesh(box(w, h, 0.08), M('#5E646A', { metalness: 0.4 }), a, b, 0, g);
  mesh(new THREE.PlaneGeometry(s, s), new THREE.MeshBasicMaterial({ color: '#BFE0F4', transparent: true, opacity: 0.06, depthWrite: false }), 0, 0, -0.02, g); return g; }
const fabricT = (base) => tex(64, 64, (c) => { c.fillStyle = base; c.fillRect(0, 0, 64, 64); for (let k = 0; k < 64; k += 3) { c.fillStyle = 'rgba(60,70,90,0.18)'; c.fillRect(k, 0, 1, 64); c.fillStyle = 'rgba(255,255,255,0.25)'; c.fillRect(0, k, 64, 1); }
  c.fillStyle = 'rgba(40,50,70,0.45)'; c.fillRect(0, 30, 64, 2); c.fillRect(30, 0, 2, 64); for (let i = 0; i < 120; i++) { c.fillStyle = pick(['rgba(46,69,102,0.35)', 'rgba(184,49,47,0.3)', 'rgba(0,0,0,0.2)']); c.fillRect(rnd() * 64, rnd() * 64, 2, 2); } }, [2, 3]);
const fabricM = new THREE.MeshStandardMaterial({ map: fabricT('#D8DEE6'), roughness: 0.9 });
const rockM = (() => { const m = new THREE.MeshStandardMaterial({ map: regT.clone(), color: C('#C9BCA6'), roughness: 1, flatShading: true }); m.map.repeat.set(2, 2); m.map.needsUpdate = true; return m; })();
const texRock = (g) => g && g.traverse((o) => { if (o.isMesh) o.material = rockM; });
function crew(o) { const p = folk({ top: '#D8DEE6', bottom: '#D8DEE6', longHair: false, collar: '#2E4566', shoes: '#F6F1E7', height: 1.78, ...o }); mesh(box(0.1, 0.05, 0.02), M('#2E4566'), 0.08, 0.42, 0.13, p.userData.body); p.traverse((m) => { if (m.isMesh && m.material.color && m.material.color.getHexString() === C('#D8DEE6').getHexString() && !m.material.map) m.material = fabricM; }); return p; }

// ================================================================= shots
// ---------------------------------------------------------------- A01: the camera at the window
if (S === 'A01') {
  const CAM = V(0.3, 30.24, 0.62), TGT = V(0, 30.2, -600);
  const { ea } = lunarView(CAM, TGT, { ridges: [[470, -0.3, 220, 14], [700, 0.35, 260, 18], [1000, -0.6, 300, 22]], far: [[2600, 0.1, 600, 30]], craters: [[300, 0.2, 30], [420, -0.4, 40]], rocks: [40, 120, 420, 1, 4], eD: 600, eF: -0.55, eY: 30, eR: 40 });
  renderer.toneMappingExposure = 1.45; hemi.intensity = 1.7; contrast(0.52); vibrance(1.85);
  { const w = holedWall(-0.6, 3, 2.4, [[0, 1.15, 0.6, 0.6]], cabinM); w.position.y = 29.0; } windowFrame('window frame', 0, 30.15, -0.58, 0.6);
  switchPanel('switch panel under the window', 0.05, 29.72, -0.56, 0.6, 0.18); switchPanel('switch panel by the window', 0.46, 30.15, -0.56, 0.22, 0.5);
  const cam = hasselblad(); hero(cam);
  const sleeves = []; for (const sd of [-1, 1]) { const s = new THREE.Group(); world.add(s); mesh(box(0.07, 0.07, 0.26), fabricM, 0, 0, 0.15, s); mesh(box(0.035, 0.08, 0.09), M(PAL.skin[1]), 0, 0.01, -0.02, s); sleeves.push({ s, sd }); }
  const cl = checklist('floating checklist'), fm = filmMag('floating film magazine'), pc = pencil('floating pencil'); atmo('checklist drifting'); atmo('pencil drifting');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); ea.position.y = mix(40, 52, e);
    cam.position.set(0.02 + 0.004 * Math.sin(t * 1.1), 30.12 + 0.003 * Math.sin(t * 1.7), mix(-0.2, -0.24, e)); cam.rotation.set(0.02, 0.05, 0.03 * Math.sin(t * 0.6));
    sleeves.forEach(({ s, sd }) => { s.position.set(cam.position.x + sd * 0.068, cam.position.y - 0.01, cam.position.z + 0.02); s.rotation.set(0.5, -sd * 0.2, 0); });
    cl.position.set(-0.12 + 0.02 * Math.sin(t * 0.4), 30.36 + 0.008 * t, -0.3); cl.rotation.set(0.3 + t * 0.05, 0.4, 0.2 + t * 0.08);
    fm.position.set(0.2, 29.92 - 0.004 * t, -0.25 + 0.01 * Math.sin(t)); fm.rotation.set(t * 0.12, t * 0.2, 0.3);
    pc.position.set(-0.12 + 0.008 * t, 29.98, -0.15); pc.rotation.set(t * 0.4, 0.2, t * 0.3);
    camera.position.set(mix(CAM.x, CAM.x - 0.04, e), CAM.y, mix(CAM.z, CAM.z - 0.1, e)); camera.lookAt(0.02, 30.1, -0.4); camera.fov = 40; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- A02 / A06: the spacecraft low over the Moon
if (S === 'A02' || S === 'A06') {
  const home = S === 'A06';
  const CAM = home ? V(0, 8, 26) : V(0, 6, 30), TGT = home ? V(0, 12, -400) : V(0, 7, -400);
  const { at, ea } = lunarView(CAM, TGT, { ridges: [[260, -0.5, 120, 30], [400, 0.4, 160, 40], [620, -0.1, 220, 55], [900, 0.7, 300, 70]], far: [[1800, -0.4, 600, 160, 'far highlands'], [2600, 0.3, 700, 200, 'far highlands']],
    craters: [[19, 0.35, 4], [34, -0.4, 7], [48, 0.5, 9], [70, -0.2, 12], [110, 0.6, 18], [140, -0.6, 20]], rocks: [26, 30, 120, 0.8, 3.2], eD: 2200, eF: home ? 0.1 : -0.45, eY: home ? 520 : 260, eR: home ? 170 : 120 });
  for (const [d, f, s] of (home ? [[17, -0.6, 5], [19, 0.7, 5.5], [24, -0.2, 4.5]] : [[16, -0.6, 2.6], [19, 0.75, 3.2], [22, -0.25, 1.8]])) { const [x, z] = at(d, f); texRock(rock(x, z, s, 'big boulder')); }
  renderer.toneMappingExposure = home ? 1.75 : 1.5; contrast(0.62); vibrance(1.15);
  const ship = csm('Apollo 8'); hero(ship); const puff = thrusterPuffs();
  update = (t, u, e) => { sweep.forEach((f) => f(t)); puff(t, ship.userData.quads[1]);
    if (home) { ship.position.set(0, 12, -t * 0.6); ship.rotation.set(0.25, Math.PI, 0.05 * t); camera.position.set(mix(1, -1, e), mix(8, 9, e), mix(26, 31, e)); camera.lookAt(0, 13.5, -10); camera.fov = 54; }
    else { ship.position.set(mix(4, -3, e), 9, 0); ship.rotation.set(0.1, -Math.PI / 2 + 0.25, 0.3 + 0.05 * t); ea.position.y = mix(230, 300, e); camera.position.set(mix(2, 0, e), 6, mix(30, 28, e)); camera.lookAt(mix(2, -1, e), 8.5, -20); camera.fov = 52; }
    camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- A03: "Look at that picture over there!"
if (S === 'A03') {
  const CAM = V(0.5, 31.0, 2.1), WIN = V(-0.35, 31.0, -1.3);
  const dir = WIN.clone().sub(CAM).normalize(); const TGT = CAM.clone().add(dir.clone().multiplyScalar(600));
  const { ea } = lunarView(CAM, TGT, { ridges: [[470, -0.3, 220, 14], [700, 0.35, 260, 18]], far: [[2600, 0.1, 600, 30]], eD: 600, eF: 0, eY: TGT.y, eR: 30 });
  renderer.toneMappingExposure = 1.1; hemi.intensity = 1.6; hemi.color.set('#FFE2BC'); contrast(0.55); vibrance(2.1); sun.position.set(6, 10, 12);
  const cab = new THREE.Group(); world.add(cab);
  { const w = holedWall(-1.3, 2.6, 2.4, [[-0.35, 1.4, 0.42, 0.42], [0.45, 1.4, 0.42, 0.42]], cabinM); w.position.y = 29.6; }
  for (const sx of [-1.3, 1.3]) { const m = mesh(new THREE.PlaneGeometry(3, 2.4), cabinM, sx, 30.8, 0, cab); m.rotation.y = -Math.sign(sx) * Math.PI / 2; }
  { const m = mesh(new THREE.PlaneGeometry(2.6, 3), cabinM, 0, 32.0, 0, cab); m.rotation.x = Math.PI / 2; const f = mesh(new THREE.PlaneGeometry(2.6, 3), new THREE.MeshStandardMaterial({ map: tex(128, 128, (c) => { c.fillStyle = '#6E747A'; c.fillRect(0, 0, 128, 128); for (let i = 0; i < 700; i++) { c.fillStyle = pick(['rgba(255,255,255,0.25)', 'rgba(0,0,0,0.3)']); c.fillRect(rnd() * 128, rnd() * 128, 2, 2); } c.strokeStyle = 'rgba(30,30,30,0.5)'; for (let x = 0; x < 128; x += 16) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 128); c.stroke(); } }, [4, 4]) }), 0, 29.6, 0, cab); f.rotation.x = -Math.PI / 2; }
  windowFrame('left window', -0.35, 31.0, -1.27, 0.42); windowFrame('right window', 0.45, 31.0, -1.27, 0.42);
  switchPanel('main panel', 0.05, 30.45, -1.25, 1.2, 0.55); switchPanel('upper panel', 0.05, 31.6, -1.25, 0.8, 0.25);
  for (let k = 0; k < 3; k++) { const g = prop(`couch ${k + 1}`, -0.5 + k * 0.5, -0.45, 0, 29.6); mesh(box(0.44, 0.12, 1.1), M('#8C949C', { metalness: 0.4 }), 0, 0.45, 0, g); mesh(box(0.4, 0.06, 0.9), new THREE.MeshStandardMaterial({ map: fabricT('#5E7A96') }), 0, 0.54, 0, g); for (const sd of [-1, 1]) mesh(box(0.04, 0.45, 0.04), M('#5E646A'), sd * 0.18, 0.22, 0.4, g); }
  { const g = prop('stowage lockers', 0.85, -1.0, -0.6, 30.1); mesh(box(0.5, 0.7, 0.3), new THREE.MeshStandardMaterial({ map: canvasTex(64, 96, (c) => { c.fillStyle = '#B9BEC4'; c.fillRect(0, 0, 64, 96); c.strokeStyle = '#4A5560'; c.lineWidth = 2; for (let y = 2; y < 96; y += 31) c.strokeRect(2, y, 60, 28); c.fillStyle = '#1E2228'; for (let y = 14; y < 96; y += 31) c.fillRect(28, y, 8, 4); }) }), 0, 0, 0, g); }
  for (const [x, y, z, col, nm] of [[-1.15, 31.2, -0.6, '#E07A2E', 'orange stowage bag'], [-1.15, 30.5, 0.2, '#2E6E9A', 'blue stowage bag'], [1.15, 31.3, -0.3, '#B8312F', 'red stowage bag'], [1.15, 30.6, 0.4, '#F2B53A', 'yellow stowage bag'], [0.9, 31.7, -1.1, '#2F7A4A', 'green food pack']]) { const g = prop(nm, x, z, 0, y); mesh(box(0.12, 0.35, 0.3), new THREE.MeshStandardMaterial({ map: fabricT(col) }), 0, 0, 0, g); mesh(box(0.13, 0.04, 0.31), M('#1E2228'), 0, 0.1, 0, g); }
  const anders = crew({ hair: PAL.hair[0] }); hero(anders); anders.position.set(-0.65, 29.95, -0.8); anders.rotation.y = Math.PI - 0.5;
  const cam = hasselblad('Hasselblad in Anders\'s hands'); cam.scale.setScalar(1.0);
  const borman = crew({ hair: PAL.hair[1] }); borman.position.set(0.3, 30.25, -0.7); borman.rotation.set(0.25, -2.6, 0.35);
  const lovell = crew({ hair: PAL.hair[2] || PAL.hair[0] }); lovell.position.set(-0.05, 29.7, -0.2); lovell.rotation.set(-0.15, Math.PI + 0.5, 0);
  const cl = checklist('floating checklist'), pc = pencil('floating pencil'); atmo('things floating'); atmo('heads turning');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); ea.position.y = TGT.y + mix(-6, 6, e);
    standPose(anders, t); const aa = anders.userData.arms; aa.forEach((a) => (a.rotation.x = -1.5)); anders.userData.hd.rotation.y = 0.15; anders.position.y = 29.95 + 0.02 * Math.sin(t * 0.8);
    anders.userData.body.updateMatrixWorld(); const hp = V(0, 0.42, 0.38); anders.userData.body.localToWorld(hp); cam.position.copy(hp); cam.rotation.set(0, anders.rotation.y + Math.PI, 0);
    standPose(borman, t + 1); borman.userData.arms[0].rotation.x = -1.2 + 0.2 * Math.sin(t * 1.3); borman.userData.hd.rotation.y = mix(0.5, -0.4, sm(1, 3, t)); borman.position.y = 30.25 + 0.03 * Math.sin(t * 0.6);
    sitPose(lovell, t); lovell.userData.hd.rotation.y = mix(0.6, -0.5, sm(2, 4.5, t)); lovell.userData.arms.forEach((a) => (a.rotation.x = -1.0));
    cl.position.set(0.3 + 0.01 * t, 31.15 + 0.01 * Math.sin(t), 0.6); cl.rotation.set(0.5 + t * 0.06, 0.6, t * 0.09); pc.position.set(0.05, 31.3 - 0.005 * t, 0.9); pc.rotation.set(t * 0.4, 0.3, t * 0.25);
    camera.position.set(CAM.x, CAM.y, mix(CAM.z, CAM.z - 0.25, e)); camera.lookAt(-0.3, 30.75, -1.0); camera.fov = 46; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- A04: the photo
if (S === 'A04') {
  const CAM = V(0, 20, 0), TGT = V(0, 22, -600);
  const { ea } = lunarView(CAM, TGT, { ridges: [[470, -0.2, 220, 26, 'near ridge'], [700, 0.5, 260, 40, 'crater rim ridge'], [1000, -0.6, 300, 55, 'second ridge'], [1500, 0.3, 400, 80, 'far ridge']],
    far: [[2600, -0.1, 600, 140, 'far highlands'], [3200, 0.7, 700, 170, 'far highlands']], craters: [[160, 0.3, 20], [260, -0.4, 30], [380, 0.6, 40]], rocks: [30, 60, 400, 1, 5], eD: 600, eF: 0.05, eY: 5, eR: 40 });
  renderer.toneMappingExposure = 1.25; contrast(0.62); vibrance(1.3); hero(ea);
  update = (t, u, e) => { sweep.forEach((f) => f(t)); ea.position.y = mix(4, 44, e);
    camera.position.set(0, 20, mix(0, -40, e)); camera.lookAt(TGT.x, mix(21, 25, e), TGT.z); camera.fov = mix(30, 28, e); camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- A05: back home, a newsstand in 1969
const coverT = (kind) => canvasTex(96, 128, (c) => { const g = c.createLinearGradient(0, 0, 0, 128); g.addColorStop(0, '#0E1424'); g.addColorStop(1, '#1E2A44'); c.fillStyle = g; c.fillRect(0, 0, 96, 128);
  for (let i = 0; i < 40; i++) { c.fillStyle = 'rgba(255,255,255,0.6)'; c.fillRect(rnd() * 96, rnd() * 80, 1, 1); }
  c.fillStyle = '#4A82B4'; c.beginPath(); c.arc(48, 62, 18, 0, 7); c.fill(); c.fillStyle = '#F6F9FA'; c.fillRect(34, 56, 20, 3); c.fillRect(40, 66, 14, 2); c.fillStyle = 'rgba(10,14,30,0.85)'; c.beginPath(); c.arc(48, 62, 18, -Math.PI / 2, Math.PI / 2); c.fill();
  c.fillStyle = '#A89B86'; c.beginPath(); c.ellipse(48, 140, 90, 64, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(80,70,60,0.5)'; for (let i = 0; i < 30; i++) c.fillRect(rnd() * 96, 88 + rnd() * 40, 4, 2);
  c.fillStyle = kind === 1 ? '#F2D23A' : kind === 2 ? '#B8312F' : '#F6F1E7'; c.fillRect(0, 0, 96, 18); c.fillStyle = '#1E2228'; c.fillRect(8, 6, 56, 6); });
const plainCover = (col) => canvasTex(48, 64, (c) => { c.fillStyle = col; c.fillRect(0, 0, 48, 64); c.fillStyle = '#F6F1E7'; c.fillRect(4, 4, 40, 8); c.fillStyle = 'rgba(0,0,0,0.3)'; c.fillRect(8, 20, 32, 30); c.fillStyle = '#1E2228'; for (let l = 0; l < 3; l++) c.fillRect(6, 54 + l * 3, 20 + l * 6, 1); });
const winT = (base) => tex(128, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 128, 256); for (let y = 8; y < 256; y += 22) for (let x = 8; x < 128; x += 20) { g.fillStyle = '#3A4A5A'; g.fillRect(x, y, 12, 14); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(x, y + 14, 12, 2); } g.fillStyle = 'rgba(0,0,0,0.25)'; for (let y = 0; y < 256; y += 66) g.fillRect(0, y, 128, 4); });
function block(name, x, z, w, h, d, base) { const g = prop(name, x, z, 0); const t = winT(base); t.repeat.set(Math.max(1, Math.round(w / 6)), Math.max(1, Math.round(h / 12))); mesh(box(w, h, d), new THREE.MeshStandardMaterial({ map: t }), 0, h / 2, 0, g); mesh(box(w + 0.6, 0.6, d + 0.6), M('#8C847A'), 0, h, 0, g); return g; }
function car(name, col, x, z, ry) { const g = prop(name, x, z, ry); mesh(box(1.9, 0.7, 5.0), M(col, { roughness: 0.4 }), 0, 0.6, 0, g); mesh(box(1.7, 0.55, 2.4), M(col), 0, 1.2, -0.2, g); mesh(box(1.72, 0.4, 2.2), M('#3A4A5A', { roughness: 0.2 }), 0, 1.22, -0.2, g);
  for (const [a, b] of [[-0.9, 1.6], [0.9, 1.6], [-0.9, -1.6], [0.9, -1.6]]) mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.24, 12), M('#1E2228'), a, 0.34, b, g).rotation.z = Math.PI / 2; mesh(box(1.95, 0.12, 0.1), M('#C9CDD2', { metalness: 0.6 }), 0, 0.45, 2.52, g); return g; }
if (S === 'A05') {
  richSky(['#4A8FD0', '#6AA6DC', '#9CC4E6', '#DCE8F0'], 300); scene.fog = new THREE.Fog(C('#DCE8F0'), 60, 260); wideLight(); hemi.intensity = 1.45; renderer.toneMappingExposure = 1.15; contrast(0.55); vibrance(1.15); shadowBox(0, -6, 30, [0.6, 1, 0.5]);
  const walk = mesh(new THREE.PlaneGeometry(80, 9), new THREE.MeshStandardMaterial({ map: tex(128, 128, (c) => { c.fillStyle = '#C9C0B0'; c.fillRect(0, 0, 128, 128); c.fillStyle = 'rgba(80,70,60,0.45)'; for (let k = 0; k < 128; k += 32) { c.fillRect(k, 0, 2, 128); c.fillRect(0, k, 128, 2); } for (let i = 0; i < 700; i++) { c.fillStyle = pick(['rgba(90,80,70,0.3)', 'rgba(255,255,255,0.35)']); c.fillRect(rnd() * 128, rnd() * 128, 2, 2); } }, [40, 5]) }), 0, 0.02, -1.5); walk.rotation.x = -Math.PI / 2; walk.receiveShadow = true;
  const road = mesh(new THREE.PlaneGeometry(200, 14), new THREE.MeshStandardMaterial({ map: tex(128, 128, (c) => { c.fillStyle = '#5A5A5E'; c.fillRect(0, 0, 128, 128); for (let i = 0; i < 2000; i++) { c.fillStyle = pick(['rgba(0,0,0,0.3)', 'rgba(255,255,255,0.18)']); c.fillRect(rnd() * 128, rnd() * 128, 2, 2); } c.fillStyle = '#F2D23A'; c.fillRect(0, 62, 60, 4); }, [40, 3]) }), 0, 0.01, -13); road.rotation.x = -Math.PI / 2; road.receiveShadow = true;
  const far = mesh(new THREE.PlaneGeometry(200, 8), walk.material, 0, 0.02, -24); far.rotation.x = -Math.PI / 2;
  mesh(box(80, 0.18, 0.3), M('#A8A090'), 0, 0.09, -6.1);
  // hero: the rack of magazines with the Earthrise cover
  const rack = prop('magazine rack with the Earthrise cover', 0, 0, 0); hero(rack); mesh(box(1.6, 1.5, 0.08), M('#2F7A4A'), 0, 0.85, -0.2, rack);
  for (let r = 0; r < 3; r++) { mesh(box(1.6, 0.04, 0.3), M('#25603A'), 0, 0.35 + r * 0.45, -0.05, rack); for (let k = 0; k < 4; k++) { const er = r === 1 || (r === 2 && k % 2 === 0) || (r === 0 && k === 1); const m = mesh(new THREE.PlaneGeometry(0.3, 0.4), new THREE.MeshStandardMaterial({ map: er ? coverT(k % 3) : plainCover(pick(['#B65E48', '#F2B53A', '#2A8C9A', '#8C3A2E'])) }), -0.57 + k * 0.38, 0.58 + r * 0.45, -0.1); m.rotation.x = -0.25; } }
  mesh(box(1.7, 0.2, 0.1), new THREE.MeshStandardMaterial({ map: canvasTex(128, 16, (c) => { c.fillStyle = '#B8312F'; c.fillRect(0, 0, 128, 16); c.fillStyle = '#F6F1E7'; c.fillRect(20, 5, 88, 6); }) }), 0, 1.7, -0.2, rack); for (const sd of [-1, 1]) mesh(box(0.06, 1.8, 0.4), M('#25603A'), sd * 0.82, 0.9, -0.1, rack);
  { const g = prop('newsstand kiosk', 0.4, -2.2, 0); mesh(box(3.2, 2.2, 1.6), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = '#2F7A4A'; c.fillRect(0, 0, 64, 64); c.fillStyle = 'rgba(0,0,0,0.25)'; for (let x = 0; x < 64; x += 8) c.fillRect(x, 0, 2, 64); }, [3, 2]) }), 0, 1.1, 0, g); mesh(box(3.6, 0.15, 2.2), M('#B8312F'), 0, 2.4, 0.2, g);
    for (let k = 0; k < 9; k++) mesh(new THREE.PlaneGeometry(0.28, 0.36), new THREE.MeshStandardMaterial({ map: k % 3 === 1 ? coverT(k % 3) : plainCover(pick(['#B65E48', '#F2B53A', '#2A8C9A', '#F6F1E7'])) }), -1.3 + (k % 5) * 0.62, 1.4 + Math.floor(k / 5) * 0.45, 0.81, g); }
  const vendor = folk({ top: '#8C3A2E', bottom: '#2A2A2E', hat: 'cap', hatCol: '#2E4566', longHair: false }); vendor.position.set(1.6, 0, -1.2); vendor.rotation.y = -0.4;
  { const g = prop('mailbox', -1.7, 3.2, 0.2); mesh(box(0.5, 0.9, 0.5), M('#2E4566'), 0, 0.75, 0, g); mesh(new THREE.CylinderGeometry(0.25, 0.25, 0.5, 12, 1, false, 0, Math.PI), M('#2E4566'), 0, 1.2, 0, g).rotation.z = Math.PI / 2; for (const sd of [-1, 1]) mesh(box(0.05, 0.3, 0.05), M('#1E2228'), sd * 0.2, 0.15, 0, g); }
  { const g = prop('newspaper bundle', 1.3, 3.6, 0.5); for (let k = 0; k < 5; k++) mesh(box(0.42, 0.05, 0.3), M(k % 2 ? '#E8E4DA' : '#D9CCAA'), 0, 0.03 + k * 0.05, 0, g); mesh(box(0.02, 0.27, 0.32), M('#A8703F'), 0, 0.13, 0, g); }
  { const g = prop('street lamp', 2.8, -5.4, 0); mesh(new THREE.CylinderGeometry(0.08, 0.12, 5, 8), M('#2A2E34'), 0, 2.5, 0, g); mesh(box(0.9, 0.08, 0.08), M('#2A2E34'), -0.4, 4.9, 0, g); mesh(new THREE.ConeGeometry(0.25, 0.3, 10), M('#2A2E34'), -0.8, 4.75, 0, g); }
  { const g = prop('post office across the street', -5, -30, 0); mesh(box(16, 9, 6), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = '#C9B89A'; c.fillRect(0, 0, 64, 64); c.fillStyle = 'rgba(80,60,40,0.3)'; for (let y = 0; y < 64; y += 8) c.fillRect(0, y, 64, 1); }, [6, 4]) }), 0, 4.5, 0, g); for (let k = 0; k < 6; k++) mesh(new THREE.CylinderGeometry(0.4, 0.4, 7, 10), M('#E8E4DA'), -6 + k * 2.4, 3.5, 3.4, g);
    mesh(box(16.5, 1.2, 6.5), M('#E8E4DA'), 0, 9.4, 0, g); mesh(box(6, 0.8, 0.1), new THREE.MeshStandardMaterial({ map: canvasTex(128, 16, (c) => { c.fillStyle = '#E8E4DA'; c.fillRect(0, 0, 128, 16); c.fillStyle = '#2E4566'; c.fillRect(10, 5, 108, 6); }) }), 0, 8.2, 3.6, g);
    const poster = mesh(new THREE.PlaneGeometry(2.2, 2.8), new THREE.MeshStandardMaterial({ map: canvasTex(110, 140, (c) => { c.fillStyle = '#F6F1E7'; c.fillRect(0, 0, 110, 140); c.drawImage(coverT(3).image, 15, 10, 80, 100); c.fillStyle = '#2E4566'; c.font = 'bold 9px serif'; c.fillText('In the beginning God...', 8, 124); c.fillStyle = '#B8312F'; c.fillText('6c', 86, 136); }) }), 3.5, 2.2, 3.05, g); }
  block('office block', -22, -40, 14, 34, 12, '#B65E48'); block('tall office block', 10, -44, 14, 52, 12, '#C9B89A'); block('far tower', 26, -56, 12, 70, 12, '#8C847A'); block('corner block', -38, -36, 12, 26, 12, '#D8C4A0'); block('bank building', 22, -32, 10, 22, 8, '#A8703F');
  for (const [x, z] of [[-6, -5.2], [7, -5.4], [-14, -25], [14, -25]]) leafyTree(x, z, 0.9);
  const cars = [car('sedan', '#B8312F', -12, -10.5, Math.PI / 2), car('station wagon', '#F2D23A', 8, -15, -Math.PI / 2), car('parked coupe', '#2A8C9A', 12, -7.6, Math.PI / 2)]; atmo('cars passing');
  sweep.push(crowd([[-8, 2.4, 8, 2.4], [-9, -3.6, 9, -3.6]], 2, 'people walking', { coat: true }));
  const rd = idlers([[-0.7, 1.0, Math.PI + 0.3], [0.9, 1.2, Math.PI - 0.4]]); sweep.push(rd.upd); atmo('pages flapping');
  const mag = mesh(new THREE.PlaneGeometry(0.3, 0.4), new THREE.MeshStandardMaterial({ map: coverT(1), side: THREE.DoubleSide }), 0, 0, 0);
  sweep.push(pigeons([[-3, 0.6], [-2.6, 1.0], [3.2, 0.2], [3.6, 0.7], [-4, -1]]));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(vendor, t); vendor.userData.arms[1].rotation.x = -0.8 + 0.3 * Math.sin(t * 1.2);
    const r0 = rd.ps[0]; r0.userData.arms.forEach((a) => (a.rotation.x = -1.3)); r0.userData.hd.rotation.x = 0.4; mag.position.set(r0.position.x - 0.32 * Math.sin(r0.rotation.y + Math.PI), 1.25, r0.position.z - 0.32 * Math.cos(r0.rotation.y + Math.PI)); mag.rotation.set(-0.5, r0.rotation.y, 0.1 * Math.sin(t * 2));
    cars[0].position.x = -12 + t * 5; cars[1].position.x = 8 - t * 4;
    camera.position.set(mix(1.2, 0.9, e), mix(1.75, 1.7, e), mix(6.2, 5.0, e)); camera.lookAt(0, 1.2, -1.5); camera.fov = 50; camera.updateProjectionMatrix(); };
}

run(update);
