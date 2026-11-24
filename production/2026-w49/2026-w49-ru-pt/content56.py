# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　JOVENS", "Lucerna", "УРОВЕНЬ B1　GTA VI и «Алиса»　GTA VI e Alisa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("GTA VI: первая неделя после релиза", 32)
f.byline("От редакции Lucerna　Уровень чтения: B1")
f.para("GTA VI вышла 19 ноября — и первую неделю о ней говорят все: мемы о переносах, поиски PS5, стримы из Вайс-Сити. Игра стала главным событием месяца для молодёжи.")
f.para("Играть можно только на PS5 и Xbox Series X|S: версии для компьютера нет. В России игра официально не продаётся, а российской картой её не оплатить — поэтому многие смотрят стримы и ждут.")
f.para("Нейросети вторую неделю подряд в топе запросов. «Яндекс» запустил персональные ИИ-подсказки для «Алисы AI»: к ней идут и школьники с домашкой, и бабушки с вопросом, как солить капусту.")
f.para("А ещё на прошлой неделе были День студента (17 ноября) и день рождения Деда Мороза (18 ноября, Великий Устюг). Впереди — Новый год: ёлки, подарки и «Ёлки 13» в кино 10 декабря.")
f.gloss("мем meme · стрим transmissão · школьник aluno.")
f.head("А ВЫ ИГРАЕТЕ?", 25)
f.para("А вы играете в GTA VI — или только смотрите стримы? А «Алисой» пользуетесь: что вы любите спрашивать у «Алисы» — домашку или рецепты?")
f.para("Напишите нам два предложения: во что вы играете и что спрашиваете у «Алисы»? Лучшие письма — в VOL.7!")
f.gloss("рецепт receita · спросить perguntar.")
f.end_report()

ix = COLX[3]
facts = ["GTA VI вышла 19 ноября.",
         "Только PS5 и Xbox, ПК нет.",
         "За сутки — больше $2,3 млрд.",
         "13 лет ожидания, два переноса.",
         "Мемы, стримы, поиски PS5.",
         "«Алиса» — в топе вторую неделю."]
sy5 = 200
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "GTA VI: КОРОТКО", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
queries = ["«Вышла ли гта 6».",
           "PS5 — где купить.",
           "Стриптиз-клуб в игре.",
           "«Алиса» и нейросети.",
           "День студента — 17 ноября.",
           "День рождения Деда Мороза."]
sy5b = sy5 + sh5 + 24
sh5b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in queries) + 32
p.rect(ix, sy5b, CW, sh5b, fill="#f0eee5")
yy5 = sy5b + 16
p.text(ix + 22, yy5 + 26, "ЧТО ИЩУТ В «ЯНДЕКСЕ»", 24, "sans", True, OLIVE)
yy5 += 52
for t in queries:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
alice = ["«Алиса» отвечает на вопросы.",
         "Школьники — про домашку.",
         "Бабушки — как солить капусту."]
sy5c = sy5b + sh5b + 24
sh5c = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in alice) + 32
p.rect(ix, sy5c, CW, sh5c, fill=BOX)
yy5 = sy5c + 16
p.text(ix + 22, yy5 + 26, "АЛИСА AI", 24, "sans", True, OLIVE)
yy5 += 52
for t in alice:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 ends", sy5c + sh5c)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCÍCIOS DA PÁGINA 5", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lê a página 5 e escolhe a resposta correta.")
e.ex("A2", "Escolha múltipla", "A", "GTA VI saiu a 19 de novembro",
     "Когда вышла GTA VI? A. 19 ноября · B. 10 декабря · C. 1 декабря", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "A", "Toda a gente procura uma PS5",
     "Что ищут россияне после релиза? A. PS5 · B. Каток · C. Ярмарку", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "As dicas personalizadas da Alisa AI",
     "Что запустил «Яндекс» для «Алисы»? A. Новый каток · B. Персональные ИИ-подсказки · C. Новый сериал", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "Aniversário de Ded Moroz a 18 de novembro",
     "Когда день рождения Деда Мороза? A. 17 ноября · B. 18 ноября · C. 5 декабря", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "A", "Dia Internacional do Estudante a 17 de novembro",
     "Когда Международный день студента? A. 17 ноября · B. 18 ноября · C. 1 декабря", size=20, gap=8)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Completa com as palavras da página 5.")
e.ex("A2", "Completar frases", "мем", "мем = meme",
     "___ о переносах: шутка в интернете.", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "стрим", "стрим = transmissão",
     "___ из Вайс-Сити: видео из игры.", instr="Completar frases", size=20, gap=8)
e.ex("A2", "Completar frases", "школьник", "школьник = aluno",
     "___ спрашивает у «Алисы» домашку.", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "бабушка", "бабушка = avó",
     "___ спрашивает, как солить капусту.", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "рецепт", "рецепт = receita",
     "«Алиса» знает каждый ___.", instr="Completar frases", size=20, gap=8)
