# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 10　DECIMA EDIZIONE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　매주 이탈리아어로", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SETTIMANA DAL 28 DICEMBRE 2026 AL 3 GENNAIO 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "이탈리아어 주간지　VOL.10　CAPODANNO　CENONE　SERIE A", 36, "serif", True, OLIVE, anchor="middle", spacing=8.5)
p.text(975, 372, "본문은 이탈리아어　해설은 한국어 — 한국인 독자를 위한 판", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "GIOVEDÌ 31 DICEMBRE: CAPODANNO IN PIAZZA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Concerti in piazza, brindisi a mezzanotte e il conto alla rovescia in tutta Italia.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "A mezzanotte", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "In diretta su Rai 1 da Palermo", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　톱 기사", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Capodanno in piazza: l'Italia conta alla rovescia", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "Dalla redazione de La Lucerna　Livello: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco Liorni. Lo spettacolo è in piazza Ruggero Settimo, davanti al Teatro Politeama.")
f.para("Ogni città ha il suo concerto: a Napoli, in piazza del Plebiscito, cantano Marco Mengoni e Angelina Mango; a Roma, al Circo Massimo, ci sono Fiorella Mannoia, Mannarino, Noemi e Gigi D'Agostino; a Genova canta Max Pezzali e a Sassari ci sono Zucchero e Salmo. A Bologna, in piazza Maggiore, a mezzanotte si brucia il Vecchione per dire addio al 2026.")
f.para("Attenzione, però: a Milano, in piazza del Duomo, l'ingresso è gratuito ma serve la prenotazione, e i posti sono 20.000. A Torino la festa è al chiuso, all'Inalpi Arena, con Emma e Ditonellapiaga: ingresso gratuito con prenotazione e cauzione di 5 euro. E in televisione c'è la sfida: Canale 5 trasmette da Alghero, in Sardegna.")
f.para("E venerdì 1 gennaio? È Capodanno, giorno di festa: pranzo in famiglia, il concerto della Fenice in televisione e, a Roma, il tradizionale tuffo nel Tevere a mezzogiorno. Buon anno da La Lucerna!")
f.bridge("해설 — il conto alla rovescia는 자정까지 세는 카운트다운이에요: dieci, nove, otto... Il cenone은 12월 31일의 큰 저녁 식사예요.")
f.head("CHI CANTA A PALERMO?", 25)
f.para("A Palermo il programma completo dello spettacolo Rai è TO-FILL: a metà dicembre la Rai non aveva ancora annunciato tutti i cantanti. Anche il pubblico nelle piazze e gli ascolti tv sono TO-FILL.", 23.5)
f.para("Per chi resta a casa, la sera comincia con il cenone: lenticchie e cotechino per la fortuna, poi il brindisi con lo spumante a mezzanotte. A pagina 2 i costi e i viaggi.", 23.5)
f.box("LA SETTIMANA IN CIFRE", [
    ("31 — dicembre, giovedì: Capodanno in piazza", "serif", False, INK, 20.5, 1.35),
    ("20.000 — i posti gratuiti con prenotazione a Milano", "serif", False, INK, 20.5, 1.35),
    ("1 — gennaio, venerdì: Capodanno, giorno di festa", "serif", False, INK, 20.5, 1.35),
    ("2 — gennaio: la Serie A riprende con la 17ª giornata", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.head("ADESSO TU　이제 해보세요", 25)
f.ex("A2", "문장을 완성하세요", "31", "새해 전날은 12월 31일이에요.",
     "La festa in piazza è giovedì ___ dicembre.", size=20, gap=7)
f.ex("A2", "문장을 완성하세요", "Palermo", "라이는 팔레르모에서 방송해요.",
     "La Rai trasmette in diretta da ___.", size=20, gap=7)
f.ex("A2", "문장을 완성하세요", "Marco Liorni", "마르코 리오르니가 라이 쇼를 진행해요.",
     "Lo spettacolo «L'anno che verrà» è presentato da ___.", size=20, gap=7)
f.ex("A2", "문장을 완성하세요", "prenotazione", "밀라노에서는 예약이 필요해요.",
     "A Milano l'ingresso è gratuito, ma serve la ___.", size=20, gap=7)
f.ex("A2", "문장을 완성하세요", "20.000", "밀라노 자리는 20.000개예요.",
     "In piazza del Duomo i posti sono ___.", size=20, gap=7)
f.ex("B1", "문장을 완성하세요", "Vecchione", "볼로냐에서는 베키오네를 태워요.",
     "A Bologna a mezzanotte si brucia il ___.", size=20, gap=7)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "날마다 무슨 일이 있는지 알려요", 19, "sans", False, GREY)
sett = [
    "LUN 28 — Sci: discesa libera a Bormio, sulla Stelvio, alle 11.30.",
    "MAR 29 — Sci: super-G a Bormio; pallavolo, Coppa Italia.",
    "MER 30 — Pallavolo: quarti di Coppa; a Orvieto comincia Umbria Jazz Winter.",
    "GIO 31 — San Silvestro: cenone, concerti in piazza, brindisi a mezzanotte.",
    "VEN 1 — Capodanno: concerto della Fenice e tre film nuovi al cinema.",
    "SAB 2 — Serie A: si ricomincia! Cagliari–Genoa alle 12.30.",
    "DOM 3 — Serie A: Bologna–Juventus alle 20.45 chiude la giornata.",
]
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "날짜와 시간은 바뀔 수 있어요.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
print("P1 settimana ends", byy)

sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Il cenone e i viaggi", "A2"),
    ("Pag. 3", "Fenice, jazz e cinema", "A2→B1"),
    ("Pag. 4", "Sport: sci, Serie A, volley", "B1"),
    ("Pag. 5", "Giovani: Sanremo e desideri", "B1"),
    ("Pag. 6", "La manovra e i numeri", "B2"),
    ("Pag. 7", "Frasi della settimana", "A2→B2"),
    ("Pag. 8", "Esercizi e risposte", "tutti"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 104, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LA PAROLA　이번 주 단어", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "« il brindisi » : a mezzanotte si alza il bicchiere e si dice «Buon anno!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "12월 31일 목요일, 광장에서든 집에서든 건배는 모두의 것이에요.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "politeama.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "팔레르모 폴리테아마 극장의 옛 사진이에요. 12월 31일 목요일, 극장 앞 광장에서 라이 방송이 열려요.",
        "사진: Giuseppe Damiani Almeyda — 위키미디어 공용, 퍼블릭 도메인")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-cenone")
f2.head("IL CENONE IN CIFRE", 25)
f2.para("Quanto costa la cena del 31 dicembre? Secondo Federconsumatori, il cenone classico costa 57,78 euro a persona. A pagina 2 la spesa, le lenticchie e i viaggi di 10 milioni di italiani.", 22.5)
f2.para("Il consiglio: prenotate presto, in piazza e a tavola!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　간추린 소식", 24, "sans", True, OLIVE)
brefs = [
    ("SCI", "12월 28일 월요일과 29일 화요일, 월드컵이 보르미오로 돌아와요. (4면)"),
    ("MANOVRA", "상원은 12월 31일까지 법을 승인해야 해요. (6면)"),
    ("SANREMO", "가수 25명, 새 노래 25곡: 2월에 축제가 열려요. (5면)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　번개 퀴즈", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "1면을 읽고 정답을 고르세요　정답은 8면에 있어요", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "객관식", "B", "광장 축제는 12월 31일 목요일이에요.",
      "Il Capodanno in piazza è... A. mercoledì 30 dicembre · B. giovedì 31 dicembre · C. venerdì 1 gennaio", size=21)
qf.ex("A2", "객관식", "A", "라이는 팔레르모에서 방송해요.",
      "La Rai trasmette da... A. Palermo · B. Alghero · C. Milano", size=21)
qf.ex("A2", "객관식", "C", "새해 첫날은 1월 1일 금요일이에요.",
      "Il 1 gennaio quest'anno è... A. giovedì · B. sabato · C. venerdì", size=21)
qf.ex("A2", "객관식", "A", "세리에 A는 1월 2일에 다시 시작해요.",
      "La Serie A riprende... A. il 2 gennaio · B. il 31 dicembre · C. il 6 gennaio", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　일상", "La Lucerna", "LIVELLO A2　Il cenone e i viaggi　체노네와 여행")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Lenticchie per la fortuna, conti a tavola", 37)
f.byline("Dalla redazione de La Lucerna　Livello: A2")
f.para("Giovedì 31 dicembre, a cena, in Italia non mancano mai le lenticchie: sono piccole e rotonde come monete, e la tradizione dice che portano fortuna e soldi nel nuovo anno. Con le lenticchie si mangia il cotechino, e a mezzanotte si brinda con lo spumante.")
f.para("Ma quanto costa il cenone? Secondo l'Osservatorio Nazionale Federconsumatori, il menu classico costa in media 57,78 euro a persona, quasi come l'anno scorso; il menu economico costa 33,27 euro. E il 32,5% delle famiglie taglia almeno una portata: una cena più semplice, ma con le lenticchie di sempre.")
f.para("E i viaggi? Secondo Tecnè per Federalberghi, per tutte le feste, da Natale all'Epifania, partono 19 milioni di italiani e il 91% resta in Italia. Per il solo Capodanno partono in 10 milioni; chi viaggia solo per Capodanno sono 4,53 milioni, e 3,94 milioni restano in Italia. Spesa media: 679 euro a persona, per circa 4,5 notti.")
f.para("E i botti? In molte città i sindaci li vietano: a Treviso, per esempio, il divieto va dal 30 dicembre al 7 gennaio, con multe da 25 a 500 euro. Le ragioni sono gli animali, le persone fragili e l'aria pulita. In piazza, invece, ci sono la musica e le luci ufficiali: la festa è la stessa, senza pericoli.")
f.head("SALDI E BEFANA", 25)
f.para("Sabato 2 gennaio in Valle d'Aosta cominciano i saldi invernali; nella maggior parte delle regioni si comincia martedì 5 gennaio. E mercoledì 6 gennaio è l'Epifania, la festa della Befana: i bambini trovano dolci nella calza e la Lotteria Italia assegna il primo premio da 5 milioni di euro.", 23.5)
f.para("Attenzione: i saldi non cominciano lo stesso giorno in tutta Italia. Ogni regione decide la sua data: controllate sempre il calendario della vostra città.", 23.5)
f.bridge("해설 — la portata는 저녁 식사의 한 코스예요. 예를 들어 첫 번째나 두 번째 코스예요. I botti는 개인이 터뜨리는 폭죽과 불꽃놀이예요.")
f.box("LA FRASE PER RICORDARE", [
    ("«Lenticchie a Capodanno, soldi tutto l'anno»: è il proverbio della tavola italiana.", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.para("E i buoni propositi? A Capodanno tutti promettono: più sport, meno telefono, più libri in italiano. A pagina 5 leggiamo che cosa desiderano davvero i giovani italiani per il 2027.", 23.5)
f.para("Il consiglio della redazione? Per il cenone: una lista della spesa, le lenticchie in tavola e un brindisi semplice. La fortuna, forse, non viene dalle lenticchie: viene dal tempo con le persone che amiamo.", 23.5)
f.para("E che cosa si mangia, esattamente? Il menu classico del cenone ha antipasti, un primo, il cotechino con le lenticchie e il dolce, con lo spumante per il brindisi. Il menu economico ha le stesse lenticchie, ma piatti più semplici e meno portate.", 23.5)
f.para("E dove vanno? Tra chi parte solo per Capodanno e resta in Italia, il 33,5% sceglie la montagna e il 27,3% le città d'arte. In automobile parte il 64% dei viaggiatori, in treno solo il 3,7%. In media si resta fuori 4,5 notti: una piccola vacanza, non solo una notte.", 23.5)
f.para("E chi non parte? Molti restano a casa perché i soldi non bastano: secondo l'indagine, il 38,3% di chi non viaggia dice che è una questione di denaro. Per loro il cenone in famiglia e la musica in piazza sono la festa più bella.", 23.5)
f.gloss("le lenticchie 렌틸콩 · il cotechino 코테키노 · la portata 코스 요리 · i botti 폭죽 · i saldi 세일 · la calza 양말.")
f.end_report()

ix = COLX[3]
image(p, "spumante.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "디저트와 아스티 스푸만테 한 잔이에요. 12월 31일 자정에 새해를 축하하며 건배해요.",
              "사진: 작가 미상 — 위키미디어 공용, 퍼블릭 도메인")
facts = ["57,78 euro: il cenone classico a persona (Federconsumatori).",
         "10 milioni: gli italiani in viaggio per Capodanno (Federalberghi).",
         "6 gennaio: l'Epifania, la festa della Befana."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Dove festeggi il Capodanno? 이탈리아어로 두 문장을 써서 편집부에 보내 주세요. 좋은 글은 VOL.11에 실려요 (7면, «Lettere dei lettori»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "I PONTI DEL 2027: LA PRIMA LEZIONE È IL CALENDARIO", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Dal 1 al 6 gennaio", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "Venerdì 1 gennaio è festa: con sabato 2 e domenica 3 sono tre giorni di riposo. E mercoledì 6 gennaio è l'Epifania: chi chiede due giorni di ferie, lunedì 4 e martedì 5, resta a casa sei giorni. In Italia questo si chiama «fare il ponte».", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "Nel 2027 cinque feste cadono nel fine settimana, ma il 4 ottobre, San Francesco d'Assisi, è un lunedì: un nuovo ponte d'autunno. La prima lezione dell'anno, in Italia, è leggere il calendario!", 21, "serif", False, INK, RIGHT - MX, 1.45)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　2면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요 · 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　I NUMERI DEL CENONE", 25)
e.bridge("본문의 숫자로 문장을 완성하세요.")
e.ex("A2", "문장을 완성하세요", "57,78", "정통 체노네는 한 사람에 57,78유로예요.",
     "Il cenone classico costa ___ euro a persona.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "33,27", "알뜰 메뉴는 33,27유로예요.",
     "Il menu economico costa ___ euro a persona.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "10", "새해를 맞아 이탈리아인 천만 명이 떠나요.",
     "Per Capodanno partono ___ milioni di italiani.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "91", "연휴 전체에 떠나는 사람의 91%는 이탈리아에 남아요.",
     "Il ___% di chi parte per tutte le feste resta in Italia.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "6", "에피파니아는 1월 6일이에요.",
     "L'Epifania è mercoledì ___ gennaio.", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(200)
e.head("B　IL PRESENTE", 25)
e.bridge("동사를 현재형으로 채우세요.")
e.ex("A2", "문장을 완성하세요", "mangiamo", "mangiare의 현재형, noi: mangiamo",
     "A Capodanno noi ___ (mangiare) le lenticchie.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "costa", "costare의 현재형: costa",
     "Il cenone classico ___ (costare) 57,78 euro.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "partono", "partire의 현재형: partono",
     "Per Capodanno ___ (partire) 10 milioni di italiani.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "brindiamo", "brindare의 현재형, noi: brindiamo",
     "A mezzanotte noi ___ (brindare) con lo spumante.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "cominciano", "cominciare의 현재형: cominciano",
     "In molte regioni i saldi ___ (cominciare) il 5 gennaio.", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(200)
e.head("C　COMPRENSIONE", 25)
e.bridge("2면을 읽고 정답을 고르세요.")
e.ex("A2", "객관식", "B", "렌틸콩은 행운과 돈을 가져와요.",
     "Le lenticchie a Capodanno portano... A. la pioggia · B. fortuna e soldi · C. il freddo", size=20, gap=8)
e.ex("A2", "객관식", "A", "트레비소에서는 12월 30일부터 1월 7일까지 폭죽이 금지예요.",
     "A Treviso i botti sono vietati... A. dal 30 dicembre al 7 gennaio · B. solo il 25 dicembre · C. mai", size=20, gap=8)
e.ex("A2", "객관식", "B", "발레 다오스타 세일은 1월 2일에 시작해요.",
     "In Valle d'Aosta i saldi cominciano... A. il 5 gennaio · B. il 2 gennaio · C. il 6 gennaio", size=20, gap=8)
e.ex("B1", "객관식", "A", "휴가 이틀이면 엿새를 집에서 쉬어요.",
     "Chi chiede ferie il 4 e il 5 gennaio resta a casa... A. sei giorni · B. tre giorni · C. due giorni", size=20, gap=8)
e.keep_next(520)
e.head("D　LE PAROLE DEL CAPODANNO", 22)
e.match_set("A2", "단어 짝짓기",
            ["le lenticchie", "il cenone", "i botti", "il ponte"],
            ["12월 31일의 큰 저녁 식사",
             "동전처럼 작고 둥글어요",
             "휴가 이틀, 집에서 엿새",
             "많은 도시에서 금지된 폭죽"],
            ["b", "a", "d", "c"],
            ["lenticchie = 동전 같아요 (b)", "cenone = 12월 31일 저녁 식사 (a)",
             "botti = 금지된 폭죽 (d)", "ponte = 두 휴일 사이의 휴가 (c)"],
            instr="단어와 뜻을 연결하세요")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
