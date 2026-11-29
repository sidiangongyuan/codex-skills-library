"""Spoken time of the speaker notes against the time written on each page.

usage: python3 notes_timing.py talk.pptx [--zh 190] [--en 130] [--slack 1.1] [--quiet]

Reads the notes of every slide. Notes start with a time mark, 【用时 m:ss】 or
[time m:ss]; the step slides of one content page carry the same notes and are
counted once. Slides without a time mark (backup pages) are listed in one line and
left out of the totals. For each content page it prints the written time, the
Chinese characters and English words in the notes, and the time they take to say at
ZH characters and EN words per minute (defaults 190 and 130, comfortable for a
mixed audience). In notes that are mostly Chinese a digit counts as a character; in
notes that are mostly English a digit counts as a word (1,443 or 0.29 take about as
long to say as four or three words). Step marks such as （下一步） or
(next) are not counted. Pages whose spoken time exceeds the written time by more
than SLACK are flagged. The last lines compare the totals and give the pace the
written times demand; shorten the notes until the spoken total fits the talk.
--quiet prints only the totals (render.sh uses it).
"""
import argparse
import html
import re
import zipfile

ap = argparse.ArgumentParser()
ap.add_argument('pptx')
ap.add_argument('--zh', type=float, default=190, help='Chinese characters per minute')
ap.add_argument('--en', type=float, default=130, help='English words per minute')
ap.add_argument('--slack', type=float, default=1.1)
ap.add_argument('--quiet', action='store_true')
a = ap.parse_args()

TIME = re.compile(r'【用时\s*(\d+):(\d+)】|\[time\s+(\d+):(\d+)\]', re.I)
MARKS = re.compile(r'【[^】]*】|\[time[^\]]*\]|（[^）]*下一步[^）]*）|\((?:next|next step)[^)]*\)|\[next\]', re.I)


def notes_text(xml):
    """Text of the notes body placeholder (the slide-number field is left out)."""
    out = []
    for sp in re.findall(r'<p:sp>.*?</p:sp>', xml, flags=re.S):
        if re.search(r'<p:ph\b[^>]*type="body"', sp):
            out.append(''.join(html.unescape(t) for t in re.findall(r'<a:t>([^<]*)</a:t>', sp)))
    return '\n'.join(out)


z = zipfile.ZipFile(a.pptx)
slides = sorted((n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml', n)),
                key=lambda n: int(re.search(r'(\d+)\.xml$', n).group(1)))
seen = {}
missing = []
for k, n in enumerate(slides, 1):
    rel = z.read(n.replace('slides/slide', 'slides/_rels/slide') + '.rels').decode()
    m = re.search(r'Target="\.\./notesSlides/(notesSlide\d+\.xml)"', rel)
    t = notes_text(z.read('ppt/notesSlides/' + m.group(1)).decode()) if m else ''
    m = TIME.search(t)
    if not m:
        missing.append(k)
        continue
    g = [v for v in m.groups() if v is not None]
    seen.setdefault(t[m.start():], int(g[0]) * 60 + int(g[1]))


def mmss(s):
    s = round(s)
    return f'{s // 60}:{s % 60:02d}'


def spans(ks):
    out, start = [], None
    for i, k in enumerate(ks):
        if start is None:
            start = k
        if i == len(ks) - 1 or ks[i + 1] != k + 1:
            out.append(str(start) if start == k else f'{start}-{k}')
            start = None
    return ', '.join(out)


tw = ts = tz = te = 0
lines = []
for i, (k, sec) in enumerate(seen.items(), 1):
    body = MARKS.sub('', k)
    zh = len(re.findall(r'[㐀-鿿]', body))
    en = len(re.findall(r"[A-Za-z][A-Za-z'-]*", body))
    digits = len(re.findall(r'[0-9]', body))
    if zh >= en:
        zh += digits
    else:
        en += digits
    spoken = zh / a.zh * 60 + en / a.en * 60
    flag = '  <- long' if spoken > a.slack * sec else ''
    lines.append(f'{i:2d}  written {mmss(sec)}  spoken {mmss(spoken)}  {zh:4d} zh  {en:3d} en  {body.strip()[:20]}{flag}')
    tw, ts, tz, te = tw + sec, ts + spoken, tz + zh, te + en
if not a.quiet:
    print('\n'.join(lines))
if missing:
    print(f'slides without a time mark (backup pages, not counted): {spans(missing)}')
print(f'total written {mmss(tw)}, spoken {mmss(ts)} at {a.zh:.0f} characters and {a.en:.0f} words per minute '
      f'({tz} Chinese characters, {te} English words, {len(seen)} content pages)')
if tz >= te:
    need = tz / max(tw - te / a.en * 60, 1) * 60
    print(f'the written times need {need:.0f} Chinese characters per minute')
else:
    need = te / max(tw - tz / a.zh * 60, 1) * 60
    print(f'the written times need {need:.0f} English words per minute')
