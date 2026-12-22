# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-pt/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P5 青年 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jovens", "Lucerna", "Level B1　年度字词　听歌报告　Palavras e música")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("年度字“智”，年度词“词元”", 32)
f.byline("Redação Lucerna　Nível de leitura B1")
f.para("12月21日星期一，“汉语盘点2026”在北京揭晓：国内年度字是“智”，国内年度词是“词元”，英文写作Token。评选用了语料库大数据、专家评议和网友投票。")
f.para("年度十大网络流行语里，有“爱你老己”“夯爆了”“手搓”“数字员工”“短剧”，还有“××友好型”。十大新词语里，有“AI漫剧”“手搓经济”“超级周末”。")
f.para("注意分清：上期第5版的十大流行语是12月1日《咬文嚼字》发布的；这一期是12月21日“汉语盘点”揭晓的。两个榜单，两个发布方，不要混。")
f.para("“爱你老己”是年轻人对自己说的话：老己，就是自己。年末忙了一年，先爱自己，再爱世界。“超级周末”是把周末过得特别满、特别好。")
f.para("听歌的人也在年末晒报告：网易云音乐2026年度听歌报告12月26日星期六8时上线，这是这个功能的第十年。QQ音乐也开启了预约。把一年听成一张分享图，是青年人的年末动作。")
f.para("游戏陪跨年：《原神》7.3版12月16日上线，活动持续到2027年1月5日；《王者荣耀》12月17日更新，活动有到12月28日、31日和1月7日的。版本细节，以官方公告为准。")
f.para("年末的年轻人，一边看年度词，一边晒听歌报告，一边打游戏。词是镜子，歌也是镜子。")
f.para("“数字员工”是AI帮人做事的新说法，“短剧”是手机上看的短电视剧。流行语里有新技术，也有新生活：词变了，生活也变了。")
f.para("听歌报告的文案也成了话题：有人喜欢，有人说“AI味”太重。报告是机器算的，歌是自己听的；晒不晒，自己决定。")
f.gloss("cíyuán 词元 — token (em IA) · pándiǎn 盘点 — balanço de fim de ano · ài nǐ lǎo jǐ 爱你老己 — forma brincalhona de dizer «ama-te a ti próprio» · shàitú 晒图 — partilhar uma foto online.")
f.para("学流行语，要学意思，也要学场合：和朋友聊天可以用，考试作文里要小心。年度字“智”只有一个字，却说了一整年。")
f.para("这一周的青年生活很满：看晚会，听演唱会，晒报告，打游戏。忙完这一年，先好好休息。")
f.para("你的2026年，用一个字说，是什么？用一个词说，又是什么？第8版写作，就写这个。")
f.para("游戏活动有截止日：《王者荣耀》碎片补给站到12月28日，一元通行证到12月31日，暖冬礼包到1月7日。跨年夜打游戏，也别忘了倒数。")
f.para("年度字“智”和年度词“词元”都和AI有关：机器越来越聪明，人也越来越想自己。爱你老己和词元放在一起，就是2026年。")
f.para("听歌报告里有你听得最多的歌，也有你听歌的时间。把报告晒出来，朋友就知道你这一年喜欢什么。歌是小事，分享是大事。")
f.para("跨年夜的青年人：有人在演唱会，有人在游戏里，有人在火车上。零点一到，手机里全是新年快乐。")
f.para("十大网络流行语里还有“不烧心”这样的生活词。流行语学一学就好，正式写作里少用；正式文章里，还是用平常的词。")
f.para("十大新词语还有“奥德赛时期”：新词年年有，留得下来的不多。明年再看，哪些词还在，哪些词已经不见了。")
f.box("这一周的高频词　Palavras da semana", [
    ("词元 — AI读文本的单位，年度词。", "serif", False, INK, 20, 1.35),
    ("爱你老己 — 年末先爱自己。", "serif", False, INK, 20, 1.35),
])
f.box("年末清单　Lista de fim de ano", [
    ("写下你的2026年度字。", "serif", False, INK, 20, 1.35),
    ("晒一张听歌报告，或者听一首老歌。", "serif", False, INK, 20, 1.35),
    ("给朋友发一句新年快乐。", "serif", False, INK, 20, 1.35),
    ("订好返程的票。", "serif", False, INK, 20, 1.35),
])
f.end_report()
ix = COLX[3]
image(p, "phone.jpg", ix, 200, CW, 220)
cy3 = caption(p, ix, 420, CW, "手机（资料图）。年度听歌报告在手机上看，也在手机上晒。", "Photo: NeONBRAND — CC0 (Wikimedia Commons)")
facts = ["12月21日 — “汉语盘点2026”揭晓", "12月26日8时 — 网易云年度听歌报告上线", "12月16日 — 《原神》7.3版上线", "1月5日 — 《原神》活动持续到这一天"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "青年小日历　Datas dos jovens", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["TO-FILL-6（到期2026-12-28）：年度听歌报告上线后分享热度与官方热门歌曲榜。"]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　A completar", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？你的2026年度字是什么？你晒听歌报告吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Qual é o teu caráter de 2026? Partilhas o teu relatório de audição? Escreve duas frases em chinês.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Qual é o teu caráter de 2026? Partilhas o teu relatório de audição? Escreve duas frases em chinês.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercícios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　读一读选一选　Lê e escolhe", 25)
e.glossline("Lê a página 5 e escolhe a melhor resposta.")
e.ex("B1", "单选", "C", "21 de dezembro, segunda-feira.", "“汉语盘点2026”哪天揭晓？ A. 12月1日 · B. 12月26日 · C. 12月21日", size=20, gap=26)
e.ex("B1", "单选", "B", "Zhi, sabedoria / inteligência.", "国内年度字是什么？ A. 词 · B. 智 · C. 爱", size=20, gap=26)
e.ex("B1", "单选", "A", "Ciyuan, token.", "国内年度词是什么？ A. 词元 · B. 手搓 · C. 短剧", size=20, gap=26)
e.ex("B1", "单选", "B", "26 de dezembro, sábado, às 08h00.", "网易云年度听歌报告什么时候上线？ A. 12月21日 · B. 12月26日8时 · C. 1月5日", size=20, gap=26)
e.ex("B1", "单选", "A", "Ama-te a ti próprio.", "“爱你老己”是什么意思？ A. 爱自己 · B. 爱老人 · C. 爱朋友", size=20, gap=26)
e.head("B　词语填空　Completar", 25)
e.glossline("Completa cada espaço com a palavra certa.")
e.ex("B1", "完成句子", "智", "O caráter do ano.", "国内年度字是“___”。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "词元", "Token.", "国内年度词是“___”，英文写作Token。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "超级周末", "Um superfim de semana.", "把周末过得特别满，叫___。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "盘点", "Um balanço de fim de ano.", "年末把一年的词排一排，叫汉语___。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "原神", "Genshin Impact 7.3.", "《___》7.3版12月16日上线。", instr="Completar", size=20, gap=26)
e.head("C　时间与数字　Horas e números", 25)
e.glossline("Responde com datas e números da página 5.")
e.ex("B1", "完成句子", "21", "21 de dezembro.", "“汉语盘点2026”12月___日揭晓。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "26", "26 de dezembro.", "年度听歌报告12月___日8时上线。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "十", "O décimo ano.", "听歌报告功能今年是第___年。", instr="Completar", size=20, gap=26)
e.ex("B1", "完成句子", "5", "Até 5 de janeiro.", "《原神》活动持续到1月___日。", instr="Completar", size=20, gap=26)
e.head("D　词语配对　Liga as palavras", 25)
e.match_set("B1", "词汇配对", ["词元", "盘点", "爱你老己", "晒图"],
    ["把图片发出来给人看", "AI读文本的单位", "年末先爱自己", "年末回顾、排一排"],
    ["b", "d", "c", "a"],
    ["token, b", "balanço de fim de ano, d", "ama-te a ti próprio, c", "partilhar uma foto, a"],
    instr="Relacionar")
