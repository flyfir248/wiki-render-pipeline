// Shared set-dressing helpers for Weird But True Three.js pages (SKILL.md v1.2), lifted from iowa_azide.js (27 Nov 2026).
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, sky, hemi, sun, fill, camera, grade, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, prop, orbit, card, run, hero, atmo, composer } from './wbt_kit.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
const DRUM = PAL.signal, LIME = PAL.offwhite, SAND = '#CDB07E', CAMO = '#7C7656';
// ---------------------------------------------------------------- shared ground textures
function texRows(base, line, n, rep, jit = 0.1) { const t = canvasTex(512, 512, (g) => { g.fillStyle = base; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 60; i++) { const c = C(base).multiplyScalar(0.78 + rnd() * 0.4); g.fillStyle = '#' + c.getHexString(); g.beginPath(); g.ellipse(rnd() * 512, rnd() * 512, 30 + rnd() * 70, 14 + rnd() * 40, rnd() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 2600; i++) { const c = C(base).multiplyScalar(0.7 + rnd() * 0.5); g.fillStyle = '#' + c.getHexString(); g.fillRect(rnd() * 512, rnd() * 512, 3 + rnd() * 9, 3 + rnd() * 6); }
  g.strokeStyle = line; g.lineWidth = 6; for (let k = 0; k < n; k++) { const y = (k + 0.5) * 512 / n; g.beginPath(); g.moveTo(0, y + (rnd() - 0.5) * 6); for (let x = 64; x <= 512; x += 64) g.lineTo(x, y + (rnd() - 0.5) * 10); g.stroke(); }
  g.fillStyle = 'rgba(60,45,30,0.55)'; for (let i = 0; i < 1400; i++) g.fillRect(rnd() * 512, rnd() * 512, 3, 8 + rnd() * 8);
  g.fillStyle = 'rgba(255,250,235,0.35)'; for (let i = 0; i < 900; i++) g.fillRect(rnd() * 512, rnd() * 512, 4, 3 + rnd() * 5); });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); t.anisotropy = 16; return t; }
function ground(tex, w = 220, d = 220, x = 0, z = 0, y = 0) { const g = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.92 })); g.rotation.x = -Math.PI / 2; g.position.set(x, y, z); g.receiveShadow = true; world.add(g); return g; }
const stubble = () => texRows('#C9A66B', 'rgba(120,90,50,0.55)', 14, 22);
const grass = () => texRows('#98A85C', 'rgba(70,90,40,0.25)', 6, 26);
const gravel = () => texRows('#A79C8C', 'rgba(90,84,76,0.35)', 3, 30);

