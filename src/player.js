// v0.3 player: shot list → frames.
// Layers per shot: paper → far (parallax 0.35) → back (1.0) → actors (1.0) → front (1.15) → overlays.
// Camera: size wide/medium/close on a point or actor; move push / pull / pan-left / pan-right / follow / static.
// Tweens (walks) live on a paused GSAP timeline that is seeked per frame, so rendering is deterministic.
import { gsap } from '../node_modules/gsap/gsap-core.js';
import rough from '../node_modules/roughjs/bundled/rough.esm.js';
import { PAL, BOIL, resetParts, paper, ink, shape, handText, ellipse, rng } from './ink.js';
import { MORTIMER, GRISTLE, TALLY, POSE, drawCast } from './cast.js';
import { makePerson } from './people.js';
import { ACTIONS, walkPose, idlePose, mergePoses } from './actions.js';
import { titleText, logoCanvas } from './brand.js';
import { SETS, V, applyVariant } from './sets.js';
import { HERO } from './props.js';

let TL, W, H, FPS, GTL, US = null, WORLD = null; const SUBS = []; const CACHE = {}, LASTFRAME = {};
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const ease = t => { t = Math.min(Math.max(t, 0), 1); return t * t * (3 - 2 * t); };
const RIGS = { mortimer: MORTIMER, gristle: GRISTLE, tally: TALLY };
const rigFor = (who, locale, age) => RIGS[who] || makePerson(Number(String(who).split(':')[1] || 1), locale || V.locale, age);
const HEAD_H = { mortimer: 480, gristle: 320, tally: 110 };
// Rig normalisation so every adult follows the same body spec (heights to top of head, at scale 1):
// Mortimer 552 (tall), townsfolk 510–600, Mrs. Gristle 370 in her rig → ×1.2 ≈ 445 (short and stout).
const RIG_SIZE = { gristle: 1.2 };
const PAR = { far: 0.35, back: 1, front: 1.15 };
const PAN = 110;                       // px of camera travel for pan-left / pan-right

// ---------- size rule ----------
function actorScale(sh, a) { const set = SETS[sh.set]; if (a.perch || !set.depth) return a.scale || 1; return set.depth(a.at[1]) * (a.size || 1) * (RIG_SIZE[a.who] || 1); }

// ---------- camera ----------
const SIZES = { wide: 1, medium: 1.65, close: 2.6 };
function baseCamera(sh) {
  const cam = sh.camera || {}; const z = SIZES[cam.size || 'wide']; let c = [W / 2, H / 2];
  if (Array.isArray(cam.on)) c = cam.on;
  else if (cam.on) { const a = sh.actors.find(x => x.id === cam.on); const s = actorScale(sh, a);
    const hh = (HEAD_H[a.who] || 440) * s; c = [a.at[0], a.at[1] - (cam.size === 'close' ? hh * 0.92 : hh * 0.7)]; }
  return { z, cx: c[0], cy: c[1] };
}
function margin(sh) {
  const cam = sh.camera || {};
  if (cam.move === 'follow') { const a = sh.actors.find(x => x.id === cam.on); return Math.ceil(Math.abs((a.to ?? a.at[0]) - a.at[0]) * baseCamera(sh).z * PAR.front) + 200; }
  return 200;
}
function camOffset(sh, t) {     // screen-space horizontal offset of the "1.0" layer at time t
  const cam = sh.camera || {}, k = ease((t - sh.start) / (sh.end - sh.start));
  if (cam.move === 'pan-left') return PAN * (1 - 2 * k);
  if (cam.move === 'pan-right') return -PAN * (1 - 2 * k);
  if (cam.move === 'follow') { const a = sh.actors.find(x => x.id === cam.on); return -(a.pos.x - a.at[0]) * baseCamera(sh).z; }
  return 0;
}
const camMatrix = (cam, M) => [cam.z, 0, 0, cam.z, W / 2 - cam.cx * cam.z + M, H / 2 - cam.cy * cam.z];

function layers(sh, boil) {
  const key = `${sh.index}:${boil}`; if (CACHE[key]) return CACHE[key];
  applyVariant(sh); const set = SETS[sh.set], cam = baseCamera(sh), M = margin(sh), m = camMatrix(cam, M);
  const make = fn => { if (!fn) return null; const c = cv(W + 2 * M, H), x = c.getContext('2d'); x.setTransform(...m); BOIL.seed = boil + 1; resetParts(); fn.call(set, x); return c; };
  const base = cv(W, H); paper(base.getContext('2d'), W, H, { base: set.paper, vignette: 0.7, seed: 11 });
  return (CACHE[key] = { M, base, far: make(set.far), back: make(set.draw), front: make(set.front) });
}

// ---------- crowds → people ----------
function expandCrowds(sh) {
  const out = [];
  for (const a of sh.actors) {
    if (!a.crowd) { out.push(a); continue; }
    const c = a.crowd, r = rng(c.seed || 1), [x0, y0, x1, y1] = c.area;
    for (let n = 0; n < c.n; n++) {
      const y = y0 + r() * (y1 - y0), x = x0 + r() * (x1 - x0), who = `person:${(c.seed || 1) * 100 + n}`;
      const p = { id: `${a.id || 'crowd'}${n}`, who, at: [x, y], crowd: true, age: Array.isArray(c.age) ? c.age[n % c.age.length] : c.age };
      if (c.walk) { const dir = c.walk === 'left' ? -1 : c.walk === 'right' ? 1 : (r() < 0.5 ? -1 : 1); const speed = (c.speed || 140) * (0.8 + r() * 0.5);
        const dur = sh.end - sh.start; p.to = x + dir * speed * dur; p.walk = [0, dur]; }
      if (c.queue) p.at = [x0 + n * (x1 - x0) / Math.max(1, c.n - 1) + (r() - 0.5) * 30, y0 + (r() - 0.5) * (y1 - y0)];
      if (c.fidget) p.actions = [{ do: r() < 0.5 ? 'shrug' : 'nod', at: r() * Math.max(0.5, sh.end - sh.start - 2), dur: 1.4 }];
      out.push(p);
    }
  }
  sh.actors = out;
}

