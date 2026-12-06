# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　ことば", "Lucerna", "語言聚焦　三個級別　三個主題　三つのレベル、三つのテーマ")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕市集的話　クリスマス", 25)
a.para("クリスマスがやってきた。まず4つの言葉を覚えよう。聖誕、市集、燈飾、熱紅酒。", 22)
a.expl("クリスマスの言葉4つ：聖誕、市集、燈飾、熱紅酒。")
a.para("聖誕はクリスマスのこと。市集はマーケット。燈飾はクリスマスのライト。熱紅酒は温めた赤ワインで、寒い日に飲むと体が温まる。ドイツのクリスマスマーケット台北会場は12月11日に開幕し、84店。日曜日は20時まで。", 22)
a.ex("A2", "完成句子", "燈飾", "クリスマスランドのライトはとてもきれい。",
     "耶誕城的___很漂亮，晚上去最美。", instr="穴埋め", size=22, gap=10)
a.ex("A2", "單選", "A", "ドイツのマーケット台北会場は円山花博公園にある。",
     "德國聖誕市集台北場在哪裡？", opts=["A. 圓山花博公園", "B. 市民廣場", "C. 中環"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "寒くなったら、ホットワインを飲むと体が温まる。",
     "德國市集有熱___。", instr="穴埋め", size=22, gap=10)
a.ex("A2", "單選", "C", "ドイツのマーケット台北会場は日曜日は20時まで。",
     "德國市集台北場星期日到幾點？", opts=["A. 晚上9點", "B. 下午5點", "C. 晚上8點"], size=22, gap=10)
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
b.head("B1　演唱會的話　コンサートの言葉", 25)
b.para("コンサートにも自分の言葉がある。壓軸、開場、完售、最終回。", 22)
b.expl("コンサートの言葉4つ：壓軸、開場、完售、最終回。")
b.para("壓軸は最後に出演する歌手。開場は最初に出演する歌手。完售はチケットがすべて売り切れたこと。最終回はツアーの最後の公演。Stray Kidsの台北公演のチケットは売り切れた。劉若英は12月5日に《飛行日》の最終回を歌う。", 22)
b.ex("B1", "完成句子", "壓軸", "盧廣仲は12月12日のトリ。",
     "盧廣仲是12月12日的___。", instr="穴埋め", size=22, gap=10)
b.ex("B1", "單選", "B", "Stray Kidsの台北公演のチケットはすべて売り切れた。",
     "Stray Kids台北場門票怎麼樣？", opts=["A. 還有很多票", "B. 全部賣完了", "C. 12月12日才開賣"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "劉若英《飛行日》ツアーの最終回は小巨蛋で開かれる。",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="穴埋め", size=22, gap=10)
b.ex("B1", "單選", "A", "JANNABIの台北公演は18:00に始まる。",
     "12月5日JANNABI台北場幾點開始？", opts=["A. 18:00", "B. 19:30", "C. 18:30"], size=22, gap=10)
b.para("まず壓軸、次に開場、それから完售と最終回を覚えよう。", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與選擇　時間と選択", 25)
c.para("1週間の予定を立てるには、時間の言葉が必要。時間軸、取捨、同夜、預算。", 22)
c.expl("時間を計画する言葉4つ：時間軸、取捨、同夜、預算。")
c.para("時間軸は一本の線で、毎日の大事なことが並んでいる。取捨は選ぶこと。全部は見られないから、まず1つ選ぶ。同夜は同じ夜のこと。12月12日、台北と新北で同じ夜に歌う。預算は使うつもりのお金。", 22)
c.ex("B2", "單選", "C", "タイムラインでいちばん早いのは大雪と少額株の新制度。",
     "時間軸上，12月12日之前最早的是哪一件？", opts=["A. 演唱會", "B. 菊展閉幕", "C. 大雪、零股新制"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "まずタイムラインを見て、それからどこに行くか決めよう。",
     "先看___，再決定去哪一件。", instr="穴埋め", size=22, gap=10)
c.ex("B2", "單選", "B", "12月12日の夜は2つの大きなショーがある。",
     "12月12日同一晚有幾場大秀？", opts=["A. 1場", "B. 2場", "C. 4場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "全部は見られない。取捨を学ぼう。",
     "同一天看不完所有活動，要學會___。", instr="穴埋め", size=22, gap=10)
c.para("時間の言葉はたくさんいらない。4つ覚えれば、1週間がはっきりする。", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「阿凡達12月19日上映」", "→「《阿凡達：火與燼》典藏版12月8日發行；12月19日是去年首映一週年，不是新上映」", "12月19日は去年の初公開から1年。コレクターズ版は12月8日に発売される。"),
    ("「德國市集台北場星期日到晚上9點」", "→「台北場星期日到晚上8點，星期五、六才到晚上9點」", "日曜日は20:00までで、21:00ではない。"),
    ("「TPBL 12月11日是星期六」", "→「12月11日是星期五，12日是星期六，13日是星期日」", "12月11日は金曜日、12日は土曜日、13日は日曜日。"),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　まちがい診療所", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「耶誕城不但有演唱會，而且有聖誕市集。」句式「不但……而且……」は「～だけでなく、～も」という意味。自分で文を作ってみよう。___不但___，而且___。"
wcn = "構文：不但……而且……。自分で文を作ってみよう。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　今週の構文", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月12日晚上，我想和爸爸去新北市民廣場看耶誕城演唱會，看盧廣仲壓軸。12月13日，我想去士林官邸看菊展，菊展那天閉幕。——台北小讀者（編輯範例）」"
lcn = "編集部の見本の手紙であり、本物の手紙ではない。約束はVOL.8に持ち越す。"
lt2 = "延期披露：VOL.6曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　読者の広場", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　今週の金句——今号の記事から一字一句そのまま", 27, "sans", True, OLIVE)
quotes = [
    ("「盧廣仲和玖壹壹壓軸登場」", "盧廣仲と玖壹壹がそれぞれトリを務める。", "1ページ"),
    ("「大雪在12月7日報到」", "大雪は12月7日にやってくる。", "2ページ"),
    ("「德國聖誕市集台北場開幕」", "ドイツのマーケット台北会場は12月11日に開幕する。", "1ページ"),
    ("「香港冬日巡禮有三區小鎮」", "香港ウィンターフェストは中環、尖沙咀、銅鑼灣の3エリア。", "3ページ"),
    ("「菊展12月13日閉幕」", "菊展は12月13日に終わる。", "3ページ"),
    ("「TPBL本週四場比賽」", "TPBLは今週4試合。", "4ページ"),
    ("「Stray Kids台北只有一場」", "Stray Kidsは台北では1回だけ。", "5ページ"),
    ("「先選一件，其他的留到下次」", "まず一番見たいものを選ぼう。", "6ページ"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期預告　来週（VOL.8）", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：德國聖誕市集桃園場開幕、HBL複賽新竹開打、台中耶誕嘉年華，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
