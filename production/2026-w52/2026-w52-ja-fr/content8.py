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
f.ex("B1", "Texte à trous", "A", "M-1 et ekiden lycéen le dimanche 20 décembre",
     "M-1の決勝と高校駅伝は、12月20日（___）です。(A. 日　B. 土)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Solstice d’hiver le mardi 22 décembre",
     "冬至は、12月22日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Coupe de l’Empereur : quarts le mercredi 23 décembre",
     "天皇杯の準々決勝は、12月23日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Patinage : ouverture le jeudi 24 décembre",
     "全日本フィギュアは、12月24日（___）に開幕します。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Noël le vendredi 25 décembre",
     "クリスマスは、12月25日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Libre des femmes le samedi 26 décembre",
     "女子のフリーは、12月26日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Libre des hommes le dimanche 27 décembre",
     "男子のフリーは、12月27日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Kōhaku le jeudi 31 décembre",
     "紅白歌合戦は、12月31日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "M-1 : 12 663 inscriptions",
     "M-1のエントリーは何組ですか。 A. 12,663組　B. 10組　C. 58組", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "« 嵐 » : 45 473 voix",
     "「嵐」は何票でしたか。 A. 17,076票　B. 45,473票　C. 11,606票", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Kōhaku dès 19 h 20",
     "紅白の放送は、何時からですか。 A. 18時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Carte de Nouvel An : 85 yens pièce",
     "年賀状は、1枚いくらですか。 A. 85円　B. 300円　C. 2160円", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Plus de 30 millions vendus, selon la presse",
     "ボンドロシールは、何枚売れましたか。 A. 300万枚　B. 3,000万枚を超えました　C. 30万枚", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "Prix du M-1 : 10 millions de yens",
     "M-1の優勝賞金は、いくらですか。 A. 100万円　B. 1億円　C. 1,000万円", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Décembre : 167 articles en hausse",
     "12月の値上げは、何品目ですか。 A. 167品目　B. 217品目　C. 195品目", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "« りくりゅう » : surnom du couple de patinage",
     "「りくりゅう」は、だれの愛称ですか。 A. 歌手の2人　B. フィギュアスケートのペアの2人　C. 漫才の2人", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。年末は、楽しいことが多いです。火よう日（22日）には、ゆず湯に入ります。木よう日（24日）には、スーパームーンを見ます。金よう日（25日）には、クリスマスケーキを食べます。日よう日（27日）には、年賀状を出します。", 15, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "C", "Mardi : bain de yuzu",
     "火よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. ゆず湯に入る", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Jeudi : super-lune",
     "木よう日に何をする？ A. スーパームーンを見る　B. M-1の決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "B", "Vendredi : gâteau de Noël",
     "金よう日に何をする？ A. 紅白を見る　B. クリスマスケーキを食べる　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "Dimanche : dernier jour pour poster les cartes",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. 年賀状を出す", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Former une phrase", "私は火よう日にゆず湯に入ります。", "Sujet + temps + ゆず湯に + verbe",
     "私は / 火よう日に / ゆず湯に入ります → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("A2", "Former une phrase", "M-1の決勝は12月20日です。", "Thème は + date + です",
     "M-1の決勝は / 12月20日です → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("B1", "Former une phrase", "全日本フィギュアは12月24日に始まります。", "Thème は + temps + verbe",
     "全日本フィギュアは / 12月24日に / 始まります → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("B1", "Former une phrase", "漫才は2人で笑わせる芸です。", "Thème は + nom + です",
     "漫才は / 2人で笑わせる芸です → ___", instr="Former une phrase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Traduire", "Le kanji de l’année est « 嵐 ».", "voir page 1",
     "今年の漢字は「嵐」です。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "Le 22 décembre, c’est le solstice d’hiver.", "voir page 2",
     "12月22日は冬至です。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "Les autocollants Bondoro sont populaires chez les jeunes.", "voir page 5",
     "ボンドロシールは、若者に人気です。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B2", "Traduire", "167 articles voient leur prix augmenter en décembre.", "voir page 6",
     "12月の値上げは、167品目です。 → ___", instr="Traduire", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Associer",
            ["敗者復活", "冬至", "値上げ", "締め切り"],
            ["値段が上がること",
             "最後の期限",
             "一年で昼がいちばん短い日",
             "敗けた人がもう一度挑戦すること"],
            ["d", "c", "a", "b"],
            ["敗者復活＝deuxième chance après une défaite d", "冬至＝jour le plus court de l’année c", "値上げ＝hausse des prix a", "締め切り＝date limite b"],
            instr="Associer")
f.head("G　年賀状を出そう", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "Aller poster : 「出しに行く」",
     "— 年賀状を ___ に行きませんか。(A. 出し　B. 出して)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "「出しますか」 : forme polie en ます",
     "— いいですね。何日までに ___ ますか。(A. 出す　B. 出し)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "En retard, pas d’arrivée le 1er janvier",
     "— 27日までです。遅いと、元日に ___ 。(A. 届きます　B. 届きません)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Carte de Nouvel An : 85 yens pièce",
     "— はがきは、1枚 ___ 円です。(A. 85　B. 300)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "De rien",
     "— ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「笑」です。"
          "20日（日よう日）の夜、家族とM-1の決勝を見ました。"
          "22日（火よう日）には、ゆず湯に入りました。"
          "24日（木よう日）には、スーパームーンを見ました。"
          "25日（金よう日）には、クリスマスケーキを食べました。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、笑うことが多い一年でした。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(mark_reader(f"Rédaction (réponse libre) ; texte modèle ({NCHARS} caractères) ci-dessous."))
f.ex("B1", "Rédaction", "(réponse libre — texte modèle ci-dessous)", f"Texte modèle en H ({NCHARS} caractères)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Rédaction", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "東京タワーとイルミネーション。クリスマスも、街が光ります。",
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