// ---------- timeline ----------
function buildTimeline() {
  const tl = gsap.timeline({ paused: true });
  for (const sh of [...TL.shots, ...SUBS]) for (const a of sh.actors) {
    a.pos = { x: a.at[0] };
    if (a.to != null) { const [t0, dur] = a.walk || [0, sh.end - sh.start - 0.5];
      tl.to(a.pos, { x: a.to, duration: dur, ease: a.crowd ? 'none' : 'power1.inOut' }, sh.start + t0); a.walkWin = [sh.start + t0, sh.start + t0 + dur]; }
  }
  return tl;
}

// ---------- inserts ----------
function chart(ctx, spec, k, box) {
  const rc = rough.canvas(ctx.canvas);
  handText(ctx, spec.title, box.cx, box.top + 60, { size: 52 });
  if (spec.subtitle) handText(ctx, spec.subtitle, box.cx, box.top + 116, { size: 30, weight: 'normal' });
  const bars = spec.bars, n = bars.length, x0 = box.x0, x1 = box.x1, base = box.base, maxH = 420;
  const max = Math.max(...bars.map(b => b[1])) * 1.1, bw = (x1 - x0) / n * 0.55;
  bars.forEach(([label, v, col], i) => {
    const kk = ease((k - i * 0.25) / 0.9), bx = x0 + (i + 0.5) * (x1 - x0) / n - bw / 2, bh = maxH * v / max * kk, hi = spec.highlight === i;
    if (bh > 2) rc.rectangle(bx, base - bh, bw, bh, { fill: col || (hi ? PAL.red : '#6b7f8c'), fillStyle: 'hachure', hachureGap: 9, fillWeight: 2.4, stroke: PAL.ink, strokeWidth: 4, roughness: 1.8, seed: 7 + i + BOIL.seed * 13 });
    handText(ctx, `${(v * kk).toFixed(spec.decimals || 0)}${spec.unit || ''}`, bx + bw / 2, base - bh - 34, { size: 46, color: hi ? PAL.red : PAL.ink });
    handText(ctx, label, bx + bw / 2, base + 40, { size: 32 });
  });
  ink(ctx, [[x0 - 40, base], [x1 + 40, base + 4]], { size: 5 });
  if (spec.source) handText(ctx, 'Source: ' + spec.source, box.cx, box.source, { size: 22, weight: 'normal', color: '#5a4a3a' });
}

const MAPPTS = {};
function mapInsert(ctx, spec, k, box) {   // outlines draw in over 1.6 s, then dots pop in with a counter
  const { polys } = US; const kx = Math.cos(38 * Math.PI / 180);
  const lon0 = -125, lon1 = -66.5, lat0 = 24.3, lat1 = 49.5;
  const sc = Math.min((box.x1 - box.x0) / ((lon1 - lon0) * kx), (box.y1 - box.y0) / (lat1 - lat0));
  const ox = box.cx - (lon1 - lon0) * kx * sc / 2, oy = (box.y0 + box.y1) / 2 - (lat1 - lat0) * sc / 2;
  const P = ([lon, lat]) => [ox + (lon - lon0) * kx * sc, oy + (lat1 - lat) * sc];
  handText(ctx, spec.title, box.cx, box.top + 50, { size: 50 });
  const shown = Math.floor(polys.length * ease(k / 1.6));
  polys.slice(0, shown).forEach((poly, n) => shape(ctx, poly.map(P), { fill: n % 2 ? '#d9cba8' : '#d2c39d', outline: 3, jit: 1.2 }));
  if (spec.dots) {
    const key = JSON.stringify(spec.dots);
    if (!MAPPTS[key]) { const r = rng(spec.dots.seed || 4), pts = []; let tries = 0;
      while (pts.length < spec.dots.n && tries < spec.dots.n * 60) { tries++; const ll = [lon0 + r() * (lon1 - lon0), lat0 + r() * (lat1 - lat0)];
        if (polys.some(pl => inside(ll, pl))) pts.push(ll); } MAPPTS[key] = pts; }
    const dk = ease((k - 1.6) / 2.4), nShow = Math.floor(MAPPTS[key].length * dk);
    MAPPTS[key].slice(0, nShow).forEach((ll, n) => { const [x, y] = P(ll); shape(ctx, ellipse(x, y, 7, 7, 8, 0.2, 600 + (n % 50)), { fill: spec.dots.color || PAL.red, outline: 2 }); });
    if (spec.dots.counter) handText(ctx, `${Math.round(spec.dots.counter * dk).toLocaleString('en-US')} ${spec.dots.label || ''}`, box.cx, box.y1 + 12, { size: 44, color: PAL.red });
  }
  if (spec.source) handText(ctx, 'Source: ' + spec.source, box.cx, box.source, { size: 22, weight: 'normal', color: '#5a4a3a' });
}
function inside([x, y], poly) { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const [xi, yi] = poly[i], [xj, yj] = poly[j];
  if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; }

