# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS", "A Lucerna", "Die große Prüfung der Woche + alle Antworten")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "Sätze vervollständigen", "A", "Am Montag, 7., ist der zweite Tag der Fuvest.",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "A", "Das 13. Monatsgehalt wird in zwei Raten gezahlt: November und Dezember.",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "B", "Flamengo ist Meister mit 81 Punkten.",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 81)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "A", "Palmeiras ist viermaliger Meister: 4 Libertadores-Titel.",
     "O Palmeiras é o tetracampeão da Libertadores: ___ títulos. (A. 4 · B. 5)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "B", "Der größte Baum São Paulos ist 57 Meter hoch.",
     "A árvore do Ibirapuera tem ___ metros. (A. 55 · B. 57)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "A", "Die dritte Kerze, die rosa, wird am Sonntag, 13., angezündet.",
     "A terceira vela do Advento acende-se no dia ___ de dezembro. (A. 13 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "A", "Die zweite Phase der Fuvest beginnt am Sonntag, 6.",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "B", "Das Pokalfinale ist am Sonntag, 6. Dezember.",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Multiple Choice", "A", "Die zweite Rate ist bis Freitag, 18., fällig.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "Multiple Choice", "B", "Die erste Rate ist die Hälfte des Gehalts, ohne Abzüge.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "Multiple Choice", "B", "Der Gesetzentwurf sieht R$ 1.741 vor; der offizielle Wert kommt per Dekret.",
     "O salário mínimo previsto para 2027 é de... A. R$ 1.621 · B. R$ 1.741 · C. R$ 1.861", size=14.5, gap=0)
f.ex("B1", "Multiple Choice", "A", "Das Finale war Palmeiras × Estudiantes, in Montevideo.",
     "A final da Libertadores foi entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Palmeiras", size=14.5, gap=0)
f.ex("B1", "Multiple Choice", "B", "Spotify hat das Datum von Wrapped 2026 noch nicht angekündigt.",
     "O Spotify Wrapped 2026... A. já tem data oficial · B. ainda não tem data oficial · C. saiu em novembro", size=14.5, gap=0)
f.ex("A2", "Multiple Choice", "A", "Der Adventskranz hat vier Kerzen: drei lila und eine rosa.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Multiple Choice", "B", "1.741 ist der vorgesehene Mindestlohn für 2027, laut dem Gesetzentwurf.",
     "O número 1.741, na página 6, mede... A. o mínimo de 2026 · B. o mínimo previsto para 2027 · C. o 13º salário", size=14.5, gap=0)
f.ex("B1", "Multiple Choice", "C", "Honthorst ist der Maler von «A Adoração do Menino» (1619–1620).",
     "Gerard van Honthorst, na pintura da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Beatriz mora em Belo Horizonte. No sábado, 5, ela vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ela assiste à final da Copa com a família. Na segunda, 7, ela confere o resultado da Unesp na internet. Na terça, 8, é feriado na cidade dela: ela descansa e estuda para a segunda fase da Unesp. No domingo, 13, ela faz a segunda fase da Unesp — e acende a terceira vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "Multiple Choice", "B", "Beatriz wohnt in Belo Horizonte.",
     "Onde mora Beatriz? A. em São Paulo · B. em Belo Horizonte · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Multiple Choice", "B", "Am Montag, 7., prüft sie das Unesp-Ergebnis.",
     "Na segunda, 7, Beatriz... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "Multiple Choice", "A", "Der 8. ist ein Feiertag in Belo Horizonte, einer der 13 Hauptstädte.",
     "Na terça, 8, é feriado... A. em Belo Horizonte · B. em São Paulo · C. em todo o Brasil", size=14.5, gap=0)
f.ex("A2", "Multiple Choice", "A", "Am Sonntag, 13., macht sie die zweite Phase der Unesp.",
     "No domingo, 13, Beatriz... A. faz a segunda fase da Unesp · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Satzbildung", "O 13º cai na sexta.", "Subjekt + Verb + Zeit",
     "o 13º / cai / na sexta → ___", instr="Satzbildung", size=14.5, gap=0)
f.ex("B1", "Satzbildung", "O Palmeiras venceu por 1 a 0.", "Subjekt + Verb + Ergebnis",
     "o palmeiras / venceu / por 1 a 0 → ___", instr="Satzbildung", size=14.5, gap=0)
f.ex("B1", "Satzbildung", "A árvore tem 57 metros.", "Subjekt + Verb + Maß",
     "a árvore / tem / 57 metros → ___", instr="Satzbildung", size=14.5, gap=0)
f.ex("B1", "Satzbildung", "A final é no domingo, 6.", "Subjekt + Verb + Zeit",
     "a final / é / no domingo, 6 → ___", instr="Satzbildung", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Umschreiben", "O Flamengo foi o campeão brasileiro de 2026.", "In der Vergangenheit wird «é» zu «foi».",
     "O Flamengo é o campeão brasileiro de 2026. → No passado: ___", instr="Schreiben Sie um", size=14.5, gap=0)
f.ex("B1", "Umschreiben", "A árvore vai acender no sábado.", "In der Zukunft verwenden Sie «vai + Infinitiv».",
     "A árvore acendeu no sábado. → No futuro: ___", instr="Schreiben Sie um", size=14.5, gap=0)
f.ex("B1", "Umschreiben", "Os jogadores do Palmeiras venceram o Estudiantes.", "Im Plural wird «venceu» zu «venceram».",
     "O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___", instr="Schreiben Sie um", size=14.5, gap=0)
f.ex("B2", "Umschreiben", "Em 2027, o mínimo será R$ 1.741.", "Für 2027 sieht der Gesetzentwurf R$ 1.741 vor.",
     "O mínimo é R$ 1.621. → Em 2027: ___", instr="Schreiben Sie um", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Wortschatz",
            ["a taça", "o 13º salário", "a vela", "o rebaixamento"],
            ["o salário extra de dezembro",
             "o troféu do campeão",
             "a luz que se acende no Advento",
             "a queda para a Série B"],
            ["b", "a", "c", "d"],
            ["taça = die Trophäe des Meisters (b)", "13º = das zusätzliche Dezembergehalt (a)", "vela = das Adventslicht (c)", "rebaixamento = der Abstieg in die Série B (d)"],
            instr="Paare zuordnen")
f.head("G　NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "Sätze vervollständigen", "A", "Das Stadion des Finales ist das Mané Garrincha.",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "A", "Das Finale ist am 6. Dezember.",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "A", "Grêmio jagt den sechsten Pokaltitel.",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "A", "Die Karten kosten von R$ 189 bis R$ 798.",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "Sätze vervollständigen", "A", "«Obrigado» = Danke.",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Grêmio × Palmeiras, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "No sábado, 5, vi a árvore do Ibirapuera acender na televisão: 57 metros de luz. "
          "No domingo, 13, acendo a terceira vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"Offene Frage (keine eindeutige Antwort); der Mustertext hat {NWORDS} Wörter, siehe unten.")
f.ex("B1", "Schreiben", "Mustertext unten", f"Mustertext unten ({NWORDS} Wörter)",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (a final, a árvore do Ibirapuera, o vestibular).", instr="Schreiben", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "A Rua 25 de Março, em São Paulo, em pintura de Antonio Ferrigno (1894).",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Lösungen — nach Seiten geordnet; suchen Sie Ihre Nummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Eine kurze Anmerkung zu jeder Antwort　✓ kennzeichnet den Mustertext", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.12, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
