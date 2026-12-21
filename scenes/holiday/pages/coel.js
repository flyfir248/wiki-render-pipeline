// Coelacanth: "The Fish That Came Back From the Fossils". On This Day Short for 22 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: the fish, boats, harbour, museum and people are stylised.
// Facts (Wikipedia "West Indian Ocean coelacanth" and "Coelacanth", read 7 Dec 2026): on 22 December 1938 Captain Hendrik Goosen of the trawler Nerine
//   returned to East London harbour, South Africa, after a trawl between the Chalumna and Ncera rivers and called his friend Marjorie Courtenay-Latimer,
//   curator of the East London Museum; she could not find the fish in any of her books and had it preserved by a taxidermist; when J. L. B. Smith saw it
//   he recognised it as a coelacanth, known to science only from fossils; the genus Latimeria is named after her; coelacanths were believed to have died
//   out at the end of the Cretaceous; the fish was steely blue when first seen; more were found off the Comoros (December 1952) and a second species in
//   Indonesia (described 1999); they live on deep slopes around 150-700 m.
// Colour meaning: steely blue with white flecks = the coelacanth; sea teal = the deep; harbour red and cream = 1938 South Africa; fossil stone = the past.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// C01 hook, CLOSE (+2 deg, 42 deg FOV, slow push). Location: a deep rocky slope off the Comoros, today.
//   Hero: a coelacanth hanging head-down beside the rock. Midground: rock ledges, sea fans, sponges, a second fish. Background: the blue slope fading,
//   a cave mouth. Atmosphere: marine snow drifting, light rays, fins sculling.
// C02 the catch, WIDE (+14 deg, 54 deg FOV, slow push). Location: East London harbour, South Africa, 22 Dec 1938.
//   Foreground: a bollard with a rope, fish crates. Hero: the trawler Nerine at the quay. Midground: other boats, a crane, sheds, dock workers, a truck.
//   Background: the town, green hills, a lighthouse, sky. Atmosphere: gulls, smoke from the funnel, water lapping.
// C03 the curator, MEDIUM (+6 deg, 48 deg FOV, slow arc). Location: the quay beside the Nerine.
//   Foreground: a basket, a coil of rope. Hero: Marjorie Courtenay-Latimer looking at the big blue fish on the deck boards. Midground: Captain Goosen,
//   crew, sharks and fish in the catch, nets. Background: the trawler's wheelhouse, other boats, the harbour. Atmosphere: gulls, crew moving, ripples.
// C04 not in any book, MEDIUM (+6 deg, 48 deg FOV, slow push). Location: the East London Museum workroom, December 1938.
//   Foreground: a stack of books. Hero: the curator sketching the fish laid on a table. Midground: specimen jars, a lamp, a typewriter, a display case.
//   Background: shelves, a mounted bird, a window onto palms. Atmosphere: a ceiling fan, dust in the light, pages turning.
// C05 known only from fossils, CLOSE (+8 deg, 40 deg FOV, slow push). Location: a museum table with a fossil slab.
//   Hero: the fossil coelacanth in stone. Midground: a magnifier, an open book with a drawing, a brass label, rock hammer. Background: drawers, the
//   preserved fish beyond. Atmosphere: dust in the light, the magnifier moving.
// C06 still here, WIDE (+0 deg, 56 deg FOV, slow arc). Location: deep water off the Comoros, today.
//   Foreground: a sea fan, a rock. Hero: three coelacanths drifting by a cave. Midground: ledges, sponges, other fish, a research submersible's lights.
//   Background: the slope dropping away. Atmosphere: marine snow, light rays, fish moving.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, sitPose, walkPose, prop, run, hero, atmo } from './wbt_kit.js';
import { richSky, aim, wideLight, contrast, ground, crows } from './wbt_common.js';
import { shadowBox, folk, crowd, idlers, pick, puffs, vibrance, hills, leafyTree } from './wbt_hol.js';
import { holedWall, windowOpen, tex, planks, tiles, paneled, wallpaper, room, indoorLight, windowLight, table, chair, bookshelf, papers, lampDesk, bottleRow, dust } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { C01: 'close', C02: 'wide', C03: 'medium', C04: 'medium', C05: 'close', C06: 'wide' }[S] || 'medium';
let update = () => {};
const sweep = [];
camera.near = 0.02; camera.far = 2000; camera.updateProjectionMatrix();

// ---------------------------------------------------------------- the coelacanth: steely blue, white flecks, lobed fins, three-lobed tail
const fleckT = (base) => tex(256, 128, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 128); for (let y = 0; y < 128; y += 8) for (let x = (y / 8) % 2 * 6; x < 256; x += 12) { g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 1; g.beginPath(); g.arc(x, y, 6, 0, Math.PI); g.stroke(); } for (let i = 0; i < 70; i++) { g.fillStyle = 'rgba(245,250,255,0.8)'; g.beginPath(); g.ellipse(rnd() * 256, 10 + rnd() * 108, 1.5 + rnd() * 3, 1 + rnd() * 2.5, rnd() * 3, 0, 7); g.fill(); } g.fillStyle = 'rgba(0,0,0,0.3)'; g.fillRect(0, 120, 256, 8); });
function coelacanth(name, s = 1, col = '#3A6A9A', faded = false) { const g = prop(name, 0, 0); const k = new THREE.Group(); k.scale.setScalar(s); g.add(k); const bm = new THREE.MeshStandardMaterial({ map: fleckT(col), roughness: 0.6 }); const fm = M(faded ? '#5A7A9A' : '#2E5A88', { flatShading: true });
  const body = mesh(new THREE.SphereGeometry(0.5, 20, 14), bm, 0, 0, 0, k); body.scale.set(1.0, 0.42, 0.26); const head = mesh(new THREE.SphereGeometry(0.2, 14, 10), bm, 0.42, 0.0, 0, k); head.scale.set(1.0, 0.95, 0.85);
  for (const sz of [-1, 1]) { mesh(new THREE.SphereGeometry(0.04, 10, 8), M('#E8C860', { emissive: C('#6A5010'), emissiveIntensity: 0.6 }), 0.52, 0.05, sz * 0.13, k); mesh(new THREE.SphereGeometry(0.022, 8, 6), M('#1E2228'), 0.54, 0.05, sz * 0.15, k); }
  mesh(box(0.14, 0.012, 0.1), M('#1E3A5A'), 0.58, -0.07, 0, k);
  const fins = []; const lobe = (x, y, z, rx, ry, rz, len = 0.18) => { const f = new THREE.Group(); f.position.set(x, y, z); f.rotation.set(rx, ry, rz); k.add(f); const st = mesh(new THREE.CylinderGeometry(0.03, 0.04, len * 0.5, 8), bm, 0, -len * 0.25, 0, f); const fan = mesh(new THREE.SphereGeometry(0.06, 10, 8), fm, 0, -len * 0.75, 0, f); fan.scale.set(0.9, 1.6, 0.25); fins.push(f); return f; };
  lobe(0.2, -0.1, 0.13, 0.8, 0, 0.6); lobe(0.2, -0.1, -0.13, -0.8, 0, 0.6); lobe(-0.1, -0.18, 0.08, 0.5, 0, 0.3); lobe(-0.1, -0.18, -0.08, -0.5, 0, 0.3); lobe(-0.28, 0.18, 0, 0, 0, -2.6); lobe(-0.28, -0.18, 0, 0, 0, -0.6);
  { const d1 = mesh(new THREE.ConeGeometry(0.1, 0.22, 6), fm, 0.05, 0.27, 0, k); d1.scale.z = 0.25; d1.rotation.z = -0.3; }
  const tail = new THREE.Group(); tail.position.set(-0.5, 0, 0); k.add(tail); for (const [a, l] of [[0.7, 0.32], [-0.7, 0.32]]) { const t = mesh(new THREE.ConeGeometry(0.1, l, 6), fm, -0.12, a * 0.2, 0, tail); t.rotation.z = Math.PI / 2 + a; t.scale.z = 0.25; } mesh(new THREE.CylinderGeometry(0.02, 0.035, 0.22, 6), bm, -0.15, 0, 0, tail).rotation.z = Math.PI / 2; { const tip = mesh(new THREE.ConeGeometry(0.05, 0.1, 6), fm, -0.3, 0, 0, tail); tip.rotation.z = Math.PI / 2; tip.scale.z = 0.3; }
  g.userData.fins = fins; g.userData.tail = tail; g.userData.k = k; return g; }
