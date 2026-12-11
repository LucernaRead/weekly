# -*- coding: utf-8 -*-
"""V4 broadsheet library: 1950x2700, 4 columns, exercise registry + flow layout.
SOP §1.1 visual spec (2026-11-06): newsprint #fbfaf6, cloth green bands,
olive rules, no gold / brick / near-black, no double frame. Geometry from
the restyled DE core (MX 88 = 66pt, CW 422.5, CONTENT_BOTTOM 2560).
Fonts via svglib: CJK target text in Noto Serif/Sans CJK SC, Latin
explanation layer in Newsreader (per-character font assignment)."""
import sys, os, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svglib import *

PW, PH = 1950, 2700
MX = 88                       # left/right margin (SOP 1.1: 66pt)
CW = 422.5                    # column width (1774 - 3*28) / 4
GUT = 28
COLX = [MX + i * (CW + GUT) for i in range(4)]      # 88, 538.5, 989, 1439.5
RIGHT = MX + 4 * CW + 3 * GUT                       # 1862
CONTENT_BOTTOM = 2560         # nothing below this except footer
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

LV_COLOR = {"A2": "#5c6e30", "B1": "#46581f", "B2": "#37402f"}

# ---------------- exercise registry (keys on P8 are generated from this) ----------------
REG = []
CURPAGE = [0]

def reg_ex(level, typ, key, note=""):
    REG.append({"n": len(REG) + 1, "page": CURPAGE[0], "level": level,
                "type": typ, "key": key, "note": note})
    return len(REG)

# ---------------- Method C layer tagging (2026-12-11, zh-cn-ko proof) ----------------
# In-band layer markers (U+E000 reader / U+E001 core) through svglib._runs /
# _char_font: core Simplified Chinese stays on the SC face (TTC index 2,
# _IDX UNCHANGED — unlike zh-tw-ja, this edition's core face does not
# move); reader Korean goes to the KO face (TTC index 1). Segmentation
# mirrors census.py v2 exactly (CENSUS.md); KR_FORM (empty — Hangul is
# the only reader signal) and SC_TERMS are frozen from census.json —
# they are edition-specific, regenerate per edition, do NOT copy to
# another edition. Public names (seg_title / seg_gloss / seg_note /
# seg_key / seg_prose / mark_reader) so `from bslib4 import *` brings
# them into the content files' scope. Markers are inserted at layer
# switches only (_join_marked); a string with no switch carries no
# markers and renders exactly as before. seg_gloss handles the
# " · " pair glosses (Flow.gloss, "참고｜" paras in Flow.box).
from svglib import LAYER_READER, LAYER_CORE
import re as _re

KR_FORM = frozenset('')
SC_TERMS = frozenset(['(开放题，范文如下)', '一人公司', '三餐四季', '不是', '不烧心', '中式DNA觉醒', '仪礼', '先看出发，再看过弯', '先看数字，再看说法', '先考这一轮', '冰雕', '准考证', '初试', '北京', '北控', '去之前，先看公告', '友好型', '哈尔滨', '复试', '外国语', '大结果', '夯爆了', '峰值', '开园', '开板', '德比', '快照', '总决赛', '手搓', '手机', '报名', '报名人数', '报录比', '文具', '新大众', '曲线第一次拐了头', '江苏', '流行语', '海口', '滑梯', '焦点战', '申遗', '秒没', '管理类', '组配', '而是', '艺人', '词元', '词元登顶', '说法', '贺岁档', '赛道', '雪橇', '非遗', '预售', '预售破亿'])
# KO_TITLE_CHARS: KR-form codepoints that never occur in SC text here.
# (v1: empty — no Han-only Korean title piece needs a char set; the one
# Han-only Korean title piece, '✓ = 작문 과제', is handled by the
# " = " legend rule in seg_title, not by a char set: its chars 作/文/课/题
# all occur in SC text too, so no char can distinguish them.)
KO_TITLE_CHARS = frozenset('')
# T2_NO_FIRE_2ND: no SC + SC 2-piece title exists in this edition (the
# box title is '연습 예시　练习例子', KO + SC). Kept empty so the audit
# can add one if an SC + SC title turns up.
T2_NO_FIRE_2ND = frozenset([])

