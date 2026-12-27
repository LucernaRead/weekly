# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · МОЛОДЁЖЬ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("МОЛОДЁЖЬ　JUGEND", "Lucerna", "УРОВЕНЬ B1　Поезд Деда Мороза и год Козы")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P5-feature")
f.title("Поезд Деда Мороза, год Козы и кино 1 января", 32)
f.byline("От редакции Lucerna　Уровень чтения: B1")
f.para("Поезд Деда Мороза едет по стране: 8 ноября он выехал из Великого Устюга, а 9 января вернётся домой. За два месяца — 65 городов и больше 24 000 километров. На этой неделе поезд останавливается в Липецке в понедельник, 21 декабря, в Воронеже во вторник, 22 декабря, в Муроме в четверг, 24 декабря, а в субботу, 26 декабря, — сразу в двух городах: Нижнем Новгороде и Дзержинске.")
f.para("В поезде — резиденция Деда Мороза на колёсах: дети пишут письма, смотрят сказку и получают подарки. Детский билет стоит около 3 000 рублей, а билет для взрослого с ребёнком — около 3 500 рублей. Время стоянок на этой неделе: Липецк 21 декабря — с 11:00 до 19:10, Воронеж 22 декабря — с 9:00 до 17:00, Муром 24 декабря — с 10:00 до 16:00, Нижний Новгород 26 декабря — с 9:00 до 15:00, а Дзержинск в тот же день — с 16:15 до 20:40. А 30 декабря поезд приедет в Вологду — новогоднюю столицу этого года.")
f.para("А в социальных сетях уже обсуждают символ 2027 года — Красную Огненную Козу: какую одежду надеть, что поставить на стол и что подарить. Но по календарю год Козы начнётся только 6 февраля 2027 года, а 1 января ещё продолжается год Лошади. Поэтому коза на открытках в декабре — это праздник раньше времени. И помните: коза, овца и баран — три разных слова, об этом — на странице 7.")
f.para("А 1 января в кино — сразу четыре семейных фильма: «Чебурашка 3», «Волшебник Изумрудного города. Великий и Ужасный», «Хоттабыч» и «Умка». Какой фильм выберете вы? А вы играете — или только смотрите кино? Напишите нам два предложения: во что вы играете и что спрашиваете у «Алисы»? Лучшие письма — в VOL.10!")
f.para("Кино на этой неделе — вторая неделя «Зимы в Простоквашино» и «Трёх богатырей»: оба фильма вышли 17 декабря. А «Ёлки 13» идут уже третью неделю: предварительная продажа билетов на них стала рекордом серии — 8,4 миллиона рублей. Для многих семей поход на «Ёлки» — такой же ритуал, как оливье на столе.")
f.para("А что спрашивают у «Алисы» перед Новым годом? Рецепты оливье, идеи подарков и сказки для детей. Напишите нам: какой вопрос вы задали «Алисе» в декабре? И во что вы играете зимой — в настольные игры дома или в хоккей во дворе?")
f.gloss("резиденция — das Zuhause einer wichtigen Figur · на колёсах — im Zug · символ — das Zeichen des Jahres.")
f.head("А ВЫ ЗНАЛИ?", 25)
f.para("Великий Устюг — дом Деда Мороза, а Вологда — столица его области. Поэтому поезд сначала едет по всей стране, а 30 декабря останавливается совсем рядом с домом.")
f.para("А «Ёлки» выходят каждый год уже много лет: для многих семей это новогодний ритуал — как оливье и мандарины. А у вашей семьи есть такой ритуал?")
f.gloss("ритуал — was man jedes Jahr tut · область — eine große Region des Landes.")
f.end_report()

ix = COLX[3]
facts = ["8 ноября — поезд выехал из Устюга.",
         "65 городов за два месяца.",
         "Больше 24 000 километров пути.",
         "21 декабря — Липецк, 22 — Воронеж.",
         "26 декабря — Нижний Новгород и Дзержинск."]