const swimFish = (f, t, ph = 0) => { f.userData.fins.forEach((fn, i) => (fn.rotation.y = 0.5 * Math.sin(t * 2.2 + i * 1.3 + ph))); f.userData.tail.rotation.y = 0.18 * Math.sin(t * 1.4 + ph); };

// ---------------------------------------------------------------- the deep slope (C01, C06)
function deep() { scene.background = C('#4A9AC4'); scene.fog = new THREE.FogExp2(C('#5AA4CA'), 0.028); hemi.intensity = 2.0; hemi.color.set('#BFE6F6'); hemi.groundColor.set('#2E5A6A'); sun.intensity = 1.6; sun.color.set('#DFF4FF'); sun.position.set(2, 12, 3); fill.intensity = 0.6; renderer.toneMappingExposure = 1.7; vibrance(0.92); contrast(0.55);
  const rockM = (c) => new THREE.MeshStandardMaterial({ map: tex(128, 128, (g) => { g.fillStyle = c; g.fillRect(0, 0, 128, 128); for (let i = 0; i < 700; i++) { g.fillStyle = pick(['rgba(0,0,0,0.45)', 'rgba(255,255,255,0.35)', 'rgba(220,110,80,0.55)', 'rgba(250,220,100,0.5)', 'rgba(170,110,200,0.45)']); g.beginPath(); g.arc(rnd() * 128, rnd() * 128, 1 + rnd() * 4, 0, 7); g.fill(); } }, [9, 9]), flatShading: true });
  const floor = mesh(new THREE.PlaneGeometry(200, 200, 40, 40), rockM('#6E7A7A'), 0, 0, 0); floor.rotation.x = -Math.PI / 2; const pa = floor.geometry.attributes.position; for (let i = 0; i < pa.count; i++) { const x = pa.getX(i), y = pa.getY(i); pa.setZ(i, 0.6 * Math.sin(x * 0.3) * Math.cos(y * 0.25) + Math.max(0, -y - 4) * 0.0 - Math.max(0, y - 4) * 0.25); } floor.geometry.computeVertexNormals(); floor.castShadow = false;
  return { rockM }; }
function ledge(name, x, z, s, M2, y = 0) { const g = prop(name, x, z, rnd() * 3, y); for (let k = 0; k < 4; k++) { const b = mesh(blob(s * (0.6 + rnd() * 0.5), 1, 0.3), M2, (k - 1.5) * s * 0.6, s * 0.3 * (k % 2), (k % 3) * s * 0.3, g); b.scale.y = 0.6; } return g; }
function seaFan(name, x, z, y = 0, col = '#E86A4A', s = 1) { const g = prop(name, x, z, rnd() * 3, y); const fm = mesh(new THREE.CircleGeometry(0.45 * s, 12, 0, Math.PI), new THREE.MeshStandardMaterial({ map: canvasTex(64, 32, (c) => { c.fillStyle = 'rgba(0,0,0,0)'; c.clearRect(0, 0, 64, 32); c.strokeStyle = col; c.lineWidth = 2; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(32, 32); c.lineTo(32 + Math.cos(Math.PI + k * 0.39) * 30, 32 + Math.sin(Math.PI + k * 0.39) * 30); c.stroke(); } for (let i = 0; i < 40; i++) { c.beginPath(); c.arc(32 + (rnd() - 0.5) * 56, 6 + rnd() * 24, 1.5, 0, 7); c.stroke(); } }), transparent: true, side: THREE.DoubleSide, alphaTest: 0.2 }), 0, 0.05, 0, g); fm.rotation.z = Math.PI; fm.position.y = 0.45 * s; mesh(new THREE.CylinderGeometry(0.02, 0.03, 0.1, 5), M(col), 0, 0.05, 0, g); return g; }
function sponge(name, x, z, y = 0, col = '#F2B53A') { const g = prop(name, x, z, 0, y); for (let k = 0; k < 3; k++) mesh(new THREE.CylinderGeometry(0.08, 0.1, 0.3 + k * 0.12, 8, 1, true), M(col, { side: THREE.DoubleSide }), (k - 1) * 0.16, 0.15 + k * 0.06, (k % 2) * 0.1, g); return g; }
function snowAndRays(box3, n = 160) { const pts = []; for (let i = 0; i < n; i++) { const m = mesh(new THREE.SphereGeometry(0.012, 4, 3), M('#F6FAFF', { emissive: C('#6A8A9A'), emissiveIntensity: 0.5 }), 0, 0, 0); m.castShadow = false; pts.push([m, rnd(), rnd(), rnd()]); } atmo('marine snow drifting');
  const rays = []; for (let i = 0; i < 4; i++) { const r = mesh(new THREE.CylinderGeometry(0.4, 1.4, 14, 8, 1, true), new THREE.MeshBasicMaterial({ color: C('#DFF4FF'), transparent: true, opacity: 0.06, depthWrite: false, side: THREE.DoubleSide }), -3 + i * 2.2, 7, -4 - i * 2); r.rotation.z = 0.25; r.castShadow = false; rays.push(r); } atmo('light rays');
  const [x0, y0, z0, x1, y1, z1] = box3; return (t) => { pts.forEach(([m, a, b, c]) => m.position.set(mix(x0, x1, a) + 0.1 * Math.sin(t + c * 9), mix(y1, y0, (b + t * 0.03) % 1), mix(z0, z1, c))); rays.forEach((r, i) => (r.material.opacity = 0.05 + 0.025 * Math.sin(t * 0.7 + i))); }; }
const smallFish = (n, cx, cy, cz, r, name) => { const fs = []; for (let i = 0; i < n; i++) { const f = mesh(new THREE.ConeGeometry(0.04, 0.16, 5), M(pick(['#F2B53A', '#E86A4A', '#F6F1E7'])), 0, 0, 0); f.castShadow = false; fs.push([f, rnd() * 6, 0.6 + rnd() * 0.6]); } atmo(name); return (t) => fs.forEach(([f, ph, sp], i) => { const a = t * sp * 0.4 + ph; f.position.set(cx + Math.cos(a) * r, cy + 0.3 * Math.sin(a * 2 + i), cz + Math.sin(a) * r * 0.6); f.rotation.set(0, -a, Math.PI / 2); }); };

