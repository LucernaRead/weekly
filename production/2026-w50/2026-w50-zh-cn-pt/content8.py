# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Teste e respostas", "Lucerna", "第8版　本周大测验 + 全部答案　O grande teste e todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Verdadeiro ou falso", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "A Neve Grande é o 21.º termo solar.",
     "大雪是二十四节气里的第21个。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "O festival da colheita do gelo abre no rio Songhua.",
     "第7届采冰节在长江边启幕。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "A época da gripe vai de novembro a março.",
     "流感高发季是11月到明年3月。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "A proteção cruzada entre estirpes é fraca.",
     "得了H1N1，就不会再得H3N2了。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "O filme estreia a 5 dez.",
     "《西游记之真假美猴王》12月5日上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Liaoning recebe Guangdong a 6 dez.",
     "12月6日，辽宁对广东。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "O CET escrito é a 12 dez.; a 1 dez. imprime-se o cartão.",
     "四六级笔试在12月1日举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Uma previsão, não um facto medido.",
     "「降温4到8℃」是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　O grande quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "As Grandes Neves caem a 7 dez.",
     "大雪在12月几日？ A. 12月7日 · B. 12月1日 · C. 12月22日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "H1N1 é 65,0% das amostras positivas para a gripe.",
     "最新一周，H1N1占阳性样本的多少？ A. 9.7% · B. 65.0% · C. 25.3%", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Os 5–14 anos têm a taxa de positividade mais alta.",
     "哪个年龄组阳性率最高？ A. 60岁以上 · B. 0到4岁 · C. 5到14岁", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Seis Orelhas era irmão de Sun Wukong há quinhentos anos.",
     "六耳是谁？ A. 孙悟空的师父 · B. 孙悟空五百年前的兄弟 · C. 猪八戒的朋友", size=17.5, gap=0)
f.ex("B1", "单选", "C", "O prémio de literatura foi para a canadiana Anne Carson.",
     "今年诺贝尔文学奖给了谁？ A. 一位法国作家 · B. 一位日本作家 · C. 加拿大作家安妮·卡森", size=17.5, gap=0)
f.ex("B1", "单选", "A", "O Tianjin recebe o Liaoning a 10 dez.",
     "12月10日，辽宁对谁？ A. 天津 · B. 浙江 · C. 广东", size=17.5, gap=0)
f.ex("B1", "单选", "B", "O CET-4 é a 12 dez., 9:00–11:20.",
     "12月12日上午，考什么？ A. 六级 · B. 四级 · C. 考研", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Primeira ronda da pós-graduação: 19–20 dez.",
     "考研初试在哪两天？ A. 12月12日 · B. 12月1–2日 · C. 12月19–20日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "Uma média não é um fenómeno extremo.",
     "冬天平均偏高，寒潮又来了，怎么同时成立？ A. 平均数和极端事件是两回事 · B. 预报写错了 · C. 冬天没有寒潮", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Chongli tem 219 pistas, 178 km no total.",
     "崇礼有多少条雪道？ A. 178条 · B. 219条 · C. 100条", size=17.5, gap=0)
f.head("C　完成句子　Completar", 24, OLIVE, 5)
f.ex("A2", "完成句子", "21", "A Neve Grande é o 21.º termo solar.",
     "大雪是二十四节气里的第___个。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "65.0", "H1N1 é 65,0% das amostras positivas para a gripe.",
     "甲型H1N1占阳性样本的___%。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "六耳", "Seis Orelhas volta após quinhentos anos.",
     "五百年后，___学了一身本领回来。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "广东", "Liaoning recebe Guangdong a 6 dez.",
     "12月6日，辽宁对___。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "347", "3,47 milhões inscreveram-se.",
     "今年考研报名人数是___万人。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "距平", "jùpíng — o desvio em relação ao normal.",
     "气温比常年高多少、低多少，叫气温___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "5", "O filme estreia a 5 dez.",
     "《西游记之真假美猴王》12月___日上映。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "125", "O Mundo de Gelo e Neve cobre 1,25 milhões de m².",
     "冰雪大世界有___万平方米。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "12", "O CET escrito é a 12 dez.",
     "四六级笔试在___月12日举行。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "暖和", "Depois da Neve Grande, aquece, depois arrefece.",
     "大雪之后，天气先___，再降温。", instr="Completa", size=17.5, gap=0)
