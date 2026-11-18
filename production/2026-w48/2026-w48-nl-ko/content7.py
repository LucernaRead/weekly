# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　언어", "De Lucerna", "언어에 집중　Drie niveaus, drie gereedschappen　세 단계, 세 가지 도구")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　VOETBALWOORDEN", 24)
a.para("De woorden van deze week horen bij het voetbal: de klassieker, de groepsfase, thuis en uit. De klassieker is Feyenoord tegen Ajax: de grootste wedstrijd van Nederland. De groepsfase is de eerste ronde van de Champions League.", 21.5)
a.para("En thuis en uit: Feyenoord speelt thuis in De Kuip, PSV speelt uit in Madrid. Wie thuis speelt, speelt in zijn eigen stadion. Onthoud ook: de schoen staat klaar voor Sinterklaas.", 21.5)
a.bridge("de klassieker 네덜란드 더비; de groepsfase 조별 리그; thuis 홈; uit 원정.", w=381.25)  # width scan (sans 20.5): band 357.5–382.5 wraps to the same 2 lines with 小组赛阶段 whole; 370 is the band middle. W47 fix3 D7's CW-35 (387.5) splits 小组赛阶段 (小 / 组赛阶段).
a.ex("A2", "문장 완성", "klassieker", "de klassieker = 네덜란드 더비",
     "Feyenoord – Ajax heet de ___.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장 완성", "uit", "uit = 원정",
     "PSV speelt dinsdag ___ in Madrid.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "객관식", "B", "네덜란드 더비는 페예노르트–아약스예요",
     "«De klassieker» is... A. een boek · B. de wedstrijd Feyenoord – Ajax · C. een liedje", size=20.5, gap=10)
