// Akatsuki: "The Probe That Missed Venus, Then Waited". On This Day Short for 7 Dec 2026, wbt_kit.js + wbt_common.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the probe, pad, control room and dish are stylised.
// Facts (Wikipedia "Akatsuki (spacecraft)", read 29 Nov 2026): launched May 2010 on an H-IIA from Tanegashima; 517.6 kg; box bus
//   1.45 x 1.04 x 1.44 m, two solar arrays, 1.6 m high-gain antenna. Venus orbit insertion burn 6/7 Dec 2010: main engine fired
//   under three minutes; likely cause salt deposits jamming a valve, damaging the nozzle throat. Heliocentric orbit (203 days).
//   7 Dec 2015: four hydrazine attitude-control thrusters fired for 20 minutes (not rated for it); orbit confirmed 9 Dec.
//   Venus's upper atmosphere circles the planet at about 300 km/h.
// Colour meaning: golden foil = the probe; cream-ochre = Venus; teal = mission control screens.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// A01 hook, CLOSE (+8 deg, 44 deg FOV, push-in 8%). Location: orbit insertion, Venus, Dec 2015.
//   Hero: Akatsuki, foil bus, two blue arrays, dish. Midground: the four thruster plumes (one prop each).
//   Background: Venus filling the lower frame, the Sun glare, Earth as a blue dot, a star field.
//   Atmosphere: thruster plumes pulsing, Venus clouds turning.
// A02 the launch, WIDE (+10 deg, 58 deg FOV, tilt up with the rocket). Location: Tanegashima pad by the sea, May 2010, dawn-bright.
//   Foreground: a viewing-area railing and a palm. Hero: the H-IIA rising off the launcher.
//   Midground: the launch tower, the vehicle assembly building, water tower, lightning masts, service road, fuel tanks, pine trees,
//   the beach. Background: the sea, a headland, a second headland, clouds, a fishing boat. Atmosphere: exhaust cloud, gulls, waves.
// A03 the miss, MEDIUM (+6 deg, 48 deg FOV, push-in). Location: mission control, Dec 2010, night shift.
//   Foreground: a desk edge with a coffee cup and a keyboard. Hero: the flight director standing at the big screen.
//   Midground: rows of desks with monitors, six engineers, a clock, the big wall screen with a thrust line that drops, a printer,
//   chairs. Background: the back wall with mission patches, a window wall to the corridor. Atmosphere: monitors flicker, heads turn.
// A04 the wait, WIDE (+18 deg, 56 deg FOV, slow orbit). Location: a deep-space dish in the mountains of Japan, autumn.
//   Foreground: a roadside sign, a guard rail. Hero: the big dish. Midground: the operations building, parked cars, power poles,
//   a second small dish, maples, cedars, a road. Background: forested ridges, farther ridges, clouds. Atmosphere: dish turns, birds,
//   leaves falling.
// A05 the second try, CLOSE (+4 deg, 46 deg FOV, slow arc). Location: Venus, 7 Dec 2015, from behind the probe.
//   Hero: the probe. Midground: four plumes, the dotted orbit path. Background: Venus, the Sun, stars. Atmosphere: plumes.
// A06 payoff, MEDIUM (+12 deg, 50 deg FOV, pull-back). Location: mission control again, Dec 2015, from the back of the room.
//   Foreground: chair backs. Hero: engineers cheering. Midground: desks, monitors, the wall screen with Venus. Background: patches,
//   clock, window wall. Atmosphere: arms up, a paper sheet tossed, monitors.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, sky, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, sitPose, prop, orbit, run, hero, atmo, composer } from './wbt_kit.js';
import { richSky, aim, skyFill, wideLight, contrast, nocard, texRows, ground, crows, pole, evergreen, bareTree, fence, pickup, motes, woodM, concM } from './wbt_common.js';

const S = SHOT;
window.SHOT_SIZE = { A01: 'close', A02: 'wide', A03: 'medium', A04: 'wide', A05: 'close', A06: 'medium' }[S] || 'wide';
let update = () => {}, overlay = () => {};
const sweep = [];
camera.near = 0.1; camera.far = 4000; camera.updateProjectionMatrix();

