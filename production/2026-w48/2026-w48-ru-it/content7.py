# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · ЯЗЫК (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ЯЗЫК　LINGUA", "Lucerna", "Фокус на язык　Три уровня, три темы　Tre livelli, tre temi")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　СЛОВА О ЗИМЕ", 24)
a.para("О зиме говорим так: снегопад — снег идёт и идёт; мороз — холод ниже нуля; метель — снег и ветер; сугроб — большая куча снега. Примеры: «Сейчас снегопад», «Ночью будет мороз».", 21.5)
a.para("Метель опасна: «В метель снег летит в лицо, будьте осторожны!» Тёплая одежда и зимние шины — лучшие друзья ноября.", 21.5)
a.bridge("снегопад nevicata; мороз gelo intenso; метель bufera; сугроб cumulo di neve.")
a.ex("A2", "Completare", "снегопад", "снегопад = nevicata",
     "Сейчас ___: снег идёт и идёт.", instr="Completare", size=20.5, gap=10)
a.ex("A2", "Completare", "мороз", "мороз = gelo intenso",
     "Ночью будет ___ до −7 градусов.", instr="Completare", size=20.5, gap=10)
a.ex("A2", "Scelta multipla", "B", "сугроб = cumulo di neve",
     "«Сугроб» значит... A. снег с дождём · B. большая куча снега · C. мороз ночью", size=20.5, gap=10)
