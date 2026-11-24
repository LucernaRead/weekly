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
f.ex("B1", "完形單選", "B", "收禮夜在 12 月",
     "Pakjesavond is op zaterdag ___ december. (A. november · B. december)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "聖誕老人新聞 18:00",
     "Het Sinterklaasjournaal is elke dag om ___ uur. (A. 12:00 · B. 18:00)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "新聖誕老人是 Gijs Naber",
     "De nieuwe Sinterklaas heet ___. (A. Gijs Naber · B. Stefan de Walle)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "投票週 11 月 30 日開始",
     "De Stemweek begint op maandag ___ november. (A. 24 · B. 30)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Pepernoot 第 47 週第 41 位",
     "Pepernoot staat op nummer ___ in week 47. (A. 41 · B. 57)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "PSV 以 29 分領跑荷甲",
     "PSV staat bovenaan met ___ punten. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "AZ–PSV 週六 20:00",
     "AZ – PSV is op zaterdag 5 december om ___ uur. (A. 16:30 · B. 20:00)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "蒂亞爾夫世界盃 12 月 4–6 日",
     "De wereldbeker in Thialf is van 4 tot ___ december. (A. 5 · B. 6)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "第二個將臨主日在 12 月 6 日",
     "De tweede zondag van de advent is op... A. 29 november · B. 6 december · C. 19 december", size=13.8, gap=0)
f.ex("A2", "單選", "B", "燈光節持續到 1 月 17 日",
     "Het Light Festival duurt tot... A. 27 december · B. 17 januari · C. 31 januari", size=13.8, gap=0)
f.ex("A2", "單選", "B", "皇家聖誕市集在海牙",
     "De Royal Christmas Fair is in... A. Amsterdam · B. Den Haag · C. Maastricht", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Stefan de Walle 演了 15 年聖誕老人",
     "Stefan de Walle speelde Sinterklaas... A. vijf jaar · B. vijftien jaar · C. zesentwintig jaar", size=13.8, gap=0)
f.ex("B1", "單選", "B", "費耶諾德 2–3 輸給 Excelsior",
     "Feyenoord verloor met 2–3 van... A. Ajax · B. Excelsior · C. AZ", size=13.8, gap=0)
f.ex("B1", "單選", "A", "前十名 12 月 7 日公布",
     "De top 10 van de Top 2000 hoor je op... A. maandag 7 december · B. zaterdag 5 december · C. maandag 14 december", size=13.8, gap=0)
f.ex("B2", "單選", "A", "三黨在下議院僅佔 66/150 席",
     "De drie partijen hebben in de Tweede Kamer... A. 66 van de 150 zetels · B. 76 van de 150 zetels · C. 150 van de 150 zetels", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Robinson 決賽在 2027 年 2 月 28 日",
     "De finale van Expeditie Robinson is op... A. 6 december · B. 25 december · C. 28 februari 2027", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Sanne woont in Amsterdam. Op maandag 30 november stemt zij voor de Top 2000: haar nummer één is Babydoll. Elke dag kijkt zij om 18:00 uur naar het Sinterklaasjournaal. Vrijdag 4 december is de laatste gewone aflevering. Zaterdag 5 december is het pakjesavond: zij geeft haar surprise met een gedicht van vier regels. Zondag 6 december is de tweede zondag van de advent. Op zondagavond kijkt zij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Sanne 住在阿姆斯特丹",
     "Waar woont Sanne? A. in Grave · B. in Amsterdam · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "單選", "B", "她 11 月 30 日為 Top 2000 投票",
     "Wat doet Sanne op maandag 30 november? A. Zij kijkt naar Robinson · B. Zij stemt voor de Top 2000 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "單選", "B", "她收禮夜送帶小詩的偽裝禮物",
     "Wat geeft Sanne op pakjesavond? A. een boek · B. een surprise met een gedicht · C. een lampion", size=13.8, gap=0)
