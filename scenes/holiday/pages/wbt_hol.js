// Shared helpers for the 15 Dec 2026 - 4 Jan 2027 On This Day Shorts (wbt_kit.js + wbt_common.js, SKILL.md v1.2).
import { THREE, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, sun, camera, M, E, mesh, box, blob, canvasTex, person, walker, standPose, prop, atmo } from './wbt_kit.js';

// fit the sun's shadow camera around a region (centre x,z, half-size, height) and aim the sun from a direction
export function shadowBox(cx, cz, half, dir = [-0.6, 1.0, 0.7], far = 600) { const d = V(...dir).normalize();
  sun.target.position.set(cx, 0, cz); sun.position.set(cx + d.x * far * 0.5, d.y * far * 0.5, cz + d.z * far * 0.5);
  Object.assign(sun.shadow.camera, { left: -half, right: half, top: half, bottom: -half, near: 1, far }); sun.shadow.camera.updateProjectionMatrix(); sun.target.updateMatrixWorld(); }

export const TOPS = ['#B65E48', PAL.teal, '#F2B53A', PAL.navy, '#F6F1E7', '#7DBA4E', '#E08A2E', '#6E8496', '#F4B38A', '#2F7A4A'];
export const pick = (a) => a[Math.floor(rnd() * a.length)];
// a random person in palette colours (o overrides)
export function folk(o = {}) { return person({ height: 1.58 + rnd() * 0.26, skin: pick(PAL.skin), hair: pick(PAL.hair), top: pick(TOPS), bottom: pick([PAL.charcoal, PAL.navy, '#8C847A', '#A8703F', '#3B2A20']), longHair: rnd() < 0.35, ...o }); }

// a crowd of walkers on straight lanes; lanes = [[x0,z0,x1,z1], ...]; returns an update fn. Tagged as one atmosphere system.
export function crowd(lanes, perLane = 3, name = 'people walking', o = {}) { const ups = []; atmo(name);
  lanes.forEach((l, li) => { for (let k = 0; k < perLane; k++) { const p = folk(o); const rev = (k + li) % 2; const path = rev ? [[l[2], l[3]], [l[0], l[1]]] : [[l[0], l[1]], [l[2], l[3]]];
    const len = Math.hypot(l[2] - l[0], l[3] - l[1]); const v = p.userData.step * p.userData.cadence; const t0 = -(k / perLane) * (len / v) - rnd() * 2; ups.push(walker(p, path, t0)); } });
  return (t) => ups.forEach((f) => f(t)); }

// standing idlers with small head turns
export function idlers(spots, o = {}) { const ps = spots.map(([x, z, ry]) => { const p = folk(o); p.position.set(x, 0, z); p.rotation.y = ry ?? rnd() * 6.28; return p; });
  return { ps, upd: (t) => ps.forEach((p, k) => { standPose(p, t + k); p.userData.hd.rotation.y = 0.35 * Math.sin(t * 0.6 + k * 1.7); }) }; }

export function umbrellaPine(x, z, s = 1) { const g = prop('umbrella pine', x, z, rnd() * 6); g.scale.setScalar(s * (0.88 + rnd() * 0.24));
  const tr = mesh(new THREE.CylinderGeometry(0.25, 0.4, 9, 6), M('#6B4A2E'), 0, 4.5, 0, g); tr.rotation.z = (rnd() - 0.5) * 0.15;
  const c = mesh(blob(4.2, 1, 0.2), M(pick(['#2F7A4A', '#3B6B45', '#4F7F45'])), 0, 9.6, 0, g); c.scale.set(1.25, 0.42, 1.25); return g; }
