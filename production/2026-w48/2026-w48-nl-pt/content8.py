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
f.ex("B1", "Cloze", "B", "Real Madrid–PSV na terça-feira em Madrid",
     "Real Madrid – PSV is op dinsdag in ___. (A. Amsterdam · B. Madrid)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "O Feyenoord e o Ajax têm 25 pontos cada um",
     "Feyenoord en Ajax hebben allebei ___ punten. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "O PSV lidera a Eredivisie com 26 pontos",
     "PSV staat bovenaan met ___ punten. (A. 26 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "O Pakjesavond é em dezembro",
     "Pakjesavond is op ___ december. (A. november · B. december)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "O noticiário de Sinterklaas às 18:00",
     "Het Sinterklaasjournaal is elke dag om ___ uur. (A. 12:00 · B. 18:00)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "Robinson passa na RTL 4",
     "Expeditie Robinson is te zien op ___. (A. NPO 3 · B. RTL 4)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "Um presente disfarçado traz um poema",
     "Bij een surprise hoort een ___. (A. liedje · B. gedicht)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "O dérbi neerlandês = Feyenoord–Ajax",
     "«De klassieker» betekent ___. (A. de laatste plaats · B. de wedstrijd Feyenoord – Ajax)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "A", "As notícias do Sinterklaas passam todos os dias às 18:00",
     "Het Sinterklaasjournaal is elke dag om... A. 18:00 uur · B. 12:00 uur · C. 20:00 uur", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Grave fica no rio Maas",
     "Grave ligt aan... A. de Amstel · B. de Maas · C. de Rijn", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "A chegada a Amesterdão é a 88.ª edição",
     "De intocht in Amsterdam was de... A. 26e editie · B. 88e editie · C. 30e editie", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "Het diner foi publicado em 2009",
     "Het diner van Herman Koch is uit... A. 2009 · B. 2026 · C. 2017", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "C", "O Feyenoord recebe o Porto em casa na terça-feira",
     "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Excelsior · C. FC Porto", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "O PSV lidera a Eredivisie com 26 pontos",
     "PSV staat bovenaan in de Eredivisie met ___ punten. A. 25 · B. 26 · C. 8", size=13.8, gap=0)
f.ex("B2", "Escolha múltipla", "B", "Uma tradição vive quando as pessoas continuam a celebrá-la",
     "Een traditie leeft als... A. ze oud is · B. mensen haar blijven vieren · C. ze op televisie is", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "A 14.ª jornada começa na sexta-feira, 27 de novembro",
     "Speelronde 14 begint op... A. vrijdag 27 november · B. zaterdag 28 november · C. maandag 23 november", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Daan woont in Rotterdam. Op dinsdag 24 november kijkt hij om 21:00 uur naar Feyenoord – FC Porto. Elke dag kijkt hij om 18:00 uur naar het Sinterklaasjournaal. Vrijdag 27 november koopt hij een cadeau op Black Friday. Zondag zet hij zijn schoen met een wortel en een verlanglijstje. Op zondagavond kijkt hij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "Daan vive em Roterdão",
     "Waar woont Daan? A. in Grave · B. in Rotterdam · C. in Amsterdam", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Na terça-feira vê o Feyenoord–Porto",
     "Wat doet Daan op dinsdag 24 november? A. Hij kijkt naar Robinson · B. Hij kijkt naar Feyenoord – FC Porto · C. Hij leest Het diner", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Põe uma cenoura e uma lista de desejos no sapato",
     "Wat zit er in de schoen van Daan? A. een boek · B. een wortel en een verlanglijstje · C. een lampion", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Vê as notícias do Sinterklaas todos os dias às 18:00",
     "Wanneer kijkt Daan naar het Sinterklaasjournaal? A. om 12:00 uur · B. om 18:00 uur · C. om 20:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Forma frases", "Het Sinterklaasjournaal begint om 18:00 uur.", "S + V + tempo",
     "het sinterklaasjournaal / begint / om 18:00 uur → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("B1", "Forma frases", "Wij zetten onze schoen bij de deur.", "S + V + O + lugar",
     "wij / zetten / onze schoen / bij de deur → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("B1", "Forma frases", "Feyenoord speelt zondag de Klassieker.", "S + V + tempo + O",
     "feyenoord / speelt / zondag / de klassieker → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("B1", "Forma frases", "Ik zet mijn schoen met een wortel.", "S + V + O + modo",
     "ik / zet / mijn schoen / met een wortel → ___", instr="Forme a frase", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduzir", "As notícias do Sinterklaas passam todos os dias às 18:00.", "Compara com o artigo da página 3",
     "Het Sinterklaasjournaal is elke dag om 18:00 uur te zien. → ___", instr="Traduzir para português", size=13.8, gap=0)
