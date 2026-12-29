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
p.band("ÜBUNGEN & ANTWORTEN　Exercices et réponses", "Die Lucerna", "SCHLUSSTEST　Test final　Alle Antworten unten auf dieser Seite　Toutes les réponses en bas de cette page")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "A", "die Schule beginnt : 3e personne du singulier"),
    ("A2", "A", "die Sternsinger kommen : 3e personne du pluriel"),
    ("A2", "A", "Lena hat frei : 3e personne du singulier"),
    ("A2", "B", "sie schaut : 3e personne du singulier"),
    ("A2", "A", "der Mindestlohn steigt : 3e personne"),
    ("A2", "A", "sie nimmt sich vor : verbe à particule séparable"),
    ("A2", "A", "die Bundesliga beginnt : 3e personne"),
    ("A2", "B", "sie wünscht allen : 3e personne"),
]
cnums = [reg_ex(lv, "Texte à trous", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　LÜCKENTEXT", 24)
bf.para(f"Lena kommt aus den Ferien zurück. Am Montag ({cnums[0]})___ ihre Schule wieder. Am Mittwoch ({cnums[1]})___ die Sternsinger an ihre Tür. Lena wohnt in Bayern und ({cnums[2]})___ am 6. Januar frei. Am Donnerstag ({cnums[3]})___ sie einen neuen Film im Kino. Im Januar ({cnums[4]})___ der Mindestlohn. Lena ({cnums[5]})___ sich vor, weniger Handy zu nutzen. Am Freitag ({cnums[6]})___ die Bundesliga wieder. Sie ({cnums[7]})___ allen ein frohes neues Jahr.", 19.5)
bf.bridge("Choix :")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. beginnt · B. beginnen · C. begann",
    "A. kommen · B. kommt · C. kamen",
    "A. hat · B. haben · C. hatte",
    "A. sehen · B. schaut · C. sah",
    "A. steigt · B. steigen · C. stieg",
    "A. nimmt … vor · B. nehmen … vor · C. nahm … vor",
    "A. beginnt · B. beginnen · C. begann",
    "A. wünschen · B. wünscht · C. wünschte",
]):
    badge_opt(bf, lv, n, opts)

# ---- B. general MC ----
bf.head("B　WISSENSFRAGEN", 24)
bf.ex("B1", "Choix multiple", "B", "6. Januar",
      "Heilige Drei Könige ist am... A. 4. Januar · B. 6. Januar · C. 8. Januar", size=20.5, gap=3)
bf.ex("A2", "Choix multiple", "C", "trois Länder",
      "Feiertag am 6. Januar in... A. sechzehn Ländern · B. acht Ländern · C. drei Ländern", size=20.5, gap=3)
bf.ex("B1", "Choix multiple", "B", "14,60 Euro",
      "Der Mindestlohn ab 2027: A. 13,90 Euro · B. 14,60 Euro · C. 66,80 Euro", size=20.5, gap=3)
bf.ex("A2", "Choix multiple", "B", "Arbeitsort",
      "Am 6. Januar zählt... A. der Wohnort · B. der Arbeitsort · C. das Wetter", size=20.5, gap=3)
bf.ex("B1", "Choix multiple", "B", "Leverkusen",
      "In der Bundesliga führt... A. Bayern · B. Leverkusen · C. Dortmund", size=20.5, gap=3)
bf.ex("A2", "Choix multiple", "B", "Neun-Darter",
      "Schindler warf den ersten deutschen... A. Siebener · B. Neun-Darter · C. Pfeil", size=20.5, gap=3)
bf.ex("B1", "Choix multiple", "B", "moins de stress",
      "Vorsatz Nummer eins: A. mehr Handy · B. weniger Stress · C. mehr Arbeit", size=20.5, gap=3)
bf.ex("A2", "Choix multiple", "B", "8. Januar",
      "Die Bundesliga beginnt wieder am... A. 6. Januar · B. 8. Januar · C. 13. Januar", size=20.5, gap=3)

