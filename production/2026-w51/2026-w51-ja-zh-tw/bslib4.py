# -*- coding: utf-8 -*-
"""V4 broadsheet library: 1950x2700, 4 columns, exercise registry + flow layout."""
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

# ---------------- Method C layer tagging (ja-zh-tw proof) ----------------
# In-band markers (defined in svglib.py): LAYER_READER switches Han routing
# to the TC face (TTC index 3); LAYER_CORE switches it back to the JP face
# (index 0). svglib consumes the markers in _runs()/wrap(); they are never
# emitted or measured, so a marked string lays out exactly like the raw one.
# Segmentation rules are validated by census.py (v2) / CENSUS.md — do not
# change them without re-running the census.
# _CORE_HAN: the edition's unambiguous core (Japanese) Han vocabulary — the
# phase-B core set from census.py (core_set_phaseB.txt, 478 chars). Used ONLY
# by seg_note to tell a Japanese ＝-note term from a Chinese one (e.g. 流星群
# vs 加息 / 物價上行風險). It is a heuristic validated by enumeration on
# THIS edition's 16 ＝ notes; for another edition, regenerate it from that
# edition's census. Do NOT build it from the final census.json core_han
# (497 chars — it also holds chars that entered core only via direct-sans /
# pending resolutions).
_CORE_HAN = frozenset("一万三上下世並中主久也予争事二五京人今付代以企休会伝伸位住佐佑体何作使例価信個倍値傘像億優元兄光入全公共典円再写冬出函刃分切初別利前剣劇加助勉動勝募化区午卓南原参収取受古台史号司合同名告味和品員唯商問回団図国園土在地均城堂報場堺増士声売変外多夜大天央奈奪女妹始子字季学孫宅安完定宝実客宮家容寄寒審寺対小少届屋山島崎川布帯幕平年府度座延式引張強当形律後得御復必志忘忙応快悪意愛成戦戸所手才投抽持指挑振採援撲支放政敗数整數文料新方族日明星映昼時景智暑暗曲更書最會月朝期木未末本来杯東枚果柏校株格案植検楚極楽横欽歌正歴段比毘民気水決沈沙油法注活流浜浦浩浪深混清減準滅演漢漫火点無版物特状狙率王現球理璃生用田由申男町画番発白皇監目直相県真着督知破確社神票福秀私科称程税種稲穂穎空突立章笑第等筋答策節系約紅納紙累終組経結給続維総締編練繁美群義習翻者聖聞聴背自興舘般良芦若莎菜葉融行街表袋裁補要覇見視覚覧観解言計討記訳詞試詩詰話詳語説読調請講議象豪買賀賞赤走超躍載輪込近返追送通連週進道選還部都配酷野金針鈴銀録長門開間関阪降限院際雄雅集雨電面頃題顔風飾館首駅高鬼魚鹿龍")

def _han(ch):
    return ("一" <= ch <= "鿿" or "㐀" <= ch <= "䶿"
            or "𠀀" <= ch <= "𪛟" or "豈" <= ch <= "﫿")

def _kana(ch):
    return "぀" <= ch <= "ヿ"

def _has_kana(s):
    return any(_kana(c) for c in s)

def _join_marked(segs, start="core"):
    """Join (layer, text) segments into one marked string. A marker is
    inserted at each layer switch; the first segment takes no marker when
    it matches  (svglib's default layer is core). Empty segments
    are skipped."""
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
    """Whole string is reader-layer (Traditional Chinese)."""
    return _join_marked([("reader", s)], start="core")

def _is_jp_word(s):
    if _re.fullmatch(r"[A-H][12]?", s):
        return False          # level codes (A, A2, B1, ...)
    if _re.fullmatch(r"第\d+面", s):
        return False          # page markers
    if _re.fullmatch(r"[A-Za-z0-9.\- ]+", s):
        return False          # Latin/digits
    if _re.search(r"[A-Za-z]", s):
        return False          # mixed proper noun (e.g. Lucerna編集部)
    return True

def _seg_title_list(s):
    # Separators are PRESERVED: the U+3000 after each segment except the
    # last stays attached to that segment (its layer). Dropping it loses
    # 12+ ideographic spaces per page and merges e.g. "B1" + "M-1".
    parts = s.split("　")
    out = []
    for i, seg in enumerate(parts):
        if _has_kana(seg):
            layer = "core"                                  # T1: kana -> CORE
        elif i > 0 and len(parts) == 2 and _is_jp_word(parts[0]):
            layer = "reader"                                # T2: JP word + translation
        elif i > 0 and _has_kana(parts[i - 1]):
            layer = "reader"                                # T3: follows a kana segment
        else:
            layer = "core"                                  # T4: else CORE
        if i < len(parts) - 1:
            seg = seg + "　"
        out.append((layer, seg))
    return out

