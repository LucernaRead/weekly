# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURA", "Lucerna", "УРОВЕНЬ A2 → B1　GTA VI и кино декабря　GTA VI e o cinema de dezembro")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("GTA VI вышла: 13 лет ожидания", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2 → B1")
f.para("19 ноября вышла GTA VI — самая ожидаемая игра года. GTA VI вышла 19 ноября — после 13 лет ожидания: игру ждали с 2013 года, а выход переносили два раза.")
f.para("Игра вышла только на PS5 и Xbox Series X|S, а версии для компьютера пока нет. За первые сутки игра собрала больше 2,3 миллиарда долларов — так пишут «Ведомости».")
f.para("В России игра официально не продаётся: Sony, Microsoft и Take-Two остановили продажи ещё в 2022 году. Российской картой оплатить игру нельзя — поэтому россияне ищут PS5 и смотрят стримы.")
f.para("А в декабре — кино: 2 декабря — «Человек с мешком», 3 декабря выходят мультфильм «Ведьмин лес», триллер «Вершина» и «Сказочные выходные». 10 декабря — «Ёлки 13», а 17 декабря — «Зима в Простоквашино» и «Три богатыря и Гуси-лебеди». 23 декабря — «Иван Царевич и Серый Волк 7».")
f.gloss("ожидание espera · переносили adiado · стрим transmissão.")
f.head("А ЧТО СМОТРЯТ РОССИЯНЕ?", 25)
f.para("По запросам «Яндекса», россияне смотрят сериалы «Мосгаз» — Москва 1984 года, «Тяжёлый люкс» — отец и сын Янковские, и «Полярный» — Витя Мясник уезжает на юг.")
f.para("А вы играете в GTA VI? Или ждёте версию для компьютера? Напишите нам — что вы смотрите и во что играете?")
f.gloss("сериал série · уезжает vai-se embora.")
f.end_report()

