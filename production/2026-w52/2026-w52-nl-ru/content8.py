# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　Тест и ответы", "De Lucerna", "Страница 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Пропуски: выбор", "B", "«Стеклянный дом» закрывается 24 декабря",
     "Het Glazen Huis sluit op donderdag ___ december. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "A", "Top 2000 стартует 25 декабря в полночь",
     "De Top 2000 begint op vrijdag ___ december om 00:00 uur. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "A", "Самый короткий день — понедельник, 21 декабря",
     "De kortste dag is op maandag ___ december. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "B", "Jolene поднялась с 98-го места на 10-е",
     "«Jolene» steeg van plek 98 naar plek ___. (A. 1 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "B", "PSV лидирует с 38 очками после 16 туров",
     "PSV staat bovenaan met ___ punten. (A. 35 · B. 38)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "B", "Сенат голосовал во вторник, 15 декабря",
     "De Eerste Kamer stemde op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "A", "NK по конькам стартует в воскресенье, 27 декабря",
     "Het NK schaatsen begint op zondag ___ december. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "A", "ЧМ по дартсу заканчивается 3 января",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Выбор ответа", "B", "Полный список — в понедельник, 14 декабря",
     "De hele Top 2000-lijst werd bekend op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "Выбор ответа", "B", "На фестивале света 19 инсталляций",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "Выбор ответа", "B", "Вечерний билет в Efteling — 33 евро",
     "Het avondticket voor de Winter Efteling kost... A. 10 euro · B. 33 euro · C. 56 euro", size=13.8, gap=0)
f.ex("B1", "Выбор ответа", "A", "«Гронинген» обыграл «Фейеноорд» 6:5",
     "FC Groningen won van Feyenoord met... A. 6–5 · B. 5–6 · C. 6–6", size=13.8, gap=0)
f.ex("B1", "Выбор ответа", "B", "Финал ЧМ по дартсу — 3 января",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "Выбор ответа", "B", "№ 2000 — Touch Me",
     "Nummer 2000 van de lijst is... A. «Jolene» · B. «Touch Me» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "Выбор ответа", "B", "Разрешены только фейерверки категории F1",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("B2", "Выбор ответа", "B", "Запрет фейерверков действует с 1 августа",
     "Het vuurwerkverbod geldt sinds... A. 1 juli · B. 1 augustus · C. 1 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 21 december is het de kortste dag: om 16:29 uur gaat de zon onder. Op donderdag 24 december kijkt zij om 23:00 uur naar de Openingsshow van de Top 2000. Op vrijdag 25 december eet zij met haar familie: zij gaan gourmetten. Haar nummer één is Bohemian Rhapsody.", 15, lh=1.3, split=False)