e.head("C　ИНТЕРНЕТ", 25)
e.match_set("B1", "Associação de palavras",
            ["мем", "стрим", "подсказка", "сериал"],
            ["видео из игры в интернете",
             "шутка в интернете",
             "фильм из нескольких серий",
             "совет от «Алисы»"],
            ["b", "a", "d", "c"],
            ["meme b", "transmissão a", "dica d", "série c"],
            instr="Associa")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Forma frases corretas com as palavras.")
e.ex("B1", "Construção de frases", "Россияне ищут PS5.", "Sujeito + verbo + objeto",
     "россияне / ищут / PS5 → ___", instr="Construção de frases", size=20, gap=8)
e.ex("A2", "Construção de frases", "Школьники спрашивают у «Алисы» домашку.", "Sujeito + verbo + objeto",
     "школьники / спрашивают у «Алисы» / домашку → ___", instr="Construção de frases", size=20, gap=8)
e.ex("B1", "Construção de frases", "Бабушки спрашивают, как солить капусту.", "Sujeito + verbo + subordinada",
     "бабушки / спрашивают, / как солить капусту → ___", instr="Construção de frases", size=20, gap=8)
e.ex("B1", "Construção de frases", "Не ждите версию для компьютера.", "Imperativo negativo: не ждите",
     "не ждите / версию для компьютера → ___", instr="Construção de frases", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР　EM PROFUNDIDADE", "Lucerna", "УРОВЕНЬ B2　Хоккей и Новый год　Hóquei no gelo e Ano Novo")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("Зима, хоккей и Новый год", 32)
f.byline("От редакции Lucerna　Уровень чтения: B2")
f.para("1 декабря — Всероссийский день хоккея: этот день отмечают с 2007 года, по инициативе Владислава Третьяка. А в 2026 году появился и официальный День хоккея — 22 декабря, день первых матчей первого чемпионата СССР, 1946 года. В ночь с 1 на 2 декабря Федерация хоккея проводит акцию «Ночь хоккея».")
f.para("Хоккей — часть русской зимы: от «Красной машины» до дворовых катков. Сборная СССР выиграла семь олимпийских золотых и 22 титула чемпионов мира. Имена Третьяка, Харламова и Буре знают все — а сегодня играют в КХЛ и катаются на дворовых катках.")
f.para("А 5 декабря — День добровольца. В декабре федеральных выходных нет, но 31 декабря — выходной: выходной день — по постановлению правительства №1466. Доброволец — человек, который помогает бесплатно: пожилым людям, приютам для животных и на новогодних акциях. А в декабре в Москве проходит фестиваль «Город неравнодушных» — праздник добрых дел.")
f.para("Месяц до Нового года: ярмарки, ёлочные базары, подарки. ГУМ-ярмарка открывается 1 декабря, а 31 декабря — выходной: можно спокойно готовиться к празднику. А в субботу — выспаться и посмотреть футбол: 17-й тур!")
f.gloss("доброволец voluntário · приют abrigo · базар mercado.")
f.end_report()

bx = COLX[3]
cal = ["30 ноября — 16-й тур: «Факел» — «Спартак»",
       "1 декабря — День хоккея, «Зима в Москве»",
       "4 декабря — каток в Парке Горького",
       "5 декабря — День добровольца",
       "6 декабря — дерби «Спартак» — «Динамо»"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 30.11–06.12", 24, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["За: зима — время катков и ярмарок.",
      "Против: мороз до −9 градусов."]
sy6b = sy6 + sh6 + 24
sh6b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in pc) + 32
p.rect(bx, sy6b, CW, sh6b, fill="#f0eee5")
yy6 = sy6b + 16
p.text(bx + 22, yy6 + 26, "ЗА И ПРОТИВ　PRÓS/CONTRAS", 24, "sans", True, OLIVE)
yy6 += 52
for t in pc:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", sy6b + sh6b)

dy = 1300
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　A SEMANA DIA A DIA", 26, "sans", True, OLIVE)
days = [("30", "пн"), ("1", "вт"), ("2", "ср"), ("3", "чт"), ("4", "пт"), ("5", "сб"), ("6", "вс")]
cellw = (RIGHT - MX) // 7
for i, (dn, wd) in enumerate(days):
    cx = MX + i * cellw
    if i in (5, 6):
        fillc = "#efe3bd"
    else:
        fillc = BOX
    p.rect(cx + 2, dy + 44, cellw - 4, 96, fill=fillc, stroke=LINE, sw=1.2)
    p.text(cx + cellw / 2, dy + 92, dn, 30, "serif", True, INK, anchor="middle")
    p.text(cx + cellw / 2, dy + 124, wd, 19, "sans", False, GREY, anchor="middle")