// ---------------------------------------------------------------- space pieces
const foil = new THREE.MeshStandardMaterial({ flatShading: true, roughness: 0.35, metalness: 0.6, map: canvasTex(256, 256, (g) => { g.fillStyle = '#E8B54A'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 140; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '255,236,170' : '150,95,30'},${0.25 + rnd() * 0.35})`; g.beginPath(); const x = rnd() * 256, y = rnd() * 256; g.moveTo(x, y); for (let k = 0; k < 4; k++) g.lineTo(x + (rnd() - 0.5) * 60, y + (rnd() - 0.5) * 60); g.fill(); } }) });
const cells = new THREE.MeshStandardMaterial({ roughness: 0.3, metalness: 0.4, map: canvasTex(256, 256, (g) => { g.fillStyle = '#2E4F8E'; g.fillRect(0, 0, 256, 256); g.strokeStyle = '#B9C6D8'; g.lineWidth = 2;
  for (let k = 0; k <= 8; k++) { g.beginPath(); g.moveTo(k * 32, 0); g.lineTo(k * 32, 256); g.stroke(); g.beginPath(); g.moveTo(0, k * 32); g.lineTo(256, k * 32); g.stroke(); }
  for (let i = 0; i < 64; i++) { g.fillStyle = `rgba(120,170,230,${rnd() * 0.3})`; g.fillRect((i % 8) * 32 + 2, Math.floor(i / 8) * 32 + 2, 28, 28); } }) });
const rig = new THREE.Group(); world.add(rig);
function probe() { const g = prop('Akatsuki', 0, 0, 0, 0, rig); hero(g);
  mesh(box(1.45, 1.04, 1.44), foil, 0, 0, 0, g); mesh(box(1.47, 0.06, 1.46), M('#D9D2C5', { metalness: 0.4, roughness: 0.4 }), 0, 0.53, 0, g);
  for (const s of [-1, 1]) { mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.9, 6), M('#C9C3B8', { metalness: 0.5 }), s * 1.15, 0, 0, g).rotation.z = Math.PI / 2;
    const p = mesh(box(1.5, 0.04, 1.2), cells, s * 2.35, 0, 0, g); p.rotation.x = 0.25; }
  const dish = mesh(new THREE.SphereGeometry(0.8, 14, 6, 0, Math.PI * 2, 0, 0.75), M('#F3EEE4', { side: THREE.DoubleSide, roughness: 0.4 }), 0.25, 1.15, 0.1, g); dish.rotation.x = Math.PI; dish.scale.y = 0.6;
  mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.55, 6), M('#C9C3B8'), 0.25, 0.78, 0.1, g);
  for (const [x, z] of [[-0.35, 0.3], [0.35, -0.3], [-0.4, -0.35], [0.4, 0.35]]) mesh(new THREE.CylinderGeometry(0.08, 0.06, 0.2, 8), M(PAL.charcoal, { metalness: 0.6, roughness: 0.4 }), x, -0.6, z, g);
  mesh(new THREE.CylinderGeometry(0.16, 0.24, 0.3, 10), M('#6E6A66', { metalness: 0.6, roughness: 0.4 }), 0, -0.66, 0, g);
  for (const [x, y] of [[0.73, 0.2], [-0.73, -0.2]]) { const c = mesh(box(0.02, 0.3, 0.3), M(PAL.ink, { roughness: 0.2 }), x, y, 0.3, g); }
  return g; }
function plumes(g, on) { const out = []; for (const [x, z] of [[-0.35, 0.3], [0.35, -0.3], [-0.4, -0.35], [0.4, 0.35]]) { const p = prop('thruster plume', x, z, 0, -0.75, rig);
    for (let k = 0; k < 5; k++) { const m = mesh(new THREE.ConeGeometry(0.09 + k * 0.05, 0.5 + k * 0.25, 8, 1, true), new THREE.MeshBasicMaterial({ color: C(k ? '#BFE2F5' : '#FFFFFF'), transparent: true, opacity: 0.5 - k * 0.08, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }), 0, -0.25 - k * 0.12, 0, p); m.rotation.x = Math.PI; m.castShadow = false; }
    out.push(p); }
  atmo('thruster plumes'); return (t) => out.forEach((p, k) => { const a = on(t); p.visible = a > 0.02; p.scale.set(1, a * (0.85 + 0.15 * Math.sin(t * 31 + k * 2)), 1); }); }
const venusTex = canvasTex(2048, 1024, (g) => { const gr = g.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, '#E9C98E'); gr.addColorStop(0.5, '#F2DDB0'); gr.addColorStop(1, '#D9AE6A'); g.fillStyle = gr; g.fillRect(0, 0, 2048, 1024);
  for (let i = 0; i < 260; i++) { const y = rnd() * 1024, x = rnd() * 2048; g.fillStyle = `rgba(${rnd() < 0.5 ? '190,140,70' : '255,245,215'},${0.18 + rnd() * 0.25})`; g.beginPath(); g.ellipse(x, y, 120 + rnd() * 380, 8 + rnd() * 26, (rnd() - 0.5) * 0.25, 0, 7); g.fill(); }
  for (let i = 0; i < 40; i++) { const y = 300 + rnd() * 420, x = rnd() * 2048; g.strokeStyle = `rgba(170,115,55,${0.25 + rnd() * 0.25})`; g.lineWidth = 6 + rnd() * 10; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + 120, y - 90, x + 260, y + 90, x + 420, y - 30); g.stroke(); }
  for (let y = 0; y < 1024; y += 5) { g.strokeStyle = `rgba(${rnd() < 0.5 ? '150,100,45' : '255,248,225'},${0.18 + rnd() * 0.22})`; g.lineWidth = 1.5 + rnd() * 2; g.beginPath(); const a = rnd() * 6, f = 0.004 + rnd() * 0.006, amp = 4 + rnd() * 10; for (let x = 0; x <= 2048; x += 32) { const yy = y + Math.sin(x * f + a) * amp; x ? g.lineTo(x, yy) : g.moveTo(x, yy); } g.stroke(); }
  for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '140,90,40' : '255,250,230'},${0.2 + rnd() * 0.25})`; g.beginPath(); g.ellipse(rnd() * 2048, rnd() * 1024, 6 + rnd() * 26, 2 + rnd() * 4, (rnd() - 0.5) * 0.4, 0, 7); g.fill(); }
  // a soft Y-shaped dark band, the feature Venus's clouds are known for
  g.strokeStyle = 'rgba(160,105,50,0.35)'; g.lineWidth = 60; g.beginPath(); g.moveTo(700, 520); g.lineTo(1100, 380); g.moveTo(700, 520); g.lineTo(1100, 660); g.moveTo(300, 520); g.lineTo(700, 520); g.stroke(); });
venusTex.anisotropy = 16; venusTex.repeat.set(16, 8); venusTex.wrapS = venusTex.wrapT = THREE.RepeatWrapping;
function venus(x, y, z, r) { const g = prop('Venus', x, z, 0, y); const m = mesh(new THREE.SphereGeometry(r, 64, 40), new THREE.MeshStandardMaterial({ map: venusTex, roughness: 1, emissive: C('#4A3418'), emissiveIntensity: S === 'A05' ? 0.1 : 0.3 }), 0, 0, 0, g); m.castShadow = m.receiveShadow = false;
  const halo = mesh(new THREE.SphereGeometry(r * 1.03, 48, 24), new THREE.MeshBasicMaterial({ color: C('#FFF1D0'), transparent: true, opacity: 0.22, side: THREE.BackSide, depthWrite: false, fog: false }), 0, 0, 0, g); halo.castShadow = false;
  g.userData.ball = m; return g; }
