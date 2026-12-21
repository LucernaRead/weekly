# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　ぶんか", "Lucerna", "レベル A2→B1　紅白と除夜の鐘　Le Kōhaku et la cloche du 31 décembre")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P3-feature")
f.title("紅白、曲目が出そろった", 37)
f.byline("Lucerna編集部　読むレベル：A2→B1")
f.para("第77回NHK紅白歌合戦の曲目は、12月18日（金よう日）に発表されました。紅組21組・白組21組の披露曲が決まりました。放送は大みそか、12月31日（木よう日）19時20分から23時45分までです。")
f.para("テーマは「こえていこう、歌とともに。」です。司会は、芦田愛菜さん、堺雅人さん、二宮和也さん、鈴木奈穂子アナウンサーです。初めて出るのは、7組です。")
f.para("初出場の曲には、「とくべチュ、して」や「結び」などがあります。若者の歌も、たくさんあります。")
f.bridge("TO-FILL：紅白の曲順と勝敗が発表されたら、ここに入れます。")
f.para("話題の企画もあります。Adoはスペシャルメドレーです。Mrs. GREEN APPLEは、2曲のメドレーです。")
f.para("石川さゆりさんは49回目の出場で、「天城越え」を歌います。")
f.para("前日の12月30日（水よう日）は、日本レコード大賞です。17時30分から22時まで、TBS系で生放送されます。大賞候補は10作品です。Mrs. GREEN APPLEは、4連覇がかかっています。")
f.bridge("TO-FILL：12月30日の放送の後に、レコード大賞の受賞作品をここに入れます。")
f.para("大みそかの夜、寺では除夜の鐘を撞きます。鐘は108回撞きます。人間の煩悩が108あると言われるからです。京都の知恩院では、22時20分ごろから撞き始めます。")
f.para("知恩院の大鐘は、1636年に作られました。高さ約3.3メートル、重さ約70トンです。僧侶17人で撞きます。試し撞きは、12月27日（日よう日）14時です。")
f.gloss("曲目 les chansons　司会 présentateurs　初出場 première participation　煩悩 les désirs terrestres　僧侶 les moines.")
f.para("1月2日（土よう日）には、皇居で新年一般参賀があります。9時30分から14時10分まで、正門から入れます。申し込みはいりません。手荷物検査があります。")
f.para("紅白、レコード大賞、除夜の鐘、一般参賀。年末年始の文化は、歌と鐘と挨拶です。家族で、静かに新しい年を迎えましょう。")
f.para("紅白は、家族で見る人も、一人で見る人もいます。好きな歌手の出る時間を、家族で確認しましょう。歌の順番は、発表を待ちましょう。")
f.para("除夜の鐘の音は、静かな夜に響きます。新しい年の始まりを、鐘の音と一緒に迎えます。")
f.head("歌とことば", 25)
f.para("M!LKの「好きすぎて滅！」は、レコード大賞の大賞候補です。紅白でも、スペシャルメドレーを歌います。年末の音楽は、2夜続きます。")
f.gloss("候補 un candidat.")
f.end_report()

ix = COLX[3]
image(p, "kiyomizu-red-house.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "京都・清水寺。大みそかの夜、寺では除夜の鐘を撞きます。",
              "写真：HAGAT hOMSZE — CC0（Wikimedia Commons）")
