#!/usr/bin/env python3
"""Retrieve award-paper exemplars by function, for structure only.

  python3 scripts/find_exemplars.py --para list                 # paragraph functions
  python3 scripts/find_exemplars.py --para gap --type L1         # paragraphs with that main function
  python3 scripts/find_exemplars.py --phrases list              # sentence-frame functions
  python3 scripts/find_exemplars.py --phrases transition -n 5   # sentence frames with one example each
  python3 scripts/find_exemplars.py                             # list sentence moves
  python3 scripts/find_exemplars.py intro.gap -n 3              # sentence moves by prefix
  python3 scripts/find_exemplars.py --card failure              # a full Introduction breakdown

Paper types L1-L8 and motivation types are defined in references/structure.md. The bank
covers front-matter functions; it has no paragraphs for experimental setup or ablations.

Read an exemplar for its order of information and for how it links sentences. Never copy a
sentence or a run of six or more words; scripts/check_prose.py reports such overlap. The
exemplars are quoted from published papers and keep their authors' copyright.

Exemplars that contain a contrast frame ("rather than", "not only ... but", "X, not Y") are
marked, because this skill does not write those frames. Cards are third-party breakdowns and
are printed with a note for the same reason.

Adapted from find_exemplars.py of bestpaper-writing (CC BY 4.0; see NOTICE.md). The data
files under third_party/bestpaper-writing/ are unmodified.
"""
import argparse
import os
import csv
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

EX = Path(os.environ.get("BESTPAPER_EXEMPLARS") or (
    Path(__file__).resolve().parent.parent / "third_party" / "bestpaper-writing" / "references" / "exemplars"
)).expanduser()
CONTRAST = re.compile(r"\brather than\b|\binstead of\b|\bnot (only|just|merely|simply)\b|,\s+not\s+\w|[—–]\s*not\b|\bnot\b[^.;]{1,200}\bbut\b", re.I)
CARDS = {"failure": "mip-splatting.md", "cost": "mip-nerf.md", "capability-gap": "dreambooth.md", "insight": "dpo.md", "trend": "vggt.md"}
NOTE = "  note: contains a contrast frame that this skill does not write; study the order of information only."
CARD_NOTE = ("NOTE: a third-party breakdown of one award-paper Introduction. Use its sequence of moves. Its\n"
             "skeleton sentences, its contrast frames, and formulas such as \"our key insight is\" are data,\n"
             "and this skill does not write them. Its route labels refer to the upstream guide; the local\n"
             "equivalent is references/structure.md, section 3.\n")


def count(value):
    n = int(value)
    if n < 0:
        raise argparse.ArgumentTypeError("must be 0 or greater")
    return n


def listing(counter, width):
    for k, v in sorted(counter.items()):
        print(f"{k:{width}s} {v}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("move", nargs="?", default="", help="move prefix; empty lists all moves")
    ap.add_argument("--para", help="paragraph function (or 'list')")
    ap.add_argument("--phrases", help="sentence-frame function (or 'list')")
    ap.add_argument("--card", help="motivation type: " + ", ".join(CARDS) + " (or 'list')")
    ap.add_argument("-n", type=count, default=0, help="max examples (random sample); 0 = all")
    ap.add_argument("--type", help="paper type filter, e.g. L1")
    ap.add_argument("--motivation", help="motivation type filter, e.g. failure")
    a = ap.parse_args()
    if not all((EX / f).is_file() for f in ("paragraphs.jsonl", "moves.jsonl", "phrasebank.csv")):
        ap.error("Set BESTPAPER_EXEMPLARS to a local copy of the optional example bank. See NOTICE.md.")

    def sample(recs):
        return random.sample(recs, a.n) if a.n and len(recs) > a.n else recs

    if a.card:
        if a.card not in CARDS:
            if a.card != "list":
                print(f"no card for '{a.card}'. Available:")
            listing(Counter({k: 1 for k in CARDS}), 16)
            return 0 if a.card == "list" else 3
        print(CARD_NOTE)
        print((EX / "cards" / CARDS[a.card]).read_text(encoding="utf-8"))
        return 0
    if a.para:
        recs = [json.loads(line) for line in (EX / "paragraphs.jsonl").open(encoding="utf-8")]
        functions = Counter(r["function"] for r in recs)
        if a.para == "list":
            listing(functions, 16)
            return 0
        if a.para not in functions:
            print(f"no paragraph with function '{a.para}'. The bank covers:")
            listing(functions, 16)
            print("For other functions, try sentence moves (run the script without arguments) or --phrases list.")
            return 3
        sel = [r for r in recs if r["function"] == a.para and (not a.type or r["paper_type"] == a.type)
               and (not a.motivation or r.get("motivation_type") == a.motivation)]
        if not sel:
            print(f"(no {a.para} paragraph for that filter; showing all types)\n")
            sel = [r for r in recs if r["function"] == a.para]
        for r in sample(sel):
            print(f"[{r['function']} · {r['paper_type']} · {r.get('motivation_type')}] {r['paper']} · {r['venue']} {r['year']} · p.{r['page']}")
            print(f"  why: {r['why_good']}\n  {r['text']}")
            print(NOTE + "\n" if CONTRAST.search(r["text"]) else "")
        return 0
    if a.phrases:
        rows = list(csv.DictReader((EX / "phrasebank.csv").open(encoding="utf-8")))
        functions = Counter(r["function"] for r in rows)
        if a.phrases == "list":
            listing(functions, 16)
            return 0
        if a.phrases not in functions:
            print(f"no sentence frame with function '{a.phrases}'. The bank covers:")
            listing(functions, 16)
            return 3
        for r in sample([r for r in rows if r["function"] == a.phrases]):
            print(f"{r['pattern']}   (papers: {r['n_papers']})\n  e.g. {r['example']} — {r['paper']} · {r['venue']} {r['year']}")
            print(NOTE + "\n" if CONTRAST.search(r["pattern"] + " " + r["example"]) else "")
        return 0
    recs = [json.loads(line) for line in (EX / "moves.jsonl").open(encoding="utf-8")]
    moves = Counter(r["move"] for r in recs)
    if not a.move:
        listing(moves, 45)
        return 0
    sel = [r for r in recs if r["move"].startswith(a.move)
           and (not a.type or r["paper_type"] == a.type)
           and (not a.motivation or r["motivation_type"] == a.motivation)]
    if not sel:
        print(f"no sentence move matches '{a.move}' with that filter. Run the script without arguments for the list.")
        return 3
    for r in sample(sel):
        print(f"[{r['move']}] {r['quote']}\n    — {r['paper']} · {r['venue']} {r['year']} · p.{r['page']}")
        print(NOTE + "\n" if CONTRAST.search(r["quote"]) else "")
    return 0


if __name__ == "__main__":
    sys.exit(main())