function card(ctx, x, y, w, h, big, small, k) {
  if (k <= 0) return; ctx.save(); ctx.translate(x + w / 2, y + h / 2);
  const s = 0.6 + 0.4 * ease(k / 0.6); ctx.scale(s, s); ctx.rotate(-0.04); ctx.globalAlpha = Math.min(1, k * 3);
  shape(ctx, [[-w / 2, -h / 2], [w / 2, -h / 2 + 6], [w / 2 - 4, h / 2], [-w / 2 + 4, h / 2 - 4]], { fill: PAL.cream, outline: 6, jit: 3 });
  handText(ctx, big, 0, -h * 0.12, { size: h * 0.42, color: PAL.red });
  if (small) handText(ctx, small, 0, h * 0.28, { size: Math.min(h * 0.13, w * 0.85 / (small.length * 0.5)), color: PAL.ink, weight: 'normal' });
  ctx.restore();
}

// ---------- actors ----------
function drawActors(ctx, sh, t, i, which) {
  const amp = TL.amps[Math.min(i, TL.amps.length - 1)] || 0, V = TL.visemes || [], vis = V[Math.min(i, V.length - 1)] ?? 1;
  const speaker = sh.vo ? null : (sh.speaker || (sh.actors.some(a => a.id === 'mortimer') ? 'mortimer' : null));
  for (const a of which) {
    const x = a.pos.x, walking = a.walkWin && t >= a.walkWin[0] && t <= a.walkWin[1];
    const wAmt = walking ? (a.crowd ? 1 : Math.min(1, (t - a.walkWin[0]) / 0.25, (a.walkWin[1] - t) / 0.25)) : 0;
    const dirLeft = a.to != null ? a.to < a.at[0] : a.face === 'left';
    const acts = (a.actions || []).map(ac => { const at = sh.start + ac.at, d = ac.dur || 1.2; return t >= at && t <= at + d && ACTIONS[ac.do] ? ACTIONS[ac.do](t - at, d) : null; });
    const pose = mergePoses(idlePose(t, a.at[0] * 0.01), wAmt > 0 ? walkPose(Math.abs(x - a.at[0]) / 38, wAmt) : null, ...acts);
    if (a.id === speaker) { POSE.mouth = amp; POSE.viseme = vis; pose.rot.head = (pose.rot.head || 0) + amp * 0.05; }
    POSE.blink = ((t + a.at[0] * 0.003) % 3.4) < 0.12 ? 1 : 0;
    POSE.look = wAmt > 0 ? 1 : (a.look ?? Math.sin(t * 0.7 + a.at[0]) * 0.5);     // walking: eyes forward along the path
    const s = actorScale(sh, a), flip = a.flip ?? (dirLeft && a.who !== 'tally');
    const lean = wAmt * 0.06 * (flip ? -1 : 1);
    if (a.who !== 'tally') shape(ctx, ellipse(x, a.at[1], 95 * s, 18 * s, 14, 0.1, 300), { fill: 'rgba(34,28,22,0.22)', outline: 0 });
    drawCast(ctx, rigFor(a.who, a.locale, a.age), x, a.at[1] + pose.dy * s, s, { rot: pose.rot, flip, lean });
    POSE.mouth = 0; POSE.viseme = 0; POSE.blink = 0; POSE.look = 0;
  }
}

// ---------- one shot ----------
function renderShot(sh, t, i) {
  const boil = Math.floor(i / 2) % 3, lt = t - sh.start, dur = sh.end - sh.start;
  if (sh.panels) return renderPanels(sh, t, i);
  if (sh.brand === 'intro') return renderIntro(sh, t, i);
  const L = layers(sh, boil), cam = baseCamera(sh), off = camOffset(sh, t); applyVariant(sh);
  const scene = cv(W, H), ctx = scene.getContext('2d');
  ctx.drawImage(L.base, 0, 0);
  if (L.far) ctx.drawImage(L.far, -L.M + off * PAR.far, 0);
  if (L.back) ctx.drawImage(L.back, -L.M + off * PAR.back, 0);
  BOIL.seed = 10 + boil; resetParts();
  const m = camMatrix(cam, 0), setCam = () => ctx.setTransform(m[0], 0, 0, m[3], m[4] + off, m[5]);
  setCam();
  const sorted = [...sh.actors].sort((a, b) => a.at[1] - b.at[1]);
  drawActors(ctx, sh, t, i, sorted.filter(a => a.layer === 'behind'));
  if (L.front) { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(L.front, -L.M + off * PAR.front, 0); setCam(); }
  drawActors(ctx, sh, t, i, sorted.filter(a => a.layer !== 'behind'));
  if (sh.chart) chart(ctx, sh.chart, lt, SETS[sh.set].chartBox);
  if (sh.map) (sh.map.region === 'world' ? worldInsert : mapInsert)(ctx, sh.map, lt, SETS[sh.set].mapBox);
  if (sh.insert) { const h = HERO[sh.insert.prop]; ctx.save(); ctx.translate(960, 470); ctx.rotate(sh.insert.tilt ?? -0.03); ctx.scale(sh.insert.scale || 1.3, sh.insert.scale || 1.3);
    if (h) h(ctx, V, sh.insert.text || []); ctx.restore(); }
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  const mv = (sh.camera || {}).move || 'push', k = ease(lt / dur); let z = 1;
  if (mv === 'push') z = 1 + 0.08 * k; if (mv === 'pull') z = 1.08 - 0.08 * k;
  const out = cv(W, H), o = out.getContext('2d');
  o.translate(W / 2, H / 2); o.scale(z, z); o.translate(-W / 2, -H / 2); o.drawImage(scene, 0, 0); o.setTransform(1, 0, 0, 1, 0, 0);
  if (sh.dark) {   // blackout: darken the scene, optionally leaving a warm candle/torch glow at sh.glow [x, y, r]
    const a = sh.dark, d = `rgba(10,12,30,${a})`;
    if (sh.glow) { const [gx, gy, gr] = sh.glow, g = o.createRadialGradient(gx, gy, gr * 0.15, gx, gy, gr);
      g.addColorStop(0, 'rgba(255,190,90,0.10)'); g.addColorStop(0.35, `rgba(10,12,30,${a * 0.35})`); g.addColorStop(1, d); o.fillStyle = g; }
    else o.fillStyle = d;
    o.fillRect(0, 0, W, H); }
  BOIL.seed = 20 + boil; resetParts();
  if (!sh.chart && !sh.map) { const ls = sh.lines.filter(l => l.card); ls.forEach((l, n) => { const until = n + 1 < ls.length ? ls[n + 1].start : sh.end; if (t <= until) card(o, TL.vertical ? 1030 : 1330, 90, 500, 280, l.card.big, l.card.small, t - l.start); }); }
  if (sh.headline) headline(o, sh.headline, lt);
  if (sh.set === 'endcard') { titleText(o, sh.endTitle || 'WATCH NEXT', W / 2, 120, 84, { seed: 61 });
    handText(o, sh.endLine || 'Mind the small catastrophes.', 520, 790, { size: 40, weight: 'normal', color: PAL.cream });
    handText(o, sh.endSub || 'Subscribe for the next one', 1410, 790, { size: 40, weight: 'normal', color: '#e8b04a' }); }
  if (sh.stamp) { o.save(); if (TL.vertical) o.translate(330, 0); o.save(); o.font = 'bold 72px "DejaVu Serif"'; const sw = o.measureText(sh.stamp).width * 0.9 + 80; o.restore();
    shape(o, [[60, 50], [60 + sw, 40], [66 + sw, 150], [66, 160]], { fill: PAL.cream, outline: 7, jit: 4 }); handText(o, sh.stamp, 63 + sw / 2, 100, { size: 72, color: PAL.red });  o.restore(); }
  return out;
}

