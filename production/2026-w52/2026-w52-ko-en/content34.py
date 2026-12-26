# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 문화 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("문화　Culture", "Lucerna", "레벨 A2→B1　연말 시상식 지도　Map of the year-end awards")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("연말 시상식 지도 — 가요대전부터 연예대상까지", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2→B1")
f.para("한국의 연말은 시상식의 계절이에요. 12월 18일 KBS 가요대축제에서 시작해요. 24일과 25일은 SBS 가요대전이에요. 26일 토요일 밤 KBS 연예대상이 KBS홀에서 생방송됐어요. 진행은 신동엽, 성시경, 나연이 맡았고 대상은 '말자쇼'의 김영희가 받았어요. 그다음 주에는 MBC 방송연예대상과 연기대상, MBC 가요대제전이 이어져요.")
f.para("가요대전은 올해 처음으로 이틀 동안 열려요. 30주년이기 때문이에요. 24일에는 보아, 유노윤호, 나연, NCT 127, 아이브, 엔하이픈, 라이즈가 나와요. 25일에는 샤이니, CL, 티아라, 지수, 스트레이 키즈, 있지, 베이비몬스터가 나와요. 이틀 합쳐 44팀이에요. 진행자 여섯 사람도 모두 가수예요.")
f.gloss("시상식 awards show · 생방송 live broadcast · 진행 hosting.")
f.head("극장가 — 연휴에 몰아보기", 25)
f.para("극장가에서는 12월 16일에 개봉한 영화 두 편이 연휴의 중심이에요. '어벤져스: 둠스데이'와 '듄: 파트 3'예요. 이번 주 새 영화도 있어요. 12월 23일 수요일에 '미망교실'과 '지우러 가는 길', '파더랜드'가 개봉했어요. 24일에는 '앵그리버드 3'가 개봉했어요. 명작 재개봉 소식도 보도됐어요. 연휴에는 가족이 함께 영화를 보는 집이 많아요.")
f.gloss("극장가 cinemas · 개봉 opening (of a film) · 재개봉 re-release.")
f.head("서울의 겨울밤", 25)
f.para("서울윈터페스티벌은 12월 11일부터 내년 1월 31일까지 52일 동안 열려요. 광화문 마켓과 청계천 빛초롱, 서울광장 스케이트장이 모두 이 축제 안에 있어요. 뚝섬한강공원 로맨틱 한강 크리스마스 마켓은 12월 24일부터 27일까지 열려요. 오후 1시부터 밤 9시까지예요.")
f.gloss("축제 festival · 동안 for, during.")
f.head("세대가 만나는 무대", 25)
f.para("가요대전의 재미는 세대가 만나는 데 있어요. 보아와 유노윤호, 샤이니와 티아라는 오래 사랑받은 가수예요. 아이브와 라이즈, 스트레이 키즈와 베이비몬스터는 지금 가장 뜨거운 팀이에요. 부모와 자녀가 같은 무대를 보며 서로 다른 노래를 기억해요. 크리스마스이브와 당일, 두 밤으로 나눈 것도 처음이에요. 그래서 올해 무대는 한국 가요 30년의 지도처럼 읽혀요. 진행자 여섯 명도 음악 방송에서 자란 가수들이에요.")
f.head("시상식, 이렇게 보세요", 25)
f.para("시상식을 볼 때는 날짜와 방송사를 먼저 확인하세요. 18일은 KBS 가요대축제, 24일과 25일은 SBS 가요대전, 26일은 KBS 연예대상이에요. 그다음 주 29일부터 31일까지는 MBC와 SBS, KBS의 연말 시상식이 이어져요. 방송 시각은 각 방송사 공식 편성표로 확인하는 게 좋아요. 공연 뒤의 이야기는 다음 신문에서 전해요.")
f.gloss("세대 generation · 자녀 children · 편성표 programme guide.")
f.box("12월 문화 달력　Culture calendar", [
    ("12월 18일 — KBS 가요대축제", "serif", False, INK, 20, 1.35),
    ("12월 24~25일 — SBS 가요대전 이틀", "serif", False, INK, 20, 1.35),
    ("12월 26일 — KBS 연예대상 밤 9시 20분", "serif", False, INK, 20, 1.35),
    ("12월 29~31일 — MBC·SBS·KBS 연말 시상식", "serif", False, INK, 20, 1.35),
])
f.end_report()

ix = COLX[3]
facts = ["가요대전: 12월 24~25일, 44팀",
         "연예대상: 12월 26일 밤 9시 20분",
         "윈터페스티벌: 52일 동안",
         "한강 마켓: 12월 24~27일"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "문화 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 연말에 보고 싶은 무대는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44 - 60)) * 30.5 + 12 + len(wrap("And you? Which year-end stage do you most want to see? Write two sentences in Korean and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44 - 60, 1.42) + 10
