# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-en/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test & keys", "Lucerna", "第8版　本周大测验 + 全部答案　This week's test and every answer key")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　True or false", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Major Snow is the 21st solar term.",
     "大雪是二十四节气里的第21个。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "The ice-harvest festival opens on the Songhua River.",
     "第7届采冰节在长江边启幕。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "Flu season runs Nov to next Mar.",
     "流感高发季是11月到明年3月。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Cross-protection between strains is weak.",
     "得了H1N1，就不会再得H3N2了。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "The film opens on Dec 5.",
     "《西游记之真假美猴王》12月5日上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Liaoning host Guangdong on Dec 6.",
     "12月6日，辽宁对广东。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "The written CET is on Dec 12; Dec 1 is ticket printing.",
     "四六级笔试在12月1日举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "A forecast, not a measured fact.",
     "「降温4到8℃」是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　The big quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "Major Snow falls on Dec 7.",
     "大雪在12月几日？ A. 12月7日 · B. 12月1日 · C. 12月22日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "H1N1 is 65.0% of flu-positive samples.",
     "最新一周，H1N1占阳性样本的多少？ A. 9.7% · B. 65.0% · C. 25.3%", size=17.5, gap=0)
f.ex("A2", "单选", "C", "The 5–14 age group has the highest positive rate.",
     "哪个年龄组阳性率最高？ A. 60岁以上 · B. 0到4岁 · C. 5到14岁", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Six Ears was Sun Wukong's brother five hundred years ago.",
     "六耳是谁？ A. 孙悟空的师父 · B. 孙悟空五百年前的兄弟 · C. 猪八戒的朋友", size=17.5, gap=0)
f.ex("B1", "单选", "C", "The literature prize went to Anne Carson of Canada.",
     "今年诺贝尔文学奖给了谁？ A. 一位法国作家 · B. 一位日本作家 · C. 加拿大作家安妮·卡森", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Tianjin host Liaoning on Dec 10.",
     "12月10日，辽宁对谁？ A. 天津 · B. 浙江 · C. 广东", size=17.5, gap=0)
f.ex("B1", "单选", "B", "CET-4 is on Dec 12, 9:00–11:20.",
     "12月12日上午，考什么？ A. 六级 · B. 四级 · C. 考研", size=17.5, gap=0)
f.ex("B1", "单选", "C", "The first round of the postgraduate exam is Dec 19–20.",
     "考研初试在哪两天？ A. 12月12日 · B. 12月1–2日 · C. 12月19–20日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "An average and an extreme event are two different things.",
     "冬天平均偏高，寒潮又来了，怎么同时成立？ A. 平均数和极端事件是两回事 · B. 预报写错了 · C. 冬天没有寒潮", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Chongli has 219 runs, 178 km in total.",
     "崇礼有多少条雪道？ A. 178条 · B. 219条 · C. 100条", size=17.5, gap=0)
f.head("C　完成句子　Complete", 24, OLIVE, 5)
f.ex("A2", "完成句子", "21", "Major Snow is the 21st solar term.",
     "大雪是二十四节气里的第___个。", instr="Fill in", size=17.5, gap=0)
f.ex("A2", "完成句子", "65.0", "H1N1 is 65.0% of flu-positive samples.",
     "甲型H1N1占阳性样本的___%。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "六耳", "Six Ears returns after five hundred years.",
     "五百年后，___学了一身本领回来。", instr="Fill in", size=17.5, gap=0)
f.ex("A2", "完成句子", "广东", "Liaoning host Guangdong on Dec 6.",
     "12月6日，辽宁对___。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "347", "3.47 million signed up.",
     "今年考研报名人数是___万人。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "距平", "jùpíng — the departure from normal.",
     "气温比常年高多少、低多少，叫气温___。", instr="Fill in", size=17.5, gap=0)