// ---------- headline: a newspaper spins in, as in old films ----------
function headline(o, h, lt) {
  const k = ease(lt / 0.9); if (k <= 0) return;
  o.save(); o.fillStyle = `rgba(20,14,10,${0.55 * k})`; o.fillRect(0, 0, W, H);
  o.translate(W / 2, H / 2 - 20); o.rotate((1 - k) * Math.PI * 4 - 0.04); o.scale(0.15 + 0.85 * k, 0.15 + 0.85 * k);
  shape(o, [[-640, -400], [640, -414], [652, 400], [-628, 412]], { fill: '#e9e0c6', outline: 8, jit: 3 });
  handText(o, h.paper || 'THE DAILY LEDGER', 0, -330, { size: 58, font: 'DejaVu Serif' });
  ink(o, [[-590, -285], [590, -290]], { size: 5 }); ink(o, [[-590, -270], [590, -275]], { size: 2 });
  if (h.date) handText(o, h.date, 0, -250, { size: 28, weight: 'normal' });
  const words = h.text.split(' '), rows = []; let cur = '';
  for (const w of words) { if ((cur + ' ' + w).trim().length > 18) { rows.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); } rows.push(cur);
  rows.forEach((r, n) => handText(o, r, 0, -140 + n * 105 + (3 - rows.length) * 50, { size: 96, color: PAL.ink }));
  if (h.sub) handText(o, h.sub, 0, 250, { size: 38, weight: 'normal' });
  for (let yy = 310; yy < 380; yy += 22) ink(o, [[-560, yy], [560, yy - 2]], { size: 2, color: 'rgba(34,28,22,0.35)' });
  if (h.source) handText(o, h.source, 0, 375, { size: 22, weight: 'normal', color: '#5a4a3a' });
  o.restore();
}

// ---------- panels: 2 or 3 sub-shots side by side (split screen / comic strip) ----------
function renderPanels(sh, t, i) {
  const n = sh.panels.length, gap = 26, top = 40, bottom = 40, pw = (W - gap * (n + 1)) / n, ph = H - top - bottom;
  const out = cv(W, H), o = out.getContext('2d'); paper(o, W, H, { base: '#2a211b', vignette: 0.5, seed: 12 });
  const lt = t - sh.start, dur = sh.end - sh.start;
  sh.panels.forEach((p, k) => {
    const appear = sh.reveal ? (p.at ?? k * dur / n * 0.8) : 0; if (lt < appear) return;
    const img = renderShot(p, t, i), cw = Math.min(W, H * pw / ph), cx = W / 2 - cw / 2, x = gap + k * (pw + gap);
    o.save(); o.globalAlpha = Math.min(1, (lt - appear) / 0.3 + (sh.reveal ? 0 : 1)); o.drawImage(img, cx, 0, cw, H, x, top, pw, ph); o.restore();
    BOIL.seed = 50 + (Math.floor(i / 2) % 3); resetParts();
    shape(o, [[x, top], [x + pw, top - 2], [x + pw + 2, top + ph], [x - 2, top + ph + 2]], { fill: 'rgba(0,0,0,0)', outline: 9, jit: 2 });
    if (p.label) { o.save(); o.font = 'bold 44px "DejaVu Serif"'; const lw = o.measureText(p.label).width * 0.9 + 50; o.restore();
      shape(o, [[x + 20, top + 20], [x + 20 + lw, top + 16], [x + 24 + lw, top + 86], [x + 24, top + 90]], { fill: PAL.cream, outline: 6, jit: 3 });
      handText(o, p.label, x + 22 + lw / 2, top + 54, { size: 44, color: PAL.red }); }
  });
  return out;
}

