// Gemini 6A: "The First Song Ever Played in Space". On This Day Short for 16 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js, SKILL.md v1.2.
// A reconstruction, not archival footage: spacecraft, mission control, crew and recovery ships are stylised.
// Facts (Wikipedia "Gemini 6A"; Smithsonian National Air and Space Museum, "Tom Stafford's Jingle Bells and Wally Schirra's Harmonica",
//   read 7 Dec 2026): crew Walter M. Schirra Jr. and Thomas P. Stafford; launched 15 Dec 1965; rendezvous with Gemini 7, as close as
//   one foot (30 cm); on 16 Dec Stafford radioed an object that "looks like a satellite going from north to south, up in a polar orbit"
//   that might re-enter soon, then Schirra played "Jingle Bells" on an eight-note Hohner "Little Lady" harmonica and Stafford a handful
//   of small sleigh bells; dental floss and Velcro let them hang the instruments on the cabin wall; splashdown 16 Dec 1965 in the
//   North Atlantic, recovered by USS Wasp, the first recovery shown live on TV; the Smithsonian says they were the first instruments
//   played in space and keeps them on display.
// Colour meaning: matte black + white adapter = Gemini; signal yellow = the harmonica (the evidence); teal = mission control screens.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// J01 hook, CLOSE (+6 deg, 44 deg FOV, push-in 8%). Location: Earth orbit, 16 Dec 1965.
//   Hero: Gemini 6, two faces at the windows, a little yellow harmonica glinting inside. Midground: RCS thruster puffs, the window frames, an antenna.
//   Background: Earth with weather below, the Moon, stars. Atmosphere: clouds turning, thruster puffs, sunlight glints.
// J02 the rendezvous, CLOSE (+4 deg, 46 deg FOV, slow arc). Location: orbit, 15 Dec 1965.
//   Hero: Gemini 7 nose to nose with Gemini 6, about 30 cm apart. Midground: both capsules, puffs, Gemini 7's crew at its windows.
//   Background: Earth's curve, the terminator, stars. Atmosphere: puffs, Earth turning.
// J03 the report, MEDIUM (+8 deg, 50 deg FOV, push-in). Location: Mission Control, Houston, 1965.
//   Foreground: a console edge with an ashtray-free desk, a coffee cup, a headset. Hero: the CAPCOM with a headset, leaning in.
//   Midground: rows of grey-green consoles, eight controllers, a clock, the big world map with the ground track. Background: the viewing gallery
//   glass and the back wall. Atmosphere: screens flicker, heads turn, a controller walks past.
// J04 the music, CLOSE (+2 deg, 40 deg FOV, slow push). Location: inside Gemini 6, 16 Dec 1965.
//   Hero: Schirra with the harmonica, Stafford with the bells. Midground: the instrument panel, dials, switches, the two hatches' windows, a checklist
//   book floating. Background: Earth through the windows. Atmosphere: bells swinging on their floss, the checklist drifting, lights blinking.
// J05 the laughter, MEDIUM (+10 deg, 52 deg FOV, pull-back). Location: Mission Control again, from another side.
//   Foreground: chair backs, a console corner. Hero: controllers laughing. Midground: consoles, clock, map, a man with a clipboard walking.
//   Background: gallery glass, back wall. Atmosphere: people moving, screens.
// J06 splashdown, WIDE (+18 deg, 56 deg FOV, slow orbit). Location: North Atlantic, 16 Dec 1965.
//   Foreground: a swell crest, a dye-marker patch. Hero: Gemini 6 bobbing in its flotation collar, frogmen in a raft beside it.
//   Midground: a recovery helicopter hovering, a second raft, the dye marker. Background: the carrier USS Wasp, an escort destroyer, clouds.
//   Atmosphere: waves rolling, rotor turning, spray, gulls.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, sky, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, sitPose, prop, run, hero, atmo } from './wbt_kit.js';
import { richSky, aim, wideLight, contrast, texRows, crows } from './wbt_common.js';
import { shadowBox, folk, crowd, pick, puffs, vibrance } from './wbt_hol.js';

const S = SHOT;
window.SHOT_SIZE = { J01: 'close', J02: 'close', J03: 'medium', J04: 'close', J05: 'medium', J06: 'wide' }[S] || 'wide';
let update = () => {}, overlay = () => {};
const sweep = [];
camera.near = 0.05; camera.far = 6000; camera.updateProjectionMatrix();

// ---------------------------------------------------------------- the spacecraft (origin at the heat shield, nose along +z)
const hullTex = canvasTex(512, 256, (g) => { g.fillStyle = '#30343B'; g.fillRect(0, 0, 512, 256); for (let x = 0; x < 512; x += 8) { g.fillStyle = x % 16 ? '#3C414A' : '#262A30'; g.fillRect(x, 0, 3, 256); }
  for (let y = 0; y < 256; y += 32) { g.fillStyle = '#5A606A'; g.fillRect(0, y, 512, 2); for (let x = 4; x < 512; x += 12) { g.fillStyle = '#7C828C'; g.fillRect(x, y + 5, 2, 2); } }
  for (let i = 0; i < 40; i++) { g.fillStyle = pick(['#4A4F58', '#565C66', '#22252A']); g.fillRect(rnd() * 500, rnd() * 250, 10 + rnd() * 30, 6 + rnd() * 14); }
  g.save(); g.translate(130, 128); g.rotate(-Math.PI / 2); g.fillStyle = '#F1EEE6'; g.font = 'bold 22px sans-serif'; g.textAlign = 'center'; g.fillText('UNITED STATES', 0, 0); g.restore();
  g.fillStyle = '#B65E48'; for (let k = 0; k < 7; k++) g.fillRect(380 + k * 0, 90 + k * 11, 54, 6); g.fillStyle = '#F6F1E7'; for (let k = 0; k < 6; k++) g.fillRect(380, 96 + k * 11, 54, 5); g.fillStyle = '#2E4566'; g.fillRect(380, 90, 24, 36); });
const blackM = new THREE.MeshStandardMaterial({ map: hullTex, roughness: 0.42, metalness: 0.35 }); const ribM = M('#3E434B', { roughness: 0.5, metalness: 0.4 }); const whiteM = M('#F1EEE6', { roughness: 0.6 });
function gemini(name, crew = true) { const g = prop(name, 0, 0); const cap = new THREE.Group(); g.add(cap);
  const shell = mesh(new THREE.CylinderGeometry(0.5, 1.15, 2.3, 16, 1, true), blackM, 0, 0, 1.15, cap); shell.rotation.x = Math.PI / 2; shell.material.side = THREE.DoubleSide;
  for (let k = 0; k < 16; k++) { const a = k / 16 * 6.283; const r = mesh(box(0.04, 0.03, 2.32), ribM, Math.cos(a) * 0.84, Math.sin(a) * 0.84, 1.15, cap); r.rotation.set(Math.sin(a) * 0.28, -Math.cos(a) * 0.28, 0); r.position.set(Math.cos(a) * 0.83, Math.sin(a) * 0.83, 1.15); r.lookAt(Math.cos(a) * 0.5, Math.sin(a) * 0.5, 2.3); }
  mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.9, 14), blackM, 0, 0, 2.75, cap).rotation.x = Math.PI / 2;      // RCS section
  mesh(new THREE.CylinderGeometry(0.36, 0.5, 0.6, 14), blackM, 0, 0, 3.5, cap).rotation.x = Math.PI / 2;     // R&R section
  mesh(new THREE.CylinderGeometry(0.2, 0.36, 0.2, 12), ribM, 0, 0, 3.9, cap).rotation.x = Math.PI / 2;
  mesh(new THREE.CylinderGeometry(1.17, 1.17, 0.12, 20), M('#5E5A57', { roughness: 0.7 }), 0, 0, 0.0, cap).rotation.x = Math.PI / 2;   // heat shield edge
  const glass = new THREE.MeshStandardMaterial({ color: C('#2E4566'), roughness: 0.15, metalness: 0.2, emissive: C('#1B2A4A'), emissiveIntensity: 0.4 });
  const winTex = (skin) => canvasTex(96, 128, (g) => { const gr = g.createLinearGradient(0, 0, 96, 128); gr.addColorStop(0, '#3A5F8C'); gr.addColorStop(1, '#14203A'); g.fillStyle = gr; g.fillRect(0, 0, 96, 128);
    if (crew) { g.fillStyle = '#E8E4DA'; g.beginPath(); g.arc(48, 70, 34, 0, 7); g.fill(); g.fillStyle = skin; g.beginPath(); g.ellipse(48, 74, 19, 23, 0, 0, 7); g.fill(); g.fillStyle = '#2A2D33'; g.fillRect(38, 68, 5, 5); g.fillRect(54, 68, 5, 5); g.fillStyle = '#B9BEC4'; g.fillRect(10, 104, 76, 10); }
    g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.moveTo(0, 30); g.lineTo(30, 0); g.lineTo(44, 0); g.lineTo(0, 44); g.fill(); });
  const wins = [-1, 1].map((s, k) => { const w = new THREE.Group(); cap.add(w); w.position.set(s * 0.3, 0.79, 1.4); w.rotation.set(0.276, 0, -s * 0.36); mesh(box(0.4, 0.04, 0.54), M('#8C847A', { metalness: 0.5 }), 0, 0, 0, w);
    const gl = mesh(new THREE.PlaneGeometry(0.32, 0.46), new THREE.MeshStandardMaterial({ map: winTex(k ? '#E0AE84' : '#F1C9A5'), roughness: 0.15, metalness: 0.1, emissive: C('#FFFFFF'), emissiveMap: winTex(k ? '#E0AE84' : '#F1C9A5'), emissiveIntensity: 0.55 }), 0, 0.025, 0, w); gl.rotation.x = -Math.PI / 2; gl.castShadow = false; return w; });
  // the adapter behind the capsule (white, widening)
  const ad = mesh(new THREE.CylinderGeometry(1.15, 1.52, 2.3, 18), whiteM, 0, 0, -1.2, g); ad.rotation.x = Math.PI / 2; mesh(new THREE.CylinderGeometry(1.53, 1.53, 0.08, 18), ribM, 0, 0, -2.35, g).rotation.x = Math.PI / 2;
  for (let k = 0; k < 8; k++) { const a = k / 8 * 6.283; mesh(box(0.06, 0.06, 2.3), M('#D9D2C5'), Math.cos(a) * 1.34, Math.sin(a) * 1.34, -1.2, g); }
  const ant = mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.9, 4), M('#C9C3B8'), 0.3, -0.9, -1.2, g); ant.rotation.x = 0.6;
  g.userData.cap = cap; return g; }
