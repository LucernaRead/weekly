# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · CAPA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 5　QUINTA EDIÇÃO", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "TODA SEMANA EM PORTUGUÊS　Jede Woche　Das Portugiesisch, das Brasilien liest", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DE 23 A 29 DE NOVEMBRO DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "A Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "PORTUGIESISCHE WOCHENZEITUNG　VOL.5　BLACK FRIDAY　GABARITO DO ENEM　A FINAL DA COPA", 28, "serif", True, OLIVE, anchor="middle", spacing=0)
p.text(975, 372, "PORTUGIESISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "A BLACK FRIDAY!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Sexta, 27 de novembro: o maior dia de ofertas do ano — e o gabarito já saiu.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Black Friday", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Freitag, 27. November　Der Tag mit den größten Rabatten des Jahres", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "A NOTÍCIA　Titelgeschichte", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Black Friday: sexta, 27, é o dia das ofertas", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Da redação da A Lucerna　Nível de leitura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Sexta, 27 de novembro, é a Black Friday: o maior dia de ofertas do comércio brasileiro. As lojas abrem cedo, os sites fazem promoções o dia todo — e a semana inteira já é de esquenta, com vitrines e anúncios de desconto em toda parte.", size=24)
f.para("A espera pelo gabarito acabou: o gabarito oficial saiu na quarta, 18 de novembro. O MEC e o Inep anunciaram a data no domingo, 15 — três dias depois do segundo dia de prova. As notas individuais saem em 18 de janeiro de 2027, na Página do Participante.", size=24)
f.para("No futebol, o Brasil perdeu para o Japão por 3 a 2, no sábado, 14, em Singapura. Vini Jr. marcou duas vezes, mas Sakamoto decidiu no fim. Na terça, 17, às 7h, a Seleção fecha o ano contra Singapura, no mesmo estádio.", size=24)
f.para("E o Brasileirão volta: no sábado, 14, Mirassol e Atlético-MG empataram por 0 a 0, na abertura da rodada 35. No sábado, 21, às 16h30, Palmeiras × Flamengo, o jogo que pode decidir o título. No mesmo dia, às 19h30, o Atlético-MG joga a final da Sul-Americana contra o Boca Juniors, em Barranquilla.", size=24)
f.para("E o Natal já chega: no domingo, 29, começa o Advento — e a final da Copa do Brasil é no domingo, 6 de dezembro, no Mané Garrincha, em Brasília. Boa leitura — e boas compras!", size=24)
f.bridge("Stichwörter｜a oferta: Aktionsware, Sonderangebote · a Black Friday: Black Friday · o gabarito: die offiziellen Lösungen · a final: das Finale.")
f.box("A SEMANA EM NÚMEROS　In Zahlen", [
    ("27 — o dia da Black Friday: sexta, 27 de novembro (Freitag, 27. November, Black Friday)", "serif", False, INK, 20, 1.35),
    ("18 — o dia do gabarito oficial: quarta, 18 de novembro (Mittwoch, 18. November, die offiziellen Lösungen)", "serif", False, INK, 20, 1.35),
    ("3–2 — Japão × Brasil, sábado 14, em Singapura (14. November: Japan 3:2 Brasilien)", "serif", False, INK, 20, 1.35),
    ("36% — a abstenção no 2º dia do Enem (die Abwesenheitsquote am 2. Tag, 36 %)", "serif", False, INK, 20, 1.35),
], tsize=20)
f.head("AGORA VOCÊ　Jetzt sind Sie dran", 23)
f.ex("A2", "Sätze vervollständigen", "27", "Der Black Friday ist am 27. November",
     "A Black Friday é no dia ___ de novembro.", size=19.5, gap=6)
f.ex("A2", "Sätze vervollständigen", "quarta", "Die offiziellen Lösungen kommen am Mittwoch, 18. November, heraus",
     "O gabarito oficial sai na ___ , 18 de novembro.", size=19.5, gap=6)
f.ex("A2", "Sätze vervollständigen", "3", "Japan hat Brasilien mit 3:2 besiegt",
     "O Japão venceu o Brasil por ___ a 2.", size=19.5, gap=6)
f.ex("A2", "Sätze vervollständigen", "29", "Der Advent beginnt am Sonntag, 29. November",
     "O Advento começa no domingo, ___ de novembro.", size=19.5, gap=6)
f.ex("A2", "Sätze vervollständigen", "6", "Das Finale ist am 6. Dezember",
     "A final da Copa é no dia ___ de dezembro.", size=19.5, gap=6)
