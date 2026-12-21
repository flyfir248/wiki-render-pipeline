// Piltdown Man: "The Missing Link That Was a Fake". On This Day Short for 18 Dec 2026, wbt_kit.js + wbt_common.js + wbt_hol.js + wbt_room.js, SKILL.md v1.2.
// A reconstruction, not archival footage: rooms, people, bones and the gravel pit are stylised.
// Facts (Wikipedia "Piltdown Man", read 7 Dec 2026): Charles Dawson presented the find at a meeting of the Geological Society of London on
//   18 December 1912, and Arthur Smith Woodward of the British Museum announced the reconstruction, named Eoanthropus dawsoni ("Dawson's dawn-man");
//   fragments of a skull, half a lower jaw and teeth came from a gravel pit at Piltdown, Sussex; in November 1953 Kenneth Oakley, Wilfrid Le Gros Clark
//   and Joseph Weiner showed it was a forgery, using fluorine dating and anatomy: a medieval human skull, an orangutan lower jaw about 500 years old,
//   and chimpanzee teeth; the bones were stained with an iron solution and chromic acid, and the teeth showed file marks; it fooled scientists for
//   41 years; a 2016 study concluded one person most likely made the forgeries and that Dawson was the only person linked to all of them.
// Colour meaning: iron-brown = the stained "fossil" pieces; plaster white = the reconstruction; teal = 1953 science.
//
// ===================================================================== DRESSING PLANS (SKILL.md 3A), written first
// H01 hook, CLOSE (+4 deg, 40 deg FOV, push-in). Location: a study at the British Museum (Natural History), late 1912.
//   Hero: the reconstructed skull on a velvet stand, brown fragments set in white plaster, the jaw. Midground: brass calipers, a magnifier, specimen
//   trays with labels, notebooks, a desk lamp. Background: bookshelves, a portrait, a window with London light. Atmosphere: dust in the lamp light.
// H02 the gravel pit, MEDIUM (+8 deg, 50 deg FOV, slow arc). Location: Piltdown, Sussex, 1912.
//   Foreground: a sieve on a trestle, a spade in the gravel. Hero: Dawson in a bowler holding up a dark fragment. Midground: a labourer with a pick,
//   a wheelbarrow, gravel heaps, a goose, hedgerow. Background: oaks, a manor house, sheep in a field, rolling hills, clouds. Atmosphere: gravel
//   dust, birds, leaves moving.
// H03 the meeting, MEDIUM (+6 deg, 48 deg FOV, push-in). Location: Geological Society of London, Burlington House, 18 Dec 1912.
//   Foreground: the backs of two seated fellows, a hat on a chair. Hero: Woodward at the lectern beside a plaster head of the "dawn-man".
//   Midground: rows of seated men, a blackboard with skull drawings, a table with the pieces, a chandelier. Background: tall windows, portraits,
//   panelled walls. Atmosphere: men turning to each other, gas lamps flicker, dust.
// H04 how it was faked, CLOSE (+10 deg, 38 deg FOV, slow push). Location: a bench by candlelight (reconstruction).
//   Hero: the orangutan jaw in a vice, a file working on a tooth. Midground: a beaker of brown stain, a brush, stained shards drying on paper,
//   a chimp tooth in a dish. Background: shelves with jars, a dark window. Atmosphere: candle flicker, filings falling.
// H05 found out, MEDIUM (+6 deg, 46 deg FOV, push-in). Location: a laboratory, London, 1953.
//   Foreground: a rack of test tubes. Hero: a scientist at a microscope with the jaw on the stage. Midground: a colleague with notes, fluorine test
//   glassware, a bench, filing cabinets, a lamp. Background: tiled wall, window, posters. Atmosphere: steam from a flask, a page turning.
// H06 payoff, MEDIUM (+10 deg, 48 deg FOV, slow arc). Location: a museum gallery today.
//   Foreground: a display rail. Hero: the glass case with the Piltdown pieces. Midground: visitors, other cases with skulls, benches.
//   Background: arches, windows, far cases. Atmosphere: visitors walking, light shafts.
import { renderer, THREE, SHOT, rnd, C, V, D, sm, mix, clamp, PAL, world, scene, hemi, sun, fill, camera, M, E, mesh, box, blob, canvasTex,
  person, walker, standPose, sitPose, walkPose, prop, run, hero, atmo } from './wbt_kit.js';
import { richSky, aim, wideLight, contrast, ground, crows } from './wbt_common.js';
import { shadowBox, folk, crowd, idlers, pick, puffs, vibrance, leafyTree, hills } from './wbt_hol.js';
import { holedWall, tex, planks, tiles, paneled, wallpaper, room, indoorLight, windowLight, windowOpen, terrace, table, chair, bookshelf, portrait, lampDesk, papers, bottleRow, rug, dust } from './wbt_room.js';

const S = SHOT;
window.SHOT_SIZE = { H01: 'close', H02: 'medium', H03: 'medium', H04: 'close', H05: 'medium', H06: 'medium' }[S] || 'medium';
let update = () => {};
const sweep = [];
camera.near = 0.02; camera.updateProjectionMatrix();