function rcsPuffs(g, spots) { const out = spots.map(([x, y, z, dx, dy, dz]) => { const p = prop('thruster puff', 0, 0); p.userData.local = V(x, y, z); const m = mesh(new THREE.ConeGeometry(0.12, 0.7, 8, 1, true), new THREE.MeshBasicMaterial({ color: C('#E9EEF2'), transparent: true, opacity: 0.5, depthWrite: false, fog: false }), 0, 0, 0, p); m.lookAt(V(x + dx, y + dy, z + dz)); m.rotateX(-Math.PI / 2); m.castShadow = false; return p; }); atmo('thruster puffs');
  return (t) => out.forEach((p, k) => { g.updateMatrixWorld(); p.position.copy(p.userData.local).applyMatrix4(g.matrixWorld); p.quaternion.copy(g.quaternion); const on = Math.sin(t * 2.3 + k * 1.9) > 0.2; p.visible = on; p.scale.setScalar(0.8 + 0.4 * Math.sin(t * 30 + k)); }); }

// ---------------------------------------------------------------- Earth, Moon, stars
const earthTex = canvasTex(2048, 1024, (g) => { g.fillStyle = '#2A78B4'; g.fillRect(0, 0, 2048, 1024);
  for (let i = 0; i < 900; i++) { g.fillStyle = pick(['rgba(18,70,120,0.25)', 'rgba(70,150,200,0.22)', 'rgba(40,110,170,0.3)']); g.beginPath(); g.ellipse(rnd() * 2048, rnd() * 1024, 30 + rnd() * 120, 10 + rnd() * 50, rnd() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 26; i++) { const x = rnd() * 2048, y = rnd() * 1024, r = 50 + rnd() * 170; const col = pick(['#5E8C46', '#7A9A4E', '#A48A58', '#6E9A50']);
    for (let q = 0; q < 9; q++) { const cx = x + (rnd() - 0.5) * r * 1.6, cy = y + (rnd() - 0.5) * r; g.fillStyle = q ? pick(['#5E8C46', '#7A9A4E', '#A48A58', '#8C7A4E', col]) : col; g.beginPath(); for (let k = 0; k < 16; k++) { const a = k / 16 * 6.283, rr = r * (0.3 + rnd() * 0.4); k ? g.lineTo(cx + Math.cos(a) * rr * 1.3, cy + Math.sin(a) * rr) : g.moveTo(cx + Math.cos(a) * rr * 1.3, cy + Math.sin(a) * rr); } g.fill(); }
    g.strokeStyle = 'rgba(120,200,230,0.5)'; g.lineWidth = 3; g.beginPath(); g.ellipse(x, y, r * 1.1, r * 0.7, 0, 0, 7); g.stroke(); }
  for (let i = 0; i < 1800; i++) { g.fillStyle = `rgba(255,255,255,${0.12 + rnd() * 0.35})`; const x = rnd() * 2048, y = rnd() * 1024; g.beginPath(); g.ellipse(x, y, 8 + rnd() * 40, 3 + rnd() * 10, (rnd() - 0.5) * 0.5, 0, 7); g.fill(); }
  for (let i = 0; i < 60; i++) { const x = rnd() * 2048, y = rnd() * 1024; for (let k = 0; k < 30; k++) { g.fillStyle = `rgba(255,255,255,${0.3 + rnd() * 0.4})`; g.beginPath(); g.ellipse(x + k * 9 + rnd() * 20, y + Math.sin(k * 0.3) * 30 + rnd() * 16, 10 + rnd() * 22, 5 + rnd() * 9, 0, 0, 7); g.fill(); } } });
earthTex.wrapS = earthTex.wrapT = THREE.RepeatWrapping; earthTex.repeat.set(10, 5); earthTex.anisotropy = 16;
function earth(y, r) { const g = prop('Earth', 0, 0, 0, y); const m = mesh(new THREE.SphereGeometry(r, 96, 48), new THREE.MeshStandardMaterial({ map: earthTex, roughness: 0.9, emissive: C('#16304A'), emissiveIntensity: 0.25 }), 0, 0, 0, g); m.castShadow = m.receiveShadow = false;
  const halo = mesh(new THREE.SphereGeometry(r * 1.015, 64, 32), new THREE.MeshBasicMaterial({ color: C('#9FD3F5'), transparent: true, opacity: 0.35, side: THREE.BackSide, depthWrite: false, fog: false }), 0, 0, 0, g); halo.castShadow = false; atmo('weather turning below'); g.userData.ball = m; return g; }
function starfield(n = 26000, r = 4000) { const g = prop('star field', 0, 0); const p = new Float32Array(n * 3), col = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const u = rnd() * 2 - 1, a = rnd() * 6.283, s = Math.sqrt(1 - u * u); p.set([Math.cos(a) * s * r, u * r, Math.sin(a) * s * r], i * 3); const c = C(rnd() < 0.2 ? '#FFE2B8' : '#FFFFFF').multiplyScalar(0.6 + rnd() * 0.6); col.set([c.r, c.g, c.b], i * 3); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(p, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.add(new THREE.Points(geo, new THREE.PointsMaterial({ size: 2.2, sizeAttenuation: false, vertexColors: true, fog: false }))); return g; }
function moon(x, y, z) { const g = prop('the Moon', x, z, 0, y); mesh(new THREE.SphereGeometry(40, 18, 12), M('#D9D2C5', { roughness: 1 }), 0, 0, 0, g).castShadow = false; for (let i = 0; i < 8; i++) { const c = mesh(new THREE.CircleGeometry(4 + rnd() * 6, 8), M('#B9B4AC'), 0, 0, 0, g); const a = rnd() * 6.283, b = rnd() * 3; c.position.set(Math.cos(a) * Math.sin(b) * 40.2, Math.cos(b) * 40.2, Math.sin(a) * Math.sin(b) * 40.2); c.lookAt(0, 0, 0); c.rotateY(Math.PI); c.castShadow = false; } return g; }
function spaceLight() { scene.fog = null; scene.background = canvasTex(512, 1024, (g) => { const gr = g.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, '#101A36'); gr.addColorStop(0.55, '#24386A'); gr.addColorStop(0.8, '#4D6FB0'); gr.addColorStop(1, '#9FC8F0'); g.fillStyle = gr; g.fillRect(0, 0, 512, 1024);
  for (let i = 0; i < 260; i++) { g.strokeStyle = `rgba(150,180,255,${0.05 + rnd() * 0.08})`; g.lineWidth = 2 + rnd() * 6; const y = rnd() * 900, x = rnd() * 512; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + 40, y - 10, x + 90, y + 10, x + 160, y); g.stroke(); }
  for (let i = 0; i < 2600; i++) { const b = rnd(); g.fillStyle = `rgba(255,${230 + rnd() * 25},${200 + rnd() * 55},${0.35 + b * 0.65})`; const r = b > 0.93 ? 2.2 : b > 0.7 ? 1.4 : 0.9; g.fillRect(rnd() * 512, rnd() * 820, r, r); } });
  hemi.intensity = 1.4; hemi.color.set('#E8F0FF'); hemi.groundColor.set('#5A8ABA'); fill.intensity = 1.1; fill.color.set('#9FD3F5'); sun.intensity = 3.8; sun.castShadow = false; renderer.toneMappingExposure = 1.25; vibrance(1.3); }

