# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　언어 포인트", "Lucerna", "语言聚焦　三个级别，三个主题　세 수준, 세 주제")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流行语里的新词　새 단어", 24)
a.para("이번 주 단어: 词元 (cíyuán, Token), 手搓 (shǒucuō, AI 템플릿이 아니라 손으로 만들다), 夯爆了 (hāngbào le, 폭발하다, 입소문을 타다). 12월 1일에 열 개의 유행어가 나왔고, 词元이 정상을 차지했다 — Token이 1위다.", 21.5)
a.glossline("양사는 여전히 중요하다: 一个词元 (토큰 하나), 一句流行语 (유행어 한 마디), 一部手机 (휴대폰 한 대).")
a.ex("A2", "单选", "B", "토큰, AI가 세는 기본 단위.",
     "「词元」是什么意思？ A. 一个词典 · B. Token，AI算字的基本单位 · C. 一个词语", size=20, gap=10)
a.ex("A2", "完成句子", "手搓", "shǒucuō — AI가 아니라 손으로 만들다.",
     "不用AI模板，自己动手做，叫___。", instr="채우라", size=20, gap=10)
a.ex("A2", "单选", "C", "유행어에는 句를 쓰고, 股나 座를 쓰지 않는다.",
     "哪个说法对？ A. 一股词元 · B. 一座流行语 · C. 一句流行语", size=20, gap=10)
a.ex("A2", "完成句子", "夯爆了", "hāngbào le — 폭발하다, 화제가 되다.",
     "这部电影一上映就___了，到处都在说。", instr="채우라", size=20, gap=10)
a.para("한 가지 더 연습해 보자: 「手搓」는 올해의 새 단어다. AI 템플릿 없이 직접 손으로 만드는 것이다. AI가 강해질수록 손으로 만드는 것이 더 값지다.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行语的句式　패턴", 24)
b.para("중국 유행어는 패턴을 좋아한다: ××友好型 (××에 친화적이다)와 新大众×× (새로운 대중 ××). ××는 빈칸이다 — 여러 단어를 넣을 수 있다. 새로운 것은 단어가 아니라 패턴이다.", 21.5)
b.glossline("그래서 「中国购物开箱」(China Haul)도 패턴이다. 중국에서 쇼핑하는 영상을 공유하는 해외 크리에이터들이다.")
b.ex("B1", "单选", "A", "××는 빈칸이다 — 여러 단어가 들어간다.",
     "「××友好型」里的××是什么意思？ A. 可以换成很多词 · B. 一个固定的词 · C. 一个人名", size=20, gap=10)
b.ex("B1", "完成句子", "友好型", "노인에게 친화적이다.",
     "对老年人友好的设计，叫老年___。", instr="채우라", size=20, gap=10)
b.ex("B1", "单选", "B", "중국 쇼핑 하울을 공유하는 해외 크리에이터.",
     "「中国购物开箱」是什么？ A. 在中国买东西 · B. 海外博主分享在华购物开箱视频 · C. 一个购物网站", size=20, gap=10)
b.ex("B1", "完成句子", "一人公司", "AI 에이전트와 함께 운영하는 1인 회사.",
     "一个人借助AI智能体闭环创业，叫___。", instr="채우라", size=20, gap=10)
b.para("두 단어 더: 不烧心 (bù shāoxīn)과 大结果 (dà jiéguǒ). 不烧心은 먹어도 속이 쓰리지 않는다는 뜻이고, 大结果는 작은 기쁨과 작은 수확도 “大结果”라고 부르는 것으로, 반어법이다. 유행어 중 절반이 AI와 관련이 있다.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　十个词，一张快照　스냅숏", 24)
c.para("2026년의 열 개 유행어는 그 해의 스냅숏이다. 열 개 중 다섯 개가 AI에 관한 것이다 — 词元、手搓、××友好型、新大众××、一人公司. AI가 사람들의 일하는 방식을 바꿨고, 단어도 함께 바뀌었다.", 21.5)
c.glossline("모든 유행어에 물어보라: 누가 쓰고, 어디에서 왔는가?")
c.ex("B2", "单选", "C", "열 개 중 다섯 개가 AI에 관한 것이다.",
     "十个流行语里，有几个和AI直接相关？ A. 两个 · B. 三个 · C. 五个", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "그 해의 스냅숏.",
     "十个词就是2026年中国社会的一张___。", instr="채우라", size=20, gap=10)
