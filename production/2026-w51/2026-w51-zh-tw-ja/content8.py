# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P8 test & keys (keys generated from the registry).
# Test flow A-E, then a writing strip (task + model + photo), then keys.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P8 · test & keys
CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　テストと解答", "Lucerna", "第8版　本週大測驗　全部答案　今週の大きなテストとすべての解答")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　正しいか間違いか", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "双子座流星群は12月14日22時に極大を迎える。昼間ではない。",
     "雙子座流星雨12月14日白天到極大。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "ハイライフの福袋は1袋249元で、231元ではない。",
     "萊爾富福袋一袋231元。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "台湾のIMAXは《沙丘》に割り当てられた。《復聯5》ではない。",
     "台灣IMAX廳檔期給了《復聯5》。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "寒気団とは、台北の最低気温が14°C以下になること。",
     "冷氣團的定義是台北最低溫14度以下。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "台北マラソンは12月20日にスタートする。12月19日ではない。",
     "臺北馬拉松12月19日開跑。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "モネ展では57点の真筆が展示されている。",
     "莫內展展出57件真跡。(A. 錯 · B. 對)", size=13.8, gap=0)
f.head("B　本週大測驗　今週の大クイズ", 21, OLIVE, 5)
f.ex("A2", "單選", "A", "1時間に最大150個の流星。",
     "雙子座流星雨每小時上看幾顆？ A. 150顆 · B. 15顆 · C. 50顆", size=13.8, gap=0)
f.ex("A2", "單選", "A", "月は21時33分ごろに沈む。",
     "12月14日月亮大約幾點西落？ A. 晚上9點33分 · B. 晚上10點 · C. 凌晨2點", size=13.8, gap=0)
f.ex("B1", "單選", "B", "劉德華は紅磡体育館で20公演を連続で行う。",
     "劉德華香港站連開幾場？ A. 14場 · B. 20場 · C. 26場", size=13.8, gap=0)
f.ex("B1", "單選", "C", "モネ展の当日券は500元。",
     "莫內展全票幾元？ A. 400元 · B. 249元 · C. 500元", size=13.8, gap=0)
f.ex("B1", "單選", "C", "福袋は1袋249元、限定10万袋。",
     "萊爾富福袋限量幾袋？ A. 一萬袋 · B. 一千袋 · C. 十萬袋", size=13.8, gap=0)
f.ex("B1", "單選", "A", "LINEのアカウント削除の期限は12月31日23時59分。",
     "LINE刪帳號期限是哪天？ A. 12月31日 · B. 12月14日 · C. 12月20日", size=13.8, gap=0)
