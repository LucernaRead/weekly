# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Point de langue", "Lucerna", "语言聚焦　三个级别，三个主题　Trois niveaux, trois sujets")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Mots d'hiver", 24)
a.para("Mots de cette semaine : 大雪 (dàxuě, Grande Neige), 降温 (jiàngwēn, de la température, baisser), 雨夹雪 (yǔjiāxuě, grésil, pluie mêlée de neige), 偏低 (piāndī, au-dessous de la normale).", 21.5)
a.glossline("Les classificateurs comptent toujours : 一场雪 (une chute de neige), 一股冷空气 (une masse d'air froid), 一件厚外套 (un manteau épais).")
a.ex("A2", "完成句子", "股", "一股冷空气 — une masse d'air froid.",
     "一___冷空气来了，气温降下来了。", instr="Compléter", size=20, gap=10)
a.ex("A2", "单选", "A", "Un manteau épais — 一件厚外套, un classificateur.",
     "冬天出门，要穿什么？ A. 一件厚外套 · B. 一场雪 · C. 一股冷空气", size=20, gap=10)
a.ex("A2", "完成句子", "雨夹雪", "yǔjiāxuě — grésil ; dans le nord, la pluie se change en neige ou en grésil.",
     "北方雨转雪或者___。", instr="Compléter", size=20, gap=10)
a.ex("A2", "单选", "C", "Une chute de neige prend 场, pas 股 ni 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("Encore une à pratiquer : 「家里有暖气吗？」 (Le chauffage est en route chez toi ?) Quand l'hiver arrive, demande d'abord, puis mets un manteau.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Heure et dates", 24)
b.para("En chinois, on donne les heures du plus grand au plus petit : année, mois, jour, jour de la semaine, moment de la journée, heure. Exemples tirés de ce numéro : 「12月7日星期一」 (lun. 7 déc.), 「12月9日星期三」 (mer. 9 déc.), 「12月10日星期四」 (jeu. 10 déc.), 「12月12日星期六」 (sam. 12 déc.). La plus grande unité d'abord, rien dans le désordre.", 21.5)
b.glossline("Donc l'anglais « Saturday, Dec 12 » devient 12月12日星期六.")
b.ex("B1", "单选", "A", "Le 12 décembre est un samedi — 星期六.",
     "「12月12日」是星期几？ A. 星期六 · B. 星期五 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "3", "Le CET-6 dure de 15 h à 17 h 25.",
     "四级上午9点到11点20分，六级下午___点到5点25分。", instr="Compléter", size=20, gap=10)
b.ex("B1", "单选", "A", "Ordre grand → petit : 12 décembre, samedi.",
     "哪个顺序对？ A. 12月12日星期六 · B. 星期六12月12日 · C. 星期六四六级12月12日", size=20, gap=10)
b.ex("B1", "完成句子", "10", "Les prix Nobel sont remis le 10 décembre.",
     "诺贝尔奖在12月___日星期四颁奖。", instr="Compléter", size=20, gap=10)
b.para("Deux mots de plus : 上午 (shàngwǔ), c'est le matin, avant midi ; 下午 (xiàwǔ), c'est l'après-midi ; 晚上 (wǎnshang), c'est le soir. Le 12 décembre : 上午考试，下午考试，晚上看电影。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Prévisions et faits", 24)
c.para("Quand un article comporte une affirmation (说法), distingue trois sortes de phrases : les affirmations (说法), les données (数据) et les prévisions (预报). La page 6 est l'exemple : 「12月5日之后要降温」 est une prévision du service météo : attendue, pas encore mesurée — tandis que les 65,0 % de part de la grippe sont des données publiées, déjà mesurées, pas une supposition.", 21.5)
c.glossline("Pour chaque chiffre, demande : à qui est ce chiffre, et quand a-t-il été mesuré ?")
c.ex("B2", "单选", "C", "Une prévision du bureau météorologique.",
     "「12月5日之后要降温」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — une prévision, attendue, pas encore certaine.",
     "「12月9日左右开放下载」是___，还没发生。", instr="Compléter", size=20, gap=10)
c.ex("B2", "单选", "B", "Les données et la source d'abord ; le titre en dernier.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数字", "shùzì — les chiffres ; vérifie d'abord les chiffres, puis les affirmations.",
     "读新闻的时候，先看___，再看说法。", instr="Compléter", size=20, gap=10)
c.para("Essaie toi-même : dans le calendrier de la page 1, 「12月7日」 est une date — des données. Les mots d'une publicité sont des affirmations. Peux-tu les distinguer ?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「我报名了考研，录取了。」", "→ 「我报名了考研，还没录取。」", "报名 (s'inscrire) n'est pas 录取 (être admis)."),
    ("「雪场开板了，就是全开了。」", "→ 「开板了，不等于全开了。」", "开板 (ouverture de la saison) n'est pas 全开 (entièrement ouvert)."),
    ("「《偷偷藏不住》定档了，就是上映了。」", "→ 「定档了，不等于上映了。」", "定档 (programmé) n'est pas 上映 (sorti en salle)."),
    ("「他高兴的去考试」", "→ 「他高兴地去考试。」", "地 (de) indique la manière de faire."),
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
wt = "「先打准考证，再去考试。」La structure 先…再… fait d'abord une chose, puis la suivante."
wcn = "Structure : 先 … 再 … — d'abord X, puis Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Structure de phrase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月7日是大雪，我想吃涮羊肉。12月12日，我要考四级。考完试，我想去看《偷偷藏不住》。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告本期（VOL.7）刊登真实来信和最佳作文；截至11月30日截稿，仍未收到，继续征集，顺延至VOL.8。延期不是取消。Note de la rédaction : VOL.6 promettait des lettres en VOL.7 ; aucune avant le 30 novembre. Reporté à VOL.8."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Coin des lecteurs", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- P7 image (brush) below the letters box ----
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 130)
cy7 = caption(p, bx, iy7 + 130, CW, "毛笔（资料图）。写中文，先从一笔一画开始。",
              "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Phrases de la semaine (mot pour mot, tirées des articles de ce numéro)", 27, "sans", True, OLIVE)
quotes = [
    ("「大雪到了，采冰开始了」", "La Grande Neige est là, et la récolte de glace commence.", "p. 1"),
    ("「先暖后冷」", "D'abord doux, puis froid.", "p. 6"),
    ("「得过一次，还会再得」", "Attrapé une fois, tu peux l'attraper encore.", "p. 2"),
    ("「大圣回来了」", "Le Roi Singe est de retour.", "p. 3"),
    ("「一周三赛」", "Trois matches en une semaine.", "p. 4"),
    ("「一天三件事」", "Trois choses en un jour.", "p. 5"),
    ("「总体偏暖」", "Globalement plus chaud que la normale.", "p. 6"),
    ("「先看预报，再加衣服」", "Vérifie d'abord la prévision, puis mets un manteau.", "p. 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La semaine prochaine (VOL.8)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