f.ex("A2", "Выбор ответа", "B", "Lisa живёт в Амстердаме",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Arnhem", size=13.8, gap=0)
f.ex("A2", "Выбор ответа", "B", "24 декабря она смотрит шоу открытия",
     "Wat doet Lisa op donderdag 24 december? A. Zij gaat gourmetten · B. Zij kijkt naar de Openingsshow · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Выбор ответа", "C", "25 декабря у неё gourmetten с семьёй",
     "Wanneer gaat Lisa gourmetten? A. op 21 december · B. op 24 december · C. op 25 december", size=13.8, gap=0)
f.ex("B1", "Выбор ответа", "B", "21 декабря закат в 16:29",
     "Hoe laat gaat de zon onder op 21 december? A. om 08:48 uur · B. om 16:29 uur · C. om 21:50 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Построение предложений", "Nederland luistert de kerst door.", "Подл. + глагол + дополнение",
     "nederland / luistert / de kerst door → ___", instr="Построение предложений", size=13.8, gap=0)
f.ex("B1", "Построение предложений", "Wij gaan vrijdag gourmetten.", "Подл. + глагол + время + инфинитив",
     "wij / gaan / vrijdag / gourmetten → ___", instr="Построение предложений", size=13.8, gap=0)
f.ex("B1", "Построение предложений", "Ik kijk zondag naar het schaatsen.", "Подл. + глагол + время + дополнение",
     "ik / kijk / zondag / naar het schaatsen → ___", instr="Построение предложений", size=13.8, gap=0)
f.ex("B1", "Построение предложений", "Lisa luistert vrijdag naar de Top 2000.", "Подл. + глагол + время + дополнение",
     "lisa / luistert / vrijdag / naar de top 2000 → ___", instr="Построение предложений", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Перевод", "Нидерланды проводят Рождество под радио.", "См. статью на с. 1",
     "Nederland luistert de kerst door. → ___", instr="Перевод", size=13.8, gap=0)
f.ex("B1", "Перевод", "PSV лидирует с 38 очками.", "Предложение со с. 4",
     "PSV staat bovenaan met 38 punten. → ___", instr="Перевод", size=13.8, gap=0)
f.ex("B1", "Перевод", "De Top 2000 begint op vrijdag 25 december om middernacht.", "Обратите внимание: om middernacht (в полночь)",
     "Top 2000 начинается в полночь в пятницу, 25 декабря. → ___", instr="Перевод", size=13.8, gap=0)
f.ex("B2", "Перевод", "Sterretjes mogen nog wel, maar vuurpijlen zijn verboden.", "mogen (можно) против verboden (запрещено)",
     "Бенгальские огни ещё разрешены, а ракеты-фейерверки запрещены. → ___", instr="Перевод", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Подберите слова",
            ["gourmetten", "de kerststol", "het Glazen Huis", "sterretjes"],
            ["brood met vruchten en amandelspijs",
             "klein F1-vuurwerk dat vonken geeft",
             "aan tafel je eigen pannetje bakken",
             "de glazen radiostudio van Serious Request"],
            ["c", "a", "d", "b"],
            ["gourmetten = жарка за столом c", "kerststol = рождественский кекс a", "Glazen Huis = «Стеклянный дом» d", "sterretjes = бенгальские огни b"],
            instr="Сопоставьте слова")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "Пропуски: выбор", "B", "«Стеклянный дом» в этом году в Арнеме",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "A", "Ведущие: Barend, Wijnand и Nellie",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Tim en Ruud)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "B", "Serious Request заканчивается 24 декабря",
     "— Wanneer eindigt Serious Request? (A. op 18 december · B. op 24 december)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "B", "Сборы — Нидерландскому фонду помощи при ожогах",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "Пропуски: выбор", "B", "Эфир 24 часа в сутки",
     "— Hoe lang maken de dj's radio per dag? (A. 12 uur per dag · B. 24 uur per dag)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 21 december is de kortste dag: om half vijf is het al donker. "
          "Ik ga met vrienden naar een korte film in de bioscoop. "
          "Donderdagavond kijk ik naar de Openingsshow van de Top 2000 op NPO 1. "
          "Om middernacht hoor ik het eerste liedje: Touch Me van The Doors. "
          "Vrijdag eet ik met mijn familie: wij gaan gourmetten en er is kerststol. "
          "Mijn nummer één is Bohemian Rhapsody, maar Jolene vind ik ook mooi. "
          "Zondag kijk ik naar het schaatsen in Thialf. "
          "Wat een week vol muziek, licht en lekker eten!")
NWORDS = len(MODELO.split())
f.bridge("Письмо (единственного ответа нет); образец ниже.")
f.ex("B1", "Письмо", "(открытое задание, образец ниже)", f"Образец в разделе H этой страницы ({NWORDS} слов)",
     "«Mijn kerstweek met radio en gourmetten» Schrijf 80–100 woorden: wat doe jij deze week, luister jij naar de Top 2000, en wat eet jij met Kerstmis?", instr="Письмо", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

# ================= ANTWOORDEN =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　Ключ с пояснениями — по страницам; просто найдите номер", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Краткое пояснение к каждому ответу　✓ — задание с образцом текста", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Письмо":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
