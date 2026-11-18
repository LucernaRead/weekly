# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · VOORPAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL.5", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "ELKE WEEK IN HET NEDERLANDS　每週一期　讀荷蘭人正在讀的荷蘭語", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK VAN 23 TOT EN MET 29 NOVEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "De Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "荷 語 週 報　VOL.5　DE KLASSIEKER　PAKJESAVOND", 36, "serif", True, OLIVE, anchor="middle", spacing=8)
p.text(975, 372, "DE WEKELIJKSE KRANT OM NEDERLANDS TE LEREN — HET ECHTE NEDERLAND, IN HET NEDERLANDS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "DINSDAG EUROPEES VOETBAL!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "PSV speelt in Madrid tegen Real Madrid — Feyenoord thuis tegen FC Porto.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "週二歐戰夜：PSV 客戰皇馬", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "本週：費耶諾德三戰德奎普　週日德比", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
# "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace chars ≤ 56 (LIMITS.headline).
# Measured 53pt serif bold: 1068.7px < 1323px column span, one line (the 49-char first
# draft measured 1525px and would wrap to 2 lines, shifting the numbers-box cliff).
hy = 590
p.text(MX, hy + 26, "HET NIEUWS　頭條", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Dinsdag: PSV in Madrid, Feyenoord thuis", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Van de redactie van De Lucerna　Leesniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Op dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis tegen FC Porto. Beide wedstrijden beginnen om 21:00 uur en zijn live te zien op Ziggo Sport. Het is de vijfde wedstrijd in de groepsfase van de Champions League.")
f.para("Voor Feyenoord is het een drukke week in De Kuip: zaterdag 21 november thuis tegen Excelsior, dinsdag tegen FC Porto en zondag 29 november thuis tegen Ajax. Drie wedstrijden in negen dagen — allemaal in Rotterdam.")
f.para("Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker, de grootste wedstrijd van Nederland. Na twaalf wedstrijden staat PSV bovenaan met 26 punten; Feyenoord en Ajax hebben allebei 25 punten. De winnaar van de Klassieker doet bovenaan mee.")
f.para("Maandagavond 16 november viel in Berlijn de beslissing in groep 2 van de Nations League: Oranje speelde tegen Duitsland. De nummers één en twee van de groep gaan naar de kwartfinales in maart 2027.")
f.para("En de schoen staat klaar: na de intocht is het nu de tijd van de schoen. Pakjesavond, de avond met de grote cadeaus, is op zaterdag 5 december — over twaalf dagen, vanaf maandag 23 november.")
f.bridge("講解｜de groepsfase 小組賽階段 · de klassieker 荷蘭德比 · thuis 主場 · uit 客場。")
f.box("DE WEEK IN CIJFERS　數字看本週", [
    ("24 — 11 月：皇馬–PSV；費耶諾德–波爾圖（11 月 24 日：皇馬–PSV；費耶諾德–波爾圖）", "serif", False, INK, 20, 1.35),
    ("21:00 — 馬德里與鹿特丹開球（21:00：兩地同時開球）", "serif", False, INK, 20, 1.35),
    ("29 — 11 月：費耶諾德–阿賈克斯，荷蘭德比（11 月 29 日：費耶諾德–阿賈克斯，荷蘭德比）", "serif", False, INK, 20, 1.35),
    ("5 — 12 月：收禮夜，還有 12 天（12 月 5 日：收禮夜，還有 12 天）", "serif", False, INK, 20, 1.35),
])
f.head("NU JIJ　即學即練", 25)
f.ex("A2", "完成句子", "21:00", "皇馬–PSV 週二 21:00 開球",
     "Real Madrid – PSV begint dinsdag om ___ uur.", size=19.5, gap=6)
f.ex("A2", "完成句子", "Madrid", "PSV 週二在馬德里客戰皇馬",
     "PSV speelt dinsdag in ___ tegen Real Madrid.", size=19.5, gap=6)
f.ex("A2", "完成句子", "29", "費耶諾德–阿賈克斯在 11 月 29 日週日",
     "Feyenoord – Ajax is op zondag ___ november.", size=19.5, gap=6)
f.ex("A2", "完成句子", "5", "收禮夜在 12 月 5 日",
     "Pakjesavond is op zaterdag ___ december.", size=19.5, gap=6)
f.ex("A2", "完成句子", "26", "PSV 12 輪後 26 分領跑荷甲",
     "PSV heeft na 12 wedstrijden ___ punten.", size=19.5, gap=6)
f.ex("B1", "完成句子", "speelt", "費耶諾德九天內在德奎普踢三場",
     "Feyenoord ___ (spelen) drie wedstrijden in negen dagen.", size=19.5, gap=6)
f.end_report()

# ---- deze week agenda (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "DEZE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "　本週日程", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Agenda van de week　本週大事", 19, "sans", False, GREY)
gt = [
    ("DI 24", "Real Madrid – PSV, 21:00"),
    ("DI 24", "Feyenoord – FC Porto"),
    ("VR 27", "Black Friday"),
    ("ZA 28", "Excelsior – Telstar"),
    ("ZO 29", "Feyenoord – Ajax, 14:30"),
]
byy = gy + 150
for i, (lab, vol) in enumerate(gt):
    p.text(gx + 22, byy + 22, lab, 20, "serif", True, OLIVE)
    p.text(gx + 110, byy + 22, vol, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Alle data en tijden staan ook", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in de artikelen op pagina 2–6.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "本週日程見第2–6版文章", 19, "sans", False, GREY)

# ---- inhoud (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DEZE EDITIE　本期目錄", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "De schoen en de koopjes", "A2"),
    ("Pag. 3", "Een week na de intocht", "A2→B1"),
    ("Pag. 4", "De Klassieker", "B1"),
    ("Pag. 5", "Robinson en surprises", "B1"),
    ("Pag. 6", "Kopen of zelf maken?", "B2"),
    ("Pag. 7", "Drie gereedschappen", "A2→B2"),
    ("Pag. 8", "Oefeningen en antwoorden", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- woord van de week (col 3) ----
my = 1652
p.text(gx, my + 24, "HET WOORD VAN DE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "«de klassieker»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "de wedstrijd tussen Feyenoord en Ajax: de grootste wedstrijd van Nederland.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 26, "「荷蘭德比」：費耶諾德與阿賈克斯之戰。", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1853, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "elftal1912.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Het Nederlands elftal in 1912. Oranje speelt al meer dan honderd jaar in het oranje — deze week is het Europees voetbal: PSV in Madrid en Feyenoord thuis. (Pagina 4)",
        "Foto: Spaarnestad Photo / Wikimedia Commons — publiek domein")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-extra")
f2.head("DRIE KEER DE KUIP", 25)
f2.para("Feyenoord speelt drie keer in negen dagen in De Kuip: zaterdag tegen Excelsior, dinsdag tegen FC Porto en zondag tegen Ajax. Drie wedstrijden, één stadion.", 22.5)
f2.para("PSV speelt dinsdag in Madrid: in het stadion van Real Madrid, het Bernabéu. De wedstrijd begint om 21:00 uur, net als Feyenoord – FC Porto.", 22.5)
f2.end_report()
# col 3 IN HET KORT
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN HET KORT　快訊", 24, "sans", True, OLIVE)
brefs = [
    ("EUROPA · P.4", "Dinsdag 24 november: Real Madrid – PSV en Feyenoord – FC Porto, 21:00 uur."),
    ("KLASSIEKER · P.4", "Zondag 29 november: Feyenoord – Ajax in De Kuip, 14:30 uur."),
    ("PAKJESAVOND · P.2", "Zaterdag 5 december: nog twaalf dagen. De schoen staat klaar."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- quiz bliksem ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLIKSEMQUIZ　閃電問答", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "讀頭版，選出正確答案　答案見第8版", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "單選", "B", "皇馬–PSV 週二 21:00 開球",
      "Real Madrid – PSV begint om... A. 18:00 uur · B. 21:00 uur · C. 12:00 uur", size=21)
qf.ex("A2", "單選", "C", "費耶諾德週二主場對波爾圖",
      "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Real Madrid · C. FC Porto", size=21)
qf.ex("A2", "單選", "C", "費耶諾德–阿賈克斯在 11 月 29 日",
      "Feyenoord – Ajax is op... A. 24 november · B. 27 november · C. 29 november", size=21)
qf.ex("A2", "單選", "A", "收禮夜在 12 月 5 日週六",
      "Pakjesavond is op... A. 5 december · B. 27 november · C. 23 november", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-voorpagina.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LEVEN (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEVEN　生活", "De Lucerna", "NIVEAU A2　De schoen en Black Friday　鞋子與黑色星期五")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("De schoen staat klaar: Black Friday en pakjesavond", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2")
f.para("Sinterklaas is er al een week: zaterdag 14 november was de intocht in Grave en zondag 15 november in Amsterdam. Nu is het de tijd van de schoen: kinderen zetten 's avonds hun schoen bij de deur, met een wortel voor het paard en een tekening of een verlanglijstje erin. 's Nachts komt Sinterklaas met een klein cadeautje.")
f.para("Op zaterdag 5 december is het pakjesavond: de avond met de grote cadeaus. Nog twaalf dagen vanaf maandag 23 november. Veel families maken een surprise: een cadeau in een gekke verpakking, met een gedicht erbij. Een gedicht is een klein versje — grappig, lief of een beetje plagend.")
f.para("Vrijdag 27 november is het Black Friday: winkels geven korting op speelgoed, boeken en elektronica. Veel mensen kopen dan alvast een cadeau voor pakjesavond. De acties beginnen vaak al op maandag 23 november — de hele week is het Black Week. Vergelijk de prijs met vorige week: dan zie je of de korting echt is.")
f.para("En het Sinterklaasjournaal? Dat is er elke dag om 18:00 uur op NPO Zapp. Kinderen volgen hoe Sinterklaas en zijn Pieten zich voorbereiden op pakjesavond.")
f.head("DRIE DINGEN VOOR 5 DECEMBER", 23)  # W47 D5: 25pt -> 23pt — Newsreader SemiBold advance 451.8px > col 422.5 (HEAD TOO WIDE); 23pt = 415.6px. Text unchanged.
f.para("Eén: zet je schoen, met een wortel en een verlanglijstje. Twee: schrijf een gedicht — kort is ook goed. Drie: maak een surprise of koop op tijd een cadeau — maar kijk eerst naar de prijs.")
f.box("ZO ONTHOUD JE HET　口訣", [
    ("«De schoen staat klaar: een wortel voor het paard, een lijstje voor de Sint.» En pakjesavond is op 5 december.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("de schoen 鞋子 · de wortel 胡蘿蔔 · het verlanglijstje 願望單 · de surprise 偽裝禮物 · de korting 折扣、優惠。")
f.end_report()

# col 3: image + facts + en jij (sequential, measured)
ix = COLX[3]
image(p, "sint-oud.jpg", ix, 200, CW, 272)
cy3 = caption(p, ix, 472, CW, "Sinterklaas te paard in Amsterdam (oude foto uit het archief). Een week geleden reed hij na de intocht te paard door de stad naar het Leidseplein.",
              "Foto: Anefo, Nationaal Archief — CC0")
facts = ["Pakjesavond: zaterdag 5 december, over twaalf dagen.",
         "Black Friday: vrijdag 27 november; de acties beginnen al op maandag 23 november.",
         "Een surprise is een cadeau in een gekke verpakking, met een gedicht erbij."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 40
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WIST JE DAT?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Koop jij je cadeau op Black Friday, of maak je liever zelf een surprise met een gedicht? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie: de mooiste komen in VOL.6 (pagina 7, «Brieven van lezers»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("你會在黑色星期五買禮物，還是更愛自己做偽裝禮物加小詩？寫兩句荷蘭語寄給編輯部。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　說說你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "你會在黑色星期五買禮物，還是更愛自己做偽裝禮物加小詩？寫兩句荷蘭語寄給編輯部。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- pakjesavond row: 4 boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "PAKJESAVOND IN VIER WOORDEN　四個關鍵詞", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Wat hoort bij pakjesavond?　哪些詞屬於收禮夜", 20, "sans", False, GREY, anchor="end")
codes = [
    ("SCHOEN", "de schoen", "晚上放在門口，等聖誕老人來"),
    ("WORTEL", "voor het paard", "胡蘿蔔是給聖誕老人的馬的"),
    ("LIJSTJE", "het verlanglijstje", "願望清單：寫下你最想要的東西"),
    ("GEDICHT", "het versje", "小詩：幽默、溫馨或帶點調侃"),
]
for i, (t, lab, cn) in enumerate(codes):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 110, t, 32, "serif", True, OLIVE)
    lx = bx + 22 + text_w(t, "serif", True, 32) + 14
    lw = bx + CW - 22 - lx
    yy = p.para(lx, dy + 92, lab, 21.5, "serif", False, INK, lw, 1.36)
    p.para(lx, yy + 20, cn, 19, "sans", False, GREY, lw, 1.3)
p.para(MX, dy + 234, "Let op: schrijf je gedicht in het Nederlands — Sinterklaas leest Nederlands. Meer over de Klassieker lees je op pagina 4.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第2版練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第8版　題目可跨級混排，按題號找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("讀第 2 版文章，選出正確答案。")
e.ex("A2", "單選", "B", "聖誕老人上週末抵達赫拉弗和阿姆斯特丹",
     "Sinterklaas kwam aan in... A. Utrecht · B. Grave en Amsterdam · C. Spanje", size=20, gap=8)
e.ex("A2", "單選", "B", "鞋裡放胡蘿蔔是給馬的",
     "De wortel in de schoen is voor... A. Sinterklaas · B. het paard · C. de Piet", size=20, gap=8)
e.ex("A2", "單選", "C", "收禮夜在 12 月 5 日",
     "Pakjesavond is op... A. 11 november · B. 15 november · C. 5 december", size=20, gap=8)
e.ex("A2", "單選", "B", "黑色星期五在 11 月 27 日週五",
     "Black Friday is op... A. maandag 23 november · B. vrijdag 27 november · C. zaterdag 5 december", size=20, gap=8)
e.ex("A2", "單選", "B", "聖誕老人新聞每天 18:00",
     "Het Sinterklaasjournaal is elke dag om... A. 12:00 uur · B. 18:00 uur · C. 20:00 uur", size=20, gap=8)
e.head("B　WOORDEN", 25)
e.bridge("用第 2 版的詞填空。")
e.ex("A2", "完成句子", "schoen", "schoen = 鞋子",
     "Kinderen zetten hun ___ bij de deur.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "wortel", "wortel = 胡蘿蔔",
     "In de schoen zit een ___ voor het paard.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "verlanglijstje", "verlanglijstje = 願望清單",
     "Op het ___ staan drie wensen.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "gedicht", "gedicht = 詩",
     "Bij de surprise hoort een ___.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "korting", "korting = 折扣、優惠",
     "Op Black Friday is er ___ in de winkels.", instr="填空", size=20, gap=8)
e.head("C　SCHOEN EN GEDICHT", 25)
e.bridge("用第 2 版的數字和名字填空。")
e.ex("A2", "完成句子", "Black Week", "整週都叫 Black Week",
     "De hele week heet ___.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "12", "11 月 23 日到 12 月 5 日是 12 天",
     "Van 23 november tot 5 december: ___ dagen.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "18:00", "聖誕老人新聞 18:00",
     "Het Sinterklaasjournaal is om ___ uur.", instr="填空", size=20, gap=8)
e.ex("A2", "完成句子", "27", "黑色星期五在 11 月 27 日",
     "Black Friday is op ___ november.", instr="填空", size=20, gap=8)
e.head("D　WOORDEN", 25)
e.match_set("A2", "詞彙配對",
            ["de schoen", "de wortel", "het verlanglijstje", "het gedicht"],
            ["een lijst met wensen voor Sinterklaas",
             "een klein versje bij een cadeau",
             "eten voor Sinterklaas' paard",
             "die staat 's avonds bij de deur"],
            ["d", "c", "a", "b"],
            ["schoen = 鞋子 d", "wortel = 胡蘿蔔 c", "verlanglijstje = 願望清單 a", "gedicht = 詩 b"],
            instr="把詞和釋義配對")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leven.svg")
print("P2 saved, exercises so far:", len(REG))
