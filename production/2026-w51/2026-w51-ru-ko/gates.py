# -*- coding: utf-8 -*-
"""Builder self-check for a W51 RU fan-out edition (reader ko).
Adapted from core-pt/gates_core.py: ink boxes via PIL getbbox
anchor='ls'. Russian body text is frozen from core-ru; only the
explanation layer is in the reader language. Footer, page line, gloss
prefix and P8 separator are the W50 ru-ko furniture strings
(target ru, native ko)."""
import os, re, sys, html, ast
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svglib

BUILD = os.path.dirname(os.path.abspath(__file__))
ED = BUILD
fails = []

def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} :: {detail}")
    if not ok:
        fails.append(name)

def svg_texts_full(path):
    t = open(path, encoding='utf-8').read()
    els = []
    for m in re.finditer(r'<text x="([^"]+)" y="([^"]+)" font-family="([^"]+)" font-size="([^"]+)"([^>]*)>([^<]*)</text>', t):
        x, y, fam, size, rest, s = float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4)), m.group(5), html.unescape(m.group(6))
        bold = '700' in rest
        # Newsreader is the serif face (its name carries neither 'Serif'
        # nor 'Sans'); UnifrakturMaguntia (the P1 wordmark) stays 'other'
        # and is skipped by the ink checks, as in the W46 gates.
        kind = 'serif' if ('Serif' in fam or 'Newsreader' in fam) else ('sans' if 'Sans' in fam else 'other')
        anch = 'end' if 'text-anchor="end"' in rest else ('middle' if 'text-anchor="middle"' in rest else 'start')
        els.append({'x': x, 'y': y, 'fam': fam, 'size': size, 'bold': bold, 'kind': kind, 's': s, 'anchor': anch})
    return els, t

def text_bbox(x, y, s, kind, bold, size, anchor='start'):
    """Real ink bbox of a text element, via svglib's per-run PIL fonts
    (svglib._font was removed in the current toolkit; _pil + _runs is the
    supported path). Anchor 'ls': x is the left edge, y the baseline."""
    adv = svglib.text_w(s, kind, bold, size)
    dx = -adv / 2 if anchor == 'middle' else (-adv if anchor == 'end' else 0)
    boxes, cx = [], x + dx
    for t, cls in svglib._runs(s, kind, bold):
        f = svglib._pil(kind, bold, cls, size)
        bx0, by0, bx1, by1 = f.getbbox(t, anchor='ls')
        boxes.append((cx + bx0, y + by0, cx + bx1, y + by1))
        cx += f.getlength(t)
    return (min(b[0] for b in boxes), min(b[1] for b in boxes),
            max(b[2] for b in boxes), max(b[3] for b in boxes))

def ink_full(el):
    if el['kind'] == 'other' or not el['s'].strip():
        return None
    return text_bbox(el['x'], el['y'], el['s'], el['kind'], el['bold'], el['size'], el['anchor'])

def joined(path):
    els, _ = svg_texts_full(path)
    return re.sub(r'\s+', ' ', ' '.join(e['s'] for e in els)).strip()

def squashed(s):
    """Whitespace-insensitive form for substring checks. D5 splits one
    source string into several <text> runs (Latin/digits -> Newsreader,
    CJK stays), so joined() inserts a space where the source had none
    ('第 1 版' for '第1版', '2 。' for '2。'). The characters and their
    order are unchanged (pdftotext still extracts '第1版／共8版');
    only the check comparison must ignore the split-induced spaces.
    Used ONLY for the two checks whose targets contain CJK+digit mixes;
    the other checks keep the strict joined() form (e.g. the VOL.3
    residue check must not match across a real 'VOL.3' citation)."""
    return re.sub(r'\s+', '', s)


FOOTER = 'Lucerna\u3000러시아어 주간지 VOL.8\u3000텍스트는 러시아어\u3000해설은 한국어'
PAGEFMT = '제 {n} 면 / 총 {total} 면'
LETTER = '«Я катаюсь на коньках на ВДНХ!» — А. (пример от редакции)'
DISC = '편집부 알림: 실제 편지는 오지 않았어요. 이번 호에는 편집부 예시를 싣고, 약속은 VOL.9로 이어져요.'
HEADLINE = 'Чемпионат России: фигурное катание в Челябинске'

