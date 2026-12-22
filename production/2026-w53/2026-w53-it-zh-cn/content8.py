# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　练习与答案", "La Lucerna", "第8版　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "单选", "A", "广场跨年夜在12月31日周四",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "Rai从巴勒莫直播",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "米兰有20000个名额",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "博尔米奥滑降赛在12月28日",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "元旦是1月1日周五",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "单选", "B", "圣雷莫2027 Campioni组有25位",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "经典跨年大餐57.78欧元",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "三部新片1月1日上映",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "单选", "B", "主显节是1月6日周三",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "单选", "A", "圣雷莫2027在2月16日至20日举行",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "单选", "A", "整个假期出行的人中91%留在意大利",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "单选", "B", "意大利杯四分之一决赛在12月29日与30日",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "单选", "B", "预算法案须在12月31日前批准",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "单选", "B", "«Il governo propone»还不是法律",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "单选", "B", "凤凰歌剧院1月1日的音乐会在11时15分",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "单选", "A", "意甲1月2日周六恢复",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Giulia去巴勒莫的广场",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "单选", "A", "Marco周四晚上留在家里吃跨年大餐",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "单选", "A", "La Befana（主显节老妇）在1月6日",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "单选", "A", "最好的标题是《Una settimana di Capodanno》",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "造句", "Giovedì è il 31 dicembre.", "星期几放在前面",
     "giovedì / è / il 31 dicembre → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "Il concerto è giovedì.", "主语＋动词＋星期",
     "il concerto / è / giovedì → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "A che ora è il brindisi?", "问句以a che ora开头",
     "a che ora / è / il brindisi / ? → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "La Serie A riprende sabato.", "主语＋动词＋星期",
     "la Serie A / riprende / sabato → ___", instr="造句", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "找错误", "Giovedì", "2026年12月31日是周四，不是周五",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("A2", "找错误", "La manovra", "manovra是阴性：la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("B1", "找错误", "2 gennaio", "意甲1月2日恢复，不是12月31日",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("B2", "找错误", "25", "圣雷莫Campioni组25位，不是24位",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["due giorni di ferie, sei giorni a casa",
             "a mezzanotte si alza il bicchiere",
             "lo Stato spende un dodicesimo al mese",
             "la grande cena del 31 dicembre"],
            ["b", "d", "a", "c"],
            ["brindisi = 午夜举杯 (b)", "cenone = 12月31日的大餐 (d)",
             "ponte = 两个节日之间的假期 (a)", "esercizio provvisorio = 每月十二分之一 (c)"],
            instr="把词和释义配对")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "单选", "A", "prenotazione = 预留的位置",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "a mezzanotte = 举杯的时刻",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "单选", "B", "quanto costa? = 多少钱",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "pagare con carta = 刷卡付款",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "广场庆典在12月31日",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"写作题（没有唯一正确答案）；范文（{NWORDS}词）在下方。")
f.ex("B1", "写作", "（开放题，范文见下方）", f"范文见H栏（{NWORDS}词）",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="写作", size=15.5, gap=1)
f.para("范文：" + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "写信与读信：写作是本周最后一道练习。",
            "照片：Johannes Vermeer — Wikimedia Commons，公共领域")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　参考答案 — 按版面分页排列，找到题号即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "每道答案附简短说明 · ✓ = 写作题", 19.5, "sans", False, GREY, anchor="end")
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
