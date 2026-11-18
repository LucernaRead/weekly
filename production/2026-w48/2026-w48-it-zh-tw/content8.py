# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-zh-tw/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　練習與答案", "La Lucerna", "第 8 版　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "完形單選", "A", "義大利 3–1 戰勝法國",
     "L'Italia batte 3–1 la ___ a San Siro. (A. Francia · B. Belgio)", size=15.5, gap=1)
f.ex("B1", "完形單選", "B", "比利時 4–1 戰勝義大利",
     "Il Belgio vince ___ contro l'Italia. (A. 3–1 · B. 4–1)", size=15.5, gap=1)
f.ex("B1", "完形單選", "A", "法國小組 13 分第一",
     "La Francia chiude il girone con ___ punti. (A. 13 · B. 10)", size=15.5, gap=1)
f.ex("B1", "完形單選", "B", "米蘭書城在米蘭開幕",
     "BookCity apre lunedì 23 novembre a ___. (A. Torino · B. Milano)", size=15.5, gap=1)
f.ex("B1", "完形單選", "B", "都靈電影節 11 月 24 日開幕",
     "Il Torino Film Festival apre martedì ___ novembre. (A. 23 · B. 24)", size=15.5, gap=1)
f.ex("B1", "完形單選", "A", "修正案截止 11 月 17 日",
     "Il termine per gli emendamenti è il ___ novembre. (A. 17 · B. 23)", size=15.5, gap=1)
f.ex("B1", "完形單選", "A", "將臨期從 11 月 29 日開始",
     "L'Avvento comincia domenica ___ novembre. (A. 29 · B. 25)", size=15.5, gap=1)
f.ex("B1", "完形單選", "A", "黑五在 11 月 27 日週五",
     "Il Black Friday è venerdì ___ novembre. (A. 27 · B. 30)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "單選", "B", "義大利小組 10 分第三",
     "L'Italia ha chiuso il girone con... A. 13 punti · B. 10 punti · C. 12 punti", size=15.5, gap=1)
f.ex("A2", "單選", "B", "皮奧·艾斯波西托對法國進兩球",
     "Pio Esposito segna contro la Francia... A. un gol · B. due gol · C. tre gol", size=15.5, gap=1)
