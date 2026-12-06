# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　ことば (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ことば　语言", "Lucerna", "言語フォーカス　三つのレベル、三つのテーマ　三个级别，三个主题")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　年賀状のことば", 24)
a.para("年賀状のことばを覚えましょう。『年賀状』は、新年のあいさつのハガキです。『受付』は、受け付けることです。『締切』は、最後の日です。『あけましておめでとうございます』は、新年のあいさつです。", 21.5)
a.para("年賀状は12月20日から受け付けます。元日に届く投函の締切は、12月27日です。20日より前に投函すると、年内に届いてしまいます。", 21.5)
a.bridge("年賀状 贺年卡　受付 开始受理　締切 截止日")
a.ex("A2", "单选", "A", "贺年卡是新年问候的明信片",
     "『年賀状』の意味は？ A. 新年のあいさつのハガキ　B. クリスマスのカード　C. 誕生日のカード", instr="单选", size=20.5, gap=10)
a.ex("A2", "完成句子", "あいさつ", "贺年卡是新年问候的明信片",
     "年賀状は、新年の ___ のハガキです。", instr="填空", size=20.5, gap=10)
a.ex("A2", "单选", "B", "截止日＝最后一天",
     "『締切』とは？ A. 最初の日　B. 最後の日　C. 休みの日", instr="单选", size=20.5, gap=10)
