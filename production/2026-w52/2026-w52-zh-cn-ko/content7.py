# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-ko/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　언어 초점", "Lucerna", "语言聚焦　三个级别，三个主题　세 수준, 세 주제")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬至的量词　양사", 24)
a.para("겨울 단어에는 양사가 필요하다: 一盘饺子 (만두 한 접시), 一碗汤圆 (탕위안 한 그릇), 一个平安果 (평안과 하나), 一张门票 (표 한 장). 양사가 모양을 알려 준다.", 21.5)
a.glossline("말해 보라: 冬至吃一盘饺子，平安夜送一个平安果。")
a.ex("A2", "单选", "B", "만두 한 접시.", "哪个说法对？ A. 一碗饺子皮 · B. 一盘饺子 · C. 一张饺子", size=20, gap=10)
a.ex("A2", "完成句子", "碗", "탕위안 한 그릇.", "冬至吃一___汤圆。", instr="채우라", size=20, gap=10)
a.ex("A2", "单选", "C", "표에는 张을 쓴다.", "哪个说法对？ A. 一个门票 · B. 一盘门票 · C. 一张门票", size=20, gap=10)
a.ex("A2", "完成句子", "平安果", "크리스마스이브의 평안과.", "平安夜送一个___。", instr="채우라", size=20, gap=10)
a.para("하나 더: 数九的“九”是九天。81天以后，春天就不远了。", 21.5)
a.para("연습: 一盘饺子、一碗汤圆、一个平安果、一张门票。 하나씩 소리 내어 말하고, 문장을 만들어 보라: 我买了一张门票。", 21.5)
a.para("겨울 음식 단어: 饺子 jiǎozi, 汤圆 tāngyuán, 羊肉汤 yángròu tāng. 어느 것을 먼저 먹어 보고 싶니? 한 문장 써 보라: 我想吃……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　越…越…　~할수록 ~하다", 24)
b.para("越…越… 패턴은 “~할수록 ~하다”는 뜻이다: 白天一点一点变长，天气越来越暖和。 AI越方便，亲手做越显认真。 越가 두 개, 변화는 하나.", 21.5)
b.glossline("또: ××友好型 (xx에 친화적) — 老年友好型，儿童友好型。")
b.ex("B1", "单选", "A", "AI가 편할수록 손으로 만든 것이 더 돋보인다.", "“AI越方便，亲手做越显认真”是什么意思？ A. AI越方便，手搓越显认真 · B. AI不方便 · C. 亲手做不认真", size=20, gap=10)
b.ex("B1", "完成句子", "越", "점점 따뜻해진다.", "过了冬至，天气___来越暖和。", instr="채우라", size=20, gap=10)
b.ex("B1", "单选", "B", "노인에게 친화적이다.", "“老年友好型”是什么意思？ A. 老年人喜欢型 · B. 对老年人友好的 · C. 老年人的朋友", size=20, gap=10)
b.ex("B1", "完成句子", "友好型", "어린이에게 친화적이다.", "对儿童友好的设计，叫儿童___。", instr="채우라", size=20, gap=10)
b.para("해 보라: 雪越大，冰城越好看。票越难买，越要早买。", 21.5)
b.para("연습 더: 天气越冷，冰城越好看。朋友越多，跨年夜越热闹。 너의 한 주에 대해 越…越…로 두 문장 만들어 보라.", 21.5)
b.para("날씨로 말해 보라: 天气越冷，我越想喝热汤。朋友越多，饺子包得越快。 이제 너 차례다: 동지에 대해 한 문장 만들어 보라.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　手搓与大结果　한 해의 스냅숏", 24)
c.para("유행어 두 개가 한 해를 말한다: 手搓 (손으로 만들기)와 大结果 (크다고 부르는 작은 성과). 사람들은 AI를 더 많이 쓰면서, 손으로 만든 것과 작은 성과를 더 소중히 여긴다. 流行语是这一年的一张快照 (한 해의 스냅숏)。", 21.5)
c.glossline("유행어마다 물어보라: 누가 쓰고, 어디서 왔는가?")
c.ex("B2", "单选", "C", "AI 원클릭이 아니라 손으로 다듬기.", "“手搓”强调什么？ A. 速度快 · B. 价格低 · C. 亲手打磨", size=20, gap=10)
c.ex("B2", "完成句子", "大结果", "크다고 부르는 작은 성과.", "把小收获也叫___。", instr="채우라", size=20, gap=10)
c.ex("B2", "单选", "A", "AI와 함께 일하는 한 사람.", "“一人公司”是什么？ A. 一个人借助AI做事 · B. 一家大公司 · C. 一个人的办公室", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "한 해의 스냅숏.", "第7版说：流行语是这一年的一张___。", instr="채우라", size=20, gap=10)
c.para("직접 해 보라: 你今年的大结果是什么？用中文写一句。", 21.5)
c.para("단어 하나 더: 夯爆了 (hāngbào le) — 대박 나다, 화제가 되다. 这部电影夯爆了，到处都在说。 친구들과 쓸 때 쓰고, 격식 있는 글에서는 쓰지 마라.", 21.5)
c.para("생각해 보라: 내년에도 살아남을 유행어는 어느 것인가 — 手搓， 大结果， 一人公司 중? 이유와 함께 중국어로 답을 써 보라: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「冬至是12月21日。」", "→ 「今年冬至是12月22日星期二。」", "중국에서 올해 동지는 12월 22일."),
    ("「圣诞节放假。」", "→ 「大陆圣诞节不是法定假日。」", "중국 본토에서 크리스마스는 공휴일이 아니다."),
    ("「冰雪大世界12月24日开园。」", "→ 「12月16日10时开园，24日起票价328元。」", "12월 16일 개장; 12월 24일부터 328위안."),
    ("「练习预算就是真实价格。」", "→ 「练习数据不是真实价格。」", "연습 데이터는 실제 가격이 아니다."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　틀리기 쉬운 곳 진료소", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「AI越方便，亲手做越显认真。」越…越…：一个变，另一个也跟着变。"
wcn = "문형: 越 … 越 … — ~할수록 ~하다."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　이번 주 문형", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小梅。12月22日冬至，我和妈妈包饺子。12月24日平安夜，我给朋友送一个平安果。12月27日，我想去滑雪。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月14日，仍未收到，顺延至VOL.10。延期不是取消（TO-FILL-9，到期2026-12-28）。 편집부 알림: 12월 14일까지 진짜 편지는 없었다. VOL.10으로 미루며, 취소가 아니다."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　독자 마당", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写中文，先从一笔一画开始。", "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　이번 주 문장(이번 호 기사에서 그대로)", 27, "sans", True, OLIVE)
quotes = [
    ("「赶在圣诞周迎客」", "크리스마스 주간에 손님을 맞는다.", "p. 1"),
    ("「北饺子，南汤圆」", "북쪽은 만두, 남쪽은 탕위안.", "p. 2"),
    ("「国产片唱主角」", "중국 영화가 주인공이다.", "p. 3"),
    ("「滑雪季正热」", "스키 시즌이 한창이다.", "p. 4"),
    ("「手搓也是一种认真」", "손으로 만드는 것도 하나의 정성이다.", "p. 5"),
    ("「先算账，再出发」", "먼저 계산하고, 그다음 출발하라.", "p. 6"),
    ("「81天以后，春天就不远了」", "81일이 지나면 봄이 가깝다.", "p. 1"),
    ("「先看数字，再看说法」", "먼저 숫자를 보고, 그다음 주장을 보라.", "p. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　다음 주(VOL.10)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.10：跨年夜12月31日《沙丘3》来了，元旦放假3天，1月5日冰雪节开幕，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