f.ex("A2", "單選", "A", "米蘭書城是第 15 屆",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 32ª edizione", size=15.5, gap=1)
f.ex("B1", "單選", "C", "反暴力求助電話是 1522",
     "Il numero contro la violenza è... A. 112 · B. 97 · C. 1522", size=15.5, gap=1)
f.ex("B1", "單選", "B", "波札諾市集有 112 間小木屋",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "單選", "A", "法案須在 12 月 31 日前通過",
     "La manovra deve essere approvata entro... A. il 31 dicembre · B. il 17 novembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "單選", "B", "政府提議不等於法律",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "單選", "B", "第一張紅長椅在都靈",
     "La prima panchina rossa nasce... A. a Roma · B. a Torino · C. a Milano", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Sara vive a Milano: lunedì 23 novembre va all'apertura di BookCity e ascolta Colson Whitehead. Marco vive a Torino: martedì 24 novembre va all'apertura del Torino Film Festival e vede il film di Roland Joffé. Venerdì 27 novembre, Sara compra un libro in sconto e Marco compra un biglietto per il cinema: è il Black Friday, ma la cultura non va in sconto.", 16.5, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Sara 去米蘭書城開幕",
     "Chi va all'apertura di BookCity? A. Marco · B. Sara · C. i due", size=15.5, gap=1)
f.ex("A2", "單選", "A", "Marco 週二去都靈電影節",
     "Marco, martedì, va... A. al Torino Film Festival · B. a BookCity · C. al mercatino", size=15.5, gap=1)
f.ex("A2", "單選", "B", "打折書是 Sara 買的",
     "Il libro in sconto è comprato da... A. Marco · B. Sara · C. nessuno", size=15.5, gap=1)
f.ex("A2", "單選", "A", "標題概括兩個城市、兩個開幕",
     "Il titolo migliore è... A. «Due città, due aperture» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "造句", "Lunedì è il 23 novembre.", "時間詞在前",
     "lunedì / è / il 23 novembre → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "BookCity apre a Milano il 23 novembre.", "主語 + 動詞 + 地點 + 日期",
     "BookCity / apre / a Milano / il 23 novembre → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "A che ora apre il festival?", "疑問詞組在句首",
     "a che ora / apre / il festival / ? → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "Il libro si legge a Milano.", "主語 + 動詞 + 地點",
     "il libro / si legge / a Milano → ___", instr="造句", size=15.5, gap=1)
f.head("E　TRADUCI", 22, OLIVE, 5)
f.ex("A2", "翻譯", "11 月 25 日需要 1522 這個號碼。", "對照原文",
     "Per il 25 novembre serve il numero 1522. → ___", instr="翻譯成繁體中文", size=15.5, gap=1)
f.ex("B1", "翻譯", "週一，米蘭書城開幕。", "對照原文",
     "Lunedì apre BookCity a Milano. → ___", instr="翻譯成繁體中文", size=15.5, gap=1)
f.ex("B1", "翻譯", "週五是黑色星期五。", "對照原文",
     "Venerdì è il Black Friday. → ___", instr="翻譯成繁體中文", size=15.5, gap=1)
f.ex("B2", "翻譯", "文本仍可能改變。", "對照原文",
     "Il testo può ancora cambiare. → ___", instr="翻譯成繁體中文", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["la rimonta", "il girone", "la panchina rossa", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il recupero di una squadra che va sotto",
             "il simbolo delle donne uccise",
             "il gruppo di squadre in un torneo"],
            ["b", "d", "c", "a"],
            ["rimonta = 逆轉 b", "girone = 小組 d", "panchina rossa = 紅長椅 c", "Avvento = 將臨期 a"],
            instr="把詞和釋義配對")
f.head("G　DIALOGO A BOOKCITY", 22, OLIVE, 5)
f.ex("B1", "完形單選", "B", "libro = 書",
     "— Cerco un ___ di Ariosto. (A. biglietto · B. libro)", size=15.5, gap=1)
f.ex("B1", "完形單選", "A", "poema = 長詩",
     "— L'Orlando furioso è un ___. (A. poema · B. film)", size=15.5, gap=1)
f.ex("B1", "完形單選", "B", "quanto costa? = 多少錢",
     "— Quanto ___ questo libro? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "完形單選", "A", "pagare con carta = 刷卡",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "完形單選", "B", "米蘭書城持續到 11 月 29 日",
     "— BookCity dura fino al ___. (A. 6 dicembre · B. 29 novembre)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Lunedì 23 novembre vado a BookCity, a Milano: è il primo giorno della festa dei libri e ascolto Colson Whitehead al Teatro Dal Verme. "
          "Martedì guardo un film a Torino, al festival del cinema: 120 titoli, e io ne scelgo uno solo. "
          "Mercoledì leggo in piazza, con un libro nuovo. Venerdì compro un libro in sconto: è il Black Friday, ma la lettura non va in sconto. "
          "Domenica 29 novembre torno a casa, accendo la prima candela dell'Avvento e finisco il libro: una settimana di libri, cinema e calcio, come nel giornale.")
NWORDS = len(MODELO.split())
f.bridge(f"寫作題（無唯一答案）；範文（{NWORDS} 詞）見下。")
f.ex("B1", "寫作", "（開放題，範文如下）", f"範文見本版 H 區（{NWORDS} 詞）",
     "«La tua settimana di libri» Scrivi 80–100 parole: un libro, un film, un mercatino.", instr="寫作", size=15.5, gap=1)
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
p.text(MX, 1382, "RISPOSTE　參考答案 — 按版面分頁排列，找到題號即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "每題附一句繁體中文簡析　帶 ✓ 的為範文題", 19.5, "sans", False, GREY, anchor="end")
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
