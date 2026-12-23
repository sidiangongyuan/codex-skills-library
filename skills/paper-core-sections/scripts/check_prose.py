#!/usr/bin/env python3
"""Mechanical prose check for the core sections of a paper.

Usage:
  python3 scripts/check_prose.py FILE [FILE ...] [--sections abstract,introduction]
          [--rules RULES.json] [--max-words 40] [--as introduction] [--no-corpus]

FILE is a LaTeX file (a whole manuscript or one section file) or a Markdown draft. Local
\\input, \\include, and \\subfile files are read in place; an include that cannot be read is
listed, because its text was not scanned.

Scanned by default: title, Abstract, Introduction, Method, Experiments, and the captions of
the main text. Related Work, Conclusion, and other sections are scanned with --sections all
or by name. Text after \\appendix or the bibliography is never scanned. A section whose
title is not recognized counts as Method when it precedes the Experiments and as "other"
after them.

Levels
  FIX    a fixed constraint or a prose rule of the skill is broken in the authors' own
         prose. Rewrite the sentence. Quoted text is skipped; a term of art is exempt, and
         the report says so.
  CHECK  a signal that needs judgment. Rewrite it, or keep it when the use is literal or
         supported, and say so in the report.
  INFO   where the Abstract and Introduction sit among 55 award papers. Orientation only:
         an INFO line is never a request to change the text.

The script finds candidates for the sentence audit (references/sentence-audit.md). It cannot
judge referents, claims, or sources, and it sees only part of the banned frames: a contrast
or a concession spread over a sentence in ordinary words still needs the read-through.

--rules adds project patterns: {"fix": {"regex": "message"}, "check": {"regex": "message"}}.
Patterns run on the cleaned sentence (citations removed, references printed as "Fig. X").

Exit codes: 0 no FIX; 1 at least one FIX; 2 none of the requested sections was found.
Stdlib only.

The corpus metrics come from third_party/bestpaper-writing/scripts/style_metrics.py (unmodified),
so the percentiles use the definitions of its corpus profile. Parts of the phrase lists are
adapted from check_draft.py of the same project (CC BY 4.0; see NOTICE.md).
"""
import argparse
import os
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TP = ROOT / "third_party" / "bestpaper-writing"
sys.dont_write_bytecode = True
sys.path.insert(0, str(TP / "scripts"))
try:
    import style_metrics as sm
except Exception:  # the corpus layer is optional
    sm = None

FRONT = ("abstract", "introduction")
DEFAULT_SECTIONS = ("title", "abstract", "introduction", "method", "experiments", "captions")