f.ex("B1", "單選", "B", "她每天 18:00 看聖誕老人新聞",
     "Wanneer kijkt Sanne naar het Sinterklaasjournaal? A. om 12:00 uur · B. om 18:00 uur · C. om 20:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "造句", "Het Sinterklaasjournaal begint om 18:00 uur.", "主詞 + 動詞 + 時間",
     "het sinterklaasjournaal / begint / om 18:00 uur → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Wij stemmen maandag voor de Top 2000.", "主詞 + 動詞 + 時間 + 目的",
     "wij / stemmen / maandag / voor de top 2000 → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Ik maak een surprise met een gedicht.", "主詞 + 動詞 + 受詞 + 方式",
     "ik / maak / een surprise / met een gedicht → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Sanne kijkt zondagavond naar Robinson.", "主詞 + 動詞 + 時間 + 受詞",
     "sanne / kijkt / zondagavond / naar robinson → ___", instr="造句", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻譯", "聖誕老人新聞每天 18:00 播出。", "對照第 3 版文章",
     "Het Sinterklaasjournaal is elke dag om 18:00 uur te zien. → ___", instr="譯成繁體中文", size=13.8, gap=0)
f.ex("B1", "翻譯", "PSV 客場 4–1 戰勝 NEC，以 29 分領跑。", "第 4 版原句",
     "PSV won met 1–4 bij NEC en staat bovenaan met 29 punten. → ___", instr="譯成繁體中文", size=13.8, gap=0)
f.ex("B1", "翻譯", "Het Light Festival in Amsterdam duurt tot 17 januari.", "注意動詞 duurt",
     "阿姆斯特丹的燈光節持續到 1 月 17 日。→ ___", instr="譯成荷蘭語", size=13.8, gap=0)
f.ex("B2", "翻譯", "Ik maak een surprise met een kort gedicht.", "surprise 是固定搭配",
     "我做一個帶小詩的偽裝禮物。→ ___", instr="譯成荷蘭語", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["pakjesavond", "de surprise", "de stembus", "het gedicht"],
            ["een klein versje bij een cadeau",
             "de bus die stemmen ophaalt in het land",
             "de avond van 5 december met de grote cadeaus",
             "een cadeau in een gekke verpakking"],
            ["c", "d", "b", "a"],
            ["pakjesavond=收禮夜 c", "surprise=偽裝禮物 d", "stembus=投票巴士 b", "gedicht=詩 a"],
            instr="把詞和釋義配對")
f.head("G　DIALOOG BIJ DE SCHOEN", 21, OLIVE, 5)
f.ex("B1", "完形單選", "A", "schoen = 鞋子",
     "— Mama, waar moet mijn ___? (A. schoen · B. boek)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "wortel = 胡蘿蔔（給馬的）",
     "— Bij de deur, met een ___ voor het paard. (A. wortel · B. lampion)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "verlanglijstje = 願望清單",
     "— En mijn ___ erin? (A. verlanglijstje · B. journaal)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "cadeautje = 小禮物",
     "— Ja. Sinterklaas brengt 's nachts een ___. (A. mantel · B. cadeautje)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "18:00 = 聖誕老人新聞時間",
     "— Eerst kijken we om ___ uur naar het Sinterklaasjournaal. (A. 18:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 30 november stem ik voor de Top 2000: mijn nummer één is Babydoll. "
          "Elke dag kijk ik om 18:00 uur naar het Sinterklaasjournaal. "
          "Op dinsdag zingt Ilse DeLange in Goes — ik luister naar de radio. "
          "Op vrijdag is de laatste gewone aflevering. "
          "Zaterdag 5 december is het pakjesavond: ik geef mijn surprise met een gedicht van vier regels. "
          "Zondag is de tweede zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 6. "
          "De Top 2000 Stembus was in Groningen — ik was er niet, maar ik heb gestemd. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("寫作題（無唯一答案）；範文見下。")
f.ex("B1", "寫作", "（開放題，範文見下）", f"範文見 H 部分（{NWORDS} 詞）",
     "«Mijn week met pakjesavond en de Top 2000» Schrijf 80–100 woorden: wat doe jij deze week, stem jij voor de Top 2000, en maak jij een surprise?", instr="寫作", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
# Placed in the final exercise column, below the flow, only if it fits
# above the answers rule at y=1264 (image + caption must end by 1252).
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
p.text(MX, 1302, "ANTWOORDEN　參考答案 — 按版面分頁排列，找到題號即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "每題附一句中文簡析　帶 ✓ 的為範文題", 19.5, "sans", False, GREY, anchor="end")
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