if (S === 'C01' || S === 'C06') {
  const D2 = deep(); const rm = D2.rockM('#7A8484'); const rm2 = D2.rockM('#6A6E7A');
  // the slope wall behind
  { const g = prop('rock wall of the slope', 0, -5.5, 0); for (let k = 0; k < 9; k++) { const b = mesh(blob(1.8 + rnd(), 2, 0.3), k % 2 ? rm : rm2, -8 + k * 2, 1 + (k % 3) * 1.4, (k % 2) * 0.8, g); b.scale.set(1.2, 1.4, 0.8); } }
  { const n = 900, im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.09, 0), M('#FFFFFF', { flatShading: true }), n); world.add(im); const o = new THREE.Object3D(); const cc = [C('#E86A4A'), C('#F2D23A'), C('#B07AC8'), C('#F6F1E7'), C('#2FB3A6'), C('#F29A6A')];
    for (let i = 0; i < n; i++) { const x = -9 + rnd() * 18, y = rnd() * 5.5, z = -3.5 + rnd() * 0.9 - (y > 3 ? 0.4 : 0); o.position.set(x, y, z); o.scale.set(0.6 + rnd() * 1.4, 0.5 + rnd() * 1.6, 0.6 + rnd()); o.rotation.set(rnd() * 3, rnd() * 3, rnd() * 3); o.updateMatrix(); im.setMatrixAt(i, o.matrix); im.setColorAt(i, cc[i % 6]); } }
  { const n = 500, im = new THREE.InstancedMesh(new THREE.ConeGeometry(0.03, 0.22, 4), M('#FFFFFF', { flatShading: true }), n); world.add(im); const o = new THREE.Object3D(); const cc = [C('#E86A4A'), C('#F2D23A'), C('#F6F1E7'), C('#B07AC8')];
    for (let i = 0; i < n; i++) { o.position.set(-6 + rnd() * 12, 0.1, -4 + rnd() * 6); o.rotation.set((rnd() - 0.5) * 0.6, rnd() * 3, (rnd() - 0.5) * 0.6); o.scale.setScalar(0.6 + rnd() * 1.2); o.updateMatrix(); im.setMatrixAt(i, o.matrix); im.setColorAt(i, cc[i % 4]); } }
  { const g = prop('cave mouth', -1.6, -4.4, 0); const c = mesh(new THREE.CircleGeometry(1.1, 16), M('#123A52'), 0, 1.4, 0, g); c.scale.y = 0.7; for (let k = 0; k < 6; k++) { const b = mesh(blob(0.6, 1, 0.3), rm, Math.cos(k) * 1.2, 1.4 + Math.sin(k) * 0.9, 0.2, g); } }
  { const g = prop('far ledges down the slope', -1, -12, 0, 0); for (let k = 0; k < 4; k++) mesh(blob(1.6, 1, 0.3), rm2, -4 + k * 2.6, 0.5, (k % 2) * 1.2, g); }
  { const g = prop('far drop-off', 3, -16, 0, -1); mesh(blob(3, 1, 0.3), rm, 0, 0, 0, g); }
  { const g = prop('deep blue cave', -4, -14, 0, 1); mesh(new THREE.CircleGeometry(1.6, 14), M('#1E4A66'), 0, 0, 0, g); }
  if (S === 'C01') {
    const f = coelacanth('a coelacanth', 0.9); hero(f); f.position.set(0.1, 1.3, -1.4); f.rotation.set(0, 0.5, 0.9);
    const f2 = coelacanth('a second coelacanth', 0.9, '#34608E'); f2.position.set(-2.2, 1.7, -3.6); f2.rotation.set(0, -0.4, 0.2);
    ledge('rock ledge', 0.9, -1.9, 0.6, rm, 0.2); ledge('lower ledge', -0.6, -1.2, 0.5, rm2, 0); seaFan('sea fan', 0.7, -2.3, 0.6, '#E86A4A'); seaFan('yellow sea fan', -1.1, -2.6, 0.4, '#F2D23A', 0.8); sponge('tube sponges', 0.55, -1.0, 0.1, '#F2B53A'); sponge('purple sponges', -0.8, -2.0, 0.2, '#B07AC8');
    sweep.push(smallFish(10, 0.5, 2.2, -2.8, 1.2, 'small fish circling'));
    sweep.push(snowAndRays([-1.2, 0.4, -2.2, 1.4, 2.8, -0.2], 120));
    update = (t, u, e) => { sweep.forEach((fn) => fn(t)); swimFish(f, t); swimFish(f2, t, 1.5); f.position.y = 1.3 + 0.04 * Math.sin(t * 0.8); f2.position.x = -2.2 + t * 0.12;
      camera.position.set(mix(1.0, 0.85, e), mix(1.5, 1.45, e), mix(1.1, 0.85, e)); camera.lookAt(0.1, 1.3, -1.4); camera.fov = 42; camera.updateProjectionMatrix(); };
  } else {
    const fs = [coelacanth('a coelacanth by the cave', 1.1), coelacanth('a second coelacanth', 1.0, '#34608E'), coelacanth('a third coelacanth', 0.95, '#40709E')]; hero(fs[0]);
    fs[0].position.set(-0.6, 1.5, -2.6); fs[0].rotation.y = 0.3; fs[1].position.set(1.2, 2.2, -3.4); fs[1].rotation.y = 2.8; fs[2].position.set(-2.6, 2.6, -4.0); fs[2].rotation.y = -0.2;
    { const g = prop('sea fan in front', 1.0, 1.6, 0); seaFan('near fan', 0, 0, 0, '#E86A4A', 1.6).removeFromParent(); const n2 = seaFan('near red fan', 1.0, 1.6, 0.3, '#E86A4A', 1.4); }
    ledge('near rock', -1.1, 1.8, 0.6, rm, 0.1); sponge('near sponges', -0.3, 1.4, 0.5, '#B07AC8');
    for (const [x, z, nm] of [[2.4, -1.4, 'ledge with sponges'], [-3.2, -1.8, 'left ledge'], [0.4, -0.8, 'centre ledge']]) ledge(nm, x, z, 0.7, rm2, 0.1);
    sponge('tube sponges', 2.2, -1.1, 0.4, '#F2B53A'); sponge('orange sponges', -2.8, -1.4, 0.4, '#E86A4A'); seaFan('yellow sea fan', 0.2, -1.2, 0.4, '#F2D23A');
    { const g = prop('research submersible lights', 3.8, -7, -0.6, 3.2); mesh(new THREE.SphereGeometry(0.8, 14, 10), M('#F2D23A'), 0, 0, 0, g).scale.set(1.6, 1, 1); for (const sx of [-0.6, 0.6]) { mesh(new THREE.SphereGeometry(0.12, 8, 6), E('#FFF6DC', 2), sx, -0.2, 0.8, g); } mesh(new THREE.SphereGeometry(0.35, 10, 8), M('#9FC8EA', { transparent: true, opacity: 0.5 }), 0, 0.1, 0.8, g); }
    { const g = prop('deeper ledges', 0, -14, 0, -3); for (let k = 0; k < 5; k++) mesh(blob(2, 1, 0.3), rm2, -6 + k * 3, 0, (k % 2) * 2, g); }
    { const g = prop('far slope', 4, -22, 0, -4); for (let k = 0; k < 4; k++) mesh(blob(3, 1, 0.3), rm, -6 + k * 4, 0, 0, g); }
    { const g = prop('far drop-off', -5, -26, 0, -6); mesh(blob(4, 1, 0.3), rm2, 0, 0, 0, g); } { const g = prop('far rock spire', 2, -18, 0, -1); mesh(new THREE.ConeGeometry(1.5, 8, 6), rm, 0, 3, 0, g); } { const g = prop('far sea fans', -2, -16, 0, -0.5); for (let k = 0; k < 3; k++) mesh(new THREE.CircleGeometry(0.8, 8, 0, Math.PI), M('#E86A4A', { side: THREE.DoubleSide }), k * 1.5, 0.8, 0, g); }
    sweep.push(smallFish(14, 1.0, 2.8, -4.5, 2.0, 'small fish schooling'));
    sweep.push(snowAndRays([-3, 0.4, -4, 3, 4.0, 1], 160));
    update = (t, u, e) => { sweep.forEach((fn) => fn(t)); fs.forEach((f, k) => { swimFish(f, t, k); f.position.y += 0.002 * Math.sin(t + k); }); fs[0].position.x = -0.6 + t * 0.06; fs[1].position.x = 1.2 - t * 0.08; fs[2].position.x = -2.6 + t * 0.1;
      const a = D(mix(-6, 6, e)); camera.position.set(Math.sin(a) * 5.2, 1.9, -1.8 + Math.cos(a) * 5.2); camera.lookAt(0, 1.8, -2.6); camera.fov = 56; camera.updateProjectionMatrix(); };
  }
}

