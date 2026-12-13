# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1　表紙 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL.6　第6号", 23, "sans", True, OLIVE)
p.text(975, 92, "毎週、日本語で　Settimanale　日本人が読んでいる日本語を読む", 21, "sans", False, GREY, anchor="middle")
p.text(RIGHT, 92, "2026年11月30日（月）〜12月6日（日）", 23, "sans", False, GREY, anchor="end")
p.hline(MX, RIGHT, 112, OLIVE, 1.6)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "日本語版　VOL.6　大の里　流行語　紅葉　イルミネーション", 40, "serif", True, INK, anchor="middle")
p.text(975, 372, "日本語を学ぶ人のための週刊新聞 — 本物の日本を、日本語で", 19, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "大の里、九州場所で優勝！", 36, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "11月22日（日）千秋楽、13勝2敗で横綱初の連覇です。", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "La vittoria di Ōnosato　Continua a p. 4", 24, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Parole di moda: annuncio il 1º dicembre", 21, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "トップニュース　Titolo", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "大の里、13勝2敗で優勝", 56, "serif", True, INK, 1388, 1.06)
p.text(MX, hy + 30, "横綱として初めての連覇 — 九州場所で初めての優勝です", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Lucerna編集部　読むレベル：A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("大の里は、13勝2敗で優勝しました。11月22日（日よう日）の千秋楽です。結びの一番で、豊昇龍に押し出しで勝ちました。若元春と13勝2敗で並びました。優勝決定戦で、若元春に渡し込みで勝ちました。")
f.para("1日（火よう日）は、流行語の発表の日です。『新語・流行語大賞』のトップテンと大賞は、12月1日（火よう日）午後2時に、東京會舘で発表されました。ノミネート30語は、11月5日に発表されました。大賞は「りくりゅう」です。トップテンは、「あかり、信じてるからな」「AI暴走」「言語化」「酷暑日」「消費税1％」「好きすぎて滅！」「ちいかわ（現象）」「ナフサ」「ボンボンドロップシール（ボンドロ）」「りくりゅう」です。")
f.bridge("「りくりゅう」は、フィギュアスケートの三浦璃来選手と木原龍一選手のペアの名前です。")
f.para("紅葉の見頃は、大阪へ移っています。日本気象株式会社の11月4日の予報では、東京の紅葉は11月30日（月よう日）ごろ、大阪は12月6日（日よう日）ごろです。六義園は、12月1日ごろです。イチョウは、東京が11月29日ごろ、大阪が11月27日ごろです。")
f.para("『Lucerna』日本語版の第6号です。今週も、本物の日本のニュースを、やさしい日本語でお届けします。どうぞ楽しんでください！")
f.gloss("結びの一番 l’ultimo incontro　優勝決定戦 lo spareggio per il titolo　渡し込み una mossa di sumo　見頃 il momento migliore.")
f.box("数字で見る今週　La settimana in cifre", [
    ("22 — 千秋楽は11月22日（日）です", "serif", False, INK, 20, 1.35),
    ("13 — 大の里の勝ち星は13です", "serif", False, INK, 20, 1.35),
    ("30 — 東京の紅葉は11月30日ごろです", "serif", False, INK, 20, 1.35),
    ("1 — 流行語の発表は12月1日（火）です", "serif", False, INK, 20, 1.35),
])
f.head("今すぐ練習　Esercitati ora", 25)
f.ex("A2", "completamento", "13", "Ōnosato ha vinto 13 incontri",
     "大の里は ___ 勝2敗で優勝しました。", size=19.5, gap=6)
f.ex("A2", "completamento", "22", "L'ultimo giorno è il 22 novembre (domenica)",
     "千秋楽は11月 ___ 日（日）です。", size=19.5, gap=6)
f.ex("A2", "completamento", "30", "Foglie di Tokyo: picco verso il 30 nov.",
     "東京の紅葉は11月 ___ 日ごろです。", size=19.5, gap=6)
f.ex("A2", "completamento", "6", "Foglie d’autunno a Osaka intorno al 6 dicembre",
     "大阪の紅葉は12月 ___ 日ごろです。", size=19.5, gap=6)
f.ex("A2", "completamento", "1", "Le parole di moda si annunciano il 1º dicembre",
     "流行語の発表は12月 ___ 日です。", size=19.5, gap=6)
f.ex("A2", "completamento", "大の里", "Lo yokozuna campione è Ōnosato",
     "優勝した横綱は「___」です。", size=19.5, gap=6)
f.end_report()

# ---- trend box (col 3) ----
gx, gw = COLX[3], CW
gy = 590
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "今週のトレンド", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "日本の「今、熱い話題」", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "発表と予報の日付つきでお届けします", 19, "sans", False, GREY)
topics = [
    "大の里優勝 — 13勝2敗、横綱初の連覇",
    "流行語大賞 — 1日（火）午後2時に発表",
    "紅葉の見頃 — 東京は30日、大阪は6日",
    "FNS歌謡祭 — 2日（水）第1夜",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
yy_n = p.para(gx + 22, byy + 24, "相撲の結果は、スポーツ報知などの報道（11月22日〜23日）です。", 19, "serif", False, GREY, gw - 44, 1.35)
yy_n2 = p.para(gx + 22, yy_n + 24, "紅葉の予報は、日本気象株式会社の発表（11月4日）です。", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, gy + 636, "出典：各発表・予報の日付は記事の中にあります", 17, "sans", False, GREY)
p.text(gx + 22, gy + 664, "Fonti e date negli articoli", 19, "sans", False, GREY)

# ---- contents (col 3) ----
sy = 1306
p.rect(gx, sy, gw, 330, fill=BOX)
p.text(gx + 22, sy + 40, "この号の内容　In questo numero", 24, "sans", True, OLIVE)
som = [
    ("2面", "冬のボーナスと映画の日", "A2"),
    ("3面", "FNS歌謡祭と紅白", "A2→B1"),
    ("4面", "大の里優勝とNHK杯", "B1"),
    ("5面", "M-1準決勝", "B1"),
    ("6面", "Jリーグ秋春制", "B2"),
    ("7面", "ボーナスと流行語", "A2→B2"),
    ("8面", "テストと答え", "Tutti i livelli"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

# ---- word of the week (col 3) ----
my = 1646
p.text(gx, my + 24, "今週のことば　Parola della settimana", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「連覇（れんぱ）」 — 2回続けて優勝することです。大の里は、横綱になって初めて連覇しました。", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "連覇 = due titoli di fila.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1884, LINE, 1.2)
iy = 1908
ix, iw = span_x(0, 2)
image(p, "hiroshige-maple.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "歌川広重の浮世絵。紅葉の木の下の人々です。東京の紅葉は、11月30日ごろ見頃です。（1面・6面）",
        "Utagawa Hiroshige — CC0 (Wikimedia Commons)")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1908, 2290, tag="P1-ryukougo")
f2.head("流行語の発表は12月1日", 25)
f2.para("「新語・流行語大賞」のトップテンと大賞は、12月1日（火よう日）午後2時に、東京會舘で発表されました。11月5日から30日まで、トップテンの予想キャンペーンもありました。大賞は「りくりゅう」です。（5面）", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1908, CW, 430, fill=BOX)
p.text(bx + 22, 1938, "短いニュース　In breve", 24, "sans", True, OLIVE)
brefs = [
    ("相撲", "大の里が優勝しました。13勝2敗です。（4面）"),
    ("紅葉", "東京の紅葉は30日ごろ、大阪は12月6日ごろです。（6面）"),
    ("NHK杯", "NHK杯（フィギュアスケート）は、男子マリニン選手、女子シン・ジア選手が優勝しました。（4面）"),
]
byy = 1968
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2346
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "クイズ　Quiz lampo", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Leggi la prima pagina e scegli la risposta giusta　Risposte a pagina 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "scelta multipla", "A", "Ōnosato: 13–2, titolo",
      "大の里は何勝何敗で優勝しましたか。 A. 13勝2敗　B. 9勝6敗　C. 11勝4敗", size=21)
qf.ex("A2", "scelta multipla", "B", "Parole di moda il 1º dicembre (mar)",
      "流行語の発表はいつですか。 A. 11月30日　B. 12月1日　C. 12月6日", size=21)
qf.ex("A2", "scelta multipla", "B", "Foglie di Tokyo: picco verso il 30 nov.",
      "東京の紅葉はいつごろですか。 A. 11月29日　B. 11月30日ごろ　C. 12月14日", size=21)
qf.ex("A2", "scelta multipla", "A", "Foglie d’autunno a Osaka intorno al 6 dicembre",
      "大阪の紅葉はいつごろですか。 A. 12月6日ごろ　B. 11月30日ごろ　C. 11月27日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-hyoushi.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　くらし", "Lucerna", "レベル A2　冬のボーナスと映画の日　Bonus invernale e Giornata del Cinema")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("12月は、ボーナスの月", 37)
f.byline("Lucerna編集部　読むレベル：A2")
f.para("冬のボーナスは、12月に支給されます。国家公務員は、12月10日（木よう日）に支給されます。民間の会社は、12月の上旬から中旬に支給するところが多いです。")
f.para("第一生命経済研究所の11月6日の予想では、2026年の冬のボーナスは、民間の会社で平均して前の年より3.0%増えます。6年続けて増えます。2025年の冬は、平均424,889円でした。")
f.para("人事院は、8月7日に、公務員のボーナスを年4.65か月から4.70か月に上げるよう勧告しました。政府は、10月9日に、勧告のとおりにすると決めました。JR東日本は、11月12日に、冬のボーナスは平均1,206,300円、3.2か月と発表しました。12月3日に支給されます。その会社の今まででいちばん多い金額です。")
f.para("平均は、みんなの金額ではありません。中央値は、30万円台です。平均よりずっと少ない人もいます。ボーナスの話を聞く時は、平均か中央値か、よく見ましょう。")
f.para("12月1日は、「映画の日」です。1896年11月25日から29日に、日本で初めて映画が公開されました。1956年に、この日が「映画の日」になりました。多くの映画館では、この日に割引があります。")
f.para("年賀状も、12月の準備です。例年、年賀状は11月1日ごろに発売されます。例年、12月15日ごろから、元旦に届く特別な受付が始まります。例年、12月25日ごろまでに投函すると、元旦に届きます。2026年の日程は、日本郵便の発表で確かめましょう。")
f.gloss("支給される pagato　平均 in media　中央値 la mediana　割引 lo sconto　投函 spedire per posta.")
f.head("12月の楽しみ", 25)
f.para("12月は、イルミネーションも始まります。東京ミッドタウン日比谷のイルミネーションは、11月12日から始まっています。（3面）")
f.gloss("始まる cominciare.")
f.end_report()

# col 3: numbers box + words box + あなた (sequential, measured)
ix = COLX[3]
nums = ["10日 — 公務員の支給日は12月10日です",
        "3.0% — 民間のボーナスは前の年より3.0%増えます",
        "424,889円 — 2025年の冬の平均です",
        "3日 — JR東日本は12月3日に支給します"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ボーナスの数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
fc = ["ボーナス — 会社からもらう特別なお金",
      "支給日 — お金をもらう日",
      "映画の日 — 12月1日、映画の記念日"]
fy3 = sy3 + sh + 26
fh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in fc) + 32
p.rect(ix, fy3, CW, fh, fill=BOX)
yy3 = fy3 + 16
p.text(ix + 22, yy3 + 26, "12月のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in fc:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = fy3 + fh + 26
etvous = "あなたは？冬のボーナスで、何を買いたいですか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Cosa vuoi comprare con il bonus invernale? Scrivi due frasi in giapponese e mandale.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　Ora tocca a te", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Cosa vuoi comprare con il bonus invernale? Scrivi due frasi in giapponese e mandale.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- season words strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "12月のことば　Parole di dicembre", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "ボーナスと映画の日の4つの言葉　Quattro parole su bonus e Giornata del Cinema", 20, "sans", False, GREY, anchor="end")
words = [
    ("ボーナス", "会社からもらう特別なお金", "Denaro speciale dell’azienda"),
    ("支給日（しきゅうび）", "お金をもらう日", "Giorno di pagamento"),
    ("映画の日（えいがのひ）", "12月1日、映画の記念日", "1º dicembre, Giornata del Cinema"),
    ("年賀状（ねんがじょう）", "新年のあいさつのハガキ", "Biglietto di Capodanno"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 28, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "文で覚えましょう：『12月に、ボーナスをもらいます。』", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Esercizi pagina 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　I livelli sono mescolati — trova il tuo numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　理解", 25)
e.bridge("第2版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "scelta multipla", "A", "Bonus dei dipendenti pubblici il 10 dicembre (gio)",
     "公務員のボーナスの支給日はいつですか。 A. 12月10日　B. 12月3日　C. 12月1日", size=19, gap=6)
e.ex("A2", "scelta multipla", "A", "Bonus privato: +3,0% rispetto all’anno scorso",
     "民間のボーナスは、前の年より何%増えますか。 A. 3.0%　B. 4.7%　C. 1.2%", size=19, gap=6)
e.ex("A2", "scelta multipla", "A", "Bonus invernale medio 2025: 424.889 yen",
     "2025年の冬のボーナスの平均はいくらですか。 A. 424,889円　B. 1,206,300円　C. 30万円", size=19, gap=6)
e.ex("A2", "scelta multipla", "A", "La Giornata del Cinema è il 1º dicembre",
     "「映画の日」はいつですか。 A. 12月1日　B. 12月10日　C. 11月25日", size=19, gap=6)
e.ex("A2", "scelta multipla", "A", "Bonus mediano: la fascia dei 300.000 yen",
     "ボーナスの中央値は、いくらぐらいですか。 A. 30万円台　B. 120万円台　C. 42万円台", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "completamento", "ボーナス", "Il bonus è un denaro speciale dell’azienda",
     "会社からもらう特別なお金を「___」と言います。", instr="completamento", size=19, gap=6)
e.ex("A2", "completamento", "支給日", "Il giorno in cui si ricevono i soldi si chiama giorno di pagamento",
     "お金をもらう日を「___」と言います。", instr="completamento", size=19, gap=6)
e.ex("A2", "completamento", "10", "Bonus dei dipendenti pubblici il 10 dicembre (gio)",
     "公務員のボーナスは12月 ___ 日（木）に支給されます。", instr="completamento", size=19, gap=6)
e.ex("A2", "completamento", "3", "JR East paga il bonus il 3 dicembre",
     "JR東日本は12月 ___ 日に支給します。", instr="completamento", size=19, gap=6)
e.ex("A2", "completamento", "映画の日", "Il 1º dicembre è la Giornata del Cinema",
     "12月1日は「___」です。", instr="completamento", size=19, gap=6)
e.head("C　数字と日付", 25)
e.bridge("第2版の数字と日付で答えてください。")
e.ex("A2", "completamento", "3.0", "Bonus privato: +3,0% rispetto all’anno scorso",
     "民間のボーナスは、前の年より ___ %増えます。", instr="completamento", size=19, gap=6)
e.ex("A2", "completamento", "4.70", "Bonus dei dipendenti pubblici: da 4,65 a 4,70 mensilità",
     "公務員のボーナスは、年4.65か月から ___ か月に上がります。", instr="completamento", size=19, gap=6)
e.ex("A2", "completamento", "25", "Come ogni anno: spedire i biglietti entro circa il 25 dicembre",
     "例年、年賀状は12月 ___ 日ごろまでに投函します。", instr="completamento", size=19, gap=6)
e.ex("A2", "completamento", "1", "Come ogni anno: biglietti di Capodanno in vendita da circa il 1º novembre",
     "例年、年賀状は11月 ___ 日ごろに発売されます。", instr="completamento", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("A2", "abbinamento",
            ["ボーナス", "支給日", "映画の日", "年賀状"],
            ["12月1日、映画の記念日",
             "新年のあいさつのハガキ",
             "お金をもらう日",
             "会社からもらう特別なお金"],
            ["d", "c", "a", "b"],
            ["ボーナス = il denaro speciale dell’azienda d", "支給日 = il giorno in cui si ricevono i soldi c", "映画の日 = la Giornata del Cinema, 1º dicembre a", "年賀状 = il biglietto di Capodanno b"],
            instr="abbinamento")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-kurashi.svg")
print("P2 saved, exercises so far:", len(REG))