// ---------- world map: outlines draw in, highlighted countries pop in one by one with labels ----------
function worldInsert(ctx, spec, k, box) {
  const lon0 = -170, lon1 = 180, lat0 = -56, lat1 = 80;
  const sc = Math.min((box.x1 - box.x0) / (lon1 - lon0), (box.y1 - box.y0) / (lat1 - lat0));
  const ox = box.cx - (lon1 - lon0) * sc / 2, oy = (box.y0 + box.y1) / 2 - (lat1 - lat0) * sc / 2 + 20;
  const P = ([lon, lat]) => [ox + (Math.max(lon, lon0) - lon0) * sc, oy + (lat1 - lat) * sc];
  handText(ctx, spec.title, box.cx, box.top + 50, { size: 50 });
  const hi = spec.highlight || [], idx = hi.map(h => WORLD.names.indexOf(h.name));
  const shown = Math.floor(WORLD.polys.length * ease(k / 1.2));
  WORLD.polys.slice(0, shown).forEach((poly, n) => { const h = idx.indexOf(WORLD.owner[n]), at = h >= 0 ? (hi[h].at ?? 1.4 + h * 0.9) : 0;
    const on = h >= 0 && k >= at; shape(ctx, poly.map(P), { fill: on ? (hi[h].color || PAL.red) : (n % 2 ? '#d9cba8' : '#d2c39d'), outline: on ? 3 : 2, jit: 0.8, hatch: on ? 0.3 : 0 }); });
  hi.forEach((h, n) => { const at = h.at ?? 1.4 + n * 0.9; if (k < at || idx[n] < 0) return;
    const rings = WORLD.polys.filter((_, m) => WORLD.owner[m] === idx[n]).sort((a, b) => b.length - a.length)[0];
    const c = rings.reduce((a, p) => [a[0] + p[0] / rings.length, a[1] + p[1] / rings.length], [0, 0]), [x, y] = P(c);
    const [dx, dy] = h.offset || [0, -110], kk = ease((k - at) / 0.4);
    ink(ctx, [[x, y], [x + dx * kk, y + dy * kk]], { size: 4 });
    if (kk > 0.6) { ctx.save(); ctx.font = 'bold 40px "DejaVu Serif"'; const lw = ctx.measureText(h.label || h.name).width * 0.9 + 40; ctx.restore();
      shape(ctx, [[x + dx - lw / 2, y + dy - 34], [x + dx + lw / 2, y + dy - 38], [x + dx + lw / 2 + 4, y + dy + 30], [x + dx - lw / 2 + 2, y + dy + 34]], { fill: PAL.cream, outline: 5, jit: 2 });
      handText(ctx, h.label || h.name, x + dx, y + dy - 2, { size: 40, color: h.color || PAL.red }); } });
  if (spec.source) handText(ctx, 'Source: ' + spec.source, box.cx, box.source, { size: 22, weight: 'normal', color: '#5a4a3a' });
}

// ---------- intro sting: an ink blot opens, the logo stamps in, the name writes itself ----------
let LOGO = null;
function renderIntro(sh, t, i) {
  const lt = t - sh.start, out = cv(W, H), o = out.getContext('2d'), boil = Math.floor(i / 2) % 3;
  paper(o, W, H, { base: '#2a211b', vignette: 0.6, seed: 31 });
  BOIL.seed = 70 + boil; resetParts();
  const blob = ease(Math.min(1, lt / 0.5)) * 520; if (blob > 4) shape(o, ellipse(W / 2, H / 2 - 60, blob * 1.25, blob, 30, 0.12, 990 + boil), { fill: '#cbbb94', outline: 10, jit: 3 });
  LOGO = LOGO || logoCanvas(520);
  const k = lt < 0.35 ? 0 : Math.min(1, (lt - 0.35) / 0.35), bounce = k < 1 ? 0.6 + 0.55 * ease(k) : 1 + 0.04 * Math.sin((lt - 0.7) * 3);
  if (k > 0) { o.save(); o.translate(W / 2, H / 2 - 110); o.rotate((1 - k) * -0.5); o.scale(bounce, bounce); o.drawImage(LOGO, -190, -190, 380, 380); o.restore(); }
  const name = 'SMALL CATASTROPHES', n = Math.floor(Math.max(0, (lt - 0.8) / 0.9) * name.length);
  if (n > 0) titleText(o, name.slice(0, n), W / 2 - (name.length - n) * 0, H / 2 + 190, 88, { seed: 41 });
  if (lt > 1.9) { o.save(); o.globalAlpha = Math.min(1, (lt - 1.9) / 0.4); handText(o, sh.tagline || 'everyday systems, breaking hour by hour', W / 2, H / 2 + 290, { size: 40, weight: 'normal', color: '#3a2e25' }); o.restore(); }
  return out;
}

