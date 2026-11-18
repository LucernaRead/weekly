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
f.ex("B1", "빈칸 고르기", "A", "11월 27일 금요일은 블랙프라이데이에요",
     "Sexta, 27 de novembro, é ___ no Brasil. (A. Black Friday · B. o Natal)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "B", "블랙프라이데이는 2010년에 브라질에 왔어요.",
     "A Black Friday chegou ao Brasil em ___ . (A. 2000 · B. 2010)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "B", "공식 정답은 11월 18일 수요일에 발표됐어요.",
     "O gabarito oficial saiu na quarta, ___ . (A. 30 · B. 18)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "개인 성적은 2027년 1월에 발표돼요",
     "A nota individual sai em 18 de ___ de 2027. (A. janeiro · B. novembro)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "B", "일본은 브라질을 3대 2로 이겼어요.",
     "No sábado, 14, o Japão venceu o Brasil por ___ . (A. 2 a 1 · B. 3 a 2)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "비니시우스가 두 골을 넣었어요.",
     "Vini Jr. marcou ___ vezes contra o Japão. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "대림절은 11월 29일 일요일에 시작해요.",
     "O Advento começa no domingo, ___ de novembro. (A. 29 · B. 25)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "B", "코파 두 브라지우 결승은 12월 6일이에요",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "하나 고르기", "A", "미국에서 블랙프라이데이는 추수감사절 다음 날 금요일이에요.",
     "A Black Friday nos Estados Unidos é... A. na sexta depois do Dia de Ação de Graças · B. no Natal · C. na Páscoa", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "B", "공식 정답은 Inep이 발표해요",
     "O gabarito oficial é publicado... A. pelos cursinhos · B. pelo Inep · C. pelas escolas", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "B", "사카모토가 일본의 결승 골을 넣었어요.",
     "O Japão venceu o Brasil com um gol de... A. Vini Jr. · B. Sakamoto · C. Kubo", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "A", "코파 수다메리카나 결승: 아틀레치쿠 미네이루 × 보카 주니어스",
     "A final da Sul-Americana é entre... A. Atlético-MG e Boca Juniors · B. Palmeiras e Flamengo · C. Grêmio e Vasco", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "B", "대림절에는 주일이 네 번 있어요.",
     "O Advento tem... A. três domingos · B. quatro domingos · C. cinco domingos", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "A", "대림 리스에는 촛불이 네 개 있어요.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "하나 고르기", "B", "3 공식 정답까지의 평일 수예요",
     "O número 3, na página 6, mede... A. os gols do Japão · B. os dias úteis até o gabarito · C. os feriados", size=14.5, gap=0)
