# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　言語", "La Lucerna", "言語に注目　Tre livelli, tre strumenti　三つのレベル、三つの道具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: giocherà, vincerà, vedremo. «L'Italia giocherà in casa» vuol dire che giocherà, di sicuro. Il futuro è il tempo dei programmi: «Venerdì vedremo la finale, domenica guarderemo il derby».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Domenica abbiamo saputo il girone; venerdì vedremo la finale di Sanremo Giovani».", 21.5)
a.bridge("解説 — 単純未来（futuro semplice）は予定や確かなことを言う：giocherà, vincerà, vedremo。")
a.ex("A2", '文を完成させなさい', "giocherà", "giocare al futuro, lei (l'Italia) → giocherà",
     "L'Italia ___ (giocare) in casa a marzo 2027.", instr='穴埋め', size=20.5, gap=10)
a.ex("A2", '文を完成させなさい', "vedremo", 'vedere al futuro, noi → vedremo',
     "Venerdì noi ___ (vedere) la finale in televisione.", instr='穴埋め', size=20.5, gap=10)
a.ex("A2", '文を完成させなさい', "vincerà", 'vincere al futuro, lui/lei → vincerà',
     "Chi ___ (vincere) «Sarà Sanremo»?", instr='穴埋め', size=20.5, gap=10)
a.ex("A2", '選択問題', "B", '未来は単純未来を使う：vedrò。',
     "Venerdì ___ la finale. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è bello che» e «spero che» usiamo il congiuntivo: sia, porti, vinca. «È bello che Santa Lucia porti i doni»: ci piace, lo speriamo.", 21.5)
b.para("Con «pensare che» serve il congiuntivo: «Penso che la Lazio vinca lo scudetto». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("解説 — «è bello che»、«spero che»、«penso che»の後では現在接続法を使う：sia, porti, vinca。")
b.ex("B1", '文を完成させなさい', "porti", 'è bello che + congiuntivo → porti',
     "È bello che Santa Lucia ___ (portare) i doni ai bambini.", instr='穴埋め', size=20.5, gap=10)
b.ex("B1", '文を完成させなさい', "vinca", 'pensare che + congiuntivo → vinca',
     "Penso che la Lazio ___ (vincere) lo scudetto.", instr='穴埋め', size=20.5, gap=10)
b.ex("B1", '文を完成させなさい', "sia", 'spero che + congiuntivo → sia',
     "Spero che la Prima ___ (essere) bellissima.", instr='穴埋め', size=20.5, gap=10)
b.ex("B1", '選択問題', "B", '「pensare che」の後では接続法を使う：vinca。',
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra passasse, cambierebbero le tasse». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("解説 — se + 接続法半過去 → 現在条件法。「se」の後では条件法は決して使わない。")
c.ex("B2", '文を完成させなさい', "cambierebbero", "se + congiuntivo → condizionale",
     "Se la manovra passasse, le tasse ___ (cambiare).", instr='穴埋め', size=20.5, gap=10)
c.ex("B2", '文を完成させなさい', "leggeremmo", "se + congiuntivo → condizionale: leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr='穴埋め', size=20.5, gap=10)
c.ex("B2", '文を完成させなさい', "avessi", 'avere al congiuntivo imperfetto, io → avessi',
     "Se io ___ (avere) tempo, andrei alla Scala.", instr='穴埋め', size=20.5, gap=10)
c.ex("B2", '選択問題', "B", '「se」+接続法の後では条件法を使う：resterei。',
     "«Se piovesse, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
c.end_report()

# ---- Manzoni image under the B1 column (measured below the flow end) ----
dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 320 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 320)
    caption(p, COLX[1] + 81, dy0 + 320, 260, "Alessandro Manzoni, l'autore dei «Promessi sposi»: la lingua italiana è anche la sua.",
            "Foto: Francesco Hayez — Wikimedia Commons, dominio pubblico")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

# ---- col 3: errori tipici + parola + lettori ----
bx = COLX[3]
errs = [
    ("«La sorteggio è domenica.»", "→ «Il sorteggio è domenica.»", "男性名詞、女性名詞ではない。"),
    ("«Non serve la ferie.»", "→ «Non servono le ferie.»", "女性複数形。"),
    ("«Lunedì 1º dicembre apre il mercatino.»", "→ «Martedì 1º dicembre apre il mercatino.»", "火曜日、月曜日ではない。"),
    ("«Sabato 13 dicembre è Santa Lucia.»", "→ «Domenica 13 dicembre è Santa Lucia.»", "日曜日、土曜日ではない。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　よくある間違い", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« il girone » è il gruppo di squadre delle qualificazioni."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("girone = 組。日曜日の夜に決まった。1ページを見なさい。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　今週のことば", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "girone = 組。日曜日の夜に決まった。1ページを見なさい。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana guardo il derby Lazio–Roma con mio padre. E voi?» — esempio della redazione"
li = "編集部の例：締め切りまでに本物の手紙は届かなかった。皆さんの手紙を送ってください。一番良い手紙はVOL.8に載る。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
print("P7 col3 ends", ly + lh)

# ---- frasi della settimana (verbatim from this issue) ----
fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　今週の名言（本号の記事からそのまま引用）", 27, "sans", True, OLIVE)
quotes = [
    ("«L'Italia è testa di serie»", "イタリアはグループで最も強いチームだ。", "Pagina 1"),
    ("«il ponte va dal 5 all'8 dicembre»", "土曜日から火曜日まで、4日間の休み。", "Pagina 2"),
    ("«Facciamo il ponte!»", "1日休みを取って4日間休もう。", "Pagina 2"),
    ("«la serata più importante dell'anno»", "スカラ座のプリマ、今年最も大切な夜。", "Pagina 3"),
    ("«La Lazio vince 2–1 a Torino»", "首位チームはアウェーで勝ち、首位を守る。", "Pagina 4"),
    ("«non c'è il televoto»", "「Sarà Sanremo」では音楽委員会だけが決める。", "Pagina 5"),
    ("«il calendario è stretto»", "日は少なく、投票は多い。日程はぎっしりだ。", "Pagina 6"),
    ("«approvato dal governo non vuol dire già legge»", "政府の提案はまだ法律ではない。", "Pagina 6"),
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
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　来週の予告 (VOL.8)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "I risultati della 15ª giornata e la classifica aggiornata; i due vincitori di «Sarà Sanremo» e i 25 Campioni; i voti finali in commissione sulla manovra (16 dicembre); Natale al cinema (16 dicembre: «Avengers: Doomsday» e «Dune – Parte Tre»). E poi: le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
