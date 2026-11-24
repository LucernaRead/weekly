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
p.band("ÜBUNGEN & ANTWORTEN　Exercícios e respostas", "Die Lucerna", "SCHLUSSTEST　Teste final　Alle Antworten unten auf dieser Seite Respostas no fim desta página")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "A", "zündet…an (3.ª pess. sg.)"),
    ("A2", "A", "öffnet (3.ª pess. sg.)"),
    ("A2", "A", "schneidet (terceira pessoa do singular)"),
    ("A2", "A", "schreibt (3.ª pess. sg.)"),
    ("A2", "B", "schaut (3.ª pess. sg.)"),
    ("A2", "A", "kommt (3.ª pess. sg.)"),
    ("A2", "A", "trinkt (3.ª pess. sg.)"),
    ("A2", "B", "denkt … nach (3.ª pess. sg.)"),
]
cnums = [reg_ex(lv, "texto com lacunas", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　LÜCKENTEXT　Lacunas", 24)
bf.para(f"Lena freut sich auf die Nikolauswoche. Am Sonntag ({cnums[0]})___ sie die zweite Kerze an. Am Dienstag ({cnums[1]})___ sich das erste Türchen. Am Freitag ({cnums[2]})___ sie Zweige für den Barbaratag und ({cnums[3]})___ ihren Wunschzettel. Am Freitagabend ({cnums[4]})___ sie Bayern gegen Paderborn im Fernsehen. Der Nikolaus ({cnums[5]})___ am 6. Dezember. Die Märkte sind am Sonntag geöffnet — Lena ({cnums[6]})___ einen Glühwein und ({cnums[7]})___ über den Haushalt nach. Am Mittwoch kommt voraussichtlich Spotify Wrapped.", 19.5)
bf.bridge("Opções:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. zündet … an · B. zünden … an · C. zündete … an",
    "A. öffnet · B. öffnen · C. öffnete",
    "A. schneidet · B. schneiden · C. schnitt",
    "A. schreibt · B. schreiben · C. schrieb",
    "A. sehen · B. schaut · C. sah",
    "A. kommt · B. kommen · C. kam",
    "A. trinkt · B. trinken · C. trank",
    "A. denken · B. denkt · C. dachte",
]):
    badge_opt(bf, lv, n, opts)

# ---- B. general MC ----
bf.head("B　WISSENSFRAGEN　Quiz", 24)
bf.ex("B1", "escolha múltipla", "B", "São Nicolau: 6 de dezembro",
      "Der Nikolaustag ist am... A. 1. Dezember · B. 6. Dezember · C. 13. Dezember", size=20.5, gap=3)
bf.ex("A2", "escolha múltipla", "B", "o segundo domingo do Advento é a 6 de dezembro",
      "Der zweite Advent ist am... A. 29. November · B. 6. Dezember · C. 1. Dezember", size=20.5, gap=3)
bf.ex("B1", "escolha múltipla", "C", "Hanukkah começa a 4 de dezembro",
      "Chanukka beginnt am... A. 6. Dezember · B. 12. Dezember · C. 4. Dezember", size=20.5, gap=3)
bf.ex("A2", "escolha múltipla", "B", "A coroa tem quatro velas",
      "Wie viele Kerzen hat ein Adventskranz? A. drei · B. vier · C. 24", size=20.5, gap=3)
bf.ex("B1", "escolha múltipla", "A", "Votação do orçamento: 27 nov.",
      "Der Bundestag stimmt über den Haushalt 2027 ab am... A. 27. November · B. 23. November · C. 6. Dezember", size=20.5, gap=3)
bf.ex("A2", "escolha múltipla", "B", "Imposto elétrico: 2,05 cêntimos",
      "Die Stromsteuer für Haushalte beträgt... A. 0,1 Cent · B. 2,05 Cent · C. 5,4 Cent", size=20.5, gap=3)
bf.ex("B1", "escolha múltipla", "B", "São Nicolau: noite de 5 para 6 de dezembro",
      "Der Nikolaus kommt... A. am 25. Dezember · B. in der Nacht vom 5. auf den 6. Dezember · C. am 1. Dezember", size=20.5, gap=3)
bf.ex("A2", "escolha múltipla", "B", "Wrapped previsto para 2 de dezembro",
      "Spotify Wrapped kommt voraussichtlich am... A. 1. Dezember · B. 2. Dezember · C. 6. Dezember", size=20.5, gap=3)

# ---- C. reading ----
bf.head("C　LESEVERSTEHEN　Leitura", 24)
bf.para("Familie Berger aus Stuttgart hat eine volle Nikolauswoche. Am Sonntag, dem 6. Dezember, zündet die Familie die zweite Kerze an. Am Dienstag, dem 1. Dezember, öffnet sie das erste Türchen. Am Freitag, dem 4. Dezember, schneidet sie Zweige für den Barbaratag. Am Freitagabend schaut sie Bayern gegen Paderborn im Fernsehen. Am Sonntag, dem 6. Dezember, spielt Schalke gegen Dortmund. Am Mittwoch, dem 2. Dezember, kommt voraussichtlich Spotify Wrapped. „Eine schöne, volle Woche“, sagt Frau Berger.", 19.5)
bf.ex("B1", "escolha múltipla", "A", "acender a segunda vela no domingo",
      "Was zündet die Familie am Sonntag, dem 6. Dezember, an? A. die zweite Kerze · B. den Adventskalender · C. einen Weihnachtsbaum", size=20.5, gap=3)
bf.ex("A2", "escolha múltipla", "B", "Primeira portinha: 1 de dezembro",
      "Wann öffnet die Familie das erste Türchen? A. am 6. Dezember · B. am 1. Dezember · C. am 4. Dezember", size=20.5, gap=3)
bf.ex("A2", "escolha múltipla", "B", "ver o Bayern contra o Paderborn na sexta-feira à noite",
      "Was schaut die Familie am Freitagabend? A. Schalke gegen Dortmund · B. Bayern gegen Paderborn · C. Frankfurt gegen Dortmund", size=20.5, gap=3)
bf.ex("B1", "escolha múltipla", "A", "a senhora Berger diz que foi uma semana bonita e cheia",
      "Was sagt Frau Berger über die Woche? A. „Eine schöne, volle Woche.“ · B. „Eine lange Woche.“ · C. „Eine kalte Woche.“", size=20.5, gap=3)

# ---- D. sentence building ----
bf.head("D　SÄTZE BAUEN　Frases", 24)
bf.ex("A2", "construir frases", "Der Nikolaustag ist am 6. Dezember.", "sujeito-verbo",
      "der Nikolaustag / ist / am 6. Dezember → ___", instr="Constrói frases", size=20.5, gap=3)
bf.ex("A2", "construir frases", "Wir zünden am Sonntag die zweite Kerze an.", "verbo separável anzünden",
      "wir / zünden / die zweite Kerze / am Sonntag / an → ___", instr="Constrói frases", size=20.5, gap=3)
bf.ex("B1", "construir frases", "Am 1. Dezember öffnet sich das erste Türchen.", "tempo, verbo em 2.º lugar",
      "am 1. Dezember / öffnet sich / das erste Türchen → ___", instr="Constrói frases", size=20.5, gap=3)
bf.ex("B1", "construir frases", "Die Familie geht am Sonntag auf den Weihnachtsmarkt.", "ordem S-V-O",
      "die Familie / geht / am Sonntag / auf den Weihnachtsmarkt → ___", instr="Constrói frases", size=20.5, gap=3)

# ---- E. translation ----
bf.head("E　ÜBERSETZEN　Tradução", 24)
bf.ex("A2", "tradução", "O dia de São Nicolau é a 6 de dezembro.", "Nikolaustag = dia de São Nicolau",
      "Der Nikolaustag ist am 6. Dezember. (Traduz para português)", instr="Traduz para português", size=20.5, gap=3)
bf.ex("A2", "tradução", "Os mercados de Natal já estão abertos em toda a parte.", "überall = em toda a parte",
      "Die Märkte sind überall geöffnet. (Traduz para português)", instr="Traduz para português", size=20.5, gap=3)
bf.ex("B1", "tradução", "Acendo a segunda vela.", "anzünden = acender",
      "Ich zünde die zweite Kerze an. (Traduz para português)", instr="Traduz para português", size=20.5, gap=3)
bf.ex("B1", "tradução", "Am 1. Dezember öffne ich das erste Türchen.", "abrir uma portinha = das Türchen öffnen",
      "A 1 de dezembro abro a primeira portinha. (Traduz para alemão.)", instr="Traduz para alemão", size=20.5, gap=3)

# ---- F. matching ----
bf.head("F　WÖRTER PAAREN　Pares", 24, gap=5)
bf.match_set("B1", "associar palavras",
             ["der Nikolaus", "das Türchen", "die Chanukkia", "der Barbaratag"],
             ["der Tag am 4. Dezember — man schneidet Zweige",
              "der Geschenkebringer am 6. Dezember",
              "das kleine Fenster im Adventskalender, hinter dem eine Überraschung wartet",
              "der neunarmige Leuchter des Lichterfests Chanukka"],
             ["b", "c", "d", "a"],
             ["Nikolaus=São Nicolau b", "Türchen=portinha c", "Chanukkia=hanuquiá d", "Barbaratag=Santa Bárbara a"],
             instr="Associa as palavras", gap=0)

# ---- G. dialogue ----
ddefs = [
    ("A2", "A", "öffne (1.ª pess. sg.)"),
    ("A2", "B", "machst (2.ª pess. sg.)"),
    ("A2", "A", "warte (primeira pessoa do singular)"),
    ("B1", "A", "schneide (primeira pessoa do singular)"),
    ("A2", "A", "gehe (1.ª pess. sg.)"),
]
dnums = [reg_ex(lv, "completar o diálogo", k, nt) for lv, k, nt in ddefs]
bf.head("G　DIALOG　Diálogo", 24, gap=5)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(dnums, ddefs)], gap=3)
bf.para(f"— Hallo, Lena! Zündest du die zweite Kerze an? — Ja, am Sonntag! Am 1. Dezember ({dnums[0]})___ ich das erste Türchen. — Und was ({dnums[1]})___ du am Mittwoch, dem 2. Dezember? — Ich ({dnums[2]})___ auf Spotify Wrapped. — Und am Freitag? — Da ({dnums[3]})___ ich Zweige für den Barbaratag. — Und am Sonntag? — Da ({dnums[4]})___ ich auf den Weihnachtsmarkt und trinke einen Glühwein.", 19.5, gap=3)
bf.bridge("Opções:", gap=3)
for n, opts in zip(dnums, [
    "A. öffne · B. öffnest · C. öffnen",
    "A. mache · B. machst · C. macht",
    "A. warte · B. wartest · C. wartet",
    "A. schneide · B. schneidest · C. schneidet",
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
reg_ex("B1", "escrita", "Tarefa livre — segue os pontos do quadro de escrita", "Corrigido pelos pontos indicados")
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, "H　SCHREIBEN　Escrita", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Schreiben Sie einen kurzen Text (80 bis 100 Wörter): «Meine Nikolauswoche». Erzählen Sie: Was zünden Sie an? Welche Spiele schauen Sie? Mit wem? Schreiben Sie auch einen Satz über den Haushalt oder die Stromsteuer! Die besten Texte drucken wir in VOL.7 (Seite 7, «Leserbriefe»).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 196, "Escreve 80–100 palavras em alemão: “A minha semana de São Nicolau”. Diz que velas acendes, que jogos vês e com quem — e acrescenta uma frase sobre o orçamento ou o imposto sobre a eletricidade!", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
p.rect(mx2, wy, mw2, 300, fill=BOX)
p.text(mx2 + 22, wy + 38, "MUSTER　Texto modelo (100 palavras)", 20, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 74, "In dieser Woche zünde ich die zweite Kerze an. Am Sonntag, dem 6. Dezember, ist Nikolaustag und zweiter Advent. Am Dienstag, dem 1. Dezember, öffne ich das erste Türchen. Am Freitag, dem 4. Dezember, schneide ich Zweige für den Barbaratag. Am Freitagabend spielt Bayern gegen Paderborn. Am Sonntag, dem 6. Dezember, spielt Schalke gegen Dortmund. Am Mittwoch, dem 2. Dezember, kommt voraussichtlich Spotify Wrapped. Am Freitag, dem 27. November, stimmt der Bundestag über den Haushalt ab: 560,92 Milliarden Euro. Die Stromsteuer sinkt 2027 für ein Jahr, das finde ich sehr schade. Am Samstagabend stelle ich meine Stiefel vor die Tür.", 21, "serif", False, INK, mw2 - 44, 1.42)

# ---- keys ----
ky = wy + 320
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANTWORTEN　Todas as respostas com notas (pp. 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Página {pg} —", 16, "sans", True, OLIVE, 1.28, 3)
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
