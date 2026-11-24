# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　언어", "La Lucerna", "언어에 주목　Tre livelli, tre strumenti　세 수준, 세 가지 도구")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andrò, vedremo, leggerò. «Domenica vedremo il sorteggio» vuol dire che lo vedremo, di sicuro. Il futuro è il tempo dei programmi: «Lunedì andrò al mercatino, martedì comprerò un libro».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Il 6 dicembre sapremo il girone; l'11 dicembre vedremo la finale di Sanremo Giovani».", 21.5)
a.bridge("미래는 단순 미래형: andrò, vedremo, leggerò. 계획과 확실한 일을 나타낸다.")
a.ex("A2", "문장을 완성하세요", "andrò", "andare 미래형 io: andrò",
     "Lunedì io ___ (andare) al mercatino del Duomo.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하세요", "vedremo", "vedere 미래형 noi: vedremo",
     "Domenica noi ___ (vedere) il sorteggio in televisione.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하세요", "comprerò", "comprare 미래형 io: comprerò",
     "Al mercatino io ___ (comprare) un regalo.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "객관식", "B", "미래는 미래형: vedrò",
     "Domenica ___ il sorteggio. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è probabile che» e «bisogna che» usiamo il congiuntivo presente: cambi, voti, trovi, decida. «È probabile che il testo cambi» vuol dire che forse cambia.", 21.5)
b.para("Con «pensare che» e «credere che» spesso serve il congiuntivo: «Penso che la Lazio vinca lo scudetto». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("가능·필요·의견에는 접속법 현재: cambi, voti, trovi, decida.")
b.ex("B1", "문장을 완성하세요", "cambi", "è probabile che + 접속법 cambi",
     "È probabile che il testo ___ (cambiare) ancora.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하세요", "vinca", "pensare che + 접속법 vinca",
     "Penso che la Lazio ___ (vincere) lo scudetto.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하세요", "trovi", "bisogna che + 접속법 trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "객관식", "B", "pensare che 뒤에는 접속법: vinca",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se piovesse, resterei a casa». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un sogno o un desiderio.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("비현실 조건문: se + 접속법 미완료과거 → 조건법. se 뒤에 조건법은 오지 않는다.")
c.ex("B2", "문장을 완성하세요", "resterei", "se + 접속법 → 조건법: resterei",
     "Se piovesse, io ___ (restare) a casa a leggere.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하세요", "leggeremmo", "se + 접속법 → 조건법: leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하세요", "avessi", "avere 접속법 미완료과거 io: avessi",
     "Se io ___ (avere) tempo, andrei a BookCity.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "객관식", "B", "se + 접속법 뒤에는 조건법: resterei",
     "«Se piovesse, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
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
    ("«Domenica vedo il sorteggio.»", "→ «Domenica vedrò il sorteggio.» Per il futuro serve il futuro semplice.", "미래는 미래형, 현재형이 아니다"),
    ("«Se avrei tempo, leggerei.»", "→ «Se avessi tempo, leggerei.» Dopo «se» va il congiuntivo imperfetto.", "se 뒤에는 접속법, 조건법이 아니다"),
    ("«Penso che la Lazio vince.»", "→ «Penso che la Lazio vinca.» Dopo «pensare che» va il congiuntivo.", "pensare che 뒤에는 접속법"),
    ("«Mi piace i libri.»", "→ «Mi piacciono i libri.» Il verbo «piacere» concorda con il soggetto.", "piacere는 주어에 일치한다"),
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
wt = "« il sorteggio » è quando si decide chi gioca contro chi: domenica 6 dicembre, alle 18, a Belfast."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("sorteggio = 추첨. 1면 참조: 일요일 밤 이탈리아가 유로 예선 상대를 추첨한다.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　이번 주 단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "sorteggio = 추첨. 1면 참조: 일요일 밤 이탈리아가 유로 예선 상대를 추첨한다.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana vado al mercatino del Duomo. E voi?» — esempio della redazione"
li = "Esempio della redazione: nessuna lettera vera è arrivata in tempo."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + len(wrap("편집부 예문입니다. 실제 편지가 아닙니다. 약속은 VOL.7로 이어집니다.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
p.para(bx + 22, yy3 + 20, "편집부 예문입니다. 실제 편지가 아닙니다. 약속은 VOL.7로 이어집니다.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frasi della settimana (verbatim from this issue) ----
fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　이번 주의 명문장（이번 호 기사에서 그대로 인용）", 27, "sans", True, OLIVE)
quotes = [
    ("«L'Italia è testa di serie»", "이탈리아는 1번 시드.", "Pagina 1"),
    ("«resta capolista, con 32 punti»", "32점으로 계속 선두.", "Pagina 1"),
    ("«il ponte va dal 5 all'8 dicembre»", "연휴는 12월 5일부터 8일까지.", "Pagina 2"),
    ("«sette giorni di libri, ragioni e follie»", "책, 이성, 광기의 7일.", "Pagina 3"),
    ("«La partita più bella è Atalanta–Inter»", "가장 멋진 경기는 아탈란타–인터였다.", "Pagina 4"),
    ("«sei giovani, sei canzoni, un solo posto»", "여섯 명의 젊은이, 여섯 곡, 한 자리.", "Pagina 5"),
    ("«il calendario è stretto»", "일정이 빡빡하다.", "Pagina 6"),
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
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　다음 주 예고 (VOL.7)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "I risultati della 13ª giornata e la classifica aggiornata; il girone dell'Italia a Euro 2028; i vincitori del Torino Film Festival; la Coppa Italia. E poi: le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