// ---------------------------------------------------------------- the harbour (C02, C03)
function trawler(name) { const g = prop(name, 0, 0, 0); const hullT = tex(256, 64, (c) => { c.fillStyle = '#3E4450'; c.fillRect(0, 0, 256, 64); c.fillStyle = '#B8322A'; c.fillRect(0, 44, 256, 20); c.fillStyle = '#F6F1E7'; c.fillRect(0, 8, 256, 4); c.fillStyle = 'rgba(255,255,255,0.15)'; for (let x = 0; x < 256; x += 16) c.fillRect(x, 12, 2, 32); c.fillStyle = 'rgba(150,80,40,0.5)'; for (let i = 0; i < 40; i++) c.fillRect(rnd() * 256, 14 + rnd() * 30, 2, 4 + rnd() * 8); c.fillStyle = '#F6F1E7'; c.font = 'bold 14px sans-serif'; c.fillText('NERINE', 20, 32); });
  const hull = mesh(box(24, 3.2, 6), new THREE.MeshStandardMaterial({ map: hullT }), 0, 1.0, 0, g); const bow = mesh(new THREE.CylinderGeometry(3, 3, 3.2, 3, 1), new THREE.MeshStandardMaterial({ map: hullT }), 12.6, 1.0, 0, g); bow.scale.set(1.2, 1, 1); bow.rotation.y = 0;
  mesh(box(24, 0.2, 6.2), M('#8A6A44'), 0, 2.6, 0, g); const wh = mesh(box(4, 3, 4), M('#F6F1E7'), 2, 4.2, 0, g); for (let k = 0; k < 3; k++) mesh(box(0.8, 0.8, 4.05), M('#3A4A5A'), 0.8 + k * 1.2, 4.8, 0, g); mesh(box(4.4, 0.3, 4.4), M('#B8322A'), 2, 5.8, 0, g);
  mesh(new THREE.CylinderGeometry(0.7, 0.8, 3.4, 12), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = '#E8B84A'; c.fillRect(0, 0, 64, 64); c.fillStyle = '#2A2A2E'; c.fillRect(0, 0, 64, 12); c.fillStyle = '#B8322A'; c.fillRect(0, 24, 64, 8); c.fillStyle = 'rgba(0,0,0,0.3)'; for (let x = 0; x < 64; x += 8) for (let y = 36; y < 64; y += 8) c.fillRect(x + 3, y + 3, 2, 2); }) }), -1.5, 5.6, 0, g); mesh(new THREE.CylinderGeometry(0.75, 0.75, 0.6, 12), M('#2A2A2E'), -1.5, 7.3, 0, g);
  mesh(new THREE.CylinderGeometry(0.12, 0.16, 10, 6), M('#8A6A44'), 7, 7.6, 0, g); mesh(new THREE.CylinderGeometry(0.1, 0.14, 7, 6), M('#8A6A44'), -8, 6.1, 0, g); const gal = mesh(new THREE.TorusGeometry(2.5, 0.08, 4, 12, Math.PI), M('#6E747C'), -10.5, 3.5, 0, g); gal.rotation.y = Math.PI / 2;
  for (let k = 0; k < 6; k++) mesh(new THREE.CylinderGeometry(0.01, 0.01, 6, 3), M('#1E2228'), 7 - k * 2.5, 6, 0, g).rotation.z = 0.6 + k * 0.1;
  return g; }
