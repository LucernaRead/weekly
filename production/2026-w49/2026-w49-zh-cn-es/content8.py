# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test y respuestas", "Lucerna", "第8版　本周大测验 + 全部答案　El gran test y todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Verdadero o falso", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "El invierno es más cálido de lo normal en conjunto.",
     "今年冬天，全国气温总体偏高。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "Las olas de frío son un poco más frecuentes, no menos.",
     "寒潮频次比往年少很多。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "La temporada de gripe va de noviembre a marzo.",
     "流感高发季是11月到明年3月。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Un apretón de manos no transmite el sida.",
     "艾滋病通过握手传播。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "La película se estrena el 5 dic.",
     "《西游记之真假美猴王》12月5日上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Liaoning recibe a Guangdong el 6 dic.",
     "12月6日，辽宁对广东。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "CET escrito el 12 dic.; credencial el 1 dic.",
     "四六级笔试在12月1日举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Un pronóstico, no un hecho medido.",
     "「降温4到6℃」是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　El gran quiz", 24, OLIVE, 5)
f.ex("B1", "单选", "A", "El aire frío trae una bajada de 4–6℃.",
     "11月26到28日，降温多少？ A. 4到6℃ · B. 1到2℃ · C. 20到30℃", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Nieve: sobre todo NE, N de China y mesetas del O.",
     "雪主要下在哪里？ A. 华南沿海 · B. 全国各地一样多 · C. 东北、华北北部和西部高原", size=17.5, gap=0)
f.ex("B1", "单选", "B", "La H3N2 es el 67,2 % de los positivos de gripe A.",
     "甲流里，H3N2占多少？ A. 32.8% · B. 67.2% · C. 50%", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Seis Orejas: hermano de Sun Wukong hace 500 años.",
     "六耳是谁？ A. 孙悟空五百年前的兄弟 · B. 孙悟空的师父 · C. 猪八戒的朋友", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Guangdong juega contra Shenzhen el 4 dic.",
     "12月4日，广东对谁？ A. 辽宁 · B. 北京 · C. 深圳", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Las credenciales se imprimen desde el 1 dic., 9:00.",
     "准考证哪天开始打印？ A. 12月12日 · B. 12月1日 · C. 11月21日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "3,47 millones se inscribieron al posgrado.",
     "今年考研报名人数是多少？ A. 200万人 · B. 500万人 · C. 347万人", size=17.5, gap=0)
f.ex("B2", "单选", "B", "略 significa «ligeramente» — un poco más.",
     "「寒潮频次略偏多」里的「略」是什么意思？ A. 很多 · B. 一点点，不多 · C. 没有", size=17.5, gap=0)
f.ex("B2", "单选", "A", "El N de China y el NE están por debajo de lo normal, 3–6 dic.",
     "华北北部、东北12月3到6日气温怎么样？ A. 偏低1到3℃ · B. 偏高4到6℃ · C. 和常年一样", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Chongli tiene 219 pistas, 178 km en total.",
     "崇礼有多少条雪道？ A. 178条 · B. 100条 · C. 219条", size=17.5, gap=0)
f.head("C　完成句子　Completar", 24, OLIVE, 5)
f.ex("A2", "完成句子", "偏高", "El invierno es más cálido de lo normal en conjunto.",
     "今年冬天，全国气温总体___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "67.2", "La H3N2 es el 67,2 % de los positivos de gripe A.",
     "甲型H3N2占甲流阳性样本的___%。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "六耳", "Seis Orejas vuelve después de quinientos años.",
     "五百年后，___学了一身本领回来。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "广东", "Liaoning recibe a Guangdong el 6 dic.",
     "12月6日，辽宁对___。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "347", "3,47 millones se inscribieron.",
     "今年考研报名人数是___万人。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "距平", "jùpíng — la desviación respecto a lo normal.",
     "气温比常年高多少、低多少，叫气温___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "5", "La película se estrena el 5 dic.",
     "《西游记之真假美猴王》12月___日上映。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "2000", "Más de 200.000 millones de m³ de gas asegurados.",
     "今年供暖季，全国落实天然气资源超___亿立方米。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "12", "El CET escrito es el 12 dic.",
     "四六级笔试在___月12日举行。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "冷", "Después de las Nieves Mayores, hace más frío.",
     "大雪之后，天气会更___。", instr="Completa", size=17.5, gap=0)
f.head("D　读一读，答一答　Leer, responder", 24, OLIVE, 5)
f.para("小林住在北京。12月1日星期二上午9点，小林打印了四六级准考证。12月2日星期三，小林去打了流感疫苗。12月5日星期六，小林去电影院看《西游记之真假美猴王》。12月6日星期日晚上，小林在家看辽宁对广东的比赛。12月7日星期一，是大雪节气，小林想吃涮羊肉。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "C", "Xiao Lin vive en Beijing.",
     "小林住在哪里？ A. 广州 · B. 上海 · C. 北京", size=17.5, gap=0)
f.ex("A2", "单选", "A", "El 1 dic. imprimió su credencial.",
     "12月1日，小林做了什么？ A. 打印了准考证 · B. 看了电影 · C. 打了疫苗", size=17.5, gap=0)
f.ex("B1", "单选", "B", "El 2 dic. se vacunó contra la gripe.",
     "12月2日，小林做了什么？ A. 看了电影 · B. 打了流感疫苗 · C. 看了比赛", size=17.5, gap=0)
f.ex("B1", "单选", "A", "El 5 dic. fue al cine.",
     "12月5日，小林去做什么？ A. 去电影院看电影 · B. 去滑雪 · C. 去考试", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Orden: credencial, vacuna, película.",
     "这段话的顺序是什么？ A. 先看电影，再打印准考证 · B. 先打印准考证，再打疫苗，再看电影 · C. 先看比赛，再打疫苗", size=17.5, gap=0)
f.ex("B1", "完成句子", "北京", "Xiao Lin vive en Beijing.",
     "小林住在___。", instr="Completa", size=17.5, gap=0)
f.head("E　情景说话　En conversación", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Este invierno es más cálido de lo normal en conjunto.",
     "— 今年冬天冷不冷？ — 全国气温总体偏高，可是变化很大。(A. 总体偏高 · B. 总体偏低)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Primero la vacuna, luego a la calle.",
     "— 流感季来了，怎么办？ — 先去___，再出门。(A. 打疫苗 · B. 看电影)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Un pronóstico, todavía no es un hecho.",
     "— 这条新闻说降温6℃，可信吗？ — 先看___，再看广告。(A. 预报 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Escritura", 24, OLIVE, 5)
MODELO = ("这一周是12月的第一周。星期二上午9点，我打印了四六级准考证，名字、照片、考场都对。"
          "星期三，我去打了流感疫苗，一点也不疼。星期六，我去电影院看《西游记之真假美猴王》，"
          "六耳和悟空打得真好看。星期日晚上，我在家看辽宁对广东的比赛。星期一是大雪节气，"
          "我想吃涮羊肉。这一周，又忙又开心。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Escritura — no hay una única respuesta correcta. Un modelo de {NCHARS} caracteres sigue.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Tarea abierta — modelo en la sección F ({NCHARS} caracteres).",
     "写一写《12月的第一周》：准考证、电影、比赛，这一周你做了什么？写 120~180 字。", instr="Escritura", size=17.5, gap=0)
f.para("Respuesta modelo: " + MODELO, 18.5, lh=1.3, split=False)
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
p.text(MX, 1358, "答案　Respuestas — por página, con una nota en cada respuesta", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Todas las notas en español　✓ = la tarea de escritura", 19.5, "sans", False, GREY, anchor="end")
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