sy5 = 200
sh5 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy5, CW, sh5, fill=BOX)
yy5 = sy5 + 16
p.text(ix + 22, yy5 + 26, "ПОЕЗД: МАРШРУТ　ROUTE", 24, "sans", True, OLIVE)
yy5 += 52
for t in facts:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
queries = ["коза — животное с рогами и бородой.",
           "овца — животное с густой шерстью.",
           "баран — самец овцы.",
           "козёл — самец козы.",
           "год Козы — с 6 февраля 2027 года."]
sy5b = sy5 + sh5 + 24
sh5b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in queries) + 32
p.rect(ix, sy5b, CW, sh5b, fill="#f0eee5")
yy5 = sy5b + 16
p.text(ix + 22, yy5 + 26, "КОЗА, ОВЦА, БАРАН", 24, "sans", True, OLIVE)
yy5 += 52
for t in queries:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
alice = ["Игры: во что вы играете зимой?",
         "«Алиса» знает рецепты и сказки.",
         "Ваши письма — на странице 7."]
sy5c = sy5b + sh5b + 24
sh5c = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in alice) + 32
p.rect(ix, sy5c, CW, sh5c, fill=BOX)
yy5 = sy5c + 16
p.text(ix + 22, yy5 + 26, "ИГРЫ И «АЛИСА»　SPIELE", 24, "sans", True, OLIVE)
yy5 += 52
for t in alice:
    yy5 = p.para(ix + 22, yy5 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 ends", sy5c + sh5c)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　AUFGABEN AUF SEITE 5", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Antworten auf Seite 8 — suchen Sie die Aufgabe nach ihrer Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lesen Sie den Text auf Seite 5 und wählen Sie die richtige Antwort.")
e.ex("A2", "Ankreuzen", "A", "65 Städte",
     "Сколько городов посетит поезд? A. 65 · B. 24 · C. 9", size=23, gap=15)
e.ex("A2", "Ankreuzen", "B", "22. Dezember",
     "Когда поезд в Воронеже? A. 21 декабря · B. 22 декабря · C. 26 декабря", size=23, gap=15)
e.ex("B1", "Ankreuzen", "A", "6. Februar 2027",
     "Когда начнётся год Козы по календарю? A. 6 февраля 2027 года · B. 1 января · C. 31 декабря", size=23, gap=15)
e.ex("B1", "Ankreuzen", "B", "vier Filme",
     "Сколько семейных фильмов выйдет 1 января? A. Один · B. Четыре · C. Тринадцать", size=23, gap=15)
e.ex("A2", "Ankreuzen", "B", "30. Dezember",
     "Когда поезд приедет в Вологду? A. 26 декабря · B. 30 декабря · C. 9 января", size=23, gap=15)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Setzen Sie Wörter von Seite 5 ein.")
e.ex("A2", "Ausfüllen", "резиденция", "резиденция — das Zuhause der Figur",
     "В поезде — ___ Деда Мороза.", instr="Ausfüllen", size=23, gap=15)
e.ex("B1", "Ausfüllen", "ритуал", "ритуал — jedes Jahr",
     "Фильм «Ёлки» для семьи — новогодний ___.", instr="Ausfüllen", size=23, gap=15)
e.ex("B1", "Ausfüllen", "символ", "символ — das Zeichen des Jahres",
     "Коза — ___ 2027 года.", instr="Ausfüllen", size=23, gap=15)
e.ex("B1", "Ausfüllen", "рецепт", "рецепт — wie man etwas zubereitet",
     "«Алиса» знает каждый ___.", instr="Ausfüllen", size=23, gap=15)
e.ex("B1", "Ausfüllen", "овца", "овца — ein Tier mit Wolle",
     "Животное с густой шерстью — ___.", instr="Ausfüllen", size=23, gap=15)
e.head("C　МАРШРУТ ПОЕЗДА", 25)
e.match_set("B1", "Zuordnen",
            ["21 декабря", "22 декабря", "24 декабря", "26 декабря"],
            ["Муром",
             "Липецк",
             "Нижний Новгород и Дзержинск",
             "Воронеж"],
            ["b", "d", "a", "c"],
            ["21. Dezember b", "22. Dezember d", "24. Dezember a", "26. Dezember c"],
            instr="Daten und Städte zuordnen")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Bilden Sie aus den Wörtern richtige Sätze.")
e.ex("B1", "Sätze bilden", "Поезд останавливается в Воронеже.", "Subjekt + Verb + Ort",
     "поезд / останавливается / в Воронеже → ___", instr="Sätze bilden", size=23, gap=15)
e.ex("A2", "Sätze bilden", "Дети пишут письма Деду Морозу.", "Subjekt + Verb + Objekt",
     "дети / пишут письма / Деду Морозу → ___", instr="Sätze bilden", size=23, gap=15)
e.ex("B1", "Sätze bilden", "Год Козы начнётся в феврале.", "Subjekt + Verb + Zeit",
     "год Козы / начнётся / в феврале → ___", instr="Sätze bilden", size=23, gap=15)
e.ex("B1", "Sätze bilden", "«Чебурашка 3» выходит 1 января.", "Subjekt + Verb + Zeit",
     "«Чебурашка 3» / выходит / 1 января → ___", instr="Sätze bilden", size=23, gap=15)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 2020, CW, 470, fill="#f0eee5")
