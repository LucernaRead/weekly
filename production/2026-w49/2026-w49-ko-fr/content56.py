# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · 청년 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("청년　Jeunesse", "Lucerna", "레벨 B1　AAA와 12월 컴백　Les AAA et les retours de décembre")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("12월 5일과 6일 — AAA가 열려요, 가오슝에서", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("아시아 아티스트 어워즈, AAA가 12월 5일 토요일과 6일 일요일에 열려요. 장소는 대만 가오슝 국가체육장이에요. 이틀 동안 열려요. AAA는 대만 가오슝에서 열려요. 사회는 장원영이 맡아요. 여섯 번째로 사회를 봐요. 함께 사회를 보는 사람은 지창욱, 성한빈, 쯔위예요.")
f.para("무대에는 CORTIS, ATEEZ, RIIZE, NMIXX, ZEROBASEONE, TOMORROW X TOGETHER, YENA, ALPHA DRIVE ONE, LNGSHOT, TUIDE가 올라요. 배우 변우석, 김선호, 고윤정도 나와요. 이틀 동안 약 10만 석이 이미 매진됐어요.", w=414)
f.para("AAA는 연말 시상식의 마지막이에요. MMA는 11월 14일과 15일에 서울 고척스카이돔에서 열렸어요. 처음으로 이틀 동안 열렸어요. MAMA는 11월 20일과 21일에 오사카 교세라돔에서 열렸어요. 엔하이픈이 대상을 받았어요. 그다음 시상식은 내년 1월 9일과 10일에 하노이에서 열리는 골든디스크어워즈예요.")
f.gloss("맡다 = animer · 매진 = complet · 대상 = grand prix")
f.box("12월 청년 숫자　Jeunes en chiffres", [
    ("5~6 — AAA가 열리는 날짜 (12월 5~6일, 가오슝)", "serif", False, INK, 20.5, 1.4),
    ("1 — EXO-KASE 앨범이 나오는 날 (12월 1일)", "serif", False, INK, 20.5, 1.4),
    ("4 — Mark 정규 앨범이 나오는 날 (12월 4일)", "serif", False, INK, 20.5, 1.4),
    ("150 — SBS 가요대전 방청권, 150장 추첨", "serif", False, INK, 20.5, 1.4, 338),
])
f.head("12월 컴백", 25)
f.para("12월에도 컴백이 이어져요. EXO의 카이와 세훈이 만든 새 유닛 EXO-KASE의 첫 미니앨범 'Waking Up The City'는 12월 1일 화요일에 나와요. 노래가 7곡 들어 있어요. 동명의 타이틀곡과 두 사람의 솔로곡이 있어요.")
f.para("Mark의 정규 앨범 'WINDMILL'은 12월 4일 금요일에 나와요. 김종현의 싱글 '행복지수'도 12월 4일에 나와요. 김종현은 3월에 전역한 뒤 처음 내는 노래예요. 팬 콘서트는 12월 13일에 열려요.")
f.gloss("유닛 = unité · 전역 = libération (du service) · 이어지다 = se poursuivre")
f.head("수험생 혜택, 아직 남아 있어요", 25)
f.para("수능이 끝난 수험생을 위한 혜택이 아직 남아 있어요. SKT는 SBS 가요대전 방청권을 150장 추첨으로 줘요. SBS 가요대전은 12월 24일과 25일에 고양 킨텍스에서 열리는 30주년 공연이에요. 신청 마감은 12월 18일, 발표는 12월 19일이에요.")
f.para("통신사마다 혜택이 달라요. KT의 'Y수능 페스타'는 12월 31일까지예요. LGU+의 '버킷리스트 챌린지'는 11월 19일부터 12월 31일까지예요. 참가자 전원에게 다이소 2만 원권을 주고, 1명에게는 하나투어 500만 원 여행권을 추첨으로 줘요. 이 혜택들은 통신사의 마케팅 행사예요. 선착순인지 추첨인지 확인하세요.")
f.gloss("혜택 = avantage · 전원 = tout le monde · 선착순 = premiers arrivés, premiers servis")
f.head("최종전과 AAA, 같은 주말", 25)
f.para("12월 5일과 6일, 같은 주말에 K리그 최종전과 AAA가 열려요. 축구장에서 응원하고, 집에서 AAA를 보는 주말이에요. 어떤 경기를 볼지, 어떤 무대를 볼지 미리 정해 두세요.")
f.gloss("미리 = à l'avance · 정해 두다 = décider d'avance")
f.end_report()