def _han(ch):
    return ("\u4e00" <= ch <= "\u9fff" or "\u3400" <= ch <= "\u4dbf"
            or "\U00020000" <= ch <= "\U0002a6df" or "\uf900" <= ch <= "\ufaff")

def _hangul(ch):
    return ("\uac00" <= ch <= "\ud7a3" or "\u1100" <= ch <= "\u11ff"
            or "\u3130" <= ch <= "\u318f")

def _has_hangul(s):
    return any(_hangul(c) for c in s)

def _join_marked(segs, start="core"):
    """Join (layer, text) segments, emitting a marker only at a layer
    switch. Empty segments are skipped. start is the layer in force
    before the first segment (default core = no leading marker)."""
    out, cur = [], start
    for layer, t in segs:
        if not t:
            continue
        if layer != cur:
            out.append(LAYER_READER if layer == "reader" else LAYER_CORE)
            cur = layer
        out.append(t)
    return "".join(out)

def mark_reader(s):
    """Tag a whole string as reader-layer (e.g. a KO instruction line)."""
    return (LAYER_READER + s) if s else s

def _is_sc_word(s):
    if _has_hangul(s):
        return False                       # KO word, not SC
    if _re.fullmatch(r"[A-H][12]?", s):
        return False                       # level codes
    if _re.fullmatch(r"第\d+面", s):
        return False                       # page markers
    if _re.fullmatch(r"第\d+版", s):
        return False                       # page markers (SC)
    if _re.fullmatch(r"제\d+면", s):
        return False                       # page markers (KO)
    if _re.fullmatch(r"[A-Za-z0-9.\- /〜–—]+", s):
        return False                       # Latin/digits
    if _re.search(r"[A-Za-z]", s):
        return False                       # mixed proper noun
    return True

def seg_title(s):
    # Split on U+3000, " — " and "——"; the separator after each piece
    # except the last stays attached to that piece (portable fix from
    # ja-zh-cn). A piece containing a sentence terminator is split into
    # sentences (quote-aware) and each sentence is classified by Hangul OR
    # a KO-form char (KO_TITLE_CHARS). T2 (2nd piece READER when the 1st
    # is an SC word) only applies to pieces without a terminator. " = "
    # legend rule: a Han-only piece containing " = " is Korean discourse
    # (the "✓ = X" legend defines X in the reader language) when another
    # piece of the same string has Hangul — the only such string is the
    # P8 keys header '모든 설명은 한국어　✓ = 작문 과제'. Pieces
    # marked ((N쪽)) skip the sentence split: their quoted sentence may
    # be Han-only yet is KO discourse — the marker, not the sentence,
    # identifies the line (no ((N쪽)) line exists in this edition; kept
    # for parity with the proven implementation).
    parts = _re.split(r"(\u3000| \u2014 |\u2014\u2014)", s)
    pieces, seps = [], []
    for i, p in enumerate(parts):
        if i % 2 == 0:
            pieces.append(p)
        else:
            seps.append(p)
    out = []
    for i, seg in enumerate(pieces):
        sep = seps[i] if i < len(seps) else ""
        if (any(c in "。！？" for c in seg)
                and not _re.search(r"\(\(\d+쪽\)\)", seg)):
            sents = _sentences(seg)
            for j, sent in enumerate(sents):
                layer = ("reader" if (_has_hangul(sent) or
                                      any(c in KO_TITLE_CHARS for c in sent))
                         else "core")
                if j == len(sents) - 1:
                    sent = sent + sep
                out.append((layer, sent))
        else:
            if _has_hangul(seg) or any(c in KO_TITLE_CHARS for c in seg):
                layer = "reader"
            elif (" = " in seg and not _has_hangul(seg)
                    and any(_has_hangul(q) for q in pieces)):
                layer = "reader"
            elif (i == 1 and len(pieces) == 2 and _is_sc_word(pieces[0])
                    and seg not in T2_NO_FIRE_2ND):
                layer = "reader"
            else:
                layer = "core"
            out.append((layer, seg + sep))
    return _join_marked(out)

