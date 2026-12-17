# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　문화", "La Lucerna", "A2 → B1　Sanremo 2027: il cast　산레모 2027 출연진")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Sanremo 2027: venerdì 11 dicembre il cast dei Big", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2 → B1")
f.para("Venerdì 11 dicembre, in prima serata su Rai 1, durante «Sarà Sanremo», il direttore artistico Stefano De Martino ha annunciato i Big del Festival di Sanremo 2027, la 77ª edizione, in programma dal 16 al 20 febbraio 2027 al Teatro Ariston. Non sono 24, ma 25: la finale di Sanremo Giovani è finita in pareggio, e i vincitori sono due.")
f.para("I sei finalisti di Sanremo Giovani: Florinda con «Senza 'e te», Petit con «Sei tu», Santamarea con «Tutto questo mare dentro», Lens con «Che scemo», Nausica e l'Inganno con «Ancora», Primogenito con «Ho già le mie battaglie». La finale è finita in pareggio: Primogenito e Santamarea diventano Campioni tutti e due, insieme agli altri ventitré Big svelati la stessa sera dal direttore artistico.")
f.para("E le indiscrezioni? Annalisa, Tananai, Emma, Ghali e il ritorno dei Jalisse, a trent'anni dalla vittoria del 1997, ci sono davvero. Irama e Angelina Mango, invece, non sono nell'elenco ufficiale, arrivato venerdì 11 dicembre.")
f.para("E il vincitore? Alex Fontana, che ha vinto X Factor giovedì 3 dicembre, guarda già a Sanremo: ne parliamo a pagina 5.")
f.gloss("il direttore artistico · il finalista · l'indiscrezione · il Campione · il vincitore.")
f.head("I 25 BIG", 25)
f.para("Ecco i 25 Big con le canzoni: Salmo «Non volevo», Emma «Sempre sempre», Loredana Bertè «Primafila», Centomilacarie «Felici con poco», Gaia «Bonita», Tamango «Canzone per il festival della canzone», Annalisa «Anna ti sei fatta male», Fresh Mula «Grazie al cielo», Paola & Chiara «Dov'è l'amore?», Alfa «Milleuno», Sarah Toscano «Si vive di notte», Ghali «Utopia», California «Disinnamorarsi», Tananai «Cara killer», Emma Nolde «Faremo più paura di loro», Settembre «Forse mai, respiro», Jalisse «Dai e dai», Rose Villain «Il meteo dà sole ma io vedo solo precipitazioni all'orizzonte», 22Simba «Il vento», The Kolors «Tra di noi», Diodato «È stato bellissimo», Lumiero «Ridere», Achille Lauro «Finché esistono le stelle», e i due vincitori di Sanremo Giovani: Primogenito «Una carezza a mano chiusa» e Santamarea «Chiamami temporale».", 23.5)
f.head("IL CINEMA ITALIANO VINCE", 25)
f.para("«Succederà questa notte», il nuovo film di Nanni Moretti, con Jasmine Trinca e Louis Garrel, è uscito giovedì 3 dicembre e nel weekend 3–6 dicembre è primo per numero di spettatori: 144.028 presenze e 1.061.425 euro. Subito dietro «La notte delle fragole» di Ficarra e Picone: 142.325 presenze, ma 1.062.022 euro di incasso — prima per soldi, seconda per spettatori.", 23.5)
f.para("Dal 1º dicembre Cinetel classifica i film per presenze, non più per incassi: una novità che cambia il modo di leggere il box office.", 23.5)
f.head("ÖZPETEK GIOVEDÌ 17", 25)
f.para("Giovedì 17 dicembre esce «Nella gioia e nel dolore», il nuovo film di Ferzan Özpetek: arriva il giorno dopo il Dunesday, come controproposta italiana d'autore. Ne parliamo a pagina 1.", 23.5)
f.end_report()

# col 3: mina portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Mina al Festival di Sanremo del 1960: Sanremo è la storia della musica italiana.",
              "Foto: autore sconosciuto — Wikimedia Commons, dominio pubblico")
