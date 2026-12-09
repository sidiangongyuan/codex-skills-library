"""post.py: turn the pptxgenjs output of figlib.js into the delivered pptx (needs lxml).

usage: python post.py raw.pptx out.pptx

1. Shapes named "G<n>:<name>" that follow each other in the drawing order (figlib's f.group) become one PowerPoint
   group named <name> (a glyph, a label with its scripts, a plot, a key entry), so they move as one object.
2. Shapes whose name ends in "[rnd]" get round caps and joins (e.g. a thick band under a path).
3. Every text box keeps zero insets and no autofit (pptxgenjs writes them; counted here, should print 0).
"""
import re, sys, zipfile
from lxml import etree

NS = {'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
P = '{%s}' % NS['p']; A = '{%s}' % NS['a']
src, dst = sys.argv[1], sys.argv[2]


def name_of(el):
    c = el.find('.//p:cNvPr', NS)
    return c, (c.get('name') if c is not None else '')


def bbox(el):
    x = el.find('./p:spPr/a:xfrm', NS)
    off, ext = x.find('a:off', NS), x.find('a:ext', NS)
    X, Y, W, H = int(off.get('x')), int(off.get('y')), int(ext.get('cx')), int(ext.get('cy'))
    return X, Y, X + W, Y + H


def fix_slide(xml, next_id):
    root = etree.fromstring(xml)
    tree = root.find('.//p:cSld/p:spTree', NS)
    kids = list(tree)
    groups, run, key = [], [], None
    for el in kids:
        c, n = name_of(el)
        m = re.match(r'G(\d+):(.*)', n or '')
        k = m.group(1) if m else None
        if k and k == key:
            run.append(el)
        else:
            if run: groups.append(run)
            run, key = ([el], k) if k else ([], None)
    if run: groups.append(run)
    ng = 0
    for g in groups:
        c0, n0 = name_of(g[0])
        gname = re.match(r'G\d+:(.*)', n0).group(1)
        for el in g:
            c, n = name_of(el)
            c.set('name', gname)
        if len(g) == 1:
            continue
        bbs = [bbox(el) for el in g]
        x0, y0 = min(b[0] for b in bbs), min(b[1] for b in bbs)
        x1, y1 = max(b[2] for b in bbs), max(b[3] for b in bbs)
        grp = etree.Element(P + 'grpSp')
        nv = etree.SubElement(grp, P + 'nvGrpSpPr')
        cn = etree.SubElement(nv, P + 'cNvPr'); cn.set('id', str(next_id)); cn.set('name', gname); next_id += 1
        etree.SubElement(nv, P + 'cNvGrpSpPr'); etree.SubElement(nv, P + 'nvPr')
        gp = etree.SubElement(grp, P + 'grpSpPr')
        xf = etree.SubElement(gp, A + 'xfrm')
        for tag, a, b in (('off', 'x', 'y'), ('ext', 'cx', 'cy'), ('chOff', 'x', 'y'), ('chExt', 'cx', 'cy')):
            e = etree.SubElement(xf, A + tag)
            if tag in ('off', 'chOff'): e.set(a, str(x0)); e.set(b, str(y0))
            else: e.set(a, str(x1 - x0)); e.set(b, str(y1 - y0))
        idx = list(tree).index(g[0])
        for el in g:
            tree.remove(el); grp.append(el)
        tree.insert(idx, grp)
        ng += 1
    caps = 0
    for el in root.iter(P + 'sp'):
        c, n = name_of(el)
        if n and n.endswith('[rnd]'):
            ln = el.find('./p:spPr/a:ln', NS)
            ln.set('cap', 'rnd')
            if ln.find('a:round', NS) is None:
                etree.SubElement(ln, A + 'round')
            c.set('name', n[:-5].strip())
            caps += 1
    bad = [b for b in root.iter(A + 'bodyPr') if b.get('lIns') not in (None, '0') or b.find('a:normAutofit', NS) is not None or b.find('a:spAutoFit', NS) is not None]
    return etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True), next_id, ng, caps, len(bad)


zi = zipfile.ZipFile(src); zo = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
nid = 100000
for it in zi.infolist():
    d = zi.read(it.filename)
    if re.fullmatch(r'ppt/slides/slide\d+\.xml', it.filename):
        d, nid, ng, caps, bad = fix_slide(d, nid)
        print(f'{it.filename}: {ng} groups, {caps} round caps, {bad} text boxes with insets or autofit')
    zo.writestr(it, d)
zo.close()
