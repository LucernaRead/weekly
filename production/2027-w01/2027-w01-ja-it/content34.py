# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　ぶんか", "Lucerna", "レベル A2→B1　二十歳と十日戎　Vent’anni e Tōka Ebisu")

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
f.gloss("自治体 comune　成年年齢 età della maggiore età　式典 cerimonia　振袖 kimono dalle maniche lunghe　商売繁盛 affari fiorenti　福笹 bambù portafortuna.")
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
f.gloss("節目 svolta, momento di passaggio.")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Da te si festeggiano i 20 anni? Scrivi due frasi in giapponese.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　Ora tu"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("E tu? Da te si festeggiano i 20 anni? Scrivi due frasi in giapponese."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Esercizi pagina 3"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Risposte a pagina 8　Livelli misti, cerca il numero"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　理解", 25)
e.bridge("第3版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "Scelta multipla", "B", "Giorno della maggiore età: 2° lunedì di gen.",
     "成人の日はいつですか。 A. 1月15日　B. 1月の第2月曜日　C. 1月10日", size=19, gap=6)
e.ex("A2", "Scelta multipla", "C", "2027: Giorno della maggiore età l’11 gen.",
     "今年の成人の日は何日ですか。 A. 1月9日　B. 1月10日　C. 1月11日", size=19, gap=6)
e.ex("B1", "Scelta multipla", "A", "Festa per tutti quelli che compiono 20 anni",
     "二十歳のつどいの対象は、誰ですか。 A. 二十歳になる人　B. 18歳の人　C. 高校生", size=19, gap=6)
e.ex("B1", "Scelta multipla", "B", "2022: maggiore età a 18 anni",
     "成年年齢が18歳になったのは、いつですか。 A. 2020年　B. 2022年　C. 2027年", size=19, gap=6)
e.ex("A2", "Scelta multipla", "C", "Tōka Ebisu: preghiera per gli affari",
     "十日戎では、何を願いますか。 A. 健康　B. 合格　C. 商売繁盛", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "Completare", "11", "Giorno della maggiore età l’11 gen.",
     "成人の日は、1月 ___ 日です。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "10", "Sapporo festeggia il 10 gen.",
     "札幌市の式典は、1月 ___ 日です。", instr="Completare", size=19, gap=6)
e.ex("B1", "Completare", "4.000", "Kyoto: 4.000 persone a cerimonia",
     "京都市の式典は、各回 ___ 人です。", instr="Completare", size=19, gap=6)
e.ex("B1", "Completare", "福笹", "Bambù portafortuna al santuario Imamiya-Ebisu",
     "今宮戎神社では、「___」を求める人でにぎわいます。", instr="Completare", size=19, gap=6)
e.ex("A2", "Completare", "はたち", "«Venti» si legge hatachi",
     "二十歳の読み方は「___」です。", instr="Completare", size=19, gap=6)
e.head("C　文を作りましょう", 25)
e.bridge("言葉を並べて、正しい文を作ってください。")
e.ex("B1", "Costruzione di frasi", "成人の日は1月11日です。", "Soggetto + tempo",
     "成人の日は / 1月11日です → ___", instr="Costruzione di frasi", size=19, gap=6)
e.ex("A2", "Costruzione di frasi", "式典は自治体が開きます。", "Tema + soggetto + verbo, nessun oggetto",
     "式典は / 自治体が / 開きます → ___", instr="Costruzione di frasi", size=19, gap=6)
e.ex("B1", "Costruzione di frasi", "十日戎では商売繁盛を願います。", "Luogo + oggetto + verbo",
     "十日戎では / 商売繁盛を / 願います → ___", instr="Costruzione di frasi", size=19, gap=6)
