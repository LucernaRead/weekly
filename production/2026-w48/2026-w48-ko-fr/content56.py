# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Jeunesse", "Lucerna", "레벨 B1　수능이 끝난 뒤의 일주일　La semaine après le CSAT")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("수능이 끝난 뒤 — 공연을 보고, 한능검을 준비해요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("수능이 끝나면 수험생의 마음이 가벼워져요. 시험이 끝난 뒤에는 친구와 이야기를 나누고, 맛있는 것을 먹어요. 공연을 보는 것도 좋아요. 서울어텀페스타는 11월 29일까지 열려요. 수험생을 위한 공연 할인도 있어요. 성적은 12월 11일 금요일에 나와요. 결과가 나올 때까지는 푹 쉬는 것이 좋아요.")
f.para("수능이 끝난 뒤에도 공부하는 사람이 있어요. 토요일 11월 28일에는 한능검 시험이 있어요. 한국사능력검정시험이에요. 이번 시험은 심화만 봐요. 50문항에 100점 만점, 시간은 80분이에요. 수험표는 11월 24일 오전 10시부터 받을 수 있어요. 시험장 변경은 11월 20일 오후 5시까지예요.", w=414)
f.para("한능검을 준비할 때는 기출문제를 풀어 보는 것이 좋아요. 국사편찬위원회 누리집에서 지난 회차 문제를 볼 수 있어요. 시대별로 정리해서 공부하면 좋아요. 80분 동안 50문항을 풀어야 해요. 시간 배분 연습도 필요해요.")
f.gloss("가벼워지다 = se sentir plus léger · 푹 = bien · 기출문제 = annales · 배분 = répartition")
f.box("이번 주 청년 숫자　Chiffres jeunesse", [
    ("551,864명 — 올해 수험생 (지난해보다 2,310명 감소)", "serif", False, INK, 20.5, 1.4),
    ("11월 28일 — 한능검 시험일 (토요일 오전 10시)", "serif", False, INK, 20.5, 1.4),
    ("12월 11일 — 수능 성적과 한능검 결과 발표일", "serif", False, INK, 20.5, 1.4),
    ("73일 — 서울어텀페스타가 열린 기간 (9월 18일~11월 29일)", "serif", False, INK, 20.5, 1.4, 338),
])
f.head("수능이 끝나면", 25)
f.para("수능이 끝나면 수험생의 마음이 가벼워져요. 시험이 끝난 오후에는 친구와 이야기를 나누고, 맛있는 것을 먹어요. 공연장에서 가을을 보내는 것도 좋아요. 클래식과 연극, 뮤지컬이 수험생을 기다려요.")
f.gloss("기다리다 = attendre · 마음 = sentiments")
f.head("김장철, 청년의 손길", 25)
f.para("11월 30일은 서울 김장 적기예요. 김장을 담글 때는 가족과 함께 해요. 청년의 손길도 필요해요. 배추를 나르고 양념을 버무리면 김장이 빨리 끝나요. 김장을 나누는 마음은 청년의 마음과 같아요.")
f.gloss("손길 = coup de main · 나르다 = porter · 버무리다 = mélanger")
f.head("성적이 나올 때까지", 25)
f.para("수능 성적은 12월 11일 금요일에 나와요. 한능검 결과도 같은 날 오전 10시에 나와요. 결과가 나올 때까지는 푹 쉬는 것이 좋아요. 밤늦게까지 공부하면 아침에 피곤해져요.")
f.para("아침밥은 꼭 먹어요. 밥을 먹어야 머리가 잘 돌아가요. 너무 많이 먹으면 졸려요. 평소 먹던 대로 먹는 것이 좋아요.")
f.gloss("피곤하다 = fatigué · 졸리다 = somnolent · 평소 = d'habitude")
f.end_report()

# col 3: study image + 당신
ix = COLX[3]
image(p, "study.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "도서관에서 공부하는 학생들. 한능검을 준비하는 학생도 있어요.",
              "사진: Gary Todd — CC0 (Wikimedia Commons) · 자료 사진")
ey3 = cy3 + 24
etvous = "당신은? 수능이 끝난 뒤에 가장 하고 싶은 일은 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous ? Que voudriez-vous faire par-dessus tout après le CSAT ? Écrivez deux phrases en coréen et envoyez-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et vous ? Que voudriez-vous faire par-dessus tout après le CSAT ? Écrivez deux phrases en coréen et envoyez-les-nous.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Exercices p. 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses p. 8　Les niveaux peuvent se mélanger ; cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("5면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Choix multiple", "A", "L'examen d'histoire, c'est le samedi 28 nov.",
     "한능검 시험은 언제예요? A. 11월 28일 · B. 11월 24일 · C. 12월 11일", size=20, gap=7)
