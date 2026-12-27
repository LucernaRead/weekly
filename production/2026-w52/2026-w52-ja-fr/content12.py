# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1　表紙 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL.9　第9号", 23, "sans", True, OLIVE)
p.text(975, 92, seg_title("毎週、日本語で　Chaque semaine　日本人が読んでいる日本語を読む"), 21, "sans", False, GREY, anchor="middle")
p.text(RIGHT, 92, "2026年12月21日（月）〜12月27日（日）", 23, "sans", False, GREY, anchor="end")
p.hline(MX, RIGHT, 112, OLIVE, 1.6)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "日本語版　VOL.9　M-1　嵐　フィギュア", 40, "serif", True, INK, anchor="middle")
p.text(975, 372, "日本語を学ぶ人のための週刊新聞 — 本物の日本を、日本語で", 19, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "M-1グランプリ、新王者決定！", 36, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "12月20日（日）夜、10組が笑いの頂点を争いました。", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "今年の漢字は「嵐」", 24, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "12月14日、京都の清水寺で発表", 21, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, seg_title("トップニュース　À la une"), 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "M-1グランプリ、新王者が決定", 56, "serif", True, INK, 1388, 1.06)
p.text(MX, hy + 30, "12,663組の頂点に立ったのは、豪快キャプテンです", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Lucerna編集部　読むレベル：A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("M-1グランプリの決勝は、12月20日に行われました。18時30分から22時10分まで、ABCテレビ・テレビ朝日系で生放送されました。今年のエントリーは、史上最多の12,663組でした。")
f.bridge("新王者は豪快キャプテンです。最終決戦で9票中6票を取り、第22代王者になりました。")
f.para("決勝には、準決勝を勝った9組と、敗者復活戦を勝った1組の、計10組が出ました。真空ジェシカは6年連続の決勝です。ミキは8年ぶりです。空前メテオ、アインシュタイン、しんみは、初めての決勝でした。")
f.para("優勝賞金は1,000万円です。豪快キャプテンが第22代王者になり、賞金を受け取りました。漫才は、ボケとツッコミの2人で笑わせる芸です。（7面）")
f.para("今年の漢字は「嵐」です。12月14日に京都の清水寺で発表されました。「嵐」の票は、45,473票でした。詳しくは、3面をご覧ください。")
f.para("今週は、クリスマスも平日です。24日（木よう日）と25日（金よう日）は、仕事の日です。24日からは、全日本フィギュアが始まります。（2面・4面）")
f.gloss("決勝 la finale　敗者復活 le repêchage　賞金 le prix en argent　頂点 le sommet　平日 un jour de semaine.")
f.box("数字で見る今週　En chiffres", [
    ("12,663 — M-1のエントリーは12,663組です", "serif", False, INK, 20, 1.35),
    ("10 — 決勝は10組で争いました", "serif", False, INK, 20, 1.35),
    ("1,000 — 優勝賞金は1,000万円です", "serif", False, INK, 20, 1.35),
    ("45,473 — 「嵐」は45,473票でした", "serif", False, INK, 20, 1.35),
])
f.head("今すぐ練習　On s’entraîne", 25)
f.ex("A2", "Compléter", "12,663", "M-1 : 12 663 inscriptions, un record",
     "M-1のエントリーは ___ 組でした。", size=19.5, gap=6)
f.ex("A2", "Compléter", "10", "Finale : 10 duos en tout",
     "決勝には、計 ___ 組が出ました。", size=19.5, gap=6)
f.ex("A2", "Compléter", "1,000", "Prix du vainqueur : 10 millions de yens",
     "優勝賞金は ___ 万円です。", size=19.5, gap=6)
f.ex("A2", "Compléter", "22", "Pour le 22e titre de champion",
     "10組は、第 ___ 代の王者を目指しました。", size=19.5, gap=6)
f.ex("A2", "Compléter", "18", "Finale en direct dès 18 h 30",
     "決勝は、___ 時30分から生放送されました。", size=19.5, gap=6)
f.ex("A2", "Compléter", "45,473", "« 嵐 » : 45 473 voix",
     "今年の漢字「嵐」は、___ 票でした。", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 590
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "今週のトレンド", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "日本の「今、熱い話題」", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "発表と日程の日付つきでお届けします", 19, "sans", False, GREY)
topics = [
    "M-1グランプリ — 20日（日）夜に新王者",
    "今年の漢字「嵐」 — 14日（月）に清水寺で発表",
    "全日本フィギュア — 24日（木）から27日（日）",
    "紅白歌合戦 — 31日（木）19時20分から",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 14
yy_n = p.para(gx + 22, byy + 14, "M-1の日程は、ABCテレビの発表です。", 19, "serif", False, GREY, gw - 44, 1.35)
yy_n2 = p.para(gx + 22, yy_n + 14, "漢字の票数は、協会の発表です。", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, gy + 636, "出典：各発表の日付は記事の中にあります", 17, "sans", False, GREY)
p.text(gx + 22, gy + 664, mark_reader("Sources et dates : voir les articles."), 19, "sans", False, GREY)

sy = 1306
p.rect(gx, sy, gw, 330, fill=BOX)
p.text(gx + 22, sy + 40, seg_title("この号の内容　Dans ce numéro"), 24, "sans", True, OLIVE)
som = [
    ("2面", "クリスマスと冬至", "A2"),
    ("3面", "今年の漢字「嵐」", "A2→B1"),
    ("4面", "フィギュアと駅伝", "B1"),
    ("5面", "ボンドロと流行語", "B1"),
    ("6面", "物価と漢字の票", "B2"),
    ("7面", "漫才と冬のことば", "A2→B2"),
    ("8面", "テストと答え", "tous"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1646
p.text(gx, my + 24, seg_title("今週のことば　Mot de la semaine"), 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「敗者復活（はいしゃふっかつ）」 — 一度敗けた人が、もう一度挑戦することです。M-1では、敗者復活戦の勝者が決勝に出ます。", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, mark_reader("Repêchage : une deuxième chance."), 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1884, LINE, 1.2)
iy = 1908
ix, iw = span_x(0, 2)
image(p, "microphone-blue.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "マイク。M-1の決勝は、12月20日の夜でした。（1面）",
        "写真：Kelly Sikkema — CC0（Wikimedia Commons）")
f2 = Flow(p, [(COLX[2], CW)], 1908, 2290, tag="P1-kanji")
f2.head("今年の漢字は「嵐」", 25)
f2.para("12月14日（月よう日）、京都の清水寺で発表されました。「嵐」は45,473票で、全体の20.8％でした。2位は「高」、3位は「雨」でした。（3面）", 22.5)
f2.para("団体「嵐」の活動終了、台風や豪雨、値上げの「嵐」が理由です。一字に、今年の日本が見えます。", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1908, CW, 430, fill=BOX)
p.text(bx + 22, 1938, seg_title("短いニュース　En bref"), 24, "sans", True, OLIVE)
brefs = [
    ("フィギュア", "24日（木）から27日（日）まで、大阪で全日本選手権です。（4面）"),
    ("天皇杯", "23日（水）に準々決勝がありました。サッカーの大会です。（4面）"),
    ("物価", "12月の値上げは、167品目です。（6面）"),
]
byy = 1968
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2346
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, seg_title("クイズ　Quiz éclair"), 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, mark_reader("Lisez la une et choisissez　Réponses page 8"), 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Choix multiple", "A", "Finale du M-1 le 20 décembre",
      "M-1の決勝はいつですか。 A. 12月20日　B. 12月14日　C. 12月31日", size=21)
qf.ex("A2", "Choix multiple", "B", "Kanji de l’année : « 嵐 »",
      "今年の漢字は、どの字ですか。 A. 高　B. 嵐　C. 雨", size=21)
qf.ex("A2", "Choix multiple", "C", "Noël tombe un jour de semaine",
      "クリスマスの25日は、どうですか。 A. 祝日です　B. 日よう日です　C. 平日です", size=21)
qf.ex("A2", "Choix multiple", "A", "Patinage : début le 24 décembre",
      "全日本フィギュアはいつからですか。 A. 12月24日　B. 12月20日　C. 12月14日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-hyoushi.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　くらし", "Lucerna", "レベル A2　クリスマスと冬至と年賀状　Noël, solstice d’hiver et cartes de Nouvel An")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("平日のクリスマス、冬至のゆず湯", 37)
f.byline("Lucerna編集部　読むレベル：A2")
f.para("日本では、12月に祝日がありません。クリスマス・イブの24日（木よう日）も、クリスマスの25日（金よう日）も、平日です。多くの人は、仕事帰りにイルミネーションを見ます。")
f.para("東京の六本木ヒルズや東京ミッドタウンの明かりは、25日までです。丸の内のイルミネーションは、来年2月14日まで続きます。仲通りの約200本の木に、約57万個の明かりがつきます。")
f.para("12月22日は冬至です。一年で、昼がいちばん短い日です。日本では、かぼちゃを食べて、ゆず湯に入ります。ゆず湯に入ると、体が温まります。")
f.para("クリスマスケーキの予約は、19日や20日に終わる店が多いです。24日と25日は、受け取りの日です。店の前には、人の列ができます。")
f.para("年賀状は、20日から受け付けています。元日に届くためには、27日（日よう日）までに出してください。今年は、受け付けの始まりが遅くなりました。はがきは、1枚85円です。")
f.para("おせちの予約も、22日や25日に終わる店が多いです。仕事納めは、28日（月よう日）の会社が多いです。学校の冬休みは、24日ごろから始まります。")
f.para("年末は、期限が多いです。ケーキ、おせち、年賀状。カレンダーに締め切りを書いて、忘れないようにしましょう。")
f.para("六本木ヒルズのけやき坂は、17時から22時まで光ります。東京ミッドタウンは、17時から23時までです。どちらも、25日で終わります。仕事帰りの人が、写真を撮ります。")
f.para("年賀状の受け付けは、今年から遅くなりました。19日より前に出すと、普通の手紙として年内に届きます。元日に届けたい人は、20日から27日の間に出してください。")
f.para("冬至には、「ん」のつく食べ物がよいと言われます。かぼちゃは「なんきん」とも言います。にんじん、れんこん、うどんも、「ん」の食べ物です。")
f.gloss("祝日 un jour férié　仕事帰り en rentrant du travail　受け取り le retrait　締め切り la date limite　仕事納め le dernier jour de travail de l’année.")
f.para("クリスマスの夜は、ケーキとチキンの店が忙しいです。予約したケーキを受け取る列が、駅の近くにできます。家で家族と食べる人も、友だちと食べる人もいます。")
f.para("年末の掃除も始まります。新しい年を、きれいな家で迎えたいからです。ごみの日を確認して、計画を立てましょう。")
f.head("24日の夜はスーパームーン", 25)
f.para("24日（木よう日）の夜は、スーパームーンです。月が大きく、明るく見えます。仕事帰りに、空を見上げてみましょう。クリスマス・イブの夜の月です。")
f.gloss("見上げる lever les yeux.")
f.end_report()

ix = COLX[3]
nums = ["22日 — 12月22日は冬至です",
        "25日 — クリスマスは平日です",
        "27日 — 年賀状は27日までです",
        "85円 — 年賀状は1枚85円です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "年末の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
iy3 = sy3 + sh + 26
image(p, "osechi-nishime.jpg", ix, iy3, CW, 260)
cy3 = caption(p, ix, iy3 + 260, CW, "おせち料理の煮物。正月の料理です。",
              "写真：Ocdp — CC0（Wikimedia Commons）")
ey3 = cy3 + 20
etvous = "あなたは？あなたの国では、クリスマスは休みですか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et chez vous ? Noël est-il un jour férié dans votre pays ? Écrivez deux phrases en japonais et envoyez-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　À vous"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("Et chez vous ? Noël est-il un jour férié dans votre pays ? Écrivez deux phrases en japonais et envoyez-les-nous."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, seg_title("12月のことば　Mots de décembre"), 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, seg_title("冬と年末の4つの言葉　Quatre mots de l’hiver et de la fin d’année"), 20, "sans", False, GREY, anchor="end")
words = [
    ("冬至（とうじ）", "一年で昼がいちばん短い日", "Le jour le plus court de l’année"),
    ("ゆず湯（ゆずゆ）", "ゆずを入れたお風呂", "Bain chaud aux yuzus"),
    ("年賀状（ねんがじょう）", "正月のあいさつのはがき", "Carte de vœux du Nouvel An"),
    ("締め切り（しめきり）", "最後の期限", "La date limite"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 28, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, mark_reader(cn), 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "文で覚えましょう：『年賀状は、27日までに出してください。』", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 2"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　理解", 25)
e.bridge("第2版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "Choix multiple", "B", "En décembre, aucun jour férié au Japon",
     "日本では、12月に祝日がありますか。 A. あります　B. ありません　C. 25日だけあります", size=19, gap=6)
e.ex("A2", "Choix multiple", "C", "Solstice d’hiver le 22 décembre",
     "冬至はいつですか。 A. 12月20日　B. 12月24日　C. 12月22日", size=19, gap=6)
e.ex("A2", "Choix multiple", "A", "Bain de yuzu au solstice d’hiver",
     "ゆず湯に入るのは、いつですか。 A. 冬至　B. クリスマス　C. 元日", size=19, gap=6)
e.ex("A2", "Choix multiple", "B", "Carte de Nouvel An : 85 yens pièce",
     "年賀状のはがきは、1枚いくらですか。 A. 300円　B. 85円　C. 100円", size=19, gap=6)
e.ex("A2", "Choix multiple", "C", "仕事納め le 28 décembre dans beaucoup d’entreprises",
     "仕事納めは、何日の会社が多いですか。 A. 25日　B. 27日　C. 28日", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "Compléter", "平日", "Noël tombe un jour de semaine",
     "クリスマスの25日は「___」です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "冬至", "22 décembre = solstice d’hiver",
     "12月22日は「___」です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "ゆず湯", "Potiron et bain de yuzu le 22 décembre",
     "かぼちゃを食べて、「___」に入ります。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "27", "À poster au plus tard le 27 décembre",
     "年賀状は12月 ___ 日までに出してください。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "85", "Carte de Nouvel An : 85 yens pièce",
     "年賀状のはがきは、1枚 ___ 円です。", instr="Compléter", size=19, gap=6)
e.head("C　数字と日付", 25)
e.bridge("第2版の数字と日付で答えてください。")
e.ex("A2", "Compléter", "57", "Marunouchi : environ 570 000 lumières",
     "丸の内の明かりは、約 ___ 万個です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "200", "Nakadōri : environ 200 arbres",
     "仲通りの木は、約 ___ 本です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "24", "Gâteaux à retirer les 24 et 25 décembre",
     "クリスマスケーキの受け取りは、12月 ___ 日と25日です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "25", "Illuminations de Roppongi jusqu’au 25 décembre",
     "六本木ヒルズの明かりは、12月 ___ 日までです。", instr="Compléter", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("A2", "Associer",
            ["冬至", "年賀状", "締め切り", "仕事納め"],
            ["正月のあいさつのはがき",
             "最後の期限",
             "一年で昼がいちばん短い日",
             "年の最後の仕事の日"],
            ["c", "a", "b", "d"],
            ["冬至＝jour le plus court de l’année c", "年賀状＝carte de vœux du Nouvel An a", "締め切り＝date limite b", "仕事納め＝dernier jour de travail de l’année d"],
            instr="Associer")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-kurashi.svg")
print("P2 saved, exercises so far:", len(REG))
