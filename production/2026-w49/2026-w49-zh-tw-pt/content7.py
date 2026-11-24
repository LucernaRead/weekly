# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Língua", "Lucerna", "語言聚焦　三個級別　三個主題　Três níveis, três temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕市集的話　Natal", 25)
a.para("O Natal traz as suas próprias palavras. Esta semana: 聖誕 (Natal), 市集 (mercado), 燈飾 (luzes) e 熱紅酒 (vinho quente).", 22)
a.expl("Quatro palavras de Natal deste número: 聖誕, 市集, 燈飾, 熱紅酒.")
a.para("聖誕 é Natal — a época começa em Taipei e Hong Kong. 市集 é um mercado — o mercado alemão de New Taipei. 燈飾 são as luzes de Natal. 熱紅酒 é vinho quente, morno e doce.", 22)
a.ex("A2", "完成句子", "燈飾", "As luzes de Natal são lindíssimas.",
     "耶誕城的___很漂亮，晚上去最美。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "C", "O mercado de New Taipei fica no Civic Plaza.",
     "德國聖誕市集新北場在哪裡？", opts=["A. 中環", "B. 駁二", "C. 市民廣場"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "O vinho quente aquece-te.",
     "德國市集有香腸、豬腳，還有熱___。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "B", "A época de Natal de Gongguan abre a 5 de dez.",
     "公館聖誕季從哪天開始？", opts=["A. 12月3日", "B. 12月5日", "C. 12月4日"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。12月5日，去閱讀節找一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　電影與音樂　Cinema e música", 25)
b.para("O cinema e a música partilham as manchetes desta semana. Agrupa as palavras e elas ficam: cinema （得獎、首封） e música （最終回、開唱）.", 22)
b.expl("Agrupa as palavras: cinema (得獎/首封), música (最終回/開唱).")
b.para("得獎 significa vencer um prémio; 首封 significa vencer um grande prémio pela primeira vez. 最終回 é o último espetáculo de uma digressão; 開唱 significa começar a cantar.", 22)
b.ex("B1", "完成句子", "首封", "Vencer pela primeira vez é 首封.",
     "劉冠廷第一次拿影帝，叫___影帝。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "C", "《善男信女》 venceu o melhor filme e o melhor argumento original.",
     "《善男信女》得了哪兩個獎？", opts=["A. 最佳導演、最佳剪輯", "B. 最佳動畫片、最佳改編劇本", "C. 最佳劇情片、最佳原著劇本"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "O final da digressão é 最終回.",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "C", "JANNABI começa às 18:00.",
     "JANNABI台北場幾點開始？", opts=["A. 19:30", "B. 19:00", "C. 18:00"], size=22, gap=10)
b.para("Truque de memória: aprende primeiro 首封, depois 最終回, depois 開唱.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與選擇　Tempo e escolha", 25)
c.para("Para planear uma semana são precisas palavras de tempo. Esta semana: 時間軸 (linha do tempo), 取捨 (escolher), 同夜 (a mesma noite) e 壓軸 (o ato final).", 22)
c.expl("Quatro palavras de planeamento deste número: 時間軸, 取捨, 同夜, 壓軸.")
c.para("時間軸 é uma linha do tempo — cinco datas importantes numa linha. 取捨 significa escolher: não podes ver tudo. 同夜 significa a mesma noite — 5 de dez., quatro espetáculos. 壓軸 é o ato final de um espetáculo.", 22)
c.ex("B2", "單選", "C", "A TPBL começa a 2 de dez., a primeira marca.",
     "時間軸上，12月5日之前最早的是哪一件？", opts=["A. 開唱夜", "B. 阿信開唱", "C. TPBL開打"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "Lê a linha do tempo para planear a semana.",
     "先看___，再決定去哪一件。", instr="Completar", size=22, gap=10)
c.ex("B2", "單選", "B", "Quatro grandes espetáculos na noite de 5 de dez.",
     "12月5日同一晚有幾場大秀？", opts=["A. 2場", "B. 4場", "C. 6場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "Não dá para ver tudo: escolhe.",
     "八件大事同一天，要學會___。", instr="Completar", size=22, gap=10)
c.para("Não é preciso muitas palavras para planear — aprende quatro e a semana vai parecer mais próxima.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「最佳動畫片是《滄海情深》」", "→「最佳動畫片是《滄海琴聲》」", "O melhor filme de animação é 《滄海琴聲》, também melhor argumento adaptado."),
    ("「HBL本週在新竹開打」", "→「HBL預賽11月26日打完，本週無賽事，下一階段12月14日才到新竹」", "A fase preliminar da HBL terminou a 26 de nov.; a próxima fase é a 14 de dez."),
    ("「德國聖誕市集台北場12月4日開幕」", "→「新北場12月4日開幕，台北場12月11日才開幕」", "O mercado alemão: New Taipei a partir de 4 de dez., Taipei a partir de 11 de dez."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　Clínica de erros", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「天氣越冷，耶誕城越熱鬧。」 — a estrutura 越…越… significa quanto mais X, mais Y. Cria a tua: 天氣越冷，就越想喝熱紅酒。"
wcn = "Estrutura: 越…越… — quanto mais X, mais Y. Cria a tua própria frase."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Estrutura de frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：11月22日晚上，我和媽媽一起看金馬獎轉播，等得獎名單揭曉。12月5日，我想去中正紀念堂看臺灣閱讀節，下午去市民廣場逛德國聖誕市集。——台北小讀者（編輯範例）」"
lcn = "Uma carta de exemplo da redação — não uma carta real. No VOL.5 prometemos cartas reais a partir deste número; até ao fecho não chegou nenhuma. A promessa passa agora para o VOL.7."
lt2 = "延期披露：VOL.5曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　Cantinho dos leitores", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　Frases da semana — palavra por palavra dos artigos desta edição", 27, "sans", True, OLIVE)
quotes = [
    ("「《善男信女》奪得最佳劇情片」", "We Are Born Good venceu o melhor filme.", "p. 1"),
    ("「阿信第一次開個人演唱會」", "Ashin dá o seu primeiro concerto a solo.", "p. 1"),
    ("「冬天真的來了」", "O inverno chegou mesmo.", "p. 2"),
    ("「德國聖誕市集連續第七年在台舉辦」", "O mercado de Natal alemão regressa a Taiwan pelo sétimo ano.", "p. 2"),
    ("「《善男信女》現正熱映中」", "We Are Born Good já está em exibição.", "p. 3"),
    ("「臺灣閱讀節邁入第15年」", "O Festival de Leitura de Taiwan faz 15 anos.", "p. 3"),
    ("「12月5日，台港同夜開唱」", "A 5 de dez., Taipei e Hong Kong cantam na mesma noite.", "p. 5"),
    ("「先選一件，其他的留到下次」", "Escolhe um e deixa o resto para a próxima vez.", "p. 6"),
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
p.text(MX + 28, py + 44, "下期預告　Na próxima semana (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：12月5日四場演唱會現場情況、德國市集台北場開幕、新北耶誕演唱會，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
