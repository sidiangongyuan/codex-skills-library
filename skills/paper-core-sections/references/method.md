# Method section

Read this before writing, revising, or reviewing a Method section. Then audit the text one
paragraph at a time with sentence-audit.md, as for the front matter.

Sections 1-3 are adapted from method.md of bestpaper-writing (CC BY 4.0, see NOTICE.md),
which derives them from the section structure of 55 award papers (42 with a cleanly parsed
Method) and a close reading of 14 Method sections.

## 1. What the corpus shows

| Observation | Value |
|---|---|
| Length | median about 1,700 words, about as long as the Experiments (about 1,500) |
| Preliminaries or background before the method | 12 of 42, when the method modifies a known model |
| Section title | named after the method or idea in 23 of 42; generic "Method" or "Approach" in 12 |
| Sections | usually one, with two to four subsections |
| Implementation details | in the experimental setup (13 of 42) or the appendix; inside the Method in 2 of 42 |
| Analysis section between Method and Experiments | when the method has a theoretical reading |

These are reported as context. They set no length or section quota.

## 2. Five moves

Check that the section performs each move that applies, in an order the reader can follow.

1. **Opener.** One paragraph restates the goal in operational terms (input, output), names
   the components, and points to the overview figure. It links back to the gap or aim that
   the Introduction stated.
2. **Preliminaries and notation.** Review only the model that the method changes and the
   symbols that later equations need. Say why the review is needed.
3. **One unit per component: need, mechanism, property.** Open with the problem the
   component answers, give the mechanism with its equation, then state what the mechanism
   guarantees or why it works. A component that addresses a side effect of the previous one
   is introduced through that side effect.
4. **Objective, training, and inference.** The loss with a reason for each term, what is
   trained and what is fixed, and the inference procedure.
5. **Relation to existing mechanisms**, where it adds understanding: one sentence or a
   short subsection at the level of mechanism, including what stays the same.

## 3. Rules

1. **Claims map to units.** Every method unit answers a claim that the Introduction makes,
   and every Introduction claim about the method is realised by a unit. Extend the evidence
   ledger to an evidence map: claim, method unit, and its support (an experiment, an
   ablation, a derivation, or an implementation fact, as the claim requires).
2. **Need before mechanism.** The first sentence of a unit says which problem it answers;
   the equation comes after it.
3. **Symbols.** Define each symbol once, at first use, with its type where that matters
   (coordinate frame, tensor shape, unit, time horizon). Keep one meaning across text,
   equations, figures, and captions.
4. **Equations carry the mechanism and prose carries the reason.** Include an equation when
   it defines a quantity, an operation, or a constraint that the argument uses. After a key
   equation, one sentence says what it means or why it has this form. Punctuate a displayed
   equation as part of its sentence.
5. **State the delta.** Say what stays the same as the base method. For a component that
   acts only during training, or only through other parameters (an auxiliary loss,
   distillation, a training-only head), state which parameters it updates, how they shape
   the deployed output, and what runs at inference (argument.md, Mechanism slot).
6. **Alternatives.** Mention an alternative design when the paper has evidence about it: a
   quantified cost, a derivation, or a comparison the paper runs. Present it as that
   evidence. An alternative introduced only to be set aside is fork framing (core-workflow.md).
   Explain the benefit of a design without asserting that every other design must fail.
7. **Implementation details** (layer counts, learning rates, iterations, hardware) go to
   the experimental setup or the appendix, unless they are the contribution. Keep enough
   detail in the main text to understand the claimed mechanism.
8. **No results in the Method.** The section defines and motivates; evidence lives in the
   Experiments. A forward pointer ("Sec. 5.3 tests this choice") is the most the Method carries, and
   project rules may exclude pointers as well.
9. **Stated mechanisms only.** A mechanism, equation, or loss that the materials do not
   give is a `[TODO]` and a question to the author. Do not invent a causal account because
   an aggregate score improved, and do not split a standard operation into several named
   modules.
10. **Tense and subject.** Present tense; "we" for decisions; the method name or the
    component as subject for what it does.

## 4. Distinctions to keep

- annotations available during training, and inputs available at inference;
- auxiliary supervision, and the independently evaluated prediction targets;
- initialization or pretraining, and task adaptation or test-time prompting;
- implementation choices, and evaluation interventions;
- a task definition, and this paper's implementation of it;
- a design motivation, and proof that the design causes the gain.

Describe training and inference separately when their paths differ. State the frozen and
trainable components, objectives, and output interfaces as the implementation records give
them.

## 5. Audit additions for this section

Run the five passes of sentence-audit.md on each paragraph, with these additions:

- Pass 1: every statement about the implementation (thresholds, assignment rules, tie
  handling, frames) matches the code or the configuration that produced the results.
- Pass 2: a symbol is a referent. Check that each symbol in a sentence has been defined and
  still has that meaning, and that a name ("window", "frame", "token") denotes one object.
- Pass 3: a sentence with several inline symbols carries one operation. Split a sentence
  that defines a quantity and also argues for a design.
- Pass 4: the subsection order follows dependence. A unit uses only what earlier units
  defined; a roadmap sentence is optional and never replaces this order.

## 6. Checklist

- [ ] The opener states input, output, and components, and cites the overview figure.
- [ ] Each unit opens with the problem it answers; each key equation is followed by its
      meaning.
- [ ] Every symbol is defined once and matches the figures.
- [ ] The delta to the base method and the inference path are explicit.
- [ ] Every Introduction claim about the method maps to a unit and to its support.
- [ ] No results, no hyperparameter inventory, no invented mechanism.
