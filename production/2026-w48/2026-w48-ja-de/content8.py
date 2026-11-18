# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Übungen und Antworten", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "Lückentext", "A", "Tag des Dankes für die Arbeit: 23. November (Montag)",
     "勤労感謝の日は、11月23日（___）です。(A. 月　B. 金)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Black Friday ist am 27. November (Freitag)",
     "ブラックフライデーは、11月27日（___）です。(A. 金　B. 月)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Ōnosato verlor an Tag 1 gegen Yoshinofuji",
     "大の里は初日、義ノ富士に（___）ました。(A. 負け　B. 勝ち)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Hōshōryū verlor an Tag 9 gegen Atami-fuji",
     "豊昇龍は9日目、熱海富士に（___）ました。(A. 負け　B. 勝ち)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Tokios Herbstlaub: Höhepunkt um Montag, 30. November",
     "東京の紅葉は、11月30日（___）ごろです。(A. 月　B. 日)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Osakas Ginkgo: Höhepunkt am 27. November (Freitag)",
     "大阪のイチョウは、11月27日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Schlagwort-Nominierungen: Do., 5. November",
     "流行語のノミネートは、11月5日（___）に発表されました。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Das Sumo-Turnier endet am 22. November (Sonntag)",
     "相撲の千秋楽は、11月22日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Auswahl", "A", "Tag, um Arbeitenden zu danken",
     "勤労感謝の日は、何の日ですか。 A. 働く人にありがとうと言う日　B. 新しい年　C. 夏祭り", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "Langes Wochenende 2026: 21.–23. November",
     "2026年の3連休は、いつからいつまでですか。 A. 21日〜23日　B. 23日〜25日　C. 27日〜29日", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "Black Friday ist am 27. November",
     "ブラックフライデーはいつですか。 A. 11月27日　B. 11月23日　C. 12月1日", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "Nach Tag 9 sind vier Ringer 8–1",
     "9日目までの星取は？ A. 4人が8勝1敗　B. 2人が8勝1敗　C. 1人が9勝0敗", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Ein ao-kippu ist ein Strafzettel für Radfahrer",
     "『青切符』は、何ですか。 A. 自転車の交通反則切符　B. 電車の切符　C. 映画の切符", size=13.8, gap=0)
f.ex("B2", "Auswahl", "A", "Prognosen weichen ab: Definitionen der besten Zeit",
     "予想が会社によってちがうのは、どうしてですか。 A. 見頃の決め方がちがうから　B. 嵐山が2つあるから　C. 測る機械が壊れたから", size=13.8, gap=0)
