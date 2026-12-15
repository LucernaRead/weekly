# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Oefeningen en antwoorden", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "M-1-finale en ekiden: zondag 20 december",
     "M-1の決勝と高校駅伝は、12月20日（___）です。(A. 日　B. 土)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Winterzonnewende: dinsdag 22 december",
     "冬至は、12月22日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Kwartfinales Keizerbeker: woensdag 23 december",
     "天皇杯の準々決勝は、12月23日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Japans kampioenschap opent donderdag 24 december",
     "全日本フィギュアは、12月24日（___）に開幕します。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Kerstmis: vrijdag 25 december",
     "クリスマスは、12月25日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Vrije kür vrouwen: zaterdag 26 december",
     "女子のフリーは、12月26日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Vrije kür mannen: zondag 27 december",
     "男子のフリーは、12月27日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Kōhaku: donderdag 31 december",
     "紅白歌合戦は、12月31日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "meerkeuze", "A", "M-1: 12.663 aanmeldingen",
     "M-1のエントリーは何組ですか。 A. 12,663組　B. 10組　C. 58組", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "「嵐」: 45.473 stemmen",
     "「嵐」は何票でしたか。 A. 17,076票　B. 45,473票　C. 11,606票", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Kōhaku begint om 19.20 uur",
     "紅白の放送は、何時からですか。 A. 18時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Nieuwjaarskaart: 85 yen",
     "年賀状は、1枚いくらですか。 A. 85円　B. 300円　C. 2160円", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Bondoro: meer dan 30 miljoen verkocht",
     "ボンドロシールは、何枚売れましたか。 A. 300万枚　B. 3,000万枚を超えました　C. 30万枚", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "C", "M-1-prijzengeld voor de winnaar: 10 miljoen yen",
     "M-1の優勝賞金は、いくらですか。 A. 100万円　B. 1億円　C. 1,000万円", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "167 artikelen worden in december duurder",
     "12月の値上げは、何品目ですか。 A. 167品目　B. 217品目　C. 195品目", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Rikuryu is de bijnaam van het schaatspaar",
     "「りくりゅう」は、だれの愛称ですか。 A. 歌手の2人　B. フィギュアスケートのペアの2人　C. 漫才の2人", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。年末は、楽しいことが多いです。火よう日（22日）には、ゆず湯に入ります。木よう日（24日）には、スーパームーンを見ます。金よう日（25日）には、クリスマスケーキを食べます。日よう日（27日）には、年賀状を出します。", 15, lh=1.3, split=False)
f.ex("A2", "meerkeuze", "C", "Dinsdag: een yuzubad",
     "火よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. ゆず湯に入る", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Donderdag: de supermaan bekijken",
     "木よう日に何をする？ A. スーパームーンを見る　B. M-1の決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "B", "Vrijdag: kersttaart eten",
     "金よう日に何をする？ A. 紅白を見る　B. クリスマスケーキを食べる　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "C", "Zondag: nieuwjaarskaarten posten",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. 年賀状を出す", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "zinnen bouwen", "私は火よう日にゆず湯に入ります。", "Onderwerp + tijd + lijdend voorwerp + werkwoord",
     "私は / 火よう日に / ゆず湯に入ります → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "zinnen bouwen", "M-1の決勝は12月20日です。", "Onderwerp + tijd",
     "M-1の決勝は / 12月20日です → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "全日本フィギュアは12月24日に始まります。", "Onderwerp + tijd + werkwoord",
     "全日本フィギュアは / 12月24日に / 始まります → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "漫才は2人で笑わせる芸です。", "Onderwerp + lijdend voorwerp",
     "漫才は / 2人で笑わせる芸です → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "vertalen", "De kanji van het jaar is 「嵐」.", "Zie pagina 1",
     "今年の漢字は「嵐」です。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B1", "vertalen", "22 december is de winterzonnewende.", "Zie pagina 2",
     "12月22日は冬至です。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B1", "vertalen", "Bondoro-stickers zijn populair bij jongeren.", "Zie pagina 5",
     "ボンドロシールは、若者に人気です。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B2", "vertalen", "In december worden 167 artikelen duurder.", "Zie pagina 6",
     "12月の値上げは、167品目です。 → ___", instr="vertalen", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "combineren",
            ["敗者復活", "冬至", "値上げ", "締め切り"],
            ["値段が上がること",
             "最後の期限",
             "一年で昼がいちばん短い日",
             "敗けた人がもう一度挑戦すること"],
            ["d", "c", "a", "b"],
            ["敗者復活 = verliezers proberen het opnieuw d", "冬至 = kortste dag van het jaar c", "値上げ = prijsstijgingen a", "締め切り = de uiterste datum b"],
            instr="combineren")
f.head("G　年賀状を出そう", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "Gaan posten: 出しに行く",
     "— 年賀状を ___ に行きませんか。(A. 出し　B. 出して)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Gebruik de ます-stam: 出しますか",
     "— いいですね。何日までに ___ ますか。(A. 出す　B. 出し)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Te laat gepost haalt Nieuwjaarsdag niet",
     "— 27日までです。遅いと、元日に ___ 。(A. 届きます　B. 届きません)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Nieuwjaarskaart: 85 yen",
     "— はがきは、1枚 ___ 円です。(A. 85　B. 300)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Graag gedaan",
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
f.bridge(mark_reader(f"Schrijfopdracht (geen één juist antwoord); voorbeeldtekst ({NCHARS} tekens) hieronder."))
f.ex("B1", "schrijven", "(open opdracht — voorbeeldtekst hieronder)", f"Voorbeeldtekst in deel H op deze pagina ({NCHARS} tekens)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="schrijven", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "東京タワーとイルミネーション。クリスマスも、街が光ります。",
        "写真：Syced — CC0（Wikimedia Commons、2024年）")

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, seg_title("答え　Antwoorden — per pagina gegroepeerd; zoek jouw nummer"), 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, mark_reader("Bij elke vraag een korte Nederlandse uitleg. ✓ = voorbeeldtekst."), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(mark_reader(f"— Pagina {pg} —"), 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "schrijven":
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
