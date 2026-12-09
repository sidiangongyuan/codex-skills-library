// figlib.js: build a paper figure as an editable PowerPoint slide made of native shapes (pptxgenjs).
// Units: cm, origin at the top-left of the slide, y grows downwards. The figure is drawn at its print size
// (e.g. \textwidth) and the paper includes the exported PDF at 100 %.
//
//   const { createFigure } = require('<skill>/ppt/figlib');
//   const f = createFigure(17.46, 6.0, { ink: '262626' });
//   f.newSlide(); f.rect(...); f.label(x, y, [['c', { b: true, sub: 'f' }]]); f.arrow([[x0, y0], [x1, y1]]);
//   f.save('out/raw.pptx');                       // also writes out/raw.labels.json (for checkbase.py)
//
// Text is placed from font metrics (metrics/times.json: Times advance widths, measured on TeX Gyre Termes):
//   - a run list [[text, {b, i, color, sub, sup}], ...]; every sub- or superscript is its own small text box;
//   - the run before a script is right-aligned so it ends where the script starts, the run after the last script is
//     left-aligned from it; the script then stays on its letter in any font with Times widths (Termes in the paper
//     PDF, Times New Roman in PowerPoint or WPS). Check with render_liberation.sh.
// Shapes drawn inside f.group(name, fn) are named "G<n>:<name>"; post.py wraps each run into one PowerPoint group.
// Arrowheads are filled triangles grouped with the shaft, so every renderer draws them at the same size.
// pptxgenjs is resolved from the working directory (npm install pptxgenjs there) or from opts.pptxgenjs.
const path = require('path');
const fs = require('fs');

const IN = (v) => v / 2.54;
const PT = 2.54 / 72;                              // cm per pt

function loadPptx(o) {
  if (o.pptxgenjs) return o.pptxgenjs;
  const paths = [process.cwd(), ...(process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean)];
  return require(require.resolve('pptxgenjs', { paths }));
}

// width (cm) of a string in style 'r' | 'b' | 'i' | 'bi' at size pt; unknown characters count 0.5 em
function makeStrWidth(metrics) {
  return function strWidth(t, size, style) {
    const m = metrics[style || 'r'];
    let em = 0;
    for (const ch of String(t)) em += m[ch] !== undefined ? m[ch] : 0.5;
    return em * size * PT;
  };
}
const styleOf = (st) => (st.b && st.i ? 'bi' : st.b ? 'b' : st.i ? 'i' : 'r');

// ---------------------------------------------------------------- geometry helpers (no slide needed)
function segDist(p, a, b) {
  const vx = b[0] - a[0], vy = b[1] - a[1];
  const t = Math.max(0, Math.min(1, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / (vx * vx + vy * vy)));
  return Math.hypot(p[0] - a[0] - t * vx, p[1] - a[1] - t * vy);
}
function inPoly(p, poly) {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const a = poly[i], b = poly[j];
    if ((a[1] > p[1]) !== (b[1] > p[1]) && p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]) c = !c;
  }
  return c;
}
// distance from point p to the outline of closed polygons (0 inside)
function polyDist(p, polys) {
  let m = Infinity;
  polys.forEach((P) => { if (inPoly(p, P)) m = 0; P.forEach((q, i) => { m = Math.min(m, segDist(p, q, P[(i + 1) % P.length])); }); });
  return m;
}
// end point of an arrow from `from` towards `to` whose tip keeps `gap` cm (plus half the target's stroke `lw` in pt)
// of clear space to the target glyph's outline `polys` (closed polygons in slide cm). Use it for every arrow that
// points at a glyph: a tip closer than about 1.5 mm merges with a glyph of the same colour at print size.
function clearEnd(from, to, polys, gap = 0.16, lw = 0.4, step = 0.0025) {
  const L = Math.hypot(to[0] - from[0], to[1] - from[1]);
  const ux = (to[0] - from[0]) / L, uy = (to[1] - from[1]) / L;
  const need = gap + lw * PT / 2;
  for (let e = 0; e < L; e += step) {
    const p = [to[0] - ux * e, to[1] - uy * e];
    if (polyDist(p, polys) >= need) return p;
  }
  return from;
}
// rotate and translate a glyph outline given in its own frame (cm, y down): ang in degrees, counter-clockwise on paper
function placePolys(polys, cx, cy, ang = 0, s = 1) {
  const a = -ang * Math.PI / 180;
  const rot = ([x, y]) => [cx + s * (x * Math.cos(a) - y * Math.sin(a)), cy + s * (x * Math.sin(a) + y * Math.cos(a))];
  return polys.map((P) => P.map(rot));
}

