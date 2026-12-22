# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()

# ---- D5-de fix (W47 fix round 3): level chips for items that Flow.ex() never
# draws one for — the cloze option lines (Q113-120), the dialogue
# (Q145-149, one shared paragraph, no option lines) and writing (Q150).
# Copied from fr core content8.py D5 helpers, with de's own sizes
# (cloze option lines are 18.5 in de, not 19.5 as in fr).
# Both helpers DRAW ONLY: they never touch REG, so numbering is unchanged.
def badge_opt(flow, level, n, opts, size=18.5, lh=1.32, gap=2):
    """One cloze option line with its own level chip: chip at the row
    head, the option-line text shifted right by 72px.
    Under the text-export stubs (no _fit/_ph: export_text.py) this only
    records the option line, exactly as the old bf.para call did."""
    body = f"{n}. {opts}"
    if not hasattr(flow, "_fit"):
        flow.p.para(flow.x, flow.y + size, body, size, "sans", False, INK, 422.5, lh)
        return flow.y
    w = flow.w - 72
    lines = wrap(body, "sans", False, size, w)
    h = size + len(lines) * size * lh
    flow._fit(h + gap)
    x, y = flow.x, flow.y
    chip(flow.p, x, y, level)
    flow.y = flow.p.para(x + 72, y + size, body, size, "sans", False, INK, w, lh) + gap
    return flow.y

def badge_strip(flow, items, size=19.5, gap=9):
    """Row(s) of level chips, one per (level, n): chip + 'N.' per item,
    packed 3 per row. For items that share one paragraph (dialogue).
    Under the text-export stubs this draws nothing (chips carry no text
    for the export; the numbers already sit in the dialogue paragraph)."""
    if not hasattr(flow, "_fit"):
        return flow.y
    widths = [60 + 6 + text_w(f"{n}.", "sans", True, size) for _lv, n in items]
    rows, cur, curw = [], [], 0.0
    for it, w in zip(items, widths):
        if cur and curw + 14 + w > flow.w:
            rows.append(cur); cur, curw = [], 0.0
        cur.append((it, w)); curw += (14 if cur else 0) + w
    if cur:
        rows.append(cur)
    h = len(rows) * 30 + (len(rows) - 1) * 4
    flow._fit(h + gap)
    x0, y0 = flow.x, flow.y
    for ri, row in enumerate(rows):
        x = x0; y = y0 + ri * 34
        for (lv, n), _w in row:
            chip(flow.p, x, y, lv)
            flow.p.text(x + 66, y + 22, f"{n}.", size, "sans", True, OLIVE)
            x += _w + 14
    flow.y = y0 + h + gap
    return flow.y
p.band("ÜBUNGEN & ANTWORTEN　练习与答案", "Die Lucerna", "SCHLUSSTEST　期末测验　Alle Antworten unten auf dieser Seite　全部答案见本页下方")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "A", "springen，第三人称复数"),
    ("A2", "A", "kommen，第三人称复数"),
    ("A2", "A", "tanzt，第三人称"),
    ("A2", "B", "schaut，第三人称"),
    ("A2", "A", "steigt，第三人称"),
    ("A2", "A", "nimmt … vor，可分动词"),
    ("A2", "A", "läuft，第三人称"),
    ("A2", "B", "wünscht，第三人称"),
]
cnums = [reg_ex(lv, "完形填空", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　LÜCKENTEXT", 24)
bf.para(f"Lena freut sich auf Silvester. Am Montag ({cnums[0]})___ die Frauen in Oberstdorf. Am Dienstag ({cnums[1]})___ die Sternsinger nach Münster. Am Donnerstag ({cnums[2]})___ Lena in Berlin. Am Freitag ({cnums[3]})___ sie das Neujahrsspringen. Im Januar ({cnums[4]})___ der Mindestlohn. Lena ({cnums[5]})___ sich vor, weniger Handy zu nutzen. Am Sonntag ({cnums[6]})___ das Darts-Finale im Fernsehen. Sie ({cnums[7]})___ allen ein frohes neues Jahr.", 19.5)
bf.bridge("选项：")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. springen · B. springt · C. sprangen",
    "A. kommen · B. kommt · C. kamen",
    "A. tanzt · B. tanzen · C. tanzte",
    "A. sehen · B. schaut · C. sah",
    "A. steigt · B. steigen · C. stieg",
    "A. nimmt … vor · B. nehmen … vor · C. nahm … vor",
    "A. läuft · B. laufen · C. lief",
    "A. wünschen · B. wünscht · C. wünschte",
]):
    badge_opt(bf, lv, n, opts)

# ---- B. general MC ----
bf.head("B　WISSENSFRAGEN", 24)
bf.ex("B1", "选择题", "B", "28. Dezember",
      "Die Frauen beginnen in Oberstdorf am... A. 29. Dezember · B. 28. Dezember · C. 31. Dezember", size=20.5, gap=3)
bf.ex("A2", "选择题", "C", "31. Dezember",
      "Silvester ist am... A. 1. Januar · B. 3. Januar · C. 31. Dezember", size=20.5, gap=3)
