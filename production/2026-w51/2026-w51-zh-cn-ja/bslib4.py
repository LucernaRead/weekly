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
    y = p.para(x, y + 24, fr, 19, "serif", False, GREY, w, 1.35)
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
        self.rect(88, 72, PW - 176, 110, fill=CLOTH)
        self.text(118, 142, seg_title(title_left), 46, "sans", True, ONCLOTH)
        self.text(PW - 118, 142, title_right, 46, "serif", True, ONCLOTH, anchor="end")
        if sub:
            self.text(PW - 118, 168, seg_title(sub), 18, "sans", False, GOOSE, anchor="end")
        return 210

    def foot(self, n, total=8):
        self.hline(MX, RIGHT, 2596, LINE, 1.2)
        # Method C: paper name is SC (core); the reader-language gloss
        # " VOL.8　中国語テキスト　日本語解説" is reader; the page
        # marker is SC (core). Explicit by position (census foot audit).
        self.text(MX, 2624, _join_marked([("core", "Lucerna　简体中文周报"),
                                          ("reader", " VOL.8　中国語テキスト　日本語解説")]),
                  17, "sans", False, GREY)
        self.text(RIGHT, 2624, f"第{n}版／共{total}版", 17, "sans", False, GREY, anchor="end")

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


# ---------------- Method C layer tagging (2026-12-11, zh-cn-ja proof) ----------------
# In-band layer markers (U+E000 reader / U+E001 core) through svglib._runs /
# _char_font: core Simplified Chinese stays on the SC face (TTC index 2),
# reader Japanese moves to the JP face (TTC index 0). Segmentation mirrors
# census.py v4 exactly (CENSUS.md); JP_FORM (130 chars) and SC_TERMS are
# frozen from census.json — they are edition-specific, regenerate per
# edition, do NOT copy to another edition. Public names (seg_title /
# seg_gloss / seg_note / seg_key / seg_prose / mark_reader) so
# `from bslib4 import *` brings them into the content files' scope.
# Markers are inserted at layer switches only (_join_marked); a string with
# no switch carries no markers and renders exactly as before.
from svglib import LAYER_READER, LAYER_CORE
import re as _re

JP_FORM = frozenset('予亜介付使係儀億兄充別刷刻務勝単印収受史呼員営園場売失委実寧対広張形彫待後志慶戦敗昨時暮曜書東業標欄歳毎氷決減測準無率王産由番発確祭筆約紹組続総練習致興芸華葉蘇補見覚解計記設証試話認語説読課請論識議販買賀賞転込連週運過違選遺遼郷釈金鋼録門開間関項頻題額願類館験')
SC_TERMS = frozenset(['(开放题，范文如下)', '一人公司', '三餐四季', '不是', '不烧心', '中式DNA觉醒', '仪礼', '先看出发，再看过弯', '先看数字，再看说法', '先考这一轮', '冰雕', '准考证', '初试', '北京', '北控', '去之前，先看公告', '友好型', '哈尔滨', '复试', '外国语', '大结果', '夯爆了', '峰值', '开园', '开板', '德比', '快照', '总决赛', '手搓', '手机', '报名', '报名人数', '报录比', '文具', '文型', '新大众', '曲线第一次拐了头', '江苏', '流行语', '海口', '滑梯', '焦点战', '申遗', '秒没', '管理类', '组配', '而是', '艺人', '词元', '词元登顶', '说法', '贺岁档', '赛道', '雪橇', '非遗', '预售', '预售破亿'])

def _han(ch):
    return ("\u4e00" <= ch <= "\u9fff" or "\u3400" <= ch <= "\u4dbf"
            or "\U00020000" <= ch <= "\U0002a6df" or "\uf900" <= ch <= "\ufaff")

# U+30FB (・ katakana middle dot) is NOT a kana signal: SC text uses it
# too (e.g. "12月14・16・18・20日" in an SC ex body). U+30FC (ー) is kana.
def _kana(ch):
    return "\u3040" <= ch <= "\u30ff" and ch != "\u30fb"

def _has_kana(s):
    return any(_kana(c) for c in s)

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
    """Tag a whole string as reader-layer (e.g. a JP instruction line)."""
    return (LAYER_READER + s) if s else s

def _is_sc_word(s):
    if _has_kana(s):
        return False                       # JP word, not SC
    if _re.fullmatch(r"[A-H][12]?", s):
        return False                       # level codes
    if _re.fullmatch(r"第\d+面", s):
        return False                       # page markers
    if _re.fullmatch(r"[A-Za-z0-9.\- /〜–—]+", s):
        return False                       # Latin/digits
    if _re.search(r"[A-Za-z]", s):
        return False                       # mixed proper noun
    return True

def seg_title(s):
    # Split on U+3000, " — " and "——"; the separator after each piece
    # except the last stays attached to that piece (portable fix from
    # ja-zh-cn). A piece containing a sentence terminator is split into
    # sentences (quote-aware) and each sentence is classified by kana
    # alone: the lcn case (SC sentences followed by JP sentences with no
    # separator) and the wcn case (SC head + JP tail across "——"). T2
    # (2nd piece READER when the 1st is an SC word) only applies to
    # pieces without a terminator. Pieces marked ((Nページ)) skip the
    # sentence split: their quoted sentence may be kanji-only yet is JP
    # discourse — the marker, not the sentence, identifies the line.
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
                and not _re.search(r"\(\(\d+ページ\)\)", seg)):
            sents = _sentences(seg)
            for j, sent in enumerate(sents):
                layer = "reader" if _has_kana(sent) else "core"
                if j == len(sents) - 1:
                    sent = sent + sep
                out.append((layer, sent))
        else:
            if _has_kana(seg):
                layer = "reader"
            elif i == 1 and len(pieces) == 2 and _is_sc_word(pieces[0]):
                layer = "reader"
            else:
                layer = "core"
            out.append((layer, seg + sep))
    return _join_marked(out)