// ---------------------------------------------------------------- the figure
// opts: font ('Times New Roman': the font the .pptx names), metrics (advance widths of that font family),
//       ink (default text and arrow colour), sizes ({label, script} in pt), base (baseline offset, see checkbase.py),
//       pad (width slack of text boxes, cm), head ({L, W}: arrowhead length and width, cm), minLast (cm)
function createFigure(widthCm, heightCm, opts = {}) {
  const FONT = opts.font || 'Times New Roman';
  const metrics = opts.metrics || require('./metrics/times.json');
  const strWidth = makeStrWidth(metrics);
  const INK = opts.ink || '262626';
  const SIZE = Object.assign({ label: 8, script: 6 }, opts.sizes || {});
  // LibreOffice puts the baseline of a vertically centred single line (box 1.3 em high) 0.40 em below the box centre
  // (measured on the exported PDF with checkbase.py; re-measure for another font)
  const BASE = opts.base === undefined ? 0.40 : opts.base;
  const PAD = opts.pad === undefined ? 0.04 : opts.pad;
  const HEAD_L = (opts.head && opts.head.L) || 0.20, HEAD_W = (opts.head && opts.head.W) || 0.15;
  const MIN_LAST = opts.minLast === undefined ? 0.3 : opts.minLast;

  const PptxGenJS = loadPptx(opts);
  const pptx = new PptxGenJS();
  pptx.defineLayout({ name: 'FIG', width: IN(widthCm), height: IN(heightCm) });
  pptx.layout = 'FIG';
  pptx.theme = { headFontFace: FONT, bodyFontFace: FONT };
  const checks = [];
  let slide = null, gid = 0, cur = null;
  const textLog = [];

  function newSlide() { slide = pptx.addSlide(); slide.background = { color: 'FFFFFF' }; return slide; }
  function group(name, fn) { if (cur) return fn(); cur = `G${++gid}:${name}`; const r = fn(); cur = null; return r; }
  const nm = (n) => (cur ? `${cur}` : (n || 'shape'));

  // ---------------------------------------------------------------- basic shapes
  function rect(x, y, w, h, o = {}) {
    const opt = { x: IN(x), y: IN(y), w: IN(w), h: IN(h), objectName: nm(o.name) };
    opt.fill = o.fill ? { color: o.fill, transparency: o.alpha || 0 } : { type: 'none' };
    opt.line = o.line ? { color: o.line, width: o.lw || 0.5, dashType: o.dash || 'solid' } : { type: 'none' };
    if (o.r) { opt.rectRadius = IN(o.r); slide.addShape('roundRect', opt); } else slide.addShape('rect', opt);
  }
  function ellipse(cx, cy, rx, ry, o = {}) {
    const opt = { x: IN(cx - rx), y: IN(cy - ry), w: IN(2 * rx), h: IN(2 * ry), objectName: nm(o.name) };
    opt.fill = o.fill ? { color: o.fill, transparency: o.alpha || 0 } : { type: 'none' };
    opt.line = o.line ? { color: o.line, width: o.lw || 0.5, dashType: o.dash || 'solid' } : { type: 'none' };
    slide.addShape('ellipse', opt);
  }
  // a straight line (no arrowhead; use arrow() for one)
  function line(x1, y1, x2, y2, o = {}) {
    const lineOpt = { color: o.color || INK, width: o.lw || 0.6, dashType: o.dash || 'solid' };
    if (o.head) lineOpt.endArrowType = 'triangle';
    const opt = { x: IN(Math.min(x1, x2)), y: IN(Math.min(y1, y2)), w: IN(Math.abs(x2 - x1)), h: IN(Math.abs(y2 - y1)), line: lineOpt, objectName: nm(o.name) };
    if (x2 < x1) opt.flipH = true;
    if (y2 < y1) opt.flipV = true;
    slide.addShape('line', opt);
  }
  // custom geometry from subpaths; a subpath = [[x, y], ...], where a point may be {c: 'C', p: [[x1,y1],[x2,y2],[x,y]]}
  // (cubic Bezier). o.close closes every subpath; o.fill, o.color (stroke), o.lw, o.dash.
  function geom(subpaths, o = {}) {
    const all = [];
    subpaths.forEach((sp) => sp.forEach((p) => (Array.isArray(p) ? all.push(p) : p.p.forEach((q) => all.push(q)))));
    const x0 = Math.min(...all.map((p) => p[0])), y0 = Math.min(...all.map((p) => p[1]));
    const w = Math.max(Math.max(...all.map((p) => p[0])) - x0, 0.001), h = Math.max(Math.max(...all.map((p) => p[1])) - y0, 0.001);
    const L = (p) => ({ x: IN(p[0] - x0), y: IN(p[1] - y0) });
    const points = [];
    subpaths.forEach((sp) => {
      sp.forEach((p, i) => {
        if (Array.isArray(p)) points.push(Object.assign(L(p), i === 0 ? { moveTo: true } : {}));
        else { const [a, b, c] = p.p.map(L); points.push({ x: c.x, y: c.y, curve: { type: 'cubic', x1: a.x, y1: a.y, x2: b.x, y2: b.y } }); }
      });
      if (o.close) points.push({ close: true });
    });
    const opt = { x: IN(x0), y: IN(y0), w: IN(w), h: IN(h), points, objectName: nm(o.name) };
    opt.fill = o.fill ? { color: o.fill, transparency: o.alpha || 0 } : { type: 'none' };
    if (o.color) {
      opt.line = { color: o.color, width: o.lw || 0.6, dashType: o.dash || 'solid' };
      if (o.head) opt.line.endArrowType = 'triangle';
    } else opt.line = { type: 'none' };
    slide.addShape('custGeom', opt);
  }
  function poly(pts, o = {}) { geom([pts], o); }
  // a smooth curve through points (Catmull-Rom, n samples per span), drawn as one polyline; returns the samples
  function smooth(pts, o = {}, n = 8) {
    const out = [];
    for (let i = 0; i < pts.length - 1; i++) {
      const p0 = pts[Math.max(i - 1, 0)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(i + 2, pts.length - 1)];
      for (let k = 0; k < n; k++) {
        const t = k / n, t2 = t * t, t3 = t2 * t;
        const f = (a, b, c, d) => 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3);
        out.push([f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])]);
      }
    }
    out.push(pts[pts.length - 1]);
    poly(out, o);
    return out;
  }
  // an arrow along straight segments; the head is its own filled triangle (HEAD_L x HEAD_W cm) grouped with the shaft
  // (line-end heads scale with the line width in PowerPoint only). Records a CHECK when the last segment is shorter
  // than o.minLast (default 0.3 cm) or not longer than the head.
  function arrow(pts, o = {}) {
    const a = pts[pts.length - 2], b = pts[pts.length - 1];
    const last = Math.hypot(b[0] - a[0], b[1] - a[1]);
    const min = Math.max(o.minLast === undefined ? MIN_LAST : o.minLast, HEAD_L + 0.08);
    if (last < min - 1e-6) checks.push(`arrow ${o.name || ''} ending at (${b[0].toFixed(2)}, ${b[1].toFixed(2)}): last segment ${last.toFixed(2)} cm < ${min.toFixed(2)} cm`);
    const ux = (b[0] - a[0]) / last, uy = (b[1] - a[1]) / last;
    const k = (o.headScale || 1);
    const L = HEAD_L * k, Wd = HEAD_W * k;
    const base = [b[0] - ux * L, b[1] - uy * L];
    const shaft = pts.slice(0, -1).concat([[b[0] - ux * (L - 0.03), b[1] - uy * (L - 0.03)]]);
    group(o.name || 'arrow', () => {
      if (shaft.length === 2) line(shaft[0][0], shaft[0][1], shaft[1][0], shaft[1][1], Object.assign({}, o, { head: false }));
      else poly(shaft, Object.assign({}, o, { head: false, color: o.color || INK }));
      geom([[b, [base[0] - uy * Wd / 2, base[1] + ux * Wd / 2], [base[0] + uy * Wd / 2, base[1] - ux * Wd / 2]]],
        { close: true, fill: o.color || INK, name: 'arrow head' });
    });
  }

  // ---------------------------------------------------------------- text
  // one text box holding runs [[text, {b, i, color}], ...] of one size, placed by its baseline:
  // (x, yb) = left end of the baseline (align 'l'), its centre ('c') or its right end ('r')
  function runsAt(x, yb, runs, o = {}) {
    const size = o.size || SIZE.label;
    const list = typeof runs === 'string' ? [[runs, {}]] : runs;
    const w = list.reduce((a, [t, st]) => a + strWidth(t, size, styleOf(Object.assign({ b: o.bold }, st || {}))), 0);
    const h = size * 1.3 * PT;
    let x0 = x;
    if (o.align === 'c') x0 = x - w / 2;
    if (o.align === 'r') x0 = x - w;
    // zero inset and 2 * PAD of width slack on the side the text grows into, so the text lands on its nominal edge:
    // a left-aligned box starts at x0, a right-aligned box ends at x0 + w, a centred box is centred. In a font with
    // other widths (Times New Roman in PowerPoint or WPS) only the far end of the text moves.
    const bxL = o.align === 'r' ? x0 - 2 * PAD : o.align === 'c' ? x0 - PAD : x0;
    const items = list.map(([t, st]) => {
      st = st || {};
      return { text: t, options: { fontFace: FONT, fontSize: size, color: st.color || o.color || INK, bold: !!(st.b || o.bold), italic: !!st.i } };
    });
    textLog.push({ t: list.map((r) => r[0]).join(''), x0, yb, size, rot: o.rotate || 0 });
    slide.addText(items, {
      x: IN(bxL), y: IN(yb - BASE * size * PT - h / 2), w: IN(w + 2 * PAD), h: IN(h), margin: 0, fontFace: FONT, fontSize: size,
      align: o.align === 'c' ? 'center' : o.align === 'r' ? 'right' : 'left', valign: 'middle', color: o.color || INK,
      objectName: nm(o.name), fit: 'none', wrap: false, rotate: o.rotate || 0,
    });
    return { x0, x1: x0 + w, w };
  }
  // width of a run list with scripts (o.script: script size, default sizes.script)
  function mathWidth(list, size, o = {}) {
    let w = 0;
    list.forEach(([t, st]) => {
      st = st || {};
      w += strWidth(t, size, styleOf(Object.assign({ b: o.bold }, st)));
      if (st.sub || st.sup) {
        const ss = o.script || SIZE.script;
        w += Math.max(st.sub ? strWidth(st.sub, ss, 'i') : 0, st.sup ? strWidth(st.sup, size, 'r') : 0) + 0.025;
      }
    });
    return w;
  }
  // draw a run list from the left end of its baseline; plain runs merge into one box, every script gets its own box.
  // o.pin (default on): the run before each script is right-aligned and ends where the script starts; the run after
  // the last script is left-aligned from it. Only the outer ends move in a font with other widths.
  function mathAt(x, yb, list, o = {}) {
    const size = o.size || SIZE.label, ss = o.script || SIZE.script;
    let buf = [], bx = x;
    const hasScript = list.some(([, st]) => st && (st.sub || st.sup));
    const wOf = (runs) => runs.reduce((a, [t, st]) => a + strWidth(t, size, styleOf(Object.assign({ b: o.bold }, st || {}))), 0);
    const flush = (beforeScript) => {
      if (!buf.length) return;
      const oo = Object.assign({}, o, { name: o.name });
      if (o.pin !== false && beforeScript) { const w = wOf(buf); runsAt(bx + w, yb, buf, Object.assign(oo, { align: 'r' })); bx += w; }
      else if (!hasScript && o.align === 'r') { runsAt(bx + wOf(buf), yb, buf, Object.assign(oo, { align: 'r' })); bx += wOf(buf); }
      else if (!hasScript && o.align === 'c') { runsAt(bx + wOf(buf) / 2, yb, buf, Object.assign(oo, { align: 'c' })); bx += wOf(buf); }
      else { const r = runsAt(bx, yb, buf, Object.assign(oo, { align: 'l' })); bx = r.x1; }
      buf = [];
    };
    list.forEach(([t, st]) => {
      st = st || {};
      if (!st.sub && !st.sup) { buf.push([t, st]); return; }
      buf.push([t, Object.assign({}, st, { sub: undefined, sup: undefined })]);
      flush(true);
      const col = st.color || o.color;
      let adv = 0;
      if (st.sup) { runsAt(bx + 0.005, yb, [[st.sup, { color: col }]], { size, color: col, align: 'l' }); adv = strWidth(st.sup, size, 'r'); }
      if (st.sub) { runsAt(bx + 0.01, yb + 0.30 * size * PT, [[st.sub, { i: true, color: col }]], { size: ss, color: col, align: 'l' }); adv = Math.max(adv, strWidth(st.sub, ss, 'i')); }
      bx += adv + 0.025;
    });
    flush();
    return bx;
  }
  // a label anchored at a point: anchor 'w' | 'e' | 'c' | 'n' | 's' | 'nw' | ...; the point is the centre of the
  // x-height band for 'w', 'e' and 'c', the top of the capitals for 'n', the baseline for 's'.
  // runs may carry {sub: 'f'} / {sup: '′'}: [['c', {b: true, sub: 'f', sup: '′'}]]; a label with scripts is grouped.
  function label(x, y, runs, o = {}) {
    const size = o.size || SIZE.label;
    const list = typeof runs === 'string' ? [[runs, {}]] : runs;
    const w = mathWidth(list, size, o);
    const an = o.anchor || 'c';
    let x0 = x - w / 2;
    if (an.includes('w')) x0 = x;
    if (an.includes('e')) x0 = x - w;
    let yb = y + 0.33 * size * PT;                 // centre of the x-height band
    if (an.includes('n')) yb = y + 0.68 * size * PT;
    if (an.includes('s')) yb = y;
    const align = an.includes('e') ? 'r' : an.includes('w') ? 'l' : 'c';
    const draw = () => mathAt(x0, yb, list, Object.assign({ align }, o, { size }));
    if (cur || o.nogroup || !list.some(([, st]) => st && (st.sub || st.sup))) draw();
    else group(o.name || 'label', draw);
    return { x0, x1: x0 + w, w, yb };
  }
  // a raster image (real data only: photos, rendered frames)
  function image(file, x, y, w, h, o = {}) {
    slide.addImage({ path: file, x: IN(x), y: IN(y), w: IN(w), h: IN(h), objectName: nm(o.name || path.basename(file)) });
  }

  async function save(file) {
    if (checks.length) { console.log('CHECKS:'); checks.forEach((c) => console.log('  ' + c)); }
    fs.writeFileSync(file.replace(/\.pptx$/, '.labels.json'), JSON.stringify(textLog));
    await pptx.writeFile({ fileName: file });
    console.log('wrote ' + file);
  }
  return {
    pptx, newSlide, group, rect, ellipse, line, geom, poly, smooth, arrow, runsAt, label, mathAt, mathWidth, strWidth,
    image, save, checks, font: FONT, ink: INK, sizes: SIZE, get slide() { return slide; },
  };
}

module.exports = { createFigure, makeStrWidth, IN, PT, segDist, inPoly, polyDist, clearEnd, placePolys };