// ---------------------------------------------------------------- props
const drumTex = canvasTex(512, 512, (g) => { g.fillStyle = '#7A8A98'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 2500; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '40,46,54' : '200,210,220'},${0.15 + rnd() * 0.2})`; g.fillRect(rnd() * 512, rnd() * 512, 2 + rnd() * 3, 2 + rnd() * 3); }
  for (let i = 0; i < 70; i++) { g.fillStyle = `rgba(${rnd() < 0.6 ? '140,80,40' : '50,56,64'},0.55)`; const x = rnd() * 512, y = rnd() * 512; g.fillRect(x, y, 3 + rnd() * 5, 30 + rnd() * 100); g.beginPath(); g.arc(x, y, 4 + rnd() * 8, 0, 7); g.fill(); }
  g.fillStyle = PAL.offwhite; g.fillRect(300, 120, 140, 92); g.fillStyle = PAL.ink; for (let k = 0; k < 5; k++) g.fillRect(312, 134 + k * 15, 70 + rnd() * 40, 6); });
function drum(x, z, parent, o = {}) { const g = new THREE.Group(); g.position.set(x, 0, z); (parent || world).add(g);
  mesh(new THREE.CylinderGeometry(0.29, 0.29, 0.88, 12, 1, !!o.open), M(o.col || '#FFFFFF', { map: drumTex, roughness: 0.5, metalness: 0.3, side: o.open ? THREE.DoubleSide : THREE.FrontSide }), 0, 0.44, 0, g);
  for (const y of [0.25, 0.63]) mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.05, 12), M(PAL.charcoal, { roughness: 0.5, metalness: 0.4 }), 0, y, 0, g);
  mesh(new THREE.CylinderGeometry(0.295, 0.295, 0.14, 12), M(DRUM), 0, 0.44, 0, g);
  if (!o.open) mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.03, 12), M('#5C6B78', { roughness: 0.5, metalness: 0.4 }), 0, 0.895, 0, g);
  return g; }
let _wood; const woodM = () => _wood ||= new THREE.MeshStandardMaterial({ flatShading: true, roughness: 0.85, map: (() => { const t = canvasTex(256, 256, (g) => { g.fillStyle = PAL.wood; g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 32) { g.fillStyle = 'rgba(60,36,20,0.75)'; g.fillRect(0, y, 256, 4); for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '70,44,24' : '210,160,110'},0.35)`; g.fillRect(rnd() * 256, y + 4 + rnd() * 26, 20 + rnd() * 60, 2); } g.fillStyle = 'rgba(40,30,20,0.8)'; g.fillRect(20 + rnd() * 20, y + 14, 4, 4); g.fillRect(220 + rnd() * 10, y + 14, 4, 4); } }); return t; })() });
function pallet(x, z, ry = 0, name = 'drum pallet') { const g = prop(name, x, z, ry); mesh(box(1.3, 0.14, 1.3), woodM(), 0, 0.07, 0, g); return g; }
function drumPallet(x, z, ry = 0, name) { const g = pallet(x, z, ry, name); for (const [a, b] of [[-0.32, -0.32], [0.32, -0.32], [-0.32, 0.32], [0.32, 0.32]]) { const d = drum(a, b, g); d.position.y = 0.14; d.rotation.y = rnd() * 6; } return g; }
// sand barrier: a two-storey stack of bulk bags (each ~1.3 m), faceted
const bagMats = [SAND, '#C4A472'].map((base) => new THREE.MeshStandardMaterial({ flatShading: true, roughness: 0.9, map: canvasTex(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 4000; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '90,70,40' : '255,245,220'},${0.1 + rnd() * 0.2})`; g.fillRect(rnd() * 256, rnd() * 256, 2 + rnd() * 3, 1 + rnd() * 2); }
  g.strokeStyle = 'rgba(80,62,40,0.6)'; g.lineWidth = 3; for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(0, 20 + k * 44 + rnd() * 8); g.bezierCurveTo(80, 30 + k * 44, 170, 10 + k * 44, 256, 24 + k * 44); g.stroke(); }
  g.fillStyle = 'rgba(240,232,210,0.9)'; g.fillRect(30, 0, 18, 256); g.fillRect(208, 0, 18, 256); g.fillStyle = 'rgba(60,50,40,0.5)'; g.fillRect(30, 0, 2, 256); g.fillRect(208, 0, 2, 256); }) }));
function barrier(x, z, ry = 0, tiers = 2, name = 'sand barrier') { const g = prop(name, x, z, ry);
  for (let k = 0; k < tiers; k++) { const b = mesh(box(1.25, 1.2, 1.25), bagMats[k % 2], 0, 0.6 + k * 1.22, 0, g); b.scale.set(1 + (rnd() - 0.5) * 0.08, 1, 1 + (rnd() - 0.5) * 0.08); b.rotation.y = (rnd() - 0.5) * 0.12;
    for (const sx of [-0.5, 0.5]) mesh(box(0.08, 0.2, 0.08), M('#E6D9B5'), sx, 1.25 + k * 1.22, 0.5, g); }
  return g; }
function ring(cx, cz, r, n, tiers, name, skip = () => false) { const out = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; if (skip(a)) continue; out.push(barrier(cx + Math.cos(a) * r, cz + Math.sin(a) * r, -a, tiers, name)); } return out; }
function limePile(x, z, s = 1) { const g = prop('lime pile', x, z, rnd() * 6); const m = mesh(blob(1.6 * s, 1, 0.18), M(LIME), 0, 0, 0, g); m.scale.set(1.2, 0.55, 1); return g; }
function mister(x, z, ry = 0) { const g = prop('misting stand', x, z, ry); mesh(new THREE.CylinderGeometry(0.04, 0.05, 2.2, 6), M(PAL.charcoal), 0, 1.1, 0, g);
  const h = mesh(new THREE.CylinderGeometry(0.22, 0.12, 0.35, 8), M(PAL.bluegrey, { roughness: 0.5, metalness: 0.4 }), 0, 2.3, 0.1, g); h.rotation.x = 1.1; for (const a of [0, 2.1, 4.2]) mesh(box(0.05, 0.05, 0.8), M(PAL.charcoal), Math.cos(a) * 0.35, 0.03, Math.sin(a) * 0.35, g).rotation.y = -a; return g; }
function sign(x, z, ry = 0, text = 'DANGER\nEXPLOSIVES', name = 'warning sign') { const g = prop(name, x, z, ry); mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.8, 6), M(PAL.warmgrey), 0, 0.9, 0, g);
  const tex = canvasTex(256, 160, (c) => { c.fillStyle = PAL.offwhite; c.fillRect(0, 0, 256, 160); c.fillStyle = PAL.brick; c.fillRect(0, 0, 256, 50); c.fillStyle = PAL.offwhite; c.font = '800 36px Arial'; c.textAlign = 'center'; const [a, b] = text.split('\n'); c.fillText(a, 128, 38); c.fillStyle = PAL.ink; c.font = '800 34px Arial'; c.fillText(b || '', 128, 112); });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(0.8, 0.5), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.7 })); p.position.set(0, 1.6, 0.05); p.castShadow = true; g.add(p); return g; }
function bareTree(x, z, s = 1, name = 'bare tree') { const g = prop(name, x, z, rnd() * 6); g.scale.setScalar(s * (0.88 + rnd() * 0.24)); const bark = M('#5E4A3A');
  mesh(new THREE.CylinderGeometry(0.16, 0.26, 3.4, 6), bark, 0, 1.7, 0, g);
  for (let k = 0; k < 6; k++) { const a = k * 1.05 + rnd() * 0.5, y = 2.4 + rnd() * 1.6; const b = mesh(new THREE.CylinderGeometry(0.04, 0.09, 2.0, 5), bark, Math.cos(a) * 0.5, y + 0.6, Math.sin(a) * 0.5, g); b.rotation.set(Math.sin(a) * 0.75, 0, -Math.cos(a) * 0.75); }
  const crown = mesh(blob(1.5, 1, 0.2), M('#8A7563', { transparent: true, opacity: 0.55 }), 0, 4.2, 0, g); crown.castShadow = false; crown.scale.y = 0.8; return g; }
function evergreen(x, z, s = 1) { const g = prop('cedar', x, z); g.scale.setScalar(s * (0.9 + rnd() * 0.2)); mesh(new THREE.CylinderGeometry(0.1, 0.14, 0.8, 5), M('#5E4A3A'), 0, 0.4, 0, g);
  for (let k = 0; k < 3; k++) mesh(new THREE.ConeGeometry(1.1 - k * 0.3, 1.5, 7), M(k % 2 ? PAL.forest : '#3B6B45'), 0, 1.2 + k * 0.85, 0, g); return g; }
function barn(x, z, ry = 0, s = 1, col = PAL.brick) { const g = prop('barn', x, z, ry); g.scale.setScalar(s);
  mesh(box(8, 5, 12), M(col), 0, 2.5, 0, g); const r = mesh(new THREE.CylinderGeometry(4.6, 4.6, 12.4, 4, 1), M(PAL.charcoal), 0, 5.0, 0, g); r.rotation.z = Math.PI / 2; r.rotation.y = Math.PI / 2; r.scale.set(1, 1, 0.55); r.rotation.set(Math.PI / 2, 0, Math.PI / 4); r.scale.set(0.8, 1, 0.55);
  mesh(box(3, 3.6, 0.1), M(PAL.offwhite), 0, 1.8, 6.03, g); mesh(box(2.8, 0.12, 0.12), M(PAL.offwhite), 0, 1.8, 6.1, g).rotation.z = 0.9; mesh(box(2.8, 0.12, 0.12), M(PAL.offwhite), 0, 1.8, 6.1, g).rotation.z = -0.9;
  mesh(box(1.4, 1.2, 0.1), M(PAL.cream), 0, 6.0, 6.03, g); return g; }
function silo(x, z, s = 1) { const g = prop('silo', x, z); g.scale.setScalar(s); mesh(new THREE.CylinderGeometry(1.6, 1.6, 12, 12), M('#C9C3B8'), 0, 6, 0, g); mesh(new THREE.SphereGeometry(1.62, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2), M(PAL.bluegrey, { metalness: 0.4, roughness: 0.5 }), 0, 12, 0, g);
  for (let k = 1; k < 6; k++) mesh(new THREE.CylinderGeometry(1.63, 1.63, 0.1, 12), M('#9E978B'), 0, k * 2, 0, g); return g; }
function grainBin(x, z, s = 1) { const g = prop('grain bin', x, z); g.scale.setScalar(s); mesh(new THREE.CylinderGeometry(2.6, 2.6, 5, 16), M('#B9BEC4', { metalness: 0.5, roughness: 0.45 }), 0, 2.5, 0, g);
  mesh(new THREE.ConeGeometry(2.75, 1.6, 16), M('#A7ADB3', { metalness: 0.5, roughness: 0.45 }), 0, 5.8, 0, g); for (let k = 1; k < 5; k++) mesh(new THREE.CylinderGeometry(2.62, 2.62, 0.06, 16), M('#8F969D'), 0, k, 0, g); return g; }
function farmhouse(x, z, ry = 0, s = 1) { const g = prop('farmhouse', x, z, ry); g.scale.setScalar(s); mesh(box(7, 5.6, 6), M(PAL.offwhite), 0, 2.8, 0, g);
  const r = mesh(new THREE.ConeGeometry(1, 1, 4), M(PAL.navy), 0, 6.6, 0, g); r.rotation.y = Math.PI / 4; r.scale.set(5.6, 2.2, 4.8);
  const wins = []; for (const [wx, wy] of [[-2, 1.6], [2, 1.6], [-2, 4.1], [2, 4.1], [0, 4.1]]) { const w = mesh(box(1.0, 1.3, 0.06), M('#BFD8F0', { roughness: 0.15 }), wx, wy, 3.03, g); wins.push(w); mesh(box(1.16, 1.46, 0.04), M(PAL.charcoal), wx, wy, 3.0, g); }
  mesh(box(1.1, 2.1, 0.06), M(PAL.wood), 0, 1.05, 3.03, g); mesh(box(7.6, 0.18, 2.2), M(PAL.warmgrey), 0, 2.9, 4.1, g); for (const px of [-3.5, -1.2, 1.2, 3.5]) mesh(new THREE.CylinderGeometry(0.07, 0.07, 2.9, 6), M(PAL.offwhite), px, 1.45, 5.1, g);
  mesh(box(0.6, 1.6, 0.6), M(PAL.brick), 2.2, 7.4, -0.8, g); g.userData.wins = wins; return g; }
function waterTower(x, z, s = 1) { const g = prop('water tower', x, z); g.scale.setScalar(s); for (const a of [0.8, 2.4, 3.9, 5.5]) { const l = mesh(new THREE.CylinderGeometry(0.15, 0.2, 14, 5), M(PAL.bluegrey), Math.cos(a) * 2, 7, Math.sin(a) * 2, g); l.rotation.set(Math.sin(a) * 0.1, 0, -Math.cos(a) * 0.1); }
  mesh(new THREE.SphereGeometry(3.2, 12, 8), M('#C9D2DA'), 0, 16, 0, g).scale.y = 0.8; return g; }
function pole(x, z) { const g = prop('power pole', x, z); mesh(new THREE.CylinderGeometry(0.11, 0.15, 9, 6), M('#6B4A2E'), 0, 4.5, 0, g); mesh(box(2.0, 0.12, 0.12), M('#6B4A2E'), 0, 8.4, 0, g); return g; }
function fence(x0, z0, x1, z1, name = 'fence') { const g = prop(name, x0, z0); const L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(L / 2.5)), a = Math.atan2(z1 - z0, x1 - x0);
  for (let i = 0; i <= n; i++) mesh(new THREE.CylinderGeometry(0.05, 0.06, 1.3, 5), M(PAL.wood), (x1 - x0) * i / n, 0.65, (z1 - z0) * i / n, g);
  for (const y of [0.5, 0.9, 1.2]) { const w = mesh(box(L, 0.02, 0.02), M(PAL.charcoal), (x1 - x0) / 2, y, (z1 - z0) / 2, g); w.rotation.y = -a; } return g; }
function chainFence(x0, z0, x1, z1) { const g = prop('chain-link fence', x0, z0); const L = Math.hypot(x1 - x0, z1 - z0), a = Math.atan2(z1 - z0, x1 - x0);
  const tex = canvasTex(64, 64, (c) => { c.clearRect(0, 0, 64, 64); c.strokeStyle = 'rgba(120,128,136,0.9)'; c.lineWidth = 2; for (let k = -64; k < 128; k += 12) { c.beginPath(); c.moveTo(k, 0); c.lineTo(k + 64, 64); c.stroke(); c.beginPath(); c.moveTo(k + 64, 0); c.lineTo(k, 64); c.stroke(); } }); tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(L / 0.5, 4);
  const p = new THREE.Mesh(new THREE.PlaneGeometry(L, 2.2), new THREE.MeshStandardMaterial({ map: tex, transparent: true, alphaTest: 0.3, side: THREE.DoubleSide, roughness: 0.5, metalness: 0.5 })); p.position.set((x1 - x0) / 2, 1.1, (z1 - z0) / 2); p.rotation.y = -a; g.add(p);
  const n = Math.round(L / 3); for (let i = 0; i <= n; i++) mesh(new THREE.CylinderGeometry(0.04, 0.04, 2.5, 6), M('#9AA2AA', { metalness: 0.5, roughness: 0.5 }), (x1 - x0) * i / n, 1.25, (z1 - z0) * i / n, g); return g; }
function pickup(x, z, ry = 0, col = '#E8E4DA', name = 'pickup') { const g = prop(name, x, z, ry); mesh(box(1.9, 0.75, 5.2), M(col, { roughness: 0.5 }), 0, 0.75, 0, g); mesh(box(1.8, 0.75, 2.0), M(col, { roughness: 0.5 }), 0, 1.45, 0.6, g);
  mesh(box(1.82, 0.5, 1.6), M('#3A4B5C', { roughness: 0.2 }), 0, 1.5, 0.65, g); for (const [wx, wz] of [[-0.9, 1.6], [0.9, 1.6], [-0.9, -1.6], [0.9, -1.6]]) { const w = mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.3, 10), M(PAL.charcoal), wx, 0.4, wz, g); w.rotation.z = Math.PI / 2; } return g; }
const vanTex = canvasTex(512, 256, (g) => { g.fillStyle = PAL.offwhite; g.fillRect(0, 0, 512, 256); for (let i = 0; i < 3000; i++) { g.fillStyle = `rgba(120,130,140,${0.05 + rnd() * 0.12})`; g.fillRect(rnd() * 512, rnd() * 256, 2 + rnd() * 3, 2); }
  g.fillStyle = 'rgba(80,90,100,0.7)'; for (const x of [120, 250, 380]) g.fillRect(x, 20, 3, 200); g.fillRect(0, 200, 512, 3); g.fillStyle = PAL.charcoal; for (const x of [140, 270, 400]) g.fillRect(x, 110, 30, 8); g.fillStyle = 'rgba(150,120,90,0.45)'; for (let i = 0; i < 60; i++) g.fillRect(rnd() * 512, 210 + rnd() * 46, 6 + rnd() * 20, 3 + rnd() * 6); });
function van(x, z, ry = 0) { const g = prop('white van', x, z, ry); mesh(box(2.0, 2.2, 5.4), new THREE.MeshStandardMaterial({ map: vanTex, roughness: 0.5, flatShading: true }), 0, 1.45, 0, g); mesh(box(1.9, 0.8, 0.06), M('#3A4B5C', { roughness: 0.2 }), 0, 1.9, 2.71, g);
  mesh(box(2.02, 0.25, 3.0), M(PAL.teal), 0, 1.2, -0.6, g); for (const [wx, wz] of [[-0.95, 1.7], [0.95, 1.7], [-0.95, -1.7], [0.95, -1.7]]) { const w = mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.3, 10), M(PAL.charcoal), wx, 0.38, wz, g); w.rotation.z = Math.PI / 2; } return g; }
function excavator(x, z, ry = 0) { const g = prop('excavator', x, z, ry); mesh(box(2.6, 0.8, 4.2), M(PAL.charcoal), 0, 0.4, 0, g); const top = new THREE.Group(); top.position.y = 0.9; g.add(top);
  mesh(box(2.6, 1.2, 3.0), M(PAL.golden), 0, 0.6, -0.3, top); mesh(box(1.1, 1.3, 1.2), M('#3A4B5C', { roughness: 0.2 }), -0.7, 1.6, 0.6, top);
  const arm = new THREE.Group(); arm.position.set(0.6, 1.0, 1.2); top.add(arm); const a1 = mesh(box(0.35, 0.35, 3.6), M(PAL.golden), 0, 0.9, 1.6, arm); a1.rotation.x = -0.5; const a2 = mesh(box(0.3, 0.3, 2.6), M(PAL.golden), 0, 1.2, 4.0, arm); a2.rotation.x = 0.9; mesh(box(0.9, 0.7, 0.7), M(PAL.charcoal), 0, 0.2, 4.7, arm);
  g.userData.top = top; return g; }
function dumpTruck(x, z, ry = 0) { const g = prop('dump truck', x, z, ry); mesh(box(2.4, 1.6, 2.2), M(PAL.brick), 0, 1.5, 2.6, g); mesh(box(2.5, 1.5, 4.4), M(PAL.warmgrey), 0, 1.75, -0.8, g); mesh(box(2.2, 0.4, 4.0), M(SAND), 0, 2.6, -0.8, g);
  for (const [wx, wz] of [[-1.1, 2.6], [1.1, 2.6], [-1.1, -0.4], [1.1, -0.4], [-1.1, -1.8], [1.1, -1.8]]) { const w = mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.4, 10), M(PAL.charcoal), wx, 0.5, wz, g); w.rotation.z = Math.PI / 2; } return g; }
function lightTower(x, z) { const g = prop('light tower', x, z); mesh(box(1.4, 1.0, 2.4), M(PAL.golden), 0, 0.7, 0, g); mesh(new THREE.CylinderGeometry(0.06, 0.08, 6, 6), M(PAL.charcoal), 0, 4, 0, g);
  for (const dx of [-0.5, 0.5]) mesh(box(0.5, 0.4, 0.2), M(PAL.offwhite, { emissive: C('#FFF1DC'), emissiveIntensity: 0.3 }), dx, 7, 0, g); return g; }
function generator(x, z, ry = 0) { const g = prop('generator', x, z, ry); mesh(box(1.4, 1.1, 2.4), M(PAL.leaf), 0, 0.75, 0, g); mesh(box(1.5, 0.15, 2.5), M(PAL.charcoal), 0, 0.12, 0, g); return g; }
function bowser(x, z, ry = 0) { const g = prop('water bowser', x, z, ry); const t = mesh(new THREE.CylinderGeometry(0.9, 0.9, 3.2, 12), M(PAL.teal), 0, 1.3, 0, g); t.rotation.x = Math.PI / 2;
  for (const dz of [-0.9, 0.9]) for (const dx of [-0.9, 0.9]) { const w = mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.25, 10), M(PAL.charcoal), dx, 0.38, dz, g); w.rotation.z = Math.PI / 2; } return g; }
function cone(x, z) { const g = prop('traffic cone', x, z); mesh(new THREE.ConeGeometry(0.18, 0.7, 8), M(PAL.amber), 0, 0.35, 0, g); mesh(box(0.4, 0.04, 0.4), M(PAL.charcoal), 0, 0.02, 0, g); return g; }
function hardhat(p, col = PAL.offwhite) { const u = p.userData, h = u.h / 6.5; mesh(new THREE.SphereGeometry(h * 0.58, 8, 5, 0, Math.PI * 2, 0, 1.45), M(col), 0, h * 0.12, 0, u.hd); mesh(new THREE.CylinderGeometry(h * 0.66, h * 0.66, h * 0.04, 10), M(col), 0, h * 0.12, h * 0.05, u.hd); }
function cow(x, z, ry = 0, col = '#3B2A20') { const g = prop('cow', x, z, ry); const b = mesh(box(0.7, 0.75, 1.6), M(col), 0, 1.0, 0, g); mesh(box(0.72, 0.3, 0.5), M(PAL.offwhite), 0, 1.15, 0.2, g);
  const hd = mesh(box(0.38, 0.42, 0.55), M(col), 0, 1.15, 1.0, g); mesh(box(0.3, 0.2, 0.15), M('#F1C9A5'), 0, 1.0, 1.28, g); for (const [lx, lz] of [[-0.25, 0.6], [0.25, 0.6], [-0.25, -0.6], [0.25, -0.6]]) mesh(box(0.14, 0.62, 0.14), M(col), lx, 0.31, lz, g);
  g.userData.head = hd; return g; }
let _conc; const concM = () => _conc ||= new THREE.MeshStandardMaterial({ flatShading: true, roughness: 0.9, map: (() => { const t = canvasTex(256, 128, (g) => { g.fillStyle = '#C9C3B8'; g.fillRect(0, 0, 256, 128); for (let y = 0; y < 128; y += 16) { g.fillStyle = `rgba(90,84,76,${0.25 + rnd() * 0.2})`; g.fillRect(0, y, 256, 2); }
  for (let i = 0; i < 30; i++) { g.fillStyle = 'rgba(110,100,86,0.3)'; g.fillRect(rnd() * 256, rnd() * 64, 3, 30 + rnd() * 50); } g.fillStyle = PAL.ink; g.fillRect(20, 14, 40, 22); g.fillStyle = PAL.offwhite; g.font = '700 16px Arial'; g.fillText(String(10 + Math.floor(rnd() * 80)), 24, 31); }); return t; })() });
function mound(x, z, ry = 0, s = 1, name = 'earth-covered magazine') { const g = prop(name, x, z, ry); g.scale.setScalar(s);
  const m = mesh(new THREE.CylinderGeometry(4.2, 4.2, 14, 12), M('#5F7F3E'), 0, 0, 0, g); m.rotation.x = Math.PI / 2; m.scale.set(1.1, 1, 0.9);
  mesh(box(9.6, 4.6, 0.7), concM(), 0, 2.3, 7.1, g); mesh(box(3.0, 2.6, 0.12), M(PAL.bluegrey, { metalness: 0.5, roughness: 0.5 }), 0, 1.3, 7.5, g); mesh(box(0.06, 2.6, 0.14), M(PAL.charcoal), 0, 1.3, 7.56, g);
  for (const sx of [-1, 1]) { const w = mesh(box(0.7, 3.4, 3.6), M('#BDB6AA'), sx * 5.0, 1.7, 8.6, g); w.rotation.y = sx * 0.35; }
  mesh(box(5, 0.08, 3.5), M('#B0A69A'), 0, 0.04, 9.2, g); mesh(new THREE.CylinderGeometry(0.2, 0.2, 1.4, 8), M(PAL.warmgrey), 0, 4.4, -2, g); return g; }
function mast(x, z) { const g = prop('lightning mast', x, z); mesh(new THREE.CylinderGeometry(0.06, 0.12, 12, 5), M('#9AA2AA', { metalness: 0.5 }), 0, 6, 0, g); return g; }
function hayBales(x, z, ry = 0) { const g = prop('round bales', x, z, ry); for (const dx of [-1, 0.6, 2.2]) { const b = mesh(new THREE.CylinderGeometry(0.8, 0.8, 1.2, 10), M('#D8B868'), dx, 0.8, 0, g); b.rotation.z = Math.PI / 2; } return g; }
function tractor(x, z, ry = 0) { const g = prop('tractor', x, z, ry); mesh(box(1.3, 1.1, 2.6), M(PAL.forest), 0, 1.2, 0, g); mesh(box(1.2, 1.2, 1.2), M('#3A4B5C', { roughness: 0.2 }), 0, 2.3, -0.6, g);
  for (const [wx, wz, r] of [[-0.85, -0.8, 0.8], [0.85, -0.8, 0.8], [-0.75, 1.0, 0.45], [0.75, 1.0, 0.45]]) { const w = mesh(new THREE.CylinderGeometry(r, r, 0.4, 12), M(PAL.charcoal), wx, r, wz, g); w.rotation.z = Math.PI / 2; } return g; }
function mailbox(x, z, ry = 0) { const g = prop('mailbox', x, z, ry); mesh(box(0.1, 1.1, 0.1), M(PAL.wood), 0, 0.55, 0, g); mesh(box(0.3, 0.3, 0.55), M(PAL.charcoal), 0, 1.2, 0, g); mesh(box(0.04, 0.2, 0.06), M(PAL.brick), 0.17, 1.35, -0.1, g); return g; }
function elevator(x, z, s = 1) { const g = prop('grain elevator', x, z); g.scale.setScalar(s); for (const dx of [-3, 0, 3]) mesh(new THREE.CylinderGeometry(1.5, 1.5, 18, 10), M('#D6D0C4'), dx, 9, 0, g); mesh(box(4, 6, 4), M('#C9C3B8'), 0, 21, 0, g); return g; }

// ---------------------------------------------------------------- shared moving systems
// crows: faceted birds flapping along a line
function crows(n, from, to, t0, dur, y0) { const flock = []; for (let i = 0; i < n; i++) { const g = new THREE.Group(); world.add(g); const bm = M('#22252B');
  mesh(box(0.12, 0.1, 0.36), bm, 0, 0, 0, g); const w = [-1, 1].map((s) => { const p = new THREE.Group(); g.add(p); const m = mesh(box(0.4, 0.02, 0.18), bm, s * 0.2, 0, 0, p); return p; }); flock.push({ g, w, o: V((rnd() - 0.5) * 4, (rnd() - 0.5) * 1.5, (rnd() - 0.5) * 4), ph: rnd() * 6 }); }
  atmo('crows'); return (t) => flock.forEach((b, i) => { const u = clamp((t - t0 - i * 0.12) / dur); b.g.position.lerpVectors(from, to, u).add(b.o); b.g.position.y += y0 * 0 + Math.sin(t * 2 + b.ph) * 0.2; b.g.lookAt(to.clone().add(b.o)); b.w.forEach((p, k) => (p.rotation.z = (k ? 1 : -1) * Math.sin(t * 14 + b.ph) * 0.6)); }); }
// mist: instanced faceted droplets drifting up from a set of nozzles
function mist(nozzles, n = 260, spread = 1.4, col = '#F6F1E7') { const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.09, 0), new THREE.MeshStandardMaterial({ color: C(col), transparent: true, opacity: 0.45, roughness: 1, depthWrite: false }), n); im.castShadow = false; world.add(im);
  const seeds = Array.from({ length: n }, () => [Math.floor(rnd() * nozzles.length), rnd(), rnd() * 6, rnd()]); const o = new THREE.Object3D(); atmo('mist');
  return (t) => { seeds.forEach(([k, ph, a, r], i) => { const u = (t * 0.35 + ph) % 1, [x, y, z] = nozzles[k]; o.position.set(x + Math.cos(a) * u * spread * (0.4 + r), y + u * 1.4 - u * u * 1.2, z + Math.sin(a) * u * spread * (0.4 + r)); o.scale.setScalar(0.6 + u * 2.4); o.updateMatrix(); im.setMatrixAt(i, o.matrix); }); im.instanceMatrix.needsUpdate = true; }; }
// dust motes floating in a light shaft
function motes(box3, n = 160) { const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.012, 0), E('#FFF1DC', 1.2), n); world.add(im); const s = Array.from({ length: n }, () => [rnd(), rnd(), rnd(), rnd() * 6]); const o = new THREE.Object3D(); atmo('dust in the light');
  return (t) => { s.forEach(([a, b, c, p], i) => { o.position.set(mix(box3[0], box3[3], a) + 0.1 * Math.sin(t * 0.7 + p), mix(box3[1], box3[4], (b + t * 0.02) % 1), mix(box3[2], box3[5], c) + 0.1 * Math.cos(t * 0.5 + p)); o.updateMatrix(); im.setMatrixAt(i, o.matrix); }); im.instanceMatrix.needsUpdate = true; }; }
// the blast plume: faceted puffs that grow, rise and drift south (+x on screen right)
function plume(x, z, s = 1, tBoom = 1.2) { const g = prop('blast plume', x, z); const puffs = []; for (let i = 0; i < 46; i++) { const m = mesh(blob(1, 1, 0.2), new THREE.MeshStandardMaterial({ color: C(i % 3 ? '#B9B4AC' : '#D9D2C5'), flatShading: true, roughness: 1, transparent: true, opacity: 0.95 }), 0, 0, 0, g); m.castShadow = false; puffs.push({ m, a: rnd() * 6, r: rnd(), h: rnd(), k: i / 46 }); }
  const flash = mesh(new THREE.IcosahedronGeometry(1, 1), E('#FFE2A8', 1.4), 0, 1, 0, g); flash.castShadow = false; atmo('blast plume');
  const upd = (t) => { const T = t - tBoom; const T2 = t - tBoom - 0.9; flash.visible = (T > 0 && T < 0.35) || (T2 > 0 && T2 < 0.3); flash.scale.setScalar(s * (3 + 10 * clamp(T > 0.35 ? T2 / 0.3 : T / 0.35)));
    puffs.forEach((p) => { const age = T - p.k * 0.6; p.m.visible = age > 0; if (age <= 0) return; const grow = 1 - Math.exp(-age * 1.3), hgt = (p.h * 0.5 + 0.5) * 34 * s * grow, rad = (2 + p.r * 6) * s * grow;
      p.m.position.set(Math.cos(p.a) * rad + age * 1.6 * s * (p.h + 0.3), hgt, Math.sin(p.a) * rad * 0.6); p.m.scale.setScalar(s * (2 + 5 * grow * (0.6 + p.h))); }); };
  g.userData.upd = upd; return g; }
function litter(at, n, d0, d1, col = '#C9A66B') { const im = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.025, 0.03, 1, 5), M(col), n); im.receiveShadow = true; world.add(im); const o = new THREE.Object3D();
  for (let i = 0; i < n; i++) { const d = mix(d0, d1, Math.sqrt(rnd())), [x, z] = at(d, (rnd() - 0.5) * 2.4); const up = rnd() < 0.15; o.position.set(x, up ? 0.12 : 0.03, z); o.rotation.set(up ? 0 : Math.PI / 2, rnd() * 6, up ? (rnd() - 0.5) * 0.4 : 0); o.scale.set(1, up ? 0.25 : 0.3 + rnd() * 0.5, 1); o.updateMatrix(); im.setMatrixAt(i, o.matrix);
    im.setColorAt(i, C(col).multiplyScalar(0.7 + rnd() * 0.45)); } }
function stubbleField(x, z, w, d) { const g = prop('corn stubble rows', x, z); const im = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.015, 0.02, 0.25, 4), M('#B89558'), 1); world.remove(im); return g; }

// ---------------------------------------------------------------- shots
// aim(cam, tgt) gives at(d, f): a ground point d metres from the camera along the view, f = -1..1 across the 9:16 width
const HW = Math.tan(D(29)) * 0.5625 * 0.85;  // half-width per metre at ~58 deg vertical FOV, kept inside the safe area
function aim(cam, tgt) { const u = V(tgt.x - cam.x, 0, tgt.z - cam.z).normalize(), r = V(-u.z, 0, u.x); return (d, f = 0) => [cam.x + u.x * d + r.x * f * HW * d, cam.z + u.z * d + r.z * f * HW * d]; }
const arc = (r, a0, a1, step = 10) => { const out = []; for (let a = a0; a0 < a1 ? a <= a1 : a >= a1; a += (a0 < a1 ? step : -step)) out.push([Math.cos(D(a)) * r, Math.sin(D(a)) * r]); return out; };
function clouds(n, cx, cz, spread, y) { for (let i = 0; i < n; i++) { const c = mesh(blob(1, 1, 0.25), M('#FFFFFF', { roughness: 1 }), cx + (rnd() - 0.5) * spread, y + rnd() * y * 0.3, cz + (rnd() - 0.5) * spread * 0.3); c.scale.set(18 + rnd() * 20, 5 + rnd() * 3, 9); c.castShadow = false; } }
function skyFill(at, camY, pitch, n, d0, d1, a0 = 2, a1 = 26) { for (let i = 0; i < n; i++) { const d = mix(d0, d1, rnd()), [x, z] = at(d, (rnd() - 0.5) * 2.6), a = D(pitch + mix(a0, a1, (i + rnd()) / n));
    const c = mesh(blob(1, 1, 0.3), M(rnd() < 0.3 ? '#E9EEF2' : '#FFFFFF', { roughness: 1 }), x, camY + d * Math.tan(a), z); c.scale.set(d * (0.06 + rnd() * 0.08), d * (0.018 + rnd() * 0.014), d * 0.05); c.castShadow = false; } }
function wideLight() { hemi.intensity = 1.05; fill.intensity = 0.28; sun.intensity = 3.0; renderer.toneMappingExposure = 1.0; }
// The studio template burns in the title bar and captions, so this page bakes no text cards (they collided with the
// title bar in the first assembly, 27 Nov). nocard() keeps each card's wording here for reference.
const nocard = () => {};
// gentle S-curve for the pale wides (SKILL.md M-14/M-27: shadows draw the shapes); k = share of the curve
function contrast(k) { composer.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null }, k: { value: k } }, vertexShader: 'varying vec2 vUv; void main(){vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: 'uniform sampler2D tDiffuse; uniform float k; varying vec2 vUv; void main(){ vec3 c=texture2D(tDiffuse,vUv).rgb; vec3 s=c*c*(3.0-2.0*c); float l=dot(c,vec3(0.2126,0.7152,0.0722)); vec3 g=mix(vec3(l),c,1.12); gl_FragColor=vec4(mix(c,mix(s,g,0.4),k),1.); }' })); }

export { HW,woodM,concM,aim,arc,bagMats,bareTree,barn,barrier,bowser,chainFence,clouds,cone,contrast,cow,crows,drum,drumPallet,drumTex,dumpTruck,elevator,evergreen,excavator,farmhouse,fence,generator,grainBin,grass,gravel,ground,hardhat,hayBales,lightTower,limePile,litter,mailbox,mast,mist,mister,motes,mound,nocard,pallet,pickup,plume,pole,ring,sign,silo,skyFill,stubble,stubbleField,texRows,tractor,van,vanTex,waterTower,wideLight, DRUM, LIME, SAND, CAMO };
// a sky backdrop with soft cirrus streaks and haze bands, so open sky reads as sky, not as an empty gradient (SKILL.md 3A)
function richSky(stops, streaks = 260, seedTint = '#FFFFFF') { const tex = canvasTex(512, 1024, (g) => { const gr = g.createLinearGradient(0, 0, 0, 1024); stops.forEach((c, k) => gr.addColorStop(k / (stops.length - 1), c)); g.fillStyle = gr; g.fillRect(0, 0, 512, 1024);
  for (let i = 0; i < streaks; i++) { const y = rnd() * 1024, x = rnd() * 512, w = 40 + rnd() * 160; g.strokeStyle = rnd() < 0.65 ? `rgba(255,255,255,${0.22 + rnd() * 0.3})` : `rgba(40,50,80,${0.1 + rnd() * 0.12})`; g.lineWidth = 1.5 + rnd() * 3.5; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + w * 0.3, y - 4 - rnd() * 6, x + w * 0.7, y + 4 + rnd() * 6, x + w, y - 2); g.stroke(); }
  for (let i = 0; i < 5000; i++) { g.fillStyle = rnd() < 0.6 ? `rgba(255,255,255,${0.1 + rnd() * 0.2})` : `rgba(40,50,80,${0.08 + rnd() * 0.1})`; g.fillRect(rnd() * 512, rnd() * 1024, 2 + rnd() * 3, 1 + rnd() * 2); } }); scene.background = tex; return tex; }
export { richSky };
