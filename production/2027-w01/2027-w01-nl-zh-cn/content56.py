# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　青年", "De Lucerna", "NIVEAU B1　Wie is de Mol? en een droge januari　谁是鼹鼠与无酒精一月")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Zaterdag gaat het raden door", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Zaterdag 9 januari om 20:30 uur is op NPO 1 de tweede aflevering van het 27e seizoen van «Wie is de Mol?». Vorige week zaterdag, 2 januari, begon het seizoen. Tien kandidaten reizen samen en doen opdrachten voor geld. Maar één van hen is de Mol: die persoon saboteert de opdrachten in het geheim. Rik van de Westelaken is de presentator.")
f.para("Dit seizoen speelt in Engeland: van Londen via Brighton en de zuidkust naar Cornwall. De Mol heeft de codenaam «0027» — een knipoog naar James Bond, want het is seizoen 27. De tien kandidaten zijn Alkan Çöklü, Eva Laurenssen, Frank van Leeuwen, Isabelle Kafando, Jade Olieberg, Kim Kötter, Margôt Ros, René van Meurs, Stefan de Vries en Tom van 't Einde.")
f.para("Wie viel er in de eerste aflevering af? 【TO-FILL T5 — afvaller eerste aflevering Wie is de Mol?, 2 januari, NPO 1】 Na elke aflevering is er «MolTalk», dit jaar met nieuwe presentatoren: Geraldine Kemper en Quinty Misiedjan. Daar schuift de afvaller aan en praten fans over hints: kleine aanwijzingen in beeld of geluid.")
f.para("En dan de goede voornemens. In januari is het Dry January: een maand geen alcohol. In Nederland heet de actie IkPas — «ik pas» betekent: ik sla over, ik doe niet mee met drinken. Studenten kunnen in heel Nederland meedoen, met een gratis app. Voor veel jongeren is het een test: lukt het een maand zonder bier op feestjes?")
f.para("Voornemens zijn makkelijk te maken en moeilijk vol te houden. Maak je voornemen klein en concreet. Niet «ik ga gezonder leven», maar «ik drink in januari geen alcohol» of «ik loop elke dag tien minuten». Klein beginnen werkt beter dan groot beloven.")
f.para("Zo ziet de jongerenweek eruit: maandag weer naar school of college, zaterdagavond raden wie de Mol is, en de hele maand januari proberen om een voornemen vol te houden. Op sociale media gaat het raden de hele week door: wie verdacht jij na aflevering 1?")
f.para("Tip: schrijf na elke aflevering je verdenking op, met één reden. Aan het einde van het seizoen zie je of je goed zat — of dat de Mol je de hele tijd voor de gek hield.")
f.para("Tien mensen, één Mol. Wie een opdracht saboteert, valt op; wie te goed speelt, valt ook op. Daarom is raden zo moeilijk — en zo leuk om naar te kijken met vrienden, elk met een eigen verdenking.")
f.para("Ook studenten beginnen weer: colleges, tentamens en deadlines. Januari is voor veel studenten een maand van studeren én een voornemen volhouden. Een maand zonder alcohol helpt dan ook bij het leren — zeggen de studenten zelf.")
f.head("JONGEREN EN JANUARI", 25)
f.para("Kiezen is lastig: zaterdagavond «Wie is de Mol?», zondag schaatsen en Feyenoord–PSV — en maandag weer vroeg op. Vraag het je vrienden: wie is volgens hen de Mol?")
f.box("ZO DOE JE MEE", [
    ("1. Kijk zaterdag 20:30 uur naar Wie is de Mol?（周六晚看节目）", "serif", False, INK, 21, 1.36),
    ("2. Schrijf je verdenking op: wie is de Mol?（写下你的怀疑）", "serif", False, INK, 21, 1.36),
    ("3. Kies één klein voornemen voor januari（选一个小决心）", "serif", False, INK, 21, 1.36),
    ("4. Houd het vol tot 31 januari（坚持到1月31日）", "serif", False, INK, 21, 1.36),
])
f.gloss("de Mol 鼹鼠（节目中的卧底） · saboteren 暗中破坏 · de hint 线索 · de verdenking 怀疑 · volhouden 坚持。")
f.end_report()