c.ex("B2", "单选", "A", "빠진 것이 논쟁을 불러일으켰다. 목록은 만장일치가 아니다.",
     "「画地为牢」落选了，说明什么？ A. 有人争论，榜单不是人人都同意 · B. 这个词没人用 · C. 这个词是错的", size=20, gap=10)
c.ex("B2", "完成句子", "中式DNA觉醒", "열 번째 유행어: 중국 DNA의 각성.",
     "十大流行语的第十个是___。", instr="채우라", size=20, gap=10)
c.para("직접 해 보라: 이번 호에서 어떤 단어가 내년에도 살아 있을까? 词元, 아니면 手搓?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「开园了，就是开幕式开了。」", "→ 「开园了，不等于开幕式开了。」", "공원 개장은 의식이 아니다."),
    ("「预售破了1亿，就是票房1亿。」", "→ 「预售破了1亿，不等于票房1亿。」", "예매는 흥행 수입이 아니다."),
    ("「报名人数347万，就是录取347万。」", "→ 「报名人数不是录取人数。」", "지원자는 합격자가 아니다."),
    ("「曲线拐头了，就是考研又热了。」", "→ 「拐头了，不等于又热了。」", "방향 전환이 호황은 아니다."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("易错诊所　오류 클리닉"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, seg_prose(wrong), 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, seg_prose(right), 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, seg_title(en), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「这不是一道菜，而是一整套知识和实践。」不是…而是…：先说不是什么，再说是什么。"
wcn = "틀: 不是 … 而是 … — X가 아니라 Y다."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("本周句式　문장 틀"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(wt), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, seg_title(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月16日，我想去看《复仇者联盟5》。12月19日，我哥哥要考考研，我给他加油。12月20日，我想去哈尔滨看冰雪大世界。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告VOL.7刊登真实来信和最佳作文；截至12月7日，仍未收到，顺延至VOL.9。延期不是取消。편집부 메모: 12월 7일까지 진짜 편지가 오지 않았다. VOL.9로 연기되며, 취소된 것이 아니다."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("读者园地　독자 마당"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, seg_prose(lt), 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, seg_title(lcn), 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- P7 image (brush) below the letters box ----
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 130)
cy7 = caption(p, bx, iy7 + 130, CW, "毛笔（资料图）。写中文，先从一笔一画开始。",
              "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("本周金句　이번 주 문장 (이번 호 기사에서 그대로)"), 27, "sans", True, OLIVE)
quotes = [
    ("「预售破亿」", "예매가 1억 위안을 돌파했다.", "p. 1"),
    ("「去之前，先看公告」", "가기 전에 공지를 확인하라.", "p. 2"),
    ("「三餐四季」", "하루 세 끼, 일 년 네 계절.", "p. 3"),
    ("「先看出发，再看过弯」", "출발을 보고, 커브를 보라.", "p. 4"),
    ("「先考这一轮」", "필기 라운드가 먼저다.", "p. 5"),
    ("「曲线第一次拐了头」", "곡선이 처음으로 방향을 바꿨다.", "p. 6"),
    ("「词元登顶」", "토큰이 1위를 차지했다.", "p. 7"),
    ("「先看数字，再看说法」", "숫자를 먼저 보고, 주장을 보라.", "p. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, seg_prose(q), 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, seg_title(en + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("下期预告　다음 주 (VOL.9)"), 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, seg_prose("下期是VOL.9：冬至到了，跨年夜《沙丘3》来了，还有你们的来信和第8版最佳作文。下周见！"), 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
