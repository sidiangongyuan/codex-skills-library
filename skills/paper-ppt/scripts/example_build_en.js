// example_build_en.js: an English deck for an audience that reads Chinese faster.
// Titles, bullets, figure labels and speaker notes are English; a grey Chinese line
// sits under each title; each page's red takeaway is in Chinese. Grey placeholders
// stand in for the paper's figures; the story (rare words in machine translation) is
// made up to show the patterns.
// Run in place:  sh <skill>/scripts/render.sh WORKDIR <skill>/scripts/example_build_en.js
// (WORKDIR holds node_modules from the skill's package.json).
//
// Logic: one question through the talk, "where are rare words lost?"; a sentence shows
// the loss, the roadmap names the stages, the drawn chain names the parts of the
// decoder, the figure walks the stages panel by panel, a second look at one panel shows
// the fix, the table gives the numbers, the last page answers in one sentence.
//
// Page -> pattern -> reference page (Kaiming He, CVPR 2025) | figure | steps | minutes
//   1 cover                        -> p.1                     | -               | 0 | 0:20
//   2 A sentence first             -> hook scene p.2, p.43    | Fig. 1          | 2 | 0:50
//   3 Where is the rare word lost? -> roadmap p.13            | drawn           | 0 | 0:30
//   4 Inside the decoder           -> drawn chain p.2, p.13   | drawn           | 1 | 0:45
//   5 Lost in the decoder          -> panel by panel          | Fig. 3 (a)-(c)  | 3 | 1:10
//   6 A copy step keeps it         -> whole figure, then part | Fig. 3 (c)      | 1 | 0:40
//   7 The numbers                  -> result table p.41       | drawn table     | 2 | 0:45
//   8 Takeaways                    -> looking ahead p.46      | -               | 1 | 0:40
//   B1 backup: all language pairs (no time mark: left out of the timing)
// Panels: Fig. 1 whole on page 2; Fig. 3 (a) page 5 step 1, (b) step 2, (c) step 3 and
// page 6 (with a locator, since the whole figure was shown on page 5).
// Glossary (takeaway language): rare word 罕见词, tokenizer 分词, decoder 解码,
// copy step 复制步骤, recall 召回率.
const path = require('path');
const { createDeck } = require(path.join(__dirname, 'deck.js'));

const d = createDeck({
  lang: 'en', title: 'Example talk (English)', author: 'Author',
  flow: [['Input'], ['Tokenizer'], ['Encoder'], ['Decoder'], ['Output']],
});
const { L, R, S } = d;
const DECODER = 3;

// cover (reference p.1); the paper's title in the audience's language under it
d.cover({
  title: 'Title of the Paper', subtitle: 'A subtitle that says what the paper shows', original: '论文题目的中文译名',
  authors: 'Author One¹      Author Two²', affiliations: '¹ University One\n² University Two',
  notes: '[time 0:20] One sentence on the field, one on the question of this talk.',
});

// hook scene (reference p.2 and p.43): the scene first, then one red note per step;
// the earlier note turns black when the next one comes
d.page('A sentence first', 2,
  '[time 0:50] Here is one sentence from the test set, Figure 1 of the paper. (next) The model drops this rare word. (next) The common words around it are all translated. The rest of the talk asks where the rare word is lost.',
  (s, step) => {
    d.bullets(s, [{ t: ['One sentence from the ', ['test set', { b: true }]], gap: 0 }], { x: L, y: 1.3, w: R - L, h: 0.5 });
    const r = d.placeholder(s, { x: L, y: 1.92, w: 7.6, h: 4.9 }, 'source sentence and its translation');
    const nx = r.x + r.w + 0.3, nw = R - nx;
    if (step >= 1) {
      d.ring(s, r, [0.55, 0.3, 0.8, 0.42]);
      d.note(s, '罕见词被漏译', { x: nx, y: r.y + 0.3 * r.h, w: nw, h: 0.8 }, step === 1);
    }
    if (step >= 2) {
      d.underline(s, r, 0.1, 0.5, 0.72);
      d.note(s, '常见词都译对了', { x: nx, y: r.y + 0.62 * r.h, w: nw, h: 0.8 }, true);
    }
    d.credit(s, 'Paper, Fig. 1');
  }, { gloss: '一个测试句子：罕见词被漏译，常见词都译对了' });

