# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　언어", "De Lucerna", "언어 집중 탐구　Drie niveaus, drie gereedschappen　세 단계, 세 가지 도구")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　KERSTWOORDEN", 24)
a.para("De woorden van deze week horen bij afscheid en Kerstmis: uitzwaaien, de kaars, de kerstmarkt en het kaarslicht. Op 6 december zwaaien we Sinterklaas uit: tot volgend jaar! Op 11 december gaan de kaarsen aan in Gouda.", 21.5)
a.para("Een kaars geeft licht in het donker. Op de kerstmarkt koop je kaarsen, cadeaus en lekkers. En kaarslicht is het licht van de kaarsen — zacht, warm en gezellig. Onthoud ook: stemmen is kiezen — je stemt op de Top 2000.", 21.5)
a.bridge("uitzwaaien: 배웅하다; de kaars: 초. de kerstmarkt: 크리스마스 마켓; het kaarslicht: 촛불.")
a.ex("A2", "문장을 완성하기", "uitzwaaien", "uitzwaaien = 배웅하다",
     "Op 6 december gaan wij Sinterklaas ___.", instr="채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하기", "kaars", "kaars = 초",
     "Een ___ geeft licht in het donker.", instr="채우기", size=20.5, gap=10)
a.ex("A2", "하나 고르기", "B", "kerstmarkt는 불빛과 선물이 있는 마켓이에요",
     "«De kerstmarkt» is... A. een liedje · B. een markt met lichtjes en cadeaus · C. een boek", size=20.5, gap=10)
a.ex("A2", "문장을 완성하기", "Kaarslicht", "kaarslicht = 촛불",
     "Gouda bij ___ is een feest van licht.", instr="채우기", size=20.5, gap=10)
