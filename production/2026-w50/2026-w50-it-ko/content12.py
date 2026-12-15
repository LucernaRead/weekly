# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 7　SETTIMA EDIZIONE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　매주　이탈리아어로", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SETTIMANA DAL 7 AL 13 DICEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "이탈리아어 주간지　VOL.7　SORTEGGIO　SCALA　SANREMO", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "IL GIORNALE SETTIMANALE PER IMPARARE — L'ITALIA VERA, IN ITALIANO, DALL'ITALIA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "IL GIRONE È DOMENICA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Domenica 6 dicembre, alle 18, a Belfast: l'Italia scopre le avversarie di Euro 2028.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Il sorteggio", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "L'Italia è testa di serie · ore 18:00", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　톱 기사", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Domenica a Belfast: l'Italia scopre il girone", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "Dalla redazione de La Lucerna　Livello di lettura: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Domenica 6 dicembre, alle 18, a Belfast, l'Italia scopre le avversarie: è il sorteggio delle qualificazioni a Euro 2028. Cinquantaquattro squadre, dodici gironi: le prime di ogni girone e le otto migliori seconde vanno alla fase finale, dal 9 giugno al 9 luglio 2028, in Inghilterra, Scozia, Galles e Irlanda.")
f.para("L'Italia è testa di serie: nel sorteggio evita Francia, Belgio, Olanda, Germania, Spagna, Inghilterra, Portogallo, Danimarca, Norvegia, Croazia e Grecia. Le qualificazioni cominciano a marzo 2027 e finiscono a novembre: partite di andata e ritorno, in casa e fuori.")
f.para("E in campionato? La 13ª giornata regala gol: il Como batte 3–0 la Juventus, la Roma vince 4–0 con il Monza, l'Inter vince 4–0 con il Genoa. La Lazio vince 2–1 a Torino e resta capolista, con 35 punti. I risultati e la classifica sono a pagina 4.")
f.para("Lunedì 7 dicembre la Scala apre la stagione con «Otello»; venerdì 11 dicembre «Sarà Sanremo» ha scelto due Campioni in più: a Sanremo 2027 saranno venticinque. Benvenuti in una settimana di calcio, opera e canzoni!")
f.bridge("해설 — il sorteggio, 추첨: 누가 누구와 맞붙을지 정하는 것. la testa di serie, 1번 시드: 조에서 가장 강한 팀으로, 다른 1번 시드와는 만나지 않아요. il girone, 조: 예선에서 맞붙는 팀들의 모음.")
f.head("IL GIRONE K", 25)
f.para("Domenica il sorteggio ha parlato: l'Italia è nel girone K con Bosnia-Erzegovina, Albania, Finlandia e Andorra. Le qualificazioni cominciano a marzo 2027, con partite di andata e ritorno, in casa e fuori.", 23.5)
f.box("LA SETTIMANA IN CIFRE　숫자로 보는", [
    ("54 — le squadre al sorteggio di Euro 2028", "serif", False, INK, 20.5, 1.35),
    ("12 — i gironi delle qualificazioni", "serif", False, INK, 20.5, 1.35),
    ("35 — i punti della Lazio, capolista dopo 13 giornate", "serif", False, INK, 20.5, 1.35),
    ("3–0 — Como–Juventus, il risultato più sorprendente della 13ª giornata", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.head("ADESSO TU　이제 해보세요", 25)
f.ex("A2", '문장을 완성하세요', "6", '추첨은 12월 6일 일요일이에요.',
     "Il sorteggio è domenica ___ dicembre.", size=20, gap=7)
f.ex("A2", '문장을 완성하세요', "girone", '이탈리아가 조를 알게 돼요.',
     "L'Italia scopre il ___.", size=20, gap=7)
f.ex("A2", '문장을 완성하세요', "testa", '이탈리아는 1번 시드예요.',
     "L'Italia è ___ di serie.", size=20, gap=7)
f.ex("A2", '문장을 완성하세요', "marzo", '예선은 2027년 3월에 시작해요.',
     "Le qualificazioni cominciano a ___ 2027.", size=20, gap=7)
f.ex("A2", '문장을 완성하세요', "Belfast", '추첨은 벨파스트에서 해요.',
     "Il sorteggio è a ___.", size=20, gap=7)
f.ex("B1", '문장을 완성하세요', "35", '라치오는 13라운드 뒤 35점이에요.',
     "La Lazio ha ___ punti dopo 13 giornate.", size=20, gap=7)
f.end_report()

# ---- la settimana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "이번 주 일정　Cosa succede, giorno per giorno", 19, "sans", False, GREY)
sett = [
    "LUN 7 — La Prima della Scala: «Otello», ore 18; Sant'Ambrogio a Milano.",
    "MAR 8 — Festa dell'Immacolata; il Papa in piazza di Spagna, ore 16.",
    "MER 9 — Riprende la manovra in commissione; «I Swear» al cinema.",
    "GIO 10 — Coppe europee: Juventus, Milan e Atalanta in campo.",
    "VEN 11 — «Sarà Sanremo», ore 21.30 su Rai 1; Udinese–Frosinone, ore 20.45.",
    "SAB 12 — Serie A: Cagliari–Venezia, Lecce–Sassuolo, Como–Bologna.",
    "DOM 13 — Il derby Lazio–Roma alle 12.30; Santa Lucia; Napoli–Milan alle 20.45.",
]  # 7 items: one per day of the issue week.
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "Date e orari possono cambiare.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
print("P1 settimana ends", byy)

# ---- sommario (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO　목차", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Il ponte dell'Immacolata", "A2"),
    ("Pag. 3", "Otello alla Scala", "A2→B1"),
    ("Pag. 4", "Serie A: risultati e classifica", "B1"),
    ("Pag. 5", "Sarà Sanremo: i sei finalisti", "B1"),
    ("Pag. 6", "La manovra verso il voto", "B2"),
    ("Pag. 7", "Frasi della settimana", "A2→B2"),
    ("Pag. 8", "Esercizi e risposte", "tutti"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- parola della settimana (col 3) ----
my = 1652
p.text(gx, my + 24, "LA PAROLA DELLA SETTIMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "« il girone » : il gruppo di squadre che si incontrano nelle qualificazioni.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "“il girone”: 조. 일요일 저녁 6시, 벨파스트에서 이탈리아의 조가 정해져요.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "stadio.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Domenica 13 dicembre: il derby Lazio–Roma alle 12.30, poi Napoli–Milan alle 20.45.",
        "Foto: Wikimedia Commons — dominio pubblico")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-domenica")
f2.head("LA DOMENICA DEL 13", 25)
f2.para("Domenica 13 dicembre è la giornata del derby: alle 12.30 Lazio–Roma, la sfida tra la capolista e la squadra del 4–0 con il Monza; alle 20.45 Napoli–Milan. E a Siracusa è Santa Lucia: la processione del pomeriggio.", 22.5)
f2.para("Il consiglio della redazione: guardate il derby, poi la sera accendete una candela per Santa Lucia!", 22.5)
f2.end_report()
# col 3 IN BREVE
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　간추린 소식", 24, "sans", True, OLIVE)
brefs = [
    ("SCALA", "La Prima è lunedì 7 dicembre, ore 18: «Otello» di Verdi. (Pagina 3)"),
    ("SANREMO", "«Sarà Sanremo» è venerdì 11 dicembre: sei finalisti, due vincitori. (Pagina 5)"),
    ("MANOVRA", "Dal 9 dicembre i lavori riprendono in commissione. (Pagina 6)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

# ---- quiz lampo ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　번개 퀴즈", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "1면을 읽고 정답을 고르세요　정답은 8면", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", '객관식', "B", '추첨은 12월 6일 일요일이에요.',
      "Il sorteggio è... A. lunedì · B. domenica · C. sabato", size=21)
qf.ex("A2", '객관식', "B", '이탈리아는 1번 시드예요.',
      "L'Italia al sorteggio è... A. seconda fascia · B. testa di serie · C. ultima fascia", size=21)
qf.ex("A2", '객관식', "C", '라치오는 13라운드 뒤 35점이에요.',
      "La Lazio dopo 13 giornate ha... A. 32 punti · B. 33 punti · C. 35 punti", size=21)
qf.ex("A2", '객관식', "A", '코모–유벤투스는 3–0으로 끝나요.',
      "Como–Juventus finisce... A. 3–0 · B. 0–0 · C. 4–0", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　일상", "La Lucerna", "LIVELLO A2　Il ponte dell'Immacolata　성모 무염시태 연휴")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Il ponte dell'Immacolata: quattro giorni di festa", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2")
f.para("Martedì 8 dicembre è l'Immacolata, festa nazionale: chi prende un giorno di ferie lunedì 7 dicembre fa quattro giorni di vacanza: il ponte va dal 5 all'8 dicembre. A Milano non servono nemmeno le ferie: lunedì 7 dicembre è Sant'Ambrogio, il patrono della città.")
f.para("E i mercatini sono già aperti: a Bolzano, dal 27 novembre, 112 casette in piazza Walther; a Trento dal 20 novembre, ad Aosta dal 21, a Verona dal 20. Martedì 1º dicembre aprono le casette in piazza Duomo a Milano e in piazza Navona a Roma. In molte piazze c'è anche il presepe, con le statuine e le luci.")
f.para("A Gubbio, lunedì 7 dicembre, alle 18.20, si accende l'albero di Natale più grande del mondo: 750 metri di altezza sulle pendici del Monte Ingino, 8.500 metri di cavi, centinaia di luci. Quest'anno l'accensione è affidata a Bebe Vio Grandis, campionessa paralimpica, in collegamento in diretta con piazza San Pietro.")
f.para("E a scuola? Lunedì 7 dicembre le lezioni sono sospese in 14 tra regioni e province autonome; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Sardegna, Toscana e Basilicata. Le vacanze di Natale cominciano il 23 dicembre nella maggior parte delle regioni; si rientra giovedì 7 gennaio 2027.")
f.head("E LA SETTIMANA SCORSA?", 25)
f.para("La settimana scorsa si è chiusa con la 13ª giornata: Como–Juventus 3–0, Roma–Monza 4–0, Inter–Genoa 4–0, Lazio capolista con 35 punti. E domenica 29 novembre ha chiuso BookCity a Milano: il bilancio è a pagina 3.", 23.5)
f.para("Lunedì 7 dicembre, alle 18, la Scala apre la stagione con «Otello»: ne parliamo a pagina 3.", 23.5)
f.bridge("해설 — fare il ponte, 다리 놓기: 주말과 공휴일 사이에 하루 휴가를 내서 나흘을 쉬는 것.")
f.box("LA FRASE PER RICORDARE　기억해", [
    ("«Facciamo il ponte!» Quando una festa cade di martedì, si prende il lunedì di ferie: è il «ponte».", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.gloss("il ponte · le ferie · il patrono · la casetta · il presepe · l'albero di Natale.")
f.end_report()

# col 3: mercatino image + facts + e tu? (sequential)
ix = COLX[3]
image(p, "mercatino.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "Carl Wenzel Zajicek, «Mercatino di Natale ad Am Hof, Vienna» (1908): i mercatini sono una tradizione antica.",
              "Foto: Carl Wenzel Zajicek — Wikimedia Commons, dominio pubblico")
facts = ["8 dicembre: l'Immacolata, festa nazionale; il ponte va dal 5 all'8 dicembre.",
         "7 dicembre: Sant'Ambrogio, patrono di Milano; solo a Milano è festa.",
         "7 dicembre, ore 18.20: Gubbio accende l'albero più grande del mondo."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Che cosa fai durante il ponte dell'Immacolata? Scrivi due frasi in italiano e mandale alla redazione: le migliori escono nel VOL.8 (pagina 7, «Lettere dei lettori»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20 + len(wrap("성모 무염시태 연휴에는 뭐 해요? 이탈리아어로 두 문장 써서 편집부에 보내 주세요. 가장 좋은 글은 VOL.8 7면에 실려요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "성모 무염시태 연휴에는 뭐 해요? 이탈리아어로 두 문장 써서 편집부에 보내 주세요. 가장 좋은 글은 VOL.8 7면에 실려요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Gubbio wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "GUBBIO: L'ALBERO PIÙ GRANDE DEL MONDO", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Lunedì 7 dicembre, ore 18.20", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "L'albero di Gubbio non è un albero vero: è un disegno di luci sulle pendici del Monte Ingino, alto più di 750 metri, con una base di circa 450 metri. È nel Guinness dei primati dal 1991; la tradizione è dei volontari Alberaioli, dal 1981.", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "Quest'anno l'accensione è affidata a Bebe Vio Grandis e avviene per la prima volta in collegamento in diretta con piazza San Pietro: i due alberi si accendono insieme. Le luci restano accese fino al 10 gennaio 2027.", 21, "serif", False, INK, RIGHT - MX, 1.45)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　2면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면 · 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　CHE COSA SERVE?", 25)
e.bridge("본문의 단어로 문장을 완성하세요.")
e.ex("A2", '문장을 완성하세요', "8", '성모 무염시태는 12월 8일이에요.',
     "L'Immacolata è l'___ dicembre.", instr='빈칸 채우기', size=20, gap=8)
e.ex("A2", '문장을 완성하세요', "7", '성 암브로시오 축일은 12월 7일이에요.',
     "Sant'Ambrogio è il ___ dicembre.", instr='빈칸 채우기', size=20, gap=8)
e.ex("A2", '문장을 완성하세요', "112", '볼차노 시장에는 가판이 112개 있어요.',
     "A Bolzano il mercatino ha ___ casette.", instr='빈칸 채우기', size=20, gap=8)
e.ex("A2", '문장을 완성하세요', "750", '구비오 트리는 750미터가 넘어요.',
     "L'albero di Gubbio è alto più di ___ metri.", instr='빈칸 채우기', size=20, gap=8)
e.ex("A2", '문장을 완성하세요', "14", '12월 7일 월요일에는 14개 주·자치도에서 학교에 가지 않아요.',
     "Lunedì 7 dicembre non si va a scuola in ___ tra regioni e province autonome.", instr='빈칸 채우기', size=20, gap=8)
e.keep_next(200)  # B head + bridge + first ex must stay in one column (no orphan head at a column foot)
e.head("B　IL PRESENTE", 25)
e.bridge("동사를 현재형으로 채우세요.")
e.ex("A2", '문장을 완성하세요', "sono", 'essere: i mercatini → sono',
     "I mercatini ___ aperti in tutta Italia.", instr='빈칸 채우기', size=20, gap=8)
e.ex("A2", '문장을 완성하세요', "apre", 'aprire: il mercatino → apre',
     "Martedì 1º dicembre il mercatino del Duomo ___.", instr='빈칸 채우기', size=20, gap=8)
e.ex("A2", '문장을 완성하세요', "andiamo", 'andare: noi → andiamo',
     "Noi ___ (andare) al mercatino di Bolzano.", instr='빈칸 채우기', size=20, gap=8)
e.ex("A2", '문장을 완성하세요', "accendiamo", 'accendere: noi → accendiamo',
     "Noi ___ la seconda candela dell'Avvento.", instr='빈칸 채우기', size=20, gap=8)
e.ex("A2", '문장을 완성하세요', "dura", 'durare: il ponte → dura',
     "Il ponte dell'Immacolata ___ quattro giorni.", instr='빈칸 채우기', size=20, gap=8)
e.keep_next(200)  # C head + bridge + first ex must stay in one column
e.head("C　COMPRENSIONE", 25)
e.bridge("2면을 읽고 바른 답을 고르세요.")
e.ex("A2", '객관식', "B", '성모 무염시태는 전국 공휴일이에요.',
     "L'Immacolata è... A. solo a Milano · B. festa nazionale · C. solo a Roma", size=20, gap=8)
e.ex("A2", '객관식', "A", '성 암브로시오 축일은 밀라노에서만 공휴일이에요.',
     "Sant'Ambrogio è festa... A. solo a Milano · B. in tutta Italia · C. solo a Roma", size=20, gap=8)
e.ex("A2", '객관식', "C", '구비오 트리는 12월 7일 월요일에 불을 켜요.',
     "L'albero di Gubbio si accende... A. domenica 6 dicembre · B. martedì 8 dicembre · C. lunedì 7 dicembre", size=20, gap=8)
e.ex("B1", '객관식', "B", '연휴는 12월 5일부터 8일까지예요.',
     "Il ponte va... A. dal 1º al 4 dicembre · B. dal 5 all'8 dicembre · C. dal 7 al 10 dicembre", size=20, gap=8)
e.keep_next(520)  # D head must stay with its match_set block
e.head("D　LE PAROLE DEL NATALE", 22)
e.match_set("A2", '단어 짝짓기',
            ["il ponte", "la casetta", "il presepe", "l'albero"],
            ["la piccola casa di legno del mercatino",
             "la pianta di Natale, con le luci",
             "la vacanza lunga con un giorno di ferie",
             "la scena della Natività, a Napoli un'arte"],
            ["c", "a", "d", "b"],
            ['il ponte = 긴 휴가 (c)', 'la casetta = 작은 목조 가판 (a)', 'il presepe = 성탄 장면 (d)', "l'albero = 크리스마스 트리 (b)"],
            instr='단어와 뜻을 연결하세요')
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
