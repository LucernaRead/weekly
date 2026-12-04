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
f.ex("B1", "Заполните пропуски", "B", "Топ-10 объявят 7 декабря",
     "De top 10 hoor je op maandag ___ december. (A. 5 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "B", "Голосование закроется в 16:00",
     "Stemmen kan tot ___ uur. (A. 12:00 · B. 16:00)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "A", "Гауда при свечах — 11 декабря",
     "Gouda bij Kaarslicht is op vrijdag ___ december. (A. 11 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "A", "Дерево привезли из Норвегии",
     "De boom in Gouda komt uit ___. (A. Noorwegen · B. Zweden)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "B", "ПСВ лидирует с 32 очками",
     "PSV staat bovenaan met ___ punten. (A. 30 · B. 32)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "B", "Голосование в Первой палате — 15 декабря",
     "De Eerste Kamer stemt op dinsdag ___ december. (A. 8 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "B", "Премия 3voor12 досталась Элмеру",
     "De 3voor12 Award ging naar ___. (A. De Staat · B. Elmer)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "B", "7-я серия «Робинзона» — 13 декабря",
     "Expeditie Robinson, aflevering 7, is op zondag ___ december. (A. 6 · B. 13)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Выберите ответ", "B", "Корабль Синтерклааса отходит из Мёйдена около 17:45",
     "De boot met Sinterklaas vertrekt uit Muiden om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "Выберите ответ", "C", "Проводы в Кувордене — около 18:30",
     "In Coevorden is het uitzwaaimoment om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "Выберите ответ", "A", "Декабрьская ярмарка в Дордрехте — 10–13 декабря",
     "De Decembermarkt in Dordrecht is van... A. 10 tot 13 december · B. 11 tot 13 december · C. 17 tot 20 december", size=13.8, gap=0)
f.ex("B1", "Выберите ответ", "B", "Babydoll — на первом месте в Топ-40",
     "Babydoll staat in de Top 40 op... A. nummer 21 · B. nummer 1 · C. nummer 26", size=13.8, gap=0)
f.ex("B1", "Выберите ответ", "B", "Нидерландское дерби закончилось 1:1",
     "Feyenoord – Ajax eindigde in... A. 0–1 · B. 1–1 · C. 5–1", size=13.8, gap=0)
f.ex("A2", "Выберите ответ", "A", "Топ-10 объявят 7 декабря",
     "De top 10 van de Top 2000 hoor je op... A. maandag 7 december · B. zaterdag 12 december · C. maandag 14 december", size=13.8, gap=0)
f.ex("B2", "Выберите ответ", "B", "Первая палата может только принять или отклонить, но не изменить",
     "De Eerste Kamer kan een wetsvoorstel... A. wijzigen · B. alleen aannemen of verwerpen · C. negeren", size=13.8, gap=0)
f.ex("B1", "Выберите ответ", "C", "Финал «Робинзона» — 28 февраля 2027 года",
     "De finale van Expeditie Robinson is op... A. 13 december · B. 25 december · C. 28 februari 2027", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Sanne woont in Utrecht. Op maandag 7 december luistert zij om 17:00 uur naar de top 10 van de Top 2000: haar nummer één is Bohemian Rhapsody. Vrijdag 11 december gaat zij naar Gouda bij Kaarslicht: om 19:50 uur gaan de lichtjes in de boom aan. Zaterdag 12 december gaat zij naar de kerstmarkt in Haarlem. Zondag 13 december is de derde zondag van de advent. Op zondagavond kijkt zij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "Выберите ответ", "B", "Санне живёт в Утрехте",
     "Waar woont Sanne? A. in Gouda · B. in Utrecht · C. in Haarlem", size=13.8, gap=0)
f.ex("A2", "Выберите ответ", "B", "Она слушает топ-10 7 декабря",
     "Wat doet Sanne op maandag 7 december? A. Zij kijkt naar Robinson · B. Zij luistert naar de top 10 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Выберите ответ", "B", "Огни на ёлке зажгутся в 19:50",
     "Wanneer gaan de lichtjes in de boom aan? A. om 17:00 uur · B. om 19:50 uur · C. om 22:00 uur", size=13.8, gap=0)
f.ex("B1", "Выберите ответ", "B", "Она смотрит «Робинзона» в воскресенье вечером",
     "Wanneer kijkt Sanne naar Expeditie Robinson? A. op zaterdagavond · B. op zondagavond · C. op maandagavond", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Составьте предложения", "De top 10 is op 7 december.", "Подлежащее + глагол + время",
     "de top 10 / is / op 7 december → ___", instr="Составьте предложения", size=13.8, gap=0)
f.ex("B1", "Составьте предложения", "Wij gaan zaterdag naar de kerstmarkt.", "Подлежащее + глагол + время + место",
     "wij / gaan / zaterdag / naar de kerstmarkt → ___", instr="Составьте предложения", size=13.8, gap=0)
