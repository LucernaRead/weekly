# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-it/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Lingua", "Lucerna", "語言聚焦　三個級別　三個主題　Tre livelli, tre temi")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕的話　Parole di Natale", 25)
a.para("Il Natale porta le sue parole. Questa settimana: 聖誕 (Natale), 市集 (mercatino), 亮燈 (accensione delle luci) e 打卡 (farsi una foto).", 22)
a.expl("Quattro parole di Natale in questo numero: 聖誕, 市集, 亮燈, 打卡.")
a.para("聖誕 è Natale — la stagione inizia a Central. 市集 è un mercatino — il mercatino invernale di World of Frozen. 亮燈 vuol dire accendere le luci: la cerimonia di accensione dell'albero. 打卡 vuol dire farsi una foto sui social.", 22)
a.ex("A2", "完成句子", "聖誕", "Il 25 dicembre è Natale.",
     "12月25日是___節。", instr="Completare", size=22, gap=10)
a.ex("A2", "單選", "A", "La Christmas Town è a Statue Square.",
     "中環聖誕小鎮在哪裡？", opts=["A. 皇后像廣場", "B. 天母棒球場", "C. 駁二"], size=22, gap=10)
a.ex("A2", "完成句子", "市集", "Un mercato è 市集.",
     "賣東西、逛街的地方，叫___。", instr="Completare", size=22, gap=10)
a.ex("A2", "單選", "A", "La cerimonia di accensione dell'albero è 亮燈禮.",
     "聖誕樹亮燈的儀式，叫什麼？", opts=["A. 亮燈禮", "B. 感謝祭", "C. 閉幕禮"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。",
              "Foto: autore sconosciuto — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　金馬與設計　Cinema e design", 25)
b.para("Cinema e design condividono i titoli di questa settimana. Raggruppa le parole: cinema （入圍、頒獎、得獎） e design （設計、展區、作品）.", 22)
b.expl("Raggruppa le parole: cinema (入圍/頒獎), design (設計/作品).")
b.para("入圍 vuol dire essere nominato; 頒獎 vuol dire consegnare i premi. 得獎 vuol dire vincere un premio. 設計 vuol dire design — deTour presenta 14 opere in tre zone.", 22)
b.ex("B1", "完成句子", "入圍", "Essere candidato è 入圍.",
     "被選進最後的得獎名單，叫___。", instr="Completare", size=22, gap=10)
b.ex("B1", "單選", "A", "La cerimonia inizia alle 18:30 il 22 nov.",
     "金馬獎頒獎典禮幾點開始？", opts=["A. 晚上6點30分", "B. 下午2點", "C. 上午10點"], size=22, gap=10)
b.ex("B1", "完成句子", "設計", "Trasformare un'idea in qualcosa di utile è 設計.",
     "把想法變成好用的東西，叫___。", instr="Completare", size=22, gap=10)
b.ex("B1", "單選", "C", "deTour presenta 14 opere.",
     "deTour設計節一共展出幾件作品？", opts=["A. 4件", "B. 10件", "C. 14件"], size=22, gap=10)
b.para("Trucco per ricordare: impara prima 入圍, poi 星光大道 (il red carpet alle 17:00, prima della cerimonia), poi la cerimonia （頒獎） alle 18:30.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與安排　Pianificare", 25)
c.para("Per pianificare una settimana servono parole del tempo. Questa settimana: 時間軸 (linea del tempo), 取捨 (scegliere), 開幕 (apertura) e 閉幕 (chiusura).", 22)
c.expl("Quattro parole per pianificare in questo numero: 時間軸, 取捨, 開幕, 閉幕.")
c.para("時間軸 è una linea del tempo — cinque grandi date in una riga. 取捨 vuol dire scegliere: non puoi vedere tutto. 開幕 è un'apertura; 閉幕 è una chiusura — deTour chiude il 29 nov.", 22)
c.ex("B2", "單選", "A", "MegaBox apre il 23 nov., il primo riferimento.",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. MegaBox開幕", "B. 爵士閉幕", "C. 電競總決賽"], size=22, gap=10)
c.ex("B2", "完成句子", "時間軸", "Leggi la linea del tempo per pianificare la settimana.",
     "先看___，再決定去哪一件。", instr="Completare", size=22, gap=10)
c.ex("B2", "單選", "C", "deTour chiude il 29 nov.",
     "deTour設計節哪天閉幕？", opts=["A. 11月22日", "B. 11月24日", "C. 11月29日"], size=22, gap=10)
c.ex("B2", "完成句子", "取捨", "Non puoi vedere tutto: scegli.",
     "五件大事同一週，要學會___。", instr="Completare", size=22, gap=10)
c.para("Non servono molte parole per pianificare — imparane quattro e la settimana ti sembrerà più vicina.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「deTour 11月20日到12月29日」", "→「deTour 11月20日到11月29日，一共10天」", "deTour dura dal 20 al 29 nov., 10 giorni — non fino al 29 dic."),
    ("「黑色星期五是11月28日」", "→「黑色星期五是11月27日（週五），11月28日是週六」", "Il Black Friday è venerdì 27 nov.; il 28 nov. è sabato."),
    ("「主燈秀每小時一次」", "→「主燈秀每半小時一次，17:30到23:00一共12場」", "Lo spettacolo principale si ripete ogni mezz'ora: 12 volte, dalle 17:30 alle 23:00."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　Clinica degli errori", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「一到週末，耶誕城就熱鬧起來。」 — 一…就… vuol dire appena X, allora Y. Fai la tua: 一看到聖誕樹，就想拍照 (appena vedi l'albero, vuoi fare una foto)."
wcn = "Struttura: 一…就… — appena X, allora Y. Fai la tua frase."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Struttura della frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：上週日，我穿紅色衣服去看封王遊行，為龍隊喝采。晚上回家看金馬獎轉播，等得獎名單揭曉。這個週末，我想去新北耶誕市集看電競總決賽。——台北小讀者（編輯範例）」"
lcn = "Lettera di esempio della redazione — non è una vera lettera. Nota: VOL.4 prometteva lettere vere; nessuna è arrivata in tempo per la stampa. Resta l'esempio e l'invito resta aperto."
lt2 = "延期披露：VOL.4曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　Angolo dei lettori", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　Frasi della settimana — parola per parola dagli articoli di questo numero", 27, "sans", True, OLIVE)
quotes = [
    ("「得獎名單在典禮當天晚上揭曉」", "I vincitori sono annunciati la sera stessa.", "p. 1"),
    ("「封王遊行從天母棒球場出發」", "La parata scudetto parte dal Tianmu Baseball Stadium.", "p. 1"),
    ("「小雪之後，天氣一天比一天冷」", "Dopo Xiaoxue, ogni giorno è più freddo del precedente.", "p. 2"),
    ("「主燈秀每半小時一次，每次5分鐘」", "Lo spettacolo di luci principale ogni mezz'ora, 5 minuti ogni volta.", "p. 2"),
    ("「得獎片進戲院，不要錯過」", "I film premiati arrivano al cinema — non perdeteli.", "p. 3"),
    ("「不完美，更美好」", "Meglio, non perfetto.", "p. 3"),
    ("「穿上紅色衣服，一起上街為龍隊喝采」", "Vestitevi di rosso, scendete in strada, fate il tifo per i Dragons.", "p. 4"),
    ("「香港聖誕，從中環開始」", "Il Natale di Hong Kong inizia a Central.", "p. 5"),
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
p.text(MX + 28, py + 44, "下期預告　La prossima settimana (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：金馬獎得獎名單完整報導、得獎片進戲院、聖誕市集與耶誕演唱會，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
