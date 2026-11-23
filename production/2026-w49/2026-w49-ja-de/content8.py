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
f.ex("B1", "Lückentext", "A", "Herbstlaub in Tokio ab 30. November (Mo)",
     "紅葉の見頃は、東京では11月30日（___）です。(A. 月　B. 日)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Schlagwörter am 1. Dezember (Di)",
     "流行語の発表は、12月1日（___）です。(A. 火　B. 水)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "FNS Kayōsai am 2. Dezember (Mi)",
     "FNS歌謡祭は、12月2日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "M-1-Halbfinale am 3. Dezember (Do)",
     "M-1の準決勝は、12月3日（___）です。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "J1, 18. Spieltag: 5. Dezember (Sa)",
     "J1の第18節の5日は、12月5日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Herbstlaub in Osaka um den 6. Dezember (So)",
     "大阪の紅葉は、12月6日（___）ごろです。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Das Sumo-Turnier endet am 22. November (Sonntag)",
     "相撲の千秋楽は、11月22日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Ginkgo in Tokio ab ca. 29. November (So)",
     "東京のイチョウは、11月29日（___）ごろ見頃です。(A. 日　B. 土)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Auswahl", "A", "Ōnosato: 13–2, Titel",
     "大の里は何勝何敗で優勝しましたか。 A. 13勝2敗　B. 9勝6敗　C. 11勝4敗", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "Verkündung im Tōkyō Kaikan",
     "流行語の発表はどこですか。 A. 東京會舘　B. 福岡国際センター　C. NEW PIER HALL", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "Beamtenbonus am 10. Dezember",
     "公務員のボーナスの支給日はいつですか。 A. 12月10日　B. 12月3日　C. 12月1日", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "FNS Kayōsai, 1. Nacht: 2. Dezember",
     "FNS歌謡祭の第1夜はいつですか。 A. 12月2日　B. 12月9日　C. 12月31日", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "30 Gruppen im M-1-Halbfinale",
     "M-1の準決勝に進んだのは何組ですか。 A. 30組　B. 9組　C. 42組", size=13.8, gap=0)
f.ex("B2", "Auswahl", "A", "Die J1-Saison endet am 7. Juni 2027",
     "J1のシーズンはいつ終わりますか。 A. 2027年6月7日　B. 2026年12月6日　C. 2027年1月1日", size=13.8, gap=0)
