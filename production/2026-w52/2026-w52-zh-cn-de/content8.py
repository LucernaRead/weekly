# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-de/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P8 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test und Lösungen", "Lucerna", "第8版　本周大测验 + 全部答案　Test dieser Woche und alle Lösungen")
f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Richtig oder falsch", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Eröffnung am 16. Dezember um 10 Uhr.", "冰雪大世界12月16日10时开园。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "Dongzhi ist dieses Jahr am 22. Dezember.", "今年冬至是12月22日星期二。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "Weihnachten ist auf dem Festland kein gesetzlicher Feiertag.", "大陆圣诞节是法定假日。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Bekannt gegeben am 14. Dezember: Eröffnung am 16. Dezember um 10 Uhr.", "冰雪大世界开园确切日期已经公布了。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "219 Pisten in Chongli.", "崇礼九大雪场一共219条雪道。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Tianjin empfängt Shenzhen am 23. Dezember.", "12月23日CBA天津主场对深圳。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Von Hand gemacht, nicht per KI-Klick.", "“手搓”是AI一键生成。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Übungsdaten sind keine echten Preise.", "练习预算就是真实价格。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　Das große Quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "16. Dezember, 10 Uhr.", "冰雪大世界哪天开园？ A. 12月16日 · B. 12月6日 · C. 12月22日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "328 Yuan ab dem 24. Dezember (298 bis einschließlich 23. Dezember).", "12月24日起标准成人票多少钱？ A. 298元 · B. 328元 · C. 358元", size=17.5, gap=0)
f.ex("A2", "单选", "C", "22. Dezember.", "冬至是哪一天？ A. 12月21日 · B. 12月24日 · C. 12月22日", size=17.5, gap=0)
f.ex("A2", "单选", "A", "35 Tage.", "贺岁档共多少天？ A. 35天 · B. 7天 · C. 70天", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Bis zum 10. Dezember über 500 Millionen Yuan.", "截至12月10日贺岁档票房多少？ A. 破1亿元 · B. 破3亿元 · C. 破5亿元", size=17.5, gap=0)
f.ex("B1", "单选", "A", "219 Pisten.", "崇礼一共多少条雪道？ A. 219条 · B. 28条 · C. 100条", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Tianjin empfängt Shenzhen.", "12月23日CBA谁主场对谁？ A. 深圳对天津 · B. 天津对深圳 · C. 天津对北京", size=17.5, gap=0)
f.ex("B1", "单选", "C", "1. Dezember.", "十大流行语哪天发布？ A. 12月3日 · B. 12月14日 · C. 12月1日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "10.053 × 100 Mio. Yuan, Berichtszahl.", "2025年冰雪产业规模多少？ A. 10053亿元 · B. 328亿元 · C. 125亿元", size=17.5, gap=0)
f.ex("B2", "单选", "C", "Ab dem 24. Dezember: 984 Yuan.", "12月24日起，三个人标准票一共多少？ A. 328元 · B. 1074元 · C. 984元", size=17.5, gap=0)
f.head("C　完成句子　Sätze ergänzen", 24, OLIVE, 5)
f.ex("A2", "完成句子", "28", "Die 28. Ausgabe.", "这是第___届冰雪大世界。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("A2", "完成句子", "125", "1,25 Millionen Quadratmeter.", "园区有___万平方米。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("A2", "完成句子", "汤圆", "Tangyuan im Süden.", "南方冬至多吃___。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("A2", "完成句子", "平安果", "Ein Friedensapfel.", "平安夜送一个___。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("B1", "完成句子", "31", "31. Dezember.", "《沙丘3》12月___日定档。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("B1", "完成句子", "手搓", "Von Hand gemacht.", "亲手打磨，叫___。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("B2", "完成句子", "30", "Ab dem 24. Dezember 30 Yuan mehr.", "12月24日起，联票比标准票贵___元。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("A2", "完成句子", "81", "81 Tage.", "数九一共___天。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("B1", "完成句子", "李白", "Li Bai.", "《王者荣耀世界》S2角色___登场。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("A2", "完成句子", "3", "Drei Tage, 1.–3. Januar.", "元旦放假___天。", instr="Ausfüllen", size=17.5, gap=0)
f.head("D　读一读，答一答　Antworten", 24, OLIVE, 5)
f.para("小梅住在哈尔滨。12月22日星期二冬至，小梅和妈妈包饺子。12月24日星期四平安夜，小梅给朋友送一个平安果。12月25日星期五，小梅照常上学。12月26日星期六，小梅去滑雪，先上初级道。12月27日星期日，小梅在家看电影，准备跨年。这一周，又冷又暖。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Harbin.", "小梅住在哪里？ A. 北京 · B. 哈尔滨 · C. 上海", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Macht Jiaozi mit ihrer Mutter.", "12月22日，小梅做什么？ A. 去滑雪 · B. 去上学 · C. 和妈妈包饺子", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Verschenkt einen Friedensapfel.", "12月24日，小梅做什么？ A. 送平安果 · B. 包饺子 · C. 看电影", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Fährt Ski, zuerst die leichte Piste.", "12月26日，小梅做什么？ A. 在家看电影 · B. 去滑雪 · C. 照常上学", size=17.5, gap=0)
f.ex("B1", "完成句子", "哈尔滨", "Harbin.", "小梅住在___。", instr="Ausfüllen", size=17.5, gap=0)
f.ex("A2", "完成句子", "22", "22. Dezember.", "小梅12月___日包饺子。", instr="Ausfüllen", size=17.5, gap=0)
f.head("E　情景说话　Im Gespräch", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Jiaozi zu Dongzhi.", "— 冬至吃什么？ — 北方吃___。(A. 饺子 · B. 汤圆)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Kein gesetzlicher Feiertag.", "— 圣诞节放假吗？ — 大陆圣诞节不是___。(A. 法定假日 · B. 星期五)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Erst die Zahlen prüfen.", "— 这条新闻可信吗？ — 先看___，再看说法。(A. 数字 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Schreiben", 24, OLIVE, 5)
MODELO = ("我今年的大结果，是学会包饺子。冬至那天，我和妈妈一起包饺子：先擀皮，再放馅，一个一个包好。"
          "我包得不快，饺子也不太好看，可是自己亲手做的，吃起来特别香。这就是手搓的快乐。"
          "明年，我想再学煮汤圆。北饺子，南汤圆，我都想学会。学会做饭，也是学会过日子。今年的大结果不大，可是很真实，我很开心。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Schreiben — es gibt keine einzige richtige Antwort. Es folgt ein Muster mit {NCHARS} Zeichen.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Offene Aufgabe — Muster oben in Abschnitt F ({NCHARS} Zeichen)",
     "写一写《我的一年大结果》：今年你学会了什么？手搓过什么？写 120~180 字。", instr="Schreiben", size=17.5, gap=0)
f.para("Musterantwort: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）", "Photo: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　Lösungen — nach Seiten, mit Anmerkung zu jeder Antwort", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Alle Anmerkungen auf Deutsch　✓ = Schreibaufgabe", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Seite {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