f.ex("B1", "Составьте предложения", "Ik kijk vrijdag naar Gouda bij Kaarslicht.", "Подлежащее + глагол + время + дополнение",
     "ik / kijk / vrijdag / naar gouda bij kaarslicht → ___", instr="Составьте предложения", size=13.8, gap=0)
f.ex("B1", "Составьте предложения", "Sanne luistert maandag naar de top 10.", "Подлежащее + глагол + время + дополнение",
     "sanne / luistert / maandag / naar de top 10 → ___", instr="Составьте предложения", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Перевод", "Топ-10 ты услышишь в понедельник, 7 декабря, в 17:00.", "Сравни со статьёй на странице 1",
     "De top 10 hoor je op maandag 7 december om 17:00 uur. → ___", instr="Переведите на русский", size=13.8, gap=0)
f.ex("B1", "Перевод", "ПСВ выиграл дома у «Гоу Эхед Иглз» 4:0 и лидирует с 32 очками.", "Исходное предложение, стр. 4",
     "PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten. → ___", instr="Переведите на русский", size=13.8, gap=0)
f.ex("B1", "Перевод", "De ceremonie van Gouda bij Kaarslicht is voor de Waag.", "Обрати внимание на положение ceremonie",
     "Церемония Гауды при свечах пройдёт перед Ваагом. → ___", instr="Переведите на голландский", size=13.8, gap=0)
f.ex("B2", "Перевод", "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.", "aannemen/verwerpen/wijzigen — три глагола",
     "Первая палата может только принять или отклонить налоговый план, но не изменить его. → ___", instr="Переведите на голландский", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Сопоставление",
            ["de top 10", "het kaarslicht", "de stembus", "de stemming"],
            ["het licht van kaarsen in het donker",
             "de bus die stemmen ophaalt in het land",
             "de tien beste liedjes aller tijden",
             "het moment waarop de Kamer ja of nee zegt"],
            ["c", "a", "b", "d"],
            ["top 10=топ-10 c", "kaarslicht=свет свечей a", "stembus=автобус для голосования b", "stemming=голосование d"],
            instr="Подберите слова к значениям")
f.head("G　DIALOOG OP DE KERSTMARKT", 21, OLIVE, 5)
f.ex("B1", "Заполните пропуски", "A", "kraam = прилавок",
     "— Mama, wat is dat? (A. een kraam · B. een boek)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "A", "lichtjes = огоньки",
     "— Een kraam met ___ en cadeaus. (A. lichtjes · B. boeken)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "A", "kaars = свеча",
     "— Mag ik een ___ kopen? (A. kaars · B. schoen)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "A", "Гауда при свечах — в Гауде",
     "— Ja. En daarna gaan we naar Gouda bij ___. (A. Kaarslicht · B. Robinson)", size=13.8, gap=0)
f.ex("B1", "Заполните пропуски", "A", "17:00 = время топ-10",
     "— Maandag luisteren we om ___ uur naar de top 10. (A. 17:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 7 december luister ik om 17:00 uur naar de top 10 van de Top 2000: mijn nummer één is Bohemian Rhapsody. "
          "Op woensdag kijk ik naar PSV – Atlético Madrid. "
          "Op vrijdag ga ik naar Gouda bij Kaarslicht: rond 19:50 uur gaan de lichtjes in de boom aan. "
          "Zaterdag ga ik naar de kerstmarkt in Haarlem. "
          "Zondag is de derde zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 7. "
          "Ik heb gestemd op de Top 2000 — en ik heb een kaartje voor het Top 2000 Café gekocht. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("Сочинение (без единственного ответа); образец — ниже.")
f.ex("B1", "Письмо", "(Открытое задание, образец ниже)", f"Образец текста — в разделе H этой страницы ({NWORDS} слова)",
     "«Mijn week met de Top 2000 en Gouda bij Kaarslicht» Schrijf 80–100 woorden: wat doe jij deze week, stem jij op de Top 2000, en ga jij naar een kerstmarkt?", instr="Письмо", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
# Placed in the final exercise column, below the flow, only if it fits
# above the answers rule at y=1264 (image + caption must end by 1252).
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
p.text(MX, 1302, "ANTWOORDEN　Ответы — по страницам: найдите номер", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "К каждому вопросу — короткое пояснение　✓ — задание с образцом", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
# fix1 2026-12-02 (nl-de precedent, same day): Russian notes run longer
# than the core Chinese notes; at lh=1.16 the keys flow overflowed the
# 2560 bottom (5 entries, last column ended y=2590, need 32). lh 1.16 ->
# 1.05 keeps the 13.5pt face (P8 min font stays 10.125pt).
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 14, "sans", True, OLIVE, lh=1.05, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Письмо":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.05, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