facts = ["Venerdì 11 dicembre: «Sarà Sanremo», ore 21.30, Rai 1.",
         "Sanremo 2027: dal 16 al 20 febbraio, al Teatro Ariston.",
         "Giovedì 17 dicembre: Özpetek al cinema."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale cantante vuoi vedere a Sanremo 2027? 이탈리아어로 두 문장 써서 편집부에 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　3면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면 · 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("3면을 읽고 바른 답을 고르세요.")
e.ex("A2", "객관식", "B", "«Sarà Sanremo»는 12월 11일 금요일이에요.",
     "«Sarà Sanremo» è... A. il 6 dicembre · B. l'11 dicembre · C. il 16 febbraio", size=20, gap=8)
e.ex("A2", "객관식", "A", "산레모 2027의 빅은 23명이에요.",
     "I Big di Sanremo 2027 sono... A. 25 · B. 24 · C. 6", size=20, gap=8)
e.ex("B1", "객관식", "B", "산레모 조바니는 동점으로 우승자가 두 명이에요.",
     "I vincitori di Sanremo Giovani sono... A. uno · B. due · C. sei", size=20, gap=8)
e.ex("A2", "객관식", "A", "산레모 2027은 2월 16일부터 20일까지 열려요.",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=20, gap=8)
e.ex("B1", "객관식", "C", "«Succederà questa notte»는 난니 모레티 감독의 영화예요.",
     "«Succederà questa notte» è un film di... A. Özpetek · B. Ficarra e Picone · C. Nanni Moretti", size=20, gap=8)
e.keep_next(260)  # B head + bridge + word box + first ex must stay in one column
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("본문의 단어로 채우세요. 주의: 어떤 단어는 복수형으로 써야 해요.")
e.para("direttore · finalista · vincitore · indiscrezione · Campione · presenze", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장을 완성하세요", "direttore", "예술감독은 스테파노 데 마르티노예요.",
     "Stefano De Martino è il ___ artistico di Sanremo.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "finalisti", "finalisti = 젊은 결승 진출자 여섯 명",
     "I sei ___ di Sanremo Giovani aspettano la finale.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "vincitore", "vincitore = 우승자",
     "Il ___ di Sanremo Giovani diventa Campione.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "indiscrezioni", "indiscrezioni = 이름에 대한 비공식 소문",
     "Prima dell'elenco ufficiale, i nomi dei Big erano solo ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "Campione", "Campione = 축제 우승자",
     "Chi vince Sanremo diventa ___ del Festival.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "presenze", "presenze = 영화관 관객 수",
     "Il film di Moretti è primo per ___: 144.028 spettatori.", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(260)  # C head + bridge + first ex must stay in one column
e.head("C　I DUE PASSATI", 25)
e.bridge("근과거(passato prossimo)로 채우세요.")
e.ex("B1", "문장을 완성하세요", "è uscito", "uscire al passato prossimo → è uscito",
     "Il film di Moretti ___ (uscire) giovedì 3 dicembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "ha cambiato", "cambiare al passato prossimo → ha cambiato",
     "Cinetel ___ (cambiare) la classifica dal 1º dicembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "hanno vinto", "vincere al passato prossimo → hanno vinto",
     "I Jalisse ___ (vincere) Sanremo nel 1997.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "è stato", "essere al passato prossimo → è stato",
     "Il film di Moretti ___ (essere) primo nel weekend 3–6 dicembre.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("단어를 바른 순서대로 놓으세요.")
e.ex("B1", "문장 만들기", "Sanremo 2027 si tiene dal 16 al 20 febbraio.", "주어 + 동사",
     "Sanremo 2027 / si tiene / dal 16 al 20 febbraio → ___", instr="문장 만들기", size=20, gap=8)
e.ex("A2", "문장 만들기", "I vincitori diventano Campioni.", "주어 + 동사",
     "i vincitori / diventano / Campioni → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "Il film di Moretti è primo per presenze.", "주어 + 동사 + 보어",
     "il film di Moretti / è / primo per presenze → ___", instr="문장 만들기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　스포츠", "La Lucerna", "LIVELLO B1　Serie A: la 14ª giornata　세리에 A: 14라운드")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La 14ª giornata: la Lazio resta prima", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello di lettura: B1")
f.para("La 14ª giornata regala gol e spettacolo: otto partite giocate, dal 4 al 6 dicembre. La Lazio pareggia 2–2 con l'Atalanta e resta capolista con 36 punti. La Roma perde 1–0 a Bologna e resta a 33 punti: finisce la sua serie di 13 partite senza sconfitte, e la Lazio resta l'unica squadra imbattuta del campionato.")
f.para("Gli altri: Monza–Como 2–0, Frosinone–Inter 4–4 — otto gol in una partita! —, Napoli–Lecce 0–1, Genoa–Torino 2–2, Juventus–Udinese 4–0, Milan–Parma 1–0. Lunedì 7 dicembre, nei posticipi: Venezia–Sassuolo 2–1 e Fiorentina–Cagliari 3–1.")
f.para("I gol del weekend: a Roma l'Atalanta va avanti 2–0 con Kessié su rigore e Krstović, poi la Lazio pareggia con Floriani Mussolini e Zaccagni; a Frosinone l'Inter rimonta da 4–1 a 4–4: Pio Esposito segna il 4–2 e il 4–4, Luis Henrique il 4–3. E domenica 13 dicembre c'è il derby: Lazio–Roma alle 12.30, allo Stadio Olimpico.")
f.para("E la 15ª giornata, dall'11 al 14 dicembre? Nel derby di domenica 13 dicembre la Lazio batte la Roma 2–1 e vola a 39 punti, cinque sopra Inter e Milan, fermate sul 3–3 dal Torino e sull'1–1 a Napoli. Gli altri risultati: Udinese–Frosinone 2–3, Cagliari–Venezia 0–0, Lecce–Sassuolo 0–1, Como–Bologna 2–1, Parma–Fiorentina 1–0, Atalanta–Genoa 3–0 e la sorpresa Juventus–Monza 1–2. E la 16ª giornata? Dal 18 al 20 dicembre: sabato 19 dicembre Roma–Juventus alle 20.45, domenica 20 dicembre Atalanta–Napoli alle 20.45.")
f.para("E in Coppa Italia? Martedì 15 dicembre Bologna–Palermo, mercoledì 16 dicembre Napoli–Fiorentina, alle 21.00: gara secca, chi vince va ai quarti; in caso di parità, direttamente ai rigori. E in Champions? La 6ª giornata, l'8 e il 9 dicembre: Roma–Sporting 0–0, Napoli–Club Brugge 2–1, Real Betis–Como 0–0, Borussia Dortmund–Inter 2–1. In classifica il Como è quarto con 13 punti, l'Inter 13ª con 9, il Napoli 25º con 7 e la Roma 29ª con 6.")
f.gloss("la capolista · l'imbattuta · la rimonta · il pareggio · i rigori.")
f.end_report()

# col 3: stadio image + classifica + e tu? (sequential)
bx = COLX[3]
image(p, "stadio.jpg", bx, 200, CW, 110)
cy3 = caption(p, bx, 310, CW, "Lo Stadio Olimpico di Roma: domenica 13 dicembre c'è il derby Lazio–Roma, alle 12.30.",
              "Foto: Wikimedia Commons — dominio pubblico")
cb = cy3 + 24
p.rect(bx, cb, CW, 470, fill=BOX)
p.text(bx + 22, cb + 40, "LA CLASSIFICA　DOPO 14 GIORNATE", 18.5, "sans", True, OLIVE)
classifica = [
    "1. Lazio — 36 punti",
    "2. Roma — 33 punti",
    "3. Inter — 33 punti",
    "4. Milan — 33 punti",
    "5. Como — 29 punti",
    "6. Frosinone — 24 punti",
    "7. Juventus — 24 punti",
]
yy3 = cb + 78
for t in classifica:
    p.text(bx + 22, yy3 + 21, t, 21, "serif", False, INK)
    yy3 += 44  # 7 rows now: 54.4px steps overflowed the 470 box + note into the E TU? box
p.para(bx + 22, yy3 + 14, "Dopo la 14ª giornata completa: Fiorentina 12 punti, Venezia 10 — fuori dalla zona retrocessione —, Sassuolo 9.", 19, "sans", False, GREY, CW - 44, 1.35)
ey3 = cb + 470 + 26
etvous = "E tu? Quale partita guardi domenica 13 dicembre? 이탈리아어로 두 문장 써 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P4 col3 ends", ey3 + eh)

# ---- schedule table (full width, compact) ----
ty = 1140
p.text(MX, ty, "IL PROGRAMMA DELLA 15ª GIORNATA　15라운드 대진표 (12월 11–14일)", 26, "sans", True, OLIVE)
rows = [
    ("VEN 11.12", "Udinese – Frosinone 2–3", ""),
    ("SAB 12.12", "Cagliari – Venezia 0–0", "Lecce – Sassuolo 0–1"),
    ("SAB 12.12", "Como – Bologna 2–1", ""),
    ("DOM 13.12", "Lazio – Roma 2–1", "Inter – Torino 3–3"),
    ("DOM 13.12", "Parma – Fiorentina 1–0", "Napoli – Milan 1–1"),
    ("LUN 14.12", "Atalanta – Genoa 3–0", "Juventus – Monza 1–2"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 700, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "La 15ª giornata si è giocata dall'11 al 14 dicembre: nel derby di domenica 13 dicembre la Lazio ha battuto la Roma 2–1.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　4면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면 · 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("4면을 읽고 바른 답을 고르세요.")
e.ex("B1", "객관식", "B", "라치오는 36점이에요.",
     "La Lazio ha... A. 33 punti · B. 36 punti · C. 35 punti", size=20, gap=8)
e.ex("B1", "객관식", "B", "볼로냐–로마는 1–0으로 끝나요.",
     "Bologna–Roma finisce... A. 0–0 · B. 1–0 · C. 2–2", size=20, gap=8)
e.ex("B1", "객관식", "A", "프로시노네–인테르는 4–4로 끝나요.",
     "Frosinone–Inter finisce... A. 4–4 · B. 0–0 · C. 1–5", size=20, gap=8)
e.ex("B1", "객관식", "B", "더비는 12월 13일 일요일 12시 30분이에요.",
     "Il derby Lazio–Roma è... A. sabato 12 dicembre · B. domenica 13 dicembre · C. lunedì 14 dicembre", size=20, gap=8)
e.ex("B1", "객관식", "A", "로마–유벤투스는 12월 19일 토요일이에요.",
     "Roma–Juventus è... A. sabato 19 dicembre · B. domenica 20 dicembre · C. venerdì 18 dicembre", size=20, gap=8)
e.keep_next(520)  # B head must stay with its match_set block
e.head("B　LE PAROLE", 25)
e.match_set("B1", "단어 짝짓기",
            ["la capolista", "l'imbattuta", "il pareggio", "la rimonta"],
            ["한 번도 지지 않은 팀",
             "순위 1위, 선두 팀",
             "뒤지던 팀의 역전",
             "무승부, 2–2"],
            ["b", "a", "d", "c"],
            ["capolista = 순위 1위 (b)", "imbattuta = 한 번도 지지 않음 (a)", "pareggio = 무승부 (d)", "rimonta = 뒤집기 역전 (c)"],
            instr="단어와 뜻을 연결하세요")
e.head("C　I COMPARATIVI", 25)
e.bridge("비교급으로 채우세요(순위표를 보세요).")
e.ex("B1", "문장을 완성하세요", "più", "라치오(36점)는 로마(33점)보다 점수가 많아요.",
     "La Lazio ha ___ punti della Roma. (molti)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "meno", "유벤투스(24점)는 코모(29점)보다 점수가 적어요.",
     "La Juventus ha ___ punti del Como. (pochi)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "più bella", "프로시노네–인테르는 이번 라운드 최고의 경기예요.",
     "Per i tifosi, Frosinone–Inter è la partita ___ della giornata. (bella)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "meglio", "bene: 불규칙 비교급은 meglio예요.",
     "La Lazio gioca bene. → La Lazio gioca ___ (bene).", instr="빈칸 채우기", size=20, gap=8)
e.head("D　IL PASSATO DELLO SPORT", 25)
e.bridge("근과거(passato prossimo)로 채우세요.")
e.ex("B1", "문장을 완성하세요", "ha pareggiato", "pareggiare: la Lazio → ha pareggiato",
     "La Lazio ___ (pareggiare) 2–2 con l'Atalanta.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "ha perso", "perdere: la Roma → ha perso",
     "La Roma ___ (perdere) 1–0 a Bologna.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "ha vinto", "vincere: la Juventus → ha vinto",
     "La Juventus ___ (vincere) 4–0 con l'Udinese.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "sono arrivati", "arrivare con essere, plurale → sono arrivati",
     "I tifosi ___ (arrivare) allo stadio alle cinque.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "abbiamo guardato", "guardare con avere → abbiamo guardato",
     "Noi ___ (guardare) la partita in televisione.", instr="빈칸 채우기", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