function starfield(n = 30000, r = 3000) { const g = prop('star field', 0, 0); const p = new Float32Array(n * 3); const col = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const u = rnd() * 2 - 1, a = rnd() * 6.283, s = Math.sqrt(1 - u * u); p.set([Math.cos(a) * s * r, u * r, Math.sin(a) * s * r], i * 3); const c = C(rnd() < 0.2 ? '#FFE2B8' : rnd() < 0.3 ? '#BFD8F0' : '#FFFFFF').multiplyScalar(0.6 + rnd() * 0.6); col.set([c.r, c.g, c.b], i * 3); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(p, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  g.add(new THREE.Points(geo, new THREE.PointsMaterial({ size: 2.4, sizeAttenuation: false, vertexColors: true, fog: false }))); return g; }
function sunGlow(pos, s = 1) { const g = prop('the Sun', pos.x, pos.z, 0, pos.y); mesh(new THREE.SphereGeometry(30 * s, 16, 10), E('#FFF6E0', 1.6), 0, 0, 0, g).castShadow = false;
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: canvasTex(256, 256, (c) => { const gr = c.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,246,224,1)'); gr.addColorStop(0.2, 'rgba(255,226,170,0.6)'); gr.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = gr; c.fillRect(0, 0, 256, 256); }), transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending }));
  sp.scale.setScalar(520 * s); g.add(sp); return g; }
function spaceBackdrop() { scene.fog = null; scene.background = canvasTex(4, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#22335A'); gr.addColorStop(1, '#3A4D78'); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); });
  hemi.intensity = 0.55; hemi.color.set('#FFE8C4'); hemi.groundColor.set('#2A3A60'); fill.intensity = 0.45; fill.color.set('#F2D3A0'); sun.intensity = S === 'A05' ? 2.6 : 3.4; sun.castShadow = false; renderer.toneMappingExposure = S === 'A05' ? 0.86 : 1.05; }
function earthDot(x, y, z) { const g = prop('Earth', x, z, 0, y); mesh(new THREE.SphereGeometry(5, 16, 10), E('#7EC4EA', 1.2), 0, 0, 0, g).castShadow = false; return g; }

// ---------------------------------------------------------------- mission control
const screenCanvas = document.createElement('canvas'); screenCanvas.width = 1024; screenCanvas.height = 512; const sg = screenCanvas.getContext('2d'); const screenTex = new THREE.CanvasTexture(screenCanvas); screenTex.colorSpace = THREE.SRGBColorSpace;
function drawWall(t, mode) { sg.fillStyle = '#3E6670'; sg.fillRect(0, 0, 1024, 512); sg.strokeStyle = 'rgba(47,179,166,0.35)'; sg.lineWidth = 2; for (let x = 40; x < 1024; x += 80) { sg.beginPath(); sg.moveTo(x, 30); sg.lineTo(x, 482); sg.stroke(); } for (let y = 30; y < 500; y += 60) { sg.beginPath(); sg.moveTo(20, y); sg.lineTo(1004, y); sg.stroke(); }
  // left: Venus picture; right: thrust trace
  const vg = sg.createRadialGradient(230, 260, 20, 230, 260, 190); vg.addColorStop(0, '#F6E2B4'); vg.addColorStop(1, '#C9934E'); sg.fillStyle = vg; sg.beginPath(); sg.arc(230, 260, 180, 0, 7); sg.fill();
  sg.strokeStyle = 'rgba(150,100,45,0.5)'; sg.lineWidth = 14; for (let k = 0; k < 5; k++) { sg.beginPath(); sg.ellipse(230, 180 + k * 45, 170 - Math.abs(k - 2) * 25, 10, 0, 0, 7); sg.stroke(); }
  sg.strokeStyle = PAL.signal; sg.lineWidth = 6; sg.beginPath(); const T = mode === 'miss' ? t : 7;
  for (let i = 0; i <= 120; i++) { const x = 480 + i * 4.4, tt = i / 120 * 7; let y; if (mode === 'miss') y = tt < 0.4 ? 420 : tt < 3.2 ? 160 + 6 * Math.sin(tt * 9) : 420; else y = tt < 0.6 ? 420 : 200 + 4 * Math.sin(tt * 7); if (tt > T) break; i ? sg.lineTo(x, y) : sg.moveTo(x, y); } sg.stroke();
  if (mode === 'miss' && t > 3.3) { sg.fillStyle = `rgba(182,94,72,${0.6 + 0.4 * Math.sin(t * 8)})`; sg.fillRect(480, 40, 520, 56); }
  if (mode === 'win') { sg.fillStyle = 'rgba(47,179,166,0.9)'; sg.fillRect(480, 40, 520, 56); sg.strokeStyle = PAL.offwhite; sg.lineWidth = 4; sg.setLineDash([12, 10]); sg.beginPath(); sg.ellipse(230, 260, 220, 120, -0.3, 0, 7); sg.stroke(); sg.setLineDash([]); }
  screenTex.needsUpdate = true; }
const mon = [0, 1, 2, 3].map((k) => canvasTex(128, 96, (g) => { g.fillStyle = '#4A7480'; g.fillRect(0, 0, 128, 96); g.fillStyle = ['#2FB3A6', PAL.signal, '#7EC4EA', '#F4B38A'][k]; for (let i = 0; i < 8; i++) g.fillRect(8, 10 + i * 10, 20 + ((i * 37 + k * 13) % 90), 4); g.strokeStyle = PAL.offwhite; g.beginPath(); g.moveTo(10, 80); for (let x = 10; x < 120; x += 6) g.lineTo(x, 70 - 15 * Math.sin(x * 0.1 + k)); g.stroke(); }));
function desk(x, z, ry = 0, name = 'console desk') { const g = prop(name, x, z, ry); mesh(box(2.4, 0.75, 0.9), M('#D9D2C5'), 0, 0.375, 0, g); mesh(box(2.42, 0.04, 0.92), M('#8C847A'), 0, 0.76, 0, g);
  for (const dx of [-0.75, 0, 0.75]) { mesh(box(0.62, 0.42, 0.04), M('#8C847A'), dx, 1.02, -0.25, g); const s = mesh(new THREE.PlaneGeometry(0.56, 0.36), new THREE.MeshBasicMaterial({ map: mon[Math.floor(rnd() * 4)] }), dx, 1.02, -0.227, g); s.castShadow = false; mesh(box(0.42, 0.02, 0.15), M('#C9C3B8'), dx, 0.79, 0.05, g); }
  return g; }
function chair(x, z, ry = 0) { const g = prop('office chair', x, z, ry); mesh(box(0.48, 0.08, 0.48), M(PAL.teal), 0, 0.46, 0, g); mesh(box(0.48, 0.55, 0.07), M(PAL.teal), 0, 0.8, -0.22, g); mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.42, 6), M(PAL.charcoal), 0, 0.22, 0, g); mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.04, 5), M(PAL.charcoal), 0, 0.03, 0, g); return g; }
function controlRoom(mode) {
  scene.background = C('#C9C3B8'); scene.fog = new THREE.Fog(C('#C9C3B8'), 24, 50); hemi.intensity = 1.7; hemi.color.set('#FFF6E8'); hemi.groundColor.set('#A79C8C'); sun.intensity = 0.8; sun.position.set(4, 12, 10); fill.intensity = 0.6; renderer.toneMappingExposure = 1.2;
  const ft = canvasTex(512, 512, (g) => { g.fillStyle = '#A9B2BA'; g.fillRect(0, 0, 512, 512); for (let x = 0; x < 512; x += 64) for (let y = 0; y < 512; y += 64) { g.fillStyle = `rgba(${rnd() < 0.5 ? '60,70,80' : '230,235,240'},0.35)`; g.fillRect(x + 2, y + 2, 60, 60); for (let i = 0; i < 30; i++) { g.fillStyle = `rgba(50,56,64,${0.2 + rnd() * 0.3})`; g.fillRect(x + rnd() * 60, y + rnd() * 60, 3, 3); } } g.lineWidth = 4; g.strokeStyle = 'rgba(40,46,54,0.75)'; for (let x = 0; x <= 512; x += 64) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 512); g.stroke(); g.beginPath(); g.moveTo(0, x); g.lineTo(512, x); g.stroke(); } for (let i = 0; i < 2000; i++) { g.fillStyle = `rgba(30,34,40,${rnd() * 0.12})`; g.fillRect(rnd() * 512, rnd() * 512, 3, 3); } });
  ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(12, 12); ft.anisotropy = 16; ground(ft, 24, 24);
  const wall = prop('wall screen', 0, -7.5); mesh(box(9.2, 4.6, 0.2), M('#6E6A66'), 0, 3.0, 0, wall); const sc = mesh(new THREE.PlaneGeometry(8.8, 4.3), new THREE.MeshBasicMaterial({ map: screenTex }), 0, 3.0, 0.11, wall); sc.castShadow = false;
  const panelT = canvasTex(256, 256, (g) => { g.fillStyle = '#C9CDD2'; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(90,96,104,0.6)'; g.lineWidth = 3; for (let k = 0; k <= 256; k += 32) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 256); g.stroke(); } g.beginPath(); g.moveTo(0, 128); g.lineTo(256, 128); g.stroke(); for (let i = 0; i < 600; i++) { g.fillStyle = `rgba(80,86,94,${rnd() * 0.25})`; g.fillRect(rnd() * 256, rnd() * 256, 3, 3); } }); panelT.wrapS = panelT.wrapT = THREE.RepeatWrapping; panelT.repeat.set(8, 2);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), new THREE.MeshStandardMaterial({ map: (() => { const t = canvasTex(128, 128, (g) => { g.fillStyle = '#E8E4DA'; g.fillRect(0, 0, 128, 128); g.strokeStyle = 'rgba(120,114,104,0.7)'; g.lineWidth = 3; for (let k = 0; k <= 128; k += 32) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 128); g.stroke(); g.beginPath(); g.moveTo(0, k); g.lineTo(128, k); g.stroke(); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(5, 5); return t; })(), side: THREE.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 7, 1); world.add(ceil);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(24, 7), new THREE.MeshStandardMaterial({ map: panelT })); back.position.set(0, 3.5, -7.7); world.add(back);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(18, 7), new THREE.MeshStandardMaterial({ map: panelT, side: THREE.DoubleSide })); w.rotation.y = s * Math.PI / 2; w.position.set(s * 8, 3.5, 1); world.add(w); }
  const rear = new THREE.Mesh(new THREE.PlaneGeometry(18, 7), new THREE.MeshStandardMaterial({ map: panelT, side: THREE.DoubleSide })); rear.position.set(0, 3.5, 9); world.add(rear);
  for (const [x, k] of [[-3.2, 0], [-0.8, 1], [1.6, 2], [6.6, 3]]) { const g = prop('mission patch', x, -7.6, 0, 6.0); mesh(new THREE.CircleGeometry(0.5, 12), M(['#2FB3A6', '#B65E48', PAL.golden, '#2E4566'][k]), 0, 0, 0, g); mesh(new THREE.RingGeometry(0.5, 0.58, 12), M(PAL.offwhite), 0, 0, 0.01, g); }
  { const g = prop('wall clock', 3.8, -7.6, 0, 6.0); mesh(new THREE.CircleGeometry(0.35, 16), M(PAL.offwhite), 0, 0, 0, g); const h = mesh(box(0.03, 0.22, 0.02), M(PAL.ink), 0, 0.08, 0.02, g); h.rotation.z = -0.8; }
  for (const s of [-1, 1]) { const g = prop('corridor window wall', s * 7.9, 1, s * -Math.PI / 2, 0); for (let k = -2; k <= 2; k++) mesh(box(1.6, 1.4, 0.05), M('#BFD8F0', { roughness: 0.15 }), k * 1.8, 1.9, 0, g); }
  const rows = [[-1.5, -3.6], [1.5, -3.6], [-1.5, -0.8], [1.5, -0.8], [-1.5, 2.0], [1.5, 2.0]]; rows.forEach(([x, z]) => desk(x * 1.75, z));
  { const g = prop('filing cabinet', 3.9, -2.2); mesh(box(0.5, 1.3, 0.6), M(PAL.bluegrey), 0, 0.65, 0, g); }
  { const g = prop('printer', 6.2, -2.5); mesh(box(0.7, 0.9, 0.6), M('#D9D2C5'), 0, 0.45, 0, g); mesh(box(0.5, 0.02, 0.3), M(PAL.offwhite), 0, 0.92, 0.1, g); }
  { const g = prop('water cooler', -6.4, -5.5); mesh(box(0.4, 1.0, 0.4), M(PAL.offwhite), 0, 0.5, 0, g); mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.45, 10), M('#BFD8F0', { transparent: true, opacity: 0.8 }), 0, 1.22, 0, g); }
  for (const [x, y, z] of [[-4, 6.6, -4], [4, 6.6, -4], [-4, 6.6, 2], [4, 6.6, 2]]) { mesh(box(2.4, 0.06, 0.6), E('#FFF8EA', 1.1), x, y, z).castShadow = false; const l = new THREE.PointLight(C('#FFF1DC'), 9, 14, 1.4); l.position.set(x, y - 0.4, z); scene.add(l); }
  const glow = new THREE.PointLight(C('#7EE0D2'), 6, 10, 1.4); glow.position.set(0, 3, -6); scene.add(glow);
  const tops = ['#E8E4DA', PAL.navy, '#6E8496', '#F3E6C8', PAL.teal, '#B65E48', '#D8B58A', PAL.charcoal]; const crew = [];
  rows.forEach(([x, z], r) => [-0.75, 0.75].forEach((dx, k) => { if ((r + k) % 3 === 2) { chair(x * 1.75 + dx, z + 0.85, Math.PI + (rnd() - 0.5) * 0.4); return; }
    const p = person({ height: 1.62 + rnd() * 0.18, skin: PAL.skin[Math.floor(rnd() * 3)], hair: PAL.hair[Math.floor(rnd() * 3)], top: tops[(r * 2 + k) % 8], bottom: PAL.charcoal, longHair: rnd() < 0.35 });
    p.position.set(x * 1.75 + dx, 0, z + 0.7); p.rotation.y = Math.PI; p.userData.seat = rnd(); crew.push(p); }));
  return crew;
}

