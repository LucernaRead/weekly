# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　若者・エンタメ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("若者・エンタメ　青年", "Lucerna", "レベル B1　二十歳と受験生の1月　Janvier des vingt ans et des candidats")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P5-feature")
f.title("二十歳と受験生の1月", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("1月の若者は、忙しいです。二十歳の人は、週末のつどいの準備をします。振袖やスーツを選び、友だちと写真を撮る計画を立てます。")
f.para("高校3年生は、受験の準備です。大学入学共通テストは、1月16日（土よう日）と17日（日よう日）です。今週は、本番の前の最後の一週間です。")
f.para("共通テストの1日目は、地理歴史・公民、国語、外国語です。2日目は、理科、数学、情報です。両日とも、最初の試験は朝9時30分に始まります。")
f.para("情報の試験は、2日目の17時から18時までです。外国語は、英語のリーディングとリスニングがあります。")
f.para("受験生は、生活のリズムが大切です。朝起きる時間を、本番の日に合わせましょう。よく寝て、温かいものを食べましょう。")
f.para("スポーツの応援も、若者の話題です。春高バレーと花園と高校サッカー。友だちや先輩が出る学校を、応援する生徒がいます。")
f.para("二十歳のつどいの写真は、SNSに載せる人も多いです。友だちの顔を載せるときは、相手に聞いてからにしましょう。")
f.para("お年玉の使い道も、1月の話題です。本を買う人、貯金する人、推しのグッズを買う人。計画を立てて使いましょう。")
f.gloss("受験 examen d’entrée　本番 le jour J de l’examen　情報 informatique (matière)　応援 encouragements　貯金 épargne　使い道 usage.")
f.para("二十歳の人は、もう大人です。お酒は二十歳からです。18歳で成年になっても、お酒とたばこは二十歳からです。")
f.para("受験生も、二十歳の人も、節目の1月です。自分の計画を、カレンダーに書きましょう。")
f.para("共通テストの追試験は、1月23日（土よう日）と24日（日よう日）です。病気のときは、受験票の案内を見ましょう。")
f.para("冬は寒いです。試験の日は、温かい服と、時間の余裕を持って行きましょう。")
f.para("二十歳のつどいの日は、美容室が混みます。朝の時間に、余裕を持ちましょう。")
f.para("受験生は、過去の問題を解きます。時間を計って、本番のように練習する人もいます。")
f.para("友だちと勉強する人、一人で勉強する人。自分に合う方法を見つけましょう。")
f.head("若者のことば", 25)
f.para("「受験生」は、試験の準備をする生徒です。「本番」は、本当の試験の日のことです。「推し」は、大好きな人やもののことです。")
f.gloss("受験生 candidat à un examen.")
f.end_report()

ix = COLX[3]
words5 = ["受験生 — 試験の準備をする生徒",
          "本番 — 本当の試験の日",
          "はたち — 二十歳の読み方"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words5) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ことばメモ", 24, "sans", True, OLIVE)
yy3 += 52
for t in words5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
nums5 = ["16日 — 共通テストは1月16日と17日",
         "9時30分 — 最初の試験は朝9時30分",
         "18歳 — 成年年齢は18歳です"]
ny3 = sy3 + sh + 26
nh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums5) + 32
p.rect(ix, ny3, CW, nh, fill=BOX)
yy3 = ny3 + 16
p.text(ix + 22, yy3 + 26, "若者の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ry3 = ny3 + nh + 26
ry = ["週末 — 二十歳のつどいがあります",
      "104 — 春高バレーは104チームです",
      "51 — 花園は51チームです"]
rh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ry) + 32
p.rect(ix, ry3, CW, rh, fill=BOX)
yy3 = ry3 + 16
p.text(ix + 22, yy3 + 26, "今週の話題", 24, "sans", True, OLIVE)
yy3 += 52
for t in ry:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = ry3 + rh + 26
etvous = "あなたは？大きな試験の前、あなたは何をしますか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous, que faites-vous avant un grand examen ? Écrivez deux phrases en japonais et envoyez-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　À vous"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("Et vous, que faites-vous avant un grand examen ? Écrivez deux phrases en japonais et envoyez-les-nous."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 5"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　理解", 25)
e.bridge("第5版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "Choix multiple", "C", "Examen commun les 16 et 17 janvier",
     "大学入学共通テストはいつですか。 A. 1月10日と11日　B. 1月23日と24日　C. 1月16日と17日", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Première épreuve à 9 h 30",
     "最初の試験は何時に始まりますか。 A. 9時30分　B. 8時40分　C. 17時", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "Informatique le 2e jour, de 17 h à 18 h",
     "情報の試験はいつですか。 A. 1日目の朝　B. 2日目の17時から18時　C. 1日目の夜", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "Alcool à partir de vingt ans",
     "お酒は何歳からですか。 A. 18歳　B. 16歳　C. 二十歳", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Candidat qui prépare un examen",
     "「受験生」とは何ですか。 A. 試験の準備をする生徒　B. 二十歳の人　C. 先生", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第5版の数字を入れてください。")
e.ex("B1", "Compléter", "16", "Examen commun dès le 16 janvier",
     "共通テストは、1月 ___ 日と17日です。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "30", "Première épreuve à 9 h 30",
     "最初の試験は、朝9時 ___ 分に始まります。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "18", "Majorité à 18 ans",
     "成年年齢は ___ 歳です。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "23", "Session de rattrapage les 23 et 24 janvier",
     "追試験は、1月 ___ 日と24日です。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "104", "104 équipes au volley lycéen",
     "春高バレーは ___ チームです。", instr="À compléter", size=19, gap=6)
e.head("C　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "Vrai ou faux ?", "○", "Japonais le premier jour de l’examen commun",
     "共通テストの1日目には、国語があります。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "Informatique le deuxième jour",
     "情報の試験は、1日目にあります。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "Alcool à partir de vingt ans, pas 18",
     "お酒は、18歳から飲めます。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "51 équipes à Hanazono",
     "花園は、51チームです。", instr="Vrai ou faux ?", size=19, gap=6)
e.head("D　文を完成しましょう", 25)
e.bridge("第5版の文を完成してください。")
e.ex("B1", "Compléter", "受験生", "Élève qui prépare un examen : jukensei",
     "試験の準備をする生徒を「___」と言います。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "本番", "Jour J de l’examen : honban",
     "本当の試験の日を「___」と言います。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "推し", "Personne ou chose préférée : oshi",
     "大好きな人やものを「___」と言います。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "はたち", "Vingt ans se lit hatachi",
     "二十歳の読み方は「___」です。", instr="À compléter", size=19, gap=6)
e.head("E　もう一度読もう", 25)
e.para("共通テストは 16日と 17日、最初の試験は 9時30分です。数字を、もう一度読みましょう。", 20.5)
e.head("F　声に出そう", 25)
e.para("「がんばってください。よく寝て、温かいものを食べてください。」受験生への言葉を、声に出して練習しましょう。", 20.5)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-wakamono.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　深読み (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深読み　ふかよみ", "Lucerna", "レベル B2　十八歳で大人、二十歳で祝う　Adulte à 18 ans, célébré à 20 ans")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1400, tag="P6-feature")
f.title("十八歳で大人、二十歳で祝う", 37)
f.byline("Lucerna編集部　読むレベル：B2")
f.para("日本の成年年齢は、2022年4月1日に、20歳から18歳に下がりました。18歳で、大人として契約ができます。")
f.para("でも、成人の日の式典は、二十歳のままです。調べた10の自治体では、対象は全部、2006年4月2日から2007年4月1日までに生まれた人でした。")
f.para("18歳を対象にする自治体は、その10の中にありませんでした。式典の時期と在り方は、自治体が決めます。法律で決まっている行事ではありません。")
f.para("名前も変わりました。10の自治体の行事名に「成人式」を使う所は、ありませんでした。「はたちのつどい」や「二十歳のつどい」が8つ、「成人の日」を残す所が2つでした。")
f.para("日も違います。1月11日にする所が7つ、1月10日にする所が2つ、両方の日がある所が1つでした。成人の日は11日ですが、式典は週末に開く所もあります。")
f.para("理由の一つは、学校の区切りです。同じ学年の人が、二十歳になる年に集まります。18歳は、受験の年と重なります。")
f.para("お酒とたばこは、二十歳からです。成年年齢が下がっても、健康のための年齢は変わりませんでした。")
f.para("数字を読むときは、調べた範囲を見ましょう。この数字は、10の自治体を調べた結果です。全国全部の数字ではありません。")
f.para("仕事始めの週にも、期限があります。ふるさと納税のワンストップ特例の申請書は、1月10日必着です。")
f.para("十八歳で大人、二十歳で祝う。日本の1月は、二つの年齢が並ぶ月です。")
f.para("自治体の名前の変化は、社会の変化を表します。「成人式」から「二十歳のつどい」へ。言葉が、制度に合わせて変わりました。")
f.para("でも、祝う気持ちは変わりません。二十歳は、人生の節目です。")
f.para("受験の年と重ならないことも、大切です。18歳の1月は、共通テストの直前です。式典は、二十歳の方が集まりやすいです。")
f.para("グラフの数字は、小さい調べの結果です。大きな結論を出す前に、範囲を確認しましょう。")
f.para("年齢の制度は、国で違います。自分の国と比べてみましょう。")
f.para("二十歳のつどいの日が自治体で違うことも、同じ理由です。集まりやすい日を、それぞれの市が選びます。")
f.gloss("成年年齢 âge de la majorité　契約 contrat　対象 personnes concernées　範囲 périmètre de l’enquête　期限 date limite.")
f.end_report()

ix = COLX[3]
facts6 = ["2022 — 成年年齢が18歳になりました",
          "10 — 調べた自治体は10です",
          "7 — 式典が1月11日の所は7つです",
          "0 — 「成人式」の名前は0でした"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts6) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
words6 = ["成年 — 大人として認められること",
          "対象 — 行事の相手になる人",
          "範囲 — 調べた広さ"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words6) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "数字のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", wy3 + wh)

chy = 1440
p.text(MX, chy + 26, seg_title("グラフを読もう　Lire le graphique"), 26, "sans", True, OLIVE)
p.text(RIGHT, chy + 26, seg_title("調べた10自治体の式典の日　Dates des cérémonies dans les 10 collectivités enquêtées"), 21, "sans", True, OLIVE, anchor="end")
p.hline(MX, RIGHT, chy + 40, OLIVE, 2)
p.text(MX, chy + 78, "二十歳のつどいは、何日に開かれますか（10自治体）", 22, "serif", True, INK)
chart = [("1月11日", 7), ("1月10日", 2), ("両方の日", 1)]
byy = chy + 100
for name, val in chart:
    p.text(MX, byy + 26, name, 22, "serif", False, INK)
    p.rect(MX + 180, byy, val * 130, 28, fill=OLIVE)
    p.text(MX + 180 + val * 130 + 16, byy + 26, f"{val}自治体", 22, "sans", True, INK)
    byy += 44
p.para(MX, byy + 22, "このグラフは、10の自治体の式典の日を調べた結果です。1月11日が 7自治体、1月10日が 2自治体、両方の日がある所が 1自治体でした。全国全部の数字ではありません。", 19.5, "serif", False, GREY, RIGHT - MX, 1.4)

ey = 1900
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 6"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　理解", 25)
e.bridge("第6版の文章を読んで、正しい答えを選んでください。")
e.ex("B2", "Choix multiple", "B", "Majorité à 18 ans depuis 2022",
     "成年年齢が18歳になったのは、いつですか。 A. 2020年　B. 2022年　C. 2027年", size=19, gap=6)