e.end_report()
rbx = COLX[3]
p.rect(rbx, ey + 56, CW, 560, fill=BOX)
p.text(rbx + 22, ey + 96, "本版复盘　Revisão", 24, "sans", True, OLIVE)
rev = ["年度字“智”，年度词“词元”", "爱你老己 — 年末先爱自己", "12月26日8时 — 听歌报告上线", "两个榜单，不要混", "Diz em voz alta: 我的年度字是……"]
ryy = ey + 130
for t in rev:
    ryy = p.para(rbx + 22, ryy + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 14
p.foot(5)
p.save(f"{OUT}/p5-qingnian.svg")
print("P5 saved, exercises so far:", len(REG))
# ================= P6 深读 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深读　Leitura aprofundada", "Lucerna", "Level B2　跨年出行：读图表　Ler os números")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("跨年出行：口径先行", 32)
f.byline("Redação Lucerna　Nível de leitura B2")
f.para("第1版有两组数字。同程说：12月31日出发机票预订热度比上月增长超过225%，飞广州涨337%，飞哈尔滨涨325%，飞成都涨316%。这是月环比，是和上月比。")
f.para("美团说：12月31日机票预订量比去年同期约多10%。这是同比，是和去年比。“超过225%”和10%不能直接比大小，因为口径不同：一个是热度、月环比；一个是预订量、同比。")
f.para("再算差：广州337%比哈尔滨325%高12个百分点；广州比成都316%高21个百分点。全部出发是“超过225%”，不是精确数，只能说哈尔滨比它高不到100个百分点。注意：百分点不是百分比。")
f.para("下面的条形图是同程口径，截至12月17日前后。读图表，先看平台，再看日期，最后看数字。预订热度不是实际客流：热度高，不等于人已经到了。")
f.para("还有一个数字：美团口径，18时以后出发的人里，75%计划零点以前到达。100个人里75个人——计划是计划，到了才是到了。")
f.para("酒店也一样：北京五棵松周边3公里酒店异地预订多677%，这是美团口径、同比。演唱会城市的酒店先热，不等于全城酒店都热。")
f.para("再看人群：同程说“95后”和“00后”占四成多。100个订票的人里，40多个是年轻人。这个占比只说订票的人，不说所有在路上的人。")
f.para("再看三个城市：广州、哈尔滨、成都都在300%以上；全部出发只公布了“超过225%”这一个说法。全部出发是整体口径，不是各城市增长率的平均数；只看三个城市，也看不出其他城市排在哪里。")
f.gloss("kǒujìng 口径 — base de cálculo de uma estatística · yuè huánbǐ 月环比 — face ao mês anterior · tóngbǐ 同比 — face ao ano anterior · bǎifēndiǎn 百分点 — pontos percentuais.")
f.para("还要看单位：超过225%、10%、75%、677%，都是百分比，可是比的东西不一样。读中文新闻，先读口径，再读数字。")
f.para("假期实际出行多少人，要等官方发布（TO-FILL-1，第1版）。在那之前，热度只能叫热度。")
f.para("生活里的数字也一样：上海917项文旅产品，是430项活动加487项演出；请四天年假连休九天，是2加4加3。数字拆开看，才看得懂。")
f.head("这一周，先看什么", 25)
f.para("先看平台，再看口径：月环比和同比，不是一回事；预订热度和实际客流，也不是一回事。")
f.end_report()
ly = 1210
p.text(MX, ly + 26, "12月31日机票预订热度增长（同程，月环比，截至12月17日前后）", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
rows = [("飞广州", 337, "337%"), ("飞哈尔滨", 325, "325%"), ("飞成都", 316, "316%"), ("全部出发", 225, "超过225%")]
SCALE = 2.5
BARX0 = MX + 180
by0 = ly + 60
for i, (name, val, lab) in enumerate(rows):
    yy = by0 + i * 46
    p.text(MX, yy + 28, name, 23, "sans", True, INK)
    bw_ = val * SCALE
    if i == 3:
        p.rect(BARX0, yy + 4, bw_, 28, fill="#e8e4d8", stroke=CLOTH, sw=2)
        for k_ in range(3):
            p.rect(BARX0 + bw_ + 8 + k_ * 22, yy + 4, 14, 28, fill=CLOTH)
        p.text(BARX0 + bw_ + 84, yy + 28, lab, 23, "serif", True, INK)
    else:
        p.rect(BARX0, yy + 4, bw_, 28, fill=OLIVE if i == 0 else CLOTH)
        p.text(BARX0 + bw_ + 14, yy + 28, lab, 23, "serif", True, INK)
p.para(MX, by0 + 4 * 46 + 12, "同程口径：12月31日出发机票预订热度，月环比增长。“全部出发”只公布超过225%，条长只画到225%，实际更高。预订热度不是实际客流。", 20.5, "serif", False, GREY, 1323, 1.4)
p.para(MX, by0 + 4 * 46 + 44, "Tongcheng, face ao mês anterior, por volta de 17 de dezembro. O interesse em reservas não é o fluxo de passageiros.", 20.5, "serif", False, GREY, 1323, 1.4)
ix = COLX[3]
facts = ["超过225% — 同程热度月环比（全部出发）", "约10% — 美团预订量同比", "12个百分点 — 广州比哈尔滨高", "75% — 18时后出发、计划零点前到"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "深读要点　Pontos-chave", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
qs = ["1. 这是哪个平台的数字？", "2. 这是月环比，还是同比？", "3. 这是预订热度，还是实际客流？"]
qh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in qs) + 30
p.rect(ix, ay3, CW, qh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "读新闻三问　Três perguntas", 24, "sans", True, OLIVE)
yy3 += 52
for t in qs:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + qh + 26
etvous = "你呢？你跨年夜去哪里？你看数字先看什么？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Para onde vais na noite de passagem de ano? O que verificas primeiro nos números? Escreve duas frases.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Para onde vais na noite de passagem de ano? O que verificas primeiro nos números? Escreve duas frases.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", ey3 + eh)
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercícios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　读一读选一选　Lê e escolhe", 25)
e.glossline("Lê a página 6 e escolhe a melhor resposta.")
e.ex("B2", "单选", "A", "Mais de 225%, face ao mês anterior (Tongcheng).", "同程口径，全部出发热度涨多少？ A. 超过225% · B. 约10% · C. 75%", size=20, gap=26)
e.ex("B2", "单选", "B", "337 - 325 = 12 pontos percentuais.", "广州比哈尔滨高多少？ A. 12% · B. 12个百分点 · C. 120个百分点", size=20, gap=26)
e.ex("B2", "单选", "C", "Face ao ano anterior, cerca de 10% (Meituan).", "美团口径约10%是什么？ A. 月环比热度 · B. 实际客流 · C. 预订量同比", size=20, gap=26)
e.ex("B2", "单选", "A", "O interesse em reservas não é o fluxo de passageiros.", "预订热度等于实际客流吗？ A. 不等于 · B. 等于 · C. 热度就是客流", size=20, gap=26)
e.ex("B2", "单选", "B", "75 em 100 planeiam chegar antes da meia-noite.", "75%是什么意思？ A. 75个人已经到了 · B. 100人里75人计划零点前到 · C. 75%的飞机晚点", size=20, gap=26)
e.head("B　词语填空　Completar", 25)
e.glossline("Completa cada espaço com a palavra certa.")
e.ex("B2", "完成句子", "337", "Guangzhou mais 337%.", "飞广州热度涨___%。", instr="Completar", size=20, gap=26)
e.ex("B2", "完成句子", "325", "Harbin mais 325%.", "飞哈尔滨热度涨___%。", instr="Completar", size=20, gap=26)
e.ex("B2", "完成句子", "21", "337 - 316 = 21.", "广州比成都高___个百分点。", instr="Completar", size=20, gap=26)
e.ex("B2", "完成句子", "100", "Menos de 100 pontos: 325 menos mais de 225.", "哈尔滨325%比全部出发“超过225%”高不到___个百分点。", instr="Completar", size=20, gap=26)
e.ex("B2", "完成句子", "口径", "Verifica primeiro a base de cálculo.", "读数字，先看___。", instr="Completar", size=20, gap=26)
e.head("C　图表读数　Ler o gráfico", 25)
e.glossline("Lê o gráfico na página 6.")
e.ex("B2", "完成句子", "广州", "Guangzhou é o mais alto, com 337%.", "图里最高的是飞___。", instr="Completar", size=20, gap=26)
e.ex("B2", "完成句子", "316", "Chengdu mais 316%.", "飞成都热度涨___%。", instr="Completar", size=20, gap=26)
e.ex("B2", "完成句子", "同程", "Números da Tongcheng.", "这张图是___口径。", instr="Completar", size=20, gap=26)
e.ex("B2", "完成句子", "月环比", "Face ao mês anterior.", "图里的增长是___，和上月比。", instr="Completar", size=20, gap=26)
e.head("D　词语配对　Liga as palavras", 25)
e.match_set("B2", "词汇配对", ["口径", "月环比", "同比", "百分点"],
    ["两个百分比的差", "数字是按什么算的", "和上月比", "和去年同期比"],
    ["b", "c", "d", "a"],
    ["base de cálculo, b", "face ao mês anterior, c", "face ao ano anterior, d", "pontos percentuais, a"],
    instr="Relacionar")
e.end_report()
rbx = COLX[3]
p.rect(rbx, ey + 56, CW, 560, fill=BOX)
p.text(rbx + 22, ey + 96, "本版复盘　Revisão", 24, "sans", True, OLIVE)
rev = ["先看平台，再看口径", "月环比和同比，不是一回事", "预订热度不是实际客流", "百分点不是百分比", "Diz em voz alta: 先看口径，再看数字。"]
ryy = ey + 130
for t in rev:
    ryy = p.para(rbx + 22, ryy + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 14
p.foot(6)
p.save(f"{OUT}/p6-shendu.svg")
print("P6 saved, exercises so far:", len(REG))
