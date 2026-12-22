# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-pt/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P1 头版 (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 10　第10号", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "每周读中文　LÊ CHINÊS A SÉRIO, TODAS AS SEMANAS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月28日—2027年1月3日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "简体中文版　VOL.10　跨年夜　元旦假　晚会", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "给学中文的人的周报 — LÊ A CHINA REAL, EM CHINÊS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 434, "简体中文正文　葡萄牙语讲解 — TEXTO EM CHINÊS SIMPLIFICADO　EXPLICAÇÕES EM PORTUGUÊS", 14, "sans", True, OLIVE)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "跨年夜在路上", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "12月31日星期四，全国很多人都在路上。", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "南北两头热×元旦三天假", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Norte: gelo, sul: calor　vê as páginas 2 e 6", 18, "sans", False, GOOSE, anchor="end")
hy = 590
p.text(MX, hy + 26, "头条　Manchete", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "跨年夜全国在路上，南北两头热", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Redação Lucerna　Nível de leitura A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("12月31日星期四是跨年夜，全国很多人都在路上。12月17日，这一天的火车票开售，北京到石家庄、温州到杭州、深圳到厦门等线路，部分车次上午就售罄了。")
f.para("飞机也热：同程数据显示，12月31日出发的机票预订热度比上月增长超过225%，“95后”和“00后”占四成多。飞往广州的热度涨337%，飞往哈尔滨涨325%，南北两头热。")
f.para("美团口径不同：12月31日机票预订量比去年同期约多10%；18时以后出发的人里，75%计划在零点以前到达。看数字，先看平台，再看口径。")
f.para("跨年夜以后是元旦假期：2027年1月1日星期五到3日星期日放假3天，无调休。请12月28日到31日四天年假，就能连休9天。")
f.para("12月31日晚上，跨年晚会一场接一场：B站“最美的夜”19:30播出。电影院里，《活久久》和《沙丘3》也在这一天上映。")
f.para("去北方的人看冰雪，去南方的人过暖冬；还有人去一座城，听一场跨年演唱会。在火车上、飞机上跨过零点，也是跨年。")
f.para("假期一共多少人出行，要等官方发布（TO-FILL-1，到期2027-01-04）。预订热度不是实际客流，不能提前写成结果。")
f.para("这是《Lucerna》简体中文版第10号。每周，我们用简单的中文，带你读真正的中国新闻。新年快乐，欢迎你！")
f.gloss("kuàniányè 跨年夜 — noite de passagem de ano · shòuqìng 售罄 — esgotado · pīnjià 拼假 — juntar férias aos feriados · língdiǎn 零点 — meia-noite.")
f.box("数字看本周　A semana em números", [
    ("31 de dez., quinta-feira — 跨年夜，火车票12月17日开售", "serif", False, INK, 20, 1.35),
    ("超过225% — 同程口径机票预订热度月环比增长", "serif", False, INK, 20, 1.35),
    ("337% / 325% — 飞广州 / 飞哈尔滨热度增长", "serif", False, INK, 20, 1.35),
    ("1 a 3 de jan. — 元旦放假3天，无调休", "serif", False, INK, 20, 1.35),
    ("9天 — 请12月28—31日四天年假，连休9天", "serif", False, INK, 20, 1.35),
])
f.box("跨年夜片单　A 31 de dezembro", [
    ("《活久久》 — 12月31日上映，国产片", "serif", False, INK, 20, 1.35),
    ("《沙丘3》 — 12月31日上映，跨年夜", "serif", False, INK, 20, 1.35),
    ("B站“最美的夜” — 12月31日19:30播出", "serif", False, INK, 20, 1.35),
])
f.head("即学即练　Experimenta já", 25)
f.ex("A2", "完成句子", "31", "A passagem de ano é quinta-feira, 31 de dezembro.", "跨年夜在12月___日星期四。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "17", "Os bilhetes de comboio foram postos à venda a 17 de dezembro.", "12月31日的火车票12月___日开售。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "225", "Interesse em reservas de voos mais de 225% acima do mês anterior (Tongcheng).", "同程口径，机票预订热度增长超过___%。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "337", "Voos para Guangzhou mais 337%.", "飞往广州的机票预订热度涨___%。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "3", "Três dias, de 1 a 3 de janeiro.", "元旦放假___天。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "9", "Quatro dias de férias fazem nove dias de descanso.", "请四天年假，能连休___天。", instr="Completar", size=20.5, gap=6)
f.end_report()
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 770, fill=BOX)
p.text(gx + 22, gy + 40, "本周日历　Esta semana", 25, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "12月28日—1月3日　28 dez. – 3 jan.", 22, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "O que acontece esta semana", 19, "sans", False, GREY)
topics = [
    "周一 12月28日 — 本周开始，拼假的人出发",
    "周二 12月29日 — 跨年夜倒数两天，先锁房再抢票",
    "周三 12月30日 — 晚会、演唱会最后准备",
    "周四 12月31日 — 跨年夜：晚会，零点倒数",
    "周五 1月1日 — 元旦假期第一天，全国新年登高",
    "周六 1月2日 — 元旦假期第二天，CBA多场比赛",
    "周日 1月3日 — 假期最后一天，很多人返程",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
p.para(gx + 22, byy + 12, "Fecho da edição: 21 de dezembro.", 18.5, "sans", False, GREY, gw - 44, 1.35)
sy = 1370
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "本期目录　Índice", 24, "sans", True, OLIVE)
som = [
    ("2版", "请四休九，上海新年第一游", "A2→B1"),
    ("3版", "跨年晚会，贺岁档收官", "A2→B1"),
    ("4版", "新年登高，CBA跨年赛程", "B1"),
    ("5版", "年度字词，听歌报告", "B1"),
    ("6版", "跨年出行：读图表", "B2"),
    ("7版", "词语精讲", "A2→B2"),
    ("8版", "测验与答案", "全部"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 18, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40
my = 1710
p.text(gx, my + 24, "本周词　Palavra da semana", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.para(gx, my + 76, "「拼假」 pīnjià — juntar dias de férias aos feriados. 请四天，休九天。", 21.5, "serif", False, INK, gw, 1.4)
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "fireworks.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw, "烟花（资料图）。跨年夜的零点，很多人一起倒数：十、九、八……", "Photo: Warren Tobias — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-week")
f2.head("元旦三天假，无调休", 25)
f2.para("2027年1月1日星期五到3日星期日放假3天，无调休。1月4日星期一返岗。假期不长，拼假的人把假期拼长了。", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "快讯　Notícias breves", 24, "sans", True, OLIVE)
brefs = [
    ("年度字词", "12月21日揭晓：年度字“智”，年度词“词元”。（第5版）"),
    ("贺岁档", "截至12月17日，档期票房超10亿元。（第3版）"),
    ("登高", "1月1日全国新年登高，主会场在北京昌平、浙江江山。（第4版）"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "闪电问答　Teste-relâmpago", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lê a página 1 e escolhe　答案见第8版", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "单选", "C", "Quinta-feira, 31 de dezembro.", "跨年夜是哪一天？ A. 12月28日 · B. 1月1日 · C. 12月31日星期四", size=21)
qf.ex("A2", "单选", "A", "Guangzhou mais 337%, Harbin mais 325% (Tongcheng).", "哪座城市机票热度涨得更多？ A. 广州 · B. 哈尔滨 · C. 一样多", size=21)
qf.ex("A2", "单选", "B", "De 1 a 3 de janeiro, três dias, sem dia de compensação.", "元旦假期几天？ A. 1天 · B. 3天 · C. 7天", size=21)
qf.ex("A2", "单选", "C", "31 de dezembro: Huojiujiu e Duna 3.", "12月31日上映的是哪两部？ A. 两部动画 · B. 两部演唱会电影 · C. 《活久久》和《沙丘3》", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-touiban.svg")
print("P1 saved, exercises so far:", len(REG))
# ================= P2 生活 (A2→B1) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vida", "Lucerna", "Level A2→B1　拼假　元旦　Férias, feriados e Xangai")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("请四天假，休九天", 32)
f.byline("Redação Lucerna　Nível de leitura A2 → B1")
f.para("2027年元旦，1月1日星期五到3日星期日放假3天，无调休。假期只有3天，可是很多人有9天：请12月28日星期一到31日星期四四天年假，前接12月26日、27日周末，后接元旦3天，一共9天。")
f.para("这叫拼假：把年假和假期拼在一起。拼假的人，12月26日就出发；不拼假的人，12月31日下班以后再赶路。跨年夜的火车票12月17日开售，部分车次上午就售罄，候补的人不少。")
f.para("开车的人要注意：元旦假期高速公路不实行免费通行。7座及以下小客车免费，只在春节、清明、劳动、国庆四个假期。出发之前，先算好过路费和时间。")
f.para("1月4日星期一返岗。假期最后一天1月3日星期日，很多人返程，车站和机场会很忙。回程票，也要早买。")
f.para("拼假不是人人都能拼：年假要先请，工作要先安排。能拼的人去远方，不能拼的人，在自己的城市跨年，也很好。")
f.para("这一周的生活词：抢票、候补、拼假、倒数、零点、返程。六个词，就是很多人的跨年夜。")
f.para("候补也要有耐心：票卖完了，先候补，等有人退票。候补不到，就换一班车、换一天走。跨年夜在路上的人多，行程留一点余地，心里就不慌。")
f.para("不拼假的人也有自己的跨年：12月31日下班以后，在自己的城市看晚会、听演唱会、吃一顿好的。零点倒数，在哪里都一样热闹。")
f.gloss("pīnjià 拼假 — juntar férias aos feriados · hòubǔ 候补 — lista de espera (bilhetes) · fǎnchéng 返程 — viagem de regresso · fǎngǎng 返岗 — voltar ao trabalho.")
f.head("上海：新年第一游", 25)
f.para("上海准备了“新年第一游”：市文旅局说，截至12月1日，已准备文旅产品917项，其中活动430项、营业性演出487项。430加487，正好917。")
f.para("徐汇西岸有非遗民俗灯会，滨江有冰场演艺和巡游快闪；宝山有跨年仪式，普陀上海西站有“抵沪即游”。到上海的人，下车就能开始玩。")
f.para("1月1日元旦，上海有东方明珠登高、佘山登高，还有上海国际赛车场迎新跑。新年的第一天，先登高，先跑一跑。")
f.para("学习中文的人，这一周可以学三个句子：我请四天假，连休九天。跨年夜我们一起倒数。1月4日返岗。三个句子，都是这一周的生活。")
f.para("假期不长也不短：3天是假期，9天是拼出来的假期。怎么过，先想清楚，再买票。")
f.para("上海的跨年夜还有灯会和巡游：徐汇西岸非遗民俗灯会先亮起来，滨江冰场有演艺。活动多，先选一两个，别贪多；人多的地方，提前到，慢慢走。")
f.para("元旦第一天登高的人也多：东方明珠登高、佘山登高、迎新跑，都是“新年第一”的活动。第一天动一动，一年都有劲。")
f.para("假期安排也要留白：9天里，天天排满，人会累；3天里，天天在家，人会闷。先定一两件大事，其他时间慢慢过，假期才像假期。")
f.para("跨年夜的城市有灯会、晚会、演唱会，也有安静的家。热闹和安静，都是跨年；选自己喜欢的，就是最好的。")
f.para("上海西站“抵沪即游”也方便：下火车不用先去酒店放行李，车站边上就能开始玩。跨年夜到上海的人，时间一点都不浪费。")
f.para("宝山跨年仪式、徐汇西岸灯会、滨江冰场演艺，一座城市三个地方，选离自己近的去。人多的活动，提前看交通，地铁比开车省心。")
f.box("Exemplo prático　练习例子", [
    ("我请四天年假，连休九天。", "serif", False, INK, 20, 1.35),
    ("跨年夜零点，我们一起倒数。", "serif", False, INK, 20, 1.35),
])
f.end_report()
ix = COLX[3]
image(p, "shanghai.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "上海陆家嘴夜景（资料图）。上海准备了917项文旅产品迎新年。", "Photo: Larry Qian — CC0 (Wikimedia Commons)")
facts = ["1月1—3日 — 元旦放假3天，无调休", "9天 — 请12月28—31日四天年假连休", "917项 — 上海文旅产品（430+487）", "1月4日星期一 — 返岗"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "你知道吗　Sabias que…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？你拼假吗？跨年夜你在哪里？写两句中文寄来。来信持续征集，收到就登。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Vais juntar dias de férias aos feriados? Onde vais estar à meia-noite? Escreve duas frases em chinês.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Vais juntar dias de férias aos feriados? Onde vais estar à meia-noite? Escreve duas frases em chinês.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "跨年词语卡　Palavras da passagem de ano", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Quatro palavras para a semana da passagem de ano", 20, "sans", False, GREY, anchor="end")
words = [
    ("拼假", "pīnjià · juntar férias aos feriados", "quatro dias fazem nove"),
    ("候补", "hòubǔ · lista de espera de bilhetes", "ainda sem bilhete, espera"),
    ("倒数", "dàoshǔ · contagem decrescente", "dez, nove, oito…"),
    ("返程", "fǎnchéng · viagem de regresso", "regresso a casa a 3 de janeiro"),
]
for i, (t, lab, en) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, en, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 222, "Memoriza a frase: 「请四天假，休九天。」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercícios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　读一读选一选　Lê e escolhe", 25)
e.glossline("Lê a página 2 e escolhe a melhor resposta.")
e.ex("A2", "单选", "B", "De 1 a 3 de janeiro, três dias, sem dia de compensação.", "元旦假期是哪几天？ A. 12月31日—1月2日 · B. 1月1日—3日 · C. 1月4日—6日", size=20, gap=10)
e.ex("A2", "单选", "A", "De 28 a 31 de dezembro, quatro dias de férias anuais.", "拼假要请哪四天？ A. 12月28—31日 · B. 1月1—4日 · C. 12月24—27日", size=20, gap=10)
e.ex("A2", "单选", "C", "2 + 4 + 3 = 9 dias.", "拼假一共连休几天？ A. 3天 · B. 7天 · C. 9天", size=20, gap=10)
e.ex("B1", "单选", "B", "Sem portagens gratuitas no Ano Novo.", "元旦假期高速公路免费吗？ A. 免费 · B. 不实行免费通行 · C. 只免一天", size=20, gap=10)
e.ex("A2", "单选", "A", "430 atividades + 487 espetáculos = 917.", "上海准备了多少项文旅产品？ A. 917项 · B. 430项 · C. 487项", size=20, gap=10)
e.head("B　词语填空　Completar", 25)
e.glossline("Completa cada espaço com a palavra certa.")
e.ex("A2", "完成句子", "拼假", "Juntar dias de férias aos feriados.", "把年假和假期拼在一起，叫___。", instr="Completar", size=20, gap=10)
e.ex("A2", "完成句子", "候补", "Lista de espera de bilhetes.", "票卖完了，先___，等有人退票。", instr="Completar", size=20, gap=10)
e.ex("A2", "完成句子", "倒数", "Contagem decrescente até à meia-noite.", "零点以前，大家一起___：十、九、八……", instr="Completar", size=20, gap=10)
e.ex("A2", "完成句子", "返程", "A viagem de regresso.", "1月3日，很多人___回家。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "返岗", "Regresso ao trabalho a 4 de janeiro.", "1月4日星期一___上班。", instr="Completar", size=20, gap=10)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1; e.y = e.top
e.head("C　数字与日期　Números e datas", 25)
e.glossline("Responde com datas e números da página 2.")
e.ex("A2", "完成句子", "917", "917 propostas em Xangai.", "上海文旅产品共___项。", instr="Completar", size=20, gap=10)
e.ex("A2", "完成句子", "487", "487 espetáculos.", "其中营业性演出___项。", instr="Completar", size=20, gap=10)
e.ex("A2", "完成句子", "4", "Regresso ao trabalho a 4 de janeiro.", "1月___日星期一返岗。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "四", "Quatro feriados por ano com portagens gratuitas.", "高速免费只在春节、清明、劳动、国庆___个假期。", instr="Completar", size=20, gap=10)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1; e.y = e.top
e.head("D　词语配对　Liga as palavras", 25)
e.match_set("A2", "词汇配对", ["拼假", "候补", "倒数", "返程"],
    ["回家的那一程", "把年假和假期拼在一起", "十、九、八地数", "没票先排队等"],
    ["b", "d", "c", "a"],
    ["juntar férias, b", "lista de espera, d", "contagem decrescente, c", "viagem de regresso, a"],
    instr="Relacionar")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-shenghuo.svg")
print("P2 saved, exercises so far:", len(REG))
