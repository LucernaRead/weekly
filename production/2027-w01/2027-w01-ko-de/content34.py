# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-de/svg"
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 문화 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("문화　Kultur", "Lucerna", "레벨 A2→B1　골든디스크 하노이의 두 밤　Golden Disc: zwei Nächte in Hanoi")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("골든디스크, 올해는 하노이에서 두 밤", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2→B1")
f.para("제41회 골든디스크어워즈가 1월 9일 토요일과 10일 일요일에 열려요. 장소는 베트남 하노이의 베트남 전시센터 야외 특설무대예요. 베트남에서 열리는 것은 처음이에요. 두 날 모두 한국 시간 저녁 8시에 시작해요. 하노이 시간으로는 저녁 6시예요. 진행은 가수 성시경과 배우 문가영이 맡아요. 수상 결과는 그 밤 무대에서 발표돼요 [TO-FILL 2027-01-10].")
f.para("출연은 이틀 합쳐 22팀이에요. 하루에 11팀씩 무대에 올라요. 첫날에는 제로베이스원과 코르티스 등이 나와요. 둘째 날에는 아이브와 화사, 박재범 등이 나와요. 인기상 투표는 1월 3일 일요일 밤 11시 30분에 마감됐어요. 한국 중계 채널은 공식 안내로 확인하세요 [TO-FILL 2027-01-09].")
f.gloss("시상식 Preisverleihung · 무대 Bühne · 진행 Moderation · 출연 Auftritt · 투표 Abstimmung.")
f.head("왜 하노이에서 열려요?", 25)
f.para("골든디스크는 한국 음악을 기리는 시상식이에요. 최근에는 다른 나라 도시에서 열리기도 해요. 올해는 베트남 하노이가 무대예요. 한국 팬은 방송과 생중계로 봐요. 하노이 현장에는 베트남 팬도 모여요. 무대 순서와 부문별 시상 날짜는 공식 안내로 확인하세요 [TO-FILL 2027-01-09].")
f.gloss("기리다 ehren · 현장 vor Ort · 순서 Reihenfolge · 부문 Kategorie.")
f.head("빛축제도 문화예요", 25)
f.para("이번 주말 문화는 무대만이 아니에요. 광화문 빛축제와 해운대 빛축제가 1월 10일 일요일에 끝나요. 청계천 빛초롱축제는 1월 31일까지 이어져요. 얼음축제장에서는 낮에 얼음낚시를 하고, 밤에는 빛을 봐요. 겨울 문화는 추위와 함께해요. 따뜻하게 입고 가세요.")
f.gloss("문화 Kultur · 이어지다 weitergehen · 추위 Kälte.")
f.head("지난 신문의 약속", 25)
f.para("지난 신문은 독자 편지와 8면 쓰기 우수작을 약속했어요. 아직 실제 편지는 오지 않았어요. 그래서 이번 주도 편집부 예를 싣고, 약속은 다음 주로 이어져요. 자세한 안내는 7면에 있어요. 여러분의 한국어를 기다려요.")
f.gloss("약속 Versprechen · 실제 wirklich · 안내 Hinweis.")
f.head("주말 문화, 이렇게 고르세요", 25)
f.para("토요일 낮에는 화천 얼음축제, 저녁에는 골든디스크 첫날을 보세요. 일요일에는 광화문 빛축제 마지막 날을 보고, 저녁 8시에 골든디스크 둘째 날을 보세요. 수상 결과는 미리 쓰지 않아요. 결과는 다음 신문에서 전해요.")
f.gloss("고르다 wählen · 수상 Auszeichnung · 결과 Ergebnis.")
f.box("주말 문화 달력　Kulturkalender", [
    ("1월 9일 — 화천 얼음축제 개막, 골든디스크 첫날", "serif", False, INK, 20, 1.35),
    ("1월 10일 — 골든디스크 둘째 날 저녁 8시", "serif", False, INK, 20, 1.35),
    ("1월 10일 — 광화문·해운대 빛축제 마지막 날", "serif", False, INK, 20, 1.35),
    ("1월 31일 — 청계천 빛초롱축제 마지막 날", "serif", False, INK, 20, 1.35),
])
f.end_report()

ix = COLX[3]
facts = ["골든디스크: 1월 9일과 10일 저녁 8시",
         "장소: 베트남 하노이 야외 무대",
         "출연: 이틀 합쳐 22팀",
         "진행: 성시경과 문가영"]
sy3 = 200 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "문화 달력", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "당신은? 골든디스크에서 보고 싶은 무대는 무엇이에요? 한국어로 두 문장 써서 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44 - 60)) * 30.5 + 12 + len(wrap("Und du? Welchen Auftritt der Golden Disc möchtest du sehen? Schick uns zwei Sätze auf Koreanisch.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44 - 60, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Und du? Welchen Auftritt der Golden Disc möchtest du sehen? Schick uns zwei Sätze auf Koreanisch.", 20, "sans", False, GREY, CW - 44, 1.42)
by3 = ey3 + eh + 26
btxt = "수상 결과는 그 밤 무대에서 발표돼요. 미리 쓰지 않아요. 결과는 다음 신문에서 전해요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Die Preisträger werden erst am Abend bekannt gegeben; wir schreiben nichts vor und berichten nächste Woche.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "확인하세요", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Die Preisträger werden erst am Abend bekannt gegeben; wir schreiben nichts vor und berichten nächste Woche.", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = by3 + bh + 26
image(p, "concert.jpg", ix, iy3, CW, 185)
cy3b = caption(p, ix, iy3 + 185, CW, "공연장의 관객. 2015년에 찍은 사진이에요.",
              "사진: Hannah Rodrigo — CC0 (Wikimedia Commons) · 자료 사진")
print("P3 col3 ends", cy3b)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Übungen zu Seite 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Stufen gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　이해", 25)
e.glossline("3면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Multiple Choice", "A", "Golden Disc 9. und 10. Jan.",
     "골든디스크는 언제 열려요? A. 1월 9일과 10일 · B. 1월 4일과 5일 · C. 2월 7일", size=20, gap=7)
e.ex("A2", "Multiple Choice", "B", "Golden Disc in Hanoi",
     "골든디스크 장소는 어디예요? A. 서울 · B. 하노이 · C. 부산", size=20, gap=7)
e.ex("B1", "Multiple Choice", "B", "22 Acts an zwei Tagen",
     "출연은 이틀 합쳐 몇 팀이에요? A. 11팀 · B. 22팀 · C. 37팀", size=20, gap=7)
e.ex("A2", "Multiple Choice", "A", "Beliebtheits-Abstimmung endete 3. Jan.",
     "인기상 투표 마감은 언제예요? A. 1월 3일 밤 · B. 1월 9일 밤 · C. 1월 10일 밤", size=20, gap=7)
e.ex("B1", "Multiple Choice", "B", "Moderation: Sung Si-kyung und Moon Ga-young",
     "진행은 누구예요? A. 민호와 카리나 · B. 성시경과 문가영 · C. 신동엽과 나연", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Sätze vervollständigen", "22", "Golden Disc: 22 Acts gesamt",
     "골든디스크에는 ___팀이 나와요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "9", "Golden Disc Tag eins: 9. Jan.",
     "골든디스크 첫날은 1월 ___일 토요일이에요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "10", "Golden Disc Tag zwei: 10. Jan.",
     "골든디스크 둘째 날은 1월 ___일 일요일이에요.", instr="Lücken füllen", size=20, gap=7)
e.ex("A2", "Sätze vervollständigen", "11", "11 Acts pro Tag",
     "하루에 ___팀씩 무대에 올라요.", instr="Lücken füllen", size=20, gap=7)
e.ex("A2", "Sätze vervollständigen", "8", "Beginn 20 Uhr",
     "골든디스크는 저녁 ___시에 시작해요.", instr="Lücken füllen", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("3면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Sätze vervollständigen", "41", "41. Golden Disc",
     "올해 골든디스크는 제___회예요.", instr="Lücken füllen", size=20, gap=7)
e.ex("A2", "Sätze vervollständigen", "3", "Abstimmung endete 3. Jan.",
     "인기상 투표는 1월 ___일에 마감됐어요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "6", "18 Uhr Hanoi-Zeit",
     "하노이 시간으로는 저녁 ___시예요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "31", "Cheonggyecheon bis 31. Jan.",
     "청계천 빛축제는 1월 ___일까지예요.", instr="Lücken füllen", size=20, gap=7)
e.head("D　짝 맞추기", 25)
e.match_set("A2", "Wörter zuordnen",
            ["골든디스크", "인기상 투표", "빛축제", "얼음낚시"],
            ["언 강에서 물고기를 잡아요",
             "1월 10일에 광화문에서 끝나요",
             "1월 9일과 10일 하노이에서 열려요",
             "1월 3일 밤에 마감됐어요"],
            ["c", "d", "b", "a"],
            ["골든디스크=9.–10. Jan. in Hanoi, c", "인기상 투표=Abstimmung endete 3. Jan. abends, d", "빛축제=endet 10. Jan. in Gwanghwamun, b", "얼음낚시=Angeln auf gefrorenem Fluss, a"],
            instr="Paare zuordnen", narrow={2: 340})
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-munhwa.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 스포츠 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("스포츠　Sport", "Lucerna", "레벨 B1　실내 코트의 한 주　Eine Woche Hallensport")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("실내 코트의 한 주 — 농구와 배구가 매일 열려요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("겨울에는 실내 스포츠가 인기예요. 남자 프로농구 KBL 경기가 이번 주 내내 열려요. 1월 4일 월요일에는 부산 KCC와 안양 정관장이 만나요. 5일에는 고양 소노와 서울 삼성, 6일에는 대구 한국가스공사와 서울 SK가 만나요. 7일에는 서울 삼성과 원주 DB, 8일에는 부산 KCC와 창원 LG가 만나요. 주말인 9일과 10일에는 하루에 세 경기씩 열려요. 시각과 결과는 공식 일정으로 확인하세요 [TO-FILL 2027-01-10].")
f.box("KBL 이번 주 안내", [
    ("1월 4일 — 부산 KCC 대 안양 정관장", "serif", False, INK, 20, 1.35),
    ("1월 5일 — 고양 소노 대 서울 삼성", "serif", False, INK, 20, 1.35),
    ("1월 7일 — 서울 삼성 대 원주 DB", "serif", False, INK, 20, 1.35),
    ("1월 9일·10일 — 하루 세 경기씩", "serif", False, INK, 20, 1.35),
])
f.gloss("실내 drinnen · 경기 Spiel · 만나다 aufeinandertreffen · 공식 offiziell.")
f.head("배구 V리그도 이어져요", 25)
f.para("배구 V리그도 같은 주에 열려요. 여자부는 1월 7일에 현대건설과 흥국생명이 만나요. 8일에는 정관장과 한국도로공사, 9일에는 페퍼저축은행과 기업은행이 만나요. 10일 일요일에는 현대건설과 GS칼텍스가 만나요. 대진은 보도 기준이에요. 최종 일정은 KOVO 공식 일정으로 확인하세요 [TO-FILL 2027-01-10].")
f.gloss("배구 Volleyball · 대진 Paarung · 최종 endgültig.")
f.head("얼음 위의 스포츠", 25)
f.para("주말에는 얼음 위에서도 운동해요. 얼음축제장에서 얼음낚시를 하고, 썰매를 타요. 스키와 스케이트도 겨울의 즐거움이에요. 스키장에서는 헬멧을 쓰고, 자기 실력에 맞는 슬로프를 고르세요. 몸이 아프면 쉬는 게 좋아요.")
f.gloss("썰매 Schlitten · 헬멧 Helm · 실력 Können.")
f.head("겨울 스포츠, 안전이 먼저예요", 25)
f.para("경기장에서는 출구와 만날 장소를 먼저 정하세요. 사람이 많은 곳에서는 천천히 걸으세요. 얼음 위에서는 정해진 곳에서만 놀아요. 얇은 얼음은 위험해요. 안전이 즐거움보다 먼저예요.")
f.gloss("안전 Sicherheit · 출구 Ausgang · 위험하다 gefährlich.")
f.head("겨울방학의 체육관", 25)
f.para("겨울방학에는 학생들이 체육관에 모여요. 농구와 배구를 배우는 교실도 열려요. 운동 전에는 몸을 풀고, 물도 챙기세요. 새해 첫 운동은 가볍게 시작하세요.")
f.end_report()

ly = 1210
p.text(MX, ly + 26, "이번 주 스포츠 일정　Sportkalender", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
steps = [
    ("1월 4일 월요일", "KBL\nKCC 대 정관장"),
    ("1월 7일 목요일", "V리그 여자부\n현대건설 대 흥국생명"),
    ("1월 9일 토요일", "KBL 세 경기\n화천 얼음축제 개막"),
    ("1월 10일 일요일", "KBL 세 경기\n빛축제 마지막 날"),
]
bw, bh, by0 = 315, 150, ly + 58
for i, (t, d) in enumerate(steps):
    x0 = MX + i * (bw + 15)
    p.rect(x0, by0, bw, bh, fill=PAPER if i != 3 else BOX, stroke=OLIVE if i == 3 else LINE, sw=1.6 if i == 3 else 1.2)
    p.text(x0 + bw / 2, by0 + 40, t, 24, "sans", True, OLIVE, anchor="middle")
    for j, ln in enumerate(d.split("\n")):
        p.text(x0 + bw / 2, by0 + 76 + j * 28, ln, 20, "serif", False, INK, anchor="middle")
p.para(MX, by0 + bh + 34, "위 그림은 이번 주 스포츠 일정이에요. 시각은 공식 일정으로 확인하세요.", 20.5, "serif", False, GREY, 1323.5, 1.4)

ix = COLX[3]
image(p, "basket.jpg", ix, 200, CW, 240)
cy3 = caption(p, ix, 440, CW, "이탈리아 시에나의 농구 경기장. 2004년에 찍은 사진이에요.",
              "사진: Sundance Kid — Public domain (Wikimedia Commons) · 자료 사진")
facts = ["KBL: 1월 4일부터 10일까지 매일 경기",
         "주말: 하루 세 경기씩",
         "V리그 여자부: 1월 7일부터 10일까지",
         "시각·결과: 공식 일정 확인"]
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
p.text(MX, ey + 28, "연습　Übungen zu Seite 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Stufen gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　이해", 25)
e.glossline("4면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Multiple Choice", "A", "4. Jan.: KCC gegen Jung Kwan Jang",
     "1월 4일 KBL 경기는 어느 팀끼리예요? A. KCC 대 정관장 · B. 삼성 대 DB · C. 소노 대 삼성", size=20, gap=7)
e.ex("B1", "Multiple Choice", "B", "Wochenende: drei Spiele pro Tag",
     "주말 KBL 경기는 하루에 몇 경기예요? A. 한 경기 · B. 세 경기 · C. 다섯 경기", size=20, gap=7)
e.ex("B1", "Multiple Choice", "A", "7. Jan.: Hyundai E&C gegen Heungkuk",
     "1월 7일 V리그 여자부 경기는요? A. 현대건설 대 흥국생명 · B. 정관장 대 도로공사 · C. 현대건설 대 GS칼텍스", size=20, gap=7)
e.ex("B1", "Multiple Choice", "B", "Hallensport im Winter beliebt",
     "겨울에 인기 있는 스포츠는 무엇이에요? A. 수영 · B. 실내 스포츠 · C. 야구", size=20, gap=7)
e.ex("B1", "Multiple Choice", "A", "Helm im Skigebiet",
     "스키장에서는 무엇을 써요? A. 헬멧 · B. 모자만 · C. 선글라스만", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Sätze vervollständigen", "4", "KBL-Woche beginnt 4. Jan.",
     "KBL 이번 주 경기는 1월 ___일 월요일부터예요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "3", "Wochenende: drei Spiele",
     "주말에는 하루에 ___경기씩 열려요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "삼성", "5. Jan.: Goyang gegen Seoul Samsung",
     "1월 5일 고양 소노의 상대는 서울 ___이에요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "7", "Frauen-Volleyball 7. Jan.: Hyundai gegen Heungkuk",
     "V리그 여자부 현대건설 경기는 1월 ___일이에요.", instr="Lücken füllen", size=20, gap=7)
e.ex("B1", "Sätze vervollständigen", "10", "10. Jan.: Hyundai gegen GS",
     "현대건설과 GS칼텍스는 1월 ___일에 만나요.", instr="Lücken füllen", size=20, gap=7)
e.head("C　문장 바꾸기", 25)
e.glossline("문장을 과거형으로 바꾸세요. 바꾼 문장은 모두 이 신문에 나온 일이에요.")
e.ex("B1", "Sätze umformen", "경기가 열렸어요.", "Vergangenheit von 열리다: 열렸어요",
     "경기가 열려요. → ___", instr="Umschreiben", size=20, gap=7)
e.ex("B1", "Sätze umformen", "사람이 많이 모였어요.", "Vergangenheit von 모이다: 모였어요",
     "사람이 많이 모여요. → ___", instr="Umschreiben", size=20, gap=7)
e.ex("B1", "Sätze umformen", "개막이 늦어졌어요.", "Vergangenheit von 늦어지다: 늦어졌어요",
     "개막이 늦어져요. → ___", instr="Umschreiben", size=20, gap=7)
e.ex("B1", "Sätze umformen", "투표가 마감됐어요.", "Vergangenheit von 마감되다: 마감됐어요",
     "투표가 마감돼요. → ___", instr="Umschreiben", size=20, gap=7)
e.match_set("B1", "Wörter zuordnen",
            ["KBL", "V리그", "얼음낚시", "헬멧"],
            ["스키장에서 써요",
             "남자 프로농구예요",
             "언 강에서 물고기를 잡아요",
             "배구 리그예요"],
            ["b", "d", "c", "a"],
            ["KBL=Männer-Profi-Basketball, b", "V리그=Volleyball-Liga, d", "얼음낚시=Angeln auf gefrorenem Fluss, c", "헬멧=trägt man im Skigebiet, a"],
            instr="Paare zuordnen", head="D　짝 맞추기")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-seupocheu.svg")
print("P4 saved, exercises so far:", len(REG))
