// deck.js: helpers for research talk slides in the paper-ppt house style.
//
// Usage in a build script (run in a work folder where the skill's package.json was
// installed with npm install):
//   const { createDeck } = require('/path/to/paper-ppt/scripts/deck.js');
//   const d = createDeck({ lang: 'zh', title: '...', author: '...', assets: __dirname + '/assets',
//                          flow: [['感知', 'sensed'], ['消息', 'message'], ...] });
//   d.page('决策变了吗？', 1, '【用时 0:55】...（下一步）...', (s, step) => { ... },
//          { gloss: '§6  Decision: Does the decision change?', strip: 4 });
//   d.save('raw.pptx');   // then: python3 clean.py raw.pptx talk.pptx
//
// Languages (references/house-style.md): lang 'zh' (default) for Chinese slides, 'en'
// for English slides. Every run is tagged with the language of its own text: runs with
// CJK characters zh-CN, the others the slide language. So a Chinese gloss line or red
// takeaway on an English slide gets the East Asian face and full-width punctuation.
// A caller's explicit `lang` on a text box wins for all runs in it.
//
// Units are inches on a 13.333 x 7.5 in slide. Figure marks take fractions of the
// figure rectangle returned by fig(). See references/page-patterns.md.
//
// Checks: the helpers estimate text widths (Calibri and DengXian metrics, roughly) and
// collect warnings: a title wider than its box, text that may overflow its box, a red
// note longer than two lines, an arrow with no room. save() prints them with their
// slide numbers. Look at those slides; the estimates are rough in both directions.
const fs = require('fs');
const path = require('path');

const STYLE = {
  font: 'Calibri',          // Latin face; clean.py sets DengXian as the East Asian face
  lang: 'zh-CN',
  ink: '000000', grey: '7F7F7F', light: 'BFBFBF', pale: 'D9D9D9', faded: 'DEDEDE', dark: '404040', red: 'C00000',
  stripIdle: '9A9A9A',      // strip steps not yet current: quiet, still readable when projected
  left: 1.0, right: 12.33, width: 13.333, height: 7.5,
  // Fading for what is not yet discussed: the figure shows at about a fifth to a
  // quarter of its strength. Whole figure or panel: fig(..., {faded: true}).
  // Part of a figure: veil(slide, r, [x0, y0, x1, y1]). Text: color S.faded.
  fadeImage: 80, fadeVeil: 25,
};

// Type sizes in points by slide language. zh: about 0.85 of the reference's Latin sizes,
// because Chinese glyphs fill more of the em. en: the reference's sizes, a little smaller
// for paper talks with longer bullets beside large figures. noteCJK: a Chinese red note
// on an English slide. glossSize: the grey line under the title (enSize is its old name).
const SIZES = {
  zh: { titleSize: 36, glossSize: 15, body: 24, aside: 18, item: 20, note: 22, noteCJK: 22, label: 20, creditSize: 13, stripSize: 12 },
  en: { titleSize: 40, glossSize: 15, body: 24, aside: 20, item: 22, note: 22, noteCJK: 20, label: 19, creditSize: 13, stripSize: 13 },
};

const CJK = /[⺀-⿟　-〿぀-ヿ㐀-䶿一-鿿豈-﫿＀-￯]/;
function hasCJK(t) { return CJK.test(String(t)); }

// Rough advance widths in em for Calibri (Latin) and DengXian (CJK).
function emWidth(ch) {
  if (CJK.test(ch)) return 1.0;
  if (ch === ' ') return 0.23;
  if (/[A-Z]/.test(ch)) return /[MW]/.test(ch) ? 0.86 : 0.6;
  if (/[a-z]/.test(ch)) return /[mw]/.test(ch) ? 0.8 : /[ijlft]/.test(ch) ? 0.3 : 0.5;
  if (/[0-9]/.test(ch)) return 0.51;
  return 0.4;
}
// Width in inches of one line of text at size pt.
function textWidth(t, size, bold) {
  let em = 0;
  for (const ch of String(t)) em += emWidth(ch);
  return em * size / 72 * (bold ? 1.05 : 1);
}

function loadPptx() {
  const where = require.resolve('pptxgenjs', { paths: [process.cwd(), __dirname] });
  return require(where);
}

