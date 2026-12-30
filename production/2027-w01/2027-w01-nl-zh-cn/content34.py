# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　文化", "De Lucerna", "NIVEAU A2 → B1　Driekoningen en licht op de grachten　三王节与运河灯光")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Woensdag zingen de koningen", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Woensdag 6 januari is het Driekoningen. Het feest sluit de kersttijd af. Het verhaal: drie wijzen uit het oosten volgen een ster naar Bethlehem en geven drie geschenken — goud, wierook en mirre. Daarom heet het feest Driekoningen: drie koningen, drie geschenken.")
f.para("In Nederland is Driekoningen geen vrije dag: scholen en winkels zijn gewoon open. Maar in Noord-Brabant en Limburg leeft een oude traditie: het driekoningenzingen. Kinderen verkleden zich als koningen, met een papieren kroon en een mantel, en lopen met een ster op een stok langs de deuren. Zij zingen een lied en krijgen snoep, fruit of een muntje.")
f.para("Aan tafel hoort er een koningentaart bij: bladerdeeg met amandelvulling. In de taart zit één boon verstopt. Wie de boon vindt, is voor één dag koning of koningin en draagt de papieren kroon. Pas op: de boon is hard — je eet hem niet op!")
f.para("Voor de meeste Nederlanders is 6 januari vooral de dag waarop de kerstboom de deur uit gaat. De ballen en lichtjes gaan in dozen, tot volgende december. Zo eindigt de kersttijd echt — midden in de eerste schoolweek van het jaar.")
f.para("Wie nog licht wil zien, gaat naar Amsterdam. Het Amsterdam Light Festival loopt tot en met zondag 17 januari: lichtkunst op en langs de grachten, elke avond van 16:30 tot 23:00 uur. Het is de vijftiende editie. Je kunt langs de grachten lopen of met een boot meevaren.")
f.para("En wie een sprookje wil: de Winter Efteling in Kaatsheuvel is open tot en met zondag 31 januari, met duizenden lichtjes, vuurkorven en een ijsbaan. In januari is het park rustiger dan in de kerstvakantie.")
f.para("Ook het goede doel van december krijgt nog een slot: de eindstand van Serious Request, het Glazen Huis dat op donderdag 24 december om 20:00 uur sloot: 18.647.121 euro voor de Nederlandse Brandwonden Stichting (NPO 3FM).")
f.para("In Tilburg is er elk jaar een wedstrijd driekoningenzingen, en in Midden-Brabant staat het gebruik sinds 2012 op de nationale inventaris van immaterieel erfgoed. Zo blijft een oud feest levend — niet als vrije dag, maar als lied aan de deur.")
f.para("Wie de koningentaart zelf wil bakken: bladerdeeg, amandelvulling, één boon en een papieren kroon ernaast. Snijd de taart in stukken, maar kijk goed waar de boon zit — de koning van de dag wil je niet missen.")
f.head("WAAROM EEN STER?", 25)
f.para("Waarom dragen de kinderen een ster? In het verhaal volgen de wijzen een ster naar het kind in Bethlehem. De ster op een stok wijst de weg — van deur naar deur, door de donkere januaristraten.")
f.head("LICHT IN JANUARI", 25)
f.para("Januari is donker, maar Nederland zet het licht aan: lichtkunst op de grachten van Amsterdam tot 17 januari, en duizenden lichtjes in de Winter Efteling tot 31 januari.")
f.para("Leer de woorden: de ster, de kroon, de boon en de gracht. Dan begrijp je Driekoningen en het lichtfestival.")
f.head("KIJKEN EN LUISTEREN", 25)
f.para("Twee dingen deze week: woensdag luisteren naar de koningen aan de deur — en in het weekend wandelen langs de verlichte grachten.")
f.gloss("Driekoningen 三王节 · de ster 星星 · de kroon 王冠 · de boon 豆子 · de gracht 运河。")
f.end_report()

