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
f.ex("B1", "Texto com lacunas", "A", "Melhor dia do kimjang em Seul: 30 de nov.",
     "서울 김장 적기는 11월 ___일이에요. (A. 30 · B. 27)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Respostas do CSAT fixadas a 1 de dezembro",
     "수능 정답은 12월 ___일에 확정돼요. (A. 11 · B. 1)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Unfold X começa a 26 de nov.",
     "언폴드엑스는 11월 ___일에 시작돼요. (A. 26 · B. 20)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Filme do Shin-chan, estreia a 3 de dezembro",
     "짱구 극장판은 12월 ___일에 개봉해요. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Final B da K League, 5 de dezembro",
     "K리그 파이널B 최종전은 12월 ___일이에요. (A. 5 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Final A da K League, 6 de dezembro",
     "K리그 파이널A 최종전은 12월 ___일이에요. (A. 5 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Kimjang para quatro: 199 456 wons",
     "김장비용은 4인 가족 기준 ___원이에요. (A. 199,456 · B. 219,071)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "AAA, dia 1: 5 de dezembro",
     "AAA 첫날은 12월 ___일이에요. (A. 4 · B. 5)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "A", "Kimjang para quatro: 199 456 wons",
     "김장비용은 4인 가족 기준 얼마예요? A. 199,456원 · B. 219,071원 · C. 54,980원", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Uma couve chinesa: 3.969 won",
     "배추 한 포기는 얼마예요? A. 2,038원 · B. 3,969원 · C. 19,025원", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "A pasta de camarão subiu de preço",
     "새우젓 값은 어떻게 됐어요? A. 올랐어요 · B. 내렸어요 · C. 그대로예요", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Vídeo de Natal da Shinsegae até 31 de janeiro de 2027",
     "신세계백화점 크리스마스 영상은 언제까지예요? A. 12월 25일 · B. 내년 1월 31일 · C. 12월 11일", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "Os AAA realizam-se em Kaohsiung",
     "AAA는 어디에서 열려요? A. 대만 가오슝 · B. 서울 · C. 오사카", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "Álbum dos EXO-KASE: 7 canções",
     "EXO-KASE의 앨범에는 노래가 몇 곡 있어요? A. 7곡 · B. 5곡 · C. 10곡", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "O primeiro título do Samsung em 12 anos",
     "삼성의 한국시리즈 우승은 몇 년 만이에요? A. 12년 만 · B. 5년 만 · C. 7년 만", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Respostas do CSAT fixadas a 1 de dezembro às 17h",
     "수능 정답은 몇 시에 확정돼요? A. 오전 10시 · B. 오후 5시 · C. 밤 12시", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("민준이는 청년이에요. 토요일에는 K리그 최종전을 봐요. 일요일에는 AAA 무대를 봐요. 월요일에는 가족과 김장을 도와요. 서울 김장 적기는 11월 30일이에요. 민준이는 크리스마스를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "Minjun vê a final da K League no sábado",
     "민준이는 토요일에 무엇을 해요? A. 김장을 도와요 · B. K리그 최종전을 봐요 · C. 수능을 봐요", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "A", "Minjun vê os AAA no domingo",
     "일요일에 민준이는 무엇을 해요? A. AAA 무대를 봐요 · B. 단풍을 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Minjun ajuda a família a fazer kimchi na segunda-feira",
     "월요일에 민준이는 무엇을 해요? A. 시험을 봐요 · B. 가족과 김장을 도와요 · C. 스키를 타요", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "C", "Melhor dia do kimjang em Seul: 30 de nov.",
     "서울 김장 적기는 언제예요? A. 11월 27일 · B. 12월 2일 · C. 11월 30일", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Formar frases", "저는 토요일에 최종전을 봐요.", "Ordem das palavras: sujeito + tempo + objeto + verbo",
     "저는 / 토요일에 / 최종전을 / 봐요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("A2", "Formar frases", "우리는 김치를 나눠 먹어요.", "Sujeito + objeto + verbo",
     "우리는 / 김치를 / 나눠 먹어요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "민준이는 AAA를 봐요.", "Sujeito + objeto + verbo",
     "민준이는 / AAA를 / 봐요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "수험생은 12월 11일에 성적을 받아요.", "Para a hora de uma ação: 「에」",
     "수험생은 / 12월 11일에 / 성적을 / 받아요 → ___", instr="Formar frases", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Traduzir", "O 5 de dezembro é a final da K League.", "Ver p. 4",
     "12월 5일은 K리그 최종전이에요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("A2", "Traduzir", "Seul garantiu o título antes do fim.", "Ver p. 4",
     "서울이 조기 우승했어요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B1", "Traduzir", "O 11 de dezembro é a abertura do Festival de Inverno de Seul.", "Ver página 3",
     "12월 11일은 서울윈터페스티벌 개막일이에요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B2", "Traduzir", "일요일에는 가족과 김치를 나눠 먹어요.", "Ver a pergunta 134, parte D, página 8",
     "No domingo partilho o kimchi com a minha família. → ___", instr="Traduzir", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Ligar",
            ["최종전", "김장철", "정답", "크리스마스"],
            ["김장을 담그는 계절",
             "리그의 마지막 경기",
             "12월 25일의 축제",
             "12월 1일에 확정되는 것"],
            ["b", "a", "d", "c"],
            ["최종전 = o último jogo da liga b", "김장철 = época do kimjang a", "정답 = as respostas fixadas a 1 de dezembro d", "크리스마스 = a festa de 25 de dezembro c"],
            instr="Palavra e significado")
f.head("G　도서관에서", 21, OLIVE, 5)
f.ex("B1", "Texto com lacunas", "A", "Ver a final da K League no sábado",
     "— 토요일에 무엇을 해요? — ___을 봐요. (A. 최종전 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Melhor dia do kimjang em Seul: 30 de nov.",
     "— 서울 김장 적기는 언제예요? — 11월 ___일이에요. (A. 27 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Respostas do CSAT fixadas a 1 de dezembro",
     "— 수능 정답은 언제 확정돼요? — 12월 ___일에 확정돼요. (A. 1 · B. 11)", size=13.8, gap=0, bw=334)
f.ex("B1", "Texto com lacunas", "B", "Kimjang para quatro: 199 456 wons",
     "— 김장비용은 얼마예요? — ___원이에요. (A. 219,071 · B. 199,456)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Os AAA realizam-se em Kaohsiung",
     "— AAA는 어디에서 열려요? — 대만 ___에서 열려요. (A. 가오슝 · B. 서울)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("12월 첫 주 토요일은 일찍 시작해요. "
          "아침에는 김장김치와 밥을 먹어요. 김장김치가 맛있어요. "
          "점심에는 친구와 만나 따뜻한 음료를 마셔요. "
          "오후에는 백화점 앞 크리스마스 트리를 보러 가요. "
          "불빛이 켜지면 거리가 환해져요. "
          "저녁에는 가족과 함께 파이널B 경기를 봐요. "
          "경기 뒤에는 가족과 따뜻한 차를 마셔요. "
          "밤에는 집에서 AAA 무대를 봐요. "
          "토요일 하루는 바쁘지만 즐거워요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "Escrever", "(tarefa livre — texto modelo abaixo)", f"Texto modelo na seção H desta página ({NCHARS} caracteres)",
     "「12월 첫 주의 하루」에 대해 150~200자로 쓰세요. 최종전, 크리스마스, 김장 중에서 하나를 고르세요.", instr="Escrever", size=13.8, gap=0)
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
