# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　語言", "De Lucerna", "聚焦語言　Drie niveaus, drie gereedschappen　三個級別，三件工具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　VOETBALWOORDEN", 24)
a.para("De woorden van deze week horen bij het voetbal: de klassieker, de groepsfase, thuis en uit. De klassieker is Feyenoord tegen Ajax: de grootste wedstrijd van Nederland. De groepsfase is de eerste ronde van de Champions League.", 21.5)
a.para("En thuis en uit: Feyenoord speelt thuis in De Kuip, PSV speelt uit in Madrid. Wie thuis speelt, speelt in zijn eigen stadion. Onthoud ook: de schoen staat klaar voor Sinterklaas.", 21.5)
a.bridge("de klassieker 荷蘭德比；de groepsfase 小組賽階段；thuis 主場；uit 客場。", w=370.0)  # width scan (sans 20.5): band 357.5–382.5 wraps to the same 2 lines with 小组赛阶段 whole; 370 is the band middle. W47 fix3 D7's CW-35 (387.5) splits 小组赛阶段 (小 / 组赛阶段).
a.ex("A2", "完成句子", "klassieker", "de klassieker = 荷蘭德比",
     "Feyenoord – Ajax heet de ___.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "uit", "uit = 客場",
     "PSV speelt dinsdag ___ in Madrid.", instr="填空", size=20.5, gap=10)
a.ex("A2", "單選", "B", "荷蘭德比指費耶諾德–阿賈克斯",
     "«De klassieker» is... A. een boek · B. de wedstrijd Feyenoord – Ajax · C. een liedje", size=20.5, gap=10)
