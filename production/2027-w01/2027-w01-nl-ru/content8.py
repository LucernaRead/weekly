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
f.ex("B1", "Выбор в пропуске", "A", "Школа с пн., 4 янв.",
     "De school begint weer op maandag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "B", "Богоявление: ср., 6 янв.",
     "Driekoningen is op woensdag ___ januari. (A. 4 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "A", "ЧЕ с пт., 8 янв.",
     "Het EK schaatsen begint op vrijdag ___ januari. (A. 8 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "B", "Eredivisie с 8 янв.",
     "De Eredivisie start weer op vrijdag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "B", "Крот, 2-я серия: сб., 9 янв.",
     "Aflevering 2 van «Wie is de Mol?» is op zaterdag ___ januari. (A. 2 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "A", "Feyenoord–PSV вс., 10 янв.",
     "Feyenoord–PSV is op zondag ___ januari. (A. 10 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "B", "Фестиваль света до 17 янв.",
     "Het lichtfestival in Amsterdam loopt tot en met ___ januari. (A. 10 · B. 17)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "A", "Минимум с 1 янв.: 15,29 евро",
     "Het nieuwe minimumloon geldt vanaf ___ januari. (A. 1 · B. 4)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Выбор", "B", "Намерение: маленькое и конкретное",
     "Een voornemen werkt het best als het... A. groot is · B. klein en concreet is · C. geheim is", size=13.8, gap=0)
f.ex("A2", "Выбор", "A", "Ёлку выносят на Богоявление",
     "De kerstboom gaat de deur uit op... A. Driekoningen · B. Nieuwjaarsdag · C. 31 januari", size=13.8, gap=0)
f.ex("A2", "Выбор", "C", "Боб: король на день",
     "Wie de boon vindt, is... A. de Mol · B. kampioen · C. koning voor een dag", size=13.8, gap=0)
f.ex("B1", "Выбор", "B", "ЧЕ в Thialf",
     "Het EK schaatsen is in... A. Gemert · B. Thialf in Heerenveen · C. Amsterdam", size=13.8, gap=0)
f.ex("B1", "Выбор", "B", "Старт: Twente–Fortuna",
     "De Eredivisie start weer met... A. Feyenoord–PSV · B. FC Twente–Fortuna Sittard · C. AZ–Heerenveen", size=13.8, gap=0)
f.ex("B1", "Выбор", "A", "Wie is de Mol? в Англии",
     "«Wie is de Mol?» speelt dit seizoen in... A. Engeland · B. Nederland · C. België", size=13.8, gap=0)
f.ex("B2", "Выбор", "B", "Минимум для взрослых: 15,29 евро",
     "Het minimumuurloon vanaf 21 jaar is... A. 14,99 euro · B. 15,29 euro · C. 11,47 euro", size=13.8, gap=0)