f.ex("B1", "Traduzir", "O Feyenoord joga três jogos em nove dias em De Kuip.", "Frase original da página 4 · De Kuip é o estádio",
     "Feyenoord speelt drie keer in negen dagen in De Kuip. → ___", instr="Traduzir para português", size=13.8, gap=0)
f.ex("B1", "Traduzir", "De intocht in Amsterdam was de 88e editie.", "Ordinal 88e",
     "A chegada a Amesterdão é a 88.ª edição. → ___", instr="Traduzir para neerlandês", size=13.8, gap=0)
f.ex("B2", "Traduzir", "Ik maak een surprise met een kort gedicht.", "expressão fixa",
     "Faço uma surprise com um poema curto. → ___", instr="Traduzir para neerlandês", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Relaciona as palavras",
            ["de klassieker", "de groepsfase", "de schoen", "het gedicht"],
            ["een klein versje bij een cadeau",
             "de eerste ronde van de Champions League",
             "de wedstrijd Feyenoord – Ajax",
             "die staat 's avonds bij de deur"],
            ["c", "b", "d", "a"],
            ["klassieker = o dérbi neerlandês c", "groepsfase = fase de grupos b", "schoen = sapato d", "gedicht=poema a"],
            instr="Palavra e significado")
f.head("G　DIALOOG BIJ DE SCHOEN", 21, OLIVE, 5)
f.ex("B1", "Cloze", "A", "schoen = sapato",
     "— Mama, waar moet mijn ___? (A. schoen · B. boek)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "wortel = cenoura (para o cavalo)",
     "— Bij de deur, met een ___ voor het paard. (A. wortel · B. lampion)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "verlanglijstje = lista de desejos",
     "— En mijn ___ erin? (A. verlanglijstje · B. journaal)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "cadeautje = presentinho",
     "— Ja. Sinterklaas brengt 's nachts een ___. (A. mantel · B. cadeautje)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "18:00 = a hora das notícias do Sinterklaas",
     "— Eerst kijken we om ___ uur naar het Sinterklaasjournaal. (A. 18:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis tegen FC Porto. "
          "Ik kijk om 21:00 uur naar Feyenoord. "
          "Elke dag kijk ik om 18:00 uur naar het Sinterklaasjournaal. "
          "Op vrijdag koop ik een cadeau op Black Friday. "
          "Zaterdag kijk ik naar Excelsior – Telstar. "
          "Zondag is het Feyenoord – Ajax, de Klassieker, om 14:30 uur. "
          "Zondagavond kijk ik naar Expeditie Robinson. "
          "Ik zet mijn schoen met een wortel en een verlanglijstje. "
          "Zaterdag 5 december is het pakjesavond. "
          "Ik hoop op een boek. "
          "Wat een week vol voetbal en licht!")
NWORDS = len(MODELO.split())
f.bridge(f"Tarefa de escrita (sem resposta única); texto modelo ({NWORDS} palavras) abaixo.")
f.ex("B1", "Escrita", "(tarefa aberta, texto modelo abaixo)", f"Vê o texto modelo na secção H ({NWORDS} palavras)",
     "«Mijn week met Europees voetbal en Sinterklaas» Schrijf 80–100 woorden: wat doe jij deze week, kijk jij naar de Klassieker, en zet jij je schoen?", instr="Escreva", size=13.8, gap=0)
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
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escrita":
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
