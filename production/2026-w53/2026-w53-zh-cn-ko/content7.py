# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-ko/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　언어 초점", "Lucerna", "语言聚焦　三个级别，三个主题　세 수준, 세 주제")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　跨年的量词　양사", 24)
a.para("새해 단어에는 양사가 필요해요: 一张车票(기차표 한 장), 一班火车(기차 한 편), 一场晚会(공연 한 번), 一座山(산 한 개). 양사가 모양을 알려 줘요.", 21.5)
a.glossline("말해 보세요: 我买了一张车票，跨年夜看一场晚会。")
a.ex("A2", "单选", "B", "기차표에는 张을 써요.", "哪个说法对？ A. 一座车票 · B. 一张车票 · C. 一场车票", size=20, gap=10)
a.ex("A2", "完成句子", "场", "공연에는 场을 써요.", "跨年夜看一___晚会。", instr="채우세요", size=20, gap=10)
a.ex("A2", "单选", "C", "산에는 座를 써요.", "哪个说法对？ A. 一张山 · B. 一班山 · C. 一座山", size=20, gap=10)
a.ex("A2", "完成句子", "车票", "기차표예요.", "12月17日，我抢到一张___。", instr="채우세요", size=20, gap=10)
a.para("하나 더예요: 一班火车，一架飞机。去北方还是去南方，先买票。", 21.5)
a.para("연습해요: 一张车票、一班火车、一场晚会、一座山。 각각 소리 내어 말하고, 문장을 만들어 보세요: 元旦我爬一座山。", 21.5)
a.para("여행 단어예요: 车票 chēpiào, 候补 hòubǔ, 返程 fǎnchéng. 무엇이 먼저 필요하나요? 한 문장을 써 보세요: 我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　먼저, 그다음", 24)
b.para("先…再… 틀은 먼저 하나를 하고 그다음 다른 것을 한다는 뜻이에요: 先锁房，再抢票。 先看口径，再看数字。 순서가 중요해요: 먼저, 그다음이에요.", 21.5)
b.glossline("또 있어요: 请四天假，休九天 — 나흘 휴가, 아흐레 쉼이에요.")
b.ex("B1", "单选", "A", "먼저 방을 예약하고, 그다음 표를 사세요.", "“先锁房，再抢票”是什么意思？ A. 先订房，后抢票 · B. 先抢票，后订房 · C. 不订房也不抢票", size=20, gap=10)
b.ex("B1", "完成句子", "再", "먼저 기준, 그다음 숫자예요.", "先看口径，___看数字。", instr="채우세요", size=20, gap=10)
b.ex("B1", "单选", "B", "연차를 공휴일에 붙이는 거예요.", "“拼假”是什么意思？ A. 请假去拼图 · B. 把年假和假期拼在一起 · C. 不请假", size=20, gap=10)
b.ex("B1", "完成句子", "拼假", "연차를 공휴일에 붙이는 거예요.", "请四天年假连休九天，叫___。", instr="채우세요", size=20, gap=10)
b.para("해 보세요: 先买票，再出发。先登高，再看球。", 21.5)
b.para("더 연습해요: 先倒数，再说新年快乐。先返程，再返岗。 여러분의 한 주에 대해 先…再…로 두 문장을 만들어 보세요.", 21.5)
b.para("여행으로 말해 보세요: 票越难买，越要早买。房越难订，越要先锁房。 여러분 차례예요: 새해 전날 밤에 대해 한 문장을 만들어 보세요.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　词元与爱你老己　스냅숏", 24)
c.para("두 단어가 한 해를 말해요: 词元(토큰, AI가 글을 읽는 방식)과 爱你老己(자신을 사랑하기). 하나는 기계를, 하나는 자신을 봐요. 年度词是这一年的一张快照(한 해의 스냅숏)예요.", 21.5)
c.glossline("올해의 단어마다 물어보세요: 누가, 어떻게 골랐나요?")
c.ex("B2", "单选", "C", "토큰, AI가 읽는 단위예요.", "“词元”强调什么？ A. 歌词 · B. 词典 · C. AI读文本的单位", size=20, gap=10)
c.ex("B2", "完成句子", "智", "智, 올해의 글자예요.", "国内年度字是“___”。", instr="채우세요", size=20, gap=10)
c.ex("B2", "单选", "A", "자신을 사랑하세요.", "“爱你老己”是什么？ A. 年末对自己说的话 · B. 一首歌 · C. 一部电影", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "한 해의 스냅숏이에요.", "第7版说：年度词是这一年的一张___。", instr="채우세요", size=20, gap=10)
c.para("직접 해 보세요: 你的2026年度字是什么？用中文写一句。", 21.5)
c.para("단어 하나 더예요: 超级周末(chāojí zhōumò) — 슈퍼 주말이에요. 这个周末太满了，真是超级周末。 친구들과 쓰고, 격식 있는 글에는 쓰지 마세요.", 21.5)
c.para("생각해 보세요: 내년에도 살아 있을 단어는 무엇인가요 — 词元, 爱你老己, 超级周末 중 무엇인가요? 이유와 함께 중국어로 답을 써 보세요: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「元旦放假7天。」", "→ 「元旦放假3天，无调休。」", "새해: 1월 1–3일 사흘이에요."),
    ("「预订热度就是客流。」", "→ 「预订热度不是实际客流。」", "예약 열기는 실제 승객 수가 아니에요."),
    ("「超过225%比10%大，所以同程更热。」", "→ 「口径不同，不能直接比。」", "기준이 다르면 바로 비교할 수 없어요."),
    ("「跨年晚会嘉宾看网传名单。」", "→ 「嘉宾名单要等官宣。」", "공식 발표를 기다리세요."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　실수 클리닉", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「先锁房，再抢票。」先…再…：先做一件，再做下一件。"
wcn = "틀: 先 … 再 … — 먼저 …, 그다음 …예요."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　이번 주 문장 틀", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月31日跨年夜，我和朋友看晚会，一起倒数。1月1日元旦，我去登高。我的2026年度字是“行”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月21日，仍未收到，顺延至VOL.11。延期不是取消（TO-FILL-7，到期2027-01-04）。 편집자 주: 12월 21일까지 실제 편지가 도착하지 않았어요. VOL.11로 미뤘어요, 취소가 아니에요."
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
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写年度字，先从一笔一画开始。", "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　이번 주 문장(이번 호 기사에서 그대로 가져왔어요)", 27, "sans", True, OLIVE)
quotes = [
    ("「南北两头热」", "남북 양쪽 다 뜨거워요.", "p. 1"),
    ("「请四天假，休九天」", "나흘 휴가, 아흐레 쉼이에요.", "p. 2"),
    ("「先锁房，再抢票」", "먼저 방을 예약하고, 그다음 표를 사세요.", "p. 3"),
    ("「新年第一天，先爬一座山」", "새해 첫날 먼저 산에 오르세요.", "p. 4"),
    ("「年末忙了一年，先爱自己」", "바쁜 한 해 뒤에는 먼저 자신을 사랑하세요.", "p. 5"),
    ("「先看口径，再看数字」", "먼저 기준을 보고, 그다음 숫자를 보세요.", "p. 6"),
    ("「预订热度不是实际客流」", "예약 열기는 실제 승객 수가 아니에요.", "p. 6"),
    ("「假期不长，拼假的人把假期拼长了」", "연휴는 짧지만, 연차를 붙인 사람들이 길게 만들어요.", "p. 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　다음 주(VOL.11)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.11：1月4日返岗，1月5日小寒、哈尔滨国际冰雪节开幕，春节档慢慢热起来，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