function harbour(CAM, TGT) { richSky(['#3A82CC', '#5A9ADC', '#8CBDE6', '#CFE2EE'], 700); scene.fog = new THREE.Fog(C('#D6E4EA'), 150, 900); wideLight(); hemi.intensity = 1.3; renderer.toneMappingExposure = 1.05; contrast(0.4); vibrance(1.05);
  const at = aim(CAM, TGT); shadowBox(0, 0, 50, [0.5, 1, 0.6]);
  const water = mesh(new THREE.PlaneGeometry(800, 800, 1, 1), new THREE.MeshStandardMaterial({ map: tex(256, 256, (g) => { g.fillStyle = '#2E7A8A'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 900; i++) { g.fillStyle = pick(['rgba(255,255,255,0.35)', 'rgba(0,40,50,0.35)', 'rgba(120,200,210,0.4)']); g.fillRect(rnd() * 256, rnd() * 256, 6 + rnd() * 14, 2); } }, [120, 120]), roughness: 0.25 }), 0, -0.3, 0); water.rotation.x = -Math.PI / 2; water.castShadow = false; atmo('water lapping');
  const quayT = tex(128, 128, (g) => { g.fillStyle = '#A8A098'; g.fillRect(0, 0, 128, 128); for (let y = 0; y < 128; y += 16) for (let x = (y / 16) % 2 * 16; x < 128; x += 32) { g.fillStyle = pick(['#9A928A', '#B8B0A4', '#8C847A']); g.fillRect(x + 1, y + 1, 30, 14); } }, [160, 26]);
  const quay = mesh(box(160, 1.6, 26), new THREE.MeshStandardMaterial({ map: quayT }), 0, 0.5, 18); quay.castShadow = false;
  const shed = (nm, x, z, w, col) => { const g = prop(nm, x, z, 0); mesh(box(w, 6, 10), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = col; c.fillRect(0, 0, 64, 64); c.fillStyle = 'rgba(0,0,0,0.25)'; for (let k = 0; k < 64; k += 6) c.fillRect(k, 0, 2, 64); }, [w / 3, 2]) }), 0, 4.3, 0, g); const r = mesh(new THREE.ConeGeometry(w * 0.72, 3, 4), M('#8C3A2E'), 0, 8.8, 0, g); r.rotation.y = Math.PI / 4; r.scale.z = 0.55; mesh(box(3, 4, 0.1), M('#3B2A20'), 0, 3.3, 5.05, g); return g; };
  shed('fish shed', -30, 24, 16, '#E8DCC0'); shed('cold store', 26, 26, 14, '#C9B89A'); shed('harbour office', 48, 24, 10, '#F6F1E7');
  { const g = prop('dock crane', 14, 12, 0); mesh(box(1.2, 12, 1.2), M('#B8322A'), 0, 7, 0, g); const jib = mesh(box(12, 0.6, 0.6), M('#B8322A'), -4, 13, 0, g); jib.rotation.z = 0.35; mesh(new THREE.CylinderGeometry(0.02, 0.02, 8, 3), M('#1E2228'), -9.5, 11, 0, g); }
  for (const [x, z, col, nm] of [[-38, -14, '#2E4566', 'blue fishing boat'], [40, -12, '#2F7A4A', 'green fishing boat'], [-60, -40, '#F6F1E7', 'far tug']]) { const g = prop(nm, x, z, 0.2); mesh(box(12, 2, 4), M(col), 0, 0.7, 0, g); mesh(box(3, 2.4, 3), M('#F6F1E7'), 1, 2.8, 0, g); mesh(new THREE.CylinderGeometry(0.08, 0.1, 6, 5), M('#8A6A44'), -3, 4, 0, g); }
  for (let k = 0; k < 14; k++) { const [x, z] = at(160 + k * 30, (rnd() - 0.5) * 2.2); const g = prop(k % 5 === 0 ? 'town church' : 'town houses', x, z, rnd()); mesh(box(10 + rnd() * 10, 6 + rnd() * 10, 10), M(pick(['#F6F1E7', '#E8DCC0', '#D8C4A0', '#C9B89A', '#B65E48'])), 0, 5, 0, g); if (k % 5 === 0) mesh(new THREE.ConeGeometry(2, 10, 4), M('#8C3A2E'), 0, 16, 0, g); }
  hills(TGT.x, TGT.z - 500, 220, 9, ['#5E8A4A', '#6E9A54', '#4E7A3E'], 'green hills');
  { const [x, z] = at(320, 0.8); const g = prop('lighthouse', x, z, 0); mesh(new THREE.CylinderGeometry(2.4, 3.2, 24, 12), M('#F6F1E7'), 0, 12, 0, g); for (let k = 0; k < 3; k++) mesh(new THREE.CylinderGeometry(2.6 - k * 0.2, 2.8 - k * 0.2, 2, 12), M('#B8322A'), 0, 5 + k * 7, 0, g); }
  puffs(at, CAM.y, 0, 28, 260, 900, 4, 40); return at; }
function catchPile(name, x, z, y) { const g = prop(name, x, z, 0, y); for (let k = 0; k < 14; k++) { const f = mesh(new THREE.SphereGeometry(0.25, 8, 6), M(pick(['#B9BEC4', '#8C949C', '#C9C3B8', '#6E747C'])), (k % 5 - 2) * 0.45, 0.1 + Math.floor(k / 5) * 0.12, (k % 3 - 1) * 0.35, g); f.scale.set(1.6, 0.35, 0.5); f.rotation.y = rnd() * 3; } return g; }

if (S === 'C02') {
  const CAM = V(-28, 5.0, 15), TGT = V(2, 3.0, 2); const at = harbour(CAM, TGT); vibrance(1.3); renderer.toneMappingExposure = 1.15;
  for (const [d, l, nm] of [[26, 0.55, 'stack of barrels'], [30, 0.75, 'fish cart'], [36, 0.9, 'pile of nets'], [44, 0.75, 'row of bollards'], [52, 0.95, 'water barrels'], [62, 0.6, 'stacked crates'], [70, 0.85, 'hand cart']]) { const [x, z] = at(d, l); const g = prop(nm, x, z, rnd() * 3, 1.3); if (nm.includes('barrel')) for (let k = 0; k < 5; k++) mesh(new THREE.CylinderGeometry(0.35, 0.32, 0.9, 10), M('#8A5A34'), (k % 3) * 0.75, 0.45 + Math.floor(k / 3) * 0.9, 0, g); else if (nm.includes('net')) mesh(blob(1.2, 1, 0.3), M('#8A6A44'), 0, 0.4, 0, g).scale.y = 0.4; else if (nm.includes('bollard')) for (let k = 0; k < 4; k++) mesh(new THREE.CylinderGeometry(0.3, 0.35, 0.7, 10), M('#2A2A2E'), k * 3, 0.35, 0, g); else if (nm.includes('crate')) for (let k = 0; k < 6; k++) mesh(box(0.8, 0.5, 0.6), M(pick(['#A8703F', '#C9924A'])), (k % 3) * 0.85, 0.25 + Math.floor(k / 3) * 0.52, 0, g); else { mesh(box(1.6, 0.6, 1.0), M('#5A3A22'), 0, 0.7, 0, g); for (const sz of [-0.55, 0.55]) mesh(new THREE.TorusGeometry(0.4, 0.05, 5, 12), M('#3B2A20'), 0, 0.4, sz, g); } }
  const nb = trawler('the trawler Nerine'); hero(nb); nb.position.set(0, 0, 2.5);
  { const [x, z] = at(5, 0.4); const g = prop('bollard with a rope', x, z, 0, 1.3); mesh(new THREE.CylinderGeometry(0.3, 0.35, 0.7, 10), M('#2A2A2E'), 0, 0.35, 0, g); mesh(new THREE.TorusGeometry(0.4, 0.06, 5, 14), M('#C9A26B'), 0, 0.5, 0, g).rotation.x = Math.PI / 2; }
  { const [x, z] = at(7, 0.7); const g = prop('fish crates', x, z, 0.3, 1.3); for (let k = 0; k < 4; k++) mesh(box(0.8, 0.4, 0.6), M('#A8703F'), (k % 2) * 0.85, 0.2 + Math.floor(k / 2) * 0.42, 0, g); }
  { const g = prop('dock truck', -34, 26, 0.4); mesh(box(5, 1.6, 2.2), M('#2F5A4A'), 0, 1.6, 0, g); mesh(box(1.8, 1.4, 2.1), M('#2F5A4A'), 2, 2.7, 0, g); for (const [a, b] of [[-1.6, -1.1], [1.6, -1.1], [-1.6, 1.1], [1.6, 1.1]]) mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.3, 10), M('#1E2228'), a, 1.6, b, g).rotation.x = Math.PI / 2; }
  sweep.push(crowd([[-20, 10, 10, 10], [-14, 14, 4, 18]], 2, 'dock workers walking', { hat: 'fedora', hatCol: '#3B3A3A' }));
  sweep.push(crows(6, V(-30, 14, -10), V(30, 18, 10), 0.2, 7, 0)); world.children.slice(-6).forEach((g) => g.traverse((m) => { if (m.isMesh) m.material = M('#F6F1E7'); })); atmo('gulls');
  const smoke = []; for (let i = 0; i < 16; i++) { const s = mesh(blob(0.7, 1, 0.3), M('#8C8A84', { transparent: true, opacity: 0.55 }), 0, 0, 0); s.castShadow = false; smoke.push(s); } atmo('smoke from the funnel');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); nb.rotation.z = 0.01 * Math.sin(t * 0.9); nb.position.y = 0.08 * Math.sin(t * 0.7); smoke.forEach((s, k) => { const p = (t * 0.15 + k / 16) % 1; s.position.set(-1.5 - p * 6, 7.8 + p * 5, 2.5 + p * 2); s.scale.setScalar(0.6 + p * 2); s.material.opacity = 0.55 * (1 - p); });
    camera.position.set(mix(CAM.x, CAM.x + 2, e), CAM.y, mix(CAM.z, CAM.z - 3, e)); camera.lookAt(TGT); camera.fov = 54; camera.updateProjectionMatrix(); };
}