f.head("D　读一读，答一答　Ler e responder", 24, OLIVE, 5)
f.para("小林住在哈尔滨。12月7日星期一，是大雪节气，小林想吃涮羊肉。12月9日星期三，小林帮哥哥打印了考研准考证。12月10日星期四，小林看了诺贝尔奖颁奖的新闻。12月12日星期六上午，小林考了四级。12月12日晚上，小林去电影院看《偷偷藏不住》。12月13日星期日，小林在家休息，准备下一周。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "C", "Xiao Lin vive em Harbin.",
     "小林住在哪里？ A. 北京 · B. 上海 · C. 哈尔滨", size=17.5, gap=0)
f.ex("A2", "单选", "A", "A 9 dez. ele imprimiu o cartão de admissão do irmão.",
     "12月9日，小林做了什么？ A. 帮哥哥打印了考研准考证 · B. 看了电影 · C. 打了疫苗", size=17.5, gap=0)
f.ex("B1", "单选", "B", "A 10 dez. ele viu as notícias dos Prémios Nobel.",
     "12月10日，小林做了什么？ A. 看了电影 · B. 看了诺贝尔奖颁奖的新闻 · C. 看了比赛", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Na noite de 12 dez. ele foi ao cinema.",
     "12月12日晚上，小林去做什么？ A. 去滑雪 · B. 去考试 · C. 去电影院看电影", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Ordem: cartão, Nobel, CET-4, filme.",
     "这段话的顺序是什么？ A. 先看电影，再打印准考证 · B. 先打印准考证，再看颁奖新闻，再考四级、看电影 · C. 先看比赛，再打疫苗", size=17.5, gap=0)
f.ex("B1", "完成句子", "哈尔滨", "Xiao Lin vive em Harbin.",
     "小林住在___。", instr="Completa", size=17.5, gap=0)
f.head("E　情景说话　Em conversa", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Este inverno é, no conjunto, mais quente do que o normal.",
     "— 今年冬天冷不冷？ — 全国气温总体___，可是变化很大。(A. 偏高 · B. 偏低)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Primeiro a vacina, depois sair.",
     "— 流感季来了，怎么办？ — 先去___，再出门。(A. 打疫苗 · B. 看电影)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Primeiro os números, depois o que se diz.",
     "— 这条新闻说降温8℃，可信吗？ — 先看___，再看说法。(A. 数字 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Escrita", 24, OLIVE, 5)
MODELO = ("12月12日星期六，是很忙的一天。上午9点，我去考四级，听力、阅读、翻译，一道一道做下来。"
          "下午3点，我的同学去考六级，我在家里等他。晚上，我去电影院看《偷偷藏不住》，"
          "桑稚和段嘉许的故事，很好看。看完电影，我还买了一点东西，双十二到了，商店里人很多。"
          "这一天，又忙又开心。明年，我也要考六级。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Escrita — não há uma única resposta certa. Um modelo de {NCHARS} caracteres segue.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Tarefa aberta — modelo na secção F, acima ({NCHARS} caracteres).",
     "写一写《12月12日这一天》：考试、电影、买东西，这一天你做了什么？写 120~180 字。", instr="Escrita", size=17.5, gap=0)
f.para("Texto-modelo: " + MODELO, 18.5, lh=1.3, split=False)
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
p.text(MX, 1358, "答案　Respostas — por página, com uma nota em cada resposta", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Todas as notas em português　✓ = a tarefa de escrita", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