// ---------------------------------------------------------------- the bones
const stainM = new THREE.MeshStandardMaterial({ map: canvasTex(64, 64, (g) => { g.fillStyle = '#6B4226'; g.fillRect(0, 0, 64, 64); for (let i = 0; i < 160; i++) { g.fillStyle = pick(['#4A2C18', '#8C5A32', '#5A3A20', '#A8703F']); g.fillRect(rnd() * 64, rnd() * 64, 2 + rnd() * 4, 2 + rnd() * 3); } }), roughness: 0.6 });
const plasterM = new THREE.MeshStandardMaterial({ map: canvasTex(64, 64, (g) => { g.fillStyle = '#D9C8A0'; g.fillRect(0, 0, 64, 64); for (let i = 0; i < 220; i++) { g.fillStyle = pick(['rgba(150,120,80,0.35)', 'rgba(255,250,235,0.5)', 'rgba(120,90,60,0.3)']); g.fillRect(rnd() * 64, rnd() * 64, 1 + rnd() * 3, 1 + rnd() * 2); } g.strokeStyle = 'rgba(90,60,35,0.7)'; g.lineWidth = 1.5; for (let i = 0; i < 18; i++) { g.beginPath(); let x = rnd() * 64, y = rnd() * 64; g.moveTo(x, y); for (let k = 0; k < 5; k++) { x += (rnd() - 0.5) * 16; y += (rnd() - 0.5) * 16; g.lineTo(x, y); } g.stroke(); } }), roughness: 0.9 });
function skull(name = 'the Piltdown skull', s = 1, recon = true) { const g = prop(name, 0, 0); const k = new THREE.Group(); k.scale.setScalar(s); g.add(k); const base = recon ? plasterM : stainM; const dark = M('#2A1A10');
  const c = mesh(new THREE.SphereGeometry(0.1, 20, 14), base, 0, 0.13, -0.015, k); c.scale.set(0.8, 0.82, 1.0);
  for (const [ph, th, pl, tl] of [[0.2, 0.25, 1.3, 0.75], [2.3, 0.35, 1.1, 0.8], [3.9, 0.4, 1.1, 0.9], [5.2, 0.3, 0.9, 0.7], [1.4, 0.05, 1.0, 0.35], [4.6, 1.1, 0.9, 0.5], [0.9, 1.2, 0.7, 0.4]]) { const f = mesh(new THREE.SphereGeometry(0.102, 12, 8, ph, pl, th, tl), stainM, 0, 0.13, -0.015, k); f.scale.set(0.8, 0.82, 1.0); f.material.side = THREE.DoubleSide; }
  mesh(box(0.13, 0.025, 0.05), base, 0, 0.1, 0.07, k); const face = mesh(box(0.11, 0.06, 0.07), base, 0, 0.06, 0.06, k);
  for (const sd of [-1, 1]) { const e = mesh(new THREE.CircleGeometry(0.02, 10), dark, sd * 0.03, 0.078, 0.0965, k); mesh(box(0.025, 0.04, 0.05), base, sd * 0.06, 0.06, 0.055, k); }
  const nose = mesh(new THREE.CircleGeometry(0.012, 3), dark, 0, 0.052, 0.0965, k); nose.rotation.z = Math.PI / 2 * 3;
  for (let t = 0; t < 6; t++) mesh(box(0.012, 0.014, 0.01), M('#E8DCC0'), -0.03 + t * 0.012, 0.025, 0.09, k);
  const jaw = new THREE.Group(); jaw.position.set(0, 0.0, 0.035); k.add(jaw); const j = mesh(new THREE.TorusGeometry(0.048, 0.012, 6, 14, Math.PI), stainM, 0, 0.005, 0, jaw); j.rotation.x = Math.PI / 2; j.rotation.z = Math.PI; j.scale.y = 1.2;
  for (const sd of [-1, 1]) mesh(box(0.012, 0.05, 0.02), stainM, sd * 0.048, 0.03, -0.005, jaw);
  for (let t = 0; t < 7; t++) { const a = Math.PI * (0.12 + t * 0.127); mesh(box(0.009, 0.013, 0.009), M('#D9C9A0'), Math.cos(a) * 0.048, 0.017, Math.sin(a) * 0.055, jaw); }
  g.userData.jaw = jaw; g.userData.k = k; return g; }
function shard(parent, x, y, z, s = 0.05) { const m = mesh(new THREE.SphereGeometry(s, 8, 6, rnd() * 6, 0.9 + rnd() * 0.5, 0.4, 0.8), stainM, x, y, z, parent); m.material.side = THREE.DoubleSide; m.rotation.set(rnd() * 3, rnd() * 3, rnd() * 3); return m; }
const gent = (o = {}) => folk({ top: pick(['#2A2A2E', '#3B3A3A', '#33363B', '#4A3A2E']), bottom: pick(['#2A2A2E', '#33363B']), longHair: false, hair: pick([PAL.hair[0], PAL.hair[1], PAL.hair[5], PAL.hair[2]]), collar: '#F6F1E7', ...o });

