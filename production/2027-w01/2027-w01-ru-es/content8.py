# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　PRUEBA Y RESPUESTAS", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Opción múltiple", "A", "lunes 4 de enero",
     "Неделя начинается в понедельник, ___ января. (A. 4 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "6 de enero",
     "Сочельник — ___ января. (A. 4 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "7 de enero",
     "Рождество — в четверг, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "4 de enero",
     "Мультфильм «Грузовички» вышел ___ января. (A. 7 · B. 4)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "9 de enero",
     "Закрытие праздника в Вологде — ___ января. (A. 9 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "10 de enero",
     "Каникулы закончатся в воскресенье, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "11 de enero",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "14 de enero",
     "Старый Новый год — ___ января. (A. 7 · B. 14)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Opción múltiple", "A", "once",
     "Сколько дней длятся каникулы? A. Одиннадцать · B. Десять · C. Четыре", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "Vólogda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "28.935 rublos",
     "Какой МРОТ с 1 января 2027 года? A. 28 935 рублей · B. 27 093 рубля · C. 20 227 рублей", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "сочельник = la víspera de Navidad",
     "Как называется вечер перед Рождеством? A. Святки · B. Сочельник · C. Колядки", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "15 días",
     "Сколько рабочих дней в январе? A. 31 день · B. 15 дней · C. 11 дней", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "C", "a las 19:00",
     "Концерт в Вологде 9 января — в ___. A. 12:00 · B. 21:00 · C. 19:00", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "B", "en Vólogda",
     "Где закроют новогоднюю столицу? A. В Москве · B. В Вологде · C. В Ярославле", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "коньки = patines, de alquiler",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Полночь", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. В среду, 6 января, в сочельник, Маша дома с семьёй: они ждут первую звезду и едят сочиво. В четверг, 7 января, Рождество: Маша идёт в гости. В субботу, 9 января, она смотрит хоккей, а в воскресенье, 10 января, катается на коньках. В понедельник — снова учёба.", 15, lh=1.3, split=False)
f.ex("A2", "Opción múltiple", "B", "Masha es estudiante",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Opción múltiple", "B", "come sochivo",
     "Что Маша ест в сочельник? A. Оливье · B. Сочиво · C. Вареники", size=13.8, gap=0)
f.ex("A2", "Opción múltiple", "A", "va de visita",
     "Что Маша делает 7 января? A. Идёт в гости · B. Учится · C. Работает", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "C", "patina sobre hielo",
     "Что Маша делает 10 января? A. Смотрит хоккей · B. Готовит сочиво · C. Катается на коньках", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Frases", "В сочельник мы ждём звезду.", "sujeto + verbo + complemento",
     "в сочельник / мы / ждём звезду → ___", instr="Frases", size=13.8, gap=0)
f.ex("A2", "Frases", "7 января Маша идёт в гости.", "sujeto + verbo + lugar",
     "7 января / Маша / идёт в гости → ___", instr="Frases", size=13.8, gap=0)
f.ex("B1", "Frases", "Я обещаю читать каждый день.", "sujeto + verbo + verbo",
     "я / обещаю / читать каждый день → ___", instr="Frases", size=13.8, gap=0)
f.ex("B1", "Frases", "Сначала соберите свой рюкзак.", "el imperativo",
     "сначала / соберите / свой рюкзак → ___", instr="Frases", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Parafrasear", "Сочельник — вечер перед Рождеством.", "«перед Рождеством» = antes de Navidad",
     "6 января — сочельник. → Сочельник — вечер ___ Рождеством. (перед)", instr="Parafrasear", size=13.8, gap=0)
f.ex("B1", "Parafrasear", "В январе только пятнадцать рабочих дней.", "«только» = solo, poco",
     "Рабочих дней в январе — пятнадцать. → В январе ___ пятнадцать рабочих дней. (только)", instr="Parafrasear", size=13.8, gap=0)
f.ex("B2", "Parafrasear", "Рождество — не 25 декабря, а 7 января.", "«не..., а...» = no..., sino...",
     "Рождество в России 7 января. → Рождество — ___ 25 декабря, а 7 января. (не)", instr="Parafrasear", size=13.8, gap=0)
f.ex("B2", "Parafrasear", "С Рождеством!", "una felicitación de fiesta",
     "Поздравляю вас! → ___ Рождеством! (С)", instr="Parafrasear", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Emparejamiento",
            ["сочельник", "Святки", "ярмарка", "каникулы"],
            ["дни после Рождества",
             "вечер перед Рождеством",
             "дни без работы и уроков",
             "праздничный рынок"],
            ["b", "a", "d", "c"],
            ["сочельник b", "Святки a", "ярмарка d", "каникулы c"],
            instr="Emparejamiento")
f.head("G　ДИАЛОГ В КИНО", 21, OLIVE, 5)
f.ex("B1", "Opción múltiple", "A", "entradas para la película",
     "— Здравствуйте! Я хочу купить ___ на «Чебурашку 3». (A. билеты · B. коньки)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "hasta el 10 de enero",
     "— Хорошо. Каникулы продлятся до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "té caliente",
     "— А после кино мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "ir a la pista de hielo",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Opción múltiple", "A", "que tengas un buen día",
     "— Спасибо! Хорошего ___! (A. дня · B. покупок)", size=13.8, gap=0)
f.head("H　НАПИШИТЕ САМИ", 21, OLIVE, 5)
MODELO = ("Мои каникулы заканчиваются, но неделя ещё тихая и хорошая. "
          "В среду, 6 января, в сочельник, я дома с семьёй: мы ждём первую звезду и едим сочиво. "
          "7 января — Рождество: мы пойдём в гости и будем петь колядки. "
          "В пятницу я посмотрю хоккей, а в субботу поеду на каток с друзьями. "
          "В воскресенье, 10 января, я соберу рюкзак и приготовлюсь к учёбе. "
          "11 января — снова в университет. А 14 января — Старый Новый год и вареники с сюрпризом! "
          "С Рождеством!")
NWORDS = len(MODELO.split())
f.bridge(f"Redacción (sin una única respuesta); modelo ({NWORDS} palabras) abajo.")
f.ex("B1", "Redacción", "(tarea abierta; modelo abajo)", f"Modelo en la sección H ({NWORDS} palabras)",
     "«Мои каникулы» Напишите 80–100 слов: как вы проведёте последнюю неделю каникул?", instr="Redacción", size=13.8, gap=0)
f.para("Modelo: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — по страницам: найдите номер задания　RESPUESTAS: BUSCA TU EJERCICIO", 25, "sans", True, OLIVE)
p.text(NOTE_RIGHT, 1302, "Una nota breve para cada ejercicio; ✓ — redacción", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redacción":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "Morozko: ilustración de Iván Bilibin, 1932. Un cuento de invierno para la Navidad.",
                  "Ilustración: Iván Bilibin — dominio público (Wikimedia Commons)")
    print("P8 morozko ends", cy8)
else:
    print("P8 morozko SKIPPED: no room (col", af.ci, "y", af.y, ")")
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model words:", NWORDS)
