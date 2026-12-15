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
f.ex("B1", "克漏字單選", "B", "玻璃屋12月24日收官",
     "Het Glazen Huis sluit op donderdag ___ december. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "Top 2000 12月25日午夜0時開播",
     "De Top 2000 begint op vrijdag ___ december om 00:00 uur. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "最短的一天是12月21日週一",
     "De kortste dag is op maandag ___ december. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "Jolene 從第98名升到第10名",
     "«Jolene» steeg van plek 98 naar plek ___. (A. 1 · B. 10)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "PSV 第16輪後38分領跑",
     "PSV staat bovenaan met ___ punten. (A. 35 · B. 38)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "參議院12月15日週二表決",
     "De Eerste Kamer stemde op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "NK 滑冰12月27日週日開始",
     "Het NK schaatsen begint op zondag ___ december. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "飛鏢世錦賽1月3日結束",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "完整榜單12月14日週一公布",
     "De hele Top 2000-lijst werd bekend op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "單選", "B", "燈光節有19件燈光藝術作品",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "單選", "B", "Efteling 晚間票33歐元",
     "Het avondticket voor de Winter Efteling kost... A. 10 euro · B. 33 euro · C. 56 euro", size=13.8, gap=0)
f.ex("B1", "單選", "A", "格羅寧根6–5戰勝費耶諾德",
     "FC Groningen won van Feyenoord met... A. 6–5 · B. 5–6 · C. 6–6", size=13.8, gap=0)
f.ex("B1", "單選", "B", "飛鏢世錦賽決賽在1月3日",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "單選", "B", "第2000名是《Touch Me》",
     "Nummer 2000 van de lijst is... A. «Jolene» · B. «Touch Me» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "單選", "B", "只有F1類煙花仍可使用",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("B2", "單選", "B", "煙花禁令自8月1日起生效",
     "Het vuurwerkverbod geldt sinds... A. 1 juli · B. 1 augustus · C. 1 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 21 december is het de kortste dag: om 16:29 uur gaat de zon onder. Op donderdag 24 december kijkt zij om 23:00 uur naar de Openingsshow van de Top 2000. Op vrijdag 25 december eet zij met haar familie: zij gaan gourmetten. Haar nummer één is Bohemian Rhapsody.", 15, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Lisa 住在阿姆斯特丹",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Arnhem", size=13.8, gap=0)
f.ex("A2", "單選", "B", "她12月24日看開幕秀",
     "Wat doet Lisa op donderdag 24 december? A. Zij gaat gourmetten · B. Zij kijkt naar de Openingsshow · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "單選", "C", "她12月25日和家人一起桌邊小鍋現煎",
     "Wanneer gaat Lisa gourmetten? A. op 21 december · B. op 24 december · C. op 25 december", size=13.8, gap=0)
f.ex("B1", "單選", "B", "12月21日日落16:29",
     "Hoe laat gaat de zon onder op 21 december? A. om 08:48 uur · B. om 16:29 uur · C. om 21:50 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "造句", "Nederland luistert de kerst door.", "主詞 + 動詞 + 受詞",
     "nederland / luistert / de kerst door → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Wij gaan vrijdag gourmetten.", "主詞 + 動詞 + 時間 + 不定詞",
     "wij / gaan / vrijdag / gourmetten → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Ik kijk zondag naar het schaatsen.", "主詞 + 動詞 + 時間 + 受詞",
     "ik / kijk / zondag / naar het schaatsen → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Lisa luistert vrijdag naar de Top 2000.", "主詞 + 動詞 + 時間 + 受詞",
     "lisa / luistert / vrijdag / naar de top 2000 → ___", instr="造句", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻譯", "荷蘭人聽著廣播過聖誕。", "對照第1版文章",
     "Nederland luistert de kerst door. → ___", instr="翻譯", size=13.8, gap=0)
f.ex("B1", "翻譯", "PSV 以38分領跑。", "第4版原句",
     "PSV staat bovenaan met 38 punten. → ___", instr="翻譯", size=13.8, gap=0)
f.ex("B1", "翻譯", "De Top 2000 begint op vrijdag 25 december om middernacht.", "注意 om middernacht",
     "Top 2000 在12月25日週五午夜開始。→ ___", instr="翻譯", size=13.8, gap=0)
f.ex("B2", "翻譯", "Sterretjes mogen nog wel, maar vuurpijlen zijn verboden.", "mogen / verboden 對照",
     "仙女棒仍可施放，但火箭煙花被禁止。→ ___", instr="翻譯", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["gourmetten", "de kerststol", "het Glazen Huis", "sterretjes"],
            ["brood met vruchten en amandelspijs",
             "klein F1-vuurwerk dat vonken geeft",
             "aan tafel je eigen pannetje bakken",
             "de glazen radiostudio van Serious Request"],
            ["c", "a", "d", "b"],
            ["gourmetten=桌邊小鍋 c", "kerststol=聖誕麵包 a", "Glazen Huis=玻璃屋 d", "sterretjes=仙女棒 b"],
            instr="把詞彙和釋義配對")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "克漏字單選", "B", "玻璃屋今年在阿納姆",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "A", "三位主持人是 Barend、Wijnand 和 Nellie",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Tim en Ruud)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "Serious Request 12月24日結束",
     "— Wanneer eindigt Serious Request? (A. op 18 december · B. op 24 december)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "善款給荷蘭燒傷基金會",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "克漏字單選", "B", "每天24小時廣播",
     "— Hoe lang maken de dj's radio per dag? (A. 12 uur per dag · B. 24 uur per dag)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 21 december is de kortste dag: om half vijf is het al donker. "
          "Ik ga met vrienden naar een korte film in de bioscoop. "
          "Donderdagavond kijk ik naar de Openingsshow van de Top 2000 op NPO 1. "
          "Om middernacht hoor ik het eerste liedje: Touch Me van The Doors. "
          "Vrijdag eet ik met mijn familie: wij gaan gourmetten en er is kerststol. "
          "Mijn nummer één is Bohemian Rhapsody, maar Jolene vind ik ook mooi. "
          "Zondag kijk ik naar het schaatsen in Thialf. "
          "Wat een week vol muziek, licht en lekker eten!")
NWORDS = len(MODELO.split())
f.bridge("寫作題（無唯一答案）；範文見下。")
f.ex("B1", "寫作", "（開放式題目，範文如下）", f"範文見本版 H 區（{NWORDS} 詞）",
     "«Mijn kerstweek met radio en gourmetten» Schrijf 80–100 woorden: wat doe jij deze week, luister jij naar de Top 2000, en wat eet jij met Kerstmis?", instr="寫作", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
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