p.para(MX, dy + 168, "Светлое — будни (30 ноября — 4 декабря) · жёлтое — выходные (5–6 декабря) · 1 декабря — первый день зимы.", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "ЧЕМ ЗАЙМУТСЯ НА ЭТОЙ НЕДЕЛЕ?　УЧЕБНЫЕ ДАННЫЕ　DADOS DE PRÁTICA", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Это учебный опрос редакции для упражнений — не настоящая статистика. Este é um inquérito de prática da redação — não são estatísticas reais.", 19.5, "sans", False, OLIVE)
chart = [("Катки и прогулки", 32), ("Подарки и ярмарки", 28),
         ("Кино и сериалы", 22), ("Спорт по ТВ", 18)]
yy = chy + 84
for lab, val in chart:
    w_px = round(val * 600 / 38)
    p.text(MX, yy + 24, lab, 21.5, "serif", False, INK)
    p.rect(MX + 620, yy + 2, w_px, 30, fill=OLIVE)
    p.text(MX + 620 + w_px + 14, yy + 24, f"{val}%", 21.5, "sans", True, OLIVE)
    yy += 46
print("P6 chart ends", yy)

ey = yy + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCÍCIOS DA PÁGINA 6", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Responde com a faixa-calendário e o gráfico de prática.")
e.ex("B2", "Escolha múltipla", "B", "2 dias de folga na semana (sábado e domingo)",
     "Сколько выходных дней в неделе 30 ноября — 6 декабря? A. 0 · B. 2 · C. 5", size=20, gap=8)
e.ex("B2", "Completar frases", "5", "5 dias úteis na semana",
     "На этой неделе ___ рабочих дней.", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Escolha múltipla", "B", "Dados de treino: patinagem e passeios em primeiro lugar",
     "По учебным данным, больше всего людей... A. пойдут в кино · B. пойдут на катки и прогулки · C. займутся спортом по ТВ", size=20, gap=8)
e.ex("B2", "Completar frases", "28", "Dados de treino: 28 %",
     "По учебным данным, подарками и ярмарками займутся ___ % людей.", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Completar frases", "22", "Dados de treino: 22 %",
     "По учебным данным, кино и сериалами займутся ___ % людей.", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Escolha múltipla", "B", "Dia do Voluntário a 5 de dezembro",
     "Когда День добровольца? A. 1 декабря · B. 5 декабря · C. 6 декабря", size=20, gap=8)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Completa com as palavras da página 6.")
e.ex("B2", "Completar frases", "хоккей", "хоккей = hóquei no gelo",
     "1 декабря — Всероссийский день ___.", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Completar frases", "доброволец", "доброволец = voluntário",
     "___ помогает бесплатно.", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Completar frases", "приютам", "приют → приютам",
     "Волонтёры помогают пожилым людям и ___ для животных. (приют)", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Completar frases", "семь", "Sete ouros olímpicos",
     "Сборная СССР выиграла ___ олимпийских золотых.", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Completar frases", "22", "22 títulos mundiais",
     "Сборная СССР выиграла ___ титула чемпионов мира.", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Completar frases", "Третьяка", "Третьяк → genitivo Третьяка",
     "День хоккея отмечают по инициативе Владислава ___.", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "выходной", "выходной = dia de folga",
     "31 декабря — ___ день.", instr="Completar frases", size=20, gap=8)
e.ex("B2", "Completar frases", "мороз", "мороз = geada forte",
     "В декабре ночью ___ до −9 градусов.", instr="Completar frases", size=20, gap=8)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Junta as duas frases numa só.")
e.ex("B2", "Transformação de frases", "1 декабря — День хоккея, поэтому зима — время хоккея.", "поэтому = por isso",
     "1 декабря — День хоккея. Зима — время хоккея. → ___ (поэтому)", instr="Transformação de frases", size=20, gap=8)
e.ex("B2", "Transformação de frases", "5 декабря — День добровольца, а 6 декабря — дерби «Спартак» — «Динамо».", "а marca um contraste",
     "5 декабря — День добровольца. 6 декабря — дерби «Спартак» — «Динамо». → ___ (а)", instr="Transformação de frases", size=20, gap=8)
e.ex("B1", "Transformação de frases", "Одни идут на каток, а другие остаются дома.", "а marca um contraste",
     "Одни идут на каток. Другие остаются дома. → ___ (а)", instr="Transformação de frases", size=20, gap=8)
e.ex("B1", "Transformação de frases", "Люди смотрят хоккей или идут на каток.", "или = ou",
     "Люди смотрят хоккей. Люди идут на каток. → ___ (или)", instr="Transformação de frases", size=20, gap=8)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
