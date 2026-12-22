# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-pt/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P3 文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Cultura", "Lucerna", "Level A2→B1　跨年晚会　贺岁档　Galas e filmes")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("跨年夜：晚会、演唱会、电影", 32)
f.byline("Redação Lucerna　Nível de leitura A2 → B1")
f.para("12月31日星期四晚上，跨年晚会同夜开场。B站“2026最美的夜”跨年晚会19:30播出；年度BGM投票结果是周深的《如约》，官方说收到的音源信号有4.3万份。")
f.para("电视台也忙：湖南卫视、芒果TV跨年定于12月31日在广州南沙大湾区文化体育中心体育场，阵容还没有官宣；浙江卫视定档12月31日在衢州。嘉宾名单，要等官宣，网传名单别轻信。")
f.para("演唱会也在多座城市同夜开唱：陈楚生在汕头，王源在清远，周深12月31日21:00在南宁广西体育中心，汪苏泷在深圳。想听歌的人，先锁房，再抢票。")
f.para("为什么先锁房？美团数据显示，北京五棵松周边3公里酒店12月31日异地预订比去年同期多677%。演唱会还没开，酒店先热了。")
f.para("电影院里是贺岁档收官：贺岁档从11月27日到12月31日，央视口径截至12月17日，档期票房超10亿元，影片超70部。12月31日，国产片《活久久》上映，《沙丘3》也在这一天上映。")
f.para("上期我们预告过：跨年夜《沙丘3》来了。这一天真的到了——先买票，再约朋友，散场以后一起倒数。")
f.para("酒店数字还有一组：去哪儿口径，昆明、深圳大运等商圈酒店预订比去年同期增约13倍。演唱会开在哪里，哪里的酒店先热——先锁房，再抢票，不是玩笑，是经验。")
f.para("贺岁档的另一组数字：央视口径截至12月17日，年度总票房超332亿元。一年快结束了，电影院里的人，还是很多。")
f.gloss("wǎnhuì 晚会 — gala · guānxuān 官宣 — anúncio oficial · suǒfáng 锁房 — reservar o quarto · shōuguān 收官 — encerrar.")
f.para("跨年晚会看什么？看歌，看舞，也看倒计时。23:59，全场一起数：十、九、八……零点一到，新年快乐！这句中文，全世界都听得懂。")
f.para("看晚会学中文：播出、官宣、阵容、倒数、零点。听不懂全部没关系，听懂“新年快乐”，就够了。")
f.para("贺岁档的最终票房，要等收官以后公布（见补填框）。看数字，先看日期和口径，和第6版说的一样。")
f.para("晚会、演唱会、电影，三种跨年夜：晚会在电视和手机上，演唱会在体育场里，电影在电影院里。选哪一种，都要先买票、先约人、先看时间。")
f.head("春节档先看一眼", 25)
f.para("跨年以后，下一个大档期是春节档：《流浪地球3（上）》已定档2027年2月6日星期六，大年初一上映。春节假期2月5日到13日，共9天。现在只是预告，票房以后再说。")
f.para("从跨年夜到大年初一，中国人的冬天，一个节日接一个节日。先过好这一夜，再想下一场。")
f.end_report()
f.para("演唱会城市还有汕头、清远、深圳、南宁：南方的冬天不冷，跨年夜在体育场里听歌，不用穿太厚。去南方过暖冬，和去北方看冰雪，正好是南北两头热。")
f.para("看时间要看具体的场：B站晚会19:30播出，周深南宁演唱会21:00开唱；其他晚会和演唱会的时间，以各自官宣为准。时间表排好，晚饭早点吃，路上留一点余地。")
f.para("电影散场以后，街上都是人：有人去吃夜宵，有人赶末班车，有人站在广场上等倒数。跨年夜的城市，半夜还醒着。")
f.para("学习中文的人，跨年夜可以学三句：新年快乐！我们一起倒数。先锁房，再抢票。三句说完，你就懂了这一夜。")
f.para("湖南卫视、芒果TV在广州南沙，浙江卫视在衢州，B站在手机和电脑上。晚会不在一座城市，观众却在同一夜：零点倒数。")
f.para("演唱会也一样：汕头、清远、深圳、南宁，四座城市同夜开唱。粉丝去一座城，住一晚酒店，吃一顿当地饭——演唱会带热一座城，就是这样。")
f.para("贺岁档超70部影片，从11月27日到12月31日共35天，跨年夜还有《活久久》和《沙丘3》。选片先看时间，再看和谁一起看。")
ix = COLX[3]
image(p, "popcorn.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "爆米花（资料图）。跨年夜看电影，先买票，再买爆米花。", "Photo: ViajeroExtraviado — CC0 (Wikimedia Commons)")
facts = ["12月31日19:30 — B站“最美的夜”播出", "4.3万份 — 年度BGM音源信号", "超10亿元 — 贺岁档票房（截至12月17日）", "2月6日 — 《流浪地球3（上）》定档"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "文化小日历　Datas da cultura", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["TO-FILL-2（到期2026-12-31）：各台跨年晚会最终节目单与官宣嘉宾。网传名单禁用。", "TO-FILL-3（到期2027-01-01）：贺岁档最终票房与《活久久》《沙丘3》首日票房。不得预写。"]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　A completar", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？跨年夜你看晚会、听演唱会，还是看电影？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Gala, concerto ou filme na passagem de ano? Escreve duas frases em chinês.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Gala, concerto ou filme na passagem de ano? Escreve duas frases em chinês.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercícios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　读一读选一选　Lê e escolhe", 25)
e.glossline("Lê a página 3 e escolhe a melhor resposta.")
e.ex("A2", "单选", "A", "31 de dezembro, às 19h30, na Bilibili.", "B站“最美的夜”什么时候播出？ A. 12月31日19:30 · B. 1月1日19:30 · C. 12月28日19:30", size=20, gap=26)
e.ex("A2", "单选", "C", "Mais de mil milhões de yuans até 17 de dezembro (CCTV).", "截至12月17日，贺岁档票房多少？ A. 超1亿元 · B. 超5亿元 · C. 超10亿元", size=20, gap=26)
e.ex("B1", "单选", "B", "Zhou Shen, Ruyue.", "年度BGM投票结果是哪一首？ A. 《活久久》 · B. 周深《如约》 · C. 《沙丘3》", size=20, gap=26)
e.ex("A2", "单选", "B", "31 de dezembro, noite de passagem de ano.", "《沙丘3》哪一天上映？ A. 12月17日 · B. 12月31日 · C. 2月6日", size=20, gap=26)
e.ex("B1", "单选", "B", "Espera pelo anúncio oficial.", "跨年晚会嘉宾名单，要信谁？ A. 网传名单 · B. 官方官宣 · C. 热搜评论", size=20, gap=26)
e.head("B　词语填空　Completar", 25)
e.glossline("Completa cada espaço com a palavra certa.")
e.ex("A2", "完成句子", "19:30", "Às 19h30 de 31 de dezembro.", "B站跨年晚会12月31日___播出。", instr="Completar", size=20, gap=26)
e.ex("A2", "完成句子", "10", "Mais de mil milhões de yuans.", "截至12月17日，贺岁档票房超___亿元。", instr="Completar", size=20, gap=26)
e.ex("A2", "完成句子", "70", "Mais de 70 filmes.", "贺岁档影片超___部。", instr="Completar", size=20, gap=26)
e.ex("A2", "完成句子", "活久久", "Huojiujiu estreia a 31 de dezembro.", "12月31日上映的国产片叫《___》。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "南宁", "Zhou Shen em Nanning, às 21h00.", "周深12月31日21:00在___开唱。", instr="Completar", size=20, gap=26)
e.head("C　数字与日期　Números e datas", 25)
e.glossline("Responde com datas e números da página 3.")
e.ex("A2", "完成句子", "31", "31 de dezembro.", "贺岁档到12月___日收官。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "4.3", "43 mil sinais de áudio.", "年度BGM音源信号有___万份。", instr="Completar", size=20, gap=26)
e.ex("A2", "完成句子", "6", "6 de fevereiro, dia de Ano Novo lunar.", "《流浪地球3（上）》定档2月___日。", instr="Completar", size=20, gap=26)
e.ex("A2", "完成句子", "677", "Mais 677% face ao ano anterior (Meituan).", "五棵松周边酒店异地预订多___%。", instr="Completar", size=20, gap=26)
e.head("D　词语配对　Liga as palavras", 25)
e.match_set("A2", "词汇配对", ["晚会", "官宣", "锁房", "收官"],
    ["档期结束、收尾", "晚上的歌舞节目", "先把酒店房间订好", "官方正式公布"],
    ["b", "d", "c", "a"],
    ["gala, b", "anúncio oficial, d", "reservar o quarto primeiro, c", "encerrar, a"],
    instr="Relacionar")
e.end_report()
rbx = COLX[3]
p.rect(rbx, ey + 56, CW, 560, fill=BOX)
p.text(rbx + 22, ey + 96, "本版复盘　Revisão", 24, "sans", True, OLIVE)
rev = ["19:30 — B站“最美的夜”播出", "先锁房，再抢票", "超10亿元 — 贺岁档票房（12月17日）", "嘉宾名单，要等官宣", "Diz em voz alta: 跨年夜看晚会，一起倒数。"]
ryy = ey + 130
for t in rev:
    ryy = p.para(rbx + 22, ryy + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 14
p.foot(3)
p.save(f"{OUT}/p3-wenhua.svg")
print("P3 saved, exercises so far:", len(REG))
# ================= P4 体育 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("体育　Desporto", "Lucerna", "Level B1　新年登高　CBA　Subida e CBA")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("新年第一天，先爬一座山", 32)
f.byline("Redação Lucerna　Nível de leitura B1")
f.para("2027年1月1日星期五，全国新年登高活动举行，主题是“登高逐梦，扬帆起航”，主会场设在北京昌平、浙江江山。这项活动自1996年以来已连续举办31届，2027年元旦这一届是第32届；往年每年参与群众百万人以上。")
f.para("登高是新年的老习惯：第一天爬上高处，望远一点，新的一年也走远一点。各地还有元旦登高迎新跑，上海有东方明珠登高、佘山登高。")
f.para("篮球也在跨年：CBA常规赛进行中，赛程显示12月31日浙江稠州对福建、广东对辽宁；1月1日有广州对江苏、宁波对新疆、山东对广厦、上海对北京、青岛对山西、天津对四川共6场；1月2日星期六有吉林对南京、福建对辽宁、浙江金牛对深圳、广东对北控共4场。对阵以CBA官方赛程为准，比分赛后补填。")
f.para("北方还有冰雪：哈尔滨冰雪大世界第28届12月16日开园，园区125万平方米，成人票12月24日起328元。元旦假期，它是预订热门景区之一。1月5日星期二，哈尔滨国际冰雪节开幕——那是下期的事，本期先预告。")
f.para("登高之前，先看天气，再穿对鞋。山不高，也要慢慢走；新年第一天，安全第一，照片第二。")
f.para("看CBA学中文：主场、客场、篮板、三分球。跨年夜看球，元旦看球，假期里球赛不停。")
f.para("各地登高时间不同：烟台元旦登高迎新跑1月1日8:30开始，盐城迎新年长跑1月1日9:00开始。出发之前，看当地公告，别记错时间。")
f.para("冰雪大世界用冰用雪约40万立方米，冰雪建筑很多。白天看冰雕，傍晚亮灯；元旦假期人多，门票和保暖衣服都要早准备。")
f.gloss("dēnggāo 登高 — subir a um lugar alto · zhǔhuìchǎng 主会场 — local principal · duìzhèn 对阵 — confronto, jogo · fēngzhí 峰值 — pico.")
f.para("冬天的体育，不只有登高和篮球：冰雪大世界里有冰雕，公园里有冰场。动一动，暖一暖，新年就开始了。")
f.end_report()
f.para("登高的人里，有老人，有小朋友，也有一家人一起爬的。山不高，路不长，新年第一天走一走，一年都有精神。爬山之前，鞋要合脚，水要带够。")
f.para("CBA跨年赛程也密：12月31日2场，1月1日6场，1月2日4场。看球的人，跨年夜看一场，元旦假期再看几场，假期里不缺比赛。")
f.para("冰雪大世界元旦峰值，人会很多：白天看冰雕，傍晚看亮灯，晚上早点回酒店。保暖衣服穿够，手套帽子戴好，冷才不怕。")
f.para("1月5日冰雪节开幕是下期的事；这一期，先登高，先看球，先过好元旦三天假。")
ly = 1210
p.text(MX, ly + 26, "本周赛程　Desporto esta semana (hora de Pequim)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
sched = [
    "12月28日星期一：拼假出发，冰雪大世界迎客中",
    "12月29日星期二：跨年夜倒数两天，CBA常规赛进行中",
    "12月30日星期三：登高、迎新跑最后准备",
    "12月31日星期四：CBA 浙江稠州对福建、广东对辽宁",
    "1月1日星期五：全国新年登高；CBA共6场，上海对北京",
    "1月2日星期六：CBA 吉林对南京、福建对辽宁、浙江金牛对深圳、广东对北控",
    "1月3日星期日：假期最后一天，返程的人多",
]
syy = ly + 72
for s_ in sched:
    syy = p.para(MX, syy + 22, s_, 22, "serif", False, INK, 1323, 1.4) + 6
p.para(MX, syy + 14, "Jogos a confirmar pelo calendário oficial da CBA. Os resultados são preenchidos depois dos jogos, nunca adivinhados.", 20.5, "serif", False, GREY, 1323, 1.4)
ix = COLX[3]
image(p, "mountain.jpg", ix, 200, 180, 240)
cy3 = max(440, caption(p, ix + 194, 200, CW - 194, "登山（资料图）。新年第一天，先爬一座山。", "Photo: Galen Crout — CC0 (Wikimedia Commons)"))
facts = ["1月1日 — 全国新年登高", "已办31届 — 2027年为第32届", "1月1日6场 — CBA元旦赛程", "1月5日 — 哈尔滨国际冰雪节开幕（预告）"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "体育小日历　Datas do desporto", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["TO-FILL-4（到期2027-01-03）：CBA12月31日、1月1日、1月2日官方对阵复核与赛后比分。", "TO-FILL-5（到期2027-01-02）：全国新年登高实际参与人数与主会场实况。不得预写。"]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　A completar", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
my3 = ay3 + th + 26
mwords = [("登高", "dēnggāo — subir a um lugar alto."), ("对阵", "duìzhèn — confronto, jogo."), ("主会场", "zhǔhuìchǎng — local principal.")]
mh = 62 + sum(len(wrap(m[0] + " " + m[1], "serif", False, 21.5, CW - 44)) * 30.5 + 14 for m in mwords) + 30
p.rect(ix, my3, CW, mh, fill=BOX)
yy3 = my3 + 16
p.text(ix + 22, yy3 + 26, "看比赛的中文　Palavras dos jogos", 24, "sans", True, OLIVE)
yy3 += 52
for w_, d_ in mwords:
    yy3 = p.para(ix + 22, yy3 + 21, w_ + " " + d_, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = my3 + mh + 26
etvous = "你呢？新年第一天，你登高吗？你看CBA吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Vais subir uma montanha no dia de Ano Novo? Vês a CBA? Escreve duas frases em chinês.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Vais subir uma montanha no dia de Ano Novo? Vês a CBA? Escreve duas frases em chinês.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)
ey = 1780
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercícios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　读一读选一选　Lê e escolhe", 25)
e.glossline("Lê a página 4 e escolhe a melhor resposta.")
e.ex("B1", "单选", "A", "1 de janeiro, sexta-feira.", "全国新年登高哪一天举行？ A. 1月1日星期五 · B. 12月31日 · C. 1月5日", size=20, gap=10)
e.ex("B1", "单选", "C", "Changping, Pequim, e Jiangshan, Zhejiang.", "登高主会场设在哪里？ A. 上海、广州 · B. 哈尔滨、北京 · C. 北京昌平、浙江江山", size=20, gap=10)
e.ex("B1", "单选", "A", "Guangdong contra Liaoning a 31 de dezembro.", "12月31日CBA有哪一场？ A. 广东对辽宁 · B. 上海对北京 · C. 天津对四川", size=20, gap=10)
e.ex("B1", "单选", "C", "Seis jogos a 1 de janeiro.", "1月1日CBA共几场？ A. 2场 · B. 4场 · C. 6场", size=20, gap=10)
e.ex("B1", "单选", "B", "Espera pelos jogos e relatos oficiais.", "CBA比分怎么办？ A. 先猜一个 · B. 等官方公布后补填 · C. 不写了", size=20, gap=10)
e.head("B　词语填空　Completar", 25)
e.glossline("Completa cada espaço com a palavra certa.")
e.ex("B1", "完成句子", "登高", "Subida no dia de Ano Novo.", "新年第一天爬上高处，叫___。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "辽宁", "Guangdong contra Liaoning.", "12月31日，广东对___。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "北京", "Xangai contra Pequim a 1 de janeiro.", "1月1日，上海对___。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "328", "328 yuans a partir de 24 de dezembro.", "冰雪大世界成人票12月24日起___元。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "冰雪节", "O Festival do Gelo e da Neve abre a 5 de janeiro.", "1月5日，哈尔滨国际___开幕。", instr="Completar", size=20, gap=10)
e.head("C　读赛程　Ler o calendário", 25)
e.glossline("Lê o calendário na página 4.")
e.ex("B1", "完成句子", "31", "Quinta-feira, 31 de dezembro.", "广东对辽宁在12月___日星期四。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "31", "31 edições já realizadas até 2026; 2027 é a 32.ª.", "到2026年，新年登高已连续举办___届。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "1996", "Desde 1996.", "新年登高自___年以来已连续举办31届。", instr="Completar", size=20, gap=10)
e.ex("B1", "完成句子", "125", "1,25 milhões de metros quadrados.", "冰雪大世界园区___万平方米。", instr="Completar", size=20, gap=10)
e.head("D　词语配对　Liga as palavras", 25)
e.match_set("B1", "词汇配对", ["登高", "主会场", "对阵", "峰值"],
    ["人最多、最高的点", "爬上高处", "活动的主要场地", "两支球队相遇"],
    ["b", "c", "d", "a"],
    ["subir alto, b", "local principal, c", "confronto, d", "pico, a"],
    instr="Relacionar")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-tiyu.svg")
print("P4 saved, exercises so far:", len(REG))
