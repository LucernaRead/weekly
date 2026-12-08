# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P8 test & keys (keys generated from the registry).
# Test flow A-E, then a writing strip (task + model + photo), then keys.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P8 · test & keys
CURPAGE[0] = 8
p = BSPage4()
p.band("Toets en antwoorden　Test & keys", "Lucerna", "Pagina 8　De grote toets van de week　Alle antwoorden　This week's test and every answer key")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　Waar of niet waar　True or false", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "Maximum Geminiden: 14 december 22.00 uur, niet overdag.",
     "雙子座流星雨12月14日白天到極大。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Gelukszakje 萊爾富: 249 dollar, geen 231.",
     "萊爾富福袋一袋231元。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "IMAX-zalen zijn voor 《沙丘》, niet voor 《復聯5》.",
     "台灣IMAX廳檔期給了《復聯5》。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Koufront: minimum onder 14 °C in Taipei.",
     "冷氣團的定義是台北最低溫14度以下。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "Marathon: 20 december, niet 19 december.",
     "臺北馬拉松12月19日開跑。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Monet-tentoonstelling: 57 echte werken.",
     "莫內展展出57件真跡。(A. 錯 · B. 對)", size=13.8, gap=0)
f.head("B　De grote quiz　The big quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "A", "Tot 150 meteoren per uur.",
     "雙子座流星雨每小時上看幾顆？ A. 150顆 · B. 15顆 · C. 50顆", size=13.8, gap=0)
f.ex("A2", "單選", "A", "De maan gaat rond 21.33 uur onder.",
     "12月14日月亮大約幾點西落？ A. 晚上9點33分 · B. 晚上10點 · C. 凌晨2點", size=13.8, gap=0)
f.ex("B1", "單選", "B", "劉德華: 20 concerten in het Hong Kong Coliseum.",
     "劉德華香港站連開幾場？ A. 14場 · B. 20場 · C. 26場", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Vol kaartje Monet: 500 dollar.",
     "莫內展全票幾元？ A. 400元 · B. 249元 · C. 500元", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Gelukszakje 249 dollar, beperkt tot 100.000 stuks.",
     "萊爾富福袋限量幾袋？ A. 一萬袋 · B. 一千袋 · C. 十萬袋", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Deadline LINE: 31 december 23.59 uur.",
     "LINE刪帳號期限是哪天？ A. 12月31日 · B. 12月14日 · C. 12月20日", size=13.8, gap=0)
