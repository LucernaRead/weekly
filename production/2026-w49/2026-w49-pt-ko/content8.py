# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　연습과 정답", "A Lucerna", "8면　이번 주의 큰 시험 + 모든 정답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE A CRÔNICA", 22, OLIVE, 5)
f.ex("B1", "빈칸 고르기", "A", "11월 30일 월요일은 사이버 먼데이에요",
     "Segunda, 30 de novembro, é ___ no Brasil. (A. Cyber Monday · B. o Natal)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "13월 급여는 두 번에 나눠서 줘요",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "B", "플라멩구는 80점으로 우승했어요",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 80)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "보카가 아틀레치쿠 미네이루를 2대 0으로 이겼어요",
     "O Boca venceu o Atlético-MG por ___ . (A. 2 a 0 · B. 1 a 1)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "B", "브라질이 싱가포르를 7대 0으로 이겼어요",
     "O Brasil venceu Singapura por ___ a 0. (A. 3 · B. 7)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "삼바의 날은 12월 2일이에요",
     "O Dia Nacional do Samba é no dia ___ de dezembro. (A. 2 · B. 25)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "Fuvest 2단계는 12월 6일 일요일이에요",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 5)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "B", "코파 두 브라지우 결승은 12월 6일이에요",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "하나 고르기", "A", "사이버 먼데이는 블랙프라이데이 다음 월요일이에요",
     "A Cyber Monday é... A. na segunda depois da Black Friday · B. no Natal · C. na Páscoa", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "B", "13월 급여의 첫 번째 지급은 반 달치 급여예요",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "A", "GTA VI는 GTA V보다 13년 뒤에 나왔어요",
     "O GTA VI chegou... A. 13 anos depois do GTA V · B. um ano depois do GTA V · C. no mesmo ano do GTA V", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "A", "리베르타도레스 결승: 파우메이라스 × 에스투디안테스 라플라타",
     "A final da Libertadores é entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Vasco", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "A", "IBGE 연구는 11월 18일에 발표됐어요",
     "O estudo do IBGE foi publicado... A. na quarta, 18 · B. no domingo, 6 · C. na sexta, 27", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "A", "대림 리스에는 촛불이 네 개 있어요.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "하나 고르기", "B", "55.1은 흑인이 전체 노동자에서 차지하는 비율이에요",
     "O número 55,1, na página 6, mede... A. os gerentes pretos e pardos · B. os trabalhadores pretos e pardos · C. os feriados", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "B", "3면의 사진 속 인물은 작곡가 아리 바호주예요",
     "Ary Barroso, na foto da página 3, é... A. um jogador · B. um compositor · C. um técnico", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora no Rio de Janeiro. Na segunda, 30, ele acorda cedo: é Cyber Monday — e o 13º cai na conta. De manhã, ele compara os preços na internet e anota três ofertas. No sábado, 5, ele vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ele assiste à final da Copa com a família. Na segunda, ele volta ao trabalho e conta: a semana teve ofertas, 13º e final.", 15.5, lh=1.3, split=False)
f.ex("A2", "하나 고르기", "B", "하파에우는 리우데자네이루에 살아요",
     "Onde mora Rafael? A. em São Paulo · B. no Rio de Janeiro · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "B", "월요일에 그는 온라인으로 가격을 비교해요",
     "Na segunda, 30, Rafael... A. trabalha · B. compara os preços na internet · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "A", "토요일에 그는 이비라푸에라 크리스마스트리 점등을 봐요",
     "No sábado, 5, Rafael vê... A. a árvore do Ibirapuera acender · B. o gabarito · C. uma aula", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "B", "일요일에 그는 가족과 함께 코파 두 브라지우 결승을 봐요",
     "No domingo, 6, Rafael... A. confere a nota final · B. assiste à final da Copa · C. faz o Enem", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "O 13º cai na segunda.", "주어 + 동사 + 시간",
     "o 13º / cai / na segunda → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O Boca venceu por 2 a 0.", "주어 + 동사 + 방법",
     "o boca / venceu / por 2 a 0 → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O samba é a cara do Brasil.", "주어 + 동사 + 보어",
     "o samba / é / a cara do Brasil → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "A final é no domingo, 6.", "주어 + 동사 + 시간",
     "a final / é / no domingo, 6 → ___", instr="문장 만들기", size=14.5, gap=0)
f.head("E　TRADUZA", 22, OLIVE, 5)
f.ex("A2", "번역", "11월 30일 월요일은 사이버 먼데이에요.", "1면 머리기사를 보세요",
     "Segunda, 30 de novembro, é Cyber Monday. → ___", instr="번역", size=14.5, gap=0)
f.ex("B1", "번역", "플라멩구는 2026년 브라질 우승팀이에요.", "é o campeão = 우승자이다",
     "O Flamengo é o campeão brasileiro de 2026. → ___", instr="번역", size=14.5, gap=0)
f.ex("B1", "번역", "O Boca venceu o Atlético-MG por 2 a 0.", "vencer = 이기다",
     "“보카가 아틀레치쿠 미네이루를 2대 0으로 이겼어요.” → ___", instr="번역", size=14.5, gap=0)
f.ex("B2", "번역", "O Advento tem quatro domingos.", "tem = 있다",
     "“대림절에는 주일이 네 번 있어요.” → ___", instr="번역", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "어휘 연결하기",
            ["o título", "o 13º salário", "a vela", "o vice"],
            ["o salário extra de dezembro",
             "o prêmio de quem vence o campeonato",
             "a luz que se acende no Advento",
             "o segundo lugar de um campeonato"],
            ["b", "a", "c", "d"],
            ["título=우승/타이틀 b", "13º=12월 추가 급여 a", "vela=대림절에 켜는 빛 c", "vice=대회 준우승 d"],
            instr="단어와 뜻 연결하기")
f.head("G　DIÁLOGO NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "빈칸 고르기", "A", "마네 가힌샤 경기장",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "결승은 12월 6일이에요",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "그레미우는 여섯 번째 우승을 노려요",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "티켓은 R$ 189부터 R$ 798까지예요",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "obrigado = 고마워요",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Na segunda, 30 de novembro, começo a semana com uma lista: o que eu quero comprar na Cyber Monday. "
          "O 13º cai na conta — metade do salário, sem desconto. "
          "De manhã, comparo os preços na internet e anoto três ofertas. "
          "Na sexta, acordo cedo e compro um livro com desconto. "
          "No sábado, 5, vejo a árvore do Ibirapuera acender na televisão. "
          "No domingo, 6, assisto à final da Copa com a família: Grêmio × Palmeiras, no Mané Garrincha. "
          "Na segunda, volto ao trabalho: a semana teve ofertas, 13º e final.")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"작문 과제（정답은 하나가 아니에요）. 모범 글（{NWORDS}단어）은 아래에 있어요.")
f.ex("B1", "작문", "（자유 과제 — 모범 글은 아래에 있어요）", f"모범 글은 이 페이지 H 부분에 있어요（{NWORDS}단어）",
     "«A sua semana de 30 de novembro a 6 de dezembro» Escreva 80–100 palavras: o que você faz na segunda, no sábado e no domingo, e o que a Cyber Monday e a final da Copa significam para você.", instr="작문", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(250, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "A Rua 25 de Março, em São Paulo, em pintura de Antonio Ferrigno (1894).",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　정답 — 페이지별로 정리돼 있어요. 번호를 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "정답마다 짧은 설명이 있어요　✓ 는 모범 글이에요", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
