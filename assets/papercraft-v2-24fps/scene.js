// 잘.의.정.바 × papercraft — Day 24 「소아 고열과 열성경련」 · a paper pop-up street with a 119 ambulance
//
// PAPER SPEC (references/look.md / palettes.md)
// BRIEF      the Day 24 column told as a paper pop-up street: a printed road runs from the near edge to a hospital; a
//            paper ambulance (119) drives stop to stop and, as it passes, the people, props and memo cards spring up on
//            their hinges. Four stops = the four beats of the column. Must-haves: the 119 van, hinge pop-ups on its
//            passing, 4 stops, the 잘.의.정.바 black-cut-edge paper dolls (닥터 온·가온·아이), Day 24 memo cards.
// SUBJECT    a small winter-town emergency street at day; the reader looks first at the white-and-red van.
// STOCK      warm cream cardstock (#f2f3ee) under cool winter prints, so the snow reads white against it.
// PALETTE    ground #bccbcd (cool blue-grey), snow #f6f7f2, road #aeb7ba, plaza #b6c2c0, lead teal #23636e (clinic),
//            accent red #c8452d (119, cross, mercury), amber #e8b44a (memo), ink #2a2118, wall cream #ece0c8,
//            roof slate #4a6068, skin #f0d6b4, hair #4a3428, shadow tint #5f5c78 (lilac-grey winter).
// LIGHT      day key #ffdcb2 3.0 from upper left 48 deg, cool fill #dfe6f2 0.9, sky #eef2fa/#8f9aa8 0.55,
//            leak #5f5c78 (lilac shadows, never grey), haze #c8d2d6 far only.
// LENS       fov 26, pitch 45 deg, sharp band ~40 %, maxBlur 16, focus on the stop the van stands at.
// FORMAT     1920x1080, 30 fps, 132 s, a chat preview (never uploaded).
// GROUND     a printed winter street sheet: the road (torn pale band, dashes, grit, tyre scuffs), a plaza at each stop,
//            snow at the edges, footprints; no water.
// LAYOUT     the road curves twice from z 30 to z -52 (the hospital); the van on it; stops on its far side (+x) at
//            z 12, -4, -20, -36; pines, houses and snow banks filling the rest.
// MOTION     hinges 0.2-0.3 s with 8-15 % overshoot, staggered; the van rides the road with turning wheels; the camera
//            trucks behind it and eases in at each stop; snow falls, smoke rises.
// LIFE       snowfall, chimney smoke at the hospital, a flock over the roofs.
// TYPES      box fold (houses, hospital), prism (clinic), cross (pines), facing cards (props, dolls), a group of
//            printed cards (the van), imageCards for the memos, title and end card.
// SOUND      paper flaps under the Typecast narration (mixed later).
// BANNED     the countryside example's palette and pieces; sky/horizon; gloss; scale pops.
// QA         stills at t = 6 / 20 / 45 / 75 / 105 / 128, measure.py on each, then the MP4 reviewed frame by frame.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard, imageCard, boxFold, prismFold } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import TL from './timeline.js';

const SCENE_VERSION = 'v6-lowangle';
console.log('SCENE VERSION', SCENE_VERSION);
const C = {
  ground: '#b0c3c6', washA: '#a6bcc0', washB: '#c2d1d0', washC: '#99b0b5', snow: '#fbfcf7', road: '#a2b0b4', roadDark: '#87979d',
  plaza: '#adbfbc', ink: '#2a2118', teal: '#23636e', tealDeep: '#184c55', red: '#c8452d', redDeep: '#9c2f21',
  amber: '#e8b44a', wall: '#ece0c8', wallB: '#e2e6de', roof: '#4a6068', roofB: '#7d5a4a', window: '#ffcf7a',
  skin: '#f0d6b4', skinB: '#e8c6a0', hair: '#4a3428', hairB: '#6b4a34', coat: '#f8f5ec', sweater: '#7fa38f',
  jeans: '#4d6178', shoe: '#b8543c', pine: '#42614f', pineB: '#35503f', stone: '#a4afae', glass: '#8fc0c6',
};

const roadX = (z) => 3.4 + Math.sin(z * 0.072 + 0.7) * 3.1 + Math.sin(z * 0.031 + 2.4) * 2.2;
const roadDX = (z) => (roadX(z + 0.5) - roadX(z - 0.5));
const STOPS = [{ n: 1, z: 12 }, { n: 2, z: -4 }, { n: 3, z: -20 }, { n: 4, z: -36 }];
const stopAt = (s) => ({ ...s, x: roadX(s.z) + 8.4, z: s.z });
const CAM_YAW = -0.85;              // the whole film's camera sits this far round: cards face it, not the world's +z

const H = createHarness({
  ground: C.ground, stock: '#f2f3ee',
  view: { pitch: 36, dist: 44, fov: 26, target: [roadX(12), 1.5, 12] },
  bounds: { x0: -48, x1: 48, z0: -64, z1: 38 },
  light: { leak: '#5f5c78', keyIntensity: 3.0, fill: '#dfe6f2', fillIntensity: 0.9, sky: '#eef2fa', ground: '#8f9aa8', skyIntensity: 0.55 },
  lens: { taps: 8, focusBand: 0.3, ramp: 0.3, maxBlur: 16, ao: 0.8, aoTint: '#463f5a', haze: '#bccdd2', hazeStart: 44, hazeEnd: 120, hazeAmount: 0.18, greenDesat: 0.08, saturation: 1.02, contrast: 1.22 },
  autoOpen: false, roam: true, crossTurn: 40, heroHeight: 3.6,
});
const D = P2.draw2;
let rnd = P2.rng(2401);
const between = (a, b) => a + rnd() * (b - a);
const shade = P2.shade, mix = P2.mix, rgba = P2.rgba;

