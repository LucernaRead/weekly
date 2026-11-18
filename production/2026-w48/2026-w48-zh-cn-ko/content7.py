# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　언어 포인트", "Lucerna", "语言聚焦　三个级别，三个主题　세 수준, 세 주제")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冠军与供暖　우승과 난방", 24)
a.para("이번 주 단어: 冠军 (guànjūn, 우승자), 亚军 (yàjūn, 준우승자), 供暖 (gōngnuǎn, 중앙 난방), 暖气 (nuǎnqì, 난방, 라디에이터), 寒潮 (háncháo, 한파), 保暖 (bǎonuǎn, 따뜻하게 지내기).", 21.5)
a.glossline("양사는 여전히 중요하다: 一座奖杯 (트로피), 一股冷空气 (찬 공기 덩어리), 一件厚外套 (두꺼운 외투).")
a.ex("A2", "完成句子", "座", "奖杯에는 양사 座 zuò가 붙는다.",
     "BLG捧起了___奖杯。", instr="채우라", size=20, gap=10)
a.ex("A2", "单选", "A", "冠军은 우승자, 승리자라는 뜻이다.",
     "「冠军」是什么意思？ A. 比赛里第一名 · B. 比赛里第二名 · C. 练习赛", size=20, gap=10)
a.ex("A2", "完成句子", "冠军", "guànjūn — 우승자. BLG는 11월 15일에 우승했다.",
     "11月15日，BLG拿了___。", instr="채우라", size=20, gap=10)
a.ex("A2", "单选", "A", "두꺼운 외투에는 件가 붙는다. 座나 股가 아니다.",
     "哪个说法对？ A. 一件厚外套 · B. 一座厚外套 · C. 一股厚外套", size=20, gap=10)
a.para("하나 더 연습해 보라: 「家里有暖气吗？」(집에 난방이 켜져 있나?) 겨울이 오면 먼저 물어보고, 그다음 외투를 입으라.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　시간과 날짜", 24)
b.para("중국어는 시간을 큰 것부터 작은 것 순으로 말한다: 년, 월, 일, 요일, 하루 중 시간대, 시. 이번 호의 예: 「11月27日星期五」(11월 27일 금요일), 「11月28日星期六」(11월 28일 토요일), 「11月29日星期日」(11월 29일 일요일). 가장 큰 단위가 먼저, 순서는 바뀌지 않는다.", 21.5)
b.glossline("그래서 영어 «Friday, Nov 27»은 11月27日星期五가 된다.")
b.ex("B1", "单选", "A", "11월 27일은 금요일 — 星期五.",
     "「11月27日」是星期几？ A. 星期五 · B. 星期六 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "五", "블랙프라이데이는 11월 27일 금요일이다.",
     "黑五在11月27日星期___。", instr="채우라", size=20, gap=10)
b.ex("B1", "单选", "A", "큰 것부터 작은 것 순: 11월 27일, 금요일.",
     "哪个顺序对？ A. 11月27日星期五 · B. 星期五11月27日 · C. 星期五黑五11月27日", size=20, gap=10)
b.ex("B1", "完成句子", "29", "오페라 주간은 11월 29일에 폐막한다.",
     "粤剧周闭幕在11月___日。", instr="채우라", size=20, gap=10)
b.para("단어 두 개 더: 凌晨 (língchén)은 자정 이후 새벽 전의 깊은 밤, 傍晚 (bàngwǎn)은 어두워지기 직전의 짧은 시간.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　读新闻　뉴스 읽기", 24)
c.para("기사에 주장(说法)이 나오면 세 종류의 문장을 구분하라: 주장(说法), 데이터(数据), 예보(预报). 6쪽이 그 예다: 「降温6到10℃」는 기상청의 예보로, 예상된 것이지 아직 집계된 것이 아니다. 반면 2.1亿吨 석탄 재고는 보도된 데이터로, 이미 집계된 것이지 추측이 아니다.", 21.5)
c.glossline("모든 숫자마다 물어보라: 누구의 숫자이고, 언제 측정한 건가?")
c.ex("B2", "单选", "B", "「降温6到10℃」는 기상청의 예보다.",
     "「降温6到10℃」在第6版里是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — 측정한 숫자, 주장이 아니다.",
     "读新闻的时候，先看___，再看说法。", instr="채우라", size=20, gap=10)
c.ex("B2", "单选", "B", "데이터와 출처가 먼저, 제목은 마지막이다.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — 예보는 예측일 뿐, 아직 사실이 아니다.",
     "「两股冷空气要来了」是___，还没发生。", instr="채우라", size=20, gap=10)
c.para("직접 해 보라: 1쪽 달력 상자에서 「11月27日」는 날짜, 곧 데이터이다. 광고의 말은 주장이다. 둘을 구분할 수 있나?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去开暖气」", "→ 「他开心地去开暖气。」", "地 (de)는 동작이 어떻게 이루어지는지 나타낸다."),
    ("「暖气来的很快」", "→ 「暖气来得很快。」", "得 (de)는 동사 + 정도를 연결한다: 来得快."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "순서: 수 + 양사 + 명사."),
    ("「黑五在星期五11月27日」", "→ 「黑五在11月27日，星期五。」", "시간은 큰 것 → 작은 것 순: 요일이 마지막."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　오류 클리닉", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「先看预报，再加衣服。」先…再… 구조는 동작의 순서를 나타낸다."
wcn = "틀: 先 … 再 … — 먼저 X, 그다음 Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　문장 틀", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。11月15日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，真好看！11月27日黑五，我想买一件厚外套。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.4曾预告本期刊登真实来信和最佳作文；截至11月16日截稿，仍未收到，继续征集。延期不是取消。편집부 알림: VOL.4는 VOL.5에 진짜 편지를 싣겠다고 약속했지만, 11월 16일까지 도착한 편지가 없다. 연기된 것이지 취소된 것이 아니다."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　독자 마당", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- P7 image (brush) below the letters box ----
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 130)
cy7 = caption(p, bx, iy7 + 130, CW, "毛笔（资料图）。写中文，先从一笔一画开始。",
              "사진: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　이번 주 문장 (이번 호 기사에서 그대로)", 27, "sans", True, OLIVE)
quotes = [
    ("「BLG是冠军」", "우승자는 BLG다.", "p. 4"),
    ("「供暖来了」", "난방이 켜졌다.", "p. 2"),
    ("「粤剧唱了二十四天」", "오페라는 스물나흘 동안 이어졌다.", "p. 3"),
    ("「让一追三」", "한 번 지고 세 번 이겼다.", "p. 1"),
    ("「黑五买进口货」", "블랙프라이데이는 수입품을 사는 날이다.", "p. 5"),
    ("「先看数据，再看广告」", "데이터가 먼저, 광고는 나중이다.", "p. 6"),
    ("「先打开看一看，再确认收货」", "먼저 열어 확인하고, 그다음 수령을 확정하라.", "p. 5"),
    ("「冬天怎么过」", "겨울을 어떻게 보낼까.", "p. 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 120
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 120 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　다음 주(VOL.6)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.6：冬天更冷了，雪下得大不大？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
