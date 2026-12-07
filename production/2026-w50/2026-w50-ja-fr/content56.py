# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　若者・エンタメ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("若者・エンタメ　青年", "Lucerna", "レベル B1　M-1準決勝と若者のことば　Demi-finale du M-1 et langage des jeunes")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P5-feature")
f.title("M-1、準決勝は3日", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("M-1の準決勝は、3日（木よう日）です。2026年のM-1グランプリです。16時から、東京のNEW PIER HALLで開かれました。全国98館のイオンシネマでライブビューイングもありました。")
f.para("今年は、史上最多の12,663組が参加しました。準決勝には、31組が進みました。11月21日に発表された30組に、ワイルドカードで復活したエバースが加わりました。豪快キャプテンが、大トリです。決勝は、12月20日（日よう日）です。")
f.para("準決勝の結果は、3日の夜に決まりました。決勝に進む9組は、ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、ダンビラムーチョ、ミキ、真空ジェシカ、アインシュタインです。敗者復活の1組は、12月20日の敗者復活戦で決まります。")
f.bridge("TO-FILL：敗者復活の1組は、12月20日（日）の敗者復活戦の後に、ここに入れます。")
f.para("若者のことばも、流行語のノミネートに入っています。『ちいかわ（現象）』は、大ヒット漫画です。7月に公開されました。11月2日時点で、映画の興行収入は186.6億円、観客動員は1277万人です。『好きすぎて滅！』は、M!LKの楽曲です。モナキは、歌のグループです。紅白に初めて出ます。『ドパガキ』や『ホビ垢』、『フレネミー』も、若者のことばです。")
f.para("去年、準優勝だったドンデコルテは、準々決勝で敗れました。決勝は、12月20日（日よう日）の15時に敗者復活戦、18時30分に決勝です。ABCとテレビ朝日系で生放送です。賞金は、1000万円です。")
f.gloss("準決勝 la demi-finale　敗者復活 le repêchage　ライブビューイング la retransmission au cinéma　大トリ le numéro final.")
f.head("紅葉の写真", 25)
f.para("京都の紅葉の写真を、SNSに上げる人も多いです。ことばと写真で、今年の秋を楽しみましょう。")
f.gloss("上げる publier.")
f.end_report()

# col 3: arashiyama image + words + numbers + あなた
ix = COLX[3]
image(p, "arashiyama7534.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "京都・嵐山、渡月橋と紅葉の山。見頃は12月14日ごろです。",
              "写真：lumoplank — CC0（Wikimedia Commons）")
words5 = ["M-1 — 日本いちばんの漫才の大会",
          "準決勝 — 決勝の前",
          "ちいかわ — 大ヒットした漫画の名前"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words5) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "若者のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
nums5 = ["12,663 — M-1に参加した組の数",
         "31 — 準決勝に進んだ組の数",
         "9 — 決勝に進む組の数"]
ny3 = sy3 + sh + 26
nh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums5) + 32
p.rect(ix, ny3, CW, nh, fill=BOX)
yy3 = ny3 + 16
p.text(ix + 22, yy3 + 26, "M-1の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = ny3 + nh + 26
etvous = "あなたは？今年のことば30語の中で、いちばん好きなことばはどれですか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Quel est ton mot à la mode préféré parmi les 30 de cette année ? Écris deux phrases en japonais et envoie-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　À toi", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Quel est ton mot à la mode préféré parmi les 30 de cette année ? Écris deux phrases en japonais et envoie-les-nous.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercices page 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　理解", 25)
e.bridge("第5版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "Choix multiple", "C", "La demi-finale du M-1, c’est le 3 décembre (jeudi)",
     "M-1の準決勝はいつですか。 A. 11月28日　B. 12月20日　C. 12月3日", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "12 663 inscrits au M-1 — un record",
     "M-1に参加したのは何組ですか。 A. 12,663組　B. 31組　C. 42組", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "31 artistes atteignent la demi-finale",
     "準決勝に進んだのは何組ですか。 A. 9組　B. 31組　C. 98組", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "« Chiikawa » est un manga à succès",
     "「ちいかわ」は、何ですか。 A. お酒の名前　B. 相撲の技　C. 大ヒットした漫画", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Le prix de la finale du M-1 est de 10 millions de yens",
     "M-1の決勝の賞金はいくらですか。 A. 1000万円　B. 100万円　C. 1億円", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第5版の数字を入れてください。")
e.ex("B1", "Compléter", "3", "La demi-finale du M-1, c’est le 3 décembre",
     "M-1の準決勝は12月 ___ 日です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "31", "31 artistes atteignent la demi-finale",
     "準決勝に進んだのは ___ 組です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "20", "La finale du M-1, c’est le 20 décembre",
     "M-1の決勝は12月 ___ 日です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "1277", "« Chiikawa » : 12,77 millions de spectateurs",
     "ちいかわの映画の観客動員は ___ 万人です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "98", "La retransmission au cinéma a lieu dans 98 cinémas AEON",
     "ライブビューイングは、全国 ___ 館のイオンシネマであります。", instr="Compléter", size=19, gap=6)
e.head("C　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "Vrai ou faux ?", "○", "La demi-finale du M-1, c’est le 3 décembre",
     "M-1の準決勝は、12月3日です。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "La finale du M-1, c’est le 20 décembre, pas le 3",
     "M-1の決勝は、12月3日です。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "Le film « Chiikawa » est sorti en juillet",
     "「ちいかわ」の映画は、7月に公開されました。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "31 artistes atteignent la demi-finale, pas 30",
     "準決勝に進んだのは、30組です。", instr="Vrai ou faux", size=19, gap=6)
e.head("D　文を完成しましょう", 25)
e.bridge("第5版の文を完成してください。")
e.ex("B1", "Compléter", "9", "9 artistes en finale, plus 1 repêché",
     "決勝に進むのは ___ 組と敗者復活の1組です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "楽曲", "« Suki-sugite metsu ! » est une chanson de M!LK",
     "『好きすぎて滅！』は、M!LKの ___ です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "初めて", "Premier Kōhaku de MONA-KI",
     "モナキは、紅白に ___ 出ます。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "15", "Le repêchage commence le 20 décembre à 15 h",
     "敗者復活戦は、12月20日の ___ 時に始まります。", instr="Compléter", size=19, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-wakamono.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　深読み (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深読み　ふかよみ", "Lucerna", "レベル B2　冬のボーナスとGPファイナル　Primes d’hiver et finale du GP")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P6-feature")
f.title("ボーナスとGP、数字を読む", 37)
f.byline("Lucerna編集部　読むレベル：B2")
f.para("Jリーグは、秋春制になりました。2026-27シーズンから、秋に始まって春に終わります。ヨーロッパのリーグと同じです。")
f.para("2023年12月に、Jリーグの理事会で決まりました。目的は、2つです。ヨーロッパの移籍市場や国際大会の日程と合わせることと、夏の暑さを避けることです。")
f.para("2026-27シーズンのJ1は、8月7日に始まりました。第20節の後、12月19日から冬休みです。2027年2月13日に、また始まります。2027年6月6日に終わります。12月は、シーズンの途中です。最終節ではありません。")
f.para("冬のボーナスも、12月の大きな話題です。国家公務員の12月期は、2.375か月分です。期末手当が1.2875か月、勤勉手当が1.0875か月です。年間では、4.65か月から4.70か月に上がります。平均の支給額は、12月10日に発表されます。")
f.para("民間のボーナスは、前の年より3.0%増えると予想されています。でも、物価も上がっています。大企業は年間5.2か月から5.4か月、全産業は年間4.5か月から4.7か月です。平均と中央値のちがいも、よく見ましょう。")
f.para("流行語のノミネート30語からも、2026年が見えます。スポーツのことば、AIのことば、経済のことば、気象のことばがあります。『りくりゅう』は、フィギュアスケートのペアです。『AI暴走』は、AIのことばです。『NISA貧乏』は、お金のことばです。『酷暑日』は、暑さのことばです。")
f.gloss("秋春制 le système automne-printemps (début en automne, fin au printemps)　移籍市場 le marché des transferts　冬休み la trêve hivernale　途中 la mi-parcours.")
f.end_report()

# col 3: facts + words
ix = COLX[3]
facts6 = ["2.375 — 12月期のボーナスは2.375か月分です",
          "30 — GPシリーズ、島田麻央は30点です",
          "28 — 千葉百音と三浦佳生は28点です",
          "24 — ペアの長岡・森口組は24点です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts6) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
words6 = ["1位 — 15点",
          "2位 — 13点",
          "シリーズポイント — 2戦の合計点"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words6) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "GPのポイント", 24, "sans", True, OLIVE)
yy3 += 52
for t in words6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", wy3 + wh)

# ---- real-data chart (full width): GP series points ----
chy = 1440
p.text(MX, chy + 26, "グラフを読もう　Lire le graphique", 26, "sans", True, OLIVE)
p.text(RIGHT, chy + 26, "GPシリーズのポイント　Points de la série GP", 21, "sans", True, OLIVE, anchor="end")
p.hline(MX, RIGHT, chy + 40, OLIVE, 2)
p.text(MX, chy + 78, "シリーズポイントは、何点ですか", 22, "serif", True, INK)
chart = [("島田麻央", 30), ("中井亜美", 30), ("千葉百音", 28), ("三浦佳生", 28), ("長岡・森口組", 24)]
byy = chy + 100
for name, val in chart:
    p.text(MX, byy + 26, name, 22, "serif", False, INK)
    p.rect(MX + 250, byy, val * 22, 28, fill=OLIVE)
    p.text(MX + 250 + val * 22 + 16, byy + 26, f"{val}点", 22, "sans", True, INK)
    byy += 44
p.para(MX, byy + 22, "このグラフは、GPシリーズのポイントです。島田麻央と中井亜美は、30点で並んでいます。GPファイナルは、12月10日から12日までです。", 19.5, "serif", False, GREY, RIGHT - MX, 1.4)

# ---- P6 exercises ----
ey = 1900
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercices page 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　理解", 25)
e.bridge("第6版の文章を読んで、正しい答えを選んでください。")
e.ex("B2", "Choix multiple", "B", "J. League : système automne-printemps en 2026–27",
     "Jリーグはいつから秋春制ですか。 A. 2023年　B. 2026-27シーズン　C. 2027年", size=19, gap=6)
e.ex("B2", "Choix multiple", "C", "La saison finit le 6 juin 2027",
     "シーズンはいつ終わりますか。 A. 2027年1月1日　B. 2026年12月6日　C. 2027年6月6日", size=19, gap=6)
e.ex("B2", "Choix multiple", "A", "La trêve hivernale commence le 19 décembre",
     "冬休みはいつからですか。 A. 12月19日　B. 12月6日　C. 2月13日", size=19, gap=6)
e.ex("B2", "Choix multiple", "B", "La prime de décembre des fonctionnaires vaut 2,375 mois",
     "公務員の12月期のボーナスは何か月分ですか。 A. 4.70か月　B. 2.375か月　C. 3.0か月", size=19, gap=6)
e.ex("B2", "Choix multiple", "C", "Décembre, c’est la mi-saison, pas la dernière journée",
     "12月は、シーズンのどういう時ですか。 A. 始まったばかりです　B. 最終節です　C. 途中です", size=19, gap=6)
e.head("B　グラフ", 25)
e.bridge("GPシリーズのポイントのグラフを見て答えてください。")
e.ex("B2", "Compléter", "30", "Points de Mao Shimada en série : 30",
     "島田麻央のシリーズポイントは ___ 点です。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "30", "Points d’Ami Nakai en série : 30",
     "中井亜美のシリーズポイントは ___ 点です。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "28", "Points de Mone Chiba en série : 28",
     "千葉百音のシリーズポイントは ___ 点です。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "28", "Points de Kao Miura en série : 28",
     "三浦佳生のシリーズポイントは ___ 点です。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "24", "Points de Nagaoka/Moriguchi en série : 24",
     "長岡・森口組のシリーズポイントは ___ 点です。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "2", "Mao Shimada a 2 points de plus que Mone Chiba (30−28=2)",
     "島田麻央は、千葉百音より ___ 点多いです。", instr="Compléter", size=19, gap=6)
e.head("C　数字と事実", 25)
e.bridge("第6版の数字を入れてください。")
e.ex("B2", "Compléter", "7", "La J1 a commencé le 7 août",
     "J1は8月 ___ 日に始まりました。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "19", "La trêve hivernale commence le 19 décembre",
     "冬休みは12月 ___ 日から始まります。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "13", "Le championnat reprend le 13 février 2027",
     "J1は2027年2月 ___ 日にまた始まります。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "15", "La 1re place de la série GP vaut 15 points",
     "GPシリーズで、1位は ___ 点です。", instr="Compléter", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B2", "Vrai ou faux ?", "×", "Le 6 décembre n’est pas la dernière journée",
     "12月6日は、最終節です。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B2", "Vrai ou faux ?", "○", "La saison finit le 6 juin 2027",
     "シーズンは、2027年6月6日に終わります。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B2", "Vrai ou faux ?", "○", "Mao Shimada et Ami Nakai ont toutes les deux 30 points",
     "島田麻央と中井亜美は、同じ30点です。", instr="Vrai ou faux", size=19, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-fukayomi.svg")
print("P6 saved, exercises so far:", len(REG))
