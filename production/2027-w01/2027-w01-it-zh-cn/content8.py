# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　练习与答案", "La Lucerna", "本周大测验 + 全部答案")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "单选", "A", "主显节是1月6日星期三",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "全国Befana节在乌尔巴尼亚",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "彩票一等奖是500万",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "打折季1月5日开始",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "1月7日星期四返校",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "单选", "B", "2027年圣雷莫的Campioni有25位",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "彩票一张5欧元",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "«Cambiare l'acqua ai fiori»1月5日上映",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "单选", "B", "主显节是1月6日星期三",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "单选", "A", "2027年圣雷莫在2月16日至20日举行",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "单选", "A", "原价是最近30天里的最低价",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "单选", "B", "Juventus–Torino在1月6日12.30",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "单选", "B", "瓦尔迪法萨的滑降在1月9日星期六",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "单选", "B", "«Il governo propone»还不是法律",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "单选", "B", "De Martino第一次主持圣雷莫",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "单选", "A", "Inter–Juventus在1月10日星期日",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Giulia看着Befana从塔上下来",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "单选", "A", "Marco在米兰看三王巡游",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "单选", "A", "Befana节在1月6日",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "单选", "A", "最好的标题是«Una settimana di Epifania»",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "排序成句", "Mercoledì è il 6 gennaio.", "星期几排在前面",
     "mercoledì / è / il 6 gennaio → ___", instr="排序成句", size=15.5, gap=1)
f.ex("B1", "排序成句", "Il corteo è mercoledì.", "主语 + 动词 + 星期",
     "il corteo / è / mercoledì → ___", instr="排序成句", size=15.5, gap=1)
f.ex("B1", "排序成句", "A che ora è l'estrazione?", "问句以«a che ora»开头",
     "a che ora / è / l'estrazione / ? → ___", instr="排序成句", size=15.5, gap=1)
f.ex("B1", "排序成句", "I saldi cominciano martedì.", "主语 + 动词 + 星期",
     "i saldi / cominciano / martedì → ___", instr="排序成句", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "找错误", "Mercoledì", "2027年1月6日是星期三，不是星期四",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("A2", "找错误", "5 gennaio", "打折季1月5日开始，不是6日",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("B1", "找错误", "7 gennaio", "1月7日返校，不是6日",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.ex("B2", "找错误", "25", "圣雷莫的Campioni是25位，不是24位",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="改正", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "词汇配对",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["同一座城市两支球队之间的比赛",
             "装着Befana糖果的袜子",
             "计算税款所依据的基数",
             "写着价格的小标签"],
            ["b", "d", "a", "c"],
            ["calza = Befana的糖果 (b)", "cartellino = 写着价格的标签 (d)",
             "derby = 同一座城市 (a)", "imponibile = 税款的基数 (c)"],
            instr="把词和释义配对")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "单选", "A", "taglia = 衣服的尺码",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "sconto = 价格的降低",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "单选", "B", "quanto costa? = 多少钱？",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "pagare con carta = 用卡支付",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "单选", "A", "打折季1月5日开始",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"写作题（没有唯一正确答案）；范文（{NWORDS}词）在下面。")
f.ex("B1", "写作", "（开放题，范文在下面）", f"H框中的范文（{NWORDS}词）",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="写作", size=15.5, gap=1)
f.para("范文：" + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "写一封信、读一封信：写作是本周最后一道练习。",
            "照片：Johannes Vermeer — Wikimedia Commons，公共领域")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　答案 — 逐版排列，按题号找", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "每道答案都附简短说明 · ✓ = 写作题", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第{pg}版 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
