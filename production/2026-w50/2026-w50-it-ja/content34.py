# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　文化", "La Lucerna", "A2 → B1　Otello alla Scala　オテッロ、スカラ座で")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Otello alla Scala: la Prima del 7 dicembre", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2 → B1")
f.para("Lunedì 7 dicembre, alle 18, il Teatro alla Scala apre la stagione 2026/27 con «Otello» di Giuseppe Verdi: è la Prima, la serata più importante dell'anno per il teatro di Milano. Dirige Myung-Whun Chung, al debutto come direttore musicale; la regia è di Damiano Michieletto, alla sua prima Prima.")
f.para("Nel cast: Brian Jagde è Otello, Eleonora Buratto è Desdemona, Luca Salsi è Jago. La diretta è su Rai 1 dalle 17.45 e su Rai Radio 3. E la Scala esce dal teatro: la Prima Diffusa, dal 30 novembre al 7 dicembre, porta l'opera in circa 40 luoghi di Milano; venerdì 4 dicembre c'è stata l'anteprima per gli Under 30.")
f.para("Cinquant'anni fa, il 7 dicembre 1976, la Prima della Scala andò in televisione per la prima volta: lo stesso «Otello», diretto da Carlos Kleiber, con la regia di Franco Zeffirelli. È solo una riga di storia: la notizia è la Prima di quest'anno.")
f.gloss("la Prima · il direttore musicale · la regia · il cast · la diretta.")
f.head("SANTA LUCIA: DUE ITALIE", 25)
f.para("Domenica 13 dicembre è Santa Lucia. A Siracusa, la città della santa, la mattina c'è il pontificale in Cattedrale, alle 10.30; il pomeriggio, dalle 15.00, la grande processione del simulacro d'argento, del 1599, dal Duomo di Ortigia alla basilica di Santa Lucia al Sepolcro. In Sicilia il 13 dicembre non si mangiano pane e pasta: si prepara la cuccìa, grano bollito con ricotta, e a Palermo le arancine.", 23.5)
f.para("Al Nord, invece, Santa Lucia porta i doni ai bambini nella notte tra il 12 e il 13 dicembre: la letterina, il fieno e le carote per l'asinello, i dolci e i regali al mattino. Due Italie, una sola santa: il nome Lucia viene da «lux», la luce.", 23.5)
f.head("TORINO FILM FESTIVAL", 25)
f.para("Il Torino Film Festival, 44ª edizione, ha chiuso mercoledì 2 dicembre. Lungometraggi: miglior film «L'Espèce explosive» di Sarah Arnold; premio speciale della giuria a «Girl in the Night» di Luka Marčetić; migliori interpretazioni a Renate Reinsve e Helene Bjørnebye («Butterfly») e ad Alicia Vikander e Victoria Pedretti («The Last Day»); miglior sceneggiatura «Paradise». Documentari: miglior film «Dream of Another Summer» di Irene Bartolomé; premio speciale a «Les Survivants du Che». Cortometraggi: miglior film ex aequo «Qué tú hace, Sara?» e «Monochrome»; premio speciale a «Madre mía».", 23.5)
f.head("BOOKCITY: IL BILANCIO", 25)
f.para("BookCity Milano, 15ª edizione, si è chiusa domenica 29 novembre al Teatro Franco Parenti, con Samantha Harvey e Paolo Giordano. Il bilancio ufficiale: 537 appuntamenti curati da BookCity con editori, fondazioni e sponsor, più gli eventi della città e delle province. La prossima edizione è dal 22 al 28 novembre 2027.", 23.5)
f.end_report()

# col 3: verdi portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "verdi.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Giuseppe Verdi (1813–1901): «Otello» è la sua penultima opera, dal dramma di Shakespeare.",
              "Foto: Ferdinand Mulnier — Wikimedia Commons, dominio pubblico")
