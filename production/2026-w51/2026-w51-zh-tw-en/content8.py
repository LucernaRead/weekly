# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P8 test & keys (keys generated from the registry).
# Test flow A-E, then a writing strip (task + model + photo), then keys.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-en/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P8 · test & keys
CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　Test & keys", "Lucerna", "第8版　本週大測驗　全部答案　This week's test and every answer key")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　True or false", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "The Geminids peak at 22:00 on Dec 14, not in the daytime.",
     "雙子座流星雨12月14日白天到極大。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "A 萊爾富 lucky bag costs NT$249, not NT$231.",
     "萊爾富福袋一袋231元。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Taiwan's IMAX screens go to 《沙丘》, not 《復聯5》.",
     "台灣IMAX廳檔期給了《復聯5》。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "A cold air mass means Taipei's low below 14°C.",
     "冷氣團的定義是台北最低溫14度以下。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "The Taipei Marathon starts on Dec 20, not Dec 19.",
     "臺北馬拉松12月19日開跑。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "The Monet to Matisse show has 57 works.",
     "莫內展展出57件真跡。(A. 錯 · B. 對)", size=13.8, gap=0)
f.head("B　本週大測驗　The big quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "A", "Up to 150 meteors an hour.",
     "雙子座流星雨每小時上看幾顆？ A. 150顆 · B. 15顆 · C. 50顆", size=13.8, gap=0)
f.ex("A2", "單選", "A", "The moon sets around 21:33.",
     "12月14日月亮大約幾點西落？ A. 晚上9點33分 · B. 晚上10點 · C. 凌晨2點", size=13.8, gap=0)
f.ex("B1", "單選", "B", "Andy Lau plays 20 shows at the Coliseum.",
     "劉德華香港站連開幾場？ A. 14場 · B. 20場 · C. 26場", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Monet show full ticket: NT$500.",
     "莫內展全票幾元？ A. 400元 · B. 249元 · C. 500元", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Lucky bags: NT$249 each, limited to 100,000.",
     "萊爾富福袋限量幾袋？ A. 一萬袋 · B. 一千袋 · C. 十萬袋", size=13.8, gap=0)
f.ex("B1", "單選", "A", "The LINE account deadline is 23:59 on Dec 31.",
     "LINE刪帳號期限是哪天？ A. 12月31日 · B. 12月14日 · C. 12月20日", size=13.8, gap=0)
