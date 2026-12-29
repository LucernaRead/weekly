# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-pt/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P8 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Teste e respostas", "Lucerna", "第8版　本周大测验 + 全部答案　O teste desta semana e todas as respostas")
f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Verdadeiro ou falso", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Terça, 5 de jan.", "小寒是1月5日星期二。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "Segunda, 4 de jan.", "1月4日星期一返岗。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "A JD começa a 14 de jan., a Tmall a 7 de jan.", "京东年货节1月7日开售。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Sexta, 8 de jan.", "《明天，会更好》1月8日上映。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "4 de jan., 19:35, cinco jogos.", "1月4日CBA五场比赛。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Fujian contra Guangdong a 4 de jan.", "1月4日CBA福建对广东。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "O Frio Menor não é o mais frio.", "小寒是最冷的一天。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "O desconto a partir de um valor exige o valor mínimo.", "满减就是每件都便宜。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　O grande teste", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "Terça, 5 de jan.", "冰雪节哪天开幕？ A. 1月5日 · B. 1月7日 · C. 1月8日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "A 43.ª edição.", "冰雪节今年第几届？ A. 第28届 · B. 第43届 · C. 第11届", size=17.5, gap=0)
f.ex("A2", "单选", "C", "328 yuans.", "冰雪大世界成人票多少？ A. 125元 · B. 200元 · C. 328元", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Sexta, 8 de jan.", "腊月初一是哪天？ A. 1月8日 · B. 1月15日 · C. 2月5日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Mais de mil milhões de yuans até 17 de dez.", "截至12月17日贺岁档票房多少？ A. 超1亿元 · B. 超5亿元 · C. 超10亿元", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Cinco jogos a 4 de jan.", "1月4日CBA共几场？ A. 5场 · B. 2场 · C. 4场", size=17.5, gap=0)
f.ex("B1", "单选", "B", "5 de jan., 17:59.", "《原神》上半祈愿什么时候截止？ A. 1月7日 · B. 1月5日17:59 · C. 1月18日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Quinta, 7 de jan.", "天猫年货节哪天开售？ A. 1月4日 · B. 1月14日 · C. 1月7日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "30 yuans de desconto em cada 200.", "京东跨店满减是什么？ A. 每满200减30 · B. 每件减30 · C. 满200返30", size=17.5, gap=0)
f.ex("B2", "单选", "C", "3 pontos percentuais.", "4%比1%高多少？ A. 3% · B. 30个百分点 · C. 3个百分点", size=17.5, gap=0)
f.head("C　完成句子　Complete", 24, OLIVE, 5)
f.ex("A2", "完成句子", "5", "Terça, 5 de jan.", "小寒在1月___日星期二。", instr="Complete", size=17.5, gap=0)
f.ex("A2", "完成句子", "年货", "Produtos de Ano Novo.", "过年以前买的东西，叫___。", instr="Complete", size=17.5, gap=0)
f.ex("A2", "完成句子", "返岗", "Volta ao trabalho.", "假期结束，回到工作岗位，叫___。", instr="Complete", size=17.5, gap=0)
f.ex("A2", "完成句子", "43", "A 43.ª edição.", "冰雪节今年是第___届。", instr="Complete", size=17.5, gap=0)
f.ex("B1", "完成句子", "明天，会更好", "Amanhã Será Melhor, 8 de jan.", "1月8日上映的新片叫《___》。", instr="Complete", size=17.5, gap=0)
f.ex("B1", "完成句子", "开幕", "O festival abre a 5 de jan.", "1月5日，冰雪节___。", instr="Complete", size=17.5, gap=0)
f.ex("B2", "完成句子", "规则", "Verifique primeiro as regras.", "读促销，先看___，再看数字。", instr="Complete", size=17.5, gap=0)
f.ex("A2", "完成句子", "7", "A Tmall começa a 7 de jan.", "天猫年货节1月___日开售。", instr="Complete", size=17.5, gap=0)
f.ex("B1", "完成句子", "祈愿", "O banner de desejo.", "《原神》上半___1月5日截止。", instr="Complete", size=17.5, gap=0)
f.ex("A2", "完成句子", "4", "4 de jan., volta ao trabalho.", "1月___日星期一返岗。", instr="Complete", size=17.5, gap=0)
f.head("D　读一读，答一答　Leia e responda", 24, OLIVE, 5)
f.para("小林住在成都。1月4日星期一，小林返岗，先把工作排好。1月5日星期二小寒，小林穿了厚外套，晚上看CBA。1月7日星期四，天猫年货节开售，小林先列单，再下单。1月8日星期五，小林和朋友看新片《明天，会更好》。周末，小林买年货，准备过年。这一周，又忙又暖。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Chengdu.", "小林住在哪里？ A. 北京 · B. 成都 · C. 上海", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Volta ao trabalho e planeia a semana.", "1月4日，小林做什么？ A. 看新片 · B. 买年货 · C. 返岗、排工作", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Veste um casaco grosso e vê a CBA.", "1月5日，小林做什么？ A. 穿厚外套、看CBA · B. 看新片 · C. 返岗", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Faz primeiro a lista, depois encomenda.", "1月7日，小林怎么买年货？ A. 先下单 · B. 先列单，再下单 · C. 不买", size=17.5, gap=0)
f.ex("B1", "完成句子", "成都", "Chengdu.", "小林住在___。", instr="Complete", size=17.5, gap=0)
f.ex("A2", "完成句子", "8", "Sexta, 8 de jan.", "小林1月___日看新片。", instr="Complete", size=17.5, gap=0)
f.head("E　情景说话　Em conversa", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Volta ao trabalho.", "— 假期结束了？ — 明天___。(A. 返岗 · B. 倒数)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Frio Menor a 5 de jan.", "— 1月5日是什么节气？ — ___。(A. 小寒 · B. 大寒)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Verifique primeiro as regras.", "— 这个优惠好吗？ — 先看___，再看数字。(A. 规则 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Escrita", 24, OLIVE, 5)
MODELO = ("我的2027年愿望是“稳”。返岗第一周，我先把工作排好，再把生活排好。"
          "小寒那天，我穿了厚外套，晚上看了一场球赛；年货节开售，我先列单，再下单。"
          "稳，就是不慌，也是做到。今年，我想学好中文，买好年货，回家过年。"
          "新的一年，慢慢走，认真走。愿望不大，做到就好，这就是我的稳。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Escrita — não há uma única resposta certa. Segue-se um modelo de {NCHARS} caracteres.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Tarefa aberta — modelo na secção F acima ({NCHARS} caracteres)",
     "写一写《我的2027年愿望》：你的愿望是什么？为什么？写 120~180 字。", instr="Escrita", size=17.5, gap=0)
f.para("Resposta modelo: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "A escrever: primeiro pense, depois escreva. (Foto de arquivo)", "Foto: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))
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