f.ex("B1", "하나 고르기", "A", "3월 25일 거리는 상파울루에 있어요",
     "A Rua 25 de Março, na pintura de Ferrigno, fica... A. em São Paulo · B. no Rio · C. em Brasília", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Mariana mora em São Paulo. Na sexta, 27, ela acorda cedo: é Black Friday. De manhã, ela compara os preços na internet e anota três ofertas. No domingo, 29, ela acende a primeira vela do Advento com a família. Na segunda, ela volta ao trabalho e conta: a semana teve ofertas, gabarito e Natal.", 15.5, lh=1.3, split=False)
f.ex("A2", "하나 고르기", "B", "마리아나는 상파울루에 살아요",
     "Onde mora Mariana? A. no Rio · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "B", "금요일에 그녀는 인터넷으로 가격을 비교해요",
     "Na sexta, 27, Mariana... A. trabalha · B. compara os preços na internet · C. faz o Enem", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "A", "일요일에 그녀는 대림절 첫 번째 촛불을 켜요",
     "No domingo, 29, Mariana acende... A. a primeira vela do Advento · B. o gabarito · C. uma aula", size=14.5, gap=0)
f.ex("A2", "하나 고르기", "B", "월요일에 그녀는 일하러 돌아가요",
     "Na segunda, Mariana... A. confere a nota final · B. volta ao trabalho · C. faz o Enem", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "O gabarito saiu na quarta.", "주어 + 동사 + 시간",
     "o gabarito / saiu / na quarta → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "Vini Jr. marcou duas vezes.", "주어 + 동사 + 방법",
     "vini jr. / marcou / duas vezes → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O Advento começa no domingo.", "주어 + 동사 + 시간",
     "o advento / começa / no domingo → ___", instr="문장 만들기", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "A Black Friday é no dia 27.", "주어 + 동사 + 시간",
     "a black friday / é / no dia 27 → ___", instr="문장 만들기", size=14.5, gap=0)
f.head("E　TRADUZA", 22, OLIVE, 5)
f.ex("A2", "번역", "11월 27일 금요일은 블랙프라이데이에요.", "1면 머리기사를 보세요",
     "Sexta, 27 de novembro, é Black Friday. → ___", instr="번역", size=14.5, gap=0)
f.ex("B1", "번역", "브라질은 일본에 2대 3으로 졌어요.", "perder para = 지다",
     "O Brasil perdeu para o Japão por 3 a 2. → ___", instr="번역", size=14.5, gap=0)
f.ex("B1", "번역", "A nota individual sai em 18 de janeiro de 2027.", "individual = 개인의",
     "“개인의 성적은 2027년 1월 18일에 발표돼요.” → ___", instr="번역", size=14.5, gap=0)
f.ex("B2", "번역", "O Advento tem quatro domingos.", "tem = 있다",
     "“대림절에는 주일이 네 번 있어요.” → ___", instr="번역", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "어휘 연결하기",
            ["a oferta", "o gabarito", "a vela", "a derrota"],
            ["as respostas oficiais das questões objetivas",
             "um preço mais baixo por um tempo curto",
             "a luz que se acende no Advento",
             "o resultado de quem perde um jogo"],
            ["b", "a", "c", "d"],
            ["oferta=기간 한정 특가 b", "gabarito=객관식 공식 정답 a", "vela=대림절에 켜는 빛 c", "derrota=진 경기의 결과 d"],
            instr="단어와 뜻 연결하기")
f.head("G　DIÁLOGO NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "빈칸 고르기", "A", "마네 가힌샤 경기장",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "결승은 12월 6일이에요",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "그레미우는 여섯 번째 우승을 노려요",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "표는 온라인으로 팔아요",
     "— Os ingressos estão à venda ___ internet. (A. na · B. no)", size=14.5, gap=0)
f.ex("B1", "빈칸 고르기", "A", "obrigado = 고마워요",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Na segunda, 23 de novembro, começo a semana com uma lista: o que eu quero comprar na Black Friday. "
          "O gabarito do Enem já saiu na quarta, 18 — conferi as minhas respostas no portal do Inep. "
          "Na sexta, 27, acordo cedo e comparo os preços na internet. "
          "À tarde, vou à Rua 25 de Março e compro um livro com desconto. "
          "No sábado, conto os meus acertos e respiro: a nota só sai em janeiro. "
          "No domingo, 29, acendo a primeira vela do Advento com a família. "
          "Na segunda, volto ao trabalho: a semana teve ofertas, gabarito e Natal.")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word (99, not 100)
f.bridge(f"작문 과제（정답은 하나가 아니에요）. 모범 글（{NWORDS}단어）은 아래에 있어요.")
f.ex("B1", "작문", "（자유 과제 — 모범 글은 아래에 있어요）", f"모범 글은 이 페이지 H 부분에 있어요（{NWORDS}단어）",
     "«A sua semana de 23 a 29 de novembro» Escreva 80–100 palavras: o que você faz na sexta, no sábado e no domingo, e o que a Black Friday e o Advento significam para você.", instr="작문", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)  # W47 fix1 D7: wrap at 395, not the full 422.5 column — Cairo renders Newsreader ~3% wider than PIL measures. Words, size (15) and strict 99-word count unchanged.
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: the final stadium (col 3, below the exercises flow) ----
# The exercise flow fills cols 0-2 to the bottom; only its last column has
# free space below f.y, so the image goes there, positioned dynamically.
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(250, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "garrincha.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "O estádio Mané Garrincha, em Brasília: a final é no dia 6 de dezembro.",
        "Foto: Luis Dantas — Domínio público")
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