p.text(fbx + 22, 2066, "ПЛАН НА 1 ЯНВАРЯ　1. JANUAR", 23, "sans", True, OLIVE)
yyf = 2112
for _ln in ["Утром — долгий завтрак и мандарины.", "Днём — кино: «Чебурашка 3» с друзьями.", "Вечером — «Песня года» по телевизору.", "А потом — прогулка и горячий чай.", "А какой план у вас? Напишите нам!"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(5)
p.save(f"{OUT}/p5-molodezh.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · БОЛЬШОЙ РАЗБОР (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("БОЛЬШОЙ РАЗБОР　VERTIEFUNG", "Lucerna", "УРОВЕНЬ B2　Оливье: почему цены такие разные")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-main")
f.title("Как считают оливье: низкие цены и средние цены", 32)
f.byline("От редакции Lucerna　Уровень чтения: B2")
f.para("Один салат — два разных чека. По расчёту Ассоциации компаний розничной торговли, оливье на четырёх человек стоит 357 рублей: это на 1,8 процента дешевле, чем год назад. А по средним ценам официальной статистики тот же салат стоит 610 рублей. Кто прав? Оба: просто методики разные.")
f.para("Первая методика берёт самые низкие цены в крупных торговых сетях: колбаса, яйца, картофель, морковь, горошек, огурцы и майонез по акции. Вторая берёт средние цены по всей стране — и в большом городе, и в маленьком посёлке. Поэтому разница — 253 рубля, или больше 40 процентов от второй цены. Сравнивать можно только одинаковые методики.")
f.para("А если заменить колбасу, цена меняется ещё сильнее: с курицей оливье стоит 458 рублей, с говядиной — 683 рубля, с грибами — 499 рублей, а с красной рыбой — 811 рублей. То есть «цена оливье» без рецепта и методики — почти ничего не значит. Хороший вопрос журналисту: по каким ценам вы считали?")
f.para("Та же история — с подарками и поездками. Средний бюджет праздника — 44 600 рублей, а средний бюджет только подарков — 11 000 рублей: вопросы разные. А на каникулах больше трёх четвертей бронирований жилья — внутри страны: 79 процентов у одного сервиса и 76 процентов у другого. Вологда при этом поднялась с 20-го места на 9-е. Цифра без методики — только половина новости.")
f.para("А ещё на этой неделе — самый короткий день года. В понедельник, 21 декабря, зимнее солнцестояние наступает в 23:50 по московскому времени. В Москве световой день — около семи часов, в Петербурге — 5 часов 54 минуты, а в Мурманске — полярная ночь. К 31 декабря московский день станет длиннее примерно на семь с половиной минут: медленно, но весна уже ближе.")
f.gloss("методика — die Art zu rechnen · розничная торговля — Geschäfte für normale Käufer · бронирование — eine Buchung im Voraus.")
f.end_report()

bx = COLX[3]
cal = ["21 декабря — самый короткий день",
       "22 декабря — главная ёлка готова",
       "25 декабря — Кремлёвская ёлка",
       "26–27 декабря — выходные и «ОгниВО»"]
sy6 = 200
sh6 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(bx, sy6, CW, sh6, fill=BOX)
yy6 = sy6 + 16
p.text(bx + 22, yy6 + 26, "НЕДЕЛЯ 21.12–27.12　DIE WOCHE", 21, "sans", True, OLIVE)
yy6 += 52
for t in cal:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
pc = ["За: низкие цены показывают, как сэкономить.",
      "Против: средние цены честнее для всей страны."]
sy6b = sy6 + sh6 + 24
sh6b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in pc) + 32
p.rect(bx, sy6b, CW, sh6b, fill="#f0eee5")
yy6 = sy6b + 16
p.text(bx + 22, yy6 + 26, "ЗА И ПРОТИВ　Dafür & dagegen", 23, "sans", True, OLIVE)
yy6 += 52
for t in pc:
    yy6 = p.para(bx + 22, yy6 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", sy6b + sh6b)

dy = 1300
p.text(MX, dy + 26, "НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　DIE WOCHE TAG FÜR TAG", 26, "sans", True, OLIVE)
days = [("21", "пн"), ("22", "вт"), ("23", "ср"), ("24", "чт"), ("25", "пт"), ("26", "сб"), ("27", "вс")]
cellw = (RIGHT - MX) // 7
for i, (dn, wd) in enumerate(days):
    cx = MX + i * cellw
    if i >= 5:
        fillc = "#efe3bd"
    else:
        fillc = BOX
    p.rect(cx + 2, dy + 44, cellw - 4, 96, fill=fillc, stroke=LINE, sw=1.2)
    p.text(cx + cellw / 2, dy + 92, dn, 30, "serif", True, INK, anchor="middle")
    p.text(cx + cellw / 2, dy + 124, wd, 19, "sans", False, GREY, anchor="middle")
p.para(MX, dy + 168, "Светлое — рабочие дни (21–25 декабря) · жёлтое — выходные (26–27 декабря). Hell: Arbeitstage (21.–25. Dez.) · Gelb: Wochenende (26.–27. Dez.).", 20, "serif", False, GREY, RIGHT - MX, 1.35)

chy = dy + 226
p.text(MX, chy + 26, "ОЛИВЬЕ НА ЧЕТВЕРЫХ: ЦЕНА ПО РЕЦЕПТУ, РУБЛИ　OLIVIER FÜR VIER: PREISE IN RUBEL", 26, "sans", True, OLIVE)
p.text(MX, chy + 56, "Средние цены официальной статистики; первая строка — низкие цены крупных сетей. Amtliche Durchschnittspreise; Zeile 1: niedrige Kettenpreise.", 19.5, "sans", False, OLIVE)
chart = [("Классика, низкие цены сетей", 357), ("С курицей, средние цены", 458),
         ("Классика, средние цены", 610), ("С красной рыбой, средние цены", 811)]
yy = chy + 84
for lab, val in chart:
    w_px = round(val * 600 / 850)
    p.text(MX, yy + 24, lab, 21.5, "serif", False, INK)
    p.rect(MX + 620, yy + 2, w_px, 30, fill=OLIVE)
    p.text(MX + 620 + w_px + 14, yy + 24, f"{val}", 21.5, "sans", True, OLIVE)
    yy += 46
print("P6 chart ends", yy)

ey = yy + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　AUFGABEN AUF SEITE 6", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Antworten auf Seite 8 — suchen Sie die Aufgabe nach ihrer Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　КАЛЕНДАРЬ И ДИАГРАММА", 25)
e.bridge("Schauen Sie auf den Kalender und das Diagramm und antworten Sie.")
e.ex("B2", "Ankreuzen", "B", "2 freie Tage",
     "Сколько выходных дней в неделе 21–27 декабря? A. 0 · B. 2 · C. 5", size=20, gap=11)
