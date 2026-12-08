# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　練習與答案", "La Lucerna", "第 8 版　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "單選", "A", "義大利的Dunesday是12月16日週三。",
     "Il Dunesday in Italia è mercoledì ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "《Dune – Parte Tre》是維倫紐瓦的作品。",
     "«Dune – Parte Tre» è di ___. (A. Villeneuve · B. Özpetek)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "拉齊奧14輪後36分。",
     "La Lazio ha ___ punti dopo 14 giornate. (A. 36 · B. 33)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "博洛尼亞–羅馬1–0結束。",
     "Bologna–Roma finisce ___. (A. 1–0 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "IMU尾款12月16日到期。",
     "Il saldo IMU scade il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", "單選", "B", "《薩拉·聖雷莫》在12月11日。",
     "«Sarà Sanremo» è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "預算法案修正案約6,558條。",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "奧茲佩特克的電影12月17日上映。",
     "Il film di Özpetek esce il ___ dicembre. (A. 17 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "單選", "B", "美國的Dunesday是12月18日週五。",
     "Il Dunesday negli Stati Uniti è... A. mercoledì 16 dicembre · B. venerdì 18 dicembre · C. domenica 20 dicembre", size=15.5, gap=1)
f.ex("A2", "單選", "A", "聖雷莫2027於2月16–20日舉辦。",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "單選", "A", "莫雷蒂的電影以觀影人數居第一。",
     "Il film di Moretti è primo per... A. numero di spettatori · B. incassi · C. durata", size=15.5, gap=1)
f.ex("B1", "單選", "B", "主教座堂市集1月6日結束。",
     "Il Mercatino in Duomo chiude... A. il 20 dicembre · B. il 6 gennaio · C. il 25 dicembre", size=15.5, gap=1)
f.ex("B1", "單選", "B", "預算法案須在12月30–31日之前通過。",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "單選", "B", "《政府提案》還不是法律。",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "單選", "B", "艾力克斯·方塔納是傑克·拉·弗里亞隊的。",
     "Alex Fontana era nella squadra di... A. Emma Marrone · B. Jake La Furia · C. Stefano De Martino", size=15.5, gap=1)
f.ex("B1", "單選", "A", "聖誕停戰期持續到1月7日。",
     "La tregua di Natale dura fino a... A. giovedì 7 gennaio · B. domenica 20 dicembre · C. venerdì 25 dicembre", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: mercoledì 16 dicembre va al cinema a vedere «Dune – Parte Tre» con suo fratello. Marco vive a Milano: giovedì 17 dicembre va a vedere il film di Özpetek con sua madre. Venerdì 18 dicembre Giulia compra i regali al mercatino, Marco prepara il panettone. Sabato 19 dicembre Giulia guarda la finale di «Ballando», Marco guarda Roma–Juventus.", 16.5, lh=1.3, split=False)
f.ex("A2", "單選", "B", "茱莉亞去看《Dune》。",
     "Chi va a vedere Dune? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "單選", "A", "馬可12月17日週四去電影院看奧茲佩特克。",
     "Marco, giovedì 17 dicembre, va... A. al cinema a vedere Özpetek · B. al mercatino · C. a scuola", size=15.5, gap=1)
f.ex("A2", "單選", "A", "《與星共舞》決賽在12月19日週六。",
     "La finale di «Ballando» è sabato... A. 19 dicembre · B. 17 dicembre · C. 16 dicembre", size=15.5, gap=1)
f.ex("A2", "單選", "A", "最好的標題是《電影院的一週》。",
     "Il titolo migliore è... A. «Una settimana al cinema» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "造句", "Mercoledì è il 16 dicembre.", "星期先寫。",
     "mercoledì / è / il 16 dicembre → ___", instr='造句', size=15.5, gap=1)
f.ex("B1", "造句", "Il Dunesday è mercoledì.", '主語 + 動詞 + 星期',
     "il Dunesday / è / mercoledì → ___", instr='造句', size=15.5, gap=1)
f.ex("B1", "造句", "A che ora è la finale?", "問句以《a che ora》開頭。",
     "a che ora / è / la finale / ? → ___", instr='造句', size=15.5, gap=1)
f.ex("B1", "造句", "Il mercatino apre a Milano.", '主語 + 動詞 + 場所',
     "il mercatino / apre / a Milano → ___", instr='造句', size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "找錯誤", "Mercoledì", "2026年12月16日是週三，不是週二。",
     "«Il Dunesday è martedì 16 dicembre.» L'errore è: ___", instr='改正', size=15.5, gap=1)
f.ex("A2", "找錯誤", "La manovra", '«manovra» è femminile → la manovra',
     "«Il manovra è legge.» L'errore è: ___", instr='改正', size=15.5, gap=1)
f.ex("B1", "找錯誤", "18 dicembre", "罷工是12月18日週五，不是19日。",
     "«Lo sciopero è venerdì 19 dicembre.» L'errore è: ___", instr='改正', size=15.5, gap=1)
f.ex("B2", "找錯誤", "36 punti", "拉齊奧36分，不是33分。",
     "«La Lazio ha 33 punti.» L'errore è: ___", instr='改正', size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["il Dunesday", "la capolista", "la tredicesima", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il giorno in cui escono Dune e Avengers insieme",
             "la mensilità in più che arriva a dicembre",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ['Dunesday = Dune與Avengers同日上映的日子 (b)', 'capolista = 積分榜第一 (d)', 'tredicesima = 多領的一個月薪水 (c)', 'Avvento = 聖誕前四個週日 (a)'],
            instr='把詞和釋義配對')
f.head("G　DIALOGO AL CINEMA", 22, OLIVE, 5)
f.ex("B1", "單選", "A", 'biglietti = 電影票',
     "— Cerco due ___ per «Dune – Parte Tre». (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "單選", "A", 'due ore e mezza = 片長兩個半小時',
     "— Il film dura ___. (A. due ore e mezza · B. tre euro)", size=15.5, gap=1)
f.ex("B1", "單選", "B", 'quanto costa? = 價格',
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "單選", "A", 'pagare con carta = 用卡付款',
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "《Dune》12月16日在義大利上映。",
     "— «Dune» esce il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 16 dicembre vado al cinema con mio fratello a vedere «Dune – Parte Tre». "
          "Alle 20.45 il film comincia: il deserto di Arrakis, la sabbia, le dune. "
          "Mio fratello, invece, vuole vedere «Avengers: Doomsday»: dice che i supereroi sono più divertenti. "
          "Io dico che Dune è più bello: la storia, le immagini, la musica. "
          "Alla fine vediamo Dune, e giovedì torniamo per il film di Özpetek. "
          "Il biglietto costa poco, e il popcorn è buono. "
          "Una sera al cinema, due film, un solo giorno: il Dunesday.")
NWORDS = len(MODELO.split())
f.bridge(f"寫作主題（沒有唯一正確答案），範文（{NWORDS} 詞）在下面。")
f.ex("B1", "寫作", "(tema aperto, testo modello sotto)", f"H 區範文（{NWORDS} 詞）",
     "«Una sera al cinema» Scrivi 80–100 parole: una sera al cinema, i film, il tuo pronostico.", instr='寫作', size=15.5, gap=1)
f.para("範文：" + MODELO, 16, lh=1.3, split=False)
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
p.text(RIGHT, 1382, "每條答案附簡短說明 · ✓ = 寫作主題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第 {pg} 版 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == '寫作':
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
