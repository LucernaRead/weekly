# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6: P8 test & keys (keys generated from the registry).
# Test flow A-E, then a writing strip (task + model + photo), then keys.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-es/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P8 · test & keys
CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　Test y respuestas", "Lucerna", "第8版　本週大測驗　全部答案　La gran prueba de la semana y todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　Verdadero o falso", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "La mejor película es 《善男信女》.",
     "金馬獎最佳劇情片是《善男信女》。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "La mejor película de animación es 《滄海琴聲》, no 《滄海情深》.",
     "最佳動畫片是《滄海情深》。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "El concierto en solitario de Ashin es el 6 de dic. en el Taipei Arena.",
     "阿信個人演唱會12月6日在小巨蛋。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "La parada de Taipei abre el 11 de dic.; el 4 de dic. es New Taipei.",
     "德國聖誕市集台北場12月4日開幕。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Cuatro partidos de la TPBL esta semana.",
     "TPBL本週有四場比賽。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "La fase preliminar de la HBL terminó el 26 de nov.; no hay partidos esta semana.",
     "HBL本週在新竹開打。(A. 對 · B. 錯)", size=13.8, gap=0)
f.head("B　本週大測驗　El gran quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "《雙囍》 ganó 3 premios.",
     "《雙囍》得了幾個獎？ A. 2個 · B. 3個 · C. 4個", size=13.8, gap=0)
f.ex("A2", "單選", "A", "La mejor actriz es Angela Yuen.",
     "最佳女主角是誰？ A. 袁澧林 · B. 舒淇 · C. 翁倩玉", size=13.8, gap=0)
f.ex("B1", "單選", "C", "La mínima en las tierras bajas fue de 6,6 °C en Guanxi.",
     "11月22日清晨，平地最低溫出現在哪裡？ A. 台中武陵 · B. 南投奇萊 · C. 新竹關西", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Christmasland sigue hasta el 27 de dic.",
     "耶誕城展到哪天？ A. 12月6日 · B. 1月5日 · C. 12月27日", size=13.8, gap=0)
f.ex("B1", "單選", "C", "El Festival de Lectura cumple 15 años.",
     "臺灣閱讀節邁入第幾年？ A. 第7年 · B. 第16年 · C. 第15年", size=13.8, gap=0)
f.ex("B1", "單選", "B", "El concierto de Disneyland empieza a las 19:15.",
     "迪士尼聖誕音樂會12月5日幾點開始？ A. 18:30 · B. 19:15 · C. 19:00", size=13.8, gap=0)
