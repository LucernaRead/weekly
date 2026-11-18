# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-es/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Cultura", "Lucerna", "Level A2→B1　粤剧周与菊会　Ópera cantonesa & crisantemos")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("广州粤剧周，越唱越热闹", 32)
f.byline("Redacción Lucerna　Nivel de lectura A2 → B1")
f.para("11月6日，广州荔湾的粤剧周开锣了。粤剧唱了二十四天，从永庆坊唱到荔枝湾、文化公园，名家新秀轮番登台，一直唱到11月29日。")
f.para("粤剧是广东的地方戏，唱腔好听，身段好看。广福台每天三场惠民演出，不用买贵票，就能看大戏。荔枝湾大戏台天天有戏，文化公园的中心台也轮番上演传统大戏。")
f.para("11月29日星期日，是闭幕式，也是第23届粤剧日展演。彭炽权、龙贯天、曾慧、陈永红四位名家同台，给这个月的粤剧周画上句号。")
f.para("11月下旬，广州文化公园的第67届羊城菊会也开着。秋天快过去了，菊花正开得好，看完戏，再去看菊花，正好。")
f.para("商场里也有热闹：领展广场的《明日方舟》和名创优品的限时快闪，一直开到11月29日。看戏、看花、逛快闪，11月的广州，好戏连连。")
f.gloss("yuèjù 粤剧 — la ópera cantonesa · huìmín 惠民 — para el pueblo, asequible · bìmù 闭幕 — la clausura, la ceremonia de clausura · júhuì 菊会 — una exposición de crisantemos.")
f.head("粤剧周，怎么看", 25)
f.para("粤剧周有二十四天，不是每一天都一样。想看名家，先看节目单；想随便走走，就去荔枝湾大戏台，日日有戏。看戏之前，先看一看简介，再决定看哪一场。")
f.end_report()

# col 3: valley + facts + chrysanthemum box + 你呢
ix = COLX[3]
image(p, "valley.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "秋天的山谷，红叶正当时。天冷了，山里的叶子也要落了。",
              "Foto: Paul Gilmore — CC0 (Wikimedia Commons)")
facts = ["11月6日 — 粤剧周开锣",
         "11月29日 — 闭幕式，粤剧日",
         "第67届 — 羊城菊会",
         "24天 — 从11月6日到29日"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "节日小日历　Fechas festivas", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
rbox = ["第67届羊城菊会，11月下旬，广州文化公园。",
        "秋菊满园，正适合戏后漫步。"]
rh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in rbox) + 30
p.rect(ix, ay3, CW, rh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "菊会　Exposición de crisantemos", 24, "sans", True, OLIVE)
yy3 += 52
for t in rbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + rh + 26
etvous = "你呢？你看过地方戏吗？粤剧、京剧，你喜欢哪一个？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Has visto alguna ópera local? ¿Ópera cantonesa u ópera de Pekín, cuál te gusta más? Escribe dos frases en chino.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Has visto alguna ópera local? ¿Ópera cantonesa u ópera de Pekín, cuál te gusta más? Escribe dos frases en chino.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Ejercicios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　读一读选一选　Leer y elegir", 25)
e.glossline("Lee la página 3 y elige la mejor respuesta.")
e.ex("A2", "单选", "A", "La semana de la ópera empezó el 6 nov.",
     "粤剧周哪天开锣？ A. 11月6日 · B. 11月29日 · C. 11月15日", size=20, gap=6)
e.ex("A2", "单选", "A", "La semana de la ópera dura 24 días.",
     "粤剧周唱了多少天？ A. 二十四天 · B. 七天 · C. 三天", size=20, gap=6)
e.ex("A2", "单选", "A", "La ceremonia de clausura es el 29 nov.",
     "闭幕式在哪天？ A. 11月29日 · B. 11月6日 · C. 11月22日", size=20, gap=6)
e.ex("A2", "单选", "B", "La exposición de crisantemos es la 67.ª.",
     "羊城菊会是第几届？ A. 第23届 · B. 第67届 · C. 第24届", size=20, gap=6)
e.ex("B1", "单选", "A", "Guangfu Tai ofrece tres funciones asequibles al día.",
     "广福台每天几场惠民演出？ A. 三场 · B. 一场 · C. 五场", size=20, gap=6)
