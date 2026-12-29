# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-pt/svg"
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("시험과 답　Exame e respostas", "Lucerna", "제8면　이번 주의 큰 시험 + 모든 답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　이번 주 연표", 21, OLIVE, 5)
f.ex("B1", "Completar o texto", "A", "A candidatura começa a 4 jan.",
     "정시 원서접수는 1월 ___일에 시작해요. (A. 4 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "Samsung a 5 jan.",
     "삼성전자 발표는 1월 ___일 낮이에요. (A. 5 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "B", "Sohan na noite de 5 jan.",
     "소한은 1월 ___일 밤에 들어요. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "LG na madrugada de 6 jan.",
     "LG전자 발표는 1월 ___일 새벽이에요. (A. 6 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "A candidatura fecha a 7 jan.",
     "정시 원서접수는 1월 ___일까지예요. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "Hongcheon/Pyeongchang 8 jan.",
     "홍천·평창 얼음축제는 1월 ___일에 열려요. (A. 8 · B. 9)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "Hwacheon: 9 jan.",
     "화천 얼음축제는 1월 ___일 토요일이에요. (A. 9 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "Golden Disc, dia dois: 10 jan.",
     "골든디스크 둘째 날은 1월 ___일이에요. (A. 10 · B. 9)", size=13.8, gap=0)
f.head("B　일반 문제", 21, OLIVE, 5)
f.ex("A2", "Múltipla escolha", "A", "O dia 9 jan. é sábado",
     "1월 9일은 무슨 요일이에요? A. 토요일 · B. 금요일 · C. 일요일", size=13.8, gap=0)
f.ex("B1", "Múltipla escolha", "B", "Golden Disc: 22 grupos no total",
     "골든디스크 출연은 몇 팀이에요? A. 11팀 · B. 22팀 · C. 41팀", size=13.8, gap=0)
f.ex("B1", "Múltipla escolha", "A", "Pesca no gelo em Hwacheon: 25.000 won",
     "화천 얼음낚시는 얼마예요? A. 25,000원 · B. 20,000원 · C. 15,000원", size=13.8, gap=0)
f.ex("B1", "Múltipla escolha", "A", "Pagamento antecipado: desconto aprox. 4,58 %",
     "자동차세 연납 할인은 약 몇 %예요? A. 4.58% · B. 5% · C. 1.25%", size=13.8, gap=0)
f.ex("B1", "Múltipla escolha", "A", "Seollal a 7 fev.",
     "2027년 설날은 언제예요? A. 2월 7일 · B. 1월 5일 · C. 1월 20일", size=13.8, gap=0)
f.ex("B1", "Múltipla escolha", "B", "Planos pequenos, registo diário",
     "새해 계획은 어떻게 세워요? A. 크게 · B. 작게 · C. 세우지 않아요", size=13.8, gap=0)
f.ex("B1", "Múltipla escolha", "A", "Gwanghwamun termina a 10 jan.",
     "광화문 빛축제는 언제 끝나요? A. 1월 10일 · B. 1월 31일 · C. 1월 8일", size=13.8, gap=0)
f.ex("B1", "Múltipla escolha", "B", "Sohan significa frio menor",
     "소한은 무슨 뜻이에요? A. 큰 추위 · B. 작은 추위 · C. 첫 눈", size=13.8, gap=0)
f.head("C　읽고 답하기", 21, OLIVE, 5)
f.para("서연이는 청년이에요. 월요일에는 정시 원서를 확인해요. 화요일 낮에는 삼성전자 발표를 봐요. 금요일에는 홍천 얼음축제에 가요. 토요일 저녁에는 골든디스크를 봐요. 서연이는 겨울 축제를 좋아해요.", 15, lh=1.3, split=False)
f.ex("A2", "Múltipla escolha", "A", "Seoyeon revê a candidatura na segunda-feira",
     "서연이는 월요일에 무엇을 해요? A. 정시 원서를 확인해요 · B. 스키를 타요 · C. 떡국을 먹어요", size=13.8, gap=0)
f.ex("A2", "Múltipla escolha", "B", "Terça ao meio-dia, apresentação da Samsung",
     "화요일 낮에 서연이는 무엇을 해요? A. 얼음낚시를 해요 · B. 삼성전자 발표를 봐요 · C. 학교에 가요", size=13.8, gap=0)
f.ex("A2", "Múltipla escolha", "A", "Sexta ao festival de gelo de Hongcheon",
     "금요일에 서연이는 어디에 가요? A. 홍천 얼음축제 · B. 하노이 · C. 광화문", size=13.8, gap=0)
f.ex("B1", "Múltipla escolha", "B", "Sábado à noite, Golden Disc",
     "토요일 저녁에 서연이는 무엇을 해요? A. 원서를 내요 · B. 골든디스크를 봐요 · C. 자동차세를 내요", size=13.8, gap=0)
f.head("D　문장 만들기", 21, OLIVE, 5)
f.ex("A2", "Construir frases", "저는 토요일에 얼음축제에 가요.", "Ordem: sujeito + tempo + lugar + verbo",
     "저는 / 토요일에 / 얼음축제에 / 가요 → ___", instr="Construir frases", size=13.8, gap=0)