# --- rules -----------------------------------------------------------------------------
# (pattern, message, where[, family]): where is "all", "front" (Abstract and Introduction),
# or "body". A CHECK rule with family "contrast" is skipped when a FIX of that family fired.
FIX = [
    (r"\bnot (only|just|merely)\b[^.;]{0,140}\bbut\b", "contrastive-negation frame ('not only/just ... but'); state the positive claim", "all", "contrast"),
    (r"\bit is not about\b|\bis not about [^.]{1,60}\b(it is|but) about\b", "contrastive-negation frame ('it is not about X')", "all", "contrast"),
    (r"\balthough\b[^.]*,\s*but\b", "'although ... but' in one sentence", "all"),
    (r"\b(?:don|doesn|didn|isn|aren|wasn|weren|can|couldn|won|wouldn|shouldn|hasn|haven)['’]t\b|\b(?:it|that|there|let)['’]s\b|\bwe['’](?:re|ve|ll)\b", "contraction; write the full form", "all"),
    (r"has attracted (increasing|growing|more and more|much|considerable) attention", "boilerplate opening", "all"),
    (r"\bhot topic\b", "boilerplate", "all"),
    (r"plays an? (important|vital|key|crucial|significant|essential) role\s*(in [^.,;]*)?[.;]", "bare 'plays an important role'; name the mechanism", "all"),
    (r"(extensive|comprehensive) experiments (demonstrate|show|verify|validate|confirm) the (effectiveness|superiority)", "boilerplate claim; name the result and its scope", "all"),
    (r"\bdelv(e|es|ing)\b|\bpivotal\b|paradigm shift|unlock(s|ing)? the (full )?potential|a myriad of|in the realm of|simple yet effective", "stock phrase that carries no information", "all"),
    (r"it is worth noting that|it can be seen that|it is important to note that", "filler frame; state the fact", "all"),
    (r"\[(intro|abstract|relwork|method|exp)\.[a-z\-.]+\]", "move tag left in the text", "all"),
    (r"according to the (input|user|notes|brief)\b", "workflow trace", "all"),
]
CHECK = [
    (r",\s+(and\s+)?not\s+(?!surprisingly\b|unlike\b|least\b)\w|[—–]\s*not\b|\s-\s+not\b", "possible 'X, not Y' frame; a factual modifier ('the filter, not trained on ..., handles') may stay", "all", "contrast"),
    (r"\b(is|are|was|were) not\b[^.;]{0,90}[,;]\s*(it|this|they) (is|are|was|were)\b|;\s*it is not\b", "possible 'it is not X, it is Y' frame", "all", "contrast"),
    (r"\bnot\b[^.;]{1,200}\bbut\b", "possible 'not X but Y' frame", "all", "contrast"),
    (r"\brather than\b|\binstead of\b|\bas opposed to\b", "contrast word: rewrite a rhetorical contrast as a positive claim; a literal use (a definition, an operation) may stay", "all"),
    (r"\b(two|three|several|multiple) (routes|options|alternatives|paths|strategies|ways|directions|approaches) (exist|are possible|can be taken|are available)\b|\bone could (also|instead|simply)\b|\ban alternative (route|option|strategy|approach) (is|would be)\b|\b(we|our (method|model|pipeline|approach|system|framework)) (takes?|chooses?|adopts?|follows?|pursues?|selects?|opts? for) the (first|second|third|latter|former|other)\b", "untaken alternative presented as a route (fork framing); keep it as background, a comparison the paper runs, or future work", "all"),
    (r"\bwe acknowledge\b|\bit should be noted\b|\badmittedly\b|\bto be fair\b|\bwe concede\b", "defensive caveat; state a condition that changes validity once, where it matters", "all"),
    (r"does not (establish|imply|guarantee|isolate|prove)\b|do not (establish|imply|isolate|prove)\b|remains? to be (evaluated|tested|seen|explored)|\bone limitation\b|\blimitations? of (our|this)\b|\bleave [^.]{0,60} (for|to) future work\b", "disclaimer in the front matter; keep only a condition that changes the validity of the claim", "front"),
    (r"\bin our comparisons?\b|\bwithin the tested\b|\bunder the tested\b|\bin the evaluated setting\b|\bunder identical hyperparameters\b|\bin our setup\b", "protocol qualifier in the front matter; the setup states the comparison condition once", "front"),
    (r"\bnovel\b|\bremarkabl[ey]\b|\bunprecedented\b|\bextensive(ly)?\b|\bdramatic(ally)?\b|\bsuperior(ity)?\b", "hype word; inspect whether the sentence says what is new or how much (a term of art may stay)", "all"),
    (r"\bsignificant(ly)?\b", "'significant' reads as a statistical test; give the difference", "all"),
    (r"\bseamless(ly)?\b", "stock word unless it is literal (a loop without a seam)", "all"),
    (r"state[- ]of[- ]the[- ]art|\bSOTA\b", "name the baselines and the benchmark in the same sentence", "all"),
    (r"\bthe first\b(?! (stage|step|layer|block|epoch|iteration|page|row|column|line|figure|table|section|part|half|word|letter|version|term|case|one|two|three|\d))|\bfor the first time\b|\bto the best of our knowledge\b", "'first' needs a verified, scoped claim", "all"),
    (r"\beliminat(e|es|ed|ing)\b|\bguarantee(s|d)?\b|\balways\b|\bnever\b", "absolute word; check it against the evidence ledger", "all"),
    (r"\b(very|extremely|highly|really|quite|actually|basically|essentially)\b|\ba bit\b", "filler or intensifier; a number or a mechanism is stronger", "all"),
    (r"\bin order to\b", "'to' is usually enough", "all"),
    (r"\b(key|central|core|main|our) (insight|idea|observation)\b", "insight formula (4 of 55 award papers use one); state the observation itself", "front"),
    (r"\bunlike [^,]{1,80},\s*we\b", "'Unlike X, we' compares methods with authors; compare like with like", "all"),
    (r"\b\d+ (layers?|heads?|epochs?|iterations)\b|\d+\s*[×x]\s*\d+\s*[×x]\s*\d+|\bbatch size\b|\blearning rate of\b|\bhidden (size|dimension)\b", "implementation detail in the front matter", "front"),
    (r"\bsupplied\b|\bthe provided\b|\bprovided (results|evaluation|numbers|data|facts|input)\b|\bthe reported (evaluation|results|experiments)\b", "possible workflow trace; keep it only when it describes the paper's own data", "all"),
    (r"→|->", "arrow in prose", "all"),
    (r"\b(this|it) proves\b", "experiments support a claim; 'proves' needs a proof", "all"),
    (r"^(This|It|These|That|Those) (is|are|was|were|makes?|leads?|shows?|means|allows?|enables?|suggests?|indicates?|results?|happens|causes?|implies|demonstrates?|motivates?|raises?)\b", "bare pronoun subject; add a summary noun when the referent is a clause or lies more than one sentence back (4.3)", "all"),
]
ABBREV = r"\b(?=[A-Za-z]*[A-Z][A-Za-z]*[A-Z])[A-Za-z]{2,6}\b"
NOT_ABBREV = {"EQ", "MATH", "TODO", "II", "III", "IV", "VI", "VII", "US", "UK", "EU", "OK", "RGB", "GPU", "CPU",
              "API", "PDF", "IEEE", "ID", "FAQ", "URL", "RAM", "USB", "GB", "MB", "FPS"}