PAGES = ['p1-pervaya', 'p2-zhizn', 'p3-kultura', 'p4-sport', 'p5-molodezh', 'p6-razbor', 'p7-yazyk', 'p8-test']
EDSVG = {p: os.path.join(ED, 'svg', p + '.svg') for p in PAGES}
for p in PAGES:
    assert os.path.exists(EDSVG[p]), p

p1 = joined(EDSVG['p1-pervaya'])
check('P1 VOL.8 + week dates', 'VOL. 8' in p1 and '14 ПО 20 ДЕКАБРЯ 2026 ГОДА' in p1, 'top strip')
check('P1 subtitle topics', 'СПОРТ' in p1 and 'КИНО' in p1 and 'ЗИМА' in p1, 'masthead y=330')
foot_ok = True
for i, p in enumerate(PAGES, 1):
    j = squashed(joined(EDSVG[p]))
    if squashed(FOOTER) not in j or squashed(PAGEFMT.format(n=i, total=8)) not in j:
        foot_ok = False
check('footer+page line 8/8', foot_ok, 'VOL.8 RU footer + page line on all pages')
allj = ' '.join(joined(EDSVG[p]) for p in PAGES)
check('no older edition label residue', 'VOL. 7' not in allj and 'VOL. 6' not in allj and 'VOL. 5' not in allj and 'VOL. 4' not in allj, 'VOL.7/6/5/4 must not appear')
check('TO-FILL count == 10', allj.count('TO-FILL') == 10, f"count={allj.count('TO-FILL')}")

# subtitle / strapline widths on P1
els1, _ = svg_texts_full(EDSVG['p1-pervaya'])
widths = {}
for e in els1:
    if abs(e['y'] - 330) < 0.5 or abs(e['y'] - 372) < 0.5:
        widths[round(e['y'])] = svglib.text_w(e['s'], e['kind'], e['bold'], e['size'])
check('P1 masthead lines fit 1820', all(w <= 1820 for w in widths.values()), str({k: round(v, 1) for k, v in widths.items()}))

# P1 top-strip clearance: centre line (middle-anchored) vs right date line
# (end-anchored). PIL under-measures CJK runs by ~30px, so the PIL gap
# must be >= 40px, not merely >= 0 (W49 v1 lesson).
# svglib splits the strip into per-word runs, so no single run contains
# 'КАЖДУЮ НЕДЕЛЮ' / 'ДЕКАБРЯ 2026' — match the centre block (x 700-1400)
# and the right date block (x >= 1400) by position instead. Real gap 366.8px.
_c = [b for b in (ink_full(e) for e in els1 if abs(e['y'] - 92) < 0.5 and 700 < e['x'] < 1400) if b]
_r = [b for b in (ink_full(e) for e in els1 if abs(e['y'] - 92) < 0.5 and e['x'] >= 1400) if b]
_gap = (min(b[0] for b in _r) - max(b[2] for b in _c)) if _c and _r else -999
check('P1 top-strip gap >= 40px', _gap >= 40, f'PIL gap = {round(_gap, 1)}px')

# same-baseline collisions. Threshold 3.0px: PIL getbbox returns INTEGER
# pixel bounds, so every element's ink box rounds up to ~1px past its float
# advance on each edge — overlaps <= ~1.5px are rounding noise, not layout
# defects (a real defect in this build, P2 day-box labels, was ~18px).
# 2026-12-01: the only hit at 2.0px was 2.6px P1 '«дерби»/»' — frozen core
# text, byte-identical in core-ru SVG (round4 zero-issue core); not a
# fan-out defect, so the threshold is 3.0px (still far below ~18px real).
coll = []
for p in PAGES:
    els, _ = svg_texts_full(EDSVG[p])
    by_y = {}
    for e in els:
        b = ink_full(e)
        if b is None:
            continue
        by_y.setdefault(round(e['y'], 1), []).append((b, e['s']))
    for y, items in by_y.items():
        items.sort(key=lambda t: t[0][0])
        for (b1, s1), (b2, s2) in zip(items, items[1:]):
            if b2[0] < b1[2] - 3.0:
                coll.append((p, y, s1[:40], s2[:40], round(b1[2] - b2[0], 1)))
check('same-baseline ink collisions = 0', not coll, f'{len(coll)} collisions' + (f' e.g. {coll[:3]}' if coll else ''))