p.para(ix + 22, yy3 + 20, "And you? Which year-end stage do you most want to see? Write two sentences in Korean and send them in.", 20, "sans", False, GREY, CW - 44, 1.42)
by3 = ey3 + eh + 26
btxt = "가요대전 첫날은 보아, 둘째 날은 샤이니의 무대로 막을 내렸어요. 두 밤 모두 일산 킨텍스에서 생방송됐어요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("We will report on the two Gayo Daejeon nights after the show. Check broadcast times in the official SBS guide.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "확인하세요", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "We will report on the two Gayo Daejeon nights after the show. Check broadcast times in the official SBS guide.", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = by3 + bh + 26
image(p, "ddp.jpg", ix, iy3, CW, 185)
cy3b = caption(p, ix, iy3 + 185, CW, "동대문디자인플라자(DDP)의 밤. 서울의 겨울밤 풍경이에요.",
              "사진: lumoplank — CC0 (Wikimedia Commons) · 자료 사진")
print("P3 col3 ends", cy3b)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Page 3 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find answers by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　이해", 25)
e.glossline("Read the page 3 article and choose the correct answer.")
e.ex("A2", "Multiple choice", "A", "The Gayo Daejeon runs December 24–25.",
     "SBS 가요대전은 언제 열려요? A. 12월 24~25일 · B. 12월 18일 · C. 12월 26일", size=20, gap=7)
e.ex("A2", "Multiple choice", "B", "The KBS Entertainment Awards air live December 26 at 9:20 p.m.",
     "KBS 연예대상은 언제 생방송돼요? A. 12월 25일 · B. 12월 26일 · C. 12월 31일", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "Two nights for the first time this year.",
     "올해 가요대전이 이틀 동안 열리는 이유는 무엇이에요? A. 크리스마스가 금요일이라서 · B. 30주년이라서 · C. 팀이 적어서", size=20, gap=7)
