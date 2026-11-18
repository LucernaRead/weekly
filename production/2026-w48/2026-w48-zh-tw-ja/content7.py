# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　ことば", "Lucerna", "語言聚焦　三個級別　三個主題　三つのレベル、三つのテーマ")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕的話　クリスマスの言葉", 25)
a.para("クリスマスにはクリスマスの言葉がある。今週は：聖誕（クリスマス）、市集（マーケット）、亮燈（点灯）と打卡（写真を撮って投稿）。", 22)
a.expl("今号のクリスマスの言葉は4つ：聖誕、市集、亮燈、打卡。")
a.para("聖誕はクリスマス。季節はセントラルから始まる。市集はマーケット。World of Frozenのウィンターマーケットだ。亮燈はライトをつけること。ツリーの点灯式だ。打卡は写真を撮ってSNSに投稿すること。", 22)
a.ex("A2", "完成句子", "聖誕", "12月25日はクリスマスです。",
     "12月25日是___節。", instr="穴埋め", size=22, gap=10)
a.ex("A2", "單選", "A", "クリスマスタウンはスタチュー広場にある。",
     "中環聖誕小鎮在哪裡？", opts=["A. 皇后像廣場", "B. 天母棒球場", "C. 駁二"], size=22, gap=10)
a.ex("A2", "完成句子", "市集", "市場は市集だ。",
     "賣東西、逛街的地方，叫___。", instr="穴埋め", size=22, gap=10)
a.ex("A2", "單選", "A", "ツリーの点灯式は亮燈禮だ。",
     "聖誕樹亮燈的儀式，叫什麼？", opts=["A. 亮燈禮", "B. 感謝祭", "C. 閉幕禮"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。",
              "写真：作者不詳 — CC0（Wikimedia Commons）")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　金馬與設計　映画とデザイン", 25)
b.para("映画とデザインが今週の見出しを分け合う。単語をグループにしよう。映画（入圍、頒獎、得獎）とデザイン（設計、展區、作品）。", 22)
b.expl("単語をグループにしよう。映画（入圍/頒獎）、デザイン（設計/作品）。")
b.para("入圍はノミネートされること。頒獎は賞を授けること。得獎は賞を取ること。設計はデザイン——deTourは3つのゾーンに14作品を展示する。", 22)
b.ex("B1", "完成句子", "入圍", "ノミネートされることは入圍だ。",
     "被選進最後的得獎名單，叫___。", instr="穴埋め", size=22, gap=10)
b.ex("B1", "單選", "A", "授賞式は11月22日18:30に始まる。",
     "金馬獎頒獎典禮幾點開始？", opts=["A. 晚上6點30分", "B. 下午2點", "C. 上午10點"], size=22, gap=10)
b.ex("B1", "完成句子", "設計", "アイデアを役に立つものに変えるのが設計だ。",
     "把想法變成好用的東西，叫___。", instr="穴埋め", size=22, gap=10)
b.ex("B1", "單選", "C", "deTourは14作品を展示する。",
     "deTour設計節一共展出幾件作品？", opts=["A. 4件", "B. 10件", "C. 14件"], size=22, gap=10)
b.para("覚え方のコツ：まず入圍、次に星光大道（式典の前のレッドカーペット、17:00）、そして式典（頒獎、18:30）の順に覚えよう。", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與安排　計画を立てる", 25)
c.para("1週間を計画するには時間の言葉がいる。今週は：時間軸（タイムライン）、取捨（選ぶこと）、開幕（開幕）と閉幕（閉幕）。", 22)
c.expl("今号の計画の言葉は4つ：時間軸、取捨、開幕、閉幕。")
c.para("時間軸はタイムライン。大きな日程が5つ、1本の線にある。取捨は選ぶこと。全部は見られない。開幕は始まること。閉幕は終わること。deTourは11月29日に閉幕する。", 22)
c.ex("B2", "單選", "A", "MegaBoxは11月23日にオープン。いちばん早い目印だ。",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. MegaBox開幕", "B. 爵士閉幕", "C. 電競總決賽"], size=22, gap=10)
c.ex("B2", "完成句子", "時間軸", "タイムラインを読んで、1週間の計画を立てよう。",
     "先看___，再決定去哪一件。", instr="穴埋め", size=22, gap=10)
c.ex("B2", "單選", "C", "deTourは11月29日に閉幕する。",
     "deTour設計節哪天閉幕？", opts=["A. 11月22日", "B. 11月24日", "C. 11月29日"], size=22, gap=10)
c.ex("B2", "完成句子", "取捨", "すべては見られない。選ぼう。",
     "五件大事同一週，要學會___。", instr="穴埋め", size=22, gap=10)
c.para("計画の言葉はたくさんいらない。4つ覚えれば、1週間が近く感じる。", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「deTour 11月20日到12月29日」", "→「deTour 11月20日到11月29日，一共10天」", "deTourは11月20〜29日、10日間。12月29日までではない。"),
    ("「黑色星期五是11月28日」", "→「黑色星期五是11月27日（週五），11月28日是週六」", "ブラックフライデーは11月27日（金）。11月28日は土曜日です。"),
    ("「主燈秀每小時一次」", "→「主燈秀每半小時一次，17:30到23:00一共12場」", "メインのライトショーは30分ごと。17:30から23:00まで12回ある。"),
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
wt = "「一到週末，耶誕城就熱鬧起來。」——一…就…は、XするとすぐYという意味。自分で作ってみよう。一看到聖誕樹，就想拍照（ツリーを見るとすぐ写真を撮りたくなる）。"
wcn = "構文：一…就…——XするとすぐY。自分の文を作ってみよう。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　今週の構文", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：上週日，我穿紅色衣服去看封王遊行，為龍隊喝采。晚上回家看金馬獎轉播，等得獎名單揭曉。這個週末，我想去新北耶誕市集看電競總決賽。——台北小讀者（編輯範例）」"
lcn = "編集部の例文レターです。本物の手紙ではありません。お知らせ：VOL.4では本物の手紙を約束しましたが、印刷までに掲載できる手紙は届きませんでした。例文のままとし、募集は続けます。"
lt2 = "延期披露：VOL.4曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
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
    ("「得獎名單在典禮當天晚上揭曉」", "受賞者は当日の夜に発表される。", "1ページ"),
    ("「封王遊行從天母棒球場出發」", "優勝パレードは天母野球場を出発する。", "1ページ"),
    ("「小雪之後，天氣一天比一天冷」", "小雪のあと、日ごとに寒くなる。", "2ページ"),
    ("「主燈秀每半小時一次，每次5分鐘」", "メインのライトショーは30分ごと、1回5分。", "2ページ"),
    ("「得獎片進戲院，不要錯過」", "受賞作は映画館にやってくる。見逃さないで。", "3ページ"),
    ("「不完美，更美好」", "完璧じゃなくて、もっといい。", "3ページ"),
    ("「穿上紅色衣服，一起上街為龍隊喝采」", "赤を着て通りに出て、龍チームを応援しよう。", "4ページ"),
    ("「香港聖誕，從中環開始」", "香港のクリスマスはセントラルから始まる。", "5ページ"),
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
p.text(MX + 28, py + 44, "下期預告　来週（VOL.6）", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：金馬獎得獎名單完整報導、得獎片進戲院、聖誕市集與耶誕演唱會，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