FORK_COUNT = r"\b(two|three|several|multiple) (routes|options|alternatives|paths|strategies|ways|directions|approaches)\b"
FORK_PICK = r"\b(we|our (method|model|pipeline|approach|system|framework)) (takes?|chooses?|adopts?|follows?|pursues?|uses?|selects?|opts? for) the (first|second|third|latter|former|other)\b"
OVERLOAD = [r"\byet\b", r"\bwhereas\b", r"\bbecause\b", r",\s+which\b"]
PARA_CONNECTORS = ["however", "therefore", "thus", "hence", "moreover", "furthermore", "in addition", "additionally",
                   "consequently", "specifically", "in particular", "in contrast", "by contrast", "instead",
                   "nevertheless", "nonetheless", "as a result", "to this end", "meanwhile", "similarly", "likewise",
                   "finally", "notably", "importantly"]
INFO_KEYS = [("words", "words"), ("sentences", "sentences"), ("prose_paragraphs", "prose paragraphs"),
             ("sent_len_mean", "mean sentence length"), ("short_sent_ratio", "share of sentences <= 12 words"),
             ("numbers", "numbers"), ("connector_per_100w", "connectors per 100 words"),
             ("participle_tail_ratio", "share of sentences with a trailing participial clause"),
             ("antithesis_ratio", "share of sentences with a negation or contrast word (is not, does not, rather than)"),
             ("hedge_count", "hedges"), ("booster_count", "boosters"), ("self_praise_count", "evaluative words"),
             ("we_sentence_ratio", "share of sentences opening with We/Our")]
GENERIC_NGRAMS = {"in this paper we propose a", "the rest of the paper is", "the main contributions of this",
                  "our main contributions are as follows", "we make the following contributions",
                  "code and models are publicly available", "to the best of our knowledge", "on the other hand we",
                  "in this paper we present a", "in this work we present a", "in this work we propose a",
                  "in this paper we introduce a", "in this work we introduce a",
                  "the rest of this paper is"}

# --- LaTeX and Markdown to sections ------------------------------------------------------
FLOATS = r"figure\*?|table\*?|strip|algorithm\*?|algorithmic|tabular\*?|tikzpicture|minipage|wrapfigure|lstlisting|verbatim"
MATH = r"equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?|displaymath|alignat\*?|flalign\*?"
SIMPLE_MATH = {r"\geq": "≥", r"\ge": "≥", r"\leq": "≤", r"\le": "≤", r"\times": "×", r"\approx": "≈", r"\pm": "±",
               r"\%": "%", r"\sim": "~", r"\rightarrow": "→", r"\to": "→"}
SECTION = r"\\section\*?(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}"


def _display_text(body):
    body = re.sub(r"\\(label|tag)\{[^}]*\}", "", body).rstrip()
    for _ in range(4):
        body = re.sub(r"(\\[,;!]|\s|\\quad|\\qquad|\\end\{[a-zA-Z*]+\})+$", "", body)
    tail = body[-1:] if body[-1:] in ".,;" else ""
    return f" EQ{tail} "


