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
f.ex("B1", "Texte à trous", "A", "Le kanji de l’année est annoncé le 14 décembre (lundi)",
     "今年の漢字の発表は、12月14日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "J1 : matches reportés, mercredi 16 décembre",
     "J1第16節の延期分は、12月16日（___）です。(A. 火　B. 水)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Banque du Japon : réunion le jeudi 17 décembre",
     "日銀の決定会合は、12月17日（___）に始まります。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Banque du Japon : décision le vendredi 18 décembre",
     "日銀の決定の結果は、12月18日（___）に分かります。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "La 20e journée de J1, c’est le samedi 19 décembre",
     "J1第20節は、12月19日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "M-1 et ekiden : dimanche 20 décembre",
     "M-1の決勝と高校駅伝は、12月20日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Coupe de l’Empereur : quarts, mercredi 23 décembre",
     "天皇杯の準々決勝は、12月23日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Patinage : championnats du Japon, jeudi 24 décembre",
     "全日本フィギュアは、12月24日（___）に開幕します。(A. 水　B. 木)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "VIVANT : 58 milliards de yens en 3 jours",
     "『VIVANT』の公開3日間の興収はいくらですか。 A. 58億円　B. 19億円　C. 193.6億円", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Le maximum des Géminides est vers 23 heures",
     "ふたご座流星群の極大は、何時ごろですか。 A. 18時ごろ　B. 23時ごろ　C. 7時ごろ", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Le Kōhaku commence à 19 h 20",
     "紅白の放送は、何時からですか。 A. 18時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Un billet du gros lot de fin d’année coûte 300 yens",
     "年末ジャンボは、1枚いくらですか。 A. 300円　B. 85円　C. 2160円", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "La Chine gagne son 4e titre d’affilée par équipes mixtes",
     "卓球の混合団体で、中国は何連覇ですか。 A. 2連覇　B. 4連覇　C. 3連覇", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "Le prix du M-1 : 10 millions de yens",
     "M-1の優勝賞金は、いくらですか。 A. 100万円　B. 1億円　C. 1000万円", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Après la hausse, le taux directeur est d’environ 1,5 %",
     "日銀の利上げ後の政策金利は、何％程度ですか。 A. 1.5％　B. 1.25％　C. 2.5％", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Mackenyu Maeda joue le rôle principal dans le film Mashle",
     "マッシュルの実写映画の主演は、だれですか。 A. 堺雅人　B. 前田真剣佑　C. 福田雄一", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。12月のはじめの2週間は、楽しいことが多いです。月よう日（14日）には、家族とふたご座流星群を見ます。木よう日（17日）には、日銀のニュースを見ます。土よう日（19日）には、J1の試合を見ます。日よう日（20日）には、M-1の決勝を見ます。", 15, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "C", "Lundi, regarder les Géminides en famille",
     "月よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. 家族とふたご座流星群を見る", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Jeudi, suivre les nouvelles de la Banque du Japon",
     "木よう日に何をする？ A. 日銀のニュースを見る　B. M-1の決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "B", "Samedi, regarder un match de J1",
     "土よう日に何をする？ A. 紅白を見る　B. J1の試合を見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "Dimanche, regarder la finale du M-1",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. M-1の決勝を見る", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Former une phrase", "私は月よう日にふたご座流星群を見ます。", "Sujet + temps + objet + verbe",
     "私は / 月よう日に / ふたご座流星群を見ます → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("A2", "Former une phrase", "M-1の決勝は12月20日です。", "Sujet + temps",
     "M-1の決勝は / 12月20日です → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("B1", "Former une phrase", "高校駅伝は12月20日に京都で行われます。", "Sujet + temps + lieu + verbe",
     "高校駅伝は / 12月20日に / 京都で行われます → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("B1", "Former une phrase", "日銀は12月17日と18日に会合を開きます。", "Sujet + temps + objet + verbe",
     "日銀は / 12月17日と18日に / 会合を開きます → ___", instr="Former une phrase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Traduire", "VIVANT : 58 milliards de yens en 3 jours.", "Comparer p. 1",
     "『VIVANT』は、公開3日で58億円を超えました。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "Le kanji de l’année est annoncé le 14 décembre.", "Voir page 3",
     "今年の漢字は、12月14日に発表されます。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "Le relais ekiden des lycées a lieu le 20 décembre à Kyoto.", "Comparer p. 4",
     "高校駅伝は、12月20日に京都で行われます。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B2", "Traduire", "La Banque du Japon se réunit les 17 et 18 décembre.", "Comparer p. 7",
     "日銀は、12月17日と18日に会合を開きます。 → ___", instr="Traduire", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Associer",
            ["流星群", "利上げ", "興行収入", "敗者復活"],
            ["金利を上げること",
             "映画のチケットの売り上げ",
             "たくさんの流星が流れること",
             "敗けた人がもう一度挑戦すること"],
            ["c", "a", "b", "d"],
            ["流星群 = beaucoup d’étoiles filantes c", "利上げ = augmenter les taux a", "興行収入 = les recettes du box-office b", "敗者復活 = le repêchage d"],
            instr="Associer")
f.head("G　流星群を見に行こう", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "Pour aller voir la pluie de météores, on dit « 見に行く »",
     "— 今夜、流星群を ___ に行きませんか。(A. 見　B. 見て)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "« 何時に始まりますか » se dit avec la forme en ます",
     "— いいですね。何時に ___ ますか。(A. 始まる　B. 始まり)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Pas de clair de lune dans la nuit du 14",
     "— 23時ごろが、ピークです。月明かりは ___ 。(A. あります　B. ありません)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "« 空を見上げましょう » se dit avec la forme en ます",
     "— 暗い場所で、空を ___ ましょう。(A. 見上げ　B. 見上げて)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "De rien",
     "— 楽しみです。ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「星」です。"
          "14日（月よう日）の夜、家族とふたご座流星群を見ます。"
          "60個の流星が見えるかもしれません。"
          "17日（木よう日）には、日銀のニュースを見ます。"
          "19日（土よう日）には、J1の試合を見ます。"
          "20日（日よう日）には、M-1の決勝を見ます。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、楽しいことが多い一年でした。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(f"Rédaction (pas de réponse unique) ; le texte modèle ({NCHARS} signes) est ci-dessous.")
f.ex("B1", "Rédaction", "(tâche ouverte — texte modèle ci-dessous)", f"Texte modèle dans la section H de cette page ({NCHARS} signes)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Rédaction", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- tokyo tower image (col 3 slack below the exercises) ----
ix8 = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "東京タワーとクリスマスのイルミネーション。12月は、街が光ります。",
        "写真：Syced — CC0（Wikimedia Commons、2024年）")

# ================= 答え =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "答え　Réponses — groupées par page ; cherche juste ton numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Une courte note en français avec chaque réponse　✓ = l’exercice au texte modèle", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Page {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Rédaction":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-tesuto.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