def seg_gloss(s):
    # "pinyin SCword — KOgloss" pairs separated by " · ". The " · " after
    # each pair except the last stays attached to that pair's gloss.
    # Takes the FULL "참고｜..." string: the "참고｜" prefix is reader.
    # A pair with no " — " has no gloss and goes whole CORE (none in
    # this edition — GLOSS_BAD is empty in the census).
    _prefix = "\ucc38\uace0\uff5c"
    assert s.startswith(_prefix), "seg_gloss called without 참고｜ prefix"
    out = [("reader", _prefix)]
    pairs = s[len(_prefix):].split(" \u00b7 ")
    for j, pair in enumerate(pairs):
        sep = " \u00b7 " if j < len(pairs) - 1 else ""
        if " \u2014 " in pair:
            head, gloss = pair.split(" \u2014 ", 1)
            out.append(("core", head + " \u2014 "))
            out.append(("reader", gloss + sep))
        else:
            out.append(("core", pair + sep))
    return _join_marked(out)

def _seg_quotes(s, base):
    """Split 「...」 spans out as ("quote", span); resolved by the caller:
    a Hangul span is a Korean phrase (reader), a Han-only span a quoted
    SC term (core)."""
    out, buf, i = [], "", 0
    while i < len(s):
        if s[i] == "\u300c":
            j = s.find("\u300d", i)
            if j == -1:
                buf += s[i]; i += 1; continue
            if buf:
                out.append((base, buf)); buf = ""
            out.append(("quote", s[i:j + 1]))
            i = j + 1
        else:
            buf += s[i]; i += 1
    if buf:
        out.append((base, buf))
    return out

def _seg_note_list(s):
    # Notes are Korean by construction in this edition (every note is a
    # Korean explanation/translation of the key); " = " match notes split
    # left CORE (the SC term) / right READER (21 such notes — the
    # vocabulary-pairing notes, e.g. "开园 = 공원이 문을 연다, b");
    # 「」 spans split out and resolved inline (Hangul -> reader,
    # Han-only -> core), matching the census pending resolutions.
    def _resolve(segs):
        out = []
        for layer, t in segs:
            if layer == "quote":
                probe = t[1:-1]
                out.append(("reader" if _has_hangul(probe) else "core", t))
            else:
                out.append((layer, t))
        return out
    if " = " in s:
        left, right = s.split(" = ", 1)
        return [("core", left + " = ")] + _resolve(_seg_quotes(right, "reader"))
    return _resolve(_seg_quotes(s, "reader"))

def seg_note(s):
    return _join_marked(_seg_note_list(s))

def seg_key(txt, typ=None):
    # " ✓ " MUST be checked before " — ": the writing line's note contains
    # " — ". Keys are SC in this edition (no 翻译 exercises); notes are KO.
    if " \u2713 " in txt:
        head, note = txt.split(" \u2713 ", 1)
        return _join_marked([("core", head + " \u2713 ")] + _seg_note_list(note))
    if " \u2014 " in txt:
        head, note = txt.split(" \u2014 ", 1)
        m = _re.match(r"^(\d+)\. (.*)$", head)
        n, key = m.group(1), m.group(2)
        return _join_marked([("core", n + ". "), ("core", key), ("core", " \u2014 ")] + _seg_note_list(note))
    return txt

def _han_runs(s):
    """Split s into alternating (is_han_run, text) pieces."""
    out, buf, is_han = [], "", None
    for ch in s:
        h = _han(ch)
        if is_han is None:
            is_han, buf = h, ch
        elif h == is_han:
            buf += ch
        else:
            out.append((is_han, buf)); is_han, buf = h, ch
    if buf:
        out.append((is_han, buf))
    return out

def _sentences(chunk):
    """Split chunk into sentences on 。！？ — but NOT on a terminator
    inside 「」 or （） (a sentence-final 。 often sits inside the
    closing quote — splitting there breaks the quote span, so
    _seg_quotes can never recover the quoted SC text). Also split on
    ". " (ASCII period + space): Korean glosses end with a Latin period
    ("예매. ..."), and without this the gloss merges with the following
    SC sentence into one READER sentence (census v1 bug: the P1
    word-of-the-week para read '电影还没上映，先买票，' as READER).
    ". " never splits a decimal (no space after the point) or "VOL.9"
    (no space); the only other ". " in prose is "(p. 1)" (no Han)."""
    out, start, qd, pd = [], 0, 0, 0
    for i, ch in enumerate(chunk):
        if ch == "「":
            qd += 1
        elif ch == "」":
            qd = max(0, qd - 1)
        elif ch == "（":
            pd += 1
        elif ch == "）":
            pd = max(0, pd - 1)
        elif ch in "。！？" and qd == 0 and pd == 0:
            out.append(chunk[start:i + 1])
            start = i + 1
        elif ch == "." and qd == 0 and pd == 0 and i + 1 < len(chunk) and chunk[i + 1] == " ":
            out.append(chunk[start:i + 1])
            start = i + 1
    if start < len(chunk):
        out.append(chunk[start:])
    return out