f.ex("B2", "Auswahl", "A", "Tokios Ginkgo ist am 29. November am schönsten",
     "東京のイチョウの見頃はいつごろですか。 A. 11月29日　B. 12月6日　C. 11月23日", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Chiikawa ist ein Hit-Manga",
     "「ちいかわ」は、何ですか。 A. 大ヒットした漫画　B. 相撲　C. お酒", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。今週の月よう日は、勤労感謝の日で学校が休みです。ユウは家族と東京へ行って、イチョウを見ます。金よう日には、友達とセールを見に行きます。日よう日には、家族と紅葉の写真を上げます。", 15, lh=1.3, split=False)
f.ex("A2", "Auswahl", "A", "Am Montag mit der Familie nach Tokio fahren",
     "月よう日に何をする？ A. 家族と東京へ　B. 学校へ　C. 図書館で読む", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Am Freitag mit Freunden zum Sale gehen",
     "金よう日に何をする？ A. セールを見る　B. 神社へ　C. 熊手を買う", size=13.8, gap=0)
f.ex("A2", "Auswahl", "C", "Am Sonntag mit der Familie Herbstlaubfotos posten",
     "日よう日に何をする？ A. 映画を見る　B. 相撲の千秋楽を見る　C. 紅葉の写真を上げる", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "Montag schulfrei: Tag des Dankes für die Arbeit",
     "月よう日は、どうして学校が休みですか。 A. 勤労感謝の日だから　B. 小雪だから　C. 日よう日だから", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Satz bilden", "私は月よう日に東京へ行きます。", "Subjekt + Zeit + Ort + Verb",
     "私は / 月よう日に / 東京へ行きます → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("A2", "Satz bilden", "勤労感謝の日は11月23日です。", "Subjekt + Zeit",
     "勤労感謝の日は / 11月23日です → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "ブラックフライデーは11月27日です。", "Subjekt + Zeit",
     "ブラックフライデーは / 11月27日です → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "大の里は9日目まで8勝1敗です。", "8–1 nach neun Tagen",
     "大の里は / 9日目まで / 8勝1敗です → ___", instr="Satz bilden", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Übersetzen", "Der Tag des Dankes für die Arbeit ist am 23. November.", "Siehe Seite 2",
     "勤労感謝の日は11月23日です。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Black Friday ist am 27. November.", "Siehe Seite 3",
     "ブラックフライデーは11月27日です。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Schlagwort-Nominierungen: 5. November.", "Siehe Seite 5",
     "流行語のノミネートは、11月5日に発表されました。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B2", "Übersetzen", "Wer das Herbstlaub sehen will, sollte sowohl die Prognosedaten als auch die aktuelle Lage prüfen.", "Siehe Seite 6",
     "紅葉を見に行く人は、予報の日付と今の様子を確かめましょう。→ ___", instr="Übersetzen", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Zuordnen",
            ["勤労感謝の日", "ブラックフライデー", "金星", "見頃"],
            ["アメリカの感謝祭の次の日の大セール",
             "紅葉がいちばん美しい時",
             "働く人にありがとうと言う日",
             "前頭の力士が横綱に勝つこと"],
            ["c", "a", "d", "b"],
            ["勤労感謝の日 = ein Tag, um Arbeitenden zu danken c", "ブラックフライデー = der große Sale nach Thanksgiving a", "金星 = ein unterer Ringer schlägt einen Yokozuna d", "見頃 = die beste Besichtigungszeit b"],
            instr="Zuordnen")
f.head("G　セールで", 21, OLIVE, 5)
f.ex("B1", "Lückentext", "A", "zum Sale gehen",
     "— ブラックフライデーですね。— はい、セールへ ___ ます。(A. 行き　B. 行か)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "einkaufen",
     "— 何を ___ か。 (A. 買います　B. 買った)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Der Sale geht bis 29. November (siehe Seite 3)",
     "— セールはいつまでですか。— 11月 ___ 日までです。(A. 29　B. 23)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Kleidung empfehlen",
     "— おすすめはありますか。— この ___ が人気です。(A. 服　B. 切符)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Gern geschehen",
     "— ありがとう。— ___ 。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の11月の3連休は、秋の楽しみが多い3連休です。"
          "金よう日は、ブラックフライデーのセールを見に行きます。"
          "土よう日は、家族と買い物に行きます。"
          "日よう日は、友達と紅葉を見に行きます。"
          "月よう日は、勤労感謝の日で学校が休みです。"
          "働く人に、ありがとう、と言います。"
          "東京のイチョウは、11月29日ごろ見頃です。"
          "11月の3連休は短いですが、楽しい3連休です。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(f"Schreibaufgabe (keine einzige richtige Antwort); der Mustertext ({NCHARS} Zeichen) steht unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe — Mustertext unten)", f"Mustertext in Abschnitt H auf dieser Seite ({NCHARS} Zeichen)",
     "『私の11月の3連休』について、150〜200字で書いてください。勤労感謝の日、ブラックフライデー、紅葉の中から一つ選んでください。", instr="Schreiben", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- arashiyama image (col 3 slack below the exercises) ----
ix8 = COLX[3]
image(p, "arashiyama7553.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "京都・嵐山の赤いカエデの葉。見頃は26日ごろからです。",
        "Foto: lumoplank — CC0 (Wikimedia Commons)")

# ================= 答え =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "答え　Antworten — nach Seiten geordnet; einfach die Nummer suchen", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Eine kurze deutsche Notiz zu jeder Antwort　✓ = die Aufgabe mit dem Mustertext", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Seite {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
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