if (S === 'C03') {
  const CAM = V(-3.5, 2.9, 13.5), TGT = V(-3.0, 2.0, 6.2); harbour(CAM, TGT); vibrance(1.15);
  { const g = prop('stack of fish crates', -3.6, 10.9, 0.2, 1.3); const cm = new THREE.MeshStandardMaterial({ map: planks('#A8703F', [1, 1]) }); for (let k = 0; k < 4; k++) { mesh(box(0.7, 0.35, 0.5), cm, (k % 2) * 0.72, 0.18 + Math.floor(k / 2) * 0.37, 0, g); for (let q = 0; q < 5; q++) { const f = mesh(new THREE.SphereGeometry(0.12, 8, 6), M(pick(['#B9BEC4', '#8C949C', '#DCE4EA'])), (k % 2) * 0.72 - 0.2 + q * 0.1, 0.37 + Math.floor(k / 2) * 0.37, (q % 2 - 0.5) * 0.2, g); f.scale.set(1.8, 0.4, 0.6); f.rotation.y = q; } } }
  const nb = trawler('the trawler Nerine'); nb.position.set(0, 0, 2.5);
  const fish = coelacanth('the blue fish on the quay', 1.5, '#3A6A9A'); hero(fish); fish.position.set(-3.0, 1.55, 7.0); fish.rotation.set(Math.PI / 2, 0, 0.3); fish.rotation.order = 'YXZ'; fish.rotation.set(-Math.PI / 2 + 0.0, 0.4, 0);
  { const g = prop('deck boards under the fish', -3.0, 7.0, 0.4, 1.3); mesh(box(2.4, 0.06, 1.2), new THREE.MeshStandardMaterial({ map: planks('#8A6A44', [2, 1]) }), 0, 0.03, 0, g); }
  const mcl = folk({ top: '#2E8C8A', bottom: '#2E8C8A', longHair: true, hat: 'boater', height: 1.65 }); mcl.position.set(-2.2, 1.3, 8.1); mcl.rotation.y = -2.4; atmo('the curator leaning in');
  const gs = folk({ top: '#2A2A2E', bottom: '#2A2A2E', longHair: false, hat: 'fedora', hatCol: '#2A2A2E', height: 1.8 }); gs.position.set(-4.4, 1.3, 7.6); gs.rotation.y = 2.4;
  const crew = idlers([[-5.6, 8.4, 2.0], [-1.0, 7.0, -1.8], [0.4, 8.6, -2.4]], { top: '#8C847A', bottom: '#3B3A3A', longHair: false }); sweep.push(crew.upd); for (const p of crew.ps || []) p.position.y = 1.3; world.children.forEach((o) => { if (o.userData.legs && Math.abs(o.position.y) < 0.01 && o.position.z > 6) o.position.y = 1.3; });
  catchPile('sharks and fish in the catch', -0.6, 7.2, 1.3); catchPile('second heap of the catch', -5.4, 6.4, 1.3);
  { const g = prop('net heap', 1.2, 6.6, 0, 1.3); mesh(blob(0.8, 1, 0.3), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = '#8A6A44'; c.fillRect(0, 0, 64, 64); c.strokeStyle = '#3B2A20'; c.lineWidth = 2; for (let k = 0; k < 64; k += 8) { c.beginPath(); c.moveTo(k, 0); c.lineTo(k + 32, 64); c.stroke(); c.beginPath(); c.moveTo(k + 32, 0); c.lineTo(k, 64); c.stroke(); } }) }), 0, 0.3, 0, g).scale.y = 0.5; }
  { const g = prop('basket', -1.6, 10.6, 0, 1.3); mesh(new THREE.CylinderGeometry(0.35, 0.28, 0.45, 12), new THREE.MeshStandardMaterial({ map: tex(64, 32, (c) => { c.fillStyle = '#C9A26B'; c.fillRect(0, 0, 64, 32); c.fillStyle = '#8A6A44'; for (let k = 0; k < 64; k += 4) c.fillRect(k, 0, 2, 32); for (let y = 0; y < 32; y += 6) c.fillRect(0, y, 64, 2); }) }), 0, 0.22, 0, g); }
  { const g = prop('coil of rope', -4.8, 10.4, 0, 1.3); for (let k = 0; k < 3; k++) mesh(new THREE.TorusGeometry(0.35 - k * 0.08, 0.05, 5, 16), M('#C9A26B'), 0, 0.05 + k * 0.08, 0, g).rotation.x = Math.PI / 2; }
  sweep.push(crows(5, V(-20, 10, -5), V(20, 14, 5), 0.2, 7, 0)); world.children.slice(-5).forEach((g) => g.traverse((m) => { if (m.isMesh) m.material = M('#F6F1E7'); })); atmo('gulls');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); [mcl, gs].forEach((p, k) => standPose(p, t + k)); mcl.userData.body.rotation.x = 0.3; mcl.userData.hd.rotation.x = 0.3; mcl.userData.arms[1].rotation.x = -0.9; gs.userData.arms[0].rotation.x = -1.0 + 0.2 * Math.sin(t * 1.2); nb.position.y = 0.08 * Math.sin(t * 0.7); swimFish(fish, 0);
    const a = D(mix(-6, 6, e)); camera.position.set(TGT.x + Math.sin(a) * 6.4, CAM.y, TGT.z + Math.cos(a) * 6.4); camera.lookAt(TGT); camera.fov = 48; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- the museum workroom (C04, C05)
