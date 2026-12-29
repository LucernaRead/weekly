# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-fr/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P3 文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Culture", "Lucerna", "Niveau A2→B1　新片　春节档　Nouveaux films et Fête du Printemps")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("1月8日新片到，春节档在路上", 32)
f.byline("Rédaction Lucerna　Niveau de lecture A2 → B1")
f.para("1月8日星期五，电影院有新片：《明天，会更好》上映，导演陈可辛，主演有周迅、王骁。同一天还有《天使的守望》和动画片《匿名玩家》。片单以片方和影院排片为准。")
f.para("1月9日星期六，《绿茵追梦者》上映，讲足球和追梦。周末看电影，先看排片，再买票；热门场次，座位要早选。")
f.para("上期的跨年夜已经过去：B站“最美的夜”12月31日19:30播出，各台晚会和演唱会同夜开场。最终节目单和官宣嘉宾，见补填框，不用网传名单。")
f.para("贺岁档也收官了：11月27日到12月31日共35天，央视口径截至12月17日票房超10亿元，影片超70部。最终票房和首日票房，要等公布，见补填框。")
f.para("12月31日上映的《活久久》和《沙丘3》这一周是否还在放映，以各影院排片为准，见补填框核实。没赶上跨年夜的人，周末先查排片，再补看。")
f.para("上期我们预告过跨年夜的片单。这一期，片单换成1月的新片：先买票，再约朋友，看完一起吃一顿热的。")
f.para("看电影学中文：上映、排片、选座、散场。四个词，电影院里全用得上。听不懂全部没关系，看懂故事，就够了。")
f.para("年度总票房也有一组数字：央视口径截至12月17日，年度总票房超332亿元。最终数字，要等公布以后再写，不提前猜。")
f.gloss("shàngyìng 上映 — sortir en salles · páipiàn 排片 — programmation des séances · xuǎnzuò 选座 — choisir ses places · shōuguān 收官 — se terminer, clore.")
f.para("新片看什么？看故事，看演员，也看和谁一起看。《明天，会更好》这个片名，先就是一句好话：明天，会更好。")
f.para("片名学中文：《明天，会更好》《绿茵追梦者》《匿名玩家》。三个片名，三种故事，读一读，就记住三个词。")
f.para("票房数字要等公布（见补填框）。看数字，先看日期和口径，和第6版说的一样。")
f.para("新片、老片、春节档，三种电影时间：新片这一周看，老片周末补，春节档2月看。选哪一种，都要先买票、先约人、先看时间。")
f.head("春节档先看一眼", 25)
f.para("下一个大档期是春节档：《流浪地球3（上）》已定档2027年2月6日星期六，大年初一上映。春节假期2月5日到13日，共9天。现在只是预告，票房以后再说。")
f.para("从小寒到大年初一，中国人的冬天，一个节日接一个节日。先过好这一周，再想下一场。")
f.end_report()
f.para("1月8日的三部新片，一部讲明天，一部讲守望，一部是动画。想看哪一部，先看故事介绍，再看时间，别只看片名。")
f.para("看时间要看具体的场：同一部电影，不同影院排片不同。时间表排好，晚饭早点吃，路上留一点余地，别迟到。")
f.para("电影散场以后，街上都是人：有人去吃夜宵，有人赶末班车，有人边走边聊剧情。冬天的夜晚，电影院门口最热闹。")
f.para("学习中文的人，看电影可以学三句：这部电影几点上映？我想选中间的座位。散场以后一起吃饭。三句说完，你就能约朋友看电影。")
f.para("跨年晚会的回放还在手机和电脑上。错过12月31日的人，这一周补看：歌还是那些歌，倒数还是那个倒数。")
f.para("演唱会城市汕头、清远、深圳、南宁，跨年夜都热闹过。这一周，城市安静下来，电影院接棒，继续热闹。")
f.para("贺岁档超70部影片，从11月27日到12月31日共35天。收官以后，新片一周一周来。选片先看时间，再看和谁一起看。")
ix = COLX[3]
image(p, "popcorn.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "Pop-corn (photo d'archive). Pour un nouveau film le week-end : d'abord le billet, puis le pop-corn.", "Photo : ViajeroExtraviado — CC0 (Wikimedia Commons)")
facts = ["1月8日 — 《明天，会更好》等三部新片", "1月9日 — 《绿茵追梦者》上映", "超10亿元 — 贺岁档票房（截至12月17日）", "2月6日 — 《流浪地球3（上）》定档"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "文化小日历　Dates culture", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["TO-FILL-2（到期2027-01-04）：各台跨年晚会最终节目单与官宣嘉宾。网传名单禁用。", "TO-FILL-3（到期2027-01-04）：贺岁档最终票房与《活久久》《沙丘3》首日票房，及两片本周是否仍在放映（以影院排片核实）。不得预写。"]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　À compléter", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？这一周你看新片吗？你想看哪一部？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous ? Verrez-vous un nouveau film cette semaine ? Lequel ? Écrivez deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et vous ? Verrez-vous un nouveau film cette semaine ? Lequel ? Écrivez deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lisez la page 3 et choisissez la meilleure réponse.")
e.ex("A2", "单选", "A", "Vendredi 8 janv.", "《明天，会更好》哪天上映？ A. 1月8日星期五 · B. 1月9日 · C. 2月6日", size=20, gap=26)
e.ex("A2", "单选", "C", "Plus d'1 milliard de yuans au 17 déc. (CCTV).", "截至12月17日，贺岁档票房多少？ A. 超1亿元 · B. 超5亿元 · C. 超10亿元", size=20, gap=26)
e.ex("B1", "单选", "B", "Chen Kexin.", "《明天，会更好》的导演是谁？ A. 周迅 · B. 陈可辛 · C. 王骁", size=20, gap=26)
e.ex("A2", "单选", "B", "Samedi 9 janv.", "《绿茵追梦者》哪一天上映？ A. 1月8日 · B. 1月9日星期六 · C. 2月6日", size=20, gap=26)
e.ex("B1", "单选", "B", "Attendre les chiffres officiels.", "贺岁档最终票房，要信谁？ A. 网传数字 · B. 官方公布 · C. 评论区", size=20, gap=26)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Complétez chaque blanc avec le bon mot.")
e.ex("A2", "完成句子", "8", "Vendredi 8 janv.", "《明天，会更好》1月___日上映。", instr="Complétez", size=20, gap=26)
e.ex("A2", "完成句子", "10", "Plus d'1 milliard de yuans.", "截至12月17日，贺岁档票房超___亿元。", instr="Complétez", size=20, gap=26)
e.ex("A2", "完成句子", "70", "Plus de 70 films.", "贺岁档影片超___部。", instr="Complétez", size=20, gap=26)
e.ex("A2", "完成句子", "匿名玩家", "Un film d'animation le 8 janv.", "1月8日上映的动画片叫《___》。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "周迅", "Zhou Xun y joue.", "《明天，会更好》主演有___、王骁。", instr="Complétez", size=20, gap=26)
e.head("C　数字与日期　Chiffres et dates", 25)
e.glossline("Répondez avec les dates et chiffres de la page 3.")
e.ex("A2", "完成句子", "31", "31 déc.", "贺岁档到12月___日收官。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "35", "35 jours, du 27 nov. au 31 déc.", "贺岁档从11月27日到12月31日共___天。", instr="Complétez", size=20, gap=26)
e.ex("A2", "完成句子", "6", "6 févr., jour du Nouvel An lunaire.", "《流浪地球3（上）》定档2月___日。", instr="Complétez", size=20, gap=26)
e.ex("A2", "完成句子", "9", "Neuf jours, du 5 au 13 févr.", "春节假期2月5日到13日共___天。", instr="Complétez", size=20, gap=26)
e.head("D　词语配对　Apparier", 25)
e.match_set("A2", "词汇配对", ["上映", "排片", "选座", "收官"],
    ["档期结束、收尾", "电影开始放映", "影院安排场次", "挑一个座位"],
    ["b", "c", "d", "a"],
    ["sortir en salles, b", "programmation des séances, c", "choisir ses places, d", "se terminer, a"],
    instr="Appariez les mots")
e.end_report()
rbx = COLX[3]
p.rect(rbx, ey + 56, CW, 560, fill=BOX)
p.text(rbx + 22, ey + 96, "本版复盘　Bilan", 24, "sans", True, OLIVE)
rev = ["1月8日 — 三部新片上映", "先买票，再约朋友", "超10亿元 — 贺岁档票房（12月17日）", "最终票房，要等公布", "Dites-le : 明天，会更好。"]
ryy = ey + 130
for t in rev:
    ryy = p.para(rbx + 22, ryy + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 14
p.foot(3)
p.save(f"{OUT}/p3-wenhua.svg")
print("P3 saved, exercises so far:", len(REG))
# ================= P4 体育 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("体育　Sport", "Lucerna", "Niveau B1　CBA　冰雪　CBA et glace")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("CBA一周多场，冰雪正热", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B1")
f.para("1月4日星期一19:35，CBA常规赛五场比赛同夜开打：宁波对深圳、北控对同曦、福建对广东、吉林对浙江金牛、天津对辽宁。返岗第一天晚上，球赛先到。")
f.para("1月5日星期二，北京对广州、新疆对山西；1月8日星期五，辽宁对浙江广厦。对阵以CBA官方赛程为准，比分赛后补填，不提前猜。")
f.para("上期的跨年赛程也密：12月31日、1月1日、1月2日都有比赛。那些比分和官方对阵复核，见补填框。这一周，常规赛继续，第二阶段打到2月1日。")
f.para("北方冰雪正热：1月5日星期二，第43届哈尔滨国际冰雪节开幕。冰雪大世界第28届12月16日开园，园区125万平方米，成人票328元。")
f.para("看冰雪之前，先看天气，再穿对衣服。冰雕好看，风也认真；帽子手套穿够，安全第一，照片第二。")
f.para("看CBA学中文：主场、客场、篮板、三分球。返岗第一周看球，下班以后有比赛，日子就不闷。")
f.para("1月1日全国新年登高已经举行，主题是“登高逐梦，扬帆起航”，主会场在北京昌平、浙江江山。实际参与人数，见补填框。")
f.para("冰雪大世界用冰用雪约40万立方米，冰雪建筑很多。白天看冰雕，傍晚亮灯；开幕这一周人多，门票和保暖衣服都要早准备。")
f.gloss("zhǔchǎng 主场 — terrain à domicile · kèchǎng 客场 — terrain adverse · duìzhèn 对阵 — une affiche, un match · kāimù 开幕 — ouvrir, ouverture.")
f.para("冬天的体育，不只有篮球：冰雪大世界里有冰雕，公园里有冰场。动一动，暖一暖，冬天就不难过。")
f.end_report()
f.para("看球的人里，有老球迷，也有第一次看球的新朋友。主场热闹，客场安静；三分球进了，全场一起喊。")
f.para("CBA这一周赛程密：1月4日五场，1月5日有北京对广州，1月8日辽宁对浙江广厦。看球的人，下班以后不缺比赛。")
f.para("冰雪节开幕这一周，人会很多：白天看冰雕，傍晚看亮灯，晚上早点回酒店。保暖衣服穿够，手套帽子戴好，冷才不怕。")
f.para("上期预告的冰雪节，这一期开幕了。预告变新闻，就是这样：先说日期，再等那一天真的来。")
ly = 1210
p.text(MX, ly + 26, "本周赛程　Le sport cette semaine (heure de Pékin)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
sched = [
    "1月4日星期一：CBA五场19:35，福建对广东、天津对辽宁",
    "1月5日星期二：小寒，冰雪节开幕；CBA北京对广州、新疆对山西",
    "1月6日星期三：CBA常规赛进行中，对阵以官方为准",
    "1月7日星期四：天猫年货节开售，晚上看球",
    "1月8日星期五：CBA辽宁对浙江广厦；新片上映",
    "1月9日星期六：周末看冰雪，补看新片",
    "1月10日星期日：周末最后一天，早点休息",
]
syy = ly + 72
for s_ in sched:
    syy = p.para(MX, syy + 22, s_, 22, "serif", False, INK, 1323, 1.4) + 6
p.para(MX, syy + 14, "Affiches à confirmer selon le calendrier officiel de la CBA. Les scores sont complétés après les matchs, jamais devinés.", 20.5, "serif", False, GREY, 1323, 1.4)
ix = COLX[3]
image(p, "mountain.jpg", ix, 200, 180, 240)
cy3 = max(440, caption(p, ix + 194, 200, CW - 194, "Montagne (photo d'archive). En montagne l'hiver : d'abord la météo, puis le départ.", "Photo : Galen Crout — CC0 (Wikimedia Commons)"))
facts = ["1月4日19:35 — CBA五场比赛", "1月5日 — 第43届冰雪节开幕", "1月8日 — 辽宁对浙江广厦", "2月1日 — CBA第二阶段结束"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "体育小日历　Dates sport", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["TO-FILL-4（到期2027-01-10）：CBA跨年与本周官方对阵复核与赛后比分。", "TO-FILL-5（到期2027-01-04）：全国新年登高实际参与人数与主会场实况。不得预写。"]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　À compléter", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
my3 = ay3 + th + 26
mwords = [("主场", "zhǔchǎng — terrain à domicile."), ("对阵", "duìzhèn — une affiche, un match."), ("开幕", "kāimù — ouverture.")]
mh = 62 + sum(len(wrap(m[0] + " " + m[1], "serif", False, 21.5, CW - 44)) * 30.5 + 14 for m in mwords) + 30
p.rect(ix, my3, CW, mh, fill=BOX)
yy3 = my3 + 16
p.text(ix + 22, yy3 + 26, "看比赛的中文　Mots du match", 24, "sans", True, OLIVE)
yy3 += 52
for w_, d_ in mwords:
    yy3 = p.para(ix + 22, yy3 + 21, w_ + " " + d_, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = my3 + mh + 26
etvous = "你呢？这一周你看CBA吗？你想去看冰雪吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous ? Regarderez-vous la CBA cette semaine ? Iriez-vous voir la glace ? Écrivez deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et vous ? Regarderez-vous la CBA cette semaine ? Iriez-vous voir la glace ? Écrivez deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)
ey = 1780
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lisez la page 4 et choisissez la meilleure réponse.")
e.ex("B1", "单选", "A", "Lundi 4 janv., 19 h 35.", "CBA五场比赛什么时候开打？ A. 1月4日19:35 · B. 1月5日19:35 · C. 1月8日19:35", size=20, gap=10)
e.ex("B1", "单选", "C", "Fujian contre Guangdong.", "1月4日有哪一场？ A. 北京对广州 · B. 辽宁对广厦 · C. 福建对广东", size=20, gap=10)
e.ex("B1", "单选", "A", "Pékin contre Guangzhou le 5 janv.", "1月5日CBA有哪一场？ A. 北京对广州 · B. 福建对广东 · C. 天津对辽宁", size=20, gap=10)
e.ex("B1", "单选", "C", "Cinq matchs le 4 janv.", "1月4日CBA共几场？ A. 2场 · B. 4场 · C. 5场", size=20, gap=10)
e.ex("B1", "单选", "B", "Attendre les affiches et comptes rendus officiels.", "CBA比分怎么办？ A. 先猜一个 · B. 等官方公布后补填 · C. 不写了", size=20, gap=10)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Complétez chaque blanc avec le bon mot.")
e.ex("B1", "完成句子", "开幕", "Le festival ouvre le 5 janv.", "1月5日，冰雪节___。", instr="Complétez", size=20, gap=10)
e.ex("B1", "完成句子", "广东", "Fujian contre Guangdong.", "1月4日，福建对___。", instr="Complétez", size=20, gap=10)
e.ex("B1", "完成句子", "广州", "Pékin contre Guangzhou le 5 janv.", "1月5日，北京对___。", instr="Complétez", size=20, gap=10)
e.ex("B1", "完成句子", "328", "328 yuans depuis le 24 déc.", "冰雪大世界成人票___元。", instr="Complétez", size=20, gap=10)
e.ex("B1", "完成句子", "冰雪节", "Le Festival de glace et de neige ouvre le 5 janv.", "1月5日，哈尔滨国际___开幕。", instr="Complétez", size=20, gap=10)
e.head("C　读赛程　Lire le calendrier", 25)
e.glossline("Lisez le calendrier page 4.")
e.ex("B1", "完成句子", "4", "Lundi 4 janv.", "福建对广东在1月___日星期一。", instr="Complétez", size=20, gap=10)
e.ex("B1", "完成句子", "43", "La 43e édition du festival.", "哈尔滨国际冰雪节今年是第___届。", instr="Complétez", size=20, gap=10)
e.ex("B1", "完成句子", "28", "Le 28e Monde de glace et de neige.", "冰雪大世界今年是第___届。", instr="Complétez", size=20, gap=10)
e.ex("B1", "完成句子", "125", "1,25 million de mètres carrés.", "冰雪大世界园区___万平方米。", instr="Complétez", size=20, gap=10)
e.head("D　词语配对　Apparier", 25)
e.match_set("B1", "词汇配对", ["主场", "客场", "对阵", "开幕"],
    ["活动正式开始", "自己城市的球场", "去别人城市比赛", "两支球队相遇"],
    ["b", "c", "d", "a"],
    ["terrain à domicile, b", "terrain adverse, c", "affiche, d", "ouverture, a"],
    instr="Appariez les mots")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-tiyu.svg")
print("P4 saved, exercises so far:", len(REG))
