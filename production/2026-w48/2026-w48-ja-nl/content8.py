# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Toets en antwoorden", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "Dag van Dank voor het Werk: 23 november (ma.)",
     "勤労感謝の日は、11月23日（___）です。(A. 月　B. 金)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Black Friday valt op 27 november (vr.)",
     "ブラックフライデーは、11月27日（___）です。(A. 金　B. 月)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Ōnosato verloor op dag 1 van Yoshinofuji",
     "大の里は初日、義ノ富士に（___）ました。(A. 負け　B. 勝ち)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Hōshōryū verloor op dag 9 van Atami-fuji",
     "豊昇龍は9日目、熱海富士に（___）ました。(A. 負け　B. 勝ち)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Bladeren in Tokio: top rond ma. 30 nov.",
     "東京の紅葉は、11月30日（___）ごろです。(A. 月　B. 日)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Ginkgo in Osaka: top op vr. 27 nov.",
     "大阪のイチョウは、11月27日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Nominaties bekend op do. 5 nov.",
     "流行語のノミネートは、11月5日（___）に発表されました。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "De sumofinale is zondag 22 november",
     "相撲の千秋楽は、11月22日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "meerkeuze", "A", "Dag om werkenden te bedanken",
     "勤労感謝の日は、何の日ですか。 A. 働く人にありがとうと言う日　B. 新しい年　C. 夏祭り", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Lang weekend 2026: 21–23 november",
     "2026年の3連休は、いつからいつまでですか。 A. 21日〜23日　B. 23日〜25日　C. 27日〜29日", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Black Friday valt op 27 november",
     "ブラックフライデーはいつですか。 A. 11月27日　B. 11月23日　C. 12月1日", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Op dag 9 staan vier worstelaars op 8–1",
     "9日目までの星取は？ A. 4人が8勝1敗　B. 2人が8勝1敗　C. 1人が9勝0敗", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Een ao-kippu is een boete voor een fietsverkeersovertreding",
     "『青切符』は、何ですか。 A. 自転車の交通反則切符　B. 電車の切符　C. 映画の切符", size=13.8, gap=0)
f.ex("B2", "meerkeuze", "A", "Voorspellingen verschillen: definitie verschilt",
     "予想が会社によってちがうのは、どうしてですか。 A. 見頃の決め方がちがうから　B. 嵐山が2つあるから　C. 測る機械が壊れたから", size=13.8, gap=0)
f.ex("B2", "meerkeuze", "A", "De ginkgo in Tokio is op z'n mooist op 29 nov.",
     "東京のイチョウの見頃はいつごろですか。 A. 11月29日　B. 12月6日　C. 11月23日", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Chiikawa is een populaire manga",
     "「ちいかわ」は、何ですか。 A. 大ヒットした漫画　B. 相撲　C. お酒", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。今週の月よう日は、勤労感謝の日で学校が休みです。ユウは家族と東京へ行って、イチョウを見ます。金よう日には、友達とセールを見に行きます。日よう日には、家族と紅葉の写真を上げます。", 15, lh=1.3, split=False)
f.ex("A2", "meerkeuze", "A", "Op maandag met familie naar Tokio",
     "月よう日に何をする？ A. 家族と東京へ　B. 学校へ　C. 図書館で読む", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Op vrijdag met vrienden naar de uitverkoop",
     "金よう日に何をする？ A. セールを見る　B. 神社へ　C. 熊手を買う", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "C", "Op zondag met familie bladfoto's posten",
     "日よう日に何をする？ A. 映画を見る　B. 相撲の千秋楽を見る　C. 紅葉の写真を上げる", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "A", "Maandag geen les: Dag van Dank voor het Werk",
     "月よう日は、どうして学校が休みですか。 A. 勤労感謝の日だから　B. 小雪だから　C. 日よう日だから", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "zinnen bouwen", "私は月よう日に東京へ行きます。", "onderwerp + tijd + plaats + werkwoord",
     "私は / 月よう日に / 東京へ行きます → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "zinnen bouwen", "勤労感謝の日は11月23日です。", "onderwerp + tijd",
     "勤労感謝の日は / 11月23日です → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "ブラックフライデーは11月27日です。", "onderwerp + tijd",
     "ブラックフライデーは / 11月27日です → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "大の里は9日目まで8勝1敗です。", "8–1 na negen dagen",
     "大の里は / 9日目まで / 8勝1敗です → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "vertalen", "De Dag van Dank voor het Werk is op 23 november.", "Zie pagina 2",
     "勤労感謝の日は11月23日です。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B1", "vertalen", "Black Friday is op 27 november.", "Zie pagina 3",
     "ブラックフライデーは11月27日です。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B1", "vertalen", "Nominaties: 5 november.", "Zie pagina 5",
     "流行語のノミネートは、11月5日に発表されました。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B2", "vertalen", "Wie herfstbladeren gaat bekijken, moet voorspelde data en huidige stand controleren.", "Zie pagina 6",
     "紅葉を見に行く人は、予報の日付と今の様子を確かめましょう。→ ___", instr="vertalen", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "combineren",
            ["勤労感謝の日", "ブラックフライデー", "金星", "見頃"],
            ["アメリカの感謝祭の次の日の大セール",
             "紅葉がいちばん美しい時",
             "働く人にありがとうと言う日",
             "前頭の力士が横綱に勝つこと"],
            ["c", "a", "d", "b"],
            ["勤労感謝の日 = een dag om werkenden te bedanken c", "ブラックフライデー = de grote uitverkoop daags na Thanksgiving a", "金星 = een lager gerangschikte worstelaar verslaat een yokozuna d", "見頃 = de mooiste periode b"],
            instr="combineren")
f.head("G　セールで", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "naar de uitverkoop gaan",
     "— ブラックフライデーですね。— はい、セールへ ___ ます。(A. 行き　B. 行か)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "winkelen",
     "— 何を ___ か。 (A. 買います　B. 買った)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "De uitverkoop loopt tot 29 nov. (zie pagina 3)",
     "— セールはいつまでですか。— 11月 ___ 日までです。(A. 29　B. 23)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "kleding aanbevelen",
     "— おすすめはありますか。— この ___ が人気です。(A. 服　B. 切符)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Graag gedaan",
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
f.bridge(f"Schrijfopdracht (geen enkel juist antwoord); de modeltekst ({NCHARS} tekens) staat hieronder.")
f.ex("B1", "schrijven", "(open opgave — modeltekst hieronder)", f"Modeltekst in sectie H op deze pagina ({NCHARS} tekens)",
     "『私の11月の3連休』について、150〜200字で書いてください。勤労感謝の日、ブラックフライデー、紅葉の中から一つ選んでください。", instr="schrijven", size=13.8, gap=0)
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
p.text(MX, 1302, "答え　Antwoorden — per pagina gegroepeerd; zoek je nummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Bij elk antwoord een korte uitleg in het Nederlands　✓ = de modeltekstopgave", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "schrijven":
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