// ---------------------------------------------------------------- the printed winter street ------------------------------------------
H.printGround(({ g, ppu, X, Z, rnd: r, washes, torn, band, ribbon, drifts }) => {
  washes([C.washA, C.washB, C.washC, C.washA]);
  for (const [cx, cz, w, d] of [[-17, 8, 17, 28], [18, -12, 15, 24], [-16, -30, 16, 26], [25, 22, 16, 22], [-31, -8, 12, 20], [16, 30, 12, 14]]) {
    const pts = [];
    for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2; pts.push([cx + Math.cos(a) * w * (0.5 + 0.06 * Math.sin(a * 3 + cx)), cz + Math.sin(a) * d * (0.5 + 0.05 * Math.sin(a * 2 + cz))]); }
    torn(pts, rgba(C.snow, 0.92));
  }
  torn(band(roadX, () => 2.6), C.road);
  ribbon(roadX, 4.4, rgba(C.snow, 0.16), undefined, undefined, 0.25);
  ribbon(roadX, 1.6, rgba(C.roadDark, 0.3), undefined, undefined, 0.5);
  for (const sd of [-1, 1]) ribbon((z) => roadX(z) + sd * 2.75, 0.3, rgba(shade(C.road, -0.3), 0.4), undefined, undefined, 0.2);
  for (let z = -58; z < 34; z += 3.2) {
    g.strokeStyle = rgba('#fbf8ea', 0.8); g.lineWidth = 0.2 * ppu; g.lineCap = 'round';
    const dx = roadDX(z) * 0.1;
    g.beginPath(); g.moveTo(X(roadX(z) - dx), Z(z)); g.lineTo(X(roadX(z + 1.1) + dx), Z(z + 1.1)); g.stroke();
  }
  for (const s of STOPS) {
    const cx = roadX(s.z) + 8.4, cz = s.z, pts = [];
    for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; pts.push([cx + Math.cos(a) * (6.8 + 0.4 * Math.sin(a * 4 + s.n)), cz + Math.sin(a) * (6.2 + 0.4 * Math.cos(a * 3))]); }
    torn(pts, rgba(C.plaza, 0.85));
  }
  drifts((x, y) => {                       // footprints along the road
    g.fillStyle = rgba(shade(C.road, -0.32), 0.26);
    g.beginPath(); g.ellipse(x, y, 1.6, 3.2, (r() - 0.5) * 0.6, 0, 7); g.fill();
  }, { n: 2600, inside: 0.3, outside: 0.004, threshold: 0.72 });
  drifts((x, y) => {                       // snow speckle and tyre scuffs
    if (r() < 0.6) { g.fillStyle = r() < 0.5 ? rgba(C.snow, 0.95) : rgba(shade(C.ground, -0.18), 0.45); g.beginPath(); g.arc(x, y, 0.5 + r() * 0.9, 0, 7); g.fill(); }
    else { g.strokeStyle = rgba(shade(C.road, -0.24), 0.3); g.lineWidth = 1.3; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * 15, y + (r() - 0.5) * 6); g.stroke(); }
  }, { n: 9000, inside: 0.5, outside: 0.01, threshold: 0.66 });
});

// ---------------------------------------------------------------- prints ---------------------------------------------------------------
function seg(g, x, y, w, h, t, col, dg) {         // chunky seven-segment digits, printed as ink blocks
  const on = { 0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgced', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg' }[dg] || '';
  g.fillStyle = col;
  const h2 = h / 2, rr = (px, py, pw, ph) => { g.beginPath(); g.roundRect(px, py, pw, ph, Math.min(pw, ph) / 2); g.fill(); };
  if (on.includes('a')) rr(x + t * 0.6, y - t * 0.5, w - t * 1.2, t);
  if (on.includes('g')) rr(x + t * 0.6, y + h2 - t * 0.5, w - t * 1.2, t);
  if (on.includes('d')) rr(x + t * 0.6, y + h - t * 0.5, w - t * 1.2, t);
  if (on.includes('f')) rr(x - t * 0.5, y + t * 0.6, t, h2 - t * 1.1);
  if (on.includes('b')) rr(x + w - t * 0.5, y + t * 0.6, t, h2 - t * 1.1);
  if (on.includes('e')) rr(x - t * 0.5, y + h2 + t * 0.5, t, h2 - t * 1.1);
  if (on.includes('c')) rr(x + w - t * 0.5, y + h2 + t * 0.5, t, h2 - t * 1.1);
}