def seg_gloss(s):
    # "pinyin SCword — JPgloss" pairs separated by " · ". The " · " after
    # each pair except the last stays attached to that pair's gloss.
    # The "注釈｜" prefix is reader. A pair with no " — " has no gloss
    # and goes whole CORE (none in this edition).
    out = [("reader", "注釈｜")]
    pairs = s.split(" \u00b7 ")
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
    a kana span is a Japanese phrase (reader), a kanji-only span a quoted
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
    # Notes are Japanese by construction in this edition (every note is a
    # Japanese explanation/translation of the key); " = " match notes split
    # left CORE (the SC term) / right READER; 「」 spans split out.
    if " = " in s:
        left, right = s.split(" = ", 1)
        return [("core", left + " = ")] + _seg_quotes(right, "reader")
    return _seg_quotes(s, "reader")

def seg_note(s):
    return _join_marked(_seg_note_list(s))

def seg_key(txt, typ=None):
    # " ✓ " MUST be checked before " — ": the writing line's note contains
    # " — " ("150. ✓ 自由課題 — Fセクションのモデル解答を参照（132字）").
    # Keys are SC in this edition (no 翻译 exercises); notes are JP.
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
    closing quote, e.g. 'この文を覚えよう：「去之前，先看公告。」' —
    splitting there breaks the quote span, so _seg_quotes can never
    recover the quoted SC text)."""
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
    sentence is READER iff it has kana or any Han char in JP_FORM, else
    CORE. Inside a READER sentence: Han-runs -> CORE iff they contain a
    known SC term, else READER; 「」 spans -> CORE unless kana; （）
    spans -> READER unless clearly SC (inside a READER sentence a bare
    paren is READER by context). Inside a CORE sentence everything is
    CORE. The " — " split is structural: it separates an SC head (word +
    pinyin) from a JP gloss in the mwords box paras ("总决赛 zǒngjuésài
    — 決勝戦。"), and SC/SC in box paras and facts — each side is then
    classified on its own. Adjacent same-layer pieces merge (separators
    stay attached)."""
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
    return _join_marked(merged)

def _seg_sentence(sent):
    if not sent:
        return []
    sent_layer = "reader" if (_has_kana(sent) or
                              any(c in JP_FORM for c in sent if _han(c))) else "core"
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
            out.append(("reader" if _has_kana(probe) else "core", t))
        elif layer == "paren":
            probe = t[1:-1]
            if _has_kana(probe) or any(c in JP_FORM for c in probe if _han(c)):
                verdict = "reader"
            else:
                verdict = "reader"  # READER sentence context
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
        # Method C: tag once, at this single choke point. P8 keys
        # ("N. key — note" / "N. ✓ note", N registered in REG) get
        # seg_key; every other Flow string gets seg_prose. This covers
        # article paras, bridges/glosslines, MODELO paras, titles
        # (pure SC -> single CORE, no markers) and bylines (whole
        # READER; Latin/kana route identically in both layers), plus P8
        # keys/headers (headers contain kana ページ -> single READER).
        # Direct p.text/p.para calls in the content files never pass
        # through here; they are tagged at their own call sites.
        _m = _re.match(r"^(\d+)\. ", s)
        if _m and int(_m.group(1)) <= len(REG) and (" — " in s or " ✓ " in s):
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
        ms = seg_title(s)
        if text_w(ms, "sans", True, size) > self.w:
            print(f"  !! HEAD TOO WIDE [{self.tag}]: {s[:40]}")
        h = size + 14 + gap
        self._fit(h + 30)
        self.y = self.p.shead(self.x, self.y + size, ms, self.w, size, fill) + gap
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
        # Method C: box titles are seg_title; "注釈｜" paras are seg_gloss
        # (reader prefix + head CORE / gloss READER); other box paras are
        # pure SC (verified by the census) and pass through unmarked.
        if title:
            title = seg_title(title)
        paras = [(seg_gloss(t[len("注釈｜"):]) if t.startswith("注釈｜") else t, k, b, f, s, lh)
                 for (t, k, b, f, s, lh) in paras]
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
        return self.box("", [("注釈｜" + s, "sans", False, GREY, 20.5, 1.45)], fill="#f0eee5", gap=gap)

    def ex(self, level, typ, key, note, body, opts=None, instr=None, size=23, gap=11):
        n = reg_ex(level, typ, key, note)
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
            self.p.text(x + 142, y + 23, mark_reader(instr), 19.5, "sans", False, GREY)
        self.y = self.p.para(x, y + hh + size - 4, body, size, "serif", False, INK, self.w, 1.45)
        if opts:
            for o in opts:
                self.y = self.p.para(x + 34, self.y + size - 6, o, size - 1, "serif", False, INK, self.w - 34, 1.4) + 3
        self.y += gap
        return n

    def match_set(self, level, typ, lefts, rights, keys, notes, instr=None, gap=14):
        """lefts numbered (each registered), rights lettered a/b/c... printed once."""
        nums = [reg_ex(level, typ, k, nt) for k, nt in zip(keys, notes)]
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
            self.p.text(x + 196, y + 23, mark_reader(instr), 19.5, "sans", False, GREY)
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
