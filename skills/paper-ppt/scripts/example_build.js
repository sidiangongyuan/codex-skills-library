// example_build.js: one page of each main pattern in references/page-patterns.md,
// Chinese slides, with grey placeholders where the paper's figures would go.
// Run in place:  sh <skill>/scripts/render.sh WORKDIR <skill>/scripts/example_build.js
// (WORKDIR holds node_modules from the skill's package.json). For a real talk, copy
// it into WORKDIR as build.js, require deck.js by the skill's absolute path, and
// replace placeholder() with fig() on the exported figures. example_build_en.js is
// the same for English slides with Chinese takeaways.
//
// Keep a block like this at the top of every build.js:
//
// Logic: one question, "does the help change the decision?"; a scene shows the
// problem, the overview and the roadmap give the chain, one page per link of the
// chain, the closing page answers in one sentence.
//
// Page -> pattern -> reference page (Kaiming He, CVPR 2025) | figure | steps | minutes
//   1 cover                                   -> p.1          | -              | 0 | 0:20
//   2 hook scene                              -> p.2, p.43    | Fig. 1         | 2 | 0:50
//   3 result table                            -> p.41         | drawn table    | 2 | 0:35
//   4 full-page overview                      -> p.21, p.4-12 | Fig. 2         | 1 | 0:40
//   5 roadmap                                 -> p.13         | drawn          | 0 | 0:25
//   6 whole figure, then two panels           -> p.41, p.12   | Fig. 12 (b)(e) | 4 | 1:05
//   7 list of works                           -> p.45         | -              | 1 | 0:30
//   8 looking ahead                           -> p.46         | -              | 1 | 0:40
// Panels: Fig. 12 whole on page 6 step 0; (b) steps 1-2; (e) steps 3-4; the other
// panels are named once on step 0 and not shown again.
// Glossary: 感知 sensing, 消息 message, 融合 fusion, 决策 decision.
// Red comes last on every page: the content first, the red marks and the page's
// takeaway (d.note) on the step where the notes turn to them.
const path = require('path');
const { createDeck } = require(path.join(__dirname, 'deck.js'));

const d = createDeck({
  lang: 'zh', title: 'Example talk', author: 'Author',
  flow: [['感知', 'sensed'], ['消息', 'message'], ['发送/请求', 'send / request'], ['融合', 'fuse'], ['决策', 'decide']],
});
const { L, R, S } = d;

// cover (reference p.1)
d.cover({
  title: '论文的中文题目', subtitle: '副标题', original: 'Original English Title of the Paper',
  authors: 'Author One¹      Author Two²', affiliations: '¹ University One\n² University Two',
  notes: '【用时 0:20】开场一两句：这个方向做什么，今天讲什么。',
});

// hook scene (reference p.2 and p.43): the scene first, then one red mark per step;
// the earlier note turns black when the next one comes
d.page('从一个场景说起', 2,
  '【用时 0:50】先把场景讲清楚。（下一步）问题在这里。（下一步）再说谁能帮上忙。',
  (s, step) => {
    d.bullets(s, [{ t: ['主角 ', ['E', { b: true }], ' 在做什么，什么挡住了它'], gap: 0 }], { x: L, y: 1.3, w: 11.3, h: 0.5 });
    const r = d.placeholder(s, { x: L, y: 1.92, w: 7.6, h: 5.0 }, 'scene figure');
    const nx = r.x + r.w + 0.3, nw = R - nx;
    if (step >= 1) {
      d.ring(s, r, [0.5, 0.35, 0.86, 0.47]);
      d.note(s, '问题：前车挡住了路口', { x: nx, y: r.y + 0.36 * r.h, w: nw, h: 0.9 }, step === 1);
    }
    if (step >= 2) {
      d.ring(s, r, [0.8, 0.02, 0.94, 0.32]);
      d.note(s, '路侧单元看得见', { x: nx, y: r.y + 0.08 * r.h, w: nw, h: 0.9 }, true);
    }
    d.credit(s, '图：论文图 1');
  }, { gloss: '§2.1  The original section title' });

