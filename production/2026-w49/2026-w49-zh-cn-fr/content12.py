# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · 头版 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 6　第6号", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "每周读中文　LIRE DU VRAI CHINOIS, CHAQUE SEMAINE", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年11月30日—12月6日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "简体中文版　VOL.6　冬天冷不冷　大圣来了　CBA", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "给学中文的人的周报 — LIRE LA VRAIE CHINE, EN CHINOIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
# pairing badge: which text, which explanation language, which reader
# (left-aligned so it clears the moth centred on the masthead rule)
p.text(MX, 434, "TEXTE CHINOIS　EXPLICATIONS EN FRANÇAIS", 14, "sans", True, OLIVE)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "冬天冷不冷？", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "全国气温总体偏高，冷暖起伏大。26到28日降温，北方有小到中雪。", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "天气×电影×CBA", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Météo d'hiver, cinéma et CBA　voir pages 2, 3 et 4", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "头条　À la une", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "冬天冷不冷？冷空气一股接一股", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Rédaction Lucerna　Niveau de lecture A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("冬天到底冷不冷？这是上期留下的问题。气象部门说：2026年到2027年的冬天，全国气温总体偏高，可是寒潮来得比往年多一点，冷一阵、暖一阵，变化很大。")
f.para("11月23日到12月2日，全国大部气温比常年偏高1到3℃。11月26日到28日，新一股冷空气来了：西北、华北、东北、黄淮降温4到6℃，内蒙古东部、东北北部降温8到10℃。11月30日前后，还有一股冷空气开始影响北方。")
f.para("雪下在哪里？北方大部降水偏少，下的雪不多。11月26日到28日，华北北部、东北部分地区有小到中雪。12月3日到6日，新疆西部、西北地区东南部、华北南部、黄淮、东北累计降水5到15毫米，局地20到30毫米。雪主要在东北、华北北部和西部高原，小到中雪为主。")
f.para("12月3日到6日，华北北部、东北地区气温偏低1到3℃，其他地方接近常年，或者偏高。12月上旬，冷空气的势力逐渐增强，从新疆向东影响我国大部地区。")
f.para("雪季已经开始了。崇礼九大雪场10月31日一起开板，219条雪道，总长178公里。吉林、黑龙江的雪场11月中下旬也陆续试滑、开板。哈尔滨冰雪大世界还要再等一等，预计12月中下旬开园。")
f.para("这一周还有三件大事：12月1日星期二，是世界艾滋病日；12月5日星期六，动画电影《西游记之真假美猴王》上映；12月6日星期日，CBA第10轮，辽宁对广东。12月7日星期一，是大雪节气。")
f.para("这是《Lucerna》简体中文版第6号。每周，我们用简单的中文，带你读真正的中国新闻。欢迎你！")
f.gloss("háncháo 寒潮 — une vague de froid · jiàngwēn 降温 — (de la température) baisser · piāngāo 偏高 — au-dessus de la normale · piāndī 偏低 — sous la normale.")
f.box("数字看本周　Chiffres de la semaine", [
    ("26–28 nov. — air froid : baisse de 4–6℃, au N du NE 8–10℃", "serif", False, INK, 20, 1.35),
    ("3–6 déc. — N de la Chine et NE 1–3℃ sous la normale", "serif", False, INK, 20, 1.35),
    ("1er déc., mardi — Journée mondiale du sida", "serif", False, INK, 20, 1.35),
    ("5 déc., samedi — Sortie de 《西游记之真假美猴王》", "serif", False, INK, 20, 1.35),
    ("6 déc., dimanche — CBA : 辽宁对广东", "serif", False, INK, 20, 1.35),
])
f.head("即学即练　Essaie tout de suite", 25)
f.ex("A2", "完成句子", "偏高", "Cet hiver est globalement plus chaud que la normale.",
     "今年冬天，全国气温总体___。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "略", "略 veut dire « légèrement » — un peu plus, pas beaucoup plus.",
     "寒潮频次___偏多。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "6", "L'air froid apporte une baisse de 4–6℃.",
     "26到28日，降温4到___℃。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "10", "Tout au nord-est, elle baisse de 8–10℃.",
     "东北北部降温8到___℃。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "1", "La Journée mondiale du sida est le 1er déc.",
     "世界艾滋病日在12月___日。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "6", "Liaoning joue contre Guangdong le dimanche 6 déc.",
     "CBA辽宁对广东，在12月___日星期日。", instr="Compléter la phrase", size=20.5, gap=6)
