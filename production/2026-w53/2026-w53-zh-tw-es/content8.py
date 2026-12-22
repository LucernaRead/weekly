# -*- coding: utf-8 -*-
# W53 zh-tw core, VOL.10: P8 test & keys (keys generated from registry).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　Prueba y claves", "Lucerna", "第8版　本週大測驗　全部答案　La prueba de la semana y todas las claves")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　Verdadero o falso", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "El 101 dispara 360 segundos, no 999.",
"台北101煙火放999秒。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "El descanso es de tres días.",
"元旦連假一共三天。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "El 31 dic. se trabaja.",
"12月31日跨年夜不用上班。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Causeway Bay cierra el 3 ene.",
"冬日小鎮銅鑼灣區1月3日收官。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "El GSAT es del 22 al 24 ene., no el 5 ene.",
"學測1月5日考試。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "El salario mínimo supera los 30.000 NT$.",
"最低工資月薪首度突破三萬元。(A. 錯　B. 對)", size=13.8, gap=0)
f.head("B　本週大測驗　La gran prueba", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "En el puerto: 15 minutos.",
"維港煙花放多久？ A. 6分鐘　B. 15分鐘　C. 42分鐘", size=13.8, gap=0)
f.ex("A2", "單選", "C", "Amanecer más temprano: 6:28.",
"元旦最早日出幾點？ A. 05:30　B. 07:05　C. 06:28", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Nuevo Taipéi dispara a las 20:27.",
"新北煙火幾點施放？ A. 20:27　B. 午夜　C. 19:00", size=13.8, gap=0)
f.ex("B1", "單選", "C", "My Favourite Song, votada en directo.",
"叱咤我最喜愛怎樣決定？ A. 抽籤　B. 評審　C. 即場投票", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Película de Mayday: 162 conciertos, 106 min.",
"五月天電影濃縮幾場演出？ A. 25場　B. 162場　C. 20場", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Casa de Aquas: Kaohsiung Arena.",
"海神主場在哪裡？ A. 高雄巨蛋　B. 新莊　C. 和平籃球館", size=13.8, gap=0)
f.ex("B2", "單選", "C", "Mínimo mensual: 30.900 NT$.",
"2027年月薪調到幾元？", opts=["A. 29,500元", "B. 20,008元", "C. 30,900元"], size=13.8, gap=0)
f.ex("B2", "單選", "B", "Del 31 dic. al 3 ene. hay 3 días.",
"12月31日到1月3日，中間隔幾天？", opts=["A. 2天", "B. 3天", "C. 4天"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "El metro abre 42 horas seguidas.",
"北捷連續幾小時不收班？ A. 42小時　B. 24小時　C. 15小時", size=13.8, gap=0)
f.ex("B2", "單選", "C", "Billetes de Primavera: 4 y 5 ene.",
"春節車票哪兩天開賣？ A. 1月2日、3日　B. 12月31日、1月1日　C. 1月4日、5日", size=13.8, gap=0)
f.head("C　完成句子　Completar", 21, OLIVE, 5)
f.ex("A2", "完成句子", "倒數", "Cuenta atrás a medianoche.",
"12月31日午夜，大家一起___。", instr="Completar", size=13.8, gap=0)
f.ex("A2", "完成句子", "1", "El descanso empieza el 1 ene.",
"元旦連假1月___日開始。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "3", "Causeway Bay termina el 3 ene.",
"銅鑼灣區1月___日收官。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "Pedir cuatro días de permiso hace diez días libres.",
"請___天假，可以連放十天。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "42", "Metro: 42 horas seguidas.",
"北捷連續___小時不收班。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "學測", "GSAT desde el 22 ene.",
"高三生1月22日起考___。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "散場", "Salida tras la cuenta atrás.",
"倒數結束，人潮離開叫___。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "曙光", "Primera luz el 1 ene.",
"元旦清晨追的第一道光叫___。", instr="Completar", size=13.8, gap=0)
f.ex("B2", "完成句子", "30,900", "Mínimo mensual: 30.900 NT$.",
"2027年月薪調到___元。", instr="Completar", size=13.8, gap=0)
f.ex("B2", "完成句子", "205", "Mínimo por hora: 205 NT$.",
"2027年時薪調到___元。", instr="Completar", size=13.8, gap=0)
f.head("D　讀一讀，答一答　Lee y responde", 21, OLIVE, 5)
f.para("小安住在淡水。12月31日（週四）晚上8點27分，她和媽媽在河邊看新北1314煙火，13分14秒，不用熬夜。1月1日（週五）清晨，她去海邊等曙光，台北日出約早上6點39分。1月2日下午，她還要去高雄巨蛋看國王作客海神。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "Xiaoan mira los fuegos 1314.",
"小安12月31日晚上做什麼？ A. 看球　B. 等日出　C. 看煙火", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Fuegos a las 20:27.",
"新北煙火幾點施放？ A. 午夜　B. 晚上8點27分　C. 清晨6點", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Baloncesto en Kaohsiung el 2 ene.",
"小安1月2日下午去哪裡？ A. 高雄巨蛋　B. 淡水河邊　C. 香港", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Fuegos, amanecer y luego baloncesto.",
"這三件事的順序是？", opts=["A. 看煙火、等日出、看球", "B. 等日出、看煙火、看球", "C. 看球、看煙火、等日出"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Amanecer en Taipéi hacia las 6:39.",
"台北元旦日出約幾點？ A. 06:28　B. 07:05　C. 06:39", size=13.8, gap=0)
f.head("E　情景說話　Dilo en contexto", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "El 101 dispara 360 segundos.",
"— 101煙火放幾秒？ — ___(A. 999秒　B. 360秒)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Causeway Bay termina el 3 ene.",
"— 銅鑼灣最後一天？ — ___(A. 1月3日　B. 1月5日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Mayday en el cine.",
"— 五月天在哪裡跨年？ — ___(A. 大巨蛋　B. 戲院)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "El GSAT empieza el 22 ene.",
"— 學測哪天開考？ — ___(A. 1月5日　B. 1月22日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Pedir cuatro días de permiso hace diez días libres.",
"— 請幾天假連放十天？ — ___(A. 四天　B. 七天)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Primero la salida, luego el amanecer.",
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
p.text(wx, wy + 26, "F　寫一寫　Escritura", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(tarea abierta, modelo abajo)", f"Tarea abierta; modelo arriba, {NCHARS} caracteres")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Escritura", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的跨年夜與新年第一天》：跨年夜去哪裡？元旦清晨做什麼？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "範文：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　Claves — en orden de página, con una nota breve por punto", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Notas en español　✓ = modelo", 19.5, "sans", False, GREY, anchor="end")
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
