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
p.band("ÜBUNGEN & ANTWORTEN　Ejercicios y respuestas", "Die Lucerna", "SCHLUSSTEST　Prueba final　Alle Antworten unten auf dieser Seite　Todas las respuestas al final de esta página")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "A", "singt … mit 3. Person"),
    ("A2", "A", "schließen 3. Person Plural"),
    ("A2", "A", "trinkt 3. Person"),
    ("A2", "B", "schaut 3. Person"),
    ("A2", "A", "beginnt 3. Person"),
    ("A2", "A", "springen 3. Person Plural"),
    ("A2", "A", "steigt 3. Person"),
    ("A2", "B", "denkt … nach 3. Person"),
]
cnums = [reg_ex(lv, "Texto con huecos", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　LÜCKENTEXT", 24)
bf.para(f"Lena freut sich auf Weihnachten. Am Mittwoch ({cnums[0]})___ sie im Stadion mit. An Heiligabend ({cnums[1]})___ die Geschäfte um 14 Uhr. Am Donnerstag ({cnums[2]})___ sie einen Glühwein zu Hause. Am Freitag ({cnums[3]})___ sie „Aschenbrödel“ im Fernsehen. Am Sonntag ({cnums[4]})___ die Vierschanzentournee in Oberstdorf. Die Frauen ({cnums[5]})___ erstmals überall mit. Im Januar ({cnums[6]})___ der Mindestlohn — Lena ({cnums[7]})___ über das neue Jahr nach. Am Montag war die längste Nacht.", 19.5)
bf.bridge("Opciones:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. singt … mit · B. singen … mit · C. sang … mit",
    "A. schließen · B. schließt · C. schlossen",
    "A. trinkt · B. trinken · C. trank",
    "A. sehen · B. schaut · C. sah",
    "A. beginnt · B. beginnen · C. begann",
    "A. springen · B. springt · C. sprangen",
    "A. steigt · B. steigen · C. stieg",
    "A. denken · B. denkt · C. dachte",
]):
    badge_opt(bf, lv, n, opts)

# ---- B. general MC ----
bf.head("B　WISSENSFRAGEN", 24)
bf.ex("B1", "Opción múltiple", "B", "23. Dezember",
      "Deutschland singt am... A. 21. Dezember · B. 23. Dezember · C. 24. Dezember", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "C", "21. Dezember",
      "Die Wintersonnenwende ist am... A. 20. Dezember · B. 24. Dezember · C. 21. Dezember", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "B", "4,60 Euro",
      "Glühwein kostet im Schnitt... A. 3 Euro · B. 4,60 Euro · C. 7 Euro", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "14 Uhr",
      "Die Geschäfte schließen an Heiligabend um... A. 18 Uhr · B. 14 Uhr · C. 20 Uhr", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "B", "Anpassungskrise",
      "Das Wort des Jahres 2026 heißt... A. Ragebait · B. Anpassungskrise · C. Peak", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "44 von 83 Stimmen",
      "Siegmund bekam in Sachsen-Anhalt... A. 39 Stimmen · B. 44 von 83 Stimmen · C. 42 Stimmen", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "B", "Ragebait",
      "Das Jugendwort 2026 heißt... A. Peak · B. Ragebait · C. Crashout", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "27. Dezember",
      "Die Vierschanzentournee beginnt am... A. 23. Dezember · B. 27. Dezember · C. 8. Januar", size=20.5, gap=3)

# ---- C. reading ----
bf.head("C　LESEVERSTEHEN", 24)
bf.para("Familie Berger aus Stuttgart hat eine volle Weihnachtswoche. Am Mittwoch, dem 23. Dezember, singt die Familie im Stadion mit. Am Donnerstag, dem 24. Dezember, ist Heiligabend — die Geschäfte schließen um 14 Uhr. Am Freitag, dem 25. Dezember, schaut die Familie „Aschenbrödel“. Am Sonntag, dem 27. Dezember, beginnt die Vierschanzentournee. „Eine schöne, volle Woche“, sagt Frau Berger.", 19.5)
bf.ex("B1", "Opción múltiple", "A", "im Stadion singen",
      "Was macht die Familie am Mittwoch, dem 23. Dezember? A. Sie singt im Stadion mit. · B. Sie fährt Ski. · C. Sie kauft einen Baum.", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "14 Uhr",
      "Wann schließen die Geschäfte an Heiligabend? A. um 18 Uhr · B. um 14 Uhr · C. um 20 Uhr", size=20.5, gap=3)
bf.ex("A2", "Opción múltiple", "B", "Aschenbrödel",
      "Was schaut die Familie am Freitag? A. Darts · B. „Aschenbrödel“ · C. Fußball", size=20.5, gap=3)
bf.ex("B1", "Opción múltiple", "A", "„Schöne, volle Woche“",
      "Was sagt Frau Berger über die Woche? A. „Eine schöne, volle Woche.“ · B. „Eine lange Woche.“ · C. „Eine kalte Woche.“", size=20.5, gap=3)

# ---- D. sentence building ----
bf.head("D　SÄTZE BAUEN", 24)
bf.ex("A2", "Construcción de oraciones", "Deutschland singt am 23. Dezember im Stadion.", "Subjekt-Verb-Objekt",
      "Deutschland / singt / am 23. Dezember / im Stadion → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("A2", "Construcción de oraciones", "Wir singen am Mittwoch im Stadion mit.", "trennbar: mit-",
      "wir / singen / im Stadion / am Mittwoch / mit → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("B1", "Construcción de oraciones", "Am 21. Dezember ist die Wintersonnenwende.", "Verb an 2. Stelle",
      "am 21. Dezember / ist / die Wintersonnenwende → ___", instr="Ordena", size=20.5, gap=3)
bf.ex("B1", "Construcción de oraciones", "Die Familie geht an Heiligabend in die Kirche.", "Subjekt-Verb-Objekt",
      "die Familie / geht / an Heiligabend / in die Kirche → ___", instr="Ordena", size=20.5, gap=3)

# ---- E. paraphrase (Umschreiben) ----
bf.head("E　SÄTZE UMSCHREIBEN", 24)
bf.ex("A2", "Reescritura", "Am 23. Dezember singt Deutschland im Stadion.", "Zeit zuerst",
      "Deutschland singt am 23. Dezember im Stadion. (Beginnen Sie mit „Am 23. Dezember ...“)", instr="Reescribe", size=20.5, gap=3)
bf.ex("A2", "Reescritura", "Am 24. Dezember ist Heiligabend.", "Zeit zuerst",
      "Heiligabend ist am 24. Dezember. (Beginnen Sie mit „Am 24. Dezember ...“)", instr="Reescribe", size=20.5, gap=3)
bf.ex("B1", "Reescritura", "Das Lied wird am 23. Dezember im Stadion gesungen.", "Passiv: wird + gesungen",
      "Alle singen das Lied am 23. Dezember im Stadion. (Schreiben Sie den Satz im Passiv.)", instr="Reescribe", size=20.5, gap=3)
bf.ex("B1", "Reescritura", "Am 1. Januar 2027 steigt der Mindestlohn.", "Zeit zuerst",
      "Der Mindestlohn steigt ab 1. Januar 2027. (Beginnen Sie mit „Am 1. Januar 2027 ...“)", instr="Reescribe", size=20.5, gap=3)

# ---- F. matching ----
bf.head("F　WÖRTER PAAREN", 24, gap=5)
bf.match_set("B1", "Emparejamiento",
             ["das Weihnachtssingen", "der Entlastungsbetrag", "die Wintersonnenwende", "das Ragebait"],
             ["die längste Nacht des Jahres",
              "Tausende singen im Stadion",
              "ein Köder für Wut im Netz",
              "Geld für Alltagshilfen"],
             ["b", "d", "a", "c"],
             ["Singen: b", "Geld: d", "längste Nacht: a", "Köder: c"],
             instr="Relaciona", gap=0)

# ---- G. dialogue ----
ddefs = [
    ("A2", "A", "singe … mit 1. Person"),
    ("A2", "B", "machst 2. Person"),
    ("A2", "A", "schaue 1. Person"),
    ("B1", "A", "trinke 1. Person"),
    ("A2", "A", "schaue 1. Person"),
]
dnums = [reg_ex(lv, "Diálogo", k, nt) for lv, k, nt in ddefs]
bf.head("G　DIALOG", 24, gap=5)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(dnums, ddefs)], gap=3)
bf.para(f"— Hallo, Lena! Singst du im Stadion mit? — Ja, am Mittwoch! Am 23. Dezember ({dnums[0]})___ ich im Stadion mit. — Und was ({dnums[1]})___ du an Heiligabend? — Ich ({dnums[2]})___ „Aschenbrödel“ im Fernsehen. — Und am Freitag? — Da ({dnums[3]})___ ich einen Glühwein zu Hause. — Und am Sonntag? — Da ({dnums[4]})___ ich die Vierschanzentournee.", 19.5, gap=3)
bf.bridge("Opciones:", gap=3)
for n, opts in zip(dnums, [
    "A. singe … mit · B. singst … mit · C. singen … mit",
    "A. mache · B. machst · C. macht",
    "A. schaue · B. schaust · C. schaut",
    "A. trinke · B. trinkst · C. trinkt",
    "A. schaue · B. schaust · C. schaut",
]):
    bf.para(f"{n}. {opts}", 18.5, "sans", False, INK, 1.32, 0)