// result table (reference p.41): the table, then the red underlines as the numbers
// are read out, then the red takeaway that turns to the next page
d.page('已有结果', 2, '【用时 0:35】两行结果，先说测的是什么。（下一步）效果很明显。（下一步）那么，这样就一定有用吗？',
  (s, step) => {
    d.bullets(s, [{ t: [['术语', { b: true }], '：一句白话解释'] }], { x: L, y: 1.3, w: R - L, h: 0.6 });
    d.table3(s, { x: L + 0.1, y: 2.3, colW: [2.75, 5.2, 2.35], head: ['工作', '测的是什么', '前 → 后'],
      rows: [['Method A (2020)', '某个条件下的某个指标', '提高 60% 以上'], ['Method B (2022)', '另一个条件下的另一个指标', '44% → 84%']],
      size: 19, headSize: 17, headBold: false, underline: step >= 1 ? [[0, 2, 1.68], [1, 2, 1.3]] : [] });
    if (step >= 2) d.note(s, '那么，这样就一定有用吗？', { x: L, y: 4.6, w: 8, h: 0.5 }, true, { size: 24 });
  }, { gloss: '§1  Introduction' });

// full-page overview with fading steps (reference p.21 and p.4-p.12): part of a
// figure is faded with veil() over that part, its edges in white gaps of the figure
d.page('', 1, '【用时 0:40】整图停两秒。（下一步，只亮下面一行）讲这一行。',
  (s, step) => {
    const r = d.placeholder(s, { x: 1.7, y: 0, w: 9.9, h: 7.5 }, 'overview figure, full page');
    if (step === 1) d.veil(s, r, [0, 0, 1, 0.62]);
    d.credit(s, '论文图 1');
  }, { bare: true });

// roadmap (reference p.13)
d.page('接下来按这条链讲', 0, '【用时 0:25】沿着这条链，一步一个问题。',
  (s) => {
    const y = 2.0, h = 0.95, w = 1.6, gap = 0.4;
    const bx = d.flowBig(s, { x: L, y, w, h, gap, size: 21 });
    [['发什么？', '§3'], ['怎么送？', '§4'], ['用得上吗？', '§5'], ['决策变了吗？', '§6']].forEach((q, i) => {
      const b = bx[i + 1];
      d.text(s, d.runs([[q[0], { br: true }], [q[1], { size: 15, grey: true }]], 20), { x: b.x - 0.2, y: y + h + 0.22, w: b.w + 0.4, h: 0.8, align: 'center', lineSpacingMultiple: 1.15 });
    });
    const last = bx[bx.length - 1];
    d.bar(s, L, 4.55, last.x + last.w - L, 0.62, [['贯穿全链的问题', { b: true }], ['    Original question   §7', { size: 15, color: S.dark }]]);
  });