def _seg_parens_reader(s, base):
    """Split （...） spans out as ("paren", span)."""
    out, buf, i = [], "", 0
    while i < len(s):
        if s[i] == "\uff08":
            j = s.find("\uff09", i)
            if j == -1:
                buf += s[i]; i += 1; continue
            if buf:
                out.append((base, buf)); buf = ""
            out.append(("paren", s[i:j + 1]))
            i = j + 1
        else:
            buf += s[i]; i += 1
    if buf:
        out.append((base, buf))
    return out

def seg_prose(s):
    """Segment a free-prose string, " — "-split then sentence-first. A
    sentence is READER iff it has Hangul or any Han char in KR_FORM, else
    CORE. Inside a READER sentence: Han-runs -> CORE iff they contain a
    known SC term, else READER; 「」 spans -> CORE unless Hangul; （）
    spans -> CORE iff the content is a known SC term (the expl pattern
    "KO word(SC term)"), else READER. Inside a CORE sentence everything
    is CORE. The " — " split is structural: it separates an SC head from
    a KO gloss — each side is then classified on its own. Adjacent
    same-layer pieces merge (separators stay attached).

    '모델 답안: ' prefix rule: the P8 writing model is a KO label
    (halfwidth colon + space, not the zh-tw-ko fullwidth "모범 답안：")
    followed by an SC essay with no terminator between them, so the
    sentence splitter would merge the label into the first SC sentence
    and read the whole sentence READER. Split the label off as READER
    and segment the rest normally. (Note: the expl parens in this
    edition are HALFWIDTH, so they resolve via the Han-run rule, not
    the paren rule; the paren rule is a guard for fullwidth parens —
    the census PAREN audit is empty: the （海口） cases sit in CORE
    sentences and never reach it.)"""
    if s.startswith("\ubaa8\ub378 \ub2f5\uc548: "):
        _pre = "\ubaa8\ub378 \ub2f5\uc548: "
        return _join_marked([("reader", _pre)] + _seg_prose_list(s[len(_pre):]))
    return _join_marked(_seg_prose_list(s))

def _seg_prose_list(s):
    out = []
    chunks, start = [], 0
    for m in _re.finditer(r" \u2014 ", s):
        chunks.append(s[start:m.end()])
        start = m.end()
    chunks.append(s[start:])
    for chunk in chunks:
        for sent in _sentences(chunk):
            out.extend(_seg_sentence(sent))
    merged = []
    for layer, t in out:
        if merged and merged[-1][0] == layer:
            merged[-1] = (layer, merged[-1][1] + t)
        else:
            merged.append((layer, t))
    return merged

def _seg_sentence(sent):
    if not sent:
        return []
    sent_layer = "reader" if (_has_hangul(sent) or
                              any(c in KR_FORM for c in sent if _han(c))) else "core"
    if sent_layer == "core":
        return [("core", sent)]
    # READER sentence: split quotes/parens out, run-segment the rest.
    segs = _seg_quotes(sent, "?")
    _split = []
    for layer, t in segs:
        if layer == "quote":
            _split.append((layer, t))
        else:
            _split.extend(_seg_parens_reader(t, "?"))
    segs = _split
    out = []
    for layer, t in segs:
        if layer == "quote":
            probe = t[1:-1]
            out.append(("reader" if _has_hangul(probe) else "core", t))
        elif layer == "paren":
            probe = t[1:-1]
            # KO deviation from zh-cn-ja (reader-by-context): the expl
            # pattern "KO word(SC term)" puts an SC term in parens inside
            # a READER sentence. A paren whose stripped content IS a
            # known SC term is CORE; anything else stays READER.
            if probe.strip() in SC_TERMS:
                verdict = "core"
            else:
                verdict = "reader"
            out.append((verdict, t))
        else:
            for is_han, piece in _han_runs(t):
                if not is_han:
                    layer2 = out[-1][0] if out else "reader"
                    out.append((layer2, piece))
                else:
                    verdict = "core" if any(term in piece for term in SC_TERMS) else "reader"
                    out.append((verdict, piece))
    return out