export function cypress(x, z, s = 1) { const g = prop('cypress', x, z); g.scale.setScalar(s * (0.9 + rnd() * 0.2)); mesh(new THREE.ConeGeometry(1.1, 9, 7), M('#2F5A3E'), 0, 5, 0, g); mesh(new THREE.CylinderGeometry(0.15, 0.2, 1, 5), M('#5E4A3A'), 0, 0.5, 0, g); return g; }
export function leafyTree(x, z, s = 1, col) { const g = prop('tree', x, z, rnd() * 6); g.scale.setScalar(s * (0.88 + rnd() * 0.24)); mesh(new THREE.CylinderGeometry(0.2, 0.3, 3, 6), M('#5E4A3A'), 0, 1.5, 0, g);
  const c = mesh(blob(2.2, 1, 0.25), M(col || pick(['#7DBA4E', '#2F7A4A', '#5E9A4A'])), 0, 4.2, 0, g); c.scale.y = 0.9; return g; }

// souvenir / market stall with a striped awning
export function stall(x, z, ry = 0, col = PAL.brick, name = 'souvenir stall') { const g = prop(name, x, z, ry); mesh(box(2.4, 0.95, 1.1), woodish(), 0, 0.48, 0, g);
  const aw = new THREE.MeshStandardMaterial({ flatShading: true, roughness: 0.8, map: canvasTex(128, 32, (c) => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? '#F6F1E7' : col; c.fillRect(i * 16, 0, 16, 32); } }) });
  const a = mesh(box(2.7, 0.06, 1.5), aw, 0, 2.25, 0.15, g); a.rotation.x = 0.18; for (const [dx, dz] of [[-1.2, -0.5], [1.2, -0.5], [-1.2, 0.6], [1.2, 0.6]]) mesh(box(0.06, 2.2, 0.06), M(PAL.charcoal), dx, 1.1, dz, g);
  for (let i = 0; i < 6; i++) mesh(box(0.18 + rnd() * 0.15, 0.12 + rnd() * 0.25, 0.18), M(pick(['#F3E6C8', '#7EC4EA', '#F2B53A', '#B65E48', '#F6F1E7'])), -0.9 + i * 0.36, 1.05, 0.2, g); return g; }
const woodish = () => M('#A8703F', { roughness: 0.85 });

// distant town: a ring or arc of terracotta roofs and walls beyond radius r0..r1
export function townArc(cx, cz, r0, r1, a0, a1, n, name = 'town roofs') { for (let i = 0; i < n; i++) { const a = D(mix(a0, a1, rnd())), r = mix(r0, r1, rnd()); const x = cx + Math.cos(a) * r, z = cz + Math.sin(a) * r;
  const g = prop(name, x, z, -a + (rnd() - 0.5) * 0.4); const w = 8 + rnd() * 10, h = 7 + rnd() * 9, d = 8 + rnd() * 8;
  mesh(box(w, h, d), M(pick(['#F3E6C8', '#D8B58A', '#E8D2A8', '#F4B38A', '#E9DCC0'])), 0, h / 2, 0, g);
  const roof = mesh(new THREE.CylinderGeometry(0.01, w * 0.74, 3, 4, 1), M(pick(['#B65E48', '#A9553F', '#C46A4C'])), 0, h + 1.5, 0, g); roof.rotation.y = Math.PI / 4; roof.scale.z = d / w;
  for (let k = 0; k < 3; k++) mesh(box(1.0, 1.4, 0.1), M('#5E5A57'), -w / 3 + k * w / 3, h * 0.6, d / 2 + 0.05, g); } }
export function hills(cx, cz, r, n, col = ['#7F9A6A', '#8FA87A', '#9DB08A'], name = 'hills') { for (let i = 0; i < n; i++) { const a = D(rnd() * 360); const g = prop(name, cx + Math.cos(a) * r * (1 + rnd() * 0.3), cz + Math.sin(a) * r * (1 + rnd() * 0.3));
  const m = mesh(blob(r * 0.25, 1, 0.3), M(pick(col)), 0, -r * 0.12, 0, g); m.scale.set(1.6, 0.42 + rnd() * 0.15, 1); m.castShadow = false; } }
