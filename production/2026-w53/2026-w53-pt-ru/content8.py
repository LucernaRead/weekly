# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS", "A Lucerna", "A grande prova da semana + todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "Дополнить предложение", "A", "Réveillon — в четверг, 31 декабря.",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "Праздник приходится на пятницу, 1 января.",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "São Silvestre — в четверг, 31 декабря, утром.",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "Длинные выходные — три дня: пятница, суббота и воскресенье.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "Приз Mega da Virada оценивается более чем в R$ 1 млрд.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "Festival Virada Salvador длится пять ночей.",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "São Silvestre — 15 километров.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "Тираж Mega — в 11:00 в пятницу, 1 января.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Выбрать ответ", "A", "Copinha начинается в субботу, 2 января.",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "Выбрать ответ", "B", "В Португалии праздник называется passagem de ano.",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "Выбрать ответ", "B", "Если никто не угадает все шесть, приз уходит в quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Выбрать ответ", "A", "Дерби Benfica × Sporting — во вторник, 29 декабря.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Выбрать ответ", "A", "Обратный отсчёт в Сальвадоре ведёт Ivete Sangalo.",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "Выбрать ответ", "A", "Новая минимальная зарплата — R$ 1743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Выбрать ответ", "A", "49 % — вероятность «сильного» Эль-Ниньо.",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Выбрать ответ", "C", "Dirk Stoop — художник, написавший Terreiro do Paço в 1662 году.",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "Выбрать ответ", "B", "Marina живёт в Ресифи.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Выбрать ответ", "B", "Во вторник, 29 декабря, она смотрела лиссабонское дерби по телевизору.",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Выбрать ответ", "A", "В четверг, 31 декабря, вечером она пошла на пляж в белом.",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Выбрать ответ", "A", "В пятницу, 1 января, она смотрела тираж Mega в 11:00.",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Составить предложение", "A Copinha começa no sábado.", "подлежащее + глагол + время",
     "a copinha / começa / no sábado → ___", instr="Составить", size=14.5, gap=0)
f.ex("B1", "Составить предложение", "O feriado é na sexta, 1º.", "подлежащее + глагол + время",
     "o feriado / é / na sexta, 1º → ___", instr="Составить", size=14.5, gap=0)
f.ex("B1", "Составить предложение", "A Mega tem mais de R$ 1 bilhão.", "подлежащее + глагол + мера",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Составить", size=14.5, gap=0)
f.ex("B1", "Составить предложение", "Ivete faz a contagem regressiva.", "подлежащее + глагол + дополнение",
     "ivete / faz / a contagem regressiva → ___", instr="Составить", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Переписать", "A Copinha começou no sábado.", "В прошедшем времени «começa» превращается в «começou».",
     "A Copinha começa no sábado. → No passado: ___", instr="Переписать", size=14.5, gap=0)
f.ex("B1", "Переписать", "«Jumanji» vai estrear na quinta.", "В ближайшем будущем используйте «vai + инфинитив».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Переписать", size=14.5, gap=0)
f.ex("B1", "Переписать", "Ivete fez a contagem regressiva.", "В прошедшем времени «faz» превращается в «fez».",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="Переписать", size=14.5, gap=0)
f.ex("B2", "Переписать", "As aulas voltarão em fevereiro.", "В будущем времени «voltam» превращается в «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Переписать", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Подобрать слово",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada = смена года в полночь (b)", "feriado = выходной по закону (a)", "desejo = то, что загадывают на Новый год (d)", "bolão = коллективная ставка (c)"],
            instr="Подобрать слово")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "Дополнить предложение", "A", "«Feliz Ano Novo» — приветствие смены года.",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "Праздник — в пятницу, 1 января.",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "Тираж Mega — 1 января.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "Простая ставка стоит R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Дополнить предложение", "A", "«Obrigado» = благодарность.",
     "— Feliz Ano Novo! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querida amiga, a minha virada é na praia. "
          "Na quinta, 31, de manhã, vi a São Silvestre na televisão e corri no meu bairro. "
          "À noite, de branco, fui à praia com os amigos e pulei sete ondas. "
          "Fiz um desejo para 2027 e vi os fogos silenciosos no céu. "
          "Na sexta, 1º, descansei em casa e vi o sorteio da Mega com a família. "
          "No sábado, a Copinha começa e eu vou torcer pelos jovens. "
          "Te desejo um Feliz Ano Novo, com saúde, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])
f.bridge(f"Открытое задание: единственно верного ответа нет; образец — {NWORDS} слов.")
f.ex("B1", "Написать", "Texto modelo acima", f"Текст-образец выше ({NWORDS} слов)",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="Написать", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Копакабана в Рио между 1927 и 1933 годами: в четверг, 31 декабря, тот же пляж примет Réveillon.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Все ответы по страницам — найдите номер задания", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "К каждому заданию — короткое пояснение. Знак ✓ отмечает открытое задание.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Страница {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Написать":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.14, gap=0, split=False)  # ru notes longer: 9.75pt SOP floor
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