f.ex("B2", "單選", "C", "2 de dic.: Kings contra Mars.",
     "TPBL 12月2日誰對誰？", opts=["A. 國王對特攻", "B. 攻城獅對戰神", "C. 國王對戰神"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Clockenflap es del 4 al 6 de dic.",
     "Clockenflap在哪幾天？", opts=["A. 12月5到6日", "B. 12月2到4日", "C. 12月4到6日"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Las entradas de JANNABI cuestan como máximo NT$4.980.",
     "JANNABI台北場票價最高多少？", opts=["A. NT$1,980", "B. NT$800", "C. NT$4,980"], size=13.8, gap=0)
f.ex("B2", "單選", "B", "Del 2 al 5 de dic. hay 3 días.",
     "12月2日到12月5日，中間隔幾天？ A. 2天 · B. 3天 · C. 4天", size=13.8, gap=0)
f.head("C　完成句子　Completar las frases", 21, OLIVE, 5)
f.ex("A2", "完成句子", "奪得", "《善男信女》 ganó el premio a la mejor película.",
     "《善男信女》___最佳劇情片。", instr="Completar", size=13.8, gap=0)
f.ex("A2", "完成句子", "首封", "Liu Kuan-ting es mejor actor por primera vez.",
     "劉冠廷___影帝。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "熱紅酒", "Vino caliente en el mercado alemán.",
     "德國市集有香腸、豬腳，還有熱___。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "閱讀節", "El Festival de Lectura de Taiwán, 5 y 6 de dic.",
     "12月5日、6日，中正紀念堂有臺灣___。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "主場", "Los Kings juegan en casa el 2 de dic.",
     "TPBL 12月2日，國王在___打戰神。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "同夜", "Taipei y Hong Kong cantan la misma noche.",
     "12月5日晚上，台北和香港___有演唱會。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "時間軸", "Lee la línea de tiempo para planificar la semana.",
     "先看___，再決定去哪一件。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "取捨", "No puedes verlo todo: elige.",
     "八件大事同一天，要學會___。", instr="Completar", size=13.8, gap=0)
f.ex("B2", "完成句子", "無", "La fase preliminar de la HBL ha terminado; no hay partidos esta semana.",
     "HBL預賽打完了，本週___賽事。", instr="Completar", size=13.8, gap=0)
f.ex("B2", "完成句子", "耶誕", "New Taipei Christmasland sigue hasta el 27 de dic.",
     "新北___城展到12月27日。", instr="Completar", size=13.8, gap=0)
f.head("D　讀一讀，答一答　Lee y responde", 21, OLIVE, 5)
f.para("阿明住在台北。12月5日（週六）上午，他去中正紀念堂看臺灣閱讀節，閱讀節上午10點開門，下午5點關門。下午，他去市民廣場逛德國聖誕市集，市集上午11點開到晚上10點。晚上回家，他聽劉若英的歌。同一天晚上，小巨蛋、北流、啟德和西九都有演唱會。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "Visita el Festival de Lectura en el Memorial Hall por la mañana.",
     "阿明週六上午去哪裡？ A. 市民廣場 · B. 小巨蛋 · C. 中正紀念堂", size=13.8, gap=0)
f.ex("B1", "單選", "B", "El Festival de Lectura abre a las 10:00.",
     "臺灣閱讀節幾點開門？ A. 11:00 · B. 10:00 · C. 9:00", size=13.8, gap=0)
f.ex("B1", "單選", "C", "El mercado alemán está en el Civic Plaza.",
     "德國聖誕市集在哪裡？ A. 中環 · B. 圓山花博公園 · C. 市民廣場", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Orden: primero el Festival de Lectura, luego el mercado.",
     "這一天他的順序是？", opts=["A. 先逛市集，再看閱讀節", "B. 只去看演唱會", "C. 先看閱讀節，再逛市集"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "El 5 de dic. es el primer día del Festival de Lectura.",
     "12月5日還是哪一個日子？", opts=["A. 金馬獎頒獎典禮", "B. 爵士音樂節開幕", "C. 臺灣閱讀節第一天"], size=13.8, gap=0)
f.head("E　情景說話　Decirlo en contexto", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "La mejor película es 《善男信女》.",
     "— 金馬獎最佳劇情片是哪一部？ — ___(A. 《雙囍》 · B. 《善男信女》)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "El mercado de New Taipei está en el Civic Plaza.",
     "— 德國聖誕市集新北場在哪裡？ — ___(A. 圓山花博公園 · B. 市民廣場)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "El Festival de Lectura está en el Memorial Hall.",
     "— 臺灣閱讀節在哪裡？ — ___(A. 中正紀念堂 · B. 市民廣場)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "4 de dic.: Kings contra DEA.",
     "— TPBL 12月4日誰對誰？ — ___(A. 國王對戰神 · B. 國王對特攻)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "Ashin canta a las 19:00.",
     "— 阿信演唱會幾點開始？ — ___(A. 下午2點 · B. 晚上7點)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Cuanto más frío hace, más animado está Christmasland: 越…越….",
     "— 天氣越冷，耶誕城就怎麼樣？ — ___(A. 越冷清 · B. 越熱鬧)", size=13.8, gap=0)
f.end_report()

# ================= F · writing strip (task + model) =================
# The notes photo fills the flow's last column below the last test item.
img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Photo: Taking notes with a pencil — CC0 (Unsplash)")
MODELO = ("早上我先查好時間，才出門。"
          "12月5日是星期六，也是臺灣閱讀節的第一天。上午，我去中正紀念堂看閱讀節，逛書香大市集。"
          "下午，我去市民廣場逛德國聖誕市集，喝了一杯熱紅酒。晚上回家，我聽劉若英的歌。"
          "今天很開心，一天看了兩件大事，聖誕節快到了，出門要記得保暖。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30  # full-width strip below the test flow (bottom 1050)
# F separator stops at the end of column 3 (1411.5): the notes photo sits in
# column 4 (x 1439.5, y 976-1176) and the old full-width line at y=1064
# crossed straight through it (R3 D11). Keys separator below stays full-width.
p.hline(MX, COLX[2] + CW, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　寫一寫　Escribir", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(開放題，範文如下)", f"Tarea abierta — la respuesta modelo está impresa en la sección F de arriba ({NCHARS} caracteres)")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Escribir", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的一天：12月5日》：12月5日你做了什麼？看了哪一件大事？天氣怎麼樣？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "Respuesta modelo: " + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

# ================= keys =================
ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　Respuestas — en orden de página, con una nota breve en español para cada ítem", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Todas las notas en español　✓ = el modelo de redacción", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 13.0, "sans", True, OLIVE, lh=1.12, gap=1, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, "sans", False, INK, lh=1.12, gap=1, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, exercises total:", len(REG))