// ---------------------------------------------------------------- H01 and H04: desk close-ups
if (S === 'H01' || S === 'H04') {
  const h04 = S === 'H04'; indoorLight({ hemi: h04 ? 1.3 : 1.2, sun: h04 ? 1.1 : 1.3, exp: h04 ? 1.2 : 1.1, bg: '#2E2620' }); vibrance(h04 ? 0.85 : 1.1); sun.position.set(-3, 5, 4);
  room(7, 6, 3.4, { wall: h04 ? wallpaper('#7A6A50', 'rgba(50,35,20,0.4)') : wallpaper('#B8A07A', 'rgba(110,70,40,0.35)'), floor: planks('#6E4A2E') });
  const desk = table(0, 0, 1.8, 0.9, 0.78, 0, '#7A4E2C', h04 ? 'workbench' : 'study desk');
  bookshelf(-1.2, -2.8, 0, 2.0, 2.4, 'bookshelf'); bookshelf(1.2, -2.8, 0, 2.0, 2.4, 'second bookshelf'); portrait(0, 2.2, -2.95, 0, 0.6, 0.8, 'portrait of a geologist');
  windowLight(-3.45, 1.8, -1, 1.2, 1.6, Math.PI / 2, h04 ? '#2E3A5A' : '#BFDDF0'); papers(desk, 0.55, 0.81, 0.15, 3, 0.3);
  { const mat = mesh(new THREE.PlaneGeometry(1.76, 0.86), new THREE.MeshStandardMaterial({ map: tex(512, 256, (g) => { g.fillStyle = h04 ? '#5A4630' : '#2E4A38'; g.fillRect(0, 0, 512, 256); for (let i = 0; i < 4000; i++) { g.fillStyle = pick(['rgba(0,0,0,0.12)', 'rgba(255,255,255,0.08)', 'rgba(90,60,30,0.2)']); g.fillRect(rnd() * 512, rnd() * 256, 1 + rnd() * 3, 1 + rnd() * 3); }
      for (let i = 0; i < 9; i++) { g.strokeStyle = `rgba(${h04 ? '70,40,15' : '30,30,30'},0.35)`; g.lineWidth = 3; g.beginPath(); g.arc(rnd() * 512, rnd() * 256, 10 + rnd() * 18, 0, 7); g.stroke(); } for (let i = 0; i < 14; i++) { g.fillStyle = h04 ? 'rgba(90,50,20,0.55)' : 'rgba(20,30,60,0.5)'; g.beginPath(); g.ellipse(rnd() * 512, rnd() * 256, 3 + rnd() * 12, 2 + rnd() * 8, rnd() * 3, 0, 7); g.fill(); }
      g.strokeStyle = 'rgba(0,0,0,0.45)'; g.lineWidth = 2; for (let k = -256; k < 512; k += 24) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k + 256, 256); g.stroke(); g.beginPath(); g.moveTo(k + 256, 0); g.lineTo(k, 256); g.stroke(); } g.strokeStyle = 'rgba(255,230,180,0.25)'; g.lineWidth = 1; for (let k = -256; k < 512; k += 24) { g.beginPath(); g.moveTo(k + 3, 0); g.lineTo(k + 259, 256); g.stroke(); }
      for (let i = 0; i < 3; i++) { g.save(); g.translate(30 + rnd() * 450, 20 + rnd() * 216); g.rotate((rnd() - 0.5) * 0.8); g.fillStyle = pick(['#F3E6C8', '#FFF8EA', '#EDE4CC']); g.fillRect(-26, -34, 52, 68); g.fillStyle = 'rgba(40,30,20,0.6)'; for (let l = 0; l < 9; l++) g.fillRect(-20, -28 + l * 7, 18 + rnd() * 22, 1.5); g.restore(); }
      g.strokeStyle = 'rgba(255,255,255,0.15)'; for (let i = 0; i < 40; i++) { g.beginPath(); const x = rnd() * 512, y = rnd() * 256; g.moveTo(x, y); g.lineTo(x + (rnd() - 0.5) * 60, y + (rnd() - 0.5) * 10); g.stroke(); } }, [3, 3]) }), 0, 0.807, 0); mat.rotation.x = -Math.PI / 2; mat.castShadow = false; }
  if (!h04) { // the reconstruction on its stand, tools around it
    const sk = skull('the Piltdown skull', 1.2); hero(sk); sk.position.set(0, 0.86, 0.05); sk.rotation.y = -0.5; const st = prop('velvet stand', 0, 0.05, 0, 0.79); mesh(new THREE.CylinderGeometry(0.1, 0.12, 0.07, 14), M('#7A2E3A'), 0, 0.035, 0, st);
    const cal = prop('brass calipers', 0.12, 0.38, 0.4, 0.8); for (const sd of [-1, 1]) { const a = mesh(box(0.012, 0.006, 0.3), M('#C9A040', { metalness: 0.8, roughness: 0.3 }), sd * 0.04, 0, 0, cal); a.rotation.y = sd * 0.25; }
    const mag = prop('magnifier', -0.05, 0.3, -0.5, 0.81); mesh(new THREE.TorusGeometry(0.06, 0.008, 6, 18), M('#C9A040', { metalness: 0.8 }), 0, 0, 0, mag).rotation.x = Math.PI / 2; mesh(box(0.02, 0.012, 0.14), M('#5A3A22'), 0, 0, 0.12, mag);
    const tray = prop('specimen tray', 0.05, -0.32, 0.1, 0.8); mesh(box(0.4, 0.03, 0.28), M('#D9C9A0'), 0, 0.015, 0, tray); for (let i = 0; i < 5; i++) { shard(tray, -0.14 + i * 0.07, 0.04, (i % 2 - 0.5) * 0.1, 0.03); mesh(box(0.05, 0.003, 0.025), M('#FFF8EA'), -0.14 + i * 0.07, 0.033, 0.1, tray); }
    const nb = prop('open notebook', 0.3, 0.12, 0.5, 0.8); mesh(box(0.42, 0.02, 0.3), M('#2E4566'), 0, 0.01, 0, nb); const pg = mesh(new THREE.PlaneGeometry(0.4, 0.28), new THREE.MeshStandardMaterial({ map: canvasTex(256, 180, (g) => { g.fillStyle = '#E2D2AE'; g.fillRect(0, 0, 256, 180); g.fillStyle = '#A8906A'; g.fillRect(126, 0, 4, 180); g.fillStyle = 'rgba(20,30,60,0.9)'; for (let c = 0; c < 2; c++) for (let l = 0; l < 22; l++) g.fillRect(10 + c * 130, 8 + l * 7.5, 30 + rnd() * 80, 2.5); g.strokeStyle = '#6B4226'; g.lineWidth = 2; g.beginPath(); g.ellipse(190, 60, 34, 28, 0, Math.PI, 0); g.lineTo(224, 80); g.lineTo(160, 86); g.closePath(); g.stroke(); }) }), 0, 0.022, 0, nb); pg.rotation.x = -Math.PI / 2;
    lampDesk(-0.25, 0.8, -0.3, 'desk lamp'); const ink = prop('inkwell and pen', 0.25, -0.15, 0, 0.8); mesh(new THREE.CylinderGeometry(0.03, 0.035, 0.05, 10), M('#1E2228'), 0, 0.025, 0, ink); mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.16, 5), M('#8C3A2E'), 0.02, 0.08, 0, ink).rotation.z = 0.4;
    sweep.push(dust([-1, 0.8, -1, 1, 2.2, 1]));
    update = (t, u, e) => { sweep.forEach((f) => f(t)); sk.rotation.y = -0.5 + 0.25 * e; camera.position.set(mix(0.22, 0.16, e), mix(1.25, 1.15, e), mix(1.05, 0.8, e)); camera.lookAt(0, 0.9, 0); camera.fov = 46; camera.updateProjectionMatrix(); };
  } else { // the forgery bench: a jaw in a vice, a file on a tooth, stain beaker, drying shards
    const cloth = prop('work cloth', 0, 0, 0.2, 0.8); mesh(box(0.5, 0.004, 0.4), M('#D9C9A0'), 0, 0.002, 0, cloth);
    const sk = skull('the orangutan jaw', 2.2, false); hero(sk); sk.userData.k.children.forEach((c) => { if (c !== sk.userData.jaw) c.visible = false; }); sk.position.set(0, 0.8, -0.07); sk.rotation.y = 0.1;
    const file = prop('metal file', 0.05, 0.05, 0, 0.86); const fm = mesh(box(0.014, 0.006, 0.24), M('#8C949C', { metalness: 0.8, roughness: 0.4 }), 0, 0, 0, file); mesh(box(0.028, 0.022, 0.11), M('#A8703F'), 0, 0, 0.16, file);
    const bk = prop('beaker of brown stain', -0.12, -0.32, 0, 0.8); mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.14, 14, 1, true), M('#DCE8EE', { transparent: true, opacity: 0.4, side: THREE.DoubleSide }), 0, 0.07, 0, bk); mesh(new THREE.CylinderGeometry(0.056, 0.056, 0.09, 14), M('#5A3418', { roughness: 0.2 }), 0, 0.045, 0, bk);
    const br = prop('brush', -0.05, 0.22, 0.8, 0.8); mesh(box(0.012, 0.012, 0.2), M('#A8703F'), 0, 0.01, 0, br); mesh(box(0.02, 0.014, 0.04), M('#3B2A20'), 0, 0.01, -0.11, br);
    const dry = prop('stained shards drying', 0.12, 0.33, 0.3, 0.8); mesh(box(0.36, 0.003, 0.26), M('#F3E6C8'), 0, 0.002, 0, dry); for (let i = 0; i < 6; i++) shard(dry, -0.13 + (i % 3) * 0.12, 0.02, (i < 3 ? -0.06 : 0.06), 0.035);
    const dish = prop('dish with a chimpanzee tooth', 0.18, -0.18, 0, 0.8); mesh(new THREE.CylinderGeometry(0.06, 0.05, 0.015, 14), M('#F6F1E7'), 0, 0.008, 0, dish); mesh(box(0.012, 0.02, 0.012), M('#D9C9A0'), 0, 0.025, 0, dish);
    const cdl = prop('candle', 0.1, -0.42, 0, 0.8); mesh(new THREE.CylinderGeometry(0.02, 0.022, 0.16, 10), M('#F3E6C8'), 0, 0.08, 0, cdl); const flame = mesh(new THREE.SphereGeometry(0.012, 8, 6), E('#FFC060', 3), 0, 0.18, 0, cdl); flame.scale.y = 2; const cl = new THREE.PointLight(C('#FFB860'), 3.5, 3, 1.4); cl.position.set(0.1, 1.05, -0.42); scene.add(cl); atmo('candle flicker');
    const jars = prop('shelf of jars', 0, -1.4, 0, 1.2); mesh(box(2, 0.04, 0.3), M('#5A3A22'), 0, 0, 0, jars); bottleRow(jars, -0.9, 0.02, 0, 18, ['#8C5A32', '#5A3418', '#2E4566', '#7DBA4E', '#D9C9A0']);
    const filings = []; for (let i = 0; i < 20; i++) { const f = mesh(box(0.004, 0.004, 0.004), M('#D9C9A0'), 0, 0, 0); f.castShadow = false; filings.push(f); } atmo('filings falling');
    update = (t, u, e) => { file.position.set(0.06 + 0.03 * Math.sin(t * 7), 0.86, 0.02); file.rotation.set(0.25, 1.1, 0); cl.intensity = 3.2 + 0.5 * Math.sin(t * 13) * Math.sin(t * 7.3); flame.scale.x = 1 + 0.15 * Math.sin(t * 17);
      filings.forEach((f, k) => { const p = (t * 0.6 + k / 20) % 1; f.position.set(0.02 + (k % 5) * 0.01, 0.86 - p * 0.06, 0.03 + (k % 3) * 0.01); });
      camera.position.set(mix(0.2, 0.14, e), mix(1.3, 1.22, e), mix(1.0, 0.82, e)); camera.lookAt(0, 0.84, -0.05); camera.fov = 48; camera.updateProjectionMatrix(); };
  }
}

