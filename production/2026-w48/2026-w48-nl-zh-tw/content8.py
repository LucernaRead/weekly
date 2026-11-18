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
f.ex("B1", "完形單選", "B", "皇馬–PSV 週二在馬德里",
     "Real Madrid – PSV is op dinsdag in ___. (A. Amsterdam · B. Madrid)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "費耶諾德與阿賈克斯同積 25 分",
     "Feyenoord en Ajax hebben allebei ___ punten. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "PSV 以 26 分領跑荷甲",
     "PSV staat bovenaan met ___ punten. (A. 26 · B. 25)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "收禮夜在 12 月",
     "Pakjesavond is op ___ december. (A. november · B. december)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "聖誕老人新聞 18:00",
     "Het Sinterklaasjournaal is elke dag om ___ uur. (A. 12:00 · B. 18:00)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Robinson 在 RTL 4",
     "Expeditie Robinson is te zien op ___. (A. NPO 3 · B. RTL 4)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "surprise 裡有詩",
     "Bij een surprise hoort een ___. (A. liedje · B. gedicht)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "荷蘭德比 = 費耶諾德–阿賈克斯",
     "«De klassieker» betekent ___. (A. de laatste plaats · B. de wedstrijd Feyenoord – Ajax)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "單選", "A", "聖誕老人新聞每天 18:00 播出",
     "Het Sinterklaasjournaal is elke dag om... A. 18:00 uur · B. 12:00 uur · C. 20:00 uur", size=13.8, gap=0)
f.ex("A2", "單選", "B", "赫拉弗位於馬斯河畔",
     "Grave ligt aan... A. de Amstel · B. de Maas · C. de Rijn", size=13.8, gap=0)
f.ex("A2", "單選", "B", "阿姆斯特丹進城是第 88 屆",
     "De intocht in Amsterdam was de... A. 26e editie · B. 88e editie · C. 30e editie", size=13.8, gap=0)
f.ex("B1", "單選", "A", "《晚餐》出版於 2009 年",
     "Het diner van Herman Koch is uit... A. 2009 · B. 2026 · C. 2017", size=13.8, gap=0)
f.ex("B1", "單選", "C", "費耶諾德週二主場對波爾圖",
     "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Excelsior · C. FC Porto", size=13.8, gap=0)
f.ex("B1", "單選", "B", "PSV 以 26 分領跑荷甲",
     "PSV staat bovenaan in de Eredivisie met ___ punten. A. 25 · B. 26 · C. 8", size=13.8, gap=0)
f.ex("B2", "單選", "B", "傳統會一直活下去，只要人們繼續慶祝它",
     "Een traditie leeft als... A. ze oud is · B. mensen haar blijven vieren · C. ze op televisie is", size=13.8, gap=0)
f.ex("B1", "單選", "A", "荷甲第 14 輪週五 11 月 27 日開打",
     "Speelronde 14 begint op... A. vrijdag 27 november · B. zaterdag 28 november · C. maandag 23 november", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Daan woont in Rotterdam. Op dinsdag 24 november kijkt hij om 21:00 uur naar Feyenoord – FC Porto. Elke dag kijkt hij om 18:00 uur naar het Sinterklaasjournaal. Vrijdag 27 november koopt hij een cadeau op Black Friday. Zondag zet hij zijn schoen met een wortel en een verlanglijstje. Op zondagavond kijkt hij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Daan 住在鹿特丹",
     "Waar woont Daan? A. in Grave · B. in Rotterdam · C. in Amsterdam", size=13.8, gap=0)
f.ex("A2", "單選", "B", "他週二看費耶諾德–波爾圖",
     "Wat doet Daan op dinsdag 24 november? A. Hij kijkt naar Robinson · B. Hij kijkt naar Feyenoord – FC Porto · C. Hij leest Het diner", size=13.8, gap=0)
