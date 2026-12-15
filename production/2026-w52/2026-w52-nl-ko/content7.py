# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　언어", "De Lucerna", "언어 집중　Drie niveaus, drie gereedschappen　세 등급, 세 가지 도구")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　KERSTWOORDEN", 24)
a.para("Drie woorden van deze week. Gourmetten: aan tafel je eigen pannetje bakken. «Met Kerstmis gaan we gourmetten.» De kerststol: brood met vruchten en amandelspijs. «Er ligt een kerststol op tafel.» En sterretjes: klein F1-vuurwerk dat vonken geeft. «Sterretjes mogen nog wel.»", 21.5)
a.bridge("gourmetten 각자 작은 냄비에 굽기; de kerststol 크리스마스 과일·아몬드 빵; sterretjes 스파클러.")
a.ex("A2", "문장 완성", "gourmetten", "gourmetten = 각자 작은 냄비에 굽기",
     "Met Kerstmis gaan we ___ aan tafel.", instr="빈칸", size=20.5, gap=6)
a.ex("A2", "문장 완성", "kerststol", "kerststol = 크리스마스 과일·아몬드 빵",
     "Er ligt een ___ op tafel, met amandelspijs.", instr="빈칸", size=20.5, gap=6)
a.ex("A2", "객관식", "B", "sterretjes는 아직 허용되는 F1 폭죽",
     "Sterretjes zijn... A. verboden vuurwerk · B. F1-vuurwerk dat nog mag · C. een soort koekje", size=20.5, gap=6)
a.head("HET WOORD VAN HET JAAR", 24)
a.para("Elk jaar kiest Van Dale een Woord van het Jaar. Dit jaar kiest de redactie zelf — er is geen stemming door het publiek. Het woord wordt bekend op dinsdag 15 december. 【TO-FILL T3 — Van Dale Woord van het Jaar 2026, 15 december】", 21.5)
a.ex("A2", "객관식", "C", "Van Dale 올해의 단어는 12월 15일 발표",
     "Het Woord van het Jaar wordt bekend op... A. 7 december · B. 14 december · C. 15 december", size=20.5, gap=6)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　RANGTELWOORDEN", 24)
b.para("Een rangtelwoord zegt op welke plek iets staat: eerste, tweede, derde. «Bohemian Rhapsody» staat op de eerste plek, «Piano Man» op de tweede en «Jolene» op de tiende. En nummer 2000? Dat is de tweeduizendste plek — de laatste van de lijst.", 21.5)
b.para("Let op de vorm: 1 tot 19 krijgen -de (vierde, vijfde, tiende), behalve eerste, derde en achtste. Vanaf 20 krijg je -ste: twintigste, honderdste, tweeduizendste. Ook dagen: Eerste Kerstdag en Tweede Kerstdag.", 21.5)
b.bridge("rangtelwoord 서수: eerste 첫째, tweede 둘째, tiende 열째, tweeduizendste 이천째.")
b.ex("B1", "문장 완성", "eerste", "1의 서수: eerste",
     "«Bohemian Rhapsody» staat op de ___ plek. (1)", instr="빈칸", size=20.5, gap=10)
b.ex("B1", "문장 완성", "tiende", "10의 서수: tiende",
     "«Jolene» staat op de ___ plek. (10)", instr="빈칸", size=20.5, gap=10)
b.ex("B1", "문장 완성", "tweede", "2의 서수: tweede",
     "Zaterdag 26 december is ___ Kerstdag. (2)", instr="빈칸", size=20.5, gap=10)
