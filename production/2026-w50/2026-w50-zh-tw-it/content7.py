# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-it/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Lingua", "Lucerna", "語言聚焦　三個級別　三個主題　Tre livelli, tre temi")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕市集的話　Mercatino", 25)
a.para("Arriva Natale: prima impara quattro parole: 聖誕, 市集, 燈飾, 熱紅酒.", 22)
a.expl("Quattro parole di Natale: 聖誕, 市集, 燈飾, 熱紅酒.")
a.para("聖誕 è Natale, 市集 è un mercato, 燈飾 sono le luci di Natale, 熱紅酒 è vino rosso scaldato: quando fa freddo, berlo ti scalda. Il mercatino tedesco di Natale a Taipei apre l'11 dicembre: 84 bancarelle, la domenica fino alle 20:00.", 22)
a.ex("A2", "完成句子", "燈飾", "Le luci di Natale della Christmasland sono bellissime.",
     "耶誕城的___很漂亮，晚上去最美。", instr="Completare", size=22, gap=10)
a.ex("A2", "單選", "A", "Il mercatino tedesco a Taipei è allo Yuanshan Expo Park.",
     "德國聖誕市集台北場在哪裡？", opts=["A. 圓山花博公園", "B. 市民廣場", "C. 中環"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "Quando fa freddo, un vin brulé ti scalda.",
     "德國市集有熱___。", instr="Completare", size=22, gap=10)
a.ex("A2", "單選", "C", "Il mercatino a Taipei la domenica è aperto fino alle 20:00.",
     "德國市集台北場星期日到幾點？", opts=["A. 晚上9點", "B. 下午5點", "C. 晚上8點"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。冬天冷了，在家讀一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　演唱會的話　Concerti", 25)
b.para("Anche i concerti hanno le loro parole: 壓軸, 開場, 完售, 最終回.", 22)
b.expl("Quattro parole dei concerti: 壓軸, 開場, 完售, 最終回.")
b.para("壓軸 è l'ultimo cantante a salire sul palco, 開場 il primo, 完售 significa che i biglietti sono tutti esauriti, 最終回 è l'ultimo concerto di un tour. I biglietti degli Stray Kids a Taipei sono esauriti; 劉若英 canta l'ultima tappa di 《飛行日》 il 5 dicembre.", 22)
b.ex("B1", "完成句子", "壓軸", "盧廣仲 è il gran finale del 12 dicembre.",
     "盧廣仲是12月12日的___。", instr="Completare", size=22, gap=10)
b.ex("B1", "單選", "B", "I biglietti per gli Stray Kids a Taipei sono tutti esauriti.",
     "Stray Kids台北場門票怎麼樣？", opts=["A. 還有很多票", "B. 全部賣完了", "C. 12月12日才開賣"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "L'ultima tappa del tour 《飛行日》 di 劉若英 è alla Taipei Arena.",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="Completare", size=22, gap=10)
b.ex("B1", "單選", "A", "I JANNABI a Taipei iniziano alle 18:00.",
     "12月5日JANNABI台北場幾點開始？", opts=["A. 18:00", "B. 19:30", "C. 18:30"], size=22, gap=10)
b.para("Prima impara 壓軸, poi 開場, poi 完售 e 最終回.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與選擇　Scelte", 25)
c.para("Per organizzare la settimana, impara le parole del tempo: 時間軸, 取捨, 同夜, 預算.", 22)
c.expl("Quattro parole per organizzare il tempo: 時間軸, 取捨, 同夜, 預算.")
c.para("時間軸 è una linea con i grandi eventi di ogni giorno. 取捨 è scegliere: non si può vedere tutto, bisogna scegliere prima una cosa. 同夜 è la stessa sera: il 12 dicembre Taipei e New Taipei cantano la stessa notte. 預算 è quanto si pensa di spendere.", 22)
c.ex("B2", "單選", "C", "Sulla linea del tempo le prime cose sono 大雪 e le nuove regole sulle 零股.",
     "時間軸上，12月12日之前最早的是哪一件？", opts=["A. 演唱會", "B. 菊展閉幕", "C. 大雪、零股新制"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "Prima guarda la linea del tempo, poi decidi dove andare.",
     "先看___，再決定去哪一件。", instr="Completare", size=22, gap=10)
c.ex("B2", "單選", "B", "La sera del 12 dicembre ci sono due grandi spettacoli.",
     "12月12日同一晚有幾場大秀？", opts=["A. 1場", "B. 2場", "C. 4場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "Non si può vedere tutto: bisogna imparare a scegliere.",
     "同一天看不完所有活動，要學會___。", instr="Completare", size=22, gap=10)
c.para("Non serve imparare molte parole del tempo: bastano quattro, e la settimana è chiara.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「阿凡達12月19日上映」", "→「《阿凡達：火與燼》典藏版12月8日發行；12月19日是去年首映一週年，不是新上映」", "Il 19 dicembre è l'anniversario della prima, non una nuova uscita."),
    ("「德國市集台北場星期日到晚上9點」", "→「台北場星期日到晚上8點，星期五、六才到晚上9點」", "Domenica fino alle 20:00, non 21:00."),
    ("「TPBL 12月11日是星期六」", "→「12月11日是星期五，12日是星期六，13日是星期日」", "L'11 dicembre è venerdì, non sabato."),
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
wt = "「耶誕城不但有演唱會，而且有聖誕市集。」La struttura 「不但……而且……」 significa non solo una cosa, ma anche un'altra. Prova a fare una frase tu: ___不但___，而且___."
wcn = "Struttura: 不但……而且……. Prova tu."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　La struttura", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月12日晚上，我想和爸爸去新北市民廣場看耶誕城演唱會，看盧廣仲壓軸。12月13日，我想去士林官邸看菊展，菊展那天閉幕。——台北小讀者（編輯範例）」"
lcn = "Esempio, non una vera lettera."
lt2 = "Avviso di rinvio: il VOL.6 aveva annunciato che da questo numero avremmo pubblicato vere lettere dei lettori e il miglior tema a pagina 8; alla chiusura non abbiamo ricevuto lettere o temi pubblicabili, perciò in questo numero pubblichiamo ancora esempi della redazione e continuiamo a raccoglierli. La tua lettera: nel prossimo numero."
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
    ("「盧廣仲和玖壹壹壓軸登場」", "盧廣仲 e i 玖壹壹 sono i gran finale, uno per sera.", "p. 1"),
    ("「大雪在12月7日報到」", "大雪 cade il 7 dicembre.", "p. 2"),
    ("「德國聖誕市集台北場開幕」", "Il mercatino tedesco di Natale a Taipei apre l'11 dicembre.", "p. 1"),
    ("「香港冬日巡禮有三區小鎮」", "Il WinterFest di Hong Kong ha tre zone: Central, Tsim Sha Tsui e Causeway Bay.", "p. 3"),
    ("「菊展12月13日閉幕」", "La mostra dei crisantemi finisce il 13 dicembre.", "p. 3"),
    ("「TPBL本週四場比賽」", "Questa settimana la TPBL ha quattro partite.", "p. 4"),
    ("「Stray Kids台北只有一場」", "Gli Stray Kids fanno un solo concerto a Taipei.", "p. 5"),
    ("「先選一件，其他的留到下次」", "Scegli prima la cosa che vuoi vedere di più.", "p. 6"),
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
p.text(MX + 28, py + 44, "下期預告　Prossimo numero (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：德國聖誕市集桃園場開幕、HBL複賽新竹開打、台中耶誕嘉年華，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