e.ex("B2", "Ausfüllen", "5", "5 Arbeitstage",
     "На этой неделе ___ рабочих дней.", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ankreuzen", "B", "mit rotem Fisch",
     "Какой оливье дороже всех на диаграмме? A. С курицей · B. С красной рыбой · C. Классика по низким ценам", size=20, gap=11)
e.ex("B2", "Ausfüllen", "357", "357 Rubel",
     "По низким ценам сетей оливье стоит ___ рублей.", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "610", "610 Rubel",
     "По средним ценам классический оливье стоит ___ рублей.", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ankreuzen", "B", "253 Rubel",
     "Какая разница между 610 и 357? A. 153 рубля · B. 253 рубля · C. 353 рубля", size=20, gap=11)
e.head("B　ПО ТЕКСТУ", 25)
e.bridge("Setzen Sie Wörter von Seite 6 ein.")
e.ex("B2", "Ausfüllen", "методики", "методика — die Art zu rechnen",
     "Цифры разные, потому что ___ разные. (методика)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "средние", "Durchschnittspreise",
     "Вторая методика берёт ___ цены по стране. (средний)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "дешевле", "дёшево → дешевле",
     "Оливье стало на 1,8 процента ___ . (дёшево)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "бронирований", "бронирование — eine Buchung im Voraus",
     "Больше трёх четвертей ___ — внутри страны. (бронирование)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "дороже", "дорого → дороже",
     "С красной рыбой салат ___ всех. (дорого)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "рецепта", "рецепт — wie man kocht",
     "Цена без ___ ничего не значит. (рецепт)", instr="Ausfüllen", size=20, gap=11)
