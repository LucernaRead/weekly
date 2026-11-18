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
p.band("ÜBUNGEN & ANTWORTEN　Exercices et réponses", "Die Lucerna", "SCHLUSSTEST　Test final　Alle Antworten unten auf dieser Seite Réponses en bas de cette page")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "A", "zündet…an (3e pers. sg.)"),
    ("A2", "A", "öffnet (3e pers. sg.)"),
    ("A2", "B", "backt (3e pers. sg.)"),
    ("A2", "A", "schreibt (3e pers. sg.)"),
    ("A2", "B", "schaut (3e pers. sg.)"),
    ("A2", "A", "kommt (3e pers. sg.)"),
    ("A2", "A", "trinkt (3e pers. sg.)"),
    ("A2", "B", "denkt … nach (3e pers. sg.)"),
]
cnums = [reg_ex(lv, "texte à trous", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　LÜCKENTEXT　Texte à trous", 24)
bf.para(f"Lena freut sich auf die Adventswoche. Am Sonntag ({cnums[0]})___ sie die erste Kerze an. Am Dienstag ({cnums[1]})___ sich das erste Türchen. Am Mittwoch ({cnums[2]})___ sie Plätzchen und ({cnums[3]})___ ihren Wunschzettel. Am Donnerstag ({cnums[4]})___ sie Leverkusen in Zagreb im Fernsehen. Der Nikolaus ({cnums[5]})___ am 6. Dezember. Die Märkte sind am Sonntag geöffnet — Lena ({cnums[6]})___ einen Glühwein und ({cnums[7]})___ über den Haushalt nach. Am Freitag stimmt der Bundestag über den Haushalt ab.", 19.5)
bf.bridge("Choix :")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. zündet … an · B. zünden … an · C. zündete … an",
    "A. öffnet · B. öffnen · C. öffnete",
    "A. backen · B. backt · C. backte",
    "A. schreibt · B. schreiben · C. schrieb",
    "A. sehen · B. schaut · C. sah",
    "A. kommt · B. kommen · C. kam",
    "A. trinkt · B. trinken · C. trank",
    "A. denken · B. denkt · C. dachte",
]):
    badge_opt(bf, lv, n, opts)

# ---- B. general MC ----
bf.head("B　WISSENSFRAGEN　Quiz", 24)
bf.ex("B1", "choix multiple", "B", "Premier Avent : 29 nov.",
      "Der erste Advent ist am... A. 22. November · B. 29. November · C. 6. Dezember", size=20.5, gap=3)
bf.ex("A2", "choix multiple", "B", "L'Allemagne bat la Serbie 3-1",
      "Deutschland gewann in Belgrad gegen Serbien mit... A. 1:3 · B. 3:1 · C. 2:2", size=20.5, gap=3)
bf.ex("B1", "choix multiple", "B", "Marché de Dresde : 25 novembre",
      "Der Striezelmarkt in Dresden öffnet am... A. 16. November · B. 25. November · C. 27. November", size=20.5, gap=3)
bf.ex("B1", "choix multiple", "A", "Prologue : 17h30",
      "Das Christkind spricht den Prolog um... A. 17.30 Uhr · B. 19.00 Uhr · C. 21.00 Uhr", size=20.5, gap=3)
bf.ex("A2", "choix multiple", "B", "Vote du budget le 27 novembre",
      "Der Bundestag stimmt über den Haushalt 2027 ab am... A. 17. November · B. 27. November · C. 29. November", size=20.5, gap=3)
bf.ex("A2", "choix multiple", "B", "Taxe électricité : 2,05 centimes",
      "Die Stromsteuer für Haushalte beträgt... A. 0,1 Cent · B. 2,05 Cent · C. 5,4 Cent", size=20.5, gap=3)
bf.ex("B1", "choix multiple", "B", "Saint Nicolas vient dans la nuit du 5 au 6 décembre",
      "Der Nikolaus kommt... A. am 25. Dezember · B. in der Nacht vom 5. auf den 6. Dezember · C. am 1. Dezember", size=20.5, gap=3)
bf.ex("A2", "choix multiple", "B", "La couronne a quatre bougies",
      "Wie viele Kerzen hat ein Adventskranz? A. drei · B. vier · C. 24", size=20.5, gap=3)

