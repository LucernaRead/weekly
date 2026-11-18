# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　ぶんか", "Lucerna", "レベル A2→B1　ブラックフライデーと収穫　Black Friday et les récoltes")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P3-feature")
f.title("黒い金よう日 — 日本のセール", 37)
f.byline("Lucerna編集部　読むレベル：A2→B1")
f.para("ブラックフライデーは、アメリカの感謝祭の次の日です。2026年は、11月27日（金よう日）です。アメリカでは、大きなセールがあります。")
f.para("日本では、2016年ごろから、ブラックフライデーのセールが広がりました。イオンやコストコのセールは、11月20日（金よう日）から29日（日よう日）までです。アマゾンのセールは、11月27日から12月4日までです。楽天市場は、11月20日から27日までです。")
f.para("ブラックフライデーは、日本の祝日ではありません。11月27日は、ふつうの金よう日です。セールで買い物をする時は、値段をよく見て、必要なものだけを買いましょう。")
f.gloss("感謝祭 Thanksgiving　セール les soldes　値段 le prix　必要な nécessaire.")
f.head("収穫と感謝", 25)
f.para("勤労感謝の日は、もと新嘗祭です。秋の収穫に感謝する祭りでした。北斎の浮世絵にも、稲を運ぶ人が描かれています。")
f.para("11月23日は、食べ物を作る人にも、ありがとう、と言う日です。")
f.gloss("描かれる être peint　稲 plants de riz　運ぶ porter.")
f.end_report()

# col 3: shopping image + calendar + あなた
ix = COLX[3]
image(p, "shopping-kichijoji.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "東京・吉祥寺のサンロード商店街。買い物の楽しみが多い通りです。",
              "Photo : Yanemaka — CC0 (Wikimedia Commons, 2025)")