cal = ["28日（月）高校サッカー開幕",
       "29日（火）箱根・区間エントリー",
       "30日（水）レコード大賞",
       "31日（木）紅白・除夜の鐘",
       "1日（金）元日・初詣",
       "2日（土）箱根往路・一般参賀",
       "3日（日）箱根復路"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の文化カレンダー", 24, "sans", True, OLIVE)
yy3 += 52
for t in cal:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "あなたは？大みそかの夜、何をしますか。日本語で2文、書いて送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous, le soir du 31 décembre ? Deux phrases en japonais, envoyez-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　À vous"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("Et vous, le soir du 31 décembre ? Deux phrases en japonais, envoyez-les-nous."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 3"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　理解", 25)
e.bridge("第3版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "Choix multiple", "B", "les chansons du Kōhaku annoncées le 18 décembre",
     "紅白の曲目はいつ発表されましたか。 A. 12月10日　B. 12月18日　C. 12月31日", size=19, gap=6)
e.ex("A2", "Choix multiple", "C", "le Kōhaku le 31 décembre",
     "紅白の放送はいつですか。 A. 12月30日　B. 1月1日　C. 12月31日", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "42 groupes au Kōhaku (21 rouges et 21 blancs)",
     "紅白には、紅組と白組を合わせて何組出ますか。 A. 42組　B. 21組　C. 10組", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "les Record Taishō le 30 décembre",
     "日本レコード大賞はいつですか。 A. 12月18日　B. 12月30日　C. 1月2日", size=19, gap=6)
e.ex("A2", "Choix multiple", "C", "la cloche sonne 108 fois",
     "除夜の鐘は、何回撞きますか。 A. 77回　B. 49回　C. 108回", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "Compléter", "77", "le 77e Kōhaku",
     "今年の紅白は、第 ___ 回です。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "7", "7 premières participations au Kōhaku",
     "紅白に初めて出るのは、___ 組です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "10", "10 chansons candidates au grand prix",
     "レコード大賞の大賞候補は ___ 作品です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "天城越え", "Sayuri Ishikawa chante « Amagi-goe »",
     "石川さゆりさんは、「___」を歌います。", instr="Compléter", size=19, gap=6)
e.ex("A2", "Compléter", "108", "108 désirs terrestres",
     "人間の煩悩は ___ あると言われます。", instr="Compléter", size=19, gap=6)
e.head("C　文を作りましょう", 25)
e.bridge("言葉を並べて、正しい文を作ってください。")
e.ex("B1", "Former une phrase", "紅白の曲目は12月18日に発表されました。", "sujet + temps + verbe",
     "紅白の曲目は / 12月18日に / 発表されました → ___", instr="Former une phrase", size=19, gap=6)
e.ex("A2", "Former une phrase", "紅白は12月31日に放送されます。", "sujet + temps + verbe",
     "紅白は / 12月31日に / 放送されます → ___", instr="Former une phrase", size=19, gap=6)
e.ex("B1", "Former une phrase", "寺では除夜の鐘を撞きます。", "lieu + objet + verbe",
     "寺では / 除夜の鐘を / 撞きます → ___", instr="Former une phrase", size=19, gap=6)
e.ex("B1", "Former une phrase", "一般参賀は1月2日にあります。", "sujet + temps + verbe",
     "一般参賀は / 1月2日に / あります → ___", instr="Former une phrase", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("B1", "Associer",
            ["紅白歌合戦", "除夜の鐘", "初出場", "一般参賀"],
            ["初めて出ること",
             "皇居の新年の行事",
             "大みそかの歌の番組",
             "寺で108回撞く鐘"],
            ["c", "d", "a", "b"],
            ["紅白歌合戦＝le concours de chansons du 31 décembre c", "除夜の鐘＝la cloche sonnée 108 fois au temple d", "初出場＝une première participation a", "一般参賀＝la salutation du Nouvel An au palais b"],
            instr="Associer")
e.head("E　もう一度読もう", 25)
e.para("紅白は 12月31日の 19時20分から、レコード大賞は 12月30日です。除夜の鐘は 108回です。数字を声に出して、もう一度読みましょう。", 20.5)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-bunka.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　スポーツ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("スポーツ　体育", "Lucerna", "レベル B1　箱根と正月のスポーツ　Hakone et les sports du Nouvel An")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P4-feature")
f.title("箱根駅伝、21チームの決戦", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("第103回箱根駅伝は、1月2日（土よう日）と3日（日よう日）に行われます。往路は大手町から芦ノ湖、復路は芦ノ湖から大手町です。両日とも朝8時スタートです。")
f.para("出場は21チームです。シード10校、予選会を通った10校、関東学生連合です。12月10日に、各チーム16人、計336人のチームエントリーが発表されました。")
f.para("12月29日（火よう日）は、区間エントリーです。正選手10人と補欠6人以内を発表します。当日の朝、スタートの1時間10分前まで選手を変えられます。")
f.bridge("TO-FILL：1月3日の復路の後に、総合優勝校とシード権の結果をここに入れます。")
f.para("元日、1月1日（金よう日）9時15分には、ニューイヤー駅伝が始まります。群馬県庁前から、7区間100.0kmです。実業団の37チームが出ます。")
f.bridge("TO-FILL：1月1日のレースの後に、ニューイヤー駅伝の優勝チームをここに入れます。")
f.para("全国高校サッカー選手権は、12月28日（月よう日）に開幕します。開会式は13時、開幕戦は14時30分キックオフです。堀越対三重、国立競技場です。全48校が出ます。")
f.para("花園の全国高校ラグビーは、51チームです。12月27日に開幕し、1月1日に3回戦、1月3日に準々決勝があります。決勝は1月7日（木よう日）です。")
f.para("大学ラグビー選手権の準決勝は、1月2日（土よう日）、国立競技場です。早稲田大対帝京大、明治大対京都産業大です。決勝は1月10日（日よう日）です。")
f.bridge("TO-FILL：1月2日の試合の後に、大学ラグビー準決勝の結果をここに入れます。")
f.para("箱根駅伝の5区は、山を登る区間です。選手は坂道を走ります。応援する人は、テレビの前で声を出します。たすきが、次の選手へ渡ります。")
f.para("高校サッカーは、12月29日に1回戦、31日に2回戦、1月2日に3回戦があります。決勝は1月11日（月よう日・祝日）です。")
f.gloss("補欠 un remplaçant　実業団 équipe d’entreprise　開幕 l’ouverture　準々決勝 les quarts de finale　準決勝 les demi-finales.")
f.box("箱根駅伝の数字", [
    ("103 — 大会は第103回です", "serif", False, INK, 20, 1.35),
    ("21 — 出場は21チームです", "serif", False, INK, 20, 1.35),
    ("336 — エントリーは計336人です", "serif", False, INK, 20, 1.35),
    ("8 — スタートは朝8時です", "serif", False, INK, 20, 1.35),
    ("29 — 区間エントリーは12月29日です", "serif", False, INK, 20, 1.35),
])
f.end_report()

ix = COLX[3]
ys = ["37 — ニューイヤー駅伝は37チームです",
      "100.0 — 距離は7区間100.0kmです",
      "48 — 高校サッカーは全48校です",
      "51 — 花園は51チームです"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ys) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "正月スポーツの数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in ys:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ws = ["たすき — 駅伝の布の帯",
      "区間 — 駅伝の走る区切り",
      "シード権 — 次の年の出場権"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ws) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "スポーツのことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in ws:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ot = "1月2日は、箱根往路と大学ラグビー準決勝と一般参賀の日です。"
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
p.text(MX, ty + 26, "28日はサッカー開幕、1日から駅伝三日間", 26, "sans", True, OLIVE)
p.hline(MX, RIGHT, ty + 40, OLIVE, 2)
p.para(MX, ty + 78, "12月28日（月よう日）は、高校サッカー選手権の開幕戦です。堀越対三重です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 138, "1月1日（金よう日）はニューイヤー駅伝、2日と3日は箱根駅伝です。駅伝の三日間です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 198, "大学ラグビーの準決勝は、1月2日（土よう日）です。早稲田大対帝京大、明治大対京都産業大です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1840
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercices page 4"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Réponses page 8　Niveaux mélangés — cherchez le numéro"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　理解", 25)
e.bridge("第4版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "Choix multiple", "C", "Hakone les 2 et 3 janvier",
     "箱根駅伝はいつですか。 A. 12月28日　B. 1月1日　C. 1月2日と3日", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "l’aller : d’Ōtemachi au lac Ashi",
     "往路は、どこからどこへ走りますか。 A. 大手町から芦ノ湖　B. 芦ノ湖から大手町　C. 京都から大阪", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "l’ekiden du Nouvel An part à 9 h 15 le 1er janvier",
     "ニューイヤー駅伝は何時に始まりますか。 A. 8時　B. 9時15分　C. 14時30分", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "48 lycées au tournoi de football",
     "高校サッカーには、何校が出ますか。 A. 21校　B. 37校　C. 48校", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "demi-finales de rugby universitaire le 2 janvier",
     "大学ラグビーの準決勝はいつですか。 A. 1月2日　B. 1月7日　C. 1月10日", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第4版の数字を入れてください。")
e.ex("B1", "Compléter", "103", "le 103e ekiden de Hakone",
     "箱根駅伝は、第 ___ 回です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "21", "21 équipes à Hakone",
     "箱根駅伝の出場は ___ チームです。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "336", "336 inscrits au total",
     "チームエントリーは、計 ___ 人です。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "100.0", "100,0 km pour l’ekiden du Nouvel An",
     "ニューイヤー駅伝は、7区間 ___ kmです。", instr="Compléter", size=19, gap=6)
e.ex("B1", "Compléter", "51", "51 équipes de rugby lycéen à Hanazono",
     "花園の高校ラグビーは ___ チームです。", instr="Compléter", size=19, gap=6)
e.head("C　ことばと記録", 25)
e.bridge("第4版の記事から答えてください。")
e.ex("B1", "Choix multiple", "B", "le tasuki, la bande de l’ekiden",
     "「たすき」とは何ですか。 A. 駅伝の走る区切り　B. 駅伝の布の帯　C. 優勝のトロフィー", size=19, gap=6)
e.ex("B1", "Choix multiple", "C", "le droit de revenir l’année suivante",
     "「シード権」とは何ですか。 A. 区間の名前　B. 補欠の選手　C. 次の年の出場権", size=19, gap=6)
e.ex("B1", "Choix multiple", "A", "match d’ouverture : Horikoshi contre Mie",
     "高校サッカーの開幕戦は、どの試合ですか。 A. 堀越対三重　B. 早稲田大対帝京大　C. 明治大対京都産業大", size=19, gap=6)
e.ex("B1", "Choix multiple", "B", "la finale de Hanazono le 7 janvier",
     "花園の決勝はいつですか。 A. 1月3日　B. 1月7日　C. 1月10日", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("文が正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "Vrai ou faux ?", "×", "l’aller part d’Ōtemachi, pas du lac Ashi",
     "箱根駅伝の往路は、芦ノ湖から出ます。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "7 étapes pour l’ekiden du Nouvel An",
     "ニューイヤー駅伝は、7区間です。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "○", "demi-finales au stade national",
     "大学ラグビーの準決勝は、国立競技場です。", instr="Vrai ou faux ?", size=19, gap=6)
e.ex("B1", "Vrai ou faux ?", "×", "le football lycéen commence le 28 décembre",
     "高校サッカーは、1月1日に開幕します。", instr="Vrai ou faux ?", size=19, gap=6)
e.head("E　もう一度読もう", 25)
e.para("サッカーは 28日、ニューイヤー駅伝は 1日、箱根は 2日と 3日です。日付を声に出して、もう一度読みましょう。正月のスポーツは、忙しいです。", 20.5)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-supotsu.svg")
print("P4 saved, exercises so far:", len(REG))
