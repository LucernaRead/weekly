# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　ことば (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ことば　語言", "Lucerna", "言語フォーカス　三つのレベル、三つのテーマ　三個級別，三個主題")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流星群のことば", 24)
a.para("ふたご座流星群のことばを覚えましょう。『流星群』は、たくさんの流星が流れることです。『極大』は、いちばん多く見える時です。『月明かり』は、月の光です。ふたご座流星群は、三大流星群のひとつです。", 21.5)
a.para("流星は、ふたご座の方から流れてきます。14日の夜は、月明かりがありません。", 21.5)
a.bridge("流星群 流星雨　極大 極大　月明かり 月光　見上げる 仰望")
a.ex("A2", "單選", "A", "流星群＝很多流星劃過的現象",
     "『流星群』とは？ A. たくさんの流星が流れること　B. 月の光　C. 星座の名前", instr="單選", size=20.5, gap=6)
a.ex("A2", "完成句子", "極大", "流星最多的時候叫極大",
     "流星が、いちばん多く見える時を「___」と言います。", instr="填空", size=20.5, gap=6)
a.ex("A2", "單選", "A", "14日夜沒有月光",
     "14日の夜、月明かりはどうですか。 A. ありません　B. とても明るいです　C. 昼より明るいです", instr="單選", size=20.5, gap=6)
a.ex("A2", "完成句子", "ふたご座", "流星從雙子座方向劃來",
     "流星は、___ の方から流れてきます。", instr="填空", size=20.5, gap=6)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行語のふり返り", 24)
b.para("流行語大賞を、ふり返りましょう。大賞は、『りくりゅう』です。ミラノ・コルティナ冬季五輪のフィギュアスケートペアで、日本初の金メダルを取った三浦璃来選手と木原龍一選手の愛称です。", 21.5)
b.para("トップテンには、『言語化』もあります。「ことばにする」という意味です。『酷暑日』は、とても暑い日のことです。『ちいかわ（現象）』は、ちいかわの大きな人気のことです。", 21.5)
b.ex("B1", "單選", "C", "璃來龍一是花滑雙人滑組合的愛稱",
     "『りくりゅう』は、だれの愛称ですか。 A. 歌手の2人　B. 漫才の2人　C. フィギュアスケートのペアの2人", instr="單選", size=20.5, gap=6)
b.ex("B1", "完成句子", "言語化", "表示“用語言表達出來”的流行語是“語言化”",
     "「ことばにする」という意味の流行語は、「___」です。", instr="填空", size=20.5, gap=6)
b.ex("B1", "單選", "A", "酷暑日＝非常炎熱的日子",
     "『酷暑日』とは？ A. とても暑い日　B. とても寒い日　C. 雨の日", instr="單選", size=20.5, gap=6)
b.ex("B1", "完成句子", "ちいかわ", "進入前十的人氣漫畫是吉伊卡哇",
     "トップテンに入った人気の漫画は、「___」です。", instr="填空", size=20.5, gap=6)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　利上げのことば", 24)
c.para("『利上げ』は、金利を上げることです。『政策金利』は、中央銀行が決める金利です。『物価の上振れリスク』は、物価が上がりすぎるおそれです。", 21.5)
c.para("日銀は、12月17日と18日に会合を開きます。政策金利を1.25％程度から1.5％程度へ引き上げる方針です。実現すれば、1995年以来、約31年ぶりの水準です。", 21.5)
c.bridge("金利 利率　引き上げる 提高　水準 水平")
c.ex("B2", "單選", "B", "加息＝提高利率",
     "『利上げ』とは？ A. 金利を下げること　B. 金利を上げること　C. 金利を変えないこと", instr="單選", size=20.5, gap=6)
c.ex("B2", "完成句子", "政策金利", "中央銀行決定的利率叫政策利率",
     "中央銀行が決める金利を「___」と言います。", instr="填空", size=20.5, gap=6)
c.ex("B2", "單選", "C", "物價上行風險＝物價漲過頭的擔憂",
     "『物価の上振れリスク』とは？ A. 物価が下がるおそれ　B. 物価が変わらないこと　C. 物価が上がりすぎるおそれ", instr="單選", size=20.5, gap=6)