// roadmap (reference p.13)
d.page('Where is the rare word lost?', 0, '[time 0:30] We follow the sentence from input to output and ask at each stage whether the rare word is still there.',
  (s) => {
    const y = 2.1, h = 0.95, w = 1.75, gap = 0.45;
    const bx = d.flowBig(s, { x: L, y, w, h, gap, size: 21 });
    [['Split apart?', '§3'], ['Still there?', '§4'], ['Replaced?', '§5']].forEach((q, i) => {
      const b = bx[i + 1];
      d.text(s, d.runs([[q[0], { br: true }], [q[1], { size: 15, grey: true }]], 20), { x: b.x - 0.2, y: y + h + 0.22, w: b.w + 0.4, h: 0.8, align: 'center', lineSpacingMultiple: 1.15 });
    });
  }, { gloss: '沿着这条链，每一步问罕见词还在不在' });

// drawn chain (a pipeline the paper has no figure for): the boxes, the ones not yet
// discussed faded; then the box that matters lit, underlined below its outline, with
// the takeaway
d.page('Inside the decoder', 1,
  '[time 0:45] The decoder takes the pieces, attends to them, and scores every word of its vocabulary. (next) The rare word loses in this last scoring step: common words score higher.',
  (s, step) => {
    const y = 2.4, h = 1.0;
    const a = d.node(s, { x: L, y, w: 2.2, h }, [['pieces ', {}], ['x', { i: true }], ['t', { sub: true, i: true }]]);
    const b = d.node(s, { x: L + 3.0, y, w: 2.2, h }, 'attention');
    const c = d.node(s, { x: L + 6.0, y, w: 2.6, h }, [['scores over 3×10', {}], ['4', { sup: true }], [' words', {}]], { faded: step < 1 });
    const e = d.node(s, { x: L + 9.4, y, w: 1.9, h }, 'output word', { faded: step < 1 });
    d.link(s, a, b);
    d.link(s, b, c, { faded: step < 1 });
    d.link(s, c, e, { faded: step < 1 });
    if (step >= 1) {
      d.underline(s, c, 0.05, 0.95, 1.08);
      d.note(s, '罕见词输在最后的词表打分：常见词得分更高', { x: L, y: y + h + 0.7, w: R - L, h: 0.5 }, true);
    }
  }, { gloss: '解码器内部：分段、注意力、词表打分', strip: DECODER });

// figure walked panel by panel: the whole figure, then one panel per step with the
// others veiled; each step's note replaces the one before; the last one is the takeaway
d.page('Lost in the decoder', 3,
  '[time 1:10] The figure has three panels, one per stage. (next) Panel (a): the tokenizer splits a rare word into three to five pieces. (next) Panel (b): after encoding, the pieces are still told apart. (next) Panel (c): in the decoder, common words score higher and replace the rare word.',
  (s, step) => {
    const r = d.placeholder(s, { x: L, y: 1.35, w: R - L, h: 4.3 }, 'whole figure: (a) | (b) | (c)');
    const panels = [[0, 0, 0.333, 1], [0.333, 0, 0.667, 1], [0.667, 0, 1, 1]];
    if (step >= 1) panels.forEach((f, k) => { if (k !== step - 1) d.veil(s, r, f); });
    const box = { x: L, y: r.y + r.h + 0.25, w: R - L, h: 0.8 };
    if (step === 1) d.note(s, '(a) 分词把罕见词切成 3 到 5 段', box, true);
    if (step === 2) d.note(s, '(b) 编码之后，各段仍能区分', box, true);
    if (step === 3) d.note(s, '(c) 解码时常见词得分更高：罕见词在这一步被替换', box, true);
    d.credit(s, 'Paper, Fig. 3');
  }, { gloss: '罕见词在解码这一步丢失', strip: DECODER });

