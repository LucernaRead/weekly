# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　TESTE E RESPOSTAS", "De Lucerna", "Página 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Preenchimento", "B", "O Pakjesavond é em dezembro",
     "Pakjesavond is op zaterdag ___ december. (A. november · B. december)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "B", "O noticiário de Sinterklaas às 18:00",
     "Het Sinterklaasjournaal is elke dag om ___ uur. (A. 12:00 · B. 18:00)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "A", "O novo Sinterklaas é Gijs Naber",
     "De nieuwe Sinterklaas heet ___. (A. Gijs Naber · B. Stefan de Walle)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "B", "A semana de votação começa a 30 de novembro",
     "De Stemweek begint op maandag ___ november. (A. 24 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "A", "Pepernoot está no número 41 na semana 47",
     "Pepernoot staat op nummer ___ in week 47. (A. 41 · B. 57)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "B", "O PSV lidera a Eredivisie com 29 pontos",
     "PSV staat bovenaan met ___ punten. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "B", "AZ–PSV, sábado 20:00",
     "AZ – PSV is op zaterdag 5 december om ___ uur. (A. 16:30 · B. 20:00)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "B", "A Taça do Mundo de Thialf é de 4 a 6 de dezembro",
     "De wereldbeker in Thialf is van 4 tot ___ december. (A. 5 · B. 6)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "B", "O segundo domingo do Advento é a 6 de dezembro",
     "De tweede zondag van de advent is op... A. 29 november · B. 6 december · C. 19 december", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "O Festival das Luzes dura até 17 de janeiro",
     "Het Light Festival duurt tot... A. 27 december · B. 17 januari · C. 31 januari", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "A Royal Christmas Fair é em Haia",
     "De Royal Christmas Fair is in... A. Amsterdam · B. Den Haag · C. Maastricht", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Stefan de Walle interpretou Sinterklaas durante 15 anos",
     "Stefan de Walle speelde Sinterklaas... A. vijf jaar · B. vijftien jaar · C. zesentwintig jaar", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "O Feyenoord perde 2–3 contra o Excelsior",
     "Feyenoord verloor met 2–3 van... A. Ajax · B. Excelsior · C. AZ", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "O top 10 é anunciado a 7 de dezembro",
     "De top 10 van de Top 2000 hoor je op... A. maandag 7 december · B. zaterdag 5 december · C. maandag 14 december", size=13.8, gap=0)
f.ex("B2", "Escolha múltipla", "A", "Os três partidos detêm apenas 66 dos 150 assentos na Câmara Baixa",
     "De drie partijen hebben in de Tweede Kamer... A. 66 van de 150 zetels · B. 76 van de 150 zetels · C. 150 van de 150 zetels", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "C", "A final de Robinson é a 28 de fevereiro de 2027",
     "De finale van Expeditie Robinson is op... A. 6 december · B. 25 december · C. 28 februari 2027", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Sanne woont in Amsterdam. Op maandag 30 november stemt zij voor de Top 2000: haar nummer één is Babydoll. Elke dag kijkt zij om 18:00 uur naar het Sinterklaasjournaal. Vrijdag 4 december is de laatste gewone aflevering. Zaterdag 5 december is het pakjesavond: zij geeft haar surprise met een gedicht van vier regels. Zondag 6 december is de tweede zondag van de advent. Op zondagavond kijkt zij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "Sanne vive em Amesterdão",
     "Waar woont Sanne? A. in Grave · B. in Amsterdam · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Ela vota no Top 2000 a 30 de novembro",
     "Wat doet Sanne op maandag 30 november? A. Zij kijkt naar Robinson · B. Zij stemt voor de Top 2000 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "No Pakjesavond ela oferece uma surpresa com um poema curto",
     "Wat geeft Sanne op pakjesavond? A. een boek · B. een surprise met een gedicht · C. een lampion", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Ela vê o Sinterklaasjournaal todos os dias às 18:00",
     "Wanneer kijkt Sanne naar het Sinterklaasjournaal? A. om 12:00 uur · B. om 18:00 uur · C. om 20:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Forma frases", "Het Sinterklaasjournaal begint om 18:00 uur.", "Sujeito + verbo + tempo",
     "het sinterklaasjournaal / begint / om 18:00 uur → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("B1", "Forma frases", "Wij stemmen maandag voor de Top 2000.", "Sujeito + verbo + tempo + objetivo",
     "wij / stemmen / maandag / voor de top 2000 → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("B1", "Forma frases", "Ik maak een surprise met een gedicht.", "Sujeito + verbo + objeto + modo",
     "ik / maak / een surprise / met een gedicht → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("B1", "Forma frases", "Sanne kijkt zondagavond naar Robinson.", "Sujeito + verbo + tempo + objeto",
     "sanne / kijkt / zondagavond / naar robinson → ___", instr="Forme a frase", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduzir", "As notícias do Sinterklaas passam todos os dias às 18:00.", "Compara com o artigo da página 3",
     "Het Sinterklaasjournaal is elke dag om 18:00 uur te zien. → ___", instr="Traduzir para português", size=13.8, gap=0)
