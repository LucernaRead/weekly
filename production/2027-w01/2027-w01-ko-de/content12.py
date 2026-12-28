# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-de/svg"
os.makedirs(OUT, exist_ok=True)

# ================= P1 · 표지 (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 11　제11호", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "매주 한국어로　Jede Woche　한국 사람이 읽는 한국어를 읽어요", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2027년 1월 4일(월) ~ 1월 10일(일)", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "한국어판　VOL.11　얼음축제　소한　골든디스크", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "한국어를 배우는 사람을 위한 주간 신문 — 진짜 한국을, 한국어로", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "금요일 홍천·평창, 토요일 화천", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "강이 얼어야 열리는 얼음축제가 세 곳에서 시작해요.", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "1월 8일 ~ 1월 9일", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "금요일 · 토요일 개막", 18, "sans", False, GOOSE, anchor="end")

hy = 580
p.text(MX, hy + 26, "톱 뉴스　Topmeldung", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "강이 얼어야 열리는 축제, 금요일부터 세 곳이 문을 연다", 56, "serif", True, INK, 1323.5, 1.06)
p.text(MX, hy + 24, "홍천과 평창은 금요일, 화천은 토요일 — 얼음 위에서 물고기를 잡는 주말", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 26, "Lucerna 편집부　읽기 레벨: A2", 17, "sans", False, GREY)
hy += 40
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.lead_para("1월 8일 금요일, 홍천과 평창의 얼음축제가 열려요. 1월 9일 토요일에는 화천도 열려요. 강이 얼어야 열리는 축제예요. 홍천강 꽁꽁축제는 1월 24일까지예요. 평창송어축제는 2월 9일까지, 화천 산천어축제는 1월 31일까지예요.", 24)
f.para("얼음축제의 주인공은 얼음낚시예요. 언 강 위에 구멍을 뚫고 물고기를 잡아요. 화천 얼음낚시는 25,000원이에요. 15,000원은 상품권으로 돌려받아요. 홍천 인삼송어 낚시는 20,000원이에요. 얼음이 얇으면 축제가 늦어져요. 평창은 원래 1월 1일 개막이었는데 1월 8일로 늦어졌어요.", 24)
f.para("이번 주는 연휴 뒤 첫 한 주예요. 1월 4일 월요일부터 회사와 학교가 다시 시작해요. 대학 정시 원서접수도 1월 4일부터 7일까지예요. 1월 5일 화요일 밤 11시 10분에는 소한이 들어요. 소한은 '작은 추위'라는 뜻이에요.", 24)
f.para("화요일 낮에는 삼성전자 발표가 있어요. 한국 시간 1월 5일 낮 12시예요. 수요일 새벽 1시에는 LG전자 발표가 있어요. 두 발표 모두 미국 라스베이거스에서 열려요. 자세한 이야기는 5면에 있어요.", 24)
f.para("주말 밤에는 큰 음악 시상식이 열려요. 제41회 골든디스크어워즈가 1월 9일과 10일 저녁 8시에 베트남 하노이에서 열려요. 22팀이 무대에 올라요. 일요일에는 광화문과 해운대 빛축제가 마지막 날을 맞아요.", 24)
f.para("설 기차표 이야기도 시작돼요. 2027년 설날은 2월 7일 일요일이에요. 설 연휴 기차표는 1월 중에 따로 팔아요. 정확한 날짜는 아직 발표 전이에요. 이번 주는 얼음과 빛, 그리고 새해 첫 출근의 주예요.", 24)
f.gloss("얼음낚시 Eisfischen · 개막 Eröffnung · 소한 kleine Kälte · 시상식 Preisverleihung.")
f.box("숫자로 보는 이번 주　Zahlen", [
    ("3 — 금요일과 토요일에 여는 얼음축제", "serif", False, INK, 20, 1.35),
    ("25,000 — 화천 얼음낚시 값 (원)", "serif", False, INK, 20, 1.35),
    ("22 — 골든디스크 출연 팀", "serif", False, INK, 20, 1.35),
    ("1월 10일 — 광화문·해운대 빛축제 마지막 날", "serif", False, INK, 20, 1.35),
    ("2월 7일 — 2027년 설날 (일요일)", "serif", False, INK, 20, 1.35),
])
f.head("지금 바로 연습　Gleich üben", 25)
f.ex("A2", "Sätze vervollständigen", "8", "Hongcheon/Pyeongchang eröffnen 8. Jan.",
     "홍천과 평창 얼음축제는 1월 ___일에 열려요.", size=19, gap=5)
