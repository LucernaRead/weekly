# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 시험과 답 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("시험과 답　Teste e respostas", "Lucerna", "제8면　이번 주의 큰 시험 + 모든 답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　이번 주 연표", 21, OLIVE, 5)
f.ex("B1", "Texto com lacunas", "A", "O exame de história é no sábado, 28 nov.",
     "한능검은 11월 ___일이에요. (A. 28 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "O Seoul Autumn Festa termina a 29 de nov.",
     "서울어텀페스타는 11월 ___일까지예요. (A. 29 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Melhor dia do kimjang em Seul: 30 de nov.",
     "서울 김장 적기는 11월 ___일이에요. (A. 30 · B. 27)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Unfold X começa a 26 de nov.",
     "언폴드엑스는 11월 ___일에 시작돼요. (A. 26 · B. 20)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "37.ª jornada da K League, 28–29 de nov.",
     "K리그 37라운드는 11월 ___~29일이에요. (A. 28 · B. 21)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Kimjang para quatro: 199 456 wons",
     "김장비용은 4인 가족 기준 ___원이에요. (A. 199,456 · B. 219,071)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "20 repolhos: 54 980 wons",
     "배추 20포기는 ___원이에요. (A. 54,980 · B. 74,800)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Candidatos este ano: 551 864",
     "올해 수험생은 ___명이에요. (A. 551,864 · B. 1,312)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "A", "Candidatos este ano: 551 864",
     "올해 수험생은 몇 명이에요? A. 551,864명 · B. 1,312명 · C. 3,271명", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "O exame de história: 50 perguntas em 80 minutos",
     "한능검은 몇 분 동안 몇 문항을 풀어요? A. 70분 40문항 · B. 80분 50문항 · C. 90분 60문항", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "Pico observado no Naejangsan: 6 de nov.",
     "내장산 기상청 관측 절정은 언제였어요? A. 11월 6일 · B. 11월 4일 · C. 11월 11일", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Pico observado no Duryunsan: 9 de nov.",
     "두륜산 기상청 관측 절정은 언제였어요? A. 11월 4일 · B. 11월 9일 · C. 11월 6일", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Seul–Daejeon, 28 de nov., 14 h",
     "서울과 대전은 언제 만나요? A. 11월 29일 · B. 11월 28일 · C. 12월 6일", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "Usar óculos inteligentes já é fazer batota",
     "스마트안경을 착용만 하면 어떻게 돼요? A. 시험에 활용한 것으로 간주돼요 · B. 괜찮아요 · C. 경고만 받아요", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "O mercado de peixe dura até 29 de nov.",
     "수산대전은 언제까지예요? A. 11월 29일까지 · B. 12월 2일까지 · C. 12월 6일까지", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "A prevenção de incêndios termina a 15 dez.",
     "산불조심기간은 언제까지예요? A. 11월 9일까지 · B. 12월 15일까지 · C. 11월 19일까지", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("민준이는 수험생이에요. 수능이 끝난 뒤에는 공연을 봐요. 토요일에는 한능검 시험을 봐요. 일요일에는 가족과 김치를 나눠 먹어요. 서울 김장 적기는 11월 30일이에요. 민준이는 한국사를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "Minjun faz o exame de história no sábado",
     "민준이는 토요일에 무엇을 해요? A. 단풍을 봐요 · B. 한능검 시험을 봐요 · C. 수능을 봐요", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "A", "Vai ver um espetáculo depois do CSAT",
     "수능이 끝난 뒤에 민준이는 무엇을 해요? A. 공연을 봐요 · B. 야구를 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Ele partilha kimchi com a família no domingo",
     "일요일에 민준이는 무엇을 해요? A. 시험을 봐요 · B. 가족과 김치를 나눠 먹어요 · C. 단풍을 봐요", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "C", "Melhor dia do kimjang em Seul: 30 de nov.",
     "서울 김장 적기는 언제예요? A. 11월 27일 · B. 12월 2일 · C. 11월 30일", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Formar frases", "저는 토요일에 한능검을 봐요.", "Ordem das palavras: sujeito + tempo + objeto + verbo",
     "저는 / 토요일에 / 한능검을 / 봐요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("A2", "Formar frases", "우리는 김치를 나눠 먹어요.", "Sujeito + objeto + verbo",
     "우리는 / 김치를 / 나눠 먹어요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "민준이는 한국사를 좋아해요.", "좋아하다 = gostar",
     "민준이는 / 한국사를 / 좋아해요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "수험생은 도서관에서 공부해요.", "Para o lugar de uma ação usa-se 「에서」",
     "수험생은 / 도서관에서 / 공부해요 → ___", instr="Formar frases", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Traduzir", "28 de nov. é o exame de história.", "Ver p. 2",
     "11월 28일은 한능검이에요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("A2", "Traduzir", "Seul garantiu o título antes do fim.", "Ver p. 4",
     "서울이 조기 우승했어요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B1", "Traduzir", "11월 30일은 서울 김장 적기예요.", "Ver p. 2",
     "30 de nov. é o melhor dia do kimjang em Seul. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B2", "Traduzir", "일요일에는 가족과 김치를 나눠 먹어요.", "Ver a seção C, p. 8",
     "No domingo partilho o kimchi com a minha família. → ___", instr="Traduzir", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Ligar",
            ["한능검", "김장철", "적기", "공정성"],
            ["김장을 담그는 계절",
             "한국사능력검정시험의 줄임말",
             "시험이 공정하다는 것",
             "무엇을 하기에 가장 좋은 때"],
            ["b", "a", "d", "c"],
            ["한능검 = abreviatura do exame de história b", "김장철 = época do kimjang a", "적기 = o melhor momento para fazer algo d", "공정성 = equidade nos exames c"],
            instr="Palavra e significado")
f.head("G　도서관에서", 21, OLIVE, 5)
f.ex("B1", "Texto com lacunas", "A", "Faz o exame de história no sábado",
     "— 토요일에 무엇을 해요? — ___을 봐요. (A. 한능검 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Melhor dia do kimjang em Seul: 30 de nov.",
     "— 서울 김장 적기는 언제예요? — 11월 ___일이에요. (A. 30 · B. 27)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Resultados do exame de história a 11 de dez.",
     "— 한능검 결과는 언제 나와요? — 12월 ___일에 나와요. (A. 11 · B. 28)", size=13.8, gap=0, bw=334)
f.ex("B1", "Texto com lacunas", "A", "Kimjang para quatro: 199 456 wons",
     "— 김장비용은 얼마예요? — ___원이에요. (A. 199,456 · B. 219,071)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Pico observado no Naejangsan: 6 de nov.",
     "— 내장산 관측 절정은 언제였어요? — 11월 ___일이었어요. (A. 6 · B. 4)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("수능이 끝난 뒤의 하루는 늦게 시작해요. "
          "아침에는 푹 자고 천천히 일어나요. "
          "점심에는 친구와 만나 맛있는 것을 먹어요. "
          "오후에는 공연을 보러 가요. "
          "공연장에서 가을 노래를 들으면 마음이 가벼워져요. "
          "저녁에는 가족과 함께 김치를 나눠 먹어요. "
          "김장철이라 집에는 갓 담근 김치가 있어요. "
          "토요일에는 한능검 시험을 준비해요. "
          "한국사 기출문제를 풀어 보면 시간이 빨리 가요. "
          "수능이 끝난 뒤의 하루는 쉬는 날이에요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "Escrever", "(tarefa livre — texto modelo abaixo)", f"Texto modelo na seção H desta página ({NCHARS} caracteres)",
     "「수능이 끝난 뒤의 하루」에 대해 150~200자로 쓰세요. 공연, 친구, 김장 중에서 하나를 고르세요.", instr="Escrever", size=13.8, gap=0)
f.para("예: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- P8 photo (P8 gets a PD image) ----
pix, piy = COLX[3], f.y + 16
image(p, "kimchi-making.jpg", pix, piy, CW, 220)
cy8 = caption(p, pix, piy + 220, CW,
        "김치를 담그는 손. 김장철에 찍은 사진이에요.",
        "사진: Anattadairy — CC0 (Wikimedia Commons) · 자료 사진")
print("P8 photo ends", cy8, "flow ended col", f.ci, "y", f.y)

# ================= 답 =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "답　Respostas — por página; procura o teu número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Cada exercício tem uma nota breve em português　✓ = exercício de escrita com texto modelo", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제{pg}면 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escrever":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-siheom.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