# ---- C. reading ----
bf.head("C　LESEVERSTEHEN", 24)
bf.para("Familie Berger wohnt in Stuttgart, in Baden-Württemberg. Am Montag, dem 4. Januar, haben die Kinder noch Ferien. Am Mittwoch, dem 6. Januar, ist Feiertag — die Sternsinger kommen an die Tür und schreiben mit Kreide 20*C+M+B+27. Am Donnerstag geht die Familie ins Kino und schaut „Fjord“. Am Freitag beginnt die Bundesliga. „Ein gutes neues Jahr“, sagt Frau Berger.", 19.5)
bf.ex("B1", "Choix multiple", "A", "encore en vacances",
      "Was ist am Montag bei Familie Berger? A. Die Kinder haben noch Ferien. · B. Die Schule beginnt. · C. Die Bundesliga beginnt.", size=20.5, gap=3)
bf.ex("A2", "Choix multiple", "B", "Sternsinger",
      "Wer kommt am Mittwoch an die Tür? A. der Butler · B. die Sternsinger · C. die DJs", size=20.5, gap=3)
bf.ex("A2", "Choix multiple", "B", "Fjord",
      "Was schaut die Familie am Donnerstag? A. Darts · B. „Fjord“ · C. Handball", size=20.5, gap=3)
bf.ex("B1", "Choix multiple", "A", "„Ein gutes neues Jahr“",
      "Was sagt Frau Berger? A. „Ein gutes neues Jahr.“ · B. „Weniger Stress.“ · C. „Guten Rutsch.“", size=20.5, gap=3)

# ---- D. sentence building ----
bf.head("D　SÄTZE BAUEN", 24)
bf.ex("A2", "Construction", "Die Schule beginnt am 4. Januar wieder.", "verbe en 2e place",
      "die Schule / beginnt / am 4. Januar / wieder → ___", instr="Ordonner", size=20.5, gap=3)
bf.ex("A2", "Construction", "Wir kommen am Montag aus den Ferien zurück.", "séparable : zurück-",
      "wir / kommen / am Montag / aus den Ferien / zurück → ___", instr="Ordonner", size=20.5, gap=3)
bf.ex("B1", "Construction", "Am 6. Januar haben drei Länder frei.", "verbe en 2e place",
      "am 6. Januar / haben / drei Länder / frei → ___", instr="Ordonner", size=20.5, gap=3)
bf.ex("B1", "Construction", "Die Kinder sammeln an den Türen Geld.", "sujet-verbe-objet",
      "die Kinder / sammeln / an den Türen / Geld → ___", instr="Ordonner", size=20.5, gap=3)

# ---- E. paraphrase (Umschreiben) ----
bf.head("E　SÄTZE UMSCHREIBEN", 24)
bf.ex("A2", "Réécrire", "Am 4. Januar beginnt die Schule wieder.", "le temps d’abord",
      "Die Schule beginnt am 4. Januar wieder. (Beginnen Sie mit „Am 4. Januar ...“)", instr="Réécrire", size=20.5, gap=3)
bf.ex("A2", "Réécrire", "Am 6. Januar ist Heilige Drei Könige.", "le temps d’abord",
      "Heilige Drei Könige ist am 6. Januar. (Beginnen Sie mit „Am 6. Januar ...“)", instr="Réécrire", size=20.5, gap=3)
bf.ex("B1", "Réécrire", "Der Segen wird von den Kindern an die Tür geschrieben.", "passif : wird + geschrieben",
      "Die Kinder schreiben den Segen an die Tür. (Schreiben Sie den Satz im Passiv.)", instr="Réécrire", size=20.5, gap=3)
bf.ex("B1", "Réécrire", "Am 8. Januar beginnt die Bundesliga wieder.", "le temps d’abord",
      "Die Bundesliga beginnt am 8. Januar wieder. (Beginnen Sie mit „Am 8. Januar ...“)", instr="Réécrire", size=20.5, gap=3)

