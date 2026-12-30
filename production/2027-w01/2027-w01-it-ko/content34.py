# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　문화", "La Lucerna", "A2 → B1　Cinema della Befana　베파나의 영화")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Il cinema della Befana: tre film per l'ultima festa", 37)
f.byline("La Lucerna 편집부　수준: A2 → B1")
f.para("L'ultima festa di Natale si passa anche al cinema. Martedì 5 gennaio esce «Cambiare l'acqua ai fiori», il film di Jean-Pierre Jeunet dal romanzo di Valérie Perrin: la protagonista, Violette, è la custode di un cimitero in Borgogna e raccoglie le storie degli altri. Nel cast c'è anche Sergio Castellitto.")
f.para("Lo stesso giorno esce «Coward», il nuovo film del regista belga Lukas Dhont: una storia di amore e coraggio tra le trincee della Prima guerra mondiale. Mercoledì 6 gennaio, il giorno della Befana, arriva la commedia italiana «Vietato ai minorati», con Angelo Duro nei panni di un padre single con una responsabilità inattesa.")
f.para("E per le famiglie? Il 6 gennaio ci sono le anteprime di «Asterix e il Regno di Nubia», in sala dal 13 gennaio. Intanto nelle sale restano i film di Capodanno: «Rocky sono io», «Angry Birds 3» e «Werwulf». La classifica del fine settimana è TO-FILL.")
f.para("Ma la cultura della Befana non è solo cinema: è anche una parola. «Befana» viene da «Epifania», la festa dei Re Magi. E il proverbio dice: «L'Epifania tutte le feste porta via». Dopo il 6 gennaio si smonta l'albero di Natale e si toglie il presepe.")
f.para("A Urbania, intanto, la Befana è una cittadina speciale: ha la sua casa, il suo ufficio postale e la calza più lunga, che sfila per le vie del centro il 5 e il 6 gennaio. I bambini le scrivono le letterine, come a Babbo Natale.", 23.5)
f.para("A Milano il Corteo dei Re Magi ricorda l'altra metà della festa: i Magi che arrivano da lontano con i doni. Due storie diverse, la stessa mattina: la vecchina con la calza e i re con i doni.", 23.5)
f.para("I doni dei Magi sono tre: oro, incenso e mirra. A Milano i Magi li portano al presepe vivente di Sant'Eustorgio.", 23.5)
f.para("E dopo il 6 gennaio? Si smonta l'albero, si toglie il presepe e le luci delle strade si spengono. La città torna normale, ma il cinema resta: i film della Befana continuano per tutto gennaio.", 23.5)
f.gloss("la custode(관리인) · il cimitero(묘지) · la trincea(참호) · l'anteprima(시사회) · smontare l'albero(트리를 치우다).")
f.head("DUE MODI DI FESTEGGIARE", 25)
f.para("Cinema o piazza? Al cinema si sta al caldo, con i popcorn; in piazza si cammina con i cortei e si guarda la Befana che scende dalla torre. Il 6 gennaio si possono fare tutte e due le cose: piazza la mattina, film il pomeriggio.", 23.5)
f.head("IL CONSIGLIO", 25)
f.para("Il 5 gennaio: saldi la mattina, cinema il pomeriggio. Il 6 gennaio: calza la mattina, corteo o regata, Lotteria Italia la sera. Poi, giovedì, la sveglia normale.", 23.5)
f.head("E SANREMO?", 25)
f.para("La musica di febbraio si avvicina: Stefano De Martino conduce il Festival di Sanremo dal 16 al 20 febbraio, con 25 Campioni e canzoni ancora segrete. A pagina 5 i nomi e il conto alla rovescia.", 23.5)
f.para("Intanto, per chi ama leggere: il romanzo di Valérie Perrin, «Cambiare l'acqua ai fiori», è un libro lungo e gentile. Il film dura una sera; il libro dura tutto gennaio.", 23.5)
f.para("E per chi ama le parole: «custode» è chi guarda e protegge un luogo. Violette custodisce un cimitero e le storie di chi non c'è più: è un lavoro triste, ma anche pieno di vita.", 23.5)
f.end_report()

ix = COLX[3]
image(p, "befana.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Bartolomeo Pinelli의 판화 속 베파나: 빗자루를 든 작은 할머니가 과자와 석탄을 가져와요.",
              "이미지: Bartolomeo Pinelli — Wikimedia Commons, CC0")
