# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　文化", "De Lucerna", "NIVEAU A2 → B1　Een week na de intocht　入城一周后")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Een week na de intocht: de schoen en het boek", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Een week geleden kwam Sinterklaas aan in Nederland: zaterdag 14 november in Grave, een vestingstad aan de Maas in Noord-Brabant, en zondag 15 november in Amsterdam — de 88e editie. Burgemeester Marieke Moorman ontving hem in Grave; in Amsterdam kreeg hij de sleutel van de stad.")
f.para("Nu is het de tijd van de schoen: elke avond een wortel voor het paard Ozosnel en een verlanglijstje in de schoen. Het Sinterklaasjournaal is er elke dag om 18:00 uur op NPO Zapp, met presentatrice Merel Westrik.")
f.para("November is ook de maand van Heel Nederland Leest: heel Nederland leest dit jaar Het diner van Herman Koch, uit 2009. Het boek is gratis af te halen in de bibliotheek, ook als je geen lid bent. Er is ook een grootletterboek, een Makkelijk Lezen-editie, een e-book en een luisterboek.")
f.para("En zondag 29 november is het de eerste zondag van de advent: vier zondagen tot Kerstmis, op vrijdag 25 december. In de bibliotheek zijn er leeskringen — ook voor mensen die Nederlands leren.")
f.head("LEZEN EN KIJKEN", 25)
f.para("Twee dingen in november: 's avonds om 18:00 uur het Sinterklaasjournaal kijken, en overdag een boek lezen. Neem Het diner mee naar huis en praat erover met vrienden: samen lezen is leuker dan alleen lezen.")
f.para("En wie zijn schoen zet, kan er een verlanglijstje in doen — of een tekening. Sinterklaas leest alles.")
f.gloss("de vestingstad 要塞城市 · ontvangen 迎接 · de sleutel 钥匙 · de editie 届 · de advent 将临期。")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "gracht.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een boot in een Amsterdamse gracht. In Amsterdam begon de intocht bij De Omval en reed Sinterklaas te paard naar het Leidseplein.",
              "Foto: W. Punt / Anefo, Nationaal Archief — CC0")
