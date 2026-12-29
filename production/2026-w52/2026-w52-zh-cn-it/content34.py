# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-it/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P3 文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Cultura", "Lucerna", "Livello A2→B1　贺岁档　跨年晚会　Film di Capodanno e serate di gala")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("贺岁档35天，国产片唱主角", 32)
f.byline("Redazione Lucerna　Livello di lettura A2 → B1")
f.para("贺岁档从11月27日到12月31日，共35天。截至12月10日，档期票房破5亿元，观影人次超千万，放映超630万场，近70部影片定档。")
f.para("国产动画先跑：12月5日，《西游记之真假美猴王》上映。真假两个美猴王，到底谁是真的？小朋友和大朋友，都想进电影院看一看。")
f.para("12月12日，《偷偷藏不住》上映，讲两个年轻人的故事。贺岁档里，有动画，有爱情，也有现实题材——35天，天天有新片。")
f.para("跨年夜压轴：12月31日星期四，《活久久》和《沙丘3》定档这一天。上期我们预告过《沙丘3》来了——跨年夜看电影，先买票，再约朋友。")
f.para("为什么叫贺岁档？“贺岁”是庆祝新年。年底大家放假、聚会，看电影成了过节的一部分。贺岁档的片子，多是合家欢：大人能看，小朋友也能看。")
f.para("选片小建议：带小朋友看动画，朋友聚会看喜剧，跨年夜看大片。热门场次票卖得快，提前买票，提前到电影院。")
f.gloss("hèsuìdàng 贺岁档 — stagione cinematografica di Capodanno · dìngdàng 定档 — fissare la data di uscita · yāzhóu 压轴 — gran finale · piàofáng 票房 — incassi al botteghino.")
f.para("贺岁档也是国产片的舞台：动画讲西游记的故事，爱情片讲年轻人的故事。进口大片《沙丘3》放在跨年夜，国产片陪大家走完整个12月。")
f.para("看电影学中文：买票、选座、爆米花、散场。电影散场以后，和朋友聊一聊：你最喜欢哪一个人？为什么？")
f.para("贺岁档的票房数字，天天都在变。截至12月10日破5亿元；到12月27日多少，要等新的公布。看数字，先看日期。")
f.head("跨年晚会：先看官宣", 25)
f.para("12月31日晚上，跨年晚会一场接一场。据定档信息，浙江卫视跨年演唱会12月31日19:30在衢州市体育中心体育场举行。嘉宾名单已经官宣：张韶涵、张信哲、动力火车、范丞丞、宋雨琦、白鹿、关晓彤、李晨、郑恺、沙溢等四十多组艺人，12月31日晚一起跨年。网传名单别轻信，只看官宣。")
f.para("上期预告的腾讯视频星光大赏，12月20日星期日晚在海口举行了。获奖名单和红毯看点，见下面的结果框——140多位艺人到场，热闹了一整晚。")
f.para("跨年晚会看什么？看歌，看舞，也看倒计时。12月31日23:59，全场一起数：十、九、八……新年快乐！这句中文，全世界都听得懂。")
f.end_report()
ix = COLX[3]
image(p, "popcorn.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "爆米花（资料图）。看贺岁档，先买票，再买爆米花。", "Foto: ViajeroExtraviado — CC0 (Wikimedia Commons)")
facts = ["35天 — 贺岁档（11月27日—12月31日）", "破5亿元 — 截至12月10日票房", "近70部 — 贺岁档定档影片", "12月31日 — 跨年夜，《沙丘3》定档"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "文化小日历　Date di cultura", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["星光大赏12月20日晚在海口举行：140多位艺人走红毯，第一次按剧组登场。张凌赫获年度荣耀演员，田曦薇获年度星光演员，周深获年度歌手，马嘉祺获年度大势歌手；年度VIP之星有11人。", "Star Awards, 20 dicembre a Haikou: oltre 140 artisti sul tappeto rosso, per la prima volta per squadre di serie. Zhang Linghe, Tian Xiwei, Zhou Shen e Ma Jiaqi hanno vinto premi dell'anno; c'erano 11 VIP Star.", "贺岁档票房：据灯塔专业版，截至12月26日总票房（含预售）破16亿元，《复仇者联盟5》暂列第一。12月27日的总数和观影人次，还没有公布。"]
th = 54 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 25.5 + 8 for t in tfbox) + 20
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　Da completare", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 19, t, 19, "serif", False, INK, CW - 44, 1.34) + 5
ey3 = ay3 + th + 26
etvous = "你呢？跨年夜你看电影还是看晚会？你最想看哪一部？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Film o serata di gala a Capodanno? Quale film vuoi vedere di più? Scrivi due frasi in cinese.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Film o serata di gala a Capodanno? Quale film vuoi vedere di più? Scrivi due frasi in cinese.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)
ey = 1840
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Esercizi", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　读一读选一选　Leggi e scegli", 25)
e.glossline("Leggi pagina 3 e scegli la risposta migliore.")
e.ex("A2", "单选", "A", "35 giorni, dal 27 nov. al 31 dic.", "贺岁档共多少天？ A. 35天 · B. 7天 · C. 70天", size=20, gap=6)
e.ex("A2", "单选", "C", "Oltre 500 milioni di yuan entro il 10 dic.", "截至12月10日，贺岁档票房多少？ A. 破1亿元 · B. 破3亿元 · C. 破5亿元", size=20, gap=6)
e.ex("B1", "单选", "B", "Un film d'animazione cinese, 5 dic.", "《西游记之真假美猴王》是什么片？ A. 进口大片 · B. 国产动画 · C. 演唱会电影", size=20, gap=6)
e.ex("A2", "单选", "B", "31 dic., vigilia di Capodanno.", "《沙丘3》定档哪一天？ A. 12月5日 · B. 12月31日 · C. 1月5日", size=20, gap=6)
e.ex("B1", "单选", "B", "Aspetta l'annuncio ufficiale.", "跨年晚会嘉宾名单，要信谁？ A. 网传名单 · B. 电视台官宣 · C. 热搜评论", size=20, gap=6)
e.head("B　词语填空　Parole mancanti", 25)
e.glossline("Completa ogni spazio con la parola giusta.")
e.ex("A2", "完成句子", "35", "35 giorni in tutto.", "贺岁档共___天。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "5", "Oltre 500 milioni di yuan.", "截至12月10日，票房破___亿元。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "70", "Quasi 70 film in programma.", "贺岁档近___部影片定档。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "动画", "Animazione cinese.", "《西游记之真假美猴王》是国产___。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "海口", "A Haikou il 20 dic.", "星光大赏12月20日晚在___举行。", instr="Completa", size=20, gap=6)
e.head("C　数字与日期　Numeri e date", 25)
e.glossline("Rispondi con date e numeri di pagina 3.")
e.ex("A2", "完成句子", "27", "Dal 27 nov.", "贺岁档从11月___日开始。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "630", "Oltre 6,3 milioni di proiezioni.", "截至12月10日，放映超___万场。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "12", "12 dic.", "《偷偷藏不住》12月___日上映。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "31", "31 dic.", "跨年夜在12月___日星期四。", instr="Completa", size=20, gap=6)
e.head("D　词语配对　Abbinamento", 25)
e.match_set("A2", "词汇配对", ["贺岁档", "定档", "压轴", "票房"],
    ["卖票卖了多少钱", "年底看电影的档期", "最后出场、最受期待的节目", "定下上映的日期"],
    ["b", "d", "c", "a"],
    ["stagione cinematografica di Capodanno, b", "fissare la data di uscita, d", "gran finale, c", "incassi al botteghino, a"],
    instr="Abbina le parole")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-wenhua.svg")
print("P3 saved, exercises so far:", len(REG))
# ================= P4 体育 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("体育　Sport", "Lucerna", "Livello B1　滑雪季　CBA　Stagione sciistica e CBA")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("滑雪季正热，CBA冬日赛程", 32)
f.byline("Redazione Lucerna　Livello di lettura B1")
f.para("滑雪季早就开始了：10月20日，可可托海开板；10月31日，崇礼九大雪场联动开板，一共219条雪道；11月28日，吉林的雪场集中开板。")
f.para("松花湖有一条2.8公里的“日落大道”：傍晚滑下来，一边是雪道，一边是落日。南方游客“奔赴冬天”，先看雪道，再看天气，最后看自己的水平——新手先上初级道。")
f.para("CBA也在打：12月23日星期三，天津先行者主场对深圳马可波罗。12月25日到27日的对阵和赛果，要等官方赛程和赛后战报，见补填框。")
f.para("电竞总决赛上周在伊斯坦布尔结束了：和平精英全球总决赛（PMGC）和PUBG全球锦标赛（PGC）的冠军都出来了，见下面的结果框。中国战队一支拿亚军，一支拿第七。")
f.para("滑雪之前，先学三件事：怎么停，怎么摔，怎么坐缆车。头盔要戴，雪镜要戴；不会滑，就请教练。安全第一，照片第二。")
f.para("看CBA学中文：主场、客场、篮板、三分球。12月23日天津主场，天津球迷的声音一定很大。")
f.gloss("kāibǎn 开板 — una stazione sciistica apre per la stagione · xuědào 雪道 — pista da sci · zhǔchǎng 主场 — campo di casa · zhànbào 战报 — cronaca della partita.")
f.para("冬天的体育，不只有滑雪和篮球：冰雪大世界里有冰滑梯，公园里有冰场。不会滑雪的人，也可以去看冰雕、坐滑梯，动一动，暖一暖。")
f.end_report()
ly = 1210
p.text(MX, ly + 26, "本周赛程　Lo sport della settimana (ora di Pechino)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
sched = [
    "12月21日星期一：滑雪季进行中，崇礼219条雪道开放",
    "12月22日星期二：冬至，雪场照常营业（以雪场公告为准）",
    "12月23日星期三：CBA 天津先行者主场对深圳马可波罗",
    "12月24日星期四：平安夜，冰雪大世界票价恢复328元",
    "12月25日星期五：CBA对阵待官方赛程公布",
    "12月26日星期六：周末滑雪高峰，提前预约",
    "12月27日星期日：CBA对阵与赛果待官方公布",
]
syy = ly + 72
for s_ in sched:
    syy = p.para(MX, syy + 22, s_, 22, "serif", False, INK, 1323, 1.4) + 6
p.para(MX, syy + 14, "Calendario da confermare secondo il programma ufficiale CBA. I punteggi si aggiungono dopo le partite, non si indovinano mai.", 20.5, "serif", False, GREY, 1323, 1.4)
ix = COLX[3]
image(p, "ski.jpg", ix, 200, 180, 240)
cy3 = max(440, caption(p, ix + 194, 200, CW - 194, "滑雪运动员（资料图）。新手先上初级道，安全第一。", "Foto: Kasper2006 — Pubblico dominio (Wikimedia Commons)"))
facts = ["219条 — 崇礼九大雪场雪道", "2.8公里 — 松花湖“日落大道”", "12月23日 — CBA天津对深圳", "10月20日 — 可可托海开板"]
sy3 = cy3 + 24
sh = 52 + sum(len(wrap(t, "serif", False, 20, CW - 44)) * 28 + 20 for t in facts) + 20
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "体育小日历　Date sportive", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 20, t, 20, "serif", False, INK, CW - 44, 1.4) + 6
ay3 = sy3 + sh + 14
tfbox = ["CBA赛果：12月23日，天津94比101负于深圳。12月25日：辽宁109比103天津、深圳69比70广厦、上海92比96山东、新疆74比81福建、宁波104比98江苏、四川97比82广州、同曦66比83浙江。12月26日：北京128比104广东、山西105比95青岛、吉林67比89北控。12月27日：上海98比97新疆、深圳97比85同曦、浙江98比79宁波、江苏81比84广州。", "电竞结果：PMGC冠军是韩国Dplus KIA（172分），中国队All Gamers第七（127分）；PGC冠军是Twisted Minds（136分），中国队Four Angry Men第二（121分）。两项总决赛12月13日在伊斯坦布尔结束。", "Esport: campione PMGC Dplus KIA (172 punti), All Gamers della Cina settimo (127); campione PGC Twisted Minds (136), Four Angry Men della Cina secondo (121). Entrambe le finali sono finite il 13 dicembre a Istanbul."]
th = 54 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 25.5 + 8 for t in tfbox) + 20
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　Da completare", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 19, t, 19, "serif", False, INK, CW - 44, 1.34) + 5
my3 = ay3 + th + 14
mwords = [("开板", "kāibǎn — una stazione sciistica apre per la stagione."), ("雪道", "xuědào — una pista da sci."), ("主场", "zhǔchǎng — campo di casa.")]
mh = 52 + sum(len(wrap(m[0] + " " + m[1], "serif", False, 20, CW - 44)) * 28 + 10 for m in mwords) + 20
p.rect(ix, my3, CW, mh, fill=BOX)
yy3 = my3 + 16
p.text(ix + 22, yy3 + 26, "看比赛的中文　Parole della partita", 24, "sans", True, OLIVE)
yy3 += 52
for w_, d_ in mwords:
    yy3 = p.para(ix + 22, yy3 + 20, w_ + " " + d_, 20, "serif", False, INK, CW - 44, 1.4) + 6
