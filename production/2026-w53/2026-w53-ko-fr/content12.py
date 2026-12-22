# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-fr/svg"
os.makedirs(OUT, exist_ok=True)

# ================= P1 · 표지 (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 10　제10호", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한국어로　Chaque semaine　한국 사람이 읽는 한국어를 읽어요", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026년 12월 28일(월) ~ 2027년 1월 3일(일)", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "한국어판　VOL.10　제야의 종　첫 해　사흘 연휴", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "한국어를 배우는 사람을 위한 주간 신문 — 진짜 한국을, 한국어로", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "목요일 밤 종소리, 금요일 아침 첫 해", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "보신각 종은 자정에 서른세 번 울려요. 금요일부터 사흘 연휴예요.", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "12월 31일 ~ 1월 1일", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "목요일 밤 · 금요일 아침", 18, "sans", False, GOOSE, anchor="end")

hy = 580
p.text(MX, hy + 26, "톱 뉴스　À la une", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "목요일 밤 종이 서른세 번 울리고, 금요일 아침 첫 해가 뜬다", 56, "serif", True, INK, 1323.5, 1.06)
p.text(MX, hy + 24, "12월 31일 밤 보신각에서 1월 1일 아침 간절곶까지 — 사흘 연휴의 시작", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 26, "Lucerna 편집부　읽기 레벨: A2", 17, "sans", False, GREY)
hy += 40
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.lead_para("12월 31일 목요일 밤, 보신각 종이 울려요. 자정에 서른세 번 울려요. 1월 1일 금요일 아침에는 첫 해가 떠요. 행사는 밤 11시 15분에 시작해요. 1월 1일 새벽 0시 25분에 끝나요. 종로 보신각 행사는 무료예요.", 24)
f.para("같은 밤, 서울의 자정은 세 곳에서 열려요. 롯데월드타워에서는 불꽃이 2만 8,000발 올라가요. 동대문디자인플라자(DDP)에서도 카운트다운이 열려요. MBC 가요대제전은 밤 8시 50분에 시작해요. 37팀이 무대에 올라요. 자세한 이야기는 2면과 3면에 있어요.", 24)
f.para("첫 해는 동쪽 바다에서 먼저 떠요. 간절곶은 아침 7시 31분이에요. 호미곶은 7시 32분, 정동진은 7시 39분이에요. 서울은 7시 47분이에요. 한국천문연구원 기준이에요. 1월 1일 금요일은 신정 공휴일이에요. 토요일과 일요일까지 사흘 연휴예요.", 24)
f.para("연말 시상식도 사흘 밤 이어져요. 12월 29일 화요일부터 31일 목요일까지예요. 방송연예대상과 연기대상, 가요대제전이 같은 주에 몰려요. 지난주 가요대전 두 밤의 이야기도 3면에서 전해요. 자세한 이야기는 3면에 있어요.", 24)
f.para("새해 첫날부터 바뀌는 숫자도 있어요. 최저임금은 시간급 10,700원이에요. 국민연금 보험료율은 10%가 돼요. 독감 의사환자는 50주에 줄었지만, 65세 이상은 늘었어요. 자세한 숫자는 6면에 있어요.", 24)
f.para("주말도 비어 있지 않아요. 1월 1일 금요일 저녁에는 고척스카이돔에서 새해 첫 공연이 열려요. 1월 2일 토요일에도 공연이 이어져요. 일요일은 사흘 연휴의 마지막 날이에요. 이번 주는 종소리와 첫 해, 그리고 새 숫자의 주예요.", 24)
f.gloss("제야 la Saint-Sylvestre · 자정 minuit · 연휴 long week-end · 무대 scène.")
f.box("숫자로 보는 이번 주　En chiffres", [
    ("33 — 보신각 종이 울리는 횟수", "serif", False, INK, 20, 1.35),
    ("07:31 — 간절곶 첫 해 시각", "serif", False, INK, 20, 1.35),
    ("3 — 금요일부터 일요일까지 사흘 연휴", "serif", False, INK, 20, 1.35),
    ("37 — 가요대제전 출연 팀", "serif", False, INK, 20, 1.35),
    ("10,700 — 새해 최저임금 시간급 (원)", "serif", False, INK, 20, 1.35),
])
f.head("지금 바로 연습　À vous de jouer", 25)
f.ex("A2", "Compléter la phrase", "33", "Cloche de Bosingak : 33 coups",
     "보신각 종은 자정에 ___번 울려요.", size=19, gap=5)
f.ex("A2", "Compléter la phrase", "31", "Le 31 décembre est un jeudi",
     "12월 ___일은 목요일이에요.", size=19, gap=5)
f.ex("A2", "Compléter la phrase", "1", "Le 1er janvier est un vendredi",
     "___월 1일은 금요일이에요.", size=19, gap=5)
