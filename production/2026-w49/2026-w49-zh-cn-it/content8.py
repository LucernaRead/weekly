# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-it/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test e risposte", "Lucerna", "第8版　本周大测验 + 全部答案　Il grande test e tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Vero o falso", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "L'inverno è nel complesso più caldo della norma.",
     "今年冬天，全国气温总体偏高。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "Le ondate di freddo sono un po' più frequenti, non meno.",
     "寒潮频次比往年少很多。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "La stagione influenzale va da novembre a marzo.",
     "流感高发季是11月到明年3月。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Una stretta di mano non trasmette l'Aids.",
     "艾滋病通过握手传播。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Il film esce il 5 dic.",
     "《西游记之真假美猴王》12月5日上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Liaoning ospita Guangdong il 6 dic.",
     "12月6日，辽宁对广东。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Il CET scritto è il 12 dic.; il 1° dic. si stampa il tesserino.",
     "四六级笔试在12月1日举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Una previsione, non un dato misurato.",
     "「降温4到6℃」是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　Il grande quiz", 24, OLIVE, 5)
f.ex("B1", "单选", "A", "L'aria fredda porta un calo di 4–6℃.",
     "11月26到28日，降温多少？ A. 4到6℃ · B. 1到2℃ · C. 20到30℃", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Neve: soprattutto NE, N della Cina, altopiani dell'Ovest.",
     "雪主要下在哪里？ A. 华南沿海 · B. 全国各地一样多 · C. 东北、华北北部和西部高原", size=17.5, gap=0)
f.ex("B1", "单选", "B", "L'H3N2 è il 67,2% dei positivi all'influenza A.",
     "甲流里，H3N2占多少？ A. 32.8% · B. 67.2% · C. 50%", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Sei Orecchie: fratello di Sun Wukong 500 anni fa.",
     "六耳是谁？ A. 孙悟空五百年前的兄弟 · B. 孙悟空的师父 · C. 猪八戒的朋友", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Guangdong gioca contro Shenzhen il 4 dic.",
     "12月4日，广东对谁？ A. 辽宁 · B. 北京 · C. 深圳", size=17.5, gap=0)
f.ex("B1", "单选", "B", "I tesserini si stampano dal 1° dic., ore 9:00.",
     "准考证哪天开始打印？ A. 12月12日 · B. 12月1日 · C. 11月21日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "3,47 milioni di iscritti all'esame di magistrale.",
     "今年考研报名人数是多少？ A. 200万人 · B. 500万人 · C. 347万人", size=17.5, gap=0)
f.ex("B2", "单选", "B", "略 significa «leggermente» — un po' di più.",
     "「寒潮频次略偏多」里的「略」是什么意思？ A. 很多 · B. 一点点，不多 · C. 没有", size=17.5, gap=0)
f.ex("B2", "单选", "A", "Il N della Cina e il NE sono sotto la norma, 3–6 dic.",
     "华北北部、东北12月3到6日气温怎么样？ A. 偏低1到3℃ · B. 偏高4到6℃ · C. 和常年一样", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Chongli ha 219 piste, 178 km in tutto.",
     "崇礼有多少条雪道？ A. 178条 · B. 100条 · C. 219条", size=17.5, gap=0)
f.head("C　完成句子　Completare", 24, OLIVE, 5)
f.ex("A2", "完成句子", "偏高", "L'inverno è nel complesso più caldo della norma.",
     "今年冬天，全国气温总体___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "67.2", "L'H3N2 è il 67,2% dei positivi all'influenza A.",
     "甲型H3N2占甲流阳性样本的___%。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "六耳", "Sei Orecchie torna dopo cinquecento anni.",
     "五百年后，___学了一身本领回来。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "广东", "Liaoning ospita Guangdong il 6 dic.",
     "12月6日，辽宁对___。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "347", "3,47 milioni di persone si sono iscritte.",
     "今年考研报名人数是___万人。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "距平", "jùpíng — lo scarto dalla norma.",
     "气温比常年高多少、低多少，叫气温___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "5", "Il film esce il 5 dic.",
     "《西游记之真假美猴王》12月___日上映。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "2000", "Oltre 200 miliardi di metri cubi di gas assicurati.",
     "今年供暖季，全国落实天然气资源超___亿立方米。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "12", "Il CET scritto è il 12 dic.",
     "四六级笔试在___月12日举行。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "冷", "Dopo le Grandi Nevi fa più freddo.",
     "大雪之后，天气会更___。", instr="Completa", size=17.5, gap=0)
f.head("D　读一读，答一答　Leggi, rispondi", 24, OLIVE, 5)
f.para("小林住在北京。12月1日星期二上午9点，小林打印了四六级准考证。12月2日星期三，小林去打了流感疫苗。12月5日星期六，小林去电影院看《西游记之真假美猴王》。12月6日星期日晚上，小林在家看辽宁对广东的比赛。12月7日星期一，是大雪节气，小林想吃涮羊肉。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "C", "Xiao Lin vive a Beijing.",
     "小林住在哪里？ A. 广州 · B. 上海 · C. 北京", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Il 1° dic. ha stampato il suo tesserino.",
     "12月1日，小林做了什么？ A. 打印了准考证 · B. 看了电影 · C. 打了疫苗", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Il 2 dic. si è vaccinato contro l'influenza.",
     "12月2日，小林做了什么？ A. 看了电影 · B. 打了流感疫苗 · C. 看了比赛", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Il 5 dic. è andato al cinema.",
     "12月5日，小林去做什么？ A. 去电影院看电影 · B. 去滑雪 · C. 去考试", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Ordine: tesserino, poi vaccino, poi film.",
     "这段话的顺序是什么？ A. 先看电影，再打印准考证 · B. 先打印准考证，再打疫苗，再看电影 · C. 先看比赛，再打疫苗", size=17.5, gap=0)
f.ex("B1", "完成句子", "北京", "Xiao Lin vive a Beijing.",
     "小林住在___。", instr="Completa", size=17.5, gap=0)
f.head("E　情景说话　In conversazione", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Quest'inverno è nel complesso più caldo della norma.",
     "— 今年冬天冷不冷？ — 全国气温总体偏高，可是变化很大。(A. 总体偏高 · B. 总体偏低)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Prima il vaccino, poi si esce.",
     "— 流感季来了，怎么办？ — 先去___，再出门。(A. 打疫苗 · B. 看电影)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Una previsione è prevista, non ancora un fatto.",
     "— 这条新闻说降温6℃，可信吗？ — 先看___，再看广告。(A. 预报 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Scrittura", 24, OLIVE, 5)
MODELO = ("这一周是12月的第一周。星期二上午9点，我打印了四六级准考证，名字、照片、考场都对。"
          "星期三，我去打了流感疫苗，一点也不疼。星期六，我去电影院看《西游记之真假美猴王》，"
          "六耳和悟空打得真好看。星期日晚上，我在家看辽宁对广东的比赛。星期一是大雪节气，"
          "我想吃涮羊肉。这一周，又忙又开心。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Scrittura — non c'è un'unica risposta giusta. Un modello di {NCHARS} caratteri segue.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Compito aperto — modello sezione F ({NCHARS} caratteri).",
     "写一写《12月的第一周》：准考证、电影、比赛，这一周你做了什么？写 120~180 字。", instr="Scrittura", size=17.5, gap=0)
f.para("Risposta modello: " + MODELO, 18.5, lh=1.3, split=False)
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
p.text(MX, 1358, "答案　Risposte — per pagina, con una nota per ogni risposta", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Tutte le note in italiano　✓ = l'esercizio di scrittura", 19.5, "sans", False, GREY, anchor="end")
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
