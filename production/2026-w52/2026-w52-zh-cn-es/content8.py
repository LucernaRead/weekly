# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-es/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P8 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test y respuestas", "Lucerna", "第8版　本周大测验 + 全部答案　La prueba de esta semana y todas las claves")
f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Verdadero o falso", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Abre el 16 dic. a las 10:00.", "冰雪大世界12月16日10时开园。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "Dongzhi es el 22 dic. este año.", "今年冬至是12月22日星期二。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "La Navidad no es día festivo oficial en el continente.", "大陆圣诞节是法定假日。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Anunciado el 14 dic.: abre el 16 dic. a las 10:00.", "冰雪大世界开园确切日期已经公布了。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "219 pistas en Chongli.", "崇礼九大雪场一共219条雪道。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Tianjin recibe a Shenzhen el 23 dic.", "12月23日CBA天津主场对深圳。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Hecho a mano, no con un clic de IA.", "“手搓”是AI一键生成。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Los datos de práctica no son precios reales.", "练习预算就是真实价格。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　El gran cuestionario", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "16 dic., 10:00.", "冰雪大世界哪天开园？ A. 12月16日 · B. 12月6日 · C. 12月22日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "328 yuanes desde el 24 dic. (298 hasta el 23 dic.).", "12月24日起标准成人票多少钱？ A. 298元 · B. 328元 · C. 358元", size=17.5, gap=0)
f.ex("A2", "单选", "C", "22 dic.", "冬至是哪一天？ A. 12月21日 · B. 12月24日 · C. 12月22日", size=17.5, gap=0)
f.ex("A2", "单选", "A", "35 días.", "贺岁档共多少天？ A. 35天 · B. 7天 · C. 70天", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Más de 500 millones de yuanes al 10 dic.", "截至12月10日贺岁档票房多少？ A. 破1亿元 · B. 破3亿元 · C. 破5亿元", size=17.5, gap=0)
f.ex("B1", "单选", "A", "219 pistas.", "崇礼一共多少条雪道？ A. 219条 · B. 28条 · C. 100条", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Tianjin recibe a Shenzhen.", "12月23日CBA谁主场对谁？ A. 深圳对天津 · B. 天津对深圳 · C. 天津对北京", size=17.5, gap=0)
f.ex("B1", "单选", "C", "1 dic.", "十大流行语哪天发布？ A. 12月3日 · B. 12月14日 · C. 12月1日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "10.053 cientos de millones de yuanes, cifra del informe.", "2025年冰雪产业规模多少？ A. 10053亿元 · B. 328亿元 · C. 125亿元", size=17.5, gap=0)
f.ex("B2", "单选", "C", "984 yuanes.", "12月24日起，三个人标准票一共多少？ A. 328元 · B. 1074元 · C. 984元", size=17.5, gap=0)
f.head("C　完成句子　Completa", 24, OLIVE, 5)
f.ex("A2", "完成句子", "28", "La 28.ª edición.", "这是第___届冰雪大世界。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "125", "1,25 millones de metros cuadrados.", "园区有___万平方米。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "汤圆", "Tangyuan en el sur.", "南方冬至多吃___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "平安果", "Una manzana de la paz.", "平安夜送一个___。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "31", "31 dic.", "《沙丘3》12月___日定档。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "手搓", "Hecho a mano.", "亲手打磨，叫___。", instr="Completa", size=17.5, gap=0)
f.ex("B2", "完成句子", "30", "30 yuanes más.", "12月24日起，联票比标准票贵___元。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "81", "81 días.", "数九一共___天。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "李白", "Li Bai.", "《王者荣耀世界》S2角色___登场。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "3", "Tres días, 1-3 ene.", "元旦放假___天。", instr="Completa", size=17.5, gap=0)
f.head("D　读一读，答一答　Lee y responde", 24, OLIVE, 5)
f.para("小梅住在哈尔滨。12月22日星期二冬至，小梅和妈妈包饺子。12月24日星期四平安夜，小梅给朋友送一个平安果。12月25日星期五，小梅照常上学。12月26日星期六，小梅去滑雪，先上初级道。12月27日星期日，小梅在家看电影，准备跨年。这一周，又冷又暖。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Harbin.", "小梅住在哪里？ A. 北京 · B. 哈尔滨 · C. 上海", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Hace jiaozi con su madre.", "12月22日，小梅做什么？ A. 去滑雪 · B. 去上学 · C. 和妈妈包饺子", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Regala una manzana de la paz.", "12月24日，小梅做什么？ A. 送平安果 · B. 包饺子 · C. 看电影", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Va a esquiar, primero pista fácil.", "12月26日，小梅做什么？ A. 在家看电影 · B. 去滑雪 · C. 照常上学", size=17.5, gap=0)
f.ex("B1", "完成句子", "哈尔滨", "Harbin.", "小梅住在___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "22", "22 dic.", "小梅12月___日包饺子。", instr="Completa", size=17.5, gap=0)
f.head("E　情景说话　En conversación", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Jiaozi en Dongzhi.", "— 冬至吃什么？ — 北方吃___。(A. 饺子 · B. 汤圆)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "No es día festivo oficial.", "— 圣诞节放假吗？ — 大陆圣诞节不是___。(A. 法定假日 · B. 星期五)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Revisa primero las cifras.", "— 这条新闻可信吗？ — 先看___，再看说法。(A. 数字 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Escritura", 24, OLIVE, 5)
MODELO = ("我今年的大结果，是学会包饺子。冬至那天，我和妈妈一起包饺子：先擀皮，再放馅，一个一个包好。"
          "我包得不快，饺子也不太好看，可是自己亲手做的，吃起来特别香。这就是手搓的快乐。"
          "明年，我想再学煮汤圆。北饺子，南汤圆，我都想学会。学会做饭，也是学会过日子。今年的大结果不大，可是很真实，我很开心。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Escritura — no hay una única respuesta correcta. Sigue un modelo de {NCHARS} caracteres.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Tarea abierta — modelo en la sección F, arriba ({NCHARS} caracteres)",
     "写一写《我的一年大结果》：今年你学会了什么？手搓过什么？写 120~180 字。", instr="Escritura", size=17.5, gap=0)
f.para("Respuesta modelo: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）", "Foto: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　Claves — por página, con una nota para cada respuesta", 25, "sans", True, OLIVE)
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