f.ex("A2", "Compléter la phrase", "37", "37 groupes au Gayo Daejejeon",
     "가요대제전에는 ___팀이 나와요.", size=19, gap=5)
f.ex("A2", "Compléter la phrase", "10,700", "Nouveau salaire minimum : 10 700 wons de l'heure",
     "최저임금은 시간급 ___원이에요.", size=19, gap=5)
f.ex("A2", "Compléter la phrase", "3", "Trois jours de congé dès vendredi",
     "금요일부터 ___일 연휴예요.", size=19, gap=5)
f.end_report()

gx, gw = COLX[3], CW
gy = 580
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "이번 주 달력", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "12월 28일 ~ 1월 3일의 약속", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "날짜가 정해진 일만 모았어요", 19, "sans", False, GREY)
topics = [
    "12월 29일(화) — MBC 방송연예대상 밤 8시 50분",
    "12월 30일(수) — SBS 연예대상, MBC 연기대상",
    "12월 31일(목) — 가요대제전, 제야의 종 33번",
    "1월 1일(금) — 신정, 첫 해, 사흘 연휴 시작",
    "1월 3일(일) — 사흘 연휴 마지막 날",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
yy_n = p.para(gx + 22, byy + 12, "바뀌는 숫자는 6면에서 전해요.", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, yy_n + 26, "자료: 서울시 · 한국천문연구원", 18.5, "sans", False, GREY)
p.text(gx + 22, yy_n + 54, "MBC · 고용노동부 · 질병관리청", 19, "sans", False, GREY)
print("P1 calendar sources end", yy_n + 54)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "이번 호의 내용　Dans ce numéro", 24, "sans", True, OLIVE)
som = [
    ("2면", "해맞이와 카운트다운 지도", "A2"),
    ("3면", "연말 큰 방송 마지막 밤들", "A2→B1"),
    ("4면", "농구장에서 맞는 새해", "B1"),
    ("5면", "새해 첫 공연과 다이어리", "B1"),
    ("6면", "1월 1일부터 바뀌는 숫자", "B2"),
    ("7면", "요일과 시각의 말", "A2→B2"),
    ("8면", "시험과 답", "Tout"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1636
p.text(gx, my + 24, "이번 주의 말　Le mot de la semaine", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「제야」 — 한 해의 마지막 밤이에요. 예: '제야의 종이 울려요.'", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "제야 = la Saint-Sylvestre.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "sunrise.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "동해 바다 위로 뜨는 해. 2010년 9월에 찍은 사진이에요.",
        "사진: Belinda — CC0 (Wikimedia Commons) · 자료 사진")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-weekend")
f2.head("이번 주에 확인할 일", 25)
f2.para("시상식 대상 결과는 그 밤에야 나와요. 해맞이 날씨는 단기예보로 확인하세요. 교통 통제는 서울시 공지로 확인하세요.", 22.5)
f2.head("이번 주 관심　Cette semaine", 25)
f2.para("제야의 종 33번 · 해맞이 07:31 · 사흘 연휴 · 가요대제전 37팀 · 시급 10,700원", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "짧은 소식　En bref", 24, "sans", True, OLIVE)
brefs = [
    ("독감", "50주 의사환자 48.6명, 65세 이상은 증가 (6면)"),
    ("농구", "12월 31일 밤 9시 30분 농구영신 (4면)"),
    ("공연", "1월 1일 고척스카이돔 새해 첫 공연 (5면)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "퀴즈　Quiz éclair", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lisez la page 1 et choisissez　Réponses page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Choix multiple", "B", "Le 31 décembre est un jeudi",
      "12월 31일은 무슨 요일이에요? A. 수요일 · B. 목요일 · C. 금요일", size=21)
qf.ex("A2", "Choix multiple", "C", "Cloche de Bosingak : 33 coups",
      "보신각 종은 몇 번 울려요? A. 12번 · B. 28번 · C. 33번", size=21)
qf.ex("A2", "Choix multiple", "A", "Lever du soleil à Ganjeolgot : 7 h 31",
      "간절곶 첫 해는 몇 시예요? A. 7시 31분 · B. 7시 47분 · C. 8시 31분", size=21)
qf.ex("A2", "Choix multiple", "B", "37 groupes au Gayo Daejejeon",
      "가요대제전에는 몇 팀이 나와요? A. 30팀 · B. 37팀 · C. 44팀", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pyoji.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 생활 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("생활　Vie quotidienne", "Lucerna", "레벨 A2　해맞이와 카운트다운 지도　Carte du premier soleil et des comptes à rebours")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("종소리에서 첫 해까지, 서울의 자정 지도", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2")
f.head("1월 1일 아침, 첫 해가 떠요", 25)
f.para("1월 1일 금요일 아침, 첫 해가 떠요. 독도는 7시 26분이에요. 육지에서는 간절곶이 7시 31분으로 가장 빨라요. 호미곶은 7시 32분, 성산일출봉은 7시 36분, 정동진은 7시 39분이에요. 서울은 7시 47분이에요. 한국천문연구원 기준이에요 [TO-FILL 2026-12-31]. 해가 뜨기 전에 도착하세요. 하늘은 해보다 먼저 밝아져요.")
f.gloss("해맞이 premier soleil · 육지 continent · 도착하다 arriver.")
f.head("카운트다운은 세 곳에서", 25)
f.para("12월 31일 목요일 밤, 카운트다운은 세 곳에서 열려요. 보신각에서는 밤 11시 15분부터 제야의 종 행사가 열려요. 자정에 종이 서른세 번 울려요. 롯데월드타워에서는 밤 11시 54분부터 불꽃쇼가 열려요. 불꽃은 2만 8,000발이에요. DDP에서는 서울라이트 카운트다운이 열려요. 시작 시각은 DDP 공식 안내로 확인하세요 [TO-FILL 2026-12-31].")
f.gloss("카운트다운 compte à rebours · 불꽃 feux d'artifice · 행사 événement.")
f.head("신정과 설날은 달라요", 25)
f.para("1월 1일은 신정이에요. 새해 첫날이에요. 떡국을 먹으며 한 살 더 먹는 풍습은 설날의 것이에요. 2027년 설날은 2월 7일 일요일이에요. 1월 1일에 떡국을 먹는 집도 있어요. 그래도 떡국의 본자리는 설날이에요. 두 새해를 나누어 기억하세요.")
f.gloss("신정 1er janvier · 설날 Nouvel An lunaire · 떡국 soupe de tteok · 풍습 coutume.")
f.head("날씨 전망, 새벽은 추워요", 25)
f.para("12월 17일 기상청 전망으로는 이번 주 기온이 평년보다 높을 확률이 40%, 비슷할 확률이 40%, 낮을 확률이 20%예요. 그래도 새벽은 추워요. 해맞이를 보러 갈 때는 따뜻한 옷과 장갑, 모자를 챙기세요. 구름이 많은지는 단기예보로 확인하세요 [TO-FILL 2026-12-29]. 맑은 해돋이를 미리 약속할 수는 없어요.")
f.gloss("전망 prévisions · 평년 année normale · 장갑 gants · 챙기다 préparer.")
f.head("사람 많은 곳에서는 천천히", 25)
f.para("연말연시에는 사람이 많이 모여요. 행정안전부는 12월 24일부터 1월 3일까지 11일 동안 인파를 관리해요. 전국 17곳이 중점관리 대상이에요. 사람이 많은 곳에서는 천천히 걸으세요. 출구와 만날 장소를 먼저 정하세요. 마스크를 쓰는 것도 좋아요. 독감이 아직 퍼지는 주이기 때문이에요.")
f.gloss("인파 foule · 출구 sortie · 정하다 décider.")
f.box("해맞이 시각　Lever du soleil", [
    ("독도 — 7시 26분", "serif", False, INK, 20, 1.35),
    ("간절곶 — 7시 31분, 육지 첫 해", "serif", False, INK, 20, 1.35),
    ("호미곶 — 7시 32분", "serif", False, INK, 20, 1.35),
    ("서울 — 7시 47분", "serif", False, INK, 20, 1.35),
])
f.box("자정의 시간　À minuit", [
    ("가요대제전 — 밤 8시 50분 시작", "serif", False, INK, 20, 1.35),
    ("보신각 행사 — 밤 11시 15분부터", "serif", False, INK, 20, 1.35),
    ("롯데월드타워 불꽃 — 밤 11시 54분부터", "serif", False, INK, 20, 1.35),
])
f.head("사흘 연휴, 쉬는 법도 달라요", 25)
f.para("사흘 연휴 계획은 사람마다 달라요. 고향에 가는 사람은 기차표를 먼저 확인해요. 집에 있는 사람은 공연 방송과 영화를 준비해요. 밖에 나가는 사람은 카운트다운 장소와 교통을 확인해요. 1월 1일 금요일 아침 첫 해를 본 뒤에는 천천히 쉬세요. 연휴의 마지막 날인 일요일에는 월요일을 준비하세요.")
f.end_report()

ix = COLX[3]
image(p, "ddp.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "동대문디자인플라자(DDP)의 밤. 카운트다운이 열리는 곳이에요.",
              "사진: lumoplank — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["제야의 종: 자정에 33번",
         "간절곶 첫 해: 7시 31분",
         "서울 첫 해: 7시 47분",
         "설날: 2월 7일 일요일"]
sy3 = cy3 + 24
fw = [CW - 44 - 50 if i == 0 else CW - 44 for i in range(len(facts))]
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, w)) * 30.5 + 33 for t, w in zip(facts, fw)) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "알고 있나요", 24, "sans", True, OLIVE)
yy3 += 52
for t, w in zip(facts, fw):
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, w, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 새해 첫 해를 어디에서 보고 싶어요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous ? Où aimeriez-vous voir le premier soleil ? Envoyez-nous deux phrases en coréen.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et vous ? Où aimeriez-vous voir le premier soleil ? Envoyez-nous deux phrases en coréen.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "첫 해의 시각　Heures du premier soleil", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "1월 1일 아침", 20, "sans", False, GREY, anchor="end")
words = [
    ("07:26", "독도에서 해가 떠요", "Dokdo 7 h 26"),
    ("07:31", "간절곶, 육지 첫 해예요", "Ganjeolgot 7 h 31"),
    ("07:39", "정동진에서 해가 떠요", "Jeongdongjin 7 h 39"),
    ("07:47", "서울에서 해가 떠요", "Séoul 7 h 47"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 228, "문장으로 외워요: 「간절곶 첫 해는 7시 31분이에요.」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Exercices page 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés ; cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　이해", 25)
e.glossline("2면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Choix multiple", "A", "Premier soleil du continent : Ganjeolgot",
     "육지 첫 해는 어디에서 떠요? A. 간절곶 · B. 서울 · C. 정동진", size=19, gap=6)
e.ex("A2", "Choix multiple", "B", "Cloche de Bosingak : 33 coups",
     "보신각 종은 몇 번 울려요? A. 12번 · B. 33번 · C. 28번", size=19, gap=6)
e.ex("A2", "Choix multiple", "B", "Le tteokguk relève du Nouvel An lunaire",
     "떡국의 본자리는 언제예요? A. 신정 · B. 설날 · C. 동지", size=19, gap=6)
e.ex("A2", "Choix multiple", "A", "Lotte World Tower : 28 000 feux d'artifice",
     "롯데월드타워 불꽃은 몇 발이에요? A. 2만 8,000발 · B. 2,000발 · C. 33발", size=19, gap=6)
e.ex("A2", "Choix multiple", "B", "Nouvel An lunaire 2027 : 7 février",
     "2027년 설날은 언제예요? A. 1월 1일 · B. 2월 7일 · C. 2월 4일", size=19, gap=6)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Compléter la phrase", "31", "Lever du soleil à Ganjeolgot : 7 h 31",
     "간절곶 첫 해는 7시 ___분이에요.", instr="Texte à trous", size=19, gap=6)