def _inline(m):
    c = m.group(1).strip()
    for k, v in sorted(SIMPLE_MATH.items(), key=lambda kv: -len(kv[0])):
        c = c.replace(k, v)
    if len(c) <= 14 and "\\" not in c and not re.search(r"[_^{}]", c):
        return c
    return "MATH"


def _scan(text, cmd):
    """Yield (start, end, content) for each \\cmd{...} with balanced braces."""
    pat, i = re.compile(r"\\" + cmd + r"\*?(?:\[[^\]]*\])?\{"), 0
    while True:
        m = pat.search(text, i)
        if not m:
            return
        depth, j = 1, m.end()
        while j < len(text) and depth:
            depth += (text[j] == "{") - (text[j] == "}")
            j += 1
        yield m.start(), j, text[m.end():j - 1]
        i = j


def _braces(text, cmd, repl):
    out, i = [], 0
    for start, end, content in _scan(text, cmd):
        out.append(text[i:start])
        out.append(repl(content))
        i = end
    out.append(text[i:])
    return "".join(out)


def expand_inputs(raw, base, skipped, seen, depth=0):
    """Inline local \\input, \\include, and \\subfile files."""
    def repl(m):
        name = m.group(2).strip()
        for cand in (base / name, base / (name + ".tex")):
            if cand.is_file():
                key = cand.resolve()
                if key in seen or depth >= 6:
                    return " "
                seen.add(key)
                sub = re.sub(r"(?<!\\)%.*", "", cand.read_text(encoding="utf-8", errors="replace"))
                return "\n" + expand_inputs(sub, base, skipped, seen, depth + 1) + "\n"
        skipped.append(name)
        return " "
    return re.sub(r"\\(input|include|subfile)\{([^}]*)\}", repl, raw)


def plain(body):
    """Reduce a LaTeX fragment (floats and math already handled) to plain text paragraphs."""
    body = re.sub(r"\\(?:subsection|subsubsection)\*?(?:\[[^\]]*\])?\{(?:[^{}]|\{[^{}]*\})*\}", "\n\n", body)
    body = re.sub(r"\\paragraph\*?\{(?:[^{}]|\{[^{}]*\})*\}", "\n\n", body)
    body = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])?", "\n\n", body)
    body = re.sub(r"\\item\s*", "\n\n• ", body)
    body = body.replace("---", "—").replace("--", "–").replace("``", "“").replace("''", "”")
    body = body.replace("\\%", "%").replace("\\&", "&").replace("\\_", "_").replace("\\,", " ").replace("\\ ", " ")
    body = body.replace("~", " ").replace("\\\\", " ").replace("\\times", "×")
    for _ in range(3):
        body = re.sub(r"\\(?:emph|textbf|textit|texttt|textsc|textrm|mbox|text|underline|mathrm|textcolor\{[^}]*\})\{([^{}]*)\}", r"\1", body)
    body = re.sub(r"\\[a-zA-Z]+\*?", " ", body).replace("{", "").replace("}", "")
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", body)]
    return [p for p in paras if re.search(r"[A-Za-z]{3,}", p)]


def inline_cleanup(t):
    t = re.sub(r"(?<!\\)\$([^$]*)(?<!\\)\$", _inline, t)
    for cmd in ("footnote", "todo", "TODO", "vspace", "hspace", "label", "captionsetup", "includegraphics", "phantomsubcaption", "thanks"):
        t = _braces(t, cmd, lambda c: " ")
    t = re.sub(r"~?\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{[^}]*\}", " [c]", t)
    t = re.sub(r"\\eqref\{[^}]*\}", "(X)", t)
    t = re.sub(r"\\subref\*?\{[^}]*\}", "(x)", t)
    t = re.sub(r"~?\\(?:ref|autoref|cref|Cref)\{[^}]*\}", " X", t)
    return t