// ---- the 잘.의.정.바 paper dolls: a black-cut-edge standee each -----------------------------------------------------------
function doll({ w = 1.5, h = 2.9, coat = C.coat, top = C.coat, legs = '#3a4a5c', shoes = '#2a2118', hair = C.hair, skin = C.skin,
  glasses = false, stetho = false, longHair = false, sweater = false, name = 'doll' }) {
  return P2.drawnPiece((g, ink) => {
    const s = h / 2.9;                                   // every proportion is in the doctor's units
    g.fillStyle = ink(legs); D.rect(g, -0.34 * s, 0, 0.28 * s, 1.0 * s, 0.08 * s); D.rect(g, 0.06 * s, 0, 0.28 * s, 1.0 * s, 0.08 * s);
    g.fillStyle = ink(shoes); D.rect(g, -0.38 * s, 0, 0.34 * s, 0.16 * s, 0.06 * s); D.rect(g, 0.04 * s, 0, 0.34 * s, 0.16 * s, 0.06 * s);
    g.fillStyle = ink(skin); D.rect(g, -0.66 * s, 1.02 * s, 0.18 * s, 0.92 * s, 0.09 * s); D.rect(g, 0.48 * s, 1.02 * s, 0.18 * s, 0.92 * s, 0.09 * s);  // arms
    g.fillStyle = ink(top); D.poly(g, [[-0.54 * s, 0.9 * s], [0.54 * s, 0.9 * s], [0.48 * s, 2.14 * s], [-0.48 * s, 2.14 * s]]);                       // body
    if (sweater) { g.fillStyle = ink(shade(top, -0.18), 'print'); D.rect(g, -0.54 * s, 0.9 * s, 1.08 * s, 0.12 * s); }
    else { g.fillStyle = ink(shade(top, -0.14), 'print'); D.poly(g, [[-0.2 * s, 2.14 * s], [0.2 * s, 2.14 * s], [0.05 * s, 1.86 * s], [-0.05 * s, 1.86 * s]]); }  // collar V
    if (stetho) {
      g.strokeStyle = ink(C.teal, 'print'); g.lineWidth = 0.055 * s;
      g.beginPath(); g.arc(0, 1.9 * s, 0.26 * s, 0.3, Math.PI - 0.3); g.stroke();
      g.fillStyle = ink(C.teal, 'print'); D.ell(g, 0, 1.62 * s, 0.09 * s, 0.07 * s);
      g.fillStyle = ink('#e8e2d2', 'print'); D.rect(g, 0.2 * s, 1.34 * s, 0.2 * s, 0.22 * s, 0.04 * s);
    }
    if (!sweater) { g.fillStyle = ink(shade(top, -0.2), 'print'); D.rect(g, -0.03 * s, 0.95 * s, 0.06 * s, 1.1 * s); }
    g.fillStyle = ink(skin); D.ell(g, 0, 2.42 * s, 0.37 * s, 0.4 * s);                       // head
    g.fillStyle = ink(hair);                                                                 // hair cap, not over the face
    if (longHair) { D.ell(g, 0, 2.52 * s, 0.4 * s, 0.36 * s); D.poly(g, [[-0.4 * s, 2.5 * s], [-0.34 * s, 1.86 * s], [-0.16 * s, 1.8 * s], [-0.18 * s, 2.4 * s]]); D.poly(g, [[0.4 * s, 2.5 * s], [0.34 * s, 1.86 * s], [0.16 * s, 1.8 * s], [0.18 * s, 2.4 * s]]); }
    else D.ell(g, 0, 2.62 * s, 0.37 * s, 0.26 * s);
    g.fillStyle = ink('#2a1608', 'print');                                                  // eyes + mouth
    D.ell(g, -0.13 * s, 2.4 * s, 0.045 * s, 0.055 * s); D.ell(g, 0.13 * s, 2.4 * s, 0.045 * s, 0.055 * s);
    g.fillStyle = ink('#b5644a', 'print'); D.rect(g, -0.07 * s, 2.24 * s, 0.14 * s, 0.035 * s, 0.02 * s);
    g.fillStyle = ink('#d8a68a', 'print'); D.ell(g, -0.24 * s, 2.3 * s, 0.06 * s, 0.04 * s); D.ell(g, 0.24 * s, 2.3 * s, 0.06 * s, 0.04 * s);
    if (glasses) {
      g.strokeStyle = ink('#3a3430', 'print'); g.lineWidth = 0.035 * s;
      g.beginPath(); g.roundRect(-0.22 * s, 2.34 * s, 0.16 * s, 0.13 * s, 0.03 * s); g.stroke();
      g.beginPath(); g.roundRect(0.06 * s, 2.34 * s, 0.16 * s, 0.13 * s, 0.03 * s); g.stroke();
      g.beginPath(); g.moveTo(-0.06 * s, 2.4 * s); g.lineTo(0.06 * s, 2.4 * s); g.stroke();
    }
  }, { w: w * 1.06, h: h * 1.05, name });
}
const doctor = () => doll({ coat: C.coat, top: C.coat, legs: '#39485a', hair: C.hair, glasses: true, stetho: true, name: 'doctor 온' });
const mom = () => doll({ w: 1.35, h: 2.65, top: C.sweater, legs: '#c9b79c', shoes: '#f4f0e6', hair: C.hair, longHair: true, name: '가온' });
const child = () => P2.drawnPiece((g, ink) => {
  g.fillStyle = ink(C.jeans); D.rect(g, -0.24, 0, 0.2, 0.62, 0.06); D.rect(g, 0.04, 0, 0.2, 0.62, 0.06);
  g.fillStyle = ink(C.shoe); D.rect(g, -0.26, 0, 0.24, 0.12, 0.05); D.rect(g, 0.02, 0, 0.24, 0.12, 0.05);
  g.fillStyle = ink(C.skin); D.rect(g, -0.42, 0.6, 0.12, 0.56, 0.06); D.rect(g, 0.3, 0.6, 0.12, 0.56, 0.06);
  g.fillStyle = ink('#7d9a5f'); D.poly(g, [[-0.34, 0.56], [0.34, 0.56], [0.31, 1.24], [-0.31, 1.24]]);
  g.fillStyle = ink('#6b8a52', 'print'); D.rect(g, -0.34, 0.56, 0.68, 0.08);
  g.fillStyle = ink(C.skin); D.ell(g, 0, 1.52, 0.31, 0.32);
  g.fillStyle = ink(C.hairB); D.ell(g, 0, 1.62, 0.32, 0.26); D.ell(g, -0.2, 1.6, 0.12, 0.14); D.ell(g, 0.2, 1.6, 0.12, 0.14);
  g.fillStyle = ink('#2a1608', 'print'); D.ell(g, -0.1, 1.48, 0.035, 0.045); D.ell(g, 0.1, 1.48, 0.035, 0.045);
  g.fillStyle = ink('#d8a68a', 'print'); D.ell(g, -0.19, 1.4, 0.05, 0.035); D.ell(g, 0.19, 1.4, 0.05, 0.035);
  g.fillStyle = ink('#a8503a', 'print'); D.rect(g, -0.05, 1.34, 0.1, 0.03, 0.015);
}, { w: 1.0, h: 1.88, name: '아이' });

