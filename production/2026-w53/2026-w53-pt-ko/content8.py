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
f.ex("B1", "문장 완성", "A", "Réveillon은 12월 31일 목요일이에요.",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "공휴일은 1월 1일 금요일이에요.",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "São Silvestre는 31일 목요일 아침에 열려요.",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "긴 연휴는 사흘이에요: 금요일, 토요일, 일요일.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "Mega da Virada 상금은 R$ 10억이 넘을 것으로 추정돼요.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "Festival Virada Salvador는 닷새 밤 이어져요.",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "São Silvestre는 15킬로미터예요.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "Mega 추첨은 1월 1일 금요일 11시에 해요.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "선택", "A", "Copinha는 1월 2일 토요일에 시작해요.",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "선택", "B", "포르투갈에서 축제는 passagem de ano예요.",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "선택", "B", "여섯 개를 다 맞힌 사람이 없으면 상금은 quina로 내려가요.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "선택", "A", "Benfica × Sporting 더비는 12월 29일 화요일에 열려요.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "선택", "A", "사우바도르에서는 Ivete Sangalo가 카운트다운을 해요.",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "선택", "A", "새 최저임금은 R$ 1.743이에요.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "선택", "A", "49%는 «강한» 엘니뇨의 확률이에요.",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "선택", "C", "Dirk Stoop은 1662년 테레이루 두 파수를 그린 화가예요.",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "선택", "B", "Marina는 헤시피에 살아요.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "선택", "B", "29일 화요일에 그녀는 텔레비전으로 리스본 더비를 봤어요.",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "선택", "A", "31일 목요일 밤에 그녀는 흰옷을 입고 해변에 갔어요.",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "선택", "A", "1일 금요일에 그녀는 11시에 Mega 추첨을 봤어요.",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "A Copinha começa no sábado.", "주어 + 동사 + 시간",
     "a copinha / começa / no sábado → ___", instr="문장을 만드세요", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O feriado é na sexta, 1º.", "주어 + 동사 + 시간",
     "o feriado / é / na sexta, 1º → ___", instr="문장을 만드세요", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "A Mega tem mais de R$ 1 bilhão.", "주어 + 동사 + 단위",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="문장을 만드세요", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "Ivete faz a contagem regressiva.", "주어 + 동사 + 목적어",
     "ivete / faz / a contagem regressiva → ___", instr="문장을 만드세요", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "바꿔 쓰기", "A Copinha começou no sábado.", "과거에는 «começa»가 «começou»가 돼요.",
     "A Copinha começa no sábado. → No passado: ___", instr="바꿔 쓰세요", size=14.5, gap=0)
f.ex("B1", "바꿔 쓰기", "«Jumanji» vai estrear na quinta.", "가까운 미래에는 «vai + 부정사»를 써요.",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="바꿔 쓰세요", size=14.5, gap=0)
f.ex("B1", "바꿔 쓰기", "Ivete fez a contagem regressiva.", "과거에는 «faz»가 «fez»가 돼요.",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="바꿔 쓰세요", size=14.5, gap=0)
f.ex("B2", "바꿔 쓰기", "As aulas voltarão em fevereiro.", "미래에는 «voltam»이 «voltarão»이 돼요.",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="바꿔 쓰세요", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "어휘",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada = 자정에 해가 바뀌는 순간 (b)", "feriado = 법으로 정한 쉬는 날 (a)", "desejo = 새해에 비는 소원 (d)", "bolão = 여럿이 함께 거는 복권 (c)"],
            instr="단어와 뜻을 연결하세요")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "문장 완성", "A", "«Feliz Ano Novo»는 새해맞이 인사예요.",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "공휴일은 1일 금요일이에요.",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "Mega 추첨은 1월 1일에 해요.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "한 게임은 R$ 6,00예요.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "«Obrigado» = 고마움을 나타내는 말이에요.",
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
f.bridge(f"자유 작문(정답이 하나가 아님); 모범 답안은 {NWORDS}단어, 아래를 보세요.")
f.ex("B1", "작문", "Texto modelo acima", f"모범 답안은 위 ({NWORDS}단어)",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="작문", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927년과 1933년 사이 리우의 코파카바나예요: 31일 목요일, 같은 해변에서 Réveillon이 열려요.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　모든 정답, 면 순서로 — 문제 번호를 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "각 문제마다 짧은 해설이 있습니다. ✓는 자유 작문 문제 표시입니다.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제 {pg} 면 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "작문":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.14, gap=0, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
