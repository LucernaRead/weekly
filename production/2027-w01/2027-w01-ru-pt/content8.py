# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TESTE E RESPOSTAS", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Escolher", "A", "seg., 4 de jan.",
     "Неделя начинается в понедельник, ___ января. (A. 4 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Escolher", "B", "6 de jan.",
     "Сочельник — ___ января. (A. 4 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "7 de jan.",
     "Рождество — в четверг, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Escolher", "B", "4 de jan.",
     "Мультфильм «Грузовички» вышел ___ января. (A. 7 · B. 4)", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "9 de jan.",
     "Закрытие праздника в Вологде — ___ января. (A. 9 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Escolher", "B", "10 de jan.",
     "Каникулы закончатся в воскресенье, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "11 de jan.",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Escolher", "B", "14 de jan.",
     "Старый Новый год — ___ января. (A. 7 · B. 14)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Escolher", "A", "onze",
     "Сколько дней длятся каникулы? A. Одиннадцать · B. Десять · C. Четыре", size=13.8, gap=0)
f.ex("B1", "Escolher", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "28 935 rublos",
     "Какой МРОТ с 1 января 2027 года? A. 28 935 рублей · B. 27 093 рубля · C. 20 227 рублей", size=13.8, gap=0)
f.ex("B1", "Escolher", "B", "сочельник = véspera de Natal",
     "Как называется вечер перед Рождеством? A. Святки · B. Сочельник · C. Колядки", size=13.8, gap=0)
f.ex("B1", "Escolher", "B", "15 dias",
     "Сколько рабочих дней в январе? A. 31 день · B. 15 дней · C. 11 дней", size=13.8, gap=0)
f.ex("B1", "Escolher", "C", "às 19:00",
     "Концерт в Вологде 9 января — в ___. A. 12:00 · B. 21:00 · C. 19:00", size=13.8, gap=0)
f.ex("B1", "Escolher", "B", "em Vologda",
     "Где закроют новогоднюю столицу? A. В Москве · B. В Вологде · C. В Ярославле", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "коньки = patins para alugar",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Полночь", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. В среду, 6 января, в сочельник, Маша дома с семьёй: они ждут первую звезду и едят сочиво. В четверг, 7 января, Рождество: Маша идёт в гости. В субботу, 9 января, она смотрит хоккей, а в воскресенье, 10 января, катается на коньках. В понедельник — снова учёба.", 15, lh=1.3, split=False)
f.ex("A2", "Escolher", "B", "Macha é estudante",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Escolher", "B", "come sotchivo",
     "Что Маша ест в сочельник? A. Оливье · B. Сочиво · C. Вареники", size=13.8, gap=0)
f.ex("A2", "Escolher", "A", "vai de visita",
     "Что Маша делает 7 января? A. Идёт в гости · B. Учится · C. Работает", size=13.8, gap=0)
f.ex("B1", "Escolher", "C", "anda de patins",
     "Что Маша делает 10 января? A. Смотрит хоккей · B. Готовит сочиво · C. Катается на коньках", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Formar frases", "В сочельник мы ждём звезду.", "sujeito+verbo+complemento",
     "в сочельник / мы / ждём звезду → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("A2", "Formar frases", "7 января Маша идёт в гости.", "sujeito + verbo + lugar",
     "7 января / Маша / идёт в гости → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Я обещаю читать каждый день.", "sujeito + verbo + verbo",
     "я / обещаю / читать каждый день → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Сначала соберите свой рюкзак.", "o imperativo",
     "сначала / соберите / свой рюкзак → ___", instr="Formar frases", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Parafrasear", "Сочельник — вечер перед Рождеством.", "«перед Рождеством» = antes do Natal",
     "6 января — сочельник. → Сочельник — вечер ___ Рождеством. (перед)", instr="Parafrasear", size=13.8, gap=0)
f.ex("B1", "Parafrasear", "В январе только пятнадцать рабочих дней.", "«только» = só",
     "Рабочих дней в январе — пятнадцать. → В январе ___ пятнадцать рабочих дней. (только)", instr="Parafrasear", size=13.8, gap=0)
f.ex("B2", "Parafrasear", "Рождество — не 25 декабря, а 7 января.", "«не..., а...» = não ..., mas ... (contraste)",
     "Рождество в России 7 января. → Рождество — ___ 25 декабря, а 7 января. (не)", instr="Parafrasear", size=13.8, gap=0)
f.ex("B2", "Parafrasear", "С Рождеством!", "uma saudação de festa",
     "Поздравляю вас! → ___ Рождеством! (С)", instr="Parafrasear", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Ligar",
            ["сочельник = véspera de Natal", "Святки", "ярмарка", "каникулы"],
            ["дни после Рождества",
             "вечер перед Рождеством",
             "дни без работы и уроков",
             "праздничный рынок"],
            ["b", "a", "d", "c"],
            ["сочельник — b", "Святки — a", "ярмарка — d", "каникулы — c"],
            instr="Ligar pares")
f.head("G　ДИАЛОГ В КИНО", 21, OLIVE, 5)
f.ex("B1", "Escolher", "A", "bilhetes para o filme",
     "— Здравствуйте! Я хочу купить ___ на «Чебурашку 3». (A. билеты · B. коньки)", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "até 10 de jan.",
     "— Хорошо. Каникулы продлятся до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "chá quente",
     "— А после кино мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "ir à pista de gelo",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Escolher", "A", "um bom dia",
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
f.bridge(f"Redação (sem uma única resposta); um modelo ({NWORDS} palavras) está abaixo.")
f.ex("B1", "Redação", "(tarefa aberta; modelo abaixo)", f"Modelo na secção H ({NWORDS} palavras)",
     "«Мои каникулы» Напишите 80–100 слов: как вы проведёте последнюю неделю каникул?", instr="Redação", size=13.8, gap=0)
f.para("Modelo: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　RESPOSTAS POR PÁGINA", 25, "sans", True, OLIVE)
p.text(NOTE_RIGHT, 1302, "Uma explicação curta para cada exercício; ✓ — redação", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redação":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "«Morozko»: Ivan Bilibin, 1932. Um conto de inverno.",
                  "Ivan Bilibin — domínio público")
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
