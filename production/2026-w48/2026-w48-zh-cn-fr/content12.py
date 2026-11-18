# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · 头版 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 5　第5号", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "每周读中文　LIRE DU VRAI CHINOIS, CHAQUE SEMAINE", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年11月23日—29日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "简体中文版　VOL.5　BLG夺冠　天冷了　黑五", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "给学中文的人的周报 — LIRE LA VRAIE CHINE, EN CHINOIS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
# pairing badge: which text, which explanation language, which reader
# (left-aligned so it clears the moth centred on the masthead rule)
p.text(MX, 434, "TEXTE CHINOIS　EXPLICATIONS EN FRANÇAIS", 14, "sans", True, OLIVE)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "BLG赢了，拿了冠军", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "11月15日凌晨3点，纽约巴克莱中心，BLG 3比1胜GEN。", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "S16决赛×供暖", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "La finale & le chauffage　voir pages 2 et 4", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "头条　À la une", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "BLG让一追三，第一次拿冠军", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Rédaction Lucerna　Niveau de lecture A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("S16总决赛打完了。11月15日星期日凌晨3点，在纽约的巴克莱中心，BLG 3比1打赢了GEN，拿了冠军。这是BLG第一次拿S赛冠军，也是LPL的第四座冠军奖杯。")
f.para("决赛是BO5，五局三胜。BLG先输了一局，再连赢三局：第一局输了，第二局、第三局、第四局都赢了。最后，现场的大屏幕上打出了“2026 WORLD CHAMPION”。")
f.para("BLG的中单Knight拿了总决赛最有价值选手。BLG在一届比赛里打赢了四支韩国队：瑞士轮打赢HLE，八强打赢DK，半决赛打赢T1，决赛打赢GEN。")
f.para("上一次LPL拿冠军，是2021年的EDG。从那一天到11月15日，过去了1834天，五年了。GEN是LCK的一号种子，瑞士轮3胜0负，八强、半决赛都是3比0，只在决赛输了。")
f.para("这一周还有三件大事：北方开始供暖了，11月15日全面开始；11月27日星期五是黑五，买进口货的人最多；11月29日星期日，广州的粤剧周闭幕，菊会正开着。")
f.para("这是《Lucerna》简体中文版第5号。每周，我们用简单的中文，带你读真正的中国新闻。欢迎你！")
f.gloss("guànjūn 冠军 — le champion, le vainqueur · bànjuésài 半决赛 — la demi-finale · juésài 决赛 — la finale, le dernier match · gōngnuǎn 供暖 — le chauffage central.")
f.box("数字看本周　Chiffres de la semaine", [
    ("15 nov., 03:00 — la finale S16 : BLG 3-1 GEN", "serif", False, INK, 20, 1.35),
    ("15 nov. — le chauffage commence dans tout le nord", "serif", False, INK, 20, 1.35),
    ("27 nov., vendredi — Black Friday", "serif", False, INK, 20, 1.35),
    ("29 nov., dimanche — 粤剧周 se termine, 菊会 à Guangzhou", "serif", False, INK, 20, 1.35),
])
f.head("即学即练　Essaie tout de suite", 25)
f.ex("A2", "完成句子", "GEN", "BLG a battu GEN 3-1 en finale S16.",
     "决赛，BLG 3比1打赢了___。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "三", "BLG a perdu la première partie, puis en a gagné trois de suite.",
     "BLG先输一局，再连赢___局。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "一", "C'est le premier titre S赛 de BLG.",
     "这是BLG第___次拿S赛冠军。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "2021", "Le dernier titre LPL avant celui-ci, c'était EDG en 2021.",
     "上一次LPL拿冠军，是___年的EDG。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "15", "Le chauffage a commencé dans tout le nord le 15 nov.",
     "北方供暖在11月___日全面开始。", instr="Compléter la phrase", size=20.5, gap=6)
f.ex("A2", "完成句子", "27", "Black Friday, c'est le 27 nov., un vendredi.",
     "黑五在11月___日星期五。", instr="Compléter la phrase", size=20.5, gap=6)