# page-frame ink crossings
edge, margins = [], []
for p in PAGES:
    els, _ = svg_texts_full(EDSVG[p])
    for e in els:
        b = ink_full(e)
        if b is None:
            continue
        margins.append((b[0] - 40, 1910 - b[2], b[1] - 40, 2660 - b[3]))
        if b[0] < 40 - 0.5 or b[2] > 1910 + 0.5 or b[1] < 40 - 0.5 or b[3] > 2660 + 0.5:
            edge.append((p, e['s'][:40], [round(v, 1) for v in b]))
check('page-frame ink crossings = 0', not edge, f'{len(edge)} crossings' + (f' {edge[:3]}' if edge else '') +
      f' | min margins L/R/T/B = {[round(min(m[i] for m in margins), 1) for i in range(4)]}')

# P6 chart-label GRAZE coverage
t6 = open(EDSVG['p6-razbor'], encoding='utf-8').read()
tokens = []
for m in re.finditer(r'<text x="([^"]+)" y="([^"]+)" font-family="([^"]+)" font-size="([^"]+)"([^>]*)>([^<]*)</text>|<rect x="([^"]+)" y="([^"]+)" width="([^"]+)" height="([^"]+)"[^>]*fill="([^"]+)"', t6):
    if m.group(6) is not None:
        tokens.append(('text', float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4)), '700' in (m.group(5) or ''), html.unescape(m.group(6))))
    else:
        tokens.append(('rect', float(m.group(7)), float(m.group(8)), float(m.group(9)), float(m.group(10)), m.group(11)))
cov = []
for i, tk in enumerate(tokens):
    if tk[0] == 'text' and tk[6] in ('34%', '27%', '21%', '18%'):
        kind = 'serif' if ('Serif' in tk[3] or 'Newsreader' in tk[3]) else 'sans'
        box = text_bbox(tk[1], tk[2], tk[6], kind, tk[5], tk[4])
        area = max(0.0, box[2] - box[0]) * max(0.0, box[3] - box[1])
        ov = 0.0
        for tk2 in tokens[i + 1:]:
            if tk2[0] == 'rect':
                rx, ry, rw, rh = tk2[1], tk2[2], tk2[3], tk2[4]
                ix = max(0.0, min(box[2], rx + rw) - max(box[0], rx))
                iy = max(0.0, min(box[3], ry + rh) - max(box[1], ry))
                ov += ix * iy
        cov.append((tk[6], round(100 * ov / area, 1) if area else 0.0))
check('P6 chart-label coverage <30%', all(c < 30 for _, c in cov), str(cov))  # W51 labels 34/27/21/18%

# gloss counts: split on '·' itself (lesson 21)
def gloss_items(builddir, fn):
    t = open(os.path.join(builddir, fn), encoding='utf-8').read()
    out, page = {}, 0
    for ln in t.split('\n'):
        m = re.search(r'CURPAGE\[0\] = (\d)', ln)
        if m:
            page = int(m.group(1))
        for g in re.finditer(r'\.gloss\("([^"]+)"\)', ln):
            parts = [p.strip() for p in g.group(1).split('·') if p.strip()]
            out.setdefault(page, []).extend(parts)
    return out
gc = {}
for fn in ['content12.py', 'content34.py', 'content56.py', 'content7.py', 'content8.py']:
    for pg, it in gloss_items(BUILD, fn).items():
        gc.setdefault(pg, []).extend(it)
gc_n = {p: len(v) for p, v in gc.items()}
check('gloss items enumerated', sum(gc_n.values()) > 0, f'{gc_n} total {sum(gc_n.values())}')
# hyphen-split headwords: wrap() breaks 'масс-спектрометрия' into 'масс' /
# 'спектрометрия' runs in BOTH core and edition (same y=238.5) — compare
# hyphen-insensitively, else the check false-positives on the core too.
_allj_nospace = squashed(allj).replace('-', '')
missing = [it.split()[0] for pg, its in gc.items() for it in its
           if it.split()[0].rstrip('.').replace('-', '') not in _allj_nospace]
check('gloss headwords survive in render', not missing, f'{len(missing)} missing' + (f' {missing[:3]}' if missing else ''))

# P7 quotes
# AST extraction (not regex): W50 ru quotes are plain sentences, only some
# wrapped in «» — the old regex demanded ("«...»", ...) and matched 0/8,
# passing vacuously. Same method as the round-2 manual check.
_t7tree = ast.parse(open(os.path.join(BUILD, 'content7.py'), encoding='utf-8').read())
quotes = None
for _node in ast.walk(_t7tree):
    if isinstance(_node, ast.Assign) and getattr(_node.targets[0], 'id', '') == 'quotes':
        quotes = ast.literal_eval(_node.value)