function imgSize(file) {
  const b = fs.readFileSync(file);
  if (b[0] === 0x89) return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
  let i = 2;
  while (i < b.length) {
    if (b[i] !== 0xff) { i++; continue; }
    const m = b[i + 1];
    if (m >= 0xc0 && m <= 0xc3) return { h: b.readUInt16BE(i + 5), w: b.readUInt16BE(i + 7) };
    i += 2 + b.readUInt16BE(i + 2);
  }
  throw new Error('cannot read image size: ' + file);
}

function createDeck(options = {}) {
  const PptxGenJS = options.PptxGenJS || loadPptx();
  const mode = options.lang === 'en' ? 'en' : 'zh';
  const user = options.style || {};
  const S = Object.assign({}, STYLE, SIZES[mode], { lang: mode === 'en' ? 'en-US' : 'zh-CN' }, user);
  if (user.enSize !== undefined && user.glossSize === undefined) S.glossSize = user.enSize;
  S.enSize = S.glossSize;
  S.mode = mode;
  const assets = options.assets || path.join(process.cwd(), 'assets');
  const FLOW = options.flow || [];
  const pptx = new PptxGenJS();
  pptx.layout = 'LAYOUT_WIDE';
  if (options.title) pptx.title = options.title;
  if (options.author) pptx.author = options.author;
  pptx.theme = { headFontFace: S.font, bodyFontFace: S.font };
  let count = 0;
  const L = S.left, R = S.right;
  const warnings = new Map();

  function warn(msg) { if (!warnings.has(msg)) warnings.set(msg, count); }
  function langOf(t) { return hasCJK(t) ? 'zh-CN' : S.lang; }

  // Paragraphs of a string or a run list, each a list of {t, size, bold}.
  function paragraphs(t, size, bold) {
    const out = [[]];
    const add = (s, sz, b, br) => {
      String(s).split('\n').forEach((piece, k) => {
        if (k > 0) out.push([]);
        out[out.length - 1].push({ t: piece, size: sz, bold: b });
      });
      if (br) out.push([]);
    };
    if (typeof t === 'string') add(t, size, bold, false);
    else t.forEach((r) => add(r.text, (r.options && r.options.fontSize) || size, r.options && r.options.bold !== undefined ? r.options.bold : bold, r.options && r.options.breakLine));
    return out.filter((p, k) => p.length || k < out.length - 1);
  }
  // Estimated lines and height (inches) of text in a box of width w.
  function measure(t, w, size, bold, spacing, indent) {
    let lines = 0, height = 0;
    paragraphs(t, size, bold).forEach((p) => {
      const width = p.reduce((a, r) => a + textWidth(r.t, r.size, r.bold), 0);
      const big = p.reduce((a, r) => Math.max(a, r.size), 0) || size;
      const n = Math.max(1, Math.ceil(width / Math.max(0.1, w - (indent || 0)) - 0.03));
      lines += n;
      height += n * big * 1.2 * (spacing || 1) / 72;
    });
    return { lines, height };
  }
  function snippet(t) {
    const s = typeof t === 'string' ? t : t.map((r) => r.text).join('');
    return s.length > 40 ? s.slice(0, 40) + '...' : s;
  }

  function text(slide, t, o) {
    const forced = o && o.lang;
    if (!forced && Array.isArray(t)) t.forEach((r) => { r.options = r.options || {}; if (!r.options.lang) r.options.lang = langOf(r.text); });
    const opts = Object.assign({ fontFace: S.font, color: S.ink, margin: 0, valign: 'top', lang: forced || (typeof t === 'string' ? langOf(t) : S.lang) }, o);
    const check = !opts.noCheck;
    delete opts.noCheck;
    slide.addText(t, opts);
    if (check && opts.h && opts.w && !opts.shape) {
      const m = measure(t, opts.w, opts.fontSize || 18, !!opts.bold, opts.lineSpacingMultiple, 0);
      if (m.height > opts.h * 1.25 + 0.05) warn(`text may overflow its box (needs about ${m.height.toFixed(2)} in, box ${opts.h.toFixed(2)} in): "${snippet(t)}"`);
    }
  }

  // Runs: [text, {b, i, sub, sup, grey, red, faded, size, color, br, lang}] pairs; a
  // plain string is one run.
  function runs(parts, base) {
    return parts.map((p) => {
      const [t, st] = typeof p === 'string' ? [p, {}] : [p[0], p[1] || {}];
      const o = { bold: !!st.b, italic: !!st.i, fontSize: st.size || base, color: st.color || (st.red ? S.red : st.faded ? S.faded : st.grey ? S.grey : S.ink), breakLine: !!st.br };
      if (st.sub) o.subscript = true;
      if (st.sup) o.superscript = true;
      if (st.lang) o.lang = st.lang;
      return { text: t, options: o };
    });
  }

  // Bullets. An item is {t, lvl, blk, gap, size, faded}; t is a string or a list of runs.
  // Level 0: body size, black. Level 1: aside size in grey, or item size in black
  // when blk is set (lists of works). A run may be {b}, {i}, {sub}, {sup}, {grey},
  // {red}, {faded} or {color}. faded on the item fades all of it (not yet discussed).
  function bullets(slide, items, box) {
    const out = [];
    items.forEach((it) => {
      const lvl = it.lvl || 0;
      const size = it.size || (lvl ? (it.blk ? S.item : S.aside) : S.body);
      const parts = typeof it.t === 'string' ? [it.t] : it.t;
      parts.forEach((p, k) => {
        const [t, st] = typeof p === 'string' ? [p, {}] : [p[0], p[1] || {}];
        const opt = {
          bold: !!st.b, fontSize: st.size || size, breakLine: k === parts.length - 1,
          color: it.faded || st.faded ? S.faded : st.color || (st.red ? S.red : st.grey ? S.grey : (lvl && !it.blk) ? S.grey : S.ink),
        };
        if (st.i) opt.italic = true;
        if (st.sub) opt.subscript = true;
        if (st.sup) opt.superscript = true;
        if (st.lang) opt.lang = st.lang;
        else if (!box.lang) opt.lang = langOf(t);
        if (k === 0) {
          opt.bullet = { code: '2022', indent: lvl ? 20 : 24 };
          opt.indentLevel = lvl;
          opt.paraSpaceBefore = it.gap !== undefined ? it.gap : lvl ? 4 : 12;
        }
        out.push({ text: t, options: opt });
      });
    });
    slide.addText(out, Object.assign({ fontFace: S.font, color: S.ink, margin: 0, valign: 'top', lang: S.lang, lineSpacingMultiple: 1.1 }, box));
    if (box.h && box.w && items.length) {
      let need = 0;
      items.forEach((it) => {
        const lvl = it.lvl || 0;
        const size = it.size || (lvl ? (it.blk ? S.item : S.aside) : S.body);
        const parts = typeof it.t === 'string' ? [it.t] : it.t;
        const rs = parts.map((p) => (typeof p === 'string' ? { text: p, options: { fontSize: size } } : { text: p[0], options: { fontSize: (p[1] && p[1].size) || size, bold: !!(p[1] && p[1].b) } }));
        need += measure(rs, box.w, size, false, box.lineSpacingMultiple || 1.1, lvl ? 0.6 : 0.33).height;
        need += (it.gap !== undefined ? it.gap : lvl ? 4 : 12) / 72;
      });
      const first = items[0].t;
      if (need > box.h * 1.25 + 0.05) warn(`bullets may overflow their box (need about ${need.toFixed(2)} in, box ${box.h.toFixed(2)} in): "${snippet(typeof first === 'string' ? first : first.map((p) => (typeof p === 'string' ? p : p[0])).join(''))}"`);
    }
  }

  // A short note beside the thing it is about: red on the step where it is said
  // (red = true), black on later steps (red = false). The page's takeaway is such a
  // note, written in the takeaway language; it should fit in two lines. o.size
  // overrides the size; parts may carry run styles ({b}, {sub}, ...).
  function note(slide, t, box, red = true, o = {}) {
    const parts = typeof t === 'string' ? [t] : t;
    const all = parts.map((p) => (typeof p === 'string' ? p : p[0])).join('');
    const size = o.size || (hasCJK(all) ? S.noteCJK : S.note);
    const rs = runs(parts, size).map((r) => {
      r.options.color = red ? S.red : (r.options.color === S.grey || r.options.color === S.faded ? r.options.color : S.ink);
      return r;
    });
    const m = measure(rs, box.w, size, false, 1.05, 0);
    if (m.lines > 2) warn(`note runs to about ${m.lines} lines; keep a note to two: "${snippet(all)}"`);
    text(slide, rs, Object.assign({ valign: 'top', lineSpacingMultiple: 1.05 }, box));
  }

  // A figure fitted into box {x, y, w, h} with its aspect kept. opts: align
  // left|right|center, valign top|bottom|middle, faded (not yet discussed).
  // Returns the rectangle actually used: marks take fractions of it, and the
  // calls printed by pdf_crop.py --find refer to it.
  function fig(slide, name, box, opts = {}) {
    const file = path.isAbsolute(name) ? name : path.join(assets, name);
    const s = imgSize(file);
    const ar = s.w / s.h;
    let w = box.w, h = box.w / ar;
    if (h > box.h) { h = box.h; w = box.h * ar; }
    const x = opts.align === 'left' ? box.x : opts.align === 'right' ? box.x + box.w - w : box.x + (box.w - w) / 2;
    const y = opts.valign === 'top' ? box.y : opts.valign === 'bottom' ? box.y + box.h - h : box.y + (box.h - h) / 2;
    slide.addImage({ path: file, x, y, w, h, transparency: opts.faded ? S.fadeImage : opts.transparency });
    return { x, y, w, h };
  }

  // A small copy of a whole figure with the region f (fractions of it) outlined: for a
  // page that returns to a figure the audience saw whole on an earlier page and shows
  // only a crop of it now. Default place: bottom right, above the source line. name
  // null draws a grey placeholder of the box's shape (drafts and examples).
  function locator(slide, name, f, box, o = {}) {
    const b = box || { x: R - 1.9, y: 5.7, w: 1.9, h: 1.25 };
    const r = name ? fig(slide, name, b, { align: o.align || 'right', valign: o.valign || 'bottom' }) : placeholder(slide, b, ' ');
    slide.addShape(pptx.ShapeType.rect, { x: r.x, y: r.y, w: r.w, h: r.h, fill: { type: 'none' }, line: { color: S.pale, width: 0.75 } });
    slide.addShape(pptx.ShapeType.rect, { x: r.x + f[0] * r.w, y: r.y + f[1] * r.h, w: (f[2] - f[0]) * r.w, h: (f[3] - f[1]) * r.h, fill: { type: 'none' }, line: { color: S.grey, width: 1.25 } });
    return r;
  }

  // A light grey box standing in for a figure while drafting; opts.faded as in fig().
  function placeholder(slide, box, label, opts = {}) {
    slide.addText(label || 'figure', {
      shape: pptx.ShapeType.rect, x: box.x, y: box.y, w: box.w, h: box.h, fill: { color: opts.faded ? 'FBFBFB' : 'F2F2F2' },
      line: { color: opts.faded ? 'F2F2F2' : S.pale, width: 0.75 }, fontFace: S.font, fontSize: 16, color: opts.faded ? S.faded : S.grey,
      align: 'center', valign: 'middle', lang: langOf(label || 'figure'),
    });
    return { x: box.x, y: box.y, w: box.w, h: box.h };
  }

  // Marks on a figure, in fractions of its rectangle r. Place them from
  // pdf_crop.py --find, which also says whether a mark would cross other ink.
  function underline(slide, r, x0, x1, y, o = {}) {
    slide.addShape(pptx.ShapeType.line, { x: r.x + x0 * r.w, y: r.y + y * r.h, w: (x1 - x0) * r.w, h: 0, line: { color: o.color || S.red, width: o.width || 1.5 } });
  }
  function ring(slide, r, f, o = {}) {
    slide.addShape(pptx.ShapeType.ellipse, { x: r.x + f[0] * r.w, y: r.y + f[1] * r.h, w: (f[2] - f[0]) * r.w, h: (f[3] - f[1]) * r.h, fill: { type: 'none' }, line: { color: o.color || S.red, width: o.width || 1.5 } });
  }
  // Fades part of a figure. Put its edges in white gaps of the figure
  // (pdf_crop.py --gaps), never through a label, a tick or an arrow.
  function veil(slide, r, f, transparency) {
    slide.addShape(pptx.ShapeType.rect, {
      x: r.x + f[0] * r.w, y: r.y + f[1] * r.h, w: (f[2] - f[0]) * r.w, h: (f[3] - f[1]) * r.h,
      fill: { color: 'FFFFFF', transparency: transparency === undefined ? S.fadeVeil : transparency }, line: { color: 'FFFFFF', width: 0, transparency: 100 },
    });
  }
  // A thin red line in slide coordinates (for example along a band of a chart).
  function line(slide, x, y, w, h, o = {}) {
    slide.addShape(pptx.ShapeType.line, { x, y, w, h, line: { color: o.color || S.red, width: o.width || 2 } });
  }

  // A grey source line at the bottom right.
  function credit(slide, t) {
    text(slide, t, { x: R - 7, y: 7.02, w: 7, h: 0.3, fontSize: S.creditSize, color: S.grey, align: 'right', valign: 'middle' });
  }

  // Filled arrows as in the reference's diagrams.
  function arrow(slide, x, y, w, h, color) {
    if (!(w > 0.05)) { warn(`arrow at x = ${x.toFixed(2)} in has width ${w.toFixed(2)} in and was left out: move the boxes apart`); return; }
    slide.addShape(pptx.ShapeType.rightArrow, { x, y: y - h / 2, w, h, fill: { color: color || S.light }, line: { color: color || S.light, width: 0 } });
  }
  function downArrow(slide, x, y, w, h, color) {
    if (!(h > 0.05)) { warn(`down arrow at y = ${y.toFixed(2)} in has height ${h.toFixed(2)} in and was left out`); return; }
    slide.addShape(pptx.ShapeType.downArrow, { x, y, w, h, fill: { color: color || S.pale }, line: { color: color || S.pale, width: 0 } });
  }

  // A rounded box of a drawn chain with runs inside (bold name, grey second line, a
  // subscript ...). o: {size, faded (not yet discussed), bold}. Returns its geometry
  // for link() and for marks.
  function node(slide, box, parts, o = {}) {
    const size = o.size || S.label;
    const rs = runs(typeof parts === 'string' ? [parts] : parts, size);
    rs.forEach((r) => { if (o.faded) r.options.color = S.faded; if (o.bold) r.options.bold = true; });
    text(slide, rs, {
      shape: pptx.ShapeType.roundRect, rectRadius: 0.08, x: box.x, y: box.y, w: box.w, h: box.h, fill: { color: 'FFFFFF' },
      line: { color: o.faded ? S.pale : S.grey, width: 1.25 }, align: 'center', valign: 'middle',
    });
    return { x: box.x, y: box.y, w: box.w, h: box.h, cx: box.x + box.w / 2, cy: box.y + box.h / 2 };
  }
  // A filled arrow from node a to node b on the same row (warns when they touch).
  function link(slide, a, b, o = {}) {
    const x0 = a.x + a.w + 0.06, x1 = b.x - 0.06;
    arrow(slide, x0, a.y + a.h / 2, x1 - x0, o.h || 0.14, o.faded ? S.pale : o.color || S.light);
  }

  // A flat grey bar with a label: parts = runs (bold name, grey original line).
  function bar(slide, x, y, w, h, parts, size) {
    slide.addShape(pptx.ShapeType.rect, { x, y, w, h, fill: { color: S.pale }, line: { color: S.pale, width: 0 } });
    text(slide, runs(parts, size || S.label), { x: x + 0.3, y, w: w - 0.4, h, valign: 'middle' });
  }

  // The talk's recurring structure drawn large (roadmap): equal rounded boxes with
  // bold names and the original word in grey, filled arrows between them.
  function flowBig(slide, o) {
    const items = o.items || FLOW;
    let x = o.x;
    const out = [];
    items.forEach((c, i) => {
      const r = [{ text: c[0], options: { fontSize: o.size || 21, bold: true, color: S.ink, breakLine: !!c[1], lang: langOf(c[0]) } }];
      if (c[1]) r.push({ text: c[1], options: { fontSize: (o.size || 21) - 8, color: S.grey, lang: langOf(c[1]) } });
      slide.addText(r, {
        shape: pptx.ShapeType.roundRect, rectRadius: 0.08, x, y: o.y, w: o.w, h: o.h, fill: { color: 'FFFFFF' },
        line: { color: S.grey, width: 1.25 }, fontFace: S.font, lang: S.lang, align: 'center', valign: 'middle', margin: 0,
      });
      out.push({ x, w: o.w, cx: x + o.w / 2 });
      if (i < items.length - 1) arrow(slide, x + o.w + 0.08, o.y + o.h / 2, o.gap - 0.16, 0.14);
      x += o.w + o.gap;
    });
    return out;
  }

  // Widths of the strip's labels: CJK labels by character count, Latin labels from
  // their estimated width in bold, so that a boxed label never touches its box.
  function stripWidths(items) {
    const size = S.stripSize;
    return items.map((c) => (hasCJK(c[0])
      ? Math.max(0.48, 0.17 * [...c[0]].length * size / 12 + 0.14)
      : Math.max(0.48, textWidth(c[0], size, true) + 0.26)));
  }
  function stripGeometry(o = {}) {
    const items = o.items || FLOW;
    const ws = o.ws || options.stripWidths || stripWidths(items);
    const gap = 0.24;
    const total = ws.reduce((a, b) => a + b, 0) + gap * (items.length - 1);
    return { items, ws, gap, total, left: R - total };
  }

  // The same structure as a pale strip at the top right. active: index of the
  // current step (black, in a thin grey box) or 'all' (one box around the strip).
  function strip(slide, active, o = {}) {
    const g = stripGeometry(o);
    if (!g.items.length) return;
    const y = 0.35, h = 0.36;
    let x = g.left;
    if (active === 'all') {
      slide.addShape(pptx.ShapeType.roundRect, { x: x - 0.1, y: y - 0.02, w: g.total + 0.2, h: h + 0.04, rectRadius: 0.06, fill: { type: 'none' }, line: { color: S.grey, width: 0.75 } });
    }
    g.items.forEach((c, i) => {
      const all = active === 'all', on = all || active === i, boxed = on && !all;
      slide.addText(c[0], {
        shape: pptx.ShapeType.roundRect, rectRadius: 0.06, x, y, w: g.ws[i], h, fill: { color: 'FFFFFF' },
        line: boxed ? { color: S.grey, width: 0.75 } : { color: 'FFFFFF', width: 0 }, fontFace: S.font, lang: langOf(c[0]),
        fontSize: S.stripSize, bold: boxed, color: on ? S.ink : S.stripIdle, align: 'center', valign: 'middle', margin: 0,
      });
      if (i < g.items.length - 1) {
        slide.addShape(pptx.ShapeType.line, { x: x + g.ws[i] + 0.04, y: y + h / 2, w: g.gap - 0.08, h: 0, line: { color: all ? S.grey : S.stripIdle, width: 1, endArrowType: 'triangle' } });
      }
      x += g.ws[i] + g.gap;
    });
  }

  // A three-line table (booktabs): o = {x, y, colW: [...], head: [...], rows: [[...]],
  // headH, rowH, size, headSize, headBold, underline: [[row, col, length], ...]}.
  // Cells may be strings or run lists. Returns the column x positions and row ys.
  function table3(slide, o) {
    const cx = [];
    let acc = o.x;
    o.colW.forEach((w) => { cx.push(acc); acc += w; });
    const tw = acc - o.x, headH = o.headH || 0.48, rowH = o.rowH || 0.58;
    const rule = (y, pt, color) => slide.addShape(pptx.ShapeType.line, { x: o.x, y, w: tw, h: 0, line: { color: color || S.ink, width: pt } });
    rule(o.y, 1.25); rule(o.y + headH, 0.75);
    (o.head || []).forEach((t, k) => {
      if (t === null || t === undefined) return;
      text(slide, typeof t === 'string' ? t : runs(t, o.headSize || 16), { x: cx[k] + 0.08, y: o.y, w: o.colW[k] - 0.1, h: headH, fontSize: o.headSize || 16, bold: o.headBold !== false, valign: 'middle' });
    });
    const ys = [];
    o.rows.forEach((row, i) => {
      const y = o.y + headH + i * rowH;
      ys.push(y);
      row.forEach((t, k) => {
        if (t === null || t === undefined) return;
        text(slide, typeof t === 'string' ? t : runs(t, o.size || 18), { x: cx[k] + 0.08, y, w: o.colW[k] - 0.1, h: rowH, fontSize: o.size || 18, valign: 'middle' });
      });
      const last = i === o.rows.length - 1;
      rule(y + rowH, last ? 1.25 : 0.5, last ? S.ink : S.light);
    });
    (o.underline || []).forEach(([ri, ci, len]) => {
      slide.addShape(pptx.ShapeType.line, { x: cx[ci] + 0.08, y: ys[ri] + rowH - 0.1, w: len, h: 0, line: { color: S.red, width: 1.5 } });
    });
    return { cx, ys, width: tw, bottom: o.y + headH + o.rows.length * rowH };
  }

  // A content page written as steps + 1 slides. draw(slide, step) adds what is
  // visible at that step. o = {gloss: grey line under the title (en is its old name),
  // strip: active step, 'all', or a function of the step that returns one of these,
  // bare: no title (full-page figure)}. With the strip, the title box ends 0.25 in
  // before the strip, and a title estimated wider than its box is reported.
  function page(title, steps, notes, draw, o = {}) {
    const gloss = o.gloss !== undefined ? o.gloss : o.en;
    for (let step = 0; step <= steps; step++) {
      const s = pptx.addSlide();
      count++;
      s.background = { color: 'FFFFFF' };
      const st = typeof o.strip === 'function' ? o.strip(step) : o.strip;
      const hasStrip = st !== undefined && st !== null && FLOW.length > 0;
      if (!o.bare && title) {
        const w = hasStrip ? stripGeometry().left - 0.25 - L : R - L;
        if (textWidth(title, S.titleSize, true) > w) warn(`title wider than its box (${w.toFixed(2)} in${hasStrip ? ', the strip takes the rest' : ''}): shorten "${title}"`);
        text(s, title, { x: L, y: 0.2, w, h: 0.66, fontSize: S.titleSize, bold: true, valign: 'middle', noCheck: true });
      }
      if (gloss) {
        if (textWidth(gloss, S.glossSize, false) > R - L) warn(`gloss line longer than one line: "${snippet(gloss)}"`);
        text(s, gloss, { x: L + 0.02, y: 0.86, w: R - L - 0.02, h: 0.3, fontSize: S.glossSize, color: S.grey, valign: 'middle', noCheck: true });
      }
      if (hasStrip) strip(s, st);
      draw(s, step);
      if (notes) s.addNotes(notes);
    }
  }

  // The cover: {title, subtitle, original, authors, affiliations, event, logoLeft,
  // logoRight, notes, titleSize}. authors and affiliations are strings (use ¹ ² for marks).
  function cover(c) {
    const s = pptx.addSlide();
    count++;
    s.background = { color: 'FFFFFF' };
    text(s, c.title, { x: 0.5, y: 1.65, w: 12.33, h: 0.9, fontSize: c.titleSize || 48, bold: true, align: 'center', valign: 'middle' });
    if (c.subtitle) text(s, c.subtitle, { x: 0.5, y: 2.6, w: 12.33, h: 0.5, fontSize: 24, color: S.dark, align: 'center', valign: 'middle' });
    if (c.original) text(s, c.original, { x: 0.5, y: 3.18, w: 12.33, h: 0.6, fontSize: 15, color: S.grey, align: 'center', valign: 'middle', lineSpacingMultiple: 1.1 });
    if (c.authors) text(s, c.authors, { x: 0.5, y: 4.55, w: 12.33, h: 0.45, fontSize: 24, align: 'center', valign: 'middle' });
    if (c.affiliations) text(s, c.affiliations, { x: 0.5, y: 5.05, w: 12.33, h: 0.62, fontSize: 16, align: 'center', valign: 'middle', lineSpacingMultiple: 1.15 });
    if (c.event) text(s, c.event, { x: 0.5, y: 5.75, w: 12.33, h: 0.4, fontSize: 16, color: S.grey, align: 'center', valign: 'middle' });
    if (c.logoLeft) fig(s, c.logoLeft, { x: 0.55, y: 6.3, w: 0.88, h: 0.88 }, { align: 'left', valign: 'bottom' });
    if (c.logoRight) fig(s, c.logoRight, { x: 11.8, y: 6.2, w: 0.98, h: 0.98 }, { align: 'right', valign: 'bottom' });
    if (c.notes) s.addNotes(c.notes);
    return s;
  }

  function save(file) {
    if (warnings.size) {
      console.log(`checks: ${warnings.size} to look at (slide numbers; estimates, so check the render)`);
      for (const [msg, at] of warnings) console.log(`  slide ${at}: ${msg}`);
    }
    return pptx.writeFile({ fileName: file }).then((f) => { console.log('written', f, 'slides', count); return f; });
  }

  return {
    pptx, S, L, R, text, runs, bullets, note, fig, locator, placeholder, underline, ring, veil, line, credit, arrow, downArrow,
    node, link, bar, flowBig, strip, stripGeometry, table3, page, cover, save, warn, textWidth, hasCJK,
    get slides() { return count; },
  };
}

module.exports = { createDeck, STYLE, SIZES, imgSize, textWidth, hasCJK };