function thermometer() {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#f8f4e8'); D.rect(g, -0.28, 0.5, 0.56, 2.6, 0.28); D.ell(g, 0, 0.52, 0.36, 0.36);
    g.fillStyle = ink(C.red); D.ell(g, 0, 0.52, 0.24, 0.24); D.rect(g, -0.07, 0.55, 0.14, 1.6, 0.07);
    g.fillStyle = ink('#8c8478', 'print');
    for (let i = 0; i < 9; i++) D.rect(g, 0.05, 0.9 + i * 0.24, i % 2 ? 0.08 : 0.16, 0.04);
    g.fillStyle = ink('#3a3228', 'print'); D.rect(g, -0.26, 2.56, 0.52, 0.08, 0.03);
    g.fillStyle = ink(shade('#f8f4e8', -0.12), 'print'); D.rect(g, -0.28, 0.5, 0.1, 2.6);
  }, { w: 1.25, h: 3.35, name: 'thermometer' });
}
function headDial() {                       // the body's thermostat on its stand: the set point turned up
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#8a7048'); D.rect(g, -0.14, 0, 0.28, 1.1, 0.06);
    g.fillStyle = ink('#f8f4e8'); D.rect(g, -1.15, 1.0, 2.3, 1.9, 0.3);
    g.fillStyle = ink('#e6dcc2', 'print'); D.rect(g, -1.02, 1.12, 2.04, 1.66, 0.22);
    g.fillStyle = ink(shade(C.red, 0.08), 'print'); D.poly(g, [[0.35, 1.2], [0.95, 1.2], [0.95, 2.7], [0.35, 2.7]]);   // the hot side
    g.fillStyle = ink('#3a3228', 'print');
    for (let i = 0; i < 6; i++) D.rect(g, -0.95 + i * 0.09, 1.3 + (i % 2) * 0.1, 0.05, 0.22, 0.02);
    g.fillStyle = ink('#2a2118', 'print'); D.poly(g, [[0.12, 2.6], [0.42, 2.0], [0.62, 2.1]]);        // the needle
    g.fillStyle = ink(C.red, 'print'); D.rect(g, -0.85, 1.22, 0.29, 0.29, 0.06); D.rect(g, -0.56, 1.42, 0.29, 0.09);  // an up arrow
    g.fillStyle = ink('#3a3228', 'print'); D.rect(g, 0.15, 2.42, 0.5, 0.16, 0.06);
  }, { w: 2.4, h: 3.0, name: 'set point thermostat' });
}
function clockCard() {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#f6efdc'); D.ell(g, 0, 0.92, 0.92, 0.92);
    g.fillStyle = ink('#e4d9c0', 'print'); D.ell(g, 0, 0.92, 0.8, 0.8);
    g.fillStyle = ink(C.red, 'print'); D.poly(g, [[0, 0.92], [0.66, 1.44], [0.3, 1.66]]);
    g.fillStyle = ink('#3a3228', 'print'); D.rect(g, -0.045, 0.92, 0.09, 0.52); D.rect(g, -0.045, 0.86, 0.4, 0.08);
    for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; D.ell(g, Math.sin(a) * 0.72, 0.92 + Math.cos(a) * 0.72, 0.035, 0.035); }
  }, { w: 1.85, h: 1.9, name: 'clock' });
}
function medicine() {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#c8a45e'); D.rect(g, -0.3, 1.38, 0.6, 0.3, 0.08);
    g.fillStyle = ink('#f4ecda'); D.rect(g, -0.44, 0, 0.88, 1.42, 0.16);
    g.fillStyle = ink('#e05a3c', 'print'); D.rect(g, -0.44, 0.62, 0.88, 0.46);
    g.fillStyle = ink('#3a3228', 'print'); for (let i = 0; i < 3; i++) D.rect(g, -0.3, 0.72 + i * 0.12, 0.6, 0.045);
    g.fillStyle = ink('#cfe0da'); D.rect(g, 0.54, 0, 0.42, 0.52, 0.1);
    g.fillStyle = ink('#8fb8b0', 'print'); D.rect(g, 0.54, 0, 0.42, 0.18);
  }, { w: 1.42, h: 1.78, name: 'medicine' });
}
function sign119() {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink(C.red); D.rect(g, -1.55, 0.1, 3.1, 1.85, 0.22);
    g.fillStyle = ink('#f8f4e8', 'print'); D.rect(g, -1.4, 0.24, 2.8, 1.57, 0.16);
    g.fillStyle = ink(C.red, 'print');
    seg(g, -1.02, 0.58, 0.34, 0.9, 0.13, C.red, 1);
    seg(g, -0.56, 0.58, 0.34, 0.9, 0.13, C.red, 1);
    seg(g, -0.1, 0.58, 0.34, 0.9, 0.13, C.red, 9);
    g.fillStyle = ink(C.red, 'print'); D.rect(g, 0.45, 0.44, 0.7, 0.13, 0.06); D.rect(g, 0.45, 0.98, 0.7, 0.13, 0.06);
  }, { w: 3.25, h: 2.05, name: '119 sign' });
}
function crib() {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#b08a5a'); D.rect(g, -1.0, 0, 2.0, 0.18, 0.06);
    g.fillStyle = ink('#c79c62'); D.rect(g, -1.0, 0.18, 0.13, 0.9); D.rect(g, 0.87, 0.18, 0.13, 0.9);
    for (let i = 0; i < 6; i++) D.rect(g, -0.8 + i * 0.3, 0.22, 0.09, 0.74);
    g.fillStyle = ink('#f4ecda'); D.rect(g, -0.85, 0.4, 1.7, 0.24, 0.08);
    g.fillStyle = ink('#dfe6e2'); D.ell(g, -0.05, 0.68, 0.6, 0.28);
    g.fillStyle = ink(C.skin); D.ell(g, -0.5, 0.74, 0.21, 0.21);
    g.fillStyle = ink('#2a1608', 'print'); D.rect(g, -0.55, 0.74, 0.06, 0.03, 0.012); D.rect(g, -0.44, 0.74, 0.06, 0.03, 0.012);
  }, { w: 2.05, h: 1.2, name: 'crib' });
}
function signPost(n) {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#8a7048'); D.rect(g, -0.1, 0, 0.2, 2.5, 0.05);
    g.fillStyle = ink('#f8f4e8'); D.rect(g, -0.7, 1.7, 1.4, 1.02, 0.14);
    g.fillStyle = ink(C.teal); D.rect(g, -0.63, 1.77, 1.26, 0.88, 0.1);
    seg(g, -0.22, 1.86, 0.44, 0.7, 0.14, '#f8f4e8', n);
  }, { w: 1.5, h: 2.8, name: 'sign post' });
}
function cone() {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#e8a04a'); D.poly(g, [[-0.42, 0.12], [0.42, 0.12], [0.16, 1.0], [-0.16, 1.0]]);
    g.fillStyle = ink('#f8f4e8', 'print'); D.poly(g, [[-0.34, 0.38], [0.34, 0.38], [0.28, 0.58], [-0.28, 0.58]]);
    g.fillStyle = ink('#8a5a34'); D.rect(g, -0.5, 0, 1.0, 0.15, 0.05);
  }, { w: 1.05, h: 1.05, name: 'cone' });
}
function pine(h = 6) {
  const w = h * 0.58;
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#6b4a34'); D.rect(g, -0.1 * w, 0, 0.2 * w, h * 0.24, 0.04);
    for (let i = 0; i < 4; i++) {
      const y0 = h * (0.14 + i * 0.2), half = w * (0.5 - i * 0.09), top = y0 + h * 0.32;
      g.fillStyle = ink(i % 2 ? C.pineB : C.pine);
      D.poly(g, [[-half, y0], [half, y0], [half * 0.6, y0 + h * 0.07], [0, top], [-half * 0.6, y0 + h * 0.07]]);
      g.fillStyle = ink('#e8eee6', 'print'); D.poly(g, [[-half * 0.5, y0 + h * 0.04], [-half * 0.05, y0 + h * 0.04], [0, y0 + h * 0.13]]);
    }
  }, { w, h, name: 'pine' });
}
function mound(w = 3.4) {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink(C.snow); D.ell(g, 0, 0.0, w * 0.44, w * 0.2);
    g.fillStyle = ink('#e4ebe4', 'print'); D.ell(g, -w * 0.1, 0.06, w * 0.26, w * 0.1);
  }, { w, h: w * 0.42, name: 'mound' });
}
function fence(w = 5) {
  return P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#9b8158');
    for (let i = 0; i < 5; i++) D.rect(g, -w / 2 + i * (w / 4.4), 0, 0.2, 1.2, 0.04);
    g.fillStyle = ink('#b39468'); D.rect(g, -w / 2, 0.38, w, 0.16); D.rect(g, -w / 2, 0.86, w, 0.16);
    g.fillStyle = ink('#f6f4ea', 'print'); D.rect(g, -w / 2, 0.92, w, 0.08);
  }, { w, h: 1.3, name: 'fence' });
}

