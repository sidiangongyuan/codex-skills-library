// demo.js: a small generic figure that exercises the toolkit (self-test; see selftest.sh). Placeholder roles only.
// A two-stage pipeline on one row (input strip -> stage 1 -> strip -> stage 2 -> output strip) with a skip
// connection drawn as an elbow arrow; a label with a superscript and a subscript; an oriented marker in two states
// with an arrow that stops 1.6 mm short of the marker's outline; a rotated label; a key.
// usage: node demo.js out/raw.pptx
const path = require('path');
const { createFigure, C, T } = require(path.join(__dirname, '..', 'vocab-template'));
const { clearEnd } = require(path.join(__dirname, '..', 'figlib'));

const W = 9.0, H = 3.0;
const f = createFigure(W, H);
f.newSlide();
f.rect(0.05, 0.05, W - 0.10, 2.35, { fill: 'F4F6F8', r: 0.10, name: 'panel' });
f.label(0.20, 0.30, 'demo pipeline', { anchor: 'w', size: T.title, bold: true, color: C.roleA, name: 'title' });

// one row, five cells: strip, box, strip, box, strip
const y = 1.55, xs = [0.80, 2.05, 3.30, 4.55, 5.80], bw = 0.95, bh = 0.62;
f.strip(xs[0], y, 'a', C.roleAl);
f.strip(xs[2], y, 'a', C.roleA);
f.strip(xs[4], y, 'b', C.roleB);
[[xs[1], 'stage 1'], [xs[3], 'stage 2']].forEach(([cx, name]) => {
  f.rect(cx - bw / 2, y - bh / 2, bw, bh, { fill: C.faint, line: C.mute, lw: 0.4, r: 0.06 });
  f.label(cx, y, name, { size: T.label });
});
const sw = 0.57;                                   // strip width (4 tokens)
f.arrow([[xs[0] + sw / 2 + 0.05, y], [xs[1] - bw / 2, y]], { name: 'in' });
f.arrow([[xs[1] + bw / 2, y], [xs[2] - sw / 2 - 0.05, y]], { name: 'mid' });
f.arrow([[xs[2] + sw / 2 + 0.05, y], [xs[3] - bw / 2, y]], { name: 'mid 2' });
f.arrow([[xs[3] + bw / 2, y], [xs[4] - sw / 2 - 0.05, y]], { name: 'out' });
// skip connection: up from the input strip, across, down into stage 2
f.arrow([[xs[0], y - 0.12], [xs[0], 0.84], [xs[3], 0.84], [xs[3], y - bh / 2]], { color: C.mute, lw: 0.6, name: 'skip' });
f.label(xs[2], y + 0.42, [['x', { i: true, sup: '′', sub: 't' }]], { size: T.sym, name: "x'_t" });
f.label(xs[2], 0.58, 'skip', { size: T.ann, color: C.lab });
// an oriented marker in two states; the arrow tip keeps 1.6 mm (plus half the stroke) from the outline
const tx = 7.75, ty = y;
f.tag(tx - 0.95, ty, 0, C.roleB, { outline: true, name: 'tag, before' });
f.tag(tx, ty, 0, C.roleA, { name: 'tag, after' });
const end = clearEnd([tx - 0.75, ty], [tx, ty], f.tagPolys(tx, ty, 0), 0.16, 0.4);
f.arrow([[tx - 0.75, ty], end], { color: C.roleA, lw: 0.9, minLast: 0.2, name: 'move' });
f.runsAt(8.55, 1.30, 'rotated', { size: T.ann, align: 'c', rotate: 270 });
// key: every glyph type that is not labelled in place
const yk = 2.72;
f.group('key', () => { f.strip(0.55, yk, 'a', C.roleA); f.label(0.92, yk, 'kind a', { anchor: 'w', size: T.ann }); });
f.group('key', () => { f.strip(2.45, yk, 'b', C.roleB); f.label(2.82, yk, 'kind b', { anchor: 'w', size: T.ann }); });
f.group('key', () => { f.tag(4.45, yk, 0, C.roleB, { outline: true }); f.label(4.70, yk, 'before', { anchor: 'w', size: T.ann }); });
f.group('key', () => { f.tag(6.05, yk, 0, C.roleA); f.label(6.30, yk, [['after ', {}], ['x', { i: true, sub: 't' }]], { anchor: 'w', size: T.ann, nogroup: true }); });
f.save(process.argv[2] || 'raw.pptx');