ix = COLX[3]
facts = ["GTA VI вышла 19 ноября.",
         "Только PS5 и Xbox, ПК нет.",
         "За сутки — больше $2,3 млрд.",
         "10 декабря — «Ёлки 13».",
         "17 декабря — «Простоквашино».",
         "23 декабря — «Иван Царевич 7»."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["В кино 3 декабря: «Ведьмин лес».",
         "Дома: сериал «Мосгаз».",
         "В декабре: «Ёлки 13» в кино."]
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
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lê a página 3 e escolhe a resposta correta.")
e.ex("A2", "Escolha múltipla", "A", "GTA VI saiu a 19 de novembro",
     "Когда вышла GTA VI? A. 19 ноября · B. 17 декабря · C. 3 декабря", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "Só na PS5 e na Xbox",
     "На каких платформах вышла GTA VI? A. Только на ПК · B. PS5 и Xbox · C. Только на PS5", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "«Yolki 13» estreia a 10 de dezembro",
     "Когда выходят «Ёлки 13»? A. 3 декабря · B. 10 декабря · C. 23 декабря", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "Vendas suspensas desde 2022",
     "Почему GTA VI официально не продаётся в России? A. Игра не готова · B. Продажи остановили в 2022 году · C. Нет PS5", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "C", "Mais de 2,3 mil milhões de dólares no primeiro dia",
     "Сколько собрала GTA VI за первые сутки? A. $2,3 млн · B. $2,3 тыс. · C. Больше $2,3 млрд", size=20, gap=8)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Completa a forma verbal ou o caso correto.")
e.ex("B1", "Completar frases", "вышла", "выйти → вышла",
     "GTA VI ___ 19 ноября. (выйти)", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "переносили", "переносить → переносили",
     "Выход игры ___ два раза. (переносить)", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "смотрят", "смотреть → смотрят",
     "Россияне ___ стримы и ищут PS5. (смотреть)", instr="Completar frases", size=20, gap=8)
e.ex("A2", "Completar frases", "ждали", "ждать → ждали",
     "Игру ___ 13 лет. (ждать)", instr="Completar frases", size=20, gap=8)
e.ex("B1", "Completar frases", "декабря", "10 + genitivo: декабря",
     "«Ёлки 13» выходят 10 ___. (декабрь)", instr="Completar frases", size=20, gap=8)
e.head("C　ИГРЫ И КИНО", 25)
e.match_set("B1", "Associação de palavras",
            ["GTA VI", "«Ведьмин лес»", "«Ёлки 13»", "«Мосгаз»"],
            ["сериал про Москву 1984 года",
             "игра, вышедшая 19 ноября",
             "мультфильм, выходит 3 декабря",
             "новогодняя комедия, выходит 10 декабря"],
            ["b", "c", "d", "a"],
            ["GTA VI b", "A floresta da bruxa c", "Yolki 13 d", "Mosgaz a"],
            instr="Associa")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Forma frases corretas com as palavras.")
e.ex("A2", "Construção de frases", "GTA VI вышла 19 ноября.", "Sujeito + verbo + tempo",
     "GTA VI / вышла / 19 ноября → ___", instr="Construção de frases", size=20, gap=8)
e.ex("A2", "Construção de frases", "Игру ждали 13 лет.", "Objeto + verbo + tempo",
     "игру / ждали / 13 лет → ___", instr="Construção de frases", size=20, gap=8)
e.ex("B1", "Construção de frases", "10 декабря «Ёлки 13» выходят в прокат.", "O tempo primeiro, o verbo em segundo",
     "10 декабря / «Ёлки 13» / выходят в прокат → ___", instr="Construção de frases", size=20, gap=8)
e.ex("B1", "Construção de frases", "Россияне смотрят сериал «Мосгаз».", "Sujeito + verbo + objeto",
     "россияне / смотрят / сериал «Мосгаз» → ___", instr="Construção de frases", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　DESPORTO", "Lucerna", "УРОВЕНЬ B1　15-й тур: итоги + 16-й тур　15.ª rodada: resultados + 16.ª rodada")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 960, tag="P4-main")
f.title("15-й тур: «Рубин» обыграл «Зенит» 3:1", 32)
f.byline("От спортивной редакции Lucerna　Уровень чтения: B1")
f.para("15-й тур играли 20–22 ноября — все восемь матчей. «Рубин» обыграл «Зенит» 3:1 в Казани: это уже четвёртое поражение «Зенита» в сезоне. А ЦСКА проиграл дома «Ахмату» 1:2 — второй раз подряд.")
f.para("Динамо выиграло первый круг — 32 очка после 15 туров. «Динамо» (Москва) — первое: 10 побед, 2 ничьи, 3 поражения, мячи 24–14. «Зенит» — второй, 31 очко, «Спартак» — третий, 30 очков.")
f.para("А сборная? 17 ноября Россия выиграла у Венесуэлы 2:0 в Краснодаре. Оба гола забил капитан Алексей Миранчук — на 59-й и 75-й минутах. Команда играла в ретро-форме: матч посвящён 100-летию Никиты Симоняна и 70-летию олимпийского золота СССР 1956 года.")
f.para("16-й тур играют 28–30 ноября. Результаты тура на момент сдачи номера, 23 ноября, ещё неизвестны — об итогах читайте в VOL.7. А 17-й тур — 4–6 декабря, последний тур перед зимней паузой.")
f.gloss("первый круг primeiro turno · поражение derrota · пауза pausa.")
f.end_report()

bx = COLX[3]
image(p, "football1912.jpg", bx, 200, CW, 250)
cy4 = caption(p, bx, 450, CW, "Сборная России по футболу на Олимпиаде 1912 года. Футболу в России — больше ста лет.",
              "Фото: автор неизвестен, 1912 — общественное достояние (Wikimedia Commons)")
tab = ["1. «Динамо» — 32 очка.",
       "2. «Зенит» — 31 очко.",
       "3. «Спартак» — 30 очков.",
       "4. «Краснодар» — 27 очков."]
sy4 = cy4 + 22
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in tab) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "ТАБЛИЦА ПОСЛЕ 15 ТУРОВ", 24, "sans", True, OLIVE)
yy4 += 52
for t in tab:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4 + sh4)

