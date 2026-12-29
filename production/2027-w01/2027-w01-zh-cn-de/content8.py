# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-de/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P8 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test & Lösungen", "Lucerna", "第8版　本周大测验 + 全部答案　Test und alle Lösungen")
f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Richtig oder falsch", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Di., 5. Jan.", "小寒是1月5日星期二。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "Mo., 4. Jan.", "1月4日星期一返岗。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "JD ab 14. Jan., Tmall ab 7. Jan.", "京东年货节1月7日开售。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Fr., 8. Jan.", "《明天，会更好》1月8日上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "4. Jan., 19:35, fünf Spiele.", "1月4日CBA五场比赛。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Fujian gegen Guangdong am 4. Jan.", "1月4日CBA福建对广东。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Kleine Kälte ist nicht die kälteste Zeit.", "小寒是最冷的一天。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Mindestbetrag-Rabatt braucht die Marke.", "满减就是每件都便宜。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　Das große Quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "Di., 5. Jan.", "冰雪节哪天开幕？ A. 1月5日 · B. 1月7日 · C. 1月8日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "43. Ausgabe.", "冰雪节今年第几届？ A. 第28届 · B. 第43届 · C. 第11届", size=17.5, gap=0)
f.ex("A2", "单选", "C", "328 Yuan.", "冰雪大世界成人票多少？ A. 125元 · B. 200元 · C. 328元", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Fr., 8. Jan.", "腊月初一是哪天？ A. 1月8日 · B. 1月15日 · C. 2月5日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Über 1 Mrd. Yuan bis 17. Dez.", "截至12月17日贺岁档票房多少？ A. 超1亿元 · B. 超5亿元 · C. 超10亿元", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Fünf Spiele am 4. Jan.", "1月4日CBA共几场？ A. 5场 · B. 2场 · C. 4场", size=17.5, gap=0)
f.ex("B1", "单选", "B", "5. Jan., 17:59.", "《原神》上半祈愿什么时候截止？ A. 1月7日 · B. 1月5日17:59 · C. 1月18日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Do., 7. Jan.", "天猫年货节哪天开售？ A. 1月4日 · B. 1月14日 · C. 1月7日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "30 Yuan ab je 200.", "京东跨店满减是什么？ A. 每满200减30 · B. 每件减30 · C. 满200返30", size=17.5, gap=0)
f.ex("B2", "单选", "C", "3 Prozentpunkte.", "4%比1%高多少？ A. 3% · B. 30个百分点 · C. 3个百分点", size=17.5, gap=0)
f.head("C　完成句子　Ergänzen", 24, OLIVE, 5)
f.ex("A2", "完成句子", "5", "Di., 5. Jan.", "小寒在1月___日星期二。", instr="Einsetzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "年货", "Neujahrswaren.", "过年以前买的东西，叫___。", instr="Einsetzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "返岗", "Zurück an die Arbeit.", "假期结束，回到工作岗位，叫___。", instr="Einsetzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "43", "43. Ausgabe.", "冰雪节今年是第___届。", instr="Einsetzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "明天，会更好", "Morgen wird es besser, 8. Jan.", "1月8日上映的新片叫《___》。", instr="Einsetzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "开幕", "Fest eröffnet am 5. Jan.", "1月5日，冰雪节___。", instr="Einsetzen", size=17.5, gap=0)
f.ex("B2", "完成句子", "规则", "Erst die Regeln prüfen.", "读促销，先看___，再看数字。", instr="Einsetzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "7", "Tmall startet am 7. Jan.", "天猫年货节1月___日开售。", instr="Einsetzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "祈愿", "Das Wunsch-Banner.", "《原神》上半___1月5日截止。", instr="Einsetzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "4", "4. Jan.: zurück an die Arbeit.", "1月___日星期一返岗。", instr="Einsetzen", size=17.5, gap=0)
f.head("D　读一读，答一答　Lesen", 24, OLIVE, 5)
f.para("小林住在成都。1月4日星期一，小林返岗，先把工作排好。1月5日星期二小寒，小林穿了厚外套，晚上看CBA。1月7日星期四，天猫年货节开售，小林先列单，再下单。1月8日星期五，小林和朋友看新片《明天，会更好》。周末，小林买年货，准备过年。这一周，又忙又暖。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Chengdu.", "小林住在哪里？ A. 北京 · B. 成都 · C. 上海", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Zurück an die Arbeit, Woche planen.", "1月4日，小林做什么？ A. 看新片 · B. 买年货 · C. 返岗、排工作", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Dicker Mantel, CBA schauen.", "1月5日，小林做什么？ A. 穿厚外套、看CBA · B. 看新片 · C. 返岗", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Erst Liste, dann bestellen.", "1月7日，小林怎么买年货？ A. 先下单 · B. 先列单，再下单 · C. 不买", size=17.5, gap=0)
f.ex("B1", "完成句子", "成都", "Chengdu.", "小林住在___。", instr="Einsetzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "8", "Fr., 8. Jan.", "小林1月___日看新片。", instr="Einsetzen", size=17.5, gap=0)
f.head("E　情景说话　Im Gespräch", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Zurück an die Arbeit.", "— 假期结束了？ — 明天___。(A. 返岗 · B. 倒数)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Kleine Kälte am 5. Jan.", "— 1月5日是什么节气？ — ___。(A. 小寒 · B. 大寒)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Erst die Regeln prüfen.", "— 这个优惠好吗？ — 先看___，再看数字。(A. 规则 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Schreiben", 24, OLIVE, 5)
MODELO = ("我的2027年愿望是“稳”。返岗第一周，我先把工作排好，再把生活排好。"
          "小寒那天，我穿了厚外套，晚上看了一场球赛；年货节开售，我先列单，再下单。"
          "稳，就是不慌，也是做到。今年，我想学好中文，买好年货，回家过年。"
          "新的一年，慢慢走，认真走。愿望不大，做到就好，这就是我的稳。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Schreiben — nicht nur eine richtige Antwort. Es folgt ein Muster mit {NCHARS} Zeichen.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Offene Aufgabe — Muster oben in F ({NCHARS} Zeichen)",
     "写一写《我的2027年愿望》：你的愿望是什么？为什么？写 120~180 字。", instr="Schreiben", size=17.5, gap=0)
f.para("Musterantwort: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）", "Foto: Tookapic — CC0 (Wikimedia Commons)")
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