c.ex("B2", "完成句子", "31", "加息實現將是約31年來首次",
     "利上げが実現すれば、約 ___ 年ぶりの水準です。", instr="填空", size=20.5, gap=6)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「来週、京都へ行きました」", "→ 『来週』があるので未来形：『京都へ行きます』。", "有「下週」時要用將來式。"),
    ("「日本語を勉強します、話します」", "→ 2つの動作は『て』でつなぎます：『勉強して、話します』。", "兩個動作要用「て」形連接。"),
    ("「この映画はおもしろいです、長いです」", "→ い形容詞は『て』形にします：『おもしろくて、長いです』。", "い形容詞要用「て」形連接。"),
    ("「雨が降っています、傘を持って行きます」", "→ 理由は『ので』でつなぎます：『雨が降っているので、傘を持って行きます』。", "表示原因時用「ので」連接。"),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("まちがい診療所　易錯診所"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, mark_reader(cn), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "『〜を見に行きます』 — 流星群を見に行きます。M-1の決勝を見に行きます。"
wcn = "句式拆解：去看……。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("今週のフレーム　本週句式"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「こんにちは。私は中学生です。私の今年の漢字は、「星」です。14日の夜、家族とふたご座流星群を見ます。」— 読者の手紙の例"
ld = "※この手紙は編集部の例です。本当の読者の手紙と前号の作文の優秀作は、届きませんでした。VOL.9に載せます。新しいテーマは、『私の今年の漢字』です。"
lcn = "編輯部示例信，非真實來信；上期最佳作文未收到，VOL.9刊登。新主題：《我的今年漢字》。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20.5, CW - 44)) * 29 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26 + 16
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("読者の手紙　讀者園地"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20.5, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(lcn), 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- kanji box (spans cols 0-2, in the slack below the language columns) ----
kb_x, kb_w = MX, COLX[2] + CW - MX
kb_y, kb_h = 1180, 230
p.rect(kb_x, kb_y, kb_w, kb_h, fill=BOX)
p.text(kb_x + 22, kb_y + 42, "「今年の漢字」は、今日12月14日に発表", 26, "sans", True, OLIVE)
p.para(kb_x + 22, kb_y + 82, "発表は、12月14日（月よう日）、京都の清水寺です。1995年から続く、年末の風物詩です。応募の締切は、12月9日（水よう日）の午後6時でした。今年の漢字は、発表の後に、ここに入れます。自分の今年の漢字を、一字選んでみましょう。（8面の作文）", 21.5, "serif", False, INK, kb_w - 44, 1.42)
print("P7 kanji box ends", kb_y + kb_h)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("今週のフレーズ　本週金句（逐字摘自本期文章）"), 27, "sans", True, OLIVE)
quotes = [
    ("「『VIVANT』は、公開3日で58億円を超えました。」", "VIVANT上映3天票房超過58億日圓。", "第1面"),
    ("「ふたご座流星群は、14日（月よう日）の夜に極大になります。」", "雙子座流星雨在12月14日星期一夜裡達到極大。", "第1面"),
    ("「電気とガスの値引きは、12月から始まります。」", "電費和燃氣費折扣從12月開始。", "第2面"),
    ("「今年の漢字は、12月14日に発表されます。」", "今年的漢字在12月14日發表。", "第3面"),
    ("「高校駅伝は、12月20日に京都で行われます。」", "高中接力賽在12月20日於京都舉行。", "第4面"),
    ("「M-1の決勝は、12月20日です。」", "M-1決賽在12月20日。", "第5面"),
    ("「日銀は、12月17日と18日に会合を開きます。」", "日本銀行在12月17日和18日召開會議。", "第7面"),
    ("「流星は、ふたご座の方から流れてきます。」", "流星從雙子座方向劃來。", "第7面"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 118
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(cn + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 118 + 18
p.rect(MX, py, RIGHT - MX, 160, fill=CLOTH)
p.text(MX + 28, py + 44, mark_reader("來週　下期預告 (VOL.9)"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "天皇杯準々決勝（12月23日）、全日本フィギュア（12月24〜27日）、スーパームーン（12月24日）、紅白歌合戦（12月31日）をお知らせします。読者の手紙と第8版の作文の優秀作も載せます。お楽しみに！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 160)
p.foot(7)
p.save(f"{OUT}/p7-kotoba.svg")
print("P7 saved, exercises so far:", len(REG))