// a second look at a panel shown whole two pages ago: the crop, a locator, the takeaway
d.page('A copy step keeps it', 1,
  '[time 0:40] Back to panel (c) of Figure 3, now with a copy step added to the decoder. (next) Half as many rare words are replaced.',
  (s, step) => {
    const r = d.placeholder(s, { x: L, y: 1.35, w: 8.2, h: 4.6 }, 'panel (c), enlarged');
    d.locator(s, null, [0.667, 0, 1, 1], { x: R - 2.4, y: 1.35, w: 2.4, h: 1.0 });
    if (step >= 1) {
      d.underline(s, r, 0.55, 0.9, 0.62);
      d.note(s, '加上复制步骤，被替换的罕见词减少一半', { x: r.x + r.w + 0.3, y: 3.2, w: R - r.x - r.w - 0.3, h: 1.0 }, true);
    }
    d.credit(s, 'Paper, Fig. 3 (c)');
  }, { gloss: '再看 (c)：加上复制步骤', strip: DECODER });

// result table (reference p.41): the table, the underlines as the numbers are read
// out, then the takeaway
d.page('The numbers', 2,
  '[time 0:45] Two rows of the main table. (next) Recall of rare words rises from 41.3 to 64.0 percent. (next) The overall score hardly moves, so the copy step costs nothing elsewhere.',
  (s, step) => {
    d.bullets(s, [{ t: [['Recall', { b: true }], ': the share of rare words in the reference that appear in the output'] }], { x: L, y: 1.3, w: R - L, h: 0.6 });
    d.table3(s, {
      x: L + 0.1, y: 2.2, colW: [3.2, 2.6, 2.6], head: ['System', 'Recall (%)', 'BLEU'],
      rows: [['Model', '41.3', '27.9'], ['+ copy step', '64.0', '28.4']], size: 20, headSize: 18, headBold: false,
      underline: step >= 1 ? [[0, 1, 0.5], [1, 1, 0.5]] : [],
    });
    if (step >= 2) d.note(s, '加上复制步骤：罕见词召回率 41.3% → 64.0%，BLEU 基本不变', { x: L, y: 4.3, w: R - L, h: 0.5 }, true);
  }, { gloss: '主表的两行：召回率上升，BLEU 基本不变', strip: 'all' });

// looking ahead (reference p.46): the points (the last one faded until it is said),
// then the talk in one red sentence
d.page('Takeaways', 1,
  '[time 0:40] Rare words survive tokenization and encoding; the decoder replaces them. (next) A copy step keeps them. In one sentence: rare words are lost in the decoder, and a copy step keeps them. Thank you.',
  (s, step) => {
    d.bullets(s, [
      { t: ['Rare words survive ', ['tokenization', { b: true }], ' and ', ['encoding', { b: true }]] },
      { t: ['The ', ['decoder', { b: true }], ' replaces them with common words'], gap: 30 },
      { t: ['A ', ['copy step', { b: true }], ' keeps them'], gap: 30, faded: step < 1 },
    ], { x: L, y: 1.45, w: R - L, h: 3.6 });
    if (step >= 1) d.note(s, '一句话：罕见词丢在解码，复制步骤能把它留下', { x: L, y: 5.3, w: R - L, h: 0.5 }, true);
    d.text(s, 'Thank you. Questions are welcome.', { x: L, y: 6.5, w: 6, h: 0.45, fontSize: 20, color: S.grey, valign: 'middle' });
  }, { gloss: '小结' });

// backup page: no time mark, so notes_timing.py lists it and leaves it out
d.page('Backup: all language pairs', 0, 'Backup page for questions.',
  (s) => {
    d.placeholder(s, { x: L, y: 1.35, w: R - L, h: 5.4 }, 'the full table');
    d.credit(s, 'Paper, Table 1');
  }, { gloss: '备用：全部语言对' });

d.save(process.argv[2] || 'raw.pptx');