def tex_sections(path, as_kind, skipped):
    """Return [(kind, title, [paragraph, ...], n_labels)] with LaTeX reduced to plain sentences."""
    raw = re.sub(r"(?<!\\)%.*", "", path.read_text(encoding="utf-8", errors="replace"))
    t = expand_inputs(raw, path.parent, skipped, {path.resolve()})
    out = []
    title = next((c for _, _, c in _scan(t, "title")), None)
    m = re.search(r"\\begin\{document\}", t)
    if m:
        t = t[m.end():]
    for stop in (r"\\appendix\b", r"\\bibliographystyle\{", r"\\bibliography\{", r"\\begin\{thebibliography\}", r"\\printbibliography", r"\\end\{document\}"):
        m = re.search(stop, t)
        if m:
            t = t[:m.start()]
    if title and re.search(r"[A-Za-z]{3,}", title):
        out.append(("title", "Title", plain(inline_cleanup(title)), 0))
    t = re.sub(r"\\begin\{(quotation|quote|displayquote)\}.*?\\end\{\1\}", " “…” ", t, flags=re.S)
    captions = [c for _, _, c in _scan(t, "caption")]
    t = _braces(t, "caption", lambda c: " ")
    t = re.sub(r"\\begin\{(" + FLOATS + r")\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\\begin\{(" + MATH + r")\}(.*?)\\end\{\1\}", lambda m: _display_text(m.group(2)), t, flags=re.S)
    t = re.sub(r"\\\[(.*?)\\\]", lambda m: _display_text(m.group(1)), t, flags=re.S)
    t = re.sub(r"\$\$(.*?)\$\$", lambda m: _display_text(m.group(1)), t, flags=re.S)
    t = inline_cleanup(t)
    parts = []
    absm = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", t, flags=re.S)
    if absm:
        parts.append(("abstract", "Abstract", absm.group(1)))
        t = t[:absm.start()] + t[absm.end():]
    heads = list(re.finditer(SECTION, t))
    if not heads and not absm and re.search(r"[A-Za-z]{3,}", re.sub(r"\\[a-zA-Z]+(\{[^}]*\})?", " ", t)):
        parts.append((as_kind, as_kind.capitalize(), t))
    seen_exp = False
    for i, h in enumerate(heads):
        name = re.sub(r"\\[a-zA-Z]+|[{}]", "", h.group(1)).strip()
        body = t[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(t)]
        kind, seen_exp = classify(name, seen_exp)
        parts.append((kind, name, body))
    for kind, name, body in parts:
        n_labels = len(re.findall(r"\\paragraph\*?\{|^\s*\\textbf\{[^}]{1,80}\}\s*$", body, flags=re.M))
        out.append((kind, name, plain(body), n_labels))
    if captions:
        caps = []
        for c in captions:
            caps += plain(inline_cleanup(re.sub(r"\$\$(.*?)\$\$", " EQ ", c, flags=re.S)))
        out.append(("captions", f"{len(captions)} captions", caps, 0))
    return out


def classify(name, seen_exp):
    low = name.lower()
    if re.match(r"abstract", low):
        return "abstract", seen_exp
    if re.match(r"introduction", low):
        return "introduction", seen_exp
    if re.search(r"related|background|prior work|preliminar", low) and not re.search(r"method|approach", low):
        return "related", seen_exp
    if re.search(r"experiment|evaluation|results|empirical", low):
        return "experiments", True
    if re.search(r"conclusion|discussion|limitation|summary|future work", low):
        return "conclusion", seen_exp
    if re.search(r"statement|acknowledg|ethic|impact|reproducib|checklist|^title\b", low):
        return "other", seen_exp
    return ("method" if not seen_exp else "other"), seen_exp


