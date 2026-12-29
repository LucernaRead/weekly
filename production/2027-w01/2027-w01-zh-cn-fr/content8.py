# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-fr/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P8 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test et corrigés", "Lucerna", "第8版　本周大测验 + 全部答案　Le test de la semaine et tous les corrigés")
f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Vrai ou faux", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Mardi 5 janv.", "小寒是1月5日星期二。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "Lundi 4 janv.", "1月4日星期一返岗。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "JD commence le 14 janv., Tmall le 7 janv.", "京东年货节1月7日开售。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Vendredi 8 janv.", "《明天，会更好》1月8日上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "4 janv., 19 h 35, cinq matchs.", "1月4日CBA五场比赛。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Fujian contre Guangdong le 4 janv.", "1月4日CBA福建对广东。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Le Petit Froid n'est pas le plus froid.", "小寒是最冷的一天。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "La remise dès un seuil exige le seuil.", "满减就是每件都便宜。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　Le grand quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "Mardi 5 janv.", "冰雪节哪天开幕？ A. 1月5日 · B. 1月7日 · C. 1月8日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "La 43e édition.", "冰雪节今年第几届？ A. 第28届 · B. 第43届 · C. 第11届", size=17.5, gap=0)
f.ex("A2", "单选", "C", "328 yuans.", "冰雪大世界成人票多少？ A. 125元 · B. 200元 · C. 328元", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Vendredi 8 janv.", "腊月初一是哪天？ A. 1月8日 · B. 1月15日 · C. 2月5日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Plus d'1 milliard de yuans au 17 déc.", "截至12月17日贺岁档票房多少？ A. 超1亿元 · B. 超5亿元 · C. 超10亿元", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Cinq matchs le 4 janv.", "1月4日CBA共几场？ A. 5场 · B. 2场 · C. 4场", size=17.5, gap=0)
f.ex("B1", "单选", "B", "5 janv., 17 h 59.", "《原神》上半祈愿什么时候截止？ A. 1月7日 · B. 1月5日17:59 · C. 1月18日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Jeudi 7 janv.", "天猫年货节哪天开售？ A. 1月4日 · B. 1月14日 · C. 1月7日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "30 yuans de moins tous les 200.", "京东跨店满减是什么？ A. 每满200减30 · B. 每件减30 · C. 满200返30", size=17.5, gap=0)
f.ex("B2", "单选", "C", "3 points de pourcentage.", "4%比1%高多少？ A. 3% · B. 30个百分点 · C. 3个百分点", size=17.5, gap=0)
f.head("C　完成句子　Compléter", 24, OLIVE, 5)
f.ex("A2", "完成句子", "5", "Mardi 5 janv.", "小寒在1月___日星期二。", instr="Complétez", size=17.5, gap=0)
f.ex("A2", "完成句子", "年货", "Achats du Nouvel An.", "过年以前买的东西，叫___。", instr="Complétez", size=17.5, gap=0)
f.ex("A2", "完成句子", "返岗", "Reprise du travail.", "假期结束，回到工作岗位，叫___。", instr="Complétez", size=17.5, gap=0)
f.ex("A2", "完成句子", "43", "La 43e édition.", "冰雪节今年是第___届。", instr="Complétez", size=17.5, gap=0)
f.ex("B1", "完成句子", "明天，会更好", "Demain ira mieux, le 8 janv.", "1月8日上映的新片叫《___》。", instr="Complétez", size=17.5, gap=0)
f.ex("B1", "完成句子", "开幕", "Le festival ouvre le 5 janv.", "1月5日，冰雪节___。", instr="Complétez", size=17.5, gap=0)
f.ex("B2", "完成句子", "规则", "Vérifier d'abord les règles.", "读促销，先看___，再看数字。", instr="Complétez", size=17.5, gap=0)
f.ex("A2", "完成句子", "7", "Tmall commence le 7 janv.", "天猫年货节1月___日开售。", instr="Complétez", size=17.5, gap=0)
f.ex("B1", "完成句子", "祈愿", "La bannière de vœux.", "《原神》上半___1月5日截止。", instr="Complétez", size=17.5, gap=0)
f.ex("A2", "完成句子", "4", "4 janv., reprise du travail.", "1月___日星期一返岗。", instr="Complétez", size=17.5, gap=0)
f.head("D　读一读，答一答　Lire, répondre", 24, OLIVE, 5)
f.para("小林住在成都。1月4日星期一，小林返岗，先把工作排好。1月5日星期二小寒，小林穿了厚外套，晚上看CBA。1月7日星期四，天猫年货节开售，小林先列单，再下单。1月8日星期五，小林和朋友看新片《明天，会更好》。周末，小林买年货，准备过年。这一周，又忙又暖。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Chengdu.", "小林住在哪里？ A. 北京 · B. 成都 · C. 上海", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Reprend le travail et planifie la semaine.", "1月4日，小林做什么？ A. 看新片 · B. 买年货 · C. 返岗、排工作", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Porte un manteau épais et regarde la CBA.", "1月5日，小林做什么？ A. 穿厚外套、看CBA · B. 看新片 · C. 返岗", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Fait d'abord la liste, puis commande.", "1月7日，小林怎么买年货？ A. 先下单 · B. 先列单，再下单 · C. 不买", size=17.5, gap=0)
f.ex("B1", "完成句子", "成都", "Chengdu.", "小林住在___。", instr="Complétez", size=17.5, gap=0)
f.ex("A2", "完成句子", "8", "Vendredi 8 janv.", "小林1月___日看新片。", instr="Complétez", size=17.5, gap=0)
f.head("E　情景说话　En conversation", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Reprise du travail.", "— 假期结束了？ — 明天___。(A. 返岗 · B. 倒数)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Petit Froid le 5 janv.", "— 1月5日是什么节气？ — ___。(A. 小寒 · B. 大寒)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Vérifier d'abord les règles.", "— 这个优惠好吗？ — 先看___，再看数字。(A. 规则 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Écriture", 24, OLIVE, 5)
MODELO = ("我的2027年愿望是“稳”。返岗第一周，我先把工作排好，再把生活排好。"
          "小寒那天，我穿了厚外套，晚上看了一场球赛；年货节开售，我先列单，再下单。"
          "稳，就是不慌，也是做到。今年，我想学好中文，买好年货，回家过年。"
          "新的一年，慢慢走，认真走。愿望不大，做到就好，这就是我的稳。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Écriture — il n'y a pas une seule bonne réponse. Suit un modèle de {NCHARS} caractères.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Tâche ouverte — modèle en section F ci-dessus ({NCHARS} caractères)",
     "写一写《我的2027年愿望》：你的愿望是什么？为什么？写 120~180 字。", instr="Écriture", size=17.5, gap=0)
f.para("Réponse modèle : " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "À vos plumes : d'abord réfléchir, puis écrire. (Photo d'archive)", "Photo : Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　Corrigés — par page, avec une note pour chaque réponse", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Notes en français　✓ = la tâche d'écriture", 19.5, "sans", False, GREY, anchor="end")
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