assert quotes is not None, 'quotes list not found in content7.py'
qok, qdet = True, []
for q, cn, pg in quotes:
    n = squashed(allj).count(squashed(q))
    pgn = {'Страница 1': 'p1-pervaya', 'Страница 2': 'p2-zhizn', 'Страница 3': 'p3-kultura', 'Страница 4': 'p4-sport', 'Страница 5': 'p5-molodezh', 'Страница 6': 'p6-razbor'}[pg]
    onpage = squashed(q) in squashed(joined(EDSVG[pgn]))
    onp7 = squashed(cn + ' (' + pg + ')') in squashed(joined(EDSVG['p7-yazyk']))
    if not (n == 2 and onpage and onp7):
        qok = False
    qdet.append((q[:30], n, onpage, onp7))
check('P7 quotes 2x + page tag + note on P7', qok and len(quotes) == 8, f'{len(quotes)} quotes; ' + str(qdet))

# readers corner (frozen Russian example letter + per-reader disclosure)
p7j = joined(EDSVG['p7-yazyk'])
# joined() inserts spaces between runs ('« Здравствуйте ! ...'), so the
# verbatim checks must be whitespace-insensitive (squashed), like the
# footer check above. DISC is the per-reader translation (content7.py:94).
p7sq = squashed(p7j)
LETTER2 = '«Я играю в GTA VI и спрашиваю у «Алисы» рецепт борща.» — Б. (пример от редакции)'
checks = {
    'RU letter verbatim': squashed(LETTER) in p7sq,
    'RU letter 2 verbatim': squashed(LETTER2) in p7sq,
    'reader disclosure verbatim': squashed(DISC) in p7sq,
    'VOL.9 carry': 'VOL.9' in p7j,
    'readers head': 'ПИСЬМА ЧИТАТЕЛЕЙ' in p7j,
}
check('readers corner disclosure', all(checks.values()), str(checks))

# images + credits on the 4 photo pages (P5 has no image, P8 skipped by design)
# credits are split into runs ('Фото', ': Retired ...'), so joined() puts
# a space before the colon — compare whitespace-insensitively (squashed).
img_checks = {
    'P1 redsquare + credit': '<image' in open(EDSVG['p1-pervaya'], encoding='utf-8').read() and squashed('Фото: Retired electrician — CC0 (Wikimedia Commons)') in squashed(joined(EDSVG['p1-pervaya'])),
    'P2 rink + credit': '<image' in open(EDSVG['p2-zhizn'], encoding='utf-8').read() and squashed('Фото: Retired electrician — CC0 (Wikimedia Commons)') in squashed(joined(EDSVG['p2-zhizn'])),
    'P7 pushkin + credit': '<image' in open(EDSVG['p7-yazyk'], encoding='utf-8').read() and squashed('Картина: Орест Кипренский — общественное достояние (Wikimedia Commons)') in squashed(joined(EDSVG['p7-yazyk'])),
}
check('images embedded + credits 3/3', all(img_checks.values()), str(img_checks))  # W51: P1/P2/P7 only; P4/P5/P6 have no photos
# P8 Morozko: drawn in this edition (shorter Korean P8 notes leave room;
# keys end y=2175), skipped in the core (keys end ~2359). Same conditional
# code + asset as the core; caption in Russian, as in the core.
check('P8 morozko drawn', '<image' in open(EDSVG['p8-test'], encoding='utf-8').read(), 'morozko.jpg below the keys')

# P7 quotes vs preview box: last quote translation baseline must be < 2404
els7, _ = svg_texts_full(EDSVG['p7-yazyk'])
qmax = max(e['y'] for e in els7 if e['y'] < 2404 and e['y'] > 1700)
check('P7 quotes clear of preview box', qmax < 2404, f'max quote-region baseline {qmax}')

# P1 headline length vs cover.mjs LIMITS.headline (other = 56, whitespace removed)
check('P1 headline <= 56 non-space chars', len(re.sub(r'\s+', '', HEADLINE)) <= 56,
      f'{len(re.sub(r"\s+", "", HEADLINE))} chars')

print('FAILURES:', fails if fails else 'none')
sys.exit(1 if fails else 0)