// ---------------------------------------------------------------- H02: the gravel pit at Piltdown
if (S === 'H02') {
  richSky(['#3A82CC', '#5A9ADC', '#8CBDE6', '#CFE2EE'], 700); scene.fog = new THREE.Fog(C('#D6E4EA'), 120, 700); wideLight(); hemi.intensity = 1.2; renderer.toneMappingExposure = 1.22; contrast(0.3); vibrance(0.85);
  const CAM = V(2.8, 1.75, 3.6), TGT = V(0.0, 1.35, 0.0), at = aim(CAM, TGT); shadowBox(0, -10, 40, [0.5, 1, 0.6]);
  ground(tex(256, 256, (g) => { g.fillStyle = '#7FA05A'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 3000; i++) { g.fillStyle = pick(['#6E8E4A', '#8FB06A', '#5E7E3A', '#9AB870']); g.fillRect(rnd() * 256, rnd() * 256, 2, 3 + rnd() * 4); } }, [60, 60]), 600, 600);
  const pit = mesh(new THREE.CircleGeometry(7, 24), new THREE.MeshStandardMaterial({ map: tex(128, 128, (g) => { g.fillStyle = '#B08A5A'; g.fillRect(0, 0, 128, 128); for (let i = 0; i < 900; i++) { g.fillStyle = pick(['#8C6A42', '#C9A26B', '#7A5A34', '#D9B88A', '#6E5A44']); g.beginPath(); g.arc(rnd() * 128, rnd() * 128, 1 + rnd() * 2, 0, 7); g.fill(); } }, [5, 5]) }), 0, 0.02, 0); pit.rotation.x = -Math.PI / 2;
  for (let i = 0; i < 9; i++) { const a = rnd() * 6.28; const g = prop('gravel heap', Math.cos(a) * (5 + rnd() * 2), Math.sin(a) * (5 + rnd() * 2) - 2); const m = mesh(blob(0.9 + rnd() * 0.6, 1, 0.25), M(pick(['#B08A5A', '#9A7A4E', '#C9A26B']), { flatShading: true }), 0, 0, 0, g); m.scale.y = 0.5; }
  const dawson = gent({ hat: 'fedora', hatCol: '#2A2A2A', height: 1.8, top: '#4A4234', bottom: '#4A4234' }); hero(dawson); dawson.position.set(0.3, 0, 0.5); dawson.rotation.y = Math.atan2(CAM.x - 0.3, CAM.z - 0.5) - 0.3;
  const frag = mesh(box(0.06, 0.04, 0.05), stainM, 0, -0.04, 0.05, dawson.userData.arms[1].userData.hand);
  const lab = folk({ top: '#8C847A', bottom: '#5A4632', hat: 'fedora', hatCol: '#5A4632', longHair: false }); lab.position.set(-2.2, 0, -1.2); lab.rotation.y = 0.9; const pick1 = mesh(box(0.04, 0.9, 0.04), M('#8A6A44'), 0, -0.4, 0.1, lab.userData.arms[0].userData.hand); mesh(box(0.5, 0.05, 0.05), M('#6E747C'), 0, -0.85, 0.1, lab.userData.arms[0].userData.hand);
  const sieve = prop('sieve on a trestle', ...at(3.0, -0.55), 0.4); mesh(box(0.8, 0.05, 0.6), M('#8A6A44'), 0, 0.75, 0, sieve); mesh(box(0.7, 0.01, 0.5), M('#6E747C', { metalness: 0.5, wireframe: false }), 0, 0.77, 0, sieve); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) mesh(box(0.04, 0.75, 0.04), M('#8A6A44'), a * 0.35, 0.37, b * 0.25, sieve); for (let i = 0; i < 20; i++) mesh(new THREE.SphereGeometry(0.02, 5, 4), M(pick(['#8C6A42', '#C9A26B'])), (rnd() - 0.5) * 0.6, 0.79, (rnd() - 0.5) * 0.4, sieve);
  const spade = prop('spade in the gravel', ...at(4.2, 0.6), 0.2); mesh(box(0.04, 1.0, 0.04), M('#8A6A44'), 0, 0.6, 0, spade).rotation.z = 0.2; mesh(box(0.2, 0.25, 0.02), M('#6E747C', { metalness: 0.5 }), -0.02, 0.1, 0, spade);
  { const g = prop('bucket and trowel', ...at(1.75, 0.45)); mesh(new THREE.CylinderGeometry(0.14, 0.11, 0.26, 12), M('#6E747C', { metalness: 0.5 }), 0, 0.13, 0, g); mesh(box(0.06, 0.02, 0.22), M('#8A6A44'), 0.2, 0.02, 0, g); }
  { const g = prop('gravel sack', ...at(2.1, -0.7)); mesh(blob(0.22, 1, 0.15), M('#C9B48C'), 0, 0.2, 0, g).scale.set(1, 1.3, 0.9); }
  { const a2 = aim(V(2.4, 1.75, 3.0), TGT); const g = prop('pickaxe in the gravel', ...a2(1.7, -0.45), 0.6); mesh(box(0.04, 0.9, 0.04), M('#8A6A44'), 0, 0.35, 0, g).rotation.z = 0.5; mesh(box(0.45, 0.05, 0.05), M('#6E747C', { metalness: 0.5 }), -0.2, 0.75, 0, g).rotation.z = 0.5; }
  const wb = prop('wheelbarrow', -1.0, -2.6, 0.6); mesh(box(0.7, 0.3, 0.9), M('#8A6A44'), 0, 0.45, 0, wb); mesh(new THREE.CylinderGeometry(0.18, 0.18, 0.06, 10), M('#3B2A20'), 0, 0.18, 0.55, wb).rotation.z = Math.PI / 2;
  for (let i = 0; i < 14; i++) { const [x, z] = at(16 + rnd() * 30, (rnd() - 0.5) * 2.4); leafyTree(x, z, 0.9 + rnd() * 0.5); }
  for (let k = 0; k < 6; k++) { const [x, z] = at(11 + k * 0.4, -1 + k * 0.4); const h = prop('hedgerow', x, z); for (let q = 0; q < 5; q++) mesh(blob(0.7, 1, 0.3), M(pick(['#4F7A3A', '#5E8A44', '#3F6A30'])), q * 0.9, 0.6, 0, h); }
  { const [x, z] = at(70, 0.2); const mh = prop('Barkham Manor', x, z, 0.3); mesh(box(16, 7, 8), M('#C9B48C'), 0, 3.5, 0, mh); const r = mesh(new THREE.ConeGeometry(11, 4, 4), M('#8C3A2E'), 0, 9, 0, mh); r.rotation.y = Math.PI / 4; r.scale.z = 0.55; for (let k = 0; k < 5; k++) mesh(box(1, 1.4, 0.1), M('#3A4A5A'), -6 + k * 3, 4, 4.05, mh); mesh(box(1, 3, 1), M('#8C3A2E'), 5, 11, 0, mh); }
  for (let i = 0; i < 10; i++) { const [x, z] = at(30 + rnd() * 40, (rnd() - 0.5) * 2); const sh = prop('sheep', x, z, rnd() * 6); mesh(blob(0.45, 1, 0.2), M('#F1EEE6'), 0, 0.55, 0, sh).scale.set(1.3, 0.9, 0.9); mesh(box(0.2, 0.22, 0.25), M('#33363B'), 0.55, 0.65, 0, sh); }
  hills(TGT.x - 100, TGT.z - 200, 120, 8);
  { const [x, z] = at(6, 0.3); const goose = prop('goose', x, z, 2.2); mesh(blob(0.18, 1, 0.1), M('#F6F1E7'), 0, 0.25, 0, goose).scale.set(1.5, 1, 1); mesh(box(0.05, 0.25, 0.05), M('#F6F1E7'), 0.22, 0.42, 0, goose); mesh(box(0.08, 0.03, 0.04), M('#E08A2E'), 0.28, 0.54, 0, goose); }
  puffs(at, CAM.y, 0, 30, 220, 700, 3, 40); sweep.push(crows(6, V(-40, 18, -50), V(40, 22, -20), 0.3, 7, 0));
  const dustG = []; for (let i = 0; i < 40; i++) { const d = mesh(blob(0.06, 0, 0.3), M('#C9A26B', { transparent: true, opacity: 0.5 }), 0, 0, 0); d.castShadow = false; dustG.push(d); } atmo('gravel dust');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); standPose(dawson, t); dawson.userData.arms[1].rotation.x = -1.7 + 0.1 * Math.sin(t); dawson.userData.hd.rotation.x = 0.15; standPose(lab, t); lab.userData.arms[0].rotation.x = -1.2 + 1.0 * Math.abs(Math.sin(t * 2)); lab.userData.body.rotation.x = 0.2 + 0.15 * Math.abs(Math.sin(t * 2));
    dustG.forEach((d, k) => { const p = (t * 0.3 + k / 40) % 1; d.position.set(-2.2 + 0.6 * Math.sin(k), 0.1 + p * 1.2, -0.8 + 0.5 * Math.cos(k * 2)); d.scale.setScalar(0.5 + p * 1.5); });
    camera.position.set(mix(CAM.x, CAM.x - 0.4, e), CAM.y, mix(CAM.z, CAM.z - 0.6, e)); camera.lookAt(TGT); camera.fov = 50; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- H03: the Geological Society meeting
