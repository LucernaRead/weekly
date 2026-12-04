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
f.ex("B1", "Texte à trous", "A", "Les mots à la mode sont annoncés le 1er décembre (mardi)",
     "流行語の発表は、12月1日（___）です。(A. 火　B. 水)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "La 1re soirée du FNS, c’est le 2 décembre (mercredi)",
     "FNS歌謡祭の第1夜は、12月2日（___）です。(A. 木　B. 水)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "La demi-finale du M-1, c’est le 3 décembre (jeudi)",
     "M-1の準決勝は、12月3日（___）です。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "La 2e soirée du FNS, c’est le 9 décembre (mercredi)",
     "FNS歌謡祭の第2夜は、12月9日（___）です。(A. 木　B. 水)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "La prime est versée le 10 décembre (jeudi)",
     "ボーナスの支給日は、12月10日（___）です。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Dernier jour de la finale du GP : 12 décembre (samedi)",
     "GPファイナルの最終日は、12月12日（___）です。(A. 日　B. 土)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "19e journée : 7 matches le 13 décembre (dimanche)",
     "J1第19節の7試合は、12月13日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Le kanji de l’année est annoncé le 14 décembre (lundi)",
     "今年の漢字の発表は、12月14日（___）です。(A. 火　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "30 mots à la mode ont été nommés",
     "流行語のノミネートは何語ですか。 A. 30語　B. 10語　C. 42組", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "Mots nouveaux de Sanseido : 1er décembre, 19 h",
     "三省堂の新語の発表は、12月1日の何時ですか。 A. 午後2時　B. 夜7時　C. 朝9時", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "La prime de décembre des fonctionnaires vaut 2,375 mois",
     "公務員の12月期のボーナスは何か月分ですか。 A. 3.0か月　B. 4.70か月　C. 2.375か月", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Une carte de vœux coûte 85 yens",
     "年賀状は、1枚いくらですか。 A. 85円　B. 63円　C. 300円", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "La finale du GP a lieu à Chongqing, en Chine",
     "GPファイナルはどこですか。 A. 東京　B. 中国・重慶　C. 大阪", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "31 artistes atteignent la demi-finale du M-1",
     "M-1の準決勝に進んだのは何組ですか。 A. 42組　B. 9組　C. 31組", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "42 artistes participent au Kōhaku",
     "紅白には何組出ますか。 A. 42組　B. 41組　C. 36組", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "B", "8es de finale de la Coupe de l’Empereur : 9 décembre",
     "天皇杯の16強はいつですか。 A. 12月23日　B. 12月9日　C. 2027年1月1日", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。12月のはじめの2週間は、楽しいことが多いです。火よう日（1日）には、流行語の発表を見ました。水よう日（9日）には、FNS歌謡祭の第2夜を見ます。木よう日（10日）には、GPファイナルを見ます。日よう日（13日）には、家族と京都の紅葉を見に行きます。", 15, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "C", "Mardi : regarder l’annonce des mots à la mode",
     "火よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. 流行語の発表を見る", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "A", "Mercredi : regarder la 2e soirée du FNS",
     "水よう日に何をする？ A. FNS歌謡祭の第2夜を見る　B. M-1の準決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "Choix multiple", "B", "Jeudi : regarder la finale du GP",
     "木よう日に何をする？ A. 紅白を見る　B. GPファイナルを見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "Choix multiple", "C", "Dimanche : voir les feuilles de Kyoto en famille",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. 家族と京都の紅葉を見に行く", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Former une phrase", "私は火よう日に流行語の発表を見ます。", "Sujet + temps + objet + verbe",
     "私は / 火よう日に / 流行語の発表を見ます → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("A2", "Former une phrase", "FNS歌謡祭は12月9日です。", "Sujet + temps",
     "FNS歌謡祭は / 12月9日です → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("B1", "Former une phrase", "M-1の準決勝は12月3日です。", "Sujet + temps",
     "M-1の準決勝は / 12月3日です → ___", instr="Former une phrase", size=13.8, gap=0)
f.ex("B1", "Former une phrase", "京都の紅葉は12月14日ごろです。", "Sujet + temps",
     "京都の紅葉は / 12月14日ごろです → ___", instr="Former une phrase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Traduire", "La prime des fonctionnaires est versée le 10 décembre.", "Voir page 2",
     "公務員のボーナスは、12月10日に支給されます。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "Le FNS Kayōsai est diffusé le soir du 9 décembre.", "Voir page 3",
     "FNS歌謡祭は、12月9日の夜に放送されます。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B1", "Traduire", "Nominations des mots à la mode : 5 novembre.", "Comparer p. 1",
     "流行語のノミネートは、11月5日に発表されました。 → ___", instr="Traduire", size=13.8, gap=0)
f.ex("B2", "Traduire", "La saison de J1 finit le 6 juin 2027.", "Voir page 6",
     "Jリーグのシーズンは、2027年6月6日に終わります。→ ___", instr="Traduire", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Associer",
            ["流行語", "年賀状", "シリーズポイント", "締切"],
            ["2戦の合計点",
             "新年のあいさつのハガキ",
             "多くの人が使う新しいことば",
             "最後の日"],
            ["c", "b", "a", "d"],
            ["流行語 = un mot nouveau que beaucoup utilisent c", "年賀状 = la carte de vœux b", "シリーズポイント = le total des points de 2 compétitions a", "締切 = le dernier jour d"],
            instr="Associer")
f.head("G　歌謡祭で", 21, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "Le FNS Kayōsai a lieu un mercredi",
     "— FNS歌謡祭ですね。— はい、9日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Envie d’entendre les chansons d’Ado",
     "— だれの歌を聞きたいですか。— Adoの歌を ___ たいです。(A. 聞か　B. 聞き)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "Les illuminations du Kōdai-ji durent jusqu’au 13 décembre (voir page 3)",
     "— ライトアップはいつまでですか。— 高台寺は12月 ___ 日までです。(A. 13　B. 6)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "B", "Les feuilles d’automne de Kyoto sont belles",
     "— おすすめはありますか。— 京都の紅葉が ___ です。(A. きれいな　B. きれい)", size=13.8, gap=0)
f.ex("B1", "Texte à trous", "A", "De rien",
     "— ありがとう。— ___ 。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「楽」です。"
          "1日（火よう日）には、流行語の発表を見ました。"
          "9日（水よう日）には、FNS歌謡祭の第2夜を見ます。"
          "10日（木よう日）には、GPファイナルを見ます。"
          "12日（土よう日）には、J1の試合を見ます。"
          "13日（日よう日）には、家族と京都の紅葉を見に行きます。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、楽しいことが多い一年でした。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(f"Rédaction (pas de réponse unique) ; le texte modèle ({NCHARS} signes) est ci-dessous.")
f.ex("B1", "Rédaction", "(tâche ouverte — texte modèle ci-dessous)", f"Texte modèle dans la section H de cette page ({NCHARS} signes)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Rédaction", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- arashiyama image (col 3 slack below the exercises) ----
ix8 = COLX[3]
image(p, "arashiyama7553.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "京都・嵐山の赤いカエデの葉。見頃は12月14日ごろです。",
        "写真：lumoplank — CC0（Wikimedia Commons）")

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