// whole figure, then two panels (reference p.41 and p.12): the whole figure; the
// first panel with the second faded; its red mark; the second panel; its red mark
// with the page's takeaway. With real files:
//   step 0: d.fig(s, 'x.png', { x: L, y: 1.3, w: R - L, h: 5.6 }, { valign: 'top' });
//   const rb = d.fig(s, 'x_b.png', { x: L, y, w: 4.3, h }, { align: 'left', valign: 'top' });
//   const re = d.fig(s, 'x_e.png', {...}, { align: 'left', valign: 'top', faded: step < 3 });
// and the marks pasted from: pdf_crop.py x.pdf 1 --find "yield" --within <box of b>
d.page('结果变了吗？', 4,
  '【用时 1:05】这是论文里的整张图，共六格，我们只看其中两格。（下一步）左边的情况。（下一步）左边的结论。（下一步）右边的情况。（下一步）右边的结论，和这一页的结论。',
  (s, step) => {
    if (step === 0) {
      d.placeholder(s, { x: L, y: 1.3, w: R - L, h: 5.6 }, 'the whole figure');
      d.credit(s, '图：论文图 12');
      return;
    }
    const y = 1.95, h = 3.0;
    const rb = d.placeholder(s, { x: L, y, w: 4.3, h }, 'panel (b)');
    d.text(s, '左边的条件', { x: rb.x, y: 1.42, w: 5, h: 0.45, fontSize: 22, valign: 'middle' });
    if (step >= 2) {
      d.underline(s, rb, 0.70, 0.95, 0.68);
      d.note(s, '左边：结果变了', { x: rb.x, y: rb.y + rb.h + 0.1, w: 4, h: 0.5 }, step === 2);
    }
    const re = d.placeholder(s, { x: 5.8, y, w: R - 5.8, h }, 'panel (e)', { faded: step < 3 });
    d.text(s, '右边的条件', { x: re.x, y: 1.42, w: 5, h: 0.45, fontSize: 22, color: step >= 3 ? S.ink : S.faded, valign: 'middle' });
    if (step >= 4) {
      d.underline(s, re, 0.72, 0.97, 0.75);
      d.note(s, '右边：结果保持不变，变化只来自左边的条件', { x: re.x, y: re.y + re.h + 0.1, w: R - re.x, h: 0.5 }, true);
      d.bullets(s, [{ t: ['一句结论，', ['关键词', { b: true }], '加粗'] }, { lvl: 1, t: '一句灰色的补充' }], { x: L, y: 5.95, w: R - L, h: 1.3 });
    }
    d.credit(s, '图：论文图 12 的 (b) 和 (e)');
  }, { gloss: '§6  Original question', strip: 4 });

// list of works (reference p.45): the families first, then the page's takeaway
d.page('换个环境还成立吗？', 1, '【用时 0:30】两类变化，各举两篇代表工作。（下一步）每种变化都有补救办法，多数工作一次只处理一种。',
  (s, step) => {
    d.bullets(s, [
      { t: ['模型绑在训练时的', ['条件、伙伴和数据', { b: true }], '上'] },
      { lvl: 1, blk: true, gap: 10, t: [['条件', { b: true }], '变了：一句说明', ['   [Name, Name]', { grey: true }]] },
      { lvl: 1, blk: true, gap: 10, t: [['伙伴', { b: true }], '变了：一句说明', ['   [Name, Name]', { grey: true }]] },
    ], { x: L, y: 1.55, w: R - L, h: 3.4 });
    if (step >= 1) d.note(s, '每种变化都有补救办法，多数工作一次只处理一种', { x: L, y: 5.0, w: R - L, h: 0.5 }, true);
  }, { gloss: '§7  Original question', strip: 'all' });

// looking ahead (reference p.46): the points, then the talk in one red sentence
d.page('小结与展望', 1, '【用时 0:40】一句话总结，再说接下来值得做的事。（下一步）一句话：……谢谢大家。',
  (s, step) => {
    d.bullets(s, [
      { t: ['一句话总结，', ['关键短语加粗', { b: true }]] },
      { t: '接下来值得做的：', gap: 40 },
      { lvl: 1, blk: true, gap: 10, t: ['第一件事的', ['关键词', { b: true }]] },
      { lvl: 1, blk: true, gap: 10, t: ['第二件事的', ['关键词', { b: true }]] },
    ], { x: L, y: 1.45, w: R - L, h: 3.8 });
    if (step >= 1) d.note(s, '一句话：帮助只在某个条件下改变决策', { x: L, y: 5.5, w: R - L, h: 0.5 }, true);
    d.text(s, '谢谢，欢迎提问。', { x: L, y: 6.5, w: 6, h: 0.45, fontSize: 20, color: S.grey, valign: 'middle' });
  }, { gloss: '§9  Conclusion and Outlook' });

d.save(process.argv[2] || 'raw.pptx');
