# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　문화", "La Lucerna", "A2 → B1　BookCity, una settimana dopo　북시티, 일주일 뒤")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("BookCity, una settimana dopo: i libri restano", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2 → B1")
f.para("Dal 23 al 29 novembre, Milano è stata la capitale dei libri: BookCity, quindicesima edizione, con il tema «Il senno sulla Luna», da Ariosto: sette giorni di libri, ragioni e follie, con 1.360 eventi, 2.487 protagonisti e 1.164 libri presentati, in 443 sedi.")
f.para("L'apertura è stata lunedì 23 novembre, alle 20, al Teatro Dal Verme, con Colson Whitehead, due volte vincitore del Premio Pulitzer, in dialogo con Francesco Costa. Il sindaco Giuseppe Sala gli ha consegnato il Sigillo della Città. Il curatore del programma, per la prima volta, è uno scrittore: Marco Balzano.")
f.para("La settimana è stata piena: martedì 24 novembre Daniel Pennac, mercoledì 25 novembre l'astronauta Samantha Cristoforetti, giovedì 26 novembre Milena Gabanelli e Fabio Volo al Castello Sforzesco. Mercoledì 25 novembre, per la Giornata contro la violenza sulle donne, BookCity ha proposto un palinsesto speciale. Ogni incontro è una lezione di lingua viva.")
f.para("La chiusura era domenica 29 novembre, alle 20, al Teatro Franco Parenti: Samantha Harvey, vincitrice del Booker Prize 2024, e Paolo Giordano, «Dallo spazio profondo al cuore della Terra». E giovedì 3 dicembre arriva al cinema «Novembre 1963», di Roland Joffé, con John Travolta: il film d'apertura del Torino Film Festival.")
f.gloss("la chiusura, 폐막 · il bilancio, 결산 / 회계 · il palinsesto, 프로그램 · il protagonista, 주인공 / 게스트 · il curatore, 큐레이터.")
f.head("LA CHIUSURA", 25)
f.para("Domenica 29 novembre, al Teatro Franco Parenti, Samantha Harvey e Paolo Giordano hanno chiuso BookCity. Il programma: 537 appuntamenti curati da BookCity, 439 eventi promossi dalla città e 241 nella Città metropolitana. Prossima edizione: dal 22 al 28 novembre 2027.", 23.5)
f.head("IL SENNO SULLA LUNA", 25)
f.para("Nell'Orlando furioso, Astolfo vola sulla Luna per recuperare il senno perduto di Orlando, custodito in un'ampolla. La Luna, per Ariosto, è il luogo dove finiscono le cose perdute sulla Terra: il senno, il tempo, le speranze. BookCity prende questa immagine e la fa diventare una settimana di libri: leggere è un modo per ritrovare il senno.", 23.5)
f.end_report()

# col 3: ariosto portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "ariosto.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Ludovico Ariosto, l'autore dell'Orlando furioso: il tema di BookCity viene da lui.",
              "Foto: Dosso Dossi — Wikimedia Commons, dominio pubblico")
