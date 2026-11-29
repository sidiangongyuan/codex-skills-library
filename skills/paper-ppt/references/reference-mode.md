# Following a reference deck the user supplies

Use this when the user gives a PPTX or PDF whose look they want. The method: measure
the reference, write the measured rules down, map every page of the new talk to a
page of the reference, pilot, and review side by side.

## Measure

1. Convert a PPTX to PDF with LibreOffice if needed.
2. Run `python3 scripts/measure_reference.py ref.pdf outdir`. It reports, in points
   on the page and as fractions of the page: the common font sizes and their colours,
   where titles sit, the left margin of titles and bullets, the most common colours
   of the rendered pages, and it writes numbered contact sheets of all pages.
3. Look at the contact sheets and at least the cover, a dense evidence page, a
   diagram page, a results page and the closing page at full size. Record:
   - title size, weight, case and wording style (phrase, question, sentence);
   - body size, bullet character, how key words are emphasised;
   - colours and what each one means;
   - margins, alignment edges, how much of a page the figure takes;
   - diagram language (box shape, outline colour, arrow style, labels);
   - how the reference reveals steps (fading, building, repeated pages);
   - page furniture (numbers, footers, logos) and source lines.
4. Map to the slide language. For Chinese slides, keep Latin text in the
   reference's face and scale Chinese sizes to about 0.85 of the reference's Latin
   sizes. For English slides, keep the reference's sizes, or the English sizes in
   house-style.md when pages carry more words than the reference's. Chinese text on
   English slides (the grey line, the takeaways) runs at about 0.9 of the English
   size next to it.

Write the measured rules as constants at the top of the build script, with the
reference page each rule comes from, and pass them to `createDeck({ style: {...} })`.
The rules of SKILL.md that do not concern the look (the logic of the talk, the panel
inventory, one red takeaway per page, red last) hold for any reference.

## Map every page

For each page of the outline, name the reference page whose composition it follows
and what is borrowed (for example "p.26: two columns under bold headers"). Avoid
copying the reference's content, images, logos or wording; borrow only layout,
type, colour roles and emphasis.

## Review side by side

`python3 scripts/compare.py ref.pdf out/talk.pdf "ours:ref,ours:ref,..." outdir`
writes one image per pair at the same size. The reviewer scores each pair with the
rubric in [review.md](review.md). Fix every criterion below 4 at its source: the
style constant for a deck-wide problem, the page code for a local one.