e.head("B　词语填空　Huecos de palabras", 25)
e.glossline("Rellena cada hueco con la palabra correcta.")
e.ex("A2", "完成句子", "粤剧", "yuèjù — la ópera cantonesa, en Guangzhou.",
     "广州荔湾的___周开锣了。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "菊会", "júhuì — crisantemos en el Parque de la Cultura.",
     "11月下旬，羊城___也开着。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "闭幕", "bìmù — la ceremonia de clausura es el 29 nov.",
     "11月29日是___式。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "二十四", "La semana de la ópera dura veinticuatro días.",
     "粤剧唱了___天。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "四", "Cuatro artistas famosos comparten el escenario de clausura.",
     "闭幕式上，___位名家同台。", instr="Completa", size=20, gap=6)
e.head("C　数字与日期　Números", 25)
e.glossline("Responde con fechas y números de la página 3.")
e.ex("A2", "完成句子", "6", "La semana de la ópera empezó el 6 nov.",
     "粤剧周11月___日开锣。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "29", "La ceremonia de clausura es el 29 nov.",
     "闭幕式在11月___日。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "67", "La exposición de crisantemos es la 67.ª.",
     "羊城菊会是第___届。", instr="Completa", size=20, gap=6)
e.ex("A2", "完成句子", "23", "El 29 nov. es la 23.ª función del Día de la Ópera Cantonesa.",
     "11月29日是第___届粤剧日展演。", instr="Completa", size=20, gap=6)
e.head("D　词语配对　Emparejar", 25)
e.match_set("A2", "词汇配对",
            ["粤剧", "菊会", "闭幕", "惠民"],
            ["一个活动结束了，最后的一场演出",
             "广东的地方戏，唱腔好听",
             "看菊花的活动，秋天开",
             "给老百姓的，不贵的"],
            ["b", "c", "a", "d"],
            ["粤剧 = ópera cantonesa, b", "菊会 = una exposición de crisantemos, c", "闭幕 = la clausura, a", "惠民 = para el pueblo, d"],
            instr="Empareja las palabras")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-wenhua.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 体育 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("体育　Deporte", "Lucerna", "Level B1　S16决赛打完　Worlds S16: la final ya se jugó")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("S16：BLG是冠军", 32)
f.byline("Redacción Lucerna　Nivel de lectura B1")
f.para("11月15日星期日凌晨3点，S16总决赛在纽约巴克莱中心打完。BLG 3比1打赢GEN，拿了冠军。这是BLG第一次拿S赛冠军。")
f.para("决赛是BO5。第一局，GEN赢了；第二局、第三局、第四局，BLG都赢了。现场的大屏幕上打出了“2026 WORLD CHAMPION”，BLG的队员捧起了奖杯。")
f.para("BLG的中单Knight拿了总决赛最有价值选手。BLG在一届比赛里打赢了四支韩国队：瑞士轮打赢HLE，八强3比0打赢DK，半决赛3比1打赢T1，决赛3比1打赢GEN。")
f.para("GEN也很强：瑞士轮3胜0负，八强3比0，半决赛3比0，只丢了一小局。可是决赛输了，GEN拿了亚军。LPL上一次拿冠军是2021年的EDG，1834天过去了，五年了。")
f.para("BLG的路不好走：瑞士轮2胜2负，差一点就回家了。从那以后，一场一场赢，一直赢到冠军。先输后赢，最难的是心态不倒。")
f.para("冬天还有别的比赛：雪季开始了。长白山11月21日开板，吉林的新雪季开板仪式在11月28日，松花湖。河北的冰雪嘉年华11月8日开始了，北京的冰雪季11月6日开始，有17条冰雪旅游线路。")
f.gloss("guànjūn 冠军 — el campeón · yàjūn 亚军 — el segundo · xīntài 心态 — la propia actitud · kāibǎn 开板 — (una estación de esquí) abrir la temporada.")
f.end_report()

# ---- schedule (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "S16 赛程　Resultados S16 (hora de Pekín)", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
sched = [
    "总决赛 — 11月15日凌晨3点，BLG 3比1 GEN，纽约巴克莱中心，BO5",
    "半决赛 — 11月8日 GEN 3比0 IG，9日 BLG 3比1 T1，早上6点",
    "四分之一决赛 — 11月4日 IG 3比1 TES，5日 GEN 3比0 LYON，6日 BLG 3比0 DK，7日 T1 3比1 KC",
    "BLG的路 — 瑞士轮赢下HLE，淘汰赛连赢DK、T1、GEN",
]
syy = ly + 72
for s_ in sched:
    syy = p.para(MX, syy + 22, s_, 22, "serif", False, INK, 1323, 1.4) + 6
p.para(MX, syy + 14, "Resultados completos, 15 nov. 2026. Fuentes: crónicas de 新京报 (Sina), 中关村在线 y 华商网, 15 nov.; guía S16 para espectadores (horas de Pekín).", 20.5, "serif", False, GREY, 1323, 1.4)

