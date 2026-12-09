// vocab.js: the visual vocabulary of one paper's PPT figures (start from <skill>/ppt/vocab-template.js).
// Every figure of the paper draws only with the colours, sizes and glyph functions defined here, so the same thing
// looks the same in the teaser, the overview and every other schematic (hard rules 1-3 of SKILL.md).
// Colour names and values match <skill>/vocab-template.tex, so a paper can mix PPT and TikZ figures.
//
// Copy this file into the paper's figure folder as vocab.js, then:
//   1. rename the roles and set their colours (one colour per role, a light tint per role for fills);
//   2. replace the example glyphs with the paper's own (each kind of object gets one glyph function);
//   3. build with <skill>/ppt/build.sh, which sets PPT_TOOLKIT; to run node directly, set PPT_TOOLKIT=<skill>/ppt.
// A figure script then starts with:
//   const { createFigure, C, T } = require('./vocab');
//   const f = createFigure(17.46, 6.0); f.newSlide(); ... ; f.save(process.argv[2]);
const fs = require('fs');
const path = require('path');
const TOOLKIT = process.env.PPT_TOOLKIT || (fs.existsSync(path.join(__dirname, 'figlib.js')) ? __dirname : null);
if (!TOOLKIT) throw new Error('vocab.js: set PPT_TOOLKIT to <skill>/ppt (build.sh sets it)');
const { createFigure: baseFigure, placePolys, PT } = require(path.join(TOOLKIT, 'figlib'));

// ---------------------------------------------------------------- roles: one colour each (placeholders)
const C = {
  roleA: '1F4E79', roleAm: '4A86C5', roleAl: '9CC3E6',   // base, mid tone, light fill
  roleB: 'E08A2C', roleBl: 'F5CFA0',
  cost: 'C0504D', costl: 'E6A5A3',       // reserved for a baseline's cost or a failure, nothing else
  ink: '262626',                         // text and data flow
  mute: '8C8C8C',                        // secondary lines, frozen or reused parts
  lab: '696969',                         // grey in-place labels (darker than mute: about 5:1 on a tinted panel)
  faint: 'EFEFEF', white: 'FFFFFF',
};
// ---------------------------------------------------------------- type sizes (pt, printed at 100 %)
const T = { title: 9, label: 8, ann: 7, sym: 8.5, script: 6 };

// ---------------------------------------------------------------- glyph outlines in their own frame (cm, y down,
// centred on the anchor, pointing right at angle 0); placed with placePolys(outline, cx, cy, ang)
const OUTLINE = {
  // an oriented marker (example of a glyph with a direction): a tag with a pointed right end
  tag: [[[-0.14, -0.07], [0.06, -0.07], [0.14, 0], [0.06, 0.07], [-0.14, 0.07]]],
};

function createFigure(widthCm, heightCm, opts = {}) {
  const f = baseFigure(widthCm, heightCm, Object.assign({ ink: C.ink, sizes: { label: T.label, script: T.script } }, opts));
  const SQ = 0.12, GAP = 0.035;                       // token side and gap (cm)
  // one token: kind 'a' = square, kind 'b' = circle (shape tells the kind, colour tells the role)
  f.token = (cx, cy, kind, color) => {
    if (kind === 'b') f.ellipse(cx, cy, SQ / 2 + 0.005, SQ / 2 + 0.005, { fill: color });
    else f.rect(cx - SQ / 2, cy - SQ / 2, SQ, SQ, { fill: color });
  };
  // a strip of n tokens in a row, centred at (cx, cy), without a frame; grouped so it moves as one object
  f.strip = (cx, cy, kind, color, n = 4) => {
    f.group('strip', () => {
      for (let k = 0; k < n; k++) f.token(cx + (k - (n - 1) / 2) * (SQ + GAP), cy, kind, color);
    });
    return { w: n * SQ + (n - 1) * GAP, h: SQ };
  };
  // the oriented marker: filled, or outline on white (o.outline) for "the same thing in another state"
  f.tag = (cx, cy, ang, color, o = {}) => {
    f.geom(placePolys(OUTLINE.tag, cx, cy, ang, o.s || 1), { close: true, fill: o.outline ? C.white : color, color, lw: o.outline ? 0.6 : 0.4, name: o.name || 'tag' });
  };
  f.tagPolys = (cx, cy, ang, s = 1) => placePolys(OUTLINE.tag, cx, cy, ang, s);
  return f;
}

module.exports = { createFigure, C, T, OUTLINE, PT };