// ---------------------------------------------------------------- the ambulance: printed cards on a small frame ------------------
function paperVan() {
  const T = new H.THREE.Group();
  const L = 4.8, W = 2.0, Hh = 2.2, R = 0.6, t = 0.07;
  const side = () => P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#fbf8ee');
    D.poly(g, [[-L / 2, 0.46], [L / 2 - 0.62, 0.46], [L / 2, 0.96], [L / 2, Hh], [-L / 2, Hh]]);
    g.fillStyle = ink(C.red, 'print'); D.rect(g, -L / 2 + 0.05, 0.98, L - 0.3, 0.36);
    g.fillStyle = ink('#cfe0e2', 'print');
    D.poly(g, [[L / 2 - 0.62, 1.24], [L / 2 - 0.12, 1.4], [L / 2 - 0.12, 1.9], [L / 2 - 0.62, 1.9]]);
    D.rect(g, -L / 2 + 0.46, 1.42, 1.05, 0.56);
    g.fillStyle = ink('#e6eff0', 'print'); D.rect(g, -0.9, 1.42, 1.0, 0.56);
    g.fillStyle = ink('#fbf8ee'); D.ell(g, -0.1, 1.66, 0.36, 0.36);
    g.fillStyle = ink(C.red, 'print'); D.rect(g, -0.17, 1.36, 0.14, 0.6, 0.03); D.rect(g, -0.4, 1.59, 0.6, 0.14, 0.03);
    seg(g, 1.05, 1.46, 0.28, 0.74, 0.1, C.tealDeep, 1);
    seg(g, 1.44, 1.46, 0.28, 0.74, 0.1, C.tealDeep, 1);
    seg(g, 1.83, 1.46, 0.28, 0.74, 0.1, C.tealDeep, 9);
    g.fillStyle = ink('#3a3228', 'print'); D.rect(g, -L / 2 + 0.06, 0.52, L - 0.28, 0.07);
  }, { w: L * 1.06, h: Hh * 1.06, name: 'van side' });
  const roof = P2.drawnPiece((g, ink) => {          // the plan: drawn across x (width) and up y (length), laid flat by rx
    g.fillStyle = ink('#fbf8ee'); D.rect(g, -W / 2, -L / 2, W, L, 0.14);
    g.fillStyle = ink(C.red, 'print'); D.rect(g, -0.44, -L / 2 + 0.16, 0.88, L - 0.32);
    g.fillStyle = ink(C.tealDeep, 'print');
    seg(g, -0.62, -1.15, 0.34, 0.72, 0.11, C.tealDeep, 1);
    seg(g, -0.16, -1.15, 0.34, 0.72, 0.11, C.tealDeep, 1);
    seg(g, 0.3, -1.15, 0.34, 0.72, 0.11, C.tealDeep, 9);
    g.fillStyle = ink('#e9ece4', 'print'); D.rect(g, -0.8, 1.1, 1.6, 0.52, 0.06);
  }, { w: W * 1.14, h: L * 1.06, name: 'van roof' });
  const end = P2.drawnPiece((g, ink) => {
    g.fillStyle = ink('#fbf8ee'); D.rect(g, -W / 2, 0.46, W, Hh - 0.46, 0.18);
    g.fillStyle = ink(C.red, 'print'); D.rect(g, -W / 2, 0.98, W, 0.36);
    g.fillStyle = ink('#cfe0e2', 'print'); D.rect(g, -W / 2 + 0.16, 1.44, W - 0.32, 0.54, 0.08);
    g.fillStyle = ink('#f8f4e8', 'print'); D.rect(g, -0.4, 0.52, 0.8, 0.3, 0.05);
  }, { w: W * 1.08, h: Hh * 1.06, name: 'van end' });
  const mk = (pc, o = {}) => {
    const m = makeCard(pc[0], { paint: pc[1], paper: H.paper, thickness: t, edgeWidth: 0.05, pxPerUnit: 48, seed: (o.seed || 1) * 7, folds: [], back: 'mirror' });
    Object.assign(m.position, o.pos || {}); m.rotation.set(o.rx || 0, o.ry || 0, 0); T.add(m); return m;
  };
  mk(side(), { pos: { x: -W / 2, y: 0, z: 0 }, ry: -Math.PI / 2, seed: 1 });
  mk(side(), { pos: { x: W / 2, y: 0, z: 0 }, ry: Math.PI / 2, seed: 2 });
  mk(roof, { pos: { x: 0, y: Hh, z: 0 }, rx: -Math.PI / 2, seed: 3 });
  mk(end, { pos: { x: 0, y: 0, z: -L / 2 }, ry: Math.PI, seed: 4 });
  mk(end, { pos: { x: 0, y: 0, z: L / 2 }, seed: 5 });
  const body = new H.THREE.Mesh(new H.THREE.BoxGeometry(W - 0.04, Hh - 0.03, L - 0.04), new H.THREE.MeshLambertMaterial({ color: '#f4f0e4' }));
  body.position.set(0, (Hh - 0.03) / 2 + 0.02, 0); T.add(body);
  const bar = new H.THREE.Group();
  for (const [i, col] of [[0, '#e04a34'], [1, '#4a7ae0']]) {
    const c = makeCard(P2.shape.roundedRect(0.58, 0.22, 0.1), {
      paint: (P) => { P.fill(col); P.felt(0.25); }, paper: H.paper, thickness: 0.05, edgeWidth: 0.03, pxPerUnit: 60,
      seed: 20 + i, folds: [], glow: 3.0, glowColor: col,
    });
    c.position.set(i ? 0.34 : -0.34, 0, 0); c.rotation.x = -Math.PI / 2; bar.add(c);
  }
  bar.position.set(0, Hh + 0.14, -L / 2 + 0.85); T.add(bar);
  const wheels = [];
  for (const wx of [-W / 2 - 0.1, W / 2 + 0.1]) for (const wz of [-L * 0.3, L * 0.3]) {
    const w = makeCard(P2.shape.ngon(16, R), {
      paint: (P) => { P.fill('#39332e'); P.layer((g) => g.fillRect(P.box.x0 - 2, P.box.y0 + P.box.h * 0.42, P.box.w + 4, P.box.h * 0.16), '#b9b3a6', { lip: 0 }); P.felt(0.3); },
      paper: H.paper, thickness: 0.06, edgeWidth: 0.05, pxPerUnit: 60, seed: 30 + wheels.length, folds: [], back: 'mirror',
    });
    w.position.set(wx, R, wz); w.rotation.y = wx < 0 ? -Math.PI / 2 : Math.PI / 2;
    T.add(w); wheels.push(w);
  }
  T.userData = { wheels, bar, L, W };
  return T;
}

