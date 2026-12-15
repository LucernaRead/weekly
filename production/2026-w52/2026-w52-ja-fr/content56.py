# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　若者・エンタメ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("若者・エンタメ　青年", "Lucerna", "レベル B1　ボンドロとちいかわと流行語　Autocollants, Chiikawa et mots à la mode")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P5-feature")
f.title("ボンドロシール、若者に人気", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("ボンドロシールは、若者に人気です。立体のシールです。2024年3月に発売され、2025年の後半から大きく人気になりました。店では、品薄のこともあります。")
f.para("流行語大賞のトップテンにも入りました。売れた数は、3,000万枚を超えたと報道されています。学校では、シールの交換が話題です。転売の問題も、話題になりました。")
f.para("『映画ちいかわ 人魚の島のひみつ』も、若者の話題です。7月24日に公開され、12月9日までに観客動員1,328万人、興収193.8億円でした。")
f.para("流行語大賞の大賞は、「りくりゅう」でした。フィギュアスケートの三浦璃来選手と木原龍一選手の愛称です。2月の冬季五輪で、金メダルを取りました。")
f.para("トップテンには、「好きすぎて滅！」と「言語化」も入りました。「言語化」は、気持ちをことばにすることです。若者のことばは、短くて強いです。")
f.para("ボンドロシールを作る会社は、クーリアです。2027年1月からは、全国13の会場で店が開く予定です。人気のシールは、すぐに売り切れます。学校では、持っている人と持っていない人の差も話題になりました。")
f.para("ちいかわの映画は、12月にアニメの賞も取りました。公開から約5カ月たっても、多くの人が見ています。若者だけでなく、大人も見ます。")
f.para("流行語のトップテンには、「酷暑日」や「ちいかわ（現象）」も入りました。夏の暑さも、映画の人気も、今年のことばになりました。")
f.gloss("立体 en relief　品薄 stock faible　交換 l’échange　転売 la revente　愛称 le surnom.")
f.para("シールの交換は、友だちとの会話になります。「推し」のシールは、特に人気です。高い値段で売る転売は、問題になっています。")
f.para("若者のことばは、SNSで広がります。「好きすぎて滅！」も、歌や動画で広がりました。ことばは、すぐに変わります。")
f.para("年末は、若者も忙しいです。クリスマス、紅白、映画。好きなものを楽しみながら、新しい年を迎えます。")
f.head("若者のことば", 25)
f.para("「推し」は、大好きな人やもののことです。「好きすぎて滅！」は、好きな気持ちがとても強いことです。ことばで、気持ちを表しましょう。")
f.gloss("推し la personne ou la chose préférée.")
f.end_report()

ix = COLX[3]
words5 = ["ボンドロ — 立体のシール",
          "推し — 大好きな人やもの",
          "言語化 — 気持ちをことばにすること"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words5) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "若者のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
nums5 = ["3,000万 — ボンドロが売れた枚数",
         "1,328万 — ちいかわの観客動員",
         "193.8 — ちいかわの興収は193.8億円"]
ny3 = sy3 + sh + 26
nh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums5) + 32
p.rect(ix, ny3, CW, nh, fill=BOX)
yy3 = ny3 + 16
p.text(ix + 22, yy3 + 26, "若者の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ry3 = ny3 + nh + 26
ry = ["りくりゅう — 流行語大賞の大賞",
      "好きすぎて滅！ — トップテンのことば",
      "言語化 — トップテンのことば"]
rh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ry) + 32
p.rect(ix, ry3, CW, rh, fill=BOX)
yy3 = ry3 + 16
p.text(ix + 22, yy3 + 26, "流行語大賞", 24, "sans", True, OLIVE)
yy3 += 52
for t in ry:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = ry3 + rh + 26
etvous = "あなたは？あなたの「推し」は、だれですか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous ? Qui est votre « 推し » ? Écrivez deux phrases en japonais et envoyez-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　À vous"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("Et vous ? Qui est votre « 推し » ? Écrivez deux phrases en japonais et envoyez-les-nous."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 5"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　理解", 25)
e.bridge("第5版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "Choix multiple", "C", "Autocollants Bondoro lancés en mars 2024",
     "ボンドロシールはいつ発売されましたか。 A. 2025年12月　B. 2026年3月　C. 2024年3月", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Plus de 30 millions vendus, selon la presse",
     "ボンドロシールは、何枚売れましたか。 A. 3,000万枚を超えました　B. 300万枚です　C. 30万枚です", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "Film Chiikawa : 19,38 milliards de yens de recettes",
     "ちいかわの映画の興収はいくらですか。 A. 58億円　B. 193.8億円　C. 19億円", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "« りくりゅう » : surnom du couple de patinage",
     "「りくりゅう」は、だれの愛称ですか。 A. 歌手の2人　B. 漫才の2人　C. フィギュアスケートのペアの2人", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "言語化＝mettre ses sentiments en mots",
     "「言語化」とは何ですか。 A. 気持ちをことばにすること　B. シールを交換すること　C. 歌を歌うこと", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第5版の数字を入れてください。")
e.ex("B1", "Compléter", "2024", "Lancé en mars 2024",
     "ボンドロシールは、___ 年3月に発売されました。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "1,328", "Film Chiikawa : 13,28 millions d’entrées",
     "ちいかわの映画の観客動員は ___ 万人です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "193.8", "Film Chiikawa : 19,38 milliards de yens de recettes",
     "ちいかわの映画の興収は ___ 億円です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "7", "Film Chiikawa sorti le 24 juillet",
     "ちいかわの映画は、___ 月24日に公開されました。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "2", "« りくりゅう » : or olympique en février",
     "りくりゅうは、___ 月の冬季五輪で金メダルを取りました。", instr="Compléter", size=19, gap=6)
e.head("C　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "Vrai ou faux ?", "○", "Bondoro populaire chez les jeunes",
     "ボンドロシールは、若者に人気です。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "Film Chiikawa en juillet, pas en décembre",
     "ちいかわの映画は、12月に公開されました。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "« りくりゅう » : patinage, pas manzai",
     "「りくりゅう」は、漫才の2人の愛称です。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "« 好きすぎて滅！ » dans le top 10 des mots à la mode",
     "「好きすぎて滅！」は、流行語のトップテンに入りました。", instr="Vrai ou faux", size=19, gap=6)
e.head("D　文を完成しましょう", 25)
e.bridge("第5版の文を完成してください。")
e.ex("B1", "Compléter", "3,000", "Plus de 30 millions vendus, selon la presse",
     "ボンドロシールは、___ 万枚を超えて売れました。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "品薄", "Parfois en stock faible en magasin",
     "店では、「___」のこともあります。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "推し", "Personne ou chose préférée : « 推し »",
     "大好きな人やものを「___」と言います。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "言語化", "Mettre ses sentiments en mots : « 言語化 »",
     "気持ちをことばにすることを「___」と言います。", instr="Compléter", size=19, gap=6)
e.head("E　もう一度読もう", 25)
e.para("ボンドロは 3,000万枚を超え、ちいかわの映画は 193.8億円でした。「りくりゅう」は流行語の大賞です。数字とことばを、もう一度読みましょう。", 20.5)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-wakamono.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　深読み (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深読み　ふかよみ", "Lucerna", "レベル B2　物価と漢字の票　Prix et votes du kanji")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1400, tag="P6-feature")
f.title("「値上げの嵐」と家計", 37)
f.byline("Lucerna編集部　読むレベル：B2")
f.para("12月の値上げは、167品目です。食品の主要195社の調査です。前年の12月は217品目でした。今年の12月は、少し少なくなりました。平均の値上げは、11％です。（帝国データバンク、11月30日発表）")
f.para("2026年の値上げは、全部で20,368品目でした。2年続けて、2万品目を超えました。2027年も、4月までに4,144品目の値上げが分かっています。")
f.para("理由は、原材料やエネルギーの値段、包装の材料、運ぶお金、人件費です。値上げを、毎日の買い物で感じます。今年の漢字の2位「高」は、物価高の「高」でもあります。")
f.para("年賀はがきの発行も、減りました。今年は約5.6億枚で、前年の約7.5億枚から約25％減りました。1枚85円です。手紙の文化も、変わっています。")
f.para("数字を読むときは、比べる相手を見ましょう。167品目は、217品目より少ないです。でも、一年では20,368品目です。短い期間と長い期間では、見え方が違います。")
f.para("2027年の4,144品目は、前の年の同じ時期の約4倍です。値上げは、来年も続きます。買い物の前に、値段をよく見ましょう。")
f.para("今年の漢字の投票でも、「高」が2位でした。物価高は、多くの人の心配です。「嵐」の理由の一つも、値上げでした。")
f.para("家計を守るために、店の特売日を見る人もいます。年末は、おせちやケーキでお金を使います。計画を立てて買いましょう。")
f.para("値上げの調査は、食品の会社195社の調べです。すべての店の値段ではありません。数字は、全体の流れを見るために使います。")
f.para("年賀はがきは、約5.6億枚です。前年より約25％少ないです。メールやSNSのあいさつが、増えています。")
f.para("「嵐」「高」「雨」。今年の漢字の上位は、天気と物価のことばでした。来年は、明るい漢字が選ばれるでしょうか。")
f.para("買い物の数字も、読みましょう。167品目は、12月だけの数です。20,368品目は、一年の数です。期間が違う数字を、そのまま比べてはいけません。")
f.para("平均11％の値上げは、100円のものが111円になる計算です。毎日の小さい買い物でも、一年では大きなお金になります。")
f.para("年末は、特別な買い物が多いです。おせち、ケーキ、年賀状。家計の計画を立てて、新しい年を迎えましょう。")
f.gloss("品目 les articles　原材料 les matières premières　人件費 les coûts de personnel　家計 le budget du foyer　発行 l’émission, le tirage.")
f.end_report()

ix = COLX[3]
facts6 = ["167 — 12月の値上げは167品目です",
          "20,368 — 一年の値上げは20,368品目です",
          "11％ — 平均の値上げは11％です",
          "5.6億 — 年賀はがきは約5.6億枚です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts6) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
words6 = ["値上げ — 値段が上がること",
          "品目 — ものの種類の数",
          "家計 — 家のお金の出入り"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words6) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "物価のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", wy3 + wh)

chy = 1440
p.text(MX, chy + 26, seg_title("グラフを読もう　Lire le graphique"), 26, "sans", True, OLIVE)
p.text(RIGHT, chy + 26, seg_title("今年の漢字の票数　Votes du kanji de l’année"), 21, "sans", True, OLIVE, anchor="end")
p.hline(MX, RIGHT, chy + 40, OLIVE, 2)
p.text(MX, chy + 78, "今年の漢字の票は、何票ですか", 22, "serif", True, INK)
chart = [("「嵐」", 45473), ("「高」", 17076), ("「雨」", 11606)]
byy = chy + 100
for name, val in chart:
    p.text(MX, byy + 26, name, 22, "serif", False, INK)
    p.rect(MX + 180, byy, val * 0.022, 28, fill=OLIVE)
    p.text(MX + 180 + val * 0.022 + 16, byy + 26, f"{val:,}票", 22, "sans", True, INK)
    byy += 44
p.para(MX, byy + 22, "このグラフは、今年の漢字の投票です。「嵐」は「高」の約 2.7倍でした。投票は全部で 218,570票で、「嵐」は 20.8％でした。（日本漢字能力検定協会、12月14日発表）", 19.5, "serif", False, GREY, RIGHT - MX, 1.4)

ey = 1900
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 6"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　理解", 25)
e.bridge("第6版の文章を読んで、正しい答えを選んでください。")
e.ex("B2", "Choix multiple", "B", "Décembre : 167 articles en hausse",
     "12月の値上げは、何品目ですか。 A. 217品目　B. 167品目　C. 195品目", size=19, gap=6)
e.ex("B2", "Choix multiple", "C", "Décembre dernier : 217 articles en hausse",
     "前年の12月の値上げは、何品目でしたか。 A. 167品目　B. 195品目　C. 217品目", size=19, gap=6)
e.ex("B2", "Choix multiple", "A", "Hausse moyenne de 11 %",
     "平均の値上げは、何％ですか。 A. 11％　B. 25％　C. 20.8％", size=19, gap=6)
e.ex("B2", "Choix multiple", "B", "Raison : matières premières, énergie, etc.",
     "値上げの理由は、何ですか。 A. 雪の多さ　B. 原材料やエネルギーの値段など　C. 映画の人気", size=19, gap=6)
e.ex("B2", "Choix multiple", "C", "Cartes de Nouvel An : environ 560 millions émises",
     "年賀はがきの発行は、何枚ですか。 A. 約7.5億枚　B. 約25億枚　C. 約5.6億枚", size=19, gap=6)
e.head("B　グラフ", 25)
e.bridge("今年の漢字の票数のグラフを見て答えてください。")
e.ex("B2", "Compléter", "45,473", "« 嵐 » : 45 473 voix",
     "「嵐」は ___ 票でした。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "17,076", "« 高 » : 17 076 voix",
     "「高」は ___ 票でした。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "11,606", "« 雨 » : 11 606 voix",
     "「雨」は ___ 票でした。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "218,570", "218 570 voix au total",
     "投票は全部で ___ 票でした。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "2.7", "« 嵐 » : environ 2,7 fois « 高 »",
     "「嵐」は「高」の約 ___ 倍でした。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "20.8", "« 嵐 » : 20,8 %",
     "「嵐」は、全部の ___ ％でした。", instr="Compléter", size=19, gap=6)
e.head("C　数字と事実", 25)
e.bridge("第6版の数字を入れてください。")
e.ex("B2", "Compléter", "195", "Enquête : 195 grandes entreprises alimentaires",
     "調査は、食品の主要 ___ 社です。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "20,368", "2026 : 20 368 articles en hausse au total",
     "2026年の値上げは、全部で ___ 品目でした。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "4,144", "D’ici avril 2027 : 4 144 hausses déjà connues",
     "2027年は、4月までに ___ 品目の値上げが分かっています。", instr="Compléter", size=19, gap=6)
e.ex("B2", "Compléter", "85", "Carte de Nouvel An : 85 yens pièce",
     "年賀はがきは、1枚 ___ 円です。", instr="Compléter", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B2", "Vrai ou faux ?", "○", "2026 : plus de 20 000 articles en hausse",
     "2026年の値上げは、2万品目を超えました。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B2", "Vrai ou faux ?", "×", "Décembre : moins de hausses que l’an dernier",
     "12月の値上げは、前年より多いです。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B2", "Vrai ou faux ?", "×", "Moins de cartes de Nouvel An émises",
     "年賀はがきの発行は、増えました。", instr="Vrai ou faux", size=19, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-fukayomi.svg")
print("P6 saved, exercises so far:", len(REG))
