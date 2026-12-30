# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　청년", "La Lucerna", "수준 B1　Esami di gennaio e Sanremo　1월 시험과 산레모")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Gennaio degli studenti: esami, poi Sanremo", 37)
f.byline("La Lucerna 편집부　수준: B1")
f.para("Per gli studenti italiani gennaio è il mese degli esami. Giovedì 7 gennaio le scuole riaprono in quasi tutta Italia, e nelle università comincia la sessione invernale: alla Sapienza di Roma gli appelli vanno dal 7 gennaio al 13 febbraio, a Padova la prima sessione comincia il 18 gennaio, a Catania il 18 gennaio. Ogni ateneo ha il suo calendario.")
f.para("La strategia è semplice e difficile: dormire bene, studiare un po' ogni giorno, niente telefono sul tavolo. I buoni propositi di Capodanno — più sport, meno telefono — a gennaio diventano un piano vero, con date e orari.")
f.para("E la musica? Il Festival di Sanremo si avvicina: dal 16 al 20 febbraio, al Teatro Ariston, Stefano De Martino conduce per la prima volta, come conduttore e direttore artistico. I Campioni sono 25 e le canzoni sono ancora segrete: le ascolteremo solo a febbraio.")
f.para("Tra i Campioni ci sono Salmo, Ghali, Annalisa, Achille Lauro, Alfa, Tananai, Emma e The Kolors; tornano anche Jalisse e Paola & Chiara. E ci sono i due vincitori tra i Giovani, Primogenito e Santamarea, con «Una carezza a mano chiusa» e «Chiamami temporale».")
f.para("Gennaio, per i giovani, è quindi un mese doppio: la mattina i libri e gli esami, la sera le canzoni da aspettare. Prima il dovere, poi il Festival: è la regola non scritta degli studenti italiani.", 23.5)
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì e martedì: ultimi giorni di festa, saldi dal 5", "serif", False, INK, 21, 1.36),
    ("2. Mercoledì: Epifania, calza e Lotteria Italia la sera", "serif", False, INK, 21, 1.36),
    ("3. Giovedì: si torna a scuola, cominciano gli appelli", "serif", False, INK, 21, 1.36),
    ("4. Sabato e domenica: sci in Val di Fassa e Serie A", "serif", False, INK, 21, 1.36),
    ("5. A febbraio: Sanremo, cinque serate all'Ariston", "serif", False, INK, 21, 1.36),
])
f.para("E il vostro proposito per gennaio? Scrivetelo in italiano, in due frasi: a pagina 7 le lettere dei lettori aspettano le vostre parole vere.", 23.5)
f.para("Due titoli li conosciamo già: «Una carezza a mano chiusa» è una carezza che non arriva, «Chiamami temporale» è una tempesta improvvisa. I titoli delle canzoni italiane sono piccole poesie: a febbraio ascolteremo le parole intere.", 23.5)
f.para("Per chi studia italiano, Sanremo è una scuola gratuita: cinque serate di canzoni, interviste e parole nuove. Ma prima, a gennaio, ci sono gli esami: anche per noi.", 23.5)
f.para("Un dettaglio curioso: Stefano De Martino è anche il conduttore di «Affari Tuoi», il programma della Lotteria Italia di mercoledì 6 gennaio. In una settimana passa dai pacchi della Lotteria al conto alla rovescia di Sanremo: gennaio è il suo mese.", 23.5)
f.para("E perché i Campioni sono 25 e non 24? Perché tra i Giovani c'è stato un pareggio: Primogenito e Santamarea hanno vinto insieme, e il regolamento è stato cambiato per portarli tutti e due all'Ariston.", 23.5)
f.para("Per studiare bene: poco telefono, sonno regolare, ripassare a voce alta. Come le canzoni: le parole restano quando si cantano.", 23.5)
f.gloss("l'appello(시험 회차) · la sessione(시험 기간) · l'ateneo(대학교) · il direttore artistico(예술 감독) · il Campione(산레모 출전 가수).")
f.para("Intanto, mercoledì 6 gennaio, la calza è anche per gli studenti: dolci per studiare meglio, carbone di zucchero per ridere. Buon rientro a tutti!", 23.5)
f.end_report()

ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "1960년 산레모 축제의 Mina: 2027년에는 Stefano De Martino와 함께 캄피오니가 25명이 돼요.",
              "사진: 작자 미상 — Wikimedia Commons, 퍼블릭 도메인")