ey3 = my3 + mh + 14
etvous = "你呢？你滑过雪吗？你看CBA吗？写两句中文寄来。"
eh = 52 + len(wrap(etvous, "serif", False, 20, CW - 44)) * 28 + 8 + len(wrap("E tu? Hai mai sciato? Segui la CBA? Scrivi due frasi in cinese.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 20, etvous, 20, "serif", False, INK, CW - 44, 1.4) + 6
p.para(ix + 22, yy3 + 20, "E tu? Hai mai sciato? Segui la CBA? Scrivi due frasi in cinese.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)
ey = 1915
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Esercizi", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　读一读选一选　Leggi e scegli", 25)
e.glossline("Leggi pagina 4 e scegli la risposta migliore.")
e.ex("B1", "单选", "A", "219 piste in nove stazioni a Chongli.", "崇礼九大雪场一共多少条雪道？ A. 219条 · B. 28条 · C. 100条", size=20, gap=6)
e.ex("B1", "单选", "C", "20 ott.: Keketuohai ha aperto per prima in questa lista.", "哪个雪场10月20日开板？ A. 崇礼 · B. 松花湖 · C. 可可托海", size=20, gap=6)
e.ex("B1", "单选", "A", "Tianjin ospita Shenzhen il 23 dic.", "12月23日CBA谁主场对谁？ A. 天津对深圳 · B. 深圳对天津 · C. 天津对北京", size=20, gap=6)
e.ex("B1", "单选", "C", "2,8 km al lago Songhua.", "松花湖“日落大道”多长？ A. 28公里 · B. 0.28公里 · C. 2.8公里", size=20, gap=6)
e.ex("B1", "单选", "B", "Aspetta calendario e cronache ufficiali.", "12月25—27日CBA赛果怎么办？ A. 先猜一个 · B. 等官方公布后补填 · C. 不写了", size=20, gap=6)
e.head("B　词语填空　Parole mancanti", 25)
e.glossline("Completa ogni spazio con la parola giusta.")
e.ex("B1", "完成句子", "219", "219 piste a Chongli.", "崇礼九大雪场一共___条雪道。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "深圳", "Tianjin contro Shenzhen.", "12月23日，天津先行者主场对___马可波罗。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "2.8", "2,8 chilometri.", "松花湖“日落大道”长___公里。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "开板", "Una stazione apre per la stagione.", "雪场冬天开始营业，叫___。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "初级道", "I principianti iniziano sulle piste facili.", "新手先上___，安全第一。", instr="Completa", size=20, gap=6)
e.head("C　读赛程　Il calendario", 25)
e.glossline("Leggi il calendario a pagina 4.")
e.ex("B1", "完成句子", "23", "Mercoledì 23 dic.", "天津对深圳在12月___日星期三。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "九", "Nove stazioni a Chongli.", "崇礼有___大雪场联动开板。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "28", "Le stazioni del Jilin hanno aperto il 28 nov.", "吉林的雪场11月___日集中开板。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "主场", "Tianjin gioca in casa il 23 dic.", "12月23日，天津先行者___对深圳马可波罗。", instr="Completa", size=20, gap=6)
e.head("D　词语配对　Abbinamento", 25)
e.match_set("B1", "词汇配对", ["开板", "雪道", "主场", "战报"],
    ["自己球队的球场", "滑雪的路", "比赛以后写的报道", "雪场冬天开始营业"],
    ["d", "b", "a", "c"],
    ["la stazione apre, d", "pista da sci, b", "campo di casa, a", "cronaca della partita, c"],
    instr="Abbina le parole")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-tiyu.svg")
print("P4 saved, exercises so far:", len(REG))
