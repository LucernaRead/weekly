# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　ぶんか", "Lucerna", "レベル A2→B1　二十歳と十日戎　Les vingt ans et Tōka Ebisu")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P3-feature")
f.title("二十歳のつどい、週末に", 37)
f.byline("Lucerna編集部　読むレベル：A2→B1")
f.para("成人の日は、1月11日（月よう日・祝日）です。1月の第2月曜日と決まっています。1月9日（土よう日）から11日までは、3連休です。")
f.para("二十歳のつどいは、自治体が開きます。対象は、2006年4月2日から2007年4月1日までに生まれた人です。二十歳になる人たちです。")
f.para("成年年齢は、2022年に18歳になりました。でも、式典の対象は二十歳のままの自治体が多いです。名前は「はたちのつどい」や「二十歳のつどい」が多いです。")
f.para("式典の日は、自治体で違います。1月11日にする市も、1月10日（日よう日）にする市もあります。札幌市は10日、横浜市は11日に横浜アリーナで開きます。")
f.para("京都市は1月11日に、京都市勧業館みやこめっせで開きます。2回に分けて、各回4,000人です。振袖を着る人も、スーツの人もいます。")
f.bridge("TO-FILL：1月10日と11日の式典の後に、各地の二十歳のつどいの様子をここに入れます。")
f.para("同じ週末、関西では十日戎があります。1月9日は宵戎、10日は本戎、11日は残り福です。商売繁盛を願う祭りです。")
f.para("大阪の今宮戎神社では、福笹を求める人でにぎわいます。笹に縁起物をつけて、持ち帰ります。")
f.para("兵庫県の西宮神社では、1月10日の朝に開門神事福男選びがあります。門が開くと、参拝者が本殿まで走ります。")
f.gloss("自治体 collectivité locale　成年年齢 âge de la majorité　式典 cérémonie　振袖 kimono à manches longues　商売繁盛 prospérité des affaires　福笹 branche de bambou porte-bonheur.")
f.para("二十歳のつどいも、十日戎も、新しい一年の始まりの行事です。一つは人の節目、一つは商いの節目です。")
f.para("大みそかの紅白歌合戦の結果は、先週号の約束でした。")
f.bridge("TO-FILL：12月31日の放送の後に、紅白歌合戦の勝敗をここに入れます。")
f.para("振袖は、準備に時間がかかります。何年も前から予約する家もあります。当日は、朝早く美容室へ行きます。")
f.para("式典のあとは、友だちと集まります。中学校の友だちと、久しぶりに会う人もいます。")
f.para("十日戎の福笹は、家や店に飾ります。次の年の十日戎まで、大切にします。")
f.para("西宮神社の福男選びは、朝の行事です。上位3人（一番福〜三番福）が福男になります。寒い朝でも、たくさんの人が集まります。")
f.para("節目の行事は、家族で祝います。二十歳の人に、お祝いの言葉をかけましょう。")
f.head("節目のことば", 25)
f.para("「はたち」は、二十歳の読み方です。「節目」は、人生の区切りのことです。二十歳は、大きな節目です。")
f.gloss("節目 étape marquante de la vie.")
f.end_report()

ix = COLX[3]
image(p, "kiyomizu-red-house.jpg", ix, 200, CW, 290)
caption(p, ix, 490, CW, "京都・清水寺。京都市の式典は1月11日です。",
        "写真：HAGAT hOMSZE — CC0（Wikimedia Commons）")
cal = ["4日（月）仕事始め・大発会",
       "5日（火）初市・小寒",
       "6日（水）消防の出初式",
       "7日（木）七草・花園の決勝",
       "9日（土）宵戎・高校サッカー準決勝",
       "10日（日）本戎・春高バレー決勝",
       "11日（月・祝）成人の日・鏡開き"]