# ---------------- images ----------------
def img_uri(path):
    ext = "png" if path.lower().endswith(".png") else "jpeg"
    with open(path, "rb") as f:
        return f"data:image/{ext};base64," + base64.b64encode(f.read()).decode()

def image(p, fname, x, y, w, h):
    path = os.path.join(ASSETS, fname)
    p.add(f'<image x="{x}" y="{y}" width="{w}" height="{h}" '
          f'preserveAspectRatio="xMidYMid slice" href="{img_uri(path)}"/>')
    return y + h

def caption(p, x, y, w, fr, credit=""):
    # Method C: caption text is SC (seg_prose -> core, no-op); credit is
    # Latin-only and stays unmarked.
    y = p.para(x, y + 24, seg_prose(fr), 19, "serif", False, GREY, w, 1.35)
    if credit:
        y = p.para(x, y + 2, credit, 15.5, "sans", False, GREY, w, 1.3)
    return y

def chip(p, x, ytop, level):
    p.rect(x, ytop, 60, 30, fill=LV_COLOR[level], rx=2.7)
    p.text(x + 30, ytop + 22, level, 19, "sans", True, "#ffffff", anchor="middle")
    return 60

# ---------------- page ----------------
class BSPage4(Page):
    def __init__(self):
        self.w, self.h = PW, PH
        self.parts = []
        self.add(f'<rect width="{PW}" height="{PH}" fill="{PAPER}"/>')

    def band(self, title_left, title_right, sub=""):
        # Method C: band titles are SC + KO gloss pairs -> seg_title.
        self.rect(88, 72, PW - 176, 110, fill=CLOTH)
        self.text(118, 142, seg_title(title_left), 46, "sans", True, ONCLOTH)
        self.text(PW - 118, 142, title_right, 46, "serif", True, ONCLOTH, anchor="end")
        if sub:
            self.text(PW - 118, 168, seg_title(sub), 18, "sans", False, GOOSE, anchor="end")
        return 210

    def foot(self, n, total=8):
        self.hline(MX, RIGHT, 2596, LINE, 1.2)
        # Method C: paper name + "LUCERNA — " CORE, "간체 중국어 주간지"
        # READER (Hangul only, no Han); the page marker is Korean
        # (READER, no Han).
        self.text(MX, 2624, _join_marked([("core", "Lucerna　简体中文周报 VOL.8　LUCERNA — "), ("reader", "간체 중국어 주간지")]), 17, "sans", False, GREY)
        self.text(RIGHT, 2624, mark_reader(f"제{n}면／전체 {total}면"), 17, "sans", False, GREY, anchor="end")

    def shead(self, x, y, s, w, size=29, color=OLIVE):
        self.text(x, y, s, size, "sans", True, color)
        self.hline(x, x + w, y + 13, OLIVE, 2)
        return y + 13

    def strip(self, y, h, text, fill=CLOTH, tcolor=ONCLOTH, size=27):
        self.rect(MX, y, RIGHT - MX, h, fill=fill)
        self.text((MX + RIGHT) / 2, y + h / 2 + size * 0.36, text, size, "sans", True, tcolor, anchor="middle")
        return y + h

def span_x(i, n=1):
    return COLX[i], n * CW + (n - 1) * GUT

