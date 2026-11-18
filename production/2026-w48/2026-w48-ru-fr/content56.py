# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　JEUNESSE", "Lucerna", "УРОВЕНЬ B1　«Чёрная пятница»: 27 ноября　« Black Friday » : 27 novembre")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("«Чёрная пятница»: 27 ноября", 32)
f.byline("От редакции Lucerna　Уровень чтения: B1")
f.para("В пятницу, 27 ноября, — «чёрная пятница»: большая распродажа в конце ноября. А в понедельник, 30 ноября, — «Киберпонедельник». В России «чёрную пятницу» проводят с 2013 года, а скидки на маркетплейсах идут весь ноябрь.")
f.para("Когда и где? На Ozon — с 13 ноября по 2 декабря, на Wildberries — с 16 по 30 ноября: это главная распродажа года на площадке. В «М.Видео» акции идут с 12 ноября, на «Яндекс Маркете» — предварительно с 25 по 27 ноября, на Lamoda — с 27 по 30 ноября.")
f.para("А 25 ноября — Всемирный день отказа от покупок: день без покупок, прямо перед «чёрной пятницей». Хороший вопрос: мне это правда нужно — или просто скидка?")
f.para("Умный покупатель не спешит: сначала список, потом цены, потом промокод. Проверьте старую цену: «скидка 90%» не всегда значит, что товар дешёвый. И помните: промокоды на электронику действуют обычно всего 4–7 дней. Если товар не подошёл, его можно вернуть.")
f.gloss("прямо перед juste avant · правда нужно en a-t-on vraiment besoin · старая цена l'ancien prix.")
f.head("А ЧТО ПОДАРИТЬ МАМЕ?", 25)
f.para("29 ноября — День матери, через два дня после «чёрной пятницы». Хороший план: купить подарок 27 ноября — и подарить 29 ноября. Цветы, открытка — или то, что мама давно хотела. Если подарок заказать в интернете, он придёт посылкой. Посылку нужно отследить, получить и проверить.")
f.para("А вы уже составили список? Напишите нам: что вы купите на «чёрную пятницу» — и что подарите маме?")
f.gloss("через два дня dans deux jours · давно хотела désiré depuis longtemps.")
f.end_report()

ix = COLX[3]
image(p, "market.jpg", ix, 200, CW, 280)
cy5 = caption(p, ix, 480, CW, "На рынке: свежие овощи и фрукты. Покупки — тоже выбор: сравнить цены и не спешить.",
              "Фото: Престон Керес (USDA) — общественное достояние (Wikimedia Commons)")
facts = ["«Чёрная пятница» — 27 ноября.",
         "Ozon: 13 ноября – 2 декабря.",
         "Wildberries: 16–30 ноября.",
         "«М.Видео»: с 12 ноября.",
         "«Яндекс Маркет»: 25–27 ноября.",
         "«Киберпонедельник» — 30 ноября."]
sy5 = cy5 + 24
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "ЧЁРНАЯ ПЯТНИЦА: ДАТЫ", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 ends", sy5 + sh5)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCICES DE LA PAGE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux peuvent être mélangés ; cherchez par numéro d'exercice", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lire la page 5 et choisir la bonne réponse.")
e.ex("A2", "Choix", "B", "Le Black Friday du calendrier, c'est le vendredi 27 novembre",
     "Календарная дата «чёрной пятницы» в 2026 году — это... A. 16 ноября · B. 27 ноября · C. 30 ноября", size=20, gap=8)
e.ex("A2", "Choix", "A", "Journée sans achat le 25 novembre",
     "День отказа от покупок — это... A. 25 ноября · B. 27 ноября · C. 30 ноября", size=20, gap=8)
e.ex("B1", "Choix", "C", "Black Friday chez Wildberries : 16–30 novembre",
     "«Чёрная пятница» на Wildberries идёт... A. 13 ноября – 2 декабря · B. 25–27 ноября · C. 16–30 ноября", size=20, gap=8)
e.ex("B1", "Choix", "B", "Le Cyber Monday, c'est le 30 novembre",
     "«Киберпонедельник» будет... A. 27 ноября · B. 30 ноября · C. 12 ноября", size=20, gap=8)
e.ex("A2", "Choix", "A", "En Russie, le Black Friday existe depuis 2013",
     "В России «чёрную пятницу» проводят... A. с 2013 года · B. с 2025 года · C. с 2016 года", size=20, gap=8)