a.head("WOORDEN VAN HET JAAR", 24)
a.para("Elk jaar kiezen woordenboeken een woord van het jaar. Cambridge koos human, Collins koos mogging. Oxford maakte de winnaar bekend op 1 december. Wat is jouw Nederlandse woord van 2026?", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　HET PERFECTUM", 24)
b.para("Nederlands vertelt over het verleden met het perfectum: hebben of zijn + voltooid deelwoord. Voorbeelden: «Ik heb gestemd op de Top 2000.» «Wij zijn naar Gouda geweest.» «Flower In A Hurricane is geklommen naar nummer 7.»", 21.5)
b.para("Let op: zijn gebruik je bij gaan, komen, klimmen en blijven — «Ik ben naar Groningen gegaan.» Het voltooid deelwoord eindigt vaak op -d of -t: gestemd, gemaakt, gekeken. Of het is onregelmatig: gezongen, gewonnen, geschreven.", 21.5)
b.bridge("gestemd: 투표했어요; geweest: 가 봤어요; gekeken: 봤어요; gezongen: 불렀어요. 완료형은 이미 일어난 일을 말해요.")
b.ex("B1", "문장을 완성하기", "heb gestemd", "stemmen의 현재완료: heb gestemd",
     "Ik ___ (stemmen) op de Top 2000.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하기", "zijn geweest", "gaan의 현재완료: zijn geweest",
     "Wij ___ (gaan) naar Gouda.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하기", "is geklommen", "klimmen은 zijn과 함께: is geklommen",
     "Flower In A Hurricane ___ (klimmen) naar nummer 7.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "하나 고르기", "B", "heb gestemd는 현재완료예요",
     "«Heb gestemd» is... A. de verleden tijd · B. het perfectum · C. de toekomst", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　DE LIJDENDE VORM", 24)
c.para("De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen. In de lijdende vorm zeg je: «Het plan wordt aangenomen.» «Het plan wordt verworpen.» «De boom wordt ontstoken.»", 21.5)
c.para("De lijdende vorm is: worden + voltooid deelwoord. In het perfectum: «Het plan is aangenomen.» Wie doet het? Dat staat er niet bij — de nadruk ligt op het plan, niet op de Kamer.", 21.5)
c.bridge("aannemen: 통과시키다; verwerpen: 부결하다; wijzigen: 수정하다. 수동태: wordt aangenomen은 통과되다예요.", w=370)
c.ex("B2", "문장을 완성하기", "aangenomen", "aannemen의 수동태 과거분사: aangenomen",
     "Het plan wordt ___ door de Eerste Kamer.", instr="채우기", size=20.5, gap=10)
c.ex("B2", "하나 고르기", "B", "wordt aangenomen은 수동태예요",
     "«Het plan wordt aangenomen» is... A. actief · B. passief (lijdende vorm) · C. een vraag", size=20.5, gap=10)
c.ex("B2", "문장을 완성하기", "wordt", "worden의 현재형: wordt",
     "De boom ___ ontstoken rond 19:50 uur.", instr="채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하기", "verworpen", "verwerpen의 수동태 과거분사: verworpen",
     "Als de Eerste Kamer nee zegt, wordt het plan ___.", instr="채우기", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik stem voor de Top 2000.»", "→ Je stemt op een liedje of een lijst: «Ik stem op de Top 2000.» Vóór stem je bij een voorstel of een plan.", "op은 노래/차트에, vóór는 제안에 써요."),
    ("«Ik ga naar de markt in Haarlem.»", "→ In december bedoel je: «Ik ga naar de kerstmarkt in Haarlem.»", "12월엔 kerstmarkt지, markt가 아니에요."),
    ("«De boom wordt ontsteken.»", "→ Het voltooid deelwoord is ontstoken: «De boom wordt ontstoken.»", "ontsteken의 과거분사는 ontstoken이에요."),
    ("«Als de Eerste Kamer nee zegt, het plan valt.»", "→ Na de als-zin staat het werkwoord vooraan: «... valt het plan.»", "als 절 뒤엔 동사가 맨 앞에 와요."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　자주 틀리는 부분", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«kaarslicht» betekent: het licht van kaarsen in het donker."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("kaarslicht = 촛불: 어둠 속 초의 빛.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　이번 주 단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "kaarslicht = 촛불: 어둠 속 초의 빛.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Sanne en ik leer Nederlands. Maandag stem ik op de Top 2000: mijn nummer één is Bohemian Rhapsody. Vrijdag kijk ik naar Gouda bij Kaarslicht — de boom gaat rond 19:50 uur aan!» — Sanne (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.8."
dt_zh = "실제 편지와 최고의 작문을 받지 못했어요. 예시를 싣고, VOL.8을 약속해요."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("편집부 예시 편지예요. 여러분의 편지를 보내 주세요. VOL.8에 실어요!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "편집부 예시 편지예요. 여러분의 편지를 보내 주세요. VOL.8에 실어요!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo (W47: every page carries a public-domain image) ----
ix7, iw7 = span_x(0, 2)
image(p, "boeken.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Boeken in een boekwinkel. In december leest heel Nederland — en zingt mee met de Top 2000.",
              "Foto: Cristina Gottardi / Unsplash — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　이번 주 문장(이 호 기사에서 그대로 가져왔어요)", 27, "sans", True, OLIVE)
quotes = [
    ("«Op maandag 7 december om 17:00 uur hoor je de top 10 van de Top 2000 op NPO Radio 2»", "12월 7일 월요일 17:00에 Top 2000 톱 10을 들을 수 있어요.", "1쪽"),
    ("«Stemmen kan tot 16:00 uur — dan sluit de stemming»", "투표는 16:00에 마감돼요.", "1쪽"),
    ("«Op 6 december zwaaien we Sinterklaas uit: tot volgend jaar!»", "12월 6일에 신터클라스를 배웅해요.", "7쪽"),
    ("«De boom is een geschenk van de Noorse zusterstad Kongsberg, 20 tot 30 meter hoog»", "이 나무는 노르웨이 자매 도시 콩스베르그의 선물이에요.", "3쪽"),
    ("«PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten»", "PSV는 홈에서 고 어헤드 이글스를 4–0으로 이기고 32점으로 선두예요.", "4쪽"),
    ("«De 3voor12 Award 2026, de juryprijs voor het beste Nederlandse album, ging naar Elmer — voor het album MAN, OH MAN!»", "2026년 대상은 Elmer에게 돌아갔어요.", "5쪽"),
    ("«De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen»", "상원은 법안을 통과시키거나 부결할 수만 있어요.", "6쪽"),
    ("«Wie werkt, betaalt belasting over het loon»", "일하는 사람은 월급에 세금을 내요.", "6쪽"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　다음 호 예고(VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Maandag 14 december hoor je de hele Top 2000-lijst — en dinsdag 15 december stemt de Eerste Kamer over het Belastingplan. Verder: jullie brieven en de beste teksten van pagina 8. En de kerstvakantie begint op zaterdag 19 december. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