e.ex("B2", "Choix multiple", "C", "10 collectivités enquêtées",
     "調べた自治体は、いくつですか。 A. 7つ　B. 2つ　C. 10", size=19, gap=6)
e.ex("B2", "Choix multiple", "A", "Cérémonie pour les jeunes de vingt ans",
     "式典の対象は、誰ですか。 A. 二十歳になる人　B. 18歳の人　C. 全員", size=19, gap=6)
e.ex("B2", "Choix multiple", "B", "Date fixée par chaque collectivité",
     "式典の日は、誰が決めますか。 A. 法律　B. 自治体　C. 学校", size=19, gap=6)
e.ex("B2", "Choix multiple", "C", "Alcool et tabac à partir de vingt ans",
     "お酒とたばこは、何歳からですか。 A. 18歳　B. 16歳　C. 二十歳", size=19, gap=6)
e.head("B　グラフ", 25)
e.bridge("10自治体のグラフを見て答えてください。")
e.ex("B2", "Compléter", "7", "7 collectivités le 11 janvier",
     "1月11日に式典をする所は ___ 自治体でした。", instr="À compléter", size=19, gap=6)
e.ex("B2", "Compléter", "2", "2 collectivités le 10 janvier",
     "1月10日に式典をする所は ___ 自治体でした。", instr="À compléter", size=19, gap=6)