ix = COLX[3]
image(p, "gracht-januari.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een bevroren gracht in Amsterdam, de Kloveniersburgwal (archiefbeeld). Tot 17 januari brandt er lichtkunst op de grachten.",
              "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
facts = ["Driekoningen: woensdag 6 januari, geen vrije dag.",
         "Driekoningenzingen: vooral in Brabant en Limburg.",
         "Koningentaart: wie de boon vindt, is koning voor een dag.",
         "Amsterdam Light Festival: tot en met 17 januari, 16:30–23:00 uur.",
         "Winter Efteling: open tot en met 31 januari."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 76
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "CULTUUR DEZE WEEK", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第3版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("读第 3 版文章，选出正确答案。")
e.ex("A2", "单选", "B", "三王节是 1 月 6 日周三",
     "Driekoningen is op... A. maandag 4 januari · B. woensdag 6 januari · C. zondag 10 januari", size=20, gap=8)
e.ex("A2", "单选", "C", "三王唱歌传统主要在布拉班特和林堡",
     "Kinderen zingen als koningen vooral in... A. Amsterdam · B. Friesland · C. Brabant en Limburg", size=20, gap=8)
e.ex("A2", "单选", "B", "找到豆子的人当一天国王",
     "Wie de boon in de taart vindt... A. wint geld · B. is koning voor een dag · C. moet zingen", size=20, gap=8)
e.ex("A2", "单选", "A", "灯光节到 1 月 17 日",
     "Het Amsterdam Light Festival loopt tot en met... A. 17 januari · B. 6 januari · C. 31 januari", size=20, gap=8)
e.ex("A2", "单选", "B", "冬季埃夫特琳到 1 月 31 日",
     "De Winter Efteling is open tot en met... A. 17 januari · B. 31 januari · C. 10 januari", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("用方框里的词填空。")
e.para("ster · kroon · boon · gracht · koningen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "完成句子", "ster", "ster = 星星",
     "De wijzen volgen een ___ naar Bethlehem.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "kroon", "kroon = 王冠",
     "De kinderen dragen een papieren ___ op hun hoofd.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "boon", "boon = 豆子",
     "In de koningentaart zit één ___ verstopt.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "gracht", "gracht = 运河",
     "De lichtkunst staat op en langs de ___ in Amsterdam.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "koningen", "koningen = 国王（复数）",
     "Drie ___ geven drie geschenken.", instr="填空", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("用现在完成时补全（hebben/zijn）。")
e.ex("B1", "完成句子", "hebben gezongen", "zingen 的完成时：hebben gezongen",
     "De kinderen ___ aan de deur ___ (zingen).", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "is gegaan", "gaan 的完成时：is gegaan",
     "De kerstboom ___ de deur uit ___ (gaan).", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "heb gevonden", "vinden 的完成时：heb gevonden",
     "Ik ___ de boon in de taart ___ (vinden).", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "is begonnen", "beginnen 的完成时：is begonnen",
     "Het lichtfestival ___ in november ___ (beginnen).", instr="填空", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("算一算：用第 3 版的数字回答。")
e.ex("B1", "完成句子", "15", "灯光节第 15 届",
     "Het lichtfestival is de ___e editie.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "3", "三位国王、三份礼物",
     "Er zijn ___ koningen met drie geschenken.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "11", "17 减 6 等于 11",
     "Van 6 tot 17 januari zijn het 17 − 6 = ___ dagen.", instr="填空", size=20, gap=8)
e.ex("B2", "完成句子", "6,5", "16:30 到 23:00 共 6.5 小时",
     "Het licht brandt van 16:30 tot 23:00 uur: dat is ___ uur.", instr="填空", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　体育", "De Lucerna", "NIVEAU B1　EK schaatsen, Eredivisie en veldrijden　滑冰、足球与越野")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Vrijdag begint het sportweekend", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Vrijdag 8 januari begint in Thialf in Heerenveen het EK Allround & Sprint schaatsen. Het toernooi duurt tot en met zondag 10 januari. Vrijdagavond rijden de sprinters hun eerste 500 en 1.000 meter. Zaterdag rijden de allrounders hun eerste afstanden en de sprinters hun tweede 500 en 1.000 meter. Zondag is de finaledag van de allround: 1.500 meter voor iedereen, 5.000 meter voor de vrouwen en 10.000 meter voor de mannen.")
f.para("Nederland heeft twaalf startbewijzen: drie per categorie — sprint vrouwen, sprint mannen, allround vrouwen en allround mannen. De rijders verdienden hun plaats op het NK van 27 en 28 december in dezelfde hal. De kampioenen van dat NK: 【TO-FILL T3 — kampioenen NK Allround & Sprint, 28 december, schaatsen.nl】 De definitieve EK-selectie maakt de KNSB uiterlijk maandag 4 januari bekend. 【TO-FILL T6 — EK-selectie KNSB, uiterlijk 4 januari】")
f.para("Ook het voetbal begint weer. De Eredivisie had winterstop en start vrijdag 8 januari om 20:00 uur met FC Twente tegen Fortuna Sittard. Zaterdag spelen onder meer Willem II tegen Ajax (20:00 uur) en AZ tegen sc Heerenveen (21:00 uur). Zondag om 14:30 uur is de topper: Feyenoord tegen PSV in Rotterdam. De uitslagen: 【TO-FILL T7 — uitslagen Eredivisie speelronde 18, 8–10 januari】")
f.para("Zondag 10 januari is er ook veldrijden in Nederland: het NK veldrijden in Gemert. Fietsen door de modder, soms met de fiets op de schouder rennen — dat zie je op de foto hiernaast. Na de kerstperiode in België is dit het Nederlandse kampioenschap.")
f.para("En nog één finale van vorige week: zondag 3 januari om 21:00 uur was de finale van het WK darts in Alexandra Palace in Londen. De wereldkampioen: 【TO-FILL T4 — wereldkampioen WK darts, finale 3 januari 21:00 uur】")
f.para("Zo ziet het weekend eruit: vrijdagavond sprinten op ijs en voetbal in Enschede, zaterdag schaatsen en vier wedstrijden, zondag de allroundfinales, Feyenoord–PSV en het NK veldrijden. Januari is koud, maar de sport is warm.")
f.para("Allround of sprint: wat is het verschil? Een allrounder rijdt vier afstanden. Vrouwen rijden 500, 3.000, 1.500 en 5.000 meter; mannen 500, 5.000, 1.500 en 10.000 meter. De punten van alle afstanden tellen samen. Een sprinter rijdt alleen de korte afstanden: twee keer 500 en twee keer 1.000 meter.")
f.para("Waarom is schaatsen zo groot in Nederland? Het land heeft veel water: kanalen en meren. Thialf is de bekendste baan: wereldbeker, NK en EK op dezelfde baan, met oranje publiek op de tribune.")
f.para("De Europese kampioenen van dit weekend: 【TO-FILL T8 — Europese kampioenen allround en sprint, 9–10 januari, Thialf】")
f.para("Op zaterdag spelen ook Sparta tegen Excelsior (16:30 uur) en PEC Zwolle tegen FC Utrecht (18:45 uur). Zondag om 12:15 uur begint NEC tegen SC Cambuur, om 14:30 uur ADO Den Haag tegen Telstar en om 16:45 uur speelt FC Groningen tegen Go Ahead Eagles. Negen wedstrijden in drie dagen: speelronde 18 van de Eredivisie.")
f.para("Kaarten voor Thialf zijn gewild: het EK in eigen land, met oranje publiek. Wie geen kaart heeft, kijkt thuis — met erwtensoep, zoals het hoort bij schaatsen.")
f.gloss("het EK 欧洲锦标赛 · de sprint 短距离 · de winterstop 冬歇期 · het veldrijden 公路越野赛 · de topper 焦点战。")
f.end_report()

ix = COLX[3]
image(p, "veldrijden.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Veldrijden in de modder (archiefbeeld, 1987). Zondag is het NK veldrijden in Gemert.",
              "Foto: Rob Bogaerts / Anefo, Nationaal Archief — CC0")
facts = ["Vrijdag 8 januari: EK schaatsen begint, Thialf; FC Twente–Fortuna Sittard, 20:00 uur.",
         "Zaterdag 9 januari: allround dag 1 en sprintfinale; Willem II–Ajax, 20:00 uur.",
         "Zondag 10 januari: allroundfinales; Feyenoord–PSV, 14:30 uur.",
         "Zondag 10 januari: NK veldrijden in Gemert.",
         "本周体育：滑冰欧锦赛、荷甲重启、越野全国赛。"]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 74
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "SPORTAGENDA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第4版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("读第 4 版文章，选出正确答案。")
e.ex("B1", "单选", "A", "滑冰欧锦赛 1 月 8–10 日 Thialf",
     "Het EK schaatsen is van... A. 8 tot 10 januari in Thialf · B. 4 tot 6 januari · C. 27 tot 28 december", size=20, gap=8)
e.ex("B1", "单选", "B", "荷甲重启战特温特对福图纳周五 20:00",
     "De Eredivisie start weer met... A. Feyenoord–PSV · B. FC Twente–Fortuna Sittard · C. Willem II–Ajax", size=20, gap=8)
e.ex("B1", "单选", "C", "费耶诺德对埃因霍温周日 14:30",
     "Feyenoord–PSV is op... A. vrijdag 20:00 uur · B. zaterdag 21:00 uur · C. zondag 14:30 uur", size=20, gap=8)
e.ex("B1", "单选", "A", "越野全国赛周日在 Gemert",
     "Het NK veldrijden is in... A. Gemert · B. Heerenveen · C. Londen", size=20, gap=8)
e.ex("B1", "单选", "B", "荷兰有 12 个欧锦赛名额、每类 3 个",
     "Nederland heeft op het EK... A. drie startbewijzen · B. twaalf startbewijzen · C. geen startbewijzen", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("用方框里的词填空。")
e.para("sprint · winterstop · veldrijden · topper · finale", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "完成句子", "sprint", "sprint = 短距离",
     "Vrijdagavond rijden de sprinters de eerste 500 meter van de ___.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "winterstop", "winterstop = 冬歇期",
     "Het voetbal had ___ en begint vrijdag weer.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "veldrijden", "veldrijden = 公路越野赛",
     "In de modder fietsen heet ___.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "topper", "topper = 焦点战",
     "Feyenoord–PSV is de ___ van zondag.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "finale", "finale = 决赛",
     "Zondag is de ___ van de allround in Thialf.", instr="填空", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("用过去时补全。")
e.ex("B1", "完成句子", "begon", "beginnen 过去时：begon",
     "Het NK ___ (beginnen) op zondag 27 december.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "verdienden", "verdienen 过去时复数：verdienden",
     "De rijders ___ (verdienen) hun plaats op het NK.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "had", "hebben 过去时：had",
     "De Eredivisie ___ (hebben) winterstop.", instr="填空", size=20, gap=8)
e.ex("B2", "完成句子", "reed", "rijden 过去时：reed（男子全能滑 10.000 米）",
     "De mannelijke allrounder ___ (rijden) de 10.000 meter in Thialf.", instr="填空", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "判断对错", "Waar", "对：欧锦赛与全国赛同一冰场 Thialf",
     "Het EK en het NK schaatsen zijn in dezelfde hal, Thialf. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Niet waar", "错：越野全国赛在 Gemert、不在比利时",
     "Het NK veldrijden van zondag is in België. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Waar", "对：女子全能 500/3.000/1.500/5.000 米",
     "Vrouwelijke allrounders rijden 500, 3.000, 1.500 en 5.000 meter. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Waar", "对：飞镖决赛 1 月 3 日周日 21:00",
     "De finale van het WK darts was op zondag 3 januari om 21:00 uur. Waar of niet waar?", instr="判断", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
