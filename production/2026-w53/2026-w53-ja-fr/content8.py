# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Exercices et réponses", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "le football lycéen commence le lundi 28 décembre",
     "高校サッカーは、12月28日（___）に開幕します。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "étapes de Hakone annoncées le mardi 29 décembre",
     "区間エントリーは、12月29日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "les Record Taishō le mercredi 30 décembre",
     "レコード大賞は、12月30日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "le Kōhaku le jeudi 31 décembre",
     "紅白歌合戦は、12月31日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "le jour de l’An, vendredi 1er janvier",
     "元日は、1月1日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "l’aller de Hakone le samedi 2 janvier",
     "箱根駅伝の往路は、1月2日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "le retour de Hakone le dimanche 3 janvier",
     "箱根駅伝の復路は、1月3日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "reprise du travail le lundi 4 janvier",
     "仕事始めは、1月4日（___）が多いです。(A. 日　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "21 équipes à Hakone",
     "箱根駅伝は何チームですか。 A. 21チーム　B. 37チーム　C. 48チーム", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "les chansons du Kōhaku annoncées le 18 décembre",
     "紅白の曲目はいつ発表されましたか。 A. 12月10日　B. 12月18日　C. 12月29日", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "le Kōhaku commence à 19 h 20",
     "紅白の放送は、何時からですか。 A. 17時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "le premier soleil à Tokyo vers 6 h 50",
     "東京の初日の出は何時ごろですか。 A. 6時50分　B. 8時　C. 9時15分", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "budget moyen des donneurs : 24 039 yens",
     "お年玉の予算は、平均いくらですか。 A. 5,000円　B. 24,039円　C. 45,000円", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "37 équipes à l’ekiden du Nouvel An",
     "ニューイヤー駅伝は何チームですか。 A. 21チーム　B. 48チーム　C. 37チーム", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "la cloche sonne 108 fois",
     "除夜の鐘は、何回撞きますか。 A. 108回　B. 77回　C. 49回", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "2027, année du Mouton",
     "2027年の干支は何ですか。 A. 午年　B. 未年　C. 申年", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。正月は、楽しいことが多いです。木よう日（31日）には、年越しそばを食べます。金よう日（1日）には、初詣に行きます。土よう日（2日）には、箱根駅伝を見ます。日よう日（3日）には、福袋を買います。", 15, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "C", "jeudi, les soba du réveillon",
     "木よう日に何をする？ A. 初詣に行く　B. 福袋を買う　C. 年越しそばを食べる", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "vendredi, le hatsumōde",
     "金よう日に何をする？ A. 初詣に行く　B. 箱根駅伝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "B", "samedi, l’ekiden de Hakone",
     "土よう日に何をする？ A. 年越しそばを食べる　B. 箱根駅伝を見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "dimanche, acheter un fukubukuro",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. 福袋を買う", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Former une phrase", "私は金よう日に初詣に行きます。", "sujet + temps + objet + verbe",
     "私は / 金よう日に / 初詣に行きます → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("A2", "Former une phrase", "箱根駅伝の往路は1月2日です。", "sujet + temps",
     "箱根駅伝の往路は / 1月2日です → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("B1", "Former une phrase", "紅白は12月31日に放送されます。", "sujet + temps + verbe",
     "紅白は / 12月31日に / 放送されます → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("B1", "Former une phrase", "駅伝はチームで走る競技です。", "sujet + objet",
     "駅伝は / チームで走る競技です → ___", instr="Former une phrase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Traduire", "L’aller de l’ekiden de Hakone a lieu le 2 janvier.", "voir page 1",
     "箱根駅伝の往路は、1月2日に行われます。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "À Tokyo, le premier soleil se lève vers 6 h 50 le 1er janvier.", "voir page 2",
     "初日の出は、東京で1月1日の朝6時50分ごろです。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "2027 est l’année du Mouton.", "voir page 5",
     "2027年は、未年です。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B2", "Traduire", "JTB a publié le 3 décembre ses prévisions de voyage de fin d’année.", "voir page 6",
     "JTBは12月3日に、年末年始の旅行の予測を発表しました。 → ___", instr="Traduire", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Associer",
            ["たすき", "初詣", "予測", "寄附"],
            ["先の見込み",
             "お金を贈ること",
             "新年に初めて神社や寺へ行くこと",
             "駅伝の布の帯"],
            ["d", "c", "a", "b"],
            ["たすき＝la bande de l’ekiden d", "初詣＝la première visite de l’année c", "予測＝une prévision a", "寄附＝un don b"],
            instr="Associer")
f.head("G　初詣に行こう", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "pour aller au hatsumōde : 「行き」",
     "— 初詣に ___ ませんか。(A. 行き　B. 行って)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "「何日に行きますか」 : forme en -masu",
     "— いいですね。何日に ___ ますか。(A. 行く　B. 行き)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "tard, ce sera bondé",
     "— 1日です。遅いと、とても ___ 。(A. 空きます　B. 混みます)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "premier soleil vers 6 h 50",
     "— 初日の出は、6時 ___ 分ごろです。(A. 50　B. 15)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "je vous en prie",
     "— ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「走」です。"
          "31日（木よう日）の夜、家族と紅白を見ました。"
          "1日（金よう日）には、初詣に行きました。"
          "2日（土よう日）には、箱根駅伝を見ました。"
          "選手がたすきをつなぐ姿に、感動しました。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、走ることが多い一年にしたいです。毎朝、少しずつ走ります。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(mark_reader(f"Rédaction (réponse libre) ; texte modèle ({NCHARS}  caractères) ci-dessous."))
f.ex("B1", "Rédaction", "(réponse libre, modèle ci-dessous)", f"texte modèle en section H ({NCHARS}  caractères)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Rédaction", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "東京タワーとイルミネーション。正月の東京も、街が光ります。",
        "写真：Syced — CC0（Wikimedia Commons、2024年）")

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, seg_title("答え　Réponses — classées par page, cherchez le numéro"), 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, mark_reader("Une courte explication par réponse　✓ = texte modèle"), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(mark_reader(f"— Page {pg} —"), 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Rédaction":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(seg_key(txt, e_["type"]), 13.3, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-tesuto.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
