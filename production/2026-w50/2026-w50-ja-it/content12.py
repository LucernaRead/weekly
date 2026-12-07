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
p.text(MX, 92, "VOL.7　第7号", 23, "sans", True, OLIVE)
p.text(975, 92, "毎週、日本語で　Settimanale　日本人が読んでいる日本語を読む", 21, "sans", False, GREY, anchor="middle")
p.text(RIGHT, 92, "2026年12月7日（月）〜12月13日（日）", 23, "sans", False, GREY, anchor="end")
p.hline(MX, RIGHT, 112, OLIVE, 1.6)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "日本語版　VOL.7　流行語　GPファイナル　M-1　紅葉", 40, "serif", True, INK, anchor="middle")
p.text(975, 372, "日本語を学ぶ人のための週刊新聞 — 本物の日本を、日本語で", 19, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "流行語大賞、12月1日に発表！", 36, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "12月1日（火）午後2時、東京會舘で発表されました。", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "ことばの祭典　Continua a pag. 7", 24, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "M-1準決勝は12月3日", 21, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "トップニュース　In primo piano", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "2026年のことば、大賞は『りくりゅう』", 56, "serif", True, INK, 1388, 1.06)
p.text(MX, hy + 30, "『新語・流行語大賞』と『今年の新語』、同じ日に発表です", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Lucerna編集部　読むレベル：A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("流行語の大賞は、1日（火よう日）に発表されました。『2026 T&D保険グループ新語・流行語大賞』です。トップテンと大賞は、12月1日（火よう日）午後2時に、東京會舘で発表されました。ノミネート30語は、11月5日に発表されました。")
f.para("大賞は、『りくりゅう』です。トップテンは、『あかり、信じてるからな』『AI暴走』『言語化』『酷暑日』『消費税1％』『好きすぎて滅！』『ちいかわ（現象）』『ナフサ』『ボンボンドロップシール（ボンドロ）』です。")
f.para("三省堂の『今年の新語2026』も、1日の夜7時に発表されました。場所は、渋谷の東京カルチャーカルチャーです。『国語辞典ナイト』と一緒です。流行語大賞が世相の話題なら、こちらは辞書に載せる価値で選びます。（7面）")
f.para("京都の紅葉の見頃は、12月14日ごろです。日本気象株式会社の11月4日の予報です。高台寺と東寺のライトアップは、12月13日（日よう日）までです。『今年の漢字』の発表は、12月14日です。場所は、京都の清水寺です。")
f.para("『Lucerna』日本語版の第7号です。今週も、本物の日本のニュースを、やさしい日本語でお届けします。どうぞ楽しんでください！")
f.gloss("ノミネート 候補に選ばれること — essere scelto come candidato　見頃 il momento migliore　発表 l’annuncio.")
f.box("数字で見る今週　Settimana in cifre", [
    ("30 — ノミネートは30語です", "serif", False, INK, 20, 1.35),
    ("1 — 発表は12月1日（火）です", "serif", False, INK, 20, 1.35),
    ("14 — 京都の紅葉は12月14日ごろです", "serif", False, INK, 20, 1.35),
    ("31 — M-1の準決勝は31組です", "serif", False, INK, 20, 1.35),
])
f.head("今すぐ練習　Esercizio subito", 25)
f.ex("A2", "completamento", "1", "Il gran premio delle parole di moda: 1º dicembre",
     "流行語の大賞は12月 ___ 日に発表されました。", size=19.5, gap=6)
f.ex("A2", "completamento", "30", "Sono state nominate 30 parole",
     "ノミネートは ___ 語です。", size=19.5, gap=6)
f.ex("A2", "completamento", "7", "Parole nuove di Sanseido: 1º dicembre, ore 19",
     "三省堂の新語は12月1日の夜 ___ 時に発表されました。", size=19.5, gap=6)
f.ex("A2", "completamento", "14", "Le foglie di Kyoto: verso il 14 dicembre",
     "京都の紅葉は12月 ___ 日ごろ見頃です。", size=19.5, gap=6)
f.ex("A2", "completamento", "31", "31 artisti raggiungono la semifinale dell’M-1",
     "M-1の準決勝には ___ 組が進みました。", size=19.5, gap=6)
f.ex("A2", "completamento", "14", "Il kanji dell’anno è annunciato il 14 dicembre",
     "今年の漢字は12月 ___ 日に発表されます。", size=19.5, gap=6)
f.end_report()

# ---- trend box (col 3) ----
gx, gw = COLX[3], CW
gy = 590
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "今週のトレンド", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "日本の「今、熱い話題」", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "発表と予報の日付つきでお届けします", 19, "sans", False, GREY)
topics = [
    "流行語大賞 — 1日（火）午後2時に発表",
    "M-1準決勝 — 3日（木）31組が挑んだ",
    "GPファイナル — 10日（木）重慶で開幕",
    "FNS歌謡祭 — 9日（水）第2夜",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
yy_n = p.para(gx + 22, byy + 24, "流行語のノミネートは、11月5日の発表です。", 19, "serif", False, GREY, gw - 44, 1.35)
yy_n2 = p.para(gx + 22, yy_n + 24, "紅葉の予報は、日本気象株式会社の発表（11月4日）です。", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, gy + 636, "出典：各発表・予報の日付は記事の中にあります", 17, "sans", False, GREY)
p.text(gx + 22, gy + 664, "Fonti e date sono negli articoli", 19, "sans", False, GREY)

# ---- contents (col 3) ----
sy = 1306
p.rect(gx, sy, gw, 330, fill=BOX)
p.text(gx + 22, sy + 40, "この号の内容　In questo numero", 24, "sans", True, OLIVE)
som = [
    ("2面", "冬のボーナスと年賀状", "A2"),
    ("3面", "FNS歌謡祭と京都の紅葉", "A2→B1"),
    ("4面", "GPファイナルとNHK杯", "B1"),
    ("5面", "M-1準決勝", "B1"),
    ("6面", "ボーナスとGPを深読み", "B2"),
    ("7面", "新語と今年の漢字", "A2→B2"),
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
y2 = p.para(gx, my + 76, "「流行語（りゅうこうご）」 — 多くの人が使うようになった新しいことばです。今年は、30語がノミネートされました。", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "流行語 = una parola nuova che molti usano.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1884, LINE, 1.2)
iy = 1908
ix, iw = span_x(0, 2)
image(p, "hiroshige-maple.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "歌川広重の浮世絵。紅葉の木の下の人々です。見頃は12月14日ごろです。（3面）",
        "歌川広重 — パブリックドメイン（Wikimedia Commons）")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1908, 2290, tag="P1-shingo")
f2.head("「今年の新語」も1日に発表", 25)
f2.para("三省堂の『今年の新語2026』は、12月1日（火よう日）の夜7時に発表されました。辞書を作る人が選ぶ10語です。（7面）", 22.5)
f2.para("ベスト10は、ギュられる、ドパる、フレネミー、マイクロアグレッション、重だるい、フィジカルAI、予後、トクリュウ、お盆玉、宮都です。", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1908, CW, 430, fill=BOX)
p.text(bx + 22, 1938, "短いニュース　In breve", 24, "sans", True, OLIVE)
brefs = [
    ("NHK杯", "マリニンが305.31点で優勝しました。千葉百音は214.57点で2位です。（4面）"),
    ("紅葉", "京都の紅葉は14日ごろ見頃です。高台寺のライトアップは13日までです。（3面）"),
    ("J1", "J1第18節は12月4日から6日。FC東京が川崎Fに1-0で勝ち、首位を守りました。（4面）"),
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
qf.ex("A2", "scelta multipla", "A", "Il gran premio delle parole di moda: 1º dicembre",
      "流行語の大賞はいつ発表されましたか。 A. 12月1日　B. 12月3日　C. 12月9日", size=21)
qf.ex("A2", "scelta multipla", "B", "Sono state nominate 30 parole",
      "ノミネートは何語ですか。 A. 10語　B. 30語　C. 42組", size=21)
qf.ex("A2", "scelta multipla", "C", "Parole nuove di Sanseido: 1º dicembre, ore 19",
      "三省堂の新語の発表は、12月1日の何時ですか。 A. 朝9時　B. 午後2時　C. 夜7時", size=21)
qf.ex("A2", "scelta multipla", "A", "Le foglie di Kyoto: verso il 14 dicembre",
      "京都の紅葉はいつごろ見頃ですか。 A. 12月14日ごろ　B. 11月30日ごろ　C. 12月6日ごろ", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-hyoushi.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　くらし", "Lucerna", "レベル A2　冬のボーナスと年賀状　Prime d’inverno e biglietti di Capodanno")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("12月10日、ボーナスの日", 37)
f.byline("Lucerna編集部　読むレベル：A2")
f.para("冬のボーナスは、12月10日に支給されます。国家公務員は、12月10日（木よう日）に支給されます。12月期は、2.375か月分です。期末手当が1.2875か月、勤勉手当が1.0875か月です。")
f.para("年間では、4.65か月から4.70か月に上がります。給与法の改正は、11月11日に決まり、11月18日に始まりました。今年は、新しい月数で支給されます。")
f.para("平均の支給額は、12月10日に発表されます。金額は、___ 円です。2026年6月期は、約738,500円でした。2025年12月期は、約702,200円でした。管理職を除く行政職、平均32.9歳の数字です。")
f.bridge("TO-FILL：12月10日（木）の発表の後に、平均の支給額をここに入れます。")
f.para("民間の会社は、前の年より3.0%増えると予想されています。第一生命経済研究所の11月6日の予想です。6年続けて増えます。")
f.para("平均は、みんなの金額ではありません。中央値は、30万円台です。平均よりずっと少ない人もいます。ボーナスの話を聞く時は、平均か中央値か、よく見ましょう。")
f.para("年賀状も、12月の準備です。日本郵便の2026年の公式日程では、受付は12月20日から始まり、元日に届く投函の締切は12月27日です。20日より前に投函すると、年内に届いてしまいます。料金は、1枚85円です。公式の日程は、日本郵便のサイトで確かめましょう。")
f.para("年末ジャンボ宝くじも、発売中です。11月24日から12月25日まで、1枚300円です。1等は7億円、前後賞は各1億5000万円です。抽せんは、12月31日（木よう日）です。KFCのクリスマスも、予約中です。パーティバーレルは5,990円ですが、12月13日（日よう日）までの予約で500円引き、5,490円です。受け取りは、12月19日から25日までです。")
f.gloss("支給される essere pagato　期末手当 la gratifica di fine anno　勤勉手当 la gratifica di diligenza　受付 l’inizio delle spedizioni　締切 la scadenza.")
f.head("12月の楽しみ", 25)
f.para("12月は、イルミネーションも楽しめます。東京ミッドタウン日比谷のイルミネーションは、11月12日から始まっています。")
f.gloss("始まる cominciare.")
f.end_report()

# col 3: numbers box + words box + あなた (sequential, measured)
ix = COLX[3]
nums = ["10日 — 公務員の支給日は12月10日です",
        "2.375 — 12月期は2.375か月分です",
        "3.0% — 民間のボーナスは前の年より3.0%増えます",
        "85円 — 年賀状は1枚85円です"]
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
      "年賀状 — 新年のあいさつのハガキ",
      "宝くじ — 数字を当てるとお金がもらえるくじ"]
fy3 = sy3 + sh + 26
fh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in fc) + 32
p.rect(ix, fy3, CW, fh, fill=BOX)
yy3 = fy3 + 16
p.text(ix + 22, yy3 + 26, "12月のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in fc:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = fy3 + fh + 26
etvous = "あなたは？年賀状を、だれに送りたいですか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? A chi vuoi inviare un biglietto di Capodanno? Scrivi due frasi in giapponese e inviale.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　A te la parola", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? A chi vuoi inviare un biglietto di Capodanno? Scrivi due frasi in giapponese e inviale.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- season words strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "12月のことば　Parole di dicembre", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "ボーナスと年賀状の4つの言葉　Quattro parole su prima e biglietti di Capodanno", 20, "sans", False, GREY, anchor="end")
words = [
    ("ボーナス", "会社からもらう特別なお金", "Denaro speciale dall’azienda"),
    ("支給日（しきゅうび）", "お金をもらう日", "Giorno di paga"),
    ("年賀状（ねんがじょう）", "新年のあいさつのハガキ", "Biglietto di Capodanno"),
    ("宝くじ（たからくじ）", "数字を当てるとお金がもらえるくじ", "Un biglietto: indovina i numeri e vinci"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 28, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "文で覚えましょう：『12月10日に、ボーナスをもらいます。』", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Esercizi pagina 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　I livelli sono mescolati — trova il tuo numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　理解", 25)
e.bridge("第2版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "scelta multipla", "B", "I dipendenti pubblici sono pagati il 10 dicembre (giovedì)",
     "公務員のボーナスの支給日はいつですか。 A. 12月3日　B. 12月10日　C. 12月1日", size=19, gap=6)
e.ex("A2", "scelta multipla", "C", "La prima di dicembre è di 2,375 mensilità",
     "12月期のボーナスは何か月分ですか。 A. 3.0か月　B. 4.70か月　C. 2.375か月", size=19, gap=6)
e.ex("A2", "scelta multipla", "A", "Le prime del settore privato salgono del 3,0%",
     "民間のボーナスは、前の年より何%増えますか。 A. 3.0%　B. 4.7%　C. 1.2%", size=19, gap=6)
e.ex("A2", "scelta multipla", "B", "Un biglietto di Capodanno costa 85 yen",
     "年賀状は、1枚いくらですか。 A. 63円　B. 85円　C. 300円", size=19, gap=6)
e.ex("A2", "scelta multipla", "C", "L’estrazione del jackpot di fine anno è il 31 dicembre",
     "年末ジャンボの抽せんはいつですか。 A. 12月10日　B. 12月25日　C. 12月31日", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "completamento", "ボーナス", "Una prima è denaro speciale dall’azienda",
     "会社からもらう特別なお金を「___」と言います。", instr="Completa", size=19, gap=6)
e.ex("A2", "completamento", "支給日", "Il giorno di paga è il giorno in cui si viene pagati",
     "お金をもらう日を「___」と言います。", instr="Completa", size=19, gap=6)
e.ex("A2", "completamento", "10", "I dipendenti pubblici sono pagati il 10 dicembre (giovedì)",
     "公務員のボーナスは12月 ___ 日（木）に支給されます。", instr="Completa", size=19, gap=6)
e.ex("A2", "completamento", "受付", "I biglietti di Capodanno sono accettati dal 20 dicembre",
     "年賀状は、12月20日から ___ が始まります。", instr="Completa", size=19, gap=6)
e.ex("A2", "completamento", "300", "Un biglietto del jackpot di fine anno costa 300 yen",
     "年末ジャンボは、1枚 ___ 円です。", instr="Completa", size=19, gap=6)
e.head("C　数字と日付", 25)
e.bridge("第2版の数字と日付で答えてください。")
e.ex("A2", "completamento", "2.375", "La prima di dicembre è di 2,375 mensilità",
     "12月期のボーナスは ___ か月分です。", instr="Completa", size=19, gap=6)
e.ex("A2", "completamento", "4.70", "Prima annua dei dipendenti pubblici: da 4,65 a 4,70 mensilità",
     "公務員のボーナスは、年4.65か月から ___ か月に上がります。", instr="Completa", size=19, gap=6)
e.ex("A2", "completamento", "27", "Spedisci entro il 27 dicembre",
     "年賀状は12月 ___ 日までに投函すると、元日に届きます。", instr="Completa", size=19, gap=6)
e.ex("A2", "completamento", "5,490", "Il secchio KFC costa 5.490 yen in prevendita",
     "KFCのパーティバーレルは、早割で ___ 円です。", instr="Completa", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("A2", "abbinamento",
            ["ボーナス", "支給日", "年賀状", "宝くじ"],
            ["12月25日まで発売するくじ",
             "新年のあいさつのハガキ",
             "お金をもらう日",
             "会社からもらう特別なお金"],
            ["d", "c", "b", "a"],
            ["ボーナス = il denaro speciale dell’azienda d", "支給日 = il giorno in cui si viene pagati c", "年賀状 = il biglietto di Capodanno b", "宝くじ = il biglietto del jackpot di fine anno a"],
            instr="Abbina parola e significato")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-kurashi.svg")
print("P2 saved, exercises so far:", len(REG))