# col 3: study image + 당신
ix = COLX[3]
image(p, "study.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "도서관에서 공부하는 학생들.",
              "사진: Gary Todd — CC0 (Wikimedia Commons) · 자료 사진")
ey3 = cy3 + 24
etvous = "당신은? AAA에서 보고 싶은 무대는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et toi ? Quelle scène des AAA veux-tu voir le plus ? Écris deux phrases en coréen et envoie-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et toi ? Quelle scène des AAA veux-tu voir le plus ? Écris deux phrases en coréen et envoie-les-nous.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Exercices p. 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses p. 8　Les niveaux peuvent se mélanger ; cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　이해", 25)
e.glossline("5면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Choix multiple", "A", "Les AAA ont lieu à Kaohsiung",
     "AAA는 어디에서 열려요? A. 대만 가오슝 · B. 서울 · C. 오사카", size=20, gap=7)
e.ex("B1", "Choix multiple", "B", "AAA les 5 et 6 décembre",
     "AAA는 언제예요? A. 11월 14~15일 · B. 12월 5~6일 · C. 12월 24~25일", size=20, gap=7)
e.ex("B1", "Choix multiple", "A", "Album EXO-KASE, sortie le 1er décembre",
     "EXO-KASE의 앨범은 언제 나와요? A. 12월 1일 · B. 12월 4일 · C. 12월 13일", size=20, gap=7)
e.ex("B1", "Choix multiple", "B", "Album de Mark, sortie le 4 décembre",
     "Mark의 정규 앨범은 언제 나와요? A. 12월 1일 · B. 12월 4일 · C. 12월 5일", size=20, gap=7)