// ---------------------------------------------------------------- shots
if (S === 'A01' || S === 'A05') {
  if (S === 'A05') contrast(0.85); spaceBackdrop(); starfield(); const F = S === 'A01' ? -1 : 1;   // F: which way the camera looks along z
  sunGlow(V(-1700, 1100, 2200 * F), 1.2); sun.position.set(S === 'A01' ? 40 : -20, 30, S === 'A01' ? 60 : -60); fill.position.set(S === 'A01' ? -20 : 20, 10, S === 'A01' ? 30 : -30); fill.intensity = 0.8;
  const pr = probe(); const ven = venus(60, -330, 330 * F, 340);
  earthDot(900, 520, 2600 * F); { const g = prop('Mercury', -700, 2000 * F, 0, 420); mesh(new THREE.SphereGeometry(8, 12, 8), E('#C9C3B8', 1.1), 0, 0, 0, g).castShadow = false; }
  if (S === 'A05') { const g = prop('orbit path', 0, 0); const pts = []; for (let i = 0; i < 90; i++) { const a = i / 90 * 6.283; pts.push(V(60 + Math.cos(a) * 420, -330 + Math.sin(a) * 260, 330 + Math.sin(a) * 300)); }
    for (let i = 0; i < pts.length; i += 2) { const m = mesh(new THREE.SphereGeometry(1.6, 6, 4), E('#FFF1DC', 1.0), pts[i].x, pts[i].y, pts[i].z, g); m.castShadow = false; } }
  sweep.push(plumes(pr, S === 'A01' ? (t) => 0.8 + 0.2 * sm(0, 1, t) : (t) => 0.3 + 0.7 * sm(0.6, 1.6, t)));
  const spin = (t) => { ven.userData.ball.rotation.y = 0.2 + t * 0.006; }; atmo('Venus clouds turning');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); spin(t); rig.rotation.set(0.1, 0.5 + t * 0.01, -0.05);
    if (S === 'A01') { camera.position.set(mix(3.4, 3.1, e), 1.5, mix(7.4, 6.8, e)); camera.lookAt(0.5, -1.4, -3); camera.fov = 44; }
    else { const a = D(-12 + 14 * e); camera.position.set(Math.sin(a) * 7.5, 2.2, -Math.cos(a) * 7.5); camera.lookAt(0, -1.8, 4); camera.fov = 46; }
    camera.updateProjectionMatrix(); };
}