facts = ["Landelijke intocht: zaterdag 14 november, Grave, Maaskade, vanaf 12:00 uur op tv.",
         "Amsterdam: zondag 15 november, boot 10:15 uur, stoet 13:00 uur, 88e editie.",
         "Sinterklaasjournaal: elke dag 18:00 uur, NPO Zapp, met Merel Westrik.",
         "Eerste zondag van de advent: zondag 29 november; Kerstmis is op vrijdag 25 december."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "SINTERKLAAS IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第3版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("读第 3 版文章，选出正确答案。")
e.ex("A2", "单选", "B", "全国入城式在赫拉弗",
     "De landelijke intocht was in... A. Amsterdam · B. Grave · C. Utrecht", size=20, gap=8)
e.ex("A2", "单选", "B", "Grave 入城式电视直播从 12:00 开始",
     "De intocht in Grave is op tv vanaf... A. 18:00 uur · B. 12:00 uur · C. 20:45 uur", size=20, gap=8)
e.ex("A2", "单选", "C", "阿姆斯特丹的船 10:15 到达 Omval",
     "De boot in Amsterdam kwam aan om... A. 12:00 uur · B. 13:00 uur · C. 10:15 uur", size=20, gap=8)
e.ex("A2", "单选", "A", "阿姆斯特丹入城式是第 88 届",
     "De intocht in Amsterdam was de... A. 88e editie · B. 26e editie · C. 30e editie", size=20, gap=8)
e.ex("A2", "单选", "B", "《晚餐》在图书馆免费领取",
     "Het diner is gratis af te halen in... A. de boekwinkel · B. de bibliotheek · C. het museum", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("用方框里的词填空。")
e.para("vestingstad · ontvangen · sleutel · editie · advent", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "完成句子", "vestingstad", "vestingstad = 要塞城市",
     "Grave is een oude ___ aan de Maas.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "ontving", "ontvangen 的过去时：ontving",
     "Burgemeester Moorman ___ Sinterklaas in Grave.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "sleutel", "sleutel = 钥匙",
     "Sinterklaas kreeg de ___ van de stad.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "editie", "editie = 届",
     "Het was de 88e ___ van de Amsterdamse intocht.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "advent", "advent = 将临期",
     "Zondag 29 november is de eerste zondag van de ___.", instr="填空", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("用现在完成时补全，注意助动词 hebben/zijn。", w=CW - 40)  # W47 fix3 D6: 窄 40px 使句末 。 回上一行（原断行 。 独占一行）
e.ex("B1", "完成句子", "is aangekomen", "aankomen 用 zijn：is aangekomen",
     "Sinterklaas ___ (aankomen) in Grave.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "heeft ontvangen", "ontvangen 的 perfectum：heeft ontvangen",
     "De burgemeester ___ (ontvangen) Sinterklaas.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "is gevaren", "varen 用 zijn：is gevaren",
     "De boot ___ (varen) van De Omval naar het Scheepvaartmuseum.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "hebben gelezen", "lezen 的 perfectum：hebben gelezen",
     "Veel mensen ___ (lezen) Het diner in november.", instr="填空", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("算一算：用第 3 版的数字回答。")
e.ex("B1", "完成句子", "1", "11 月 14 日到 15 日相隔 1 天",
     "Van zaterdag 14 tot zondag 15 november: ___ dag.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "5", "游行 13:00 到晚间新闻 18:00 相隔 5 小时",
     "Van 13:00 tot 18:00 uur: ___ uur.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "12", "11 月 23 日到 12 月 5 日相隔 12 天",
     "Van 23 november tot 5 december: ___ dagen.", instr="填空", size=20, gap=8)
e.ex("B2", "完成句子", "17", "《晚餐》2009 年出版，到 2026 年 17 年",
     "Het diner is uit 2009; in 2026 is dat ___ jaar geleden.", instr="填空", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　体育", "De Lucerna", "NIVEAU B1　Europees voetbal en de Klassieker　欧战与荷兰德比")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Europees voetbal en de Klassieker", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Op dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis in De Kuip tegen FC Porto. Beide wedstrijden beginnen om 21:00 uur. Het is de vijfde wedstrijd in de groepsfase van de Champions League.")
f.para("Voor Feyenoord is het een drukke week in De Kuip: zaterdag 21 november thuis tegen Excelsior, dinsdag tegen FC Porto en zondag 29 november thuis tegen Ajax. Drie wedstrijden in negen dagen — allemaal in Rotterdam.")
f.para("Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker, de grootste wedstrijd van Nederland. Na twaalf wedstrijden staat PSV bovenaan met 26 punten; Feyenoord en Ajax hebben allebei 25 punten. De winnaar van de Klassieker doet bovenaan mee.")
f.para("Speelronde 14 begint vrijdag 27 november: Groningen speelt om 20:00 uur thuis tegen Willem II. Zaterdag speelt PSV om 18:45 uur thuis tegen Go Ahead Eagles en speelt Excelsior om 16:30 uur thuis tegen Telstar. Zondag speelt ADO om 12:15 uur thuis tegen Utrecht. Maandagavond 16 november viel in Berlijn de beslissing in groep 2 van de Nations League: Oranje speelde tegen Duitsland.")
f.head("DE STAND IN DE EREDIVISIE", 25)
f.para("PSV 26 punten, Feyenoord 25, Ajax 25. Drie clubs, één punt verschil. Zondag in De Kuip is dus bijna een finale — de Klassieker beslist wie bovenaan blijft.")
f.gloss("de groepsfase 小组赛阶段 · de klassieker 荷兰德比 · thuis 主场 · uit 客场 · de stand 积分榜。")
f.end_report()

# col 3: image + programme box (sequential, measured)
ix = COLX[3]
image(p, "kinderdijk.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "De molens van Kinderdijk, in Zuid-Holland — dezelfde provincie als De Kuip in Rotterdam, waar zondag de Klassieker is.",
              "Foto: Nationaal Archief — CC0")
facts = ["Dinsdag 24 november, 21:00 uur: Real Madrid – PSV, Madrid; Feyenoord – FC Porto, Rotterdam.",
         "Feyenoord speelt drie keer in De Kuip: 21 november Excelsior, 24 november FC Porto, 29 november Ajax.",
         "Speelronde 12: Heerenveen – Feyenoord 5–3; Cambuur – PSV 2–5; Twente – Ajax 2–2.",
         "Stand Eredivisie na 12 ronden: PSV 26, Feyenoord 25, Ajax 25 punten.",
         "Speelronde 14: zaterdag Excelsior – Telstar 16:30 uur; zondag Feyenoord – Ajax 14:30 uur."]
sy3 = cy3 + 24
# W47 fix5 D11: top reserve was 62 but box-top -> first baseline is really
# 16 (pad) + 52 (title block) + 21 (para y-offset) = 89; the 27px shortfall
# put the last baseline 6.89px below the box bottom. With 89 the simulated
# last baseline sits 617.89 below the top and sh=638 leaves 20.11px below it.
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 30
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "HET PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第4版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("读第 4 版文章，选出正确答案。")
e.ex("B1", "单选", "B", "皇马–PSV 周二 11 月 24 日",
     "Real Madrid – PSV is op... A. maandag 23 november · B. dinsdag 24 november · C. zondag 29 november", size=20, gap=8)
e.ex("B1", "单选", "C", "费耶诺德周二主场对波尔图",
     "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Excelsior · C. FC Porto", size=20, gap=8)
e.ex("B1", "单选", "B", "费耶诺德–阿贾克斯周日 11 月 29 日",
     "Feyenoord – Ajax is op... A. zaterdag 28 november · B. zondag 29 november · C. dinsdag 24 november", size=20, gap=8)
e.ex("B1", "单选", "A", "荷甲第 14 轮周五 11 月 27 日开打",
     "Speelronde 14 begint op... A. vrijdag 27 november · B. zaterdag 28 november · C. maandag 23 november", size=20, gap=8)
e.ex("B1", "单选", "B", "PSV 2–5 赢了 Cambuur",
     "PSV won met 2–5 van... A. Feyenoord · B. Cambuur · C. Ajax", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("用方框里的词填空。注意动词形式。")
e.para("groepsfase · klassieker · thuis · uit · stand", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "完成句子", "groepsfase", "groepsfase = 小组赛阶段",
     "Dinsdag is de vijfde wedstrijd in de ___.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "klassieker", "klassieker = 荷兰德比",
     "Feyenoord – Ajax heet de ___.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "thuis", "thuis = 主场",
     "Feyenoord speelt ___ in De Kuip.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "uit", "uit = 客场",
     "PSV speelt dinsdag ___ in Madrid.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "stand", "stand = 积分榜",
     "Op de ___ staat PSV bovenaan met 26 punten.", instr="填空", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("用过去时或完成时补全。")
e.ex("B1", "完成句子", "speelde", "spelen 过去时：speelde",
     "Cambuur ___ (spelen) 2–5 tegen PSV.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "won", "winnen 过去时：won",
     "PSV ___ (winnen) met 2–5 van Cambuur.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "verloor", "verliezen 过去时：verloor",
     "Feyenoord ___ (verliezen) met 5–3 bij Heerenveen.", instr="填空", size=20, gap=8)
e.ex("B2", "完成句子", "speelden", "spelen 过去时复数：speelden",
     "Twente en Ajax ___ (spelen) 2–2 gelijk.", instr="填空", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "判断对错", "Waar", "对：皇马–PSV 周二 21:00",
     "Real Madrid – PSV begint dinsdag om 21:00 uur. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Niet waar", "错：费耶诺德周日对阿贾克斯",
     "Feyenoord speelt zondag tegen Real Madrid. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Niet waar", "错：PSV 26 分领跑荷甲",
     "PSV staat onderaan in de Eredivisie. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Waar", "对：海伦芬 5–3 赢费耶诺德",
     "Heerenveen won met 5–3 van Feyenoord. Waar of niet waar?", instr="判断", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
