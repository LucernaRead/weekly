# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　文化", "La Lucerna", "A2 → B1　Fenice, jazz e cinema　フェニーチェ、ジャズ、映画")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Il Capodanno in musica: da Venezia a Orvieto", 37)
f.byline("Dalla redazione de La Lucerna　Livello: A2 → B1")
f.para("A Venezia il nuovo anno comincia con la musica classica: al Teatro La Fenice il direttore d'orchestra Gianandrea Noseda dirige l'orchestra e il coro, con il soprano Asmik Grigorian e il tenore Martin Muehle. I concerti sono quattro: martedì 29 dicembre alle 20, mercoledì 30 alle 17, giovedì 31 alle 16 e venerdì 1 gennaio alle 11.15.")
f.para("Il concerto del 1 gennaio è anche in televisione: Rai 1 lo trasmette dalle 12.20. Nel programma ci sono Verdi, Puccini, Respighi e Mascagni, e alla fine, come sempre, il coro «Va, pensiero» e il brindisi della «Traviata», «Libiam ne' lieti calici»: lo stesso brindisi del cenone, ma in musica.")
f.para("E a Orvieto? Dal 30 dicembre al 3 gennaio la città ospita Umbria Jazz Winter: 85 concerti, 19 gruppi e circa 120 musicisti in cinque luoghi del centro storico. Brad Mehldau suona il pianoforte da solo le sere dell'1, 2 e 3 gennaio, e il 1 gennaio pomeriggio c'è un concerto gospel nel Duomo. Una città intera che suona per cinque giorni.")
f.para("E il cinema? Giovedì 31 dicembre esce «Rocky sono io», la storia del giovane Stallone che vuole recitare nel suo film. Venerdì 1 gennaio arrivano tre film: «Angry Birds 3» per le famiglie, «The Debut» di Jesse Eisenberg e «Werwulf», un film di paura di Robert Eggers. La classifica del fine settimana è TO-FILL.")
f.para("Un dettaglio pratico: per il concerto del 1 gennaio alla Fenice ogni persona può comprare al massimo quattro biglietti. E chi resta a casa ha due concerti in televisione la stessa mattina: la Fenice su Rai 1 dalle 12.20 e, su Rai 2 dalle 12.30, il concerto di Capodanno di Vienna.", 23.5)
f.para("A Orvieto la musica è anche per i bambini: i laboratori UJ4Kids sono gratuiti le mattine del 30 e 31 dicembre e del 2 e 3 gennaio, e la banda Funk Off suona gratis per le strade del centro. Il jazz, qui, non è solo per gli esperti: è la festa di tutta la città.", 23.5)
f.gloss("il direttore d'orchestra 指揮者 · il soprano ソプラノ · il tenore テノール · il coro 合唱団 · il brindisi 乾杯。")
f.head("DUE MODI DI FESTEGGIARE", 25)
f.para("Venezia o Orvieto? Alla Fenice si ascolta l'opera in teatro, in silenzio; a Orvieto si cammina per le strade con la musica jazz. Il 31 dicembre, a Orvieto, c'è anche un cenone jazz con il conto alla rovescia a mezzanotte.", 23.5)
f.head("IL CONSIGLIO", 25)
f.para("Il 31 dicembre: cenone a casa o concerto in piazza. Il 1 gennaio: la Fenice in televisione la mattina, un film nuovo il pomeriggio. Buon anno in musica!", 23.5)
f.head("E SANREMO?", 25)
f.para("La musica di febbraio è già pronta: i 25 Campioni di Sanremo 2027 sono stati annunciati l'11 dicembre e le canzoni sono nuove, ancora segrete. A pagina 5 leggiamo i nomi e i titoli: le canzoni le ascolteremo solo al Festival, dal 16 al 20 febbraio.", 23.5)
f.para("Intanto, la notte del 31 dicembre, alcuni cantanti di Sanremo sono già nelle piazze: Salmo canta a Sassari, per esempio. Prima la piazza, poi il palco dell'Ariston.", 23.5)
f.para("E per chi ama le storie: «Rocky sono io» racconta un giovane attore sconosciuto che scrive un film e vuole esserne il protagonista. È una storia vera di cinquant'anni fa: credere in un'idea, anche quando nessuno ci crede.", 23.5)
f.end_report()

ix = COLX[3]
image(p, "fenice.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "1950年ヴェネツィアのフェニーチェ劇場のRenato Capecchi：この劇場で新年コンサートが行われる。",
              "写真：作者不詳 — Wikimedia Commons、パブリックドメイン")