e.ex("B1", "Ausfüllen", "рабочие", "Arbeitstage",
     "21–25 декабря — ___ дни. (рабочий)", instr="Ausfüllen", size=20, gap=11)
e.ex("B2", "Ausfüllen", "девятое", "von Platz 20 auf Platz 9",
     "Вологда поднялась с 20-го места на ___ . (девять)", instr="Ausfüllen", size=20, gap=11)
e.head("C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Verbinden Sie zwei Sätze zu einem.")
e.ex("B2", "Umschreiben", "Методики разные, поэтому цифры разные.", "поэтому — also, daher",
     "Методики разные. Цифры разные. → ___ (поэтому)", instr="Umschreiben", size=20, gap=11)
e.ex("B2", "Umschreiben", "Один считает по низким ценам, а другой — по средним.", "«а» — markiert einen Gegensatz",
     "Один считает по низким ценам. Другой считает по средним ценам. → ___ (а)", instr="Umschreiben", size=20, gap=11)
e.ex("B1", "Umschreiben", "Одни едут в Вологду, а другие остаются дома.", "«а» — markiert einen Gegensatz",
     "Одни едут в Вологду. Другие остаются дома. → ___ (а)", instr="Umschreiben", size=20, gap=11)
e.ex("B1", "Umschreiben", "Люди покупают ёлку или ставят искусственную.", "«или» — oder",
     "Люди покупают ёлку. Люди ставят искусственную ёлку. → ___ (или)", instr="Umschreiben", size=20, gap=11)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-razbor.svg")
print("P6 saved, exercises so far:", len(REG))