# ---- F. matching ----
bf.head("F　WÖRTER PAAREN", 24, gap=5)
bf.match_set("B1", "Association",
             ["der Feiertag", "der Arbeitsort", "die Kreide", "der Vorsatz"],
             ["man schreibt damit an die Tür",
              "ein Tag, an dem man nicht arbeitet",
              "ein Plan für das neue Jahr",
              "der Ort, an dem man arbeitet"],
             ["b", "d", "a", "c"],
             ["ne pas travailler : b", "lieu de travail : d", "porte : a", "projet : c"],
             instr="Associer", gap=0)

# ---- G. dialogue ----
ddefs = [
    ("A2", "A", "ich komme zurück : 1re personne, séparable"),
    ("A2", "B", "was machst du : 2e personne"),
    ("A2", "A", "ich schaue : 1re personne du singulier"),
    ("B1", "A", "ich trinke : 1re personne du singulier"),
    ("A2", "A", "ich schaue : 1re personne du singulier"),
]
dnums = [reg_ex(lv, "Dialogue", k, nt) for lv, k, nt in ddefs]
bf.head("G　DIALOG", 24, gap=5)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(dnums, ddefs)], gap=3)
bf.para(f"— Hallo, Lena! Kommst du am Montag aus den Ferien zurück? — Ja! Am 4. Januar ({dnums[0]})___ ich zurück. — Und was ({dnums[1]})___ du am 6. Januar? — Ich habe frei und ({dnums[2]})___ das Dreikönigsspringen im Fernsehen. — Und am Donnerstag? — Da ({dnums[3]})___ ich einen heißen Tee im Kino. — Und am Freitag? — Da ({dnums[4]})___ ich die Bundesliga.", 19.5, gap=3)
bf.bridge("Choix :", gap=3)
for n, opts in zip(dnums, [
    "A. komme … zurück · B. kommst … zurück · C. kommen … zurück",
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
              "Pfeile in der Scheibe: Schindlers Neun-Darter war der erste eines Deutschen bei einer WM.",
              "Photo : Nick2024a — CC0")
print("P8 battery ends col3", bf.y, "| image ends", cy8)

# ---- writing strip ----
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
n150 = reg_ex("B1", "Écriture", "offene Aufgabe", "évaluation libre")
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, f"{n150}. H　SCHREIBEN", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Schreiben Sie einen kurzen Text (80 bis 100 Wörter): «Mein Start ins neue Jahr». Erzählen Sie: Wann beginnt Ihre Schule oder Arbeit? Haben Sie am 6. Januar frei? Schauen Sie Sport? Was ist Ihr Vorsatz für 2027? Schreiben Sie auch einen Satz über die Sternsinger! Die besten Texte drucken wir in VOL.12 (Seite 7, «Leserbriefe»).", 21.5, "serif", False, INK, ww, 1.45)
mx2, mw2 = span_x(2, 2)
MUSTER_TEXT = ("Am Montag, dem 4. Januar, beginnt meine Schule wieder. Ich stehe früh auf und packe meine Tasche. Am Mittwoch ist in Bayern Feiertag, aber ich wohne in Berlin und muss arbeiten. Trotzdem kommen die Sternsinger zu uns und schreiben mit Kreide über die Tür. Am Freitag schaue ich die Bundesliga: Dortmund spielt gegen Mainz. Am Samstag mache ich Sport und trinke keinen Alkohol, weil ich beim Dry January mitmache. Mein Vorsatz ist klein und klar: Ich lerne jeden Tag zehn Minuten Deutsch und laufe zweimal pro Woche. Ich wünsche allen ein frohes neues Jahr mit viel Musik und wenig Stress.")
_muster_lines = len(wrap(MUSTER_TEXT, "serif", False, 21, mw2 - 44))
_mbox_h = 74 + _muster_lines * 21 * 1.42 + 26
p.rect(mx2, wy, mw2, _mbox_h, fill=BOX)
p.text(mx2 + 22, wy + 38, "MUSTER　Texte modèle (100 mots)", 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 74, MUSTER_TEXT, 21, "serif", False, INK, mw2 - 44, 1.42)

# ---- keys ----
ky = wy + _mbox_h + 20
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANTWORTEN　TOUTES LES RÉPONSES AVEC DE COURTES EXPLICATIONS (PAGES 1–8)", 26, "sans", True, OLIVE)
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