def seg_title(s):
    """Mixed title: 'JP　TC' -> JP core + TC reader (see _seg_title_list).
    NOTE (ja-zh-tw): the next-week title '來週　下期預告 (VOL.9)' is wholly
    TC — do NOT route it through seg_title (T4 would leave 來週 CORE);
    mark it whole-reader at the call site."""
    return _join_marked(_seg_title_list(s), start="core")

def _seg_pairs_list(s):
    """Gloss pairs: 'JPhead TCgloss　...' -> head CORE, gloss READER
    unless it has kana (then CORE). A pair without an ASCII space is a
    bare headword (whole-pair CORE). Separators are PRESERVED: the ASCII
    space stays with the head, and the U+3000 after each pair except the
    last stays attached to that pair's gloss. Dropping them loses the
    head/gloss gap and the inter-pair gap."""
    out = []
    pairs = s.split("　")
    for j, pair in enumerate(pairs):
        sep = "　" if j < len(pairs) - 1 else ""
        if " " in pair:
            head, gloss = pair.split(" ", 1)
            out.append(("core", head + " "))
            out.append(("core" if _has_kana(gloss) else "reader", gloss + sep))
        else:
            out.append(("core", pair + sep))
    return out

def seg_pairs(s):
    """Gloss-pair string -> marked string (see _seg_pairs_list)."""
    return _join_marked(_seg_pairs_list(s), start="core")

def _seg_quotes_list(s, base):
    """Within a base-layer string, 「...」 spans go to CORE when they hold
    kana (Japanese terms — 「見に行く」, 「何時に始まりますか」) and to the
    BASE layer otherwise (a no-kana quote in a reader string is a Chinese
    term — 「下週」 in a TC instruction). Validated against all 47 pending
    quote resolutions in census.py v2."""
    out, buf, i = [], "", 0
    while i < len(s):
        if s[i] == "「":
            j = s.find("」", i)
            if j == -1:
                buf += s[i]
                i += 1
                continue
            if buf:
                out.append((base, buf))
                buf = ""
            span = s[i:j + 1]
            out.append(("core" if _has_kana(span) else base, span))
            i = j + 1
        else:
            buf += s[i]
            i += 1
    if buf:
        out.append((base, buf))
    return out

def _seg_note_list(s):
    """ex/match note: 'JPterm＝TCgloss' -> left classified by the core-set
    test (kana, or every Han char in _CORE_HAN, -> CORE; else READER —
    this is what routes 加息 / 物價上行風險 to READER and the 14 Japanese
    terms to CORE); right side READER (+ 「」 quotes per _seg_quotes_list)."""
    if "＝" in s:
        left, right = s.split("＝", 1)
        ll = ("core" if (_has_kana(left)
                         or all(c in _CORE_HAN for c in left if _han(c)))
              else "reader")
        return [(ll, left + "＝")] + _seg_quotes_list(right, "reader")
    return _seg_quotes_list(s, "reader")

def seg_note(s):
    """ex/match note -> marked string (see _seg_note_list). Standalone: the
    string starts in svglib's default (core) layer, so start="core" — a
    leading reader segment takes an explicit LAYER_READER marker."""
    return _join_marked(_seg_note_list(s), start="core")

def _seg_key_list(txt, typ):
    """P8 key line: 'n. KEY — NOTE' -> key CORE except typ == 翻譯/翻译
    (READER — this edition registers the TC type name 翻譯); note via
    _seg_note_list. Writing-exercise variant 'n. ✓ NOTE' has a reader note."""
    if " — " in txt:
        head, note = txt.split(" — ", 1)
        m = _re.match(r"^(\d+)\. (.*)$", head)
        n, key = m.group(1), m.group(2)
        key_layer = "reader" if typ in ("翻译", "翻譯") else "core"
        return [("core", n + ". "), (key_layer, key),
                ("core", " — ")] + _seg_note_list(note)
    if " ✓ " in txt:
        head, note = txt.split(" ✓ ", 1)
        return [("core", head + " ✓ ")] + _seg_note_list(note)
    return [("core", txt)]

def seg_key(txt, typ):
    """P8 key line -> marked string (see _seg_key_list)."""
    return _join_marked(_seg_key_list(txt, typ), start="core")


# ---------------- exercise registry (keys on P8 are generated from this) ----------------
REG = []
CURPAGE = [0]

# ---------------- MCQ option splitting (SOP 1.1: no mid-option wrap) ----------------
import re as _re
_OPT3_RE = _re.compile(r"^(.*?) A\. ([^　]*?)　B\. ([^　]*?)　C\. ([^　]*)$")
_OPT2_RE = _re.compile(r"^(.*)\(A\. ([^　]*?)　B\. ([^　]*)\)$")

