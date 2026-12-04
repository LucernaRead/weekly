# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　연습과 정답", "A Lucerna", "이번 주의 큰 시험 + 모든 정답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "문장을 완성하기", "A", "7일 월요일은 Fuvest 둘째 날이에요.",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "A", "13월 급여는 두 번에 나눠서 줘요: 11월과 12월.",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "B", "플라멩구는 81점으로 우승했어요.",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 81)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "A", "파우메이라스는 4번 우승했어요: 리베르타도레스 4회.",
     "O Palmeiras é o tetracampeão da Libertadores: ___ títulos. (A. 4 · B. 5)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "B", "상파울루에서 가장 큰 트리는 57미터예요.",
     "A árvore do Ibirapuera tem ___ metros. (A. 55 · B. 57)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "A", "세 번째 촛불, 분홍색 촛불은 13일 일요일에 켜요.",
     "A terceira vela do Advento acende-se no dia ___ de dezembro. (A. 13 · B. 20)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "A", "Fuvest 2단계는 6일 일요일에 시작해요.",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "B", "코파 두 브라지우 결승은 12월 6일 일요일이에요.",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "하나 고르기", "A", "두 번째 지급은 18일 금요일까지예요.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "B", "첫 번째 지급은 반 달치 급여예요, 공제 없이.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "B", "정부안은 R$ 1.741을 예상해요. 공식 금액은 명령으로 정해져요.",
     "O salário mínimo previsto para 2027 é de... A. R$ 1.621 · B. R$ 1.741 · C. R$ 1.861", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "A", "결승은 몬테비데오에서 파우메이라스 × 에스투디안테스였어요.",
     "A final da Libertadores foi entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Palmeiras", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "B", "스포티파이는 아직 Wrapped 2026 날짜를 발표하지 않았어요.",
     "O Spotify Wrapped 2026... A. já tem data oficial · B. ainda não tem data oficial · C. saiu em novembro", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "A", "대림 리스에는 촛불이 네 개 있어요: 보라색 세 개와 분홍색 한 개.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "하나 고르기", "B", "1.741은 정부안이 예상한 2027년 최저임금이에요.",
     "O número 1.741, na página 6, mede... A. o mínimo de 2026 · B. o mínimo previsto para 2027 · C. o 13º salário", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "C", "혼트호르스트는 «아기 예배»(1619–1620년)의 화가예요.",
     "Gerard van Honthorst, na pintura da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Beatriz mora em Belo Horizonte. No sábado, 5, ela vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ela assiste à final da Copa com a família. Na segunda, 7, ela confere o resultado da Unesp na internet. Na terça, 8, é feriado na cidade dela: ela descansa e estuda para a segunda fase da Unesp. No domingo, 13, ela faz a segunda fase da Unesp — e acende a terceira vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "하나 고르기", "B", "베아트리스는 벨루오리존치에 살아요.",
     "Onde mora Beatriz? A. em São Paulo · B. em Belo Horizonte · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "B", "7일 월요일에 그녀는 Unesp 결과를 확인해요.",
     "Na segunda, 7, Beatriz... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "A", "8일은 13개 주도 중 하나인 벨루오리존치에서 공휴일이에요.",
     "Na terça, 8, é feriado... A. em Belo Horizonte · B. em São Paulo · C. em todo o Brasil", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "A", "13일 일요일에 그녀는 Unesp 2단계 시험을 봐요.",
     "No domingo, 13, Beatriz... A. faz a segunda fase da Unesp · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "O 13º cai na sexta.", "주어 + 동사 + 시간",
     "o 13º / cai / na sexta → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O Palmeiras venceu por 1 a 0.", "주어 + 동사 + 결과",
     "o palmeiras / venceu / por 1 a 0 → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "A árvore tem 57 metros.", "주어 + 동사 + 수치",
     "a árvore / tem / 57 metros → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "A final é no domingo, 6.", "주어 + 동사 + 시간",
     "a final / é / no domingo, 6 → ___", instr="문장 만들기", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "다시 쓰기", "O Flamengo foi o campeão brasileiro de 2026.", "과거에는 «é»가 «foi»가 돼요.",
     "O Flamengo é o campeão brasileiro de 2026. → No passado: ___", instr="다시 쓰기", size=14.5, gap=0)
f.ex("B1", "다시 쓰기", "A árvore vai acender no sábado.", "미래에는 «vai + 부정사»를 써요.",
     "A árvore acendeu no sábado. → No futuro: ___", instr="다시 쓰기", size=14.5, gap=0)
f.ex("B1", "다시 쓰기", "Os jogadores do Palmeiras venceram o Estudiantes.", "복수에서는 «venceu»가 «venceram»이 돼요.",
     "O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___", instr="다시 쓰기", size=14.5, gap=0)
f.ex("B2", "다시 쓰기", "Em 2027, o mínimo será R$ 1.741.", "2027년에는 정부안이 R$ 1.741을 예상해요.",
     "O mínimo é R$ 1.621. → Em 2027: ___", instr="다시 쓰기", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "어휘 연결하기",
            ["a taça", "o 13º salário", "a vela", "o rebaixamento"],
            ["o salário extra de dezembro",
             "o troféu do campeão",
             "a luz que se acende no Advento",
             "a queda para a Série B"],
            ["b", "a", "c", "d"],
            ["taça = 우승 트로피 (b)", "13º = 12월의 추가 급여 (a)", "vela = 대림절에 켜는 빛 (c)", "rebaixamento = 세리이 B로 떨어지는 것 (d)"],
            instr="단어와 뜻 연결하기")
f.head("G　NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "문장을 완성하기", "A", "결승 경기장은 마네 가힌샤예요.",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "A", "결승은 12월 6일이에요.",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "A", "그레미우는 코파 두 브라지우 여섯 번째 우승을 노려요.",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "A", "티켓은 R$ 189부터 R$ 798까지예요.",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "문장을 완성하기", "A", "«Obrigado» = 고마워요.",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Grêmio × Palmeiras, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "No sábado, 5, vi a árvore do Ibirapuera acender na televisão: 57 metros de luz. "
          "No domingo, 13, acendo a terceira vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"작문 과제(정답은 하나가 아니에요). 모범 글({NWORDS}단어)은 아래에 있어요.")
f.ex("B1", "작문", "Texto modelo abaixo", f"모범 글은 이 페이지 H 부분에 있어요({NWORDS}단어)",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (a final, a árvore do Ibirapuera, o vestibular).", instr="작문", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "상파울루의 3월 25일 거리, 안토니오 페리뉴의 그림(1894년).",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　정답 — 페이지별로 정리돼 있어요. 번호를 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "정답마다 짧은 설명이 있어요. ✓ 표시는 열린 문제예요.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제 {pg} 면 —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "작문":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