e.head("B　СЛОВА ПОКУПОК", 25)
e.bridge("Compléter avec les mots de la page 5.")
e.ex("A2", "Compléter", "распродажа", "распродажа = grande vente",
     "«Чёрная пятница» — большая ___.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter", "вернуть", "вернуть = renvoyer",
     "Если товар не подошёл, его можно ___.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter", "промокод", "промокод = un code promo",
     "Проверьте срок: ___ действует 4–7 дней.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter", "подарок", "подарок = cadeau",
     "Купите ___ маме на День матери.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter", "скидка", "скидка = remise",
     "«___ 90%» не всегда значит, что товар дешёвый.", instr="Compléter", size=20, gap=8)
e.head("C　ПОКУПКИ", 25)
e.match_set("B1", "Appariement",
            ["распродажа", "возврат", "промокод", "скидка"],
            ["код со скидкой",
             "товар возвращают в магазин",
             "цена ниже обычной",
             "большая продажа со скидками"],
            ["d", "b", "a", "c"],
            ["Grande vente d", "retour b", "code promo a", "Remise c"],
            instr="Associer")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Formez des phrases correctes avec les mots.")
e.ex("B1", "Phrases", "Сначала список, потом цены, потом промокод.", "D'abord la liste, puis les prix, puis le code promo",
     "сначала / список, / потом / цены, / потом / промокод → ___", instr="Phrases", size=20, gap=8)
e.ex("A2", "Phrases", "Купите подарок маме 27 ноября.", "verbe + objet + temps",
     "купите / подарок маме / 27 ноября → ___", instr="Phrases", size=20, gap=8)
e.ex("B1", "Phrases", "Промокод действует 4–7 дней.", "Sujet + verbe + temps",
     "промокод / действует / 4–7 дней → ___", instr="Phrases", size=20, gap=8)
e.ex("B1", "Phrases", "Не спешите с покупкой.", "Impératif négatif : не спешите",
     "не спешите / с покупкой → ___", instr="Phrases", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР　EN PROFONDEUR", "Lucerna", "УРОВЕНЬ B2　Неделя 23–29 ноября: как её прожить　La semaine du 23–29 novembre : comment la vivre")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("Неделя 23–29 ноября: как её прожить", 32)
f.byline("От редакции Lucerna　Уровень чтения: B2")
f.para("Неделя с 23 по 29 ноября — обычная: пять рабочих дней, а потом выходные. Никаких праздников посреди недели, никаких коротких дней. Такие недели — самые частые в году, и именно они задают ритм жизни.")
f.para("В ноябре 20 рабочих дней и 10 выходных. Профессиональные праздники — День моржа, День информации — не меняют календарь: они не дают выходных. Поэтому обычная неделя — это честные пять дней работы и учёбы.")
f.para("Как прожить такую неделю хорошо? Планируйте: в понедельник — самое трудное, в среду — середина, а в пятницу — уже почти выходные. Вечером в четверг можно пойти в кино: 26 ноября — «Голодные игры»! А в субботу — выспаться и посмотреть футбол: начинается 16-й тур! А в воскресенье — поздравить маму.")
f.para("Обычная неделя — это ещё и время подарков: «чёрная пятница» 27 ноября, а День матери — 29 ноября. Купите подарок в пятницу — и подарите в воскресенье. И не забудьте: ночью уже мороз до −7 градусов.")
f.gloss("задают ритм donnent le rythme · честные de vrais, honnêtes · середина le milieu.")
f.end_report()

bx = COLX[3]
cal = ["23–27 ноября — пять рабочих дней",
       "24 ноября — День моржа (вторник)",
       "27 ноября — «чёрная пятница»",
       "28–29 ноября — выходные + 16-й тур"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 23–29 НОЯБРЯ", 24, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["За: ритм ровный, ничего не сбивается.",
      "Против: ни одного праздника посреди недели."]
sy6b = sy6 + sh6 + 24
sh6b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in pc) + 32
p.rect(bx, sy6b, CW, sh6b, fill="#f0eee5")
yy6 = sy6b + 16
p.text(bx + 22, yy6 + 26, "ЗА И ПРОТИВ　POUR/CONTRE", 24, "sans", True, OLIVE)
yy6 += 52
for t in pc:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", sy6b + sh6b)