bf.end_report()

# ---- P8 image: football 1905, col 3 below the battery ----
wy = 1650
iy8 = bf.y + 12
ih8 = min(140, (wy - 14) - (iy8 + 72))
print("P8 image height", ih8)
image(p, "fussball1905.jpg", COLX[3], iy8, CW, ih8)
cy8 = caption(p, COLX[3], iy8 + ih8, CW,
              "Fußball 1905: Schweiz gegen Frankreich — Winterpause gab es damals nicht.",
              "Foto: unbekannter Fotograf, 1905 — public domain")
print("P8 battery ends col3", bf.y, "| image ends", cy8)

# ---- writing strip ----
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "Redacción", "offene Aufgabe", "frei bewerten")
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, "H　SCHREIBEN", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Schreiben Sie einen kurzen Text (80 bis 100 Wörter): «Meine Weihnachtswoche». Erzählen Sie: Singen Sie im Stadion mit? Was machen Sie an Heiligabend? Welchen Sport schauen Sie? Mit wem? Schreiben Sie auch einen Satz über das neue Jahr! Die besten Texte drucken wir in einer nächsten Ausgabe (Seite 7, «Leserbriefe»).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
MUSTER_TEXT = ("Am Montag, dem 21. Dezember, ist die längste Nacht des Jahres. Am Mittwoch, dem 23. Dezember, singt Deutschland im Stadion. In Düsseldorf werden mehr als 40.000 Menschen erwartet. Am Donnerstag, dem 24. Dezember, ist Heiligabend. Die Geschäfte schließen um 14 Uhr. Am Freitag und am Samstag sind Feiertage. Wir trinken Glühwein und schauen Aschenbrödel im Fernsehen. Am Sonntag, dem 27. Dezember, beginnt die Vierschanzentournee in Oberstdorf. Die Frauen springen erstmals an allen vier Orten mit. Ich wünsche allen ein frohes Fest und ein gutes neues Jahr mit viel Musik. Und am 29. Dezember kommen die Sternsinger nach Münster in Westfalen.")
# box height from the measured line count: the fixed 300px box let the last
# line ("Glühwein.") cross the keys rule (occlusion LINEX, 2026-11-30).
_muster_lines = len(wrap(MUSTER_TEXT, "serif", False, 21, mw2 - 44))
_mbox_h = 74 + _muster_lines * 21 * 1.42 + 26
p.rect(mx2, wy, mw2, _mbox_h, fill=BOX)
p.text(mx2 + 22, wy + 38, "MUSTER　Texto modelo (100 palabras)", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 74, MUSTER_TEXT, 21, "serif", False, INK, mw2 - 44, 1.42)

# ---- keys ----
ky = wy + _mbox_h + 20
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANTWORTEN　TODAS LAS RESPUESTAS CON NOTAS BREVES (PÁGINAS 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— SEITE {pg} —", 17, "sans", True, OLIVE, 1.28, 2)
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