f.ex("B2", "單選", "C", "台北マラソンは12月20日午前6:30にスタートする。",
     "臺北馬拉松幾點起跑？", opts=["A. 上午9:00", "B. 下午5:00", "C. 上午6:30"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "12月14日から12月20日までは6日間。",
     "12月14日到12月20日，中間隔幾天？", opts=["A. 5天", "B. 7天", "C. 6天"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "台中のメインの灯り「童話奇想曲」は17mの高さ。",
     "台中主燈「童話奇想曲」幾公尺高？", opts=["A. 12公尺", "B. 22公尺", "C. 17公尺"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "世界のクロツラヘラサギの約4分の1が台南で越冬する。",
     "全球約幾分之一的黑面琵鷺在台南過冬？ A. 二分之一 · B. 三分之一 · C. 四分之一", size=13.8, gap=0)
f.head("C　完成句子　文を完成させよう", 21, OLIVE, 5)
f.ex("A2", "完成句子", "150", "1時間に最大150個の流星。",
     "雙子座流星雨每小時上看___顆。", instr="穴埋め", size=13.8, gap=0)
f.ex("A2", "完成句子", "法厄同", "母天体は小惑星3200ファエトン。",
     "雙子座流星雨的母體是小行星3200___。", instr="穴埋め", size=13.8, gap=0)
f.ex("B1", "完成句子", "15", "《沙丘：第三部》は12月15日に公開される。",
     "《沙丘：第三部》12月___日上映。", instr="穴埋め", size=13.8, gap=0)
f.ex("B1", "完成句子", "16", "《復仇者聯盟：末日崛起》は12月16日に公開される。",
     "《復仇者聯盟：末日崛起》12月___日上映。", instr="穴埋め", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "富邦ブレーブスは開幕4勝0敗。",
     "富邦勇士開季___勝0敗。", instr="穴埋め", size=13.8, gap=0)
f.ex("B1", "完成句子", "20", "台北マラソンは12月20日にスタートする。",
     "臺北馬拉松12月___日開跑。", instr="穴埋め", size=13.8, gap=0)
f.ex("B1", "完成句子", "時間軸", "1週間の予定を立てるときは、まずタイムラインを見よう。",
     "先看___，再排一週的行程。", instr="穴埋め", size=13.8, gap=0)
f.ex("B1", "完成句子", "14", "寒気団とは、台北の最低気温が14°C以下になること。",
     "冷氣團的定義是台北最低溫___度以下。", instr="穴埋め", size=13.8, gap=0)
f.ex("B2", "完成句子", "249", "ハイライフの福袋は1袋249元。",
     "福袋一袋___元。", instr="穴埋め", size=13.8, gap=0)
f.ex("B2", "完成句子", "57", "モネ展では57点の真筆が展示されている。",
     "莫內展展出___件真跡。", instr="穴埋め", size=13.8, gap=0)
f.head("D　讀一讀，答一答　読んで答えよう", 21, OLIVE, 5)
f.para("小美住在台北。12月14日（週一）晚上，她打算和爸爸去圓山河濱公園看雙子座流星雨。流星雨晚上10點到極大期，每小時上看150顆，月亮提早下山，天很黑。12月20日（週日）早上，她打算去市政府前廣場看臺北馬拉松起跑，幫跑者加油。馬拉松早上6點半起跑，全馬9,000人、半馬19,000人。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "小美は夜、圓山河濱公園で流星雨を見る。",
     "小美12月14日晚上去哪裡？ A. 合歡山 · B. 墾丁龍磐 · C. 圓山河濱公園", size=13.8, gap=0)
f.ex("B1", "單選", "C", "流星雨は22時に極大期を迎える。",
     "流星雨幾點到極大期？ A. 晚上9點33分 · B. 凌晨2點 · C. 晚上10點", size=13.8, gap=0)
f.ex("B1", "單選", "C", "小美は12月20日の朝、マラソンのスタートを見る。",
     "小美12月20日早上做什麼？ A. 去看電影 · B. 去逛市集 · C. 看馬拉松起跑", size=13.8, gap=0)
f.ex("B1", "單選", "A", "順番はこうだ。まず流星雨、それからマラソン。",
     "這兩件事的順序是？", opts=["A. 先看流星雨，再看馬拉松", "B. 先看馬拉松，再看流星雨", "C. 同一天看兩件"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "マラソンは朝6時半にスタートする。",
     "馬拉松幾點起跑？ A. 上午9點 · B. 下午5點 · C. 上午6點半", size=13.8, gap=0)
f.head("E　情景說話　場面で言ってみよう", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "双子座流星群は12月14日22時に極大を迎える。",
     "— 雙子座流星雨幾點到極大？ — ___(A. 晚上9點33分 · B. 晚上10點)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "《沙丘：第三部》は12月15日に公開される。",
     "— 《沙丘：第三部》哪天上映？ — ___(A. 12月15日 · B. 12月16日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "モネ展は富邦美術館で開かれている。",
     "— 莫內展在哪裡？ — ___(A. 台北小巨蛋 · B. 富邦美術館)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "台北マラソンは12月20日にスタートする。",
     "— 臺北馬拉松哪天開跑？ — ___(A. 12月19日 · B. 12月20日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "健康コインは1,000コインたまると交換できる。",
     "— 健康幣滿幾幣可以兌換？ — ___(A. 1,000幣 · B. 100幣)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "遅くなるほど、流星は多くなる。",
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
p.text(wx, wy + 26, seg_title("F　寫一寫　書いてみよう"), 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(開放題，範文如下)", f"自由課題。模範解答は上のFセクションにある（{NCHARS}文字）")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, seg_title(f"{n}."), 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, seg_title("作文"), 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, seg_prose("寫一寫《今晚看流星雨》：12月14日晚上你打算去哪裡看流星雨？要帶什麼？寫 120～180 字。"), 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, seg_prose("モデル解答：" + MODELO), 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

# ================= keys =================
ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, seg_title("答案　解答一覧——ページ順、各問に短い日本語の注釈つき"), 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, seg_title("注釈はすべて日本語　✓　= 作文のモデル"), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 第{pg} —", 13.0, "sans", True, OLIVE, lh=1.12, gap=1, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, "sans", False, INK, lh=1.12, gap=1, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, exercises total:", len(REG))
