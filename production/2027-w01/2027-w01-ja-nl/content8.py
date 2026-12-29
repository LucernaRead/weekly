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
f.ex("B1", "Gatentekst", "A", "eerste werkdag: maandag 4 januari",
     "仕事始めは、1月4日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "B", "eerste markt: dinsdag 5 januari",
     "東京都の市場の初市は、1月5日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "A", "brandweerceremonie vaak woensdag 6 januari",
     "消防の出初式は、1月6日（___）が多いです。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "B", "nanakusa op donderdag 7 januari",
     "七草は、1月7日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "A", "geen volleybal op vrijdag 8 januari",
     "春高バレーは、1月8日（___）に試合がありません。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "B", "Yoiebisu op zaterdag 9 januari",
     "宵戎は、1月9日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "A", "Hon’ebisu op zondag 10 januari",
     "本戎は、1月10日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "B", "Dag van de Volwassenwording: maandag 11 januari",
     "成人の日は、1月11日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "het werk begint op 4 januari",
     "仕事始めはいつですか。 A. 1月4日　B. 1月7日　C. 1月11日", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Daihakai-ceremonie om 8:40",
     "大発会の式典は何時からですか。 A. 8時　B. 8時40分　C. 9時30分", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "nanakusa-gayu op de ochtend van 7 januari",
     "七草がゆはいつ食べますか。 A. 1月5日の夜　B. 1月7日の朝　C. 1月11日の朝", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "A", "Dag van de Volwassenwording op 11 januari",
     "成人の日はいつですか。 A. 1月11日　B. 1月10日　C. 1月9日", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "104 teams bij het schoolvolleybal",
     "春高バレーは何チームですか。 A. 51チーム　B. 104チーム　C. 48チーム", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "51 Hanazono-teams",
     "花園は何チームですか。 A. 104チーム　B. 48チーム　C. 51チーム", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "A", "gemeenschappelijk examen op 16–17 januari",
     "共通テストはいつですか。 A. 1月16日と17日　B. 1月10日と11日　C. 1月23日と24日", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "meerderjarigheid is 18 jaar",
     "成年年齢は何歳ですか。 A. 二十歳　B. 18歳　C. 16歳", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは高校3年生です。月よう日（4日）には、学校で勉強します。木よう日（7日）には、七草がゆを食べます。土よう日（9日）には、春高バレーの準決勝を見ます。日よう日（10日）には、決勝を見ます。", 15, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "C", "studeert maandag op school",
     "月よう日に何をする？ A. 七草がゆを食べる　B. 決勝を見る　C. 学校で勉強する", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "A", "eet donderdag nanakusa-gayu",
     "木よう日に何をする？ A. 七草がゆを食べる　B. 学校で勉強する　C. 決勝を見る", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "volleybalhalve finale op zaterdag",
     "土よう日に何をする？ A. 七草がゆを食べる　B. 春高バレーの準決勝を見る　C. 仕事を始める", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "kijkt zondag naar de finale",
     "日よう日に何をする？ A. 学校で勉強する　B. 七草がゆを食べる　C. 決勝を見る", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "私は月よう日に仕事を始めます。", "onderwerp + tijd + object + werkwoord",
     "私は / 月よう日に / 仕事を始めます → ___", instr="Bouw een zin", size=13.8, gap=0)
f.ex("A2", "Zinnen bouwen", "成人の日は1月11日です。", "onderwerp + tijd",
     "成人の日は / 1月11日です → ___", instr="Bouw een zin", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "七草がゆは1月7日の朝に食べます。", "onderwerp + tijd + werkwoord",
     "七草がゆは / 1月7日の朝に / 食べます → ___", instr="Bouw een zin", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "はたちは二十歳の読み方です。", "onderwerp + gezegde",
     "はたちは / 二十歳の読み方です → ___", instr="Bouw een zin", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Vertalen", "Maandag 4 januari is de eerste werkdag.", "zie pagina 1",
     "1月4日（月よう日）は、仕事始めです。 → ___", instr="Vertaal", size=13.8, gap=0)
f.ex("B1", "Vertalen", "Eet ’s ochtends nanakusa-gayu en wens een gezond jaar.", "zie pagina 2",
     "七草がゆを朝に食べて、一年の健康を願います。 → ___", instr="Vertaal", size=13.8, gap=0)
f.ex("B1", "Vertalen", "De Dag van de Volwassenwording is maandag 11 januari, een feestdag.", "zie pagina 3",
     "成人の日は、1月11日（月よう日・祝日）です。 → ___", instr="Vertaal", size=13.8, gap=0)
f.ex("B2", "Vertalen", "Volwassen met achttien, gevierd met twintig.", "zie pagina 6",
     "十八歳で大人、二十歳で祝う。 → ___", instr="Vertaal", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Koppelen",
            ["仕事始め", "七草がゆ", "はたち", "成年年齢"],
            ["二十歳の読み方",
             "大人として認められる年齢",
             "新年に初めて仕事をする日",
             "1月7日に食べるおかゆ"],
            ["c", "d", "a", "b"],
            ["仕事始め = eerste werkdag c", "七草がゆ = pap van 7 januari d", "はたち = hoe je twintig leest a", "成年年齢 = meerderjarigheidsleeftijd b"],
            instr="Koppel de woorden")
f.head("G　七草がゆを食べよう", 21, OLIVE, 5)
f.ex("B1", "Gatentekst", "A", "uitnodiging gebruikt tabe",
     "— 七草がゆを ___ ませんか。(A. 食べ　B. 食べて)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "B", "tabemasu neemt de stam tabe",
     "— いいですね。何日に ___ ますか。(A. 食べる　B. 食べ)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "B", "nanakusa-gayu is mild",
     "— 7日の朝です。七草がゆは、とても ___ 。(A. 辛いです　B. やさしいです)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "A", "het werk begint op 4 januari",
     "— 仕事始めは、1月 ___ 日です。(A. 4　B. 11)", size=13.8, gap=0)
f.ex("B1", "Gatentekst", "A", "graag gedaan",
     "— ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「始」です。"
          "1月4日（月よう日）は、仕事始めの日でした。"
          "朝、新しい計画をノートに書きました。"
          "7日（木よう日）には、七草がゆを食べました。"
          "週末には、二十歳のつどいの写真を見ました。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、新しいことを始める一年にしたいです。毎週、日本語で日記を書きます。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(mark_reader(f"Schrijfopdracht (geen eenduidig antwoord); voorbeeldtekst ({NCHARS} tekens) hieronder."))
f.ex("B1", "Schrijven", "(open opdracht; voorbeeldtekst hieronder)", f"voorbeeldtekst in deel H ({NCHARS} tekens)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Schrijven", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "microphone-blue.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "マイク。二十歳のつどいでは、挨拶があります。（3面）",
        "写真：Kelly Sikkema — CC0（Wikimedia Commons）")

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, seg_title("答え　Antwoorden — per pagina gegroepeerd; zoek je nummer"), 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, mark_reader("Bij elk antwoord een korte Nederlandse uitleg. ✓ markeert de voorbeeldtekst."), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(mark_reader(f"— Pagina {pg} —"), 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schrijven":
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
