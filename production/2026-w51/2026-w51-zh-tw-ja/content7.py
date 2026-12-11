# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　ことば", "Lucerna", "語言聚焦　三個級別　三個主題　三つのレベル、三つのテーマ")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流星雨的話　流星雨のことば", 25)
a.para("流星雨がやってきた。まず4つの言葉を覚えよう。流星雨、極大期、輻射點、火流星。", 22)
a.expl("流星雨のことば4つ：流星雨、極大期、輻射點、火流星。")
a.para("流星雨はたくさんの流星が一緒に現れること。極大期は流星がいちばん多い時期。輻射點は流星が飛び出してくるように見える場所。火流星はとくに明るい流星。双子座流星群は12月14日22時に極大期を迎える。", 22)
a.ex("A2", "完成句子", "極大期", "双子座流星群は12月14日22時に極大期を迎える。",
     "雙子座流星雨12月14日晚上10點到___。", instr="穴埋め", size=22, gap=10)
a.ex("A2", "單選", "A", "双子座流星群の母天体は小惑星3200ファエトン。",
     "雙子座流星雨的母體是什麼？", opts=["A. 小行星3200法厄同", "B. 哈雷彗星", "C. 月亮"], size=22, gap=10)
a.ex("A2", "完成句子", "火流星", "双子座流星群では明るい火流星がよく現れる。",
     "雙子座流星雨常常出現明亮的___。", instr="穴埋め", size=22, gap=10)
a.ex("A2", "單選", "C", "流星雨は肉眼で見られ、望遠鏡はいらない。",
     "看流星雨需要望遠鏡嗎？", opts=["A. 需要", "B. 需要兩支", "C. 不用，肉眼就能看"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。冬天冷了，在家讀一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　漲價與福袋的話　値上げと福袋", 25)
b.para("年末になった。値上げと福袋のことばを覚えよう。漲價、福袋、兌換、刪帳號。", 22)
b.expl("年末のことば4つ：漲價、福袋、兌換、刪帳號。")
b.para("漲價は物が値上がりすること。福袋は驚きの入った袋。兌換はポイントと物を交換すること。刪帳號はアカウントを削除すること。北部の50嵐は12月30日から値上げし、健康コインは1,000コインで交換でき、LINEでFacebookだけと連携しているアカウントは12月31日までに電話番号を登録しなければならない。", 22)
b.ex("B1", "完成句子", "漲價", "北部の50嵐は12月30日から値上げする。",
     "北區50嵐12月30日起___。", instr="穴埋め", size=22, gap=10)
b.ex("B1", "單選", "B", "ハイライフの福袋は1袋249元。",
     "萊爾富福袋一袋幾元？", opts=["A. 231元", "B. 249元", "C. 10元"], size=22, gap=10)
b.ex("B1", "完成句子", "兌換", "健康コインは1,000コインたまると交換できる。",
     "健康幣滿1,000幣可以___。", instr="穴埋め", size=22, gap=10)
b.ex("B1", "單選", "A", "LINEでFacebookだけと連携しているアカウントは12月31日までに電話番号を登録しなければならない。",
     "LINE只綁臉書的帳號，幾號前要綁電話？", opts=["A. 12月31日", "B. 12月14日", "C. 12月20日"], size=22, gap=10)
b.para("まず漲價、次に福袋、それから兌換と刪帳號を覚えよう。", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　馬拉松的話　マラソンのことば", 25)
c.para("マラソンがやってきた。走ることばを覚えよう。封路、起跑、限額、金標籤。", 22)
c.expl("マラソンのことば4つ：封路、起跑、限額、金標籤。")
c.para("封路は道路を封鎖すること。起跑はレースがスタートすること。限額は参加できる人数の上限。金標籤は世界陸連が高水準の大会に与える称号。台北マラソンは12月20日午前6時半にスタートし、フルの定員は9,000人。", 22)
c.ex("B2", "單選", "C", "台北マラソンは12月20日午前6時半にスタートする。",
     "臺北馬拉松幾點起跑？", opts=["A. 上午9點", "B. 下午5點", "C. 上午6點半"], size=22.5, gap=10)
c.ex("B2", "完成句子", "封路", "マラソンの日は道路が封鎖され、市全体の交通に影響する。",
     "馬拉松當天___管制，影響全市交通。", instr="穴埋め", size=22, gap=10)
c.ex("B2", "單選", "B", "フルの定員は9,000人。",
     "臺北馬拉松全馬限額幾人？", opts=["A. 19,000人", "B. 9,000人", "C. 2.8萬人"], size=22.5, gap=10)
c.ex("B2", "完成句子", "金標籤", "台北マラソンは金標籤の大会。",
     "臺北馬拉松是___賽事。", instr="穴埋め", size=22, gap=10)
c.para("走ることばはたくさんいらない。4つ覚えれば、マラソンがはっきりする。", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「流星雨12月14日白天看」", "→「極大期是12月14日晚上10點，白天看不到流星雨」", "極大期は夜10時で、昼間ではない。"),
    ("「50嵐漲價是全台一起漲」", "→「這次公告的是北區門市，南北售價本來就不一樣」", "今回は北部の店舗の値上げのお知らせ。"),
    ("「臺北馬拉松12月19日開跑」", "→「12月19日是耶誕歡樂早餐跑，馬拉松是12月20日星期日早上6點半」", "12月19日はブレックファストランで、20日がマラソン。"),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("易錯診所　まちがい診療所"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, seg_prose("✗ " + wrong), 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, seg_prose(right), 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, seg_title(en), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「越晚，流星越多。」句式「越……越……」は「～すればするほど、～になる」という意味。自分で文を作ってみよう。___越___，___越___。"
wcn = "構文：越……越……。自分で文を作ってみよう。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本週句式　今週の構文"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(wt), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, seg_title(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月14日晚上，我想和爸爸去圓山河濱公園看雙子座流星雨，聽說每小時有150顆。12月20日早上，我想去市政府前廣場看臺北馬拉松起跑，幫跑者加油。——台北小讀者（編輯範例）」"
lcn = "編集部の見本の手紙であり、本物の手紙ではない。約束はVOL.9に持ち越す。"
lt2 = "延期披露：VOL.7曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("讀者園地　読者の広場"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(lt), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(lt2), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, seg_title(lcn), 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("本週金句　今週の金句——今号の記事から一字一句そのまま"), 27, "sans", True, OLIVE)
quotes = [
    ("「雙子座流星雨今晚到極大」", "双子座流星群は今夜が極大。", "1ページ"),
    ("「《沙丘》星期二先上，《復聯》星期三接著來」", "2本の映画が2日続けて公開される。", "3ページ"),
    ("「臺北馬拉松星期日早上六點半起跑」", "マラソンは日曜の朝にスタート。", "4ページ"),
    ("「暖冬還沒走，首波冷氣團還沒來」", "冬はまだ本格的には来ていない。", "2ページ"),
    ("「劉德華星期五在紅館開唱」", "劉德華は金曜日に歌い始める。", "3ページ"),
    ("「莫內《睡蓮》來台北了」", "モネの真筆が台北で展示されている。", "3ページ"),
    ("「福袋一袋249元，頭獎是台積電股票」", "福袋の頭賞は株。", "5ページ"),
    ("「先看時間軸，再排一週的行程」", "まずタイムラインを見てから予定を立てよう。", "6ページ"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, seg_prose(q), 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, seg_title(en + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期預告　来週（VOL.9）"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, seg_prose("下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！"), 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