if (S === 'A02') {
  sky('golden', 140, 1600); const CAM = V(-6, 3.0, 70), TGT = V(0, 22, 0), at = aim(CAM, TGT); wideLight(); hemi.intensity = 1.15; sun.position.set(30, 18, 40);
  const sand = texRows('#D8C08A', 'rgba(150,120,80,0.3)', 3, 20); const gr = texRows('#8FA455', 'rgba(60,80,40,0.25)', 5, 30); ground(gr, 600, 260, 0, 60); ground(sand, 1200, 60, 0, -60, 0.01);
  { const sea = new THREE.Mesh(new THREE.PlaneGeometry(4000, 2000), new THREE.MeshStandardMaterial({ color: C('#3F8FB8'), roughness: 0.25, metalness: 0.1, flatShading: true })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, -0.2, -1100); world.add(sea); }
  const pad = prop('launch pad', 0, 0); mesh(box(30, 2, 30), concM(), 0, 1, 0, pad); mesh(box(10, 4, 14), M('#C9C3B8'), 0, 4, 0, pad);
  const rocket = prop('H-IIA rocket', 0, 0, 0, 6); hero(rocket); const white = M('#F6F1E7', { roughness: 0.5 });
  mesh(new THREE.CylinderGeometry(2, 2, 37, 16), white, 0, 18.5, 0, rocket); mesh(new THREE.ConeGeometry(2.05, 7, 16), white, 0, 40.5, 0, rocket); mesh(new THREE.CylinderGeometry(2.02, 2.02, 1.2, 16), M(PAL.navy), 0, 30, 0, rocket);
  mesh(new THREE.CylinderGeometry(2.03, 2.03, 3, 16), M('#E08A2E'), 0, 4, 0, rocket);
  for (const s of [-1, 1]) { mesh(new THREE.CylinderGeometry(1.25, 1.25, 15, 12), white, s * 3.2, 8, 0, rocket); mesh(new THREE.ConeGeometry(1.25, 3, 12), white, s * 3.2, 17, 0, rocket); }
  const flame = new THREE.Group(); rocket.add(flame); for (let k = 0; k < 3; k++) for (const x of [-3.2, 0, 3.2]) { const f = mesh(new THREE.ConeGeometry(1.2 - k * 0.3, 8 + k * 4, 10), E(k ? '#FFD23F' : '#FFF6E0', 1.4), x, -4 - k * 2, 0, flame); f.rotation.x = Math.PI; f.castShadow = false; }
  const tower = prop('launch tower', -12, 4); for (let y = 0; y < 60; y += 6) { mesh(box(6, 0.4, 6), M(PAL.brick), 0, y + 6, 0, tower); for (const [x, z] of [[-3, -3], [3, -3], [-3, 3], [3, 3]]) mesh(box(0.4, 6, 0.4), M(PAL.brick), x, y + 3, z, tower); }
  mesh(box(8, 1, 1.2), M(PAL.brick), 5, 42, 0, tower);
  { const g = prop('assembly building', 90, -30, -0.3); mesh(box(40, 70, 30), M('#E8E4DA'), 0, 35, 0, g); mesh(box(14, 60, 0.6), M('#6E8496'), 0, 30, 15.3, g); mesh(box(40.4, 3, 30.4), M('#B65E48'), 0, 68, 0, g); }
  { const g = prop('water tower', -60, -10); mesh(new THREE.CylinderGeometry(5, 5, 8, 12), M('#E8E4DA'), 0, 24, 0, g); for (const a of [0.8, 2.4, 3.9, 5.5]) mesh(new THREE.CylinderGeometry(0.3, 0.3, 20, 5), M(PAL.bluegrey), Math.cos(a) * 4, 10, Math.sin(a) * 4, g); }
  for (const [x, z] of [[24, 18], [-26, 22], [22, -20], [-24, -18]]) { const g = prop('lightning mast', x, z); mesh(new THREE.CylinderGeometry(0.3, 0.6, 70, 6), M('#9AA2AA', { metalness: 0.4 }), 0, 35, 0, g); }
  for (const [x, z] of [[40, 14], [46, 6]]) { const g = prop('fuel tank', x, z); mesh(new THREE.SphereGeometry(6, 14, 10), M(PAL.offwhite), 0, 7, 0, g); mesh(new THREE.CylinderGeometry(0.4, 0.4, 6, 6), M(PAL.charcoal), 0, 1.5, 0, g); }
  { const g = prop('service road', 0, 40); const r = new THREE.Mesh(new THREE.PlaneGeometry(8, 90), M('#8C847A')); r.rotation.x = -Math.PI / 2; r.position.y = 0.03; r.receiveShadow = true; g.add(r); }
  for (let i = 0; i < 26; i++) { const [x, z] = at(30 + rnd() * 50, (rnd() - 0.5) * 2.6); if (Math.abs(x) < 20 && z > -20 && z < 30) continue; evergreen(x, z, 3 + rnd() * 2); }
  { const g = prop('headland', -420, -700); const m = mesh(blob(160, 1, 0.25), M('#4F7F45'), 0, -40, 0, g); m.scale.set(1.6, 0.5, 1); } { const g = prop('far headland', 520, -1100); const m = mesh(blob(220, 1, 0.25), M('#6C8F5A'), 0, -60, 0, g); m.scale.set(1.8, 0.45, 1); }
  for (const [x, z, r] of [[-180, -900, 60], [260, -1500, 90], [-600, -1600, 120]]) { const g = prop('islet', x, z); const m = mesh(blob(r, 1, 0.3), M('#5E8A55'), 0, -r * 0.6, 0, g); m.scale.set(1.5, 0.6, 1); }
  { const g = prop('cargo ship', -60, -1200, 0.2); mesh(box(14, 6, 70), M(PAL.brick), 0, 3, 0, g); mesh(box(12, 8, 10), M(PAL.offwhite), 0, 10, -26, g); }
  { const g = prop('fishing boat', 160, -500, 0.4); mesh(box(6, 2, 16), M(PAL.offwhite), 0, 0.8, 0, g); mesh(box(4, 3, 4), M(PAL.brick), 0, 3, -2, g); }
  skyFill(at, 3, 4, 70, 300, 1500, 2, 62); skyFill(at, 3, 4, 30, 160, 400, 14, 50);
  { const [x, z] = at(5, -0.7); const g = prop('viewing railing', x, z, 0.1); for (let k = 0; k < 8; k++) mesh(box(0.08, 1.1, 0.08), M(PAL.charcoal), k * 0.8, 0.55, 0, g); mesh(box(6, 0.08, 0.1), M(PAL.charcoal), 2.8, 1.1, 0, g); }
  { const [x, z] = at(16, 0.95); const g = prop('palm', x, z); mesh(new THREE.CylinderGeometry(0.2, 0.3, 7, 6), M(PAL.wood), 0, 3.5, 0, g); for (let k = 0; k < 7; k++) { const l = mesh(box(0.5, 0.06, 3.2), M(PAL.forest), Math.cos(k) * 1.2, 7, Math.sin(k) * 1.2, g); l.rotation.y = -k; l.rotation.x = 0.4; } }
  const spect = []; for (let k = 0; k < 6; k++) { const [x, z] = at(6.5 + rnd() * 4, -0.6 + k * 0.22); const p = person({ height: 1.6 + rnd() * 0.2, skin: PAL.skin[Math.floor(rnd() * 3)], hair: PAL.hair[Math.floor(rnd() * 4)], top: ['#B65E48', PAL.teal, '#F2B53A', PAL.navy, '#F6F1E7', '#7DBA4E'][k] }); p.position.set(x, 0, z); p.rotation.y = Math.PI + 0.1; spect.push(p); }
  const smoke = prop('exhaust cloud', 0, 0); const puffs = []; for (let i = 0; i < 40; i++) { const m = mesh(blob(1, 1, 0.25), M(i % 3 ? '#F3EEE4' : '#D9D2C5', { roughness: 1, transparent: true, opacity: 0.95 }), 0, 0, 0, smoke); m.castShadow = false; puffs.push({ m, a: rnd() * 6.283, r: rnd(), k: rnd() }); } atmo('exhaust cloud');
  sweep.push(crows(5, V(-60, 14, 30), V(60, 20, 10), 0.4, 6, 0)); atmo('waves');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const lift = Math.max(0, t - 1.6); rocket.position.y = 6 + 1.6 * lift * lift; flame.visible = t > 1.2; flame.scale.y = 1 + 0.15 * Math.sin(t * 40);
    puffs.forEach((p) => { const age = t - 1.0 - p.k * 1.2; p.m.visible = age > 0; if (age <= 0) return; const g = 1 - Math.exp(-age * 0.9); const side = Math.cos(p.a) < 0 ? -1 : 1; p.m.position.set(side * (5 + 26 * g * (0.5 + p.r)), 2 + 6 * g * p.r, -4 - 10 * g * Math.abs(Math.sin(p.a))); p.m.scale.setScalar(2.5 + 6 * g); });
    spect.forEach((p, k) => { standPose(p, t + k); p.userData.hd.rotation.x = -0.15 - 0.25 * sm(1.6, 6, t); });
    const look = V(0, mix(22, 31, sm(1.5, 7, t)), 0); camera.position.copy(CAM); camera.lookAt(look); camera.fov = 58; camera.updateProjectionMatrix(); };
}

