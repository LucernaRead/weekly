# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 문화 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("문화　Culture", "Lucerna", "레벨 A2→B1　빛 축제와 영화 두 편　Festival of lights and two films")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("서울의 겨울이 켜져요 — 스케이트장부터 영화 두 편까지", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2→B1")
f.para("서울윈터페스티벌은 12월 11일 금요일부터 내년 1월 31일까지 52일 동안 열려요. 주제는 '판타지아 서울'이에요. 광화문광장, 청계천, 서울광장, DDP, 보신각, 뚝섬한강공원에서 열려요.")
f.para("이번 주에 새로 열리는 것이 많아요. 서울광장 스케이트장은 12월 18일 금요일에 개장해요. 이용료는 1,000원이에요. 서울라이트 DDP 메인 미디어파사드는 12월 17일부터 31일까지 볼 수 있어요. K 댄스 퍼포먼스 전국 경연대회 본선은 12월 19일 토요일에 DDP 어울림광장에서 열려요. 겨울잠자기대회는 12월 20일 일요일 오후 6시에 DDP 아트홀 1관에서 열려요. 참가자는 300명이에요.")
f.para("드라마 소식도 있어요. tvN 월화드라마 '두번째 시그널'이 12월 7일 월요일 밤 10시에 시작했어요. 2016년 '시그널'의 후속작이에요. 김은희 작가가 집필했고 김혜수와 이제훈이 돌아오고 안재홍과 조우진이 새로 합류했어요. 조진웅 분량을 어떻게 내보내는지가 논쟁이에요. tvN은 AI 인물 교체를 검토했지만 적용하지 않았어요. 총 8부작이에요. 4회와 5회는 12월 14일 월요일과 15일 화요일 밤 10시에 방송돼요.")
f.para("영화 소식도 있어요. 영화 두 편이 같은 날 개봉해요. 12월 16일 수요일에 '어벤져스: 둠스데이'와 '듄: 파트 3'가 같은 날 개봉해요. 두 편 모두 12세 이상 관람가이고 상영 시간은 약 150분이에요. 어벤져스는 '엔드게임'(2019) 이후 7년 만의 시리즈 신작이에요. 로버트 다우니 주니어가 닥터 둠을 맡았어요. 듄은 드니 빌뇌브 3부작의 마지막 편이에요. 같은 날 한국 SF '밤을 기다리는 사람들'(61분)도 개봉해요. 넷플릭스에서는 같은 주 12월 16일에 '더 드라마', 12월 18일에 '레이 건'이 공개돼요.")
f.gloss("개장 opening · 합류 joining · 논쟁 debate · 관람가 age rating.")
f.head("전도연, 오스카 레이스", 25)
f.para("이창동 감독의 '가능한 사랑'으로 전도연이 청룡영화상 여우주연상을 받았어요(11월 25일, 통산 세 번째). 12월 1일에는 뉴욕영화비평가협회 여우주연상도 받았어요. 아시아 배우가 이 상을 받은 것은 처음이에요. '가능한 사랑'은 제99회 아카데미 국제장편영화 부문 한국 출품작이에요. 오스카 국제장편 예비후보 15편은 현지시간 12월 15일에 발표돼요.")
f.gloss("통산 all-time · 출품작 submitted film · 예비후보 shortlisted candidate.")
f.head("동지 미리보기", 25)
f.para("2026년 동지는 12월 22일 화요일 오전 5시 50분이에요. 음력 11월 14일에 드는 중동지예요. 팥죽 속 찹쌀 경단을 새알심이라 불러요. 서울 운현궁 동지 행사는 12월 19일 토요일 오전 11시부터 오후 4시까지 열려요.")
f.gloss("동지 Dongji (winter solstice) · 팥죽 red-bean porridge · 새알심 glutinous rice balls.")
f.box("12월 문화 달력　Culture calendar", [
    ("12월 14일 — '두번째 시그널' 4회", "serif", False, INK, 20, 1.35),
    ("12월 15일 — '두번째 시그널' 5회, 오스카 예비후보 발표", "serif", False, INK, 20, 1.35),
    ("12월 16일 — 영화 두 편 개봉", "serif", False, INK, 20, 1.35),
    ("12월 18일 — 스케이트장 개장", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: christmas image + facts + 당신
ix = COLX[3]
image(p, "christmas.jpg", ix, 200, CW, 185)
cy3 = caption(p, ix, 385, CW, "여의도순복음교회 앞의 크리스마스 트리와 불빛. 2016년 12월에 찍은 사진이에요.",
              "사진: Striker9498 — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["스케이트장 개장: 12월 18일 (1,000원)",
         "DDP 메인: 12월 17~31일",
         "겨울잠자기대회: 12월 20일 오후 6시",
         "영화 두 편: 12월 16일 개봉"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "크리스마스 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 이번 주에 보고 싶은 영화는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44 - 60)) * 30.5 + 12 + len(wrap("And you? Which film do you most want to see this week? Write two sentences in Korean and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Tell us about yourself", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44 - 60, 1.42) + 10
p.para(ix + 22, yy3 + 20, "And you? Which film do you most want to see this week? Write two sentences in Korean and send them in.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Page 3 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　이해", 25)
e.glossline("Read the page 3 article and choose the correct answer.")
e.ex("A2", "Multiple choice", "A", "The Seoul Plaza rink opens December 18.",
     "서울광장 스케이트장은 언제 문을 열어요? A. 12월 18일 · B. 12월 11일 · C. 12월 31일", size=20, gap=7)
e.ex("A2", "Multiple choice", "B", "“The Second Signal” airs Mondays and Tuesdays at 10 p.m.",
     "'두번째 시그널'은 매주 언제 방송돼요? A. 금·토 · B. 월·화 · C. 수·목", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "Two films open the same day, December 16.",
     "영화 두 편은 언제 개봉해요? A. 12월 14일 · B. 12월 16일 · C. 12월 18일", size=20, gap=7)
e.ex("A2", "Multiple choice", "A", "Jeon Do-yeon won Best Actress at the Blue Dragon Awards for “A Possible Love”.",
     "전도연이 여우주연상을 받은 작품은 무엇이에요? A. '가능한 사랑' · B. '호프' · C. '듄: 파트 3'", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "Dongji is December 22 at 5:50 a.m.",
     "2026년 동지는 언제예요? A. 12월 19일 · B. 12월 22일 · C. 12월 25일", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("A2", "Sentence completion", "18", "The Seoul Plaza rink opens December 18.",
     "서울광장 스케이트장은 12월 ___일에 문을 열어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "8", "“The Second Signal” has 8 episodes.",
     "'두번째 시그널'은 총 ___부작이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "16", "Two films open on December 16.",
     "영화 두 편은 12월 ___일에 개봉해요.", instr="Fill in the blank", size=20, gap=7)
e.ex("A2", "Sentence completion", "15", "The Oscar international-feature shortlist has 15 films.",
     "오스카 국제장편 예비후보는 ___편이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("A2", "Sentence completion", "22", "Dongji is December 22.",
     "동지는 12월 ___일이에요.", instr="Fill in the blank", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("Answer with the numbers and dates from page 3.")
e.ex("A2", "Sentence completion", "52", "The Seoul Winter Festival runs 52 days.",
     "서울윈터페스티벌은 ___일 동안 열려요.", instr="Fill in the blank", size=20, gap=7)
e.ex("A2", "Sentence completion", "150", "The two films run about 150 minutes.",
     "영화 두 편의 상영 시간은 약 ___분이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "300", "The winter sleep competition has 300 participants.",
     "겨울잠자기대회 참가자는 ___명이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "1000", "The rink fee is 1,000 won.",
     "스케이트장 이용료는 ___원이에요.", instr="Fill in the blank", size=20, gap=7)
e.head("D　짝 맞추기", 25)
e.match_set("A2", "Vocabulary matching",
            ["스케이트장", "'두번째 시그널'", "영화 두 편", "동지"],
            ["12월 22일, 밤이 가장 긴 날이에요",
             "12월 18일에 문을 열어요",
             "12월 16일에 개봉해요",
             "12월 14일과 15일에 4·5회가 방송돼요"],
            ["b", "d", "c", "a"],
            ["스케이트장 = opens December 18 b", "'두번째 시그널' = episodes 4 and 5 air December 14 and 15 d", "영화 두 편 = open December 16 c", "동지 = December 22, the longest night a"],
            instr="Match the word to its description", narrow={3: 340})
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-munhwa.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 스포츠 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("스포츠　Sports", "Lucerna", "레벨 B1　축구, 10년 만의 우승　Football, first title in 10 years")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("FC서울, 10년 만의 우승", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("FC서울은 10년 만의 우승이에요. 2016년 이후 처음이에요. 승점은 74점, 22승 8무 8패예요. 통산 일곱 번째 우승이에요. 12월 7일 월요일에 열린 '하나은행 K리그 2026 대상 시상식'에서 서울은 베스트11에 7명을 배출했어요. 김기동 감독이 감독상을, 손정범이 영플레이어상을 받았어요.")
f.box("최종 순위 — 파이널A와 파이널B", [
    ("파이널A — FC서울 1위(74점), 대전 2위(59점), 울산 3위(57점), 강원 4위(55점·50득점), 전북 5위(55점·49득점), 인천 6위(52점)", "serif", False, INK, 20, 1.35),
    ("파이널B — 제주 7위(54점), 안양 8위(53점), 포항 9위(45점), 김천 10위(44점), 부천 11위(33점), 광주 12위(29점)", "serif", False, INK, 20, 1.35),
    ("최종전 — 12월 5~6일, 모두 오후 2시 동시 시작", "serif", False, INK, 20, 1.35),
    ("승강 플레이오프 결과는 인쇄 시점에 채워요", "serif", False, INK, 20, 1.35),
])
f.gloss("배출하다 to produce · 통산 all-time · 확정 to confirm.")
f.head("MVP는 울산 이동경", 25)
f.para("MVP는 울산 HD 이동경이 받았어요. 13골 13도움이에요. 최다도움상을 포함해 3관왕이에요. 득점왕은 울산 야고예요. 17골이에요.")
f.head("승강 플레이오프 — 아직 끝나지 않았어요", 25)
f.para("승강 플레이오프는 아직 끝나지 않았어요. 1차전은 12월 9일 수요일 오후 7시에 서울 이랜드의 홈구장에서 열려요. 2차전은 12월 12일 토요일 오후 2시 광주월드컵경기장에서 열려요. 광주FC가 서울 이랜드와 만나요. 서울 이랜드는 12월 5일 K리그2 플레이오프 결승에서 대구FC에 2대 0으로 졌어요.")
f.head("대관식 — 11월 28일, 서울의 밤", 25)
f.para("11월 28일 토요일, FC서울이 서울월드컵경기장에서 대전하나시티즌을 4대 1로 이겼어요. 관중 27,477명이 봤어요. 손정범이 2골을 넣었어요.")
f.gloss("대관식 coronation · 관중 spectators.")
f.head("KBO 스토브리그 — 김태군 KIA 잔류", 25)
f.para("KIA 타이거즈가 12월 7일 월요일에 베테랑 포수 김태군(37)과 3년 총액 25억 원 FA 계약을 체결했어요. 같은 날 불펜 전상현과 4년 56억 원 비FA 다년계약도 발표했어요. 김태군은 '열정적인 타이거즈 팬들을 떠올리며 잔류를 최우선으로 생각했다'고 말했어요.")
f.gloss("잔류 staying on · 체결 signing.")
f.end_report()

# ---- fixtures diagram (cols 0-2) ----
ly = 1210
p.text(MX, ly + 26, "12월의 축구 일정　December football fixtures", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
steps = [
    ("12월 5일", "파이널B 최종전\n오후 2시 동시 시작"),
    ("12월 6일", "파이널A 최종전\n오후 2시 동시 시작"),
    ("12월 9일", "승강 1차전\n오후 7시, K2 팀 홈"),
    ("12월 12일", "승강 2차전\n광주월드컵경기장"),
]
bw, bh, by0 = 315, 150, ly + 58
for i, (t, d) in enumerate(steps):
    x0 = MX + i * (bw + 15)
    p.rect(x0, by0, bw, bh, fill=PAPER if i != 3 else BOX, stroke=OLIVE if i == 3 else LINE, sw=1.6 if i == 3 else 1.2)
    p.text(x0 + bw / 2, by0 + 40, t, 24, "sans", True, OLIVE, anchor="middle")
    for j, ln in enumerate(d.split("\n")):
        p.text(x0 + bw / 2, by0 + 76 + j * 28, ln, 20, "serif", False, INK, anchor="middle")
p.para(MX, by0 + bh + 34, "위 그림은 12월의 축구 일정이에요. 결과는 경기 뒤에 나와요.", 20.5, "serif", False, GREY, 1323.5, 1.4)

# col 3: soccer image + calendar facts
ix = COLX[3]
image(p, "soccer.jpg", ix, 200, CW, 240)
cy3 = caption(p, ix, 440, CW, "20세기 초 미국의 축구팀.",
              "사진: Bain News Service — Public domain (Wikimedia Commons) · 자료 사진")
facts = ["FC서울: 10년 만의 우승, 승점 74점",
         "베스트11: 서울 7명",
         "MVP: 울산 이동경 (13골 13도움)",
         "승강 2차전: 12월 12일"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "K리그 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Page 4 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　이해", 25)
e.glossline("Read the page 4 article and choose the correct answer.")
e.ex("B1", "Multiple choice", "A", "Seoul's first title in 10 years, 74 points.",
     "FC서울의 승점은 몇 점이에요? A. 74점 · B. 59점 · C. 57점", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "The MVP is Ulsan's Lee Dong-gyeong.",
     "MVP는 누구예요? A. 손정범 · B. 이동경 · C. 김기동", size=20, gap=7)
e.ex("B1", "Multiple choice", "A", "Seoul beat Daejeon 4–1.",
     "FC서울은 대전을 몇 대 몇으로 이겼어요? A. 4대 1 · B. 2대 0 · C. 1대 0", size=20, gap=7)
e.ex("B1", "Multiple choice", "A", "The coronation drew 27,477 spectators.",
     "대관식 관중은 몇 명이었어요? A. 27,477명 · B. 10만 명 · C. 7,477명", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "The relegation play-off second leg is at Gwangju World Cup Stadium.",
     "승강 2차전은 어디에서 열려요? A. 제주월드컵경기장 · B. 광주월드컵경기장 · C. 서울월드컵경기장", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("B1", "Sentence completion", "74", "Seoul has 74 points.",
     "FC서울의 승점은 ___점이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "7", "Seven Seoul players made the Best 11.",
     "FC서울은 베스트11에 ___명을 배출했어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "17", "Top scorer Yago has 17 goals.",
     "득점왕 야고는 ___골이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "12", "The relegation play-off second leg is December 12.",
     "승강 2차전은 12월 ___일에 열려요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "25", "Kim Tae-gun stays for 3 years, 2.5 billion won.",
     "김태군은 3년 총액 ___억 원에 KIA와 계약했어요.", instr="Fill in the blank", size=20, gap=7)
e.head("C　문장 바꾸기", 25)
e.glossline("Change the sentences to the past tense. Every changed sentence is about something in this paper.")
e.ex("B1", "Sentence transformation", "서울이 대전을 이겼어요.", "이기다 in the past: 이겼어요",
     "서울이 대전을 이겨요. → ___", instr="Rewrite", size=20, gap=7)
e.ex("B1", "Sentence transformation", "손정범이 2골을 넣었어요.", "넣다 in the past: 넣었어요",
     "손정범이 2골을 넣어요. → ___", instr="Rewrite", size=20, gap=7)
e.ex("B1", "Sentence transformation", "서울이 우승을 확정했어요.", "확정하다 in the past: 확정했어요",
     "서울이 우승을 확정해요. → ___", instr="Rewrite", size=20, gap=7)
e.ex("B1", "Sentence transformation", "최종전이 동시에 시작했어요.", "시작하다 in the past: 시작했어요",
     "최종전이 동시에 시작해요. → ___", instr="Rewrite", size=20, gap=7)
e.match_set("B1", "Vocabulary matching",
            ["FC서울", "이동경", "김태군", "승강 2차전"],
            ["12월 12일, 광주월드컵경기장",
             "10년 만의 우승, 승점 74점",
             "KIA와 3년 25억 원 계약",
             "13골 13도움, MVP"],
            ["b", "d", "c", "a"],
            ["FC서울 = first title in 10 years, 74 points b", "이동경 = 13 goals, 13 assists, MVP d", "김태군 = signed with KIA for 3 years, 2.5 billion won c", "승강 2차전 = December 12, Gwangju World Cup Stadium a"],
            instr="Match the word to its description", head="D　짝 맞추기")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-seupocheu.svg")
print("P4 saved, exercises so far:", len(REG))
