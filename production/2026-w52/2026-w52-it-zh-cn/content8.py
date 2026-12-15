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
f.ex("B1", "单选", "A", "超级杯决赛在12月22日周二",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "决赛在米兰圣西罗球场举行",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "15轮后拉齐奥积39分",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "拉齐奥对罗马2–1结束",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "圣诞节是12月25日周五",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "单选", "B", "2027年圣雷莫 Campioni 组（成名歌手组）有25位",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "预算法案修正案约有6558项",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "三部新片12月25日上映",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "单选", "B", "圣斯德望日是12月26日周六",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "单选", "A", "2027年圣雷莫音乐节2月16日至20日举行",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "单选", "A", "42.0%的人认为潘内托内不可或缺",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "单选", "B", "上巴迪亚回转夜赛在12月21日周一",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "单选", "B", "预算法案须不迟于12月31日通过",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "单选", "B", "«政府提议»还不是法律",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "单选", "B", "搜索最多的运动员是扬尼克·辛纳",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "单选", "A", "意甲1月2日周六重启",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "朱利亚在电视上看决赛",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "单选", "A", "马尔科周二晚上去圣西罗球场",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "单选", "A", "圣斯德望日是12月26日周六",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "单选", "A", "最佳标题是«Una settimana di Natale»",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "造句", "Martedì è il 22 dicembre.", "星期几放在前面",
     "martedì / è / il 22 dicembre → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "La finale è martedì.", "主语 + 动词 + 星期",
     "la finale / è / martedì → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "A che ora è la finale?", "问句以«a che ora»开头",
     "a che ora / è / la finale / ? → ___", instr="造句", size=15.5, gap=1)
f.ex("B1", "造句", "Il mercatino chiude a Bolzano.", "主语 + 动词 + 地点",
     "il mercatino / chiude / a Bolzano → ___", instr="造句", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "找错误", "Martedì", "2026年12月22日是周二，不是周一",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("A2", "找错误", "La manovra", "«manovra»是阴性：la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("B1", "找错误", "Venerdì", "圣诞节是12月25日周五，不是周六",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("B2", "找错误", "39 punti", "拉齐奥积39分，不是34分",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["il giorno più corto dell'anno",
             "una sola partita decide il trofeo",
             "il cibo che resta dopo il pranzo di Natale",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["finale secca = 一场比赛定胜负 (b)", "capolista = 积分榜第一 (d)",
             "avanzi = 剩下的食物 (c)", "solstizio = 白昼最短的一天 (a)"],
            instr="把词和释义配对")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "单选", "A", "biglietti = 球场的座位票",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "alle 21 = 比赛时间",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "单选", "B", "quanto costa? = 问价格",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "pagare con carta = 用卡付款",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "决赛12月22日在圣西罗球场",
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
f.bridge(f"写作主题没有唯一正确答案，范文（{NWORDS} 词）在下面。")
f.ex("B1", "写作", "(tema aperto, testo modello sotto)", f"H 区范文（{NWORDS} 词）",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="写作", size=15.5, gap=1)
f.para("范文：" + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "写信与读信：写作是本周最后一道练习。",
            "照片：Johannes Vermeer — Wikimedia Commons，公版")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　参考答案 — 按版面分页排列，找到题号即可", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "每条答案附简短说明 · ✓ = 写作主题", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第 {pg} 版 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