# ---- C. reading ----
bf.head("C　LESEVERSTEHEN　Lecture", 24)
bf.para("Familie Berger aus Stuttgart hat eine volle Adventswoche. Am Sonntag, dem 29. November, zündet die Familie die erste Kerze an. Am Dienstag, dem 1. Dezember, öffnet sie das erste Türchen. Am Dienstag, dem 24. November, schaut sie Leipzig gegen Lens im Fernsehen. Am Donnerstag trinkt Herr Berger einen Glühwein auf dem Weihnachtsmarkt. Am Freitag stimmt der Bundestag über den Haushalt ab. „Eine schöne, volle Woche“, sagt Frau Berger.", 19.5)
bf.ex("B1", "choix multiple", "A", "Allumer la première bougie dimanche",
      "Was zündet die Familie am Sonntag an? A. die erste Kerze · B. den Adventskalender · C. einen Weihnachtsbaum", size=20.5, gap=3)
bf.ex("A2", "choix multiple", "B", "Première petite porte : 1er décembre",
      "Wann öffnet die Familie das erste Türchen? A. am 29. November · B. am 1. Dezember · C. am 6. Dezember", size=20.5, gap=3)
bf.ex("A2", "choix multiple", "B", "Leipzig contre Lens mardi",
      "Was schaut die Familie am Dienstag? A. Arsenal gegen Dortmund · B. Leipzig gegen Lens · C. Bayern gegen Köln", size=20.5, gap=3)
bf.ex("B1", "choix multiple", "B", "Vin chaud au marché de Noël jeudi",
      "Was macht Herr Berger am Donnerstag? A. Er backt Plätzchen. · B. Er trinkt einen Glühwein auf dem Weihnachtsmarkt. · C. Er schreibt einen Wunschzettel.", size=20.5, gap=3)

# ---- D. sentence building ----
bf.head("D　SÄTZE BAUEN　Phrases", 24)
bf.ex("A2", "phrases à construire", "Der erste Advent ist am 29. November.", "sujet-verbe",
      "der erste Advent / ist / am 29. November → ___", instr="Faites des phrases", size=20.5, gap=3)
bf.ex("A2", "phrases à construire", "Wir zünden am Sonntag die erste Kerze an.", "verbe séparable anzünden",
      "wir / zünden / die erste Kerze / am Sonntag / an → ___", instr="Faites des phrases", size=20.5, gap=3)
bf.ex("B1", "phrases à construire", "Am 1. Dezember öffnet sich das erste Türchen.", "temps, verbe en 2e place",
      "am 1. Dezember / öffnet sich / das erste Türchen → ___", instr="Faites des phrases", size=20.5, gap=3)
bf.ex("B1", "phrases à construire", "Die Familie geht am Sonntag auf den Weihnachtsmarkt.", "ordre sujet-verbe-objet",
      "die Familie / geht / am Sonntag / auf den Weihnachtsmarkt → ___", instr="Faites des phrases", size=20.5, gap=3)

# ---- E. translation ----
bf.head("E　ÜBERSETZEN　Traduction", 24)
bf.ex("A2", "traduction", "Le premier dimanche de l'Avent est le 29 novembre.", "Advent = l'Avent",
      "Der erste Advent ist am 29. November. (Traduisez en français)", instr="Traduisez en français", size=20.5, gap=3)
bf.ex("A2", "traduction", "Les marchés de Noël sont déjà ouverts partout.", "überall = partout",
      "Die Märkte sind überall geöffnet. (Traduisez en français)", instr="Traduisez en français", size=20.5, gap=3)
bf.ex("B1", "traduction", "J'allume la première bougie.", "anzünden = allumer",
      "Ich zünde die erste Kerze an. (Traduisez en français)", instr="Traduisez en français", size=20.5, gap=3)
bf.ex("B1", "traduction", "Am 1. Dezember öffne ich das erste Türchen.", "ouvrir une petite porte = das Türchen öffnen",
      "Le 1er décembre, j'ouvre la première petite porte. (Traduisez en allemand.)", instr="Traduisez en allemand", size=20.5, gap=3)