def _split_options(body):
    """Split an MCQ body into (stem, [atomic option chunks]).
    3-option: "... A. x　B. y　C. z" -> chunks "A. x", "B. y", "C. z".
    2-option: "...(A. x　B. y)" -> chunks "(A. x", "B. y)" (parens kept).
    Returns None when the body carries no inline options."""
    m = _OPT3_RE.match(body)
    if m:
        return m.group(1), [f"A. {m.group(2)}", f"B. {m.group(3)}", f"C. {m.group(4)}"]
    m = _OPT2_RE.match(body)
    if m:
        return m.group(1), [f"(A. {m.group(2)}", f"B. {m.group(3)})"]
    return None

def _opt_lines(chunks, size, max_w):
    """Greedy atomic layout: whole chunks joined with U+3000; a chunk that
    does not fit the rest of a line moves whole to the next line. A chunk
    wider than the column alone is a content defect (warn; it still draws
    on its own line rather than wrapping mid-option)."""
    lines, cur = [], ""
    for ch in chunks:
        if text_w(ch, "serif", False, size) > max_w:
            print(f"  !! OPTION TOO WIDE ({size}): {ch[:40]}")
        trial = ch if not cur else cur + "　" + ch
        if text_w(trial, "serif", False, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines

def _right_lines(r, size, max_w):
    """One matching right per visual line when it fits; else the old wrap
    (with a warning — fix by shortening the right text)."""
    if text_w("a. " + r, "serif", False, size) <= max_w:
        return [r]
    print(f"  !! MATCH RIGHT WRAPS ({size}): {r[:40]}")
    return wrap(r, "serif", False, size, max_w)

def reg_ex(level, typ, key, note=""):
    REG.append({"n": len(REG) + 1, "page": CURPAGE[0], "level": level,
                "type": typ, "key": key, "note": note})
    return len(REG)

# ---------------- images ----------------
def img_uri(path):
    ext = "png" if path.lower().endswith(".png") else "jpeg"
    with open(path, "rb") as f:
        return f"data:image/{ext};base64," + base64.b64encode(f.read()).decode()

def image(p, fname, x, y, w, h, par="xMidYMid slice"):
    path = os.path.join(ASSETS, fname)
    p.add(f'<image x="{x}" y="{y}" width="{w}" height="{h}" '
          f'preserveAspectRatio="{par}" href="{img_uri(path)}"/>')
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
        # Footer left is Traditional Chinese throughout (paper name 日語週報
        # + "正文日語 講解繁體中文" descriptors) -> READER; the page marker
        # (right) stays CORE by the core-JP footer convention.
        self.text(MX, 2624, _join_marked(
            [("core", "Lucerna　"), ("reader", "日語週報 VOL.8　正文日語　講解繁體中文")],
            start="core"), 17, "sans", False, GREY)
        self.text(RIGHT, 2624, f"第 {n} 版 / 共 {total} 版", 17, "sans", False, GREY, anchor="end")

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

    def _ph(self, s, size, kind, bold, w, lh):
        return len(wrap(s, kind, bold, size, w)) * size * lh

    def para(self, s, size=25, kind="serif", bold=False, fill=INK, lh=1.52, gap=10, split=True):
        if not split:
            h = self._ph(s, size, kind, bold, self.w, lh)
            self._fit(h + gap)
            self.y = self.p.para(self.x, self.y + size, s, size, kind, bold, fill, self.w, lh) + gap
            return self.y
        lines = wrap(s, kind, bold, size, self.w)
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
                self.p.text(self.x, base + i * size * lh, ln, size, kind, bold, fill)
            self.y = base + k * size * lh
            if lines:
                if self.ci < len(self.cols) - 1:
                    self.ci += 1
                    self.y = self.top
                else:
                    base = self.y + size
                    for i, ln in enumerate(lines):
                        self.p.text(self.x, base + i * size * lh, ln, size, kind, bold, fill)
                    self.y = base + len(lines) * size * lh
                    lines = []
        self.y += gap
        return self.y

    def bridge(self, s, size=20.5, gap=9, fill=GREY):
        # Gloss-pair bridges (U+3000) are segmented; all other bridges are
        # Japanese instructions and pass through unmarked (core). The one
        # Chinese bridge (content8's writing bridge) is marked explicitly
        # at its call site, not here.
        if "　" in s:
            return self.para(seg_pairs(s), size, "sans", False, fill, 1.45, gap)
        return self.para(s, size, "sans", False, fill, 1.45, gap)

    def head(self, s, size=30, fill=OLIVE, gap=13):
        ms = seg_title(s)
        if text_w(ms, "sans", True, size) > self.w:
            print(f"  !! HEAD TOO WIDE [{self.tag}]: {s[:40]}")
        h = size + 14 + gap
        self._fit(h + 30)
        self.y = self.p.shead(self.x, self.y + size, ms, self.w, size, fill) + gap
        return self.y

    def title(self, s, size=38, gap=9, fill=INK):
        return self.para(s, size, "serif", True, fill, 1.22, gap, split=False)

    def byline(self, s, gap=10):
        return self.para(s, 19, "sans", False, GREY, 1.3, gap)

    def rule(self, gap=10):
        self._fit(4 + gap)
        self.p.hline(self.x, self.x + self.w, self.y + 2, LINE, 1.2)
        self.y += 4 + gap
        return self.y

    def box(self, title, paras, fill=BOX, bsize=22, tsize=23, pad=18, gap=12):
        """paras: list of (text, kind, bold, fill, size, lh). Height pre-measured."""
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
            self.p.text(x + pad, yy + tsize - 4, seg_title(title), tsize, "sans", True, OLIVE)
            yy += tsize + 10
        for (t, k, b, f, s, lh) in paras:
            yy = self.p.para(x + pad, yy + s, t, s, k, b, f, iw, lh) + 5
        self.y = y0 + total + gap
        return self.y

    def gloss(self, s, gap=12):
        # "譯註｜" is reader; the pairs are segmented (head CORE, gloss READER).
        marked = _join_marked([("reader", "譯註｜")] + _seg_pairs_list(s), start="core")
        return self.box("", [(marked, "sans", False, GREY, 20.5, 1.45)], fill="#f0eee5", gap=gap)

    def ex(self, level, typ, key, note, body, opts=None, instr=None, size=24, gap=11):
        n = reg_ex(level, typ, key, note)
        hh = 36
        # SOP 1.1: an MCQ option never breaks mid-option. Options are
        # inline in the body ("... A. x　B. y　C. z" / "...(A. x　B. y)").
        # Split them out and lay them as ATOMIC chunks: the stem wraps
        # normally, then the options flow on their own lines, breaking
        # ONLY between whole options (an option that does not fit the
        # rest of a line moves whole to the next line). A single chunk
        # wider than the column prints a warning (fix by shortening the
        # option text, never by letting it wrap).
        parsed = _split_options(body)
        if parsed is None:
            stem_lines = wrap(body, "serif", False, size, self.w)
            opt_lines = []
        elif text_w(body, "serif", False, size) <= self.w:
            # Whole body fits on ONE line: no wrap can occur, so render
            # it exactly as before (single para line). This keeps the
            # original heights for short questions (notably the P8
            # two-option cloze, whose second line would otherwise push
            # the H-section model text under the P8 photo at y710).
            stem_lines = [body]
            opt_lines = []
        else:
            stem, chunks = parsed
            stem_lines = wrap(stem, "serif", False, size, self.w)
            opt_lines = _opt_lines(chunks, size, self.w)
        body_h = len(stem_lines) * size * 1.45 + len(opt_lines) * size * 1.4
        oh = 0
        if opts:
            for o in opts:
                oh += self._ph(o, size - 1, "serif", False, self.w - 34, 1.4) + 3
        self._fit(hh + body_h + oh + gap)
        x, y = self.x, self.y
        chip(self.p, x, y, level)
        self.p.text(x + 72, y + 23, f"{n}.", 24, "sans", True, OLIVE)
        if instr:
            self.p.text(x + 142, y + 23, mark_reader(instr), 19.5, "sans", False, GREY)
        yy = y + hh + size - 4
        for i, ln in enumerate(stem_lines):
            self.p.text(x, yy + i * size * 1.45, ln, size, "serif", False, INK)
        yy += len(stem_lines) * size * 1.45
        for i, ln in enumerate(opt_lines):
            self.p.text(x, yy + i * size * 1.4, ln, size, "serif", False, INK)
        yy += len(opt_lines) * size * 1.4
        self.y = yy
        if opts:
            for o in opts:
                self.y = self.p.para(x + 34, self.y + size - 6, o, size - 1, "serif", False, INK, self.w - 34, 1.4) + 3
        self.y += gap
        return n

    def match_set(self, level, typ, lefts, rights, keys, notes, instr=None, gap=14):
        """lefts numbered (each registered), rights lettered a/b/c... printed once."""
        nums = [reg_ex(level, typ, k, nt) for k, nt in zip(keys, notes)]
        # measure with the same math used to draw (explicit baselines)
        rlines = [_right_lines(r, 23, self.w - 34) for r in rights]
        total = 40 + len(lefts) * 37 + 8
        for rl in rlines:
            total += len(rl) * 33 + 5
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
        for i, rl in enumerate(rlines):
            for j, ln in enumerate(rl):
                self.p.text(x + 34, yy, (f"{chr(97+i)}. " if j == 0 else "") + ln, 23, "serif", False, GREY)
                yy += 33
            yy += 5
        self.y = yy + gap
        return nums

    def end_report(self):
        print(f"  flow[{self.tag}] ended col {self.ci}/{len(self.cols)-1} y={self.y:.0f} (bottom {self.bottom})")