e.ex("B1", "Choix multiple", "A", "SBS Gayo Daejeon : 150 places par tirage au sort",
     "SBS 가요대전 방청권은 몇 장이에요? A. 150장 · B. 5,000장 · C. 10만 장", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Compléter", "가오슝", "Les AAA ont lieu à Kaohsiung",
     "AAA는 대만 ___에서 열려요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "장원영", "Jang Won-young présente les AAA pour la 6e fois",
     "AAA 사회는 ___이 맡아요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "7", "Album EXO-KASE : 7 titres",
     "EXO-KASE의 앨범에는 노래가 ___곡 들어 있어요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "18", "SBS Gayo Daejeon : inscriptions jusqu'au 18 décembre",
     "SBS 가요대전 신청 마감은 12월 ___일이에요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "31", "Offre KT jusqu'au 31 décembre",
     "KT의 'Y수능 페스타'는 12월 ___일까지예요.", instr="Compléter", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("5면의 숫자로 답하세요.")
e.ex("B1", "Compléter", "6", "Jang Won-young présente les AAA pour la 6e fois",
     "장원영은 ___번째로 AAA 사회를 봐요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "19", "Défi LGU+ à partir du 19 novembre",
     "LGU+의 '버킷리스트 챌린지'는 11월 ___일부터 시작돼요.", instr="Compléter", size=20, gap=7)
e.ex("B1", "Compléter", "10", "AAA : environ 100 000 places épuisées",
     "AAA는 이틀 동안 약 ___만 석이 매진됐어요.", instr="Compléter", size=20, gap=7, bw=354)
e.ex("B1", "Compléter", "13", "Concert de fans de Kim Jong-hyeon, 13 décembre",
     "김종현의 팬 콘서트는 12월 ___일에 열려요.", instr="Compléter", size=20, gap=7, bw=354)
e.head("D　문장 만들기", 25)
e.glossline("말을 바른 순서로 놓아 문장을 만드세요.")
e.ex("B1", "Faire des phrases", "AAA는 가오슝에서 열려요.", "Ordre des mots : sujet + lieu + verbe",
     "AAA는 / 가오슝에서 / 열려요 → ___", instr="Faire des phrases", size=20, gap=7)
e.ex("B1", "Faire des phrases", "우리는 AAA를 봐요.", "Sujet + objet + verbe",
     "우리는 / AAA를 / 봐요 → ___", instr="Faire des phrases", size=20, gap=7)
e.ex("B1", "Faire des phrases", "EXO-KASE의 앨범은 12월 1일에 나와요.", "L'album est sorti le 1er décembre",
     "EXO-KASE의 앨범은 / 12월 1일에 / 나와요 → ___", instr="Faire des phrases", size=20, gap=7)
e.ex("B1", "Faire des phrases", "수험생은 혜택을 확인해요.", "Les candidats vérifient les avantages",
     "수험생은 / 혜택을 / 확인해요 → ___", instr="Faire des phrases", size=20, gap=7)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-cheongnyeon.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · 깊이 읽기 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("깊이 읽기　Lecture approfondie", "Lucerna", "레벨 B2　김장 적기가 늦어지는 이유　Pourquoi le meilleur jour du kimjang recule")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("김장 적기는 왜 늦어져요? — 따뜻해지는 겨울", 37)
f.byline("Lucerna 편집부　읽기 레벨: B2")
f.para("서울 김장 적기는 해마다 늦어지고 있어요. 1920년대부터 1950년대까지의 평균은 11월 25일이었어요. 1981년부터 2010년까지의 평균은 11월 29일이었어요. 2026년 예상일은 11월 30일이에요. 백 년 사이에 적기가 닷새 늦어졌어요. 김장 적기가 늦어진다는 것은 겨울이 늦게 온다는 뜻이에요.", w=404)
f.para("이유는 날씨예요. 기상청이 11월 23일에 발표한 3개월 전망에 따르면, 올해 5월에 시작된 강한 엘니뇨가 12월에 정점에 달해요. 엘니뇨가 강하면 겨울이 따뜻해져요. 12월과 2월은 평년보다 따뜻할 확률이 50%예요. 1월은 따뜻할 확률과 비슷할 확률이 각각 40%, 낮을 확률이 20%예요.")
f.para("적기의 기준도 알아야 해요. 하루 평균기온이 4도 이하로 내려가고, 아침 최저기온이 0도 아래로 머무는 때가 적기예요. 날씨가 따뜻하면 김치가 빨리 익어요. 김치를 오래 두고 먹으려면 적기를 지키는 것이 좋아요.")
f.para("하지만 따뜻한 겨울이 곧 쉬운 겨울은 아니에요. 북극 해빙이 줄고 유라시아 적설이 늘면 갑자기 한파와 폭설이 올 수 있어요. 수도권과 강원도에서는 겨울 기상가뭄이 올 수도 있어요. 전망은 확률이에요. 매일의 날씨는 그날 확인해야 해요.")
f.gloss("해마다 = chaque année · 정점 = pic · 기준 = critère · 익다 = mûrir")
f.head("수능 뒤의 시간표", 25)
f.para("시험이 끝났다고 끝난 것이 아니에요. 수능 정답은 12월 1일 화요일 오후 5시에 확정돼요. 한능검 문항 이의신청은 11월 30일 오전 10시에 시작돼 12월 1일 오후 5시에 마감해요. 심의 결과는 12월 7일 월요일 오후 4시에 나와요.", w=374)
f.para("수능 성적과 한능검 결과는 12월 11일 금요일에 나와요. 한능검 결과는 오전 10시에 발표돼요. 수시 최초 합격자 발표는 12월 18일 이전에 나와요. 정시 원서접수는 내년 1월 4일부터 7일까지예요. 2027년부터 9급 공무원 한국사 과목은 한능검 3급 이상으로 대체돼요.")
f.gloss("심의 = examen · 마감 = date limite · 대체 = remplacer")
f.box("수능 뒤의 날짜　Dates après le CSAT", [
    ("12월 1일 17:00 — 수능 정답 확정", "serif", False, INK, 20, 1.35),
    ("12월 7일 16:00 — 한능검 심의 결과", "serif", False, INK, 20, 1.35),
    ("12월 11일 — 수능 성적·한능검 결과", "serif", False, INK, 20, 1.35),
    ("12월 18일 이전 — 수시 최초 합격자 발표", "serif", False, INK, 20, 1.35),
    ("내년 1월 4~7일 — 정시 원서접수", "serif", False, INK, 20, 1.35),
])
f.end_report()

# ---- comparison table (cols 0-2) ----
ty = 1210
p.text(MX, ty + 26, "서울 김장 적기, 어떻게 달라졌어요　Comment le meilleur jour du kimjang à Séoul a reculé", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ty + 40, OLIVE, 2)
rows = [
    ("시기", "서울 김장 적기", "무슨 뜻이에요"),
    ("1920~50년대", "11월 25일", "백 년 전의 평균이에요"),
    ("1981~2010년", "11월 29일", "30년 평균이에요"),
    ("2026년 예상", "11월 30일", "웨더아이 예상일이에요"),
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
p.para(MX, yy + 30, "표의 자료: 웨더아이 2026년 예상일, 기상청 3개월 전망 (11월 23일) — 날짜를 먼저 보세요.", 19.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: how-to-read boxes (no image on P6)
ix = COLX[3]
howto = ["① 날짜를 봐요", "② 기준을 봐요", "③ 결과를 봐요"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in howto) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "날씨 뉴스 읽는 법", 24, "sans", True, OLIVE)
yy3 += 52
for t in howto:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
dy3 = sy3 + sh + 26
dlist = ["김장 적기 — 11월 30일", "정답 확정 — 12월 1일", "최종전 — 12월 5~6일", "성적 — 12월 11일"]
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
e.ex("B2", "Choix multiple", "B", "Meilleur jour du kimjang, années 1920–50 : 25 novembre",
     "1920~50년대 서울 김장 적기는 언제였어요? A. 11월 29일 · B. 11월 25일 · C. 11월 30일", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "Moyenne 1981–2010 : 29 novembre",
     "1981~2010년 서울 김장 적기 평균은 언제였어요? A. 11월 29일 · B. 11월 25일 · C. 12월 2일", size=20, gap=7)
e.ex("B2", "Choix multiple", "C", "Prévision 2026 : 30 novembre",
     "2026년 서울 김장 적기 예상일은 언제예요? A. 11월 25일 · B. 11월 29일 · C. 11월 30일", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "El Niño atteint son pic en décembre",
     "엘니뇨는 언제 정점에 달해요? A. 12월 · B. 5월 · C. 1월", size=20, gap=7)
e.ex("B2", "Choix multiple", "B", "Meilleur jour décalé de 5 jours en un siècle",
     "백 년 사이에 김장 적기는 얼마나 늦어졌어요? A. 1일 · B. 5일 · C. 10일", size=20, gap=7)
e.head("B　이해", 25)
e.glossline("6면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B2", "Choix multiple", "A", "Réponses du CSAT fixées le 1er décembre à 17 h",
     "수능 정답은 언제 확정돼요? A. 12월 1일 오후 5시 · B. 12월 11일 · C. 11월 30일", size=20, gap=7)
e.ex("B2", "Choix multiple", "B", "Résultats du CSAT et du HanNeungGeom, 11 décembre",
     "수능 성적과 한능검 결과는 언제 나와요? A. 12월 1일 · B. 12월 11일 · C. 12월 7일", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "Premiers admis avant le 18 décembre",
     "수시 최초 합격자 발표는 언제 나와요? A. 12월 18일 이전 · B. 12월 1일 · C. 내년 1월 4일", size=20, gap=7)
e.ex("B2", "Choix multiple", "B", "Candidatures régulières, 4–7 janvier 2027",
     "정시 원서접수는 언제예요? A. 12월 11일 · B. 내년 1월 4~7일 · C. 12월 18일", size=20, gap=7)
e.ex("B2", "Choix multiple", "A", "Dès 2027, le HanNeungGeom (niveau 3+) remplace l'épreuve d'histoire du concours de fonction publique",
     "2027년부터 9급 공무원 한국사 과목은 무엇으로 대체돼요? A. 한능검 3급 이상 · B. 수능 성적 · C. 면접", size=20, gap=7)
e.head("C　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B2", "Compléter", "적기", "Le meilleur jour du kimjang recule chaque année",
     "김장 ___은 해마다 늦어지고 있어요.", instr="Compléter", size=20, gap=7)
e.ex("B2", "Compléter", "엘니뇨", "Un El Niño fort annonce un hiver doux",
     "___가 강하면 겨울이 따뜻해져요.", instr="Compléter", size=20, gap=7)
e.ex("B2", "Compléter", "한파", "Vagues de froid et tempêtes de neige toujours possibles",
     "갑자기 ___와 폭설이 올 수 있어요.", instr="Compléter", size=20, gap=7)
e.ex("B2", "Compléter", "기준", "La température fixe le meilleur jour",
     "김장 적기의 ___은 기온이에요.", instr="Compléter", size=20, gap=7)
e.head("D　맞다 틀리다", 25)
e.glossline("문장이 맞으면 맞다, 틀리면 틀리다를 고르세요.")
e.ex("B2", "Vrai ou faux", "틀리다", "Un hiver doux n'est pas un hiver facile — vagues de froid et neige restent possibles.",
     "따뜻한 겨울은 곧 쉬운 겨울이에요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vrai ou faux", "맞다", "Meilleur jour décalé de 5 jours en un siècle",
     "백 년 사이에 김장 적기는 닷새 늦어졌어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vrai ou faux", "틀리다", "Les prévisions sont des probabilités ; vérifiez chaque jour",
     "전망은 확률이니까 매일의 날씨를 확인할 필요가 없어요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.ex("B2", "Vrai ou faux", "맞다", "Les résultats sortent le 11 déc.",
     "수능 성적은 12월 11일에 나와요. A. 맞다 · B. 틀리다", size=20, gap=7)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-gipi.svg")
print("P6 saved, exercises so far:", len(REG))
