# Review

## Who reviews

Someone who did not build the pages. If the environment has a separate reviewing
agent (for example an `agy` terminal in an Orca project), send the review request
there and ask for the report as a file. Otherwise start a fresh subagent or session
with the material below and nothing else from your context. Ask for problems, not
praise.

## What the reviewer gets

- A copy of the deck PDF named by round (for example `review/talk_round2.pdf`):
  the build rewrites `out/`, and the reviewer must read the version you meant.
- All rendered pages, including every step page; side-by-side images with the
  reference pages (`compare.py`) when the reference is available.
- The logic of the talk, the page table, the panel inventory and the glossary
  (the header of `build.js`).
- The paper (PDF and, for figure numbers, the compiled `.aux` or the captions).
- The rubric below, and the instruction to write the logic and coverage findings
  first, then scores with one reason each, then concrete fixes for every score
  below 4 (page, element, change), ordered by importance.

## Pass 1: logic and coverage

1. **Logic.** Page by page: what the audience knows before, what the page adds, and
   whether it follows from the page before and leads to the next. Name pages that
   repeat a point, pages that use a term before it is defined, and places where a
   claim is far from the evidence that tests it.
2. **Panel coverage.** For every figure and table used on a content page, every
   panel: the page and step where it shows, and the sentence of the notes that says
   it. List panels that never show, and panels that show but are never said.
3. **Takeaways.** Read each page's last red note alone: does it give the page's
   point, with its subject and condition? Is it one or two lines? Are numbers joined
   by an arrow labelled with their two states?
4. **Terms and facts.** Terms against the glossary on every page and in the notes;
   every number and claim on the pages and in the notes against the paper, with the
   paper's location for each mismatch.
5. **Wording.** The user's writing rules (for example no contrastive framing) on
   every page and in the notes.

## Pass 2: layout rubric (1 to 5 each, per page or pair)

1. **Type hierarchy and weight**: title, body, secondary and labels in the
   reference's ratios; bold only where it carries meaning.
2. **Whitespace and density**: as much air as the reference; no crowded corners, no
   large dead areas beside a stamp-sized figure.
3. **Emphasis**: red used as in the reference (short regular notes beside the
   thing, thin underlines or ellipses), fading for what is not yet discussed, no
   other accents.
4. **Alignment and margins**: one left edge for title, text and figure; columns that
   share edges; marks that do not touch labels, lines or arrows; veil edges in white
   gaps.
5. **Figure-to-text ratio**: the figure is the evidence and gets the space; text is
   short.

Without the reference PDF, score against house-style.md and these rough numbers (a
page that misses one is a page to look at closely, not a failed page): title 36 to
43 pt on one line; body 20 to 28 pt; text read during the talk at 18 pt or more,
with the quiet elements listed in house-style.md smaller; text inside figures at
about 12 pt or more on the slide; on a figure page the figure takes about half of
the area below the title or more; about six lines of text or fewer beside a figure;
red only on what the notes name at that step, and more than about four red marks at
once crowds a page; about 0.3 in or more between text blocks and figures.

Also check the step pages: each step adds something worth a click, nothing appears
before its step, and the reading order follows the spoken order. No red mark, red
note or red question is on the first view of a page together with the content it
comments on; it comes on the step where the notes turn to it. The first crop of a
paper figure is preceded by a step with the whole figure.

Tell the reviewer two things that would otherwise produce wrong fixes:

- The top-right strip, the grey line under the title and the grey source line are
  quiet on purpose (house-style.md). Judge them on whether they can be read at
  projection size; matching the weight of reference elements does not apply to them.
- Previews come from LibreOffice with substitute fonts. Before acting on a remark
  about a glyph, a punctuation mark or spacing between Chinese and Latin letters,
  check the PDF text (`pdftotext`) and pitfalls.md.

## Acting on the review

- Check each factual claim of the review (figure and table numbers, values,
  definitions) against the paper before changing anything; reviewers misnumber
  figures and misread values. Reply with the evidence where a claim is wrong.
- Fix at the source: the style constant for a deck-wide problem, the page code for a
  local one, the asset script for a crop.
- After the fixes, render and look at every changed page at reading size yourself.
  Send pages back only when their layout or content changed; in the next round ask
  the reviewer to check that the earlier fixes still hold.

## Before delivery

- Every page rendered and looked at; contact sheets made; changed pages seen at
  reading size.
- `deck.js` printed no warning you have not looked at; `pdf_crop.py` reported no
  crop edge or mark that cuts ink, or you checked each one on the render.
- `clean.py` reports zero malformed paragraphs and zero animation markup.
- `notes_timing.py`: the spoken total fits the talk length, and no page is flagged
  long. The written times adding up proves nothing by itself; the notes can still
  overrun them.
- The panel inventory holds; each content page has its red takeaway (except the
  cover, a full-page overview, the roadmap and backup pages); terms match the
  glossary.
- No wrapped titles, no single characters alone on a line in cards or table cells,
  no text over figure labels, no note overlapping other text.
- The user's writing rules hold on every slide and in the notes.
- Say what was not checked (fonts substituted in previews, no PowerPoint or WPS
  playback).