facts = ["7 gennaio: scuole riaperte; alla Sapienza cominciano gli appelli.",
         "Sanremo, 16–20 febbraio: 25 Campioni, canzoni segrete.",
         "Stefano De Martino: prima volta come conduttore."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI　숫자", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Qual è il tuo piano per gennaio: esami, saldi o canzoni? 이탈리아어로 두 문장을 쓰세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　여러분은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요 · 번호로 연습을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("5면을 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "A", "Sapienza에서는 시험 회차가 1월 7일부터 2월 13일까지예요",
     "Alla Sapienza di Roma gli appelli vanno... A. dal 7 gennaio al 13 febbraio · B. dal 16 al 20 febbraio · C. a giugno", size=20, gap=8)
e.ex("B1", "객관식", "C", "Stefano De Martino는 처음으로 산레모를 진행해요",
     "Chi conduce Sanremo 2027? A. Carlo Conti · B. Marco Liorni · C. Stefano De Martino", size=20, gap=8)
e.ex("B1", "객관식", "A", "산레모의 노래는 아직 비밀이에요",
     "Le canzoni di Sanremo 2027 sono... A. ancora segrete · B. già in radio · C. vecchie canzoni", size=20, gap=8)
e.ex("B1", "객관식", "A", "학교는 1월 7일 목요일에 다시 열어요",
     "Le scuole riaprono... A. giovedì 7 gennaio · B. mercoledì 6 gennaio · C. lunedì 11 gennaio", size=20, gap=8)