# ---- F. matching ----
bf.head("F　WÖRTER PAAREN　Associations", 22, gap=5)  # W48 fr: @24pt 444.5px > column 422.5px (HEAD TOO WIDE); @22pt fits (W47 fr precedent)
bf.match_set("B1", "associations",
             ["der Adventskranz", "das Türchen", "der Stollen", "der Prolog"],
             ["das Gedicht, mit dem das Christkind den Markt eröffnet",
              "der Kranz mit vier Kerzen für die Adventssonntage",
              "der berühmte Weihnachtskuchen aus Dresden",
              "das kleine Fenster im Adventskalender, hinter dem eine Überraschung wartet"],
             ["b", "d", "c", "a"],
             ["Adventskranz=couronne de l'Avent b", "Türchen=petite porte d", "Stollen=Stollen c", "Prolog=prologue a"],
             instr="Associez les mots", gap=0)

# ---- G. dialogue ----
ddefs = [
    ("A2", "A", "öffne (1re pers. sg.)"),
    ("A2", "B", "machst (2e pers. sg.)"),
    ("A2", "A", "schaue (1re pers. sg.)"),
    ("B1", "A", "backe (1re pers. sg.)"),
    ("A2", "A", "gehe (1re pers. sg.)"),
]
dnums = [reg_ex(lv, "dialogue à compléter", k, nt) for lv, k, nt in ddefs]
bf.head("G　DIALOG　Dialogue", 24, gap=5)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(dnums, ddefs)], gap=3)
bf.para(f"— Hallo, Lena! Zündest du die erste Kerze an? — Ja, am Sonntag! Am 1. Dezember ({dnums[0]})___ ich das erste Türchen. — Und was ({dnums[1]})___ du am Dienstag, dem 24. November? — Ich ({dnums[2]})___ Leipzig gegen Lens im Fernsehen. — Und am Freitag? — Da ({dnums[3]})___ ich Plätzchen mit meiner Familie. — Und am Sonntag? — Da ({dnums[4]})___ ich auf den Weihnachtsmarkt und trinke einen Glühwein.", 19.5, gap=3)
bf.bridge("Choix :", gap=3)
for n, opts in zip(dnums, [
    "A. öffne · B. öffnest · C. öffnen",
    "A. mache · B. machst · C. macht",
    "A. schaue · B. schaust · C. schaut",
    "A. backe · B. backst · C. backt",
    "A. gehe · B. gehst · C. geht",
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
              "Fußball 1905: Schweiz gegen Frankreich.",
              "Foto: unbekannter Fotograf, 1905 — public domain")
print("P8 battery ends col3", bf.y, "| image ends", cy8)

# ---- writing strip ----
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "rédaction", "Exercice libre — suivez les points de l'encadré d'écriture", "Noté selon les points indiqués")
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, "H　SCHREIBEN　Rédaction", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Schreiben Sie einen kurzen Text (80 bis 100 Wörter): «Meine Adventswoche». Erzählen Sie: Was zünden Sie an? Welche Spiele schauen Sie? Mit wem? Schreiben Sie auch einen Satz über den Haushalt oder die Stromsteuer! Die besten Texte drucken wir in VOL.6 (Seite 7, «Leserbriefe»).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 196, "Écrivez en allemand, 80 à 100 mots : « Ma semaine de l'Avent ». Dites quelles bougies vous allumez, quels matches vous regardez et avec qui — et ajoutez une phrase sur le budget ou la taxe sur l'électricité.", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
p.rect(mx2, wy, mw2, 300, fill=BOX)
p.text(mx2 + 22, wy + 38, "MUSTER　Texte modèle (87 mots)", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 74, "In dieser Woche zünde ich die erste Kerze an. Am Sonntag, dem 29. November, ist der erste Advent. Am Dienstag, dem 1. Dezember, öffne ich das erste Türchen meines Adventskalenders. Am Dienstag, dem 24. November, schaue ich mit meiner Familie Leipzig gegen Lens im Fernsehen. Am Donnerstag trinke ich einen Glühwein auf dem Weihnachtsmarkt. Am Freitag stimmt der Bundestag über den Haushalt ab: 560,9 Milliarden Euro. Die Stromsteuer bleibt offen — das finde ich schade. Am Sonntag gehe ich wieder auf den Weihnachtsmarkt. Die Woche macht Spaß!", 21, "serif", False, INK, mw2 - 44, 1.42)

# ---- keys ----
ky = wy + 320
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANTWORTEN　Toutes les réponses avec notes (pages 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Page {pg} —", 16, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"]:
            s += f" ({e['note']})"
        parts.append(s)
    kf.para("·".join(parts), 13.25, "sans", False, INK, 1.18, 4)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-uebungen.svg")
print("P8 saved, TOTAL exercises:", len(REG))
