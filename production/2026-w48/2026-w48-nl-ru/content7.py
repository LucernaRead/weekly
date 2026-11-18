# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　ЯЗЫК", "De Lucerna", "Язык в фокусе　Drie niveaus, drie gereedschappen　Три уровня, три инструмента")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　VOETBALWOORDEN", 24)
a.para("De woorden van deze week horen bij het voetbal: de klassieker, de groepsfase, thuis en uit. De klassieker is Feyenoord tegen Ajax: de grootste wedstrijd van Nederland. De groepsfase is de eerste ronde van de Champions League.", 21.5)
a.para("En thuis en uit: Feyenoord speelt thuis in De Kuip, PSV speelt uit in Madrid. Wie thuis speelt, speelt in zijn eigen stadion. Onthoud ook: de schoen staat klaar voor Sinterklaas.", 21.5)
a.bridge("de klassieker голландское дерби; de groepsfase групповой этап; thuis дома; uit в гостях.")  # width scan (sans 20.5): band 357.5–382.5 wraps to the same 2 lines with 小组赛阶段 whole; 370 is the band middle. W47 fix3 D7's CW-35 (387.5) splits 小组赛阶段 (小 / 组赛阶段).
a.ex("A2", "Дополнение предложения", "klassieker", "de klassieker = голландское дерби",
     "Feyenoord – Ajax heet de ___.", instr="Заполните пропуск", size=20.5, gap=10)
a.ex("A2", "Дополнение предложения", "uit", "uit = в гостях",
     "PSV speelt dinsdag ___ in Madrid.", instr="Заполните пропуск", size=20.5, gap=10)
a.ex("A2", "Выбор ответа", "B", "Голландское дерби — это «Фейеноорд» — «Аякс»",
     "«De klassieker» is... A. een boek · B. de wedstrijd Feyenoord – Ajax · C. een liedje", size=20.5, gap=10)