dy = 1300
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　LA SEMAINE JOUR APRÈS JOUR", 26, "sans", True, OLIVE)
days = [("23", "пн"), ("24", "вт"), ("25", "ср"), ("26", "чт"), ("27", "пт"), ("28", "сб"), ("29", "вс")]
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
p.para(MX, dy + 168, "Светлое — рабочие дни (23–27 ноября) · жёлтое — выходные (28–29 ноября) · праздников посреди недели нет.", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "ЧЕМ ЗАЙМУТСЯ НА ЭТОЙ НЕДЕЛЕ?　УЧЕБНЫЕ ДАННЫЕ　DONNÉES D’EXERCICE", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Это учебный опрос редакции для упражнений — не настоящая статистика. Ceci est un sondage d’exercice de la rédaction — pas de vraies statistiques.", 19.5, "sans", False, OLIVE)
chart = [("Покупки и подарки", 34), ("Работа и учёба", 30),
         ("Кино и книги", 16), ("Спорт и прогулки", 20)]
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCICES DE LA PAGE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux peuvent être mélangés ; cherchez par numéro d'exercice", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Répondez à l'aide de la bande-calendrier et du graphique d'exercice.")
e.ex("B2", "Choix", "B", "2 jours de repos dans la semaine (samedi et dimanche)",
     "Сколько выходных дней в неделе 23–29 ноября? A. 0 · B. 2 · C. 5", size=20, gap=8)
e.ex("B2", "Compléter", "5", "5 jours ouvrés dans la semaine",
     "На этой неделе ___ рабочих дней.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Choix", "B", "Données d'exercice : achats et cadeaux en tête",
     "По учебным данным, больше всего людей... A. пойдут в кино · B. займутся покупками и подарками · C. займутся спортом", size=20, gap=8)
e.ex("B2", "Compléter", "30", "Données d'exercice : 30 %",
     "По учебным данным, работой и учёбой займутся ___ % людей.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Compléter", "16", "Données d'exercice : 16 %",
     "По учебным данным, кино и книгами займутся ___ % людей.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Choix", "B", "Les fêtes professionnelles ne donnent pas de jour de repos",
     "Профессиональные праздники... A. дают выходной · B. не меняют календарь · C. переносят выходные", size=20, gap=8)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Compléter avec les mots de la page 6.")
e.ex("B2", "Compléter", "ритм", "ритм = le rythme",
     "Обычные недели задают ___ жизни.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Compléter", "середина", "середина недели = le milieu de la semaine",
     "Среда — ___ недели.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Compléter", "ровный", "ровный ритм = un rythme régulier",
     "Ритм обычной недели — ___.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Compléter", "пять", "Cinq jours de travail d'affilée : пять дней",
     "Обычная неделя — это ___ рабочих дней подряд.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter", "рабочие", "рабочие дни = les jours de travail",
     "Понедельник–пятница — ___ дни.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Compléter", "посреди", "посреди = au milieu",
     "Праздников ___ недели нет.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Compléter", "выспаться", "выспаться = bien dormir, récupérer",
     "В субботу можно ___.", instr="Compléter", size=20, gap=8)
e.ex("B2", "Compléter", "мороз", "мороз = grand froid",
     "Ночью уже ___ до −7 градусов.", instr="Compléter", size=20, gap=8)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Réunissez les deux phrases en une seule.")
e.ex("B2", "Transformer", "Неделя обычная, поэтому ритм ровный.", "поэтому = donc",
     "Неделя обычная. Ритм ровный. → ___ (поэтому)", instr="Transformer", size=20, gap=8)
e.ex("B2", "Transformer", "В четверг можно пойти в кино, а в воскресенье — поздравить маму.", "а marque un contraste",
     "В четверг можно пойти в кино. В воскресенье — поздравить маму. → ___ (а)", instr="Transformer", size=20, gap=8)
e.ex("B1", "Transformer", "Одни покупают подарки, а другие остаются дома.", "а marque un contraste",
     "Одни покупают подарки. Другие остаются дома. → ___ (а)", instr="Transformer", size=20, gap=8)
e.ex("B1", "Transformer", "Люди проверяют цены или покупают подарки.", "или = ou",
     "Люди проверяют цены. Люди покупают подарки. → ___ (или)", instr="Transformer", size=20, gap=8)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
