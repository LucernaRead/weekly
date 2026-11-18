# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P8 test & keys (keys generated from the registry).
# Test flow A-E, then a writing strip (task + model + photo), then keys.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-de/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P8 · test & keys
CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　Test & Lösungen", "Lucerna", "第8版　本週大測驗　全部答案　Der große Wochentest und alle Lösungen")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　Richtig oder falsch", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "Die Parade ist am Sonntag, 22. Nov., um 14:00 Uhr.",
     "封王遊行11月22日下午2點出發。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "Die Zeremonie ist am 22. Nov., nicht am 15. Nov.",
     "金馬獎頒獎典禮在11月15日。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Disney-Weihnachten beginnt am 17. Nov.",
     "香港迪士尼聖誕11月17日開始。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "deTour schließt am 29. Nov.",
     "deTour設計節11月29日閉幕。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Xiaoxue ist am 22. Nov.",
     "小雪在11月22日。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B2", "完形單選", "A", "Kenny G schließt das Jazzfestival am 24. Nov.",
     "爵士音樂節11月24日由肯尼·基收尾。(A. 對 · B. 錯)", size=13.8, gap=0)
f.head("B　本週大測驗　Der große Quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "Die Parade endet am Taipei Dome.",
     "封王遊行終點是哪裡？ A. 天母棒球場 · B. 台北大巨蛋 · C. 駁二", size=13.8, gap=0)
f.ex("A2", "單選", "B", "20.–29. Nov. inklusive sind 10 Tage.",
     "deTour設計節一共幾天？ A. 9天 · B. 10天 · C. 11天", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Xiaoxue ist der 20. Sonnenabschnitt.",
     "小雪是二十四節氣的第幾個？ A. 第20個 · B. 第2個 · C. 第24個", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Die Hauptlichtshow dauert jedes Mal 5 Minuten.",
     "耶誕城主燈秀每次幾分鐘？ A. 30分鐘 · B. 5分鐘 · C. 1小時", size=13.8, gap=0)
f.ex("B1", "單選", "C", "587 Filme eingereicht.",
     "金馬獎有幾部影片報名？ A. 87部 · B. 57部 · C. 587部", size=13.8, gap=0)
f.ex("B1", "單選", "A", "18. Nov. bis 5. Jan. sind 49 Tage.",
     "中環聖誕小鎮一共幾天？ A. 49天 · B. 48天 · C. 45天", size=13.8, gap=0)
f.ex("B2", "單選", "A", "17. Nov.–3. Jan. sind 48 Tage.",
     "迪士尼聖誕一共幾天？ A. 48天 · B. 38天 · C. 58天", size=13.8, gap=0)
