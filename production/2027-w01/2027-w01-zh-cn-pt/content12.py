# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-pt/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P1 头版 (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 11　第11号", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "每周读中文　CHINÊS REAL, TODAS AS SEMANAS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2027年1月4日—1月10日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "简体中文版　VOL.11　小寒　冰雪节　年货", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "给学中文的人的周报 — A CHINA REAL, EM CHINÊS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 434, "简体中文正文 — TEXTOS EM CHINÊS SIMPLIFICADO　EXPLICAÇÕES EM PORTUGUÊS", 14, "sans", True, OLIVE)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "小寒遇上冰雪节", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "1月5日星期二是小寒，哈尔滨开门迎客。", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "冰雪节开幕×年货节开售", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Festival do gelo: págs. 1 e 4　Ano Novo: págs. 2 e 6", 18, "sans", False, GOOSE, anchor="end")
hy = 590
p.text(MX, hy + 26, "头条　Manchete", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "小寒遇上冰雪节，哈尔滨开门迎客", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Redação da Lucerna　Nível de leitura A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("1月5日星期二是小寒。这一天，第43届哈尔滨国际冰雪节开幕，主会场在冰雪大世界。冰雪大世界第28届12月16日已经开园，冰雪节开幕，冬天最热闹的一周开始了。")
f.para("小寒是二十四节气里的第23个，意思是天气冷了，还没到最冷。老话说“小寒大寒，冷成冰团”。小寒以后十天是腊八，1月15日星期五；再过五天是大寒，1月20日星期三。")
f.para("冰雪大世界园区125万平方米，用冰用雪约40万立方米，成人票12月24日起328元。白天看冰雕，傍晚看亮灯。开幕这一天人多不多，要等官方发布，不能提前写。")
f.para("这一周也是返岗第一周：元旦假期1月1日到3日共3天，1月4日星期一返岗。假期结束，年货节开始：天猫年货节1月7日星期四现货开售，一直卖到1月31日。")
f.para("1月8日星期五是腊月初一。按15天预售期推算，春运首日1月22日的火车票这一天开售；除夕2月5日的票，1月22日开售。推算不是公告，以12306为准。")
f.para("北方看冰雪，南方买年货，球场里CBA一周多场比赛，电影院里1月8日有新片。返岗第一周，一点也不安静。")
f.para("元旦假期一共多少人出行，要等官方发布（TO-FILL-1，到期2027-01-04）。预订热度不是实际客流，上期说过，这期还是一样。")
f.para("这是《Lucerna》简体中文版第11号。每周，我们用简单的中文，带你读真正的中国新闻。穿暖一点，欢迎你！")
f.gloss("xiǎohán 小寒 — Frio Menor · bīngxuě jié 冰雪节 — festival do gelo · niánhuò 年货 — produtos de Ano Novo · fǎngǎng 返岗 — volta ao trabalho.")
f.box("数字看本周　A semana em cifras", [
    ("5 jan., terça — 小寒，第43届冰雪节开幕", "serif", False, INK, 20, 1.35),
    ("125万平方米 — 冰雪大世界园区", "serif", False, INK, 20, 1.35),
    ("328元 — 冰雪大世界成人票（12月24日起）", "serif", False, INK, 20, 1.35),
    ("7 jan., quinta — 天猫年货节现货开售", "serif", False, INK, 20, 1.35),
    ("8 jan., sexta — 腊月初一，推算春运票开售", "serif", False, INK, 20, 1.35),
])
f.box("本周三件事　Três coisas", [
    ("冰雪节 — 1月5日开幕，哈尔滨", "serif", False, INK, 20, 1.35),
    ("年货节 — 天猫1月7日，京东1月14日", "serif", False, INK, 20, 1.35),
    ("新片 — 1月8日《明天，会更好》等", "serif", False, INK, 20, 1.35),
])
f.head("即学即练　Pratique agora", 25)
f.ex("A2", "完成句子", "5", "Frio Menor: terça, 5 de jan.", "小寒在1月___日星期二。", instr="Complete o espaço", size=20.5, gap=6)
f.ex("A2", "完成句子", "43", "43.º festival de Harbin: 5 de jan.", "哈尔滨国际冰雪节今年是第___届。", instr="Complete o espaço", size=20.5, gap=6)
f.ex("A2", "完成句子", "125", "1,25 milhões de metros quadrados.", "冰雪大世界园区___万平方米。", instr="Complete o espaço", size=20.5, gap=6)
f.ex("A2", "完成句子", "328", "328 yuans desde 24 de dez.", "冰雪大世界成人票___元。", instr="Complete o espaço", size=20.5, gap=6)
f.ex("A2", "完成句子", "7", "A Tmall começa a 7 de jan.", "天猫年货节1月___日现货开售。", instr="Complete o espaço", size=20.5, gap=6)
f.ex("A2", "完成句子", "4", "Volta ao trabalho: segunda, 4 jan.", "1月___日星期一返岗。", instr="Complete o espaço", size=20.5, gap=6)
f.end_report()
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 770, fill=BOX)
p.text(gx + 22, gy + 40, "本周日历　Esta semana", 25, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "1月4日—1月10日　4–10 de janeiro", 22, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "O que acontece esta semana", 19, "sans", False, GREY)
topics = [
    "周一 1月4日 — 返岗第一天，CBA五场比赛",
    "周二 1月5日 — 小寒，冰雪节开幕",
    "周三 1月6日 — 天猫新年焕新最后一天",
    "周四 1月7日 — 天猫年货节现货开售",
    "周五 1月8日 — 腊月初一，新片上映",
    "周六 1月9日 — 《绿茵追梦者》上映",
    "周日 1月10日 — 周末看冰雪，买年货",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
p.para(gx + 22, byy + 12, "Fecho: 28 de dez.", 18.5, "sans", False, GREY, gw - 44, 1.35)
sy = 1370
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "本期目录　Índice", 24, "sans", True, OLIVE)
som = [
    ("2版", "返岗第一周，买年货", "A2→B1"),
    ("3版", "新片到，春节档在路上", "A2→B1"),
    ("4版", "CBA一周，冰雪正热", "B1"),
    ("5版", "祈愿截止，听歌报告", "B1"),
    ("6版", "年货节：满减算账", "B2"),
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
p.para(gx, my + 76, "「年货」 niánhuò — produtos para o Ano Novo. 过年以前，先买年货。", 21.5, "serif", False, INK, gw, 1.4)
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "fireworks.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw, "Fogos de artifício (foto de arquivo). Na abertura do festival, as esculturas de gelo acendem-se e os fogos sobem.", "Foto: Warren Tobias — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-week")
f2.head("返岗第一周", 25)
f2.para("元旦假期3天结束，1月4日星期一返岗。这一周先排工作，再排生活：小寒保暖，年货列单，春运的票先看日历。", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "快讯　Breves", 24, "sans", True, OLIVE)
brefs = [
    ("祈愿截止", "《原神》上半祈愿1月5日17:59截止。（第5版）"),
    ("新片", "1月8日《明天，会更好》等新片上映。（第3版）"),
    ("CBA", "1月4日19:35五场比赛，福建对广东。（第4版）"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "闪电问答　Questionário rápido", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Leia a página 1 e escolha　答案见第8版", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "单选", "C", "Terça, 5 de jan.", "小寒是哪一天？ A. 1月4日 · B. 1月7日 · C. 1月5日星期二", size=21)
qf.ex("A2", "单选", "A", "Harbin, 5 de jan.", "冰雪节在哪里开幕？ A. 哈尔滨 · B. 上海 · C. 广州", size=21)
qf.ex("A2", "单选", "B", "Quinta, 7 de jan.", "天猫年货节哪天现货开售？ A. 1月4日 · B. 1月7日 · C. 1月14日", size=21)
qf.ex("A2", "单选", "C", "8 de jan.: estreias de cinema.", "1月8日上映的是哪一部？ A. 《沙丘3》 · B. 《流浪地球3（上）》 · C. 《明天，会更好》", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-touiban.svg")
print("P1 saved, exercises so far:", len(REG))
# ================= P2 生活 (A2→B1) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vida", "Lucerna", "Nível A2→B1　返岗　年货　Volta ao trabalho e Ano Novo")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("返岗第一周，先把日子排好", 32)
f.byline("Redação da Lucerna　Nível de leitura A2 → B1")
f.para("元旦假期1月1日星期五到3日星期日共3天，无调休。1月4日星期一返岗，新年第一个完整工作周开始。假期刚结束，工作先排好，生活也要排好：这一周有小寒，有年货节，还有春运的票要看日历。")
f.para("1月5日星期二是小寒。老话说“小寒大寒，冷成冰团”：小寒不是最冷，可是冷得认真。帽子、手套、围巾，先穿够，再出门；热水喝够，觉睡够，返岗第一周别感冒。")
f.para("买年货的人看日期：天猫年货节1月7日星期四现货开售，卖到1月31日；京东年货节1月14日星期四20:00开售，卖到2月13日。同一句“年货节”，平台不同，日期不同。")
f.para("快手年货节1月上旬开启，主题是“好年货 真省钱”。买之前先列单：吃的、穿的、送人的，分开写。单子列好，钱花在哪里，心里有数。")
f.para("1月8日星期五是腊月初一，农历腊月开始。腊八在1月15日星期五，那天喝腊八粥。从腊月开始，中国人的冬天，就向着春节走了。")
f.para("这一周的生活词：返岗、小寒、年货、腊月、满减、候补。六个词，就是返岗第一周。")
f.para("春运的票先看日历：12306预售期15天，含乘车日。按惯例推算，春运首日1月22日的票1月8日开售；除夕2月5日的票1月22日开售。推算不是公告，以12306为准。")
f.para("学生票和京沪线还有预约的办法，规则和普通票不一样。自己是哪一种，先看清楚，再定闹钟。票没抢到，先候补，等有人退票。")
f.gloss("fǎngǎng 返岗 — volta ao trabalho · xiǎohán 小寒 — Frio Menor · niánhuò 年货 — produtos de Ano Novo · làyuè 腊月 — décimo segundo mês lunar.")
f.head("年货先列单，再下单", 25)
f.para("年货买什么？先想家里缺什么，再想送人送什么。吃的看日期，穿的看尺码，送人的看心意。先列单，再下单，不容易买重，也不容易买错。")
f.para("满减也要算清楚：京东跨店满减每满200元减30元。满200减30，满400减60。减的钱要凑满才有，不是每件都便宜。第6版慢慢算。")
f.para("春节假期2月5日到13日共9天，1月31日和2月14日调休上班。回家的人先定日子，再买票；留下来的人，年货也一样要买。")
f.para("学习中文的人，这一周可以学三个句子：1月4日返岗。1月5日是小寒。过年以前，先买年货。三个句子，都是这一周的生活。")
f.para("返岗第一周不长也不短：五天工作，两天周末。怎么过，先想清楚，再开始。")
f.para("周末1月9日、10日，可以去看冰雪，也可以去买年货。北方的人去哈尔滨，南方的人逛年货大街。冷有冷的热闹，暖有暖的热闹。")
f.para("小寒这一周，吃的也要暖：热汤、热粥、热水。腊八还没到，先喝一碗热粥，胃暖了，人就不怕冷了。")
f.para("工作安排也要留白：返岗第一周，天天排满，人会累；什么都不排，年货和票又会晚。先定一两件大事，其他时间慢慢过。")
f.para("年货节的城市有大街小巷的年货，也有手机里的年货节。线下看得见，线上送到家。选自己方便的，就是最好的。")
f.para("寄年货回家的人也多：东西先寄，人后走，路上轻松。地址写清楚，电话留对，快递才找得到家。")
f.para("天猫1月7日开售，京东1月14日开售，快手1月上旬开启。三个平台三个日期，先看自己常用哪一个，别记错日子。")
f.box("Exemplo de prática　练习例子", [
    ("1月4日返岗，1月5日小寒。", "serif", False, INK, 20, 1.35),
    ("过年以前，先买年货。", "serif", False, INK, 20, 1.35),
])
f.end_report()
ix = COLX[3]
image(p, "shanghai.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "Lujiazui, Xangai, à noite (foto de arquivo). Começam as vendas de Ano Novo e a cidade também se anima.", "Foto: Larry Qian — CC0 (Wikimedia Commons)")
facts = ["1月4日星期一 — 返岗第一天", "1月5日星期二 — 小寒，冰雪节开幕", "1月7日星期四 — 天猫年货节开售", "1月8日星期五 — 腊月初一"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "你知道吗　Sabia?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "你呢？返岗第一周，你买年货吗？你怕冷吗？写两句中文寄来。来信持续征集，收到就登。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E você? Compra produtos de Ano Novo esta semana? O frio incomoda-o? Escreva duas frases em chinês.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E você?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E você? Compra produtos de Ano Novo esta semana? O frio incomoda-o? Escreva duas frases em chinês.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "本周词语卡　Palavras da semana", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Quatro palavras para a primeira semana", 20, "sans", False, GREY, anchor="end")
words = [
    ("返岗", "fǎngǎng · volta ao trabalho", "Segunda, 4 de jan."),
    ("小寒", "xiǎohán · Frio Menor", "frio, não o mais frio"),
    ("年货", "niánhuò · produtos de Ano Novo", "comprar antes da festa"),
    ("腊月", "làyuè · décimo segundo mês lunar", "começa a 8 de jan."),
]
for i, (t, lab, en) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, en, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 222, "Lembre-se da frase: 「过年以前，先买年货。」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercícios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na pág. 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　读一读选一选　Leia e escolha", 25)
e.glossline("Leia a página 2 e escolha a melhor resposta.")
e.ex("A2", "单选", "B", "Segunda, 4 de jan.", "哪一天返岗？ A. 1月1日 · B. 1月4日星期一 · C. 1月7日", size=20, gap=10)
e.ex("A2", "单选", "A", "Terça, 5 de jan.", "小寒是哪一天？ A. 1月5日星期二 · B. 1月8日 · C. 1月15日", size=20, gap=10)
e.ex("A2", "单选", "C", "De 7 a 31 de jan.", "天猫年货节卖到哪一天？ A. 1月7日 · B. 1月14日 · C. 1月31日", size=20, gap=10)
e.ex("B1", "单选", "B", "A JD começa a 14 de jan. às 20:00.", "京东年货节什么时候开售？ A. 1月7日 · B. 1月14日20:00 · C. 1月31日", size=20, gap=10)
e.ex("A2", "单选", "A", "Sexta, 8 de jan.", "腊月初一是哪一天？ A. 1月8日星期五 · B. 1月5日 · C. 1月15日", size=20, gap=10)
e.head("B　词语填空　Complete", 25)
e.glossline("Complete cada espaço com a palavra certa.")
e.ex("A2", "完成句子", "返岗", "Volta ao trabalho.", "假期结束，回到工作岗位，叫___。", instr="Complete", size=20, gap=10)
e.ex("A2", "完成句子", "小寒", "Frio Menor.", "1月5日的节气叫___。", instr="Complete", size=20, gap=10)
e.ex("A2", "完成句子", "年货", "Produtos de Ano Novo.", "过年以前买的东西，叫___。", instr="Complete", size=20, gap=10)
e.ex("A2", "完成句子", "腊月", "O décimo segundo mês lunar.", "1月8日，农历___开始。", instr="Complete", size=20, gap=10)
e.ex("B1", "完成句子", "候补", "Lista de espera de bilhetes.", "票没抢到，先___，等有人退票。", instr="Complete", size=20, gap=10)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1; e.y = e.top
e.head("C　数字与日期　Números", 25)
e.glossline("Responda com datas e números da página 2.")
e.ex("A2", "完成句子", "7", "A Tmall começa a 7 de jan.", "天猫年货节1月___日开售。", instr="Complete", size=20, gap=10)
e.ex("A2", "完成句子", "14", "A JD começa a 14 de jan.", "京东年货节1月___日开售。", instr="Complete", size=20, gap=10)
e.ex("A2", "完成句子", "15", "Laba a 15 de jan.", "腊八在1月___日星期五。", instr="Complete", size=20, gap=10)
e.ex("B1", "完成句子", "15", "Pré-venda de 15 dias.", "12306预售期___天，含乘车日。", instr="Complete", size=20, gap=10)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1; e.y = e.top
e.head("D　词语配对　Associe", 25)
e.match_set("A2", "词汇配对", ["返岗", "小寒", "年货", "腊月"],
    ["农历十二月", "回到工作岗位", "1月5日的节气", "过年以前买的东西"],
    ["b", "c", "d", "a"],
    ["volta ao trabalho, b", "Frio Menor, c", "produtos de Ano Novo, d", "décimo segundo mês lunar, a"],
    instr="Associe as palavras")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-shenghuo.svg")
print("P2 saved, exercises so far:", len(REG))
