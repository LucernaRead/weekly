# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Língua", "Lucerna", "語言聚焦　三個級別　三個主題　Três níveis, três temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕的話　Palavras de Natal", 25)
a.para("O Natal traz suas próprias palavras. Esta semana: 聖誕 (Natal), 市集 (mercado), 亮燈 (acender as luzes) e 打卡 (tirar uma foto).", 22)
a.expl("Quatro palavras de Natal nesta edição: 聖誕, 市集, 亮燈, 打卡.")
a.para("聖誕 é o Natal — a temporada começa em Central. 市集 é um mercado — o mercado de inverno do World of Frozen. 亮燈 quer dizer acender as luzes: a cerimônia de acendimento da árvore. 打卡 quer dizer tirar uma foto nas redes sociais.", 22)
a.ex("A2", "完成句子", "聖誕", "25 de dezembro é o Natal.",
     "12月25日是___節。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "A", "A Christmas Town fica na Statue Square.",
     "中環聖誕小鎮在哪裡？", opts=["A. 皇后像廣場", "B. 天母棒球場", "C. 駁二"], size=22, gap=10)
a.ex("A2", "完成句子", "市集", "Um mercado é 市集.",
     "賣東西、逛街的地方，叫___。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "A", "A cerimônia de acendimento da árvore é 亮燈禮.",
     "聖誕樹亮燈的儀式，叫什麼？", opts=["A. 亮燈禮", "B. 感謝祭", "C. 閉幕禮"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。",
              "Foto: autor desconhecido — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　金馬與設計　Cinema e design", 25)
b.para("O cinema e o design dividem as manchetes desta semana. Agrupe as palavras: cinema （入圍、頒獎、得獎） e design （設計、展區、作品）.", 22)
b.expl("Agrupe as palavras: cinema (入圍/頒獎), design (設計/作品).")
b.para("入圍 quer dizer estar indicado; 頒獎 quer dizer entregar os prêmios. 得獎 quer dizer ganhar um prêmio. 設計 quer dizer design — a deTour apresenta 14 obras em três zonas.", 22)
b.ex("B1", "完成句子", "入圍", "Ser indicado é 入圍.",
     "被選進最後的得獎名單，叫___。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "A", "A cerimônia começa às 18:30 em 22 nov.",
     "金馬獎頒獎典禮幾點開始？", opts=["A. 晚上6點30分", "B. 下午2點", "C. 上午10點"], size=22, gap=10)
b.ex("B1", "完成句子", "設計", "Transformar uma ideia em algo útil é 設計.",
     "把想法變成好用的東西，叫___。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "C", "A deTour apresenta 14 obras.",
     "deTour設計節一共展出幾件作品？", opts=["A. 4件", "B. 10件", "C. 14件"], size=22, gap=10)
b.para("Truque de memória: aprenda primeiro 入圍, depois 星光大道 (o tapete vermelho às 17:00, antes da cerimônia), e depois a cerimônia （頒獎） às 18:30.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與安排　Planejar", 25)
c.para("Para planejar uma semana, é preciso palavras de tempo. Esta semana: 時間軸 (linha do tempo), 取捨 (escolher), 開幕 (abertura) e 閉幕 (encerramento).", 22)
c.expl("Quatro palavras para planejar nesta edição: 時間軸, 取捨, 開幕, 閉幕.")
c.para("時間軸 é uma linha do tempo — cinco datas importantes numa linha. 取捨 quer dizer escolher: não dá para ver tudo. 開幕 é uma abertura; 閉幕 é um encerramento — a deTour termina em 29 de nov.", 22)
c.ex("B2", "單選", "A", "O MegaBox abre em 23 de nov., o primeiro marco.",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. MegaBox開幕", "B. 爵士閉幕", "C. 電競總決賽"], size=22, gap=10)
c.ex("B2", "完成句子", "時間軸", "Leia a linha do tempo para planejar a semana.",
     "先看___，再決定去哪一件。", instr="Completar", size=22, gap=10)
c.ex("B2", "單選", "C", "A deTour termina em 29 de nov.",
     "deTour設計節哪天閉幕？", opts=["A. 11月22日", "B. 11月24日", "C. 11月29日"], size=22, gap=10)
c.ex("B2", "完成句子", "取捨", "Não dá para ver tudo: escolha.",
     "五件大事同一週，要學會___。", instr="Completar", size=22, gap=10)
c.para("Não é preciso muitas palavras para planejar — aprenda quatro e a semana vai parecer mais próxima.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「deTour 11月20日到12月29日」", "→「deTour 11月20日到11月29日，一共10天」", "A deTour vai de 20 a 29 de nov., 10 dias — não até 29 de dez."),
    ("「黑色星期五是11月28日」", "→「黑色星期五是11月27日（週五），11月28日是週六」", "A Black Friday é na sexta-feira, 27 de nov.; 28 de nov. é sábado."),
    ("「主燈秀每小時一次」", "→「主燈秀每半小時一次，17:30到23:00一共12場」", "O show principal acontece a cada meia hora: 12 vezes, das 17:30 às 23:00."),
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
wt = "「一到週末，耶誕城就熱鬧起來。」 — 一…就… quer dizer assim que X, então Y. Faça a sua: 一看到聖誕樹，就想拍照 (assim que você vê a árvore, quer tirar uma foto)."
wcn = "Estrutura: 一…就… — assim que X, então Y. Faça a sua própria frase."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Estrutura de frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：上週日，我穿紅色衣服去看封王遊行，為龍隊喝采。晚上回家看金馬獎轉播，等得獎名單揭曉。這個週末，我想去新北耶誕市集看電競總決賽。——台北小讀者（編輯範例）」"
lcn = "Carta de exemplo da redação — não é uma carta real. Nota: a VOL.4 prometia cartas reais; nenhuma chegou a tempo para a impressão. Fica o exemplo e o convite continua aberto."
lt2 = "延期披露：VOL.4曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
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
    ("「得獎名單在典禮當天晚上揭曉」", "Os vencedores são anunciados na noite.", "p. 1"),
    ("「封王遊行從天母棒球場出發」", "O desfile do título sai do Estádio de Beisebol de Tianmu.", "p. 1"),
    ("「小雪之後，天氣一天比一天冷」", "Depois de Xiaoxue, cada dia é mais frio que o anterior.", "p. 2"),
    ("「主燈秀每半小時一次，每次5分鐘」", "O show de luzes principal a cada meia hora, 5 minutos cada vez.", "p. 2"),
    ("「得獎片進戲院，不要錯過」", "Os filmes premiados chegam aos cinemas — não perca.", "p. 3"),
    ("「不完美，更美好」", "Melhor, não perfeito.", "p. 3"),
    ("「穿上紅色衣服，一起上街為龍隊喝采」", "Vista vermelho, vá para a rua, torça pelos Dragons.", "p. 4"),
    ("「香港聖誕，從中環開始」", "O Natal de Hong Kong começa em Central.", "p. 5"),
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
p.text(MX + 28, py + 44, "下期預告　Na próxima semana (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：金馬獎得獎名單完整報導、得獎片進戲院、聖誕市集與耶誕演唱會，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
