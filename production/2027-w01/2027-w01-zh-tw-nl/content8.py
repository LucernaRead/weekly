# -*- coding: utf-8 -*-
# W01 zh-tw core, VOL.11: P8 test & keys (keys generated from registry).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　Toets en sleutels", "Lucerna", "第8版　本週大測驗　全部答案　Toets van deze week en alle antwoordsleutels")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　Waar of onwaar", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "Oost opent 4 jan., niet 5 jan.",
"台鐵東部幹線1月5日開賣。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "De vakantie is zeven dagen.",
"春節連假一共七天。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "5 jan. is opzoeken, niet bekijken.",
"1月5日開放查看試場。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "WinterFest eindigt op 5 jan.",
"冬日小鎮中環1月5日收官。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "GSAT is 22–24 jan., niet 5 jan.",
"學測1月5日考試。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Vervoer is langer dan de vakantie.",
"疏運期間比連假長。(A. 錯　B. 對)", size=13.8, gap=0)
f.head("B　本週大測驗　De grote quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "Westlijn opent op 5 jan.",
"西部幹線哪天開賣？ A. 1月4日　B. 1月5日　C. 2月4日", size=13.8, gap=0)
f.ex("A2", "單選", "C", "Opzoeken opent om 9 uur.",
"查應考資訊幾點開放？ A. 零時　B. 18:00　C. 早上9點", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Tennisfinale zondag 10 jan.",
"網球決賽哪天？ A. 1月10日　B. 1月17日　C. 1月5日", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Kaartjes op naam, niet overdraagbaar.",
"實名票怎樣入場？ A. 轉讓給朋友　B. 截圖就好　C. 核對證件正本", size=13.8, gap=0)
f.ex("B1", "單選", "B", "YOASOBI twee avonden in de Dome.",
"YOASOBI唱幾夜？ A. 一夜　B. 兩夜　C. 七夜", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Tennis in Victoria Park.",
"網球公開賽在哪裡？ A. 維多利亞公園　B. 新竹　C. 台中", size=13.8, gap=0)
f.ex("B2", "單選", "C", "Oostelijk boeken: 11 dagen.",
"東部幹線可訂幾天？", opts=["A. 7天", "B. 10天", "C. 11天"], size=13.8, gap=0)
f.ex("B2", "單選", "B", "4 tot 10 jan. is 6 dagen verschil.",
"1月4日到1月10日，中間隔幾天？", opts=["A. 5天", "B. 6天", "C. 7天"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "Weiya valt op 23 jan.",
"尾牙是哪天？ A. 1月23日　B. 1月31日　C. 2月5日", size=13.8, gap=0)
f.ex("B2", "單選", "C", "Lentefestivalkaartjes 4–5 jan.",
"春節車票哪兩天開賣？ A. 1月2日、3日　B. 12月31日、1月1日　C. 1月4日、5日", size=13.8, gap=0)
f.head("C　完成句子　Vul in", 21, OLIVE, 5)
f.ex("A2", "完成句子", "搶票", "Kaartjes bemachtigen om middernacht.",
"1月4日零時，大家一起___。", instr="Vul in", size=13.8, gap=0)
f.ex("A2", "完成句子", "4", "Vakantie begint op 4 feb.",
"春節連假2月___日開始。", instr="Vul in", size=13.8, gap=0)
f.ex("B1", "完成句子", "5", "WinterFest eindigt op 5 jan.",
"冬日小鎮中環1月___日收官。", instr="Vul in", size=13.8, gap=0)
f.ex("B1", "完成句子", "七", "Zevendaagse vakantie.",
"春節連假共___天。", instr="Vul in", size=13.8, gap=0)
f.ex("B1", "完成句子", "十", "Tiendaagse vervoerperiode.",
"高鐵疏運期間共___天。", instr="Vul in", size=13.8, gap=0)
f.ex("B1", "完成句子", "學測", "GSAT vanaf 22 jan.",
"高三生1月22日起考___。", instr="Vul in", size=13.8, gap=0)
f.ex("B1", "完成句子", "收官", "Slotdag: shouguan.",
"活動最後一天叫___。", instr="Vul in", size=13.8, gap=0)
f.ex("B1", "完成句子", "小寒", "Kleine Koude op 5 jan.",
"1月5日的節氣叫___。", instr="Vul in", size=13.8, gap=0)
f.ex("B2", "完成句子", "十一", "Elf boekbare dagen in het oosten.",
"東部幹線可訂___天。", instr="Vul in", size=13.8, gap=0)
f.ex("B2", "完成句子", "疏運", "Vakantievervoer: shuyun.",
"假期前後加開班次疏導人潮，叫___。", instr="Vul in", size=13.8, gap=0)
f.head("D　讀一讀，答一答　Lees en antwoord", 21, OLIVE, 5)
f.para("小安住在台北，老家在花蓮。1月4日（週一）零時，她熬夜搶台鐵東部幹線車票，訂到2月4日的車。1月5日早上9點，她陪弟弟查學測應考資訊。1月10日（週日）晚上，她還要去台北大巨蛋聽演唱會。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "Xiaoan bemachtigt oostelijke kaartjes.",
"小安1月4日零時做什麼？ A. 看球　B. 查試場　C. 搶車票", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Haar trein is op 4 feb.",
"小安訂到哪天的車？ A. 1月4日　B. 2月4日　C. 1月10日", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Concert in Taipei Dome op 10 jan.",
"小安1月10日晚上去哪裡？ A. 台北大巨蛋　B. 花蓮老家　C. 香港", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Kaartjes, opzoeken, dan concert.",
"這三件事的順序是？", opts=["A. 搶車票、查試場、聽演唱會", "B. 查試場、搶車票、聽演唱會", "C. 聽演唱會、搶車票、查試場"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Opzoeken opent 5 jan. om 9 uur.",
"查應考資訊幾點開放？ A. 零時　B. 18:00　C. 早上9點", size=13.8, gap=0)
f.head("E　情景說話　Zeg het in context", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "Oost opent op 4 jan.",
"— 東部幹線哪天開賣？ — ___(A. 1月5日　B. 1月4日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "WinterFest eindigt op 5 jan.",
"— 冬日小鎮最後一天？ — ___(A. 1月5日　B. 1月3日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "YOASOBI in Taipei Dome.",
"— YOASOBI在哪裡開唱？ — ___(A. 維園　B. 大巨蛋)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "GSAT begint op 22 jan.",
"— 學測哪天開考？ — ___(A. 1月5日　B. 1月22日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Zevendaagse Lentefestivalvakantie.",
"— 春節連假幾天？ — ___(A. 七天　B. 十天)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Eerst oost, dan west.",
"— 搶票先訂哪一邊？ — ___(A. 先訂西部　B. 先訂東部)", size=13.8, gap=0)
f.end_report()

img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Foto: Thought Catalog — CC0 (Unsplash)")
MODELO = ("1月4日零時，我打算先搶回花蓮的車票，再訂回程，付款期限記進行事曆。"
          "1月5日早上，我陪弟弟查學測應考資訊，核對試場和科目。週末去大巨蛋"
          "聽演唱會，證件正本先放進包包。春節七天，一天返鄉，一天圍爐，"
          "其他天在家休息、讀一本好書。新的一年，我想把中文學得更好。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30
p.hline(MX, COLX[2] + CW, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　寫一寫　Schrijven", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(open opdracht, voorbeeld hieronder)", f"Open opdracht; voorbeeld hierboven, {NCHARS} tekens")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Schrijven", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的一月行事曆》：搶票、查試場、看演唱會，你怎樣排？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "範文：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　Antwoordsleutels — op paginavolgorde, met korte notitie bij elk item", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Notities in het Nederlands　✓ = schrijfvoorbeeld", 19.5, "sans", False, GREY, anchor="end")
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