e.ex("A2", "Multiple choice", "A", "Two big films opened December 16.",
     "영화 두 편은 언제 개봉했어요? A. 12월 16일 · B. 12월 23일 · C. 12월 24일", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "The Seoul Winter Festival lasts 52 days.",
     "서울윈터페스티벌은 몇 일 동안 열려요? A. 31일 · B. 52일 · C. 25일", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("A2", "Sentence completion", "44", "44 acts in all.",
     "가요대전에는 이틀 합쳐 ___팀이 나와요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "30", "The 30th Gayo Daejeon.",
     "가요대전은 올해 ___주년이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "26", "The KBS Entertainment Awards are December 26.",
     "KBS 연예대상은 12월 ___일 토요일이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("A2", "Sentence completion", "52", "The Seoul Winter Festival lasts 52 days.",
     "서울윈터페스티벌은 ___일 동안 열려요.", instr="Fill in the blank", size=20, gap=7)
e.ex("A2", "Sentence completion", "27", "The Hangang Christmas market runs to December 27.",
     "한강 크리스마스 마켓은 12월 ___일까지 열려요.", instr="Fill in the blank", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("Answer with the numbers and dates from page 3.")
e.ex("A2", "Sentence completion", "18", "The KBS Gayo Daechukje is December 18.",
     "KBS 가요대축제는 12월 ___일에 열려요.", instr="Fill in the blank", size=20, gap=7)
e.ex("A2", "Sentence completion", "16", "Both films opened December 16.",
     "영화 두 편은 12월 ___일에 개봉했어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "23", "New films are due December 23.",
     "새 영화는 12월 ___일에 개봉 예정이에요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "31", "The winter festival runs to January 31.",
     "윈터페스티벌은 내년 1월 ___일까지 열려요.", instr="Fill in the blank", size=20, gap=7)
e.head("D　짝 맞추기", 25)
e.match_set("A2", "Vocabulary matching",
            ["가요대전", "연예대상", "윈터페스티벌", "한강 마켓"],
            ["12월 24일부터 27일까지 열려요",
             "52일 동안 열려요",
             "12월 26일 밤 9시 20분 생방송이에요",
             "처음으로 이틀 동안 열려요"],
            ["d", "c", "b", "a"],
            ["가요대전 = two nights for the first time d", "연예대상 = live December 26 at 9:20 p.m. c", "윈터페스티벌 = 52 days in all b", "한강 마켓 = December 24–27 a"],
            instr="Match the pairs", narrow={2: 340})
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-munhwa.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 스포츠 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("스포츠　Sports", "Lucerna", "레벨 B1　겨울 스포츠와 광주 잔류　Winter sports, Gwangju stay up")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("광주, 연장 끝에 살아남았어요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("광주FC가 K리그1에 남았어요. 승강 플레이오프 1차전은 12월 9일에 1대 1로 비겼어요. 2차전은 12월 12일 토요일 광주월드컵경기장에서 열렸어요. 서울 이랜드가 먼저 골을 넣었어요. 광주는 후반 추가시간에 동점을 만들었어요. 연장 전반 3분, 아이데일이 결승골을 넣었어요. 광주는 2대 1로 이겼고, 두 경기 합계는 3대 2예요. 서울 이랜드는 승격에 실패했어요.")
f.box("승강 플레이오프 결과", [
    ("1차전 — 12월 9일, 1대 1 무승부", "serif", False, INK, 20, 1.35),
    ("2차전 — 12월 12일, 광주 2대 1 승리 (연장)", "serif", False, INK, 20, 1.35),
    ("합계 — 광주 3대 2, K리그1 잔류", "serif", False, INK, 20, 1.35),
    ("결승골 — 연장 전반 3분, 아이데일", "serif", False, INK, 20, 1.35),
])
f.gloss("잔류 staying up · 연장 extra time · 결승골 winning goal · 승격 promotion.")
f.head("스키장은 열렸지만, 따뜻한 12월", 25)
f.para("스키 시즌이 시작됐어요. 강원 지역 스키장은 대부분 문을 열었어요. 하지만 12월 초가 따뜻했어요. 무주덕유산은 12월 6일부터, 비발디파크는 12월 8일부터 임시로 문을 닫았어요. 비발디파크는 12월 15일에 초급 슬로프 하나로 다시 열었어요. 무주덕유산은 16일 만에 12월 22일 낮 12시에 다시 문을 열었어요. 알펜시아 야간 스키는 12월 19일부터예요.")
f.gloss("임시 temporary · 공지 notice · 야간 night-time.")
f.head("크리스마스 당일의 경기", 25)
f.para("크리스마스 당일에도 프로 경기가 열려요. 배구와 농구 경기가 크리스마스 일정에 들어 있어요. 배구는 남자 OK저축은행과 대한항공(오후 2시), 여자 정관장과 GS칼텍스(오후 4시)가 맞붙었어요. 농구는 소노와 현대모비스, LG와 한국가스공사(오후 2시), SK와 삼성(오후 4시 30분)이 맞붙었어요. 서울광장 스케이트장은 12월 24일 새벽 1시까지 열어요. 얼음 위의 크리스마스도 한국의 겨울 풍경이에요.")
f.gloss("대진 fixtures · 일정 schedule · 풍경 scene, view.")
f.head("겨울 스포츠, 안전이 먼저예요", 25)
f.para("스키와 스케이트는 겨울의 즐거움이에요. 하지만 안전이 먼저예요. 스키장에서는 헬멧을 쓰고, 자기 실력에 맞는 슬로프를 고르세요. 스케이트장에서는 장갑을 끼고 천천히 타세요. 사람이 많은 크리스마스 연휴에는 더 조심해야 해요. 몸이 아프면 쉬는 게 좋아요. 독감이 퍼지는 주에는 무리하지 마세요.")
f.gloss("안전 safety · 헬멧 helmet · 실력 ability, level.")
f.end_report()

ly = 1210
p.text(MX, ly + 26, "12월의 스포츠 일정　December sport", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
steps = [
    ("12월 9일", "승강 1차전\n1대 1 무승부"),
    ("12월 12일", "승강 2차전\n광주 2대 1 승리"),
    ("12월 24일", "스케이트장\n새벽 1시까지"),
    ("12월 25일", "크리스마스 경기\n공식 일정 확인"),
]
bw, bh, by0 = 315, 150, ly + 58
for i, (t, d) in enumerate(steps):
    x0 = MX + i * (bw + 15)
    p.rect(x0, by0, bw, bh, fill=PAPER if i != 3 else BOX, stroke=OLIVE if i == 3 else LINE, sw=1.6 if i == 3 else 1.2)
    p.text(x0 + bw / 2, by0 + 40, t, 24, "sans", True, OLIVE, anchor="middle")
    for j, ln in enumerate(d.split("\n")):
        p.text(x0 + bw / 2, by0 + 76 + j * 28, ln, 20, "serif", False, INK, anchor="middle")
p.para(MX, by0 + bh + 34, "위 그림은 12월의 스포츠 일정이에요. 크리스마스 경기 대진은 공식 일정으로 확인하세요.", 20.5, "serif", False, GREY, 1323.5, 1.4)

ix = COLX[3]
image(p, "soccer.jpg", ix, 200, CW, 240)
cy3 = caption(p, ix, 440, CW, "20세기 초 미국의 축구팀.",
              "사진: Bain News Service — Public domain (Wikimedia Commons) · 자료 사진")
facts = ["광주: 합계 3대 2로 잔류",
         "결승골: 연장 전반 3분 아이데일",
         "스키장: 따뜻한 12월, 임시 휴장",
         "스케이트장: 12월 24일 새벽 1시까지"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "스포츠 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Page 4 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find answers by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　이해", 25)
e.glossline("Read the page 4 article and choose the correct answer.")
e.ex("B1", "Multiple choice", "A", "Gwangju stayed up 3–2 on aggregate.",
     "두 경기 합계는 몇 대 몇이에요? A. 3대 2 · B. 2대 1 · C. 1대 1", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "The winner came 3 minutes into extra time.",
     "결승골은 누가 넣었어요? A. 서진석 · B. 아이데일 · C. 민성준", size=20, gap=7)
e.ex("B1", "Multiple choice", "A", "Gwangju beat Seoul E-Land 2–1 in the second leg.",
     "2차전 결과는 무엇이에요? A. 광주 2대 1 승리 · B. 1대 1 무승부 · C. 이랜드 2대 1 승리", size=20, gap=7)
e.ex("B1", "Multiple choice", "B", "Muju Deogyusan closed temporarily from December 6.",
     "무주덕유산은 언제부터 임시로 문을 닫았어요? A. 12월 8일 · B. 12월 6일 · C. 12월 19일", size=20, gap=7)
e.ex("B1", "Multiple choice", "A", "The Seoul Plaza rink is open to 1 a.m. on December 24.",
     "스케이트장은 12월 24일 몇 시까지 열어요? A. 새벽 1시 · B. 밤 10시 · C. 밤 11시", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("Fill in the blank with a suitable word.")
e.ex("B1", "Sentence completion", "3", "Gwangju won 3–2 on aggregate.",
     "두 경기 합계는 ___대 2예요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "12", "The second leg was December 12.",
     "승강 2차전은 12월 ___일 토요일이었어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "아이데일", "He scored the winning goal.",
     "결승골은 ___이 넣었어요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "19", "Night skiing at Alpensia starts December 19.",
     "알펜시아 야간 스키는 12월 ___일부터예요.", instr="Fill in the blank", size=20, gap=7)
e.ex("B1", "Sentence completion", "1", "The rink is open to 1 a.m. on December 24.",
     "스케이트장은 12월 24일 새벽 ___시까지 열어요.", instr="Fill in the blank", size=20, gap=7)
e.head("C　문장 바꾸기", 25)
e.glossline("Change the sentences to the past tense. Every changed sentence is about something in this paper.")
e.ex("B1", "Sentence transformation", "광주가 이랜드를 이겼어요.", "Past tense of 이기다: 이겼어요.",
     "광주가 이랜드를 이겨요. → ___", instr="Rewrite", size=20, gap=7)
e.ex("B1", "Sentence transformation", "아이데일이 결승골을 넣었어요.", "Past tense of 넣다: 넣었어요.",
     "아이데일이 결승골을 넣어요. → ___", instr="Rewrite", size=20, gap=7)
e.ex("B1", "Sentence transformation", "스키장이 문을 열었어요.", "Past tense of 열다: 열었어요.",
     "스키장이 문을 열어요. → ___", instr="Rewrite", size=20, gap=7)
e.ex("B1", "Sentence transformation", "광주는 K리그1에 남았어요.", "Past tense of 남다: 남았어요.",
     "광주는 K리그1에 남아요. → ___", instr="Rewrite", size=20, gap=7)
e.match_set("B1", "Vocabulary matching",
            ["광주FC", "아이데일", "스키장", "스케이트장"],
            ["12월 24일 새벽 1시까지 열어요",
             "합계 3대 2로 잔류했어요",
             "연장 전반 3분 결승골",
             "따뜻한 12월에 임시 휴장했어요"],
            ["b", "c", "d", "a"],
            ["광주FC = stayed up 3–2 on aggregate b", "아이데일 = extra-time winner, 3rd minute c", "스키장 = temporary closures in a warm December d", "스케이트장 = open to 1 a.m. on December 24 a"],
            instr="Match the pairs", head="D　짝 맞추기")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-seupocheu.svg")
print("P4 saved, exercises so far:", len(REG))