f.ex("B2", "Выбор", "C", "Франшиза: 400 евро",
     "Het eigen risico in de zorg is... A. 140 euro · B. 385 euro · C. 400 euro", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Utrecht. Op maandag 4 januari begint haar school weer. Haar voornemen voor januari: elke dag tien minuten lopen. Woensdag 6 januari haalt zij met haar familie de kerstboom uit huis. Zaterdagavond kijkt zij naar «Wie is de Mol?» en schrijft zij haar verdenking op. Zondag kijkt zij naar het schaatsen in Thialf.", 15, lh=1.3, split=False)
f.ex("A2", "Выбор", "B", "Lisa живёт в Утрехте",
     "Waar woont Lisa? A. in Heerenveen · B. in Utrecht · C. in Amsterdam", size=13.8, gap=0)
f.ex("A2", "Выбор", "B", "Её намерение: каждый день десять минут ходьбы",
     "Wat is Lisa's voornemen? A. geen tv kijken · B. elke dag tien minuten lopen · C. vroeg schaatsen", size=13.8, gap=0)
f.ex("A2", "Выбор", "C", "Субботний вечер: Wie is de Mol?",
     "Wanneer kijkt Lisa naar «Wie is de Mol?» A. op maandag · B. op woensdag · C. op zaterdagavond", size=13.8, gap=0)
f.ex("B1", "Выбор", "B", "Среда: ёлку выносят",
     "Wanneer haalt Lisa de kerstboom uit huis? A. op 4 januari · B. op 6 januari · C. op 10 januari", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Составь предложение", "Maandag begint de school weer.", "Время сначала, глагол на 2-м месте",
     "maandag / begint / de school / weer → ___", instr="Составь предложение", size=13.8, gap=0)
f.ex("B1", "Составь предложение", "Ik ga elke dag tien minuten lopen.", "gaan + инфинитив в конце",
     "ik / ga / elke dag tien minuten / lopen → ___", instr="Составь предложение", size=13.8, gap=0)
f.ex("B1", "Составь предложение", "Ik kijk zaterdag naar Wie is de Mol?", "Подлежащее + глагол + время + дополнение",
     "ik / kijk / zaterdag / naar wie is de mol → ___", instr="Составь предложение", size=13.8, gap=0)
f.ex("B1", "Составь предложение", "Woensdag gaat de kerstboom de deur uit.", "Время сначала, глагол на 2-м месте",
     "woensdag / gaat / de kerstboom / de deur uit → ___", instr="Составь предложение", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Переведи", "В понедельник, 4 января, школа начинается снова.", "Сравни со стр. 1",
     "Maandag 4 januari begint de school weer. → ___", instr="Переведи", size=13.8, gap=0)
f.ex("B1", "Переведи", "Начать с малого действеннее, чем обещать много.", "Предложение со стр. 1",
     "Klein beginnen werkt beter dan groot beloven. → ___", instr="Переведи", size=13.8, gap=0)
f.ex("B1", "Переведи", "Het EK schaatsen begint op vrijdag 8 januari in Thialf.", "Обрати внимание: op vrijdag 8 januari",
     "Чемпионат Европы по конькам начинается в пятницу, 8 января, в Thialf. → ___", instr="Переведи", size=13.8, gap=0)
f.ex("B2", "Переведи", "Het minimumuurloon is vanaf 1 januari 15,29 euro bruto.", "Обрати внимание: vanaf 1 januari",
     "Минимальная почасовая оплата с 1 января — 15,29 евро брутто. → ___", instr="Переведи", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Сопоставь",
            ["het voornemen", "de wekker", "de boon", "de winterstop"],
            ["hij maakt je vroeg wakker op maandag",
             "pauze van het voetbal in de winter",
             "een plan dat je maakt voor jezelf",
             "wie hem vindt, is koning voor een dag"],
            ["c", "a", "d", "b"],
            ["voornemen=намерение c", "wekker=будильник a", "boon=боб d", "winterstop=зимняя пауза b"],
            instr="Сопоставь слово и значение")
f.head("G　DIALOOG OP SCHOOL", 21, OLIVE, 5)
f.ex("B1", "Выбор в пропуске", "B", "Школа снова с понедельника",
     "— Wanneer begint de school weer? (A. op zondag · B. op maandag 4 januari)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "A", "Намерение: каждый день десять минут ходьбы",
     "— Wat is jouw voornemen? (A. Elke dag tien minuten lopen · B. Nooit meer slapen)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "B", "Субботний вечер: Wie is de Mol?",
     "— Wat doe jij zaterdagavond? (A. Ik schaats in Thialf · B. Ik kijk naar Wie is de Mol?)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "A", "Ёлку выносят в среду",
     "— Wanneer gaat de kerstboom eruit? (A. Op woensdag 6 januari · B. Op 31 januari)", size=13.8, gap=0)
f.ex("B1", "Выбор в пропуске", "B", "Воскресенье: финалы по конькам",
     "— En zondag? (A. Dan begint de school · B. Dan kijk ik naar de schaatsfinales)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 4 januari begint mijn school weer. "
          "Mijn voornemen voor januari is klein: ik loop elke dag tien minuten. "
          "Ook drink ik in januari geen alcohol. "
          "Woensdag haal ik met mijn familie de kerstboom uit huis. "
          "Vrijdagavond kijk ik naar het schaatsen in Thialf. "
          "Zaterdag kijk ik naar Wie is de Mol? en schrijf ik mijn verdenking op. "
          "Zondag speelt Feyenoord tegen PSV. "
          "Januari is koud en donker, maar met een klein voornemen en veel sport wordt het een goede maand.")
NWORDS = len(MODELO.split())
f.bridge("Письменное задание (не одно решение); образец ниже.")
f.ex("B1", "Письмо", "(открытое задание, образец ниже)", f"Образец в разделе H ({NWORDS} слов)",
     "«Mijn januari» Schrijf 80–100 woorden: wat is jouw voornemen voor januari, kijk jij naar het schaatsen of het voetbal, en wie is volgens jou de Mol?", instr="Письмо", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　Ответы — по страницам, ищи номер", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Каждый ответ с кратким русским пояснением　✓ = образец", 19.5, "sans", False, GREY, anchor="end")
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