def md_sections(path, as_kind):
    raw = path.read_text(encoding="utf-8", errors="replace")
    out, cur, seen_exp, fenced, top_level = [], None, False, False, None
    known = r"abstract|introduction|related|background|prior work|experiment|evaluation|results|conclusion|discussion|limitation|method|approach|title"
    for ln in raw.splitlines():
        if re.match(r"^\s*(```|~~~)", ln):
            fenced = not fenced
            continue
        if fenced:
            continue
        h = re.match(r"^(#+)\s*(?:\d+[.\d]*\s*)?(.*)", ln)
        if h:
            level, name = len(h.group(1)), h.group(2).strip()
            if cur is not None and top_level is not None and level > top_level and not re.search(known, name.lower()):
                cur[2].append("")          # a subsection inherits the kind of its section
                continue
            if re.match(r"title\b", name.lower()):
                kind = "title"
            else:
                kind, seen_exp = classify(name, seen_exp)
            cur, top_level = [kind, name, [], 0], level
            out.append(cur)
            continue
        if cur is None:
            cur, top_level = [as_kind, as_kind.capitalize(), [], 0], 0
            out.append(cur)
        if re.match(r"^\s*(\||<!--)", ln):
            ln = ""
        if re.match(r"^\s*\*\*[^*]{2,80}\*\*\s*$", ln):
            cur[3] += 1
            ln = ""
        ln = re.sub(r"^\s*([-*]|\d+\.)\s+", "\n\n• ", ln)
        cur[2].append(ln)
    res = []
    for kind, name, lines, n_labels in out:
        text = re.sub(r"\[TODO[^\]]*\]", " ", "\n".join(lines))
        text = re.sub(r"\[@?[\w:;,\- ]+\]|\\cite\{[^}]*\}", " [c]", text)
        text = re.sub(r"[*_`]{1,2}([^*_`]+)[*_`]{1,2}", r"\1", text)
        paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", text)]
        res.append((kind, name, [p for p in paras if re.search(r"[A-Za-z]{3,}", p)], n_labels))
    return res


def split_sentences(p):
    if sm is not None:
        return sm.split_sentences(p)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z“\"(])", p) if s.strip()]


def show(s):
    s = re.sub(r"\s*\[c\]", "", s)
    return re.sub(r"\s+([,.;:])", r"\1", s).strip()


def unquoted(p):
    """A paragraph with quoted spans replaced: a quotation is not the authors' own prose.
    Run before sentence splitting, so that a quotation of several sentences stays whole."""
    def keep_end(m):
        inner = m.group(0)[1:-1].rstrip()
        return m.group(0)[0] + "…" + m.group(0)[-1] + ("." if inner[-1:] in ".!?" else "")
    p = re.sub(r"“[^”]{0,600}”", keep_end, p)
    return re.sub(r'"[^"]{0,600}"', keep_end, p)


# --- exemplar bank -----------------------------------------------------------------------
def ngrams(s, n=6):
    w = re.findall(r"[a-z0-9]+", s.lower())
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def bank_ngrams():
    bank = set()
    ex = Path(os.environ.get("BESTPAPER_EXEMPLARS") or (TP / "references" / "exemplars")).expanduser()
    try:
        for line in (ex / "moves.jsonl").open(encoding="utf-8"):
            bank |= ngrams(json.loads(line)["quote"])
        for line in (ex / "paragraphs.jsonl").open(encoding="utf-8"):
            bank |= ngrams(json.loads(line)["text"])
        for row in csv.DictReader((ex / "phrasebank.csv").open(encoding="utf-8")):
            bank |= ngrams(row["example"])
        for p in (ex / "cards").glob("*.md"):
            for ln in p.read_text(encoding="utf-8").splitlines():
                if ln.startswith("> ") and not ln.startswith("> —"):
                    bank |= ngrams(ln)
    except OSError:
        return set()
    return bank - GENERIC_NGRAMS


# --- checks ------------------------------------------------------------------------------
def applies(where, kind):
    return where == "all" or (where == "front") == (kind in FRONT)


