# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-es/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test y respuestas", "Lucerna", "第8版　本周大测验 + 全部答案　El gran test y todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Verdadero o falso", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Se estrena el 16 de diciembre en China continental.",
     "《复联5》12月16日在内地上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "La preventa superó los ¥100 millones.",
     "《复联5》预售票房突破1亿元。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "El 5 de enero es la ceremonia del festival.",
     "冰雪大世界1月5日开园。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Todo un sistema, no un plato.",
     "中餐申遗报的是一道菜。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "El Centro de Deslizamiento de Yanqing.",
     "雪橇世界杯在延庆举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "El 19–20 de diciembre.",
     "考研初试在12月19日到20日举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "347万, 40.000 más que en 2026.",
     "2027年考研报名人数比2026年少。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Los solicitantes no son los admitidos.",
     "报名人数就是录取人数。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　El gran quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "El 16 de diciembre.",
     "《复联5》内地哪天上映？ A. 12月16日 · B. 12月14日 · C. 12月20日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "¥100 millones.",
     "截至12月5日21:06，预售票房突破多少？ A. 44亿元 · B. 1亿元 · C. 1千万元", size=17.5, gap=0)
f.ex("A2", "单选", "C", "¥328.",
     "冰雪大世界标准票多少钱一张？ A. 240元 · B. 298元 · C. 328元", size=17.5, gap=0)
f.ex("A2", "单选", "A", "El 1 de diciembre.",
     "中餐在哪一天列入代表作名录？ A. 12月1日 · B. 12月7日 · C. 12月20日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "46.",
     "中国非遗项目总数是多少？ A. 41个 · B. 82个 · C. 46个", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Tercera parada.",
     "雪橇世界杯是这个赛季的第几站？ A. 第三站 · B. 第一站 · C. 第二站", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Beijing recibe a Liaoning.",
     "12月20日，北京对谁？ A. 福建 · B. 辽宁 · C. 天津", size=17.5, gap=0)
f.ex("B1", "单选", "C", "El 19 de diciembre.",
     "考研初试第一天是几月几日？ A. 12月14日 · B. 12月16日 · C. 12月19日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "3,47 millones.",
     "2027年考研报名人数是多少？ A. 347万 · B. 343万 · C. 474万", size=17.5, gap=0)
f.ex("B2", "单选", "C", "Cinco de diez.",
     "十个流行语里，有几个和AI直接相关？ A. 两个 · B. 三个 · C. 五个", size=17.5, gap=0)
f.head("C　完成句子　Completar", 24, OLIVE, 5)
f.ex("A2", "完成句子", "两", "Dos días antes.",
     "《复联5》比北美早___天上映。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "3", "Más de ¥300 millones.",
     "贺岁档总票房已经超过___亿元。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "40", "400.000 m³.",
     "冰雪大世界用冰用雪___万立方米。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "海口", "En Haikou.",
     "星光大赏在___举行。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "14", "Del 14 al 20 de diciembre.",
     "雪橇世界杯12月___日到20日举行。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "347", "3,47 millones.",
     "全国考研报名人数是___万人。", instr="Completa", size=17.5, gap=0)
f.ex("B2", "完成句子", "474", "4,74 millones.",
     "2023年考研报名人数___万，是近年峰值。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "词元", "Token encabeza la lista.",
     "十大流行语的第一名是___。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "82", "82 subelementos.",
     "中餐申遗涵盖了___个子项。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "12", "Previsto para mediados de diciembre.",
     "冰雪大世界预计___月中旬开园。", instr="Completa", size=17.5, gap=0)
f.head("D　读一读，答一答　Leer, responder", 24, OLIVE, 5)
f.para("小林住在哈尔滨。12月14日星期一，小林看了雪橇世界杯的新闻。12月16日星期三，小林去电影院看《复仇者联盟5》。12月18日星期五，小林的妈妈换了新手机。12月19日星期六，小林的哥哥去考考研。12月20日星期日，小林在家里看星光大赏。这一周，又忙又开心。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Harbin.",
     "小林住在哪里？ A. 北京 · B. 哈尔滨 · C. 上海", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Cine el 16 de diciembre.",
     "12月16日，小林去做什么？ A. 去考试 · B. 去滑雪 · C. 去电影院看电影", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Su hermano se presenta al examen.",
     "12月19日，谁去考试？ A. 小林的哥哥 · B. 小林 · C. 小林的妈妈", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Ve los Premios Estrella en casa.",
     "12月20日，小林在家里做什么？ A. 去看冰雪大世界 · B. 看星光大赏 · C. 去考试", size=17.5, gap=0)
f.ex("B1", "完成句子", "哈尔滨", "Harbin.",
     "小林住在___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "16", "El 16 de diciembre.",
     "小林12月___日去看《复联5》。", instr="Completa", size=17.5, gap=0)
f.head("E　情景说话　En conversación", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Vengadores 5 se estrena el 16 de diciembre.",
     "— 12月16日看什么电影？ — 去看《___》。(A. 复联5 · B. 沙丘3)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Previsto para mediados de diciembre.",
     "— 冰雪大世界开园了吗？ — 还没，只说预计___月中旬开园。(A. 12 · B. 1)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Mira primero los números.",
     "— 这条新闻说考研人数涨了，可信吗？ — 先看___，再看说法。(A. 数字 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Escritura", 24, OLIVE, 5)
MODELO = ("我想去哈尔滨看冰雪。12月，哈尔滨冰雪大世界就要开园了，园区125万平方米，是历届最大的一次。"
          "我想去看冰做的房子，晚上亮起灯来，一定很好看。我还想去坐400米长的冰滑梯，从高处滑下来，一定很刺激。"
          "去之前，我要先看开园公告，再买12月24日以后的票。哈尔滨，我来了！")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Escritura — no hay una única respuesta correcta. Sigue un modelo de {NCHARS} caracteres.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Tarea abierta — modelo en la sección F, arriba ({NCHARS} caracteres)",
     "写一写《我想去哈尔滨看冰雪》：冰雪大世界、冰雕、滑梯，你想去哈尔滨看什么？写 120~180 字。", instr="Escritura", size=17.5, gap=0)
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
