# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　Teste e respostas", "De Lucerna", "Página 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Texto com lacunas", "A", "Finais NK de patinagem: segunda, 28 de dez.",
     "De finales van het NK schaatsen zijn op maandag ___ december. (A. 28 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Passagem de ano: quinta, 31 de dez.",
     "Oudejaarsavond is op donderdag ___ december. (A. 25 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Mergulho: sexta, 1 de jan., ao meio-dia",
     "De Nieuwjaarsduik is op vrijdag ___ januari om 12:00 uur. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "A Toupeira começa sábado, 2 de jan.",
     "«Wie is de Mol?» begint op zaterdag ___ januari. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Final de dardos: domingo, 3 de jan.",
     "De finale van het WK darts is op zondag ___ januari. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Escola de volta na segunda, 4 de jan.",
     "De school begint weer op maandag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Europeu de patinagem a partir de 8 de jan.",
     "Het EK schaatsen begint op vrijdag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Proibição desde 1 de ago.",
     "Het vuurwerkverbod geldt sinds ___ augustus 2026. (A. 1 · B. 31)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "B", "Só o fogo de artifício F1 é permitido",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "A", "O mergulho é em Scheveningen",
     "De Nieuwjaarsduik is in... A. Scheveningen · B. Rotterdam · C. Leeuwarden", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "C", "Açúcar em pó nos oliebollen",
     "Op oliebollen zit... A. kaas · B. zout · C. poedersuiker", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Claudia de Breij: quarta vez",
     "Claudia de Breij doet de conference voor de... A. eerste keer · B. vierde keer · C. twaalfde keer", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Final de dardos: 3 de jan., 21:00",
     "De finale van het WK darts is op... A. 28 december · B. 3 januari om 21:00 uur · C. 8 januari", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "N.º 1 da Top 2000: Bohemian Rhapsody",
     "Op nummer 1 van de Top 2000 staat... A. «Bohemian Rhapsody» · B. «Jolene» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "Escolha múltipla", "B", "Senado aprovou a lei a 1 de jul. de 2025",
     "De Eerste Kamer nam de wet aan op... A. 1 augustus 2026 · B. 1 juli 2025 · C. 31 december 2026", size=13.8, gap=0)
f.ex("B2", "Escolha múltipla", "C", "Prémio máximo, bilhete inteiro: 30 milhões",
     "De hoofdprijs van de Oudejaarstrekking is... A. 15 miljoen euro · B. 25 miljoen euro · C. 30 miljoen euro", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Utrecht. Op donderdag 31 december koopt zij oliebollen bij de bakker en kijkt zij 's avonds naar de oudejaarsconference. Om 23:00 uur zet zij de radio aan voor het laatste uur van de Top 2000. Op vrijdag 1 januari om 12:00 uur doet zij mee aan de Nieuwjaarsduik in Scheveningen. Daarna eet zij erwtensoep.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "A Lisa vive em Utrecht",
     "Waar woont Lisa? A. in Scheveningen · B. in Utrecht · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Ela vê o espetáculo de cabaret",
     "Wat doet Lisa op oudejaarsavond? A. Zij duikt de zee in · B. Zij kijkt naar de conference · C. Zij schaatst in Thialf", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "C", "Ela entra no mergulho a 1 de jan.",
     "Wanneer doet Lisa mee aan de Nieuwjaarsduik? A. op 31 december · B. op 2 januari · C. op 1 januari", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Rádio às 23:00 para a última hora",
     "Hoe laat zet Lisa de radio aan? A. om 20:30 uur · B. om 23:00 uur · C. om 12:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Formar frases", "Nederland steekt zelf geen vuurwerk af.", "Sujeito + verbo + objeto",
     "nederland / steekt / zelf geen vuurwerk af → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Wij eten op 31 december oliebollen.", "Sujeito + verbo + tempo + objeto",
     "wij / eten / op 31 december / oliebollen → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Ik kijk zaterdag naar Wie is de Mol?", "Sujeito + verbo + tempo + objeto",
     "ik / kijk / zaterdag / naar wie is de mol → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Lisa duikt op 1 januari de zee in.", "Sujeito + verbo + tempo + objeto",
     "lisa / duikt / op 1 januari / de zee in → ___", instr="Formar frases", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduzir", "Este ano, os Países Baixos não lançam fogo de artifício próprio.", "Compara com o artigo da página 1",
     "Dit jaar steekt Nederland zelf geen vuurwerk af. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B1", "Traduzir", "Estrelinhas sim, foguetes não.", "Frase da página 2",
     "Sterretjes mogen, pijlen niet. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B1", "Traduzir", "De Nieuwjaarsduik is op vrijdag 1 januari om 12:00 uur in Scheveningen.", "Repara em om 12:00 uur (ao meio-dia)",
     "O mergulho de Ano Novo é na sexta-feira, 1 de janeiro, ao meio-dia, em Scheveningen.→ ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B2", "Traduzir", "De burgemeester kan een vereniging een ontheffing geven.", "kan + infinitivo no fim",
     "O presidente da câmara pode dar uma licença de exceção a uma associação.→ ___", instr="Traduzir", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Ligar as palavras",
            ["de oliebol", "sterretjes", "de Nieuwjaarsduik", "de ontheffing"],
            ["klein F1-vuurwerk dat vonken geeft",
             "toestemming van de burgemeester om iets toch te mogen",
             "een ronde bol van deeg met poedersuiker",
             "op 1 januari om 12:00 uur de koude zee in"],
            ["c", "a", "d", "b"],
            ["oliebol = bola de massa frita c", "sterretjes = estrelinhas a", "Nieuwjaarsduik = mergulho de Ano Novo d", "ontheffing = licença de exceção b"],
            instr="Liga a palavra à definição")
