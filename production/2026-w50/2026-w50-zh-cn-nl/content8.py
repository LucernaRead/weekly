# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test & antwoorden", "Lucerna", "第8版　本周大测验 + 全部答案　De grote test en alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Waar of niet waar", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Grote Sneeuw is de 21e zonneterm.",
     "大雪是二十四节气里的第21个。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "Het ijsoogstfestival opent aan de Songhua-rivier.",
     "第7届采冰节在长江边启幕。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "Het griepseizoen loopt van november tot maart.",
     "流感高发季是11月到明年3月。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Kruisbescherming tussen stammen is zwak.",
     "得了H1N1，就不会再得H3N2了。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "De film gaat op 5 dec. in première.",
     "《西游记之真假美猴王》12月5日上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Liaoning ontvangt Guangdong op 6 dec.",
     "12月6日，辽宁对广东。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Schriftelijke CET op 12 dec.; kaart printen op 1 dec.",
     "四六级笔试在12月1日举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Een voorspelling, geen gemeten feit.",
     "「降温4到8℃」是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　De grote quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "Grote Sneeuw valt op 7 dec.",
     "大雪在12月几日？ A. 12月7日 · B. 12月1日 · C. 12月22日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "H1N1 is 65,0% van de positieve griepmonsters.",
     "最新一周，H1N1占阳性样本的多少？ A. 9.7% · B. 65.0% · C. 25.3%", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Groep 5–14 jaar heeft het hoogste positiviteitspercentage.",
     "哪个年龄组阳性率最高？ A. 60岁以上 · B. 0到4岁 · C. 5到14岁", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Zes Oren: broer van Sun Wukong, 500 jaar geleden.",
     "六耳是谁？ A. 孙悟空的师父 · B. 孙悟空五百年前的兄弟 · C. 猪八戒的朋友", size=17.5, gap=0)
f.ex("B1", "单选", "C", "De literatuurprijs ging naar Anne Carson uit Canada.",
     "今年诺贝尔文学奖给了谁？ A. 一位法国作家 · B. 一位日本作家 · C. 加拿大作家安妮·卡森", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Tianjin ontvangt Liaoning op 10 dec.",
     "12月10日，辽宁对谁？ A. 天津 · B. 浙江 · C. 广东", size=17.5, gap=0)
f.ex("B1", "单选", "B", "De CET-4 is op 12 dec., 9:00–11:20.",
     "12月12日上午，考什么？ A. 六级 · B. 四级 · C. 考研", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Eerste ronde mastertoelating: 19–20 dec.",
     "考研初试在哪两天？ A. 12月12日 · B. 12月1–2日 · C. 12月19–20日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "Gemiddelde en extreem: twee verschillende dingen.",
     "冬天平均偏高，寒潮又来了，怎么同时成立？ A. 平均数和极端事件是两回事 · B. 预报写错了 · C. 冬天没有寒潮", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Chongli heeft 219 pistes, in totaal 178 km.",
     "崇礼有多少条雪道？ A. 178条 · B. 219条 · C. 100条", size=17.5, gap=0)
f.head("C　完成句子　Aanvullen", 24, OLIVE, 5)
f.ex("A2", "完成句子", "21", "Grote Sneeuw is de 21e zonneterm.",
     "大雪是二十四节气里的第___个。", instr="Vul in", size=17.5, gap=0)
f.ex("A2", "完成句子", "65.0", "H1N1 is 65,0% van de positieve griepmonsters.",
     "甲型H1N1占阳性样本的___%。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "六耳", "Zes Oren keert terug na vijfhonderd jaar.",
     "五百年后，___学了一身本领回来。", instr="Vul in", size=17.5, gap=0)
f.ex("A2", "完成句子", "广东", "Liaoning ontvangt Guangdong op 6 dec.",
     "12月6日，辽宁对___。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "347", "3,47 miljoen mensen schreven zich in.",
     "今年考研报名人数是___万人。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "距平", "jùpíng — de afwijking van normaal.",
     "气温比常年高多少、低多少，叫气温___。", instr="Vul in", size=17.5, gap=0)