sy3 = 490 + 78
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の文化カレンダー", 24, "sans", True, OLIVE)
yy3 += 52
for t in cal:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "あなたは？あなたの国では、二十歳を祝う行事がありますか。日本語で2文、書いて送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et chez vous, fête-t-on les vingt ans ? Écrivez deux phrases en japonais et envoyez-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　À vous"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("Et chez vous, fête-t-on les vingt ans ? Écrivez deux phrases en japonais et envoyez-les-nous."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 3"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　理解", 25)
e.bridge("第3版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "Choix multiple", "B", "Jour de la majorité : 2e lundi de janvier",
     "成人の日はいつですか。 A. 1月15日　B. 1月の第2月曜日　C. 1月10日", size=19, gap=6)
e.ex("A2", "Choix multiple", "C", "En 2027, le 11 janvier",
     "今年の成人の日は何日ですか。 A. 1月9日　B. 1月10日　C. 1月11日", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Cérémonie pour les jeunes de vingt ans",
     "二十歳のつどいの対象は、誰ですか。 A. 二十歳になる人　B. 18歳の人　C. 高校生", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "Majorité à 18 ans depuis 2022",
     "成年年齢が18歳になったのは、いつですか。 A. 2020年　B. 2022年　C. 2027年", size=19, gap=6)
e.ex("A2", "Choix multiple", "C", "Tōka Ebisu : prospérité des affaires",
     "十日戎では、何を願いますか。 A. 健康　B. 合格　C. 商売繁盛", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "Compléter", "11", "Jour de la majorité le 11 janvier",
     "成人の日は、1月 ___ 日です。", instr="À compléter", size=19, gap=6)
e.ex("A2", "Compléter", "10", "Cérémonie de Sapporo le 10 janvier",
     "札幌市の式典は、1月 ___ 日です。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "4,000", "Kyoto : 4 000 personnes par session",
     "京都市の式典は、各回 ___ 人です。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "福笹", "Fukuzasa à Imamiya Ebisu",
     "今宮戎神社では、「___」を求める人でにぎわいます。", instr="À compléter", size=19, gap=6)
e.ex("A2", "Compléter", "はたち", "Vingt ans se lit hatachi",
     "二十歳の読み方は「___」です。", instr="À compléter", size=19, gap=6)
e.head("C　文を作りましょう", 25)
e.bridge("言葉を並べて、正しい文を作ってください。")
e.ex("B1", "Former une phrase", "成人の日は1月11日です。", "sujet + moment",
     "成人の日は / 1月11日です → ___", instr="Former une phrase", size=19, gap=6)
e.ex("A2", "Former une phrase", "式典は自治体が開きます。", "thème + sujet + verbe, sans objet",
     "式典は / 自治体が / 開きます → ___", instr="Former une phrase", size=19, gap=6)
e.ex("B1", "Former une phrase", "十日戎では商売繁盛を願います。", "lieu + objet + verbe",
     "十日戎では / 商売繁盛を / 願います → ___", instr="Former une phrase", size=19, gap=6)