e.ex("B2", "Compléter", "1", "1 collectivité les deux jours",
     "両方の日がある所は ___ 自治体でした。", instr="À compléter", size=19, gap=6)
e.ex("B2", "Compléter", "10", "10 collectivités au total",
     "調べたのは、全部で ___ 自治体です。", instr="À compléter", size=19, gap=6)
e.ex("B2", "Compléter", "8", "8 noms avec hatachi ou vingt ans",
     "「はたち」や「二十歳」の名前は ___ つでした。", instr="À compléter", size=19, gap=6)
e.ex("B2", "Compléter", "0", "Aucune ne dit encore seijin-shiki",
     "「成人式」の名前を使う所は ___ でした。", instr="À compléter", size=19, gap=6)
e.head("C　数字と事実", 25)
e.bridge("第6版の数字を入れてください。")
e.ex("B2", "Compléter", "2022", "Majorité à 18 ans depuis 2022",
     "成年年齢は、___ 年に18歳になりました。", instr="À compléter", size=19, gap=6)
e.ex("B2", "Compléter", "18", "Majorité à 18 ans",
     "成年年齢は ___ 歳です。", instr="À compléter", size=19, gap=6)
e.ex("B2", "Compléter", "10", "Furusato nōzei : au plus tard le 10 janvier",
     "申請書は、1月 ___ 日必着です。", instr="À compléter", size=19, gap=6)
e.ex("B2", "Compléter", "2006", "Nés du 2 avril 2006 au 1er avril 2007",
     "対象は、___ 年4月2日から生まれた人です。", instr="À compléter", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B2", "Vrai ou faux ?", "○", "À 18 ans, on peut signer un contrat",
     "18歳で、大人として契約ができます。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B2", "Vrai ou faux ?", "×", "Graphique : 10 collectivités, pas tout le pays",
     "グラフの数字は、全国全部の数字です。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B2", "Vrai ou faux ?", "×", "Cérémonie toujours pour les vingt ans",
     "式典の対象は、18歳になりました。", instr="Vrai ou faux ?", size=19, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-fukayomi.svg")
print("P6 saved, exercises so far:", len(REG))
