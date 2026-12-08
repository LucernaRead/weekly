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
p.text(MX, 92, "VOL.8　第8号", 23, "sans", True, OLIVE)
p.text(975, 92, "毎週、日本語で　Hebdomadaire　日本人が読んでいる日本語を読む", 21, "sans", False, GREY, anchor="middle")
p.text(RIGHT, 92, "2026年12月14日（月）〜12月20日（日）", 23, "sans", False, GREY, anchor="end")
p.hline(MX, RIGHT, 112, OLIVE, 1.6)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "日本語版　VOL.8　VIVANT　流星群　日銀", 40, "serif", True, INK, anchor="middle")
p.text(975, 372, "日本語を学ぶ人のための週刊新聞 — 本物の日本を、日本語で", 19, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "『VIVANT』、公開3日で58億円！", 36, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "12月4日（金）に公開。日本映画史上最高のスタートです。", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "今夜、ふたご座流星群", 24, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "極大は14日（月）23時ごろ", 21, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "トップニュース　À la une", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "『VIVANT』、公開3日で58億円", 56, "serif", True, INK, 1388, 1.06)
p.text(MX, hy + 30, "日本で公開された映画の史上最高の記録です", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Lucerna編集部　読むレベル：A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("『VIVANT』は、12月4日（金よう日）に公開されました。全国443館で公開されました。IMAXは、65館です。主演は、堺雅人さんです。TBSのドラマ『VIVANT』の映画です。")
f.para("『VIVANT』は、公開3日で58億円を超えました。初日は、動員118万人、興収19億円でした。公開3日間（4日〜6日）は、動員358万人です。初日も、3日間も、日本で公開された映画の史上最高の記録です。（興行通信社調べ）")
f.para("2025年の『劇場版「鬼滅の刃」無限城編』の55.2億円を上回りました。ドラマの第2シーズンの最終回は、世帯平均視聴率21.8％でした。（関東地区・ビデオリサーチ調べ）")
f.para("『映画ちいかわ 人魚の島のひみつ』も、記録を伸ばしています。12月7日の発表では、公開136日間で観客動員1326万人、興収193.6億円を超えました。歴代12位です。200億円を目指します。（オリコンニュース）")
f.para("今夜は、ふたご座流星群の極大です。14日（月よう日）の23時ごろ、月明かりのない空に、1時間に60個の流星が見えるかもしれません。詳しくは、1面の下の記事と7面をご覧ください。")
f.gloss("興行収入 映画のチケットの売り上げ — les recettes du box-office　動員 映画を見た人の数 — le nombre de spectateurs　上回る 超えること — dépasser　歴代 今までの中で — de tous les temps.")
f.box("数字で見る今週　Semaine en chiffres", [
    ("58 — 公開3日間の興収は58億円です", "serif", False, INK, 20, 1.35),
    ("443 — 公開は全国443館です", "serif", False, INK, 20, 1.35),
    ("19 — 初日の興収は19億円です", "serif", False, INK, 20, 1.35),
    ("193.6 — ちいかわの興収は193.6億円です", "serif", False, INK, 20, 1.35),
])
f.head("今すぐ練習　On s’entraîne", 25)
f.ex("A2", "Compléter", "58", "VIVANT : 58 milliards de yens en 3 jours",
     "『VIVANT』の公開3日間の興収は ___ 億円です。", size=19.5, gap=6)
f.ex("A2", "Compléter", "443", "VIVANT dans 443 cinémas du pays",
     "『VIVANT』は、全国 ___ 館で公開されました。", size=19.5, gap=6)
f.ex("A2", "Compléter", "19", "1,9 milliard de yens le premier jour",
     "初日の興収は ___ 億円でした。", size=19.5, gap=6)
f.ex("A2", "Compléter", "358", "3,58 millions de spectateurs en 3 jours",
     "公開3日間の動員は ___ 万人です。", size=19.5, gap=6)
f.ex("A2", "Compléter", "55.2", "Demon Slayer : 55,2 milliards de yens en 3 jours",
     "鬼滅の刃の公開3日間の興収は ___ 億円でした。", size=19.5, gap=6)
f.ex("A2", "Compléter", "14", "Le maximum des Géminides, dans la nuit du 14 décembre",
     "ふたご座流星群の極大は、12月 ___ 日の夜です。", size=19.5, gap=6)
f.end_report()

# ---- trend box (col 3) ----
gx, gw = COLX[3], CW
gy = 590
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "今週のトレンド", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "日本の「今、熱い話題」", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "発表と予報の日付つきでお届けします", 19, "sans", False, GREY)
topics = [
    "『VIVANT』— 公開3日で58億円、日本記録",
    "ふたご座流星群 — 14日（月）23時ごろ極大",
    "今年の漢字 — 14日（月）に清水寺で発表",
    "日銀 — 17日（木）・18日（金）に会合",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
yy_n = p.para(gx + 22, byy + 24, "興収の記録は、興行通信社の調べです。", 19, "serif", False, GREY, gw - 44, 1.35)
yy_n2 = p.para(gx + 22, yy_n + 24, "流星群の見頃は、国立天文台の発表です。", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, gy + 636, "出典：各発表・予報の日付は記事の中にあります", 17, "sans", False, GREY)
p.text(gx + 22, gy + 664, "Sources et dates dans les articles", 19, "sans", False, GREY)

# ---- contents (col 3) ----
sy = 1306
p.rect(gx, sy, gw, 330, fill=BOX)
p.text(gx + 22, sy + 40, "この号の内容　Dans ce numéro", 24, "sans", True, OLIVE)
som = [
    ("2面", "年末のお金と宝くじ", "A2"),
    ("3面", "今年の漢字と紅白", "A2→B1"),
    ("4面", "高校駅伝とJ1", "B1"),
    ("5面", "M-1決勝", "B1"),
    ("6面", "日銀と映画の記録", "B2"),
    ("7面", "流星群と利上げ", "A2→B2"),
    ("8面", "テストと答え", "Tous niveaux"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

# ---- word of the week (col 3) ----
my = 1646
p.text(gx, my + 24, "今週のことば　Mot de la semaine", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「興行収入（こうぎょうしゅうにゅう）」 — 映画のチケットの売り上げです。『VIVANT』は、公開3日で58億円の興行収入でした。", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "興行収入 = les recettes du box-office.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1884, LINE, 1.2)
iy = 1908
ix, iw = span_x(0, 2)
image(p, "cinema-opera.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）",
        "写真：Renhour48 — CC0（Wikimedia Commons）")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1908, 2290, tag="P1-geminids")
f2.head("今夜、ふたご座流星群", 25)
f2.para("ふたご座流星群は、14日（月よう日）の夜に極大になります。23時ごろが、ピークです。14日の夜は、21時ごろに月が沈み、月明かりがありません。（7面）", 22.5)
f2.para("暗い場所では、14日の21時ごろに1時間35〜40個、15日（火よう日）の0時〜2時ごろに1時間およそ60個の流星が見える見込みです。（国立天文台）", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1908, CW, 430, fill=BOX)
p.text(bx + 22, 1938, "短いニュース　En bref", 24, "sans", True, OLIVE)
brefs = [
    ("ちいかわ", "興収193.6億円を突破しました。200億円を目指します。（3面）"),
    ("日銀", "17日（木）・18日（金）に決定会合。利上げへ。（6面）"),
    ("宝くじ", "年末ジャンボは25日（金）まで。1等・前後賞で10億円です。（2面）"),
]
byy = 1968
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2346
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "クイズ　Quiz éclair", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lis la première page et choisis la bonne réponse　Réponses page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Choix multiple", "A", "VIVANT est sorti le 4 décembre",
      "『VIVANT』はいつ公開されましたか。 A. 12月4日　B. 12月1日　C. 12月14日", size=21)
qf.ex("A2", "Choix multiple", "B", "58 milliards de yens en 3 jours",
      "公開3日間の興収はいくらですか。 A. 19億円　B. 58億円　C. 193.6億円", size=21)
qf.ex("A2", "Choix multiple", "C", "Le maximum des Géminides, dans la nuit du 14 décembre",
      "ふたご座流星群の極大はいつですか。 A. 12月1日　B. 12月20日　C. 12月14日の夜", size=21)
qf.ex("A2", "Choix multiple", "A", "Le kanji de l’année est annoncé le 14 décembre",
      "今年の漢字はいつ発表されますか。 A. 12月14日　B. 12月9日　C. 12月31日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-hyoushi.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　くらし", "Lucerna", "レベル A2　年末のお金と宝くじ　L’argent de fin d’année et le gros lot")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("年末のお金と宝くじ", 37)
f.byline("Lucerna編集部　読むレベル：A2")
f.para("年末は、お金の話題が多いです。電気とガスの値引きは、12月から始まります。12月使用分から、申請はいりません。ガソリンの補助は、12月から少しずつ小さくなります。")
f.para("年末調整では、所得税が減ります。納税者1人あたり、3万〜6万円の減税です。首相は、そう説明しました。")
f.para("国民全員への一律の現金給付は、決まっていません。2025年の「1人2万円」の案は、2025年10月20日の自民・維新の連立合意で「行わない」とされました。")
f.para("新しい現金給付「就業者負担軽減支援金」は、1人あたり年最大2万5000円程度で検討されています。法案は、参議院で審議中です。採決の日程は、まだ決まっていません。国会の会期末は、12月12日（土よう日）でした。")
f.para("年末ジャンボ宝くじは、11月24日から発売中です。12月25日（金よう日）まで、1枚300円です。1等・前後賞を合わせて10億円です。100万円の当せん本数は、前年の1.5倍です。抽せんは、12月31日（木よう日）です。")
f.para("クリスマスのイルミネーションも、楽しめます。大阪・御堂筋イルミネーションは、11月3日から12月31日までです。OSAKA光のルネサンスは、12月11日から25日までです。クリスマスマーケットも、12月25日までです。京都・南座の顔見世興行は、12月24日までです。（12月9日と17日は休演です）")
f.para("年賀状も、忘れないでください。受付は、12月20日から始まります。元日に届く投函の締切は、12月27日です。料金は、1枚85円です。")
f.gloss("値引き 値段を下げること — baisser le prix　申請する 申し込むこと — faire une demande　減税 税金を減らすこと — réduire les impôts　給付 お金を配ること — verser de l’argent　当せん くじに当たること — gagner à la loterie.")
f.head("12月の楽しみ", 25)
f.para("奈良公園の冬の鹿寄せは、12月14日（月よう日）までです。クリスマス前の最後の週末（19日・20日）は、イルミネーションとマーケットが最もにぎわいます。")
f.gloss("にぎわう animé.")
f.end_report()

# col 3: numbers box + words box + あなた (sequential, measured)
ix = COLX[3]
nums = ["25日 — 宝くじは12月25日までです",
        "10億 — 1等・前後賞で10億円です",
        "300円 — 宝くじは1枚300円です",
        "85円 — 年賀状は1枚85円です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "年末のお金の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
fc = ["給付金 — 国からもらうお金",
      "減税 — 税金が減ること",
      "宝くじ — 数字を当てるとお金がもらえるくじ",
      "値引き — 値段が安くなること"]
fy3 = sy3 + sh + 26
fh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in fc) + 32
p.rect(ix, fy3, CW, fh, fill=BOX)
yy3 = fy3 + 16
p.text(ix + 22, yy3 + 26, "12月のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in fc:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = fy3 + fh + 26
etvous = "あなたは？年末ジャンボを、買いますか。買ったら、何に使いますか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Achèterais-tu un billet du gros lot de fin d’année ? Et si tu gagnais, qu’en ferais-tu ? Écris deux phrases en japonais et envoie-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　À toi", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Achèterais-tu un billet du gros lot de fin d’année ? Et si tu gagnais, qu’en ferais-tu ? Écris deux phrases en japonais et envoie-les-nous.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- season words strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "12月のことば　Mots de décembre", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "年末のお金の4つの言葉　Quatre mots sur l’argent de fin d’année", 20, "sans", False, GREY, anchor="end")
words = [
    ("給付金（きゅうふきん）", "国からもらうお金", "L’argent reçu de l’État"),
    ("減税（げんぜい）", "税金が減ること", "La baisse des impôts"),
    ("宝くじ（たからくじ）", "数字を当てるとお金がもらえるくじ", "Un billet: les bons numéros font gagner"),
    ("イルミネーション", "街の明かりの飾り", "Les illuminations dans la rue"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 28, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "文で覚えましょう：『宝くじは、1枚300円です。』", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercices page 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　理解", 25)
e.bridge("第2版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "Choix multiple", "B", "La remise sur l’électricité et le gaz commence en décembre",
     "電気とガスの値引きはいつからですか。 A. 11月から　B. 12月から　C. 1月から", size=19, gap=6)
e.ex("A2", "Choix multiple", "C", "L’ajustement de fin d’année réduit l’impôt sur le revenu",
     "年末調整で、所得税はどうなりますか。 A. 増えます　B. 変わりません　C. 減ります", size=19, gap=6)
e.ex("A2", "Choix multiple", "A", "Aucune aide en espèces pour tous n’est décidée",
     "一律の現金給付は、決まっていますか。 A. 決まっていません　B. 決まっています　C. もう配られました", size=19, gap=6)
e.ex("A2", "Choix multiple", "B", "Un billet du gros lot de fin d’année coûte 300 yens",
     "年末ジャンボは、1枚いくらですか。 A. 85円　B. 300円　C. 2160円", size=19, gap=6)
e.ex("A2", "Choix multiple", "C", "Le tirage du gros lot de fin d’année a lieu le 31 décembre",
     "年末ジャンボの抽せんはいつですか。 A. 12月25日　B. 12月20日　C. 12月31日", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "Compléter", "給付金", "L’argent reçu de l’État s’appelle 給付金",
     "国からもらうお金を「___」と言います。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "減税", "La baisse des impôts s’appelle 減税",
     "税金が減ることを「___」と言います。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "25", "Le gros lot de fin d’année se vend jusqu’au 25 décembre",
     "年末ジャンボは12月 ___ 日まで発売です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "10", "Premier prix et prix voisins : 10 milliards de yens",
     "1等・前後賞を合わせて ___ 億円です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "27", "À poster avant le 27 décembre",
     "年賀状は12月 ___ 日までに投函すると、元日に届きます。", instr="Compléter", size=19, gap=6)
e.head("C　数字と日付", 25)
e.bridge("第2版の数字と日付で答えてください。")
e.ex("A2", "Compléter", "3万〜6万", "Ajustement : 30 000 à 60 000 yens de moins par personne",
     "年末調整の減税は、1人あたり ___ 円です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "2万5000", "Aide : environ 25 000 yens max par personne et par an",
     "支援金は、1人あたり年最大 ___ 円程度で検討されています。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "1.5", "Lots de 1 million de yens : 1,5 fois plus nombreux que l’an dernier",
     "100万円の当せん本数は、前年の ___ 倍です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "31", "Les illuminations de Midōsuji durent jusqu’au 31 décembre",
     "御堂筋イルミネーションは、12月 ___ 日までです。", instr="Compléter", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("A2", "Associer",
            ["給付金", "減税", "宝くじ", "値引き"],
            ["当たるとお金がもらえるくじ",
             "税金が減ること",
             "国からもらうお金",
             "値段が安くなること"],
            ["c", "b", "a", "d"],
            ["給付金 = l’argent reçu de l’État c", "減税 = la baisse des impôts b", "宝くじ = le billet du gros lot de fin d’année a", "値引き = la baisse des prix d"],
            instr="Associer")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-kurashi.svg")
print("P2 saved, exercises so far:", len(REG))
