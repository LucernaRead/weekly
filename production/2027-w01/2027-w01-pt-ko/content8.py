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
f.ex("B1", "문장 완성", "A", "포르투갈에서는 1월 4일 월요일에 수업이 다시 시작해요.",
     "As aulas voltam na segunda, ___ de janeiro. (A. 4 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "대통령 취임은 1월 5일 화요일이에요.",
     "A posse do presidente é na terça, ___ de janeiro. (A. 5 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "주현절은 1월 6일 수요일이에요.",
     "O Dia de Reis é na quarta, ___ . (A. 6 · B. 25)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "2학기는 3월 19일까지 이어져요.",
     "O segundo período vai até ___ de março. (A. 19 · B. 4)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "국내 이적 시장 마감은 2월 1일에 닫혀요.",
     "O prazo nacional da janela fecha em ___ de fevereiro. (A. 1º · B. 19)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "유리집은 다섯 곳, 지역마다 하나씩이에요.",
     "As Casas de Vidro são ___ . (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "Copinha에는 20세 이하 팀이 128개 있어요.",
     "A Copinha tem ___ times sub-20. (A. 128 · B. 32)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "리그컵 결승은 9일 토요일 20h15에 열려요.",
     "A final da Taça é às ___ de sábado, 9. (A. 20h15 · B. 11h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "선택", "A", "BBB 27은 1월 11일 월요일에 첫 방송을 해요.",
     "O BBB 27 estreia... A. na segunda, 11 · B. na sexta, 8 · C. no dia 18", size=14.5, gap=0)
f.ex("B1", "선택", "B", "콩을 찾은 사람이 다음 해에 bolo-rei를 가져와요.",
     "Quem encontra a fava... A. ganha um prêmio · B. traz o bolo no ano seguinte · C. canta", size=14.5, gap=0)
f.ex("B1", "선택", "B", "포르투갈의 할인 행사에는 공식 날짜가 없어요.",
     "Os saldos, em Portugal... A. começam no dia 4 · B. não têm data oficial · C. são proibidos", size=14.5, gap=0)
f.ex("B1", "선택", "A", "FC Porto와 Benfica는 5일 화요일 Leiria에서 경기해요.",
     "FC Porto × Benfica é... A. na terça, 5 · B. no sábado, 9 · C. na segunda, 4", size=14.5, gap=0)
f.ex("B1", "선택", "A", "Famalicão은 승부차기로 Braga를 탈락시켰어요.",
     "Quem eliminou o Braga nos penáltis? A. o Famalicão · B. o Sporting · C. o Benfica", size=14.5, gap=0)
f.ex("A2", "선택", "A", "새 최저임금은 R$ 1.743이에요.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "선택", "A", "51,79%는 재선된 대통령이 얻은 유효표 비율이에요.",
     "O número 51,79%, na página 6, mede... A. os votos válidos · B. o salário · C. os saldos", size=14.5, gap=0)
f.ex("B1", "선택", "C", "Dirk Stoop은 1662년 Terreiro do Paço를 그린 화가예요.",
     "Dirk Stoop, na imagem da página 1, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 4, ela voltou ao trabalho depois das festas e viu a Copinha na televisão. Na terça, 5, ela acompanhou a posse do presidente de manhã e, à noite, o Porto × Benfica de Leiria. Na quarta, 6, ela desmontou a árvore de Natal e comeu bolo de reis com a família. Na sexta, 8, ela votou nas Casas de Vidro do BBB. No sábado, 9, ela vai ver a final da Taça da Liga.", 15.5, lh=1.3, split=False)
f.ex("A2", "선택", "B", "Marina는 Recife에 살아요.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "선택", "B", "5일 화요일에 그녀는 취임식과 Porto × Benfica 경기를 봤어요.",
     "Na terça, 5, Marina... A. viajou de avião · B. viu a posse e o jogo · C. foi à escola", size=14.5, gap=0)
f.ex("A2", "선택", "A", "6일 수요일에 그녀는 크리스마스 트리를 치웠어요.",
     "Na quarta, 6, Marina... A. desmontou a árvore · B. foi ao cinema · C. correu uma maratona", size=14.5, gap=0)