e.ex("A2", "Compléter la phrase", "47", "Lever du soleil à Séoul : 7 h 47",
     "서울 첫 해는 7시 ___분이에요.", instr="Texte à trous", size=19, gap=6)
e.ex("A2", "Compléter la phrase", "33", "Cloche de Bosingak : 33 coups",
     "보신각 종은 ___번 울려요.", instr="Texte à trous", size=19, gap=6)
e.ex("A2", "Compléter la phrase", "떡국", "On mange le tteokguk au Nouvel An lunaire",
     "설날에는 ___을 먹어요.", instr="Texte à trous", size=19, gap=6)
e.ex("B1", "Compléter la phrase", "17", "17 lieux sous surveillance renforcée",
     "인파 중점관리 대상은 전국 ___곳이에요.", instr="Texte à trous", size=19, gap=6)
e.head("C　숫자와 날짜", 25)
e.glossline("1면과 2면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Compléter la phrase", "31", "31 décembre, jeudi",
     "제야는 12월 ___일 목요일이에요.", instr="Texte à trous", size=19, gap=6)
e.ex("A2", "Compléter la phrase", "1", "1er janvier, vendredi",
     "신정은 1월 ___일 금요일이에요.", instr="Texte à trous", size=19, gap=6)
e.ex("A2", "Compléter la phrase", "26", "Lever du soleil à Dokdo : 7 h 26",
     "독도 첫 해는 7시 ___분이에요.", instr="Texte à trous", size=19, gap=6)
e.ex("B1", "Compléter la phrase", "11", "Gestion des foules : 11 jours",
     "인파 관리는 12월 24일부터 ___일 동안이에요.", instr="Texte à trous", size=19, gap=6, bw=354)
e.match_set("A2", "Associer les mots",
            ["제야", "해맞이", "신정", "설날"],
            ["떡국을 먹는 날이에요",
             "한 해의 마지막 밤이에요",
             "1월 1일, 새해 첫날이에요",
             "첫 해를 보는 일이에요"],
            ["b", "d", "c", "a"],
            ["제야 = dernière nuit de l'année, b", "해맞이 = regarder le premier soleil, d", "신정 = 1er janvier, premier jour de l'année, c", "설날 = le jour du tteokguk, a"],
            instr="Associez les paires", head="D　짝 맞추기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-saenghwal.svg")
print("P2 saved, exercises so far:", len(REG))