f.ex("B1", "Sätze vervollständigen", "2010", "Der Black Friday kam 2010 nach Brasilien",
     "A Black Friday chegou ao Brasil em ___ .", size=19.5, gap=6)
f.end_report()

# ---- a semana, dia a dia (col 3) ----
gx, gw = COLX[3], CW
gy = 588
semana = ["Seg 23 — começa a semana da Black Friday.",
          "Ter 24 — as lojas abrem a semana de ofertas.",
          "Qua 25 — compare os preços antes da sexta.",
          "Qui 26 — o Dia de Ação de Graças, nos EUA.",
          "Sex 27 — a Black Friday: o dia das ofertas.",
          "Sáb 28 — o fim de semana das compras.",
          "Dom 29 — o primeiro domingo do Advento."]
LHS = 21.5 * 1.35  # day-item line height; the box height MUST count the full
# per-item drawing cost (top offset 8 + lines*LHS + bottom gap 6) — the old
# formula counted only lines*30.5+12 and hid the last item behind the box below.
sh = 104 + sum(8 + len(wrap(t, "serif", False, 21.5, gw - 44)) * LHS + 6 for t in semana) + 16
p.rect(gx, gy, gw, sh, fill=BOX)
p.text(gx + 22, gy + 40, "A SEMANA, DIA A DIA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "23 a 29 de novembro", 19, "sans", False, GREY)
yy = gy + 104
for t in semana:
    yy = p.para(gx + 22, yy + 8, t, 21.5, "serif", False, INK, gw - 44, 1.35) + 6
print("P1 col3 semana ends", gy + sh)

# ---- conteúdo (col 3) ----
sy = gy + sh + 26
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "NESTA EDIÇÃO　Diese Ausgabe", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "A Black Friday e as compras", "A2"),
    ("Pág. 3", "O Advento começa", "A2→B1"),
    ("Pág. 4", "A derrota para o Japão", "B1"),
    ("Pág. 5", "O gabarito chegou", "B1"),
    ("Pág. 6", "O gabarito explicado", "B2"),
    ("Pág. 7", "Frases da semana", "A2→B2"),
    ("Pág. 8", "Exercícios e respostas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- palavra da semana (col 3) ----
my = sy + 340 + 26
p.text(gx, my + 24, "A PALAVRA DA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« a oferta »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "um preço mais baixo por um tempo curto.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "a oferta = Sonderangebote, Schnäppchen; Aktionsware.", 19, "sans", False, GREY, gw, 1.35)
print("P1 col3 ends", wy + 60)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "rua25.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "A Rua 25 de Março, em São Paulo, em pintura de Antonio Ferrigno (1894): a rua das compras há mais de cem anos — na semana da Black Friday, as vitrines voltam a encher. (Página 2)",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-tv")
f2.head("A SEMANA EM DOIS TEMPOS", 25)
f2.para("Quarta, 18: o gabarito oficial saiu no portal do Inep. Sábado, 21: Palmeiras × Flamengo, às 16h30, e a final da Sul-Americana, às 19h30.", 21.5)
f2.para("Na sexta, 27, a Black Friday. No domingo, 29, o primeiro domingo do Advento — e a final da Copa se aproxima: dia 6 de dezembro, em Brasília.", 21.5)
f2.end_report()
# col 3 EM POUCAS PALAVRAS — W47 fix1 box height 474 kept.
bx = COLX[3]
p.rect(bx, 1874, CW, 474, fill=BOX)
p.text(bx + 22, 1914, "EM POUCAS PALAVRAS　IN KÜRZE", 20, "sans", True, OLIVE)
brefs = [
    ("A BLACK FRIDAY", "Sexta, 27: o maior dia de ofertas do ano. Compare os preços antes de comprar. (Página 2)"),
    ("O GABARITO", "O gabarito oficial saiu na quarta, 18. As notas individuais saem em 18 de janeiro de 2027. (Páginas 5 e 6)"),
    ("O FUTEBOL", "O Brasil perdeu para o Japão por 3 a 2. A final da Copa é no dia 6 de dezembro, em Brasília. (Página 4)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2350
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÂMPAGO　Blitzquiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lesen Sie die Titelseite und wählen Sie die richtige Antwort　Lösungen auf Seite 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple Choice", "B", "Der Black Friday ist am 27. November",
      "A Black Friday é... A. no dia 20 · B. no dia 27 · C. no dia 15", size=21)
qf.ex("A2", "Multiple Choice", "B", "Die offiziellen Lösungen kommen am Mittwoch, 18. November, heraus",
      "O gabarito oficial do Enem sai... A. no dia 30 · B. na quarta, 18 · C. em janeiro", size=21)
qf.ex("A2", "Multiple Choice", "C", "Japan hat Brasilien mit 3:2 besiegt",
      "No sábado, 14, o Brasil... A. venceu o Japão por 3 a 2 · B. empatou com o Japão · C. perdeu para o Japão por 3 a 2", size=21)
qf.ex("A2", "Multiple Choice", "A", "Der Advent beginnt am Sonntag, 29. November",
      "O Advento começa... A. no domingo, 29 · B. no dia 25 · C. na sexta, 27", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-capa.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Leben", "A Lucerna", "NÍVEL A2　A Black Friday　Black-Friday-Einkaufsführer")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Sexta, 27 de novembro: a Black Friday", 32)
f.byline("Da redação da A Lucerna　Nível de leitura: A2")
f.para("Sexta, 27 de novembro, é a Black Friday: o maior dia de ofertas do ano no comércio brasileiro. As lojas abrem cedo e os sites fazem promoções o dia todo. A data vem dos Estados Unidos — é a sexta depois do Dia de Ação de Graças — e chegou ao Brasil em 2010, só na internet. Hoje, as ofertas duram a semana inteira: é a Black Week.")
f.para("O que comprar? Eletrodomésticos, celulares, roupas, livros — quase tudo entra em promoção. Mas atenção: nem todo desconto é desconto de verdade. Antes da sexta, anote o preço do produto que você quer. Na sexta, compare: se o preço subiu antes para cair depois, não é oferta — é truque.")
f.para("E na loja física, chegue cedo e tenha paciência: as filas são longas. Na internet, compre só em sites conhecidos e guarde o comprovante. E lembre: o direito de troca e o prazo de entrega valem do mesmo jeito na Black Friday. Promoção não tira os seus direitos.")
f.para("Novembro é também o Novembro Azul, a campanha de prevenção do câncer de próstata — um mês para lembrar o exame e a conversa com o médico. E no domingo, 29, começa o Advento: as luzes de Natal chegam às ruas e enchem a vitrine (página 3).")
f.head("E O COMÉRCIO NA SEXTA?", 25)
f.para("Na Black Friday, muitas lojas abrem mais cedo e os sites fazem filas virtuais. Antes de comprar, confira o preço em mais de um lugar — e, se vai comprar pela internet, veja o prazo de entrega: na semana das ofertas, a entrega pode demorar mais.", 23.5)
f.box("PARA NÃO ERRAR　Die Merkregel", [
    ("«Compare o preço antes, guarde o anúncio e compre com calma.» Três passos e a compra fica tranquila: na Black Friday, confira também a política de troca.", "serif", False, INK, 21.5, 1.4),
], tsize=22)
f.gloss("a oferta Aktionsware, Sonderangebote · o desconto Rabatt · a vitrine Schaufenster · o truque Trick · o comprovante Beleg · a entrega Lieferung.")
f.end_report()

# col 3: facts + e você? (sequential, measured)
ix = COLX[3]
facts = ["A Black Friday chegou ao Brasil em 2010, só na internet.",
         "Nos Estados Unidos, é a sexta depois do Dia de Ação de Graças.",
         "Em 2026, a Black Friday cai na sexta, 27 de novembro."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 38
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "VOCÊ SABIA?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E você? Na Black Friday, você compra na loja ou na internet? Escreva duas frases em português e mande para a redação: as melhores saem na página 7, «Cartas dos leitores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Kaufen Sie am Black Friday im Laden oder im Internet? Schreiben Sie zwei Sätze und schicken Sie sie ein.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?　Erzählen Sie von sich", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Kaufen Sie am Black Friday im Laden oder im Internet? Schreiben Sie zwei Sätze und schicken Sie sie ein.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- A semana de compras, dia a dia: 4 day boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "A SEMANA DE COMPRAS, DIA A DIA　die Einkaufswoche, Tag für Tag", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Do Dia de Ação de Graças ao Advento　von Thanksgiving bis zum Advent", 20, "sans", False, GREY, anchor="end")
times = [
    ("QUI 26", "o Dia de Ação de Graças, nos EUA", "Donnerstag: Thanksgiving"),
    ("SEX 27", "a Black Friday: o dia das ofertas", "Freitag: Black Friday"),
    ("SÁB 28", "o fim de semana das compras", "Samstag: Einkaufswochenende"),
    ("DOM 29", "o Advento começa: a primeira vela", "Sonntag: Adventsbeginn"),
]
for i, (t, lab, cn) in enumerate(times):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 116, t, 32, "serif", True, OLIVE)
    yy = p.para(bx + 170, dy + 92, lab, 21.5, "serif", False, INK, CW - 192, 1.36)
    p.para(bx + 170, yy + 20, cn, 19, "sans", False, GREY, CW - 192, 1.3)
p.para(MX, dy + 234, "Atenção: nem toda oferta é oferta de verdade. Anote o preço antes da sexta e compare na hora de comprar — e guarde o anúncio e o comprovante.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS　SEITE 2 ÜBUNGEN", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Lösungen auf Seite 8　Die Niveaus sind gemischt — suchen Sie die Lösungen nach Nummern", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　COMPREENSÃO", 22)
e.bridge("Lesen Sie den Artikel auf Seite 2 und wählen Sie die richtige Antwort.")
e.ex("A2", "Multiple Choice", "B", "Der Black Friday ist am 27. November",
     "A Black Friday é... A. no dia 20 · B. no dia 27 · C. no dia 15", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Der Black Friday kommt aus den USA; es ist der Freitag nach Thanksgiving",
     "A Black Friday vem... A. do Natal · B. dos Estados Unidos, a sexta depois do Dia de Ação de Graças · C. da Páscoa", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Der Black Friday kam 2010 nach Brasilien, zunächst nur im Internet",
     "A Black Friday chegou ao Brasil... A. em 2000 · B. em 2010, só na internet · C. em 2020", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Erst den Preis erhöhen und dann senken ist kein echtes Angebot",
     "Se o preço subiu antes para cair depois... A. é uma grande oferta · B. não é oferta de verdade · C. é o Natal", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Der Advent beginnt am 29. November",
     "O Advento começa... A. no dia 25 · B. no domingo, 29 · C. na sexta, 27", size=20, gap=8)
e.head("B　O PRESENTE", 22)
e.bridge("Ergänzen Sie die Gegenwartsform des Verbs.")
e.ex("A2", "Sätze vervollständigen", "compara", "comparar, Gegenwart, você-Form: compara",
     "Você ___ (comparar) os preços antes de comprar.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "abrem", "abrir, Gegenwart, elas-Form: abrem",
     "As lojas ___ (abrir) mais cedo na Black Friday.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "compramos", "comprar, Gegenwart, nós-Form: compramos",
     "Nós ___ (comprar) na internet.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "chega", "chegar, Gegenwart, ele-Form: chega",
     "O Natal ___ (chegar) com as luzes nas ruas.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "vale", "valer, Gegenwart, ele-Form: vale",
     "O direito de troca ___ (valer) na Black Friday.", instr="Ergänzen Sie", size=20, gap=8)
e.head("C　COMPLETE COM OS NÚMEROS", 22)
e.bridge("Ergänzen Sie mit Zahlen von den Seiten 1 und 2.")
e.ex("A2", "Sätze vervollständigen", "27", "Der Black Friday ist am 27. November",
     "A Black Friday é no dia ___ de novembro.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "2010", "Der Black Friday kam 2010 nach Brasilien",
     "A primeira Black Friday no Brasil foi em ___ .", instr="Ergänzen Sie", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "29", "Der Advent beginnt am 29. November",
     "O Advento começa no domingo, ___ de novembro.", instr="Ergänzen Sie", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "25", "Weihnachten ist am 25. Dezember",
     "O Natal é no dia ___ de dezembro.", instr="Ergänzen Sie", size=20, gap=8)
e.head("D　AS PALAVRAS", 22)
e.match_set("A2", "Wortschatz-Zuordnung",
            ["a oferta", "o desconto", "a vitrine", "o truque"],
            ["um preço mais baixo por um tempo curto",
             "a janela da loja, com os produtos",
             "um engano para vender mais",
             "quanto o preço cai na promoção"],
            ["a", "d", "b", "c"],
            ["oferta=zeitlich begrenzter Tiefpreis a", "desconto=die Höhe der Preissenkung d", "vitrine=das Schaufenster mit den ausgestellten Waren b", "truque=ein Trick, um mehr zu verkaufen c"],
            instr="Paare zuordnen")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