def check_section(kind, paras, n_labels, bank, extra, max_words):
    issues = []
    if n_labels and kind in FRONT:
        issues.append(("CHECK", "", f"{n_labels} run-in heading(s) in the {kind}; headings of this kind belong to Method and Experiments", ""))
    limit = max_words if kind in FRONT else max_words + 10
    if kind == "abstract":
        issues += abbreviations(" ".join(show(p) for p in paras), "the Abstract")
    n_para = 0
    for p in paras:
        bullet = p.startswith("•")
        n_para += 0 if bullet else 1
        tag_p = f"P{n_para}" if not bullet else f"P{n_para} item"
        sents = [show(s) for s in split_sentences(unquoted(p[1:].strip() if bullet else p))]
        if kind in ("introduction", "method", "experiments", "related", "conclusion") and not bullet and len(sents) >= 9:
            issues.append(("CHECK", tag_p, f"{len(sents)} sentences in one paragraph; confirm that it carries one belief, or split it where the role changes (4.7)", ""))
        firsts, conn_seen = [], {}
        for i, s in enumerate(sents, 1):
            where, fired = f"{tag_p}.S{i}", set()
            for rule in FIX + extra["fix"]:
                pat, msg, scope = rule[:3]
                if applies(scope, kind) and re.search(pat, s, flags=re.I):
                    issues.append(("FIX", where, msg, s))
                    fired.add(rule[3] if len(rule) > 3 else None)
            for rule in CHECK + extra["check"]:
                pat, msg, scope = rule[:3]
                if len(rule) > 3 and rule[3] in fired:
                    continue
                if applies(scope, kind) and re.search(pat, s, flags=0 if pat.startswith("^") else re.I):
                    issues.append(("CHECK", where, msg, s))
            if re.search(FORK_COUNT, s, flags=re.I) and i < len(sents) and re.search(FORK_PICK, sents[i], flags=re.I):
                issues.append(("CHECK", where, "alternatives are counted here and one is picked in the next sentence (fork framing)", s))
            n_words = len(s.split())
            if n_words > limit:
                issues.append(("CHECK", where, f"{n_words} words; label its functions and split independent claims (3.3)", s))
            hits = sum(len(re.findall(pat, s, flags=re.I)) for pat in OVERLOAD)
            if hits >= 2 and n_words > 25:
                issues.append(("CHECK", where, "two or more of yet / whereas / because / ', which' in one sentence (3.3)", s))
            shared = ngrams(s) & bank
            if shared:
                issues.append(("CHECK", where, f"shares a six-word run with an exemplar ('{sorted(shared)[0]}'); rewrite it if it was copied", s))
            low = s.lower()
            for c in PARA_CONNECTORS:
                if re.search(r"(?<!\w)" + re.escape(c) + r"(?!\w)", low):
                    conn_seen.setdefault(c, []).append(i)
            w = re.findall(r"[A-Za-z]+", s)
            firsts.append(w[0].lower() if w else "")
        if kind != "captions":
            for c, where_list in conn_seen.items():
                if len(where_list) > 1:
                    issues.append(("CHECK", tag_p, f"connector '{c}' appears {len(where_list)} times in one paragraph (4.5), in S{', S'.join(map(str, where_list))}", ""))
            run = 1
            for i in range(1, len(firsts)):
                run = run + 1 if firsts[i] and firsts[i] == firsts[i - 1] else 1
                if run == 3:
                    issues.append(("CHECK", tag_p, f"three consecutive sentences open with '{firsts[i].capitalize()}' (4.5), ending at S{i + 1}", ""))
    return issues


def abbreviations(text, where):
    """Abbreviation candidates that the text never defines, or uses before the definition."""
    undefined, late, seen = [], [], set()
    for m in re.finditer(ABBREV, text):
        tok = m.group()
        base = tok[:-1] if tok.endswith("s") and tok[:-1].isupper() else tok
        if base in NOT_ABBREV or base in seen:
            continue
        seen.add(base)
        b = re.escape(base)
        d = re.search(r"\(\s*" + b + r"s?\s*[),;]|\b" + b + r"s?\s*\((?!X\b)[A-Za-z]|,\s*or\s+" + b + r"s?\b", text)
        if d is None:
            undefined.append(base)
        elif m.start() < d.start():
            late.append(base)
    out = []
    if undefined:
        out.append(("CHECK", "", f"abbreviation candidates without a definition in {where}: " + ", ".join(undefined) + " (2.5; names of methods, datasets, and venues need none)", ""))
    if late:
        out.append(("CHECK", "", f"used before its definition in {where}: " + ", ".join(late) + " (2.5)", ""))
    return out


def num(x):
    return f"{x:.0f}" if abs(x - round(x)) < 1e-9 else f"{x:.1f}"


def corpus_info(kind, paras):
    if sm is None or kind not in FRONT:
        return []
    try:
        stats = sm.load_stats()["style"]["abstract" if kind == "abstract" else "intro"]
    except (OSError, KeyError, ValueError):
        return []
    m, sents = sm.metric(paras)
    lines = []
    for key, name in INFO_KEYS:
        d = stats.get(key)
        if d is None:
            continue
        v = m[key]
        fmt = (lambda x: f"{x:.2f}") if ("ratio" in key or key == "connector_per_100w") else num
        val = f"{v:.1f}" if key == "sent_len_mean" else fmt(v)
        rng = "/".join(f"{d[k]:.1f}" if key == "sent_len_mean" else fmt(d[k]) for k in ("p10", "p50", "p90"))
        outside = "; below the range" if v < d["p10"] else ("; above the range" if v > d["p90"] else "")
        lines.append(("INFO", "", f"{name}: {val}   (award papers p10/p50/p90: {rng}{outside})", ""))
    tails = [show(s) for s in sents if sm.PART.search(s)]
    if tails and m["participle_tail_ratio"] > stats["participle_tail_ratio"]["p90"]:
        for s in tails[:6]:
            lines.append(("INFO", "", "trailing participial clause", s))
    return lines