if (S === 'H03') {
  indoorLight({ hemi: 2.4, sun: 2.0, exp: 2.05, bg: '#BFD3E0' }); vibrance(0.8); sun.position.set(-6, 10, 2);
  room(14, 14, 6, { wall: paneled('#9A6A44', [8, 3]), lower: paneled('#5A3A22'), floor: planks('#7A5434', [10, 10]), noBack: true }); holedWall(-7, 14, 6, [[-4.5, 3.6, 1.8, 3], [0, 3.6, 1.8, 3], [4.5, 3.6, 1.8, 3]], new THREE.MeshStandardMaterial({ map: paneled('#9A6A44', [4, 2]) }));
  for (const x of [-4.5, 0, 4.5]) { windowOpen(x, 3.6, -6.98, 1.8, 3); } terrace(-2, -24, 0, 4); terrace(10, -30, -0.2, 3, 'second terrace'); terrace(-14, -32, 0.2, 3, 'far terrace'); { const sp = prop('church spire', 3, -42); mesh(box(4, 16, 4), M('#C9B48C'), 0, 8, 0, sp); mesh(new THREE.ConeGeometry(2.6, 10, 4), M('#6E747C'), 0, 21, 0, sp); } { const sp = prop('chimney stacks', -4, -20); for (let k = 0; k < 4; k++) mesh(box(0.6, 2, 0.6), M('#7A4A3A'), k * 1.2, 12, 0, sp); } { const sl = new THREE.Mesh(new THREE.PlaneGeometry(60, 30), M('#8C847A')); sl.rotation.x = -Math.PI / 2; sl.position.set(0, -0.5, -22); world.add(sl); }
  for (const [x, y] of [[-6.95, 3.6], [6.95, 3.6]]) portrait(x, y, 0, x < 0 ? Math.PI / 2 : -Math.PI / 2, 1.0, 1.3, 'fellow portrait');
  portrait(-6.95, 3.6, -3.5, Math.PI / 2, 0.9, 1.2, 'founder portrait'); portrait(6.95, 3.6, -3.5, -Math.PI / 2, 0.9, 1.2, 'president portrait');
  const bb = prop('blackboard with skull drawings', 3.2, -6.7, 0, 1.9); mesh(box(2.6, 1.6, 0.06), new THREE.MeshStandardMaterial({ map: canvasTex(256, 160, (g) => { g.fillStyle = '#2E3A34'; g.fillRect(0, 0, 256, 160); g.strokeStyle = '#E8E4DA'; g.lineWidth = 3; g.beginPath(); g.ellipse(70, 70, 45, 38, 0, Math.PI, 0); g.lineTo(115, 100); g.lineTo(40, 110); g.closePath(); g.stroke(); g.beginPath(); g.ellipse(180, 72, 40, 34, 0.2, Math.PI, 0); g.stroke(); for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(150, 120 + k * 5); g.lineTo(230 - k * 8, 120 + k * 5); g.stroke(); } }) }), 0, 0, 0, bb); mesh(box(2.7, 0.08, 0.12), M('#5A3A22'), 0, -0.84, 0.04, bb);
  const lect = prop('lectern', -0.6, -4.6, 0); mesh(box(0.7, 1.15, 0.5), M('#5A3A22'), 0, 0.57, 0, lect); mesh(box(0.75, 0.05, 0.55), M('#7A4E2C'), 0, 1.17, 0.04, lect).rotation.x = 0.2;
  const ptable = table(1.2, -4.8, 1.6, 0.7, 0.8, 0, '#7A4E2C', 'table with the pieces'); for (let i = 0; i < 5; i++) shard(ptable, -0.5 + i * 0.25, 0.85, 0, 0.05);
  const bust = skull('the dawn-man reconstruction', 3.6); hero(bust); bust.position.set(1.2, 0.95, -4.8); bust.rotation.y = 0.4;
  const wood = gent({ height: 1.78, hair: PAL.hair[5] }); wood.position.set(-0.6, 0, -5.2); wood.rotation.y = 0.15; atmo('the speaker gesturing');
  const audience = []; for (let r = 0; r < 5; r++) for (let c = 0; c < 7; c++) { if (rnd() < 0.15) continue; const x = -4.2 + c * 1.4 + (r % 2) * 0.3, z = -2.2 + r * 1.3; chair(x, z, Math.PI, '#5A2E2E', 'audience chair'); const p = gent(); p.position.set(x, 0, z + 0.05); p.rotation.y = Math.PI; p.userData.seat = rnd(); audience.push(p); }
  { const ch = prop('chandelier', 0, 0, 0, 4.8); mesh(new THREE.TorusGeometry(0.8, 0.04, 6, 20), M('#B08A3A', { metalness: 0.7 }), 0, 0, 0, ch).rotation.x = Math.PI / 2; for (let k = 0; k < 8; k++) mesh(new THREE.SphereGeometry(0.08, 8, 6), E('#FFE2B0', 1.8), Math.cos(k * 0.785) * 0.8, 0.1, Math.sin(k * 0.785) * 0.8, ch); const l = new THREE.PointLight(C('#FFE2B0'), 12, 14, 1.4); l.position.set(0, 4.5, 0); scene.add(l); }
  for (const [x, z] of [[-6.5, -6.5], [6.5, -6.5]]) { const g = prop('gas lamp', x, z, 0, 2.6); mesh(new THREE.SphereGeometry(0.15, 10, 8), E('#FFE2B0', 1.5), 0, 0, 0.2, g); } atmo('gas lamps flicker');
  { const hc = chair(-1.2, 5.4, Math.PI, '#5A2E2E', 'empty chair with a top hat'); mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.2, 12), M('#1E1A16'), 0, 0.58, 0, hc); }
  sweep.push(dust([-5, 1.5, -6, 5, 5, 4]));
  update = (t, u, e) => { sweep.forEach((f) => f(t)); audience.forEach((p, k) => { sitPose(p, t + k); p.userData.hd.rotation.y = sm(2 + p.userData.seat * 3, 3 + p.userData.seat * 3, t) * (k % 2 ? 0.4 : -0.4) * (t > 5.5 ? 0 : 1); });
    standPose(wood, t); wood.userData.arms[0].rotation.x = -1.2 - 0.3 * Math.sin(t * 1.4); wood.userData.arms[0].rotation.z = 0.5; wood.userData.hd.rotation.y = -0.3 + 0.3 * Math.sin(t * 0.7);
    camera.position.set(mix(1.4, 1.0, e), mix(2.2, 2.0, e), mix(6.6, 4.8, e)); camera.lookAt(0.5, 1.6, -4.8); camera.fov = 48; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- H05: the 1953 laboratory
if (S === 'H05') {
  indoorLight({ hemi: 1.6, sun: 1.3, exp: 1.2, bg: '#9FC8E8', sky: '#FFF6E8', ground: '#7A8A8A' }); vibrance(1.6); sun.position.set(-4, 8, 4);
  room(10, 24, 3.6, { wall: tiles('#CFE2DC', '#BFD6CE', [14, 6]), lower: tiles('#1E9AA8', '#2A8C9A', [14, 2]), floor: tiles('#A8703F', '#8C5A32', [12, 24]), ceil: '#F1EEE6', noBack: true }); holedWall(-12, 10, 3.6, [[-2.5, 1.9, 1.8, 1.8], [2.5, 1.9, 1.8, 1.8]], new THREE.MeshStandardMaterial({ map: tiles('#CFE2DC', '#BFD6CE', [8, 3]) })); windowOpen(-2.5, 1.9, -12.02, 1.8, 1.8); windowOpen(2.5, 1.9, -12.02, 1.8, 1.8, 0, 'second lab window'); terrace(0, -26, 0, 4); for (const [x, c, nm] of [[0, '#B65E48', 'far notice board'], [-4.2, '#F2B53A', 'far door'], [4.2, '#2E4566', 'far poster']]) { const g = prop(nm, x, -11.9, 0, nm === 'far door' ? 1.0 : 1.9); mesh(box(nm === 'far door' ? 1.0 : 1.2, nm === 'far door' ? 2.0 : 0.9, 0.05), M(c), 0, 0, 0, g); }
  for (const z of [-6, -9]) { const b = table(0, z, 3.2, 0.9, 0.92, 0, '#3E434B', 'far lab bench'); bottleRow(b, -1.2, 0.92, 0, 14); } { const fc = prop('fume cupboard', 3.6, -10.5, 0); mesh(box(1.6, 2.2, 0.9), M('#6E8496'), 0, 1.1, 0, fc); mesh(box(1.4, 0.9, 0.02), M('#DCECF2', { transparent: true, opacity: 0.4 }), 0, 1.5, 0.46, fc); }
  for (const x of [-2.5, 2.5]) { for (const z of [0, -5, -10]) mesh(box(1.4, 0.08, 0.2), E('#F6FAFF', 1.4), x, 3.52, z).castShadow = false; }
  windowLight(-4.45, 1.9, -1.5, 1.4, 1.5, Math.PI / 2, '#9FC8E8'); windowLight(-4.45, 1.9, 1.2, 1.4, 1.5, Math.PI / 2, '#9FC8E8');
  const bench = table(0, -1.6, 3.2, 0.9, 0.92, 0, '#3E434B', 'lab bench'); const scope = prop('microscope', -0.3, -1.6, Math.PI + 0.3, 0.92); mesh(box(0.16, 0.03, 0.2), M(PAL.charcoal), 0, 0.015, 0, scope); const arm = mesh(box(0.05, 0.3, 0.06), M(PAL.charcoal), 0, 0.17, -0.07, scope); arm.rotation.x = -0.25; mesh(new THREE.CylinderGeometry(0.025, 0.03, 0.22, 10), M('#B9BEC4', { metalness: 0.6 }), 0, 0.3, 0.0, scope).rotation.x = 0.35; mesh(box(0.12, 0.012, 0.1), M('#B9BEC4', { metalness: 0.6 }), 0, 0.12, 0.02, scope);
  const jaw = skull('the jaw under the microscope', 1.0, false); jaw.userData.k.children.forEach((c) => { if (c !== jaw.userData.jaw) c.visible = false; }); jaw.position.set(-0.3, 1.04, -1.58);
  const sci = gent({ top: '#F6F1E7', bottom: '#33363B', hair: PAL.hair[1] }); hero(sci); sci.position.set(-0.3, 0, -2.25); sci.rotation.y = 0; const stool = chair(-0.3, -2.4, 0, '#3E434B', 'lab stool');
  const col = gent({ top: '#F6F1E7', bottom: PAL.navy, hair: PAL.hair[5] }); col.position.set(1.0, 0, -2.3); col.rotation.y = -0.5; const clip = mesh(box(0.22, 0.3, 0.02), M('#A8703F'), 0, -0.05, 0.06, col.userData.arms[1].userData.hand); atmo('a page turning');
  const glass = prop('fluorine test glassware', 0.9, -1.75, 0, 0.92); for (let i = 0; i < 4; i++) { mesh(new THREE.CylinderGeometry(0.05, 0.08, 0.2, 10), M('#DCECF2', { transparent: true, opacity: 0.5 }), i * 0.18, 0.1, 0, glass); mesh(new THREE.CylinderGeometry(0.06, 0.075, 0.08, 10), M(pick(['#2FB3A6', '#F2B53A', '#B65E48'])), i * 0.18, 0.04, 0, glass); }
  const burner = prop('bunsen burner and flask', 1.4, -1.5, 0, 0.92); mesh(new THREE.CylinderGeometry(0.02, 0.04, 0.15, 8), M('#B9BEC4'), 0, 0.075, 0, burner); mesh(new THREE.SphereGeometry(0.08, 12, 10), M('#DCECF2', { transparent: true, opacity: 0.5 }), 0, 0.3, 0, burner); const steam = []; for (let k = 0; k < 10; k++) { const s = mesh(new THREE.SphereGeometry(0.03, 6, 5), M('#FFFFFF', { transparent: true, opacity: 0.5 }), 0, 0, 0, burner); s.castShadow = false; steam.push(s); } atmo('steam from the flask');
  const rack = prop('test-tube rack', 0.75, 0.2, 0, 0); const rt = table(0.75, 0.2, 0.8, 0.5, 0.92, 0, '#3E434B', 'side bench'); mesh(box(0.4, 0.06, 0.1), M('#A8703F'), 0, 1.0, 0, rack); for (let i = 0; i < 6; i++) mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.16, 6), M(pick(['#2FB3A6', '#F2B53A', '#DCECF2', '#B65E48'])), -0.15 + i * 0.06, 1.08, 0, rack);
  for (let k = 0; k < 3; k++) { const fc = prop('filing cabinet', 4.6, -4.5 + k * 0.7, -Math.PI / 2); mesh(box(0.6, 1.3, 0.6), M('#6E8496'), 0, 0.65, 0, fc); for (let d = 0; d < 3; d++) mesh(box(0.4, 0.04, 0.02), M('#B9BEC4'), 0, 0.3 + d * 0.4, 0.31, fc); }
  for (const [x, c] of [[-2.4, '#2E4566'], [-1.0, '#8C3A2E'], [2.4, '#2A8C9A']]) { const ps = prop('chart on the wall', -4.95, -3 + x, Math.PI / 2, 2.2); mesh(new THREE.PlaneGeometry(0.8, 1.0), new THREE.MeshStandardMaterial({ map: canvasTex(64, 80, (g) => { g.fillStyle = '#F6F1E7'; g.fillRect(0, 0, 64, 80); g.fillStyle = c; g.fillRect(6, 6, 52, 30); for (let l = 0; l < 6; l++) g.fillRect(6, 44 + l * 6, 30 + (l * 17) % 22, 2); }) }), 0, 0, 0, ps); }
  const shelf = prop('reagent shelf', 4.95, -1.5, -Math.PI / 2, 1.6); mesh(box(3, 0.04, 0.25), M('#8C847A'), 0, 0, 0, shelf); bottleRow(shelf, -1.4, 0.02, 0, 26);
  update = (t, u, e) => { sitPose(sci, t); sci.userData.body.rotation.x = 0.3; sci.userData.hd.rotation.x = 0.25 - 0.3 * sm(4.5, 5.5, t); sci.userData.arms.forEach((a) => (a.rotation.x = -1.3)); standPose(col, t); col.userData.arms[1].rotation.x = -1.1; col.userData.hd.rotation.x = 0.3; col.userData.hd.rotation.y = 0.2 * Math.sin(t * 0.6);
    steam.forEach((s, k) => { const p = (t * 0.4 + k / 10) % 1; s.position.set(0.03 * Math.sin(k + t), 0.4 + p * 0.5, 0); s.scale.setScalar(0.6 + p * 1.6); s.material.opacity = 0.5 * (1 - p); });
    camera.position.set(mix(1.5, 1.2, e), 1.6, mix(1.6, 1.0, e)); camera.lookAt(-0.1, 1.2, -2.0); camera.fov = 46; camera.updateProjectionMatrix(); };
}