a.ex("A2", "Дополнение предложения", "speelt", "Настоящее время, ед. число от spelen",
     "Feyenoord ___ (spelen) thuis in De Kuip.", instr="Заполните пропуск", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　DE VERLEDEN TIJD", 24)
b.para("Nederlands vertelt over het verleden met de verleden tijd: spelen wordt speelde, winnen wordt won, verliezen wordt verloor, maken wordt maakte. Voorbeeld: «PSV won met 2–5 van Cambuur.» «Feyenoord verloor met 5–3 bij Heerenveen.»", 21.5)
b.para("Let op: sommige werkwoorden zijn onregelmatig — winnen/won, verliezen/verloor. Andere zijn regelmatig: spelen/speelde, maken/maakte. Oefen met de uitslagen van deze week.", 21.5)
b.bridge("speelde играл; won выиграл; verloor проиграл; maakte забил. Прошедшее время рассказывает о том, что уже случилось.")
b.ex("B1", "Дополнение предложения", "won", "winnen в прошедшем: won",
     "PSV ___ (winnen) met 2–5 van Cambuur.", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Дополнение предложения", "verloor", "verliezen в прошедшем времени: verloor",
     "Feyenoord ___ (verliezen) met 5–3 bij Heerenveen.", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Дополнение предложения", "speelde", "spelen в прошедшем: speelde",
     "Ajax ___ (spelen) 2–2 tegen Twente.", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Выбор ответа", "B", "won — прошедшее время глагола winnen",
     "«Won» is de verleden tijd van... A. spelen · B. winnen · C. verliezen", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　BIJZINNEN MET OMDAT", 24)
c.para("Met «omdat» zeg je waarom iets gebeurt: «Feyenoord speelt drie keer in De Kuip, omdat het drie thuiswedstrijden heeft.» «Sinterklaas komt 's nachts, omdat de kinderen dan slapen.» De bijzin met «omdat» staat achteraan; het werkwoord staat dan helemaal achteraan in de bijzin.", 21.5)
c.para("Voorbeeld: «Ik zet mijn schoen, omdat ik een cadeautje wil.» «Het feest verandert, omdat mensen anders vieren.» Een omdat-zin is geen vraag — het is een reden: dit gebeurt, omdat dat.", 21.5)
c.bridge("omdat потому что; omdat ik een cadeautje wil потому что я хочу подарок; omdat het drie thuiswedstrijden heeft потому что у него три домашних матча.")  # width scan (sans 20.5): 350–400 wraps to 4 lines with a 2–3-char tail (比赛。 at 370); 405+ leaves a lone 。 on line 4. Same height (4 lines), no layout shift.
c.ex("B2", "Дополнение предложения", "omdat", "omdat = потому что",
     "Feyenoord speelt drie keer in De Kuip, ___ het drie thuiswedstrijden heeft.", instr="Заполните пропуск", size=20.5, gap=10)
c.ex("B2", "Выбор ответа", "B", "Придаточное с omdat называет причину, а не вопрос",
     "«Ik zet mijn schoen, omdat ik een cadeautje wil» is... A. een vraag · B. een reden · C. een bevel", size=20.5, gap=10)
c.ex("B2", "Дополнение предложения", "wil", "Глагол стоит в конце придаточного с omdat: wil",
     "Ik zet mijn schoen, omdat ik een cadeautje ___.", instr="Заполните пропуск", size=20.5, gap=10)
c.ex("B2", "Дополнение предложения", "heeft", "В придаточном с omdat глагол heeft стоит в конце",
     "Feyenoord speelt drie keer in De Kuip, omdat het drie thuiswedstrijden ___.", instr="Заполните пропуск", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«De Klassieker speelt zondag.»", "→ Fout: de Klassieker is een wedstrijd, geen speler: «Feyenoord speelt zondag de Klassieker.»", "Дерби — это матч, а не игрок."),
    ("«Ik zet een schoen.»", "→ «De schoen zetten» vraagt een bezittelijk woord: «Ik zet mijn schoen.»", "mijn schoen — мой ботинок."),
    ("«PSV winnen met 2–5.»", "→ De verleden tijd van winnen is won: «PSV won met 2–5.»", "Прошедшее время winnen — won."),
    ("«Omdat het regent, ik blijf thuis.»", "→ Na de omdat-zin staat het werkwoord vooraan: «... blijf ik thuis.»", "После omdat глагол стоит первым: blijf ik thuis."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　РАЗБОР ОШИБОК", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«de klassieker» betekent: de wedstrijd tussen Feyenoord en Ajax. Het is de grootste wedstrijd van Nederland."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("klassieker = голландское дерби: «Фейеноорд» против «Аякса», самый большой матч Нидерландов.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　СЛОВО НЕДЕЛИ", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "klassieker = голландское дерби: «Фейеноорд» против «Аякса», самый большой матч Нидерландов.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Anna en ik leer Nederlands. Dinsdag kijk ik naar Feyenoord tegen FC Porto — en zondag naar de Klassieker. Daarna zet ik mijn schoen!» — Anna (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6."
dt_zh = "Настоящих писем и лучших текстов пока нет — образец; обещание на VOL.6."
# W48 fan-out: dt_zh_w = 418.75 (width scan band).
# W48 fix (PROOF D1): dt_zh at 20pt overflowed the cream box (first line
# "…текстов пока" to x=1874.8, box edge 1862). Rendered at 19pt the same
# 2-line wrap ends at x=1854.2 (7.8px inside); 19.5pt still overflows
# (1864.5). Narrowing dt_zh_w would add a 3rd line (+29px) and push the
# invitation lines across the ZINNEN rule at y=1937, so size 19 it is.
dt_zh_w = 418.75
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 19, dt_zh_w)) * 29 + 10 + len(wrap("Образец от редакции. Присылайте письма для VOL.6!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
# +50 measured correction carried from W45 Fix-1 (rendered spacing runs above formula).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 19, "sans", False, GREY, dt_zh_w, 1.42) + 10  # W47 fix4 D10: dt_zh_w, see above; W48 fix: 19pt keeps line 1 inside the box (PROOF D1)
p.para(bx + 22, yy3 + 20, "Образец от редакции. Присылайте письма для VOL.6!", 20, "sans", False, GREY, CW - 44, 1.42)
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
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　ФРАЗЫ НЕДЕЛИ (ДОСЛОВНО ИЗ ЭТОГО НОМЕРА)", 27, "sans", True, OLIVE)
quotes = [
    ("«Op dinsdag 24 november is het Europees voetbal»", "Вторник, 24 ноября — вечер европейского футбола.", "Pagina 1"),
    ("«Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker»", "Воскресенье, 29 ноября, 14:30: «Фейеноорд» — «Аякс», голландское дерби.", "Pagina 1"),
    ("«Op zaterdag 5 december is het pakjesavond: de avond met de grote cadeaus»", "В субботу, 5 декабря, — Пакьесавонд: вечер больших подарков.", "Pagina 2"),
    ("«Vrijdag 27 november is het Black Friday»", "Пятница, 27 ноября — чёрная пятница.", "Pagina 6"),
    ("«Drie wedstrijden in negen dagen — allemaal in Rotterdam»", "Три матча за девять дней — все в Роттердаме.", "Pagina 4"),
    ("«Elke zondag om 20:00 uur is Expeditie Robinson te zien op RTL 4»", "Каждое воскресенье в 20:00 «Expeditie Robinson» идёт на RTL 4.", "Pagina 5"),
    ("«Een traditie leeft als mensen haar blijven vieren»", "Традиция живёт, пока люди продолжают её праздновать.", "Pagina 6"),
    ("«Een surprise maken kost tijd, maar geen geld voor een duur cadeau»", "Сделать сюрприз — это время, а не деньги на дорогой подарок.", "Pagina 6"),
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
p.text(MX + 28, py + 44, "VOLGENDE WEEK　НА СЛЕДУЮЩЕЙ НЕДЕЛЕ (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Zaterdag 5 december is het pakjesavond: de schoen, de surprises en de gedichten. Verder: jullie brieven en de beste teksten van pagina 8. En in december: meer Europees voetbal. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