f.ex("B1", "Traduzir", "O PSV vence 4–1 fora contra o NEC e lidera com 29 pontos.", "Frase original da página 4",
     "PSV won met 1–4 bij NEC en staat bovenaan met 29 punten. → ___", instr="Traduzir para português", size=13.8, gap=0)
f.ex("B1", "Traduzir", "Het Light Festival in Amsterdam duurt tot 17 januari.", "Repara no verbo duurt",
     "O Festival das Luzes de Amesterdão dura até 17 de janeiro. → ___", instr="Traduzir para neerlandês", size=13.8, gap=0)
f.ex("B2", "Traduzir", "Ik maak een surprise met een kort gedicht.", "expressão fixa",
     "Faço uma surprise com um poema curto. → ___", instr="Traduzir para neerlandês", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Relaciona as palavras",
            ["pakjesavond", "de surprise", "de stembus", "het gedicht"],
            ["een klein versje bij een cadeau",
             "de bus die stemmen ophaalt in het land",
             "de avond van 5 december met de grote cadeaus",
             "een cadeau in een gekke verpakking"],
            ["c", "d", "b", "a"],
            ["pakjesavond=noite dos presentes c", "surprise=presente disfarçado d", "stembus=autocarro de votação b", "gedicht=poema a"],
            instr="Palavra e significado")
f.head("G　DIALOOG BIJ DE SCHOEN", 21, OLIVE, 5)
f.ex("B1", "Preenchimento", "A", "schoen = sapato",
     "— Mama, waar moet mijn ___? (A. schoen · B. boek)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "A", "wortel = cenoura (para o cavalo)",
     "— Bij de deur, met een ___ voor het paard. (A. wortel · B. lampion)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "A", "verlanglijstje = lista de desejos",
     "— En mijn ___ erin? (A. verlanglijstje · B. journaal)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "B", "cadeautje = presentinho",
     "— Ja. Sinterklaas brengt 's nachts een ___. (A. mantel · B. cadeautje)", size=13.8, gap=0)
f.ex("B1", "Preenchimento", "A", "18:00 = a hora das notícias do Sinterklaas",
     "— Eerst kijken we om ___ uur naar het Sinterklaasjournaal. (A. 18:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 30 november stem ik voor de Top 2000: mijn nummer één is Babydoll. "
          "Elke dag kijk ik om 18:00 uur naar het Sinterklaasjournaal. "
          "Op dinsdag zingt Ilse DeLange in Goes — ik luister naar de radio. "
          "Op vrijdag is de laatste gewone aflevering. "
          "Zaterdag 5 december is het pakjesavond: ik geef mijn surprise met een gedicht van vier regels. "
          "Zondag is de tweede zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 6. "
          "De Top 2000 Stembus was in Groningen — ik was er niet, maar ik heb gestemd. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("Tarefa de escrita (sem uma única resposta certa); vê o texto modelo abaixo.")
f.ex("B1", "Escrita", "(tarefa aberta, texto modelo abaixo)", f"Vê o texto modelo na secção H ({NWORDS} palavras)",
     "«Mijn week met pakjesavond en de Top 2000» Schrijf 80–100 woorden: wat doe jij deze week, stem jij voor de Top 2000, en maak jij een surprise?", instr="Escreva", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
# Placed in the final exercise column, below the flow, only if it fits
# above the answers rule at y=1264 (image + caption must end by 1252).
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
p.text(MX, 1302, "ANTWOORDEN　RESPOSTAS — ordenadas por página: encontrem o vosso número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Cada resposta tem uma nota breve em português　✓ marca o exercício de escrita", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
# fix1 2026-11-23 (nl fan-out P8-keys): reader-language notes run longer
# than the core Chinese notes; at lh=1.16 the keys flow overflowed the
# 2560 bottom (last entries drawn on top of each other). lh 1.16 -> 1.05 keeps the 13.5pt face (P8 min font stays 10.125pt); measured with
# measure_p8.py (exact Flow simulation, verified against real runs):
# 0 overflow entries, last column ends with margin. lh=1.12 alone
# was not enough (en still 3 overflow entries).
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.05, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escrita":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.05, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
