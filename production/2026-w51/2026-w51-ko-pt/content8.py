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
f.ex("B1", "Texto com lacunas", "A", "O ciberataque à LG foi confirmado a 6 de dezembro.",
     "LG 사이버 공격은 12월 ___일에 확인됐어요. (A. 6 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Episódio 4 de «O Segundo Sinal» a 14 de dezembro.",
     "'두번째 시그널' 4회는 12월 ___일에 방송돼요. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "B", "Lista curta do Óscar a 15 de dezembro, hora local.",
     "오스카 예비후보 발표는 현지시간 12월 ___일이에요. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Dois filmes estreiam a 16 de dezembro.",
     "영화 두 편은 12월 ___일에 개봉해요. (A. 16 · B. 18)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "A pista de gelo abre a 18 de dezembro.",
     "스케이트장은 12월 ___일에 문을 열어요. (A. 18 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "A prévia do acerto termina a 18 de dezembro.",
     "연말정산 미리보기는 12월 ___일에 끝나요. (A. 18 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "O evento de Dongji em Unhyeongung é a 19 de dezembro.",
     "운현궁 동지 행사는 12월 ___일에 열려요. (A. 19 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "O concurso do sono de inverno é a 20 de dezembro.",
     "겨울잠자기대회는 12월 ___일에 열려요. (A. 20 · B. 19)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "A", "A taxa de gripe é de 48,2 por mil.",
     "독감 의사환자 분율은 1,000명당 몇 명이에요? A. 48.2명 · B. 12.9명 · C. 100.5명", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "A LG tem 15 fábricas.",
     "LG 생산시설은 모두 몇 곳이에요? A. 7곳 · B. 15곳 · C. 8곳", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "O Seul tem 74 pontos.",
     "FC서울의 승점은 몇 점이에요? A. 74점 · B. 59점 · C. 57점", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "O MVP é Lee Dong-gyeong.",
     "MVP는 누구예요? A. 이동경 · B. 손정범 · C. 야고", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "«Love Is Blind» saiu a 3 de dezembro.",
     "'Love Is Blind'는 언제 공개됐어요? A. 12월 3일 · B. 12월 6일 · C. 12월 14일", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "O SBS Gayo Daejeon tem 44 atuações.",
     "SBS 가요대전 출연은 몇 팀이에요? A. 30팀 · B. 44팀 · C. 14팀", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "O orçamento de 2027 é de 825 biliões de won.",
     "2027년도 예산안은 얼마예요? A. 825조 원 · B. 1,216억 달러 · C. 4조 1,000억 원", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "O recurso do caso do drone deu 23 anos.",
     "항소심 선고는 징역 몇 년이에요? A. 30년 · B. 23년 · C. 25년", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("하은이는 청년이에요. 금요일에는 스케이트장에 가요. 토요일에는 운현궁 동지 행사에 가요. 일요일에는 집에서 '두번째 시그널'을 봐요. 월요일에는 학교에서 방학 계획을 세워요. 하은이는 크리스마스를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "A", "A Ha-eun vai à pista de gelo na sexta-feira.",
     "하은이는 금요일에 무엇을 해요? A. 스케이트장에 가요 · B. 김장을 해요 · C. 스키를 타요", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Ela vai ao evento de Dongji em Unhyeongung no sábado.",
     "토요일에 하은이는 무엇을 해요? A. AAA를 봐요 · B. 운현궁 동지 행사에 가요 · C. 시험을 봐요", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "A", "Ela vê «O Segundo Sinal» no domingo.",
     "일요일에 하은이는 무엇을 해요? A. '두번째 시그널'을 봐요 · B. 단풍을 봐요 · C. 김치를 담가요", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Ela faz o plano das férias de inverno na escola, 2.ª feira.",
     "월요일에 하은이는 무엇을 해요? A. 시험을 봐요 · B. 방학 계획을 세워요 · C. 스키를 타요", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Formar frases", "저는 금요일에 스케이트장에 가요.", "Ordem: sujeito + tempo + lugar + verbo",
     "저는 / 금요일에 / 스케이트장에 / 가요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("A2", "Formar frases", "우리는 토요일에 동지 행사에 가요.", "Ordem: sujeito + tempo + lugar + verbo",
     "우리는 / 토요일에 / 동지 행사에 / 가요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "하은이는 일요일에 드라마를 봐요.", "Ordem: sujeito + tempo + objeto + verbo",
     "하은이는 / 일요일에 / 드라마를 / 봐요 → ___", instr="Formar frases", size=13.8, gap=0)
f.ex("B1", "Formar frases", "학생은 12월 18일에 스케이트장을 타요.", "Use-se 「에」 para a hora da ação",
     "학생은 / 12월 18일에 / 스케이트장을 / 타요 → ___", instr="Formar frases", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Traduzir", "6 de dezembro é domingo.", "Cf. página 1.",
     "12월 6일은 일요일이에요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("A2", "Traduzir", "A taxa de gripe é 48,2.", "Cf. página 2.",
     "독감 의사환자 분율은 48.2명이에요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B1", "Traduzir", "Os dois filmes estreiam no mesmo dia.", "Cf. página 3.",
     "영화 두 편이 같은 날 개봉해요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B2", "Traduzir", "토요일에는 가족과 동지 행사에 가요.", "Ver P8, secção C, n.º 130.",
     "No sábado, vou à festa de Dongji com a minha família. → ___", instr="Traduzir", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Ligar as palavras",
            ["재가동", "독감", "스케이트장", "컴백"],
            ["12월 18일에 문을 열어요",
             "생산이 다시 시작되는 일이에요",
             "새 노래가 나오는 일이에요",
             "의사환자 분율이 48.2명이에요"],
            ["b", "d", "a", "c"],
            ["재가동 = recomeço da produção b", "독감 = taxa de gripe 48,2 d", "스케이트장 = abre a 18 de dezembro a", "컴백 = lançamento de música nova c"],
            instr="Ligar as palavras")
f.head("G　학교에서", 21, OLIVE, 5)
f.ex("B1", "Texto com lacunas", "A", "Ir à pista de gelo na sexta-feira.",
     "— 금요일에 무엇을 해요? — ___에 가요. (A. 스케이트장 · B. 수능)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "A taxa de gripe é de 48,2 por mil.",
     "— 독감 의사환자 분율은 몇 명이에요? — 1,000명당 ___명이에요. (A. 48.2 · B. 12.9)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "Dois filmes estreiam a 16 de dezembro.",
     "— 영화 두 편은 언제 개봉해요? — 12월 ___일에 개봉해요. (A. 16 · B. 18)", size=13.8, gap=0, bw=334)
f.ex("B1", "Texto com lacunas", "A", "«Love Is Blind» saiu a 3 de dezembro.",
     "— 'Love Is Blind'는 언제 공개됐어요? — 12월 ___일에 공개됐어요. (A. 3 · B. 14)", size=13.8, gap=0)
f.ex("B1", "Texto com lacunas", "A", "A pista de gelo abre a 18 de dezembro.",
     "— 스케이트장은 언제 문을 열어요? — 12월 ___일에 문을 열어요. (A. 18 · B. 11)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("12월 18일 금요일은 일찍 시작해요. "
          "아침에는 학교에서 수업을 들어요. 수업이 끝나면 친구와 만나 따뜻한 음료를 마셔요. "
          "친구와 이야기하니 마음이 가벼워요. "
          "오후에는 가족과 함께 서울광장 스케이트장에 가요. 얼음 위에서 천천히 타요. "
          "저녁에는 집에서 따뜻한 차를 마시며 쉬어요. "
          "밤에는 '두번째 시그널'을 봐요. "
          "금요일 하루는 바쁘지만 즐거워요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Isto é um exercício de escrita (não há uma única resposta certa). Abaixo está um exemplo de {NCHARS} caracteres.")
f.ex("B1", "Escrever", "(pergunta aberta, ver o modelo abaixo)", f"Ver o modelo na secção H desta página ({NCHARS} caracteres)",
     "「12월 18일 금요일, 나의 하루」에 대해 150~200자로 쓰세요. 독감, 축제, 스케이트 중에서 하나를 고르세요.", instr="Escrever", size=13.8, gap=0)
f.para("예: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- P8 photo (P8 gets a PD image) ----
pix, piy = COLX[3], f.y + 16
image(p, "ski.jpg", pix, piy, CW, 220)
cy8 = caption(p, pix, piy + 220, CW,
        "용평리조트의 스키 슬로프. 스키 시즌이 시작됐어요. 2013년 3월에 찍은 사진이에요.",
        "사진: Kalatpadai — CC0 (Wikimedia Commons) · 자료 사진")
print("P8 photo ends", cy8, "flow ended col", f.ci, "y", f.y)

# ================= 답 =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "답　Chave de respostas — por página; procure o número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Uma nota breve em português por item　✓ marca a redação", 19.5, "sans", False, GREY, anchor="end")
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