f.ex("B2", "單選", "C", "Marathon start 20 december om 06.30 uur.",
     "臺北馬拉松幾點起跑？", opts=["A. 上午9:00", "B. 下午5:00", "C. 上午6:30"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Van 14 tot 20 december: 6 dagen ertussen.",
     "12月14日到12月20日，中間隔幾天？", opts=["A. 5天", "B. 7天", "C. 6天"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Hoofdlantaarn 「童話奇想曲」: 17 meter hoog.",
     "台中主燈「童話奇想曲」幾公尺高？", opts=["A. 12公尺", "B. 22公尺", "C. 17公尺"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Een kwart overwintert in Tainan.",
     "全球約幾分之一的黑面琵鷺在台南過冬？ A. 二分之一 · B. 三分之一 · C. 四分之一", size=13.8, gap=0)
f.head("C　Invullen　Fill in", 21, OLIVE, 5)
f.ex("A2", "完成句子", "150", "Tot 150 meteoren per uur.",
     "雙子座流星雨每小時上看___顆。", instr="Invullen", size=13.8, gap=0)
f.ex("A2", "完成句子", "法厄同", "Moeder: planetoïde 3200 Phaethon.",
     "雙子座流星雨的母體是小行星3200___。", instr="Invullen", size=13.8, gap=0)
f.ex("B1", "完成句子", "15", "《沙丘：第三部》: première op 15 december.",
     "《沙丘：第三部》12月___日上映。", instr="Invullen", size=13.8, gap=0)
f.ex("B1", "完成句子", "16", "《復仇者聯盟：末日崛起》: première op 16 december.",
     "《復仇者聯盟：末日崛起》12月___日上映。", instr="Invullen", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "Fubon Braves: 4 zeges, 0 nederlagen.",
     "富邦勇士開季___勝0敗。", instr="Invullen", size=13.8, gap=0)
f.ex("B1", "完成句子", "20", "Marathon: 20 december.",
     "臺北馬拉松12月___日開跑。", instr="Invullen", size=13.8, gap=0)
f.ex("B1", "完成句子", "時間軸", "Plan je week: kijk eerst naar de tijdlijn.",
     "先看___，再排一週的行程。", instr="Invullen", size=13.8, gap=0)
f.ex("B1", "完成句子", "14", "Koufront: minimum onder 14 °C in Taipei.",
     "冷氣團的定義是台北最低溫___度以下。", instr="Invullen", size=13.8, gap=0)
f.ex("B2", "完成句子", "249", "Gelukszakje: 249 dollar.",
     "福袋一袋___元。", instr="Invullen", size=13.8, gap=0)
f.ex("B2", "完成句子", "57", "Monet-tentoonstelling: 57 echte werken.",
     "莫內展展出___件真跡。", instr="Invullen", size=13.8, gap=0)
f.head("D　Lees en antwoord　Read and answer", 21, OLIVE, 5)
f.para("小美住在台北。12月14日（週一）晚上，她打算和爸爸去圓山河濱公園看雙子座流星雨。流星雨晚上10點到極大期，每小時上看150顆，月亮提早下山，天很黑。12月20日（週日）早上，她打算去市政府前廣場看臺北馬拉松起跑，幫跑者加油。馬拉松早上6點半起跑，全馬9,000人、半馬19,000人。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "小美: 's avonds naar Yuanshan voor de meteoren.",
     "小美12月14日晚上去哪裡？ A. 合歡山 · B. 墾丁龍磐 · C. 圓山河濱公園", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Maximum van de meteoren: 22.00 uur.",
     "流星雨幾點到極大期？ A. 晚上9點33分 · B. 凌晨2點 · C. 晚上10點", size=13.8, gap=0)
f.ex("B1", "單選", "C", "20 dec 's ochtends: 小美 kijkt naar de marathonstart.",
     "小美12月20日早上做什麼？ A. 去看電影 · B. 去逛市集 · C. 看馬拉松起跑", size=13.8, gap=0)
f.ex("B1", "單選", "A", "Eerst de meteoren, dan de marathon.",
     "這兩件事的順序是？", opts=["A. 先看流星雨，再看馬拉松", "B. 先看馬拉松，再看流星雨", "C. 同一天看兩件"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "De marathon start om 06.30 uur.",
     "馬拉松幾點起跑？ A. 上午9點 · B. 下午5點 · C. 上午6點半", size=13.8, gap=0)
f.head("E　Zeg het in context　Say it in context", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "Maximum Geminiden: 14 december 22.00 uur.",
     "— 雙子座流星雨幾點到極大？ — ___(A. 晚上9點33分 · B. 晚上10點)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "《沙丘：第三部》: première op 15 december.",
     "— 《沙丘：第三部》哪天上映？ — ___(A. 12月15日 · B. 12月16日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "De Monet-tentoonstelling is in het Fubon Art Museum.",
     "— 莫內展在哪裡？ — ___(A. 台北小巨蛋 · B. 富邦美術館)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Marathon: 20 december.",
     "— 臺北馬拉松哪天開跑？ — ___(A. 12月19日 · B. 12月20日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Vanaf 1.000 健康幣 kun je inwisselen.",
     "— 健康幣滿幾幣可以兌換？ — ___(A. 1,000幣 · B. 100幣)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "Hoe later, hoe meer meteoren.",
     "— 流星雨越晚越多嗎？ — ___(A. 越早越多 · B. 越晚越多)", size=13.8, gap=0)
f.end_report()

# ================= F · writing strip (task + model) =================
# The notes photo fills the flow's last column below the last test item.
img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Photo: Taking notes with a pencil — CC0 (Unsplash)")
MODELO = ("今天晚上，我打算和爸爸去圓山河濱公園看雙子座流星雨。流星雨晚上10點到極大期，"
          "每小時上看150顆，月亮提早下山，天很黑，最適合看流星。出門前，我先查好天氣，穿上厚外套，"
          "帶一瓶熱水和一張野餐墊。我們躺在草地上看天空，等流星劃過，許一個小小的願望。"
          "我很期待今晚，12月的夜空一定很美。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30  # full-width strip below the test flow (bottom 1050)
# F separator stops at the end of column 3 (1411.5): the notes photo sits in
# column 4 (x 1439.5, y 976-1176) and the old full-width line at y=1064
# crossed straight through it (R3 D11). Keys separator below stays full-width.
p.hline(MX, COLX[2] + CW, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　Schrijven　Writing", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(開放題，範文如下)", f"Open taak — het model staat hierboven, {NCHARS} tekens")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Schrijven", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《今晚看流星雨》：12月14日晚上你打算去哪裡看流星雨？要帶什麼？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "範文：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

# ================= keys =================
ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "Antwoorden　Answer keys — in page order, with a short note for every item", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Alle toelichtingen in het Nederlands　✓ = de schrijfopdracht", 19.5, "sans", False, GREY, anchor="end")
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