f.ex("A2", "선택", "A", "8일 금요일에 그녀는 BBB 유리집 투표를 했어요.",
     "Na sexta, 8, Marina... A. votou nas Casas de Vidro · B. foi a Leiria · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "문장 만들기", "As aulas voltam na segunda.", "주어 + 동사 + 시간",
     "as aulas / voltam / na segunda → ___", instr="문장을 만드세요", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "A posse é na terça, 5.", "주어 + 동사 + 시간",
     "a posse / é / na terça, 5 → ___", instr="문장을 만드세요", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O bolo-rei tem uma fava.", "주어 + 동사 + 목적어",
     "o bolo-rei / tem / uma fava → ___", instr="문장을 만드세요", size=14.5, gap=0)
f.ex("B1", "문장 만들기", "O mercado abre na segunda.", "주어 + 동사 + 시간",
     "o mercado / abre / na segunda → ___", instr="문장을 만드세요", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "바꿔 쓰기", "As aulas voltaram na segunda.", "과거형에서는 «voltam»이 «voltaram»이 돼요.",
     "As aulas voltam na segunda. → No passado: ___", instr="바꿔 쓰세요", size=14.5, gap=0)
f.ex("B1", "바꿔 쓰기", "«Jumanji» vai estrear na quinta.", "가까운 미래에는 «vai + 부정사»를 써요.",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="바꿔 쓰세요", size=14.5, gap=0)
f.ex("B1", "바꿔 쓰기", "O Famalicão eliminou o Braga.", "과거형에서는 «elimina»가 «eliminou»가 돼요.",
     "O Famalicão elimina o Braga. → No passado: ___", instr="바꿔 쓰세요", size=14.5, gap=0)
f.ex("B2", "바꿔 쓰기", "As aulas voltarão em fevereiro.", "미래형에서는 «voltam»이 «voltarão»이 돼요.",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="바꿔 쓰세요", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "어휘",
            ["o recomeço", "a posse", "a fava", "o rumor"],
            ["o início oficial de um cargo",
             "começar outra vez, depois da pausa",
             "a notícia ainda sem confirmação",
             "o feijão seco escondido no bolo-rei"],
            ["b", "a", "d", "c"],
            ["recomeço = 쉬는 기간 뒤에 다시 시작하기 (b)", "posse = 임기가 공식적으로 시작되는 취임 (a)", "fava = bolo-rei 안에 숨긴 마른 콩 (d)", "rumor = 아직 확인되지 않은 소식 (c)"],
            instr="단어와 뜻을 연결하세요")
f.head("G　NO RECOMEÇO", 22, OLIVE, 5)
f.ex("B1", "문장 완성", "A", "«Bom recomeço»는 이번 주의 인사말이에요.",
     "— Bom ___! (A. recomeço · B. feriado)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "수업은 4일 월요일에 다시 시작해요.",
     "— As aulas voltam na ___? (A. segunda, 4 · B. sexta, 1º)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "취임은 1월 5일이에요.",
     "— A posse é no dia ___? (A. 5 de janeiro · B. 1º de janeiro)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "리그컵 준결승 표는 16~26유로이고 결승 표는 21유로부터예요.",
     "— Os bilhetes das meias-finais custam de ___ euros? (A. 16 a 26 · B. 100 a 200)", size=14.5, gap=0)
f.ex("B1", "문장 완성", "A", "«Obrigado» = 고마워요.",
     "— Bom recomeço! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querida amiga, o meu recomeço é na segunda. "
          "Voltei às aulas com a mochila cheia e vi os saldos na rua da escola. "
          "Na terça, acompanhei a posse na televisão e, à noite, o Porto contra o Benfica. "
          "Na quarta, comi bolo-rei com a família e desmontei a árvore de Natal. "
          "Na sexta, votei nas Casas de Vidro e, no sábado, vou ver a final da Taça. "
          "Te desejo um bom recomeço, com saúde, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])
f.bridge(f"열린 문제예요(정답이 하나만 있지 않아요). 모범 답안은 {NWORDS}단어이고 아래에 있어요.")
f.ex("B1", "작문", "모범 답안은 위", f"모범 답안은 위 ({NWORDS}단어)",
     "«O meu recomeço de janeiro» ou «A minha volta às aulas». Escreva 80–100 palavras: um cartão para um amigo, contando a sua semana (a escola ou o trabalho, a festa, os planos).", instr="작문", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "1927년에서 1933년 사이의 리우 Copacabana예요. 1월이면 해변은 브라질의 여름방학을 맞아요.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　모든 정답을 면별로 모았어요 — 문제 번호를 찾으세요", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "문제마다 짧은 해설이 있어요. ✓는 열린 문제 표시예요.", 19.5, "sans", False, GREY, anchor="end")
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