function earthBelow() { const g = prop('Earth below', 0, 0, 0, -320); const tex = earthTex.clone(); tex.needsUpdate = true; tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(12, 12);
  const pl = mesh(new THREE.PlaneGeometry(16000, 16000), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.9, emissive: C('#16304A'), emissiveIntensity: 0.3 }), 0, 0, 0, g); pl.rotation.x = -Math.PI / 2; pl.castShadow = pl.receiveShadow = false;
  const n = 4200, im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ color: C('#FFFFFF'), roughness: 1, flatShading: true, emissive: C('#9FB8CC'), emissiveIntensity: 0.25 }), n); g.add(im); const o = new THREE.Object3D();
  let cx = 0, cz = 0; for (let i = 0; i < n; i++) { if (i % 7 === 0) { const r = Math.sqrt(rnd()) * 4200, a = rnd() * 6.283; cx = Math.cos(a) * r; cz = Math.sin(a) * r; } o.position.set(cx + (rnd() - 0.5) * 90, 6 + rnd() * 14, cz + (rnd() - 0.5) * 60); o.scale.set(14 + rnd() * 26, 6 + rnd() * 10, 14 + rnd() * 26); o.rotation.y = rnd() * 3; o.updateMatrix(); im.setMatrixAt(i, o.matrix); }
  scene.fog = new THREE.Fog(C('#9CC9EE'), 1400, 7000); atmo('clouds drifting below');
  g.userData.drift = (t) => { g.position.z = -320 * 0 + t * 7; g.position.y = -320; }; return g; }
if (S === 'J01' || S === 'J02') {
  spaceLight(); starfield(); const E0 = earthBelow(); moon(-2600, 260, 900); for (let k = 0; k < 4; k++) { const d = prop('orbital debris glint', S === 'J01' ? -2 - k * 1.6 : 3 - k * 2.5, S === 'J01' ? -2 - k * 3 : 12 + k * 3, 0, 1.0 - k * 0.5); mesh(new THREE.OctahedronGeometry(0.08, 0), E('#FFF1DC', 1.4), 0, 0, 0, d).castShadow = false; } sun.position.set(30, 20, 40); fill.position.set(-10, -20, -5);
  const g6 = gemini('Gemini 6'); hero(g6); const cap = g6.userData.cap;
  sweep.push(rcsPuffs(g6, [[0.5, 0, 2.6, 1, 0, 0], [-0.5, 0, 2.7, -1, 0, 0], [0, 0.5, 2.8, 0, 1, 0], [0, -0.5, 2.9, 0, -1, 0]]));
  if (S === 'J01') { // the harmonica glinting at the right window
    const h = mesh(box(0.1, 0.025, 0.035), M(PAL.signal, { metalness: 0.5, roughness: 0.3 }), 0.33, 0.66, 1.42, cap); atmo('harmonica glinting');
    const g7 = gemini('Gemini 7 nearby'); g7.position.set(-5.5, -2.2, -8); g7.rotation.set(0.15, 2.3, 0.4); sweep.push(rcsPuffs(g7, [[0.5, 0, 2.6, 1, 0, 0]])); }
  let g7; if (S === 'J02') { g7 = gemini('Gemini 7'); hero(g7); g7.rotation.y = Math.PI; g7.position.set(0.1, 0.05, 8.45); sweep.push(rcsPuffs(g7, [[0.5, 0, 2.6, 1, 0, 0], [-0.5, 0, 2.7, -1, 0, 0]])); }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); E0.userData.drift(t);
    if (S === 'J01') { g6.rotation.set(0.05, 0.2 + 0.01 * t, -0.25 + 0.03 * Math.sin(t * 0.3)); const d = mix(1, 0.88, e); camera.position.set(3.2 * d, 2.7 * d + 0.2, 7.6 * d + 0.8); camera.lookAt(0, 0.2, 0.9); camera.fov = 44; }
    else { g6.rotation.set(0, 0, -0.5 + 0.02 * Math.sin(t * 0.3)); g7.rotation.z = 0.5; const a = D(-48 + 8 * e); camera.position.set(Math.sin(a) * -7.2, 2.6, 4.4 + Math.cos(a) * -7.2); camera.lookAt(0, 0.4, 4.4); camera.fov = 46; }
    camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- Mission Control, Houston, 1965
const mapCanvas = document.createElement('canvas'); mapCanvas.width = 1024; mapCanvas.height = 512; const mg = mapCanvas.getContext('2d'); const mapTex = new THREE.CanvasTexture(mapCanvas); mapTex.colorSpace = THREE.SRGBColorSpace;
const landBlobs = Array.from({ length: 14 }, () => [rnd() * 1024, 80 + rnd() * 360, 40 + rnd() * 110]);
function drawMap(t) { mg.fillStyle = '#2E4566'; mg.fillRect(0, 0, 1024, 512); mg.strokeStyle = 'rgba(126,196,234,0.35)'; mg.lineWidth = 2; for (let x = 0; x <= 1024; x += 64) { mg.beginPath(); mg.moveTo(x, 0); mg.lineTo(x, 512); mg.stroke(); } for (let y = 0; y <= 512; y += 64) { mg.beginPath(); mg.moveTo(0, y); mg.lineTo(1024, y); mg.stroke(); }
  landBlobs.forEach(([x, y, r], k) => { mg.fillStyle = k % 2 ? '#7A9A6E' : '#8C9A7A'; mg.beginPath(); for (let q = 0; q < 18; q++) { const a = q / 18 * 6.283, rr = r * (0.82 + 0.14 * Math.sin(q * 0.9 + k) + 0.07 * Math.sin(q * 2.1 + k * 3)); q ? mg.lineTo(x + Math.cos(a) * rr * 1.4, y + Math.sin(a) * rr) : mg.moveTo(x + Math.cos(a) * rr * 1.4, y + Math.sin(a) * rr); } mg.closePath(); mg.fill(); mg.strokeStyle = '#DCE8D0'; mg.lineWidth = 3; mg.stroke();
    mg.strokeStyle = 'rgba(40,60,50,0.5)'; mg.lineWidth = 1.5; for (let q = -3; q <= 3; q++) { mg.beginPath(); mg.moveTo(x - r * 1.2, y + q * r * 0.25); mg.lineTo(x + r * 1.2, y + q * r * 0.25 + 10); mg.stroke(); } mg.fillStyle = '#F2B53A'; for (let q = 0; q < 3; q++) { mg.fillRect(x + Math.sin(q * 3 + k) * r * 0.8, y + Math.cos(q * 5 + k) * r * 0.5, 7, 7); } });
  mg.fillStyle = '#F6F1E7'; for (let k = 0; k < 18; k++) { const x = (k * 157) % 1000 + 12, y = (k * 97) % 460 + 26; mg.beginPath(); mg.arc(x, y, 5, 0, 7); mg.fill(); }
  for (const [col, ph] of [[PAL.signal, 0], ['#F4B38A', 0.03]]) { mg.strokeStyle = col; mg.lineWidth = 5; mg.beginPath(); for (let x = 0; x <= 1024; x += 8) { const y = 256 - 150 * Math.sin((x / 1024) * 6.283 * 1.0 + ph); x ? mg.lineTo(x, y) : mg.moveTo(x, y); } mg.stroke(); }
  const px = (t * 40 + 300) % 1024; mg.fillStyle = PAL.signal; mg.beginPath(); mg.arc(px, 256 - 150 * Math.sin(px / 1024 * 6.283), 12, 0, 7); mg.fill(); mapTex.needsUpdate = true; }
