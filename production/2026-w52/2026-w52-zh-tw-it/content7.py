# -*- coding: utf-8 -*-
# W52 zh-tw core, VOL.9: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Lingua", "Lucerna", "語言聚焦　三個級別　三個主題　Tre livelli, tre temi")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　連假的話　Parole di riposo", 25)
a.para("連假來了，先學四個詞：連假、湯圓、冬節圓、做冬。", 22)
a.expl("Quattro parole dei giorni liberi: lianjia, tangyuan, dongjieyuan, zuodong.")
a.para("連假就是連著放好幾天假，湯圓是糯米做的圓球，冬節圓是台灣冬至吃的紅白小湯圓，做冬是香港人冬至全家吃團年飯。12月25日到27日，台港都有三天連假。", 22)
a.ex("A2", "完成句子", "連假", "Tre giorni liberi: lianjia.",
"12月25日到27日是三天___。", instr="Completare", size=22, gap=10)
a.ex("A2", "單選", "A", "I dongjieyuan sono rossi e bianchi.",
"冬節圓是什麼顏色？", opts=["A. 紅白兩色", "B. 黑白兩色", "C. 只有白色"], size=22, gap=10)
a.ex("A2", "完成句子", "做冬", "Cena zuodong a Hong Kong.",
"香港冬至全家吃團年飯，叫___。", instr="Completare", size=22, gap=10)
a.ex("A2", "單選", "C", "Il solstizio è martedì 22 dicembre.",
"今年冬至是星期幾？", opts=["A. 星期一", "B. 星期五", "C. 星期二"], size=22, gap=10)
a.end_report()
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。連假在家，讀一本好書。",
              "Photo: Eli Francis — CC0 (Unsplash via Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　訂票考試的話　Biglietti, esami", 25)
b.para("年底到了，訂票和考試的話都要學：疏運、拼假、交換禮物、期末考。", 22)
b.expl("Quattro parole di fine anno: shuyun, pinjia, scambio di regali, esami finali.")
b.para("疏運就是連假加開班次送大家回家，拼假就是請幾天假連成長假，交換禮物是抽籤送禮物，期末考是學期最後的考試。訂票要趁早。", 22)
b.ex("B1", "完成句子", "疏運", "Treni aggiuntivi: shuyun.",
"連假加開班次，叫連假___。", instr="Completare", size=22, gap=10)
b.ex("B1", "單選", "B", "Quattro giorni di ferie per dieci liberi.",
"請四天假連放十天，叫什麼？", opts=["A. 疏運", "B. 拼假", "C. 做冬"], size=22, gap=10)
b.ex("B1", "完成句子", "期末考", "Esami finali: qimokao.",
"大學生12月21日起考___。", instr="Completare", size=22, gap=10)
b.ex("B1", "單選", "A", "Lo scambio di regali tira a sorte.",
"交換禮物先做什麼？", opts=["A. 抽籤", "B. 訂票", "C. 佔位"], size=22, gap=10)
b.para("先學疏運，再學拼假，然後是交換禮物和期末考。", 22)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　台港用語　Due elenchi", 25)
c.para("同一個節日，兩地說法不同：公眾假期、團年飯、自由座、收官。", 22)
c.expl("Quattro parole a confronto: giorno festivo ufficiale, cena in famiglia, posto senza posto assegnato, ultimo giorno.")
c.para("香港說公眾假期，台灣說國定假日；香港做冬吃團年飯，台灣冬至吃冬節圓；高鐵自由座不用對號入座；活動最後一天叫收官，耶誕城12月27日收官。", 22)
c.ex("B2", "單選", "C", "Hong Kong dice giorno festivo ufficiale.",
"香港怎麼說國定假日？", opts=["A. 連假", "B. 寒假", "C. 公眾假期"], size=22.5, gap=10)
c.ex("B2", "完成句子", "收官", "Ultimo giorno: shouguan.",
"耶誕城12月27日___。", instr="Completare", size=22, gap=10)
c.ex("B2", "單選", "B", "I posti senza posto assegnato non sono numerati.",
"高鐵自由座是什麼意思？", opts=["A. 免費座位", "B. 不用對號入座", "C. 站票"], size=22.5, gap=10)
c.ex("B2", "完成句子", "團年飯", "Cena in famiglia: tuannianfan.",
"香港做冬，全家吃___。", instr="Completare", size=22, gap=10)
c.para("分清兩地用語，繁體中文就讀得更準。", 22)
c.end_report()

bx = COLX[3]
errs = [
    ("「冬至是12月21日」", "→「台灣時間冬至是12月22日清晨4點50分」", "Solstizio: 22 dicembre, ora di Taiwan."),
    ("「12月25日台灣放假是因為聖誕節」", "→「台灣這天是行憲紀念日，香港才是聖誕節公眾假期」", "Taiwan: Giorno della Costituzione; Hong Kong: Natale, giorno festivo ufficiale."),
    ("「耶誕城跨年夜也開放」", "→「耶誕城12月27日收官，跨年夜不開放」", "Il Christmasland chiude il 27 dicembre."),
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
wt = "「湯圓還沒吃完，連假就來了。」句式「還沒……就……」表示第一件事沒做完，第二件事已經來了。自己造一句：___還沒___，___就___了。"
wcn = "Struttura: hai mei ... jiu ... — prima che una cosa finisca, arriva la prossima."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　La struttura", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月22日晚上，我想和媽媽一起搓湯圓，紅的白的各一半。12月25日連假第一天，我想去板橋看耶誕城的燈，27日就收官了，要趕快去。——新北小讀者（編輯範例）」"
lcn = "Esempio della redazione, non una lettera vera. La promessa passa al VOL.10."
lt2 = "延期披露：VOL.8曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　Angolo dei lettori", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　Frasi della settimana — parola per parola dagli articoli", 27, "sans", True, OLIVE)
quotes = [
    ("「湯圓還沒吃完，聖誕連假就來了」", "I tangyuan non sono ancora finiti e già arriva la vacanza.", "p. 1"),
    ("「請四天假，可以連放十天」", "Quattro giorni di ferie ne fanno dieci.", "p. 2"),
    ("「平安夜有八年來最大滿月」", "La luna piena più grande in otto anni.", "p. 2"),
    ("「冬至吃湯圓，香港做冬吃團年飯」", "Tangyuan qui, cena in famiglia là.", "p. 3"),
    ("「耶誕城最後一天是12月27日」", "Il Christmasland finisce il 27 dicembre.", "p. 1"),
    ("「臺北馬拉松風雨中跑完，女子破紀錄」", "La maratona intera parte domenica alle 6:30, la mezza alle 7:00.", "p. 4"),
    ("「期末考還沒考完，連假就來了」", "Gli esami non sono ancora finiti e già arriva la vacanza.", "p. 5"),
    ("「先訂票，再排連假的行程」", "Prima prenota i biglietti, poi organizza il programma dei giorni liberi.", "p. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期預告　Prossimo numero (VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：12月31日跨年夜，台北101煙火「一起點亮未來」、維多利亞港倒數，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