f.ex("A2", "Construir frases", "우리는 일요일에 빛축제를 봐요.", "Ordem: sujeito + tempo + objeto + verbo",
     "우리는 / 일요일에 / 빛축제를 / 봐요 → ___", instr="Construir frases", size=13.8, gap=0)
f.ex("B1", "Construir frases", "서연이는 화요일에 발표를 봐요.", "Ordem: sujeito + tempo + objeto + verbo",
     "서연이는 / 화요일에 / 발표를 / 봐요 → ___", instr="Construir frases", size=13.8, gap=0)
f.ex("B1", "Construir frases", "축제는 금요일부터 일요일까지예요.", "Período: -부터 -까지",
     "축제는 / 금요일부터 / 일요일까지예요 → ___", instr="Construir frases", size=13.8, gap=0)
f.head("E　번역", 21, OLIVE, 5)
f.ex("A2", "Traduzir", "Na sexta-feira, 8 de janeiro, inauguram-se os festivais de gelo de Hongcheon e Pyeongchang.", "Ver pág. 1",
     "1월 8일 금요일, 홍천과 평창의 얼음축제가 열려요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("A2", "Traduzir", "O festival de gelo de Hwacheon inaugura-se a 9 de janeiro.", "Ver pág. 2",
     "화천 얼음축제는 1월 9일에 열려요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B1", "Traduzir", "No inverno, o desporto indoor é popular.", "Ver pág. 4",
     "겨울에는 실내 스포츠가 인기예요. → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B2", "Traduzir", "축제는 금요일부터 일요일까지예요.", "Frase da pág. 7",
     "O festival dura de sexta a domingo. → ___", instr="Traduzir", size=13.8, gap=0)
f.head("F　이번 주의 말", 21, OLIVE, 5)
f.match_set("B2", "Emparelhar",
            ["얼음낚시", "소한", "골든디스크", "연납"],
            ["1월 미리 내면 아끼는 제도예요",
             "언 강에서 물고기를 잡아요",
             "1월 5일 밤에 드는 절기예요",
             "1월 9일과 10일 하노이에서 열려요"],
            ["b", "c", "d", "a"],
            ["얼음낚시=pescar sobre o rio gelado, b", "소한=termo solar na noite de 5 jan., c", "골든디스크=9–10 jan. em Hanói, d", "연납=pagar em jan. por antecipação poupa, a"],
            instr="Emparelha os pares")
f.head("G　학교에서", 21, OLIVE, 5)
f.ex("B1", "Completar o texto", "A", "Sábado ao festival de gelo",
     "— 토요일에 어디에 가요? — ___에 가요. (A. 얼음축제 · B. 떡국)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "Sohan a 5 jan.",
     "— 소한은 언제예요? — 1월 ___일 밤이에요. (A. 5 · B. 20)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "Golden Disc: 22 grupos",
     "— 골든디스크에는 몇 팀이 나와요? — ___팀이에요. (A. 22 · B. 41)", size=13.8, gap=0, bw=334)
f.ex("B1", "Completar o texto", "A", "Hwacheon no sábado",
     "— 화천 얼음축제는 무슨 요일이에요? — ___이에요. (A. 토요일 · B. 금요일)", size=13.8, gap=0)
f.ex("B1", "Completar o texto", "A", "Seollal: quatro dias de folga",
     "— 설 연휴는 며칠이에요? — ___일이에요. (A. 4 · B. 3)", size=13.8, gap=0, bw=354)
f.head("H　써 보기", 21, OLIVE, 5)
MODELO = ("토요일 아침에 화천 얼음축제에 가고 싶어요. "
          "따뜻한 옷과 장갑, 모자를 챙겨요. "
          "얼음 위에 구멍을 뚫고 물고기를 잡아요. "
          "점심에는 따뜻한 음식을 먹고 이야기를 나눠요. "
          "저녁에는 집에서 골든디스크를 봐요. "
          "일요일에는 광화문 빛축제 마지막 날을 봐요. "
          "겨울 축제는 춥지만 즐거워요. 올해는 매일 한국어로 두 문장 쓰고 싶어요. 작은 계획부터 천천히 지켜 가고 싶어요.")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"쓰기 문제예요 (정답은 하나가 아니에요). 아래에 {NCHARS}자의 예가 있어요.")
f.ex("B1", "Redação", "(tarefa aberta, modelo abaixo)", f"Modelo na secção H ({NCHARS} caracteres)",
     "「나의 겨울 축제 계획」에 대해 150~200자로 쓰세요. 얼음축제, 빛축제, 골든디스크 중에서 하나를 고르세요.", instr="Redação", size=13.8, gap=0)
f.para("예: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

pix, piy = COLX[3], f.y + 16
image(p, "ski.jpg", pix, piy, CW, 220)
cy8 = caption(p, pix, piy + 220, CW,
        "용평리조트의 스키 슬로프. 겨울 스포츠의 계절이에요. 2013년 3월에 찍은 사진이에요.",
        "사진: Kalatpadai — CC0 (Wikimedia Commons) · 자료 사진")
print("P8 photo ends", cy8, "flow ended col", f.ci, "y", f.y)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "답　Respostas — por páginas, procura o número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Uma nota em português por exercício　✓ = texto modelo", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제{pg}면 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redação":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, "sans", False, INK, 1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-siheom.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