b.ex("B1", "객관식", "C", "2000의 서수는 tweeduizendste",
     "De 2000e plek is de... A. tweeduizendde · B. tweeduizende · C. tweeduizendste", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ALS-ZINNEN", 24)
c.para("Een als-zin is een voorwaarde: «Als het vuurwerkverbod werkt, wordt oudjaar rustiger.» «Als je een plaat aanvraagt, doneer je ook.» «Als de Top 2000 begint, zing ik mee.»", 21.5)
c.para("Let op de woordvolgorde: na de als-zin staat het werkwoord vooraan in de hoofdzin. Niet: «Als het verbod werkt, oudjaar wordt rustiger.» Maar: «Als het verbod werkt, wordt oudjaar rustiger.»", 21.5)
c.bridge("als 만약; als 절 뒤에는 주절 동사가 맨 앞에 옵니다.", w=370)
c.ex("B2", "문장 완성", "wordt", "worden 현재형: wordt",
     "Als het verbod werkt, ___ (worden) oudjaar rustiger.", instr="빈칸", size=20.5, gap=10)
c.ex("B2", "문장 완성", "doneer", "doneren + 주어 도치: doneer je",
     "Als je een plaat aanvraagt, ___ (doneren) je ook.", instr="빈칸", size=20.5, gap=10)
c.ex("B2", "문장 완성", "zing", "zingen + 주어 도치: zing ik",
     "Als de Top 2000 begint, ___ (zingen) ik mee.", instr="빈칸", size=20.5, gap=10)
c.ex("B2", "객관식", "B", "als 절 뒤 주절 동사는 맨 앞",
     "In «Als het regent, blijf ik thuis» staat het werkwoord in de hoofdzin... A. aan het einde · B. vooraan (na de als-zin) · C. in het midden", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik luister de Top 2000.»", "→ Je luistert naar iets: «Ik luister naar de Top 2000.»", "luisteren 뒤에는 naar: luisteren naar de radio."),
    ("«Als het verbod werkt, oudjaar wordt rustiger.»", "→ «... wordt oudjaar rustiger.» (werkwoord vooraan)", "als 절 뒤 동사는 맨 앞: wordt oudjaar."),
    ("«Ik heb op «Jolene» gestemd.»", "→ Dat klopt! Stemmen doe je op een liedje.", "stemmen 뒤에는 op: stemmen op een liedje."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　오류 클리닉", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«het Glazen Huis» betekent: de glazen radiostudio van Serious Request, waar dj\u2019s een week radio maken voor een goed doel."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("het Glazen Huis = 유리집: Serious Request 유리 스튜디오, 1주일 방송·모금.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　이번 주 단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "het Glazen Huis = 유리집: Serious Request 유리 스튜디오, 1주일 방송·모금.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Joris en ik leer Nederlands. Vrijdag om middernacht hoor ik het eerste liedje van de Top 2000. Mijn nummer één is Bohemian Rhapsody — en met Kerstmis gaan wij gourmetten!» — Joris (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.10."
dt_zh = "실제 편지가 없어 예시 편지를 싣습니다. 약속은 VOL.10으로 미룹니다."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("예시 편지입니다. 투고 환영, VOL.10에 싣습니다!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "예시 편지입니다. 투고 환영, VOL.10에 싣습니다!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo ----
ix7, iw7 = span_x(0, 2)
image(p, "boeken.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Boeken in een boekwinkel. In december leest heel Nederland — en zingt mee met de Top 2000.",
              "Foto: Cristina Gottardi / Unsplash — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　이번 주 문장(이번 호 기사에서 그대로)", 27, "sans", True, OLIVE)
quotes = [
    ("«Nederland luistert de kerst door.»", "네덜란드는 라디오를 들으며 크리스마스를 보낸다.", "Pagina 1"),
    ("«Donderdag 24 december om 20:00 uur sluit het Glazen Huis in Arnhem.»", "12월 24일 목요일 20:00, 아른헴의 유리집이 문을 닫는다.", "Pagina 1"),
    ("«Vrijdag 25 december is het Eerste Kerstdag en zaterdag 26 december Tweede Kerstdag.»", "12월 25일 금요일은 크리스마스 첫째 날, 26일 토요일은 둘째 날이다.", "Pagina 2"),
    ("«Maandag 21 december is de kortste dag van het jaar.»", "12월 21일 월요일은 1년 중 가장 짧은 날이다.", "Pagina 2"),
    ("«Bovenaan staat opnieuw «Bohemian Rhapsody» van Queen — voor de 23e keer.»", "Queen의 Bohemian Rhapsody가 다시 맨 위 — 23번째이다.", "Pagina 3"),
    ("«FC Groningen – Feyenoord werd 6–5.»", "흐로닝언 대 페예노르트는 6–5가 되었다.", "Pagina 4"),
    ("«December is donker, maar er is genoeg te doen.»", "12월은 어둡지만 할 일이 많다.", "Pagina 5"),
    ("«Alleen F1-vuurwerk: het lichtste vuurwerk, zoals sterretjes, knalerwten, trektouwtjes en kleine fonteintjes.»", "F1 폭죽만: 스파클러, 스냅 완두, 당김 끈, 작은 분수 폭죽 같은 가장 가벼운 폭죽.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 14, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 13, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　다음 호 예고 (VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Volgende week: de finale van het NK schaatsen op maandag 28 december, de eindstand van Serious Request, het einde van de Top 2000 op oudejaarsavond en de eerste oudejaarsavond zonder consumentenvuurwerk. En jullie brieven en de beste teksten van pagina 8. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