e.ex("B1", "객관식", "B", "산레모 캄피오니는 25명이에요",
     "I Campioni di Sanremo 2027 sono... A. 24 · B. 25 · C. 19", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("본문의 단어로 완성하세요. 주의: 복수형이 되는 단어도 있어요.")
e.para("appello · sessione · ateneo · titolo · canzone · proposito", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "문장을 완성하세요", "appelli", "Sapienza에서는 시험 회차가 1월 7일에 시작해요",
     "Alla Sapienza gli ___ cominciano il 7 gennaio.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "sessione", "1월은 겨울 시험 기간의 달이에요",
     "Nelle università comincia la ___ invernale degli esami.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "ateneo", "각 대학교마다 자체 일정이 있어요",
     "Ogni ___ ha il suo calendario degli esami.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "titoli", "이름과 노래 제목을 알고 있어요",
     "Per ora conosciamo solo i nomi e i ___ delle canzoni.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "canzoni", "산레모의 노래는 25곡이고 비밀이에요",
     "Le ___ di Sanremo sono 25 e ancora segrete.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "proposito", "1월의 좋은 다짐이에요",
     "Qual è il tuo buon ___ per gennaio?", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(200)
e.head("C　IL FUTURO", 25)
e.bridge("직설법 미래(futuro semplice)로 완성하세요.")
e.ex("B1", "문장을 완성하세요", "condurrà", "condurre의 미래형: De Martino condurrà Sanremo",
     "Stefano De Martino ___ (condurre) il Festival a febbraio.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "ci saranno", "esserci의 미래형, 복수: ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "ascolteremo", "ascoltare의 미래형, noi: ascolteremo",
     "A febbraio noi ___ (ascoltare) le canzoni nuove.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "durerà", "durare의 미래형: il Festival durerà cinque giorni",
     "Il Festival ___ (durare) dal 16 al 20 febbraio.", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(430)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "참 거짓 판단", "Vero", "산레모의 노래는 새롭고 비밀이에요",
     "Le canzoni di Sanremo 2027 sono nuove e ancora segrete. Vero o falso?", instr="참 거짓 판단", size=20, gap=8)
e.ex("B1", "참 거짓 판단", "Falso", "De Martino는 처음으로 산레모를 진행해요",
     "Stefano De Martino ha già condotto molte volte Sanremo. Vero o falso?", instr="참 거짓 판단", size=20, gap=8)
e.ex("B2", "참 거짓 판단", "Falso", "각 대학교마다 자체 시험 일정이 있어요",
     "Tutte le università italiane hanno gli esami gli stessi giorni. Vero o falso?", instr="참 거짓 판단", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　깊이 읽기", "La Lucerna", "수준 B2　La manovra 2027 e i conti di gennaio　2027년 예산안과 1월의 가계")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("La manovra 2027: che cosa cambia a gennaio", 37)
f.byline("La Lucerna 편집부　수준: B2　예산법과 숫자")
f.para("La manovra, la legge di bilancio 2027, è stata approvata dalla Camera il 22 dicembre, con 210 voti favorevoli e 139 contrari; il voto finale del Senato era atteso entro la fine dell'anno. L'esito definitivo e la pubblicazione in Gazzetta Ufficiale sono TO-FILL: una legge esiste solo alla fine dell'iter, quando il testo è pubblicato ed entra in vigore.")
f.para("La misura più discussa riguarda l'IRPEF, l'imposta sul reddito: per il 2027 l'aliquota del 33% si estende ai redditi fino a 55.000 euro, invece di 50.000. Chi dichiara fino a 50.000 euro non cambia nulla; il risparmio massimo è di 500 euro all'anno, per chi arriva a 55.000. Le altre aliquote restano: 23% fino a 28.000 euro, 43% sopra i 55.000.")
f.para("Per i giovani, chi firma il primo contratto a tempo indeterminato prima dei trent'anni paga l'IRPEF solo sul 70% del reddito, entro 40.000 euro all'anno: un taglio del 30% dell'imponibile. Per le famiglie, il bonus mamme diventa strutturale: 100 euro al mese per le lavoratrici madri con due figli e reddito da lavoro fino a 40.000 euro; con tre o più figli, nessun limite di reddito.")
f.para("E per i nuovi nati? Dal 1 gennaio 2027 il Fondo Valore nuovi nati apre una posizione per ogni bambino: lo Stato versa 100 euro all'anno fino ai diciotto anni, e i familiari possono aggiungere versamenti volontari. Per gli autonomi, la soglia del regime forfettario sale da 85.000 a 100.000 euro; l'esenzione dall'IVA resta a 85.000 euro.")
f.para("Gennaio è quindi un mese di conti: i saldi dal 5 gennaio, la Lotteria il 6, e le nuove regole fiscali per tutto l'anno. Davanti a una cifra, la domanda giusta resta la stessa: chi la pubblica, quando, e per chi vale?", 23.5)
f.para("Attenzione alle parole: «imponibile» è la parte del reddito su cui si calcola l'imposta; «aliquota» è la percentuale; «scaglione» è la fascia di reddito. Tre parole tecniche, ma necessarie per leggere le notizie economiche.", 23.5)
f.para("Un esempio concreto: con un imponibile di 52.500 euro, la parte tra 50.000 e 52.500 paga il 33% invece del 43%: il risparmio è di 250 euro all'anno. Con 55.000 euro, il risparmio arriva al massimo: 500 euro.", 23.5)
f.bridge("해설 — 지금으로서는 상원의 최종 표결과 Gazzetta Ufficiale가 TO-FILL이에요. 이번 호는 공개된 조치와 날짜를 쓰고, 결과는 쓰지 않아요.")
f.para("La parola della settimana è imponibile: la base su cui si calcola l'imposta.", 23.5)
f.para("Per i genitori, il congedo parentale pagato all'80% passa da tre a quattro mesi per il primo figlio, cinque per il secondo, sei dal terzo.", 23.5)
f.para("Per le pensioni, nel 2027 arriva in via sperimentale la Quota 64: 64 anni e 39 anni di contributi entro il 31 dicembre 2026, 38 per le donne.", 23.5)
f.para("Come si legge una misura fiscale? Servono tre numeri: chi la riceve, quanto vale e da quando. Il bonus mamme, per esempio: lavoratrici madri con due o più figli, 100 euro al mese, in modo strutturale. Senza questi tre numeri, una notizia economica è solo uno slogan.", 23.5)
f.para("Gennaio è anche il mese della prima busta paga dell'anno: è lì che molti vedranno se le nuove regole cambiano qualcosa.", 23.5)
f.gloss("l'aliquota(세율) · lo scaglione(세율 구간) · l'imponibile(과세 소득) · il regime forfettario(정액 과세 제도) · entrare in vigore(시행되다).")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 680, fill=BOX)
p.text(bx + 22, 240, "LE MISURE IN BREVE", 22, "sans", True, OLIVE)
steps = [
    ("IRPEF", "Aliquota 33% fino a 55.000 euro; risparmio massimo 500 euro."),
    ("UNDER 30", "Primo contratto stabile: IRPEF sul 70% del reddito."),
    ("MAMME", "Bonus strutturale di 100 euro al mese, con due o più figli."),
    ("NUOVI NATI", "Fondo Valore: 100 euro all'anno fino ai 18 anni."),
    ("AUTONOMI", "Regime forfettario fino a 100.000 euro."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 22, sy3 + 52, t, 21, "serif", False, INK, CW - 44, 1.4) + 16
by3 = 906
bb = ("Davanti a una cifra, fai tre domande: chi la pubblica? Quando? "
      "Per chi vale? Senza queste tre risposte, un numero dice poco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEGGERE I NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "IL RISPARMIO IRPEF 2027, PER REDDITO IMPONIBILE", 26, "sans", True, OLIVE)
dpb = [("50.000 euro", 0, "0"), ("52.500 euro", 250, "250"),
       ("55.000 euro", 500, "500"), ("Bonus mamme / anno", 1200, "1.200")]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "연간 유로　MEF 규칙으로 계산: 55.000까지 33%", 19, "sans", True, INK)
yy = gy + 96
scales = [0.42, 0.42, 0.42, 0.42]
for (lab, v, vs), sc in zip(dpb, scales):
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    p.rect(bx1 + 262, yy + 6, max(v * sc, 2), 22, fill=OLIVE)
    p.text(bx1 + 280 + v * sc, yy + 24, vs, 20.5, "serif", False, INK)
    yy += 27
p.para(bx1 + 22, gy + bhh - 40, "하나의 척도: 계산한 IRPEF 절감액과 bonus mamme(100유로 × 12개월).", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "I NUMERI DI GENNAIO", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "500 euro: risparmio IRPEF massimo all'anno", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "100 euro al mese: il bonus mamme strutturale.", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "Soglia forfettario 100.000 euro; Fondo nuovi nati 100 euro all'anno (MEF, misure della manovra 2027).", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "제안 ≠ 법률: 최종 문안은 의회 심의가 끝나야 알 수 있어요.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요 · 번호로 연습을 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("가계 그래프를 보고 정답을 고르세요.")
e.ex("B2", "객관식", "B", "55.000유로이면 절감액은 500유로예요",
     "Con un imponibile di 55.000 euro il risparmio è... A. 250 euro · B. 500 euro · C. 0 euro", size=18, gap=2)
e.ex("B2", "객관식", "A", "500 − 250 = 250유로 차이예요",
     "La differenza tra il risparmio a 55.000 e a 52.500 euro è... A. 250 euro · B. 500 euro · C. 750 euro", size=18, gap=2)
e.ex("B2", "객관식", "C", "bonus mamme는 연간 1.200유로예요",
     "Il bonus mamme in un anno vale... A. 100 euro · B. 500 euro · C. 1.200 euro", size=18, gap=2)
e.ex("B2", "객관식", "B", "500 + 1.200 = 1.700",
     "500 + 1.200 fa... A. 1.200 · B. 1.700 · C. 700", size=18, gap=2)
e.ex("B2", "객관식", "B", "50.000유로이면 절감액은 0이에요",
     "Con un imponibile di 50.000 euro il risparmio è... A. 500 euro · B. 0 euro · C. 250 euro", size=18, gap=2)
e.ex("B2", "객관식", "A", "그래프는 MEF 규칙으로 한 계산이에요",
     "I dati del grafico sono... A. un calcolo dalla regola pubblica · B. dati inventati · C. un sondaggio", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "객관식", "B", "하원은 12월 22일에 예산안을 승인했어요",
     "La Camera ha approvato la manovra... A. il 31 dicembre · B. il 22 dicembre · C. il 6 gennaio", size=18, gap=2)
e.ex("B2", "객관식", "A", "33% 세율은 55.000유로까지 넓어져요",
     "L'aliquota del 33% si estende fino a... A. 55.000 euro · B. 28.000 euro · C. 100.000 euro", size=18, gap=2)
e.ex("B2", "객관식", "A", "30세 미만은 소득의 70%에 IRPEF를 내요",
     "Chi firma il primo contratto stabile prima dei 30 anni paga l'IRPEF sul... A. 70% del reddito · B. 30% del reddito · C. 100% del reddito", size=18, gap=2)
e.ex("B2", "객관식", "B", "정액 과세 상한은 100.000유로로 올라요",
     "La soglia del regime forfettario sale a... A. 85.000 euro · B. 100.000 euro · C. 55.000 euro", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "문장을 완성하세요", "cambi", "è probabile che + 접속법: cambi",
     "Non è probabile che il testo ___ (cambiare) ancora in Senato.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "voti", "è possibile che + 접속법: voti",
     "È possibile che il Senato ___ (votare) entro fine anno.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "trovi", "bisogna che + 접속법: trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "decida", "è importante che + 접속법: decida",
     "È importante che il Parlamento ___ (decidere) entro il 31 dicembre.", instr="빈칸 채우기", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("빈칸 채우기: aliquota · imponibile · scaglione · manovra")
e.ex("B2", "문장을 완성하세요", "manovra", "la manovra는 예산법이에요",
     "La ___ è la legge di bilancio 2027.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "aliquota", "l'aliquota는 세금의 비율이에요",
     "L'___ è la percentuale dell'imposta, per esempio il 33%.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "imponibile", "l'imponibile은 세금의 기초예요",
     "L'___ è la parte del reddito su cui si calcola l'imposta.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "scaglione", "lo scaglione은 소득 구간이에요",
     "Lo ___ è la fascia di reddito, per esempio fino a 55.000 euro.", instr="빈칸 채우기", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