f.ex("A2", "完成句子", "5", "De film gaat op 5 dec. in première.",
     "《西游记之真假美猴王》12月___日上映。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "125", "De IJs- en Sneeuwwereld beslaat 1,25 miljoen m².",
     "冰雪大世界有___万平方米。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "12", "De schriftelijke CET is op 12 dec.",
     "四六级笔试在___月12日举行。", instr="Vul in", size=17.5, gap=0)
f.ex("A2", "完成句子", "暖和", "Na Grote Sneeuw wordt het eerst warmer, dan kouder.",
     "大雪之后，天气先___，再降温。", instr="Vul in", size=17.5, gap=0)
f.head("D　读一读，答一答　Lees, antwoord", 24, OLIVE, 5)
f.para("小林住在哈尔滨。12月7日星期一，是大雪节气，小林想吃涮羊肉。12月9日星期三，小林帮哥哥打印了考研准考证。12月10日星期四，小林看了诺贝尔奖颁奖的新闻。12月12日星期六上午，小林考了四级。12月12日晚上，小林去电影院看《偷偷藏不住》。12月13日星期日，小林在家休息，准备下一周。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "C", "Xiao Lin woont in Harbin.",
     "小林住在哪里？ A. 北京 · B. 上海 · C. 哈尔滨", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Op 9 dec. printte hij de toelatingskaart van zijn broer.",
     "12月9日，小林做了什么？ A. 帮哥哥打印了考研准考证 · B. 看了电影 · C. 打了疫苗", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Op 10 dec. keek hij naar het Nobelprijsnieuws.",
     "12月10日，小林做了什么？ A. 看了电影 · B. 看了诺贝尔奖颁奖的新闻 · C. 看了比赛", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Op de avond van 12 dec. ging hij naar de bioscoop.",
     "12月12日晚上，小林去做什么？ A. 去滑雪 · B. 去考试 · C. 去电影院看电影", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Volgorde: kaart, dan Nobelnieuws, dan CET-4, dan film.",
     "这段话的顺序是什么？ A. 先看电影，再打印准考证 · B. 先打印准考证，再看颁奖新闻，再考四级、看电影 · C. 先看比赛，再打疫苗", size=17.5, gap=0)
f.ex("B1", "完成句子", "哈尔滨", "Xiao Lin woont in Harbin.",
     "小林住在___。", instr="Vul in", size=17.5, gap=0)
f.head("E　情景说话　In gesprek", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Deze winter is over het geheel warmer dan normaal.",
     "— 今年冬天冷不冷？ — 全国气温总体___，可是变化很大。(A. 偏高 · B. 偏低)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Eerst de prik, dan naar buiten.",
     "— 流感季来了，怎么办？ — 先去___，再出门。(A. 打疫苗 · B. 看电影)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Kijk eerst naar de cijfers, dan naar wat men zegt.",
     "— 这条新闻说降温8℃，可信吗？ — 先看___，再看说法。(A. 数字 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Schrijven", 24, OLIVE, 5)
MODELO = ("12月12日星期六，是很忙的一天。上午9点，我去考四级，听力、阅读、翻译，一道一道做下来。"
          "下午3点，我的同学去考六级，我在家里等他。晚上，我去电影院看《偷偷藏不住》，"
          "桑稚和段嘉许的故事，很好看。看完电影，我还买了一点东西，双十二到了，商店里人很多。"
          "这一天，又忙又开心。明年，我也要考六级。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Schrijven — er is geen enkel juist antwoord. Een model van {NCHARS} tekens volgt.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Open opdracht — model in sectie F hierboven ({NCHARS} tekens).",
     "写一写《12月12日这一天》：考试、电影、买东西，这一天你做了什么？写 120~180 字。", instr="Schrijven", size=17.5, gap=0)
f.para("Voorbeeldtekst: " + MODELO, 18.5, lh=1.3, split=False)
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
p.text(MX, 1358, "答案　Antwoorden — per pagina, met een toelichting bij elk antwoord", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Alle toelichtingen in het Nederlands　✓ = de schrijfopdracht", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
