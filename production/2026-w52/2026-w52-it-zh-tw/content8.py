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
f.ex("B1", "單選", "A", "義大利超級盃決賽在12月22日週二。",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "決賽在米蘭的聖西羅球場舉行。",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "拉齊奧在15輪後積分39分。",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "拉齊奧對羅馬以2–1結束。",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "聖誕節是12月25日週五。",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "單選", "B", "2027年聖雷莫成名歌手組共25位。",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "預算法案修正案約有6,558件。",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "三部新片在12月25日上映。",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "單選", "B", "聖斯德望日是12月26日週六。",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "單選", "A", "2027年聖雷莫在2月16日至20日舉行。",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "單選", "A", "42.0%的人認為米蘭水果麵包不可或缺。",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "單選", "B", "Alta Badia的曲道賽在12月21日週一。",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "單選", "B", "預算法案須最遲在12月31日獲通過。",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "單選", "B", "「Il governo propone」還不是法律。",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "單選", "B", "搜尋成長最多的運動員是Jannik Sinner。",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "單選", "A", "義甲在1月2日週六重啟。",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "單選", "B", "Giulia在電視上看決賽。",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "單選", "A", "Marco週二晚上去聖西羅。",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "單選", "A", "聖斯德望日是12月26日週六。",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "單選", "A", "最好的標題是「Una settimana di Natale」。",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "造句", "Martedì è il 22 dicembre.", "星期幾放在最前面。",
     "martedì / è / il 22 dicembre → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "La finale è martedì.", "主語 + 動詞 + 星期",
     "la finale / è / martedì → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "A che ora è la finale?", "問句以「a che ora」開頭。",
     "a che ora / è / la finale / ? → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "Il mercatino chiude a Bolzano.", "主語 + 動詞 + 地點",
     "il mercatino / chiude / a Bolzano → ___", instr="造句", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "找錯誤", "Martedì", "2026年12月22日是週二，不是週一。",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="改錯", size=15.5, gap=1)
f.ex("A2", "找錯誤", "La manovra", "«manovra»是陰性：la manovra。",
     "«Il manovra è legge.» L'errore è: ___", instr="改錯", size=15.5, gap=1)
f.ex("B1", "找錯誤", "Venerdì", "聖誕節是12月25日週五，不是週六。",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="改錯", size=15.5, gap=1)
f.ex("B2", "找錯誤", "39 punti", "拉齊奧積分39分，不是34分。",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="改錯", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "詞彙配對",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["一年中最短的一天",
             "一場比賽決定獎盃",
             "聖誕午餐後剩下的食物",
             "積分榜第一、領先的球隊"],
            ["b", "d", "c", "a"],
            ["finale secca = 單場決賽 (b)", "capolista = 積分榜第一 (d)",
             "avanzi = 剩下的食物 (c)", "solstizio = 最短的一天 (a)"],
            instr="詞彙配對")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "單選", "A", "biglietti = 球場的座位票",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "alle 21 = 比賽時間",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "單選", "B", "quanto costa? = 價格",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "pagare con carta = 用卡付款",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "單選", "A", "決賽在12月22日，於聖西羅。",
     "— La finale è il ___ dicembre. (A. 22 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Martedì 22 dicembre vado a San Siro con mia madre a vedere la finale di Supercoppa. "
          "Alle 21 la partita comincia: Inter e Lazio, una sola sera, un solo trofeo. "
          "Mia madre tifa Lazio, perché è prima in classifica e non ha mai perso. "
          "Io dico che l'Inter è più forte nelle finali: ha già vinto campionato e Coppa. "
          "Alla fine, chi vince alza la coppa sotto le luci di Milano. "
          "Il biglietto costa poco, e la sera è fredda ma bellissima. "
          "Una finale, due squadre, una sola notte: la Supercoppa è tornata a casa.")
NWORDS = len(MODELO.split())
f.bridge(f"寫作主題（沒有唯一正確答案）；範本（{NWORDS}詞）在下方。")
f.ex("B1", "寫作", "（開放主題，範本在下方）", f"H區範本（{NWORDS}詞）",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="寫作", size=15.5, gap=1)
f.para("範本： " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "寫信與讀信：寫作是本週最後一項練習。",
            "圖片：Johannes Vermeer — Wikimedia Commons，公有領域")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　答案 — 按版整理", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "每題附簡短講解 · ✓ = 寫作主題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第{pg}版 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
