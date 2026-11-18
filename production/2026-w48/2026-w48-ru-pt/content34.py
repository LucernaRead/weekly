# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURA", "Lucerna", "УРОВЕНЬ A2 → B1　День матери 29 ноября: история и традиции　Dia da Mãe a 29 de novembro: história e tradições")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("День матери: 29 ноября", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2 → B1")
f.para("В воскресенье, 29 ноября, — День матери. В России его отмечают в последнее воскресенье ноября. В 2026 году праздник выпадает на 29 ноября — в последний день нашей недели.")
f.para("Праздник молодой: его учредили в 1998 году указом президента Бориса Ельцина. Впервые День матери отметили 29 ноября 1998 года. Выходного в этот день нет: праздник всегда выпадает на воскресенье.")
f.para("Символ праздника — незабудка, нежный синий цветок. Он значит: память, верность и любовь. В школах и детских садах дети готовят открытки своими руками, учат стихи и устраивают концерты для мам.")
f.para("Поздравляют не только мам, но и бабушек — и женщин, которые готовятся стать мамами. По всей стране проходит акция «Мама, я тебя люблю!»: волонтёры раздают открытки у метро и в торговых центрах.")
f.gloss("учредили instituído · верность lealdade · волонтёры voluntários.")
f.head("А ЧТО ПОДАРИТЬ МАМЕ?", 25)
f.para("Лучший подарок — своими руками: открытка, рисунок, стихи. А если покупать — «чёрная пятница» 27 ноября: скидки на маркетплейсах, а подарок — уже 29 ноября!")
f.para("А ещё — просто позвонить маме, если она живёт в другом городе. Или приехать в гости: время вместе — тоже подарок.")
f.gloss("своими руками feito à mão · в гости vir de visita.")
f.end_report()

ix = COLX[3]
facts = ["День матери — 29 ноября.",
         "Праздник учредили в 1998 году.",
         "Символ праздника — незабудка.",
         "Акция «Мама, я тебя люблю!».",
         "26 ноября — «Голодные игры».",
         "26 ноября — «Александр I»."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["В кино 26 ноября: «Голодные игры».",
         "С мамой: открытка своими руками.",
         "В воскресенье: позвонить маме."]
sy3b = sy3 + sh + 24
shb = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ideas) + 32
p.rect(ix, sy3b, CW, shb, fill="#f0eee5")
yy3 = sy3b + 16
p.text(ix + 22, yy3 + 26, "КАК ПРОВЕСТИ ВЕЧЕР", 24, "sans", True, OLIVE)
yy3 += 52
for t in ideas:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3b + shb)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCÍCIOS DA PÁGINA 3", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")  # fix1 R2-D3
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lê a página 3 e escolhe a resposta correta.")
e.ex("A2", "Escolha múltipla", "C", "Dia da Mãe a 29 de novembro",
     "Когда День матери в 2026 году? A. 27 ноября · B. 28 ноября · C. 29 ноября", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "A", "O Dia da Mãe foi criado em 1998",
     "День матери учредили... A. в 1998 году · B. в 2008 году · C. в 2013 году", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "O não-me-esqueças é o símbolo do Dia da Mãe",
     "Символ Дня матери — это... A. роза · B. незабудка · C. ромашка", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "C", "Jogos da Fome estreia a 26 de novembro",
     "«Голодные игры: Рассвет жатвы» выходят... A. 19 ноября · B. 25 ноября · C. 26 ноября", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "«Alexandre I» fala de um imperador",
     "«Александр I» — это фильм о... A. императоре · B. футболисте · C. художнике", size=20, gap=8)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Completa a forma verbal ou o caso correto.")
e.ex("B1", "Completar frases", "отмечают", "отмечать → отмечают",
     "День матери ___ в последнее воскресенье ноября. (отмечать)", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "учредили", "учредить → учредили",
     "Праздник ___ в 1998 году. (учредить)", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "поздравляют", "поздравлять → поздравляют",
     "В этот день ___ мам и бабушек. (поздравлять)", instr="Completar frases", size=20, gap=8)
e.ex("A2", "Completar frases", "подарить", "подарить = oferecer (uma prenda)",
     "Маме можно ___ открытку. (подарить)", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "ноября", "29 + genitivo: ноября",
     "День матери будет 29 ___. (ноябрь)", instr="Completar frases", size=20, gap=8)
e.head("C　КИНО И ПРАЗДНИК", 25)
e.match_set("B1", "Associação de palavras",
            ["незабудка", "приквел", "открытка", "император"],
            ["фильм о прошлых событиях франшизы",
             "правитель страны",
             "цветок — символ Дня матери",
             "карточка с поздравлением своими руками"],
            ["c", "a", "d", "b"],
            ["não-me-esqueças c", "prequela a", "cartão de felicitações d", "imperador b"],
            instr="Associa")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Forma frases corretas com as palavras.")