f.ex("A2", "單選", "B", "他鞋裡放胡蘿蔔和願望單",
     "Wat zit er in de schoen van Daan? A. een boek · B. een wortel en een verlanglijstje · C. een lampion", size=13.8, gap=0)
f.ex("B1", "單選", "B", "他每天 18:00 看聖誕老人新聞",
     "Wanneer kijkt Daan naar het Sinterklaasjournaal? A. om 12:00 uur · B. om 18:00 uur · C. om 20:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "造句", "Het Sinterklaasjournaal begint om 18:00 uur.", "主詞 + 動詞 + 時間",
     "het sinterklaasjournaal / begint / om 18:00 uur → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Wij zetten onze schoen bij de deur.", "主詞 + 動詞 + 受詞 + 地點",
     "wij / zetten / onze schoen / bij de deur → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Feyenoord speelt zondag de Klassieker.", "主語 + 動詞 + 時間 + 受詞",
     "feyenoord / speelt / zondag / de klassieker → ___", instr="造句", size=13.8, gap=0)
f.ex("B1", "造句", "Ik zet mijn schoen met een wortel.", "主詞 + 動詞 + 受詞 + 方式",
     "ik / zet / mijn schoen / met een wortel → ___", instr="造句", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻譯", "聖誕老人新聞每天 18:00 播出。", "對照第 3 版文章",
     "Het Sinterklaasjournaal is elke dag om 18:00 uur te zien. → ___", instr="譯成繁體中文", size=13.8, gap=0)
f.ex("B1", "翻譯", "費耶諾德九天內在德奎普踢三場比賽。", "第 4 版原句 · De Kuip 德奎普球場",
     "Feyenoord speelt drie keer in negen dagen in De Kuip. → ___", instr="譯成繁體中文", size=13.8, gap=0)
f.ex("B1", "翻譯", "De intocht in Amsterdam was de 88e editie.", "注意序數 88e",
     "阿姆斯特丹進城是第 88 屆。→ ___", instr="譯成荷蘭語", size=13.8, gap=0)
f.ex("B2", "翻譯", "Ik maak een surprise met een kort gedicht.", "surprise 是固定搭配",
     "我做一個帶小詩的偽裝禮物。→ ___", instr="譯成荷蘭語", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["de klassieker", "de groepsfase", "de schoen", "het gedicht"],
            ["een klein versje bij een cadeau",
             "de eerste ronde van de Champions League",
             "de wedstrijd Feyenoord – Ajax",
             "die staat 's avonds bij de deur"],
            ["c", "b", "d", "a"],
            ["klassieker = 荷蘭德比 c", "groepsfase = 小組賽階段 b", "schoen = 鞋子 d", "gedicht=詩 a"],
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
MODELO = ("Dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis tegen FC Porto. "
          "Ik kijk om 21:00 uur naar Feyenoord. "
          "Elke dag kijk ik om 18:00 uur naar het Sinterklaasjournaal. "
          "Op vrijdag koop ik een cadeau op Black Friday. "
          "Zaterdag kijk ik naar Excelsior – Telstar. "
          "Zondag is het Feyenoord – Ajax, de Klassieker, om 14:30 uur. "
          "Zondagavond kijk ik naar Expeditie Robinson. "
          "Ik zet mijn schoen met een wortel en een verlanglijstje. "
          "Zaterdag 5 december is het pakjesavond. "
          "Ik hoop op een boek. "
          "Wat een week vol voetbal en licht!")
NWORDS = len(MODELO.split())
f.bridge(f"寫作題（無唯一答案）；範文（{NWORDS} 詞）見下。")
f.ex("B1", "寫作", "（開放題，範文見下）", f"範文見 H 部分（{NWORDS} 詞）",
     "«Mijn week met Europees voetbal en Sinterklaas» Schrijf 80–100 woorden: wat doe jij deze week, kijk jij naar de Klassieker, en zet jij je schoen?", instr="寫作", size=13.8, gap=0)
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
