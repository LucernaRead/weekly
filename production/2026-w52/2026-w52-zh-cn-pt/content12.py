# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-pt/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P1 头版 (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 9　第9号", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "每周读中文　LÊ CHINÊS A SÉRIO, TODAS AS SEMANAS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月21日—12月27日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "简体中文版　VOL.9　冰雪大世界　冬至　贺岁档", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "给学中文的人的周报 — LÊ A CHINA REAL, EM CHINÊS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 434, "简体中文正文　葡萄牙语讲解 — TEXTO EM CHINÊS SIMPLIFICADO　EXPLICAÇÕES EM PORTUGUÊS", 14, "sans", True, OLIVE)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "冰雪大世界", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "12月16日10时开园，圣诞周迎客。", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "冬至×平安夜×贺岁档", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Dongzhi, véspera de Natal e filmes　ver páginas 2 e 3", 18, "sans", False, GOOSE, anchor="end")
hy = 590
p.text(MX, hy + 26, "头条　Manchete", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "冰雪大世界第28届，12月16日开园", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Redação Lucerna　Nível de leitura A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("第28届哈尔滨冰雪大世界12月16日10时开园，赶在圣诞周迎客。12月16日到23日，标准成人票酬宾特价298元一张；12月24日起恢复328元。")
f.para("今年园区125万平方米，用冰用雪约40万立方米，冰雪建筑超过1000座。门票12月6日上午9点开始预售，可提前买。开园首日和12月21日到27日的入园客流，待官方发布（TO-FILL-1，到期2026-12-28）。")
f.para("今年第一次和迪士尼中国合作，《冰雪奇缘》主题区约2万平方米。主题区正式名称与开放状态待公布（TO-FILL-2，到期2026-12-27）。白天看冰雕，傍晚亮灯——同一座冰城，两种好看。")
f.para("这一周还有冬至：12月22日星期二，北方吃饺子，南方吃汤圆。从冬至开始数九，81天以后，春天就不远了。")
f.para("12月24日星期四是平安夜，25日星期五是圣诞节。在大陆，这两天不是法定假日，照常上班；到了晚上，年轻人送平安果、聚餐、逛市集。")
f.para("电影也热闹：贺岁档从11月27日到12月31日，共35天。截至12月10日，票房破5亿元，观影人次超千万，近70部影片定档。")
f.para("考研初试刚在12月19日到20日结束，考完的人先休息，再等成绩。元旦假期也定了：2027年1月1日星期五到3日星期日放假3天，无调休。")
f.para("这是《Lucerna》简体中文版第9号。每周，我们用简单的中文，带你读真正的中国新闻。欢迎你！")
f.gloss("yíngkè 迎客 — receber visitantes · yùshòu 预售 — pré-venda · shǔjiǔ 数九 — contar os nove períodos de frio · píng'ānguǒ 平安果 — maçã da véspera de Natal.")
f.box("数字看本周　A semana em números", [
    ("Terça-feira, 22 de dezembro — 冬至，北饺子南汤圆", "serif", False, INK, 20, 1.35),
    ("125万平方米 — 冰雪大世界园区", "serif", False, INK, 20, 1.35),
    ("298元 — 12月16日到23日特价票", "serif", False, INK, 20, 1.35),
    ("Quinta-feira, 24 de dezembro — 平安夜；票价恢复328元", "serif", False, INK, 20, 1.35),
    ("35天 — 贺岁档（11月27日—12月31日）", "serif", False, INK, 20, 1.35),
])
f.box("贺岁档片单　Estreias", [
    ("《西游记之真假美猴王》 — 12月5日，国产动画", "serif", False, INK, 20, 1.35),
    ("《偷偷藏不住》 — 12月12日，正在热映", "serif", False, INK, 20, 1.35),
    ("《沙丘3》 — 12月31日，跨年夜", "serif", False, INK, 20, 1.35),
])
f.head("即学即练　Experimenta já", 25)
f.ex("A2", "完成句子", "28", "A 28.ª edição do Mundo de Gelo e Neve de Harbin.", "这是第___届哈尔滨冰雪大世界。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "16", "Abre a 16 de dezembro, às 10h00.", "冰雪大世界12月___日10时开园。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "125", "O parque tem 1,25 milhões de metros quadrados.", "今年园区有___万平方米。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "328", "A partir de 24 de dezembro, volta a 328 yuans.", "12月24日起，标准成人票恢复___元一张。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "22", "O Dongzhi é na terça-feira, 22 de dezembro.", "冬至在12月___日星期二。", instr="Completar", size=20.5, gap=6)
f.ex("A2", "完成句子", "35", "A temporada de filmes de Ano Novo dura 35 dias.", "贺岁档共___天。", instr="Completar", size=20.5, gap=6)
f.end_report()
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 770, fill=BOX)
p.text(gx + 22, gy + 40, "本周日历　Esta semana", 25, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "12月21日—12月27日　21–27 dez.", 22, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "O que acontece esta semana", 19, "sans", False, GREY)
topics = [
    "周一 12月21日 — 本周开始，订元旦的票和房",
    "周二 12月22日 — 冬至：北饺子，南汤圆",
    "周三 12月23日 — CBA：天津主场对深圳",
    "周四 12月24日 — 平安夜；冰雪大世界票价恢复328元",
    "周五 12月25日 — 圣诞节（大陆非假期，照常上班）",
    "周六 12月26日 — 周末：滑雪、看电影、逛市集",
    "周日 12月27日 — 本周最后一天，准备跨年",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
p.para(gx + 22, byy + 12, "Fecho: 14 dez. Abertura: 16 dez., às 10h00.", 18.5, "sans", False, GREY, gw - 44, 1.35)
sy = 1370
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "本期目录　Índice", 24, "sans", True, OLIVE)
som = [
    ("2版", "冬至饺子汤圆，平安夜", "A2→B1"),
    ("3版", "贺岁档国产片，跨年晚会", "A2→B1"),
    ("4版", "滑雪季正热，CBA赛程", "B1"),
    ("5版", "流行语，游戏，新手机", "B1"),
    ("6版", "冰雪经济：算一算", "B2"),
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
p.para(gx, my + 76, "「数九」 shǔjiǔ — contar os nove períodos de frio. 从冬至数81天。", 21.5, "serif", False, INK, gw, 1.4)
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "harbin.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw, "哈尔滨冰雪大世界冰雕（资料图）。冬天去哈尔滨，先穿够衣服，再看冰雪。", "Photo: Garosio33 — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-week")
f2.head("冬至：北饺子南汤圆", 25)
f2.para("12月22日星期二04:50交节，冬至到了。北方包饺子，南方煮汤圆；有的地方喝羊肉汤，有的地方吃赤豆糯米饭。吃一碗热的，冬天就过了一半。", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "快讯　Breves", 24, "sans", True, OLIVE)
brefs = [
    ("冬至", "12月22日星期二，数九开始。（第2版）"),
    ("贺岁档", "截至12月10日票房破5亿元。（第3版）"),
    ("元旦", "2027年1月1日到3日放假3天，无调休。（第7版）"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "闪电问答　Perguntas rápidas", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lê a página 1 e escolhe　答案见第8版", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "单选", "C", "Abre a 16 de dezembro, às 10h00.", "冰雪大世界哪天开园？ A. 12月6日 · B. 12月22日 · C. 12月16日", size=21)
qf.ex("A2", "单选", "A", "O Dongzhi é na terça-feira, 22 de dezembro.", "冬至是哪一天？ A. 12月22日星期二 · B. 12月21日星期一 · C. 12月25日星期五", size=21)
qf.ex("A2", "单选", "B", "328 yuans a partir de 24 de dezembro (298 até 23 de dezembro, inclusive).", "12月24日起标准成人票多少钱？ A. 298元 · B. 328元 · C. 358元", size=21)
qf.ex("A2", "单选", "C", "De 1 a 3 de janeiro, três dias, sem dia de compensação.", "元旦假期几天？ A. 1天 · B. 7天 · C. 3天", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-touiban.svg")
print("P1 saved, exercises so far:", len(REG))
# ================= P2 生活 (A2→B1) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vida", "Lucerna", "Level A2→B1　冬至　平安夜　Dongzhi e véspera de Natal")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("冬至到了：北饺子，南汤圆", 32)
f.byline("Redação Lucerna　Nível de leitura A2 → B1")
f.para("12月22日星期二04:50，冬至交节，农历十一月十四。这一天，北半球白天最短、夜最长；过了冬至，白天一点一点变长。")
f.para("冬至吃什么？北方多吃饺子，南方多吃汤圆。饺子要包，汤圆要煮；一家人围着桌子，边做边吃。有的地方喝羊肉汤，有的地方吃赤豆糯米饭，还有地方吃冬节丸。")
f.para("从冬至开始，人们数九：九天一个“九”，一共九个“九”，81天。数到第九个“九”，天气就暖和了。老人常说：冬至大如年——这一天，要认真过。")
f.para("冬至也是祭扫的日子。上海市民政局提示：12月12日、13日、19日、20日和22日是祭扫高峰，建议错峰出行。去之前，先看交通和天气。")
f.para("冬至的餐桌，也有南北之分：北方饺子多是猪肉白菜、韭菜鸡蛋；南方汤圆有芝麻、花生、豆沙，甜甜的。学习中文的人可以记住一句话：饺子是咸的，汤圆是甜的。")
f.para("这一周出门，记得看天气：冬至前后，北方冷，南方湿冷。围巾、帽子、手套，先准备好，再去逛市集、看冰雪。")
f.gloss("dōngzhì 冬至 — solstício de inverno · tāngyuán 汤圆 — bolinhas de arroz glutinoso · cuòfēng 错峰 — evitar as horas de maior afluência · jìsǎo 祭扫 — visita aos túmulos em memória dos antepassados.")
f.head("平安夜：送一个平安果", 25)
f.para("12月24日星期四是平安夜，25日星期五是圣诞节。在大陆，圣诞节不是法定假日，这两天照常上班、上学。")
f.para("晚上就不一样了：朋友之间送平安果——一个苹果，包得漂漂亮亮的。“平安果”和“平安”同音，送的是祝福。聚餐、灯饰、市集，也是城市里的平安夜。市集的日期各不相同，去之前看主办方公告。")
f.para("冬至以后，元旦就不远了。这一周，很多人开始订元旦的车票和酒店：2027年1月1日星期五到3日星期日放假3天，无调休。想去哈尔滨看冰雪的人，票要早买，房要早订。")
f.para("学习中文的人，这一周可以学三个句子：冬至吃饺子。平安夜送平安果。元旦放假三天。三个句子，三件大事，都在本周。")
f.para("冬至的夜晚最长。吃完饺子、汤圆，早点休息；第二天，白天就开始一点一点变长了。数九的第一天，从一碗热饭开始。")
f.box("Exemplo prático　练习例子", [
    ("冬至吃饺子，也吃汤圆。", "serif", False, INK, 20, 1.35),
    ("平安夜送平安果，送的是平安。", "serif", False, INK, 20, 1.35),
])
f.end_report()
ix = COLX[3]
image(p, "jiaozi.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "饺子皮（资料图）。包饺子之前，先擀皮，再放馅。", "Photo: Fumikas Sagisavas — CC0 (Wikimedia Commons)")
facts = ["12月22日04:50 — 冬至交节（北京时间）", "81天 — 数九：九个“九”", "12月24日 — 平安夜（工作日）", "12月25日 — 圣诞节（大陆非假期）"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "你知道吗　Sabias que…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？冬至你吃饺子还是汤圆？平安夜你送平安果吗？写两句中文寄来。来信持续征集，收到就登。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? No Dongzhi, comes jiaozi ou tangyuan? Na véspera de Natal, ofereces uma maçã da paz? Escreve duas frases em chinês.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? No Dongzhi, comes jiaozi ou tangyuan? Na véspera de Natal, ofereces uma maçã da paz? Escreve duas frases em chinês.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "冬至词语卡　Palavras do Dongzhi", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Quatro palavras para a semana do solstício", 20, "sans", False, GREY, anchor="end")
words = [
    ("冬至", "dōngzhì · solstício de inverno", "Este ano, a 22 de dezembro"),
    ("数九", "shǔjiǔ · contar os noves", "81 dias até à primavera"),
    ("汤圆", "tāngyuán · bolinhas de arroz", "doces, redondas e quentinhas"),
    ("平安果", "píng'ānguǒ · maçã da paz", "presente da véspera de Natal"),
]
for i, (t, lab, en) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, en, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 222, "Memoriza a frase: 「吃一碗热的，冬天就过了一半。」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercícios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　读一读选一选　Lê e escolhe", 25)
e.glossline("Lê a página 2 e escolhe a melhor resposta.")
e.ex("A2", "单选", "B", "Terça-feira, 22 de dezembro, às 04h50, hora de Pequim.", "今年冬至是哪一天？ A. 12月21日 · B. 12月22日 · C. 12月24日", size=20, gap=6)
e.ex("A2", "单选", "A", "Jiaozi no norte, tangyuan no sul.", "冬至吃什么？ A. 北饺子南汤圆 · B. 北汤圆南饺子 · C. 只吃饺子", size=20, gap=6)
e.ex("A2", "单选", "C", "Nove períodos de nove dias: 81 dias.", "数九一共多少天？ A. 9天 · B. 19天 · C. 81天", size=20, gap=6)
e.ex("B1", "单选", "B", "O Natal não é feriado oficial na China continental.", "12月25日在大陆是什么日子？ A. 法定假日 · B. 照常上班的工作日 · C. 元旦假期", size=20, gap=6)
e.ex("A2", "单选", "A", "«Ping'an» (paz) soa como o nome da maçã.", "为什么平安夜送苹果？ A. “平安果”和平安同音 · B. 苹果最便宜 · C. 苹果是红的", size=20, gap=6)
e.head("B　词语填空　Completar", 25)
e.glossline("Completa cada espaço com a palavra certa.")
e.ex("A2", "完成句子", "22", "Dongzhi: terça-feira, 22 de dezembro.", "冬至在12月___日星期二。", instr="Completar", size=20, gap=6)
e.ex("A2", "完成句子", "汤圆", "Tangyuan no sul.", "南方冬至多吃___。", instr="Completar", size=20, gap=6)
e.ex("A2", "完成句子", "81", "81 dias a contar os noves.", "数九一共___天。", instr="Completar", size=20, gap=6)
e.ex("A2", "完成句子", "平安果", "Uma maçã da paz na véspera de Natal.", "平安夜，朋友之间送___。", instr="Completar", size=20, gap=6)
e.ex("B1", "完成句子", "错峰", "Evita as horas de maior afluência na visita aos túmulos.", "祭扫高峰，建议___出行。", instr="Completar", size=20, gap=6)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1; e.y = e.top
e.head("C　数字与日期　Números e datas", 25)
e.glossline("Responde com datas e números da página 2.")
e.ex("A2", "完成句子", "04:50", "O momento do solstício é às 04h50, hora de Pequim.", "冬至交节在北京时间___。", instr="Completar", size=20, gap=6)
e.ex("A2", "完成句子", "九", "Nove dias em cada período.", "数九：___天一个“九”。", instr="Completar", size=20, gap=6)
e.ex("A2", "完成句子", "24", "A véspera de Natal é a 24 de dezembro.", "平安夜在12月___日星期四。", instr="Completar", size=20, gap=6)
e.ex("B1", "完成句子", "十四", "Dia 14 do 11.º mês lunar.", "冬至是农历十一月___。", instr="Completar", size=20, gap=6)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1; e.y = e.top
e.head("D　词语配对　Liga as palavras", 25)
e.match_set("A2", "词汇配对", ["冬至", "数九", "汤圆", "错峰"],
    ["避开人最多的时候", "白天最短、夜最长的一天", "圆圆的、甜甜的糯米团子", "从冬至数81天"],
    ["b", "d", "c", "a"],
    ["Dongzhi, b", "contar os noves, d", "tangyuan, c", "evitar as horas de maior afluência, a"],
    instr="Relacionar")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-shenghuo.svg")
print("P2 saved, exercises so far:", len(REG))