e.ex("A2", "Construção de frases", "День матери будет 29 ноября.", "Sujeito + verbo + tempo",
     "День матери / будет / 29 ноября → ___", instr="Construção de frases", size=20, gap=8)
e.ex("A2", "Construção de frases", "Незабудка — символ Дня матери.", "sujeito + cópula + predicativo",
     "незабудка / — символ / Дня матери → ___", instr="Construção de frases", size=20, gap=8)
e.ex("B1", "Construção de frases", "В четверг «Голодные игры» выходят в прокат.", "O tempo primeiro, o verbo em segundo lugar",
     "в четверг / «Голодные игры» / выходят в прокат → ___", instr="Construção de frases", size=20, gap=8)
e.ex("B1", "Construção de frases", "Маме можно подарить открытку.", "poder + infinitivo",
     "маме / можно / подарить открытку → ___", instr="Construção de frases", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　DESPORTO", "Lucerna", "УРОВЕНЬ B1　Сборная: 3:2 в Ташкенте + 15-й тур　A selecção: 3:2 em Tasquente + jornada 15")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1020, tag="P4-main")
f.title("Сборная: камбэк 3:2 в Ташкенте", 32)
f.byline("От спортивной редакции Lucerna　Уровень чтения: B1")
f.para("12 ноября сборная России играла с Узбекистаном в Ташкенте. К 70-й минуте счёт был 0:2: на 5-й минуте Виктор Мелехин забил в свои ворота, а на 46-й минуте Бехруз Каримов забил свой первый гол за сборную.")
f.para("А потом — камбэк за девять минут! Николай Комличенко, вышедший на замену, забил на 70-й и 75-й минутах, а на 79-й минуте Алексей Миранчук забил победный гол. Итог — 3:2, первая победа России над Узбекистаном в истории: прошлая встреча, в 2022 году, закончилась 0:0.")
f.para("17 ноября, во вторник, сборная играет с Венесуэлой в Краснодаре, в 19:00. Сборные раньше никогда не встречались, а этот матч — последний для сборной в 2026 году. Команда сыграет в ретро-форме — к 100-летию Никиты Симоняна.")
# PATCH-R15 (2026-11-16): 15-й тур играют 20–22 ноября, т.е. ПОСЛЕ сдачи
# номера (16 ноября). После 22 ноября заменить этот абзац на итоги тура:
# счёт всех восьми матчей + новая таблица; расписание ниже — в результаты.
f.para("А 20 ноября возвращается чемпионат: 15-й тур играют 20–22 ноября. Результаты тура на момент сдачи номера, 16 ноября, ещё неизвестны — об итогах читайте в VOL.6. А 16-й тур — 28–30 ноября, центральный матч — ЦСКА — «Зенит».")
f.gloss("вышедший на замену suplente que entrou · прошлая встреча o último encontro · на момент сдачи ao fecho da edição.")
f.end_report()

bx = COLX[3]
image(p, "football1912.jpg", bx, 200, CW, 250)
cy4 = caption(p, bx, 450, CW, "Сборная России по футболу на Олимпиаде 1912 года. Футболу в России — больше ста лет.",
              "Фото: автор неизвестен, 1912 — общественное достояние (Wikimedia Commons)")
tab = ["1–2. «Зенит» и «Динамо» — 31 очко.",
       "3. «Спартак» — 29 очков.",
       "4–5. «Краснодар» и ЦСКА — 26 очков.",
       "15. «Локомотив» — зона вылета."]
sy4 = cy4 + 22
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in tab) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "ТАБЛИЦА: ТОП-5", 24, "sans", True, OLIVE)
yy4 += 52
for t in tab:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4 + sh4)