a.ex("A2", "完成句子", "speelt", "spelen 的現在時單數：speelt",
     "Feyenoord ___ (spelen) thuis in De Kuip.", instr="填空", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　DE VERLEDEN TIJD", 24)
b.para("Nederlands vertelt over het verleden met de verleden tijd: spelen wordt speelde, winnen wordt won, verliezen wordt verloor, maken wordt maakte. Voorbeeld: «PSV won met 2–5 van Cambuur.» «Feyenoord verloor met 5–3 bij Heerenveen.»", 21.5)
b.para("Let op: sommige werkwoorden zijn onregelmatig — winnen/won, verliezen/verloor. Andere zijn regelmatig: spelen/speelde, maken/maakte. Oefen met de uitslagen van deze week.", 21.5)
b.bridge("speelde 比賽了；won 贏了；verloor 輸了；maakte 打進了。過去式講已發生的事。")
b.ex("B1", "完成句子", "won", "winnen 過去式：won",
     "PSV ___ (winnen) met 2–5 van Cambuur.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "verloor", "verliezen 的過去式：verloor",
     "Feyenoord ___ (verliezen) met 5–3 bij Heerenveen.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "speelde", "spelen 過去式：speelde",
     "Ajax ___ (spelen) 2–2 tegen Twente.", instr="填空", size=20.5, gap=10)
b.ex("B1", "單選", "B", "won 是 winnen 的過去式",
     "«Won» is de verleden tijd van... A. spelen · B. winnen · C. verliezen", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　BIJZINNEN MET OMDAT", 24)
c.para("Met «omdat» zeg je waarom iets gebeurt: «Feyenoord speelt drie keer in De Kuip, omdat het drie thuiswedstrijden heeft.» «Sinterklaas komt 's nachts, omdat de kinderen dan slapen.» De bijzin met «omdat» staat achteraan; het werkwoord staat dan helemaal achteraan in de bijzin.", 21.5)
c.para("Voorbeeld: «Ik zet mijn schoen, omdat ik een cadeautje wil.» «Het feest verandert, omdat mensen anders vieren.» Een omdat-zin is geen vraag — het is een reden: dit gebeurt, omdat dat.", 21.5)
c.bridge("omdat 因為；omdat ik een cadeautje wil 因為我想要禮物；omdat het drie thuiswedstrijden heeft 因為有三個主場比賽。", w=341.25)  # width scan (sans 20.5): 350–400 wraps to 4 lines with a 2–3-char tail (比赛。 at 370); 405+ leaves a lone 。 on line 4. Same height (4 lines), no layout shift.
c.ex("B2", "完成句子", "omdat", "omdat = 因為",
     "Feyenoord speelt drie keer in De Kuip, ___ het drie thuiswedstrijden heeft.", instr="填空", size=20.5, gap=10)
c.ex("B2", "單選", "B", "omdat 從句表原因，不是疑問",
     "«Ik zet mijn schoen, omdat ik een cadeautje wil» is... A. een vraag · B. een reden · C. een bevel", size=20.5, gap=10)
c.ex("B2", "完成句子", "wil", "動詞在 omdat 從句末尾：wil",
     "Ik zet mijn schoen, omdat ik een cadeautje ___.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "heeft", "omdat 從句：heeft 在句末",
     "Feyenoord speelt drie keer in De Kuip, omdat het drie thuiswedstrijden ___.", instr="填空", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«De Klassieker speelt zondag.»", "→ Fout: de Klassieker is een wedstrijd, geen speler: «Feyenoord speelt zondag de Klassieker.»", "德比是一場比賽，不是球員。"),
    ("«Ik zet een schoen.»", "→ «De schoen zetten» vraagt een bezittelijk woord: «Ik zet mijn schoen.»", "mijn schoen = 我的鞋子。"),
    ("«PSV winnen met 2–5.»", "→ De verleden tijd van winnen is won: «PSV won met 2–5.»", "winnen 的過去式是 won。"),
    ("«Omdat het regent, ik blijf thuis.»", "→ Na de omdat-zin staat het werkwoord vooraan: «... blijf ik thuis.»", "omdat 從句後，主句動詞在首位：blijf ik thuis。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　易錯診所", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«de klassieker» betekent: de wedstrijd tussen Feyenoord en Ajax. Het is de grootste wedstrijd van Nederland."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("klassieker = 荷蘭德比：費耶諾德對阿賈克斯之戰，荷蘭最大的比賽。", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　本週生詞", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "klassieker = 荷蘭德比：費耶諾德對阿賈克斯之戰，荷蘭最大的比賽。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Anna en ik leer Nederlands. Dinsdag kijk ik naar Feyenoord tegen FC Porto — en zondag naar de Klassieker. Daarna zet ik mijn schoen!» — Anna (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6."
dt_zh = "截稿時未收到真實來信或第 8 版最佳作文，刊登示例信，承諾順延 VOL.6。"
# W48 fan-out: dt_zh_w = 391.25 (width scan band).
dt_zh_w = 391.25
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("編輯部示例信，非真實來信。歡迎寄來你的來信和作文，VOL.6 刊登！", "sans", False, 20, CW - 44)) * 29 + 34 + 50
# +50 measured correction carried from W45 Fix-1 (rendered spacing runs above formula).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10  # W47 fix4 D10: dt_zh_w, see above
p.para(bx + 22, yy3 + 20, "編輯部示例信，非真實來信。歡迎寄來你的來信和作文，VOL.6 刊登！", 20, "sans", False, GREY, CW - 44, 1.42)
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
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　本週金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«Op dinsdag 24 november is het Europees voetbal»", "11 月 24 日週二是歐戰夜。", "Pagina 1"),
    ("«Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker»", "11 月 29 日週日 14:30，費耶諾德–阿賈克斯：荷蘭德比。", "Pagina 1"),
    ("«Op zaterdag 5 december is het pakjesavond: de avond met de grote cadeaus»", "12 月 5 日週六是收禮夜：大禮物的夜晚。", "Pagina 2"),
    ("«Vrijdag 27 november is het Black Friday»", "11 月 27 日週五是黑色星期五。", "Pagina 6"),
    ("«Drie wedstrijden in negen dagen — allemaal in Rotterdam»", "九天三場比賽——全在鹿特丹。", "Pagina 4"),
    ("«Elke zondag om 20:00 uur is Expeditie Robinson te zien op RTL 4»", "每週日 20:00，《荒島遠征》在 RTL 4 播出。", "Pagina 5"),
    ("«Een traditie leeft als mensen haar blijven vieren»", "傳統會一直活下去，只要人們繼續慶祝它。", "Pagina 6"),
    ("«Een surprise maken kost tijd, maar geen geld voor een duur cadeau»", "做偽裝禮物花時間，但不用花大錢買禮物。", "Pagina 6"),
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
p.text(MX + 28, py + 44, "VOLGENDE WEEK　下期預告 (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Zaterdag 5 december is het pakjesavond: de schoen, de surprises en de gedichten. Verder: jullie brieven en de beste teksten van pagina 8. En in december: meer Europees voetbal. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
