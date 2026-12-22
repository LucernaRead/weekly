# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　練習與答案", "De Lucerna", "第8版　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "克漏字單選", "A", "NK 滑冰決賽 12 月 28 日週一",
     "De finales van het NK schaatsen zijn op maandag ___ december. (A. 28 · B. 31)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "跨年夜 12 月 31 日週四",
     "Oudejaarsavond is op donderdag ___ december. (A. 25 · B. 31)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "冬泳 1 月 1 日週五正午",
     "De Nieuwjaarsduik is op vrijdag ___ januari om 12:00 uur. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "誰是鼴鼠 1 月 2 日週六首播",
     "«Wie is de Mol?» begint op zaterdag ___ januari. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "飛鏢決賽 1 月 3 日週日",
     "De finale van het WK darts is op zondag ___ januari. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "學校 1 月 4 日週一開學",
     "De school begint weer op maandag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "EK 滑冰 1 月 8 日開始",
     "Het EK schaatsen begint op vrijdag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "禁令自 8 月 1 日生效",
     "Het vuurwerkverbod geldt sinds ___ augustus 2026. (A. 1 · B. 31)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "只有 F1 類煙火還可以放",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("A2", "單選", "A", "冬泳在斯海弗寧恩",
     "De Nieuwjaarsduik is in... A. Scheveningen · B. Rotterdam · C. Leeuwarden", size=13.8, gap=0)
f.ex("A2", "單選", "C", "油球上撒糖粉",
     "Op oliebollen zit... A. kaas · B. zout · C. poedersuiker", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Claudia de Breij 第四次做跨年秀",
     "Claudia de Breij doet de conference voor de... A. eerste keer · B. vierde keer · C. twaalfde keer", size=13.8, gap=0)
f.ex("B1", "單選", "B", "飛鏢決賽 1 月 3 日 21:00",
     "De finale van het WK darts is op... A. 28 december · B. 3 januari om 21:00 uur · C. 8 januari", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Top 2000 第一名 Bohemian Rhapsody",
     "Op nummer 1 van de Top 2000 staat... A. «Bohemian Rhapsody» · B. «Jolene» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "單選", "B", "參議院 2025 年 7 月 1 日通過禁令法",
     "De Eerste Kamer nam de wet aan op... A. 1 augustus 2026 · B. 1 juli 2025 · C. 31 december 2026", size=13.8, gap=0)
f.ex("B2", "單選", "C", "彩券頭獎整張 3000 萬歐元",
     "De hoofdprijs van de Oudejaarstrekking is... A. 15 miljoen euro · B. 25 miljoen euro · C. 30 miljoen euro", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Utrecht. Op donderdag 31 december koopt zij oliebollen bij de bakker en kijkt zij 's avonds naar de oudejaarsconference. Om 23:00 uur zet zij de radio aan voor het laatste uur van de Top 2000. Op vrijdag 1 januari om 12:00 uur doet zij mee aan de Nieuwjaarsduik in Scheveningen. Daarna eet zij erwtensoep.", 15, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Lisa 住在烏得勒支",
     "Waar woont Lisa? A. in Scheveningen · B. in Utrecht · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "單選", "B", "她跨年夜看喜劇秀",
     "Wat doet Lisa op oudejaarsavond? A. Zij duikt de zee in · B. Zij kijkt naar de conference · C. Zij schaatst in Thialf", size=13.8, gap=0)
f.ex("A2", "單選", "C", "她 1 月 1 日參加冬泳",
     "Wanneer doet Lisa mee aan de Nieuwjaarsduik? A. op 31 december · B. op 2 januari · C. op 1 januari", size=13.8, gap=0)
