# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-ko/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P8 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　시험과 답", "Lucerna", "第8版　本周大测验 + 全部答案　이번 주 시험과 모든 정답")
f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　참·거짓 가리기", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "12월 31일 목요일이에요.", "跨年夜是12月31日星期四。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "1월 1–3일 사흘이에요.", "元旦放假3天，无调休。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "원단 연휴에는 고속도로 무료 통행이 없어요.", "元旦假期高速公路免费。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "12월 31일 19:30이에요.", "B站跨年晚会12月31日19:30播出。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "1월 1일 등산, 주 행사장은 창핑과 장산이에요.", "1月1日全国新年登高举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "12월 31일 광둥 대 랴오닝이에요.", "12月31日CBA广东对辽宁。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "글자는 智, 단어는 词元이에요.", "年度词是“智”。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "예약 열기는 실제 승객 수가 아니에요.", "预订热度就是实际客流。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　이번 주 큰 시험", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "12월 17일이에요.", "12月31日火车票哪天开售？ A. 12月17日 · B. 12月28日 · C. 1月1日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "아흐레예요: 2 + 4 + 3.", "请四天年假连休几天？ A. 7天 · B. 9天 · C. 3天", size=17.5, gap=0)
f.ex("A2", "单选", "C", "917개예요.", "上海文旅产品共多少项？ A. 430项 · B. 487项 · C. 917项", size=17.5, gap=0)
f.ex("A2", "单选", "A", "12월 31일이에요.", "《沙丘3》哪天上映？ A. 12月31日 · B. 2月6日 · C. 12月17日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "12월 17일까지 10억 위안 넘어요.", "截至12月17日贺岁档票房多少？ A. 超1亿元 · B. 超5亿元 · C. 超10亿元", size=17.5, gap=0)
f.ex("B1", "单选", "A", "1월 1일에 여섯 경기예요.", "1月1日CBA共几场？ A. 6场 · B. 2场 · C. 4场", size=17.5, gap=0)
f.ex("B1", "单选", "B", "12월 26일 08:00이에요.", "年度听歌报告什么时候上线？ A. 12月21日 · B. 12月26日8时 · C. 1月5日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "12월 21일이에요.", "“汉语盘点2026”哪天揭晓？ A. 12月1日 · B. 12月26日 · C. 12月21日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "광저우행 337%예요(퉁청).", "飞广州热度涨多少？ A. 337% · B. 325% · C. 超过225%", size=17.5, gap=0)
f.ex("B2", "单选", "C", "12%포인트예요.", "广州比哈尔滨高多少？ A. 12% · B. 21个百分点 · C. 12个百分点", size=17.5, gap=0)
f.head("C　完成句子　문장 완성하기", 24, OLIVE, 5)
f.ex("A2", "完成句子", "31", "12월 31일이에요.", "跨年夜在12月___日星期四。", instr="채우세요", size=17.5, gap=0)
f.ex("A2", "完成句子", "拼假", "연차를 공휴일에 붙이는 거예요.", "请四天年假连休九天，叫___。", instr="채우세요", size=17.5, gap=0)
f.ex("A2", "完成句子", "倒数", "카운트다운해요.", "零点以前，大家一起___。", instr="채우세요", size=17.5, gap=0)
f.ex("A2", "完成句子", "3", "사흘이에요.", "元旦放假___天。", instr="채우세요", size=17.5, gap=0)
f.ex("B1", "完成句子", "活久久", "《活久久》는 12월 31일이에요.", "12月31日上映的国产片叫《___》。", instr="채우세요", size=17.5, gap=0)
f.ex("B1", "完成句子", "登高", "1월 1일 등산이에요.", "1月1日，全国新年___。", instr="채우세요", size=17.5, gap=0)
f.ex("B2", "完成句子", "口径", "기준을 보세요.", "读数字，先看___。", instr="채우세요", size=17.5, gap=0)
f.ex("A2", "完成句子", "9", "아흐레예요.", "拼假能连休___天。", instr="채우세요", size=17.5, gap=0)
f.ex("B1", "完成句子", "词元", "토큰이에요.", "国内年度词是“___”。", instr="채우세요", size=17.5, gap=0)
f.ex("A2", "完成句子", "4", "1월 4일 출근해요.", "1月___日星期一返岗。", instr="채우세요", size=17.5, gap=0)
f.head("D　读一读，答一答　읽고 답하기", 24, OLIVE, 5)
f.para("小林住在成都。12月28日星期一，小林请了四天年假，开始连休九天。12月31日星期四跨年夜，小林和朋友看晚会，一起倒数。1月1日星期五元旦，小林去登高。1月2日星期六，小林在家听歌，看年度听歌报告。1月3日星期日，小林准备返程；1月4日星期一返岗。这一周，又忙又开心。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "청두예요.", "小林住在哪里？ A. 北京 · B. 成都 · C. 上海", size=17.5, gap=0)
f.ex("A2", "单选", "C", "공연을 보고 카운트다운해요.", "12月31日，小林做什么？ A. 去登高 · B. 返岗 · C. 看晚会、倒数", size=17.5, gap=0)
f.ex("B1", "单选", "A", "1월 1일에 등산해요.", "1月1日，小林做什么？ A. 去登高 · B. 看晚会 · C. 准备返程", size=17.5, gap=0)
f.ex("B1", "单选", "B", "집에서 음악을 들어요.", "1月2日，小林做什么？ A. 去登高 · B. 在家听歌 · C. 返岗", size=17.5, gap=0)
f.ex("B1", "完成句子", "成都", "청두예요.", "小林住在___。", instr="채우세요", size=17.5, gap=0)
f.ex("A2", "完成句子", "9", "아흐레예요.", "小林连休___天。", instr="채우세요", size=17.5, gap=0)
f.head("E　情景说话　상황 말하기", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "함께 카운트다운해요.", "— 跨年夜做什么？ — 一起___。(A. 倒数 · B. 返岗)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "사흘, 대체 근무일은 없어요.", "— 元旦放假几天？ — 3天，无___。(A. 调休 · B. 倒数)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "먼저 기준을 보세요.", "— 这条新闻可信吗？ — 先看___，再看数字。(A. 口径 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　글쓰기", 24, OLIVE, 5)
MODELO = ("我的2026年度字是“行”。今年，我学会了自己买票、自己订房，去了两座新城市。"
          "跨年夜，我和朋友看晚会，一起倒数；元旦第一天，我去登高，站在高处看城市。"
          "行，就是出发，也是做到。明年，我想再去一座城，听一场演唱会，先锁房，再抢票。"
          "新的一年，慢慢行，认真行。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"글쓰기 — 정답은 하나가 아니에요. {NCHARS}자 모범 글이 이어져요.")
f.ex("B1", "写作", "(开放题，范文如下)", f"열린 과제 — 위 F의 모범 글({NCHARS}자)",
     "写一写《我的2026年度字》：你的年度字是什么？为什么？写 120~180 字。", instr="글쓰기", size=17.5, gap=0)
f.para("모범 글: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）", "Photo: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　답 — 면별로, 모든 답에 해설과 함께", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "모든 해설은 한국어로　✓ = 쓰기 과제", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg}면 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "写作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, lh=1.16, gap=0, split=False)
af.end_report()
print("P8 keys flow ends col/y:", af.ci, round(af.y, 1))
p.foot(8)
p.save(f"{OUT}/p8-ceyan.svg")
print("P8 saved, exercises total:", len(REG))
from collections import Counter
print("levels:", Counter(e_["level"] for e_ in REG))
print("writing model chars:", NCHARS)