f.end_report()

# ---- this-week calendar box (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "本周日历　Cette semaine", 25, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "11月30日—12月6日　30 nov.–6 déc.", 22, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Ce qui se passe cette semaine", 19, "sans", False, GREY)
topics = [
    "周二 12月1日 — 世界艾滋病日；四六级准考证9点起打印",
    "周四 12月3日 — 国际残疾人日",
    "周五 12月4日 — CBA第9轮开打",
    "周六 12月5日 — 西游记上映；国际志愿者日",
    "周日 12月6日 — CBA：辽宁对广东",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
p.para(gx + 22, byy + 12, "Bouclage : 23 nov. Les résultats de la CBA (4–6 déc.) et la réaction au film (5 déc.) sont TO-FILL, ajoutés avant le 30 nov. Toutes les heures sont à l'heure de Beijing.", 18.5, "sans", False, GREY, gw - 44, 1.35)

# ---- contents (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "本期目录　Sommaire", 24, "sans", True, OLIVE)
som = [
    ("2版", "流感季来了，怎么防", "A2"),
    ("3版", "真假美猴王上映", "A2→B1"),
    ("4版", "CBA三天连战，滑雪季", "B1"),
    ("5版", "四六级与考研冲刺", "B1"),
    ("6版", "冬天到底什么样", "B2"),
    ("7版", "词语精讲", "A2→B2"),
    ("8版", "测验与答案", "全部"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 18, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "本周词　Mot de la semaine", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.para(gx, my + 76, "「寒潮」 háncháo — une vague de froid. 寒潮来了，气温一下子降下来。", 21.5, "serif", False, INK, gw, 1.4)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "snow.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "雪后的树林（名画资料图）。冬天来了，雪下在哪里？先看预报。",
        "Painting: Jacob van Ruisdael — Public domain (Wikimedia Commons)")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-week")
f2.head("大雪快来了吗", 25)
f2.para("12月7日星期一，是大雪节气。大雪是二十四节气里第21个，冬天的第3个。小雪在11月22日，已经过去了。大雪之后，是12月22日冬至，冬至一到，就开始数九寒天了。大雪这天还没到，先记住这个日子。", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "快讯　Brèves", 24, "sans", True, OLIVE)
brefs = [
    ("天气", "冬天总体偏高，可是寒潮多一点，变化很大。（第1版）"),
    ("电影", "12月5日，《西游记之真假美猴王》上映。（第3版）"),
    ("CBA", "12月6日，辽宁对广东，19点35分。（第4版）"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "闪电问答　Quiz éclair", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lis la page 1 et choisis　答案见第8版", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "单选", "C", "Cet hiver est globalement plus chaud que la normale.",
      "今年冬天，全国气温总体怎么样？ A. 总体偏低 · B. 和常年一样 · C. 总体偏高", size=21)
qf.ex("A2", "单选", "B", "Neige : surtout NE, N de la Chine, plateaux de l'Ouest.",
      "雪主要下在哪里？ A. 华南沿海 · B. 东北、华北北部和西部高原 · C. 全国各地一样多", size=21)
qf.ex("A2", "单选", "C", "《西游记之真假美猴王》 sort le 5 déc.",
      "《西游记之真假美猴王》哪天上映？ A. 12月1日 · B. 12月7日 · C. 12月5日", size=21)
qf.ex("A2", "单选", "B", "Liaoning joue contre Guangdong le 6 déc.",
      "辽宁对广东，在哪天？ A. 12月4日 · B. 12月6日 · C. 12月5日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-touiban.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vie quotidienne", "Lucerna", "Level A2　流感季　供暖第三周　Saison de la grippe et chauffage")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("流感季来了，怎么防？", 32)
f.byline("Rédaction Lucerna　Niveau de lecture A2")
f.para("每年11月到第二年3月，是流感高发季。11月一到，流感病例开始往上走。今年，三种流感毒株同时活跃，毒株构成更复杂了。")
f.para("截至10月25日那一周，全国流感活动明显抬升，流行毒株以甲流为主。其中，甲型H3N2占甲流阳性样本的67.2%，甲型H1N1的占比上升到了32.8%。")
f.para("中国疾控中心的专家11月18日说：今冬明春，多种呼吸道病原体可能交替或者叠加流行，流感仍然是主要威胁。6月龄及以上、没有接种禁忌的人，应该尽早接种流感疫苗。医务人员、儿童、老年人、慢性病患者，优先接种。")
f.para("先打疫苗，再出门；勤洗手，多通风，少去人多的地方。天冷了，出门戴口罩。发烧了、咳嗽了，先休息，别硬撑着去上学、上班。")
f.gloss("liúgǎn 流感 — la grippe, l'influenza · yìmiáo 疫苗 — un vaccin · jiēzhòng 接种 — se faire vacciner · yùfáng 预防 — prévenir.")
f.head("供暖第三周，南方靠什么过冬", 25)
f.para("11月15日，北方全面开始供暖。现在是供暖第三周，暖气已经热了。可是冷空气还在来：11月26日到28日降温，11月30日前后又来一股。暖气热了，也别忘了开窗通风。")
f.para("南方没有暖气，靠什么过冬？靠空调、电热毯、热水袋，还有热食。天冷吃热的：北方吃饺子、喝羊肉汤，南方吃汤圆、喝热汤。北京讲究：大雪时节涮羊肉。先看预报，再加衣服，南北方都一样。")
f.box("Exemple d'exercice　练习例子", [
    ("流感季：勤洗手，多通风，少去人多的地方。", "serif", False, INK, 20, 1.35),
    ("发烧了、咳嗽了，先休息，别硬撑。", "serif", False, INK, 20, 1.35),
])
f.head("12月1日：世界艾滋病日", 25)
f.para("12月1日星期二，是第39个世界艾滋病日。中国的宣传主题是「健康优先，共建共享，终结艾滋」。联合国今年的主题是「终结艾滋，始于可及」。艾滋病只通过三种途径传播：性接触、血液和母婴。握手、拥抱、一起吃饭，这些日常接触不会感染。高危行为之后，有72小时暴露后预防。想了解检测，可以去当地疾控中心或者医院咨询。")
f.gloss("àizībìng 艾滋病 — sida · chuánbō 传播 — se propager, transmission · jiǎncè 检测 — se faire tester, dépistage.")
f.box("本周生活小日历　Dates de la semaine", [
    ("周二 12月1日 — 世界艾滋病日；四六级准考证9点起打印", "serif", False, INK, 20, 1.35),
    ("周四 12月3日 — 国际残疾人日", "serif", False, INK, 20, 1.35),
    ("周六 12月5日 — 国际志愿者日；世界土壤日", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: frost image + facts + 你呢 (sequential, measured)
ix = COLX[3]
image(p, "frost.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "带霜的红叶。冬天来了，早上能看见白白的霜，出门要加衣服，小心着凉。",
              "Photo: Gerda Arendt — CC0 (Wikimedia Commons)")
facts = ["11月到明年3月 — 流感高发季",
         "67.2% — 甲流里H3N2的占比",
         "72小时 — 暴露后预防",
         "11月15日 — 北方全面供暖"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "你知道吗　Le savais-tu ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？你打过流感疫苗吗？冬天，你怎么保暖？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Tu t'es fait vacciner contre la grippe ? Comment tu te réchauffes en hiver ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Tu t'es fait vacciner contre la grippe ? Comment tu te réchauffes en hiver ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- word strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "冬天词语卡　Mots d'hiver", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Quatre mots pour la saison froide", 20, "sans", False, GREY, anchor="end")
words = [
    ("流感", "liúgǎn · la grippe, l'influenza", "la saison de la grippe est là"),
    ("疫苗", "yìmiáo · un vaccin", "se faire vacciner tôt contre la grippe"),
    ("接种", "jiēzhòng · se faire vacciner", "qui passe en premier ?"),
    ("预防", "yùfáng · prévenir", "se laver les mains, ouvrir les fenêtres"),
]
for i, (t, lab, en) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, en, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 222, "Retiens la phrase : 「天冷了，出门要加衣服。」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 2 et choisis la meilleure réponse.")
e.ex("A2", "单选", "A", "La saison de la grippe va de novembre à mars.",
     "流感高发季是哪几个月？ A. 11月到明年3月 · B. 6月到9月 · C. 全年都一样", size=20, gap=6)
e.ex("A2", "单选", "B", "Trois souches actives en même temps cette année.",
     "今年流感有什么不一样？ A. 只有一种毒株 · B. 三种毒株同时活跃 · C. 没有毒株", size=20, gap=6)
e.ex("A2", "单选", "A", "La H3N2 représente 67,2 % des positifs à la grippe A.",
     "甲流里，H3N2占多少？ A. 67.2% · B. 32.8% · C. 50%", size=20, gap=6)
e.ex("A2", "单选", "A", "D'abord soignants, enfants et personnes âgées.",
     "谁应该优先接种疫苗？ A. 医务人员、儿童、老年人 · B. 只有年轻人 · C. 谁都不用接种", size=20, gap=6)
e.ex("B1", "单选", "C", "Seulement le sexe, le sang et la transmission mère-enfant.",
     "艾滋病通过什么传播？ A. 握手和拥抱 · B. 一起吃饭 · C. 性接触、血液和母婴", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("A2", "完成句子", "流感", "liúgǎn — la grippe ; de novembre à mars, c'est la saison de la grippe.",
     "每年11月到第二年3月，是___高发季。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "疫苗", "yìmiáo — un vaccin ; se faire vacciner tôt contre la grippe.",
     "6月龄以上的人，应该尽早接种流感___。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "72", "72 heures pour la prophylaxie post-exposition.",
     "高危行为之后，有___小时暴露后预防。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "15", "Le chauffage a commencé dans tout le nord le 15 nov.",
     "北方供暖在11月___日全面开始。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "汤圆", "Dans le sud de la Chine, on mange des tāngyuán quand il fait froid.",
     "南方天冷了，吃___、喝热汤。", instr="Compléter", size=20, gap=6)
# Keep the C header with its exercises: if <420px remain in this column
# (header + gloss + first exercise), start the section in the next column
# instead of orphaning the header at the column bottom (W48 D6 fix).
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("C　数字与日期　Nombres", 25)
e.glossline("Réponds avec les dates et les chiffres de la page 2.")
e.ex("A2", "完成句子", "67.2", "La H3N2 représente 67,2 % des positifs à la grippe A.",
     "甲型H3N2占甲流阳性样本的___%。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "32.8", "La H1N1 est montée à 32,8 % des positifs à la grippe A.",
     "甲型H1N1的占比上升到了___%。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "39", "Le 1er déc. est la 39e Journée mondiale du sida.",
     "12月1日是第___个世界艾滋病日。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "3", "Le sida ne se transmet que par trois voies.",
     "艾滋病只通过___种途径传播。", instr="Compléter", size=20, gap=6)
# Keep the D header with its matching set: if <420px remain in this column,
# start the section in the next column (W48 D7 fix).
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("D　词语配对　Appariement", 25)
e.match_set("A2", "词汇配对",
            ["流感", "疫苗", "接种", "预防"],
            ["打一针，不容易生病",
             "冬天容易得的病，会发烧、咳嗽",
             "先想办法，不让病来",
             "去打疫苗这个动作"],
            ["b", "a", "d", "c"],
            ["流感 = la grippe, b", "疫苗 = un vaccin, a", "接种 = se faire vacciner, d", "预防 = prévenir, c"],
            instr="Associe les mots")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-shenghuo.svg")
print("P2 saved, exercises so far:", len(REG))