// ---------------------------------------------------------------- H06: a museum gallery today
if (S === 'H06') {
  indoorLight({ hemi: 1.7, sun: 1.6, exp: 1.3, bg: '#E8E0D0', sky: '#FFF6EA', ground: '#A89A88' }); vibrance(1.0); sun.position.set(-4, 12, 6);
  room(14, 30, 7, { wall: tex(128, 128, (g) => { g.fillStyle = '#D9C9A8'; g.fillRect(0, 0, 128, 128); g.fillStyle = '#C4B08C'; for (let y = 0; y < 128; y += 16) g.fillRect(0, y, 128, 2); for (let x = 0; x < 128; x += 32) for (let y = 0; y < 128; y += 16) g.fillRect(x + (y / 16 % 2) * 16, y, 2, 16); }, [10, 4]), lower: paneled('#5A3A22', [10, 1]), floor: tiles('#B8A88E', '#8C7A62', [8, 18]), open: true });
  for (let k = 0; k < 5; k++) { const z = -12 + k * 5; for (const sd of [-1, 1]) { const g = prop('stone arch pier', sd * 6.6, z); mesh(box(0.8, 7, 0.8), M('#C4B08C'), 0, 3.5, 0, g); } const a = prop('arch', 0, z, 0, 6.6); const ar = mesh(new THREE.TorusGeometry(6.6, 0.3, 6, 24, Math.PI), M('#C4B08C'), 0, -0.6, 0, a); ar.scale.y = 0.15; }
  for (let k = 0; k < 4; k++) windowLight(-6.95, 4.4, -10 + k * 6, 1.6, 2.4, Math.PI / 2, '#BFDDF0');
  const caseM = new THREE.MeshStandardMaterial({ map: paneled('#6E4A2E', [2, 1]) }); const showcase = (x, z, ry, name, fill = 3, isHero = false) => { const g = prop(name, x, z, ry); mesh(box(1.6, 0.9, 0.9), caseM, 0, 0.45, 0, g); mesh(box(1.5, 0.02, 0.8), M('#7A2E3A'), 0, 0.91, 0, g);
    const gl = mesh(box(1.6, 0.8, 0.9), new THREE.MeshPhysicalMaterial({ color: C('#DCECF2'), transparent: true, opacity: 0.18, roughness: 0.05 }), 0, 1.31, 0, g); gl.castShadow = false; for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) mesh(box(0.03, 0.8, 0.03), M('#B08A3A', { metalness: 0.6 }), a * 0.79, 1.31, b * 0.44, g);
    for (let i = 0; i < fill; i++) { const s = skull(name + ' skull ' + i, isHero ? 1.4 : 1.2, !isHero || i === 1); s.removeFromParent(); g.add(s); s.position.set(-0.5 + i * 0.5, 0.92, 0); s.userData.prop = false; }
    mesh(box(0.3, 0.12, 0.01), M('#F6F1E7'), 0.5, 0.97, 0.36, g).rotation.x = -0.6; return g; };
  const hc = showcase(0, 0, 0, 'the Piltdown case', 3, true); hero(hc);
  showcase(-4.5, -4, 0.5, 'hominid skull case'); showcase(4.5, -4, -0.5, 'fossil case'); showcase(-4.5, -10, 0.3, 'far case'); showcase(4.5, -11, -0.3, 'second far case'); showcase(0, -16, 0, 'end case');
  for (const [x, z, c] of [[1.9, -3.2, '#C9C3B8'], [-2.2, -2.4, '#8C847A'], [-1.6, -4.2, '#B9B4AC'], [1.7, -5.6, '#8C847A'], [-0.2, -7.4, '#C9C3B8'], [-1.9, -9.5, '#B9B4AC'], [1.5, -10.5, '#8C847A']]) { const g = prop('bust on a plinth', x, z); mesh(box(0.5, 1.1, 0.5), M('#E8E0D0'), 0, 0.55, 0, g); mesh(blob(0.18, 1, 0.1), M(c), 0, 1.3, 0, g); mesh(box(0.3, 0.12, 0.25), M(c), 0, 1.12, 0, g); }
  { const g = prop('display rail', 0.4, 2.0, 0); for (let k = -2; k <= 2; k++) mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.9, 8), M('#B08A3A', { metalness: 0.7 }), k * 0.8, 0.45, 0, g); mesh(box(3.3, 0.04, 0.04), M('#B08A3A', { metalness: 0.7 }), 0, 0.9, 0, g); }
  for (const [x, z] of [[-4.6, 4.5], [4.6, -7.5]]) { const g = prop('gallery bench', x, z); mesh(box(2, 0.08, 0.5), M('#7A4E2C'), 0, 0.45, 0, g); for (const sx of [-0.8, 0.8]) mesh(box(0.08, 0.45, 0.45), M(PAL.charcoal), sx, 0.22, 0, g); }
  for (let k = 0; k < 3; k++) { const g = prop('gallery banner', -6.9, -8 + k * 6, Math.PI / 2, 5.6); mesh(box(1.2, 2.2, 0.03), M([PAL.teal, '#8C3A2E', '#2E4566'][k]), 0, 0, 0, g); }
  sweep.push(crowd([[-2.8, 6.5, -2.8, -14], [2.8, -14, 2.8, 6.5]], 3, 'visitors walking'));
  const viewers = idlers([[-0.6, 1.0, Math.PI], [0.7, 1.1, Math.PI + 0.3], [-5.2, -2.6, 2.6], [-1.0, -5.8, 0.6], [1.0, -8.6, -0.4]]); sweep.push(viewers.upd);
  for (let i = 0; i < 3; i++) { const sh = mesh(box(1.2, 9, 1.2), new THREE.MeshBasicMaterial({ color: C('#FFF6DC'), transparent: true, opacity: 0.07, depthWrite: false }), -4 + i * 1.5, 3.5, -8 + i * 6); sh.rotation.z = -0.5; sh.castShadow = false; } atmo('light shafts');
  update = (t, u, e) => { sweep.forEach((f) => f(t)); const a = D(mix(-8, 4, e)); camera.position.set(Math.sin(a) * 3.6 + 0.6, 1.7, Math.cos(a) * 3.6 + 0.4); camera.lookAt(0, 1.15, 0); camera.fov = 48; camera.updateProjectionMatrix(); };
}

run(update);