const scr = [0, 1, 2, 3].map((k) => canvasTex(128, 96, (g) => { g.fillStyle = '#2F4A44'; g.fillRect(0, 0, 128, 96); g.fillStyle = ['#7EE0D2', PAL.signal, '#BFE2F5', '#F4B38A'][k]; for (let i = 0; i < 7; i++) g.fillRect(10, 10 + i * 11, 18 + ((i * 41 + k * 17) % 80), 5); }));
const consTex = canvasTex(256, 160, (g) => { g.fillStyle = '#8A9A8E'; g.fillRect(0, 0, 256, 160); g.fillStyle = '#76867A'; g.fillRect(8, 8, 240, 40); g.fillRect(8, 60, 116, 92); g.fillRect(132, 60, 116, 92);
  g.fillStyle = '#5E6E62'; for (let y = 70; y < 140; y += 8) { g.fillRect(16, y, 100, 3); } for (let k = 0; k < 10; k++) { g.fillStyle = pick(['#F6F1E7', '#B65E48', '#F2B53A', '#7DBA4E', '#2E4566']); g.fillRect(16 + k * 22, 20, 14, 14); }
  g.fillStyle = '#F6F1E7'; g.fillRect(150, 70, 80, 14); g.fillStyle = '#C9C3B8'; g.fillRect(232, 100, 8, 30); g.fillStyle = '#2E4566'; g.fillRect(150, 92, 30, 50); g.fillStyle = '#B9BEC4'; for (let k = 0; k < 4; k++) g.fillRect(190, 96 + k * 12, 34, 6); });
const consM = new THREE.MeshStandardMaterial({ map: consTex, roughness: 0.7 });
function consoleRow(x, z, n, ry = 0) { const g = prop('console row', x, z, ry); for (let i = 0; i < n; i++) { const dx = (i - (n - 1) / 2) * 1.5; mesh(box(1.45, 0.78, 0.9), consM, dx, 0.39, 0, g); const top = mesh(box(1.45, 0.55, 0.5), consM, dx, 1.05, -0.2, g); top.rotation.x = -0.25;
    const s = mesh(new THREE.PlaneGeometry(0.5, 0.36), new THREE.MeshBasicMaterial({ map: scr[(i + Math.round(x)) % 4] }), dx - 0.3, 1.1, 0.04, g); s.rotation.x = -0.25; s.castShadow = false; const s2 = mesh(new THREE.PlaneGeometry(0.4, 0.3), new THREE.MeshBasicMaterial({ map: scr[(i + 2) % 4] }), dx + 0.35, 1.1, 0.04, g); s2.rotation.x = -0.25; s2.castShadow = false;
    for (let b = 0; b < 6; b++) mesh(box(0.06, 0.03, 0.06), M(pick(['#F6F1E7', '#B65E48', PAL.signal, '#7DBA4E'])), dx - 0.5 + b * 0.2, 0.8, 0.3, g); } return g; }
function controlRoom() { vibrance(1.25); scene.background = C('#C9C3B8'); scene.fog = new THREE.Fog(C('#C9C3B8'), 26, 60); hemi.intensity = 1.5; hemi.color.set('#FFF6E8'); hemi.groundColor.set('#8C847A'); sun.intensity = 0.9; sun.position.set(4, 12, 10); fill.intensity = 0.5; renderer.toneMappingExposure = 1.15;
  const ft = canvasTex(512, 512, (g) => { g.fillStyle = '#9A8E7A'; g.fillRect(0, 0, 512, 512); for (let x = 0; x < 512; x += 64) for (let y = 0; y < 512; y += 64) { g.fillStyle = (x + y) % 128 ? 'rgba(70,60,48,0.3)' : 'rgba(240,230,210,0.2)'; g.fillRect(x + 1, y + 1, 62, 62); } for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(60,50,40,${rnd() * 0.3})`; g.fillRect(rnd() * 512, rnd() * 512, 2, 2); } }); ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(10, 10);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.MeshStandardMaterial({ map: ft, roughness: 0.85 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; world.add(fl);
  const wallT = canvasTex(256, 256, (g) => { g.fillStyle = '#B8B0A0'; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(90,84,74,0.5)'; g.lineWidth = 3; for (let k = 0; k <= 256; k += 32) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 256); g.stroke(); } for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(80,74,64,${rnd() * 0.3})`; g.fillRect(rnd() * 256, rnd() * 256, 3, 3); } for (let y = 20; y < 256; y += 48) { g.fillStyle = 'rgba(70,64,56,0.35)'; g.fillRect(0, y, 256, 4); } for (let i = 0; i < 14; i++) { g.fillStyle = pick(['#D9D2C5', '#8C847A', '#A8703F', '#6E8496']); g.fillRect(rnd() * 230, rnd() * 230, 12 + rnd() * 20, 8 + rnd() * 14); } }); wallT.wrapS = THREE.RepeatWrapping; wallT.repeat.set(6, 1);
  const map = prop('world map plotboard', 0, -8.4); mesh(box(12.4, 5, 0.25), M('#4A4E54'), 0, 3.6, 0, map); const mp = mesh(new THREE.PlaneGeometry(12, 4.6), new THREE.MeshBasicMaterial({ map: mapTex }), 0, 3.6, 0.14, map); mp.castShadow = false;
  for (const s of [-1, 1]) { const g = prop('side display', s * 9.3, -8.4); mesh(box(5, 3, 0.2), M('#4A4E54'), 0, 3.4, 0, g); const p = mesh(new THREE.PlaneGeometry(4.6, 2.6), new THREE.MeshBasicMaterial({ map: scr[s > 0 ? 1 : 3] }), 0, 3.4, 0.11, g); p.castShadow = false; }
  { const g = prop('mission clock', 0, -8.3, 0, 6.6); mesh(box(3.6, 0.7, 0.2), M(PAL.charcoal), 0, 0, 0, g); const c = mesh(new THREE.PlaneGeometry(3.4, 0.55), new THREE.MeshBasicMaterial({ map: canvasTex(256, 40, (g2) => { g2.fillStyle = '#1E2228'; g2.fillRect(0, 0, 256, 40); g2.fillStyle = '#F4B38A'; g2.font = 'bold 30px monospace'; g2.fillText('025:51:18', 40, 31); }) }), 0, 0, 0.11, g); c.castShadow = false; }
  const back = new THREE.Mesh(new THREE.PlaneGeometry(32, 9), new THREE.MeshStandardMaterial({ map: wallT })); back.position.set(0, 4.5, -8.6); world.add(back);
  for (const [x, y, c] of [[-11, 6.4, '#B65E48'], [-9.3, 6.4, PAL.teal], [9.3, 6.4, PAL.golden], [11, 6.4, '#2E4566'], [-11, 1.6, '#7DBA4E'], [11, 1.6, '#E08A2E']]) { const g = prop('mission patch board', x, -8.5, 0, y); mesh(new THREE.CircleGeometry(0.6, 12), M(c), 0, 0, 0, g); mesh(new THREE.RingGeometry(0.6, 0.7, 12), M(PAL.offwhite), 0, 0, 0.01, g); }
  for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { const g = prop('wall status board', s * 12.9, -5 + k * 5, -s * Math.PI / 2, 3.6); mesh(box(3.2, 2.0, 0.1), M('#4A4E54'), 0, 0, 0, g); const p = mesh(new THREE.PlaneGeometry(3, 1.8), new THREE.MeshBasicMaterial({ map: scr[(k + (s > 0 ? 1 : 0)) % 4] }), 0, 0, 0.06, g); p.castShadow = false; }
  for (const s of [-1, 1]) { const g = prop('US flag', s * 7.2, -8.5, 0, 6.6); mesh(box(1.6, 0.9, 0.03), new THREE.MeshStandardMaterial({ map: canvasTex(64, 36, (c) => { for (let k = 0; k < 7; k++) { c.fillStyle = k % 2 ? '#F6F1E7' : '#B65E48'; c.fillRect(0, k * 36 / 7, 64, 36 / 7); } c.fillStyle = '#2E4566'; c.fillRect(0, 0, 26, 19); }) }), 0, 0, 0, g); }
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(24, 9), new THREE.MeshStandardMaterial({ map: wallT, side: THREE.DoubleSide })); w.rotation.y = s * Math.PI / 2; w.position.set(s * 13, 4.5, 2); world.add(w); }
  { const g = prop('viewing gallery glass', 0, 11, Math.PI); mesh(box(24, 0.8, 0.3), M('#8C847A'), 0, 2.2, 0, g); for (let k = -5; k <= 5; k++) mesh(box(2.1, 2.2, 0.05), M('#BFD8F0', { roughness: 0.1, transparent: true, opacity: 0.7 }), k * 2.2, 3.8, 0, g); }
  const ceilT = canvasTex(256, 256, (g) => { g.fillStyle = '#E8E4DA'; g.fillRect(0, 0, 256, 256); g.strokeStyle = '#B8B0A0'; g.lineWidth = 3; for (let k = 0; k <= 256; k += 32) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 256); g.stroke(); g.beginPath(); g.moveTo(0, k); g.lineTo(256, k); g.stroke(); } for (let i = 0; i < 300; i++) { g.fillStyle = 'rgba(120,110,95,0.4)'; g.fillRect(rnd() * 256, rnd() * 256, 2, 2); } g.fillStyle = '#FFF8EA'; for (let k = 0; k < 4; k++) g.fillRect(16 + k * 64, 100, 30, 56); }); ceilT.wrapS = ceilT.wrapT = THREE.RepeatWrapping; ceilT.repeat.set(5, 4);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(30, 24), new THREE.MeshStandardMaterial({ map: ceilT })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 8.5, 2); world.add(ceil);
  for (const [x, z] of [[-5, -3], [5, -3], [-5, 4], [5, 4], [0, 0]]) { mesh(box(3, 0.06, 0.5), E('#FFF8EA', 1.1), x, 8.4, z).castShadow = false; const l = new THREE.PointLight(C('#FFF1DC'), 10, 16, 1.4); l.position.set(x, 7.8, z); scene.add(l); }
  const rows = [[0, -5.0, 6], [0, -2.0, 6], [0, 1.0, 6], [0, 4.0, 5]]; rows.forEach(([x, z, n], k) => { consoleRow(x, z + (k ? 0 : 0), n); if (k) { const r = prop('tier step', 0, z - 0.8); mesh(box(10, 0.2 * k, 0.6), M('#8C847A'), 0, 0.1 * k, 0, r); } });
  const crew = []; rows.forEach(([x, z, n], r) => { for (let i = 0; i < n; i++) { if ((i + r) % 3 === 1) continue; const p = folk({ top: pick(['#F6F1E7', '#F6F1E7', '#E8E4DA', '#BFD8F0']), bottom: pick([PAL.charcoal, '#6E6A66', PAL.navy]), longHair: false, collar: PAL.navy }); p.position.set((i - (n - 1) / 2) * 1.5, 0, z + 0.85); p.rotation.y = Math.PI; p.userData.seat = rnd(); crew.push(p);
    mesh(new THREE.TorusGeometry(p.userData.h / 6.5 * 0.5, 0.015, 4, 12, Math.PI), M(PAL.charcoal), 0, 0.05, 0, p.userData.hd); } });   // headset band
  return crew; }