cal = ["23日（月）勤労感謝の日",
       "26日（木）アメリカの感謝祭",
       "27日（金）ブラックフライデー",
       "28日（土）・29日（日）J1第17節",
       "29日（日）東京のイチョウの見頃",
       "12月1日（火）流行語のトップテン発表"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の文化カレンダー", 24, "sans", True, OLIVE)
yy3 += 52
for t in cal:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "あなたは？ブラックフライデーで、何を買いたいですか。日本語で2文、書いて送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Que veux-tu acheter le Black Friday ? Écris deux phrases en japonais et envoie-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　À toi", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Que veux-tu acheter le Black Friday ? Écris deux phrases en japonais et envoie-les-nous.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercices page 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　理解", 25)
e.bridge("第3版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "Choix multiple", "B", "Le Black Friday suit Thanksgiving",
     "ブラックフライデーは、何の日ですか。 A. 感謝祭の日　B. 感謝祭の次の日　C. クリスマスの日", size=19, gap=6)
e.ex("A2", "Choix multiple", "B", "Black Friday 2026 : 27 novembre (ven.)",
     "2026年のブラックフライデーはいつですか。 A. 11月23日　B. 11月27日　C. 12月1日", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Les soldes du Black Friday se sont répandues au Japon vers 2016",
     "日本のブラックフライデーのセールは、いつごろから広がりましたか。 A. 2016年ごろ　B. 1990年ごろ　C. 2026年", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Les soldes Amazon vont du 27 nov. au 4 déc.",
     "アマゾンのセールは、いつまでですか。 A. 12月4日まで　B. 11月27日まで　C. 11月20日まで", size=19, gap=6)
e.ex("A2", "Choix multiple", "B", "Le 27 novembre n'est pas férié au Japon",
     "11月27日は、日本の祝日ですか。 A. 祝日です　B. 祝日ではありません　C. 休みの日です", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "Compléter", "感謝祭", "Thanksgiving est le 4e jeudi de novembre",
     "アメリカの11月の祝日を「___」と言います。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "セール", "Grandes soldes = vendre à prix réduits",
     "安く売ることを「___」と言います。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "27", "Le Black Friday, c'est le 27 novembre (ven.)",
     "ブラックフライデーは11月 ___ 日（金）です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "20", "Les soldes Aeon et Costco commencent le 20 nov.",
     "イオンやコストコのセールは、11月 ___ 日から始まります。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "値段", "Regarde bien le prix quand tu achètes",
     "買い物をする時は、___ をよく見ましょう。", instr="Compléter", size=19, gap=6)
e.head("C　文を作りましょう", 25)
e.bridge("言葉を並べて、正しい文を作ってください。")
e.ex("B1", "Former une phrase", "ブラックフライデーは感謝祭の次の日です。", "sujet + description",
     "ブラックフライデーは / 感謝祭の / 次の日です → ___", instr="Former une phrase", size=19, gap=6)
e.ex("A2", "Former une phrase", "セールは11月27日から始まります。", "temps + verbe",
     "セールは / 11月27日から / 始まります → ___", instr="Former une phrase", size=19, gap=6)
e.ex("B1", "Former une phrase", "商店街で買い物をします。", "lieu + objet + verbe",
     "商店街で / 買い物を / します → ___", instr="Former une phrase", size=19, gap=6)
e.ex("B1", "Former une phrase", "収穫に感謝します。", "objet + verbe",
     "収穫に / 感謝します → ___", instr="Former une phrase", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("B1", "Associer",
            ["ブラックフライデー", "感謝祭", "セール", "新嘗祭"],
            ["安く売ること",
             "アメリカの感謝祭の次の日の大セール",
             "アメリカの11月の祝日",
             "秋の収穫を祝う祭り"],
            ["b", "c", "a", "d"],
            ["ブラックフライデー = les grandes soldes du lendemain de Thanksgiving b", "感謝祭 = la fête américaine de novembre c", "セール = vendre à prix réduits a", "新嘗祭 = la fête des récoltes d'automne d"],
            instr="Associer")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-bunka.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　スポーツ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("スポーツ　体育", "Lucerna", "レベル B1　相撲9日目まで　Sumo jusqu'au jour 9")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P4-feature")
f.title("4人が8勝1敗 — 九州場所", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("大相撲の九州場所は、8日（日よう日）に福岡国際センターで始まりました。今年最後の本場所です。横綱は大の里と豊昇龍です。場所は、22日（日よう日）の千秋楽まで続きます。")
f.para("初日は、波乱でした。大の里が義ノ富士に敗れました。豊昇龍は美ノ海に勝ちました。2日目は、両横綱と3人の大関が、みんな勝ちました。3日目は、豊昇龍が藤凌駕に敗れて、藤凌駕が金星をあげました。")
f.para("8日目は、大の里が高安に勝って、7連勝しました。豊昇龍は伯乃富士に敗れて、4勝4敗になりました。今場所、4つ目の金星です。霧島は琴櫻に勝って、7勝1敗です。")
f.para("9日目は、大の里が尊富士に勝って、8連勝しました。勝ち越しです。熱海富士は豊昇龍に勝って、8勝目をあげました。豊昇龍は5敗目です。9日目まで、4人が8勝1敗です。大の里、霧島、熱海富士、若元春です。")
f.para("千秋楽は、22日（日よう日）です。優勝は、まだ決まっていません。")
f.gloss("波乱 une surprise　勝ち越し plus de victoires que de défaites　金星 battre un yokozuna　千秋楽 le dernier jour.")
f.head("9日目までの星取", 25)
f.box("九州場所の記録　9日目まで", [
    ("初日（8日）— 大の里 ●、豊昇龍 ○", "serif", False, INK, 20, 1.35),
    ("2日目（9日）— 両横綱と3大関がみんな勝ちました", "serif", False, INK, 20, 1.35),
    ("3日目（10日）— 豊昇龍 ●、藤凌駕が金星", "serif", False, INK, 20, 1.35),
    ("8日目（15日）— 大の里 ○、豊昇龍 ●、霧島 ○", "serif", False, INK, 20, 1.35),
    ("9日目（16日）— 大の里 ○、豊昇龍 ●、熱海富士 ○", "serif", False, INK, 20, 1.35),
    ("9日目まで — 4人が8勝1敗で並んでいます", "serif", False, INK, 20, 1.35),
    ("千秋楽 — 22日（日）、優勝はまだ決まっていません", "serif", False, GREY, 20, 1.35),
])
f.para("前号（VOL.4）では、3日目までの結果をお知らせしました。今号で、9日目までの結果をお知らせします。")
f.gloss("前号 le dernier numéro　星取 le bilan victoires-défaites.")
f.end_report()

# col 3: yokozuna box + words box
ix = COLX[3]
ys = ["大の里 — 初日 ●、その後8連勝",
      "豊昇龍 — 4勝5敗、5敗目です",
      "2人の明暗が分かれました"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ys) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "横綱の9日間", 24, "sans", True, OLIVE)
yy3 += 52
for t in ys:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ws = ["金星 — 前頭の力士が横綱に勝つこと",
      "勝ち越し — 勝ちが負けより多いこと",
      "千秋楽 — 場所の最後の日"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ws) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "相撲のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in ws:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ot = "●は負け、○は勝ちです。金星は、前頭の力士が横綱に勝った時に言います。"
oy = wy3 + wh + 26
oh = 62 + len(wrap(ot, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("※記録は各日の報道によるものです。9日目までの結果です。", "serif", False, 19.5, CW - 44)) * 27 + 20 + 8
p.rect(ix, oy, CW, oh, fill=BOX)
yy3 = oy + 16
p.text(ix + 22, yy3 + 26, "●と○の意味", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, ot, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "※記録は各日の報道によるものです。9日目までの結果です。", 19.5, "serif", False, GREY, CW - 44, 1.38)
print("P4 col3 ends", oy + oh)

# ---- closing strip (full width) ----
ty = 1490
p.text(MX, ty + 26, "千秋楽は22日（日） — 優勝は、まだ決まっていません", 26, "sans", True, OLIVE)
p.hline(MX, RIGHT, ty + 40, OLIVE, 2)
p.para(MX, ty + 78, "4人が8勝1敗で並んでいます。最後まで、だれが勝つか分からない場所です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 138, "同じ週末、J1は28日（土よう日）・29日（日よう日）に第17節です。川崎対ガンバ大阪は、29日（日よう日）です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1840
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercices page 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　理解", 25)
e.bridge("第4版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "Choix multiple", "A", "Yoshinofuji a battu Ōnosato le jour 1",
     "初日に大の里に勝ったのはだれですか。 A. 義ノ富士　B. 美ノ海　C. 藤凌駕", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "Atami-fuji a battu Hōshōryū au jour 9",
     "9日目に豊昇龍に勝ったのはだれですか。 A. 義ノ富士　B. 熱海富士　C. 霧島", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Fujiryōga a battu Hōshōryū au jour 3",
     "3日目に豊昇龍に勝ったのはだれですか。 A. 藤凌駕　B. 大の里　C. 霧島", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "Au jour 9, quatre lutteurs sont à 8–1",
     "9日目まで、何人が8勝1敗ですか。 A. 2人　B. 3人　C. 4人", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "Le dernier jour, c'est le 22 novembre (dimanche)",
     "千秋楽はいつですか。 A. 15日（日）　B. 19日（木）　C. 22日（日）", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第4版の数字を入れてください。")
e.ex("B1", "Compléter", "8", "Ōnosato a gagné huit combats au jour 9",
     "大の里は9日目まで ___ 勝しています。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "5", "Hōshōryū a perdu cinq combats au jour 9",
     "豊昇龍は9日目まで ___ 敗しています。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "4", "Hōshōryū a offert quatre kinboshi au jour 8",
     "豊昇龍は8日目までに金星を ___ つ配りました。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "7", "Ōnosato : 7 victoires d'affilée au jour 8",
     "大の里は8日目まで ___ 連勝しました。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "8", "Tournoi de Kyushu : 8 novembre (dim.)",
     "九州場所は11月 ___ 日（日）に始まりました。", instr="Compléter", size=19, gap=6)
e.head("C　ことばと記録", 25)
e.bridge("第4版の記事から答えてください。")
e.ex("B1", "Choix multiple", "A", "金星 = un lutteur de bas rang bat un yokozuna",
     "「金星」とは何ですか。 A. 前頭が横綱に勝つ　B. 横綱が大関に勝つこと　C. 優勝", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "Plus de victoires que de défaites",
     "「勝ち越し」とは何ですか。 A. 負けが多いこと　B. 勝ちが負けより多いこと　C. 引き分け", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Le tournoi de Kyushu est au Fukuoka Kokusai Center",
     "九州場所はどこですか。 A. 福岡国際センター　B. 横浜スタジアム　C. 東京ドーム", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "Hōshōryū revient après trois tournois manqués",
     "3場所連続休場明けの横綱はだれですか。 A. 大の里　B. 豊昇龍　C. 霧島", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("文が正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "Vrai ou faux ?", "×", "Ōnosato a perdu le jour 1",
     "大の里は、初日に勝ちました。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "Ōnosato : 8 victoires d'affilée au jour 9",
     "大の里は、9日目まで8連勝しました。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "Hōshōryū a perdu cinq combats au jour 9",
     "豊昇龍は、9日目まで5敗しました。", instr="Vrai ou faux", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "Le vainqueur n'est pas encore décidé",
     "優勝は、もう決まっています。", instr="Vrai ou faux", size=19, gap=6)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-supotsu.svg")
print("P4 saved, exercises so far:", len(REG))
