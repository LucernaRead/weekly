# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　언어", "La Lucerna", "언어에 주목　Tre livelli, tre strumenti　세 수준, 세 가지 도구")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　L'IMPERFETTO", 24)
a.para("Per descrivere il passato usiamo l'imperfetto: ero, andavo, leggevo. Quando ero bambino, andavo a scuola a piedi e leggevo molti libri. L'imperfetto racconta come erano le cose, non un fatto finito.", 21.5)
a.para("E per questa settimana: mentre BookCity apriva a Milano, a Torino apriva il cinema. L'imperfetto è il tempo delle descrizioni: «Mentre leggevo, pioveva».", 21.5)
a.bridge("과거 묘사에는 반과거: ero, andavo, leggevo. 배경과 습관을 나타낸다.")
a.ex("A2", "문장을 완성하세요", "andavo", "andare, 반과거, io: andavo",
     "Quando ero bambino, io ___ (andare) a scuola a piedi.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하세요", "leggevo", "leggere, 반과거, io: leggevo",
     "Da piccolo, io ___ (leggere) molti libri.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하세요", "leggevamo", "leggere, 반과거, noi: leggevamo",
     "Mentre noi ___ (leggere), pioveva.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "객관식", "B", "완료된 동작: 근과거, sono andato",
     "Ieri ___ a Milano. A. andavo · B. sono andato · C. vado", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONDIZIONALE", 24)
b.para("Per i desideri usiamo il condizionale presente: vorrei, mi piacerebbe, potrei. «Vorrei andare a BookCity» vuol dire che lo desidero, non che ci vado di sicuro.", 21.5)
b.para("Con «mi piacerebbe» serve l'infinito, senza «di»: «Mi piacerebbe vedere un film». E con «vorrei» la stessa regola: «Vorrei leggere un libro nuovo».", 21.5)
b.bridge("소망에는 조건법: vorrei, mi piacerebbe, potrei. 뒤에 부정사, di 없이.")
b.ex("B1", "문장을 완성하세요", "vorrei", "volere, 조건법, io: vorrei",
     "Io ___ (volere) andare a BookCity lunedì.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하세요", "piacerebbe", "piacere, 조건법: piacerebbe",
     "A noi ___ (piacere) vedere un film a Torino.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하세요", "potresti", "potere, 조건법, tu: potresti",
     "Tu ___ (potere) venire con me al cinema?", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "객관식", "B", "mi piacerebbe 바로 뒤에 부정사, di 없이",
     "«Mi piacerebbe ___ un libro.» A. di leggere · B. leggere · C. leggo", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + presente usiamo il presente o il futuro: «Se piove, resto a casa»; «Se piove, resterò a casa». È il periodo ipotetico della realtà: la condizione è possibile, e la conseguenza è vera.", 21.5)
c.para("Ma attenzione: dopo «se» non va il condizionale. Non si dice «Se piove, resterei a casa»: con il presente, la conseguenza vuole il presente o il futuro, non il condizionale.", 21.5)
c.bridge("현실 조건문: se + 현재 → 현재·미래. se 뒤에 조건법을 쓰지 않는다.")
c.ex("B2", "문장을 완성하세요", "resto", "se + 현재 → 현재 resto",
     "Se piove, io ___ (restare) a casa a leggere.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하세요", "andremo", "se + 현재 → 미래 andremo",
     "Se nevica, noi ___ (andare) al mercatino domani.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하세요", "ho", "se + 현재: ho tempo",
     "Se ___ (avere) tempo, leggo un libro stasera.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "객관식", "B", "se + 현재 뒤에는 현재: resto",
     "«Se piove, ___ a casa.» A. resterei · B. resto · C. restavo", size=20.5, gap=10)
c.end_report()

# ---- Manzoni image under the B1 column (measured below the flow end) ----
dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 330 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 330)
    caption(p, COLX[1] + 81, dy0 + 330, 260, "Alessandro Manzoni, l'autore dei «Promessi sposi»: la lingua italiana è anche la sua.",
            "Foto: Francesco Hayez — Wikimedia Commons, dominio pubblico")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

# ---- col 3: errori tipici + parola + lettori ----
bx = COLX[3]
errs = [
    ("«Ieri andavo a Milano.»", "→ «Ieri sono andato a Milano.» Un fatto finito vuole il passato prossimo.", "완료된 동작: 근과거."),
    ("«Se piove, resterei a casa.»", "→ «Se piove, resto a casa.» Dopo «se» + presente non va il condizionale.", "se + 현재 뒤에는 조건법을 쓰지 않는다"),
    ("«Mi piacerebbe di andare.»", "→ «Mi piacerebbe andare.» Dopo «mi piacerebbe» non c'è «di».", "mi piacerebbe 뒤에는 부정사, di 없이"),
    ("«I libri sono interessante.»", "→ «I libri sono interessanti.» L'aggettivo concorda con il nome.", "형용사는 명사의 성과 수에 일치한다."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　흔한 실수", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la rimonta » è quando una squadra va sotto e poi vince: 3–1 a San Siro, il 12 novembre."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("rimonta = 역전. 1면과 4면 참조.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　이번 주 단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "rimonta = 역전. 1면과 4면 참조.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana leggo a BookCity. E voi?» — esempio della redazione"
li = "Esempio della redazione: nessuna lettera vera è arrivata in tempo."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + len(wrap("편집부 견본입니다. 실제 편지는 오지 않았다. VOL.6으로.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
p.para(bx + 22, yy3 + 20, "편집부 견본입니다. 실제 편지는 오지 않았다. VOL.6으로.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frasi della settimana (verbatim from this issue) ----
fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　이번 주의 명문장（이번 호 기사에서 그대로 인용）", 27, "sans", True, OLIVE)
quotes = [
    ("«la prima sconfitta della Francia di Zidane»", "지단 체제 프랑스의 첫 패배.", "Pagina 1"),
    ("«All'Italia bastava un pareggio»", "이탈리아는 무승부로 충분했다.", "Pagina 1"),
    ("«il posto vuoto non si dimentica»", "빈 자리는 잊히지 않는다.", "Pagina 2"),
    ("«sette giorni di libri, ragioni e follie»", "책, 이성, 광기의 7일.", "Pagina 3"),
    ("«la strada per gli ottavi è ancora lunga»", "16강까지의 길은 아직 멀다.", "Pagina 4"),
    ("«uno sconto vero deve dire il prezzo più basso»", "진짜 할인에는 최저가 표시가 필요하다.", "Pagina 5"),
    ("«i muri portanti non si toccano»", "내력벽은 건드릴 수 없다.", "Pagina 6"),
    ("«approvato dal governo non vuol dire già legge»", "정부 승인이 곧 법률이라는 뜻은 아닙니다.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- prossima settimana ----
py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　다음 주 예고(VOL.6)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "I risultati della 12ª giornata e la classifica aggiornata; la 13ª giornata e la Champions; la manovra verso il voto. E poi: le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