// ---------------------------------------------------------------- build ----------------------------------------------------------------
const memoImgs = {};
async function loadArt() {
  for (const n of ['memo1', 'memo2', 'memo3', 'memo4', 'title', 'end']) {
    const img = new Image(); img.src = `./art/${n}.png?v=${Date.now()}`; await img.decode(); memoImgs[n] = img;
  }
}
const vanKeys = TL.van;
vanKeys[vanKeys.length - 1] = { t: vanKeys[vanKeys.length - 1].t, z: -41.5 };
function vanZAt(t) {
  const k = vanKeys;
  if (t <= k[0].t) return k[0].z;
  for (let i = 1; i < k.length; i++) if (t <= k[i].t) {
    const a = k[i - 1], b = k[i], u = (t - a.t) / Math.max(1e-6, b.t - a.t), e = u * u * (3 - 2 * u);
    return a.z + (b.z - a.z) * e;
  }
  return k[k.length - 1].z;
}

let van = null, titleCard = null, endCard = null;
const stationHandles = [[], [], [], []];
const popup = (pts, paint, o = {}) => H.popup(pts, paint, { res: 1, yaw: CAM_YAW, ...o });

function boxHouse({ w, d, wallH, roofH, wall, roof, seed, glowWin = true }) {
  return boxFold({
    w, d, wallH, roofH, paper: H.paper, seed, paints: {
      front: (P) => {
        const { box } = P;
        P.gradient(shade(wall, 0.05), shade(wall, -0.11), 0.5); P.felt(0.5);
        P.layer((g) => { g.fillStyle = shade(wall, -0.38); g.fillRect(box.x0 + box.w * 0.42, box.y0 - 0.2, box.w * 0.16, box.h * 0.66); }, '#c9b99c', { lip: 0.5 });
        P.layer((g) => { g.fillStyle = C.window; g.fillRect(box.x0 + box.w * 0.14, box.y0 + box.h * 0.4, box.w * 0.16, box.h * 0.18); g.fillRect(box.x0 + box.w * 0.7, box.y0 + box.h * 0.4, box.w * 0.16, box.h * 0.18); }, C.window, { lip: 0.5 });
        P.marks('brick', { color: shade(wall, -0.28), alpha: 0.2, size: 0.07 });
      },
      gable: (P) => { P.fill(shade(wall, -0.05)); P.layer((g) => g.fillRect(P.box.x0 + P.box.w * 0.38, P.box.y0 + P.box.h * 0.3, P.box.w * 0.24, P.box.h * 0.24), C.window, { lip: 0.4 }); P.felt(0.4); },
      roof: (P) => { P.gradient(shade(roof, 0.14), shade(roof, -0.16), 0.5); P.marks('scallop', { color: shade(roof, -0.36), alpha: 0.45, size: 0.1 }); P.felt(0.5); },
      back: (P) => P.fill(shade(wall, -0.08)),
    },
  });
}
function boxHospital({ w, d, wallH, roofH }) {
  return boxFold({
    w, d, wallH, roofH, paper: H.paper, seed: 401, paints: {
      front: (P) => {
        const { box } = P;
        P.gradient(shade('#eee8d8', 0.05), shade('#eee8d8', -0.1), 0.5); P.felt(0.5);
        P.layer((g) => { g.fillStyle = shade(C.teal, -0.05); g.fillRect(box.x0, box.y0 + box.h * 0.46, box.w, box.h * 0.16); }, C.teal, { lip: 0.6 });
        P.layer((g) => { for (let i = 0; i < 7; i++) { g.fillStyle = i % 3 === 1 ? C.window : '#bcd4d8'; g.fillRect(box.x0 + box.w * (0.06 + i * 0.13), box.y0 + box.h * 0.48, box.w * 0.08, box.h * 0.12); } }, '#cfe4e6', { lip: 0.4 });
        P.layer((g) => { g.fillStyle = shade('#cbbd9f', -0.1); g.fillRect(box.x0 + box.w * 0.44, box.y0 - 0.2, box.w * 0.12, box.h * 0.46); }, '#cbbd9f', { lip: 0.4 });
        P.draw((g) => { g.fillStyle = C.red; g.fillRect(box.x0 + box.w * 0.478, box.y0 + box.h * 0.2, box.w * 0.03, box.h * 0.14); g.fillRect(box.x0 + box.w * 0.455, box.y0 + box.h * 0.245, box.w * 0.076, box.h * 0.05); });
        P.marks('window', { color: '#9fb9bd', alpha: 0.35, size: 0.045, region: { ...box, y0: box.y0 + box.h * 0.66 } });
      },
      gable: (P) => { P.fill(shade('#eee8d8', -0.04)); P.layer((g) => g.fillRect(P.box.x0 + P.box.w * 0.2, P.box.y0 + P.box.h * 0.35, P.box.w * 0.6, P.box.h * 0.1), C.window, { lip: 0.3 }); P.felt(0.4); },
      roof: (P) => { P.gradient(shade(C.roof, 0.12), shade(C.roof, -0.16), 0.4); P.marks('panel', { color: shade(C.roof, -0.42), alpha: 0.4, size: 0.09 }); P.felt(0.5); },
      back: (P) => P.fill(shade('#e2ddcc', -0.05)),
    },
  });
}

