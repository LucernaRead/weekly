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
f.ex("B1", "Lückentext", "A", "Kanji des Jahres: Verkündung am 14. Dezember (Montag)",
     "今年の漢字の発表は、12月14日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Verlegte Spiele des 16. Spieltags: 16. Dezember (Mittwoch)",
     "J1第16節の延期分は、12月16日（___）です。(A. 火　B. 水)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Sitzung der Bank of Japan: Beginn 17. Dezember (Donnerstag)",
     "日銀の決定会合は、12月17日（___）に始まります。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Entscheidung der Bank of Japan: 18. Dezember (Freitag)",
     "日銀の決定の結果は、12月18日（___）に分かります。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "J1, 20. Spieltag: 19. Dezember (Samstag)",
     "J1第20節は、12月19日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "M-1-Finale und Ekiden: 20. Dezember (Sonntag)",
     "M-1の決勝と高校駅伝は、12月20日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Kaiserpokal-Viertelfinale: 23. Dezember (Mittwoch)",
     "天皇杯の準々決勝は、12月23日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Die Japanischen Meisterschaften im Eiskunstlauf beginnen am 24. Dezember (Donnerstag)",
     "全日本フィギュアは、12月24日（___）に開幕します。(A. 水　B. 木)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Auswahl", "A", "VIVANT spielte in 3 Tagen 5,8 Milliarden Yen ein",
     "『VIVANT』の公開3日間の興収はいくらですか。 A. 58億円　B. 19億円　C. 193.6億円", size=13.8, gap=0)
f.ex("B1", "Auswahl", "B", "Die Geminiden erreichen um etwa 23 Uhr ihr Maximum",
     "ふたご座流星群の極大は、何時ごろですか。 A. 18時ごろ　B. 23時ごろ　C. 7時ごろ", size=13.8, gap=0)
f.ex("B1", "Auswahl", "B", "Kōhaku beginnt um 19.20 Uhr",
     "紅白の放送は、何時からですか。 A. 18時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Ein Jahresend-Jumbo-Los kostet 300 Yen",
     "年末ジャンボは、1枚いくらですか。 A. 300円　B. 85円　C. 2160円", size=13.8, gap=0)
f.ex("B1", "Auswahl", "B", "Chinas vierter Mixed-Team-Titel in Folge",
     "卓球の混合団体で、中国は何連覇ですか。 A. 2連覇　B. 4連覇　C. 3連覇", size=13.8, gap=0)
f.ex("B1", "Auswahl", "C", "Der M-1-Preis: 10 Millionen Yen",
     "M-1の優勝賞金は、いくらですか。 A. 100万円　B. 1億円　C. 1000万円", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Der Leitzins nach der Erhöhung: ca. 1,5 %",
     "日銀の利上げ後の政策金利は、何％程度ですか。 A. 1.5％　B. 1.25％　C. 2.5％", size=13.8, gap=0)
f.ex("B1", "Auswahl", "B", "Der Realfilm zu Mashle: Mackenyu Maeda in der Hauptrolle",
     "マッシュルの実写映画の主演は、だれですか。 A. 堺雅人　B. 前田真剣佑　C. 福田雄一", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。12月のはじめの2週間は、楽しいことが多いです。月よう日（14日）には、家族とふたご座流星群を見ます。木よう日（17日）には、日銀のニュースを見ます。土よう日（19日）には、J1の試合を見ます。日よう日（20日）には、M-1の決勝を見ます。", 15, lh=1.3, split=False)
f.ex("A2", "Auswahl", "C", "Am Montag mit der Familie die Geminiden ansehen",
     "月よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. 家族とふたご座流星群を見る", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Am Donnerstag die Nachrichten der Bank of Japan verfolgen",
     "木よう日に何をする？ A. 日銀のニュースを見る　B. M-1の決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "Auswahl", "B", "Am Samstag ein J1-Spiel ansehen",
     "土よう日に何をする？ A. 紅白を見る　B. J1の試合を見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "Auswahl", "C", "Am Sonntag das M-1-Finale ansehen",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. M-1の決勝を見る", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Satz bilden", "私は月よう日にふたご座流星群を見ます。", "Subjekt + Zeit + Objekt + Verb",
     "私は / 月よう日に / ふたご座流星群を見ます → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("A2", "Satz bilden", "M-1の決勝は12月20日です。", "Subjekt + Zeit",
     "M-1の決勝は / 12月20日です → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "高校駅伝は12月20日に京都で行われます。", "Subjekt + Zeit + Ort + Verb",
     "高校駅伝は / 12月20日に / 京都で行われます → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "日銀は12月17日と18日に会合を開きます。", "Subjekt + Zeit + Objekt + Verb",
     "日銀は / 12月17日と18日に / 会合を開きます → ___", instr="Satz bilden", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Übersetzen", "VIVANT spielte in den ersten 3 Tagen über 5,8 Milliarden Yen ein.", "Siehe S. 1",
     "『VIVANT』は、公開3日で58億円を超えました。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Das Kanji des Jahres wird am 14. Dezember verkündet.", "Siehe S. 3",
     "今年の漢字は、12月14日に発表されます。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Der Oberschul-Ekiden findet am 20. Dezember in Kyōto statt.", "Siehe S. 4",
     "高校駅伝は、12月20日に京都で行われます。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B2", "Übersetzen", "Die Bank of Japan tagt am 17. und 18. Dezember.", "Siehe S. 7",
     "日銀は、12月17日と18日に会合を開きます。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Zuordnen",
            ["流星群", "利上げ", "興行収入", "敗者復活"],
            ["金利を上げること",
             "映画のチケットの売り上げ",
             "たくさんの流星が流れること",
             "敗けた人がもう一度挑戦すること"],
            ["c", "a", "b", "d"],
            ["流星群 = viele Meteore ziehen über den Himmel c", "利上げ = die Zinsen anheben a", "興行収入 = die Kinoeinnahmen b", "敗者復活 = die zweite Chance für Verlierer d"],
            instr="Zuordnen")
f.head("G　流星群を見に行こう", 21, OLIVE, 5)
f.ex("B1", "Lückentext", "A", "Mit 「見に行く」 geht man die Meteore ansehen",
     "— 今夜、流星群を ___ に行きませんか。(A. 見　B. 見て)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Die ます-Form in „Um wie viel Uhr beginnt es?“",
     "— いいですね。何時に ___ ますか。(A. 始まる　B. 始まり)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "B", "Kein Mondlicht in der Nacht des 14.",
     "— 23時ごろが、ピークです。月明かりは ___ 。(A. あります　B. ありません)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Die ます-Form in „Schauen wir zum Himmel hinauf“",
     "— 暗い場所で、空を ___ ましょう。(A. 見上げ　B. 見上げて)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Gern geschehen",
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
f.bridge(f"Schreibaufgabe (keine einzige richtige Antwort); der Mustertext ({NCHARS} Zeichen) steht unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe — Mustertext unten)", f"Mustertext in Abschnitt H auf dieser Seite ({NCHARS} Zeichen)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Schreiben", size=13.8, gap=0)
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