f.ex("B2", "單選", "C", "The Taipei Marathon starts at 06:30 on Dec 20.",
     "臺北馬拉松幾點起跑？", opts=["A. 上午9:00", "B. 下午5:00", "C. 上午6:30"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "From Dec 14 to Dec 20 is 6 days in between.",
     "12月14日到12月20日，中間隔幾天？", opts=["A. 5天", "B. 7天", "C. 6天"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Taichung's main tree 「童話奇想曲」 is 17 metres tall.",
     "台中主燈「童話奇想曲」幾公尺高？", opts=["A. 12公尺", "B. 22公尺", "C. 17公尺"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "About a quarter of the world's black-faced spoonbills winter in Tainan.",
     "全球約幾分之一的黑面琵鷺在台南過冬？ A. 二分之一 · B. 三分之一 · C. 四分之一", size=13.8, gap=0)
f.head("C　完成句子　Fill in", 21, OLIVE, 5)
f.ex("A2", "完成句子", "150", "Up to 150 meteors an hour.",
     "雙子座流星雨每小時上看___顆。", instr="Fill in", size=13.8, gap=0)
f.ex("A2", "完成句子", "法厄同", "The parent body is asteroid 3200 Phaethon.",
     "雙子座流星雨的母體是小行星3200___。", instr="Fill in", size=13.8, gap=0)
f.ex("B1", "完成句子", "15", "《沙丘：第三部》 opens on Dec 15.",
     "《沙丘：第三部》12月___日上映。", instr="Fill in", size=13.8, gap=0)
f.ex("B1", "完成句子", "16", "《復仇者聯盟：末日崛起》 opens on Dec 16.",
     "《復仇者聯盟：末日崛起》12月___日上映。", instr="Fill in", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "The Fubon Braves start the season 4–0.",
     "富邦勇士開季___勝0敗。", instr="Fill in", size=13.8, gap=0)
f.ex("B1", "完成句子", "20", "The Taipei Marathon starts on Dec 20.",
     "臺北馬拉松12月___日開跑。", instr="Fill in", size=13.8, gap=0)
f.ex("B1", "完成句子", "時間軸", "Plan the week by checking the timeline first.",
     "先看___，再排一週的行程。", instr="Fill in", size=13.8, gap=0)
f.ex("B1", "完成句子", "14", "A cold air mass means Taipei's low below 14°C.",
     "冷氣團的定義是台北最低溫___度以下。", instr="Fill in", size=13.8, gap=0)
f.ex("B2", "完成句子", "249", "A lucky bag costs NT$249.",
     "福袋一袋___元。", instr="Fill in", size=13.8, gap=0)
f.ex("B2", "完成句子", "57", "The Monet to Matisse show has 57 works.",
     "莫內展展出___件真跡。", instr="Fill in", size=13.8, gap=0)
f.head("D　讀一讀，答一答　Read and answer", 21, OLIVE, 5)
f.para("小美住在台北。12月14日（週一）晚上，她打算和爸爸去圓山河濱公園看雙子座流星雨。流星雨晚上10點到極大期，每小時上看150顆，月亮提早下山，天很黑。12月20日（週日）早上，她打算去市政府前廣場看臺北馬拉松起跑，幫跑者加油。馬拉松早上6點半起跑，全馬9,000人、半馬19,000人。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "Xiaomei goes to Yuanshan Riverside Park in the evening to watch the meteor shower.",
     "小美12月14日晚上去哪裡？ A. 合歡山 · B. 墾丁龍磐 · C. 圓山河濱公園", size=13.8, gap=0)
f.ex("B1", "單選", "C", "The meteor shower peaks at 22:00.",
     "流星雨幾點到極大期？ A. 晚上9點33分 · B. 凌晨2點 · C. 晚上10點", size=13.8, gap=0)
f.ex("B1", "單選", "C", "On the morning of Dec 20, Xiaomei watches the marathon start.",
     "小美12月20日早上做什麼？ A. 去看電影 · B. 去逛市集 · C. 看馬拉松起跑", size=13.8, gap=0)
f.ex("B1", "單選", "A", "First the meteor shower, then the marathon.",
     "這兩件事的順序是？", opts=["A. 先看流星雨，再看馬拉松", "B. 先看馬拉松，再看流星雨", "C. 同一天看兩件"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "The marathon starts at 06:30 in the morning.",
     "馬拉松幾點起跑？ A. 上午9點 · B. 下午5點 · C. 上午6點半", size=13.8, gap=0)
f.head("E　情景說話　Say it in context", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "The Geminids peak at 22:00 on Dec 14.",
     "— 雙子座流星雨幾點到極大？ — ___(A. 晚上9點33分 · B. 晚上10點)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "《沙丘：第三部》 opens on Dec 15.",
     "— 《沙丘：第三部》哪天上映？ — ___(A. 12月15日 · B. 12月16日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "The Monet show is at the Fubon Art Museum.",
     "— 莫內展在哪裡？ — ___(A. 台北小巨蛋 · B. 富邦美術館)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "The Taipei Marathon starts on Dec 20.",
     "— 臺北馬拉松哪天開跑？ — ___(A. 12月19日 · B. 12月20日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Health Coins can be redeemed once you have 1,000.",
     "— 健康幣滿幾幣可以兌換？ — ___(A. 1,000幣 · B. 100幣)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "The later it gets, the more meteors there are.",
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
p.text(wx, wy + 26, "F　寫一寫　Writing", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(開放題，範文如下)", f"Open question — model answer printed above ({NCHARS} characters)")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Writing", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《今晚看流星雨》：12月14日晚上你打算去哪裡看流星雨？要帶什麼？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "範文：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

# ================= keys =================
ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　Answer keys — in page order, with a short note for every item", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "All notes in English　✓ = the writing model", 19.5, "sans", False, GREY, anchor="end")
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
