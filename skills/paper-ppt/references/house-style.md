# House style

The default look is measured from Kaiming He's tutorial talk "Towards End-to-End
Generative Modeling" (CVPR 2025, MIT; 46 pages, 960 x 540 pt, the same proportions
as a 13.333 x 7.5 in PowerPoint slide). The PDF itself is not part of this skill; if
the user has it, it is a good reference for side-by-side review (page numbers below
refer to it). Without it, review.md gives the numbers to check against.

## What the reference does

| Role | Reference (measured) | Notes |
|---|---|---|
| Title | Calibri Bold 43 pt, black, top left; glyph top about 0.19 in, left edge about 1.0 in | Short phrase or short question: "A Bit of History ...", "Flow Matching", "Results: ImageNet 256x256", "Looking ahead..." |
| Body bullets | Calibri 28 pt, black, Arial bullet; key words bold | First bullet starts about 1.2 in from the top; bullets on summary pages are far apart (about 80 pt). |
| Secondary | Calibri 21 pt grey 7F7F7F (asides, references in brackets) or 24 pt black (items of a list) | p.3: grey sub-bullets; p.45: black items with grey "[Song+ 2023]". |
| Diagram labels | Calibri 19 pt in rounded boxes outlined 7F7F7F, white fill | p.2, p.13 |
| Arrows | short filled arrows BFBFBF between boxes; long block arrows D9D9D9 with a bold black label inside | p.2, p.13 |
| Fading | parts not yet discussed in very light grey (outline BFBFBF/DEDEDE, text DEDEDE); a figure shows at about a fifth to a quarter of its strength (`fig({faded})` or `veil`, see figures.md) | p.4 to p.12: the same diagram stays on screen, faded, and the new part appears in black |
| Emphasis | short note in red C00000, regular weight, next to the thing; thin red underline or red ellipse on the figure. Red comes on the step where the speaker turns to it, after the content it comments on has been presented | p.41 to p.43 |
| Colour coding | orange F79218, purple 695ACD/7030A0, cyan 00B0F0, red C00000 for text that names a coloured part of a figure | p.20, p.21, p.34 |
| Sources | grey 7F7F7F about 19 pt at the bottom right (or blue 4472C4 "Illustration Credit") | p.14, p.24 |
| Cover | centred bold title (60 pt, two lines), name, affiliation, event; institution logo bottom left, venue logo bottom right | p.1, p.28 |
| Page furniture | none: no page numbers, no footer, no header bar | all pages |
| Figures | taken from papers, borderless, large; tables pasted as images of the paper's own three-line tables | p.24, p.41 |

## The takeaway of a page

Each content page says its point once, in a red note on the step where the speaker
says it (the cover, a full-page overview, the roadmap and backup pages need none) (`note(s, text, box, true)`; on later steps the same note is drawn black).
It sits beside or under the thing it is about, at body size or a little below, in
regular weight, one line or two at most. It is written in the takeaway language
(below) so that the audience gets the page from it at a glance. Read alone, it must
make sense: it names its subject, states the claim with its condition, and an arrow
between two numbers says which two states it joins ("before → after training"). A term
defined as a metric is used only for that metric.

## Languages

`createDeck({ lang })` sets the slide language, `'zh'` (default) or `'en'`. The brief
also fixes the language of the grey line under each title, of the red takeaways and
of the speaker notes. Usual sets:

| Audience | Slides (titles, bullets, labels) | Grey line under the title | Red takeaways | Speaker notes |
|---|---|---|---|---|
| Chinese, talk in Chinese | Chinese with English terms | the paper's English section title or question | Chinese | Chinese |
| Chinese, slides in English | English | the page's question or point in Chinese | Chinese | the language the speaker will speak |
| International | English | the paper's section title, or none | English | English |

Every run is tagged with the language of its own text: runs with CJK characters get
zh-CN, the others the slide language. Chinese text on an English slide therefore
uses DengXian and full-width punctuation. Titles, bullets and figure labels stay in
the slide language; the paper's figures are never relabelled.

### Chinese slides (`lang: 'zh'`)

- Fonts: Latin Calibri, East Asian DengXian (等线), the pairing Office itself uses
  for Simplified Chinese. `clean.py` sets the East Asian face.
- Chinese glyphs fill more of the em than Calibri capitals, so sizes are about 0.85
  of the reference: title 36 pt bold, body 24 pt, secondary 18 pt grey or 20 pt black,
  diagram labels 20 to 22 pt, red notes 22 pt, grey line 15 pt, source lines 13 pt
  grey, strip 12 pt.

### English slides (`lang: 'en'`)

- Calibri for all Latin text; Chinese runs (grey line, takeaways) in DengXian.
- Sizes: title 40 pt bold (the reference's 43 pt leaves too little room beside the
  strip), body 24 pt (the reference's 28 pt suits pages with few words; beside a
  large figure 24 pt reads better), secondary 20 pt grey or 22 pt black, diagram
  labels 19 pt, red notes 22 pt in English and 20 pt in Chinese, grey line 15 pt,
  source lines 13 pt, strip 13 pt.
- English titles at 40 pt hold roughly 20 characters beside a five-step strip, 25
  beside a short one and 40 on pages without it; `deck.js` estimates each title's
  width and warns before it wraps.

## Layout

- Margins: left 1.0 in, right 1.0 in (content between x = 1.0 and 12.33). Wide
  figures may start at 1.0 and end at 12.33.
- Title line: x = 1.0, y = 0.2, height 0.66; with the strip, the title box ends
  0.25 in before the strip. Grey line under it: x = 1.02, y = 0.86, 15 pt. Content
  starts at about y = 1.3.
- Text the audience reads during the talk (bullets, notes, labels, table cells) is
  18 pt or more. The quiet elements are smaller on purpose: the grey line under the
  title (15 pt), the secondary lines of the cover and the section numbers of the
  roadmap (15 to 16 pt), table heads (16 to 18 pt), source lines (13 pt) and the
  strip (12 pt Chinese, 13 pt English). Text inside a paper figure should show at
  about 12 pt or more (figures.md says how to check).
- Colours: black 000000 text; grey 7F7F7F secondary text and box outlines; BFBFBF
  arrows; D9D9D9 bars and faded outlines; DEDEDE faded text; 404040 secondary text on
  grey bars; 9A9A9A for the strip's steps that are not current (paler greys vanish on
  a projector); red C00000, the only accent.

## Compatibility

Calibri and DengXian ship with Office 2016 and later and with Chinese Windows 10 and
later, so the deck shows as designed on most classroom computers. If the user will
present from a machine without them, say so and offer a PDF export as a fallback.
Previews made here use Carlito (metric-compatible with Calibri, in `fonts/`) and
Noto Sans CJK SC; line breaks match closely but stroke weights differ.

## Banned, because they read as generated

- Rounded tinted cards around text, feature-card grids, KPI tiles.
- Round coloured number badges; big coloured numbers.
- Left colour bars beside titles, eyebrow lines above titles, header or footer bars.
- Progress bars or chapter trackers made of coloured segments.
- More than one accent colour on a page outside the paper's own figures.
- Gradients, shadows, decorative icons, emoji.
- Long sentence titles that wrap.
- Red text that runs to three lines or more: a takeaway is one line, two at most.
