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
f.ex("B1", "문장 완성", "A", "월요일 7일: 푸베스트 둘째 날.",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "13월 급여는 두 번에 나누어 지급됩니다. 11월과 12월.",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "플라멩구가 승점 82점으로 우승했습니다.",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 82 · B. 75)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "파우메이라스, 코파 두 브라지우 5회 우승.",
     "O Palmeiras é o pentacampeão da Copa do Brasil: ___ títulos. (A. 5 · B. 6)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "메가 다 비라다: 예상 상금 R$ 10억 이상.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "네 번째 촛불(보라색)은 일요일 20일에 켜집니다.",
     "A quarta vela do Advento acende-se no dia ___ de dezembro. (A. 20 · B. 13)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "푸베스트 2차 시험: 일요일 6일.",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "메가 다 비라다 추첨: 금요일 1월 1일 오전 11시.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "객관식", "A", "2차분은 금요일 18일까지 나옵니다.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "객관식", "B", "1차분은 급여의 절반이며, 공제가 없습니다.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "객관식", "B", "상금은 이월되지 않습니다. 키나 당첨자에게 돌아갑니다.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "객관식", "A", "결승전: 파우메이라스 × 그레미우, 마네 가린샤에서.",
     "A final da Copa foi entre... A. Palmeiras e Grêmio · B. Flamengo e Chapecoense · C. Grêmio e Mirassol", size=14.5, gap=0)
f.ex("B1", "객관식", "A", "멀티쇼 시상식 2026: 수요일 9일.",
     "O Prêmio Multishow 2026 é... A. na quarta, 9 · B. no domingo, 20 · C. na sexta, 25", size=14.5, gap=0)
f.ex("A2", "객관식", "A", "대림절 화환에는 촛불이 네 개: 보라색 세 개, 분홍색 한 개.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "객관식", "A", "50.4% = 바이러스가 확인된 SRAG 사망 중 코로나19의 비중.",
     "O número 50,4%, na página 6, mede... A. a parte da covid nas mortes por SRAG · B. os casos leves · C. o preço do bacalhau", size=14.5, gap=0)
f.ex("B1", "객관식", "C", "토머스 내스트가 «Merry Old Santa Claus»(1881)를 그렸습니다.",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora em São Paulo. No domingo, 6, ele assistiu à final da Copa com a família: Palmeiras 2 × 1 Grêmio. Na segunda, 7, ele conferiu o resultado da Unesp na internet. Na quarta, 16, ele vai ao cinema ver «Vingadores: Doutor Destino». Na sexta, 18, chega a segunda parcela do 13º. No domingo, 20, ele acende a quarta vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "객관식", "B", "하파에우는 상파울루에 삽니다.",
     "Onde mora Rafael? A. no Rio de Janeiro · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "객관식", "B", "월요일 7일: 그는 우네스프 결과를 확인합니다.",
     "Na segunda, 7, Rafael... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "객관식", "A", "수요일 16일: 그는 영화관에 가서 «어벤져스»를 봅니다.",
     "Na quarta, 16, Rafael... A. vai ao cinema ver «Vingadores» · B. vai ao cinema ver «Duna» · C. fica em casa", size=14.5, gap=0)
f.ex("A2", "객관식", "A", "일요일 20일: 그는 대림절 네 번째 촛불을 켭니다.",
     "No domingo, 20, Rafael... A. acende a quarta vela do Advento · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "O 13º chega na sexta.", "주어 + 동사 + 시간",
     "o 13º / chega / na sexta → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O Palmeiras venceu por 2 a 1.", "주어 + 동사 + 결과",
     "o palmeiras / venceu / por 2 a 1 → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "A Mega tem mais de R$ 1 bilhão.", "주어 + 동사 + 측정값",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O Natal é na sexta, 25.", "주어 + 동사 + 시간",
     "o natal / é / na sexta, 25 → ___", instr="문장 만들기", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "다시 쓰기", "O Palmeiras venceu o Grêmio.", "과거형에서는 «vence»가 «venceu»가 됩니다.",
     "O Palmeiras vence o Grêmio. → No passado: ___", instr="다시 쓰기", size=14.5, gap=0)
f.ex("B1", "다시 쓰기", "«Duna» vai estrear na quinta.", "미래형: «vai + infinitivo»를 씁니다.",
     "«Duna» estreia na quinta. → No futuro: ___", instr="다시 쓰기", size=14.5, gap=0)
f.ex("B1", "다시 쓰기", "A covid subiu em dez estados.", "과거형에서는 «sobe»가 «subiu»가 됩니다.",
     "A covid sobe em dez estados. → No passado: ___", instr="다시 쓰기", size=14.5, gap=0)
f.ex("B2", "다시 쓰기", "O verão começará na segunda, 21.", "미래형에서는 «começa»가 «começará»가 됩니다.",
     "O verão começa na segunda, 21. → No futuro: ___", instr="다시 쓰기", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "단어 연결하기",
            ["a estreia", "o 13º salário", "a vela", "o penta"],
            ["o salário extra de dezembro",
             "a primeira exibição de um filme",
             "a luz que se acende no Advento",
             "cinco vezes campeão"],
            ["b", "a", "c", "d"],
            ["estreia = 영화의 첫 상영 (b)", "13º = 12월의 추가 급여 (a)", "vela = 대림절에 켜는 촛불 (c)", "penta = 다섯 번 우승한 팀 (d)"],
            instr="단어와 뜻 연결하기")
f.head("G　NO CINEMA", 22, OLIVE, 5)
f.ex("B1", "문장 완성", "A", "«어벤져스»는 수요일 16일에 개봉합니다.",
     "— «Vingadores» estreia na ___? (A. quarta, 16 · B. quinta, 17)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "«듄»은 목요일 17일에 개봉합니다.",
     "— «Duna» estreia na ___? (A. quinta, 17 · B. sexta, 18)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "메가 추첨은 1월 1일입니다.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "단식 베팅은 R$ 6.00입니다.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "«Obrigado» = 감사 인사.",
     "— Bom filme! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Palmeiras 2 × 1 Grêmio, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "Na quarta, 16, vou ao cinema ver «Vingadores: Doutor Destino». "
          "Na quinta, 17, é a vez de «Duna: Parte Três». "
          "Na sexta, 18, chega a segunda parcela do 13º. "
          "No domingo, 20, acendo a quarta vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"열린 문제(정답이 하나가 아님); 모범 글은 {NWORDS}단어입니다. 아래를 보세요.")
f.ex("B1", "글쓰기", "Texto modelo abaixo", f"아래 모범 글 ({NWORDS}단어)",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (o cinema, o 13º, a final da Copa).", instr="글쓰기", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Copacabana, c. 1927-1933 (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927년에서 1933년 사이 리우의 코파카바나 지구: 토요일 26일에는 팔코 히우에서 엔콘트루 지 나타우가 열립니다.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　모든 정답, 면별로 — 문제 번호로 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "각 문제마다 짧은 해설이 있습니다. ✓ 표시는 열린 문제입니다.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제 {pg} 면 —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "글쓰기":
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
