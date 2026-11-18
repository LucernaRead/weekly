# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P8 test & keys (keys generated from the registry).
# Test flow A-E, then a writing strip (task + model + photo), then keys.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P8 · test & keys
CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　Test & corrigé", "Lucerna", "第8版　本週大測驗　全部答案　Le grand test de la semaine et tous les corrigés")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　Vrai ou faux", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "Le défilé est dimanche 22 nov., à 14:00.",
     "封王遊行11月22日下午2點出發。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "La cérémonie a lieu le 22 nov., pas le 15 nov.",
     "金馬獎頒獎典禮在11月15日。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Noël à Disney commence le 17 nov.",
     "香港迪士尼聖誕11月17日開始。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "deTour se termine le 29 nov.",
     "deTour設計節11月29日閉幕。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Xiaoxue est le 22 nov.",
     "小雪在11月22日。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B2", "完形單選", "A", "Kenny G clôture le festival de jazz le 24 nov.",
     "爵士音樂節11月24日由肯尼·基收尾。(A. 對 · B. 錯)", size=13.8, gap=0)
f.head("B　本週大測驗　Le grand quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "Le défilé se termine au Taipei Dome.",
     "封王遊行終點是哪裡？ A. 天母棒球場 · B. 台北大巨蛋 · C. 駁二", size=13.8, gap=0)
f.ex("A2", "單選", "B", "Du 20 au 29 nov. inclus, 10 jours.",
     "deTour設計節一共幾天？ A. 9天 · B. 10天 · C. 11天", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Xiaoxue est le 20e terme solaire.",
     "小雪是二十四節氣的第幾個？ A. 第20個 · B. 第2個 · C. 第24個", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Le spectacle de lumières principal dure 5 minutes à chaque fois.",
     "耶誕城主燈秀每次幾分鐘？ A. 30分鐘 · B. 5分鐘 · C. 1小時", size=13.8, gap=0)
f.ex("B1", "單選", "C", "587 films inscrits.",
     "金馬獎有幾部影片報名？ A. 87部 · B. 57部 · C. 587部", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Du 18 nov. au 5 janv., 49 jours.",
     "中環聖誕小鎮一共幾天？ A. 49天 · B. 48天 · C. 45天", size=13.8, gap=0)
f.ex("B2", "單選", "A", "Du 17 nov. au 3 janv., cela fait 48 jours.",
     "迪士尼聖誕一共幾天？ A. 48天 · B. 38天 · C. 58天", size=13.8, gap=0)