ix = COLX[3]
facts = ["Wie is de Mol?, seizoen 27: aflevering 2 op zaterdag 9 januari, 20:30 uur, NPO 1.",
         "Tien kandidaten, één Mol met codenaam «0027», in Engeland.",
         "MolTalk na de aflevering, met Geraldine Kemper en Quinty Misiedjan.",
         "Dry January / IkPas: een maand geen alcohol, ook voor studenten."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat is jouw voornemen voor januari — en wie is volgens jou de Mol? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("你一月的决心是什么——你觉得谁是鼹鼠？写两句荷兰语寄来。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　说说你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "你一月的决心是什么——你觉得谁是鼹鼠？写两句荷兰语寄来。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "londen-sneeuw.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Sneeuw in Londen (archiefbeeld). Het seizoen van «Wie is de Mol?» speelt in Engeland: Londen, Brighton en Cornwall.",
              "Foto: Nationaal Archief — CC0")
print("P5 col3 ends", cy5)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第5版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("读第 5 版文章，选出正确答案。")
e.ex("B1", "单选", "B", "第二集 1 月 9 日周六 20:30",
     "Aflevering 2 van «Wie is de Mol?» is op... A. vrijdag 8 januari · B. zaterdag 9 januari om 20:30 uur · C. maandag 4 januari", size=20, gap=8)
e.ex("B1", "单选", "C", "本季在英格兰拍摄",
     "Dit seizoen speelt in... A. Nederland · B. België · C. Engeland", size=20, gap=8)
e.ex("B1", "单选", "A", "十位候选人、一名鼹鼠",
     "Er zijn... A. tien kandidaten en één Mol · B. tien Mollen · C. 27 kandidaten", size=20, gap=8)
e.ex("B1", "单选", "B", "IkPas 意为我跳过（不喝酒）",
     "«Ik pas» betekent hier... A. ik loop snel · B. ik sla over, ik drink niet mee · C. ik betaal", size=20, gap=8)
e.ex("B1", "单选", "A", "MolTalk 新主持人 Geraldine 与 Quinty",
     "MolTalk heeft dit jaar... A. nieuwe presentatoren · B. geen presentatoren · C. dezelfde presentatoren", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("用方框里的词填空。")
e.para("Mol · saboteren · hint · verdenking · volhouden · raden", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "完成句子", "Mol", "Mol = 节目中的卧底",
     "Eén kandidaat is de ___ en saboteert in het geheim.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "hint", "hint = 线索",
     "In MolTalk praten fans over elke ___ in beeld.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "verdenking", "verdenking = 怀疑",
     "Schrijf na elke aflevering je ___ op.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "raden", "raden = 猜",
     "De kandidaten moeten ___ wie de Mol is.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "volhouden", "volhouden = 坚持",
     "Een voornemen maken is makkelijk; het ___ is moeilijk.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "saboteren", "saboteren = 暗中破坏",
     "De Mol probeert de opdrachten te ___.", instr="填空", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("用 gaan + 不定式说将来，不定式在句末。")
e.ex("B1", "完成句子", "kijken", "kijken 的不定式在句末：ga … kijken",
     "Ik ga zaterdag naar «Wie is de Mol?» ___ (kijken).", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "raden", "raden 的不定式在句末：gaan … raden",
     "Wij gaan de hele week ___ (raden) wie de Mol is.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "drinken", "drinken 的不定式在句末：ga … drinken",
     "In januari ga ik geen alcohol ___ (drinken).", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "beginnen", "beginnen 的不定式在句末：gaat … beginnen",
     "Maandag gaat de school weer ___ (beginnen).", instr="填空", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "判断对错", "Waar", "对：Mol 代号 0027，呼应第 27 季",
     "De codenaam van de Mol is «0027». Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B1", "判断对错", "Niet waar", "错：第一集 1 月 2 日、第二集 1 月 9 日",
     "Aflevering 2 is de eerste aflevering van het seizoen. Waar of niet waar?", instr="判断", size=20, gap=8)
e.ex("B2", "判断对错", "Waar", "对：路线伦敦—布莱顿—康沃尔",
     "De route loopt van Londen via Brighton naar Cornwall. Waar of niet waar?", instr="判断", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　深读", "De Lucerna", "NIVEAU B2　Januari in cijfers: loon, zorg en zon　用数字看一月")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Wat verandert er in je portemonnee?", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Op 1 januari veranderen in Nederland elk jaar bedragen en regels. Je ziet ze in januari terug op je loonstrook, je zorgpolis en je toeslagbericht. Dit jaar zijn er drie grote veranderingen: het minimumloon, de zorg en de zonnestroom.")
f.para("Het minimumuurloon voor volwassenen van 21 jaar en ouder is vanaf 1 januari 15,29 euro bruto per uur. In de tweede helft van 2026 was dat 14,99 euro. Jongeren gaan er extra op vooruit: hun loon is een percentage van het volwassen loon, en dat percentage stijgt voor 16- tot en met 20-jarigen. Een 19-jarige krijgt nu 75 procent: 11,47 euro per uur. De grafiek hiernaast toont de bedragen per leeftijd.")
f.para("In de zorg stijgt het verplichte eigen risico van 385 naar 400 euro per jaar. Het eigen risico is het bedrag dat je eerst zelf betaalt voordat de basisverzekering de kosten vergoedt. Voor de huisarts geldt het niet, en kinderen onder de 18 betalen het ook niet. De maximale zorgtoeslag voor een alleenstaande stijgt naar 140 euro per maand.")
f.para("Wie zonnepanelen heeft, merkt een derde verandering: salderen stopt op 1 januari 2027. Stroom die je teruglevert aan het net kun je niet meer wegstrepen tegen stroom die je gebruikt. Tot 2030 krijg je minstens 50 procent van het kale leveringstarief als vergoeding. Eigen stroom direct zelf gebruiken wordt dus belangrijker.")
f.para("En dan de terugblik van pagina 1: hoe was de eerste oudejaarsavond zonder eigen vuurwerk, met alleen sterretjes en professionele shows? 【TO-FILL T1 — verloop eerste oudejaarsavond zonder eigen vuurwerk, 1 januari, gemeenten/politie】")
f.para("Niet elk cijfer is zeker. De gemiddelde zorgpremie van ongeveer 169 euro per maand is een raming van het kabinet; je eigen polis kan afwijken. In deze krant staat daarom bij elk cijfer of het vastgesteld is of een raming — reken altijd na met je eigen papieren.")
f.para("Voor jongeren is het jeugdloon het belangrijkste nieuws: wie 19 jaar is en in een supermarkt of café werkt, verdient per uur meer dan vorig jaar.")
f.para("De reiskostenvergoeding blijft 0,25 euro per kilometer onbelast, met terugwerkende kracht vanaf 1 januari 2026 (Belastingplan 2027), ook in 2027; in 2025 was het 0,23 euro. Wie met de auto naar het werk rijdt, merkt dat op de loonstrook.")
f.para("En de zorgpolis kiezen kan nog: wie voor 31 december de oude polis opzegde, heeft tot 1 februari om een nieuwe te kiezen, die terugwerkt tot 1 januari. Vergelijk dus rustig, maar vergeet de datum niet.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Deze week: de eerste loonstrook met het nieuwe minimumloon, de eerste zorgpolis met 400 euro eigen risico — en de vraag hoe de vuurwerkvrije jaarwisseling voelde.")
f.head("VOOR WIE IS DIT BELANGRIJK?", 25)
f.para("Voor iedereen met een baan, een zorgverzekering of zonnepanelen — en vooral voor jongeren met een bijbaan, die er het meest op vooruitgaan.")
f.para("Rekenvoorbeeld: een 19-jarige die tien uur per week werkt, verdient nu 114,70 euro per week bruto. Vorig jaar was dat 89,90 euro. Dat verschil zie je meteen op je loonstrook.")
f.gloss("het minimumloon 最低工资 · bruto 税前 · het eigen risico 自付额 · de zorgtoeslag 医疗补贴 · salderen 净计量抵扣。")
f.end_report()

ix = COLX[3]
rows = [
    ("21 jaar en ouder", "15,29", 352),
    ("20 jaar (87,5%)", "13,38", 308),
    ("19 jaar (75%)", "11,47", 264),
    ("18 jaar (62,5%)", "9,56", 220),
]
cap = "Echte cijfers: minimumuurloon vanaf 1 januari 2027, bruto per uur. Volwassenen 15,29 euro (was 14,99); jongeren krijgen een hoger percentage. (bron: Rijksoverheid)"
capcn = "真实数据：2027年1月起最低时薪（税前），成人15.29欧元。"
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　图表", 24, "sans", True, OLIVE)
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
image(p, "binnenhof.jpg", ix, iy6, CW, 250)
cy6 = caption(p, ix, iy6 + 250, CW, "Het Binnenhof in Den Haag in 1934 (archiefbeeld). In Den Haag worden de bedragen voor loon, zorg en toeslagen vastgesteld.",
              "Foto: Berit Wallenberg, via Wikimedia Commons — publiek domein")
print("P6 photo ends", cy6)
by6 = cy6 + 26
bt = [
    "Minimumloon 21+: 15,29 euro bruto per uur（成人最低时薪）.",
    "Eigen risico zorg: 400 euro per jaar（医疗自付额）.",
    "Zorgtoeslag alleenstaande: maximaal 140 euro per maand.",
    "Salderen van zonnestroom stopt op 1 januari 2027.",
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "JANUARI: WAT VERANDERT ER?", 21, "sans", True, OLIVE)
yy3 += 52
for t in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　第6版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("看第 6 版图表回答。")
e.ex("B2", "完成句子", "15,29", "成人最低时薪 15.29 欧元",
     "Het minimumuurloon vanaf 21 jaar is ___ euro bruto.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "13,38", "20 岁时薪 13.38 欧元",
     "Een 20-jarige krijgt ___ euro per uur.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "11,47", "19 岁时薪 11.47 欧元",
     "Een 19-jarige krijgt ___ euro per uur.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "75", "19 岁为成人最低工资的 75%",
     "Een 19-jarige krijgt ___ procent van het volwassen loon.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "14,99", "2026 年下半年成人时薪 14.99 欧元",
     "Vorig jaar was het minimumuurloon ___ euro.", instr="填空", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("读第 6 版文章，选出正确答案。")
e.ex("B2", "单选", "B", "医疗自付额从 385 涨到 400 欧元",
     "Het eigen risico stijgt naar... A. 385 euro · B. 400 euro · C. 140 euro", size=21.5, gap=9)
e.ex("B2", "单选", "A", "单人医疗补贴最高每月 140 欧元",
     "De maximale zorgtoeslag voor een alleenstaande is... A. 140 euro per maand · B. 400 euro · C. 15,29 euro", size=21.5, gap=9)
e.ex("B2", "单选", "B", "太阳能净计量 2027 年 1 月 1 日停止",
     "Salderen van zonnestroom stopt op... A. 31 december 2026 · B. 1 januari 2027 · C. 1 juli 2027", size=21.5, gap=9)
e.ex("B2", "单选", "C", "平均保费 169 欧元是政府估算、非确定数",
     "De gemiddelde premie van 169 euro is... A. voor iedereen gelijk · B. een boete · C. een raming van het kabinet", size=21.5, gap=9)
e.ex("B2", "单选", "A", "自付额不适用于家庭医生和 18 岁以下",
     "Het eigen risico geldt niet voor... A. de huisarts · B. het ziekenhuis · C. medicijnen", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("用方框里的词填空。")
e.para("minimumloon · eigen risico · zorgtoeslag · raming", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "完成句子", "minimumloon", "minimumloon = 最低工资",
     "Het ___ voor volwassenen is 15,29 euro per uur.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "eigen risico", "eigen risico = 自付额",
     "Je betaalt eerst zelf: dat is het ___.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "zorgtoeslag", "zorgtoeslag = 医疗补贴",
     "Wie weinig verdient, krijgt ___ van de overheid.", instr="填空", size=21.5, gap=9)
e.ex("B2", "完成句子", "raming", "raming = 估算",
     "169 euro premie is een ___, geen vast bedrag.", instr="填空", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("把词组成正确的句子。")
e.ex("B2", "造句", "Het minimumloon stijgt in januari.", "主语 + 动词 + 时间",
     "het minimumloon / stijgt / in januari → ___", instr="造句", size=21.5, gap=9)
e.ex("B2", "造句", "Jongeren krijgen een hoger percentage.", "主语 + 动词 + 宾语",
     "jongeren / krijgen / een hoger percentage → ___", instr="造句", size=21.5, gap=9)
e.ex("B2", "造句", "Salderen stopt op 1 januari.", "主语 + 动词 + 时间",
     "salderen / stopt / op 1 januari → ___", instr="造句", size=21.5, gap=9)
e.ex("B2", "造句", "Controleer je eerste loonstrook.", "祈使句",
     "controleer / je eerste loonstrook → ___", instr="造句", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