// flag on a pole, flapping (one atmosphere system per call name)
export function flag(x, z, y0 = 0, h = 6, cols = ['#2F7A4A', '#F6F1E7', '#B65E48'], name = 'flag') { const g = prop(name, x, z, 0, y0); mesh(new THREE.CylinderGeometry(0.05, 0.06, h, 6), M('#C9C3B8'), 0, h / 2, 0, g);
  const cloth = new THREE.Group(); cloth.position.y = h - 0.6; g.add(cloth); const strips = cols.map((c, k) => mesh(box(0.5, 0.9, 0.02), M(c, { side: THREE.DoubleSide }), 0.25 + k * 0.5, 0, 0, cloth)); atmo('flags moving');
  return (t) => strips.forEach((s, k) => { s.rotation.y = 0.25 * Math.sin(t * 4 + k * 0.9); s.position.z = 0.12 * k * Math.sin(t * 4 + k); }); }
// small flock of pigeons pecking and hopping on the ground
export function pigeons(spots, name = 'pigeons') { const birds = spots.map(([x, z]) => { const g = prop('pigeon', x, z, rnd() * 6); const b = mesh(new THREE.IcosahedronGeometry(0.11, 0), M('#9AA0AA'), 0, 0.13, 0, g); b.scale.set(0.8, 0.85, 1.4); mesh(box(0.1, 0.03, 0.16), M('#6E7480'), 0, 0.15, -0.17, g); for (const s of [-1, 1]) mesh(box(0.012, 0.07, 0.012), M('#C46A4C'), s * 0.04, 0.035, 0, g); const hd = mesh(new THREE.IcosahedronGeometry(0.055, 0), M('#5E7A80'), 0, 0.22, 0.14, g); g.userData.hd = hd; g.userData.ph = rnd() * 6; return g; }); atmo(name);
  return (t) => birds.forEach((b) => { const p = b.userData.ph; b.userData.hd.position.y = 0.22 - 0.07 * Math.max(0, Math.sin(t * 5 + p)); b.position.y = 0.05 * Math.max(0, Math.sin(t * 1.3 + p * 2)) ** 8; b.rotation.y = p + 0.4 * Math.sin(t * 0.5 + p); }); }
// puffy white cumulus clusters in the view cone (at = aim()), lit softly so they never read as rocks
const cloudM = new THREE.MeshStandardMaterial({ color: C('#F4F7FA'), emissive: C('#B9CCE0'), emissiveIntensity: 0.25, roughness: 1, flatShading: true, fog: false });
export function puffs(at, camY, pitch, n, d0, d1, a0 = 4, a1 = 30) { for (let i = 0; i < n; i++) { const d = mix(d0, d1, rnd()), [x, z] = at(d, (rnd() - 0.5) * 2.8), a = D(pitch + mix(a0, a1, (i + rnd()) / n));
  const g = new THREE.Group(); g.position.set(x, camY + d * Math.tan(a), z); world.add(g); const s = d * (0.03 + rnd() * 0.03);
  for (let k = 0; k < 5; k++) { const m = mesh(blob(1, 1, 0.18), cloudM, (k - 2) * s * 0.9 + (rnd() - 0.5) * s, (k === 2 ? 0.5 : 0) * s + rnd() * s * 0.3, (rnd() - 0.5) * s, g); m.scale.setScalar(s * (0.8 + (2 - Math.abs(k - 2)) * 0.35)); m.scale.y *= 0.7; m.castShadow = m.receiveShadow = false; } } }
// colour grade: saturation boost (k = 1.0 leaves the frame unchanged); used where pale stone and white cloud fill the frame
import { composer } from './wbt_kit.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
export function vibrance(k = 1.15) { composer.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null }, k: { value: k } }, vertexShader: 'varying vec2 vUv; void main(){vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: 'uniform sampler2D tDiffuse; uniform float k; varying vec2 vUv; void main(){ vec3 c=texture2D(tDiffuse,vUv).rgb; float l=dot(c,vec3(0.2126,0.7152,0.0722)); gl_FragColor=vec4(clamp(mix(vec3(l),c,k),0.0,1.0),1.); }' })); }