f.head("G　DIALOOG BIJ DE KRAAM", 21, OLIVE, 5)
f.ex("B1", "Texto com lacunas", "B", "Mais movimento a 30 e 31 de dez.",
     "— Wanneer is het hier het drukst? (A. op 25 december · B. op 30 en 31 december)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Simples, e com passas",
     "— Welke oliebollen zijn er? (A. zonder vulling en met krenten en rozijnen · B. met kaas en met vis)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Açúcar em pó nos oliebollen",
     "— Wat zit er bovenop? (A. zout · B. poedersuiker)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Muitas vezes esgota à tarde; encomenda antes",
     "— Moet ik bestellen? (A. Ja, in de middag is alles vaak op · B. Nee, er is altijd genoeg)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Oliebollen e o espetáculo, não foguetes",
     "— Wat doe jij op oudejaarsavond? (A. Ik steek pijlen af · B. Ik eet oliebollen en kijk naar de show)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Donderdag 31 december is oudejaarsavond. "
          "Overdag sta ik in de rij bij de oliebollenkraam. "
          "Ik koop tien oliebollen met poedersuiker voor mijn familie. "
          "'s Avonds kijken wij naar de oudejaarsconference op tv. "
          "Om 23:00 uur zetten wij de radio aan voor het laatste uur van de Top 2000. "
          "Wij steken alleen sterretjes aan, want pijlen mogen niet meer. "
          "Om middernacht tellen wij af: tien, negen, acht … gelukkig nieuwjaar! "
          "Op 1 januari kijk ik naar de Nieuwjaarsduik in Scheveningen. "
          "Zelf duik ik niet, maar de erwtensoep eet ik graag mee.")
NWORDS = len(MODELO.split())
f.bridge("Tarefa de escrita (sem resposta única); texto modelo abaixo.")
f.ex("B1", "Escrever", "(tarefa aberta; texto modelo abaixo)", f"Texto modelo na secção H ({NWORDS} palavras)",
     "«Mijn oudejaarsavond» Schrijf 80–100 woorden: wat eet jij op oudejaarsavond, kijk jij naar de conference of de Top 2000, en wat is jouw voornemen voor januari?", instr="Escrever", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo ----
if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

# ================= ANTWOORDEN =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　Respostas — agrupadas por página; procura o teu número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Uma nota curta com cada resposta　✓ marca o texto modelo", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escrever":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