// ---------- vertical 9:16: hook on top, the shot cropped near-square in the middle, big captions below ----------
let VBG = null;
// v2 (TL.vstyle === 'full'): the shot fills the upper 80% of the frame, cropped tight on whoever the camera is on,
// with a punch-in on the very first frames, the hook big over the picture for 3 s, captions in a strip below.
function verticalFull(out, sh, t, i) {
  const VW = 1080, VH = 1920, v = cv(VW, VH), o = v.getContext('2d');
  if (!VBG) { VBG = cv(VW, VH); paper(VBG.getContext('2d'), VW, VH, { base: '#2a211b', vignette: 0.55, seed: 33 }); }
  o.drawImage(VBG, 0, 0);
  const board = sh.chart || sh.map || sh.insert || sh.panels || sh.headline;
  const ph = 1540, cw = sh.insert ? 1560 : board ? 1350 : Math.round(H * VW / ph);
  const onA = (sh.actors || []).find(a => a.id === (sh.camera || {}).on) || (sh.actors || []).find(a => a.id === 'mortimer' || a.id === 'gristle');
  const cx = sh.vcrop ?? (sh.set === 'desk' && (sh.chart || sh.map) ? SETS.desk.chartBox.cx : board ? W / 2 : onA ? onA.at[0] : W / 2 + (sh.vshift || 0));
  const sx = Math.max(0, Math.min(W - cw, cx - cw / 2));
  const z = t < 0.8 ? 1 + 0.12 * (1 - ease(t / 0.8)) : 1;          // punch-in so frame 0 is already moving
  o.save(); o.beginPath(); o.rect(0, 0, VW, ph); o.clip();
  if (board) { const dh = Math.round(H * VW / cw); o.drawImage(out, sx, 0, cw, H, 0, (ph - dh) / 2, VW, dh); }
  else { o.translate(VW / 2, ph / 2); o.scale(z, z); o.translate(-VW / 2, -ph / 2); o.drawImage(out, sx, 0, cw, H, 0, 0, VW, ph); }
  o.restore();
  BOIL.seed = 80 + (Math.floor(i / 2) % 3); resetParts();
  ink(o, [[0, ph], [VW, ph + 3]], { size: 9 });
  if (t < 3.2) {   // hook over the picture
    const a = t < 2.8 ? 1 : 1 - (t - 2.8) / 0.4; o.save(); o.globalAlpha = a;
    const g = o.createLinearGradient(0, 0, 0, 640); g.addColorStop(0, 'rgba(20,14,10,0.95)'); g.addColorStop(0.6, 'rgba(20,14,10,0.8)'); g.addColorStop(1, 'rgba(20,14,10,0)'); o.fillStyle = g; o.fillRect(0, 0, VW, 640);
    const words = (TL.hook || '').split(' '), rows = []; let cur = '';
    for (const w of words) { if ((cur + ' ' + w).trim().length > 14) { rows.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); } if (cur) rows.push(cur);
    rows.forEach((r, n) => titleText(o, r.toUpperCase(), VW / 2, 190 + n * 100, 80, { seed: 90 + n, fill: n === rows.length - 1 ? '#e8b04a' : PAL.cream }));
    o.restore(); }
  const line = sh.lines.find(l => t >= l.start && t < l.end + 0.3);
  if (line) { const c = captionFor(line, t).toUpperCase(), ws = c.split(' '), half = c.length > 18 ? Math.ceil(ws.length / 2) : ws.length;
    titleText(o, ws.slice(0, half).join(' '), VW / 2, ph + 120, 70, { seed: 21 + c.length });
    if (half < ws.length) titleText(o, ws.slice(half).join(' '), VW / 2, ph + 215, 70, { seed: 22 + c.length }); }
  LOGO = LOGO || logoCanvas(520); o.drawImage(LOGO, 40, VH - 120, 80, 80);
  handText(o, 'SMALL CATASTROPHES · full episode on the channel', 590, VH - 78, { size: 30, weight: 'normal', color: '#cbbb94' });
  return v;
}
function vertical(out, sh, t, i) {
  if (TL.vstyle === 'full') return verticalFull(out, sh, t, i);
  const VW = 1080, VH = 1920, v = cv(VW, VH), o = v.getContext('2d');
  if (!VBG) { VBG = cv(VW, VH); paper(VBG.getContext('2d'), VW, VH, { base: '#2a211b', vignette: 0.55, seed: 33 }); }
  o.drawImage(VBG, 0, 0);
  const cw = 1180, cx = sh.vcrop ?? (sh.set === 'desk' && (sh.chart || sh.map) ? SETS.desk.chartBox.cx : sh.panels ? W / 2 : W / 2 + (sh.vshift || 0));
  const sx = Math.max(0, Math.min(W - cw, cx - cw / 2)), top = 360, dh = Math.round(H * VW / cw);
  o.drawImage(out, sx, 0, cw, H, 0, top, VW, dh);
  BOIL.seed = 80 + (Math.floor(i / 2) % 3); resetParts();
  ink(o, [[0, top], [VW, top - 3]], { size: 9 }); ink(o, [[0, top + dh], [VW, top + dh + 3]], { size: 9 });
  const words = (TL.hook || '').split(' '), rows = []; let cur = '';
  for (const w of words) { if ((cur + ' ' + w).trim().length > 18) { rows.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); } if (cur) rows.push(cur);
  rows.forEach((r, n) => titleText(o, r.toUpperCase(), VW / 2, 140 + n * 96 - (rows.length - 2) * 40, 78, { seed: 90 + n, fill: n === rows.length - 1 ? '#e8b04a' : PAL.cream }));
  const line = sh.lines.find(l => t >= l.start && t < l.end + 0.3);
  if (line) { const c = captionFor(line, t).toUpperCase(), ws = c.split(' '), half = c.length > 20 ? Math.ceil(ws.length / 2) : ws.length;
    titleText(o, ws.slice(0, half).join(' '), VW / 2, top + dh + 150, 66, { seed: 21 + c.length });
    if (half < ws.length) titleText(o, ws.slice(half).join(' '), VW / 2, top + dh + 240, 66, { seed: 22 + c.length }); }
  LOGO = LOGO || logoCanvas(520); o.drawImage(LOGO, 60, VH - 230, 150, 150);
  handText(o, 'SMALL CATASTROPHES', 520, VH - 175, { size: 44, color: PAL.cream });
  handText(o, 'full episode on the channel', 520, VH - 120, { size: 30, weight: 'normal', color: '#cbbb94' });
  return v;
}