f.ex("B2", "單選", "B", "Die Esports-Finals spielen am 28.–29. Nov.",
     "電競總決賽在哪兩天？", opts=["A. 11月27、28日", "B. 11月28、29日", "C. 11月29、30日"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "100 Punkte werden in EasyCard-Guthaben umgewandelt.",
     "滿幾個U幣可以換成悠遊卡儲值金？ A. 100個 · B. 50個 · C. 10個", size=13.8, gap=0)
f.ex("B2", "單選", "B", "Vom 23. bis 27. Nov. sind es 4 Tage.",
     "MegaBox 11月23日開幕，黑色星期五11月27日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=13.8, gap=0)
f.head("C　完成句子　Sätze vervollständigen", 21, OLIVE, 5)
f.ex("A2", "完成句子", "封王", "Den Meistertitel sichern heißt 封王.",
     "拿下總冠軍，叫___。", instr="Lückentext", size=13.8, gap=0)
f.ex("A2", "完成句子", "黑色", "《善男信女》 ist eine schwarze Komödie.",
     "《善男信女》是香港___喜劇。", instr="Lückentext", size=13.8, gap=0)
f.ex("B1", "完成句子", "點收", "Prüfe die Lieferung, bevor du die Schachtel öffnest.",
     "包裹到了，先___再拆箱。", instr="Lückentext", size=13.8, gap=0)
f.ex("B1", "完成句子", "入圍", "Nominiert sein heißt 入圍.",
     "被選進得獎名單，叫___。", instr="Lückentext", size=13.8, gap=0)
f.ex("B1", "完成句子", "遊行", "Ein Festzug heißt 遊行.",
     "大家走上街頭慶祝，叫___。", instr="Lückentext", size=13.8, gap=0)
f.ex("B1", "完成句子", "集點", "Punkte sammeln heißt 集點.",
     "每次運動累積點數，叫___。", instr="Lückentext", size=13.8, gap=0)
f.ex("B1", "完成句子", "主燈秀", "Die Hauptlichtshow wiederholt sich jede halbe Stunde.",
     "耶誕城的___每半小時一次。", instr="Lückentext", size=13.8, gap=0)
f.ex("B1", "完成句子", "市集", "Ein Markt heißt 市集.",
     "賣東西、逛街的地方，叫___。", instr="Lückentext", size=13.8, gap=0)
f.ex("B2", "完成句子", "時間軸", "Lies die Zeitachse, um die Woche zu planen.",
     "先看___，再決定去哪一件。", instr="Lückentext", size=13.8, gap=0)
f.ex("B2", "完成句子", "閉幕", "deTour schließt am 29. Nov.",
     "11月29日也是deTour設計節___的日子。", instr="Lückentext", size=13.8, gap=0)
f.head("D　讀一讀，答一答　Lesen und antworten", 20, OLIVE, 5)  # fan-out de: was 21, HEAD TOO WIDE (W47 de precedent: 21 -> 20)
f.para("阿玲住在香港。11月29日（週日）早上，她先查好設計節的時間，中午去中環PMQ看deTour最後一天。下午，她去國際金融中心看city'super聖誕品味嘉年華，嘉年華中午12點到晚上9點。晚上回家，她和媽媽一起看耶誕城主燈秀的照片。同一天，新北耶誕城有電競總決賽。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "A", "Sie besucht deTour im PMQ in Central um die Mittagszeit.",
     "阿玲週日中午去哪裡？ A. 中環PMQ · B. 天母棒球場 · C. 駁二", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Der Karneval läuft 12:00–21:00 Uhr.",
     "city'super嘉年華幾點開始？ A. 12:00 · B. 11:00 · C. 9:00", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Der Karneval ist im IFC.",
     "city'super嘉年華在哪裡？ A. 國際金融中心商場 · B. 九龍灣MegaBox · C. 中環皇后像廣場", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Reihenfolge: erst das Designfestival, dann der Karneval.",
     "這一天她的順序是？", opts=["A. 先看設計節，再看嘉年華", "B. 先看嘉年華，再看設計節", "C. 只看電競總決賽"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "Der 29. Nov. ist deTours letzter Tag.",
     "11月29日還是哪一個日子？", opts=["A. deTour設計節最後一天", "B. 金馬獎頒獎典禮", "C. 爵士音樂節開幕"], size=13.8, gap=0)
f.head("E　情景說話　Sprechen im Kontext", 21, OLIVE, 5)
f.ex("B1", "完形單選", "A", "Die Parade ist am Sonntag, 22. Nov.",
     "— 封王遊行哪天出發？ — ___出發。(A. 11月22日 · B. 11月15日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "deTour schließt am 29. Nov.",
     "— deTour設計節哪天閉幕？ — ___(A. 11月29日 · B. 11月22日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Die Hauptlichtshow dauert jedes Mal 5 Minuten.",
     "— 主燈秀每次幾分鐘？ — ___(A. 5分鐘 · B. 30分鐘)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Die Zeremonie ist am 22. Nov.",
     "— 金馬獎哪天頒獎？ — ___(A. 11月22日 · B. 11月15日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Xiaoxue ist der 20. Sonnenabschnitt.",
     "— 小雪是第幾個節氣？ — ___(A. 第20個 · B. 第2個)", size=13.8, gap=0)
f.ex("B2", "完形單選", "A", "Sobald das Wochenende kommt, wird Christmasland lebendig: 一…就….",
     "— 一到週末，耶誕城就怎麼樣？ — ___(A. 很熱鬧 · B. 沒有人)", size=13.8, gap=0)
f.end_report()

# ================= F · writing strip (task + model) =================
# The notes photo fills the flow's last column below the last test item.
img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Foto: Notizen mit einem Bleistift — CC0 (Unsplash)")
MODELO = ("早上我先列好清單，查好設計節的時間，才出門。"
          "11月29日是星期日，也是deTour設計節的最後一天。中午，我去中環PMQ看設計節，免費入場。"
          "下午，我去國際金融中心看聖誕品味嘉年華。晚上回家，我和媽媽一起看耶誕城主燈秀的照片。"
          "一天看了兩件大事，聖誕節快到了，出門要記得保暖。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30  # full-width strip below the test flow (bottom 1050)
p.hline(MX, RIGHT, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　寫一寫　Schreiben", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(開放題，範文如下)", f"Offene Aufgabe – der Mustertext steht in Abschnitt F oben ({NCHARS} Zeichen)")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Schreiben", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的一天：11月29日》：11月29日你做了什麼？看了哪一件大事？天氣怎麼樣？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "Musterantwort: " + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

# ================= keys =================
ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　Lösungsschlüssel — in Seitenreihenfolge, mit einer kurzen deutschen Notiz zu jedem Item", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Alle Notizen auf Deutsch　✓ = der Schreib-Mustertext", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Seite {pg} —", 13.0, "sans", True, OLIVE, lh=1.12, gap=1, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, "sans", False, INK, lh=1.12, gap=1, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, exercises total:", len(REG))
