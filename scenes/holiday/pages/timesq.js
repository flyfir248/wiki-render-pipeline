// Times Square Ball: "The Ball That Was Meant for Sailors". On This Day Short for 31 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the square, tower, harbour, workshop, ball, billboards and people are stylised; no real firm, brand or person is shown.
// Facts (Wikipedia "Times Square Ball" and "Time ball", read 7 Dec 2026): Times Square's first New Year's Eve party was a rooftop fireworks show on
//   31 Dec 1904 at One Times Square, the newspaper's new headquarters; the city later banned launching fireworks over the crowd; the paper's chief
//   electrician suggested a time ball, inspired by one on the Western Union Telegraph Building; the first ball dropped on 31 Dec 1907 to welcome 1908,
//   built by a metalworking firm headed by Jacob Starr: 5 ft wide, iron and wood, 100 incandescent bulbs, 700 lb, on a 70 ft flagpole, starting
//   to drop ten seconds before midnight; time balls (first at Portsmouth 1829, Greenwich 1833, still dropped daily at 1 pm) let ships' navigators set
//   their marine chronometers; the drop was suspended for 1942-43 and 1943-44 because of wartime lighting rules, with a moment of silence and
//   church bells from sound trucks instead; the current ball is 12.5 ft wide, over 12,300 lb, with 5,280 crystal panels; the drop begins at 11:59 pm.
// Colour meaning: warm bulb gold = the ball; cool night blue = the crowd waiting; brass = the sailors' time ball; rainbow crystal = today.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// T01 hook, MEDIUM (+10 deg up, 50 deg FOV, slow push). Location: Times Square at midnight, 31 Dec 1907, light snow.
//   Foreground: hats and shoulders of the crowd, a lamp post. Hero: the glowing ball on the flagpole atop the narrow tower. Midground: the crowd,
//   a streetcar, a horse cab, buildings with lit windows, signs. Background: taller buildings, the night sky. Atmosphere: snow falling, the ball dropping, crowd cheering.
// T02 fireworks, MEDIUM (+12 deg up, 50 deg FOV, slow push). Location: the same square, 31 Dec 1904.
//   Foreground: a lamp post, people with raised hats. Hero: fireworks bursting over the tower roof. Midground: the crowd, a policeman, the tower,
//   buildings, a streetcar. Background: far buildings, the sky. Atmosphere: fireworks bursting, smoke drifting, crowd moving.
// T03 the sailors' clock, WIDE (+6 deg, 52 deg FOV, slow push). Location: a 19th-century harbour at midday.
//   Foreground: a ship's rail, an officer holding a chronometer box. Hero: the time ball on its mast on the harbour office roof. Midground: sailing
//   ships, a steamer, the quay, warehouses, cranes. Background: hills, a town, the sky. Atmosphere: the ball dropping, gulls, waves, flags stirring.
// T04 the first ball, CLOSE (+4 deg, 42 deg FOV, slow push). Location: a metalworking shop in 1907.
//   Foreground: none. Hero: the iron and wood ball studded with bulbs on a stand. Midground: a metalworker screwing in a bulb, a workbench with tools,
//   crates of bulbs, an anvil. Background: a brick wall with a window, shelves. Atmosphere: bulbs lighting one by one, dust in the light.
// T05 wartime, MEDIUM (+8 deg up, 50 deg FOV, slow push). Location: the dimmed square, New Year's Eve 1942.
//   Foreground: a lamp post, a soldier's shoulder. Hero: a sound truck with church bells on loudspeakers. Midground: the silent crowd, servicemen,
//   dark signs, a streetcar. Background: the dark tower with the unlit pole, buildings. Atmosphere: hats coming off, breath, snow.
// T06 payoff, WIDE (+12 deg up, 52 deg FOV, slow push). Location: Times Square today, seconds before midnight.
//   Foreground: confetti, raised phones. Hero: the giant crystal ball descending. Midground: the crowd, billboards, police barriers, the tower with screens.
//   Background: skyscrapers with screens, the sky. Atmosphere: confetti falling, the ball sparkling, screens changing.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, walkPose, sitPose, prop, run, hero, atmo, bloom } from './wbt_kit.js';
import { aim, contrast, richSky, wideLight, ground, texRows, bareTree } from './wbt_common.js';
import { folk, crowd, idlers, pick, vibrance, shadowBox, townArc, leafyTree, hills } from './wbt_hol.js';
import { tex, planks, paneled, wallpaper, room, indoorLight, windowOpen, holedWall, table, chair, portrait, papers, bottleRow, dust, terrace, lampDesk } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { T01: 'medium', T02: 'medium', T03: 'wide', T04: 'close', T05: 'medium', T06: 'wide' }[S] || 'medium';
let update = () => {};
const sweep = [];
camera.near = 0.05; camera.far = 4000; camera.updateProjectionMatrix();
function line(a, b, r = 0.03, mat = M('#4A3A2A'), parent) { const d = b.clone().sub(a); const m = mesh(new THREE.CylinderGeometry(r, r, d.length(), 5), mat, 0, 0, 0, parent);
  m.position.copy(a).add(b).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); m.castShadow = false; return m; }
function evening() { richSky(['#1E2E5E', '#33508A', '#5E70A8', '#B890A0'], 140);
  scene.fog = new THREE.Fog(C('#4A5A88'), 60, 600); hemi.intensity = 1.7; hemi.color.set('#C8D4F0'); hemi.groundColor.set('#6E6478'); sun.intensity = 1.6; sun.color.set('#BFD0F0'); sun.position.set(20, 30, 12); fill.intensity = 0.9; fill.color.set('#FFD9A8'); fill.position.set(0, 6, 20); renderer.toneMappingExposure = 1.45; contrast(0.6); }