a.ex("A2", "문장 완성", "speelt", "spelen의 현재형 단수: speelt",
     "Feyenoord ___ (spelen) thuis in De Kuip.", instr="빈칸 채우기", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　DE VERLEDEN TIJD", 24)
b.para("Nederlands vertelt over het verleden met de verleden tijd: spelen wordt speelde, winnen wordt won, verliezen wordt verloor, maken wordt maakte. Voorbeeld: «PSV won met 2–5 van Cambuur.» «Feyenoord verloor met 5–3 bij Heerenveen.»", 21.5)
b.para("Let op: sommige werkwoorden zijn onregelmatig — winnen/won, verliezen/verloor. Andere zijn regelmatig: spelen/speelde, maken/maakte. Oefen met de uitslagen van deze week.", 21.5)
b.bridge("speelde 경기를 했다; won 이겼다; verloor 졌다; maakte 골을 넣었다. 과거형은 이미 일어난 일을 말한다.")
b.ex("B1", "문장 완성", "won", "winnen 과거형: won",
     "PSV ___ (winnen) met 2–5 van Cambuur.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장 완성", "verloor", "verliezen의 과거형: verloor",
     "Feyenoord ___ (verliezen) met 5–3 bij Heerenveen.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장 완성", "speelde", "spelen 과거형: speelde",
     "Ajax ___ (spelen) 2–2 tegen Twente.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "객관식", "B", "won은 winnen의 과거형이에요",
     "«Won» is de verleden tijd van... A. spelen · B. winnen · C. verliezen", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　BIJZINNEN MET OMDAT", 24)
c.para("Met «omdat» zeg je waarom iets gebeurt: «Feyenoord speelt drie keer in De Kuip, omdat het drie thuiswedstrijden heeft.» «Sinterklaas komt 's nachts, omdat de kinderen dan slapen.» De bijzin met «omdat» staat achteraan; het werkwoord staat dan helemaal achteraan in de bijzin.", 21.5)
c.para("Voorbeeld: «Ik zet mijn schoen, omdat ik een cadeautje wil.» «Het feest verandert, omdat mensen anders vieren.» Een omdat-zin is geen vraag — het is een reden: dit gebeurt, omdat dat.", 21.5)
c.bridge("omdat 왜냐하면; omdat ik een cadeautje wil 선물을 원하기 때문에; omdat het drie thuiswedstrijden heeft 홈 경기가 세 번 있기 때문에.", w=353.75)  # width scan (sans 20.5): 350–400 wraps to 4 lines with a 2–3-char tail (比赛。 at 370); 405+ leaves a lone 。 on line 4. Same height (4 lines), no layout shift.
c.ex("B2", "문장 완성", "omdat", "omdat = ~이기 때문에",
     "Feyenoord speelt drie keer in De Kuip, ___ het drie thuiswedstrijden heeft.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "객관식", "B", "omdat 절은 이유를 나타내지, 의문이 아니에요",
     "«Ik zet mijn schoen, omdat ik een cadeautje wil» is... A. een vraag · B. een reden · C. een bevel", size=20.5, gap=10)
c.ex("B2", "문장 완성", "wil", "동사는 omdat 절 끝에 와요: wil",
     "Ik zet mijn schoen, omdat ik een cadeautje ___.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장 완성", "heeft", "omdat 절에서는 heeft가 맨 끝에 와요",
     "Feyenoord speelt drie keer in De Kuip, omdat het drie thuiswedstrijden ___.", instr="빈칸 채우기", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«De Klassieker speelt zondag.»", "→ Fout: de Klassieker is een wedstrijd, geen speler: «Feyenoord speelt zondag de Klassieker.»", "더비는 경기예요, 선수가 아니에요."),
    ("«Ik zet een schoen.»", "→ «De schoen zetten» vraagt een bezittelijk woord: «Ik zet mijn schoen.»", "mijn schoen = 내 신발이에요."),
    ("«PSV winnen met 2–5.»", "→ De verleden tijd van winnen is won: «PSV won met 2–5.»", "winnen의 과거형은 won이에요."),
    ("«Omdat het regent, ik blijf thuis.»", "→ Na de omdat-zin staat het werkwoord vooraan: «... blijf ik thuis.»", "omdat 절 뒤에서는 본절 동사가 맨 앞에 와요: blijf ik thuis."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　실수 클리닉", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«de klassieker» betekent: de wedstrijd tussen Feyenoord en Ajax. Het is de grootste wedstrijd van Nederland."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("klassieker = 네덜란드 더비: 페예노르트 대 아약스, 네덜란드에서 가장 큰 경기.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　이번 주 단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "klassieker = 네덜란드 더비: 페예노르트 대 아약스, 네덜란드에서 가장 큰 경기.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Anna en ik leer Nederlands. Dinsdag kijk ik naar Feyenoord tegen FC Porto — en zondag naar de Klassieker. Daarna zet ik mijn schoen!» — Anna (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6."
dt_zh = "진짜 편지와 우수작이 아직 없어서 예시예요. VOL.6에 실어요。"
# W48 fan-out: dt_zh_w = 393.75 (width scan band).
dt_zh_w = 393.75
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("편집부의 예시 편지예요. 편지와 작문을 보내 주세요. VOL.6에 실어요!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
# +50 measured correction carried from W45 Fix-1 (rendered spacing runs above formula).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10  # W47 fix4 D10: dt_zh_w, see above
p.para(bx + 22, yy3 + 20, "편집부의 예시 편지예요. 편지와 작문을 보내 주세요. VOL.6에 실어요!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo (W47: every page carries a public-domain image) ----
ix7, iw7 = span_x(0, 2)
image(p, "boeken.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Boeken in een boekwinkel. In november leest heel Nederland Het diner — gratis in de bibliotheek.",
              "Foto: Cristina Gottardi / Unsplash — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　이번 주 명문장(이번 호 기사에서 그대로)", 27, "sans", True, OLIVE)
quotes = [
    ("«Op dinsdag 24 november is het Europees voetbal»", "11월 24일 화요일은 유럽 축구의 밤이에요.", "Pagina 1"),
    ("«Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker»", "11월 29일 일요일 14:30, 페예노르트–아약스: 네덜란드 더비.", "Pagina 1"),
    ("«Op zaterdag 5 december is het pakjesavond: de avond met de grote cadeaus»", "12월 5일 토요일은 팍예스아폰트, 큰 선물의 밤이에요.", "Pagina 2"),
    ("«Vrijdag 27 november is het Black Friday»", "11월 27일 금요일은 블랙프라이데이에요.", "Pagina 6"),
    ("«Drie wedstrijden in negen dagen — allemaal in Rotterdam»", "9일 동안 세 경기——모두 로테르담에서.", "Pagina 4"),
    ("«Elke zondag om 20:00 uur is Expeditie Robinson te zien op RTL 4»", "매주 일요일 20:00에 Expeditie Robinson은 RTL 4에서 방송해요.", "Pagina 5"),
    ("«Een traditie leeft als mensen haar blijven vieren»", "전통은 사람들이 계속 기념할 때 살아남아요.", "Pagina 6"),
    ("«Een surprise maken kost tijd, maar geen geld voor een duur cadeau»", "서프라이즈를 만드는 데는 시간이 들지만 비싼 선물 값은 안 들어요.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 90 + (16 if (i % 4) >= 3 else 0)
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　다음 주 예고 (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Zaterdag 5 december is het pakjesavond: de schoen, de surprises en de gedichten. Verder: jullie brieven en de beste teksten van pagina 8. En in december: meer Europees voetbal. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