a.ex("A2", "完成句子", "27", "贺年卡须在12月27日前寄出才能元旦送达",
     "元日に届く投函の締切は、12月 ___ 日です。", instr="填空", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行語と新語", 24)
b.para("流行語と新語は、ちがいます。『流行語』は、多くの人が使うようになったことばです。『新語』は、新しくできたことばです。12月1日に、両方が発表されます。", 21.5)
b.para("流行語大賞は、世相の話題で選びます。三省堂の『今年の新語』は、辞書に載せる価値で選びます。『ノミネート』は、候補に選ばれることです。30語がノミネートされました。ベスト10は、___ です。", 21.5)
b.bridge("流行語 流行语　新語 新词　ノミネート 提名")
b.ex("B1", "单选", "C", "流行语＝很多人开始使用的新词",
     "『流行語』とは？ A. 古いことば　B. 外国のことば　C. 多くの人が使う新しいことば", instr="单选", size=20.5, gap=10)
b.ex("B1", "完成句子", "辞書", "三省堂新语按能否载入词典的价值来选",
     "三省堂の新語は、___ に載せる価値で選びます。", instr="填空", size=20.5, gap=10)
b.ex("B1", "单选", "A", "提名＝被选为候选",
     "『ノミネート』とは？ A. 候補に選ばれること　B. 優勝すること　C. 買うこと", instr="单选", size=20.5, gap=10)
b.ex("B1", "完成句子", "30", "提名共30词",
     "ノミネートは ___ 語です。", instr="填空", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　今年の漢字を選ぶ", 24)
c.para("今年の漢字を選びましょう。『今年の漢字』は、全国からの投票で決まります。応募の締切は、12月9日（水よう日）の午後6時です。発表は、12月14日です。場所は、京都の清水寺です。", 21.5)
c.para("漢字一字で、一年を表します。『暑』や『金』という予想もありますが、予想サイトの推測です。結果ではありません。自分の今年の漢字を、一字選んでみましょう。", 21.5)
c.bridge("投票 投票　応募 报名/投稿　締切 截止日")
c.ex("B2", "单选", "B", "今年的汉字由全国投票决定",
     "『今年の漢字』は、どうやって決まりますか。 A. 先生が決める　B. 全国からの投票で決まる　C. くじで決まる", instr="单选", size=20.5, gap=10)
c.ex("B2", "单选", "C", "投稿截止在12月9日下午6点",
     "応募の締切はいつですか。 A. 12月25日　B. 12月14日　C. 12月9日の午後6時", instr="单选", size=20.5, gap=10)
c.ex("B2", "完成句子", "清水寺", "今年的汉字在京都清水寺发表",
     "今年の漢字は、京都の ___ で発表されます。", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "9", "投稿截止在12月9日",
     "応募の締切は、12月 ___ 日です。", instr="填空", size=20.5, gap=10)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「明日、友達と映画を見ました」", "→ 『明日』があるので未来形：『映画を見ます』。", "有「明天」时要用将来式。"),
    ("「東京に行きたいですです」", "→ 『行きたいです』で終わります：『東京に行きたいです』。", "「です」不要重复两次。"),
    ("「電車に乗ります、学校に行きます」", "→ 2つの文は『て』でつなぎます：『電車に乗って、学校に行きます』。", "两个动作要用「て」形连接。"),
    ("「日本語を勉強します、毎日」", "→ 語順：『毎日、日本語を勉強します』。", "时间词放在句首更自然。"),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "まちがい診療所　易错诊所", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "『〜は、〜までに投函してください』 — 年賀状は、12月27日までに投函してください。KFCの早割は、12月13日までに予約してください。"
wcn = "句式拆解：请在……之前……。"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "今週のフレーム　本周句式", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「こんにちは。私は中学生です。私の12月の楽しみは、ことばと音楽です。1日には、流行語の発表を見ました。9日には、FNS歌謡祭を見ます。」— 読者の手紙の例"
ld = "※この手紙は編集部の例です。本当の読者の手紙と前号の作文の優秀作は、締め切りまでに届きませんでした。VOL.8に載せます。新しいテーマは、『私の今年の漢字』です。"
lcn = "编辑部示例信，非真实来信；上期最佳作文未收到，VOL.8刊登。新主题：《我的今年汉字》。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20.5, CW - 44)) * 29 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26 + 16
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "読者の手紙　读者园地", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20.5, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- kanji box (spans cols 0-2, in the slack below the language columns) ----
kb_x, kb_w = MX, COLX[2] + CW - MX
kb_y, kb_h = 1180, 230
p.rect(kb_x, kb_y, kb_w, kb_h, fill=BOX)
p.text(kb_x + 22, kb_y + 42, "「今年の漢字」の応募は12月9日まで", 26, "sans", True, OLIVE)
p.para(kb_x + 22, kb_y + 82, "応募の締切は、12月9日（水よう日）の午後6時です。はがきは、12月4日（金よう日）必着です。発表は、12月14日（月よう日）、京都の清水寺です。1995年から続く、年末の風物詩です。自分の今年の漢字を、一字選んでみましょう。（8面の作文）", 21.5, "serif", False, INK, kb_w - 44, 1.42)
print("P7 kanji box ends", kb_y + kb_h)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "今週のフレーズ　本周金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("「流行語の大賞は、1日（火よう日）に発表されます。」", "流行语大奖在12月1日星期二发表。", "第1面"),
    ("「冬のボーナスは、12月10日に支給されます。」", "冬季奖金在12月10日发放。", "第2面"),
    ("「FNS歌謡祭は、9日（水よう日）です。」", "FNS歌谣祭在12月9日星期三。", "第3面"),
    ("「GPファイナルは、10日（木よう日）に開幕します。」", "GP总决赛在12月10日星期四开幕。", "第4面"),
    ("「M-1の準決勝は、3日（木よう日）です。」", "M-1半决赛在12月3日星期四。", "第5面"),
    ("「Jリーグは、秋春制になりました。」", "J联赛改成了秋春制。", "第6面"),
    ("「京都の紅葉は、12月14日ごろ見頃です。」", "京都红叶在12月14日前后进入见赏期。", "第3面"),
    ("「今年の漢字は、12月14日に発表されます。」", "今年的汉字在12月14日发表。", "第3面"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 118
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 118 + 18
p.rect(MX, py, RIGHT - MX, 160, fill=CLOTH)
p.text(MX + 28, py + 44, "来週　下期预告 (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "今年の漢字の発表（12月14日）、M-1決勝（12月20日）、天皇杯準々決勝（12月23日）、全日本フィギュア（12月24〜27日）、紅白の曲目発表をお知らせします。読者の手紙と第8版の作文の優秀作も載せます。お楽しみに！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 160)
p.foot(7)
p.save(f"{OUT}/p7-kotoba.svg")
print("P7 saved, exercises so far:", len(REG))
