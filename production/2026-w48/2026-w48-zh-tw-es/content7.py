# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-es/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Lengua", "Lucerna", "語言聚焦　三個級別　三個主題　Tres niveles, tres temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕的話　Palabras de Navidad", 23)  # fan-out es: was 25, HEAD TOO WIDE (434.1 vs CW 422.5); 23 -> 399.3
a.para("La Navidad trae sus propias palabras. Esta semana: 聖誕 (Navidad), 市集 (mercado), 亮燈 (encendido de luces) y 打卡 (hacerse una foto).", 22)
a.expl("Cuatro palabras de Navidad en este número: 聖誕, 市集, 亮燈, 打卡.")
a.para("聖誕 es Navidad — la temporada empieza en Central. 市集 es un mercado — el mercado de invierno de World of Frozen. 亮燈 quiere decir encender las luces: la ceremonia de encendido del árbol. 打卡 quiere decir hacerse una foto en las redes sociales.", 22)
a.ex("A2", "完成句子", "聖誕", "El 25 de diciembre es Navidad.",
     "12月25日是___節。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "A", "La Christmas Town está en Statue Square.",
     "中環聖誕小鎮在哪裡？", opts=["A. 皇后像廣場", "B. 天母棒球場", "C. 駁二"], size=22, gap=10)
a.ex("A2", "完成句子", "市集", "Un mercado es 市集.",
     "賣東西、逛街的地方，叫___。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "A", "La ceremonia de encendido del árbol es 亮燈禮.",
     "聖誕樹亮燈的儀式，叫什麼？", opts=["A. 亮燈禮", "B. 感謝祭", "C. 閉幕禮"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。",
              "Foto: autor desconocido — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　金馬與設計　Cine y diseño", 25)
b.para("El cine y el diseño comparten los titulares de la semana. Agrupa las palabras: cine （入圍、頒獎、得獎） y diseño （設計、展區、作品）.", 22)
b.expl("Agrupa las palabras: cine (入圍/頒獎), diseño (設計/作品).")
b.para("入圍 quiere decir estar nominado; 頒獎 quiere decir entregar los premios. 得獎 quiere decir ganar un premio. 設計 quiere decir diseño — deTour muestra 14 obras en tres zonas.", 22)
b.ex("B1", "完成句子", "入圍", "Estar nominado es 入圍.",
     "被選進最後的得獎名單，叫___。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "A", "La ceremonia empieza a las 18:30 el 22 nov.",
     "金馬獎頒獎典禮幾點開始？", opts=["A. 晚上6點30分", "B. 下午2點", "C. 上午10點"], size=22, gap=10)
b.ex("B1", "完成句子", "設計", "Convertir una idea en algo útil es 設計.",
     "把想法變成好用的東西，叫___。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "C", "deTour muestra 14 obras.",
     "deTour設計節一共展出幾件作品？", opts=["A. 4件", "B. 10件", "C. 14件"], size=22, gap=10)
b.para("Truco de memoria: aprende primero 入圍, luego 星光大道 (la alfombra roja a las 17:00, antes de la ceremonia), y luego la ceremonia （頒獎） a las 18:30.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與安排　Planificar", 25)
c.para("Para planificar una semana hacen falta palabras de tiempo. Esta semana: 時間軸 (línea de tiempo), 取捨 (elegir), 開幕 (apertura) y 閉幕 (clausura).", 22)
c.expl("Cuatro palabras para planificar en este número: 時間軸, 取捨, 開幕, 閉幕.")
c.para("時間軸 es una línea de tiempo — cinco grandes fechas en una línea. 取捨 quiere decir elegir: no puedes verlo todo. 開幕 es una apertura; 閉幕 es una clausura — deTour termina el 29 de nov.", 22)
c.ex("B2", "單選", "A", "MegaBox abre el 23 de nov., el primer hito.",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. MegaBox開幕", "B. 爵士閉幕", "C. 電競總決賽"], size=22, gap=10)
c.ex("B2", "完成句子", "時間軸", "Lee la línea de tiempo para planificar la semana.",
     "先看___，再決定去哪一件。", instr="Completar", size=22, gap=10)
c.ex("B2", "單選", "C", "deTour termina el 29 de nov.",
     "deTour設計節哪天閉幕？", opts=["A. 11月22日", "B. 11月24日", "C. 11月29日"], size=22, gap=10)
c.ex("B2", "完成句子", "取捨", "No puedes verlo todo: elige.",
     "五件大事同一週，要學會___。", instr="Completar", size=22, gap=10)
c.para("No necesitas muchas palabras para planificar — aprende cuatro y la semana te parecerá más cercana.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「deTour 11月20日到12月29日」", "→「deTour 11月20日到11月29日，一共10天」", "deTour dura del 20 al 29 de nov., 10 días — no hasta el 29 de dic."),
    ("「黑色星期五是11月28日」", "→「黑色星期五是11月27日（週五），11月28日是週六」", "El Black Friday es el viernes 27 de nov.; el 28 de nov. es sábado."),
    ("「主燈秀每小時一次」", "→「主燈秀每半小時一次，17:30到23:00一共12場」", "El espectáculo principal es cada media hora: 12 veces, de 17:30 a 23:00."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　Clínica de errores", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「一到週末，耶誕城就熱鬧起來。」 — 一…就… quiere decir en cuanto X, entonces Y. Haz la tuya: 一看到聖誕樹，就想拍照 (en cuanto ves el árbol, quieres hacer una foto)."
wcn = "Estructura: 一…就… — en cuanto X, entonces Y. Haz tu propia frase."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Estructura de frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：上週日，我穿紅色衣服去看封王遊行，為龍隊喝采。晚上回家看金馬獎轉播，等得獎名單揭曉。這個週末，我想去新北耶誕市集看電競總決賽。——台北小讀者（編輯範例）」"
lcn = "Carta de ejemplo de la redacción — no es una carta real. Nota: VOL.4 prometía cartas reales; ninguna llegó a tiempo para la impresión. Queda el ejemplo y la invitación sigue abierta."
lt2 = "延期披露：VOL.4曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　Rincón de lectores", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　Frases de la semana — palabra por palabra de los artículos de este número", 27, "sans", True, OLIVE)
quotes = [
    ("「得獎名單在典禮當天晚上揭曉」", "Los ganadores se anuncian esa misma noche.", "p. 1"),
    ("「封王遊行從天母棒球場出發」", "El desfile del campeonato sale del Estadio de Béisbol de Tianmu.", "p. 1"),
    ("「小雪之後，天氣一天比一天冷」", "Después de Xiaoxue, cada día es más frío que el anterior.", "p. 2"),
    ("「主燈秀每半小時一次，每次5分鐘」", "El espectáculo de luces principal cada media hora, 5 minutos cada vez.", "p. 2"),
    ("「得獎片進戲院，不要錯過」", "Las películas premiadas llegan a los cines — no te las pierdas.", "p. 3"),
    ("「不完美，更美好」", "Mejor, no perfecto.", "p. 3"),
    ("「穿上紅色衣服，一起上街為龍隊喝采」", "Viste de rojo, sal a la calle, anima a los Dragons.", "p. 4"),
    ("「香港聖誕，從中環開始」", "La Navidad de Hong Kong empieza en Central.", "p. 5"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期預告　La próxima semana (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：金馬獎得獎名單完整報導、得獎片進戲院、聖誕市集與耶誕演唱會，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