a.ex("A2", "Completare", "метель", "метель = bufera",
     "Снег и ветер — это ___.", instr="Completare", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　СЛОВА ПОДАРКОВ", 24)
b.para("Слова о подарках: подарок — то, что дарят; открытка — карточка с поздравлением; незабудка — синий цветок, символ Дня матери. Пример: «Купите подарок маме 27 ноября».", 21.5)
b.para("Открытку лучше сделать своими руками: «Маме можно подарить открытку своими руками». Не спешите с покупкой: сначала список, потом цены, потом промокод.", 21.5)
b.bridge("подарок regalo; открытка biglietto d'auguri; незабудка non-ti-scordar-di-me.")
b.ex("B1", "Completare", "подарок", "подарок = regalo",
     "Купите ___ маме на День матери.", instr="Completare", size=20.5, gap=10)
b.ex("B1", "Completare", "открытка", "открытка = biglietto d'auguri",
     "Маме можно подарить ___ своими руками.", instr="Completare", size=20.5, gap=10)
b.ex("B1", "Scelta multipla", "A", "незабудка = non-ti-scordar-di-me",
     "«Незабудка» значит... A. синий цветок — символ Дня матери · B. большая скидка · C. зимний праздник", size=20.5, gap=10)
b.ex("B1", "Completare", "поздравить", "поздравить = fare gli auguri",
     "29 ноября надо ___ маму с Днём матери.", instr="Completare", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　КАК ПОЗДРАВИТЬ", 24)
c.para("Поздравляют так: «Поздравляю с Днём матери!» После «с» — творительный падеж: с Днём студента, с Днём матери. А «спасибо» — с винительным: «Спасибо за заботу!»", 21.5)
c.para("Пожелание — тоже по-русски: «Желаю здоровья и счастья!» Говорить «спасибо за заботу» — признак хорошего уровня!", 21.5)
c.bridge("поздравлять с + strumentale; спасибо за + accusativo; желаю = auguro.")
c.ex("B2", "Completare", "с Днём матери", "с + strumentale: с Днём матери",
     "Поздравляю маму ___.", instr="Completare", size=20.5, gap=10)
c.ex("B2", "Completare", "заботу", "спасибо за + accusativo",
     "Спасибо маме за ___.", instr="Completare", size=20.5, gap=10)
c.ex("B2", "Scelta multipla", "B", "поздравляю с + strumentale",
     "«Поздравляю с Днём матери!» — здесь «с» требует... A. именительный падеж · B. творительный падеж · C. винительный падеж", size=20.5, gap=10)
c.ex("B2", "Completare", "своими руками", "своими руками = con le proprie mani",
     "Открытку лучше сделать ___.", instr="Completare", size=20.5, gap=10)
c.end_report()

# --- Pushkin image in the dead space below the A2/B1/B2 columns ---
ix7 = COLX[0]
iw7 = 2 * CW + GUT
image(p, "pushkin.jpg", ix7, 1200, iw7, 280)
cy7 = caption(p, ix7, 1200 + 280, iw7, "Александр Пушкин: портрет Ореста Кипренского, 1827 год. Пушкин — создатель современного русского литературного языка.",
              "Картина: Орест Кипренский — общественное достояние (Wikimedia Commons)")
print("P7 pushkin ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с День матери!»", "→ После «с» нужен творительный падеж: «с Днём матери!»", "Dopo с si usa lo strumentale: с Днём матери."),
    ("«Подарок для мама»", "→ После «для» — родительный падеж: «для мамы».", "Dopo для si usa il genitivo: для мамы."),
    ("«В ноябре 20 рабочий дней»", "→ После 20 — «рабочих дней»: «20 рабочих дней».", "Dopo 20 si usa il genitivo plurale: 20 рабочих дней."),
    ("«Фильм выходит 26 ноябрь»", "→ Родительный падеж: «26 ноября».", "Le date sono al genitivo: 26 ноября."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ОШИБКИ　ERRORI", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "«незабудка» — нежный синий цветок, символ Дня матери: память, верность и любовь."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("незабудка = non-ti-scordar-di-me, simbolo della Festa della mamma.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "незабудка = non-ti-scordar-di-me, simbolo della Festa della mamma.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "«Здравствуйте! Я учу русский язык и читаю Lucerna. 29 ноября я поздравлю маму с Днём матери!» — М. (пример от редакции)"
disc_ru = "Настоящих писем и лучших сочинений к сроку сдачи не поступило: здесь пример от редакции. Обещание переносится на VOL.6."
disc_cn = "Al momento di andare in stampa non erano arrivate lettere vere né temi migliori: resta un esempio della redazione; la promessa passa a VOL.6."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(disc_ru, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_cn, "sans", False, 20, CW - 44)) * 29 + 60
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "ПИСЬМА ЧИТАТЕЛЕЙ", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, disc_ru, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, disc_cn, 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

fy = 1816
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ　FRASI DELLA SETTIMANA (CITATE ALLA LETTERA)", 27, "sans", True, OLIVE)
quotes = [
    ("«К 70-й минуте россияне проигрывали 0:2»", "Al 70° minuto, la Russia era ancora sotto 0:2.", "Страница 1"),
    ("«Это первая встреча сборных в истории»", "Era il primo incontro tra le due squadre.", "Страница 1"),
    ("«На этой неделе — праздники на каждый день»", "Ogni giorno di questa settimana ha la sua festa.", "Страница 2"),
    ("«Символ праздника — незабудка, нежный синий цветок»", "Il simbolo della festa è il non-ti-scordar-di-me, un delicato fiore azzurro.", "Страница 3"),
    ("«А потом — камбэк за девять минут!»", "E poi — una rimonta in nove minuti!", "Страница 4"),
    ("«Умный покупатель не спешит»", "Un acquirente furbo non ha fretta.", "Страница 5"),
    ("«Такие недели — самые частые в году»", "Settimane come questa sono le più frequenti dell'anno.", "Страница 6"),
    ("«В ноябре 20 рабочих дней и 10 выходных»", "Novembre ha 20 giorni lavorativi e 10 giorni liberi.", "Страница 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 140
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2420
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "СЛЕДУЮЩАЯ НЕДЕЛЯ　PROSSIMO NUMERO (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Итоги матчей с Венесуэлой, 15-го и 16-го туров, 17-й тур (4–6 декабря) и зимняя пауза. Рождественский пост. Ваши письма. До понедельника!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-yazyk.svg")
print("P7 saved, exercises so far:", len(REG))