ty = 1080
p.text(MX, ty, "15-Й ТУР: РАСПИСАНИЕ　Jornada 15: calendário", 26, "sans", True, OLIVE)
fix15 = [
    ("Пт 20.11. 19:30", "«Ростов» — «Крылья Советов»"),
    ("Сб 21.11. 13:00", "«Оренбург» — «Балтика»"),
    ("Сб 21.11. 15:15", "«Акрон» — «Факел»"),
    ("Сб 21.11. 17:30", "«Рубин» — «Зенит»"),
    ("Сб 21.11. 19:45", "ЦСКА — «Ахмат»"),
    ("Вс 22.11. 14:00", "«Динамо» — «Краснодар»"),
    ("Вс 22.11. 16:30", "«Динамо» Мх — «Спартак»"),
    ("Вс 22.11. 19:00", "«Родина» — «Локомотив»"),
]
half = (RIGHT - MX - 28) // 2
yy = ty + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix15[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty2 = yy + 24
p.text(MX, ty2, "СБОРНАЯ: ТАШКЕНТ И КРАСНОДАР　Seleção: Tasquente e Krasnodar", 26, "sans", True, OLIVE)
nteam = ("12 ноября, четверг, 18:00 (Москва): Узбекистан — Россия 2:3, Ташкент, стадион «Пахтакор». "
         "Голы: Мелехин, 5 (в свои ворота); Каримов, 46; Комличенко, 70, 75; Миранчук, 79. "
         "17 ноября, вторник, 19:00: Россия — Венесуэла, Краснодар, «Ozon Арена». "
         "Первая встреча сборных в истории; матч посвящён 100-летию Никиты Симоняна, команда сыграет в ретро-форме. "
         "Результат матча с Венесуэлой на момент сдачи номера (16 ноября) неизвестен — итоги в VOL.6. "
         "Трансляция — «Первый канал» и Okko.")
ny = p.para(MX, ty2 + 34, nteam, 20.5, "serif", False, INK, RIGHT - MX, 1.42)
ty3 = ny + 18
p.text(MX, ty3, "16-Й ТУР: 28–30 НОЯБРЯ　Jornada 16: 28–30 de novembro", 26, "sans", True, OLIVE)
fix16 = [
    ("Сб 28.11. 14:00", "«Рубин» — «Акрон»"),
    ("Сб 28.11. 16:30", "ЦСКА — «Зенит»"),
    ("Сб 28.11. 19:00", "«Балтика» — «Ахмат»"),
    ("Вс 29.11. 13:00", "«Оренбург» — «Родина»"),
    ("Вс 29.11. 15:15", "«Ростов» — «Краснодар»"),
    ("Вс 29.11. 17:30", "«Крылья Советов» — «Динамо»"),
    ("Вс 29.11. 19:45", "«Локомотив» — «Динамо» Мх"),
    ("Пн 30.11. 19:30", "«Факел» — «Спартак»"),
]
yy = ty3 + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix16[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
print("P4 tables end", yy)

ey = yy + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCÍCIOS DA PÁGINA 4", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")  # fix1 R2-D3
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lê a página 4 e escolhe a resposta correta.")
e.ex("B1", "Escolha múltipla", "A", "Usbequistão 2:3 Rússia",
     "Какой счёт матча Узбекистан — Россия? A. 2:3 · B. 3:2 · C. 0:0", size=19.5, gap=6)
e.ex("B1", "Escolha múltipla", "B", "Bis de Komlichenko",
     "Кто забил два гола за сборную России? A. Миранчук · B. Комличенко · C. Каримов", size=19.5, gap=6)
e.ex("B1", "Escolha múltipla", "A", "A jornada 15 começa a 20 de novembro",
     "Когда начнётся 15-й тур? A. 20 ноября · B. 28 ноября · C. 17 ноября", size=19.5, gap=6)
e.ex("B1", "Escolha múltipla", "B", "Jogo grande da jornada 16: CSKA contra Zenit",
     "Центральный матч 16-го тура — это... A. «Рубин» — «Акрон» · B. ЦСКА — «Зенит» · C. «Факел» — «Спартак»", size=19.5, gap=6)
e.ex("B1", "Escolha múltipla", "B", "Contra a Venezuela em Krasnodar",
     "Сборная играет с Венесуэлой... A. в Ташкенте · B. в Краснодаре · C. в Москве", size=19.5, gap=6)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Números e resultados da página 4.")
e.ex("A2", "Completar frases", "2:3", "Usbequistão 2:3 Rússia",
     "Узбекистан — Россия ___.", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "70-й", "Primeiro golo aos 70 minutos",
     "Комличенко забил первый гол на ___ минуте.", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "79-й", "Golo da vitória aos 79 minutos",
     "Миранчук забил победный гол на ___ минуте.", instr="Completar frases", size=19.5, gap=6)
e.ex("A2", "Completar frases", "19:00", "Começa às 19:00",
     "Матч Россия — Венесуэла начнётся в ___.", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "16:30", "Começa às 16:30",
     "Матч ЦСКА — «Зенит» начнётся в ___.", instr="Completar frases", size=19.5, gap=6)
e.head("C　КОМАНДЫ И МАТЧИ", 25)
e.match_set("B1", "Associação de palavras",
            ["ЦСКА", "«Балтика»", "«Рубин»", "«Факел»"],
            ["играет с «Зенитом» 28 ноября",
             "играет со «Спартаком» 30 ноября",
             "играет с «Акроном» 28 ноября",
             "играет с «Ахматом» 28 ноября"],
            ["a", "d", "c", "b"],
            ["CSKA a", "Baltika d", "Rubin c", "Fakel b"],
            instr="Associa")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("O tempo correto do verbo entre parênteses.")
e.ex("B1", "Completar frases", "выиграла", "выиграть → выиграла",
     "Сборная России ___ у Узбекистана 3:2. (выиграть)", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "сыграет", "сыграть → сыграет",
     "17 ноября сборная ___ с Венесуэлой. (сыграть)", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "начнётся", "начаться → начнётся",
     "15-й тур ___ 20 ноября. (начаться)", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "забил", "забить → забил",
     "Каримов ___ свой первый гол за сборную. (забить)", instr="Completar frases", size=19.5, gap=6)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