// ---------- transitions ----------
function inkBlob(o, k, boil) {
  if (k <= 0) return; BOIL.seed = 30 + boil; resetParts(); const r = k * 1250;
  shape(o, ellipse(W / 2, H / 2, r * 1.2, r, 26, 0.18, 400 + boil), { fill: PAL.ink, outline: 0, jit: 14 });
  for (let n = 0; n < 7; n++) { const a = n * 0.9 + boil, d = r * 1.15; shape(o, ellipse(W / 2 + Math.cos(a) * d, H / 2 + Math.sin(a) * d * 0.8, r * 0.18, r * 0.15, 12, 0.3, 410 + n), { fill: PAL.ink, outline: 0 }); }
}
function iris(o, k) { if (k <= 0) return; const r = (1 - k) * 1150;
  o.save(); o.fillStyle = PAL.ink; o.beginPath(); o.rect(0, 0, W, H); o.arc(W / 2, H / 2, Math.max(r, 0.1), 0, Math.PI * 2, true); o.fill(); o.restore(); }
function tearMask(k, seed) { const x = W * (1 - ease(k)); const pts = [[x, -10]]; let s = seed;
  for (let y = 0; y <= H + 40; y += 36) { s = (s * 9301 + 49297) % 233280; pts.push([x + (s / 233280 - 0.5) * 40, y]); }
  return pts.concat([[W + 10, H + 10], [W + 10, -10]]); }

window.setup = (timeline, mapData) => {
  TL = timeline; [W, H] = TL.size; FPS = TL.fps; US = mapData.us || mapData; WORLD = mapData.world || null;
  TL.shots.forEach((s, i) => { s.index = i; s.actors = s.actors || []; expandCrowds(s);
    (s.panels || []).forEach((p, k) => { Object.assign(p, { index: `${i}p${k}`, start: s.start, end: s.end, lines: [], actors: p.actors || [] }); expandCrowds(p); SUBS.push(p); }); });
  GTL = buildTimeline(); return Math.round(TL.duration * FPS);
};

window.frame = (i) => {
  const t = i / FPS; GTL.seek(t, false);
  let si = TL.shots.findIndex(s => t >= s.start && t < s.end); if (si < 0) si = TL.shots.length - 1;
  const sh = TL.shots[si], boil = Math.floor(i / 2) % 3, lt = t - sh.start;
  if (si !== frame.last) { frame.last = si; const keep = new Set([si - 1, si, si + 1]);     // free layer canvases of shots we left
    for (const k of Object.keys(CACHE)) { const n = parseInt(k); if (!keep.has(n)) delete CACHE[k]; }
    for (const k of Object.keys(LASTFRAME)) if (!keep.has(Number(k))) delete LASTFRAME[k]; }
  let out = renderShot(sh, t, i);
  const prev = TL.shots[si - 1], next = TL.shots[si + 1];
  if (sh.transition === 'tear' && prev && lt < 0.7) {
    if (!LASTFRAME[prev.index]) { GTL.seek(prev.end - 0.001, false); LASTFRAME[prev.index] = renderShot(prev, prev.end - 0.001, Math.round(prev.end * FPS) - 1); GTL.seek(t, false); }
    const comp = cv(W, H), c = comp.getContext('2d'); c.drawImage(LASTFRAME[prev.index], 0, 0);
    const mk = tearMask(lt / 0.7, 777); c.save(); c.beginPath(); mk.forEach(([x, y], n) => n ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); c.clip(); c.drawImage(out, 0, 0); c.restore();
    BOIL.seed = 40 + boil; resetParts(); ink(c, mk.slice(0, -2), { size: 7, smooth: false, jit: 1 }); out = comp;
  }
  const o2 = out.getContext('2d');
  if (next?.transition === 'ink' && t > sh.end - 0.35) inkBlob(o2, (t - (sh.end - 0.35)) / 0.35, boil);
  if (sh.transition === 'ink' && lt < 0.4) inkBlob(o2, 1 - lt / 0.4, boil);
  if (next?.transition === 'iris' && t > sh.end - 0.45) iris(o2, (t - (sh.end - 0.45)) / 0.45);
  if (sh.transition === 'iris' && lt < 0.45) iris(o2, 1 - lt / 0.45);
  if (sh.fadeIn && lt < 0.6) { o2.fillStyle = `rgba(20,14,10,${1 - lt / 0.6})`; o2.fillRect(0, 0, W, H); }
  if (sh.fadeOut && t > sh.end - 0.8) { o2.fillStyle = `rgba(20,14,10,${(t - sh.end + 0.8) / 0.8})`; o2.fillRect(0, 0, W, H); }
  if (TL.vertical) return vertical(out, sh, t, i).toDataURL('image/jpeg', 0.92);
  const line = sh.lines.find(l => t >= l.start && t < l.end + 0.3);
  if (line) { const c = captionFor(line, t); titleText(o2, c.toUpperCase(), W / 2, H - 70, 54, { seed: 21 + c.length }); }
  return out.toDataURL('image/jpeg', 0.92);
};