ty = 1000
p.text(MX, ty, "15-Й ТУР: РЕЗУЛЬТАТЫ　Resultados da 15.ª rodada", 26, "sans", True, OLIVE)
fix15 = [
    ("Пт 20.11.", "«Ростов» — «Крылья Советов» 3:0"),
    ("Сб 21.11.", "«Оренбург» — «Балтика» 0:2"),
    ("Сб 21.11.", "«Акрон» — «Факел» 0:2"),
    ("Сб 21.11.", "«Рубин» — «Зенит» 3:1"),
    ("Сб 21.11.", "ЦСКА — «Ахмат» 1:2"),
    ("Вс 22.11.", "«Динамо» — «Краснодар» 1:1"),
    ("Вс 22.11.", "«Динамо» Мх — «Спартак» 1:1"),
    ("Вс 22.11.", "«Родина» — «Локомотив» 0:1"),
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
p.text(MX, ty2, "16-Й ТУР: 28–30 НОЯБРЯ　Jornada 16: 28–30 de novembro", 26, "sans", True, OLIVE)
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
yy = ty2 + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix16[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty3 = yy + 24
p.text(MX, ty3, "17-Й ТУР: 4–6 ДЕКАБРЯ　17.ª rodada: 4–6 de dezembro", 26, "sans", True, OLIVE)
dy17 = p.para(MX, ty3 + 34, "4 декабря, пятница, 19:30: «Динамо» Мх — «Крылья Советов». 5 декабря: «Акрон» — «Оренбург», «Родина» — ЦСКА, «Зенит» — «Балтика», «Ахмат» — «Локомотив». 6 декабря: «Факел» — «Ростов», дерби «Спартак» — «Динамо» (17:00) и «Краснодар» — «Рубин».", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
print("P4 tables end", dy17)

ey = dy17 + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCÍCIOS DA PÁGINA 4", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lê a página 4 e escolhe a resposta correta.")
e.ex("B1", "Escolha múltipla", "A", "O Rubin venceu o Zenit por 3:1",
     "Какой счёт матча «Рубин» — «Зенит»? A. 3:1 · B. 1:2 · C. 1:1", size=19.5, gap=6)
e.ex("B1", "Escolha múltipla", "C", "O Dínamo ganhou o primeiro turno",
     "Кто выиграл первый круг? A. «Зенит» · B. «Спартак» · C. «Динамо»", size=19.5, gap=6)
e.ex("B1", "Escolha múltipla", "B", "Dínamo com 32 pontos",
     "Сколько очков у «Динамо» после 15 туров? A. 31 · B. 32 · C. 30", size=19.5, gap=6)
e.ex("B1", "Escolha múltipla", "B", "O dérbi de 6 de dezembro",
     "Когда дерби «Спартак» — «Динамо»? A. 5 декабря · B. 6 декабря · C. 4 декабря", size=19.5, gap=6)
e.ex("B1", "Escolha múltipla", "C", "Miranchuk marcou dois golos",
     "Кто забил оба гола в матче с Венесуэлой? A. Каримов · B. Комличенко · C. Миранчук", size=19.5, gap=6)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Números e resultados da página 4.")
e.ex("A2", "Completar frases", "3:1", "Rubin 3:1 Zenit",
     "«Рубин» — «Зенит» ___.", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "32", "Dínamo com 32 pontos",
     "У «Динамо» после 15 туров ___ очка.", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "75-й", "Segundo golo aos 75 minutos",
     "Миранчук забил второй гол на ___ минуте.", instr="Completar frases", size=19.5, gap=6)
e.ex("A2", "Completar frases", "19:30", "Começa às 19:30",
     "Матч «Факел» — «Спартак» начнётся в ___.", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "17:00", "Começa às 17:00",
     "Дерби «Спартак» — «Динамо» начнётся в ___.", instr="Completar frases", size=19.5, gap=6)
e.head("C　КОМАНДЫ И МАТЧИ", 25)
e.match_set("B1", "Associação de palavras",
            ["«Рубин»", "ЦСКА", "«Балтика»", "«Факел»"],
            ["играет с «Зенитом» 28 ноября",
             "играет со «Спартаком» 30 ноября",
             "играет с «Акроном» 28 ноября",
             "играет с «Ахматом» 28 ноября"],
            ["c", "a", "d", "b"],
            ["Rubin c", "CSKA a", "Baltika d", "Fakel b"],
            instr="Associa")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("O tempo correto do verbo entre parênteses.")
e.ex("B1", "Completar frases", "выиграла", "выиграть → выиграла",
     "Россия ___ у Венесуэлы 2:0. (выиграть)", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "обыграл", "обыграть → обыграл",
     "«Рубин» ___ «Зенит» 3:1. (обыграть)", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "проиграл", "проиграть → проиграл",
     "ЦСКА ___ «Ахмату» 1:2. (проиграть)", instr="Completar frases", size=19.5, gap=6)
e.ex("B1", "Completar frases", "начнётся", "начаться → начнётся",
     "17-й тур ___ 4 декабря. (начаться)", instr="Completar frases", size=19.5, gap=6)
e.end_report()
# --- Andreeva / Trusova box in the free space below the exercises (col 3) ---
abx = COLX[3]
aby = 2100
atext = ("Мирра Андреева выиграла Итоговый турнир WTA: в финале — 7:5, 6:3 против Элины Свитолиной. "
         "Пять побед в пяти матчах — и ни одного проигранного сета. "
         "Первая россиянка-победительница с Марии Шараповой (2004). "
         "По итогам сезона — второе место в рейтинге WTA. "
         "Александра Игнатова (Трусова) — в финале Гран-при ISU (10–13 декабря, Чунцин).")
ah = 62 + len(wrap(atext, "serif", False, 20.5, CW - 44)) * 29 + 32
p.rect(abx, aby, CW, ah, fill="#f0eee5")
ayy = aby + 16
p.text(abx + 22, ayy + 26, "АНДРЕЕВА — ЧЕМПИОНКА", 24, "sans", True, OLIVE)
ayy += 52
ayy = p.para(abx + 22, ayy + 21, atext, 20.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 andreeva ends", ayy)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
