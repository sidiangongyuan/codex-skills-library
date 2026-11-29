# Pitfalls met in practice

| Symptom | Cause | Fix |
|---|---|---|
| The deck reads as machine-made: poster-like, crowded, impersonal | cards, badges, enlarged coloured numbers, title bars, progress bars, many accent colours | follow house-style.md; numbers go into sentences or three-line tables; one red |
| The audience reads the punchline before the speaker reaches it | red underlines, notes and questions drawn on the first view together with the content | move each red element to the step where the notes turn to it; "（下一步）" right before the turn |
| The user asks why only part of a figure is shown | a crop with no view of the whole | one step with the whole figure first, then the crop |
| The user asks why a panel of a figure never appears or is never explained | figures planned page by page, with no list of their panels | keep the panel inventory in the outline and the build.js header; every panel shown gets a step or a sentence, the rest is cropped away; the reviewer checks it |
| The user cannot tell what a page is saying until the speaker finishes | the point lives only in the speech, or in red text in a language the audience reads slowly | one red takeaway per content page, in the language the audience reads fastest, on the step where it is said |
| A red note read alone is ambiguous | no subject; an arrow between numbers without its two states; a metric's name used for another ratio | write the takeaway as a full statement (subject, claim, condition); label the states around an arrow; keep the glossary |
| Reviewers ask what the talk's logic is, or pages repeat each other | the outline listed pages, not the argument | write the logic first (question, parts, how each part is told); give each page a "knows before → adds" line |
| A title wraps or runs into the strip | Latin labels in a strip sized for Chinese characters, or a long title | the strip sizes Latin labels from their text and the title box ends before it; `deck.js` warns; shorten the title |
| A red underline in a table touches the next row | the underline placed below the descenders, in rows set close together | use the baseline underline that `pdf_crop.py --find` recommends for numbers and tight rows |
| An underline cuts through the outline of a labelled node, or an ellipse cuts neighbouring text and lines | marks placed from the words alone | `--find` checks each mark against the rendered ink; follow its choice, and leave framed callouts without extra marks |
| A crop shows a stray bracket or a piece of the next panel's legend at its edge | crop boxes read by eye at a coarse grid | `--box` warns when ink touches an edge and prints the nearest white line; move the edge there |
| Half of a tick label or arrow stays dark at the edge of a fading veil | veil edges placed by eye | put veil edges in the white bands that `--gaps` lists |
| Arrows between panels show half faded, half dark on step pages | connectors that cross panels, faded with only one panel | export the figure without its connectors for the step pages, or fade them whole |
| Words of a plot cannot be found for marks | the plot draws its text as curves | read the position on `--grid --within B --step 0.01` and check the render |
| A subscript shows as a literal underscore (R_x) | plain text where the paper sets a subscript | runs with `{ sub: true }` (and `{ sup: true }`, `{ i: true }`), in bullets, notes and nodes |
| An arrow between two boxes is missing or points backwards | boxes placed so close that the arrow got no width | `deck.js` warns and leaves it out; move the boxes apart |
| A red note overlaps the line of text below it | notes written longer after the layout was set | `deck.js` warns on notes over two lines and on text that overflows its box; look at the changed pages at reading size |
| The review PDF disappeared before the reviewer read it | an older render.sh emptied `out/` on every build | render.sh now replaces only its own files; still give the reviewer a copy named by round outside `out/` |
| The strip's other steps cannot be read on a projector | pale grey (BFBFBF) at 12 pt | 9A9A9A, as `deck.js` now draws them |
| A review points to the wrong figure or table number | the reviewer counted figures by hand | check each claim against the compiled paper (`pdftotext`, the `.aux` file) before acting; reply with the evidence |
| A whole figure shown for the fourth time reads as filler | the whole-figure step repeated on every page that returns to the figure | show the whole figure the first time; later pages go to the crop, name the panel in the notes, add a locator if needed |
| Some bullets lose their bullet character in PowerPoint or LibreOffice | pptxgenjs writes an `<a:pPr>` before every run of a mixed-format paragraph, and the repeats carry `buNone` | run `clean.py`, which keeps only the first `<a:pPr>` of each paragraph |
| Chinese punctuation looks narrow, or the East Asian face is ignored | runs written with `lang="en-US"` and one face for all scripts | `deck.js` tags each run by its text (CJK runs zh-CN); `clean.py` sets DengXian as the East Asian face |
| Table cells wrap one or two characters onto a second line | columns sized by guess | size columns for the longest cell (Chinese at 17 to 18 pt is about 0.25 in per character); shorten the cell text |
| A red underline stops short of the last character | width guessed for Latin text, but CJK and autospacing make it longer | measure from the render; give underlines a little more length |
| Gaps between Chinese and Latin letters look wide in the previews | LibreOffice may add its own space between Asian and Latin text on top of a typed space; PowerPoint does not add it | judge spacing on the text as typed: keep one space between Chinese and a Latin letter or number |
| Marks cannot be placed on a TikZ panel or a table | only a PNG was kept | `tex_figure.sh` and `tex_table.sh` write the PDF next to the PNG; crop and find words in that PDF (figures.md) |
| A table crop is as wide as the page and shows line numbers | the paper's preamble is in review mode | `tex_figure.sh` and `tex_table.sh` remove the review option (KEEP_REVIEW=1 keeps it) |
| The notes overrun the talk although the written times add up (survey talk: 9:40 written, 10:52 spoken) | times written per page by feel, and a pace computed over all characters including English letters | run `notes_timing.py` after every change to the notes (render.sh prints the totals); shorten the pages it flags, starting with full-page figures and the roadmap |
| English notes look short on time but run long | numbers counted as one word each | `notes_timing.py` counts each digit as a word in English notes |
| Generator version drifts between builds | `npm install pptxgenjs@4.0.1` writes `^4.0.1` | copy the skill's `package.json` into the work folder and run `npm install` |
| A full-page overview reads as noise | everything lit at once | fade all regions except the one being discussed; the last step lights only the headers |
| A step page adds only one small mark | over-splitting | merge it with the next step |
| Preview PDF lists a font named "...CJKjp..." | Noto CJK collections share one CFF table named after the Japanese variant | not a problem: the SC variant's glyphs are used (check a character such as 骨 or 直 if in doubt) |
| Images look soft on a projector | figures rendered at screen resolution | render vector figures at 200 dpi or more (TikZ at 600 dpi, then downsample) |
| Large file size | the same image repeated on step pages | acceptable; for very large decks, compress JPEGs to quality 85 |
