# Independent cold read

The writer knows the intent and fills in missing referents, pairings, and steps from memory.
A cold reader sees only the page. Its job is to show where the page fails to carry the intent.

## Who reads

A reader with no exposure to the draft or its intended argument:

1. another available agent that has not worked on the text;
2. otherwise, a fresh subagent with no access to this conversation.

An agent that helped write or review the text brings expectations with it. The writer does
not run the cold read on its own text. If no independent reader is available, report the
stage as incomplete.

## What the reader gets

Give it only the title, the Abstract, the Introduction, and the teaser figure with its
caption (as an image or a rendered page when possible). When the request covers only part
of the front matter, give the reader that part with the title. Use text extracted from the compiled PDF, or source
text with citations and cross-references replaced by their printed numbers; raw LaTeX hides
the numbering and the actual sentence length. Do not include the author's intent, the argument
map, earlier reviews, or the reason for the request. These anchor the reader and hide the
defects.

## Brief template

> You are a first-time reviewer at [venue]. Read only the text below; do not infer intent
> beyond it. Answer briefly, ranked by severity.
> 1. In one sentence each: the problem; why the closest existing methods leave it open; what
>    the authors do; what evidence shows it works. Quote the sentence closest to each.
> 2. Terms, labels, or acronyms that are unclear at first use.
> 3. Each "why not use X instead" question the text invites.
> 4. Sentences you had to read twice, and why: referent, overload, connector, number pairing,
>    or grammar.
> 5. Numbers whose metric, population, or source you cannot identify.
> 6. Contribution phrases that are vague or claim more than the text supports.

## Method and Experiments

When one or both of these sections are in scope, a second independent reader gets the
requested section or sections with their figures and tables, as rendered pages or
extracted text, without the front matter. Drop the questions that concern a section the
reader did not get (1 and 6 need the Method; 3 and 4 need the Experiments):

> You are a first-time reviewer at [venue]. Read only the text below. Answer briefly, ranked
> by severity.
> 1. Restate the method: input, output, the central operation, what is trained and what is
>    fixed, and what runs at inference. Quote the sentence closest to each.
> 2. Symbols, names, or terms that are undefined or change meaning.
> 3. For each result the text states: the table or figure that holds it, and whether you
>    can find the value there.
> 4. Comparisons whose conditions you cannot identify (data, budget, baseline source).
> 5. Sentences you had to read twice, and why.
> 6. Each design step whose purpose the text does not give.

Using these answers: compare answer 1 with the Mechanism slot of the argument map; route
answers 2 and 5 through the pass they concern; treat answers 3 and 4 as source findings
(pass 1: a value that cannot be found, a comparison whose conditions are missing from the
setup); for answer 6, add the purpose where the materials state it (sentence-audit.md, 4.4)
or raise it as an author decision.

## Using the answers of the front-matter read

- Compare answers 1 with the argument map slot by slot. Adjudicate each mismatch against the
  text and the evidence: usually the text fails to carry the intent; sometimes the reader
  misread a sentence that is clear.
- Route source and claim findings (answers 5 and 6) through pass 1, and wording findings
  (answers 2 and 4) through the pass they concern.
- Answer each item from 3 in the text (background, a comparison the paper runs, or future
  work) or record it for the rebuttal. A defensive paragraph is no answer.
- Check fixes against the reader's original findings yourself. Report unresolved concerns.
  Request a further independent round only when the author explicitly asks for it.
