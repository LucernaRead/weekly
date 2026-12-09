# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　青年", "De Lucerna", "NIVEAU B1　Serious Request, Wrapped en Robinson　玻璃屋、年度回顾与荒岛节目")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Radio, muziek en overleven", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Vrijdag 18 december begint het: 3FM Serious Request. De dj's Barend van Deelen, Wijnand Speelman en Nellie Benner sluiten zich een week lang op in het Glazen Huis op de Markt in Arnhem. Ze maken 24 uur per dag radio voor de Nederlandse Brandwonden Stichting — voor een nieuw kinderbrandwondencentrum.")
f.para("De eerste veertien artiesten zijn bekend: onder anderen Antoon, Froukje, Jan Smit, Don Diablo, De Staat en MEAU. De volledige line-up hoor je op dinsdag 8 december. De Markt is vanaf 8 december evenemententerrein; 's avonds van 18:00 tot 00:00 uur zijn er optredens. Vraag vanaf nu je plaat aan — en doneer.")
f.para("En jouw muziekjaar? Spotify Wrapped 2026 is er sinds woensdag 2 december. Lil Kleine is de meest gestreamde artiest van Nederland — vóór Frenna (2) en Ronnie Flex (3). Zijn album F*CK KLEINE is ook het meest gestreamde album. Het meest gestreamde nummer is «I Just Might» van Bruno Mars; het best beluisterde Nederlandse nummer is «Moët Dat Nou» van Robert van Hemert en Donnie (34,7 miljoen streams).")
f.para("In de top 50 staan 22 Nederlandse artiesten — twee meer dan vorig jaar. Opvallend: Michael Jackson staat op 7, een comeback via Gen Z. En geen enkele Nederlandse vrouw haalt de top 10 van artiesten. De gemiddelde Nederlandse gebruiker luisterde 108 minuten per dag.")
f.para("Zondagavond om 20:00 uur is er een nieuwe aflevering van Expeditie Robinson op RTL 4: aflevering 7 is op zondag 13 december, aflevering 8 op zondag 20 december. Negentien kandidaten begonnen op 1 november op een eiland in Maleisië; na zes afleveringen zijn er vijf uit: Maxime Meiland, Eliyha Altena, Omar Souidi, Denice Dest en Pauline Slangen. De finale is pas op 28 februari 2027.")
f.para("En in januari? Het vierde seizoen van Winter Vol Liefde start op maandag 4 januari 2027 bij RTL 4 (maandag tot donderdag, 20:30 uur) — een week vooruit te streamen via Videoland. Gilbert, deelnemer van vorig seizoen, vertelde begin december in een podcast waarom hij niet op de reünie was: kort na de start van de uitzendingen kreeg hij te horen dat hij kanker heeft.")
f.head("JONGEREN EN DE MUZIEK", 25)
f.para("Stemmen is kiezen: welk liedje hoort in jouw Top 2000? En welk nummer is jouw Wrapped-nummer 1? Vraag het je vrienden — en luister samen.")
f.box("ZO DOE JE MEE", [
    ("1. Vraag je plaat aan voor Serious Request（为 Serious Request 点歌）", "serif", False, INK, 21, 1.36),
    ("2. Doneer voor het kinderbrandwondencentrum（为儿童烧伤中心捐款）", "serif", False, INK, 21, 1.36),
    ("3. Deel je Wrapped op sociale media（在社交媒体分享你的年度回顾）", "serif", False, INK, 21, 1.36),
    ("4. Kijk zondag 20:00 uur naar Robinson（周日 20:00 看荒岛节目）", "serif", False, INK, 21, 1.36),
])
f.gloss("de dj 音乐节目主持人 · de line-up 演出阵容 · streamen 流媒体播放 · de reünie 重聚 · doneren 捐款。")
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["Serious Request: vrijdag 18 december, Glazen Huis op de Markt in Arnhem.",
         "Spotify Wrapped: Lil Kleine is de meest gestreamde artiest van Nederland.",
         "Robinson: aflevering 7 op zondag 13 december, aflevering 8 op zondag 20 december.",
         "Winter Vol Liefde: nieuw seizoen vanaf maandag 4 januari 2027."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat is jouw nummer 1 van 2026 — in de Top 2000 of in je Wrapped? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("你 2026 年的第一名是哪首歌——Top 2000 还是年度回顾？写两句荷兰语寄来。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　说说你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "你 2026 年的第一名是哪首歌——Top 2000 还是年度回顾？写两句荷兰语寄来。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "strand.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Palmen en een blauwe baai — zo ziet het eiland in Maleisië eruit, waar de kandidaten van Robinson overleven.",
              "Foto: Elise Iovenko / Unsplash — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第5版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("读第 5 版文章，选出正确答案。")
e.ex("B1", "单选", "B", "Serious Request 从 12 月 18 日开始",
     "Serious Request begint op... A. 14 december · B. 18 december · C. 24 december", size=20, gap=8)
e.ex("B1", "单选", "C", "玻璃屋在阿纳姆的市场广场上",
     "Het Glazen Huis staat in... A. Amsterdam · B. Utrecht · C. Arnhem", size=20, gap=8)
e.ex("B1", "单选", "B", "Lil Kleine 是荷兰播放量最高的艺人",
     "De meest gestreamde artiest van Nederland is... A. Frenna · B. Lil Kleine · C. Ronnie Flex", size=20, gap=8)
e.ex("B1", "单选", "B", "荒岛节目第 8 集在 12 月 20 日",
     "Aflevering 8 van Robinson is op... A. 13 december · B. 20 december · C. 28 februari", size=20, gap=8)
e.ex("B1", "单选", "A", "《冬日恋爱》新一季 2027 年 1 月 4 日开播",
     "Winter Vol Liefde start op... A. 4 januari 2027 · B. 20 december · C. 13 december", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("用方框里的词填空。")
e.para("dj's · line-up · streamen · reünie · doneren · overleven", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "完成句子", "dj's", "dj 复数：dj's",
     "De ___ maken 24 uur per dag radio in het Glazen Huis.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "line-up", "line-up = 演出阵容",
     "De volledige ___ hoor je op dinsdag 8 december.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "streamen", "streamen = 流媒体播放",
     "Winter Vol Liefde kun je een week vooruit ___ via Videoland.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "reünie", "reünie = 重聚",
     "Gilbert was niet op de ___ van Winter Vol Liefde.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "doneren", "doneren = 捐款",
     "Je kunt ___ voor het kinderbrandwondencentrum.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "overleven", "overleven = 求生",
     "Op het eiland moeten de kandidaten ___.", instr="填空", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("用 gaan + 不定式说将来，不定式在句末。")
e.ex("B1", "完成句子", "winnen", "winnen 的不定式在句末：gaat … winnen",
     "Wie gaat Expeditie Robinson ___ (winnen), denk je?", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "kijken", "kijken 的不定式在句末：gaan … kijken",
     "Wij gaan vrijdag naar het Glazen Huis in Arnhem ___ (kijken).", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "maken", "maken 的不定式在句末：gaan … maken",
     "De dj's gaan een week lang radio ___ (maken).", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "delen", "delen 的不定式在句末：ga … delen",
     "Ik ga mijn Wrapped met mijn vrienden ___ (delen).", instr="填空", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "判断对错", "Waar", "对：玻璃屋今年在阿纳姆",
     "Het Glazen Huis staat dit jaar in Arnhem. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Niet waar", "错：播放量最高的歌是 Bruno Mars 的 I Just Might",
     "«Moët Dat Nou» is het meest gestreamde nummer van Nederland. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B2", "判断对错", "Waar", "对：荒岛节目决赛在 2027 年 2 月 28 日",
     "De finale van Expeditie Robinson is op 28 februari 2027. Waar of niet waar?", instr="判断", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　深读", "De Lucerna", "NIVEAU B2　Fatbike vanaf 14 en cadeaukaarten plat　电动胖胎车 14 岁起与礼品卡瘫痪")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Fatbike vanaf 14 — en de cadeaukaart ligt plat", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Vrijdag 4 december hakte het kabinet de knoop door: er komt een minimumleeftijd van 14 jaar voor de fatbike. Kinderen van 13 en jonger mogen straks niet meer op een fatbike rijden. Minister Vincent Karremans (Infrastructuur, VVD) nam het besluit.")
f.para("Waarom 14? Vanaf die leeftijd geldt de identificatieplicht — zo kan de politie handhaven. En onderzoek van de Rijksuniversiteit Groningen ligt aan de grens ten grondslag. De fatbike krijgt een aparte voertuigcategorie, met drie kenmerken: banddikte, gewicht en zadelvorm. Een fiets telt als fatbike als hij aan minimaal twee van de drie voldoet. Gemeenten mogen straks ook fatbikevrije zones maken.")
f.para("Het duurt nog even: de invoering vergt een wetswijziging en duurt nog 2,5 tot 3 jaar. Apart traject: een helmplicht voor jongeren tot 18 jaar op e-bikes en fatbikes, beoogd op 1 september 2027. De aanleiding: veel ongevallen, en jongeren zijn oververtegenwoordigd onder de slachtoffers. Het kabinet presenteerde tegelijk een breder verkeersveiligheidsplan: vorig jaar vielen er 759 verkeersdoden.")
f.para("En je cadeaukaart? Sinds woensdagavond 2 december doet hij het niet. Cyberaanval op Intersolve in Woudenberg — het platform achter ruim 80 procent van alle Nederlandse cadeaukaarten, meer dan 800 merken: bol, HEMA, Albert Heijn, VVV, Rituals, Hunkemöller, Wehkamp en H&M. Het platform ging rond 22:00 uur offline; kaarten kunnen niet worden verkocht of ingewisseld, en ook spaar- en loyaliteitsprogramma's liggen plat.")
f.para("Er zijn persoonsgegevens gestolen — hoeveel, is niet bekend. Getroffen klanten zijn rechtstreeks geïnformeerd. De tegoeden zijn volgens Intersolve veilig. Herstart op zijn vroegst na maandag 7 december; het bedrijf bouwt een afgeschermde nieuwe omgeving. Het incident volgt op een week van meer leveranciershacks: op 1 december lekte HEMA-klantdata via reviewleverancier Bazaarvoice (ongeveer 500.000 klanten), en op 2 december werden reserveringsgegevens van restaurants misbruikt via Formitable. De les: één leverancier kan een heel land platleggen.")
f.para("En dinsdag 15 december stemt de Eerste Kamer over het Belastingplan (pagina 1). De Tweede Kamer nam het plan al aan op 12 november, met 76 tegen 74 stemmen. De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen. De VVD-fractie in de Eerste Kamer, met negen senatoren, liet op 17 november al weten vóór te willen stemmen. Als het plan wordt aangenomen, geldt het vanaf 1 januari 2027. Als het wordt verworpen, moet het kabinet opnieuw naar de tekentafel — midden in de kersttijd.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Half december stemt de Eerste Kamer. Daarna is het wachten op Buma (rond 15 januari) en op de fatbike-wet (2,5 tot 3 jaar). En je cadeaukaart? Die werkt weer zodra Intersolve zijn nieuwe omgeving opent — een datum is er nog niet.")
f.head("VOOR WIE IS DIT BELANGRIJK?", 25)
f.para("Voor wie is dit belangrijk? Voor iedereen onder de 14 met een fatbike — en voor hun ouders. Voor iedereen met een cadeaukaart in de la. En voor iedereen die werkt: belasting gaat over je loon. Daarom kijkt heel Nederland naar dinsdag 15 december.")
f.gloss("de minimumleeftijd 最低年龄 · de identificatieplicht 身份证义务 · de helmplicht 头盔义务 · de cyberaanval 网络攻击 · de leverancier 供应商。")
f.end_report()

# col 3: OEFENDATA chart + photo + fatbike box (sequential, measured)
ix = COLX[3]
rows = [
    ("Ik koop een ander cadeau", "41", 164),
    ("Ik wacht tot de kaart het weer doet", "29", 116),
    ("Ik vraag het geld terug", "18", 72),
    ("Ik geef contant geld", "12", 48),
]
cap = "OEFENDATA — verzonnen cijfers om mee te oefenen, geen echte enquête. Vraag: wat doe jij als je cadeaukaart niet werkt? (100 jongeren)"
capcn = "练习数据：虚构数字，仅供练习，非真实调查。"
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　图表（练习数据）", 24, "sans", True, OLIVE)
yy3 += 58
for lab, val, bw in rows:
    p.text(ix + 22, yy3 + 20, lab, 19.5, "serif", True, INK)
    p.text(ix + CW - 22, yy3 + 20, val, 19.5, "sans", True, OLIVE, anchor="end")
    p.rect(ix + 22, yy3 + 30, bw, 18, fill=OLIVE)
    yy3 += 58
yy3 += 14
yy3 = p.para(ix + 22, yy3 + 19, cap, 19, "serif", False, GREY, CW - 44, 1.36)
yy3 = p.para(ix + 22, yy3 + 18.5, capcn, 18.5, "sans", False, GREY, capcn_w, 1.32) + 6
print("P6 chart ends", 200 + ch, "content to", yy3)
iy6 = 200 + ch + 26
image(p, "fietsen.jpg", ix, iy6, CW, 250)
cy6 = caption(p, ix, iy6 + 250, CW, "Fietsers in Amsterdam. Vanaf 14 jaar mag je straks op een fatbike — jonger niet.",
              "Foto: Dersh / Wikimedia Commons — publiek domein")
print("P6 photo ends", cy6)
by6 = cy6 + 26
bt = [
    "1. Dikke banden（粗轮胎）",
    "2. Zwaar gewicht（重量大）",
    "3. Een breed zadel（宽车座）",
    "Minimaal twee van de drie — dan is het een fatbike.",
    "14 jaar: de minimumleeftijd. Helmplicht tot 18 jaar: beoogd 1 september 2027.",
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "DE FATBIKE IN DRIE KENMERKEN", 21, "sans", True, OLIVE)
yy3 += 52
for t in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第6版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("看第 6 版图表（练习数据）回答。")
e.ex("B2", "完成句子", "41", "41 名年轻人买另一份礼物",
     "___ van de 100 jongeren kopen een ander cadeau.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "29", "29 人等礼品卡恢复",
     "___ jongeren wachten tot de kaart het weer doet.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "70", "41 + 29 = 70",
     "Een ander cadeau of wachten: ___ jongeren.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "12", "12 人直接给现金",
     "___ jongeren geven contant geld.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "100", "图表共 100 人：41+29+18+12",
     "De grafiek telt in totaal ___ jongeren.", instr="填空", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("读第 6 版文章，选出正确答案。")
e.ex("B2", "单选", "B", "电动胖胎车最低年龄 14 岁",
     "De minimumleeftijd voor de fatbike is... A. 12 jaar · B. 14 jaar · C. 16 jaar", size=21.5, gap=9)
e.ex("B2", "单选", "B", "符合三项特征中至少两项即为胖胎车",
     "Een fiets is een fatbike als hij aan... A. één kenmerk voldoet · B. minimaal twee kenmerken voldoet · C. alle drie de kenmerken voldoet", size=21.5, gap=9)
e.ex("B2", "单选", "B", "18 岁以下头盔义务拟于 2027 年 9 月 1 日实施",
     "De helmplicht voor jongeren tot 18 jaar is beoogd op... A. 1 januari 2027 · B. 1 september 2027 · C. 1 december 2026", size=21.5, gap=9)
e.ex("B2", "单选", "B", "Intersolve 12 月 2 日下线",
     "Intersolve ging offline op... A. 1 december · B. 2 december · C. 7 december", size=21.5, gap=9)
e.ex("B2", "单选", "A", "参议院 12 月 15 日表决税收计划",
     "De Eerste Kamer stemt over het Belastingplan op... A. 15 december · B. 17 december · C. 15 januari", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("用方框里的词填空。")
e.para("minimumleeftijd · identificatieplicht · helmplicht · leverancier", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "完成句子", "minimumleeftijd", "minimumleeftijd = 最低年龄",
     "De ___ voor de fatbike is 14 jaar.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "identificatieplicht", "identificatieplicht = 身份证义务",
     "Vanaf 14 jaar geldt de ___: je moet je kunnen legitimeren.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "helmplicht", "helmplicht = 头盔义务",
     "De ___ voor jongeren tot 18 jaar komt eraan op 1 september 2027.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "leverancier", "leverancier = 供应商",
     "Intersolve is een ___ van cadeaukaarten voor meer dan 800 merken.", instr="填空", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("把词组成正确的句子。")
e.ex("B2", "造句", "Het kabinet besloot op 4 december.", "主语 + 动词 + 时间",
     "het kabinet / besloot / op 4 december → ___", instr="造句", size=21.5, gap=9)
e.ex("B2", "造句", "De fatbike krijgt een minimumleeftijd van 14 jaar.", "主语 + 动词 + 宾语",
     "de fatbike / krijgt / een minimumleeftijd van 14 jaar → ___", instr="造句", size=21.5, gap=9)
e.ex("B2", "造句", "Intersolve ging op 2 december offline.", "主语 + 动词 + 时间",
     "intersolve / ging / op 2 december offline → ___", instr="造句", size=21.5, gap=9)
e.ex("B2", "造句", "De Eerste Kamer stemt op 15 december.", "主语 + 动词 + 时间",
     "de eerste kamer / stemt / op 15 december → ___", instr="造句", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
