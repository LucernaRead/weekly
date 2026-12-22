# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　測驗與答案", "La Lucerna", "第8版　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "單選", "A", "廣場跨年夜在12月31日週四",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "Rai從巴勒莫直播",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "米蘭有20000個名額",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "博爾米奧滑降賽在12月28日",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "元旦是1月1日週五",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "單選", "B", "聖雷莫2027 Campioni組有25位",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "經典跨年大餐57.78歐元",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "三部新片1月1日上映",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "單選", "B", "主顯節是1月6日週三",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "單選", "A", "聖雷莫2027在2月16日至20日舉行",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "單選", "A", "整個假期出遊的人裡，91%留在義大利",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "單選", "B", "義大利盃八強賽在12月29日和30日",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "單選", "B", "預算法案最遲12月31日通過",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "單選", "B", "«Il governo propone»還不是法律",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "單選", "B", "鳳凰歌劇院1月1日音樂會在11時15分",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "單選", "A", "義甲1月2日週六重啟",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Giulia去巴勒莫廣場",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "單選", "A", "Marco週四晚上留在家吃跨年大餐",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "單選", "A", "La Befana（主顯節老婦）在1月6日",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "單選", "A", "最佳標題是《Una settimana di Capodanno》",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "造句", "Giovedì è il 31 dicembre.", "星期幾放前面",
     "giovedì / è / il 31 dicembre → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "Il concerto è giovedì.", "主詞＋動詞＋星期",
     "il concerto / è / giovedì → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "A che ora è il brindisi?", "問句以a che ora開頭",
     "a che ora / è / il brindisi / ? → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "La Serie A riprende sabato.", "主詞＋動詞＋星期",
     "la Serie A / riprende / sabato → ___", instr="造句", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "找錯誤", "Giovedì", "2026年12月31日是週四，不是週五",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("A2", "找錯誤", "La manovra", "manovra是陰性：la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("B1", "找錯誤", "2 gennaio", "義甲1月2日重啟，不是12月31日",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("B2", "找錯誤", "25", "聖雷莫Campioni組25位，不是24位",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["due giorni di ferie, sei giorni a casa",
             "a mezzanotte si alza il bicchiere",
             "lo Stato spende un dodicesimo al mese",
             "la grande cena del 31 dicembre"],
            ["b", "d", "a", "c"],
            ["brindisi = 午夜舉杯 (b)", "cenone = 12月31日大餐 (d)",
             "ponte = 夾在兩節日間的假 (a)", "esercizio provvisorio = 每月十二分之一 (c)"],
            instr="詞和意思配對")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "單選", "A", "prenotazione = 預留的位子",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "a mezzanotte = 舉杯時刻",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "單選", "B", "quanto costa? = 多少錢",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "pagare con carta = 刷卡付錢",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "廣場慶典在12月31日",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"寫作題（沒有唯一正確答案）；範文（{NWORDS}詞）在下方。")
f.ex("B1", "寫作", "（開放題，範文在下方）", f"範文在H欄（{NWORDS}詞）",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="寫作", size=15.5, gap=1)
f.para("範文：" + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "寫信和讀信：寫作是本週最後一題。",
            "照片：Johannes Vermeer — Wikimedia Commons，公有領域")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　答案 — 按版整理，依題號找", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "每題答案附簡短說明 · ✓ = 寫作題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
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