e.ex("B1", "Choix multiple", "B", "L’examen d’histoire : 50 questions en 80 minutes",
     "한능검은 몇 분 동안 몇 문항을 풀어요? A. 70분 40문항 · B. 80분 50문항 · C. 90분 60문항", size=20, gap=7)
e.ex("B1", "Choix multiple", "A", "Candidats cette année : 551 864",
     "올해 수험생은 몇 명이에요? A. 551,864명 · B. 1,312명 · C. 2,310명", size=20, gap=7)
e.ex("B1", "Choix multiple", "B", "Les résultats sortent le vendredi 11 déc.",
     "수능 성적은 언제 나와요? A. 11월 28일 · B. 12월 11일 · C. 11월 24일", size=20, gap=7)
e.ex("B1", "Choix multiple", "A", "Meilleur jour du kimjang à Séoul : 30 nov.",
     "서울 김장 적기는 언제예요? A. 11월 30일 · B. 11월 27일 · C. 12월 2일", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Compléter", "한능검", "L'examen d'histoire, c'est le 28 nov.",
     "11월 28일 ___ 시험이 있어요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "수험표", "Convocations à retirer dès le 24 nov.",
     "한능검 ___는 11월 24일부터 받을 수 있어요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "2,310", "2 310 candidats de moins que l'an dernier",
     "올해 수험생은 지난해보다 ___명 줄었어요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "성적", "Les résultats sortent le 11 déc.",
     "___은 12월 11일 금요일에 나와요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "73", "Le Seoul Autumn Festa a duré 73 jours",
     "서울어텀페스타는 ___일간 열렸어요.", instr="Compléter", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("5면의 숫자로 답하세요.")
e.ex("B1", "Compléter", "551,864", "Candidats cette année : 551 864",
     "올해 수험생은 ___명이에요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "50", "L’examen d’histoire a 50 questions",
     "한능검은 ___문항이에요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "80", "L’examen d’histoire dure 80 minutes",
     "한능검 시험 시간은 ___분이에요.", instr="Compléter", size=20, gap=7, bw=354)
e.ex("B1", "Compléter", "20", "Changement de centre jusqu’au 20 nov., 17 h",
     "한능검 시험장 변경은 11월 ___일 오후 5시까지예요.", instr="Compléter", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("말을 바른 순서로 놓아 문장을 만드세요.")
e.ex("B1", "Faire des phrases", "수험생은 열심히 공부해요.", "Ordre des mots : sujet + adverbe + verbe",
     "수험생은 / 열심히 / 공부해요 → ___", instr="Faire des phrases", size=20, gap=7)
e.ex("B1", "Faire des phrases", "우리는 수험생을 응원해요.", "Sujet + objet + verbe",
     "우리는 / 수험생을 / 응원해요 → ___", instr="Faire des phrases", size=20, gap=7)
e.ex("B1", "Faire des phrases", "한능검은 11월 28일에 있어요.", "L'examen d'histoire, c'est le 28 nov.",
     "한능검은 / 11월 28일에 / 있어요 → ___", instr="Faire des phrases", size=20, gap=7)
e.ex("B1", "Faire des phrases", "친구는 김치를 나눠 줘요.", "Un ami partage le kimchi",
     "친구는 / 김치를 / 나눠 줘요 → ___", instr="Faire des phrases", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Lecture approfondie", "Lucerna", "레벨 B2　공정한 시험을 지키는 법　Protéger l’équité des examens")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("공정한 시험을 지키는 법 — 스마트안경과 수능", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("2026년 11월 15일, 세무사 시험 수석 합격자가 스스로 부정행위를 했다고 밝혔어요. 생성형 AI와 전자기기를 썼다고 해요. 소식이 전해진 뒤, 수능을 미뤄 달라는 글이 한국교육과정평가원 게시판에 올라왔어요. 정부는 수능 날짜를 바꾸지 않고 11월 19일에 시험을 치르기로 했어요. 시험의 공정성이 국민의 신뢰와 직결된다는 것이 이유예요.", w=404)
f.para("교육부에 따르면, 수능 시험장에서 스마트안경을 착용만 해도 시험에 활용한 것으로 간주해요. 시험이 무효가 되고, 다음 해 수능 응시 자격도 박탈돼요. 휴대전화와 스마트워치, 블루투스 이어폰도 시험장 반입 금지 물품이에요. 수능 당일 전국 1,312곳 시험장에는 스마트안경 여부를 판단하는 전담 요원이 적어도 1명씩 배치돼요.")
f.para("부정행위는 수능만의 문제가 아니에요. 연세대 논술시험과 서울시립대 논술시험에서도 AI 스마트안경을 이용한 부정행위가 적발됐어요. 연세대는 해당 응시자를 불합격 처리하고 2028학년도 수시모집 응시 자격을 정지하기로 했어요. 서울시립대는 3년간 대학 입학시험 응시를 제한했어요.")
f.para("2017년에는 포항 지진 때문에 수능이 일주일 연기된 적이 있어요. 2017년 11월 15일 지진이 나자 다음 날 예정됐던 수능이 11월 23일로 미뤄졌어요. 이번에는 정부가 열감지카메라 등 가용 수단을 총동원해 11월 19일 시험을 지키기로 했어요. 11월 15일에는 청와대에서 긴급대책회의가 열렸어요.")
f.gloss("공정성 = équité · 간주하다 = jugé · 박탈되다 = retiré · 총동원 = mobilisation")
f.head("연기된 수능, 지킨 수능", 25)
f.para("수능을 미루면 대입 일정 전체가 흔들려요. 대학별 논술과 면접, 정시모집, 성적 통지까지 모두 영향을 받아요. 그래서 시험을 미루는 일은 쉽게 정할 수 없어요. 결과가 나오면 그때 전해요.", w=374)
f.gloss("흔들리다 = vaciller · 영향 = effet")
f.head("뉴스의 날짜 찾기", 25)
f.para("뉴스를 읽을 때는 제목보다 날짜를 먼저 봐요. 날짜가 있는 뉴스가 믿을 수 있어요.", w=374)
f.para("'예정'과 '확정'도 나눠야 해요. 예정은 아직 정해지지 않은 일, 확정은 정해진 일이에요. 예정된 일을 확정된 일처럼 읽으면 안 돼요.")
f.gloss("예정 = prévu · 확정 = confirmé · 믿다 = croire")
f.end_report()

# ---- comparison table (cols 0-2) ----
ty = 1210
p.text(MX, ty + 26, "무슨 일이 있었는지, 한눈에 보기　Ce qui s’est passé, en un coup d’œil", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ty + 40, OLIVE, 2)
rows = [
    ("구분", "무슨 일이 있었어요", "언제 · 어떻게 됐어요"),
    ("세무사 시험", "수석 합격자가 AI 부정행위를 밝혔어요", "11월 15일, 합격증 효력 정지 논의"),
    ("대학 논술", "연세대·서울시립대에서 적발됐어요", "불합격·응시 자격 정지"),
    ("수능", "연기 요구가 나왔어요", "11월 19일 시행 예정, 요원 배치"),
]
tw = [300, 512, 511.5]
yy = ty + 58
for r, (c0, c1, c2) in enumerate(rows):
    x0 = MX
    for j, cell in enumerate((c0, c1, c2)):
        hdr = (r == 0)
        p.rect(x0, yy, tw[j], 52, fill=CLOTH if hdr else (BOX if r % 2 else PAPER), stroke=LINE, sw=1.1)
        p.text(x0 + 18, yy + 35, cell, 21 if not hdr else 20, "sans" if hdr else "serif", hdr,
               ONCLOTH if hdr else INK)
        x0 += tw[j]
    yy += 52
p.para(MX, yy + 30, "표의 자료: 교육부·청와대 발표 (11월 15일) — 날짜를 먼저 보세요.", 19.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: how-to-read boxes (no image on P6)
ix = COLX[3]
howto = ["① 날짜를 봐요", "② 기준을 봐요", "③ 결과를 봐요"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in howto) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "수능 뉴스 읽는 법", 24, "sans", True, OLIVE)
yy3 += 52
for t in howto:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
dy3 = sy3 + sh + 26
dlist = ["D-5 — 11월 23일", "D-데이 — 11월 28일", "김장 적기 — 11월 30일", "성적 — 12월 11일"]
sh2 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in dlist) + 32
p.rect(ix, dy3, CW, sh2, fill="#f0eee5")
yy3 = dy3 + 16
p.text(ix + 22, yy3 + 26, "이번 주의 날짜", 24, "sans", True, OLIVE)
yy3 += 52
for t in dlist:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", dy3 + sh2)

# ---- P6 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Exercices p. 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses p. 8　Les niveaux peuvent se mélanger ; cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　표 읽기", 25)
e.glossline("6면의 표를 보고 맞는 답을 고르세요.")
e.ex("B2", "Choix multiple", "B", "Le major de l’examen fiscal a avoué sa tricherie le 15 nov.",
     "세무사 시험 소식이 나온 날은 언제예요? A. 11월 19일 · B. 11월 15일 · C. 11월 28일", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "Le CSAT a lieu le 19 nov.",
     "수능은 언제 치러져요? A. 11월 19일 · B. 11월 23일 · C. 12월 11일", size=20, gap=7)
e.ex("B2", "Choix multiple", "B", "Au moins 1 surveillant par centre",
     "시험장마다 전담 요원이 몇 명씩 배치돼요? A. 0명 · B. 적어도 1명 · C. 10명", size=20, gap=7)
e.ex("B2", "Choix multiple", "C", "Le séisme de Pohang en 2017 a repoussé le CSAT d’une semaine",
     "2017년 수능은 왜 미뤄졌어요? A. AI 부정행위 · B. 폭설 · C. 포항 지진", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "Tricherie aux lunettes connectées découverte à l’examen de dissertation de Yonsei",
     "어느 대학 논술시험에서 부정행위가 적발됐어요? A. 연세대 · B. 서울대 · C. 고려대", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("6면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B2", "Choix multiple", "A", "Porter des lunettes connectées, c’est déjà tricher",
     "스마트안경을 착용만 하면 어떻게 돼요? A. 시험에 활용한 것으로 간주돼요 · B. 괜찮아요 · C. 경고만 받아요", size=20, gap=7)
e.ex("B2", "Choix multiple", "B", "Examen annulé, admissibilité perdue pour l’an prochain",
     "부정행위를 하면 어떻게 돼요? A. 점수만 깎여요 · B. 시험 무효 + 다음 해 응시 자격 박탈 · C. 다시 볼 수 있어요", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "1 312 centres d’examen dans tout le pays",
     "수능 시험장은 전국에 몇 곳이에요? A. 1,312곳 · B. 551,864곳 · C. 85곳", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "Les résultats sortent le 11 déc.",
     "수능 성적은 언제 나와요? A. 12월 11일 · B. 11월 19일 · C. 11월 28일", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "L’université municipale de Séoul interdit les candidatures pendant 3 ans",
     "서울시립대는 부정행위 응시자를 어떻게 했어요? A. 3년간 응시 제한 · B. 경고만 했어요 · C. 합격 처리했어요", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B2", "Compléter", "공정성", "Des examens équitables, c’est la confiance des citoyens",
     "시험의 ___이 국민의 신뢰와 직결돼요.", instr="Compléter", size=20, gap=7)
e.ex("B2", "Compléter", "결과", "Les résultats n’arrivent qu’après l’examen",
     "___는 시험이 끝난 뒤에야 나와요.", instr="Compléter", size=20, gap=7)
e.ex("B2", "Compléter", "기준", "Les dates diffèrent parce que les critères diffèrent",
     "날짜가 다른 이유는 ___이 다르기 때문이에요.", instr="Compléter", size=20, gap=7)
e.ex("B2", "Compléter", "날짜", "Quand vous lisez les infos, vérifiez d'abord la date",
     "뉴스를 읽을 때는 ___를 먼저 봐야 해요.", instr="Compléter", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("문장이 맞으면 맞다, 틀리면 틀리다를 고르세요.")
e.ex("B2", "Vrai ou faux", "틀리다", "Porter des lunettes connectées, c’est déjà tricher — ce n’est pas anodin",
     "스마트안경을 착용만 해도 괜찮아요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vrai ou faux", "맞다", "Le séisme de Pohang en 2017 a repoussé le CSAT d’une semaine",
     "2017년 수능은 포항 지진 때문에 일주일 미뤄졌어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vrai ou faux", "틀리다", "Les dates prévues ne sont pas des dates observées",
     "예보 날짜는 실제 관측 날짜와 항상 같아요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vrai ou faux", "맞다", "Les résultats sortent le 11 déc.",
     "성적은 12월 11일에 나와요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