if (S === 'J03' || S === 'J05') {
  const crew = controlRoom(); const capcom = folk({ top: '#F6F1E7', bottom: PAL.charcoal, collar: '#B65E48', hair: PAL.hair[2], skin: PAL.skin[0] }); hero(capcom);
  mesh(new THREE.TorusGeometry(capcom.userData.h / 6.5 * 0.5, 0.02, 4, 12, Math.PI), M(PAL.charcoal), 0, 0.05, 0, capcom.userData.hd);
  const mic = mesh(box(0.02, 0.02, 0.12), M(PAL.charcoal), 0.09, -0.06, 0.08, capcom.userData.hd);
  if (S === 'J03') { capcom.position.set(0.75, 0, 4.85); capcom.rotation.y = Math.PI + 0.15; } else { capcom.position.set(-4.0, 0, 3.6); capcom.rotation.y = Math.PI - 0.9; }
  { const g = prop('near desk with coffee', S === 'J03' ? 1.8 : -3.6, S === 'J03' ? 6.6 : 3.4, 0.2); mesh(box(1.6, 0.76, 0.8), M('#8A9A8E'), 0, 0.38, 0, g); mesh(new THREE.CylinderGeometry(0.05, 0.045, 0.11, 10), M('#F6F1E7'), 0.4, 0.82, 0.1, g); mesh(box(0.3, 0.02, 0.4), M(PAL.paper), -0.3, 0.77, 0, g); const deskTop = mesh(new THREE.PlaneGeometry(1.6, 0.8), new THREE.MeshStandardMaterial({ map: canvasTex(256, 128, (c) => { c.fillStyle = '#6E7E72'; c.fillRect(0, 0, 256, 128); for (let i = 0; i < 9; i++) { c.save(); c.translate(20 + rnd() * 216, 16 + rnd() * 96); c.rotate((rnd() - 0.5) * 0.6); c.fillStyle = pick(['#F6F1E7', '#EDE4CC', '#F2D98A', '#BFD8F0']); c.fillRect(-22, -28, 44, 56); c.fillStyle = 'rgba(40,40,40,0.5)'; for (let l = 0; l < 7; l++) c.fillRect(-16, -22 + l * 7, 20 + rnd() * 12, 2); c.restore(); } }) }), 0, 0.765, 0, g); deskTop.rotation.x = -Math.PI / 2; deskTop.castShadow = false;
    mesh(box(0.22, 0.1, 0.18), M(PAL.charcoal), -0.6, 0.82, -0.2, g); mesh(box(0.2, 0.04, 0.05), M(PAL.charcoal), -0.6, 0.89, -0.2, g); mesh(new THREE.CylinderGeometry(0.07, 0.06, 0.03, 12), M('#C9C3B8'), 0.6, 0.78, -0.25, g); mesh(box(0.25, 0.04, 0.32), M('#A8703F'), 0.2, 0.79, -0.2, g); }
  if (S === 'J05') { const g = prop('tape drive cabinet', -4.31, 5.26, -0.5); mesh(box(0.8, 2.0, 0.6), new THREE.MeshStandardMaterial({ map: canvasTex(64, 160, (c) => { c.fillStyle = '#B9BEC4'; c.fillRect(0, 0, 64, 160); c.fillStyle = '#8C949C'; c.fillRect(4, 4, 56, 66); c.fillStyle = '#DCE2E8'; c.fillRect(8, 8, 48, 58); c.fillStyle = '#6E747C'; for (let y = 80; y < 150; y += 6) c.fillRect(6, y, 52, 2); c.fillStyle = '#2E4566'; c.fillRect(10, 12, 18, 10); c.fillStyle = '#F2B53A'; c.fillRect(34, 12, 18, 6); c.fillStyle = '#4A4E54'; for (let k = 0; k < 5; k++) c.fillRect(10 + k * 9, 30, 4, 30); c.fillStyle = '#F6F1E7'; c.fillRect(8, 150, 48, 6); for (let k = 0; k < 6; k++) { c.fillStyle = pick(['#B65E48', '#F2B53A', '#7DBA4E', '#F6F1E7']); c.fillRect(8 + k * 8, 72, 5, 4); } }) }), 0, 1.0, 0, g); for (const y of [1.5, 1.0]) { mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.04, 16), M(PAL.charcoal), 0, y, 0.31, g).rotation.x = Math.PI / 2; mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.05, 8), M('#F6F1E7'), 0, y, 0.33, g).rotation.x = Math.PI / 2; } mesh(box(0.7, 0.3, 0.02), M('#2E4566'), 0, 0.4, 0.31, g); }
  const walkerP = folk({ top: '#BFD8F0', bottom: PAL.navy }); mesh(box(0.25, 0.32, 0.02), M(PAL.paper), 0, -0.05, 0.05, walkerP.userData.arms[0].userData.hand);
  sweep.push(walker(walkerP, S === 'J03' ? [[-7, -6.6], [7, -6.6]] : [[7, 2.35], [-7, 2.35]], -1)); atmo('a controller walking'); atmo('screens flicker');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); drawMap(t);
    crew.forEach((p, k) => { sitPose(p, t + k, 0); const uu = p.userData; if (S === 'J03') { uu.hd.rotation.y = sm(2.6 + uu.seat, 3.4 + uu.seat, t) * (k % 2 ? 0.35 : -0.3); }
      else { const laugh = Math.max(0, Math.sin(t * 7 + k)) * sm(0.2 + uu.seat, 0.8 + uu.seat, t); uu.body.rotation.x = -0.12 * laugh; uu.hd.rotation.x = -0.25 * laugh; uu.arms[k % 2].rotation.x = -0.6 - 0.8 * sm(0.5 + uu.seat, 1.2 + uu.seat, t); } });
    standPose(capcom, t); const cu = capcom.userData;
    if (S === 'J03') { cu.body.rotation.x = 0.12 * sm(1, 2.5, t); cu.arms[1].rotation.x = -1.6; cu.arms[1].rotation.z = 0.3; cu.hd.rotation.x = 0.1; camera.position.set(mix(2.7, 2.4, e), 1.75, mix(9.0, 8.2, e)); camera.lookAt(0.2, 1.7, 0); camera.fov = 50; }
    else { const L = Math.max(0, Math.sin(t * 8)); cu.body.rotation.x = -0.15 * L; cu.hd.rotation.x = -0.3 * L; cu.arms.forEach((a) => (a.rotation.x = -0.5 - 0.3 * L)); camera.position.set(mix(-5.6, -6.2, e), 2.3, mix(6.6, 7.4, e)); camera.lookAt(-1.2, 1.5, -1); camera.fov = 52; }
    camera.updateProjectionMatrix(); };
}