function clearOfStops(x, z, r = 11) {          // nothing of the town crowds a stop's tableau
  return STOPS.every((s) => { const st = stopAt(s); return Math.hypot(x - st.x, z - st.z) > r; });
}
function buildTown() {
  const town = [];
  const hz = TL.hospitalZ, hx = roadX(hz);
  town.push(H.popup(null, null, { node: boxHospital({ w: 13, d: 9, wallH: 7.4, roofH: 3.6 }), height: 11, x: hx, z: hz, yaw: 0.1, solid: 5.5 }));
  const blocks = [[-10, 11, C.teal, 6.4, 5.0, 4.8], [-27, 12, C.roofB, 5.6, 4.6, 4.2], [25, 12, C.roof, 5.2, 4.2, 4.0], [2, -46, C.roofB, 6.0, 4.8, 4.4], [-24, -44, C.teal, 5.4, 4.4, 4.0]];
  for (const [zx, dx, roof, w, d, wh] of blocks) {
    const x = roadX(zx) + dx, z = zx;
    if (!clearOfStops(x, z, 13)) continue;
    town.push(H.popup(null, null, { node: boxHouse({ w, d, wallH: wh, roofH: 2.7, wall: C.wallB, roof, seed: 90 + Math.round(zx) }), height: wh + 2.7, x, z, yaw: CAM_YAW + 0.35, solid: 3.2 }));
  }
  const spots = [[-19, 20], [-23, 3], [-21, -13], [-26, -31], [21, -7], [24, -25], [26, 10], [-12, -50], [15, -46], [28, 3], [-32, 24], [31, -17], [12, 26], [-9, 30]];
  for (const [x, z] of spots) { const h = 5.2 + rnd() * 3.4, pp = pine(h); if (!clearOfStops(x, z, 12)) continue; town.push(popup(pp[0], pp[1], { x, z, cross: true, sway: 0.45, scale: 0.85 + rnd() * 0.3 })); }
  for (const [x, z] of [[-7, 22], [12, 19], [-15, -1], [9, -24], [-7, -33], [17, -42], [-27, 9], [6, 4], [-3, -15], [20, 15]]) {
    const w = 3 + rnd() * 1.8, mp = mound(w); if (!clearOfStops(x, z, 8)) continue; popup(mp[0], mp[1], { x, z, yaw: CAM_YAW + (rnd() - 0.5) * 0.5, scale: 0.9 + rnd() * 0.4 });
  }
  for (const [x, z, w] of [[-12, 15, 6], [9, 9, 5], [-18, -8, 6], [12, -18, 5], [-10, -27, 6], [14, -30, 5]]) {
    const fp = fence(w); if (!clearOfStops(x, z, 9)) continue; popup(fp[0], fp[1], { x, z, yaw: CAM_YAW, scale: 0.9, sway: 0.1 });
  }
  for (let i = 0; i < 8; i++) { const x = -38 + i * 11 + rnd() * 3, z = -54 + rnd() * 5, pp = pine(5 + rnd() * 3); popup(pp[0], pp[1], { x, z, cross: true, sway: 0.4, scale: 0.85 + rnd() * 0.3 }); }
  // the roadside: fences, banks and cones in loose runs along the drive, so the road is never bare
  for (const [zz, side] of [[16, -1], [6, 1], [0, -1], [-10, 1], [-16, -1], [-26, 1], [-32, -1], [-42, 1]]) {
    const x = roadX(zz) + side * 4.3, fp = fence(5.4);
    if (!clearOfStops(x, zz, 7)) continue;
    town.push(popup(fp[0], fp[1], { x, z: zz, yaw: CAM_YAW, scale: 0.95, sway: 0.08 }));
    const mp = mound(3.2 + rnd());
    popup(mp[0], mp[1], { x: x + side * 2.2, z: zz + 2.4, yaw: CAM_YAW, scale: 1.0 });
  }
  for (const [zz, side] of [[9, -1], [-7, 1], [-23, -1], [-39, 1]]) {
    const cp = cone();
    popup(cp[0], cp[1], { x: roadX(zz) + side * 3.1, z: zz, scale: 1.0 });
  }
  return town;
}

function addStation(s) {
  const { n, x, z } = stopAt(s);
  const list = [];
  const P = (pts, paint, o = {}) => { const h = popup(pts, paint, { x, z, ...o }); list.push(h); return h; };
  const LAYOUT = {
    1: [['sign', -6.0, 2.6, 1.2, 0.12], ['thermometer', 1.4, -1.0, 1.5, 0.15], ['gauge', -2.6, -2.0, 1.2, 0.1],
        ['doctor', -2.4, 1.6, 1.05, 0.08], ['mom', 3.0, 2.4, 1.0, 0.08], ['child', 4.8, 1.0, 1.0, 0.12]],
    2: [['sign', -6.0, 2.6, 1.2, 0.12], ['clock', 1.4, -1.0, 1.5, 0.12], ['thermometer', -3.2, -2.0, 0.95, 0.12],
        ['doctor', -2.0, 1.6, 1.05, 0.08], ['child', 0.6, 2.4, 1.1, 0.12], ['mom', 3.4, 0.6, 1.0, 0.08]],
    3: [['sign', -6.0, 2.6, 1.2, 0.12], ['clock', 1.6, -1.2, 1.4, 0.12], ['medicine', 3.6, 0.4, 1.25, 0.12],
        ['sign119', -3.0, -1.8, 1.1, 0.08], ['doctor', -0.6, 1.8, 1.05, 0.08], ['crib', 0.6, 3.0, 1.3, 0]],
    4: [['sign', -6.0, 2.6, 1.2, 0.12], ['crib', -1.2, 0.6, 1.55, 0], ['sign119', 2.6, -1.4, 1.1, 0.08],
        ['mom', 3.8, 1.4, 1.0, 0.08], ['doctor', -4.0, 1.2, 1.05, 0.08], ['cone', -0.4, 3.4, 1.1, 0], ['cone', 0.9, 3.2, 1.1, 0]],
  }[n];
  const KIND = { sign: () => signPost(n), thermometer, gauge: headDial, clock: clockCard, medicine, sign119, crib, cone,
    doctor, mom, child };
  for (const [kind, dx, dz, sc, sway] of LAYOUT) {
    const [pts, paint] = KIND[kind]();
    P(pts, paint, { x: x + dx, z: z + dz, scale: sc, sway });
  }
  // a printed chart board behind the tableau: cream card, teal header, ruled lines, a red cross and the stop's number
  const board = P2.drawnPiece((g, ink) => {
    const w = 5.0, h = 3.6;
    g.fillStyle = ink('#f8f4e8'); D.rect(g, -w / 2, 0, w, h, 0.18);
    g.fillStyle = ink(C.teal); D.rect(g, -w / 2, h - 0.9, w, 0.9, 0.14);
    g.fillStyle = ink(C.red, 'print'); D.rect(g, -w / 2 + 0.32, h - 0.62, 0.22, 0.62, 0.02); D.rect(g, -w / 2 + 0.12, h - 0.42, 0.62, 0.22, 0.02);
    g.fillStyle = ink('#3a3228', 'print');
    for (let i = 0; i < 4; i++) D.rect(g, -w / 2 + 1.15, 0.5 + i * 0.62, w - 1.6 - (i % 2) * 0.8, 0.11);
    g.fillStyle = ink(C.amber, 'print'); D.rect(g, -w / 2 + 0.2, 0.4, 0.5, 0.5, 0.1);
    seg(g, w / 2 - 1.25, 0.55, 0.7, 1.15, 0.22, C.tealDeep, n);
  }, { w: 5.1, h: 3.7, name: 'chart board' });
  list.push(popup(board[0], board[1], { x: x - 2.2, z: z - 5.4, scale: 1.25, sway: 0.06 }));
  stationHandles[n - 1] = list;
}