f.ex("B1", "單選", "B", "她 23:00 開廣播聽最後一小時",
     "Hoe laat zet Lisa de radio aan? A. om 20:30 uur · B. om 23:00 uur · C. om 12:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "造句", "Nederland steekt zelf geen vuurwerk af.", "主詞 + 動詞 + 受詞",
     "nederland / steekt / zelf geen vuurwerk af → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Wij eten op 31 december oliebollen.", "主詞 + 動詞 + 時間 + 受詞",
     "wij / eten / op 31 december / oliebollen → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Ik kijk zaterdag naar Wie is de Mol?", "主詞 + 動詞 + 時間 + 受詞",
     "ik / kijk / zaterdag / naar wie is de mol → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Lisa duikt op 1 januari de zee in.", "主詞 + 動詞 + 時間 + 受詞",
     "lisa / duikt / op 1 januari / de zee in → ___", instr="造句", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻譯", "今年荷蘭人不再自己放煙火。", "對照第 1 版文章",
     "Dit jaar steekt Nederland zelf geen vuurwerk af. → ___", instr="翻譯", size=13.8, gap=0)
f.ex("B1", "翻譯", "仙女棒可以，火箭煙火不行。", "第 2 版原句",
     "Sterretjes mogen, pijlen niet. → ___", instr="翻譯", size=13.8, gap=0)
f.ex("B1", "翻譯", "De Nieuwjaarsduik is op vrijdag 1 januari om 12:00 uur in Scheveningen.", "注意 om 12:00 uur",
     "冬泳在 1 月 1 日星期五正午於斯海弗寧恩舉行。→ ___", instr="翻譯", size=13.8, gap=0)
f.ex("B2", "翻譯", "De burgemeester kan een vereniging een ontheffing geven.", "kan + 不定式在句末",
     "市長可以給一個協會豁免許可。→ ___", instr="翻譯", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["de oliebol", "sterretjes", "de Nieuwjaarsduik", "de ontheffing"],
            ["klein F1-vuurwerk dat vonken geeft",
             "toestemming van de burgemeester om iets toch te mogen",
             "een ronde bol van deeg met poedersuiker",
             "op 1 januari om 12:00 uur de koude zee in"],
            ["c", "a", "d", "b"],
            ["oliebol=油球 c", "sterretjes=仙女棒 a", "Nieuwjaarsduik=冬泳 d", "ontheffing=豁免許可 b"],
            instr="把詞與釋義配對")
f.head("G　DIALOOG BIJ DE KRAAM", 21, OLIVE, 5)
f.ex("B1", "克漏字單選", "B", "油球攤 12 月 30、31 日最忙",
     "— Wanneer is het hier het drukst? (A. op 25 december · B. op 30 en 31 december)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "油球有原味與葡萄乾兩種",
     "— Welke oliebollen zijn er? (A. zonder vulling en met krenten en rozijnen · B. met kaas en met vis)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "油球上撒糖粉",
     "— Wat zit er bovenop? (A. zout · B. poedersuiker)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "下午常賣完，最好先預訂",
     "— Moet ik bestellen? (A. Ja, in de middag is alles vaak op · B. Nee, er is altijd genoeg)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "跨年夜吃油球、看秀",
     "— Wat doe jij op oudejaarsavond? (A. Ik steek pijlen af · B. Ik eet oliebollen en kijk naar de show)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Donderdag 31 december is oudejaarsavond. "
          "Overdag sta ik in de rij bij de oliebollenkraam. "
          "Ik koop tien oliebollen met poedersuiker voor mijn familie. "
          "'s Avonds kijken wij naar de oudejaarsconference op tv. "
          "Om 23:00 uur zetten wij de radio aan voor het laatste uur van de Top 2000. "
          "Wij steken alleen sterretjes aan, want pijlen mogen niet meer. "
          "Om middernacht tellen wij af: tien, negen, acht … gelukkig nieuwjaar! "
          "Op 1 januari kijk ik naar de Nieuwjaarsduik in Scheveningen. "
          "Zelf duik ik niet, maar de erwtensoep eet ik graag mee.")
NWORDS = len(MODELO.split())
f.bridge("寫作題（沒有唯一答案）；範文見下。")
f.ex("B1", "寫作", "（開放題，範文如下）", f"範文見本版 H 區（{NWORDS} 詞）",
     "«Mijn oudejaarsavond» Schrijf 80–100 woorden: wat eet jij op oudejaarsavond, kijk jij naar de conference of de Top 2000, en wat is jouw voornemen voor januari?", instr="寫作", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo ----
if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

# ================= ANTWOORDEN =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　參考答案 — 依版面分頁排列，找到題號即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每題附一句繁體中文簡析　✓ 為範文題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