# ---------------- column flow ----------------
class Flow:
    """Flows text blocks down a column, then to the next. Heights pre-measured via wrap()."""
    def __init__(self, page, cols, top, bottom=CONTENT_BOTTOM, tag=""):
        self.p = page
        self.cols = cols            # list of (x, w)
        self.top = top
        self.bottom = bottom
        self.ci = 0
        self.y = top
        self.tag = tag

    def set_region(self, cols, top, bottom=CONTENT_BOTTOM):
        self.cols, self.top, self.bottom = cols, top, bottom
        self.ci, self.y = 0, top

    @property
    def x(self):
        return self.cols[self.ci][0]

    @property
    def w(self):
        return self.cols[self.ci][1]

    def _fit(self, h):
        if self.y + h > self.bottom:
            if self.ci < len(self.cols) - 1:
                self.ci += 1
                self.y = self.top
            else:
                print(f"  !! FLOW OVERFLOW [{self.tag}] col {self.ci} y={self.y:.0f} need {h:.0f} bottom {self.bottom}")
                self.y = self.bottom  # clamp; visual QA will catch

    def _ph(self, s, size, kind, bold, w, lh, italic=False):
        return len(wrap(s, kind, bold, size, w, italic)) * size * lh

    def para(self, s, size=24, kind="serif", bold=False, fill=INK, lh=1.52, gap=10, split=True, italic=False):
        # Method C choke point: P8 answer keys -> seg_key, everything
        # else -> seg_prose. Titles/bylines/bridge/glossline route
        # through here (census records them as prose). Keys match
        # ^N. + " — "/" ✓ " (only the P8-keys flow matches; no other
        # Flow.para string starts with "N. " — verified by grep).
        if _re.match(r"^\d+\. ", s) and (" \u2014 " in s or " \u2713 " in s):
            s = seg_key(s)
        else:
            s = seg_prose(s)
        if not split:
            # The draw starts at self.y + size (first baseline), so the
            # advance is size + n lines * size * lh. The old code reserved
            # only the lines and under-measured by `size` per paragraph;
            # the wider W46 columns masked it, the §1.1 columns do not
            # (P8 keys overflowed by the missing ~13px per column break).
            h = size + self._ph(s, size, kind, bold, self.w, lh, italic)
            self._fit(h + gap)
            self.y = self.p.para(self.x, self.y + size, s, size, kind, bold, fill, self.w, lh, italic=italic) + gap
            return self.y
        lines = wrap(s, kind, bold, size, self.w, italic)
        while lines:
            maxk = int((self.bottom - self.y - size) // (size * lh)) + 1
            if maxk < 1 and self.ci < len(self.cols) - 1:
                self.ci += 1
                self.y = self.top
                continue
            k = min(maxk, len(lines)) if maxk >= 1 else len(lines)
            take, lines = lines[:k], lines[k:]
            base = self.y + size
            for i, ln in enumerate(take):
                self.p.text(self.x, base + i * size * lh, ln, size, kind, bold, fill, italic=italic)
            self.y = base + k * size * lh
            if lines:
                if self.ci < len(self.cols) - 1:
                    self.ci += 1
                    self.y = self.top
                else:
                    base = self.y + size
                    for i, ln in enumerate(lines):
                        self.p.text(self.x, base + i * size * lh, ln, size, kind, bold, fill, italic=italic)
                    self.y = base + len(lines) * size * lh
                    lines = []
        self.y += gap
        return self.y

    def bridge(self, s, size=20.5, gap=9, fill=GREY):
        return self.para(s, size, "sans", False, fill, 1.45, gap)

    def glossline(self, s, size=20.5, gap=9, fill=GREY):
        return self.bridge(s, size, gap, fill)

    def head(self, s, size=30, fill=OLIVE, gap=13):
        # Method C: section heads are SC + KO gloss pairs -> seg_title.
        s = seg_title(s)
        if text_w(s, "sans", True, size) > self.w:
            print(f"  !! HEAD TOO WIDE [{self.tag}]: {s[:40]}")
        h = size + 14 + gap
        self._fit(h + 30)
        self.y = self.p.shead(self.x, self.y + size, s, self.w, size, fill) + gap
        return self.y

    def title(self, s, size=38, gap=9, fill=INK, italic=False):
        return self.para(s, size, "serif", True, fill, 1.22, gap, split=False, italic=italic)

    def byline(self, s, gap=10):
        return self.para(s, 17, "sans", False, GREY, 1.3, gap)

    def rule(self, gap=10):
        self._fit(4 + gap)
        self.p.hline(self.x, self.x + self.w, self.y + 2, LINE, 1.2)
        self.y += 4 + gap
        return self.y

    def box(self, title, paras, fill=BOX, bsize=22, tsize=23, pad=18, gap=12):
        """paras: list of (text, kind, bold, fill, size, lh). Height pre-measured."""
        # Method C: box title is an SC + KO pair -> seg_title; "참고｜"
        # paras are pair glosses -> seg_gloss; other paras are pure SC
        # prose (seg_prose -> core, no-op). Segment BEFORE measuring so
        # _ph matches the drawn lines.
        if title:
            title = seg_title(title)
        paras = [(seg_gloss(_t) if _t.startswith("참고｜") else seg_prose(_t), _k, _b, _f, _s, _lh) for (_t, _k, _b, _f, _s, _lh) in paras]
        iw = self.w - 2 * pad
        total = pad + (tsize + 10 if title else 0)
        for (t, k, b, f, s, lh) in paras:
            total += self._ph(t, s, k, b, iw, lh) + 5 + s
        total += pad - 5
        self._fit(total + gap)
        x, y0 = self.x, self.y
        self.p.rect(x, y0, self.w, total, fill=fill)
        yy = y0 + pad
        if title:
            self.p.text(x + pad, yy + tsize - 4, title, tsize, "sans", True, OLIVE)
            yy += tsize + 10
        for (t, k, b, f, s, lh) in paras:
            yy = self.p.para(x + pad, yy + s, t, s, k, b, f, iw, lh) + 5
        self.y = y0 + total + gap
        return self.y

    def gloss(self, s, gap=12):
        return self.box("", [("참고｜" + s, "sans", False, GREY, 20.5, 1.45)], fill="#f0eee5", gap=gap)

    def ex(self, level, typ, key, note, body, opts=None, instr=None, size=23, gap=11):
        n = reg_ex(level, typ, key, note)
        # Method C: body/opts are SC prose (seg_prose -> core, no-op);
        # instr is a KO instruction line -> reader. Segment BEFORE
        # measuring so _ph matches the drawn lines.
        body = seg_prose(body)
        if opts:
            opts = [seg_prose(o) for o in opts]
        if instr:
            instr = mark_reader(instr)
        hh = 36
        bh = self._ph(body, size, "serif", False, self.w, 1.45)
        oh = 0
        if opts:
            for o in opts:
                oh += self._ph(o, size - 1, "serif", False, self.w - 34, 1.4) + 3
        self._fit(hh + bh + oh + gap)
        x, y = self.x, self.y
        chip(self.p, x, y, level)
        self.p.text(x + 72, y + 23, f"{n}.", 24, "sans", True, OLIVE)
        if instr:
            self.p.text(x + 142, y + 23, instr, 19.5, "sans", False, GREY)
        self.y = self.p.para(x, y + hh + size - 4, body, size, "serif", False, INK, self.w, 1.45)
        if opts:
            for o in opts:
                self.y = self.p.para(x + 34, self.y + size - 6, o, size - 1, "serif", False, INK, self.w - 34, 1.4) + 3
        self.y += gap
        return n

    def match_set(self, level, typ, lefts, rights, keys, notes, instr=None, gap=14):
        """lefts numbered (each registered), rights lettered a/b/c... printed once."""
        nums = [reg_ex(level, typ, k, nt) for k, nt in zip(keys, notes)]
        # Method C: lefts/rights are SC (seg_prose -> core, no-op);
        # instr is a KO instruction line -> reader. Segment BEFORE
        # measuring so wrap() matches the drawn lines.
        lefts = [seg_prose(l) for l in lefts]
        rights = [seg_prose(r) for r in rights]
        if instr:
            instr = mark_reader(instr)
        # measure with the same math used to draw (explicit baselines)
        total = 40 + len(lefts) * 37 + 8
        for r in rights:
            total += len(wrap(r, "serif", False, 23, self.w - 34)) * 33 + 5
        total += gap
        self._fit(total)
        x, y = self.x, self.y
        chip(self.p, x, y, level)
        self.p.text(x + 72, y + 23, f"{nums[0]}–{nums[-1]}.", 24, "sans", True, OLIVE)
        if instr:
            self.p.text(x + 196, y + 23, instr, 19.5, "sans", False, GREY)
        yy = y + 40 + 24
        for num, l in zip(nums, lefts):
            self.p.text(x, yy, f"{num}. {l}", 24, "serif", False, INK)
            yy += 37
        yy += 8
        for i, r in enumerate(rights):
            for j, ln in enumerate(wrap(r, "serif", False, 23, self.w - 34)):
                self.p.text(x + 34, yy, (f"{chr(97+i)}. " if j == 0 else "") + ln, 23, "serif", False, GREY)
                yy += 33
            yy += 5
        self.y = yy + gap
        return nums

    def end_report(self):
        print(f"  flow[{self.tag}] ended col {self.ci}/{len(self.cols)-1} y={self.y:.0f} (bottom {self.bottom})")
