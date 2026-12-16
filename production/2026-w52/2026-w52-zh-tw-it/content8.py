# -*- coding: utf-8 -*-
# W52 zh-tw core, VOL.9: P8 test & keys (keys generated from registry).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　Test e risposte", "Lucerna", "第8版　本週大測驗　全部答案　Il test della settimana e tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　Vero o falso", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "Il solstizio è martedì 22 dicembre, non lunedì.",
"冬至是12月21日星期一。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "La vacanza è di tre giorni.",
"聖誕連假一共三天。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Taiwan 25 dicembre: Giorno della Costituzione.",
"台灣12月25日放假是因為聖誕節。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Il Christmasland chiude il 27 dicembre.",
"耶誕城12月27日收官。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "La maratona è il 20 dicembre, non il 27 dicembre.",
"臺北馬拉松12月27日開跑。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Sun Yingsha ha vinto il titolo WTT.",
"孫穎莎拿下WTT女單冠軍。(A. 錯　B. 對)", size=13.8, gap=0)
f.head("B　本週大測驗　Il grande quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "Tangyuan il 22 dicembre.",
"冬至哪天吃湯圓？ A. 12月21日　B. 12月22日　C. 12月25日", size=13.8, gap=0)
f.ex("A2", "單選", "C", "Luna piena 24 dicembre, ore 9:28.",
"平安夜滿月幾點達到「望」？ A. 04:50　B. 17:30　C. 09:28", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Yonezu canta al Taipei Dome.",
"米津玄師在哪裡開唱？ A. 大巨蛋　B. 小巨蛋　C. 紅館", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Lo Schiaccianoci ha 22 spettacoli.",
"港版《胡桃夾子》幾場？ A. 12場　B. 45場　C. 22場", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Circa 28.000 posti, maratona intera e mezza.",
"臺北馬拉松約幾名跑者？ A. 9,000人　B. 2.8萬人　C. 480萬人", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Calderano ha vinto al settimo set.",
"WTT男單冠軍是誰？ A. 卡爾德拉諾　B. 戶上隼輔　C. 林昀儒", size=13.8, gap=0)
f.ex("B2", "單選", "C", "L'alta velocità aggiunge 82 treni a Natale.",
"高鐵聖誕疏運加開幾班？", opts=["A. 74班", "B. 111班", "C. 82班"], size=13.8, gap=0)
f.ex("B2", "單選", "B", "Dal 22 al 25 dicembre sono 3 giorni.",
"12月22日到12月25日，中間隔幾天？", opts=["A. 2天", "B. 3天", "C. 4天"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "Albero di Hong Kong oltre 22 metri.",
"香港聖誕樹多高？", opts=["A. 逾22公尺", "B. 12公尺", "C. 45公尺"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Le ferrovie convenzionali aggiungono 139 treni a Capodanno.",
"台鐵元旦加開幾列次？ A. 111列次　B. 82列次　C. 139列次", size=13.8, gap=0)
f.head("C　完成句子　Completare", 21, OLIVE, 5)
f.ex("A2", "完成句子", "湯圓", "Tangyuan al solstizio.",
"冬至吃___，香港做冬吃團年飯。", instr="Completare", size=13.8, gap=0)
f.ex("A2", "完成句子", "25", "La vacanza inizia il 25 dicembre.",
"聖誕連假12月___日開始。", instr="Completare", size=13.8, gap=0)
f.ex("B1", "完成句子", "27", "Il Christmasland finisce il 27 dicembre.",
"耶誕城12月___日收官。", instr="Completare", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "Quattro giorni di ferie ne fanno dieci.",
"請___天假，可以連放十天。", instr="Completare", size=13.8, gap=0)
f.ex("B1", "完成句子", "20", "Maratona il 20 dicembre.",
"臺北馬拉松12月___日開跑。", instr="Completare", size=13.8, gap=0)
f.ex("B1", "完成句子", "期末考", "Esami finali dal 21 dicembre.",
"大學生12月21日起考___。", instr="Completare", size=13.8, gap=0)
f.ex("B1", "完成句子", "疏運", "Trasporto dei giorni di riposo: shuyun.",
"連假加開班次，叫連假___。", instr="Completare", size=13.8, gap=0)
f.ex("B1", "完成句子", "滿月", "Luna piena la vigilia di Natale.",
"平安夜有八年來最大___。", instr="Completare", size=13.8, gap=0)
f.ex("B2", "完成句子", "82", "L'alta velocità aggiunge 82 treni.",
"高鐵聖誕疏運加開___班。", instr="Completare", size=13.8, gap=0)
f.ex("B2", "完成句子", "139", "Le ferrovie convenzionali aggiungono 139 treni.",
"台鐵元旦疏運加開___列次。", instr="Completare", size=13.8, gap=0)
f.head("D　讀一讀，答一答　Leggi e rispondi", 21, OLIVE, 5)
f.para("小安住在新北。12月22日（週二）晚上，她和媽媽一起搓湯圓，紅的白的各一半，冬至吃冬節圓。12月25日（週五）連假第一天，她打算去板橋看耶誕城的燈；耶誕城12月27日收官，要趕快去。12月26日晚上，她還要去臺北大巨蛋聽米津玄師唱歌。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "Xiaoan prepara i tangyuan il 22 dicembre.",
"小安12月22日晚上做什麼？ A. 看演唱會　B. 看燈　C. 搓湯圓", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Il Christmasland chiude il 27 dicembre.",
"耶誕城哪天收官？ A. 12月25日　B. 12月27日　C. 12月31日", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Concerto al Taipei Dome il 26 dicembre.",
"小安12月26日晚上去哪裡？ A. 臺北大巨蛋　B. 板橋　C. 香港", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Tangyuan, luci, poi concerto.",
"這三件事的順序是？", opts=["A. 搓湯圓、看燈、聽演唱會", "B. 看燈、搓湯圓、聽演唱會", "C. 聽演唱會、看燈、搓湯圓"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "I dongjieyuan sono rossi e bianchi.",
"冬節圓是什麼顏色？ A. 黑白　B. 只有紅色　C. 紅白", size=13.8, gap=0)
f.head("E　情景說話　Dirlo nel contesto", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "Il solstizio è il 22 dicembre.",
"— 冬至是哪天？ — ___(A. 12月21日　B. 12月22日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Il Christmasland finisce il 27 dicembre.",
"— 耶誕城最後一天？ — ___(A. 12月27日　B. 12月31日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Yonezu canta al Taipei Dome.",
"— 米津玄師在哪裡唱？ — ___(A. 小巨蛋　B. 大巨蛋)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "La maratona parte il 20 dicembre.",
"— 馬拉松哪天開跑？ — ___(A. 12月27日　B. 12月20日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Quattro giorni di ferie ne fanno dieci.",
"— 請幾天假連放十天？ — ___(A. 四天　B. 七天)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Prima prenota i biglietti, poi organizza il programma dei giorni liberi.",
"— 連假先做什麼？ — ___(A. 先看展　B. 先訂票)", size=13.8, gap=0)
f.end_report()

img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Photo: Thought Catalog — CC0 (Unsplash)")
MODELO = ("12月22日晚上，我打算和媽媽一起搓湯圓，紅的白的各一半，冬至吃冬節圓，加添一歲。"
          "12月25日連假第一天，我想去板橋看耶誕城的燈，四大燈區慢慢走，拍很多照片。"
          "12月26日晚上，我還要去臺北大巨蛋聽演唱會。湯圓還沒吃完，連假就來了，"
          "這一週的行程排得滿滿的，我很期待。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30
p.hline(MX, COLX[2] + CW, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　寫一寫　Scrivere", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(compito aperto, modello qui sotto)", f"Compito aperto; modello sopra, {NCHARS} caratteri")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Scrivere", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的聖誕連假計畫》：冬至吃什麼？連假三天打算去哪裡？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "範文：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　Risposte — in ordine di pagina, una breve nota per ogni esercizio", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Note in italiano　✓ = testo modello", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 13.0, "sans", True, OLIVE, lh=1.12, gap=1, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, "sans", False, INK, lh=1.12, gap=1, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, exercises total:", len(REG))