facts = ["Lunedì 7, ore 18: la Prima della Scala, «Otello» di Verdi.",
         "Venerdì 4: l'anteprima Under 30 della Prima.",
         "Domenica 13: Santa Lucia a Siracusa e al Nord."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale opera o quale film hai visto quest'anno? Scrivi due frasi in italiano e mandale alla redazione."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20 + len(wrap("今年はどんなオペラや映画を見た？イタリア語で2文書いて編集部に送ってください。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　あなたは？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "今年はどんなオペラや映画を見た？イタリア語で2文書いて編集部に送ってください。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　3ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページ · 番号で探しなさい", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("3ページを読んで正しい答えを選びなさい。")
e.ex("A2", '選択問題', "B", 'プリマは12月7日月曜日だ。',
     "La Prima della Scala è... A. il 6 dicembre · B. il 7 dicembre · C. l'11 dicembre", size=20, gap=8)
e.ex("A2", '選択問題', "C", '「オテッロ」はヴェルディのオペラだ。',
     "«Otello» è un'opera di... A. Puccini · B. Rossini · C. Verdi", size=20, gap=8)
e.ex("B1", '選択問題', "A", '音楽監督はチョン・ミョンフンだ。',
     "Il direttore musicale è... A. Myung-Whun Chung · B. Damiano Michieletto · C. Brian Jagde", size=20, gap=8)
e.ex("A2", '選択問題', "B", '聖ルチアの祝日は12月13日日曜日だ。',
     "Santa Lucia è... A. sabato 12 dicembre · B. domenica 13 dicembre · C. martedì 8 dicembre", size=20, gap=8)
e.ex("B1", '選択問題', "A", '次のブックシティは2027年11月22–28日だ。',
     "La prossima BookCity è... A. dal 22 al 28 novembre 2027 · B. dal 23 al 29 novembre 2026 · C. dal 16 al 20 febbraio 2027", size=20, gap=8)
e.keep_next(260)  # B head + bridge + word box + first ex must stay in one column
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("本文の語で補いなさい。")
e.para("Prima · regia · diretta · cast · processione · bilancio", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", '文を完成させなさい', "Prima", 'プリマはスカラ座で最も大切な夜だ。',
     "La ___ è la serata più importante della Scala.", instr='穴埋め', size=20, gap=8)
e.ex("A2", '文を完成させなさい', "regia", '演出はダミアーノ・ミキエレットだ。',
     "La ___ è di Damiano Michieletto.", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "diretta", '生中継はRai 1で17時45分からだ。',
     "La ___ è su Rai 1 dalle 17.45.", instr='穴埋め', size=20, gap=8)
e.ex("A2", '文を完成させなさい', "cast", '出演：ヤグデ、ブラット、サルシ。',
     "Nel ___: Jagde, Buratto e Salsi.", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "processione", '行列はオルティージャの大聖堂から出発する。',
     "La ___ parte dal Duomo di Ortigia.", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "bilancio", 'ブックシティの実績：直接企画したイベント537件。',
     "Il ___ di BookCity: 537 appuntamenti curati.", instr='穴埋め', size=20, gap=8)
e.keep_next(260)  # C head + bridge + first ex must stay in one column
e.head("C　I DUE PASSATI", 25)
e.bridge("近過去（passato prossimo）か半過去（imperfetto）で補いなさい。")
e.ex("B1", '文を完成させなさい', "ha aperto", 'aprire al passato prossimo → ha aperto',
     "La Scala ___ (aprire) la stagione con «Otello».", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "è andata", 'andare al passato prossimo → è andata',
     "Cinquant'anni fa la Prima ___ (andare) in televisione.", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "portava", "portare all'imperfetto → portava",
     "Santa Lucia ___ (portare) i doni ai bambini.", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "si è chiusa", 'chiudersi al passato prossimo → si è chiusa',
     "BookCity ___ (chiudersi) domenica 29 novembre.", instr='穴埋め', size=20, gap=8)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("語を正しい順序に並べなさい。")
e.ex("B1", '文を作りなさい', "La Scala apre la stagione con Otello.", '主語 + 動詞',
     "la Scala / apre / la stagione / con Otello → ___", instr='文を作りなさい', size=20, gap=8)
e.ex("A2", '文を作りなさい', "Santa Lucia è domenica 13 dicembre.", '主語 + 動詞 + 日付',
     "Santa Lucia / è / domenica 13 dicembre → ___", instr='文を作りなさい', size=20, gap=8)
e.ex("B1", '文を作りなさい', "La diretta è su Rai 1 dalle 17.45.", '主語 + 動詞 + 場所 + 時間',
     "la diretta / è / su Rai 1 / dalle 17.45 → ___", instr='文を作りなさい', size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　スポーツ", "La Lucerna", "LIVELLO B1　Serie A: risultati e classifica　セリエA：結果と順位表")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La 13ª giornata: la Lazio in vetta", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello di lettura: B1")
f.para("La 13ª giornata regala gol e spettacolo: otto partite giocate, dal 27 al 29 novembre. La Lazio vince 2–1 a Torino e resta capolista con 35 punti. La Roma vince 4–0 con il Monza, l'Inter vince 4–0 con il Genoa, il Como batte 3–0 la Juventus.")
f.para("Gli altri: Venezia–Bologna 0–0, Frosinone–Parma 3–0, Udinese–Fiorentina 1–0, Sassuolo–Napoli 0–0 — due pareggi senza gol. Lunedì 30 novembre le ultime due: Lecce–Atalanta 1–2 (Elmas e Krstović per l'Atalanta, Berisha per il Lecce) e Cagliari–Milan 0–1, gol di Rabiot all'8'. Il Milan sale a 30 punti, quarto; il Como è quinto con 29.")
f.para("E la 12ª giornata? Si è chiusa lunedì 23 novembre con Monza–Fiorentina 3–0: doppietta di Varela, al 45' su rigore e al 51', e gol di Robinson al 59'. Il Monza sale a 10 punti, la Fiorentina resta a 9.")
f.para("E adesso? La 14ª giornata si gioca dal 4 al 7 dicembre. Domenica 13 dicembre c'è il derby: Lazio–Roma alle 12.30, allo Stadio Olimpico; poi Napoli–Milan alle 20.45. La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista. Venerdì 11 dicembre la 15ª giornata comincia con Udinese–Frosinone, alle 20.45.")
f.para("E in Europa? La 5ª giornata di Champions è stata una festa per le italiane: Como–AEK Atene 1–0, Manchester City–Napoli 2–2, Inter–Stoccarda 2–0, Paris Saint-Germain–Roma 2–2. Il Como è terzo con 12 punti, l'Inter è 12ª con 9, la Roma è 25ª con 5, il Napoli è 28º con 4. La 6ª giornata è l'8 e il 9 dicembre. E in Coppa Italia? Martedì 1º dicembre Inter–Genoa, mercoledì 2 Como–Cremonese, giovedì 3 Juventus–Sassuolo: gara secca, chi vince va ai quarti. Risultati: Inter–Genoa 1–0 (Pavard), Como–Cremonese 0–2 (Fellipe Jack e Berti), Juventus–Sassuolo 2–1 (Douglas Luiz, autogol di Cabal, rigore di Kolo Muani). Inter, Cremonese e Juventus sono ai quarti di finale. Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.")
f.gloss("la capolista · il pareggio · la rimonta · il girone · i rigori.")
f.end_report()

# col 3: nazionale image + classifica + e tu? (sequential)
bx = COLX[3]
image(p, "nazionale1938.jpg", bx, 200, CW, 110)
cy3 = caption(p, bx, 310, CW, "Una vecchia foto della Nazionale italiana: la maglia azzurra non cambia mai.",
              "Foto: Wikimedia Commons — dominio pubblico")
cb = cy3 + 24
p.rect(bx, cb, CW, 470, fill=BOX)
p.text(bx + 22, cb + 40, "LA CLASSIFICA　DOPO 13 GIORNATE", 18.5, "sans", True, OLIVE)
classifica = [
    "1. Lazio — 35 punti",
    "2. Roma — 33 punti",
    "3. Inter — 32 punti",
    "4. Milan — 30 punti",
    "5. Como — 29 punti",
    "6. Frosinone — 23 punti",
    "7. Juventus — 21 punti",
]
yy3 = cb + 78
for t in classifica:
    p.text(bx + 22, yy3 + 21, t, 21, "serif", False, INK)
    yy3 += 44  # 7 rows now: 54.4px steps overflowed the 470 box + note into the E TU? box
p.para(bx + 22, yy3 + 14, "Classifica completa dopo la 13ª giornata: lunedì 30 novembre il Milan ha vinto 1–0 a Cagliari.", 19, "sans", False, GREY, CW - 44, 1.35)
ey3 = cb + 470 + 26
etvous = "E tu? Quale partita guardi domenica 13 dicembre? Scrivi due frasi in italiano."
# ja-fix (2026-12-05): E TU? box must end <= 1156 — the schedule-table first
# row rect starts at y=1156 and covers any ink below it. The 2-line reader
# line ended the box at 1190.95 and its 2nd line was cut (occlusion 3 COVER).
# Fix: 1-line reader line + 6px tighter gaps (14/14). Box now ends ~1150.
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 14 + len(wrap("12月13日の試合を2文で書こう。", "sans", False, 20, CW - 44)) * 29 + 14
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　あなたは？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 14, "12月13日の試合を2文で書こう。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- schedule table (full width, compact) ----
ty = 1140
p.text(MX, ty, "IL PROGRAMMA DELLA 15ª GIORNATA　15節の日程（12月11–14日）", 26, "sans", True, OLIVE)
rows = [
    ("VEN 11.12", "Udinese – Frosinone 20.45", ""),
    ("SAB 12.12", "Cagliari – Venezia 15.00", "Lecce – Sassuolo 18.00"),
    ("SAB 12.12", "Como – Bologna 20.45", ""),
    ("DOM 13.12", "Lazio – Roma 12.30", "Inter – Torino 15.00"),
    ("DOM 13.12", "Parma – Fiorentina 18.00", "Napoli – Milan 20.45"),
    ("LUN 14.12", "Atalanta – Genoa 18.30", "Juventus – Monza 20.45"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 700, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "La 15ª giornata si gioca dall'11 al 14 dicembre: il derby Lazio–Roma è domenica 13 dicembre alle 12.30.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　4ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページ · 番号で探しなさい", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("4ページを読んで正しい答えを選びなさい。")
e.ex("B1", '選択問題', "B", 'ラツィオは35ポイントだ。',
     "La Lazio ha... A. 32 punti · B. 35 punti · C. 33 punti", size=20, gap=8)
e.ex("B1", '選択問題', "B", 'インテル–ジェノアは4–0で終わる。',
     "Inter–Genoa finisce... A. 4–4 · B. 4–0 · C. 1–5", size=20, gap=8)
e.ex("B1", '選択問題', "A", 'コモはユヴェントスに3–0で勝つ。',
     "Como–Juventus finisce... A. 3–0 · B. 0–0 · C. 4–0", size=20, gap=8)
e.ex("B1", '選択問題', "C", 'モンツァ–フィオレンティーナは3–0、ヴァレラが2得点。',
     "Monza–Fiorentina finisce... A. 0–0 · B. 1–0 · C. 3–0", size=20, gap=8)
e.ex("B1", '選択問題', "B", 'ダービーは12月13日日曜日12時30分だ。',
     "Il derby Lazio–Roma è... A. sabato 12 dicembre · B. domenica 13 dicembre · C. lunedì 14 dicembre", size=20, gap=8)
e.keep_next(520)  # B head must stay with its match_set block
e.head("B　LE PAROLE", 25)
e.match_set("B1", '語彙の組み合わせ',
            ["la capolista", "il rigore", "il pareggio", "la rimonta"],
            ["il gol dal dischetto, dopo un fallo in area",
             "il recupero di una squadra che va sotto",
             "il risultato di parità, 4–4",
             "la prima in classifica, la squadra in vetta"],
            ["d", "a", "c", "b"],
            ['capolista = 順位表の首位 (d)', 'rigore = ペナルティーのゴール (a)', 'pareggio = 引き分け (c)', 'rimonta = 逆転 (b)'],
            instr='単語と意味を合わせなさい')
e.head("C　I COMPARATIVI", 25)
e.bridge("比較級で補いなさい（順位表を見て）。")
e.ex("B1", '文を完成させなさい', "più", 'ラツィオ（35）はローマ（33）よりポイントが多い。',
     "La Lazio ha ___ punti della Roma. (molti)", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "meno", 'ユヴェントス（21）はコモ（29）よりポイントが少ない。',
     "La Juventus ha ___ punti del Como. (pochi)", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "più bella", 'コモ–ユヴェントスは今節で最も美しい試合だ。',
     "Per i tifosi, Como–Juventus è la partita ___ della giornata. (bella)", instr='穴埋め', size=20, gap=8)
e.ex("B2", '文を完成させなさい', "meglio", 'bene: il comparativo irregolare → meglio',
     "La Lazio gioca bene. → La Lazio gioca ___ (bene).", instr='穴埋め', size=20, gap=8)
e.head("D　IL PASSATO DELLO SPORT", 25)
e.bridge("近過去（passato prossimo）で補いなさい。")
e.ex("B1", '文を完成させなさい', "ha vinto", 'vincere: la Lazio → ha vinto',
     "La Lazio ___ (vincere) 2–1 a Torino.", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "ha segnato", 'segnare: Varela → ha segnato',
     "Varela ___ (segnare) due gol contro la Fiorentina.", instr='穴埋め', size=20, gap=8)
e.ex("B2", '文を完成させなさい', "sono arrivati", 'arrivare con essere, plurale → sono arrivati',
     "I tifosi ___ (arrivare) allo stadio alle cinque.", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "abbiamo guardato", 'guardare con avere → abbiamo guardato',
     "Noi ___ (guardare) la partita in televisione.", instr='穴埋め', size=20, gap=8)
e.ex("B1", '文を完成させなさい', "ha pareggiato", 'pareggiare: il Napoli → ha pareggiato',
     "Il Napoli ___ (pareggiare) 2–2 a Manchester.", instr='穴埋め', size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