facts = ["5 gennaio: «Cambiare l'acqua ai fiori» e «Coward» al cinema.",
         "6 gennaio: «Vietato ai minorati» e le anteprime di Asterix.",
         "Urbania, 5–6 gennaio: la trentesima Festa della Befana."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA　프로그램", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Il 6 gennaio preferisci il cinema, il corteo o la calza a casa? 이탈리아어로 두 문장을 쓰세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　여러분은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P3 col3 ends", ey3 + eh)

ey = 1730
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요 · 번호로 연습을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("3면을 읽고 정답을 고르세요.")
e.ex("A2", "객관식", "B", "«Cambiare l'acqua ai fiori»는 1월 5일에 개봉해요",
     "«Cambiare l'acqua ai fiori» esce... A. il 6 gennaio · B. il 5 gennaio · C. il 13 gennaio", size=20, gap=8)
e.ex("A2", "객관식", "C", "Violette는 묘지 관리인이에요",
     "Violette è... A. una cantante · B. una maestra · C. la custode di un cimitero", size=20, gap=8)
e.ex("B1", "객관식", "B", "«Coward»는 Lukas Dhont의 작품이에요",
     "Chi ha diretto «Coward»? A. Jean-Pierre Jeunet · B. Lukas Dhont · C. Angelo Duro", size=20, gap=8)
e.ex("A2", "객관식", "A", "«Vietato ai minorati»는 1월 6일에 개봉해요",
     "«Vietato ai minorati» esce... A. il 6 gennaio · B. il 5 gennaio · C. il 16 febbraio", size=20, gap=8)