// Caption chunks: break after punctuation, keep chunks ≤ 34 chars, never end a chunk on a small joining word.
const JOIN = new Set(['a', 'an', 'the', 'of', 'to', 'in', 'on', 'at', 'for', 'and', 'or', 'but', 'with', 'from', 'by', 'is', 'are', 'was', 'that', 'their', 'your', 'its', 'her', 'his', 'my', 'every', 'no', 'just', 'it', 'they', 'you', 'we', 'i', 'as', 'so', 'than', 'who', 'what', 'about', 'into', 'over', 'had', 'has', 'have', 'be', 'were', 'all', 'more', 'most', 'some', 'only', 'one', 'two', 'this', 'these', 'those', 'can', 'would', 'will', "don't", "didn't", "can't", "isn't", 'not', 'very', 'how', 'when', 'where', 'there', 'then', 'if']);
function chunks(t) {
  const ws = t.split(' '), out = []; let cur = [];
  const len = a => a.join(' ').length;
  for (let n = 0; n < ws.length; n++) { const w = ws[n];
    if (cur.length && len([...cur, w]) > 34) {               // too long: move trailing joining words to the next chunk
      const carry = []; while (cur.length > 1 && JOIN.has(cur[cur.length - 1].toLowerCase().replace(/[^a-z']/g, ''))) carry.unshift(cur.pop());
      out.push(cur.join(' ')); cur = carry; }
    cur.push(w);
    if (/[.?!,;:]$/.test(w) && len(cur) >= 12 && n < ws.length - 1) { out.push(cur.join(' ')); cur = []; } }
  if (cur.length) { if (out.length && len(cur) < 10 && len([out[out.length - 1], ...cur]) <= 40) out[out.length - 1] += ' ' + cur.join(' '); else out.push(cur.join(' ')); }
  return out;
}
function captionFor(line, t) { const cs = chunks(line.text), wt = cs.map(c => c.length + (/[.?!]$/.test(c) ? 6 : 0)); const tot = wt.reduce((a, b) => a + b, 0);
  let acc = 0; for (let i = 0; i < cs.length; i++) { acc += wt[i]; if (t <= line.start + (line.end - line.start) * acc / tot) return cs[i]; } return cs[cs.length - 1]; }
// ---------- thumbnail: one frame of the episode + big hand-lettered title + red stamp, 1280×720 ----------
window.thumbnail = (spec) => {
  const t = spec.time, i = Math.round(t * FPS); GTL.seek(t, false);
  let si = TL.shots.findIndex(s => t >= s.start && t < s.end); if (si < 0) si = 0;
  const shot = renderShot(TL.shots[si], t, i), c = cv(W, H), o = c.getContext('2d');
  o.drawImage(shot, spec.shift || 0, 0);
  if (spec.shift > 0) { o.save(); o.globalAlpha = 1; o.drawImage(shot, 0, 0, 2, H, 0, 0, spec.shift, H); o.restore(); }
  const g = o.createLinearGradient(0, 0, W * 0.62, 0); g.addColorStop(0, 'rgba(20,14,10,0.88)'); g.addColorStop(1, 'rgba(20,14,10,0)');
  o.fillStyle = g; o.fillRect(0, 0, W, H);
  if (spec.face) {                     // close-up of Mortimer, alarmed, filling the right side (v0.6 packaging)
    const f = spec.face; o.fillStyle = 'rgba(20,14,10,0.5)'; o.fillRect(0, 0, W, H);
    POSE.alarm = true; POSE.look = f.look ?? -0.6;
    drawCast(o, MORTIMER, f.x ?? 1480, f.y ?? 1900, f.s ?? 3, { rot: { head: f.tilt ?? -0.08, arm_front: -0.5 }, lean: f.lean ?? 0.04 });
    POSE.alarm = false; POSE.look = 0;
  }
  BOIL.seed = 3; resetParts();
  let size = spec.size || 190; o.save(); o.font = `bold ${size}px "DejaVu Serif"`;      // shrink until the longest row fits 1000 px
  const widest = Math.max(...(spec.title || ['']).map(r => o.measureText(r).width * 1.06)); o.restore(); size = Math.min(size, size * (spec.face ? 860 : 1000) / widest);
  const y0 = spec.ty || 290; (spec.title || []).forEach((r, n) => { o.save(); o.font = `bold ${size}px "DejaVu Serif"`; const w = o.measureText(r).width * 1.06; o.restore();
    titleText(o, r, 70 + w / 2, y0 + n * size * 1.02, size, { seed: 7 + n, fill: n === (spec.accent ?? 1) ? '#e8b04a' : PAL.cream }); });
  if (spec.stamp) { o.save(); o.translate(spec.sx || 340, spec.sy || 800); o.rotate(-0.08); o.font = 'bold 84px "DejaVu Serif"'; const sw = o.measureText(spec.stamp).width * 0.9 + 90;
    shape(o, [[-sw / 2, -70], [sw / 2, -78], [sw / 2 + 6, 62], [-sw / 2 + 4, 70]], { fill: PAL.cream, outline: 12, inkColor: PAL.red, jit: 4 });
    handText(o, spec.stamp, 0, -4, { size: 84, color: PAL.red }); o.restore(); }
  const out = cv(1280, 720); out.getContext('2d').drawImage(c, 0, 0, 1280, 720); return out.toDataURL('image/jpeg', 0.92);
};
window.logoPNG = (S = 150) => logoCanvas(S).toDataURL('image/png');
window.ready = true;
