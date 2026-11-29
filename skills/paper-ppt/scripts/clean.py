"""Clean a pptx written by pptxgenjs and check its structure.

usage: python3 clean.py raw.pptx talk.pptx [--latin Calibri] [--ea DengXian]

1. pptxgenjs repeats <a:pPr> before every run of a paragraph that mixes formats.
   The schema allows one, as the first child, and the repeats carry buNone, which
   removes the bullet in some viewers. Keep the first and drop the rest.
2. pptxgenjs writes one face for Latin, East Asian and complex scripts. Set the
   East Asian face of every run that uses the Latin face (default: Calibri for
   Latin, DengXian for Chinese, the pairing Office uses).
3. Check: every XML part parses, one leading pPr per paragraph, no animation
   markup (reveals are separate slides), notes on every slide. Exit 1 on failure.
"""
import argparse
import re
import sys
import zipfile
import xml.dom.minidom

ap = argparse.ArgumentParser()
ap.add_argument('src')
ap.add_argument('dst')
ap.add_argument('--latin', default='Calibri')
ap.add_argument('--ea', default='DengXian')
a = ap.parse_args()

PPR = re.compile(r'<a:pPr\b[^>]*?/>|<a:pPr\b[^>]*>.*?</a:pPr>', re.S)


def one_ppr(match):
    p = match.group(0)
    first = PPR.search(p)
    if not first:
        return p
    return p[:first.end()] + PPR.sub('', p[first.end():])


fixed = 0
zin = zipfile.ZipFile(a.src)
zout = zipfile.ZipFile(a.dst, 'w', zipfile.ZIP_DEFLATED)
for item in zin.infolist():
    data = zin.read(item.filename)
    if re.fullmatch(r'ppt/(slides|notesSlides)/\w+\.xml', item.filename):
        x0 = data.decode('utf-8')
        x1 = re.sub(r'<a:p>.*?</a:p>', one_ppr, x0, flags=re.S)
        x1 = x1.replace(f'<a:ea typeface="{a.latin}"', f'<a:ea typeface="{a.ea}"')
        fixed += x0 != x1
        data = x1.encode('utf-8')
    zout.writestr(item, data)
zout.close()

z = zipfile.ZipFile(a.dst)
for n in z.namelist():
    if n.endswith('.xml') or n.endswith('.rels'):
        xml.dom.minidom.parseString(z.read(n))
slides = [n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml', n)]
notes = [n for n in z.namelist() if re.fullmatch(r'ppt/notesSlides/notesSlide\d+\.xml', n)]
bad = timing = 0
for n in slides:
    x = z.read(n).decode()
    timing += '<p:timing' in x
    for p in re.findall(r'<a:p>.*?</a:p>', x, flags=re.S):
        k = len(re.findall(r'<a:pPr\b', p))
        bad += k > 1 or (k == 1 and not re.match(r'<a:p>\s*<a:pPr\b', p))
print(f'cleaned {fixed} parts; slides {len(slides)}, notes {len(notes)}, slides with animation markup {timing}, '
      f'malformed paragraphs {bad}, zip test {z.testzip()}')
sys.exit(1 if bad or timing or len(notes) < len(slides) else 0)
