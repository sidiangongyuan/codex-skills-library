"""A handout PDF with the last step of each page, to send before or after the talk.

usage: python3 handout.py talk.pptx out/talk.pdf out/handout.pdf
The step slides of one page carry the same notes and the same title (deck.js page()
writes both to each step), so consecutive slides that share notes and title are one
page, and the handout keeps the last slide of each run. Slides without notes are
kept as they are. Needs pdfseparate and pdfunite (poppler-utils).
"""
import html
import os
import re
import subprocess
import sys
import tempfile
import zipfile

if len(sys.argv) != 4:
    raise SystemExit(__doc__)
pptx, pdf, out = sys.argv[1:4]


def notes_text(xml):
    """Text of the notes body placeholder (the slide-number field is left out)."""
    found = []
    for sp in re.findall(r'<p:sp>.*?</p:sp>', xml, flags=re.S):
        if re.search(r'<p:ph\b[^>]*type="body"', sp):
            found.append(''.join(html.unescape(t) for t in re.findall(r'<a:t>([^<]*)</a:t>', sp)))
    return '\n'.join(found)


z = zipfile.ZipFile(pptx)
slides = sorted((n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml', n)),
                key=lambda n: int(re.search(r'(\d+)\.xml$', n).group(1)))
notes = []
titles = []
for n in slides:
    first = re.search(r'<a:t>([^<]*)</a:t>', z.read(n).decode())
    titles.append(html.unescape(first.group(1)) if first else '')
    rel = z.read(n.replace('slides/slide', 'slides/_rels/slide') + '.rels').decode()
    m = re.search(r'Target="\.\./notesSlides/(notesSlide\d+\.xml)"', rel)
    notes.append(notes_text(z.read('ppt/notesSlides/' + m.group(1)).decode()).strip() if m else '')

info = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True, check=True).stdout
pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
if pages != len(notes):
    raise SystemExit(f'{pdf} has {pages} pages, {pptx} has {len(notes)} slides: render the deck again')

keep = [k for k in range(len(notes))
        if k == len(notes) - 1 or not notes[k] or (notes[k], titles[k]) != (notes[k + 1], titles[k + 1])]
tmp = tempfile.mkdtemp()
subprocess.run(['pdfseparate', pdf, os.path.join(tmp, 'p-%d.pdf')], check=True)
subprocess.run(['pdfunite'] + [os.path.join(tmp, f'p-{k + 1}.pdf') for k in keep] + [out], check=True)
print(out, f'{len(keep)} pages from {len(notes)} slides')
