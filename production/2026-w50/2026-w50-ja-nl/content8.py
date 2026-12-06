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
f.ex("B1", "gatentekst", "A", "Modewoorden op 1 december (di)",
     "流行語の発表は、12月1日（___）です。(A. 火　B. 水)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "FNS Kayōsai, nacht 1: 2 december (wo)",
     "FNS歌謡祭の第1夜は、12月2日（___）です。(A. 木　B. 水)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "M-1-halve finale op 3 december (do)",
     "M-1の準決勝は、12月3日（___）です。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "FNS Kayōsai, nacht 2: 9 december (wo)",
     "FNS歌謡祭の第2夜は、12月9日（___）です。(A. 木　B. 水)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "De bonus wordt betaald op 10 december (do)",
     "ボーナスの支給日は、12月10日（___）です。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "Laatste dag GP-finale: 12 december (za)",
     "GPファイナルの最終日は、12月12日（___）です。(A. 日　B. 土)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Speeldag 19: 7 wedstrijden op 13 december (zo)",
     "J1第19節の7試合は、12月13日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "De kanji van het jaar wordt bekendgemaakt op 14 december (ma)",
     "今年の漢字の発表は、12月14日（___）です。(A. 火　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "meerkeuze", "A", "Er zijn 30 modewoorden genomineerd",
     "流行語のノミネートは何語ですか。 A. 30語　B. 10語　C. 42組", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Sanseido-woorden: 1 december, 19 uur",
     "三省堂の新語の発表は、12月1日の何時ですか。 A. 午後2時　B. 夜7時　C. 朝9時", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "C", "De decemberbonus van ambtenaren is 2,375 maanden",
     "公務員の12月期のボーナスは何か月分ですか。 A. 3.0か月　B. 4.70か月　C. 2.375か月", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Eén nieuwjaarskaart kost 85 yen",
     "年賀状は、1枚いくらですか。 A. 85円　B. 63円　C. 300円", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "De GP-finale is in Chongqing, China",
     "GPファイナルはどこですか。 A. 東京　B. 中国・重慶　C. 大阪", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "C", "31 acts bereiken de halve finale van de M-1",
     "M-1の準決勝に進んだのは何組ですか。 A. 42組　B. 9組　C. 31組", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "42 acts treden op in de Kōhaku",
     "紅白には何組出ますか。 A. 42組　B. 41組　C. 36組", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "B", "Achtste finales Keizerbeker: 9 december",
     "天皇杯の16強はいつですか。 A. 12月23日　B. 12月9日　C. 2027年1月1日", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。12月のはじめの2週間は、楽しいことが多いです。火よう日（1日）には、流行語の発表を見ました。水よう日（9日）には、FNS歌謡祭の第2夜を見ます。木よう日（10日）には、GPファイナルを見ます。日よう日（13日）には、家族と京都の紅葉を見に行きます。", 15, lh=1.3, split=False)
f.ex("A2", "meerkeuze", "C", "Dinsdag: bekendmaking van de modewoorden kijken",
     "火よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. 流行語の発表を見る", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "A", "Woensdag: nacht 2 van het FNS Kayōsai kijken",
     "水よう日に何をする？ A. FNS歌謡祭の第2夜を見る　B. M-1の準決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "meerkeuze", "B", "Donderdag: de GP-finale kijken",
     "木よう日に何をする？ A. 紅白を見る　B. GPファイナルを見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "meerkeuze", "C", "Zondag: met de familie naar de bladeren in Kyoto",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. 家族と京都の紅葉を見に行く", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "zinnen bouwen", "私は火よう日に流行語の発表を見ます。", "Onderwerp + tijd + lijdend voorwerp + werkwoord",
     "私は / 火よう日に / 流行語の発表を見ます → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "zinnen bouwen", "FNS歌謡祭は12月9日です。", "onderwerp + tijd",
     "FNS歌謡祭は / 12月9日です → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "M-1の準決勝は12月3日です。", "onderwerp + tijd",
     "M-1の準決勝は / 12月3日です → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "zinnen bouwen", "京都の紅葉は12月14日ごろです。", "onderwerp + tijd",
     "京都の紅葉は / 12月14日ごろです → ___", instr="zinnen bouwen", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "vertalen", "De bonus voor ambtenaren wordt betaald op 10 december.", "Zie pagina 2",
     "公務員のボーナスは、12月10日に支給されます。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B1", "vertalen", "Het FNS Kayōsai wordt uitgezonden op de avond van 9 december.", "Zie pagina 3",
     "FNS歌謡祭は、12月9日の夜に放送されます。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B1", "vertalen", "Nominaties: 5 november.", "Vergelijk p. 1",
     "流行語のノミネートは、11月5日に発表されました。 → ___", instr="vertalen", size=13.8, gap=0)
f.ex("B2", "vertalen", "Het J1-seizoen eindigt op 6 juni 2027.", "Zie pagina 6",
     "Jリーグのシーズンは、2027年6月6日に終わります。→ ___", instr="vertalen", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "combineren",
            ["流行語", "年賀状", "シリーズポイント", "締切"],
            ["2戦の合計点",
             "新年のあいさつのハガキ",
             "多くの人が使う新しいことば",
             "最後の日"],
            ["c", "b", "a", "d"],
            ["流行語 = een nieuw woord dat veel mensen gebruiken c", "年賀状 = de nieuwjaarskaart b", "シリーズポイント = het totaal van 2 wedstrijden a", "締切 = de laatste dag d"],
            instr="combineren")
f.head("G　歌謡祭で", 21, OLIVE, 5)
f.ex("B1", "gatentekst", "A", "Het FNS Kayōsai is op woensdag",
     "— FNS歌謡祭ですね。— はい、9日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "De liedjes van Ado willen horen",
     "— だれの歌を聞きたいですか。— Adoの歌を ___ たいです。(A. 聞か　B. 聞き)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Kōdai-ji verlicht tot 13 december (pag. 3)",
     "— ライトアップはいつまでですか。— 高台寺は12月 ___ 日までです。(A. 13　B. 6)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "B", "De herfstbladeren van Kyoto zijn prachtig",
     "— おすすめはありますか。— 京都の紅葉が ___ です。(A. きれいな　B. きれい)", size=13.8, gap=0)
f.ex("B1", "gatentekst", "A", "Graag gedaan",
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
f.bridge(f"Schrijfopdracht (geen enkel juist antwoord); de modeltekst ({NCHARS} tekens) staat hieronder.")
f.ex("B1", "schrijven", "(open opgave — modeltekst hieronder)", f"Modeltekst in sectie H op deze pagina ({NCHARS} tekens)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="schrijven", size=13.8, gap=0)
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
