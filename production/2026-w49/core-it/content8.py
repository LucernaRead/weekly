# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/core-it/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　练习与答案", "La Lucerna", "第 8 版　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "抽签在 12 月 6 日周日",
     "Il sorteggio è domenica ___ dicembre. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "意大利是第一档球队",
     "L'Italia è ___ di serie. (A. seconda · B. testa)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "拉齐奥 12 轮 32 分",
     "La Lazio ha ___ punti dopo 12 giornate. (A. 32 · B. 30)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "亚特兰大–国米 4–4",
     "Atalanta–Inter finisce ___. (A. 4–4 · B. 1–5)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "大教堂集市 12 月 1 日开张",
     "Il mercatino del Duomo apre il ___ dicembre. (A. 1º · B. 8)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "圣雷莫新声决赛 12 月 11 日",
     "La finale di Sanremo Giovani è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "修正案约 6,600 项",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.600 · B. 660)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "圣母节在 12 月 8 日",
     "L'Immacolata è l'___ dicembre. (A. 7 · B. 8)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "单选", "B", "抽签在贝尔法斯特",
     "Il sorteggio di Euro 2028 è... A. a Roma · B. a Belfast · C. a Milano", size=15.5, gap=1)
f.ex("A2", "单选", "A", "预选赛 2027 年 3 月开打",
     "Le qualificazioni a Euro 2028 cominciano... A. a marzo 2027 · B. a dicembre 2026 · C. a giugno 2028", size=15.5, gap=1)
f.ex("A2", "单选", "A", "米兰书城是第 15 届",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 12ª edizione", size=15.5, gap=1)
f.ex("B1", "单选", "B", "博尔扎诺集市有 112 间小木屋",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "单选", "A", "法案须在 12 月 29 日前通过",
     "La manovra deve essere approvata entro... A. il 29 dicembre · B. il 17 novembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "单选", "B", "政府提议不等于法律",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "单选", "B", "胜者由音乐委员会选出",
     "Il vincitore di Sanremo Giovani è scelto... A. dal televoto · B. dalla commissione musicale · C. dal pubblico", size=15.5, gap=1)
f.ex("B1", "单选", "B", "圣安布罗焦节只在米兰放假",
     "Sant'Ambrogio è festa... A. in tutta Italia · B. solo a Milano · C. solo a Roma", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Luca vive a Milano: lunedì 7 dicembre non va a scuola, è Sant'Ambrogio, e va a Oh Bej! Oh Bej! con suo padre. Anna vive a Roma: martedì 8 dicembre, festa dell'Immacolata, va al mercatino di piazza Navona con sua madre. Domenica 6 dicembre, alle 18, Luca e Anna guardano il sorteggio in televisione: l'Italia scopre il girone di Euro 2028. E Luca accende la seconda candela dell'Avvento.", 16.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Luca 去 Oh Bej! Oh Bej!",
     "Chi va a Oh Bej! Oh Bej!? A. Anna · B. Luca · C. i due", size=15.5, gap=1)
f.ex("A2", "单选", "A", "Anna 周二去纳沃纳广场集市",
     "Anna, martedì 8 dicembre, va... A. al mercatino di piazza Navona · B. a scuola · C. a Bolzano", size=15.5, gap=1)
f.ex("A2", "单选", "A", "抽签在 12 月 6 日周日",
     "Il sorteggio è domenica... A. 6 dicembre · B. 7 dicembre · C. 8 dicembre", size=15.5, gap=1)
f.ex("A2", "单选", "A", "标题概括两个城市、一个桥周",
     "Il titolo migliore è... A. «Due città, un ponte» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "造句", "Domenica è il 6 dicembre.", "时间词在前",
     "domenica / è / il 6 dicembre → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "Il sorteggio è a Belfast.", "主语 + 动词 + 地点",
     "il sorteggio / è / a Belfast → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "A che ora è il sorteggio?", "疑问词组在句首",
     "a che ora / è / il sorteggio / ? → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "Il mercatino apre a Bolzano.", "主语 + 动词 + 地点",
     "il mercatino / apre / a Bolzano → ___", instr="造句", size=15.5, gap=1)
f.head("E　TRADUCI", 22, OLIVE, 5)
f.ex("A2", "翻译", "周日贝尔法斯特抽签。", "对照原文",
     "Domenica c'è il sorteggio a Belfast. → ___", instr="翻译", size=15.5, gap=1)
f.ex("B1", "翻译", "周一米兰是圣安布罗焦节。", "对照原文",
     "Lunedì è Sant'Ambrogio a Milano. → ___", instr="翻译", size=15.5, gap=1)
f.ex("B1", "翻译", "周五第 14 轮开打。", "对照原文",
     "Venerdì comincia la 14ª giornata. → ___", instr="翻译", size=15.5, gap=1)
f.ex("B2", "翻译", "文本仍可能改变。", "对照原文",
     "Il testo può ancora cambiare. → ___", instr="翻译", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["il sorteggio", "la capolista", "il presepe", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il momento in cui si decide chi gioca contro chi",
             "il simbolo di Natale, a Napoli un'arte",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["sorteggio = 抽签 b", "capolista = 领跑者 d", "presepe = 圣诞马槽 c", "Avvento = 将临期 a"],
            instr="把词和释义配对")
f.head("G　DIALOGO AL MERCATINO", 22, OLIVE, 5)
f.ex("B1", "完形单选", "A", "regalo = 礼物",
     "— Cerco un ___ di Natale. (A. regalo · B. biglietto)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "arte = 艺术",
     "— Il presepe è un'___. (A. arte · B. film)", size=15.5, gap=1)
f.ex("B1", "完形单选", "B", "quanto costa? = 多少钱",
     "— Quanto ___ questa candela? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "pagare con carta = 刷卡",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "完形单选", "A", "博尔扎诺有 112 间小木屋",
     "— A Bolzano le casette sono ___. (A. 112 · B. 443)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Sabato 5 dicembre comincio il ponte dell'Immacolata: quattro giorni di vacanza, dal 5 all'8 dicembre. "
          "Vado al mercatino di Bolzano, in piazza Walther: 112 casette, luci e dolci. "
          "Domenica 6 dicembre guardo Lazio–Atalanta alle 15, poi il sorteggio di Euro 2028 alle 18: l'Italia scopre il girone. "
          "Lunedì 7 dicembre leggo un libro nuovo e preparo i regali. "
          "Martedì 8 dicembre, festa dell'Immacolata, torno a casa con un regalo: un libro per me e uno per mia sorella. "
          "Quattro giorni di Natale, calcio e libri.")
NWORDS = len(MODELO.split())
f.bridge(f"写作题（无唯一答案）；范文（{NWORDS} 词）见下。")
f.ex("B1", "写作", "（开放题，范文如下）", f"范文见本版 H 区（{NWORDS} 词）",
     "«Il tuo ponte dell'Immacolata» Scrivi 80–100 parole: un mercatino, una partita, il sorteggio.", instr="写作", size=15.5, gap=1)
f.para("Testo modello: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
# ---- Vermeer image under the exercises flow (measured slot, col 3) ----
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Una donna scrive una lettera: la scrittura è l'ultimo esercizio della settimana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio pubblico")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

# ================= RISPOSTE =================
p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　参考答案 — 按版面分页排列，找到题号即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "每题附一句中文简析　带 ✓ 的为范文题", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "写作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.14, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-valutazione.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