bf.ex("B1", "选择题", "B", "14,60 Euro",
      "Der Mindestlohn ab 2027: A. 13,90 Euro · B. 14,60 Euro · C. 66,80 Euro", size=20.5, gap=3)
bf.ex("A2", "选择题", "B", "不是法定假日",
      "Silvester ist... A. ein Feiertag · B. kein Feiertag · C. ein Sonntag", size=20.5, gap=3)
bf.ex("B1", "选择题", "B", "Leverkusen",
      "In der Bundesliga führt... A. Bayern · B. Leverkusen · C. Dortmund", size=20.5, gap=3)
bf.ex("A2", "选择题", "B", "银牌",
      "Deutschland holte im Handball... A. Gold · B. Silber · C. Bronze", size=20.5, gap=3)
bf.ex("B1", "选择题", "B", "减少压力",
      "Vorsatz Nummer eins: A. mehr Handy · B. weniger Stress · C. mehr Arbeit", size=20.5, gap=3)
bf.ex("A2", "选择题", "B", "3. Januar",
      "Das Darts-Finale ist am... A. 31. Dezember · B. 3. Januar · C. 8. Januar", size=20.5, gap=3)

# ---- C. reading ----
bf.head("C　LESEVERSTEHEN", 24)
bf.para("Familie Berger aus Stuttgart hat eine volle Silvesterwoche. Am Montag, dem 28. Dezember, schaut die Familie die Frauen in Oberstdorf. Am Dienstag kommen die Sternsinger an die Tür. Am Donnerstag, dem 31. Dezember, feiert die Familie zu Hause und schaut „Dinner for One“. Am Freitag, dem 1. Januar, ist Neujahr — die Geschäfte sind zu. „Ein gutes neues Jahr“, sagt Frau Berger.", 19.5)
bf.ex("B1", "选择题", "A", "Oberstdorf 女子",
      "Was schaut die Familie am Montag? A. die Frauen in Oberstdorf · B. Darts · C. Fußball", size=20.5, gap=3)
bf.ex("A2", "选择题", "B", "Sternsinger",
      "Wer kommt am Dienstag an die Tür? A. der Butler · B. die Sternsinger · C. die DJs", size=20.5, gap=3)
bf.ex("A2", "选择题", "B", "Dinner for One",
      "Was schaut die Familie an Silvester? A. Darts · B. „Dinner for One“ · C. Handball", size=20.5, gap=3)
bf.ex("B1", "选择题", "A", "„Ein gutes neues Jahr“",
      "Was sagt Frau Berger? A. „Ein gutes neues Jahr.“ · B. „Weniger Stress.“ · C. „Guten Rutsch.“", size=20.5, gap=3)

# ---- D. sentence building ----
bf.head("D　SÄTZE BAUEN", 24)
bf.ex("A2", "造句", "Die Frauen springen am 28. Dezember in Oberstdorf.", "主—谓—宾",
      "die Frauen / springen / am 28. Dezember / in Oberstdorf → ___", instr="排序", size=20.5, gap=3)
bf.ex("A2", "造句", "Wir feiern an Silvester in Berlin mit.", "可分动词：mit-",
      "wir / feiern / in Berlin / an Silvester / mit → ___", instr="排序", size=20.5, gap=3)
bf.ex("B1", "造句", "Am 1. Januar ist Neujahr.", "动词第二位",
      "am 1. Januar / ist / Neujahr → ___", instr="排序", size=20.5, gap=3)
bf.ex("B1", "造句", "Die Kinder sammeln an den Türen Geld.", "主—谓—宾",
      "die Kinder / sammeln / an den Türen / Geld → ___", instr="排序", size=20.5, gap=3)

# ---- E. paraphrase (Umschreiben) ----
bf.head("E　SÄTZE UMSCHREIBEN", 24)
bf.ex("A2", "改写", "Am 28. Dezember springen die Frauen in Oberstdorf.", "时间在前",
      "Die Frauen springen am 28. Dezember in Oberstdorf. (Beginnen Sie mit „Am 28. Dezember ...“)", instr="改写", size=20.5, gap=3)
bf.ex("A2", "改写", "Am 31. Dezember ist Silvester.", "时间在前",
      "Silvester ist am 31. Dezember. (Beginnen Sie mit „Am 31. Dezember ...“)", instr="改写", size=20.5, gap=3)
bf.ex("B1", "改写", "Das Feuerwerk wird um Mitternacht gezündet.", "被动：wird + gezündet",
      "Man zündet das Feuerwerk um Mitternacht. (Schreiben Sie den Satz im Passiv.)", instr="改写", size=20.5, gap=3)
bf.ex("B1", "改写", "Am 1. Januar 2027 steigt der Mindestlohn.", "时间在前",
      "Der Mindestlohn steigt ab 1. Januar 2027. (Beginnen Sie mit „Am 1. Januar 2027 ...“)", instr="改写", size=20.5, gap=3)