f.ex("B2", "Auswahl", "A", "Kaiserpokal-Finale am 1. Januar 2027",
     "天皇杯の決勝はいつですか。 A. 2027年1月1日　B. 2026年12月27日　C. 2026年12月9日", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "7 Debüts bei Kōhaku",
     "紅白の初出場は何組ですか。 A. 7組　B. 41組　C. 36組", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。今週は、楽しいことが多い1週間です。火よう日には、流行語の発表を見ます。水よう日には、FNS歌謡祭を見ます。木よう日には、M-1の準決勝を見ます。日よう日には、家族と大阪の紅葉を見に行きます。", 15, lh=1.3, split=False)
f.ex("A2", "Auswahl", "A", "Dienstag: Bekanntgabe der Schlagwörter",
     "火よう日に何をする？ A. 流行語の発表を見る　B. 学校へ行く　C. 映画を見る", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Mittwoch: FNS Kayōsai schauen",
     "水よう日に何をする？ A. FNS歌謡祭を見る　B. M-1の準決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "Auswahl", "A", "Donnerstag: M-1-Halbfinale",
     "木よう日に何をする？ A. M-1の準決勝を見る　B. 紅白を見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "Auswahl", "A", "Sonntag: mit der Familie nach Osaka zum Herbstlaub",
     "日よう日に何をする？ A. 家族と大阪の紅葉を見に行く　B. 東京へ行く　C. 図書館で読む", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Satz bilden", "私は火よう日に流行語の発表を見ます。", "Subjekt + Zeit + Objekt + Verb",
     "私は / 火よう日に / 流行語の発表を見ます → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("A2", "Satz bilden", "FNS歌謡祭は12月2日です。", "Subjekt + Zeit",
     "FNS歌謡祭は / 12月2日です → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "M-1の準決勝は12月3日です。", "Subjekt + Zeit",
     "M-1の準決勝は / 12月3日です → ___", instr="Satz bilden", size=13.8, gap=0)
f.ex("B1", "Satz bilden", "大阪の紅葉は12月6日ごろです。", "Subjekt + Zeit",
     "大阪の紅葉は / 12月6日ごろです → ___", instr="Satz bilden", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Übersetzen", "Der Bonus für Beamte wird am 10. Dezember ausgezahlt.", "Siehe Seite 2",
     "公務員のボーナスは、12月10日に支給されます。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Das FNS Kayōsai läuft am Abend des 2. Dezember.", "Siehe Seite 3",
     "FNS歌謡祭は、12月2日の夜に放送されます。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Schlagwort-Nominierungen: 5. November.", "Vergleiche Seite 1",
     "流行語のノミネートは、11月5日に発表されました。 → ___", instr="Übersetzen", size=13.8, gap=0)
f.ex("B2", "Übersetzen", "Die J1-Saison endet am 7. Juni 2027.", "Siehe Seite 6",
     "J1のシーズンは、2027年6月7日に終わります。→ ___", instr="Übersetzen", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Zuordnen",
            ["連覇", "秋春制", "見頃", "支給日"],
            ["秋に始まり春に終わる制度",
             "お金をもらう日",
             "2回続けて優勝すること",
             "紅葉がいちばん美しい時"],
            ["c", "a", "d", "b"],
            ["連覇 = zwei Titel in Folge c", "秋春制 = das Herbst-Frühjahr-System a", "見頃 = die beste Zeit d", "支給日 = der Tag, an dem man Geld bekommt b"],
            instr="Zuordnen")
f.head("G　歌謡祭で", 21, OLIVE, 5)
f.ex("B1", "Lückentext", "A", "FNS Kayōsai ist mittwochs",
     "— FNS歌謡祭ですね。— はい、2日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "M!LK hören wollen",
     "— だれの歌を聞きたいですか。— M!LKの歌を ___ たいです。(A. 聞き　B. 聞か)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Lichter im Hibiya-Park bis 20. Dezember (s. S. 3)",
     "— イルミネーションはいつまでですか。— 日比谷公園は12月 ___ 日までです。(A. 20　B. 25)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Die Lichter am Tokyo Tower sind schön",
     "— おすすめはありますか。— 東京タワーのイルミネーションが ___ です。(A. きれい　B. きれいな)", size=13.8, gap=0)
f.ex("B1", "Lückentext", "A", "Gern geschehen",
     "— ありがとう。— ___ 。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の12月の楽しみは、歌とスポーツです。"
          "1日（火よう日）は、流行語の発表を見ます。"
          "2日（水よう日）は、FNS歌謡祭を見ます。"
          "3日（木よう日）は、M-1の準決勝を見ます。"
          "5日（土よう日）は、J1の試合を見ます。"
          "6日（日よう日）は、家族と紅葉を見に行きます。"
          "大阪の紅葉は、6日ごろ見頃です。"
          "12月は、楽しいことが多い月です。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(f"Schreibaufgabe (keine einzige richtige Antwort); der Mustertext ({NCHARS} Zeichen) steht unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe — Mustertext unten)", f"Mustertext in Abschnitt H auf dieser Seite ({NCHARS} Zeichen)",
     "『私の12月の楽しみ』について、150〜200字で書いてください。流行語、FNS歌謡祭、M-1、J1、紅葉の中から一つ選んでください。", instr="Schreiben", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- arashiyama image (col 3 slack below the exercises) ----
ix8 = COLX[3]
image(p, "arashiyama7553.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "京都・嵐山の赤いカエデの葉。見頃は17日ごろからです。",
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