if (S === 'A03' || S === 'A06') {
  const crew = controlRoom(S === 'A03' ? 'miss' : 'win');
  const dir = person({ height: 1.74, skin: PAL.skin[1], hair: PAL.hair[0], top: '#F3E6C8', bottom: PAL.navy, collar: PAL.offwhite }); hero(dir);
  if (S === 'A03') { dir.position.set(1.0, 0, 2.5); dir.rotation.y = Math.PI - 0.6; } else { dir.position.set(-1.0, 0, 3.6); dir.rotation.y = 0.15; }
  { const g = desk(S === 'A03' ? 2.3 : -2.9, S === 'A03' ? 3.9 : 5.6, S === 'A03' ? 0.25 : 0.1, 'near desk with coffee'); mesh(new THREE.CylinderGeometry(0.05, 0.045, 0.11, 10), M(PAL.brick), 0.5, 0.81, 0.25, g); }
  if (S === 'A06') { chair(-1.3, 4.7, Math.PI + 0.3); chair(1.2, 5.6, Math.PI - 0.2); }
  { const g = prop('equipment cart', S === 'A03' ? 2.4 : -2.4, 0.6, 0.4); mesh(box(0.8, 0.06, 0.5), M(PAL.charcoal), 0, 0.9, 0, g); mesh(box(0.8, 0.06, 0.5), M(PAL.charcoal), 0, 0.3, 0, g); mesh(box(0.5, 0.35, 0.4), M('#D9D2C5'), 0, 1.1, 0, g); for (const [x, z] of [[-0.35, -0.2], [0.35, -0.2], [-0.35, 0.2], [0.35, 0.2]]) mesh(box(0.04, 0.9, 0.04), M(PAL.charcoal), x, 0.45, z, g); }
  const eng2 = person({ height: 1.66, skin: PAL.skin[2], hair: PAL.hair[1], top: PAL.teal, bottom: PAL.charcoal, longHair: true }); eng2.position.set(S === 'A03' ? 0.2 : 0.4, 0, S === 'A03' ? 0.9 : 1.3); eng2.rotation.y = S === 'A03' ? Math.PI - 0.4 : 0.5;
  mesh(box(0.22, 0.3, 0.02), M(PAL.paper), 0, -0.05, 0.05, eng2.userData.arms[0].userData.hand);
  const paper = mesh(box(0.25, 0.005, 0.32), M(PAL.paper), 1, -5, 0); paper.castShadow = false; atmo('monitors flicker'); atmo(S === 'A03' ? 'heads turn' : 'arms up');
  update = (t, u, e) => { drawWall(t, S === 'A03' ? 'miss' : 'win');
    crew.forEach((p, k) => { sitPose(p, t + k, 0); const uu = p.userData; if (S === 'A03') { uu.hd.rotation.y = sm(3.4 + uu.seat * 0.8, 4.2 + uu.seat * 0.8, t) * (k % 2 ? 0.3 : -0.3); uu.hd.rotation.x = -0.1; }
      else { const up = sm(0.4 + uu.seat, 1.0 + uu.seat, t); uu.arms.forEach((a, j) => { a.rotation.x = mix(-0.6, -2.8, up) + 0.15 * Math.sin(t * 6 + j + k); a.rotation.z = (j ? -1 : 1) * 0.25 * up; }); } });
    standPose(dir, t); standPose(eng2, t + 1); eng2.userData.arms[0].rotation.x = -0.9; if (S === 'A06') eng2.userData.arms[1].rotation.x = -2.6 + 0.2 * Math.sin(t * 6); const du = dir.userData;
    if (S === 'A03') { du.arms[0].rotation.x = -0.2; du.arms[1].rotation.x = mix(-0.1, -1.5, sm(3.6, 4.4, t)); du.hd.rotation.x = mix(-0.25, 0.1, sm(4, 5.5, t)); }
    else { du.arms.forEach((a, j) => { a.rotation.x = -2.9 + 0.2 * Math.sin(t * 5 + j); a.rotation.z = (j ? -1 : 1) * 0.35; }); }
    if (S === 'A06') { const a = clamp((t - 1.5) / 1.6); paper.position.set(1.8 - a * 1.2, 1.4 + 3.2 * a - 4.2 * a * a, 0.2); paper.rotation.set(a * 6, a * 3, 0); }
    if (S === 'A03') { camera.position.set(mix(1.6, 1.3, e), 1.65, mix(5.8, 4.9, e)); camera.lookAt(0, 2.2, -6); camera.fov = 48; }
    else { camera.position.set(mix(-1.4, -1.9, e), 1.8, mix(6.4, 7.4, e)); camera.lookAt(0, 1.7, -4); camera.fov = 50; }
    camera.updateProjectionMatrix(); };
}