f.ex("A2", "完成句子", "5", "The film opens on Dec 5.",
     "《西游记之真假美猴王》12月___日上映。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "125", "The Ice and Snow World covers 1.25 million m².",
     "冰雪大世界有___万平方米。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "12", "The written CET is on Dec 12.",
     "四六级笔试在___月12日举行。", instr="Fill in", size=17.5, gap=0)
f.ex("A2", "完成句子", "暖和", "After Major Snow, the weather warms first, then cools.",
     "大雪之后，天气先___，再降温。", instr="Fill in", size=17.5, gap=0)
f.head("D　读一读，答一答　Read & answer", 24, OLIVE, 5)
f.para("小林住在哈尔滨。12月7日星期一，是大雪节气，小林想吃涮羊肉。12月9日星期三，小林帮哥哥打印了考研准考证。12月10日星期四，小林看了诺贝尔奖颁奖的新闻。12月12日星期六上午，小林考了四级。12月12日晚上，小林去电影院看《偷偷藏不住》。12月13日星期日，小林在家休息，准备下一周。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "C", "Xiao Lin lives in Harbin.",
     "小林住在哪里？ A. 北京 · B. 上海 · C. 哈尔滨", size=17.5, gap=0)
f.ex("A2", "单选", "A", "On Dec 9 he printed his brother's admission ticket.",
     "12月9日，小林做了什么？ A. 帮哥哥打印了考研准考证 · B. 看了电影 · C. 打了疫苗", size=17.5, gap=0)
f.ex("B1", "单选", "B", "On Dec 10 he watched the Nobel Prize news.",
     "12月10日，小林做了什么？ A. 看了电影 · B. 看了诺贝尔奖颁奖的新闻 · C. 看了比赛", size=17.5, gap=0)
f.ex("B1", "单选", "C", "On the evening of Dec 12 he went to the cinema.",
     "12月12日晚上，小林去做什么？ A. 去滑雪 · B. 去考试 · C. 去电影院看电影", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Order: ticket, then Nobel news, then CET-4, then film.",
     "这段话的顺序是什么？ A. 先看电影，再打印准考证 · B. 先打印准考证，再看颁奖新闻，再考四级、看电影 · C. 先看比赛，再打疫苗", size=17.5, gap=0)
f.ex("B1", "完成句子", "哈尔滨", "Xiao Lin lives in Harbin.",
     "小林住在___。", instr="Fill in", size=17.5, gap=0)
f.head("E　情景说话　In conversation", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "This winter is warmer than normal overall.",
     "— 今年冬天冷不冷？ — 全国气温总体___，可是变化很大。(A. 偏高 · B. 偏低)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Get the vaccine first, then go out.",
     "— 流感季来了，怎么办？ — 先去___，再出门。(A. 打疫苗 · B. 看电影)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Check the numbers first, then what people say.",
     "— 这条新闻说降温8℃，可信吗？ — 先看___，再看说法。(A. 数字 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Writing", 24, OLIVE, 5)
MODELO = ("12月12日星期六，是很忙的一天。上午9点，我去考四级，听力、阅读、翻译，一道一道做下来。"
          "下午3点，我的同学去考六级，我在家里等他。晚上，我去电影院看《偷偷藏不住》，"
          "桑稚和段嘉许的故事，很好看。看完电影，我还买了一点东西，双十二到了，商店里人很多。"
          "这一天，又忙又开心。明年，我也要考六级。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Writing — there is no single right answer. A {NCHARS}-character model follows.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Open task — model in section F above ({NCHARS} characters)",
     "写一写《12月12日这一天》：考试、电影、买东西，这一天你做了什么？写 120~180 字。", instr="Writing", size=17.5, gap=0)
f.para("Model answer: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
# ---- P8 image (writing) in the free space at the bottom of col 3 ----
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）",
              "Photo: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))

# ================= keys =================
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　Answer keys — by page, with a note on every answer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "All notes in English　✓ = the writing task", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Page {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