if (S === 'J04') { // inside Gemini 6: two seats side by side facing the panel; camera sits at the panel looking back at the crew
  scene.background = C('#5E646C'); scene.fog = null; vibrance(1.5); hemi.intensity = 1.2; hemi.color.set('#FFF6EA'); hemi.groundColor.set('#7C766E'); sun.intensity = 1.6; sun.position.set(1, 6, -5); fill.intensity = 0.6; renderer.toneMappingExposure = 1.0;
  { const l = new THREE.PointLight(C('#FFE9C8'), 2.0, 5, 1.2); l.position.set(0, 1.9, -0.4); scene.add(l); const l2 = new THREE.PointLight(C('#BFE2F5'), 2.0, 4, 1.2); l2.position.set(0, 1.6, 1.0); scene.add(l2); }
  const quilt = (base) => canvasTex(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(40,44,50,0.45)'; g.lineWidth = 2; for (let k = 0; k <= 256; k += 32) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 256); g.stroke(); g.beginPath(); g.moveTo(0, k); g.lineTo(256, k); g.stroke(); }
    for (let i = 0; i < 60; i++) { g.fillStyle = pick(['#3E434B', '#F6F1E7', '#B65E48', '#F2B53A', '#7DBA4E']); g.fillRect(rnd() * 248, rnd() * 248, 4 + rnd() * 6, 4 + rnd() * 6); } for (let i = 0; i < 10; i++) { g.fillStyle = '#C9CED4'; g.fillRect(rnd() * 230, rnd() * 230, 20, 10); g.fillStyle = '#2A2D33'; g.fillRect(rnd() * 240, rnd() * 240, 3, 3); } });
  const cab = prop('cabin walls', 0, 0); for (const sd of [-1, 1]) { const w = mesh(box(0.06, 2.2, 3.0), new THREE.MeshStandardMaterial({ map: quilt('#7E9CB0') }), sd * 1.05, 1.1, 0.0, cab); w.rotation.z = sd * 0.12; }
  mesh(box(2.4, 0.06, 3.0), new THREE.MeshStandardMaterial({ map: quilt('#7890A2') }), 0, 2.15, 0, cab); mesh(box(2.4, 0.06, 3.0), new THREE.MeshStandardMaterial({ map: quilt('#6E7E8C') }), 0, 0.0, 0, cab);
  // rear bulkhead around a small round port with the real Earth beyond
  const bh = prop('rear bulkhead with stowage', 0, 1.25); const bM = new THREE.MeshStandardMaterial({ map: quilt('#8FA8B8') });
  mesh(box(2.2, 1.2, 0.08), bM, 0, 0.6, 0, bh); mesh(box(2.2, 0.5, 0.08), bM, 0, 1.95, 0, bh); mesh(box(0.85, 0.5, 0.08), bM, -0.675, 1.45, 0, bh); mesh(box(0.85, 0.5, 0.08), bM, 0.675, 1.45, 0, bh);
  const ring = mesh(new THREE.TorusGeometry(0.25, 0.04, 8, 24), M('#6E747C', { metalness: 0.5 }), 0, 1.45, -0.05, bh);
  const pouch = ['#E08A2E', '#2FB3A6', '#F2B53A', '#B65E48', '#6E8496', '#7DBA4E']; for (let k = 0; k < 10; k++) { const x = (k % 5 - 2) * 0.42, y = k < 5 ? 0.85 : 1.95; if (Math.abs(x) < 0.3 && y > 1) continue; mesh(box(0.32, 0.24, 0.1), M(pouch[k % 6]), x, y, -0.07, bh); }
  const earthPort = prop('Earth beyond the port', 0, 14, 0, 0); const ep = mesh(new THREE.PlaneGeometry(30, 30), new THREE.MeshBasicMaterial({ map: earthTex, side: THREE.DoubleSide }), 0, 1.4, 0, earthPort); ep.rotation.y = Math.PI; ep.castShadow = false;
  // side consoles near the camera: switches and dials
  const panelTex = canvasTex(512, 256, (g) => { g.fillStyle = '#3E434B'; g.fillRect(0, 0, 512, 256); for (let i = 0; i < 26; i++) { const x = 20 + (i % 9) * 54, y = 24 + Math.floor(i / 9) * 76; g.fillStyle = '#1E2228'; g.beginPath(); g.arc(x + 18, y + 18, 20, 0, 7); g.fill(); g.fillStyle = '#F6F1E7'; g.beginPath(); g.arc(x + 18, y + 18, 15, 0, 7); g.fill(); g.strokeStyle = '#B65E48'; g.lineWidth = 3; g.beginPath(); g.moveTo(x + 18, y + 18); g.lineTo(x + 18 + Math.cos(i) * 13, y + 18 + Math.sin(i) * 13); g.stroke(); }
    for (let i = 0; i < 40; i++) { g.fillStyle = pick(['#F6F1E7', '#B65E48', '#7DBA4E', '#F2B53A']); g.fillRect(10 + rnd() * 490, 200 + rnd() * 50, 6, 10); } });
  for (const sd of [-1, 1]) { const g = prop('side switch panel', sd * 0.82, -0.35, -sd * 0.5, 1.0); mesh(box(0.45, 0.55, 0.06), new THREE.MeshStandardMaterial({ map: panelTex }), 0, 0, 0, g); }
  const panel = prop('instrument panel edge', 0, -0.95, 0, 0.72); panel.rotation.x = -0.6; mesh(box(1.8, 0.5, 0.06), new THREE.MeshStandardMaterial({ map: panelTex }), 0, 0, 0, panel);
  const lamps = []; for (let i = 0; i < 8; i++) { const l = mesh(box(0.04, 0.04, 0.02), E(pick(['#7DBA4E', '#F2B53A', '#B65E48']), 1.4), -0.7 + i * 0.2, 0.2, 0.04, panel); l.castShadow = false; lamps.push(l); } atmo('panel lamps blinking');
  const suit = (x, skin, hair) => { const p = person({ height: 1.78, skin, hair, top: '#E8E4DA', bottom: '#E8E4DA', shoes: '#F6F1E7' }); p.position.set(x, 0.2, 0.55); p.rotation.y = Math.PI; sitPose(p, 0);
    mesh(new THREE.SphereGeometry(0.2, 14, 10, Math.PI * 0.8, Math.PI * 1.4, 0, 2.6), M('#F1EEE6', { side: THREE.DoubleSide }), 0, 0.03, -0.03, p.userData.hd); mesh(new THREE.TorusGeometry(0.15, 0.03, 6, 16), M('#2E4566', { metalness: 0.4 }), 0, -0.2, 0, p.userData.hd).rotation.x = Math.PI / 2;
    mesh(box(0.12, 0.08, 0.02), M('#2E4566'), 0.12, 0.25, 0.14, p.userData.body); return p; };
  const schirra = suit(-0.34, '#F1C9A5', '#6B4A2E'), stafford = suit(0.34, '#E0AE84', '#3B2A20'); hero(schirra);
  mesh(box(0.11, 0.03, 0.04), M(PAL.signal, { metalness: 0.5, roughness: 0.3 }), 0, 0.05, 0.03, schirra.userData.arms[1].userData.hand); atmo('harmonica playing');
  const floss = new THREE.Group(); stafford.userData.arms[1].userData.hand.add(floss); mesh(new THREE.CylinderGeometry(0.003, 0.003, 0.22, 3), M('#F6F1E7'), 0, -0.11, 0, floss); for (let k = 0; k < 5; k++) mesh(new THREE.SphereGeometry(0.042, 8, 6), M('#E0B04A', { metalness: 0.7, roughness: 0.3 }), (k % 2 - 0.5) * 0.03, -0.08 - k * 0.035, 0, floss); atmo('bells swinging');
  const book = prop('floating checklist', 0.0, -0.3, 0, 1.0); mesh(box(0.2, 0.02, 0.26), M(PAL.paper), 0, 0, 0, book); mesh(box(0.2, 0.025, 0.02), M('#B65E48'), 0, 0, -0.12, book); atmo('checklist drifting');
  const pen = prop('floating pencil', -0.62, 0.15, 0, 1.78); { const c = prop('stowed camera on the wall', -0.85, 0.7, 0, 1.25); mesh(box(0.14, 0.12, 0.1), M(PAL.charcoal), 0, 0, 0, c); mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.08, 10), M('#6E747C'), 0, 0, -0.08, c).rotation.x = Math.PI / 2; } { const f = prop('food pouch drifting', 0.78, 0.6, 0, 1.15); mesh(box(0.1, 0.16, 0.03), M('#E08A2E'), 0, 0, 0, f); } mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.16, 6), M(PAL.signal), 0, 0, 0, pen);
  update = (t, u, e) => { lamps.forEach((l, k) => (l.visible = Math.sin(t * 3 + k * 1.7) > -0.2));
    [schirra, stafford].forEach((p, k) => { sitPose(p, t + k); });
    const sa = schirra.userData.arms; sa[0].rotation.x = -1.75; sa[1].rotation.x = -1.8 + 0.05 * Math.sin(t * 6); sa[0].rotation.z = 0.5; sa[1].rotation.z = -0.5; schirra.userData.hd.rotation.x = -0.05 + 0.04 * Math.sin(t * 6);
    const st = stafford.userData.arms; st[1].rotation.x = -1.35 + 0.2 * Math.sin(t * 8); st[1].rotation.z = 0.15; st[0].rotation.x = -0.6; stafford.userData.hd.rotation.y = -0.35;
    floss.rotation.z = 0.5 * Math.sin(t * 8); floss.rotation.x = 0.3 * Math.sin(t * 5); book.position.set(0.62 + 0.05 * Math.sin(t * 0.5), 1.78 + 0.06 * Math.sin(t * 0.8), 0.2); book.rotation.set(0.3 * t, 0.2 * t, 0.1); pen.rotation.set(t * 0.6, t * 0.4, 0);
    camera.position.set(mix(0.06, 0.0, e), 1.3, mix(-1.45, -1.3, e)); camera.lookAt(0, 1.2, 0.6); camera.fov = 56; camera.updateProjectionMatrix(); };
}

