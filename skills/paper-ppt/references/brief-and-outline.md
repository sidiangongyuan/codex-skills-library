# Brief and outline

## Read before asking

From the paper, collect: the problem in one sentence, the contribution, the main
figures and tables with all their panels (file names or page, figure and panel
letters), the numbers worth showing, the section titles and any questions the paper
itself poses, and a running example if it has one. A survey usually has an overview
figure and a structure (a pipeline, a chain, a taxonomy) that can organise the talk.

## Ask only what the paper cannot tell you

One question at a time, each with a recommended answer and why:

1. **Audience.** Same field, neighbouring fields, or mixed. Mixed audiences need a
   concrete scene first and no method details.
2. **Length.** Minutes, including questions or not.
3. **Languages.** Four parts, settled together (house-style.md has the usual sets):
   - the slide language for titles, bullets and labels;
   - the grey line under each title: the paper's original section title or
     question, or the page's question in the audience's language;
   - the red takeaways: the language the audience reads fastest. For English
     slides before a Chinese audience, recommend Chinese;
   - the speaker notes: the language the speaker will speak.
4. **Presenting machine.** Their own laptop with PowerPoint, a classroom PC, WPS, or
   unknown. This decides fonts and whether to add a PDF copy.
5. **Look.** The default house style, or a reference deck they like (then follow
   [reference-mode.md](reference-mode.md)).
6. **Handout.** Whether a PDF with the last step of each page is wanted for sending
   before or after the talk (`handout.py`).

Skip any question the user already answered. Settle reveal tolerance from what they
say ("动画不要太多" means two or three steps on a few pages).

## The logic of the talk

Before any page, write in three to six lines how the talk argues:

- the one question the talk answers, as the audience would ask it;
- the parts in order, each with what it contributes to the answer;
- how each part is told, the same way each time where possible (for example: the
  claim, then the measurement that tests it, then the repair attempt and what it
  leaves); a claim sits next to the evidence that tests it;
- where the talk ends: the answer in one sentence, which becomes the red line of
  the closing page.

Show it to the user with the outline. It goes into the header of `build.js` and to
the reviewer.

## Outline (kept in the conversation)

For each content page write one line:

`n. title | job | knows before → adds | pattern (reference page) | figure or crop | on-slide text in a few words | red takeaway | steps | minutes`

"Knows before → adds" names what the audience has from the earlier pages and what
this page gives them; a page that adds nothing new is merged or cut, and a page that
needs something not yet given moves later or gets a definition first.

Typical order for a 10-minute talk on a survey: cover; a concrete scene of the
problem; the kinds of problem; what others can provide; when it counts as useful;
the overview figure (full page); roadmap; one page per part of the structure; the
cross-cutting questions; the evidence; looking ahead. For a method paper: cover;
problem in one scene; why existing methods fail; the key idea; the method figure
walked through; the main result; one ablation or failure case; looking ahead. For an
analysis paper: cover; the scene of the failure; the setting and the measure; the
main result; where the loss happens, one part per step of the chain (claim,
measurement, repair attempt); where else it holds; takeaways.

## Panel inventory

List every panel of every paper figure or table that appears on a content page:

`Fig. 3 (a) | page 11, step 1 | "Panel (a) shows ..."`

A panel with no page and step, or with no sentence in the notes, is either given a
step (or a sentence while the whole figure is on screen) or cropped away. Panels of
figures used only on backup pages are exempt. Recheck the inventory after every
change to the pages; the reviewer checks it too.

## Glossary

Fix the talk's terms before writing pages: each term in every language the deck
uses (the slide language and the takeaway language), with its definition in a few
words. Use exactly these words on every page and in the notes. A word that names a
metric (a recall, a rate, an accuracy) is used for that metric only; other
ratios get other words.

## build.js header

Copy into a comment block at the top of `build.js`: the logic of the talk, the page
table (page, pattern, reference page, figure, steps, minutes), the panel inventory
and the glossary. Whoever edits the deck later keeps them current.

## Timing and notes

- About one content page per minute. A Chinese script runs about 190 characters per
  minute for a mixed audience, English about 130 words. `notes_timing.py` gives the
  spoken time of each page's notes at these rates (in English notes each digit
  counts as a word, since numbers take long to say); where it exceeds the time
  written on the page, shorten the notes. Written times that demand 220 characters
  or 150 words a minute or more are too fast.
- Notes start with the time mark, `【用时 m:ss】` or `[time m:ss]`, then the words to
  say. Mark each move to the next step page with `（下一步）` or `(next)`. For a
  full-page figure, the notes say where to point at each step and what to say there
  in one or two sentences.
- Backup pages carry notes without a time mark; the timing lists them once and
  leaves them out.
- The spoken words may carry details the page leaves out; the page carries only what
  the audience must see.