if (S === 'C04' || S === 'C05') {
  indoorLight({ hemi: 2.0, sun: 1.6, exp: S === 'C05' ? 1.75 : 1.3, bg: '#BFDDF0', sky: '#FFF3E0', ground: '#7A6A58' }); vibrance(S === 'C05' ? 0.78 : 1.15); sun.position.set(-4, 6, 2);
  const wallM = new THREE.MeshStandardMaterial({ map: wallpaper('#D8C8A0', 'rgba(60,100,80,0.45)', [10, 4]) });
  room(8, 8, 3.4, { wall: wallpaper('#D8C8A0', 'rgba(60,100,80,0.45)', [10, 4]), lower: paneled('#5A3A22', [8, 1]), floor: tiles('#A8906A', '#7A6A50', [20, 20]), open: true, noBack: true });
  holedWall(-4, 8, 3.4, [[-1.8, 1.9, 1.4, 1.6]], wallM); windowOpen(-1.8, 1.9, -4.02, 1.4, 1.6, 0, 'window onto palms');
  for (const [x, z, nm] of [[-4, -9, 'palm outside'], [-1, -11, 'second palm outside'], [3, -14, 'museum garden wall'], [-6, -16, 'far palm'], [1, -20, 'far rooftops']]) { const g = prop(nm, x, z, 0); if (nm.includes('wall')) { mesh(box(10, 2, 0.4), M('#E8DCC0'), 0, 1, 0, g); continue; } if (nm.includes('roof')) { mesh(box(14, 6, 6), M('#C9B89A'), 0, 3, 0, g); mesh(box(14.5, 0.5, 6.5), M('#8C3A2E'), 0, 6.2, 0, g); continue; } mesh(new THREE.CylinderGeometry(0.15, 0.22, 6, 6), M('#8A6A44'), 0, 3, 0, g); for (let k = 0; k < 7; k++) { const l = mesh(box(0.25, 0.04, 2.2).translate(0, 0, 1.1), M('#4E8A36', { flatShading: true }), 0, 6, 0, g); l.rotation.set(0.5, k * 0.9, 0); } }
  { const gr = mesh(new THREE.PlaneGeometry(80, 40), M('#7AA45A'), 0, -0.01, -24); gr.rotation.x = -Math.PI / 2; }
  const tb = table(0, -0.8, 2.2, 1.0, 0.8, 0, '#7A4E2C', 'work table');
  bookshelf(2.6, -3.7, 0, 2.2, 2.6, 'shelves of books'); { const g = prop('specimen shelves', -3.6, -1.8, Math.PI / 2); mesh(box(2.4, 2.4, 0.4), M('#5A3A22'), 0, 1.2, 0, g); bottleRow(g, -1.0, 0.6, 0.0, 10, ['#C8D89A', '#E8DCA0', '#9AC8B8']); bottleRow(g, -1.0, 1.4, 0.0, 10, ['#C8D89A', '#E8DCA0', '#9AC8B8']); }
  { const g = prop('mounted bird', 1.4, -3.8, 0, 2.3); mesh(box(0.4, 0.06, 0.3), M('#5A3A22'), 0, 0, 0, g); const b = mesh(blob(0.15, 1, 0.2), M('#2E4566'), 0, 0.15, 0, g); b.scale.set(1.4, 1, 0.8); mesh(new THREE.ConeGeometry(0.03, 0.1, 5), M('#F2B53A'), 0.22, 0.2, 0, g).rotation.z = -Math.PI / 2; }
  { const g = prop('display case', 3.2, -1.2, -Math.PI / 2); mesh(box(1.6, 0.9, 0.7), M('#5A3A22'), 0, 0.45, 0, g); mesh(box(1.6, 0.7, 0.7), M('#DCECF2', { transparent: true, opacity: 0.3 }), 0, 1.25, 0, g); for (let k = 0; k < 4; k++) mesh(new THREE.SphereGeometry(0.08, 8, 6), M(pick(['#E86A4A', '#F2D23A', '#F6F1E7'])), -0.5 + k * 0.33, 1.0, 0, g); }
  { const g = prop('ceiling fan', 0, -0.8, 0, 3.2); const bl = new THREE.Group(); g.add(bl); for (let k = 0; k < 4; k++) { const b2 = mesh(box(0.9, 0.02, 0.14).translate(0.45, 0, 0), M('#5A3A22'), 0, 0, 0, bl); b2.rotation.y = k * Math.PI / 2; } g.userData.bl = bl; sweep.push((t) => (bl.rotation.y = t * 2)); atmo('ceiling fan turning'); }
  sweep.push(dust([-1.2, 0.9, -1.6, 1.2, 2.4, 0.2], 50, 0.003));
  if (S === 'C04') {
    const fish = coelacanth('the fish on the table', 1.5, '#3E648A'); fish.position.set(0.15, 0.98, -0.85); fish.rotation.set(-Math.PI / 2, 0, 0); fish.rotation.order = 'YXZ'; fish.rotation.set(-Math.PI / 2, 0.15, 0);
    const mcl = folk({ top: '#2E8C8A', bottom: '#2E8C8A', longHair: true, height: 1.65 }); hero(mcl); mcl.position.set(-0.9, 0, -0.1); mcl.rotation.y = 2.6;
    const sk = prop('her sketch', -0.75, -0.45, 0.3, 0.81); mesh(new THREE.PlaneGeometry(0.3, 0.22), new THREE.MeshStandardMaterial({ map: canvasTex(128, 96, (c) => { c.fillStyle = '#F3EAD2'; c.fillRect(0, 0, 128, 96); c.strokeStyle = '#2A2622'; c.lineWidth = 2; c.beginPath(); c.ellipse(60, 48, 40, 16, 0, 0, 7); c.stroke(); c.beginPath(); c.moveTo(20, 48); c.lineTo(6, 36); c.lineTo(10, 48); c.lineTo(6, 60); c.closePath(); c.stroke(); for (const [x, y] of [[70, 30], [70, 66], [45, 32], [45, 64]]) { c.beginPath(); c.ellipse(x, y + (y < 48 ? -8 : 8), 6, 10, 0, 0, 7); c.stroke(); } c.fillStyle = 'rgba(40,36,32,0.7)'; for (let l = 0; l < 4; l++) c.fillRect(10, 78 + l * 4, 60 - l * 10, 1.5); }) }), 0, 0, 0, sk).rotation.x = -Math.PI / 2;
    { const g = prop('open reference book', 0.8, -0.5, -0.2, 0.81); mesh(box(0.5, 0.03, 0.34), M('#8C3A2E'), 0, 0.015, 0, g); mesh(box(0.48, 0.005, 0.32), M('#F3EAD2'), 0, 0.034, 0, g); }
    lampDesk(-0.9, 0.8, -1.1, 'desk lamp'); { const g = prop('typewriter', 0.9, -1.1, 0, 0.8); mesh(box(0.36, 0.12, 0.3), M('#1E2228'), 0, 0.06, 0, g); mesh(box(0.22, 0.18, 0.004), M('#FFF8EA'), 0, 0.2, -0.13, g); }
    { const g = prop('specimen jars on the table', -0.4, -1.15, 0, 0.8); bottleRow(g, -0.2, 0, 0, 4, ['#C8D89A', '#E8DCA0']); }
    { const g = prop('side table with books', 1.0, 1.0, 0.3); mesh(box(0.6, 0.05, 0.5), M('#5A3A22'), 0, 0.9, 0, g); for (const [a, b] of [[-0.25, -0.2], [0.25, -0.2], [-0.25, 0.2], [0.25, 0.2]]) mesh(box(0.04, 0.9, 0.04), M('#3B2A20'), a, 0.45, b, g); for (let k = 0; k < 4; k++) { const col = ['#2E4566', '#8C3A2E', '#2F7A4A', '#A8703F'][k]; mesh(box(0.35, 0.07, 0.25), new THREE.MeshStandardMaterial({ map: canvasTex(64, 16, (c) => { c.fillStyle = col; c.fillRect(0, 0, 64, 16); c.fillStyle = '#F3EAD2'; c.fillRect(0, 0, 64, 3); c.fillStyle = '#E8B84A'; c.fillRect(8, 6, 3, 6); c.fillRect(20, 7, 30, 2); c.fillRect(54, 6, 3, 6); }) }), 0, 0.96 + k * 0.07, 0, g).rotation.y = k * 0.25; } }
    { const g = prop('stack of books', 1.4, 1.0, 0.3); for (let k = 0; k < 5; k++) mesh(box(0.35, 0.07, 0.25), M(pick(['#2E4566', '#8C3A2E', '#2F7A4A', '#A8703F'])), 0, 0.035 + k * 0.07, 0, g).rotation.y = k * 0.2; }
    atmo('pages turning');
    update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(mcl, t); mcl.userData.body.rotation.x = 0.3; mcl.userData.hd.rotation.x = 0.35; mcl.userData.arms[1].rotation.x = -1.0 + 0.1 * Math.sin(t * 4); mcl.userData.arms[1].rotation.z = 0.1 * Math.sin(t * 3);
      camera.position.set(mix(1.6, 1.4, e), 1.75, mix(2.2, 1.8, e)); camera.lookAt(-0.2, 1.0, -0.7); camera.fov = 48; camera.updateProjectionMatrix(); };
  } else {
    const slab = prop('fossil coelacanth in stone', 0, -0.7, 0.1, 0.81); hero(slab); mesh(box(0.7, 0.06, 0.45), new THREE.MeshStandardMaterial({ map: canvasTex(256, 160, (c) => { c.fillStyle = '#B8A07A'; c.fillRect(0, 0, 256, 160); for (let i = 0; i < 40; i++) { c.fillStyle = pick(['rgba(140,110,70,0.4)', 'rgba(220,200,160,0.45)', 'rgba(100,80,60,0.35)']); c.beginPath(); c.ellipse(rnd() * 256, rnd() * 160, 10 + rnd() * 30, 6 + rnd() * 14, rnd() * 3, 0, 7); c.fill(); } for (let i = 0; i < 2200; i++) { c.fillStyle = pick(['rgba(80,60,40,0.5)', 'rgba(250,240,210,0.5)', 'rgba(60,50,40,0.4)']); c.fillRect(rnd() * 256, rnd() * 160, 1 + rnd() * 3, 1 + rnd() * 2); } c.strokeStyle = '#4A3A22'; c.lineWidth = 5; c.beginPath(); c.ellipse(120, 80, 80, 30, 0, 0, 7); c.stroke(); c.lineWidth = 2; for (let k = -70; k < 70; k += 8) { c.beginPath(); c.moveTo(120 + k, 52); c.lineTo(120 + k + 4, 108); c.stroke(); } c.lineWidth = 3; c.beginPath(); c.moveTo(40, 80); c.lineTo(14, 56); c.lineTo(22, 80); c.lineTo(14, 104); c.closePath(); c.stroke(); for (const [x, y] of [[150, 40], [150, 120], [100, 44], [100, 116], [80, 36], [80, 124]]) { c.beginPath(); c.ellipse(x, y, 8, 14, 0, 0, 7); c.stroke(); } c.beginPath(); c.arc(190, 74, 8, 0, 7); c.stroke(); }) }), 0, 0.03, 0, slab);
    const mag = prop('magnifier', 0.15, -0.5, -0.4, 0.95); mesh(new THREE.TorusGeometry(0.08, 0.01, 6, 18), M('#C9A040', { metalness: 0.3, emissive: C('#4A3A10'), emissiveIntensity: 0.4 }), 0, 0, 0, mag).rotation.x = Math.PI / 2; mesh(new THREE.CircleGeometry(0.075, 18), M('#DCECF2', { transparent: true, opacity: 0.25 }), 0, 0, 0, mag).rotation.x = -Math.PI / 2; mesh(box(0.025, 0.015, 0.16), M('#5A3A22'), 0, 0, 0.15, mag); atmo('the magnifier moving');
    { const g = prop('open book with a drawing', 0.5, -0.35, -0.3, 0.81); mesh(box(0.44, 0.03, 0.3), M('#2E4566'), 0, 0.015, 0, g); const pg = mesh(new THREE.PlaneGeometry(0.42, 0.28), new THREE.MeshStandardMaterial({ map: canvasTex(128, 84, (c) => { c.fillStyle = '#F3EAD2'; c.fillRect(0, 0, 128, 84); c.fillStyle = '#A8906A'; c.fillRect(62, 0, 3, 84); c.strokeStyle = '#2A2622'; c.lineWidth = 1.5; c.beginPath(); c.ellipse(30, 40, 22, 9, 0, 0, 7); c.stroke(); c.fillStyle = 'rgba(40,36,32,0.7)'; for (let l = 0; l < 9; l++) c.fillRect(70, 10 + l * 7, 48 - (l * 13) % 20, 2); }) }), 0, 0.032, 0, g); pg.rotation.x = -Math.PI / 2; }
    { const g = prop('brass label', -0.1, -0.38, 0.1, 0.81); mesh(box(0.2, 0.01, 0.06), M('#C9A040', { metalness: 0.3, emissive: C('#4A3A10'), emissiveIntensity: 0.5 }), 0, 0.005, 0, g); }
    { const g = prop('rock hammer', -0.45, -0.45, 0.6, 0.81); mesh(box(0.03, 0.03, 0.28), M('#8A6A44'), 0, 0.015, 0, g); mesh(box(0.12, 0.03, 0.03), M('#6E747C', { metalness: 0.5 }), 0, 0.015, -0.14, g); }
    { const g = prop('specimen drawers', 0, -2.4, 0); mesh(box(1.8, 1.1, 0.6), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = '#7A5434'; c.fillRect(0, 0, 64, 64); c.strokeStyle = '#3B2A20'; c.lineWidth = 2; for (let y = 0; y < 64; y += 16) for (let x = 0; x < 64; x += 32) { c.strokeRect(x + 2, y + 2, 28, 12); c.fillStyle = '#C9A040'; c.fillRect(x + 12, y + 7, 8, 3); } }, [2, 2]) }), 0, 0.55, 0, g); }
    const fishB = coelacanth('the preserved fish beyond', 1.2, '#3E648A'); fishB.position.set(-0.3, 1.5, -3.6); fishB.rotation.y = 0.1; { const g = prop('mount board', -0.3, -3.75, 0, 1.5); mesh(box(1.6, 0.8, 0.05), M('#2E5A4A'), 0, 0, 0, g); }
    update = (t, u, e) => { sweep.forEach((f) => f(t)); mag.position.set(0.1 + 0.12 * Math.sin(t * 0.6), 0.95, -0.62 + 0.05 * Math.cos(t * 0.6));
      camera.position.set(mix(0.25, 0.2, e), mix(1.4, 1.32, e), mix(0.25, 0.1, e)); camera.lookAt(0.0, 0.85, -0.75); camera.fov = 40; camera.updateProjectionMatrix(); };
  }
}

run(update);