f.end_report()

# ---- this-week calendar box (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "本周日历　Cette semaine", 25, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "11月23日—29日　23–29 nov.", 22, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Ce qui se passe cette semaine", 19, "sans", False, GREY)
topics = [
    "周一 11月23日 — 黑五正式期开始",
    "周五 11月27日 — 黑色星期五",
    "周六 11月28日 — 吉林新雪季开板仪式",
    "周日 11月29日 — 粤剧周闭幕，菊会正开着",
    "11月15日 — 北方全面供暖（已开始）",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
p.para(gx + 22, byy + 12, "Bouclage : 16 nov. La finale S16 (15 nov.) est un résultat complet. Toutes les heures sont heure de Pékin.", 18.5, "sans", False, GREY, gw - 44, 1.35)

# ---- contents (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "本期目录　Sommaire", 24, "sans", True, OLIVE)
som = [
    ("2版", "冬天来了，怎么保暖", "A2"),
    ("3版", "广州粤剧周与菊会", "A2→B1"),
    ("4版", "S16决赛：BLG赢了", "B1"),
    ("5版", "黑五，怎么买", "B1"),
    ("6版", "暖气从哪里来", "B2"),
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
p.para(gx, my + 76, "「冠军」 guànjūn — le champion, le vainqueur. 谁拿了冠军？BLG拿了冠军。", 21.5, "serif", False, INK, gw, 1.4)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "lanparty.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "一起打游戏的老照片（2003年，法国）。今天看比赛，更多人是在网上一起看直播。",
        "Photo : Syced — CC0 (Wikimedia Commons)")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-week")
f2.head("冠军之后，看什么", 25)
f2.para("决赛打完了，冠军是BLG。想再看一遍的人，可以去看决赛的回放；想学中文的人，可以把“冠军”这个词记下来。", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "快讯　Brèves", 24, "sans", True, OLIVE)
brefs = [
    ("S16", "决赛打完：BLG 3比1胜GEN，拿了冠军。（第4版）"),
    ("供暖", "北方供暖11月15日全面开始。（第2版）"),
    ("黑五", "11月27日是黑五，买进口货的人最多。（第5版）"),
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
qf.ex("A2", "单选", "A", "BLG a battu GEN 3-1 en finale S16.",
      "决赛，谁赢了？ A. BLG · B. GEN · C. T1", size=21)
qf.ex("A2", "单选", "A", "Le score de la finale : BLG 3-1 GEN.",
      "决赛的比分是多少？ A. 3比1 · B. 3比0 · C. 2比1", size=21)
qf.ex("A2", "单选", "A", "Le chauffage a commencé dans tout le nord le 15 nov.",
      "北方供暖哪天全面开始？ A. 11月15日 · B. 11月22日 · C. 11月29日", size=21)
qf.ex("A2", "单选", "A", "Black Friday, c'est le 27 nov., un vendredi.",
      "黑五在哪天？ A. 11月27日 · B. 11月30日 · C. 11月23日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-touiban.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vie quotidienne", "Lucerna", "Level A2　天冷了　暖气热了　Le chauffage est en route, jours d'hiver")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("供暖来了，冬天怎么过", 32)
f.byline("Rédaction Lucerna　Niveau de lecture A2")
f.para("11月15日，北方全面开始供暖。北京、天津、石家庄、济南、郑州，从这一天的零点起，暖气开始热起来。家里暖和了，冬天就好过了。")
f.para("可是，天气还在变冷。11月15日到18日，两股冷空气一个接一个来，中东部大部地区降温6到10℃，有的地方降温超过12℃。降温之后，很多地方的气温是今年下半年以来最低的。")
f.para("气象部门说：今年冬天，全国气温总体偏高，可是寒潮来得比往年多一点，冷一阵、暖一阵，变化很大。冬天来了，先看天气预报，再加衣服，别着凉。")
f.para("暖气来了，也有一个新问题：暖气病。屋里太热、太干，又不开窗，人会口干、皮肤痒、鼻子堵、咳嗽。怎么办？每天喝够1.5到2升水，多吃水果和蔬菜；每天开窗两三次，上午9点到11点，或者下午2点到4点，每次开半小时以上。")
f.para("暖气不热，也别急着打电话。先自己看一看：暖气片的阀门开全了吗？手柄和管子平行，就是开了；一半凉、一半热，可能是里面有气，打开顶上的排气阀，把气放出来，等热水流出来，再关上。")
f.para("天津的供热面积有6.29亿平方米，供热管网有3.89万公里长。保定有49万户人家，家里都暖和了。冬天来了，先把家里弄暖和，再出门。")
f.gloss("gōngnuǎn 供暖 — le chauffage central · nuǎnqì 暖气 — le chauffage, un radiateur · háncháo 寒潮 — une vague de froid · bǎonuǎn 保暖 — se tenir au chaud.")
f.head("小雪之后，怎么穿", 25)
f.para("小雪是11月22日，冬天的第2个节气。小雪之后，天气更冷了。北方有暖气，家里暖和；南方没有暖气，出门要多穿一件，晚上睡觉盖好被子。天冷了，先看天气预报，再决定穿什么。")
f.box("Exemple d'exercice　练习例子", [
    ("暖气片一半凉、一半热，先开排气阀，把气放出来。", "serif", False, INK, 20, 1.35),
    ("每天开窗两三次，每次开半小时以上。", "serif", False, INK, 20, 1.35),
])
f.head("天冷了，吃什么好", 25)
f.para("天冷的时候，吃点热的，喝点热的，身体暖和。北方吃饺子、喝羊肉汤，南方吃汤圆、喝热汤，都是冬天里的热饭。")
f.para("11月下旬，日子一天比一天短。天黑得早，更要早点睡觉，别熬夜。")
f.gloss("yángròutāng 羊肉汤 — soupe de mouton · rètāng 热汤 — soupe chaude · áoyè 熬夜 — veiller tard.")
f.box("本周生活小日历　Dates de la semaine", [
    ("周五 11月27日 — 黑色星期五", "serif", False, INK, 20, 1.35),
    ("周六 11月28日 — 吉林新雪季开板仪式", "serif", False, INK, 20, 1.35),
    ("周日 11月29日 — 粤剧周闭幕，菊会正开着", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: frost image + facts + 你呢 (sequential, measured)
ix = COLX[3]
image(p, "frost.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "带霜的红叶。冬天来了，早上能看见白白的霜，出门要加衣服。",
              "Photo : Gerda Arendt — CC0 (Wikimedia Commons)")
facts = ["11月15日 — 北方全面供暖",
         "降温6到10℃ — 两股冷空气",
         "每天喝水 — 1.5到2升",
         "开窗通风 — 每天两三次"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "你知道吗　Le savais-tu ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？你住的地方有暖气吗？冬天，你怎么保暖？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Chez toi, il y a le chauffage ? Comment tu te tiens au chaud en hiver ? Écris deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et toi ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Chez toi, il y a le chauffage ? Comment tu te tiens au chaud en hiver ? Écris deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- word strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "冬天词语卡　Mots d'hiver", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Quatre mots pour la saison froide", 20, "sans", False, GREY, anchor="end")
words = [
    ("供暖", "gōngnuǎn · chauffage central", "le chauffage est en route dans le nord"),
    ("暖气", "nuǎnqì · chauffage, un radiateur", "le radiateur est chaud maintenant"),
    ("寒潮", "háncháo · une vague de froid", "une vague de froid arrive"),
    ("保暖", "bǎonuǎn · se tenir au chaud", "mets plus de vêtements, tiens-toi au chaud"),
]
for i, (t, lab, en) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, en, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 222, "Retiens la phrase : 「暖气来了，家里暖和了。」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lis la page 2 et choisis la meilleure réponse.")
e.ex("A2", "单选", "A", "Le chauffage a commencé dans tout le nord le 15 nov.",
     "北方供暖哪天全面开始？ A. 11月15日 · B. 11月22日 · C. 11月29日", size=20, gap=6)
e.ex("A2", "单选", "A", "L'air froid fait baisser la température de 6 à 10℃.",
     "两股冷空气来了，降温多少？ A. 6到10℃ · B. 1到2℃ · C. 20到30℃", size=20, gap=6)
e.ex("A2", "单选", "B", "Bois assez d'eau et aère la maison.",
     "暖气病来了，怎么办？ A. 不开窗，不喝水 · B. 多喝水，多开窗 · C. 多穿一件，不开窗", size=20, gap=6)
e.ex("B1", "单选", "A", "Vanne : poignée parallèle au tuyau = ouverte.",
     "暖气不热，先看什么？ A. 暖气片的阀门 · B. 电影票 · C. 取件码", size=20, gap=6)
e.ex("A2", "单选", "A", "Tianjin : 629 millions de mètres carrés chauffés.",
     "天津的供热面积是多少？ A. 6.29亿平方米 · B. 3.89万公里 · C. 49万户", size=20, gap=6)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Remplis chaque blanc avec le bon mot.")
e.ex("A2", "完成句子", "供暖", "gōngnuǎn — le chauffage central commence le 15 nov.",
     "11月15日，北方全面开始___。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "暖气", "nuǎnqì — le radiateur ; vérifie d'abord la vanne.",
     "___不热，先看阀门开全了吗。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "寒潮", "háncháo — une vague de froid fait baisser la température.",
     "___来了，天气更冷了。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "1.5", "Bois 1,5 à 2 litres d'eau par jour.",
     "每天喝水___到2升。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "6.29", "La surface chauffée de Tianjin est de 6.29亿平方米.",
     "天津的供热面积是___亿平方米。", instr="Compléter", size=20, gap=6)
# Keep the C header with its exercises: if <420px remain in this column
# (header + gloss + first exercise), start the section in the next column
# instead of orphaning the header at the column bottom (D-fr-5, round-2
# proof: header at col 2 bottom y=2442.225, items 21-24 at col 3 top).
# Same 420px column guard as the core D6 fix (content12.py).
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("C　数字与日期　Nombres", 25)
e.glossline("Réponds avec les dates et les chiffres de la page 2.")
e.ex("A2", "完成句子", "6", "La température baisse de 6 à 10℃.",
     "降温___到10℃。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "10", "La température baisse de 6 à 10℃.",
     "降温6到___℃。", instr="Compléter", size=20, gap=6)
e.ex("B1", "完成句子", "12", "Par endroits, la baisse dépasse 12℃.",
     "有的地方降温超过___℃。", instr="Compléter", size=20, gap=6)
e.ex("A2", "完成句子", "49", "Baoding compte 490 000 foyers chauffés.",
     "保定有___万户人家，家里都暖和了。", instr="Compléter", size=20, gap=6)
# Keep the D header with its matching set: if <420px remain in this column
# (header + match_set ~= 413px), start the section in the next column
# instead of orphaning the header at the column bottom (D-fr-6: header at
# col 3 bottom y=2245, items 25-28 at col 4 top). match_set draws nothing
# before its own height check, but the header is drawn before match_set
# is called, so the guard must run here, before e.head.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("D　词语配对　Appariement", 25)
e.match_set("A2", "词汇配对",
            ["供暖", "暖气", "寒潮", "保暖"],
            ["天冷了，多穿衣服，别冻着",
             "很冷的空气来了，气温一下子降下来",
             "家里热起来的办法，北方冬天用的",
             "屋里发热的东西，摸一摸是热的"],
            ["c", "d", "b", "a"],
            ["供暖 = chauffage central, c", "暖气 = chauffage, un radiateur, d", "寒潮 = une vague de froid, b", "保暖 = se tenir au chaud, a"],
            instr="Associe les mots")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-shenghuo.svg")
print("P2 saved, exercises so far:", len(REG))