f.ex("A2", "Sätze vervollständigen", "9", "Hwacheon eröffnet 9. Jan.",
     "화천 얼음축제는 1월 ___일 토요일에 열려요.", size=19, gap=5)
f.ex("A2", "Sätze vervollständigen", "25,000", "Eisfischen Hwacheon 25.000 Won",
     "화천 얼음낚시는 ___원이에요.", size=19, gap=5)
f.ex("A2", "Sätze vervollständigen", "22", "Golden Disc: 22 Acts",
     "골든디스크에는 ___팀이 나와요.", size=19, gap=5)
f.ex("A2", "Sätze vervollständigen", "10", "Gwanghwamun bis 10. Jan.",
     "광화문 빛축제는 1월 ___일이 마지막 날이에요.", size=19, gap=5)
f.ex("A2", "Sätze vervollständigen", "7", "Seollal 2027: 7. Feb.",
     "2027년 설날은 2월 ___일 일요일이에요.", size=19, gap=5)
f.end_report()

gx, gw = COLX[3], CW
gy = 580
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "이번 주 달력", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "1월 4일 ~ 1월 10일의 약속", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "날짜가 정해진 일만 모았어요", 19, "sans", False, GREY)
topics = [
    "1월 4일(월) — 연휴 뒤 첫 출근, 정시 원서 시작",
    "1월 5일(화) — 삼성전자 발표 낮 12시, 밤 소한",
    "1월 6일(수) — LG전자 발표 새벽 1시",
    "1월 8일(금) — 홍천·평창 얼음축제 개막",
    "1월 9일(토) — 화천 개막, 골든디스크 첫날",
    "1월 10일(일) — 골든디스크 둘째 날, 빛축제 마감",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 10
yy_n = p.para(gx + 22, byy + 12, "설 기차표 날짜는 아직 발표 전이에요.", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, yy_n + 26, "자료: 축제 공식 안내 · 코레일", 18.5, "sans", False, GREY)
p.text(gx + 22, yy_n + 54, "한국천문연구원 · 기상청", 19, "sans", False, GREY)
print("P1 calendar sources end", yy_n + 54)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "이번 호의 내용　Inhalt", 24, "sans", True, OLIVE)
som = [
    ("2면", "소한과 빛축제, 설 기차표", "A2"),
    ("3면", "하노이의 골든디스크", "A2→B1"),
    ("4면", "실내 코트의 한 주", "B1"),
    ("5면", "정시 원서와 새 기술 발표", "B1"),
    ("6면", "1월의 돈 일정과 숫자", "B2"),
    ("7면", "날짜와 기간의 말", "A2→B2"),
    ("8면", "시험과 답", "Alle"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1636
p.text(gx, my + 24, "이번 주의 말　Wort der Woche", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「얼음낚시」 — 언 강에 구멍을 뚫고 물고기를 잡아요. 예: '얼음낚시를 해요.'", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "얼음낚시 = Eisfischen.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "modis.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "위성에서 본 겨울 한반도. 북쪽 산에 눈이 보여요. 2017년 2월에 찍은 사진이에요.",
        "사진: Jeff Schmaltz, NASA GSFC — Public domain (Wikimedia Commons) · 자료 사진")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-weekend")
f2.head("이번 주에 확인할 일", 25)
f2.para("얼음 두께와 개막 소식은 축제 공식 안내로 확인하세요. 설 기차표 날짜와 골든디스크 수상 결과도 그날 나와요.", 22.5)
f2.head("이번 주 관심　Diese Woche", 25)
f2.para("얼음축제 세 곳 · 소한 1월 5일 밤 · 골든디스크 22팀 · 빛축제 1월 10일 마감", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "짧은 소식　Kurz gemeldet", 24, "sans", True, OLIVE)
brefs = [
    ("정시", "대학 정시 원서접수 1월 4일부터 7일까지 (5면)"),
    ("농구", "KBL 경기가 한 주 내내 열려요 (4면)"),
    ("돈", "자동차세 연납은 1월 16일부터예요 (6면)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "퀴즈　Blitzquiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Seite 1 lesen, richtig wählen　Antworten S. 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Multiple Choice", "B", "Hwacheon eröffnet Sa., 9. Jan.",
      "화천 얼음축제는 언제 열려요? A. 1월 8일 · B. 1월 9일 · C. 1월 10일", size=21)
qf.ex("A2", "Multiple Choice", "C", "Eisfischen Hwacheon 25.000 Won",
      "화천 얼음낚시는 얼마예요? A. 15,000원 · B. 20,000원 · C. 25,000원", size=21)
qf.ex("A2", "Multiple Choice", "A", "Sohan 5. Jan., 23:10 Uhr",
      "소한은 언제예요? A. 1월 5일 밤 · B. 1월 4일 · C. 1월 10일", size=21)
qf.ex("A2", "Multiple Choice", "B", "Golden Disc in Hanoi",
      "골든디스크는 어디에서 열려요? A. 서울 · B. 하노이 · C. 부산", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pyoji.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · 생활 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("생활　Leben", "Lucerna", "레벨 A2　소한과 빛축제, 설 기차표　Sohan, Lichterfest, Seollal-Zugticket")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("연휴 뒤 첫 한 주, 겨울은 이제부터예요", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2")
f.head("1월 5일 밤, 소한이 들어요", 25)
f.para("1월 5일 화요일 밤 11시 10분, 소한이 들어요. 소한은 '작은 추위'라는 뜻이에요. 24절기 가운데 하나예요. 절기는 태양의 위치로 정해요. 다음 절기 대한은 1월 20일 수요일이에요. 대한은 '큰 추위'라는 뜻이에요. 한국천문연구원 달력 기준이에요.")
f.gloss("소한 kleine Kälte · 절기 Solarterm (einer der 24 Sonnenabschnitte) · 태양 Sonne · 위치 Stellung.")
f.head("빛축제는 일요일에 끝나요", 25)
f.para("서울 광화문 빛축제와 광화문 마켓은 1월 10일 일요일까지예요. 부산 해운대 빛축제도 1월 10일까지예요. 청계천 빛초롱축제는 1월 31일까지 이어져요. 동대문디자인플라자(DDP) 서울라이트도 1월 31일까지예요. 이번 주말이 광화문 빛을 보는 마지막 주말이에요.")
f.gloss("빛축제 Lichterfest · 마지막 letzte · 이어지다 weitergehen.")
f.head("설 기차표, 날짜는 아직이에요", 25)
f.para("2027년 설날은 2월 7일 일요일이에요. 설 연휴는 2월 6일 토요일부터 9일 화요일까지 나흘이에요. 2월 9일은 대체공휴일이에요. 설 기차표는 2월 5일부터 9일까지 달리는 기차가 대상이에요. 코레일은 1월 중에 따로 판다고 안내했어요. 정확한 예매 날짜는 아직 발표 전이에요 [TO-FILL 2027-01-10].")
f.gloss("설날 Mondneujahr · 연휴 freie Tage · 기차표 Zugticket · 예매 Vorverkauf.")
f.head("날씨 전망, 춥지만 평년 수준이에요", 25)
f.para("기상청 전망으로는 1월 4일부터 10일까지 기온이 평년보다 높을 확률이 40%, 비슷할 확률이 40%, 낮을 확률이 20%예요. 그래도 아침은 추워요. 얼음축제에 갈 때는 따뜻한 옷과 장갑, 모자를 챙기세요. 주말 날씨는 단기예보로 확인하세요 [TO-FILL 2027-01-08].")
f.gloss("전망 Wettervorhersage / Prognose · 평년 Durchschnitt · 장갑 Handschuhe · 챙기다 mitnehmen.")
f.head("얼음 위에서는 조심하세요", 25)
f.para("얼음축제는 얼음이 두꺼워야 열려요. 평창송어축제는 강이 얼지 않아서 개막이 1월 1일에서 1월 8일로 늦어졌어요. 인제 빙어축제는 1월 4일에 열지 말지 정해요 [TO-FILL 2027-01-04]. 축제장에서는 정해진 곳에서만 얼음낚시를 하세요. 가기 전에 공식 안내를 확인하세요.")
f.gloss("두껍다 dick · 늦어지다 sich verspäten · 정하다 festlegen · 확인하다 prüfen.")
f.box("이번 주 생활 달력　Kalender", [
    ("1월 4일 — 연휴 뒤 첫 출근·등교", "serif", False, INK, 20, 1.35),
    ("1월 5일 밤 11시 10분 — 소한", "serif", False, INK, 20, 1.35),
    ("1월 8일 — 홍천·평창 얼음축제 개막", "serif", False, INK, 20, 1.35),
    ("1월 10일 — 광화문·해운대 빛축제 마지막 날", "serif", False, INK, 20, 1.35),
])
f.box("설 연휴 미리 보기　Seollal-Vorschau", [
    ("설날 — 2월 7일 일요일", "serif", False, INK, 20, 1.35),
    ("연휴 — 2월 6일부터 9일까지 나흘", "serif", False, INK, 20, 1.35),
    ("기차표 대상 — 2월 5일부터 9일까지 기차", "serif", False, INK, 20, 1.35),
])
f.head("첫 한 주, 천천히 시작하세요", 25)
f.para("연휴 뒤 첫 한 주는 몸이 무거워요. 월요일에는 일찍 자고, 화요일에는 가볍게 운동하세요. 주말에는 얼음축제나 빛축제에 가 보세요. 일요일 저녁에는 다음 주를 준비하세요. 겨울은 길어요. 천천히, 그러나 매일 조금씩 움직이세요.")
f.end_report()

ix = COLX[3]
image(p, "ddp.jpg", ix, 200, CW, 230)
cy3 = caption(p, ix, 430, CW, "동대문디자인플라자(DDP)의 밤. 서울라이트는 1월 31일까지예요.",
              "사진: lumoplank — CC0 (Wikimedia Commons) · 자료 사진")
facts = ["소한: 1월 5일 밤 11시 10분",
         "대한: 1월 20일 수요일",
         "설날: 2월 7일 일요일",
         "빛축제 마감: 1월 10일 일요일"]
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
etvous = "당신은? 얼음축제와 빛축제 중 어디에 가고 싶어요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Und du? Eisfest oder Lichterfest — wohin möchtest du? Schick uns zwei Sätze auf Koreanisch.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Und du? Eisfest oder Lichterfest — wohin möchtest du? Schick uns zwei Sätze auf Koreanisch.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "축제의 날짜　Festdaten", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "1월의 주말", 20, "sans", False, GREY, anchor="end")
words = [
    ("1월 8일", "홍천·평창 얼음축제가 열려요", "Hongcheon + Pyeongchang: 8. Jan."),
    ("1월 9일", "화천 얼음축제가 열려요", "Hwacheon: 9. Jan."),
    ("1월 10일", "광화문 빛축제가 끝나요", "Gwanghwamun endet 10. Jan."),
    ("1월 31일", "청계천 빛축제가 끝나요", "Cheonggyecheon endet 31. Jan."),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 228, "문장으로 외워요: 「화천 얼음축제는 1월 9일에 열려요.」", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Übungen zu Seite 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Stufen gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　이해", 25)
e.glossline("2면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Multiple Choice", "A", "Sohan 5. Jan., 23:10 Uhr",
     "소한은 언제예요? A. 1월 5일 밤 · B. 1월 4일 · C. 1월 10일", size=19, gap=6)
e.ex("A2", "Multiple Choice", "B", "Gwanghwamun bis 10. Jan.",
     "광화문 빛축제는 언제까지예요? A. 1월 8일 · B. 1월 10일 · C. 1월 31일", size=19, gap=6)
e.ex("A2", "Multiple Choice", "B", "Seollal So., 7. Feb.",
     "2027년 설날은 언제예요? A. 1월 1일 · B. 2월 7일 · C. 2월 9일", size=19, gap=6)
e.ex("A2", "Multiple Choice", "A", "Pyeongchang verschoben: Fluss nicht gefroren",
     "평창 개막이 늦어진 이유는 무엇이에요? A. 강이 얼지 않아서 · B. 비가 와서 · C. 사람이 없어서", size=19, gap=6)
e.ex("A2", "Multiple Choice", "B", "Seollal: vier freie Tage",
     "설 연휴는 며칠이에요? A. 사흘 · B. 나흘 · C. 닷새", size=19, gap=6)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Sätze vervollständigen", "5", "Sohan am 5. Jan.",
     "소한은 1월 ___일 밤에 들어요.", instr="Lücken füllen", size=19, gap=6)
e.ex("A2", "Sätze vervollständigen", "10", "Gwanghwamun endet 10. Jan.",
     "광화문 빛축제는 1월 ___일에 끝나요.", instr="Lücken füllen", size=19, gap=6)
e.ex("A2", "Sätze vervollständigen", "7", "Seollal am 7. Feb.",
     "설날은 2월 ___일 일요일이에요.", instr="Lücken füllen", size=19, gap=6)
e.ex("A2", "Sätze vervollständigen", "얼음낚시", "Angeln auf dem Eis",
     "언 강에서 ___를 해요.", instr="Lücken füllen", size=19, gap=6)
e.ex("B1", "Sätze vervollständigen", "20", "Daehan am 20. Jan.",
     "대한은 1월 ___일 수요일이에요.", instr="Lücken füllen", size=19, gap=6)
e.head("C　숫자와 날짜", 25)
e.glossline("1면과 2면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Sätze vervollständigen", "4", "Arbeitsbeginn Mo., 4. Jan.",
     "연휴 뒤 첫 출근은 1월 ___일 월요일이에요.", instr="Lücken füllen", size=19, gap=6)
e.ex("A2", "Sätze vervollständigen", "8", "Hongcheon/Pyeongchang 8. Jan.",
     "홍천 얼음축제는 1월 ___일 금요일에 열려요.", instr="Lücken füllen", size=19, gap=6)
e.ex("A2", "Sätze vervollständigen", "31", "Cheonggyecheon bis 31. Jan.",
     "청계천 빛축제는 1월 ___일까지예요.", instr="Lücken füllen", size=19, gap=6)
e.ex("B1", "Sätze vervollständigen", "40", "40 % Chance auf mildere Temperaturen",
     "기온이 평년보다 높을 확률은 ___%예요.", instr="Lücken füllen", size=19, gap=6, bw=354)
e.match_set("A2", "Wörter zuordnen",
            ["소한", "얼음낚시", "빛축제", "설날"],
            ["2월 7일, 떡국을 먹는 날이에요",
             "1월 5일 밤에 드는 절기예요",
             "밤에 빛을 보는 축제예요",
             "언 강에서 물고기를 잡아요"],
            ["b", "d", "c", "a"],
            ["소한=Solarterm am 5. Jan. abends, b", "얼음낚시=Angeln auf gefrorenem Fluss, d", "빛축제=Lichterfest am Abend, c", "설날=7. Feb., Tag der Reiskuchensuppe, a"],
            instr="Paare zuordnen", head="D　짝 맞추기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-saenghwal.svg")
print("P2 saved, exercises so far:", len(REG))
