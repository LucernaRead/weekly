# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Esercizi e risposte", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "Foglie d’autunno a Tokyo dal 30 novembre (lun)",
     "紅葉の見頃は、東京では11月30日（___）です。(A. 月　B. 日)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Parole di moda il 1º dicembre (mar)",
     "流行語の発表は、12月1日（___）です。(A. 火　B. 水)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "FNS Kayōsai il 2 dicembre (mer)",
     "FNS歌謡祭は、12月2日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Semifinale M-1 il 3 dicembre (gio)",
     "M-1の準決勝は、12月3日（___）です。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "J1, 18ª giornata: 5 dicembre (sab)",
     "J1の第18節の5日は、12月5日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Foglie d’autunno a Osaka intorno al 6 dicembre (dom)",
     "大阪の紅葉は、12月6日（___）ごろです。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "La finale del sumo è il 22 novembre (domenica)",
     "相撲の千秋楽は、11月22日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Ginkgo a Tokyo da circa il 29 novembre (dom)",
     "東京のイチョウは、11月29日（___）ごろ見頃です。(A. 日　B. 土)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "scelta multipla", "A", "Ōnosato: 13–2, titolo",
     "大の里は何勝何敗で優勝しましたか。 A. 13勝2敗　B. 9勝6敗　C. 11勝4敗", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "A", "Annuncio al Tōkyō Kaikan",
     "流行語の発表はどこですか。 A. 東京會舘　B. 福岡国際センター　C. NEW PIER HALL", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "A", "Bonus dei dipendenti pubblici il 10 dicembre",
     "公務員のボーナスの支給日はいつですか。 A. 12月10日　B. 12月3日　C. 12月1日", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "A", "FNS Kayōsai, 1ª serata: 2 dicembre",
     "FNS歌謡祭の第1夜はいつですか。 A. 12月2日　B. 12月9日　C. 12月31日", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "A", "30 gruppi nella semifinale M-1",
     "M-1の準決勝に進んだのは何組ですか。 A. 30組　B. 9組　C. 42組", size=13.8, gap=0)
f.ex("B2", "scelta multipla", "A", "La stagione della J1 finisce il 7 giugno 2027",
     "J1のシーズンはいつ終わりますか。 A. 2027年6月7日　B. 2026年12月6日　C. 2027年1月1日", size=13.8, gap=0)
f.ex("B2", "scelta multipla", "A", "Finale della Coppa dell’Imperatore il 1º gennaio 2027",
     "天皇杯の決勝はいつですか。 A. 2027年1月1日　B. 2026年12月27日　C. 2026年12月9日", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "7 debutti al Kōhaku",
     "紅白の初出場は何組ですか。 A. 7組　B. 41組　C. 36組", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。今週は、楽しいことが多い1週間です。火よう日には、流行語の発表を見ます。水よう日には、FNS歌謡祭を見ます。木よう日には、M-1の準決勝を見ます。日よう日には、家族と大阪の紅葉を見に行きます。", 15, lh=1.3, split=False)
f.ex("A2", "scelta multipla", "A", "Martedì: guardare l’annuncio delle parole di moda",
     "火よう日に何をする？ A. 流行語の発表を見る　B. 学校へ行く　C. 映画を見る", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "Mercoledì: guardare il FNS Kayōsai",
     "水よう日に何をする？ A. FNS歌謡祭を見る　B. M-1の準決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "Giovedì: guardare la semifinale M-1",
     "木よう日に何をする？ A. M-1の準決勝を見る　B. 紅白を見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "A", "Domenica: andare a Osaka in famiglia a vedere le foglie",
     "日よう日に何をする？ A. 家族と大阪の紅葉を見に行く　B. 東京へ行く　C. 図書館で読む", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "costruzione di frasi", "私は火よう日に流行語の発表を見ます。", "Soggetto + tempo + oggetto + verbo",
     "私は / 火よう日に / 流行語の発表を見ます → ___", instr="costruzione di frasi", size=13.8, gap=0)
f.ex("A2", "costruzione di frasi", "FNS歌謡祭は12月2日です。", "soggetto + tempo",
     "FNS歌謡祭は / 12月2日です → ___", instr="costruzione di frasi", size=13.8, gap=0)
f.ex("B1", "costruzione di frasi", "M-1の準決勝は12月3日です。", "soggetto + tempo",
     "M-1の準決勝は / 12月3日です → ___", instr="costruzione di frasi", size=13.8, gap=0)
f.ex("B1", "costruzione di frasi", "大阪の紅葉は12月6日ごろです。", "soggetto + tempo",
     "大阪の紅葉は / 12月6日ごろです → ___", instr="costruzione di frasi", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "traduzione", "Il bonus dei dipendenti pubblici viene pagato il 10 dicembre.", "Vedi pagina 2",
     "公務員のボーナスは、12月10日に支給されます。 → ___", instr="traduzione", size=13.8, gap=0)
f.ex("B1", "traduzione", "Il FNS Kayōsai va in onda la sera del 2 dicembre.", "Vedi pagina 3",
     "FNS歌謡祭は、12月2日の夜に放送されます。 → ___", instr="traduzione", size=13.8, gap=0)
f.ex("B1", "traduzione", "Nomination: 5 novembre.", "Confronta p. 1",
     "流行語のノミネートは、11月5日に発表されました。 → ___", instr="traduzione", size=13.8, gap=0)
f.ex("B2", "traduzione", "La stagione della J1 finisce il 7 giugno 2027.", "Vedi pagina 6",
     "J1のシーズンは、2027年6月7日に終わります。→ ___", instr="traduzione", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "abbinamento",
            ["連覇", "秋春制", "見頃", "支給日"],
            ["秋に始まり春に終わる制度",
             "お金をもらう日",
             "2回続けて優勝すること",
             "紅葉がいちばん美しい時"],
            ["c", "a", "d", "b"],
            ["連覇 = due titoli di fila c", "秋春制 = il sistema autunno-primavera a", "見頃 = il momento migliore d", "支給日 = il giorno in cui si ricevono i soldi b"],
            instr="abbinamento")
f.head("G　歌謡祭で", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "Il FNS Kayōsai è di mercoledì",
     "— FNS歌謡祭ですね。— はい、2日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Voler ascoltare gli M!LK",
     "— だれの歌を聞きたいですか。— M!LKの歌を ___ たいです。(A. 聞き　B. 聞か)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Luci al parco Hibiya fino al 20 dicembre (vedi p. 3)",
     "— イルミネーションはいつまでですか。— 日比谷公園は12月 ___ 日までです。(A. 20　B. 25)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Le luci della Tokyo Tower sono bellissime",
     "— おすすめはありますか。— 東京タワーのイルミネーションが ___ です。(A. きれい　B. きれいな)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Prego",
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
f.bridge(f"Scrittura (senza un’unica risposta giusta); il testo modello ({NCHARS} caratteri) è sotto.")
f.ex("B1", "Scrittura", "(compito aperto — testo modello sotto)", f"Testo modello nella sezione H di questa pagina ({NCHARS} caratteri)",
     "『私の12月の楽しみ』について、150〜200字で書いてください。流行語、FNS歌謡祭、M-1、J1、紅葉の中から一つ選んでください。", instr="Scrittura", size=13.8, gap=0)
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
p.text(MX, 1302, "答え　Risposte — raggruppate per pagina; trova solo il tuo numero", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Una breve nota in italiano con ogni risposta　✓ = l'esercizio con testo modello", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrittura":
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