facts = ["Lunedì 23, ore 20: apertura con Colson Whitehead, Teatro Dal Verme.",
         "Mercoledì 25, ore 20: Samantha Cristoforetti al Museo della Scienza.",
         "Domenica 29, ore 20: chiusura con Samantha Harvey e Paolo Giordano."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale libro hai letto questa settimana? Scrivi due frasi in italiano e mandale alla redazione."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("이번 주에 어떤 책을 읽었나요? 두 문장 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "이번 주에 어떤 책을 읽었나요? 두 문장 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　3면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있습니다—번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("3면 기사를 읽고 정답을 고르세요.")
e.ex("A2", "객관식", "B", "북시티는 11월 23일에 개막",
     "BookCity apre... A. il 22 novembre · B. il 23 novembre · C. il 29 novembre", size=20, gap=8)
e.ex("A2", "객관식", "C", "북시티는 제15회",
     "BookCity è alla sua... A. 14ª edizione · B. 13ª edizione · C. 15ª edizione", size=20, gap=8)
e.ex("A2", "객관식", "B", "올해 주제는 아리오스토에서 왔다",
     "Il tema viene da... A. Dante · B. Ariosto · C. Manzoni", size=20, gap=8)
e.ex("B1", "객관식", "A", "이번 큐레이터는 마르코 발차노",
     "Il curatore del programma è... A. Marco Balzano · B. Francesco Costa · C. Giuseppe Sala", size=20, gap=8)
e.ex("B1", "객관식", "B", "폐막은 11월 29일",
     "La chiusura è... A. il 28 novembre · B. il 29 novembre · C. il 30 novembre", size=20, gap=8)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("상자 안의 단어로 빈칸을 채우세요.")
e.para("chiusura · bilancio · palinsesto · protagonista · curatore · incontro", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장을 완성하세요", "chiusura", "chiusura = 폐막",
     "La ___ è domenica 29 novembre, al Teatro Franco Parenti.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "protagonista", "protagonista = 주인공 / 게스트",
     "Colson Whitehead è il ___ dell'apertura.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "curatore", "curatore = 큐레이터",
     "Il ___ del programma è Marco Balzano.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "palinsesto", "palinsesto = 프로그램",
     "Mercoledì 25 novembre BookCity propone un ___ speciale.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "bilancio", "bilancio = 결산",
     "Il ___ della chiusura: 537 appuntamenti curati da BookCity.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장을 완성하세요", "incontro", "incontro = 만남",
     "Ogni ___ è una lezione di lingua viva.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　IL PASSATO PROSSIMO", 25)
e.bridge("근과거(passato prossimo)로 채우세요. 조동사 avere / essere에 주의하세요.")
e.ex("B1", "문장을 완성하세요", "ha vinto", "vincere는 avere와 함께: ha vinto",
     "Whitehead ___ (vincere) due volte il Premio Pulitzer.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "è volato", "volare는 essere와 함께: è volato",
     "Astolfo ___ (volare) sulla Luna per il senno di Orlando.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "sono arrivati", "arrivare는 essere와 함께, 복수 sono arrivati",
     "I lettori ___ (arrivare) a Milano per BookCity.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "abbiamo letto", "leggere는 avere와 함께: abbiamo letto",
     "Noi ___ (leggere) l'Orlando furioso a scuola.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("단어를 배열해 올바른 문장을 만드세요.")
e.ex("B1", "문장 만들기", "BookCity chiude a Milano il 29 novembre.", "주어 + 동사 + 장소 + 날짜",
     "BookCity / chiude / a Milano / il 29 novembre → ___", instr="문장 만들기", size=20, gap=8)
e.ex("A2", "문장 만들기", "La Luna custodisce il senno di Orlando.", "주어 + 동사 + 목적어",
     "la Luna / custodisce / il senno / di Orlando → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "La chiusura è al Teatro Franco Parenti.", "주어 + 동사 + 장소",
     "la chiusura / è / al Teatro Franco Parenti → ___", instr="문장 만들기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　스포츠", "La Lucerna", "LIVELLO B1　Serie A: risultati e classifica　세리에 A: 결과와 순위표")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La 12ª giornata: gol, rimonte e la Lazio in vetta", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello di lettura: B1")
f.para("La 12ª giornata regala gol e spettacolo: nove partite giocate, tanti gol. La Lazio vince 3–0 con il Lecce, con due gol di Noslin e uno di Frattesi, e resta capolista con 32 punti. La Roma vince 5–1 a Parma: Malen segna quattro gol in una sera.")
f.para("La partita più bella è Atalanta–Inter, domenica sera a Bergamo: finisce 4–4. Pio Esposito segna tre gol, De Ketelaere due; al 90' + 1' Kessié segna il rigore del pareggio. Il Milan vince 5–1 con il Frosinone, la Juventus 4–0 con il Venezia, il Napoli 1–0 con il Torino, con il gol di McTominay al 73'.")
f.para("Lunedì 23 novembre, Monza–Fiorentina ha chiuso la giornata: 3–0 per il Monza, con due gol di Varela e uno di Robinson. Il Monza sale a 10 punti, quattordicesimo; la Fiorentina resta a 9, sedicesima. La classifica qui sotto è dopo 12 giornate.")
f.para("E adesso? La 13ª giornata (27–30 novembre): la Lazio vince 2–1 a Torino e sale a 35 punti, la Roma batte il Monza 4–0 (33 punti), l'Inter il Genoa 4–0 (32); poi Milan 30, Como 29. Venerdì 4 dicembre comincia la 14ª giornata con Bologna–Roma.")
f.para("E in Europa? In Champions League, quinta giornata: Como–AEK Atene 1–0 (Milla), Manchester City–Napoli 2–2 (il Napoli due volte in vantaggio), Inter–Stoccarda 2–0 (Sučić, Lautaro), Paris Saint-Germain–Roma 2–2 (Malen pareggia su rigore). Punti: Como 12, Inter 9, Roma 5, Napoli 4. E in Coppa Italia, ottavi di finale: Inter–Genoa 1–0, Como–Cremonese 0–2, Juventus–Sassuolo 2–1: Inter, Cremonese e Juventus vanno ai quarti di finale.")
f.gloss("la capolista, 선두 · il rigore, 페널티킥 · il pareggio, 무승부 · la rimonta, 역전 · il girone, 조.")
f.end_report()

# col 3: nazionale image + classifica + e tu? (sequential)
bx = COLX[3]
image(p, "nazionale1938.jpg", bx, 200, CW, 110)
cy3 = caption(p, bx, 310, CW, "Una vecchia foto della Nazionale italiana: la maglia azzurra non cambia mai.",
              "Foto: Wikimedia Commons — dominio pubblico")
cb = cy3 + 24
p.rect(bx, cb, CW, 470, fill=BOX)
p.text(bx + 22, cb + 40, "LA CLASSIFICA　DOPO 12 GIORNATE", 18.5, "sans", True, OLIVE)
classifica = [
    "1. Lazio — 32 punti",
    "2. Roma — 30 punti",
    "3. Inter — 29 punti",
    "4. Milan — 27 punti",
    "5. Como — 26 punti",
    "20. Venezia — 6 punti",
]
yy3 = cb + 78
for t in classifica:
    yy3 = p.para(bx + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 4
p.para(bx + 22, yy3 + 14, "Monza quattordicesimo (10 punti), Fiorentina sedicesima (9).", 19, "sans", False, GREY, CW - 44, 1.35)
ey3 = cb + 470 + 26
etvous = "E tu? Quale partita guardi domenica 6 dicembre? Scrivi due frasi in italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("12월 6일 일요일에 어떤 경기를 볼 건가요? 이탈리아어로 두 문장 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "12월 6일 일요일에 어떤 경기를 볼 건가요? 이탈리아어로 두 문장 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- schedule table (full width, compact) ----
ty = 1140
p.text(MX, ty, "IL PROGRAMMA DELLA 13ª GIORNATA　13라운드 일정 (11월 27–30일)", 26, "sans", True, OLIVE)
rows = [
    ("VEN 27.11", "Venezia – Bologna 20.45", ""),
    ("SAB 28.11", "Frosinone – Parma 15.00", "Torino – Lazio 18.00"),
    ("SAB 28.11", "Inter – Genoa 20.45", ""),
    ("DOM 29.11", "Udinese – Fiorentina 12.30", "Sassuolo – Napoli 15.00"),
    ("DOM 29.11", "Roma – Monza 18.00", "Como – Juventus 20.45"),
    ("LUN 30.11", "Lecce – Atalanta 18.30", "Cagliari – Milan 20.45"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 700, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "I risultati: Venezia–Bologna 0–0, Frosinone–Parma 3–0, Torino–Lazio 1–2, Inter–Genoa 4–0, Udinese–Fiorentina 1–0, Sassuolo–Napoli 0–0, Roma–Monza 4–0, Como–Juventus 3–0, Lecce–Atalanta 1–2, Cagliari–Milan 0–1.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　4면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면　수준이 섞여 있습니다—번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("4면 기사를 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "B", "라치오는 32점으로 선두",
     "La Lazio ha... A. 30 punti · B. 32 punti · C. 29 punti", size=20, gap=8)
e.ex("B1", "객관식", "B", "아탈란타–인터 4–4",
     "Atalanta–Inter finisce... A. 4–1 · B. 4–4 · C. 1–5", size=20, gap=8)
e.ex("B1", "객관식", "A", "말런은 파르마를 상대로 네 골을 넣는다",
     "Malen segna... A. quattro gol · B. due gol · C. tre gol", size=20, gap=8)
e.ex("B1", "객관식", "C", "피오 에스포지토는 아탈란타를 상대로 세 골을 넣는다",
     "Pio Esposito segna contro l'Atalanta... A. un gol · B. due gol · C. tre gol", size=20, gap=8)
e.ex("B1", "객관식", "B", "제12라운드는 월요일에 끝난다",
     "La 12ª giornata si chiude... A. domenica · B. lunedì · C. sabato", size=20, gap=8)
e.keep_next(520)  # F7-class: B head must stay with its match_set block
e.head("B　LE PAROLE", 25)
e.match_set("B1", "단어 짝짓기",
            ["la capolista", "il rigore", "il pareggio", "la rimonta"],
            ["il gol dal dischetto, dopo un fallo in area",
             "il recupero di una squadra che va sotto",
             "il risultato di parità, 4–4",
             "la prima in classifica, la squadra in vetta"],
            ["d", "a", "c", "b"],
            ["capolista = 선두 d", "rigore = 페널티킥 a", "pareggio = 무승부 c", "rimonta = 역전, b"],
            instr="단어와 뜻을 연결하세요")
e.head("C　I COMPARATIVI", 25)
e.bridge("비교급으로 채우세요（순위표를 보세요）.")
e.ex("B1", "문장을 완성하세요", "più", "라치오는 32점으로 로마보다 많다: più",
     "La Lazio ha ___ punti della Roma. (molti)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "meno", "베네치아는 6점으로 라치오보다 적다: meno",
     "Il Venezia ha ___ punti della Lazio. (pochi)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "più bella", "più + bella: 가장 멋진 경기 (주관적 평가)",
     "Per i tifosi, Atalanta–Inter è la partita ___ della giornata. (bella)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문형 변환", "meglio", "bene의 비교급은 불규칙형 meglio",
     "La Lazio gioca bene. → La Lazio gioca ___ (bene).", instr="빈칸 채우기", size=20, gap=8)
e.head("D　IL PASSATO DELLO SPORT", 25)
e.bridge("근과거(passato prossimo)로 채우세요.")
e.ex("B1", "문장을 완성하세요", "ha vinto", "vincere: ha vinto",
     "La Lazio ___ (vincere) 3–0 con il Lecce.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "ha segnato", "segnare: ha segnato",
     "Malen ___ (segnare) quattro gol a Parma.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "sono arrivati", "arrivare는 essere와 함께, 복수 sono arrivati",
     "I tifosi ___ (arrivare) allo stadio alle cinque.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "abbiamo guardato", "guardare는 avere와 함께: abbiamo guardato",
     "Noi ___ (guardare) la partita in televisione.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "ha pareggiato", "pareggiare: ha pareggiato",
     "Kessié ___ (pareggiare) al 90' + 1', con il rigore.", instr="빈칸 채우기", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