e.ex("B1", "Costruzione di frasi", "二十歳は大きな節目です。", "Soggetto + predicato",
     "二十歳は / 大きな節目です → ___", instr="Costruzione di frasi", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("B1", "Abbinare",
            ["成人の日", "二十歳のつどい", "十日戎", "福笹"],
            ["商売繁盛を願う祭り",
             "笹に縁起物をつけたもの",
             "1月の第2月曜日の祝日",
             "二十歳を祝う自治体の式典"],
            ["c", "d", "a", "b"],
            ["成人の日 = 2° lunedì di gen. c", "二十歳のつどい = festa dei ventenni d", "十日戎 = festa per gli affari a", "福笹 = bambù con portafortuna b"],
            instr="Formare le coppie")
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
p.band("スポーツ　体育", "Lucerna", "レベル B1　高校スポーツの決勝週　Settimana di finali nello sport scolastico")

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
f.gloss("開幕 inizio　準決勝 semifinale　連覇 serie di titoli　挑む osare　準々決勝 quarti.", gap=0)
f.box("決勝週の数字", [
    ("79 — 春高バレーは第79回です", "serif", False, INK, 20, 1.35),
    ("104 — 春高バレーは104チームです", "serif", False, INK, 20, 1.35),
    ("106 — 花園は第106回です", "serif", False, INK, 20, 1.35),
    ("51 — 花園は51チームです", "serif", False, INK, 20, 1.35),
    ("48 — 高校サッカーは全48校です", "serif", False, INK, 20, 1.35),
], gap=0)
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
p.text(MX, ey + 28, seg_title("練習　Esercizi pagina 4"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Risposte a pagina 8　Livelli misti, cerca il numero"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　理解", 25)
e.bridge("第4版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "Scelta multipla", "C", "Harukō comincia il 4 gen.",
     "春高バレーはいつ開幕しますか。 A. 1月7日　B. 1月10日　C. 1月4日", size=19, gap=6)
e.ex("B1", "Scelta multipla", "A", "Harukō al Tokyo Gymnasium",
     "春高バレーは、どこでありますか。 A. 東京体育館　B. 花園ラグビー場　C. 国立競技場", size=19, gap=6)
e.ex("B1", "Scelta multipla", "B", "Finale di Hanazono il 7 gen., ore 14",
     "花園の決勝は何時ですか。 A. 12時　B. 14時　C. 19時", size=19, gap=6)
e.ex("B1", "Scelta multipla", "C", "Calcio scolastico: 48 scuole",
     "高校サッカーには、何校が出ますか。 A. 104校　B. 51校　C. 48校", size=19, gap=6)
e.ex("B1", "Scelta multipla", "A", "Finale di rugby universitario il 10 gen.",
     "大学ラグビーの決勝はいつですか。 A. 1月10日　B. 1月7日　C. 1月11日", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第4版の数字を入れてください。")
e.ex("B1", "Completare", "79", "Harukō: 79ª edizione",
     "春高バレーは、第 ___ 回です。", instr="Completare", size=19, gap=6)
e.ex("B1", "Completare", "104", "Harukō: 104 squadre",
     "春高バレーの出場は ___ チームです。", instr="Completare", size=19, gap=6)
e.ex("B1", "Completare", "106", "Hanazono: 106ª edizione",
     "花園の高校ラグビーは、第 ___ 回です。", instr="Completare", size=19, gap=6)
e.ex("B1", "Completare", "51", "Hanazono: 51 squadre",
     "花園には ___ チームが出ます。", instr="Completare", size=19, gap=6)
e.ex("B1", "Completare", "52", "Harukō ragazzi: 52 scuole",
     "春高バレーは、男子 ___ 校と女子52校です。", instr="Completare", size=19, gap=6)
e.head("C　ことばと記録", 25)
e.bridge("第4版の記事から答えてください。")
e.ex("B1", "Scelta multipla", "B", "Serie di titoli = vittorie di fila",
     "「連覇」とは何ですか。 A. 最後の試合　B. 続けて優勝すること　C. 決勝の前の試合", size=19, gap=6)
e.ex("B1", "Scelta multipla", "C", "Tōin punta al 4° titolo di fila",
     "桐蔭学園は、何に挑みますか。 A. 初優勝　B. 3連覇　C. 4連覇", size=19, gap=6)
e.ex("B1", "Scelta multipla", "A", "Ultimo vincitore Harukō (ragazzi): Higashiyama",
     "前大会の春高バレー男子の優勝は、どこですか。 A. 東山　B. 金蘭会　C. 桐蔭学園", size=19, gap=6)
e.ex("B1", "Scelta multipla", "B", "Finale di calcio scolastico l’11 gen.",
     "高校サッカーの決勝はいつですか。 A. 1月9日　B. 1月11日　C. 1月10日", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("文が正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "Vero o falso", "×", "Harukō: l’8 gen. nessuna partita",
     "春高バレーは、1月8日にも試合があります。", instr="Vero o falso", size=19, gap=6)
e.ex("B1", "Vero o falso", "○", "Tōin ha vinto l’ultima finale 36:15",
     "桐蔭学園は、前回の決勝で36対15で勝ちました。", instr="Vero o falso", size=19, gap=6)
e.ex("B1", "Vero o falso", "○", "Semifinale di calcio scolastico il 9 gen.",
     "高校サッカーの準決勝は、1月9日です。", instr="Vero o falso", size=19, gap=6)
e.ex("B1", "Vero o falso", "×", "Finale di Hanazono il 7, non il 10 gen.",
     "花園の決勝は、1月10日です。", instr="Vero o falso", size=19, gap=6)
e.head("E　もう一度読もう", 25)
e.para("春高バレーは 4日に開幕、花園の決勝は 7日、サッカーの決勝は 11日です。日付を声に出して、もう一度読みましょう。", 20.5)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-supotsu.svg")
print("P4 saved, exercises so far:", len(REG))