if (S === 'A04') {
  sky('day', 160, 1400); richSky(['#4E98DC', '#7DB6E8', '#B3D9F2', '#F2E2C4'], 700); const CAM0 = V(-40, 12, 82), TGT = V(0, 22, 0); const at = aim(CAM0, TGT); wideLight(); contrast(0.5);
  ground(texRows('#7E9A4E', 'rgba(60,80,40,0.25)', 5, 40), 1400, 1400);
  const dish = prop('deep-space dish', 0, 0); hero(dish); mesh(new THREE.CylinderGeometry(6, 8, 10, 10), concM(), 0, 5, 0, dish);
  const yoke = new THREE.Group(); yoke.position.y = 10; dish.add(yoke); mesh(box(12, 3, 6), M('#E8E4DA'), 0, 1.5, 0, yoke); for (const s of [-1, 1]) mesh(box(1.4, 16, 3), M('#E8E4DA'), s * 6, 9, 0, yoke);
  const tilt = new THREE.Group(); tilt.position.y = 16; yoke.add(tilt);
  { const pts = []; for (let i = 0; i <= 12; i++) { const r = i / 12 * 32; pts.push(new THREE.Vector2(r, r * r / 80)); } const bowl = new THREE.Mesh(new THREE.LatheGeometry(pts, 36), new THREE.MeshStandardMaterial({ color: C('#F6F1E7'), side: THREE.DoubleSide, roughness: 0.55, flatShading: true })); bowl.castShadow = bowl.receiveShadow = true; bowl.position.y = 2; tilt.add(bowl);
    for (let r = 1; r < 7; r++) { const ring = mesh(new THREE.TorusGeometry(r * 4.6, 0.14, 4, 40), M('#C9C3B8'), 0, 2.1 + (r * 4.6) ** 2 / 80, 0, tilt); ring.rotation.x = Math.PI / 2; }
    for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; const rib = mesh(box(0.25, 0.25, 32), M('#C9C3B8'), Math.cos(a) * 16, 2.2 + 3.4, Math.sin(a) * 16, tilt); rib.lookAt(V(0, 2.2 + 3.4, 0).add(tilt.position)); rib.rotation.set(0, -a + Math.PI / 2, 0); rib.rotateX(-0.38); } }
  for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + 0.785; const st = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 26, 5), M('#C9C3B8')); const p0 = V(Math.cos(a) * 22, 2 + 484 / 80, Math.sin(a) * 22), p1 = V(0, 24, 0); st.position.copy(p0).add(p1).multiplyScalar(0.5); st.lookAt(p1); st.rotateX(Math.PI / 2); st.scale.y = p0.distanceTo(p1) / 26; tilt.add(st); }
  mesh(box(3, 3, 3), M('#E8E4DA'), 0, 24, 0, tilt);
  for (const [x, z] of [[-14, 18], [14, 16]]) { const g = prop('equipment hut', x, z, 0.2); mesh(box(4, 3, 3), M('#D9D2C5'), 0, 1.5, 0, g); mesh(box(4.2, 0.3, 3.2), M(PAL.teal), 0, 3.1, 0, g); }
  { const g = prop('operations building', 34, 22, -0.4); mesh(box(18, 7, 10), M(PAL.offwhite), 0, 3.5, 0, g); mesh(box(18.4, 0.6, 10.4), M(PAL.teal), 0, 7.2, 0, g); for (let k = -3; k <= 3; k++) mesh(box(1.4, 1.2, 0.1), M('#BFD8F0', { roughness: 0.15 }), k * 2.3, 4, 5.05, g); }
  { const g = prop('small dish', -30, 30); mesh(new THREE.CylinderGeometry(0.4, 0.5, 5, 6), M('#C9C3B8'), 0, 2.5, 0, g); const b = mesh(new THREE.SphereGeometry(5, 14, 5, 0, Math.PI * 2, 0, 0.7), M('#F6F1E7', { side: THREE.DoubleSide }), 0, 8, 0, g); b.rotation.x = Math.PI - 0.7; }
  for (const [x, z, c] of [[22, 34, '#B65E48'], [26, 36, PAL.navy], [30, 35, '#F6F1E7']]) pickup(x, z, 1.2, c, 'parked car');
  { const g = prop('mountain road', 0, 50, 0.3); const r = new THREE.Mesh(new THREE.PlaneGeometry(400, 7), M('#8C847A')); r.rotation.x = -Math.PI / 2; r.position.y = 0.04; r.receiveShadow = true; g.add(r); }
  for (let i = 0; i < 5; i++) pole(-70 + i * 30, 56);
  const maple = (x, z, s) => { const g = prop('maple', x, z); g.scale.setScalar(s); mesh(new THREE.CylinderGeometry(0.3, 0.4, 4, 6), M('#5E4A3A'), 0, 2, 0, g); const c = mesh(blob(3, 1, 0.25), M(['#E08A2E', '#B65E48', '#F2B53A'][Math.floor(rnd() * 3)]), 0, 5.5, 0, g); c.scale.y = 0.85; return g; };
  for (let i = 0; i < 40; i++) { const a = rnd() * 6.283, r = 55 + rnd() * 120; const x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 40 && Math.abs(x + 40) < 30) continue; (rnd() < 0.5 ? maple : evergreen)(x, z, 1.4 + rnd() * 1.2); }
  for (let i = 0; i < 9; i++) { const g = prop('forested ridge', -900 + i * 220, -500 - rnd() * 300); const m = mesh(blob(220, 1, 0.3), M(i % 2 ? '#3B6B45' : '#4F7F45'), 0, -80, 0, g); m.scale.set(1.3, 0.55 + rnd() * 0.2, 1); }
  for (let i = 0; i < 6; i++) { const g = prop('far ridge', -1200 + i * 480, -1300); const m = mesh(blob(380, 1, 0.3), M('#7F9AA0'), 0, -150, 0, g); m.scale.set(1.4, 0.6, 1); }
  skyFill(at, 12, 4, 130, 300, 1400, 1, 48); contrast(0.4); renderer.toneMappingExposure = 0.94;
  { const [x, z] = at(8, -0.75); const g = prop('roadside sign', x, z, 0.3); mesh(new THREE.CylinderGeometry(0.05, 0.05, 2, 5), M(PAL.warmgrey), 0, 1, 0, g); mesh(box(1.2, 0.7, 0.05), M(PAL.teal), 0, 2.1, 0, g); }
  { const [x, z] = at(7, 0.1); const g = prop('guard rail', x, z, 0.3); for (let k = 0; k < 6; k++) mesh(box(0.1, 0.8, 0.1), M('#C9C3B8'), k * 1.4 - 3.5, 0.4, 0, g); mesh(box(8, 0.3, 0.06), M('#D9D2C5', { metalness: 0.4 }), 0, 0.7, 0, g); }
  const leaves = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.25, 0.2), M('#E08A2E', { side: THREE.DoubleSide }), 80); world.add(leaves); const lo = new THREE.Object3D(); const ls = Array.from({ length: 80 }, () => [rnd(), rnd(), rnd(), rnd() * 6]); atmo('leaves falling');
  sweep.push(crows(5, V(-80, 50, -40), V(80, 60, -10), 0.5, 6, 0));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); yoke.rotation.y = -0.35 + 0.05 * t; tilt.rotation.x = 0.55 - 0.02 * t;
    ls.forEach(([a, b, c, p], i) => { const [x, z] = at(4 + a * 14, (b - 0.5) * 2.2); lo.position.set(x + Math.sin(t + p) * 0.4, 6 - ((t * 0.6 + c * 6) % 6), z); lo.rotation.set(t * 2 + p, p, t + p); lo.updateMatrix(); leaves.setMatrixAt(i, lo.matrix); }); leaves.instanceMatrix.needsUpdate = true;
    const az = D(-26 + 6 * e); camera.position.set(Math.sin(az) * 92, 12 + 2 * e, Math.cos(az) * 92); camera.lookAt(TGT); camera.fov = 56; camera.updateProjectionMatrix(); };
}

run(update, overlay);