e.ex("B1", "객관식", "C", "«Befana»는 «Epifania»에서 왔어요",
     "La parola «Befana» viene da... A. «Natale» · B. «calza» · C. «Epifania»", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("본문의 단어로 완성하세요. 주의: 복수형이 되는 단어도 있어요.")
e.para("custode · cimitero · anteprima · proverbio · letterina · corteo", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장을 완성하세요", "custode", "Violette는 묘지의 관리인이에요",
     "Violette è la ___ di un cimitero in Borgogna.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "proverbio", "«L'Epifania tutte le feste porta via»는 속담이에요",
     "«L'Epifania tutte le feste porta via» è un ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "anteprime", "1월 6일에 Asterix 시사회가 있어요",
     "Il 6 gennaio ci sono le ___ di «Asterix e il Regno di Nubia».", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "letterine", "아이들은 베파나에게 편지를 써요",
     "A Urbania i bambini scrivono le ___ alla Befana.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "corteo", "밀라노에서는 동방박사 행렬이 있어요",
     "A Milano il ___ dei Re Magi parte dal Duomo.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "cimitero", "Violette는 묘지에서 일해요",
     "Violette raccoglie le storie degli altri in un ___.", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(260)
e.head("C　IL FUTURO", 25)
e.bridge("직설법 미래(futuro semplice)로 완성하세요.")
e.ex("B1", "문장을 완성하세요", "uscirà", "uscire의 미래형: il film uscirà il 5 gennaio",
     "«Cambiare l'acqua ai fiori» ___ (uscire) il 5 gennaio.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "scenderà", "scendere의 미래형: la Befana scenderà dalla torre",
     "A Urbania la Befana ___ (scendere) dalla Torre Campanaria.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "smonteremo", "smontare의 미래형, noi: smonteremo l'albero",
     "Dopo il 6 gennaio noi ___ (smontare) l'albero di Natale.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "condurrà", "condurre의 미래형: De Martino condurrà Sanremo",
     "Stefano De Martino ___ (condurre) il Festival di Sanremo.", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(430)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("단어를 올바른 순서로 놓으세요.")
e.ex("B1", "문장 만들기", "Il film esce il 5 gennaio.", "주어 + 동사",
     "il film / esce / il 5 gennaio → ___", instr="문장 만들기", size=20, gap=8)
e.ex("A2", "문장 만들기", "A Urbania c'è la festa della Befana.", "장소 + c'è",
     "a Urbania / c'è / la festa della Befana → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "La Befana porta dolci e carbone.", "주어 + 동사",
     "la Befana / porta / dolci e carbone → ___", instr="문장 만들기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　스포츠", "La Lucerna", "수준 B1　Serie A, sci e pallavolo　세리에 A, 스키와 배구")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Il calcio della Befana e lo sci in Val di Fassa", 37)
f.byline("La Lucerna 스포츠 편집부　수준: B1")
f.para("La Serie A non si ferma per la Befana: la 18ª giornata si gioca in tre giorni, da martedì 5 a giovedì 7 gennaio. Martedì sera c'è Milan–Fiorentina alle 20.45; mercoledì, il giorno dell'Epifania, il derby di Torino, Juventus–Torino, comincia alle 12.30 e la sera c'è Lazio–Inter alle 20.45. Giovedì chiude Napoli–Cagliari. I risultati sono TO-FILL.")
f.para("E subito dopo, la 19ª giornata: sabato 9 gennaio Roma–Milan alle 18 e domenica 10 gennaio Inter–Juventus alle 20.45, la partita più attesa del mese. A metà dicembre la Lazio era prima in classifica con 42 punti, davanti all'Inter con 37: gennaio può cambiare tutto.")
f.para("Sulla neve, la Coppa del Mondo femminile torna in Italia: in Val di Fassa, sulla pista La VolatA, sabato 9 gennaio c'è la discesa libera e domenica 10 il super-G, sempre alle 11.30. La pista è lunga 2.500 metri, con un dislivello di 630 metri. I risultati sono TO-FILL.")
f.para("Gli uomini, invece, sono in Svizzera: ad Adelboden sabato 9 gennaio c'è lo slalom gigante e domenica 10 lo slalom, alle 10.30 e alle 13.30. E la pallavolo? Domenica 10 gennaio la SuperLega gioca la 14ª giornata, con Piacenza–Civitanova alle 16 e Padova–Trentino alle 18.")
f.para("In Val di Fassa le prove cronometrate sono giovedì 7 e venerdì 8 gennaio: le atlete imparano la pista prima delle gare. Lo scorso marzo, su questa pista, Laura Pirovano ha vinto due discese e Elena Curtoni il super-G: le italiane sognano un altro fine settimana azzurro.", 23.5)
f.para("Dal 4 al 10 gennaio ci sono diciotto partite di Serie A, due gare di sci in Italia e sei di pallavolo. Per i tifosi, l'Epifania porta via le feste, ma non lo sport.", 23.5)
f.para("Diciotto partite di Serie A dal 5 al 10 gennaio — dieci della 18ª giornata e otto della 19ª: un piccolo campionato nel campionato.", 23.5)
f.gloss("il derby(더비) · la classifica(순위표) · la discesa libera(활강) · il super-G(슈퍼대회전) · le prove cronometrate(계시 연습).")
f.end_report()

bx = COLX[3]
image(p, "sailer.jpg", bx + 81, 200, 260, 150)
cy3 = caption(p, bx + 81, 350, 260, "1956년 코르티나의 Toni Sailer: 이탈리아의 스키에는 긴 역사가 있어요.",
              "사진: 작자 미상 — Wikimedia Commons, 퍼블릭 도메인")
cb = cy3 + 24
p.rect(bx, cb, CW, 430, fill=BOX)
p.text(bx + 22, cb + 34, "LA 18ª GIORNATA DI SERIE A", 18.5, "sans", True, OLIVE)
p.text(bx + 22, cb + 58, "DA MARTEDÌ 5 A GIOVEDÌ 7 GENNAIO", 18.5, "sans", True, OLIVE)
partite = [
    "Mar 18.30 — Genoa–Monza",
    "Mar 18.30 — Venezia–Roma",
    "Mar 20.45 — Milan–Fiorentina",
    "Mer 12.30 — Juventus–Torino",
    "Mer 15.00 — Frosinone–Bologna",
    "Mer 15.00 — Lecce–Parma",
    "Mer 18.00 — Atalanta–Como",
    "Mer 20.45 — Lazio–Inter",
    "Gio 18.30 — Sassuolo–Udinese",
    "Gio 20.45 — Napoli–Cagliari",
]
yy3 = cb + 78
for t in partite:
    p.text(bx + 22, yy3 + 20, t, 20, "serif", False, INK)
    yy3 += 29
p.para(bx + 22, yy3 + 12, "사흘 동안 열 경기: 결과는 TO-FILL이에요.", 17.5, "sans", False, GREY, CW - 44, 1.3)
ey3 = cb + 430 + 26
etvous = "E tu? Calcio, sci o pallavolo: qual è il tuo sport di gennaio? 두 문장을 쓰세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　여러분은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "IL PROGRAMMA SPORTIVO DELLA SETTIMANA　이번 주의 스포츠", 26, "sans", True, OLIVE)
rows = [
    ("MAR 05.01", "Serie A: Genoa–Monza e Venezia–Roma 18.30", "Milan–Fiorentina 20.45"),
    ("MER 06.01", "Serie A: Juventus–Torino 12.30, derby", "Lazio–Inter 20.45"),
    ("GIO 07.01", "Serie A: Napoli–Cagliari 20.45", "Sci: prove in Val di Fassa"),
    ("SAB 09.01", "Sci, Val di Fassa: discesa femminile 11.30", "Serie A: Roma–Milan 18.00"),
    ("DOM 10.01", "Sci, Val di Fassa: super-G 11.30", "Serie A: Inter–Juventus 20.45"),
    ("DOM 10.01", "Pallavolo: Piacenza–Civitanova 16.00", "Padova–Trentino 18.00"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 1150, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "Risultati di Serie A, sci e pallavolo: TO-FILL, da inserire dopo le gare.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요 · 번호로 연습을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("4면을 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "B", "Juventus–Torino는 1월 6일 수요일 12.30이에요",
     "Il derby Juventus–Torino è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. domenica 10 gennaio", size=20, gap=8)
e.ex("B1", "객관식", "B", "La VolatA는 길이가 2.500미터예요",
     "La pista La VolatA è lunga... A. 630 metri · B. 2.500 metri · C. 1.880 metri", size=20, gap=8)
e.ex("B1", "객관식", "A", "Inter–Juventus는 1월 10일 일요일 20.45예요",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=20, gap=8)
e.ex("B1", "객관식", "B", "발 디 파사의 여자 활강은 1월 9일 토요일이에요",
     "La discesa libera femminile è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. venerdì 8 gennaio", size=20, gap=8)
e.ex("B1", "객관식", "A", "12월 중순에 Lazio가 42점으로 1위였어요",
     "A metà dicembre era prima in classifica... A. la Lazio · B. l'Inter · C. il Milan", size=20, gap=8)
e.keep_next(520)
e.head("B　LE PAROLE", 25)
e.match_set("B1", "단어 짝짓기",
            ["il derby", "la classifica", "la discesa libera", "le prove cronometrate"],
            ["선수들이 경기 전에 코스를 익혀요",
             "같은 도시 두 팀의 경기",
             "가장 빠른 스키 경기",
             "팀 순위 목록"],
            ["b", "d", "c", "a"],
            ["derby = 같은 도시 (b)", "classifica = 팀들의 목록 (d)",
             "discesa libera = 가장 빠른 경기 (c)", "prove = 코스를 익혀요 (a)"],
            instr="단어와 뜻을 연결하세요")
e.head("C　I COMPARATIVI", 25)
e.bridge("비교급으로 완성하세요.")
e.ex("B1", "문장을 완성하세요", "più lunga", "La VolatA는 표고차보다 길어요",
     "La pista è ___ del dislivello. (lunga)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "meno", "회전은 활강보다 빠르지 않아요",
     "Lo slalom è ___ veloce della discesa libera. (poco)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "più attesa", "Inter–Juventus는 이번 달 가장 기다려지는 경기예요",
     "Inter–Juventus è la partita ___ del mese. (attesa)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "meglio", "bene: 불규칙 비교급은 meglio예요",
     "La squadra gioca bene. → La squadra gioca ___ (bene).", instr="빈칸 채우기", size=20, gap=8)
e.head("D　IL FUTURO DELLO SPORT", 25)
e.bridge("직설법 미래(futuro semplice)로 완성하세요.")
e.ex("B1", "문장을 완성하세요", "giocheranno", "giocare의 미래형, loro: giocheranno",
     "Dal 5 al 7 gennaio le squadre ___ (giocare) la 18ª giornata.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "tornerà", "tornare의 미래형: la Coppa tornerà in Val di Fassa",
     "La Coppa del Mondo femminile ___ (tornare) in Val di Fassa.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "comincerà", "cominciare의 미래형: il derby comincerà alle 12.30",
     "Il derby di Torino ___ (cominciare) alle 12.30.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "ci saranno", "esserci의 미래형, 복수: ci saranno",
     "Dal 4 al 10 gennaio ___ (esserci) diciotto partite di Serie A.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "guarderemo", "guardare의 미래형, noi: guarderemo",
     "Noi ___ (guardare) Inter–Juventus domenica sera.", instr="빈칸 채우기", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