if (S === 'J06') { // splashdown, North Atlantic
  richSky(['#2F7CCB', '#4D96DE', '#7DB6E8', '#BFDDF0'], 1600); scene.fog = new THREE.Fog(C('#BFDDF0'), 400, 2400); wideLight(); hemi.intensity = 1.0; renderer.toneMappingExposure = 0.92; contrast(0.5); vibrance(1.0);
  const CAM = V(13, 5.5, 15), TGT = V(-1, 1.2, -1), at = aim(CAM, TGT); shadowBox(0, 0, 60, [0.5, 1, 0.6]);
  const seaGeo = new THREE.PlaneGeometry(400, 400, 200, 200); seaGeo.rotateX(-Math.PI / 2); const ripT = canvasTex(256, 256, (g) => { g.fillStyle = '#3C6E8C'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 900; i++) { g.fillStyle = pick(['rgba(15,50,80,0.55)', 'rgba(120,180,210,0.5)', 'rgba(235,245,250,0.6)', 'rgba(25,70,100,0.5)']); g.fillRect(rnd() * 256, rnd() * 256, 6 + rnd() * 18, 2 + rnd() * 3); } }); ripT.wrapS = ripT.wrapT = THREE.RepeatWrapping; ripT.repeat.set(110, 110);
  const sea = new THREE.Mesh(seaGeo, new THREE.MeshStandardMaterial({ map: ripT, roughness: 0.45, metalness: 0.05, flatShading: true })); sea.receiveShadow = true; world.add(sea); const sp = seaGeo.attributes.position; const base = Float32Array.from(sp.array); atmo('waves rolling');
  const wave = (x, z, t) => 0.4 * Math.sin(x * 0.11 + t * 1.1) + 0.28 * Math.sin(z * 0.17 - t * 0.9) + 0.14 * Math.sin((x + z) * 0.5 + t * 2) + 0.08 * Math.sin(x * 1.3 - z * 0.9 + t * 3);
  { const far = new THREE.Mesh(new THREE.PlaneGeometry(6000, 6000), M('#3C6E8C', { roughness: 0.5 })); far.rotation.x = -Math.PI / 2; far.position.y = -1.3; world.add(far); }
  const g6 = gemini('Gemini 6 floating', false); hero(g6); g6.remove(g6.children.find((c) => c.geometry && c.geometry.type === 'CylinderGeometry' && c.material === whiteM)); g6.rotation.x = -Math.PI / 2 + 0.25;
  g6.children.filter((c) => c !== g6.userData.cap).forEach((c) => (c.visible = false));
  const collar = mesh(new THREE.TorusGeometry(1.35, 0.32, 8, 20), M('#E08A2E'), 0, 0, 0); collar.rotation.x = Math.PI / 2; collar.position.y = 0.3;
  const rafts = []; for (const [x, z] of [[2.6, 0.8], [-6, 4]]) { const r = prop('recovery raft', x, z, rnd()); mesh(new THREE.TorusGeometry(1.0, 0.28, 6, 14), M('#F2B53A'), 0, 0.2, 0, r).rotation.x = Math.PI / 2; for (let k = 0; k < 2; k++) { const f = folk({ top: PAL.charcoal, bottom: PAL.charcoal, height: 1.75, parent: r }); f.position.set(-0.4 + k * 0.8, -0.5, 0); f.scale.setScalar(1); } rafts.push(r); }
  const swimmer = folk({ top: PAL.charcoal, bottom: PAL.charcoal }); swimmer.position.set(1.4, -1.1, -0.6); atmo('frogmen working');
  const heli = prop('recovery helicopter', -7, -9, 1.9, 13); const hb = new THREE.Group(); heli.add(hb);
  const heliT = canvasTex(256, 64, (c) => { c.fillStyle = '#E8E4DA'; c.fillRect(0, 0, 256, 64); c.fillStyle = '#2E4566'; c.fillRect(0, 40, 256, 24); c.fillStyle = '#3A4B5C'; for (let k = 0; k < 6; k++) c.fillRect(30 + k * 30, 14, 18, 14); c.fillStyle = '#F2B53A'; c.fillRect(220, 6, 30, 30); c.fillStyle = '#2E4566'; c.font = 'bold 14px sans-serif'; c.fillText('NAVY', 120, 58); });
  const hM = new THREE.MeshStandardMaterial({ map: heliT }); const hull = mesh(new THREE.CylinderGeometry(1.25, 1.1, 8, 10), hM, 0, 0, 0, hb); hull.rotation.x = Math.PI / 2; mesh(new THREE.SphereGeometry(1.25, 10, 8, 0, 6.283, 0, Math.PI / 2), M('#E8E4DA'), 0, 0, 4, hb).rotation.x = Math.PI / 2;
  mesh(box(2.0, 0.9, 0.1), M('#3A4B5C', { roughness: 0.2 }), 0, 0.45, 4.9, hb).rotation.x = -0.6; const boom = mesh(new THREE.CylinderGeometry(0.5, 0.25, 6, 8), M('#E8E4DA'), 0, 0.6, -6.5, hb); boom.rotation.x = Math.PI / 2;
  mesh(box(0.1, 1.6, 1.0), M('#F2B53A'), 0, 1.3, -9.3, hb); const tr = new THREE.Group(); tr.position.set(0.25, 1.3, -9.3); hb.add(tr); for (let k = 0; k < 4; k++) mesh(box(0.04, 1.6, 0.15), M(PAL.charcoal), 0, 0, 0, tr).rotation.x = k * 0.785;
  for (const sd of [-1, 1]) mesh(new THREE.CylinderGeometry(0.35, 0.35, 1.2, 8), M('#2E4566'), sd * 1.4, -0.9, 1.0, hb).rotation.x = Math.PI / 2;
  const rotor = new THREE.Group(); rotor.position.y = 1.7; hb.add(rotor); for (let k = 0; k < 5; k++) { const b = mesh(box(0.35, 0.05, 9), M(PAL.charcoal), 0, 0, 0, rotor); b.rotation.y = k * 1.2566; b.geometry.translate(0, 0, 0); }
  const cable = mesh(new THREE.CylinderGeometry(0.02, 0.02, 12, 4), M(PAL.charcoal), 0, -7, 0, heli); atmo('rotor turning');
  const dye = new THREE.Mesh(new THREE.CircleGeometry(9, 20), new THREE.MeshBasicMaterial({ map: canvasTex(128, 128, (g) => { g.fillStyle = '#2FB3A6'; g.fillRect(0, 0, 128, 128); for (let i = 0; i < 300; i++) { g.fillStyle = pick(['rgba(20,120,110,0.5)', 'rgba(140,230,210,0.5)', 'rgba(60,110,140,0.4)']); g.fillRect(rnd() * 128, rnd() * 128, 4 + rnd() * 10, 2 + rnd() * 3); } }), transparent: true, opacity: 0.6, depthWrite: false })); dye.rotation.x = -Math.PI / 2; dye.position.set(-1, 0.5, 2.5); dye.scale.setScalar(0.6); world.add(dye); prop('dye marker', -2, 3);
  const carrier = prop('USS Wasp', ...at(320, -0.45), 0.5); mesh(box(30, 12, 270), M('#8C949C'), 0, 4, 0, carrier); mesh(box(34, 1.2, 272), M('#6E747C'), 0, 10.6, 0, carrier); mesh(box(6, 18, 30), M('#8C949C'), 14, 20, 20, carrier); mesh(box(1, 10, 1), M('#6E747C'), 14, 34, 20, carrier);
  for (let k = 0; k < 6; k++) { const pl = prop('parked aircraft', 0, 0, 0, 0, carrier); pl.position.set(-8 + (k % 2) * 10, 11.5, -90 + k * 22); mesh(box(10, 0.4, 2), M('#B9BEC4'), 0, 0, 0, pl); mesh(box(1.5, 1.2, 9), M('#B9BEC4'), 0, 0.5, 0, pl); }
  const dd = prop('escort destroyer', ...at(460, 0.55), -0.3);
  for (const [d, f, nm] of [[760, -0.1, 'fleet oiler'], [980, 0.35, 'second destroyer'], [1300, -0.6, 'third destroyer']]) { const [x, z] = at(d, f); const g = prop(nm, x, z, 0.4); mesh(box(14, 8, 140), M('#9AA2AA'), 0, 3, 0, g); mesh(box(10, 10, 18), M('#9AA2AA'), 0, 10, -40, g); }
  { const [x, z] = at(170, 0.3); const g = prop('second helicopter', x, z, 0.8, 34); mesh(box(2.4, 2.4, 9), M('#E8E4DA'), 0, 0, 0, g); mesh(box(9, 0.1, 0.3), M(PAL.charcoal), 0, 1.6, 0, g); }
  for (const [x, z] of [[5, 4], [-4, -3], [3.5, -5], [-6, 2]]) { const g = prop('marker buoy', x, z); mesh(new THREE.CylinderGeometry(0.25, 0.3, 0.6, 8), M('#B65E48'), 0, 0.2, 0, g); mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 4), M(PAL.charcoal), 0, 0.9, 0, g); } mesh(box(12, 6, 110), M('#8C949C'), 0, 2, 0, dd); mesh(box(8, 8, 22), M('#8C949C'), 0, 8, 10, dd); mesh(new THREE.CylinderGeometry(1.4, 1.6, 6, 8), M('#6E747C'), 0, 14, -4, dd);
  for (const [x, z] of [[-14, -18], [16, -26]]) { const g = prop('life raft canister', x, z); mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.8, 10), M('#F2B53A'), 0, 0.2, 0, g).rotation.z = Math.PI / 2; }
  const boat = prop('motor whaleboat', 12, -30, 1.0); mesh(box(2.4, 1.2, 8), M('#8C949C'), 0, 0.4, 0, boat); mesh(box(2, 1.2, 2.5), M('#8C949C'), 0, 1.4, -1, boat);
  puffs(at, CAM.y, -8, 34, 400, 1600, 2, 36); sweep.push(crows(5, V(-40, 20, -30), V(40, 26, 10), 0.4, 6, 0));
  const foam = []; for (let i = 0; i < 160; i++) { const [x, z] = at(4 + rnd() * 90, (rnd() - 0.5) * 2.8); const m = mesh(box(0.8 + rnd() * 2.4, 0.04, 0.12 + rnd() * 0.2), M('#D9E6EE'), x, 0.1, z); m.rotation.y = 0.4 + (rnd() - 0.5) * 0.4; m.castShadow = false; foam.push(m); } atmo('foam streaks');
  { const [x, z] = at(10, -0.45); const r = prop('spare life raft', x, z, 0.7); mesh(new THREE.TorusGeometry(0.8, 0.24, 6, 14), M('#F2B53A'), 0, 0.15, 0, r).rotation.x = Math.PI / 2; foam.push(r); }
  { const [x, z] = at(11, 0.5); const r = prop('flotation bag', x, z); mesh(new THREE.SphereGeometry(0.5, 10, 8), M('#E08A2E'), 0, 0.1, 0, r); foam.push(r); }
  for (const f of [-0.7, 0.75]) { const [x, z] = at(5, f); const g = prop('floating sea-dye can', x, z); mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.35, 8), M('#2FB3A6'), 0, 0.1, 0, g); foam.push(g); }
  update = (t, u, e) => { for (let i = 0; i < sp.count; i++) { const x = base[i * 3], z = base[i * 3 + 2]; sp.setY(i, wave(x, z, t)); } sp.needsUpdate = true; seaGeo.computeVertexNormals();
    const h = wave(0, 0, t); g6.position.set(0, h + 0.2, 0); g6.rotation.z = 0.08 * Math.sin(t * 1.1); collar.position.y = h + 0.35; rafts.forEach((r, k) => { r.position.y = wave(r.position.x, r.position.z, t); r.rotation.z = 0.06 * Math.sin(t + k); });
    swimmer.position.y = h - 1.15; standPose(swimmer, t); swimmer.userData.arms.forEach((a, k) => (a.rotation.x = -1.2 + 0.5 * Math.sin(t * 3 + k * 3)));
    foam.forEach((m, k) => { m.position.y = wave(m.position.x, m.position.z, t) + 0.05; }); dye.position.y = wave(-2, 3, t) + 0.06;
    rotor.rotation.y = t * 22; tr.rotation.x = t * 40; heli.position.y = 13 + 0.3 * Math.sin(t * 1.3); hb.rotation.z = 0.02 * Math.sin(t);
    sweep.forEach((f) => f(t)); const a = D(-6 * e); camera.position.set(CAM.x * Math.cos(a) - CAM.z * Math.sin(a), CAM.y, CAM.x * Math.sin(a) + CAM.z * Math.cos(a)); camera.lookAt(TGT.x, TGT.y + 3, TGT.z); camera.fov = 58; camera.updateProjectionMatrix(); };
}

run(update, overlay);