f.ex("B2", "單選", "B", "Les finales d'esport se jouent les 28-29 nov.",
     "電競總決賽在哪兩天？", opts=["A. 11月27、28日", "B. 11月28、29日", "C. 11月29、30日"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "100 points se convertissent en crédit EasyCard.",
     "滿幾個U幣可以換成悠遊卡儲值金？ A. 100個 · B. 50個 · C. 10個", size=13.8, gap=0)
f.ex("B2", "單選", "B", "Du 23 au 27 nov., 4 jours.",
     "MegaBox 11月23日開幕，黑色星期五11月27日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=13.8, gap=0)
f.head("C　完成句子　Compléter les phrases", 21, OLIVE, 5)
f.ex("A2", "完成句子", "封王", "Remporter le titre, c'est 封王.",
     "拿下總冠軍，叫___。", instr="Compléter", size=13.8, gap=0)
f.ex("A2", "完成句子", "黑色", "《善男信女》 est une comédie noire.",
     "《善男信女》是香港___喜劇。", instr="Compléter", size=13.8, gap=0)
f.ex("B1", "完成句子", "點收", "Vérifiez la livraison avant d'ouvrir la boîte.",
     "包裹到了，先___再拆箱。", instr="Compléter", size=13.8, gap=0)
f.ex("B1", "完成句子", "入圍", "Être nommé, c'est 入圍.",
     "被選進得獎名單，叫___。", instr="Compléter", size=13.8, gap=0)
f.ex("B1", "完成句子", "遊行", "Une marche de fête, c'est 遊行.",
     "大家走上街頭慶祝，叫___。", instr="Compléter", size=13.8, gap=0)
f.ex("B1", "完成句子", "集點", "Collectionner des points se dit 集點.",
     "每次運動累積點數，叫___。", instr="Compléter", size=13.8, gap=0)
f.ex("B1", "完成句子", "主燈秀", "Le spectacle de lumières principal se répète toutes les demi-heures.",
     "耶誕城的___每半小時一次。", instr="Compléter", size=13.8, gap=0)
f.ex("B1", "完成句子", "市集", "Un marché, c'est 市集.",
     "賣東西、逛街的地方，叫___。", instr="Compléter", size=13.8, gap=0)
f.ex("B2", "完成句子", "時間軸", "Lis la frise chronologique pour planifier ta semaine.",
     "先看___，再決定去哪一件。", instr="Compléter", size=13.8, gap=0)
f.ex("B2", "完成句子", "閉幕", "deTour se termine le 29 nov.",
     "11月29日也是deTour設計節___的日子。", instr="Compléter", size=13.8, gap=0)
f.head("D　讀一讀，答一答　Lire et répondre", 21, OLIVE, 5)
f.para("阿玲住在香港。11月29日（週日）早上，她先查好設計節的時間，中午去中環PMQ看deTour最後一天。下午，她去國際金融中心看city'super聖誕品味嘉年華，嘉年華中午12點到晚上9點。晚上回家，她和媽媽一起看耶誕城主燈秀的照片。同一天，新北耶誕城有電競總決賽。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "A", "Elle visite deTour au PMQ à Central à midi.",
     "阿玲週日中午去哪裡？ A. 中環PMQ · B. 天母棒球場 · C. 駁二", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Le carnaval dure de 12 h à 21 h.",
     "city'super嘉年華幾點開始？ A. 12:00 · B. 11:00 · C. 9:00", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Le carnaval est à l'IFC.",
     "city'super嘉年華在哪裡？ A. 國際金融中心商場 · B. 九龍灣MegaBox · C. 中環皇后像廣場", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Ordre : d'abord le festival de design, puis le carnaval.",
     "這一天她的順序是？", opts=["A. 先看設計節，再看嘉年華", "B. 先看嘉年華，再看設計節", "C. 只看電競總決賽"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "Le 29 nov. est le dernier jour de deTour.",
     "11月29日還是哪一個日子？", opts=["A. deTour設計節最後一天", "B. 金馬獎頒獎典禮", "C. 爵士音樂節開幕"], size=13.8, gap=0)
f.head("E　情景說話　Dire dans le contexte", 21, OLIVE, 5)
f.ex("B1", "完形單選", "A", "Le défilé est dimanche 22 nov.",
     "— 封王遊行哪天出發？ — ___出發。(A. 11月22日 · B. 11月15日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "deTour se termine le 29 nov.",
     "— deTour設計節哪天閉幕？ — ___(A. 11月29日 · B. 11月22日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Le spectacle de lumières principal dure 5 minutes à chaque fois.",
     "— 主燈秀每次幾分鐘？ — ___(A. 5分鐘 · B. 30分鐘)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "La cérémonie est le 22 nov.",
     "— 金馬獎哪天頒獎？ — ___(A. 11月22日 · B. 11月15日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Xiaoxue est le 20e terme solaire.",
     "— 小雪是第幾個節氣？ — ___(A. 第20個 · B. 第2個)", size=13.8, gap=0)
f.ex("B2", "完形單選", "A", "Dès que le week-end arrive, Christmasland s'anime : 一…就….",
     "— 一到週末，耶誕城就怎麼樣？ — ___(A. 很熱鬧 · B. 沒有人)", size=13.8, gap=0)
f.end_report()

# ================= F · writing strip (task + model) =================
# The notes photo fills the flow's last column below the last test item.
img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Photo : prendre des notes au crayon — CC0 (Unsplash)")
MODELO = ("早上我先列好清單，查好設計節的時間，才出門。"
          "11月29日是星期日，也是deTour設計節的最後一天。中午，我去中環PMQ看設計節，免費入場。"
          "下午，我去國際金融中心看聖誕品味嘉年華。晚上回家，我和媽媽一起看耶誕城主燈秀的照片。"
          "一天看了兩件大事，聖誕節快到了，出門要記得保暖。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30  # full-width strip below the test flow (bottom 1050)
p.hline(MX, RIGHT, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　寫一寫　Écrire", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(開放題，範文如下)", f"Tâche ouverte — le corrigé est imprimé dans la section F ci-dessus ({NCHARS} caractères)")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Écrire", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的一天：11月29日》：11月29日你做了什麼？看了哪一件大事？天氣怎麼樣？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "Réponse modèle : " + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

# ================= keys =================
ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　Corrigé — dans l'ordre des pages, avec une courte note en français pour chaque item", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Toutes les notes en français　✓ = le modèle de rédaction", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Page {pg} —", 13.0, "sans", True, OLIVE, lh=1.12, gap=1, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, "sans", False, INK, lh=1.12, gap=1, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, exercises total:", len(REG))