# col 3: facts + match words (no photo: the S16 story is told in words and results)
ix = COLX[3]
facts = ["11月15日 03:00 — 决赛 BLG 3比1 GEN",
         "11月21日 — 长白山开板",
         "11月28日 — 吉林开板仪式",
         "11月6日 — 北京冰雪季开始"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "体育小日历　Fechas deportivas", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
mwords = [("冠军", "guànjūn — el campeón, el ganador."),
          ("亚军", "yàjūn — el segundo, el segundo puesto."),
          ("开板", "kāibǎn — una estación de esquí abre la temporada.")]
mh = 62 + sum(len(wrap(m[0] + " " + m[1], "serif", False, 21.5, CW - 44)) * 30.5 + 14 for m in mwords) + 30
p.rect(ix, ay3, CW, mh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "看比赛的中文　Palabras", 24, "sans", True, OLIVE)
yy3 += 52
for w_, d_ in mwords:
    yy3 = p.para(ix + 22, yy3 + 21, w_ + " " + d_, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + mh + 26
etvous = "你呢？你看了S16总决赛吗？凌晨3点，你起来看了吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Viste la final S16? ¿Te levantaste a las 3 de la mañana? Escribe dos frases en chino.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Viste la final S16? ¿Te levantaste a las 3 de la mañana? Escribe dos frases en chino.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- P4 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Ejercicios", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　读一读选一选　Leer y elegir", 25)
e.glossline("Lee la página 4 y elige la mejor respuesta.")
e.ex("B1", "单选", "A", "BLG ganó a GEN por 3-1 en la final.",
     "决赛，BLG打赢了哪个队？ A. GEN · B. T1 · C. DK", size=20, gap=6)
e.ex("B1", "单选", "A", "BLG perdió la primera partida y luego ganó tres seguidas.",
     "决赛第一局，谁赢了？ A. GEN · B. BLG · C. IG", size=20, gap=6)
e.ex("B1", "单选", "A", "Knight ganó el premio al jugador más valioso de la final.",
     "总决赛最有价值选手是谁？ A. Knight · B. Bin · C. Ruler", size=20, gap=6)
e.ex("B1", "单选", "A", "GEN terminó segundo, subcampeón.",
     "GEN拿了什么？ A. 亚军 · B. 冠军 · C. 季军", size=20, gap=6)
e.ex("B1", "单选", "A", "La montaña Changbai abrió el 21 nov.",
     "长白山哪天开板？ A. 11月21日 · B. 11月28日 · C. 11月6日", size=20, gap=6)
e.head("B　词语填空　Huecos de palabras", 25)
e.glossline("Rellena cada hueco con la palabra correcta.")
e.ex("B1", "完成句子", "GEN", "BLG ganó a GEN por 3-1 en la final.",
     "决赛，BLG 3比1打赢了___。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "Knight", "Knight ganó el premio al jugador más valioso de la final.",
     "总决赛最有价值选手是___。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "四", "BLG ganó a cuatro equipos coreanos en un mismo Worlds.",
     "BLG在一届比赛里打赢了___支韩国队。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "亚军", "yàjūn — GEN terminó segundo.",
     "GEN拿了___。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "28", "Jilin: apertura de temporada el 28 nov.",
     "吉林的新雪季开板仪式在11月___日。", instr="Completa", size=20, gap=6)
e.head("C　读赛程　Leer el calendario", 25)
e.glossline("Lee el calendario de la página 4.")
e.ex("B1", "完成句子", "15", "La final fue el 15 nov.",
     "总决赛在11月___日凌晨3点。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "8", "GEN ganó a IG el 8 nov.",
     "半决赛，GEN 3比0打赢IG，在11月___日。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "9", "BLG ganó a T1 el 9 nov.",
     "半决赛，BLG 3比1打赢T1，在11月___日。", instr="Completa", size=20, gap=6)
e.ex("B1", "完成句子", "2", "BLG quedó 2-2 en la fase suiza.",
     "BLG在瑞士轮2胜___负。", instr="Completa", size=20, gap=6)
e.head("D　词语配对　Emparejar", 25)
e.match_set("B1", "词汇配对",
            ["冠军", "亚军", "开板", "心态"],
            ["滑雪场冬天开始营业",
             "比赛里第二名",
             "心里怎么想，稳不稳",
             "比赛里第一名，拿奖杯的队"],
            ["d", "b", "a", "c"],
            ["冠军 = el campeón, d", "亚军 = el segundo, b", "开板 = una estación de esquí abre, a", "心态 = la propia actitud, c"],
            instr="Empareja las palabras")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-tiyu.svg")
print("P4 saved, exercises so far:", len(REG))