e.ex("B1", "Former une phrase", "二十歳は大きな節目です。", "sujet + prédicat",
     "二十歳は / 大きな節目です → ___", instr="Former une phrase", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("B1", "Associer",
            ["成人の日", "二十歳のつどい", "十日戎", "福笹"],
            ["商売繁盛を願う祭り",
             "笹に縁起物をつけたもの",
             "1月の第2月曜日の祝日",
             "二十歳を祝う自治体の式典"],
            ["c", "d", "a", "b"],
            ["成人の日＝2e lundi de janvier c", "二十歳のつどい＝cérémonie des vingt ans d", "十日戎＝fête de la prospérité des affaires a", "福笹＝branche de bambou porte-bonheur b"],
            instr="Associer mot et sens")
e.head("E　もう一度読もう", 25)
e.para("成人の日は 11日、十日戎は 9日から 11日です。日付を声に出して、もう一度読みましょう。", 20.5)
e.head("F　声に出そう", 25)
e.para("「あけましておめでとうございます。二十歳、おめでとうございます。」お祝いの言葉を、声に出して練習しましょう。十日戎では、「商売繁盛」と言います。", 20.5)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-bunka.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　スポーツ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("スポーツ　体育", "Lucerna", "レベル B1　高校スポーツの決勝週　Semaine des finales lycéennes")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P4-feature")
f.title("高校スポーツ、決勝の週", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("春高バレー、第79回全日本バレーボール高等学校選手権大会は、1月4日（月よう日）に東京体育館で開幕します。決勝は1月10日（日よう日）です。")
f.para("出場は、男子52校と女子52校、合わせて104チームです。1月8日（金よう日）は試合がありません。準決勝は1月9日（土よう日）です。")
f.para("前大会の優勝は、男子が東山（京都）、女子が金蘭会（大阪）でした。今年は、どの学校が勝つでしょうか。")
f.bridge("TO-FILL：1月10日の決勝の後に、春高バレーの男女の優勝校をここに入れます。")
f.para("花園の全国高校ラグビーは、第106回です。51チームが出て、準決勝は1月5日（火よう日）、決勝は1月7日（木よう日）14時です。東大阪市花園ラグビー場です。")
f.para("桐蔭学園（神奈川）は、3連覇中です。今年は4連覇に挑みます。前回の決勝は、京都成章に36対15で勝ちました。")
f.bridge("TO-FILL：1月7日の決勝の後に、花園の優勝校をここに入れます。")
f.para("全国高校サッカー選手権は、第105回です。全48校で、準々決勝は1月4日（月よう日）、準決勝は1月9日（土よう日）です。決勝は1月11日（月よう日・祝日）14時5分、国立競技場です。")
f.para("大学ラグビーの決勝は、1月10日（日よう日）です。準決勝は1月2日でした。")
f.bridge("TO-FILL：1月10日の試合の後に、大学ラグビーの優勝校をここに入れます。")
f.para("箱根駅伝は、1月2日と3日でした。結果は、先週号の約束です。")
f.bridge("TO-FILL：1月3日の復路の後に、箱根駅伝の総合優勝校をここに入れます。")
f.para("春高バレーは、1月4日から7日まで4面で同時に試合をします。1回戦は4日と5日、2回戦は5日と6日です。")
f.para("花園は、高校ラグビーの聖地と呼ばれます。負けたら終わりのトーナメントです。")
f.para("高校サッカーの決勝は、成人の日です。二十歳のつどいと同じ日に、高校生が国立競技場で走ります。")
f.para("決勝週は、テレビでも見られます。応援する学校の試合の時間を、確認しましょう。")
f.para("選手は、3年間練習してきました。最後の試合は、家族も見に来ます。")
f.para("勝っても負けても、試合のあとの挨拶は大切です。相手の学校に、ありがとうと言いましょう。")
f.gloss("開幕 ouverture　準決勝 demi-finale　連覇 titres d’affilée　挑む viser un titre　準々決勝 quart de finale.", gap=4)
f.box("決勝週の数字", [
    ("79 — 春高バレーは第79回です", "serif", False, INK, 20, 1.35),
    ("104 — 春高バレーは104チームです", "serif", False, INK, 20, 1.35),
    ("106 — 花園は第106回です", "serif", False, INK, 20, 1.35),
    ("51 — 花園は51チームです", "serif", False, INK, 20, 1.35),
    ("48 — 高校サッカーは全48校です", "serif", False, INK, 20, 1.35),
], gap=4)
f.end_report()

ix = COLX[3]
ys = ["4日 — 春高バレー開幕、サッカー準々決勝",
      "7日 — 花園の決勝は14時です",
      "10日 — 春高バレーと大学ラグビーの決勝",
      "11日 — 高校サッカーの決勝は14時5分"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ys) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "決勝のカレンダー", 24, "sans", True, OLIVE)
yy3 += 52
for t in ys:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ws = ["決勝 — 最後の試合",
      "準決勝 — 決勝の前の試合",
      "連覇 — 続けて優勝すること"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ws) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "スポーツのことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in ws:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ot = "1月10日は、春高バレーと大学ラグビーの決勝の日です。"
oy = wy3 + wh + 26
oh = 62 + len(wrap(ot, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("※日程は、各大会の発表です。", "serif", False, 19.5, CW - 44)) * 27 + 20 + 8
p.rect(ix, oy, CW, oh, fill=BOX)
yy3 = oy + 16
p.text(ix + 22, yy3 + 26, "見どころ", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, ot, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "※日程は、各大会の発表です。", 19.5, "serif", False, GREY, CW - 44, 1.38)
print("P4 col3 ends", oy + oh)

ty = 1490
p.text(MX, ty + 26, "4日に開幕、10日に決勝が二つ", 26, "sans", True, OLIVE)
p.hline(MX, RIGHT, ty + 40, OLIVE, 2)
p.para(MX, ty + 78, "1月4日（月よう日）は、春高バレーの開幕と、高校サッカーの準々決勝の日です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 138, "1月7日（木よう日）は、花園の決勝です。桐蔭学園は4連覇に挑みます。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 198, "1月11日（月よう日・祝日）は、高校サッカーの決勝です。成人の日と同じ日です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 258, "応援する学校の試合の時間を、カレンダーに書きましょう。決勝は、テレビでも見られます。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1840
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 4"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　理解", 25)
e.bridge("第4版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "Choix multiple", "C", "Volley lycéen : ouverture le 4 janvier",
     "春高バレーはいつ開幕しますか。 A. 1月7日　B. 1月10日　C. 1月4日", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Volley lycéen au gymnase de Tokyo",
     "春高バレーは、どこでありますか。 A. 東京体育館　B. 花園ラグビー場　C. 国立競技場", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "Finale d’Hanazono le 7 janvier à 14 h",
     "花園の決勝は何時ですか。 A. 12時　B. 14時　C. 19時", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "Football lycéen : 48 écoles",
     "高校サッカーには、何校が出ますか。 A. 104校　B. 51校　C. 48校", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Finale universitaire de rugby le 10 janvier",
     "大学ラグビーの決勝はいつですか。 A. 1月10日　B. 1月7日　C. 1月11日", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第4版の数字を入れてください。")
e.ex("B1", "Compléter", "79", "79e édition du volley lycéen",
     "春高バレーは、第 ___ 回です。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "104", "104 équipes au volley lycéen",
     "春高バレーの出場は ___ チームです。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "106", "106e édition d’Hanazono",
     "花園の高校ラグビーは、第 ___ 回です。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "51", "51 équipes à Hanazono",
     "花園には ___ チームが出ます。", instr="À compléter", size=19, gap=6)
e.ex("B1", "Compléter", "52", "52 écoles de garçons au volley lycéen",
     "春高バレーは、男子 ___ 校と女子52校です。", instr="À compléter", size=19, gap=6)
e.head("C　ことばと記録", 25)
e.bridge("第4版の記事から答えてください。")
e.ex("B1", "Choix multiple", "B", "Titres remportés d’affilée",
     "「連覇」とは何ですか。 A. 最後の試合　B. 続けて優勝すること　C. 決勝の前の試合", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "Tōin Gakuen vise un 4e titre de suite",
     "桐蔭学園は、何に挑みますか。 A. 初優勝　B. 3連覇　C. 4連覇", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "Champion garçons en titre : Higashiyama",
     "前大会の春高バレー男子の優勝は、どこですか。 A. 東山　B. 金蘭会　C. 桐蔭学園", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "Finale du football lycéen le 11 janvier",
     "高校サッカーの決勝はいつですか。 A. 1月9日　B. 1月11日　C. 1月10日", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("文が正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "Vrai ou faux ?", "×", "Pas de match de volley le 8 janvier",
     "春高バレーは、1月8日にも試合があります。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "Tōin Gakuen a gagné la dernière finale 36-15",
     "桐蔭学園は、前回の決勝で36対15で勝ちました。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "Demi-finales du football lycéen le 9 janvier",
     "高校サッカーの準決勝は、1月9日です。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "Finale d’Hanazono le 7, pas le 10 janvier",
     "花園の決勝は、1月10日です。", instr="Vrai ou faux ?", size=19, gap=6)
e.head("E　もう一度読もう", 25)
e.para("春高バレーは 4日に開幕、花園の決勝は 7日、サッカーの決勝は 11日です。日付を声に出して、もう一度読みましょう。", 20.5)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-supotsu.svg")
print("P4 saved, exercises so far:", len(REG))
