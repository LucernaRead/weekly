# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-ko/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P3 文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　문화", "Lucerna", "수준 A2→B1　贺岁档　跨年晚会　새해 영화 시즌과 송년 공연")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("贺岁档35天，国产片唱主角", 32)
f.byline("Lucerna 편집부　읽기 수준 A2 → B1")
f.para("贺岁档从11月27日到12月31日，共35天。截至12月10日，档期票房破5亿元，观影人次超千万，放映超630万场，近70部影片定档。")
f.para("国产动画先跑：12月5日，《西游记之真假美猴王》上映。真假两个美猴王，到底谁是真的？小朋友和大朋友，都想进电影院看一看。")
f.para("12月12日，《偷偷藏不住》上映，讲两个年轻人的故事。贺岁档里，有动画，有爱情，也有现实题材——35天，天天有新片。")
f.para("跨年夜压轴：12月31日星期四，《活久久》和《沙丘3》定档这一天。上期我们预告过《沙丘3》来了——跨年夜看电影，先买票，再约朋友。")
f.para("为什么叫贺岁档？“贺岁”是庆祝新年。年底大家放假、聚会，看电影成了过节的一部分。贺岁档的片子，多是合家欢：大人能看，小朋友也能看。")
f.para("选片小建议：带小朋友看动画，朋友聚会看喜剧，跨年夜看大片。热门场次票卖得快，提前买票，提前到电影院。")
f.gloss("hèsuìdàng 贺岁档 — 새해 영화 시즌 · dìngdàng 定档 — 개봉일을 정하다 · yāzhóu 压轴 — 마지막을 장식하는 하이라이트 · piàofáng 票房 — 흥행 수입.")
f.para("贺岁档也是国产片的舞台：动画讲西游记的故事，爱情片讲年轻人的故事。进口大片《沙丘3》放在跨年夜，国产片陪大家走完整个12月。")
f.para("看电影学中文：买票、选座、爆米花、散场。电影散场以后，和朋友聊一聊：你最喜欢哪一个人？为什么？")
f.para("贺岁档的票房数字，天天都在变。截至12月10日破5亿元；到12月27日多少，要等新的公布。看数字，先看日期。")
f.head("跨年晚会：先看官宣", 25)
f.para("12月31日晚上，跨年晚会一场接一场。据定档信息，浙江卫视跨年演唱会12月31日19:30在衢州市体育中心体育场举行。嘉宾名单要等电视台官宣，网传名单别轻信（TO-FILL-8，到期2026-12-31）。")
f.para("上期预告的腾讯视频星光大赏，12月20日星期日晚在海口举行。获奖名单和红毯看点，见下面的补填框——截稿前以官方发布为准。")
f.para("跨年晚会看什么？看歌，看舞，也看倒计时。12月31日23:59，全场一起数：十、九、八……新年快乐！这句中文，全世界都听得懂。")
f.end_report()
ix = COLX[3]
image(p, "popcorn.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "爆米花（资料图）。看贺岁档，先买票，再买爆米花。", "Photo: ViajeroExtraviado — CC0 (Wikimedia Commons)")
facts = ["35天 — 贺岁档（11月27日—12月31日）", "破5亿元 — 截至12月10日票房", "近70部 — 贺岁档定档影片", "12月31日 — 跨年夜，《沙丘3》定档"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "文化小日历　문화 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["TO-FILL-3（到期2026-12-21）：星光大赏12月20日晚获奖名单与红毯看点。", "TO-FILL-4（到期2026-12-28）：贺岁档截至12月27日票房与观影人次。不得预写。"]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　마감 전에 채워 넣는다", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？跨年夜你看电影还是看晚会？你最想看哪一部？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("너는? 섣달그믐 밤에 영화를 보니, 송년 공연을 보니? 어떤 영화를 가장 보고 싶니? 중국어로 두 문장 써 보자.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　너는?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "너는? 섣달그믐 밤에 영화를 보니, 송년 공연을 보니? 어떤 영화를 가장 보고 싶니? 중국어로 두 문장 써 보자.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　연습문제", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "답은 8면에 있다　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　读一读选一选　읽고 고르기", 25)
e.glossline("3면을 읽고 가장 좋은 답을 고르라.")
e.ex("A2", "单选", "A", "11월 27일부터 12월 31일까지 35일.", "贺岁档共多少天？ A. 35天 · B. 7天 · C. 70天", size=20, gap=6)
e.ex("A2", "单选", "C", "12월 10일까지 5억 위안 돌파.", "截至12月10日，贺岁档票房多少？ A. 破1亿元 · B. 破3亿元 · C. 破5亿元", size=20, gap=6)
e.ex("B1", "单选", "B", "중국 애니메이션 영화, 12월 5일.", "《西游记之真假美猴王》是什么片？ A. 进口大片 · B. 国产动画 · C. 演唱会电影", size=20, gap=6)
e.ex("A2", "单选", "B", "12월 31일, 섣달그믐 밤.", "《沙丘3》定档哪一天？ A. 12月5日 · B. 12月31日 · C. 1月5日", size=20, gap=6)
e.ex("B1", "单选", "B", "공식 발표를 기다리라.", "跨年晚会嘉宾名单，要信谁？ A. 网传名单 · B. 电视台官宣 · C. 热搜评论", size=20, gap=6)
e.head("B　词语填空　단어 채우기", 25)
e.glossline("빈칸마다 알맞은 단어를 채우라.")
e.ex("A2", "完成句子", "35", "모두 35일.", "贺岁档共___天。", instr="채우라", size=20, gap=6)
e.ex("A2", "完成句子", "5", "5억 위안 돌파.", "截至12月10日，票房破___亿元。", instr="채우라", size=20, gap=6)
e.ex("A2", "完成句子", "70", "개봉일이 정해진 영화가 70편 가까이.", "贺岁档近___部影片定档。", instr="채우라", size=20, gap=6)
e.ex("A2", "完成句子", "动画", "중국 애니메이션.", "《西游记之真假美猴王》是国产___。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "海口", "12월 20일 하이커우에서.", "星光大赏12月20日晚在___举行。", instr="채우라", size=20, gap=6)
e.head("C　数字与日期　숫자와 날짜", 25)
e.glossline("3면의 날짜와 숫자로 답하라.")
e.ex("A2", "完成句子", "27", "11월 27일부터.", "贺岁档从11月___日开始。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "630", "상영 630만 회 돌파.", "截至12月10日，放映超___万场。", instr="채우라", size=20, gap=6)
e.ex("A2", "完成句子", "12", "12월 12일.", "《偷偷藏不住》12月___日上映。", instr="채우라", size=20, gap=6)
e.ex("A2", "完成句子", "31", "12월 31일.", "跨年夜在12月___日星期四。", instr="채우라", size=20, gap=6)
e.head("D　词语配对　단어 맞추기", 25)
e.match_set("A2", "词汇配对", ["贺岁档", "定档", "压轴", "票房"],
    ["卖票卖了多少钱", "年底看电影的档期", "最后出场、最受期待的节目", "定下上映的日期"],
    ["b", "d", "c", "a"],
    ["새해 영화 시즌, b", "개봉일 정하기, d", "마지막 하이라이트, c", "흥행 수입, a"],
    instr="단어를 맞추라")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-wenhua.svg")
print("P3 saved, exercises so far:", len(REG))
# ================= P4 体育 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("体育　스포츠", "Lucerna", "수준 B1　滑雪季　CBA　스키 시즌과 CBA")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("滑雪季正热，CBA冬日赛程", 32)
f.byline("Lucerna 편집부　읽기 수준 B1")
f.para("滑雪季早就开始了：10月20日，可可托海开板；10月31日，崇礼九大雪场联动开板，一共219条雪道；11月28日，吉林的雪场集中开板。")
f.para("松花湖有一条2.8公里的“日落大道”：傍晚滑下来，一边是雪道，一边是落日。南方游客“奔赴冬天”，先看雪道，再看天气，最后看自己的水平——新手先上初级道。")
f.para("CBA也在打：12月23日星期三，天津先行者主场对深圳马可波罗。12月25日到27日的对阵和赛果，要等官方赛程和赛后战报，见补填框。")
f.para("电竞总决赛上周在伊斯坦布尔结束：和平精英全球总决赛（PMGC）和PUBG全球锦标赛（PGC）的冠军，见补填框。结果出来之前，不猜、不编。")
f.para("滑雪之前，先学三件事：怎么停，怎么摔，怎么坐缆车。头盔要戴，雪镜要戴；不会滑，就请教练。安全第一，照片第二。")
f.para("看CBA学中文：主场、客场、篮板、三分球。12月23日天津主场，天津球迷的声音一定很大。")
f.gloss("kāibǎn 开板 — 스키장이 시즌을 열다 · xuědào 雪道 — 스키 슬로프 · zhǔchǎng 主场 — 홈 경기장 · zhànbào 战报 — 경기 보도.")
f.para("冬天的体育，不只有滑雪和篮球：冰雪大世界里有冰滑梯，公园里有冰场。不会滑雪的人，也可以去看冰雕、坐滑梯，动一动，暖一暖。")
f.end_report()
ly = 1210
p.text(MX, ly + 26, "本周赛程　이번 주 경기 일정(베이징 시간)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
sched = [
    "12月21日星期一：滑雪季进行中，崇礼219条雪道开放",
    "12月22日星期二：冬至，雪场照常营业（以雪场公告为准）",
    "12月23日星期三：CBA 天津先行者主场对深圳马可波罗",
    "12月24日星期四：平安夜，冰雪大世界票价恢复328元",
    "12月25日星期五：CBA对阵待官方赛程公布",
    "12月26日星期六：周末滑雪高峰，提前预约",
    "12月27日星期日：CBA对阵与赛果待官方公布",
]
syy = ly + 72
for s_ in sched:
    syy = p.para(MX, syy + 22, s_, 22, "serif", False, INK, 1323, 1.4) + 6
p.para(MX, syy + 14, "대진은 CBA 공식 일정으로 확인한다. 점수는 경기 뒤에 채워 넣으며, 절대 추측하지 않는다.", 20.5, "serif", False, GREY, 1323, 1.4)
ix = COLX[3]
image(p, "ski.jpg", ix, 200, 180, 240)
cy3 = max(440, caption(p, ix + 194, 200, CW - 194, "滑雪运动员（资料图）。新手先上初级道，安全第一。", "Photo: Kasper2006 — Public domain (Wikimedia Commons)"))
facts = ["219条 — 崇礼九大雪场雪道", "2.8公里 — 松花湖“日落大道”", "12月23日 — CBA天津对深圳", "10月20日 — 可可托海开板"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "体育小日历　스포츠 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["TO-FILL-5（到期2026-12-28）：CBA12月23日赛果、12月25—27日对阵与赛果。", "TO-FILL-6（到期2026-12-21）：PMGC/PGC冠军与中国战队名次。不得预写。"]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　마감 전에 채워 넣는다", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
my3 = ay3 + th + 26
mwords = [("开板", "kāibǎn — 스키장이 시즌을 연다."), ("雪道", "xuědào — 스키 슬로프."), ("主场", "zhǔchǎng — 홈 경기장.")]
mh = 62 + sum(len(wrap(m[0] + " " + m[1], "serif", False, 21.5, CW - 44)) * 30.5 + 14 for m in mwords) + 30
p.rect(ix, my3, CW, mh, fill=BOX)
yy3 = my3 + 16
p.text(ix + 22, yy3 + 26, "看比赛的中文　경기를 보는 중국어", 24, "sans", True, OLIVE)
yy3 += 52
for w_, d_ in mwords:
    yy3 = p.para(ix + 22, yy3 + 21, w_ + " " + d_, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = my3 + mh + 26
etvous = "你呢？你滑过雪吗？你看CBA吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("너는? 스키를 타 본 적 있니? CBA를 보니? 중국어로 두 문장 써 보자.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　너는?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "너는? 스키를 타 본 적 있니? CBA를 보니? 중국어로 두 문장 써 보자.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)
ey = 1780
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　연습문제", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "답은 8면에 있다　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　读一读选一选　읽고 고르기", 25)
e.glossline("4면을 읽고 가장 좋은 답을 고르라.")
e.ex("B1", "单选", "A", "충리 아홉 개 스키장에 슬로프 219개.", "崇礼九大雪场一共多少条雪道？ A. 219条 · B. 28条 · C. 100条", size=20, gap=6)
e.ex("B1", "单选", "C", "이 목록에서는 커커퉈하이가 10월 20일에 먼저 열었다.", "哪个雪场10月20日开板？ A. 崇礼 · B. 松花湖 · C. 可可托海", size=20, gap=6)
e.ex("B1", "单选", "A", "12월 23일 톈진이 선전을 홈으로 맞는다.", "12月23日CBA谁主场对谁？ A. 天津对深圳 · B. 深圳对天津 · C. 天津对北京", size=20, gap=6)
e.ex("B1", "单选", "C", "쑹화호에서 2.8킬로미터.", "松花湖“日落大道”多长？ A. 28公里 · B. 0.28公里 · C. 2.8公里", size=20, gap=6)
e.ex("B1", "单选", "B", "공식 대진과 보도를 기다리라.", "12月25—27日CBA赛果怎么办？ A. 先猜一个 · B. 等官方公布后补填 · C. 不写了", size=20, gap=6)
e.head("B　词语填空　단어 채우기", 25)
e.glossline("빈칸마다 알맞은 단어를 채우라.")
e.ex("B1", "完成句子", "219", "충리에 슬로프 219개.", "崇礼九大雪场一共___条雪道。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "深圳", "톈진 대 선전.", "12月23日，天津先行者主场对___马可波罗。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "2.8", "2.8킬로미터.", "松花湖“日落大道”长___公里。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "开板", "스키장이 시즌을 연다.", "雪场冬天开始营业，叫___。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "初级道", "초보자는 쉬운 슬로프부터 시작한다.", "新手先上___，安全第一。", instr="채우라", size=20, gap=6)
e.head("C　读赛程　일정 읽기", 25)
e.glossline("4면의 일정을 읽으라.")
e.ex("B1", "完成句子", "23", "12월 23일 수요일.", "天津对深圳在12月___日星期三。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "九", "충리에 스키장 아홉 곳.", "崇礼有___大雪场联动开板。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "28", "지린의 스키장은 11월 28일에 열었다.", "吉林的雪场11月___日集中开板。", instr="채우라", size=20, gap=6)
e.ex("B1", "完成句子", "主场", "12월 23일 톈진은 홈 경기다.", "12月23日，天津先行者___对深圳马可波罗。", instr="채우라", size=20, gap=6)
e.head("D　词语配对　단어 맞추기", 25)
e.match_set("B1", "词汇配对", ["开板", "雪道", "主场", "战报"],
    ["自己球队的球场", "滑雪的路", "比赛以后写的报道", "雪场冬天开始营业"],
    ["d", "b", "a", "c"],
    ["스키장 시즌 개막, d", "스키 슬로프, b", "홈 경기장, a", "경기 보도, c"],
    instr="단어를 맞추라")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-tiyu.svg")
print("P4 saved, exercises so far:", len(REG))