def load_rules(path):
    extra = {"fix": [], "check": []}
    if path:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        for level in ("fix", "check"):
            for pat, msg in data.get(level, {}).items():
                re.compile(pat)
                extra[level].append((pat, msg + " (project rule)", "all"))
    return extra


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--sections", default=",".join(DEFAULT_SECTIONS),
                    help="comma list of title, abstract, introduction, method, experiments, captions, related, conclusion, other; or 'all'")
    ap.add_argument("--rules", help="JSON file with project patterns")
    ap.add_argument("--max-words", type=int, default=40,
                    help="length signal for Abstract and Introduction sentences; other sections use this value plus 10")
    ap.add_argument("--as", dest="as_kind", default="introduction", help="section kind of a file without \\section or headings")
    ap.add_argument("--no-corpus", action="store_true", help="skip the INFO lines")
    a = ap.parse_args()
    wanted = None if a.sections == "all" else {x.strip() for x in a.sections.split(",")}
    extra, bank = load_rules(a.rules), bank_ngrams()
    if not bank:
        print("Exemplar overlap check skipped. See NOTICE.md for BESTPAPER_EXEMPLARS.", file=sys.stderr)
    n_fix = n_check = n_sections = 0
    for f in a.files:
        path, skipped = Path(f), []
        secs = tex_sections(path, a.as_kind, skipped) if f.endswith(".tex") else md_sections(path, a.as_kind)
        print(f"== {f}")
        found = set()
        for kind, title, paras, n_labels in secs:
            if (wanted is not None and kind not in wanted) or not paras:
                continue
            found.add(kind)
            n_sections += 1
            words = sum(len(p.split()) for p in paras)
            n_prose = sum(not p.startswith("•") for p in paras)
            size = f"{n_prose} paragraphs" + ("" if kind in FRONT and sm is not None and not a.no_corpus else f", about {words} words")
            issues = check_section(kind, paras, n_labels, bank, extra, a.max_words)
            if not a.no_corpus:
                issues += corpus_info(kind, paras)
            print(f"\n[{kind}] {title}: {size}")
            if not issues:
                print("  no findings")
            order = {"FIX": 0, "CHECK": 1, "INFO": 2}
            for level, where, msg, s in sorted(issues, key=lambda x: order[x[0]]):
                print(f"  {level:5s} {where + ': ' if where else ''}{msg}")
                if s:
                    print(f"          > {s[:170]}{'…' if len(s) > 170 else ''}")
            n_fix += sum(i[0] == "FIX" for i in issues)
            n_check += sum(i[0] == "CHECK" for i in issues)
        body = " ".join(show(p) for kind, _, paras, _ in secs if kind in ("introduction", "method", "experiments")
                        and (wanted is None or kind in wanted) for p in paras)
        for level, where, msg, s in abbreviations(body, "the body (Introduction, Method, Experiments)") if body else []:
            print(f"\n  {level:5s} {msg}")
            n_check += 1
        others = sorted({k for k, _, p, _ in secs if p} - found)
        if others:
            print(f"\n  not scanned (use --sections): {', '.join(others)}")
        if wanted is not None:
            missing = sorted(wanted - found - {"title", "captions"})
            if missing:
                print(f"  NOT FOUND in this file: {', '.join(missing)}")
        for name in skipped:
            print(f"  NOT READ: \\input{{{name}}} could not be opened; its text was not scanned")
    if n_sections == 0:
        print("\nNo requested section was found, so nothing was checked. Pass the section files, or name the section kind with --as.")
        return 2
    print(f"\n{n_fix} FIX, {n_check} CHECK. INFO lines are descriptive ranges and never targets.")
    return 1 if n_fix else 0


if __name__ == "__main__":
    sys.exit(main())