# ---- F. matching ----
bf.head("F　WÖRTER PAAREN", 24, gap=5)
bf.match_set("B1", "词语配对",
             ["der Brückentag", "der Entlastungsbetrag", "das Neujahrsspringen", "der Vorsatz"],
             ["Springen am 1. Januar in Garmisch",
              "ein Arbeitstag zwischen Feiertag und Wochenende",
              "ein Plan für das neue Jahr",
              "Geld für Alltagshilfen in der Pflege"],
             ["b", "d", "a", "c"],
             ["在……之间：b", "钱：d", "1. Januar：a", "计划：c"],
             instr="配对", gap=0)

# ---- G. dialogue ----
ddefs = [
    ("A2", "A", "tanze … mit，第一人称"),
    ("A2", "B", "machst，第二人称"),
    ("A2", "A", "schaue，第一人称"),
    ("B1", "A", "trinke，第一人称"),
    ("A2", "A", "schaue，第一人称"),
]
dnums = [reg_ex(lv, "对话", k, nt) for lv, k, nt in ddefs]
bf.head("G　DIALOG", 24, gap=5)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(dnums, ddefs)], gap=3)
bf.para(f"— Hallo, Lena! Tanzt du an Silvester in Berlin mit? — Ja! Am 31. Dezember ({dnums[0]})___ ich in Berlin mit. — Und was ({dnums[1]})___ du am 1. Januar? — Ich ({dnums[2]})___ das Neujahrsspringen im Fernsehen. — Und am Samstag? — Da ({dnums[3]})___ ich einen heißen Tee zu Hause. — Und am Sonntag? — Da ({dnums[4]})___ ich das Darts-Finale.", 19.5, gap=3)
bf.bridge("选项：", gap=3)
for n, opts in zip(dnums, [
    "A. tanze … mit · B. tanzt … mit · C. tanzen … mit",
    "A. mache · B. machst · C. macht",
    "A. schaue · B. schaust · C. schaut",
    "A. trinke · B. trinkst · C. trinkt",
    "A. schaue · B. schaust · C. schaut",
]):
    bf.para(f"{n}. {opts}", 18.5, "sans", False, INK, 1.32, 0)
bf.end_report()

# ---- P8 image: darts, col 3 below the battery ----
wy = 1650
iy8 = bf.y + 12
ih8 = min(140, (wy - 14) - (iy8 + 72))
print("P8 image height", ih8)
image(p, "darts.jpg", COLX[3], iy8, CW, ih8)
cy8 = caption(p, COLX[3], iy8 + ih8, CW,
              "靶上的飞镖：飞镖决赛1月3日在伦敦举行。",
              "照片：Nick2024a — CC0")
print("P8 battery ends col3", bf.y, "| image ends", cy8)

# ---- writing strip ----
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
n150 = reg_ex("B1", "写作", "offene Aufgabe", "自由评分")
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, f"{n150}. H　SCHREIBEN", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Schreiben Sie einen kurzen Text (80 bis 100 Wörter): «Meine Silvesterwoche». Erzählen Sie: Feiern Sie an Silvester? Schauen Sie Sport? Was ist Ihr Vorsatz für 2027? Mit wem feiern Sie? Schreiben Sie auch einen Satz über das neue Jahr! Die besten Texte drucken wir in VOL.11 (Seite 7, «Leserbriefe»).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
MUSTER_TEXT = ("Am Montag, dem 28. Dezember, springen die Frauen in Oberstdorf. Am Dienstag kommen die Sternsinger nach Münster. Am Donnerstag ist Silvester. In Berlin tanzen wir am Brandenburger Tor und schauen um Mitternacht das Feuerwerk. Am Freitag, dem 1. Januar, ist Neujahr. Wir schlafen lange und schauen das Neujahrsspringen im Fernsehen. Am Sonntag ist das Darts-Finale in London. Und am Samstag gehen wir spazieren und trinken heißen Tee. Mein Vorsatz für 2027 ist klein und klar: Ich lerne jeden Tag zehn Minuten Deutsch und laufe zweimal pro Woche. Ich wünsche allen ein frohes neues Jahr mit viel Musik und wenig Stress.")
_muster_lines = len(wrap(MUSTER_TEXT, "serif", False, 21, mw2 - 44))
_mbox_h = 74 + _muster_lines * 21 * 1.42 + 26
p.rect(mx2, wy, mw2, _mbox_h, fill=BOX)
p.text(mx2 + 22, wy + 38, "MUSTER　范文（100词）", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 74, MUSTER_TEXT, 21, "serif", False, INK, mw2 - 44, 1.42)

# ---- keys ----
ky = wy + _mbox_h + 20
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANTWORTEN　全部答案及简要注释（第1–8版）", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— 第{pg}版 —", 17, "sans", True, OLIVE, 1.28, 2)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"]:
            s += f" ({e['note']})"
        parts.append(s)
    kf.para(" · ".join(parts), 13.0, "sans", False, INK, 1.22, 6)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-uebungen.svg")
print("P8 saved, TOTAL exercises:", len(REG))
