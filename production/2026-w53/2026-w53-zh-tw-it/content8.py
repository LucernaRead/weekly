# -*- coding: utf-8 -*-
# W53 zh-tw core, VOL.10: P8 test & keys (keys generated from registry).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　Test e soluzioni", "Lucerna", "第8版　本週大測驗　全部答案　Test della settimana e tutte le soluzioni")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　Vero o falso", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "101 spara 360 secondi, non 999.",
"台北101煙火放999秒。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "La festa è di tre giorni.",
"元旦連假一共三天。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Il 31 dic. si lavora.",
"12月31日跨年夜不用上班。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Causeway Bay chiude il 3 gen.",
"冬日小鎮銅鑼灣區1月3日收官。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "GSAT 22-24 gen., non 5 gen.",
"學測1月5日考試。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Salario minimo sopra 30.000 NT$.",
"最低工資月薪首度突破三萬元。(A. 錯　B. 對)", size=13.8, gap=0)
f.head("B　本週大測驗　Il grande quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "Spettacolo sul porto: 15 minuti.",
"維港煙花放多久？ A. 6分鐘　B. 15分鐘　C. 42分鐘", size=13.8, gap=0)
f.ex("A2", "單選", "C", "Alba più presto alle 6.28.",
"元旦最早日出幾點？ A. 05:30　B. 07:05　C. 06:28", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Nuova Taipei spara alle 20.27.",
"新北煙火幾點施放？ A. 20:27　B. 午夜　C. 19:00", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Premi votati dal vivo.",
"叱咤我最喜愛怎樣決定？ A. 抽籤　B. 評審　C. 即場投票", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Film Mayday: 162 concerti, 106 min.",
"五月天電影濃縮幾場演出？ A. 25場　B. 162場　C. 20場", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Casa Aquas: Kaohsiung Arena.",
"海神主場在哪裡？ A. 高雄巨蛋　B. 新莊　C. 和平籃球館", size=13.8, gap=0)
f.ex("B2", "單選", "C", "Minimo mensile 30.900 NT$.",
"2027年月薪調到幾元？", opts=["A. 29,500元", "B. 20,008元", "C. 30,900元"], size=13.8, gap=0)
f.ex("B2", "單選", "B", "Dal 31 dic. al 3 gen.: 3 giorni.",
"12月31日到1月3日，中間隔幾天？", opts=["A. 2天", "B. 3天", "C. 4天"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "Metro aperta 42 ore di fila.",
"北捷連續幾小時不收班？ A. 42小時　B. 24小時　C. 15小時", size=13.8, gap=0)
f.ex("B2", "單選", "C", "Biglietti Festa di Primavera 4-5 gen.",
"春節車票哪兩天開賣？ A. 1月2日、3日　B. 12月31日、1月1日　C. 1月4日、5日", size=13.8, gap=0)
f.head("C　完成句子　Completa", 21, OLIVE, 5)
f.ex("A2", "完成句子", "倒數", "Conto alla rovescia a mezzanotte.",
"12月31日午夜，大家一起___。", instr="Completa", size=13.8, gap=0)
f.ex("A2", "完成句子", "1", "La festa inizia il 1° gen.",
"元旦連假1月___日開始。", instr="Completa", size=13.8, gap=0)
f.ex("B1", "完成句子", "3", "Causeway Bay finisce il 3 gen.",
"銅鑼灣區1月___日收官。", instr="Completa", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "Quattro giorni liberi fanno dieci.",
"請___天假，可以連放十天。", instr="Completa", size=13.8, gap=0)
f.ex("B1", "完成句子", "42", "Metro: 42 ore di fila.",
"北捷連續___小時不收班。", instr="Completa", size=13.8, gap=0)
f.ex("B1", "完成句子", "學測", "GSAT dal 22 gen.",
"高三生1月22日起考___。", instr="Completa", size=13.8, gap=0)
f.ex("B1", "完成句子", "散場", "Deflusso dopo il conto.",
"倒數結束，人潮離開叫___。", instr="Completa", size=13.8, gap=0)
f.ex("B1", "完成句子", "曙光", "Prima luce il 1° gen.",
"元旦清晨追的第一道光叫___。", instr="Completa", size=13.8, gap=0)
f.ex("B2", "完成句子", "30,900", "Minimo mensile 30.900 NT$.",
"2027年月薪調到___元。", instr="Completa", size=13.8, gap=0)
f.ex("B2", "完成句子", "205", "Minimo orario 205 NT$.",
"2027年時薪調到___元。", instr="Completa", size=13.8, gap=0)
f.head("D　讀一讀，答一答　Leggi e rispondi", 21, OLIVE, 5)
f.para("小安住在淡水。12月31日（週四）晚上8點27分，她和媽媽在河邊看新北1314煙火，13分14秒，不用熬夜。1月1日（週五）清晨，她去海邊等曙光，台北日出約早上6點39分。1月2日下午，她還要去高雄巨蛋看國王作客海神。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "Xiaoan guarda i fuochi 1314.",
"小安12月31日晚上做什麼？ A. 看球　B. 等日出　C. 看煙火", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Fuochi alle 20.27.",
"新北煙火幾點施放？ A. 午夜　B. 晚上8點27分　C. 清晨6點", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Basket a Kaohsiung il 2 gen.",
"小安1月2日下午去哪裡？ A. 高雄巨蛋　B. 淡水河邊　C. 香港", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Fuochi, alba, poi basket.",
"這三件事的順序是？", opts=["A. 看煙火、等日出、看球", "B. 等日出、看煙火、看球", "C. 看球、看煙火、等日出"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Alba a Taipei verso le 6.39.",
"台北元旦日出約幾點？ A. 06:28　B. 07:05　C. 06:39", size=13.8, gap=0)
f.head("E　情景說話　Dillo in contesto", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "101 spara 360 secondi.",
"— 101煙火放幾秒？ — ___(A. 999秒　B. 360秒)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Causeway Bay finisce il 3 gen.",
"— 銅鑼灣最後一天？ — ___(A. 1月3日　B. 1月5日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Mayday al cinema.",
"— 五月天在哪裡跨年？ — ___(A. 大巨蛋　B. 戲院)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "GSAT dal 22 gen.",
"— 學測哪天開考？ — ___(A. 1月5日　B. 1月22日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Quattro giorni liberi fanno dieci.",
"— 請幾天假連放十天？ — ___(A. 四天　B. 七天)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Prima il deflusso, poi l'alba.",
"— 倒數之後先做什麼？ — ___(A. 先看日出　B. 先散場)", size=13.8, gap=0)
f.end_report()

img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Foto: Thought Catalog — CC0 (Unsplash)")
MODELO = ("12月31日晚上，我打算先去淡水河邊看1314煙火，13分14秒，不用熬夜，"
          "回家再看台北101和維港倒數直播。1月1日清晨，我想去海邊等曙光，"
          "看新年第一道光，再吃一頓熱早餐。連假三天，一天倒數，一天看日出，"
          "一天在家休息、讀一本好書。新的一年，我想把中文學得更好，我很期待。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30
p.hline(MX, COLX[2] + CW, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　寫一寫　Scrittura", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(compito aperto, modello sotto)", f"Compito aperto; modello sopra, {NCHARS} caratteri")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Scrittura", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的跨年夜與新年第一天》：跨年夜去哪裡？元旦清晨做什麼？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "範文：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　Soluzioni — in ordine di pagina, con una breve nota per ogni punto", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Note in italiano　✓ = modello di scrittura", 19.5, "sans", False, GREY, anchor="end")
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
