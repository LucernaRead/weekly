# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-fr/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Focus sur la langue", "Lucerna", "语言聚焦　三个级别，三个主题　Trois niveaux, trois thèmes")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　跨年的量词　Classificateurs", 24)
a.para("Les mots du Nouvel An veulent des classificateurs : 一张车票 (un billet de train), 一班火车 (un train), 一场晚会 (un gala), 一座山 (une montagne). Le classificateur dit la forme.", 21.5)
a.glossline("Dites : 我买了一张车票，跨年夜看一场晚会。")
a.ex("A2", "单选", "B", "Pour le billet de train, on emploie 张.", "哪个说法对？ A. 一座车票 · B. 一张车票 · C. 一场车票", size=20, gap=10)
a.ex("A2", "完成句子", "场", "Pour le gala, on emploie 场.", "跨年夜看一___晚会。", instr="Complétez", size=20, gap=10)
a.ex("A2", "单选", "C", "Pour la montagne, on emploie 座.", "哪个说法对？ A. 一张山 · B. 一班山 · C. 一座山", size=20, gap=10)
a.ex("A2", "完成句子", "车票", "Un billet de train.", "12月17日，我抢到一张___。", instr="Complétez", size=20, gap=10)
a.para("Encore : 一班火车，一架飞机。去北方还是去南方，先买票。", 21.5)
a.para("Entraînez-vous : 一张车票、一班火车、一场晚会、一座山。 Dites-les à voix haute, puis faites une phrase : 元旦我爬一座山。", 21.5)
a.para("Mots du voyage : 车票 chēpiào, 候补 hòubǔ, 返程 fǎnchéng. Lequel vous faut-il d'abord ? Écrivez une phrase : 我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　D'abord… ensuite…", 24)
b.para("La structure 先…再… veut dire d'abord une chose, ensuite une autre : 先锁房，再抢票。 先看口径，再看数字。 L'ordre compte : d'abord, ensuite.", 21.5)
b.glossline("Aussi : 请四天假，休九天 — quatre jours de congé, neuf jours libres.")
b.ex("B1", "单选", "A", "D'abord la chambre, ensuite le billet.", "“先锁房，再抢票”是什么意思？ A. 先订房，后抢票 · B. 先抢票，后订房 · C. 不订房也不抢票", size=20, gap=10)
b.ex("B1", "完成句子", "再", "D'abord la base de calcul, ensuite les chiffres.", "先看口径，___看数字。", instr="Complétez", size=20, gap=10)
b.ex("B1", "单选", "B", "Accoler ses congés annuels à un jour férié.", "“拼假”是什么意思？ A. 请假去拼图 · B. 把年假和假期拼在一起 · C. 不请假", size=20, gap=10)
b.ex("B1", "完成句子", "拼假", "Accoler ses congés annuels à un jour férié.", "请四天年假连休九天，叫___。", instr="Complétez", size=20, gap=10)
b.para("Essayez : 先买票，再出发。先登高，再看球。", 21.5)
b.para("Encore un entraînement : 先倒数，再说新年快乐。先返程，再返岗。 Faites deux phrases avec 先…再… sur votre semaine.", 21.5)
b.para("Dites-le pour le voyage : 票越难买，越要早买。房越难订，越要先锁房。 À vous : faites une phrase sur le soir du réveillon.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　词元与爱你老己　Instantané", 24)
c.para("Deux mots racontent l'année : 词元 (token, comment l'IA lit le texte) et 爱你老己 (aime-toi). L'un regarde les machines, l'autre vous regarde. 年度词是这一年的一张快照 (un instantané de l'année)。", 21.5)
c.glossline("Pour chaque mot de l'année, demandez : qui l'a choisi, et comment ?")
c.ex("B2", "单选", "C", "Token, l'unité que lit l'IA.", "“词元”强调什么？ A. 歌词 · B. 词典 · C. AI读文本的单位", size=20, gap=10)
c.ex("B2", "完成句子", "智", "Zhi, caractère de l'année.", "国内年度字是“___”。", instr="Complétez", size=20, gap=10)
c.ex("B2", "单选", "A", "Aime-toi.", "“爱你老己”是什么？ A. 年末对自己说的话 · B. 一首歌 · C. 一部电影", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Un instantané de l'année.", "第7版说：年度词是这一年的一张___。", instr="Complétez", size=20, gap=10)
c.para("À vous d'essayer : 你的2026年度字是什么？用中文写一句。", 21.5)
c.para("Encore un mot : 超级周末 (chāojí zhōumò) — un super week-end. 这个周末太满了，真是超级周末。 Employez-le entre amis, pas à l'écrit formel.", 21.5)
c.para("Réfléchissez : quel mot vivra encore l'an prochain — 词元， 爱你老己， ou 超级周末？ Écrivez votre réponse en chinois, avec une raison : 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「元旦放假7天。」", "→ 「元旦放假3天，无调休。」", "Jour de l'An : trois jours, du 1er au 3 janv."),
    ("「预订热度就是客流。」", "→ 「预订热度不是实际客流。」", "L'engouement des réservations n'est pas le flux de voyageurs."),
    ("「超过225%比10%大，所以同程更热。」", "→ 「口径不同，不能直接比。」", "Des bases différentes ne se comparent pas directement."),
    ("「跨年晚会嘉宾看网传名单。」", "→ 「嘉宾名单要等官宣。」", "Attendez l'annonce officielle."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　Clinique des erreurs", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「先锁房，再抢票。」先…再…：先做一件，再做下一件。"
wcn = "Structure : 先 … 再 … — d'abord …, ensuite …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Structure de phrase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月31日跨年夜，我和朋友看晚会，一起倒数。1月1日元旦，我去登高。我的2026年度字是“行”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月21日，仍未收到，顺延至VOL.11。延期不是取消（TO-FILL-7，到期2027-01-04）。 Note de la rédaction : aucune vraie lettre au 21 déc. Reporté au VOL.11, pas annulé."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Coin des lecteurs", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "毛笔（资料图）。写年度字，先从一笔一画开始。", "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Phrases de la semaine (textuelles, tirées de ce numéro)", 27, "sans", True, OLIVE)
quotes = [
    ("「南北两头热」", "Chaud aux deux bouts, au nord et au sud.", "p. 1"),
    ("「请四天假，休九天」", "Quatre jours de congé, neuf jours libres.", "p. 2"),
    ("「先锁房，再抢票」", "D'abord la chambre, ensuite le billet.", "p. 3"),
    ("「新年第一天，先爬一座山」", "Le jour de l'An, montez d'abord sur une montagne.", "p. 4"),
    ("「年末忙了一年，先爱自己」", "Après une année bien remplie, aimez-vous d'abord.", "p. 5"),
    ("「先看口径，再看数字」", "Vérifiez d'abord la base de calcul, ensuite les chiffres.", "p. 6"),
    ("「预订热度不是实际客流」", "L'engouement des réservations n'est pas le flux de voyageurs.", "p. 6"),
    ("「假期不长，拼假的人把假期拼长了」", "La fête est courte ; les congés l'allongent.", "p. 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La semaine prochaine (VOL.11)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.11：1月4日返岗，1月5日小寒、哈尔滨国际冰雪节开幕，春节档慢慢热起来，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