await loadArt();
const town = buildTown();
for (const s of STOPS) addStation(s);
van = paperVan(); H.scene.add(van);
titleCard = null;
endCard = null;

const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 11, wind: [0.7, 0.3] });
life.fallers({ count: 320, cut: 'flake', colors: ['#ffffff', '#f4f6f2'], size: [0.06, 0.1], fall: [0.7, 1.2], sway: 0.3, land: 2.4 });
life.puffs({ at: [{ object: town[0].group, offset: [1.5, 9.4, 1.5] }], perEmitter: 3, life: 4.5, rise: 0.4, size: [0.2, 0.45], colors: ['#f4efe4', '#e8e0d2'] });
life.flock({ size: 4, height: 10.5, colors: ['#f6f2e6', '#e2dccd'] });
life.reset(H.target);
H.onStep((t, dt) => life.update(dt, H.target));
H.onRestart(() => life.reset(H.target));

// ---------------------------------------------------------------- timeline ------------------------------------------------------------------

H.cue(1.4, () => {
  const maxO = Math.max(...town.map((h) => h.order));
  town.forEach((h) => H.fold(h, true, 0.1 + (maxO - h.order) * 0.045));
});
for (const [i, s] of TL.stations.entries()) {
  H.cue(Math.max(0.5, s.start - 1.5), () => stationHandles[i].forEach((h, k) => H.fold(h, true, 0.12 + k * 0.09)));
}


let vanDist = 0, lastZ = null;
H.onStep((t) => {
  const z = vanZAt(t), x = roadX(z);
  van.position.set(x, 0.02, z);
  const heading = Math.atan2(roadDX(z), -1);
  van.rotation.y = heading + Math.PI;
  if (lastZ !== null) vanDist += Math.abs(z - lastZ);
  lastZ = z;
  for (const w of van.userData.wheels) w.rotation.z = -vanDist / 0.6;
  const pulse = 0.9 + 0.8 * Math.sin(t * 8.0);
  van.userData.bar.children.forEach((c, i) => c.userData.setGlow?.(i ? Math.max(0.2, 1.8 - pulse) : pulse));
});
H.onRestart(() => { vanDist = 0; lastZ = null; });

// ---------------------------------------------------------------- camera: trucks behind the van, eases in at each stop -------------------
const smoo = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
function shot(t) {
  const z = vanZAt(t), vx = roadX(z);
  let w = 0, sx = vx, sz = z;
  for (const s of TL.stations) {
    const k = smoo(s.start - 2.4, s.start + 1.4, t) * (1 - smoo(s.end - 1.2, s.end + 2.4, t));
    if (k > w) { w = k; const st = stopAt(STOPS[s.n - 1]); sx = st.x; sz = st.z; }
  }
  const roadYaw = Math.atan2(roadDX(z), -1);                     // the van's heading (~ PI: down the road)
  let turn = roadYaw - Math.PI;                                  // keep it small: wrap into +-PI
  turn = Math.atan2(Math.sin(turn), Math.cos(turn));
  const yaw = CAM_YAW + turn * 0.65 + 0.025 * Math.sin(t * 0.12);
  const dist = 31 - 2.2 * w + 0.6 * Math.sin(t * 0.23);   // ~2/3 of the old distance: subjects read ~50 % larger
  const pitch = 37 - 1.2 * w;   // low angle: the standees rise out of the printed street
  const ax = vx + Math.sin(roadYaw) * 4.0, az = z + Math.cos(roadYaw) * 4.0;   // a little ahead of the van
  let tx = ax * (1 - 0.5 * w) + sx * 0.5 * w;
  let tz = az * (1 - 0.5 * w) + sz * 0.5 * w;
  // closing: ease to a wide look at the hospital as the van pulls up in front of it
  const c = smoo(TL.stations[3].end + 2.0, TL.stations[3].end + 9.0, t);
  if (c > 0) { tx = tx * (1 - c) + (roadX(-43) + 2.0) * c; tz = tz * (1 - c) + (-41.0) * c; }
  return { tgt: [tx, 1.85 + 0.25 * w + 1.1 * c, tz], yaw, dist: dist + 18 * c, pitch };
}
const camCheck = checkContinuity((t) => {
  const s = shot(t), pit = s.pitch * Math.PI / 180;
  return { pos: [s.tgt[0] + Math.sin(s.yaw) * Math.cos(pit) * s.dist, s.tgt[1] + Math.sin(pit) * s.dist, s.tgt[2] + Math.cos(s.yaw) * Math.cos(pit) * s.dist], yaw: s.yaw, dist: s.dist, pitchDeg: s.pitch };
}, { duration: TL.total, fps: 24 });
if (!camCheck.ok) console.warn('camera path jumps:', JSON.stringify(camCheck.issues.slice(0, 4)));
const STATIC = location.search.includes('static');
if (!STATIC) H.setCameraController((t, dt, ctx) => {
  const s = shot(t), pit = s.pitch * Math.PI / 180;
  ctx.target.set(s.tgt[0], s.tgt[1], s.tgt[2]);
  ctx.camera.position.set(s.tgt[0] + Math.sin(s.yaw) * Math.cos(pit) * s.dist, s.tgt[1] + Math.sin(pit) * s.dist, s.tgt[2] + Math.cos(s.yaw) * Math.cos(pit) * s.dist);
  ctx.camera.lookAt(ctx.target);
  ctx.setFocus(s.tgt[0], 1.7, s.tgt[2]);
  ctx.fitShadow(ctx.lights, ctx.target);
});

window.__dbg = { H, get van() { return van; }, TL, shot };
H.start();
