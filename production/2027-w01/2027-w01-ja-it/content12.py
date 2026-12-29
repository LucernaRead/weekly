# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1　表紙 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL.11　第11号", 23, "sans", True, OLIVE)
p.text(975, 92, seg_title("毎週、日本語で　Ogni settimana　日本人が読んでいる日本語を読む"), 21, "sans", False, GREY, anchor="middle")
p.text(RIGHT, 92, "2027年1月4日（月）〜1月10日（日）", 23, "sans", False, GREY, anchor="end")
p.hline(MX, RIGHT, 112, OLIVE, 1.6)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "日本語版　VOL.11　仕事始め　二十歳　七草", 40, "serif", True, INK, anchor="middle")
p.text(975, 372, "日本語を学ぶ人のための週刊新聞 — 本物の日本を、日本語で", 19, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "仕事始めは1月4日（月）！", 36, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "官公庁も銀行も、この日から動き出します。", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "二十歳のつどいは週末に", 24, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "成人の日は1月11日（月・祝）です", 21, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, seg_title("トップニュース　Notizia principale"), 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "仕事始めの月曜、街が動き出す", 56, "serif", True, INK, 1388, 1.06)
p.text(MX, hy + 30, "1月4日は仕事始め。週末は二十歳のつどいです", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Lucerna編集部　読むレベル：A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("1月4日（月よう日）は、仕事始めです。官公庁と銀行の窓口が開き、多くの会社もこの日から始まります。")
f.para("証券取引所では、大発会があります。東京会場の式典は、朝8時40分から9時までです。一般の人は入れませんが、ライブ配信で見られます。（2面）")
f.bridge("TO-FILL：1月4日の取引の後に、大発会の日の株価の動きをここに入れます。")
f.para("1月5日（火よう日）は、東京都の市場の初市です。魚と野菜と肉の市場が、年明け初めて開きます。")
f.para("1月7日（木よう日）は、七草です。春の七草を入れたおかゆを食べて、一年の健康を願います。（2面）")
f.para("週末は、二十歳のつどいです。成人の日は1月11日（月よう日・祝日）ですが、式典を1月10日（日よう日）にする市もあります。（3面）")
f.para("スポーツも忙しい一週間です。春高バレーは1月4日から10日まで、花園の高校ラグビーの決勝は1月7日です。（4面）")
f.para("学校も、冬休みが終わります。子どもたちは、ランドセルを準備します。大人も子どもも、月曜日の朝は早起きです。")
f.para("電車とバスは、混みます。時間に余裕を持って、家を出ましょう。")
f.para("今週は、節目の多い一週間です。")
f.gloss("仕事始め primo giorno di lavoro　官公庁 enti pubblici　大発会 prima giornata di Borsa　初市 primo mercato　式典 cerimonia.")
f.box("数字で見る今週　Settimana in cifre", [
    ("4 — 仕事始めは1月4日（月）です", "serif", False, INK, 20, 1.35),
    ("7 — 七草がゆは1月7日（木）です", "serif", False, INK, 20, 1.35),
    ("104 — 春高バレーは男女104チームです", "serif", False, INK, 20, 1.35),
    ("11 — 成人の日は1月11日（月・祝）です", "serif", False, INK, 20, 1.35),
])
f.head("今すぐ練習　Esercitati subito", 25)
f.ex("A2", "Completare", "4", "Primo giorno di lavoro il 4 gen.",
     "仕事始めは、1月 ___ 日です。", size=19.5, gap=6)
f.ex("A2", "Completare", "40", "Cerimonia del Daihakkai dalle 8:40",
     "大発会の式典は、朝8時 ___ 分からです。", size=19.5, gap=6)
f.ex("A2", "Completare", "5", "Primo mercato a Tokyo il 5 gen.",
     "東京都の市場の初市は、1月 ___ 日です。", size=19.5, gap=6)
f.ex("A2", "Completare", "7", "Zuppa Nanakusa il 7 gen.",
     "七草がゆを食べるのは、1月 ___ 日です。", size=19.5, gap=6)
f.ex("A2", "Completare", "11", "Giorno della maggiore età l’11 gen.",
     "成人の日は、1月 ___ 日です。", size=19.5, gap=6)
f.ex("A2", "Completare", "104", "Harukō: 104 squadre",
     "春高バレーは、男女で ___ チームです。", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 590
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "今週のトレンド", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "日本の「今、熱い話題」", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "日程の日付つきでお届けします", 19, "sans", False, GREY)
topics = [
    "仕事始め・大発会 — 1月4日（月）",
    "七草がゆ — 1月7日（木）の朝",
    "十日戎 — 1月9日（土）から11日（月）",
    "二十歳のつどい — 週末、成人の日は11日",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 14
yy_n = p.para(gx + 22, byy + 14, "大発会の日程は、日本取引所グループの発表です。", 19, "serif", False, GREY, gw - 44, 1.35)
yy_n2 = p.para(gx + 22, yy_n + 14, "式典の日は、市によって違います。", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, gy + 636, "出典：各発表の日付は記事の中にあります", 17, "sans", False, GREY)
p.text(gx + 22, gy + 664, mark_reader("Fonti e dati sono negli articoli"), 19, "sans", False, GREY)

sy = 1306
p.rect(gx, sy, gw, 330, fill=BOX)
p.text(gx + 22, sy + 40, seg_title("この号の内容　In questo numero"), 24, "sans", True, OLIVE)
som = [
    ("2面", "仕事始めと七草がゆ", "A2"),
    ("3面", "二十歳と十日戎", "A2→B1"),
    ("4面", "高校スポーツの決勝週", "B1"),
    ("5面", "二十歳と受験生の1月", "B1"),
    ("6面", "十八歳で大人、二十歳で祝う", "B2"),
    ("7面", "仕事始めのことば", "A2→B2"),
    ("8面", "テストと答え", "全部"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1646
p.text(gx, my + 24, seg_title("今週のことば　Parola della settimana"), 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「仕事始め」 — 新年に初めて仕事をする日です。今年は1月4日（月よう日）の会社が多いです。", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, mark_reader("Shigoto-hajime = primo giorno di lavoro del nuovo anno."), 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1884, LINE, 1.2)
iy = 1908
ix, iw = span_x(0, 2)
image(p, "tokyo-tower-illumination.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "東京タワーと夜景。仕事始めの日、東京の街が動き出します。（2面）",
        "写真：Syced — CC0（Wikimedia Commons、2024年）")
f2 = Flow(p, [(COLX[2], CW)], 1908, 2290, tag="P1-hatachi")
f2.head("二十歳のつどい、週末に", 25)
f2.para("成人の日は1月11日（月よう日・祝日）です。二十歳のつどいは、11日の市と、10日（日よう日）の市があります。（3面）", 22.5)
f2.para("対象は、2006年4月2日から2007年4月1日までに生まれた人です。", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1908, CW, 430, fill=BOX)
p.text(bx + 22, 1938, seg_title("短いニュース　Notizie brevi"), 24, "sans", True, OLIVE)
brefs = [
    ("七草", "1月7日（木）は七草がゆの日です。（2面）"),
    ("十日戎", "1月9日（土）から11日（月）までです。（3面）"),
    ("春高バレー", "1月4日（月）に東京体育館で開幕します。（4面）"),
]
byy = 1968
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2346
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, seg_title("クイズ　Quiz lampo"), 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, mark_reader("Leggi la prima pagina, scegli la risposta giusta　Risposte a pagina 8"), 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Scelta multipla", "A", "Primo giorno di lavoro il 4 gen.",
      "仕事始めはいつですか。 A. 1月4日　B. 1月7日　C. 1月11日", size=21)
qf.ex("A2", "Scelta multipla", "B", "Cerimonia del Daihakkai dalle 8:40",
      "大発会の式典は何時からですか。 A. 8時　B. 8時40分　C. 9時15分", size=21)
qf.ex("A2", "Scelta multipla", "C", "Zuppa Nanakusa il 7 gen.",
      "七草がゆはいつ食べますか。 A. 1月4日　B. 1月5日　C. 1月7日", size=21)
qf.ex("A2", "Scelta multipla", "A", "Giorno della maggiore età l’11 gen.",
      "成人の日はいつですか。 A. 1月11日　B. 1月10日　C. 1月9日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-hyoushi.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　くらし", "Lucerna", "レベル A2　仕事始めと七草がゆ　Rientro al lavoro e zuppa Nanakusa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("仕事始めと七草がゆの週", 37)
f.byline("Lucerna編集部　読むレベル：A2")
f.para("1月4日（月よう日）は、仕事始めです。官公庁は、1月3日まで休みで、4日から開きます。銀行の窓口も、4日から開きます。")
f.para("証券取引所の大発会も、1月4日です。東京会場の式典は朝8時40分から9時までで、9時から取引が始まります。一般の人は会場に入れません。")
f.para("新年の挨拶は、「あけましておめでとうございます」です。仕事始めの日、同僚に挨拶しましょう。")
f.para("1月5日（火よう日）は、東京都の市場の初市です。魚と野菜と肉の市場が開きます。この日は小寒で、寒さが本格的になるころです。")
f.para("1月6日（水よう日）には、消防の出初式をする所が多いです。消防の仕事始めの行事です。")
f.para("1月7日（木よう日）は、七草です。春の七草は、せり、なずな、ごぎょう、はこべら、ほとけのざ、すずな、すずしろです。")
f.para("すずなはかぶ、すずしろはだいこんです。七草がゆを朝に食べて、一年の健康を願います。")
f.para("関東などでは、1月7日までが松の内です。正月の飾りは、このころまでに片づけます。地域で日は違います。")
f.para("1月9日（土よう日）から11日（月よう日・祝日）までは、3連休です。11日は成人の日で、鏡開きの日でもあります。")
f.para("ふるさと納税のワンストップ特例の申請書は、1月10日必着です。忘れないように、カレンダーに書きましょう。")
f.gloss("窓口 sportello　取引 scambi　小寒 «piccolo freddo»　出初式 parata dei pompieri　松の内 periodo delle decorazioni di Capodanno　必着 deve arrivare.")
f.para("仕事始めの週は、5日間働きます。月曜から金曜までです。そのあとは、3連休です。")
f.para("七草がゆは、塩味のやさしいおかゆです。正月のごちそうのあとで、胃を休ませます。")
f.para("鏡開きは、正月に供えた鏡餅を下げて食べる行事です。1月11日にする地域が多いです。ぜんざいにして食べる家もあります。")
f.para("寒い一週間です。温かい服を着て、よく寝ましょう。新しい年の計画を、少しずつ始めましょう。")
f.para("仕事始めの日は、年賀状の返事を書く人もいます。お世話になった人に、挨拶をしましょう。")
f.para("七草は、スーパーでセットで売っています。野で採るときは、似た草に気をつけましょう。食べられるか分からない草は、食べません。")
f.para("小寒から大寒までは、寒の内です。一年で一番寒いころです。温かいお風呂に入って、よく寝ましょう。")
f.head("1月11日は成人の日", 25)
f.para("1月11日（月よう日・祝日）は、成人の日です。二十歳のつどいは、週末に各地で開かれます。（3面）")
f.gloss("成人の日 Giorno della maggiore età.")
f.end_report()

ix = COLX[3]
nums = ["4日 — 仕事始めは1月4日（月）です",
        "5日 — 東京都の市場の初市は1月5日です",
        "7日 — 七草がゆは1月7日（木）です",
        "11日 — 成人の日と鏡開きは1月11日です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
iy3 = sy3 + sh + 26
image(p, "osechi-nishime.jpg", ix, iy3, CW, 260)
cy3 = caption(p, ix, iy3 + 260, CW, "おせち料理の煮物。7日は七草がゆです。",
              "写真：Ocdp — CC0（Wikimedia Commons）")
ey3 = cy3 + 20
etvous = "あなたは？仕事始めの日、あなたの国では何と言って挨拶しますか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Come ci si saluta da te il primo giorno di lavoro? Scrivi due frasi in giapponese.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　Ora tu"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("E tu? Come ci si saluta da te il primo giorno di lavoro? Scrivi due frasi in giapponese."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, seg_title("今週のことば　Parole della settimana"), 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, seg_title("仕事始めの週の4つの言葉　Quattro parole per la prima settimana di lavoro"), 20, "sans", False, GREY, anchor="end")
words = [
    ("仕事始め", "新年に初めて仕事をする日", "primo giorno di lavoro del nuovo anno"),
    ("大発会（だいはっかい）", "証券取引所の年明け最初の取引", "prima giornata di Borsa dell’anno"),
    ("七草がゆ", "1月7日に食べる、七草のおかゆ", "Zuppa Nanakusa il 7 gennaio"),
    ("鏡開き（かがみびらき）", "鏡餅を下げて食べる行事", "Togliere e mangiare il kagami-mochi"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 28, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, mark_reader(cn), 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "文で覚えましょう：『七草がゆは、1月7日の朝に食べます。』", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Esercizi pagina 2"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Risposte a pagina 8　Livelli misti, cerca il numero"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　理解", 25)
e.bridge("第2版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "Scelta multipla", "B", "Primo giorno di lavoro il 4 gen.",
     "仕事始めはいつですか。 A. 1月1日　B. 1月4日　C. 1月11日", size=19, gap=6)
e.ex("A2", "Scelta multipla", "C", "Cerimonia del Daihakkai dalle 8:40",
     "大発会の式典は何時からですか。 A. 9時　B. 8時　C. 8時40分", size=19, gap=6)
e.ex("A2", "Scelta multipla", "A", "Primo mercato a Tokyo il 5 gen.",
     "東京都の市場の初市はいつですか。 A. 1月5日　B. 1月6日　C. 1月7日", size=19, gap=6)
e.ex("A2", "Scelta multipla", "B", "Zuppa Nanakusa la mattina del 7 gen.",
     "七草がゆはいつ食べますか。 A. 1月5日の夜　B. 1月7日の朝　C. 1月11日の朝", size=19, gap=6)
e.ex("A2", "Scelta multipla", "C", "Giorno della maggiore età e Kagami-biraki l’11 gen.",
     "成人の日はいつですか。 A. 1月9日　B. 1月10日　C. 1月11日", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "Completare", "仕事始め", "Primo giorno di lavoro = Shigoto-hajime",
     "新年に初めて仕事をする日を「___」と言います。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "大発会", "Prima giornata di Borsa = Daihakkai",
     "証券取引所の年明け最初の取引を「___」と言います。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "七草がゆ", "Zuppa del 7 gen. = zuppa Nanakusa",
     "1月7日に食べるおかゆを「___」と言います。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "鏡開き", "Mangiare il kagami-mochi = Kagami-biraki",
     "鏡餅を下げて食べる行事を「___」と言います。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "かぶ", "La suzuna è una rapa",
     "すずなは「___」のことです。", instr="Completare", size=19, gap=6)
e.head("C　数字と日付", 25)
e.bridge("第2版の数字と日付で答えてください。")
e.ex("A2", "Completare", "6", "Parata dei pompieri di solito il 6 gen.",
     "消防の出初式は、1月 ___ 日が多いです。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "10", "La domanda furusato deve arrivare entro il 10 gen.",
     "ふるさと納税の申請書は、1月 ___ 日必着です。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "3", "9–11 gen.: 3 giorni liberi",
     "1月9日から11日までは、___ 連休です。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "5", "Nella prima settimana di lavoro si lavora 5 giorni.",
     "仕事始めの週は、___ 日間働きます。", instr="Completare", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("A2", "Abbinare",
            ["仕事始め", "大発会", "七草がゆ", "鏡開き"],
            ["鏡餅を下げて食べる行事",
             "1月7日に食べるおかゆ",
             "新年に初めて仕事をする日",
             "証券取引所の年明け最初の取引"],
            ["c", "d", "b", "a"],
            ["仕事始め = primo giorno di lavoro c", "大発会 = prima giornata di Borsa d", "七草がゆ = zuppa del 7 gen. b", "鏡開き = mangiare il kagami-mochi a"],
            instr="Formare le coppie")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-kurashi.svg")
print("P2 saved, exercises so far:", len(REG))