const cobbleT = (base = '#8C847A', rep = 40) => { const t = canvasTex(512, 512, (c) => { c.fillStyle = '#5E5A58'; c.fillRect(0, 0, 512, 512); for (let y = 0; y < 512; y += 24) for (let x = (y / 24) % 2 ? 12 : 0; x < 512; x += 24) { { const v = rnd(); c.fillStyle = `rgba(${130 + v * 60},${110 + v * 50},${90 + v * 40},1)`; } c.fillRect(x + 2, y + 2, 20, 20); c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(x + 3, y + 3, 10, 5); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); return t; };
function gaslamp(x, z, name = 'gas lamp') { const g = prop(name, x, z); mesh(new THREE.CylinderGeometry(0.06, 0.1, 3.4, 6), M('#2E3E3A'), 0, 1.7, 0, g); mesh(box(0.4, 0.5, 0.4), M('#2E3E3A'), 0, 3.6, 0, g); const gl = mesh(box(0.3, 0.4, 0.3), E('#FFD9A0', 1.6), 0, 3.6, 0, g); gl.castShadow = false; const L = new THREE.PointLight(C('#FFC880'), 6, 10, 1.6); L.position.y = 3.4; g.add(L); return g; }
function shop(x, z, ry, col, name = 'shop front', w = 6) { const g = prop(name, x, z, ry); const br = texRows(col, 'rgba(60,40,30,0.35)', 22, 2); mesh(box(w, 8, 5), new THREE.MeshStandardMaterial({ map: br }), 0, 4, 0, g); mesh(box(w * 0.8, 2.2, 0.1), E('#FFD9A0', 0.9), 0, 1.6, 2.52, g); mesh(box(w * 0.85, 0.5, 0.15), M(['#2E5E4E', PAL.navy, '#6B3A2E'][Math.floor(rnd() * 3)]), 0, 3.0, 2.55, g);
  for (const s of [-1, 1]) mesh(box(1.0, 1.4, 0.1), E('#FFE2B0', 0.5), s * w * 0.25, 5.6, 2.52, g); mesh(box(w + 0.3, 0.3, 5.3), M('#5E5A58'), 0, 8.1, 0, g); for (let k = 0; k < 2; k++) mesh(box(0.6, 1.4, 0.6), M(PAL.brick), -w / 3 + k * w * 0.6, 8.9, -1, g); return g; }
function folk1901(o = {}) { const woman = rnd() < 0.4; return person({ height: woman ? 1.6 : 1.74, skin: PAL.skin[Math.floor(rnd() * 4)], hair: PAL.hair[1 + Math.floor(rnd() * 4)], top: [PAL.navy, '#6B3A2E', '#2E5E4E', '#5E4A3A', '#6B3A7A'][Math.floor(rnd() * 5)], bottom: woman ? ['#2E4566', '#6B3A7A', '#5E5A58'][Math.floor(rnd() * 3)] : PAL.charcoal, longHair: woman, bun: woman, hat: woman ? undefined : 'fedora', hatCol: '#33363B', collar: PAL.offwhite, ...o }); }
function horseCab(x, z, ry = 0) { const g = prop('horse cab', x, z, ry); mesh(box(1.5, 1.6, 2.0), M('#2E3E3A'), 0, 1.6, -0.6, g); mesh(box(1.5, 0.12, 2.6), M('#5E3E22'), 0, 0.8, -0.4, g); for (const s of [-1, 1]) { const w = mesh(new THREE.TorusGeometry(0.6, 0.05, 4, 14), M('#5E3E22'), s * 0.8, 0.6, -0.8, g); w.rotation.y = Math.PI / 2; }
  const horse = new THREE.Group(); horse.position.set(0, 0, 2.0); g.add(horse); mesh(box(0.6, 0.8, 2.0), M('#6B4A2E'), 0, 1.5, 0, horse); mesh(box(0.35, 0.8, 0.5), M('#6B4A2E'), 0, 2.1, 1.1, horse).rotation.x = -0.5; const legs = []; for (const [lx, lz] of [[-0.2, 0.8], [0.2, 0.8], [-0.2, -0.8], [0.2, -0.8]]) { const l = new THREE.Group(); l.position.set(lx, 1.1, lz); horse.add(l); mesh(box(0.13, 1.1, 0.13), M('#5E3E22'), 0, -0.55, 0, l); legs.push(l); } g.userData.legs = legs; return g; }
function facade(name, x0, x1, z, h, face = 1, col = '#D8C8A8', lit = 0.5) { const w = x1 - x0; const g = prop(name, (x0 + x1) / 2, z, face > 0 ? 0 : Math.PI); const fl = Math.floor(h / 3.6), nx = Math.max(2, Math.round(w / 3.2));
  const t = canvasTex(1024, 512, (c) => { c.fillStyle = col; c.fillRect(0, 0, 1024, 512); c.fillStyle = 'rgba(90,70,50,0.3)'; for (let y = 0; y < 512; y += 7) c.fillRect(0, y, 1024, 1); for (let y = 0; y < 512; y += 14) for (let x = (y / 14) % 2 ? 0 : 10; x < 1024; x += 20) c.fillRect(x, y, 1, 7);
    for (let i = 0; i < 2000; i++) { c.fillStyle = pick(['rgba(255,255,255,0.15)', 'rgba(60,50,40,0.15)']); c.fillRect(rnd() * 1024, rnd() * 512, 3, 2); }
    const cw = 1024 / nx, rh = 512 / fl; for (let r = 0; r < fl; r++) { const ly = 512 - (r + 1) * rh; c.fillStyle = 'rgba(70,55,40,0.5)'; c.fillRect(0, ly + rh - 4, 1024, 4); c.fillStyle = 'rgba(255,250,240,0.5)'; c.fillRect(0, ly + rh - 8, 1024, 3);
      for (let q = 0; q < nx; q++) { const lx = q * cw + cw * 0.25, ww = cw * 0.5, wh = rh * (r === 0 ? 0.75 : 0.6), wy = ly + rh * (r === 0 ? 0.2 : 0.22);
        c.fillStyle = r === 0 ? (rnd() < 0.8 ? '#FFD9A0' : '#6A5A4A') : (rnd() < lit ? '#FFE2B0' : '#5A6A80'); c.fillRect(lx, wy, ww, wh); c.fillStyle = 'rgba(60,50,40,0.7)'; c.fillRect(lx + ww / 2 - 1, wy, 2, wh); c.fillRect(lx, wy + wh / 2, ww, 2);
        c.fillStyle = '#F6F1E7'; c.fillRect(lx - 4, wy - 8, ww + 8, 6); c.fillRect(lx - 3, wy + wh, ww + 6, 4); if (r === 1 || r === fl - 1) { c.fillStyle = '#2E3036'; c.fillRect(lx - 6, wy + wh + 4, ww + 12, 3); for (let b = lx - 6; b < lx + ww + 6; b += 5) c.fillRect(b, wy + wh - 10, 1.5, 14); }
        c.fillStyle = 'rgba(70,55,40,0.25)'; c.fillRect(q * cw, ly, 6, rh); } } });
  mesh(box(w, h, 10), [new THREE.MeshStandardMaterial({ color: C(col) }), new THREE.MeshStandardMaterial({ color: C(col) }), M('#5E6A78'), M(col), new THREE.MeshStandardMaterial({ map: t }), new THREE.MeshStandardMaterial({ color: C(col) })], 0, h / 2, -5 * face, g);
  mesh(box(w + 0.4, 1.6, 10.4), M('#5E6A78'), 0, h + 0.8, -5 * face, g); mesh(box(w + 0.3, 0.4, 0.5), M('#F1EEE6'), 0, h - 0.2, 0.2 * face, g); for (let k = 0; k < Math.floor(w / 6); k++) mesh(box(0.8, 1.6, 0.8), M('#8C5A44'), -w / 2 + 3 + k * 6, h + 2.2, -6 * face, g); return g; }

// ---------------------------------------------------------------- shared helpers
function bldg(name, x, z, ry, w, h, col, lit = 0.5) { const b = facade(name, -w / 2, w / 2, 0, h, 1, col, lit); b.position.set(x, 0, z); b.rotation.y = ry; return b; }
function sign(parent, text, x, y, z, w, h, bg, fg, ry = 0, emis = true) { const t = canvasTex(256, Math.round(256 * h / w), (c, W, H) => { c.fillStyle = bg; c.fillRect(0, 0, W, H); c.strokeStyle = fg; c.lineWidth = 4; c.strokeRect(4, 4, W - 8, H - 8); c.fillStyle = fg; c.font = `bold ${Math.round(H * 0.55)}px serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(text, W / 2, H / 2 + 2); });
  const m = mesh(new THREE.PlaneGeometry(w, h), emis ? new THREE.MeshBasicMaterial({ map: t, toneMapped: false }) : new THREE.MeshStandardMaterial({ map: t }), x, y, z, parent); m.rotation.y = ry; m.castShadow = false; return m; }
// the 1907 ball: iron bands, wooden frame, 100 bulbs; on returns the bulbs material so a shot can switch it
function ball1907(parent, r = 1.2, lit = true) { const g = new THREE.Group(); parent.add(g); mesh(new THREE.SphereGeometry(r * 0.96, 16, 12), M(lit ? '#7A6048' : '#3A2E26'), 0, 0, 0, g);
  for (let k = 0; k < 4; k++) { const b = mesh(new THREE.TorusGeometry(r, r * 0.03, 5, 28), M('#5E5A58', { metalness: 0.5 }), 0, 0, 0, g); b.rotation.y = k * Math.PI / 4; } const eq = mesh(new THREE.TorusGeometry(r, r * 0.03, 5, 28), M('#5E5A58', { metalness: 0.5 }), 0, 0, 0, g); eq.rotation.x = Math.PI / 2;
  const bm = lit ? E('#FFE2A0', 1.25) : M('#E8E0C8'); const im = new THREE.InstancedMesh(new THREE.SphereGeometry(r * 0.06, 6, 4), bm, 100); const d = new THREE.Object3D(); for (let i = 0; i < 100; i++) { const yy = 1 - 2 * (i + 0.5) / 100, rr = Math.sqrt(1 - yy * yy), a = i * 2.39996; d.position.set(Math.cos(a) * rr * r, yy * r, Math.sin(a) * rr * r); d.updateMatrix(); im.setMatrixAt(i, d.matrix); } im.castShadow = false; g.add(im); g.userData.bulbs = im; return g; }
function snow(n, cx, cz, r, h, name = 'snow falling') { const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.04, 0), E('#F6F8FA', 1.0), n); im.castShadow = false; world.add(im); const s = Array.from({ length: n }, () => [cx + (rnd() - 0.5) * r * 2, cz + (rnd() - 0.5) * r * 2, rnd() * h, rnd() * 6]); const d = new THREE.Object3D(); atmo(name);
  sweep.push((t) => s.forEach(([x, z, y0, ph], i) => { d.position.set(x + 0.3 * Math.sin(t + ph), h - ((y0 + t * 0.8) % h), z); d.updateMatrix(); im.setMatrixAt(i, d.matrix); im.instanceMatrix.needsUpdate = true; })); return im; }
function streetcar(name, x, z, ry, col = '#B8312F') { const g = prop(name, x, z, ry); mesh(box(2.6, 2.4, 10), M(col), 0, 1.8, 0, g); mesh(box(2.7, 0.5, 10.2), M('#F2D98A'), 0, 0.5, 0, g); mesh(box(2.4, 0.3, 9.6), M('#5E5A58'), 0, 3.15, 0, g);
  for (let k = 0; k < 7; k++) for (const s of [-1, 1]) mesh(box(0.05, 0.9, 0.9), E('#FFD9A0', 0.8), s * 1.31, 2.2, -4 + k * 1.33, g); line(V(0, 3.3, 2), V(0, 5.2, 4.5), 0.03, M('#2E3036'), g); sign(g, 'BROADWAY', 0, 2.9, 5.02, 1.8, 0.35, '#2E3036', '#F2D98A'); return g; }
function hatCrowd(spots, o = {}) { return spots.map(([x, z, ry]) => { const p = folk1901(o); p.position.set(x, 0, z); p.rotation.y = ry; return p; }); }
function cheer(ps, t, amt = 1) { ps.forEach((p, k) => { standPose(p, t + k); const up = amt * sm(0, 0.4, Math.sin(t * 2.2 + k * 1.7) * 0.5 + 0.5); p.userData.arms[k % 2].rotation.x = -2.6 * up; p.userData.hd.rotation.x = -0.35; }); }
// the square: the narrow tower straight ahead with buildings on both sides; returns the tower roof group
function square(o = {}) { ground(cobbleT('#7A746C', 70), 600, 600, 0, 0, 0);
  const tw = bldg('the narrow tower', 0, -40, 0, 12, 30, o.towerCol || '#E2D6C2', o.lit ?? 0.6); const roof = new THREE.Group(); roof.position.set(0, 31.6, -45); world.add(roof);
  { const g = prop('flagpole on the roof', 0, -45, 0, 31.6); line(V(0, 0, 0), V(0, 13, 0), 0.12, M('#5E5A58', { metalness: 0.4 }), g); mesh(box(2.2, 1.2, 2.2), M('#8A8E96'), 0, 0.6, 0, g); }
  for (const [x, z, w, h, col] of [[-19, -44, 14, 22, '#C8B8A0'], [19, -44, 14, 24, '#B8A890'], [-36, -60, 20, 34, '#A8987E'], [36, -60, 20, 30, '#C8B8A0']]) bldg('building beyond the tower', x, z, 0, w, h, col, o.lit ?? 0.55);
  for (let k = 0; k < 5; k++) { bldg('building on the west side', -16, -30 + k * 14, Math.PI / 2, 13, 14 + (k % 3) * 4, pick(['#C8B8A0', '#B89880', '#D8C8A8', '#A88A70']), o.lit ?? 0.55); bldg('building on the east side', 16, -30 + k * 14, -Math.PI / 2, 13, 13 + ((k + 1) % 3) * 4, pick(['#C8B8A0', '#B89880', '#D8C8A8', '#A88A70']), o.lit ?? 0.55); }
  for (const [x, y, z, ry, txt, bg, fg] of (o.signs || [])) { const g = prop('lit sign', x, z, ry, y); sign(g, txt, 0, 0, 0, 5, 1.2, bg, fg); }
  for (let k = 0; k < 14; k++) { const g = prop('far tower', -160 + k * 25, -180 - rnd() * 60, 0); mesh(box(18, 40 + rnd() * 50, 18), new THREE.MeshStandardMaterial({ map: texRows(pick(['#8A8C9A', '#9A8C80', '#7A8090']), 'rgba(255,220,150,0.5)', 30, 2) }), 0, 30, 0, g); }
  return { tw, roof }; }

// ---------------------------------------------------------------- T01: the first drop, 1907
if (S === 'T01') {
  evening(); scene.fog = new THREE.Fog(C('#3A4A78'), 80, 600); renderer.toneMappingExposure = 1.55; vibrance(1.3); bloom.strength = 0.3; shadowBox(0, -15, 40, [0.3, 1.0, 0.6]);
  const { roof } = square({ signs: [[-9.4, 6, -20, Math.PI / 2, 'OYSTERS', '#2E3036', '#FFD27A'], [9.4, 7, -14, -Math.PI / 2, 'THEATRE', '#6B1E1E', '#FFE2A0'], [-9.4, 9, -6, Math.PI / 2, 'HOTEL', '#1E2E4E', '#FFE2A0'], [9.4, 5, -26, -Math.PI / 2, 'CIGARS', '#2E3036', '#FFB86A']] });
  const B = new THREE.Group(); B.position.set(0, 44.6, -45); world.add(B); ball1907(B, 1.6); const H = prop('the glowing ball on the flagpole', 0, -45, 0, 0); H.add(B); B.position.set(0, 44.6, 0); hero(H);
  { const g = prop('the year in lights', 0, -39.9, 0, 30.5); const yr = sign(g, '1908', 0, 0, 0, 6, 1.8, '#1E1A18', '#FFE2A0'); yr.visible = false; g.userData.yr = yr; H.userData.yr = yr; }
  const ps = hatCrowd(Array.from({ length: 110 }, (_, i) => [(rnd() - 0.5) * 18, 12 - Math.pow(rnd(), 0.6) * 42, Math.PI + (rnd() - 0.5) * 0.6])); atmo('the crowd cheering');
  const near = hatCrowd([[-1.0, 17.0, Math.PI], [1.0, 17.4, Math.PI + 0.2], [2.2, 16.2, Math.PI - 0.1]]);
  gaslamp(-2.8, 18.6, 'lamp post'); gaslamp(-7, 2, 'second lamp post'); gaslamp(7, -8, 'third lamp post'); streetcar('streetcar', 6.5, -20, 0.15); horseCab(-6, -8, 0.4); snow(700, 0, -6, 22, 26);
  update = (t, u, e) => { sweep.forEach((f) => f(t)); cheer(ps, t, sm(4.5, 5.5, t)); near.forEach((p, k) => { standPose(p, t + k); p.userData.hd.rotation.x = -0.5; }); cheer(near, t, sm(4.5, 5.5, t));
    B.position.y = 44.6 - 12 * sm(1.5, 5.0, t); H.userData.yr.visible = t > 5.0;
    camera.position.set(mix(1.0, 0.7, e), 1.9, mix(21, 19.5, e)); camera.lookAt(0, 17, -42); camera.fov = 50; camera.updateProjectionMatrix(); };
}

// fireworks: bursts of coloured points that expand and fall
function fireworks(n, cx, cy, cz, r, name = 'fireworks bursting') { const bursts = []; for (let b = 0; b < n; b++) { const geo = new THREE.BufferGeometry(); const N = 90; const dirs = []; for (let i = 0; i < N; i++) { const v = V(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize(); dirs.push(v); }
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3), 3)); const col = pick(['#FFD27A', '#FF6A5A', '#7AD0FF', '#B8FF8A', '#FF9AE0', '#FFFFFF']); const pts = new THREE.Points(geo, new THREE.PointsMaterial({ color: C(col).multiplyScalar(1.6), size: 0.7, transparent: true, toneMapped: false, depthWrite: false })); world.add(pts);
    bursts.push({ pts, geo, dirs, c: V(cx + (rnd() - 0.5) * r * 2, cy + rnd() * r, cz + (rnd() - 0.5) * r), t0: b * (7 / n) + rnd() * 0.4 }); } atmo(name);
  sweep.push((t) => bursts.forEach((b) => { const u = ((t - b.t0) % 2.4 + 2.4) % 2.4, k = 1 - Math.exp(-u * 2.2); const a = b.geo.attributes.position; b.dirs.forEach((d, i) => a.setXYZ(i, b.c.x + d.x * 9 * k, b.c.y + d.y * 9 * k - 1.6 * u * u, b.c.z + d.z * 9 * k)); a.needsUpdate = true; b.pts.material.opacity = clamp(1.4 - u * 0.65); })); return bursts; }
function smoke(n, cx, cy, cz, r) { const g = prop('smoke drifting', cx, cz, 0, cy); for (let i = 0; i < n; i++) { const m = mesh(blob(2 + rnd() * 2, 1, 0.2), new THREE.MeshStandardMaterial({ color: C('#B8B0C8'), transparent: true, opacity: 0.35, depthWrite: false, flatShading: true }), (rnd() - 0.5) * r * 2, rnd() * 6, (rnd() - 0.5) * r, g); m.castShadow = false; } atmo('smoke drifting'); sweep.push((t) => (g.position.x = cx + t * 0.6)); return g; }
function policeman(x, z, ry) { const p = person({ height: 1.82, top: '#1E2A48', bottom: '#1E2A48', collar: '#1E2A48', hat: 'fedora', hatCol: '#1E2A48', skin: pick(PAL.skin) }); p.position.set(x, 0, z); p.rotation.y = ry; return p; }

// ---------------------------------------------------------------- T02: fireworks on the roof, 1904
if (S === 'T02') {
  evening(); scene.fog = new THREE.Fog(C('#2E3A68'), 80, 600); renderer.toneMappingExposure = 1.5; vibrance(1.3); bloom.strength = 0.32; shadowBox(0, -15, 40, [0.3, 1.0, 0.6]);
  square({ signs: [[-9.4, 6, -20, Math.PI / 2, 'OYSTERS', '#2E3036', '#FFD27A'], [9.4, 7, -14, -Math.PI / 2, 'THEATRE', '#6B1E1E', '#FFE2A0'], [-9.4, 9, -6, Math.PI / 2, 'HOTEL', '#1E2E4E', '#FFE2A0']] });
  const fw = prop('fireworks bursting over the tower roof', 0, -45, 0, 40); hero(fw); mesh(new THREE.SphereGeometry(0.3, 6, 4), E('#FFE2A0', 1.5), 0, 0, 0, fw); fireworks(9, 0, 38, -45, 10); smoke(10, -6, 36, -45, 10);
  { const g = prop('launch racks on the roof', 0, -42, 0, 31.6); for (let k = 0; k < 6; k++) { const tb = mesh(new THREE.CylinderGeometry(0.15, 0.15, 1.6, 6), M('#6B3A2E'), -3 + k * 1.2, 0.8, 0, g); tb.rotation.z = (k - 2.5) * 0.08; } }
  const ps = hatCrowd(Array.from({ length: 90 }, () => [(rnd() - 0.5) * 18, 12 - Math.pow(rnd(), 0.6) * 42, Math.PI + (rnd() - 0.5) * 0.6])); atmo('the crowd moving');
  const near = hatCrowd([[-1.2, 16.6, Math.PI + 0.1], [1.4, 17.2, Math.PI - 0.2]]); const cop = policeman(-3.6, 12, Math.PI * 0.75);
  gaslamp(-2.8, 18.6, 'lamp post'); gaslamp(-7, 2, 'second lamp post'); streetcar('streetcar', 6.5, -18, 0.15, '#2E5E4E');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); cheer(ps, t, 0.6); near.forEach((p, k) => { standPose(p, t + k); p.userData.arms[1].rotation.x = -2.4; p.userData.hd.rotation.x = -0.5; }); standPose(cop, t);
    camera.position.set(mix(1.0, 0.7, e), 1.9, mix(21, 19.5, e)); camera.lookAt(0, 20, -42); camera.fov = 50; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- T03: a harbour time ball
function sailship(name, x, z, ry, s = 1) { const g = prop(name, x, z, ry, -1.7); g.scale.setScalar(s); mesh(box(5, 2.6, 22), M('#5A4636'), 0, 0.6, 0, g); mesh(box(5.1, 0.4, 22.1), M('#F2D98A'), 0, 1.6, 0, g); mesh(new THREE.ConeGeometry(2.5, 6, 4), M('#5A4636'), 0, 0.6, 13.5, g).rotation.set(Math.PI / 2, Math.PI / 4, 0);
  for (const [mz, mh] of [[-6, 18], [1, 22], [7, 17]]) { line(V(0, 1.8, mz), V(0, mh, mz), 0.2, M('#6B4A2E'), g); for (let k = 0; k < 3; k++) { const y = 6 + k * 5; if (y > mh - 1) break; mesh(box(9 - k * 2, 0.25, 0.25), M('#6B4A2E'), 0, y, mz, g); mesh(box(8.4 - k * 2, 0.6, 0.5), M('#EFE3C6'), 0, y - 0.4, mz, g); } }
  line(V(0, 2, 11), V(0, 7, 20), 0.15, M('#6B4A2E'), g); mesh(box(1, 0.6, 0.02), M(pick(['#B8312F', '#2E4566', '#F2B53A'])), 0, 21.5, 1.2, g); return g; }
function steamer(name, x, z, ry, s = 1) { const g = prop(name, x, z, ry, -1.7); g.scale.setScalar(s); mesh(box(6, 3, 30), M('#2E3036'), 0, 1, 0, g); mesh(box(6.1, 0.8, 30.1), M('#B8312F'), 0, -0.2, 0, g); mesh(box(5, 2.4, 12), M('#F1EEE6'), 0, 3.6, -2, g); mesh(new THREE.CylinderGeometry(1.1, 1.1, 6, 10), M('#F2B53A'), 0, 7, -1, g); mesh(new THREE.CylinderGeometry(1.15, 1.15, 1, 10), M('#2E3036'), 0, 9.6, -1, g); return g; }
if (S === 'T03') {
  richSky(['#4E86D0', '#8AB8E8', '#D8E8EE', '#F6E8CC'], 160); scene.fog = new THREE.Fog(C('#D8E4EA'), 150, 1400); wideLight(); hemi.intensity = 1.4; sun.intensity = 2.8; sun.position.set(-30, 40, 20); renderer.toneMappingExposure = 1.05; contrast(0.55); vibrance(1.2); bloom.strength = 0.15; shadowBox(-10, -40, 60, [-0.5, 1, 0.6]);
  const sea = mesh(new THREE.PlaneGeometry(4000, 4000), new THREE.MeshStandardMaterial({ map: tex(256, 256, (c) => { c.fillStyle = '#2F7FA8'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 3000; i++) { c.fillStyle = pick(['rgba(255,255,255,0.35)', 'rgba(10,40,70,0.3)', 'rgba(140,210,230,0.35)']); c.fillRect(rnd() * 256, rnd() * 256, 3 + rnd() * 9, 1); } }, [200, 200]), roughness: 0.3 }), 0, -1.5, 0); sea.rotation.x = -Math.PI / 2; sea.castShadow = false; atmo('waves rolling');
  // the quay and the harbour office with its time ball, straight ahead
  { const q = mesh(box(240, 2.5, 30), new THREE.MeshStandardMaterial({ map: texRows('#A8A090', 'rgba(60,55,50,0.4)', 16, [24, 3]) }), -20, -0.25, -75); }
  const office = bldg('harbour office', -6, -68, 0, 16, 12, '#E2D2B0', 0.2); { const g = prop('octagonal tower on the office roof', -6, -73, 0, 12); mesh(new THREE.CylinderGeometry(2.6, 2.8, 6, 8), M('#F1EEE6'), 0, 3, 0, g); mesh(new THREE.ConeGeometry(3.2, 1.6, 8), M('#5E6A78'), 0, 6.8, 0, g); line(V(0, 7, 0), V(0, 19, 0), 0.14, M('#3A3E46'), g); for (let k = 0; k < 4; k++) line(V(0, 18, 0), V(Math.cos(k * 1.57) * 2.4, 7.4, Math.sin(k * 1.57) * 2.4), 0.04, M('#3A3E46'), g); }
  const TB = prop('the time ball on its mast', -6, -73, 0, 12); hero(TB); const ball = mesh(new THREE.SphereGeometry(1.5, 16, 12), M('#C8402E', { roughness: 0.5 }), 0, 17.5, 0, TB); for (let k = 0; k < 3; k++) { const b = mesh(new THREE.TorusGeometry(1.52, 0.06, 5, 24), M('#F2D98A', { metalness: 0.5 }), 0, 0, 0, ball); b.rotation.y = k * 1.05; } atmo('the ball dropping');
  for (const [x, w, h, col] of [[-40, 18, 10, '#B8805E'], [-60, 16, 12, '#A87050'], [18, 14, 10, '#C8A080'], [36, 18, 9, '#B8906E']]) bldg('warehouse', x, -70, 0, w, h, col, 0.1);
  for (const x of [-28, 10]) { const g = prop('dockside crane', x, -62, 0, 1); line(V(0, 0, 0), V(0, 9, 0), 0.3, M('#6B4A2E'), g); line(V(0, 9, 0), V(0, 7, 8), 0.2, M('#6B4A2E'), g); line(V(0, 7, 8), V(0, 2, 8), 0.03, M('#2E3036'), g); }
  sailship('sailing ship at the quay', -14, -52, Math.PI / 2, 0.8); sailship('sailing ship anchored', -7, -24, 1.2, 0.6); steamer('steamer', 12, -46, Math.PI / 2 + 0.2, 0.8); sailship('sailing ship further out', 8, -30, -0.5, 0.55); { const g = prop('rowing boat', -2.5, -6, 0.6, -1.4); mesh(box(1.4, 0.5, 4.2), M('#2E5E8A'), 0, 0.15, 0, g); mesh(box(1.2, 0.1, 3.8), M('#8A6A48'), 0, 0.32, 0, g); }
  hills(-10, -260, 120, 16); townArc(-10, -120, 90, 160, 30, 70, 14, 'harbour town');
  // the ship's deck we stand on
  { const g = prop('ship rail', 0, 6, 0.15, 0); mesh(box(14, 0.15, 0.25), M('#8A6A48'), 0, 1.1, 0, g); for (let k = 0; k < 9; k++) mesh(box(0.1, 1.1, 0.1), M('#8A6A48'), -6.4 + k * 1.6, 0.55, 0, g); mesh(box(16, 0.2, 12), new THREE.MeshStandardMaterial({ map: planks('#B8946A', [6, 4]) }), 0, -0.1, 4, g); }
  const off = person({ height: 1.78, top: '#34507E', bottom: '#2E4566', collar: '#F6F1E7', hat: 'fedora', hatCol: '#2E4566', skin: PAL.skin[1], hair: '#3B2A20' }); off.position.set(3.9, 0, 7.9); off.rotation.y = Math.PI + 0.25; const chr = prop('chronometer box', 0, 0, 0, 0, off.userData.arms[1].userData.hand); mesh(box(0.22, 0.12, 0.22), M('#6B3A2E'), 0, -0.05, 0.08, chr); mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.02, 14), M('#F6F1E7'), 0, 0.02, 0.08, chr);
  const gl = []; for (let i = 0; i < 6; i++) { const g = new THREE.Group(); world.add(g); const w1 = mesh(box(0.8, 0.03, 0.2), M('#F6F1E7'), -0.4, 0, 0, g), w2 = mesh(box(0.8, 0.03, 0.2), M('#F6F1E7'), 0.4, 0, 0, g); gl.push({ g, w1, w2, a: rnd() * 6, r: 6 + rnd() * 8 }); } atmo('gulls wheeling');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); ball.position.y = 17.5 - 9.5 * sm(3.0, 3.7, t); standPose(off, t); off.userData.arms[1].rotation.x = -1.2; off.userData.hd.rotation.x = -0.25 + 0.35 * sm(3.4, 4.2, t);
    gl.forEach((b) => { const a = b.a + t * 0.4; b.g.position.set(-6 + Math.cos(a) * b.r, 16 + Math.sin(a * 2) * 2, -40 + Math.sin(a) * b.r); b.g.rotation.y = -a; const f = 0.4 * Math.sin(t * 6 + b.a); b.w1.rotation.z = f; b.w2.rotation.z = -f; });
    camera.position.set(mix(4.8, 4.4, e), 2.1, mix(11.8, 10.8, e)); camera.lookAt(-4, 7, -60); camera.fov = 52; camera.updateProjectionMatrix(); };
}


// ---------------------------------------------------------------- T04: building the first ball, 1907
if (S === 'T04') {
  indoorLight({ hemi: 2.0, sun: 1.6, exp: 1.7, bg: '#2A2420', sky: '#FFF0DC', ground: '#8A7A64', fill: 0.8 }); sun.position.set(-3, 5, 2); vibrance(0.9); bloom.strength = 0.28; contrast(0.6);
  const brick = texRows('#9A5A44', 'rgba(220,200,180,0.5)', 24, [3, 2]); room(14, 30, 5.0, { wall: brick, lower: paneled('#5E4A3A', [6, 1]), floor: planks('#8A6E54', [8, 16]), ceil: planks('#C8B096', [10, 6]), open: true });
  for (const wx of [-4.5, -1.5, 1.5, 4.5]) windowOpen(wx, 2.6, -14.98, 2.0, 1.8, 0, 'tall workshop window'); { const g = prop('pegboard of tools on the back wall', 3.0, -14.95, 0, 1.9); mesh(box(2.2, 1.2, 0.04), M('#B8946A'), 0, 0, 0, g); for (let k = 0; k < 12; k++) mesh(box(0.05, 0.3 + rnd() * 0.2, 0.04), M(pick(['#8A8E96', '#3A3E46', '#6B3A2E'])), -0.95 + k * 0.17, (rnd() - 0.5) * 0.4, 0.04, g); }
  { const g = prop('calendar 1907', -3.0, -14.95, 0, 2.2); mesh(new THREE.PlaneGeometry(0.5, 0.7), new THREE.MeshStandardMaterial({ map: canvasTex(50, 70, (c) => { c.fillStyle = '#F1EEE6'; c.fillRect(0, 0, 50, 70); c.fillStyle = '#B8312F'; c.font = 'bold 10px serif'; c.fillText('DEC 1907', 3, 14); c.fillStyle = '#2E3036'; for (let i = 0; i < 31; i++) c.fillText(String(i + 1), 3 + (i % 7) * 7, 26 + Math.floor(i / 7) * 9); }) }), 0, 0, 0, g); }
  const st = prop('the iron and wood ball on its stand', 0, -0.6, 0); hero(st); mesh(new THREE.CylinderGeometry(0.12, 0.3, 0.9, 8), M('#3A3E46'), 0, 0.45, 0, st); const bb = new THREE.Group(); bb.position.y = 1.65; st.add(bb); const B = ball1907(bb, 0.75, true);
  const bulbs = B.userData.bulbs; const base = new THREE.Matrix4(); atmo('bulbs lighting one by one');
  { const g = prop('workbench with tools', -1.7, -2.4, 0.2); mesh(box(2.6, 0.08, 0.9), new THREE.MeshStandardMaterial({ map: planks('#8A6A48', [2, 1]) }), 0, 0.9, 0, g); for (const sx of [-1.2, 1.2]) mesh(box(0.1, 0.9, 0.8), M('#5E4A3A'), sx, 0.45, 0, g); for (let k = 0; k < 6; k++) mesh(box(0.06, 0.04, 0.4), M(pick(['#8A8E96', '#6B3A2E', '#3A3E46'])), -1 + k * 0.35, 0.96, (rnd() - 0.5) * 0.3, g); mesh(box(0.5, 0.3, 0.3), M('#3A3E46'), 0.9, 1.1, 0, g); }
  { const g = prop('crates of bulbs', 1.9, -2.4, -0.3); for (let k = 0; k < 3; k++) { mesh(box(0.7, 0.45, 0.5), new THREE.MeshStandardMaterial({ map: planks('#B8946A', [1, 1]) }), 0, 0.23 + k * 0.46, 0, g); } for (let k = 0; k < 8; k++) mesh(new THREE.SphereGeometry(0.05, 6, 4), M('#F6F1E7'), -0.25 + (k % 4) * 0.16, 1.4, -0.1 + Math.floor(k / 4) * 0.2, g); }
  { const g = prop('anvil', 1.6, -0.6, 0.4); mesh(box(0.4, 0.5, 0.4), M('#5E4A3A'), 0, 0.25, 0, g); mesh(box(0.7, 0.2, 0.25), M('#3A3E46', { metalness: 0.5 }), 0, 0.6, 0, g); }
  { const g = prop('shelves of parts', 5.5, -14.6, 0); mesh(box(1.6, 2.2, 0.4), M('#6E5A44'), 0, 1.1, 0, g); for (let r = 0; r < 4; r++) for (let k = 0; k < 6; k++) mesh(box(0.18, 0.22, 0.25), M(pick(['#8A8E96', '#B8946A', '#6B3A2E', '#3A3E46'])), -0.6 + k * 0.24, 0.25 + r * 0.52, 0.05, g); }
  { const g = prop('coil of wire', -0.9, -1.2, 0); for (let k = 0; k < 4; k++) { const t2 = mesh(new THREE.TorusGeometry(0.22, 0.025, 5, 18), M('#B8732E', { metalness: 0.5 }), 0, 0.03 + k * 0.05, 0, g); t2.rotation.x = Math.PI / 2; } }
  { const g = prop('hanging lamp', 0, -0.6, 0, 3.0); line(V(0, 0, 0), V(0, 0.6, 0), 0.01, M('#2E3036'), g); mesh(new THREE.ConeGeometry(0.25, 0.2, 10, 1, true), M('#2E5E4E'), 0, -0.05, 0, g); const L = new THREE.PointLight(C('#FFD9A0'), 10, 8, 1.4); L.position.y = -0.2; g.add(L); }
  { const g = prop('second workbench with a vice', 2.2, -4.2, -0.2); mesh(box(2.0, 0.08, 0.8), new THREE.MeshStandardMaterial({ map: planks('#8A6A48', [2, 1]) }), 0, 0.9, 0, g); mesh(box(1.9, 0.85, 0.7), M('#5E4A3A'), 0, 0.43, 0, g); mesh(box(0.3, 0.25, 0.2), M('#3A3E46', { metalness: 0.5 }), -0.6, 1.05, 0, g); for (let k = 0; k < 5; k++) mesh(new THREE.SphereGeometry(0.06, 6, 4), M('#F6F1E7'), 0.2 + k * 0.14, 0.99, 0.1, g); }
  { const g = prop('stack of iron bands', -2.6, -5.2, 0.4); for (let k = 0; k < 5; k++) { const t2 = mesh(new THREE.TorusGeometry(0.6, 0.03, 5, 24), M('#5E5A58', { metalness: 0.5 }), 0, 0.04 + k * 0.06, 0, g); t2.rotation.x = Math.PI / 2; } }
  { const g = prop('wood frame pieces leaning', -3.6, -3.4, 0.3); for (let k = 0; k < 4; k++) { const b2 = mesh(box(0.08, 1.6, 0.04), M('#B8946A'), k * 0.12, 0.8, 0, g); b2.rotation.z = 0.2; } }
  { const g = prop('a big hotel sign being built', -4.5, -10, 0.3); mesh(box(5, 1.4, 0.2), M('#2E3036'), 0, 2.2, 0, g); sign(g, 'HOTEL', 0, 2.2, 0.11, 4.6, 1.1, '#2E3036', '#FFE2A0', 0, false); for (const sx of [-2, 2]) mesh(box(0.15, 1.6, 0.15), M('#6B4A2E'), sx, 0.8, 0, g); }
  { const g = prop('workers at a far bench', 3.5, -9.5, 0); mesh(box(3, 0.08, 1), M('#8A6A48'), 0, 0.9, 0, g); mesh(box(2.9, 0.85, 0.9), M('#5E4A3A'), 0, 0.43, 0, g); for (const [x, ry] of [[-0.8, 0], [0.9, 0.3]]) { const w = person({ height: 1.74, top: pick(['#8A6A48', '#5E6A78']), bottom: '#3A3E46', collar: '#F6F1E7', skin: pick(PAL.skin), hat: 'fedora', hatCol: '#3B2A20' }); g.add(w); w.position.set(x, 0, 0.8); w.rotation.y = Math.PI + ry; } }
  { const g = prop('toolbox and a stool on the floor', 0.9, 2.0, 0.4); mesh(box(0.6, 0.3, 0.3), M('#B8312F'), 0, 0.15, 0, g); mesh(box(0.4, 0.05, 0.05), M('#3A3E46'), 0, 0.33, 0, g); mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.05, 10), M('#8A6A48'), -0.9, 0.55, 0.2, g); for (let k = 0; k < 3; k++) { const a = k * 2.09; const l = mesh(box(0.04, 0.55, 0.04), M('#6B4A2E'), -0.9 + Math.cos(a) * 0.14, 0.27, 0.2 + Math.sin(a) * 0.14, g); } }
  { const g = prop('scattered bulbs and wood shavings', -0.6, 1.0, 0); for (let i = 0; i < 26; i++) { const m = mesh(box(0.08, 0.01, 0.03), M('#D8B888'), (rnd() - 0.5) * 2.4, 0.005, (rnd() - 0.5) * 1.6, g); m.rotation.y = rnd() * 3; } for (let i = 0; i < 5; i++) mesh(new THREE.SphereGeometry(0.05, 6, 4), M('#F6F1E7'), (rnd() - 0.5) * 1.6, 0.05, (rnd() - 0.5) * 1.0, g); }
  { const g = prop('crates stacked', -5.5, -6, 0.2); for (let k = 0; k < 5; k++) mesh(box(0.9, 0.7, 0.8), new THREE.MeshStandardMaterial({ map: planks('#B8946A', [1, 1]) }), (k % 3) * 0.95, 0.35 + Math.floor(k / 3) * 0.7, 0, g); }
  const smith = person({ height: 1.76, top: '#8A6A48', bottom: '#3A3E46', collar: '#F6F1E7', skin: PAL.skin[0], hair: '#3B2A20', hat: 'fedora', hatCol: '#3B2A20' }); smith.position.set(1.0, 0, -0.3); smith.rotation.y = -1.75;
  { const ap = mesh(box(0.42, 0.6, 0.02), M('#6B4A2E'), 0, -0.05, 0.13, smith.userData.body); }
  dust(new THREE.Box3(V(-2, 0.5, -3), V(2, 3, 2)), 200); { const g = prop('hanging lamps over the hall', 0, -8, 0, 4.6); for (const [x, z] of [[-3, 0], [3, 0], [-3, -4], [3, -4]]) { line(V(x, 0, z), V(x, 0.4, z), 0.01, M('#2E3036'), g); mesh(new THREE.ConeGeometry(0.3, 0.25, 10, 1, true), M('#2E5E4E'), x, -0.05, z, g); mesh(new THREE.SphereGeometry(0.08, 6, 4), E('#FFE2A0', 1.3), x, -0.15, z, g); } }
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const n = Math.floor(30 + 70 * sm(0.5, 6.0, t)); for (let i = 0; i < 100; i++) { bulbs.getMatrixAt(i, base); const sc = i < n ? 1 : 0.001; const p = new THREE.Vector3().setFromMatrixPosition(base); base.makeScale(sc, sc, sc).setPosition(p); bulbs.setMatrixAt(i, base); } bulbs.instanceMatrix.needsUpdate = true;
    bb.rotation.y = t * 0.15; standPose(smith, t); smith.userData.arms[1].rotation.x = -1.6; smith.userData.arms[0].rotation.x = -1.2; smith.userData.hd.rotation.x = 0.1;
    camera.position.set(mix(1.3, 1.1, e), 1.6, mix(4.8, 4.3, e)); camera.lookAt(-0.1, 1.25, -3); camera.fov = 46; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- T05: wartime, no drop
function soundTruck(name, x, z, ry) { const g = prop(name, x, z, ry); mesh(box(2.3, 1.4, 5.5), M('#4E5E3A'), 0, 1.2, 0, g); mesh(box(2.2, 1.3, 1.8), M('#4E5E3A'), 0, 2.1, 1.6, g); mesh(box(2.0, 0.6, 0.05), M('#8AB0C8'), 0, 2.3, 2.52, g);
  for (const [wx, wz] of [[-1.1, 1.8], [1.1, 1.8], [-1.1, -1.6], [1.1, -1.6]]) { const w = mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.3, 12), M('#2E3036'), wx, 0.45, wz, g); w.rotation.z = Math.PI / 2; }
  for (const sx of [-0.6, 0.6]) { const h = mesh(new THREE.ConeGeometry(0.35, 0.8, 10, 1, true), M('#C8C4B8', { metalness: 0.4 }), sx, 2.6, -1.0, g); h.rotation.x = Math.PI / 2; line(V(sx, 1.9, -1.0), V(sx, 2.6, -1.0), 0.04, M('#2E3036'), g); }
  const bell = mesh(new THREE.CylinderGeometry(0.15, 0.4, 0.5, 12), M('#C8A040', { metalness: 0.6, roughness: 0.3 }), 0, 2.3, -2.2, g); sign(g, 'BELLS FOR THE NEW YEAR', 0, 1.3, -2.77, 2.0, 0.4, '#F1EEE6', '#2E3036', Math.PI, false); g.userData.bell = bell; return g; }
function soldier(x, z, ry) { const p = person({ height: 1.78, top: '#6E6A44', bottom: '#5E5A3A', collar: '#6E6A44', hat: 'fedora', hatCol: '#5E5A3A', skin: pick(PAL.skin) }); p.position.set(x, 0, z); p.rotation.y = ry; return p; }
if (S === 'T05') {
  richSky(['#1E2A4E', '#2E3E6E', '#4E5E8A', '#7A7898'], 120); scene.fog = new THREE.Fog(C('#3A4668'), 60, 500); hemi.intensity = 1.9; hemi.color.set('#B8C8E8'); hemi.groundColor.set('#5E5E6E'); sun.intensity = 1.5; sun.color.set('#C8D4F0'); sun.position.set(20, 30, 12); fill.intensity = 0.8; fill.color.set('#C8B8A0'); fill.position.set(0, 6, 20); renderer.toneMappingExposure = 1.8; contrast(0.6); vibrance(1.3); bloom.strength = 0.18; shadowBox(0, -10, 40, [0.3, 1.0, 0.6]);
  square({ lit: 0.0, towerCol: '#B8B0A0', signs: [] }); for (const [x, y, z, ry, txt] of [[-9.4, 6, -20, Math.PI / 2, 'DIM-OUT'], [9.4, 7, -14, -Math.PI / 2, 'THEATRE'], [-9.4, 9, -6, Math.PI / 2, 'HOTEL']]) { const g = prop('dark sign', x, z, ry, y); sign(g, txt, 0, 0, 0, 5, 1.2, '#3A3E46', '#8A8E96', 0, false); }
  { const g = prop('the unlit ball high on the pole', 0, -45, 0, 0); const b = new THREE.Group(); b.position.y = 44.6; g.add(b); ball1907(b, 1.6, false); }
  const T = soundTruck('a sound truck with bells on loudspeakers', 1.2, -2, Math.PI / 2 + 0.5); hero(T); atmo('bells ringing');
  const ps = hatCrowd(Array.from({ length: 80 }, () => [(rnd() - 0.5) * 18, 10 - Math.pow(rnd(), 0.6) * 40, Math.PI + (rnd() - 0.5) * 0.8])); atmo('hats coming off');
  const sol = [soldier(-2.2, 2.0, Math.PI - 0.2), soldier(-3.0, 0.4, Math.PI), soldier(3.8, 1.2, Math.PI + 0.4), soldier(-0.8, 8.6, Math.PI + 0.1)];
  gaslamp(-2.8, 10.8, 'lamp post'); streetcar('streetcar', 6.5, -18, 0.15, '#5E6A78'); snow(500, 0, 2, 20, 20);
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const off = sm(1.0, 2.5, t); ps.forEach((p, k) => { standPose(p, t + k); p.userData.arms[1].rotation.x = -1.0 * off; p.userData.hd.rotation.x = 0.35 * off; }); sol.forEach((p, k) => { standPose(p, t + k); p.userData.hd.rotation.x = 0.3 * off; });
    T.userData.bell.rotation.z = 0.35 * Math.sin(t * 3);
    camera.position.set(mix(1.2, 0.9, e), 1.8, mix(13, 11.5, e)); camera.lookAt(0, 6.5, -30); camera.fov = 50; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- T06: today's crystal ball
function screenB(name, x, y, z, ry, w, h, draw) { const g = prop(name, x, z, ry, y); const cv = document.createElement('canvas'); cv.width = 128; cv.height = Math.round(128 * h / w); const c = cv.getContext('2d'); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, toneMapped: false }), 0, 0, 0, g).castShadow = false; const up = (tt) => { draw(c, tt, cv.width, cv.height); t.needsUpdate = true; }; up(0); sweep.push(up); return g; }
const ad = (k) => (c, t, w, h) => { const hues = [[200, 70], [330, 75], [45, 85], [160, 60], [270, 60]]; const [hh, ss] = hues[(k + Math.floor(t / 2.3)) % 5]; c.fillStyle = `hsl(${hh},${ss}%,45%)`; c.fillRect(0, 0, w, h); c.fillStyle = `hsl(${(hh + 40) % 360},${ss}%,70%)`;
  for (let i = 0; i < 5; i++) { c.beginPath(); c.arc(w * (0.2 + 0.15 * i), h * (0.5 + 0.3 * Math.sin(t + i + k)), w * 0.08, 0, 7); c.fill(); } c.fillStyle = '#FFFFFF'; c.font = `bold ${Math.round(w * 0.16)}px Arial`; c.textAlign = 'center'; c.fillText(['2027', 'HAPPY', 'NEW YEAR', 'CHEERS', 'NYC'][(k + Math.floor(t / 2.3)) % 5], w / 2, h * 0.3); };
const glassT = (base, rep) => tex(64, 128, (c) => { c.fillStyle = base; c.fillRect(0, 0, 64, 128); for (let y = 2; y < 128; y += 6) for (let x = 2; x < 64; x += 6) { c.fillStyle = rnd() < 0.55 ? 'rgba(255,228,170,0.85)' : 'rgba(40,50,80,0.6)'; c.fillRect(x, y, 4, 4); } }, rep);
if (S === 'T06') {
  richSky(['#24306A', '#3E4A92', '#6A6AB0', '#B080B8'], 100); scene.fog = new THREE.Fog(C('#2E3060'), 120, 700); hemi.intensity = 1.9; hemi.color.set('#C8C8F0'); hemi.groundColor.set('#6E5E7A'); sun.intensity = 1.4; sun.color.set('#E8D8FF'); sun.position.set(10, 30, 20); fill.intensity = 1.0; fill.color.set('#FFB8E0'); fill.position.set(0, 8, 20); renderer.toneMappingExposure = 1.9; contrast(0.55); vibrance(1.0); bloom.strength = 0.3; shadowBox(0, -10, 40, [0.3, 1.0, 0.6]);
  ground(tex(64, 64, (c) => { c.fillStyle = '#5E5E6A'; c.fillRect(0, 0, 64, 64); for (let i = 0; i < 300; i++) { c.fillStyle = pick(['rgba(255,255,255,0.1)', 'rgba(0,0,0,0.1)']); c.fillRect(rnd() * 64, rnd() * 64, 2, 2); } }, [120, 120]), 600, 600, 0, 0, 0);
  { const g = prop('the tower wrapped in screens', 0, -45, 0); mesh(box(12, 34, 10), M('#2E3036'), 0, 17, 0, g); line(V(0, 34, 0), V(0, 48, 0), 0.25, M('#8A8E96', { metalness: 0.5 }), g); }
  for (let k = 0; k < 4; k++) screenB('screen on the tower', 0, 6 + k * 7.5, -39.9, 0, 11.6, 6.8, ad(k));
  for (let k = 0; k < 5; k++) { const L = -16, R = 16, z = -30 + k * 12; const hL = 16 + rnd() * 14, hR = 16 + rnd() * 14;
    const bl = prop('glass building on the west side', L - 6, z, 0); mesh(box(12, hL, 11), new THREE.MeshStandardMaterial({ map: glassT('#5A6A8A', [3, Math.round(hL / 8)]), roughness: 0.4 }), 0, hL / 2, 0, bl); screenB('billboard', L + 0.05, 9 + (k % 2) * 5, z, Math.PI / 2, 10, 6 + (k % 2) * 2, ad(k + 1));
    const br = prop('glass building on the east side', R + 6, z, 0); mesh(box(12, hR, 11), new THREE.MeshStandardMaterial({ map: glassT('#6A5A8A', [3, Math.round(hR / 8)]), roughness: 0.4 }), 0, hR / 2, 0, br); screenB('billboard', R - 0.05, 10 + ((k + 1) % 2) * 4, z, -Math.PI / 2, 10, 7, ad(k + 3)); }
  for (const [fx, fz] of [[-60, -260], [-30, -300], [-8, -340], [14, -280], [36, -320], [62, -270], [-90, -310], [90, -330]]) { const g = prop('far skyscraper', fx, fz, 0); const hh = 140 + rnd() * 140; mesh(box(20, hh, 20), new THREE.MeshStandardMaterial({ map: glassT(pick(['#4A5A7A', '#5A5A7A', '#3E4E6E']), [3, Math.round(hh / 10)]) }), 0, hh / 2, 0, g); }
  for (const [mx, mz, mh] of [[-22, -85, 48], [22, -95, 54], [-16, -130, 70], [18, -140, 64], [-34, -110, 58], [34, -120, 50]]) { const g = prop('tower beyond the square', mx, mz, 0); mesh(box(16, mh, 16), new THREE.MeshStandardMaterial({ map: glassT(pick(['#5A6A8A', '#6A6A90']), [3, Math.round(mh / 8)]) }), 0, mh / 2, 0, g); screenB('rooftop screen', mx, mh * 0.6, mz + 8.05, 0, 12, 6, ad(Math.round(mh) % 5)); }
  // the ball: 2,688 facets would be too many; a faceted icosphere with shifting rainbow facets
  const BG = prop('the giant crystal ball', 0, -45, 0, 0); hero(BG); const geo = new THREE.IcosahedronGeometry(3.4, 2).toNonIndexed(); const cols = new Float32Array(geo.attributes.position.count * 3); geo.setAttribute('color', new THREE.BufferAttribute(cols, 3));
  const cb = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.15, metalness: 0.3, emissive: C('#FFFFFF'), emissiveIntensity: 0.0 })); cb.position.y = 47; BG.add(cb); atmo('the ball sparkling');
  const glow = mesh(new THREE.SphereGeometry(3.25, 16, 12), E('#FFF4E0', 1.1), 0, 0, 0, cb); glow.castShadow = false;
  { screenB('the year in lights', 0, 35.5, -39.85, 0, 8, 3, (c, t, w, h) => { c.fillStyle = '#14183A'; c.fillRect(0, 0, w, h); c.fillStyle = t > 6 ? '#FFE27A' : '#5E6A8A'; c.font = `bold ${Math.round(h * 0.8)}px Arial`; c.textAlign = 'center'; c.fillText('2027', w / 2, h * 0.85); }); }
  const crowd2 = Array.from({ length: 120 }, () => { const p = folk({ top: pick(['#E04A6A', '#2E8AE0', '#F2B53A', '#7AD04A', '#B84AE0', '#F1EEE6']), longHair: rnd() < 0.4 }); p.position.set((rnd() - 0.5) * 22, 0, 14 - Math.pow(rnd(), 0.6) * 46); p.rotation.y = Math.PI + (rnd() - 0.5) * 0.6; if (rnd() < 0.5) mesh(new THREE.CylinderGeometry(0.12, 0.16, 0.25, 8), M(pick(['#F2B53A', '#E04A6A', '#2E8AE0'])), 0, p.userData.h * 0.08, 0, p.userData.hd); return p; }); atmo('the crowd cheering');
  const phones = crowd2.slice(0, 30).map(() => mesh(box(0.07, 0.14, 0.01), E('#BFE0FF', 1.0), 0, 0, 0));
  for (const [x, z] of [[-5, 10], [5, 10], [-5, -2], [5, -2]]) { const g = prop('police barrier', x, z, 0); mesh(box(2.4, 0.06, 0.06), M('#8A8E96', { metalness: 0.5 }), 0, 1.0, 0, g); for (const sx of [-1.1, 1.1]) mesh(box(0.05, 1.0, 0.5), M('#8A8E96', { metalness: 0.5 }), sx, 0.5, 0, g); }
  const conf = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.12, 0.08), new THREE.MeshBasicMaterial({ vertexColors: false, side: THREE.DoubleSide, toneMapped: false }), 900); conf.castShadow = false; world.add(conf); const cs = Array.from({ length: 900 }, () => [(rnd() - 0.5) * 30, 18 - rnd() * 50, rnd() * 24, rnd() * 6]); const cc = new THREE.Color(); cs.forEach((_, i) => conf.setColorAt(i, cc.set(pick(['#FF5A8A', '#5AC8FF', '#FFD24A', '#8AF06A', '#C88AFF', '#FFFFFF'])))); atmo('confetti falling');
  const d = new THREE.Object3D();
  update = (t, u, e) => { sweep.forEach((f) => f(t)); cb.position.y = 47 - 12 * (t / 7); cb.rotation.y = t * 0.4; const hsl = { h: 0, s: 0, l: 0 }; for (let i = 0; i < cols.length / 9; i++) { cc.setHSL(((i * 0.037) + t * 0.12) % 1, 0.75, 0.62); for (let v = 0; v < 3; v++) { cols[(i * 3 + v) * 3] = cc.r; cols[(i * 3 + v) * 3 + 1] = cc.g; cols[(i * 3 + v) * 3 + 2] = cc.b; } } geo.attributes.color.needsUpdate = true;
    crowd2.forEach((p, k) => { standPose(p, t + k); if (k < 30) { p.userData.arms[1].rotation.x = -2.3; const hp = new THREE.Vector3(); p.userData.arms[1].userData.hand.getWorldPosition(hp); phones[k].position.copy(hp).add(V(0, 0.08, 0)); phones[k].rotation.y = p.rotation.y; } else p.userData.arms[k % 2].rotation.x = -2.6 * sm(0, 0.4, Math.sin(t * 2 + k) * 0.5 + 0.5); p.userData.hd.rotation.x = -0.35; });
    cs.forEach(([x, z0, y0, ph], i) => { d.position.set(x + 0.4 * Math.sin(t * 1.3 + ph), 24 - ((y0 + t * 1.6) % 24), z0); d.rotation.set(t * 2 + ph, t * 3 + ph, 0); d.updateMatrix(); conf.setMatrixAt(i, d.matrix); }); conf.instanceMatrix.needsUpdate = true;
    camera.position.set(mix(1.2, 0.9, e), 1.9, mix(22, 20, e)); camera.lookAt(0, 26, -42); camera.fov = 52; camera.updateProjectionMatrix(); };
}

run(update);