facts = ["1 gennaio, ore 11.15: il concerto della Fenice, in tv dalle 12.20.",
         "Orvieto, 30 dicembre–3 gennaio: 85 concerti jazz.",
         "1 gennaio: tre film nuovi al cinema."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? A Capodanno preferisci l'opera, il jazz o il cinema? イタリア語で2文書いてください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　あなたは？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P3 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　3ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページ · 番号で探しなさい", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("3ページを読んで正しい答えを選びなさい。")
e.ex("A2", "選択問題", "B", "フェニーチェ1月1日は11時15分",
     "Il concerto del 1 gennaio alla Fenice è... A. alle 16 · B. alle 11.15 · C. alle 20", size=20, gap=8)
e.ex("A2", "選択問題", "C", "オルヴィエートでジャズ85公演",
     "A Orvieto i concerti jazz sono... A. 19 · B. 120 · C. 85", size=20, gap=8)
e.ex("B1", "選択問題", "B", "Nosedaが管弦楽と合唱を指揮",
     "Chi dirige alla Fenice? A. Brad Mehldau · B. Gianandrea Noseda · C. Marco Liorni", size=20, gap=8)
e.ex("A2", "選択問題", "A", "「Rocky sono io」は12月31日公開",
     "«Rocky sono io» esce... A. il 31 dicembre · B. il 1 gennaio · C. il 3 gennaio", size=20, gap=8)
e.ex("B1", "選択問題", "C", "「Werwulf」はEggersの恐怖映画",
     "«Werwulf» è... A. una commedia · B. un film per bambini · C. un film di paura", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("本文のことばで完成させなさい。注意：複数形になることばもあります。")
e.para("orchestra · coro · soprano · tenore · concerto · palco", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "文を完成させなさい", "orchestra", "Nosedaはフェニーチェ管弦楽を指揮",
     "Noseda dirige l'___ e il coro della Fenice.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "coro", "「Va, pensiero」はヴェルディの合唱",
     "«Va, pensiero» è il ___ più famoso di Verdi.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "soprano", "Asmik Grigorianはソプラノ",
     "Asmik Grigorian è il ___ del concerto.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "tenore", "Martin Muehleはテノール",
     "Martin Muehle è il ___ del concerto.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "concerti", "オルヴィエートで85公演",
     "A Orvieto ci sono 85 ___ in cinque giorni.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "palco", "2月にアリストン劇場の舞台へ",
     "A febbraio i cantanti salgono sul ___ dell'Ariston.", instr="穴埋め", size=20, gap=8)
e.keep_next(260)
e.head("C　IL FUTURO DELLA MUSICA", 25)
e.bridge("単純未来で完成させなさい。")
e.ex("B1", "文を完成させなさい", "dirigerà", "dirigere（指揮する）未来形",
     "Il 1 gennaio Noseda ___ (dirigere) alla Fenice.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "suonerà", "suonare（演奏する）未来形",
     "Brad Mehldau ___ (suonare) il pianoforte a Orvieto.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "usciranno", "uscire（公開される）未来・複数",
     "Il 1 gennaio ___ (uscire) tre film nuovi.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "ascolteremo", "ascoltare（聴く）未来・noi形",
     "Le canzoni di Sanremo le ___ (ascoltare) a febbraio.", instr="穴埋め", size=20, gap=8)
e.keep_next(430)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("ことばを正しい順序に並べなさい。")
e.ex("B1", "文を作りなさい", "Il concerto della Fenice è il 1 gennaio.", "主語＋動詞",
     "il concerto della Fenice / è / il 1 gennaio → ___", instr="文を作りなさい", size=20, gap=8)
e.ex("A2", "文を作りなさい", "A Orvieto ci sono 85 concerti.", "場所＋ci sono",
     "a Orvieto / ci sono / 85 concerti → ___", instr="文を作りなさい", size=20, gap=8)
e.ex("B1", "文を作りなさい", "Tre film nuovi escono il 1 gennaio.", "主語＋動詞",
     "tre film nuovi / escono / il 1 gennaio → ___", instr="文を作りなさい", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　スポーツ", "La Lucerna", "LIVELLO B1　Sci, pallavolo e Serie A　スキー、バレーボール、セリエA")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Prima lo sci, poi la pallavolo, infine il calcio", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello: B1")
f.para("La settimana comincia sulla neve: lunedì 28 dicembre, a Bormio, la Coppa del Mondo di sci torna sulla pista Stelvio con la discesa libera maschile, alle 11.30; martedì 29, alla stessa ora, c'è il super-G. La Stelvio è lunga 3.442 metri, con un dislivello di 1.023 metri: dopo i Giochi di Milano Cortina, la Coppa del Mondo torna a casa. I risultati sono TO-FILL.")
f.para("E la pallavolo? Martedì 29 e mercoledì 30 dicembre si giocano i quarti di finale della Coppa Italia, in gara unica: chi vince va alla Final Four di Roma, il 6 e 7 febbraio. Le partite sono Piacenza–Modena, Perugia–Monza, Trentino–Verona e Civitanova–Cisterna. Le quattro semifinaliste sono TO-FILL.")
f.para("E il calcio? La Serie A riprende sabato 2 gennaio con la 17ª giornata: la prima partita del nuovo anno è Cagliari–Genoa, alle 12.30, e la sera c'è Monza–Milan alle 20.45. Domenica 3 gennaio chiude Bologna–Juventus, alle 20.45. I risultati e la classifica sono TO-FILL.")
f.para("E il 1 gennaio? A Roma, a mezzogiorno, è atteso il tradizionale tuffo nel Tevere dal Ponte Cavour: un salto nell'acqua fredda per cominciare l'anno. È una tradizione dal 1946, ma si guarda soltanto: il fiume è freddo e la corrente è forte.")
f.para("A Bormio c'è una novità: lunedì 28 dicembre la premiazione della discesa libera è in piazza Cavour, nel centro del paese, gratis per tutti. Il vincitore riceve anche un anello speciale, la Stele della Stelvio. I biglietti per le tribune partono da 39 euro.", 23.5)
f.para("E dopo i quarti di Coppa, la pallavolo continua: sabato 2 gennaio Perugia gioca contro Milano in campionato e domenica 3 ci sono cinque partite, con Trentino–Verona per la seconda volta in quattro giorni. Nel calcio, invece, dopo la 17ª giornata si gioca subito: la 18ª è dal 5 al 7 gennaio, anche il giorno della Befana.", 23.5)
f.gloss("la discesa libera 滑降 · il super-G スーパーG · i quarti di finale 準々決勝 · la gara unica 1試合制 · la ripresa 再開。")
f.end_report()

bx = COLX[3]
image(p, "bormio.jpg", bx, 200, CW, 150)
cy3 = caption(p, bx, 350, CW, "ミラノ・コルティーナ大会のためのボルミオの観客席：12月28日月曜日、ここにスキー・ワールドカップが戻る。",
              "写真：Dispe — Wikimedia Commons、CC0")
cb = cy3 + 24
p.rect(bx, cb, CW, 430, fill=BOX)
p.text(bx + 22, cb + 34, "LA 17ª GIORNATA DI SERIE A", 18.5, "sans", True, OLIVE)
p.text(bx + 22, cb + 58, "SABATO 2 E DOMENICA 3 GENNAIO", 18.5, "sans", True, OLIVE)
partite = [
    "Sab 12.30 — Cagliari–Genoa",
    "Sab 15.00 — Fiorentina–Lazio",
    "Sab 15.00 — Torino–Venezia",
    "Sab 18.00 — Roma–Frosinone",
    "Sab 20.45 — Monza–Milan",
    "Dom 12.30 — Inter–Sassuolo",
    "Dom 15.00 — Como–Lecce",
    "Dom 15.00 — Udinese–Atalanta",
    "Dom 18.00 — Parma–Napoli",
    "Dom 20.45 — Bologna–Juventus",
]
yy3 = cb + 78
for t in partite:
    p.text(bx + 22, yy3 + 20, t, 20, "serif", False, INK)
    yy3 += 29
p.para(bx + 22, yy3 + 12, "Dieci partite, quattro orari al giorno: risultati TO-FILL.", 17.5, "sans", False, GREY, CW - 44, 1.3)
ey3 = cb + 430 + 26
etvous = "E tu? Sci, pallavolo o calcio: qual è il tuo sport di Capodanno? 2文書いてください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　あなたは？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "IL PROGRAMMA SPORTIVO DELLA SETTIMANA　今週のスポーツ予定", 26, "sans", True, OLIVE)
rows = [
    ("LUN 28.12", "Sci, Bormio: discesa libera maschile 11.30", "Premiazione in piazza Cavour"),
    ("MAR 29.12", "Sci, Bormio: super-G 11.30", "Pallavolo: Piacenza–Modena 20.45"),
    ("MER 30.12", "Pallavolo, Coppa Italia: tre quarti di finale", "Perugia, Trentino, Civitanova"),
    ("VEN 01.01", "Roma: tuffo nel Tevere a mezzogiorno (atteso)", "Si guarda, non si imita"),
    ("SAB 02.01", "Serie A: Cagliari–Genoa 12.30, Monza–Milan 20.45", "Pallavolo: Perugia–Milano 20.30"),
    ("DOM 03.01", "Serie A: Bologna–Juventus 20.45", "Pallavolo: cinque partite"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 1150, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "Risultati di sci, pallavolo e Serie A: TO-FILL, da inserire dopo le gare.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　4ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページ · 番号で探しなさい", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("4ページを読んで正しい答えを選びなさい。")
e.ex("B1", "選択問題", "B", "ボルミオ滑降は12月28日月曜日",
     "La discesa libera a Bormio è... A. martedì 29 dicembre · B. lunedì 28 dicembre · C. sabato 2 gennaio", size=20, gap=8)
e.ex("B1", "選択問題", "B", "ステッルヴィオは3.442メートル",
     "La pista Stelvio è lunga... A. 1.023 metri · B. 3.442 metri · C. 2.000 metri", size=20, gap=8)
e.ex("B1", "選択問題", "A", "2027年最初の試合はCagliari–Genoa",
     "La prima partita di Serie A del 2027 è... A. Cagliari–Genoa · B. Monza–Milan · C. Bologna–Juventus", size=20, gap=8)
e.ex("B1", "選択問題", "B", "カップ準々決勝は12月29・30日",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=20, gap=8)
e.ex("B1", "選択問題", "A", "テヴェレ川飛び込みは1月1日正午予定",
     "Il tuffo nel Tevere è atteso... A. il 1 gennaio a mezzogiorno · B. il 31 dicembre a mezzanotte · C. il 6 gennaio", size=20, gap=8)
e.keep_next(520)
e.head("B　LE PAROLE", 25)
e.match_set("B1", "語彙の組み合わせ",
            ["la discesa libera", "i quarti di finale", "la gara unica", "la ripresa"],
            ["1試合だけ：勝者が進む",
             "最も速いスキー競技",
             "休止後にリーグ再開",
             "準決勝4枠をかけた4試合"],
            ["b", "d", "a", "c"],
            ["discesa libera＝最速の競技 (b)", "quarti＝4試合 (d)",
             "gara unica＝1試合だけ (a)", "ripresa＝再開 (c)"],
            instr="意味を合わせなさい")
e.head("C　I COMPARATIVI", 25)
e.bridge("比較級で完成させなさい。")
e.ex("B1", "文を完成させなさい", "più lunga", "ステッルヴィオは標高差より長い",
     "La pista è ___ del dislivello. (lunga)", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "meno", "スーパーGは滑降より遅い",
     "Il super-G è ___ veloce della discesa libera. (poco)", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "più bella", "その日一番美しい試合",
     "Per i tifosi, Bologna–Juventus è la partita ___ della giornata. (bella)", instr="穴埋め", size=20, gap=8)
e.ex("B2", "文を完成させなさい", "meglio", "beneの比較級はmeglio（不規則）",
     "La squadra gioca bene. → La squadra gioca ___ (bene).", instr="穴埋め", size=20, gap=8)
e.head("D　IL FUTURO DELLO SPORT", 25)
e.bridge("単純未来で完成させなさい。")
e.ex("B1", "文を完成させなさい", "tornerà", "tornare（戻る）未来形：tornerà",
     "La Coppa del Mondo ___ (tornare) a Bormio lunedì 28.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "giocheranno", "giocare（試合する）未来・loro形",
     "Sabato 2 gennaio le squadre ___ (giocare) la 17ª giornata.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "vinceranno", "vincere（勝つ）未来・loro形",
     "Quattro squadre ___ (vincere) i quarti di Coppa Italia.", instr="穴埋め", size=20, gap=8)
e.ex("B2", "文を完成させなさい", "ci saranno", "esserci（ある）未来・複数",
     "Domenica 3 gennaio ___ (esserci) cinque partite di pallavolo.", instr="穴埋め", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "guarderemo", "guardare（見る）未来・noi形",
     "Noi ___ (guardare) Bologna–Juventus domenica sera.", instr="穴埋め", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
