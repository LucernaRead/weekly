# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-fr/svg"
os.makedirs(OUT, exist_ok=True)

# ================= P3 · 문화 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("문화　Culture", "Lucerna", "레벨 A2→B1　연말 큰 방송 마지막 밤들　Dernières nuits des grandes émissions")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-feature")
f.title("연말 큰 방송 마지막 밤들 — 사흘에 여섯 개", 37)
f.byline("Lucerna 편집부　읽기 레벨: A2→B1")
f.para("한국의 연말은 시상식의 계절이에요. 마지막 사흘 밤에 큰 방송이 여섯 개 몰려요. 12월 29일 화요일 밤 8시 50분에는 MBC 방송연예대상이 열려요. 진행은 전현무, 장도연, 미나미예요. 30일 수요일에는 SBS 연예대상과 MBC 연기대상이 열려요. 31일 목요일에는 KBS 연기대상과 SBS 연기대상, 그리고 MBC 가요대제전이 열려요. 대상 결과는 그 밤 생방송에서 나와요 [TO-FILL 2026-12-31].")
f.para("30일 MBC 연기대상은 밤 8시 50분에 시작해요. 진행은 김성주와 이세영이에요. SBS 연예대상 진행은 전현무, 차태현, 주우재예요. 시작 시각은 아직 발표 전이에요 [TO-FILL 2026-12-30]. 31일 KBS 연기대상은 저녁 7시 15분에 시작해요. 진행은 장성규, 최수영, 문상민이에요. SBS 연기대상 진행은 신동엽, 표지훈, 전소영이에요. 시작 시각은 공식 편성표로 확인하세요 [TO-FILL 2026-12-31].")
f.gloss("시상식 remise de prix · 생방송 direct · 진행 animation · 편성표 grille TV.")
f.head("가요대제전, 37팀의 밤", 25)
f.para("12월 31일 목요일 밤 8시 50분, MBC 가요대제전이 열려요. 올해 부제는 '샤라웃'이에요. 에스파와 아이브, 스트레이 키즈 등 37팀이 출연해요. 진행은 민호, 카리나, 도훈이에요. 민호는 네 해째 진행을 맡아요. 방송 중에는 롯데월드타워 카운트다운도 함께 생중계돼요. 무대 순서는 아직 발표 전이에요 [TO-FILL 2026-12-31].")
f.gloss("부제 sous-titre · 출연 se produire · 순서 ordre de passage.")
f.head("지난주 가요대전, 두 밤의 약속", 25)
f.para("지난 신문은 SBS 가요대전 두 밤의 이야기를 약속했어요. 가요대전은 12월 24일과 25일, 일산 킨텍스에서 열려요. 30주년이라 처음으로 이틀 동안 열려요. 이틀 합쳐 44팀이 나와요. 두 밤 무대의 이야기는 공연 뒤에 전해요 [TO-FILL 2026-12-25]. 방송 시각은 SBS 공식 편성표로 확인하세요. 12월 26일 KBS 연예대상 진행은 신동엽, 성시경, 나연으로 보도됐어요 [TO-FILL 2026-12-26].")
f.gloss("약속 promesse · 공연 spectacle · 보도 couverture, reportage.")
f.head("제야음악회와 신년음악회", 25)
f.para("음악으로 새해를 맞는 밤도 있어요. 예술의전당 제야음악회는 12월 31일 밤 10시에 콘서트홀에서 열려요. 1994년부터 이어진 음악회예요. 지휘는 이병욱, 연주는 국립심포니예요. 1월 1일 저녁에는 빈 필하모닉 신년음악회 극장 생중계 안내도 있어요. 극장 안내로 확인하세요.")
f.gloss("음악회 concert · 지휘 direction · 연주 interprétation.")
f.head("시상식, 이렇게 보세요", 25)
f.para("시상식을 볼 때는 날짜와 방송사를 먼저 확인하세요. 29일은 MBC 방송연예대상, 30일은 SBS 연예대상과 MBC 연기대상, 31일은 KBS 연기대상과 SBS 연기대상, 가요대제전이에요. 같은 밤에 두 방송이 겹치기도 해요. 보고 싶은 무대를 먼저 정하세요. 수상 결과는 다음 신문에서 전해요.")
f.gloss("방송사 chaîne TV · 겹치다 se chevaucher · 수상 prix.")
f.box("연말 문화 달력　Calendrier culturel", [
    ("12월 29일 — MBC 방송연예대상 밤 8시 50분", "serif", False, INK, 20, 1.35),
    ("12월 30일 — SBS 연예대상, MBC 연기대상", "serif", False, INK, 20, 1.35),
    ("12월 31일 — KBS·SBS 연기대상, 가요대제전", "serif", False, INK, 20, 1.35),
    ("12월 31일 — 예술의전당 제야음악회 밤 10시", "serif", False, INK, 20, 1.35),
])
f.end_report()

ix = COLX[3]
facts = ["방송연예대상: 12월 29일 밤 8시 50분",
         "가요대제전: 12월 31일, 37팀",
         "KBS 연기대상: 저녁 7시 15분",
         "제야음악회: 밤 10시"]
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44 - 60)) * 30.5 + 12 + len(wrap("Et vous ? Quelle scène voulez-vous surtout voir en fin d'année ? Envoyez-nous deux phrases en coréen.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "당신은?　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44 - 60, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et vous ? Quelle scène voulez-vous surtout voir en fin d'année ? Envoyez-nous deux phrases en coréen.", 20, "sans", False, GREY, CW - 44, 1.42)
by3 = ey3 + eh + 26
btxt = "대상과 수상 결과는 그 밤 생방송에서 나와요. 미리 쓰지 않아요. 결과는 다음 신문에서 전해요."
bh = 62 + len(wrap(btxt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Grand prix et lauréats révélés en direct ce soir-là ; rien d'écrit d'avance, résultats au prochain numéro.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(ix + 22, yy3 + 26, "확인하세요", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, btxt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Grand prix et lauréats révélés en direct ce soir-là ; rien d'écrit d'avance, résultats au prochain numéro.", 20, "sans", False, GREY, CW - 44, 1.42)
iy3 = by3 + bh + 26
image(p, "concert.jpg", ix, iy3, CW, 185)
cy3b = caption(p, ix, iy3 + 185, CW, "공연장의 관객. 2015년에 찍은 사진이에요.",
              "사진: Hannah Rodrigo — CC0 (Wikimedia Commons) · 자료 사진")
print("P3 col3 ends", cy3b)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "연습　Exercices page 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés ; cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　이해", 25)
e.glossline("3면의 글을 읽고 맞는 답을 고르세요.")
e.ex("A2", "Choix multiple", "A", "Récompenses du divertissement MBC, 29 décembre, 20 h 50",
     "MBC 방송연예대상은 언제 열려요? A. 12월 29일 · B. 12월 30일 · C. 12월 31일", size=20, gap=7)
e.ex("A2", "Choix multiple", "B", "Gayo Daejejeon, 31 décembre, 20 h 50",
     "가요대제전은 언제 열려요? A. 12월 29일 · B. 12월 31일 · C. 1월 1일", size=20, gap=7)
e.ex("B1", "Choix multiple", "B", "Six grandes émissions les trois dernières nuits",
     "마지막 사흘 밤 큰 방송은 몇 개예요? A. 세 개 · B. 여섯 개 · C. 두 개", size=20, gap=7)
e.ex("A2", "Choix multiple", "A", "44 groupes au SBS Gayo Daejeon",
     "SBS 가요대전 출연은 몇 팀이에요? A. 44팀 · B. 37팀 · C. 30팀", size=20, gap=7)
e.ex("B1", "Choix multiple", "B", "Minho anime le Gayo Daejejeon pour la quatrième année",
     "민호는 몇 해째 가요대제전 진행을 맡아요? A. 첫해 · B. 네 해째 · C. 열 해째", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("A2", "Compléter la phrase", "37", "37 groupes au Gayo Daejejeon",
     "가요대제전에는 ___팀이 나와요.", instr="Texte à trous", size=20, gap=7)
e.ex("B1", "Compléter la phrase", "29", "Récompenses du divertissement MBC, 29 décembre",
     "MBC 방송연예대상은 12월 ___일 화요일이에요.", instr="Texte à trous", size=20, gap=7)
e.ex("B1", "Compléter la phrase", "31", "Récompenses des dramas KBS, 31 décembre",
     "KBS 연기대상은 12월 ___일 목요일이에요.", instr="Texte à trous", size=20, gap=7)
e.ex("A2", "Compléter la phrase", "44", "44 groupes au SBS Gayo Daejeon",
     "SBS 가요대전은 이틀 합쳐 ___팀이에요.", instr="Texte à trous", size=20, gap=7)
e.ex("A2", "Compléter la phrase", "10", "Concert de la Saint-Sylvestre, 22 h",
     "제야음악회는 밤 ___시에 열려요.", instr="Texte à trous", size=20, gap=7)
e.head("C　숫자와 날짜", 25)
e.glossline("3면의 숫자와 날짜로 답하세요.")
e.ex("A2", "Compléter la phrase", "30", "Récompenses du divertissement SBS, 30 décembre",
     "SBS 연예대상은 12월 ___일에 열려요.", instr="Texte à trous", size=20, gap=7)
e.ex("A2", "Compléter la phrase", "24", "SBS Gayo Daejeon, premier jour, 24 décembre",
     "SBS 가요대전 첫날은 12월 ___일이에요.", instr="Texte à trous", size=20, gap=7)
e.ex("B1", "Compléter la phrase", "1994", "Concert de la Saint-Sylvestre depuis 1994",
     "제야음악회는 ___년부터 이어졌어요.", instr="Texte à trous", size=20, gap=7)
e.ex("B1", "Compléter la phrase", "15", "Récompenses des dramas KBS, 19 h 15",
     "KBS 연기대상은 저녁 7시 ___분에 시작해요.", instr="Texte à trous", size=20, gap=7)
e.head("D　짝 맞추기", 25)
e.match_set("A2", "Associer les mots",
            ["방송연예대상", "가요대제전", "가요대전", "제야음악회"],
            ["12월 24일과 25일, 44팀이에요",
             "12월 31일 밤 10시에 열려요",
             "12월 31일, 37팀이 나와요",
             "12월 29일 밤 8시 50분이에요"],
            ["d", "c", "a", "b"],
            ["방송연예대상 = 29 décembre, 20 h 50, d", "가요대제전 = 31 décembre, 37 groupes, c", "가요대전 = 24–25 décembre, 44 groupes, a", "제야음악회 = 31 décembre, 22 h, b"],
            instr="Associez les paires", narrow={2: 340})
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-munhwa.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · 스포츠 (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("스포츠　Sport", "Lucerna", "레벨 B1　농구장에서 맞는 새해　Le Nouvel An au stade de basket")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P4-feature")
f.title("농구영신 — 농구장에서 새해를 맞아요", 37)
f.byline("Lucerna 편집부　읽기 레벨: B1")
f.para("12월 31일 목요일 밤, 농구장에서 새해를 맞는 경기가 열려요. 이름은 농구영신이에요. 안양 정관장과 서울 삼성의 경기예요. 장소는 안양 정관장 아레나예요. 시작 시각은 밤 9시 30분이에요. 원래 밤 10시였는데, 30분 앞당겨졌어요. 경기가 끝나면 자정이 가까워요. 관객은 농구장에서 새해를 맞아요. 결과는 경기 뒤에 전해요 [TO-FILL 2026-12-31].")
f.box("농구영신 안내", [
    ("날짜 — 12월 31일 목요일 밤", "serif", False, INK, 20, 1.35),
    ("경기 — 안양 정관장 대 서울 삼성", "serif", False, INK, 20, 1.35),
    ("시작 — 밤 9시 30분 (30분 앞당김)", "serif", False, INK, 20, 1.35),
    ("장소 — 안양 정관장 아레나", "serif", False, INK, 20, 1.35),
])
f.gloss("영신 nouvel an · 앞당기다 avancer · 관객 spectateurs.")
f.head("극장에서 함께 보는 밤", 25)
f.para("농구장에 가지 못하는 사람도 함께 볼 수 있어요. CGV 용산에서는 밤 8시 30분에 농구영신 뷰잉파티가 열려요. 큰 화면으로 경기를 보며 새해를 맞아요. 표와 자리는 극장 안내로 확인하세요. 집에서 방송으로 보는 사람도 많아요.")
f.gloss("뷰잉파티 visionnage · 화면 écran · 자리 place.")
f.head("새해 첫날의 배구", 25)
f.para("1월 1일 금요일에도 실내 스포츠가 이어져요. 배구 V리그 새해 첫 경기가 오후로 안내됐어요. 대진과 시각은 KOVO 공식 일정으로 확인하세요 [TO-FILL 2027-01-01]. 겨울에는 농구와 배구 같은 실내 스포츠가 인기예요. 밖은 춥지만 체육관 안은 뜨거워요.")
f.gloss("배구 volley-ball · 실내 en intérieur · 체육관 gymnase.")
f.head("겨울 스포츠, 안전이 먼저예요", 25)
f.para("새해 연휴에는 사람이 많이 모여요. 경기장에서는 출구와 만날 장소를 먼저 정하세요. 스키와 스케이트도 겨울의 즐거움이에요. 스키장에서는 헬멧을 쓰고, 자기 실력에 맞는 슬로프를 고르세요. 몸이 아프면 쉬는 게 좋아요. 독감이 퍼지는 주에는 무리하지 마세요.")
f.gloss("안전 sécurité · 헬멧 casque · 실력 niveau · 무리하다 forcer.")
f.head("겨울방학의 체육관", 25)
f.para("겨울방학에는 학생들이 체육관에 모여요. 농구와 배구를 배우는 교실도 열려요. 운동 전에는 몸을 풀고, 물도 챙기세요. 새해 첫 운동은 가볍게 시작하세요.")
f.end_report()

ly = 1210
p.text(MX, ly + 26, "연말연시 스포츠 일정　Agenda sportif des fêtes", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
steps = [
    ("12월 31일 20:30", "CGV 용산\n뷰잉파티"),
    ("12월 31일 21:30", "농구영신\n정관장 대 삼성"),
    ("1월 1일 오후", "V리그 새해 첫 경기\n공식 일정 확인"),
    ("1월 3일", "사흘 연휴\n마지막 날"),
]
bw, bh, by0 = 315, 150, ly + 58
for i, (t, d) in enumerate(steps):
    x0 = MX + i * (bw + 15)
    p.rect(x0, by0, bw, bh, fill=PAPER if i != 3 else BOX, stroke=OLIVE if i == 3 else LINE, sw=1.6 if i == 3 else 1.2)
    p.text(x0 + bw / 2, by0 + 40, t, 24, "sans", True, OLIVE, anchor="middle")
    for j, ln in enumerate(d.split("\n")):
        p.text(x0 + bw / 2, by0 + 76 + j * 28, ln, 20, "serif", False, INK, anchor="middle")
p.para(MX, by0 + bh + 34, "위 그림은 연말연시 스포츠 일정이에요. V리그 대진은 공식 일정으로 확인하세요.", 20.5, "serif", False, GREY, 1323.5, 1.4)

ix = COLX[3]
image(p, "basket.jpg", ix, 200, CW, 240)
cy3 = caption(p, ix, 440, CW, "이탈리아 시에나의 농구 경기장. 2004년에 찍은 사진이에요.",
              "사진: Sundance Kid — Public domain (Wikimedia Commons) · 자료 사진")
facts = ["농구영신: 12월 31일 밤 9시 30분",
         "경기: 정관장 대 삼성",
         "뷰잉파티: CGV 용산 밤 8시 30분",
         "V리그: 1월 1일 오후, 공식 확인"]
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
p.text(MX, ey + 28, "연습　Exercices page 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés ; cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　이해", 25)
e.glossline("4면의 글을 읽고 맞는 답을 고르세요.")
e.ex("B1", "Choix multiple", "A", "Basket du Nouvel An dès le 31 décembre, 21 h 30",
     "농구영신은 몇 시에 시작해요? A. 밤 9시 30분 · B. 밤 10시 · C. 밤 8시 30분", size=20, gap=7)
e.ex("B1", "Choix multiple", "B", "KGC contre Samsung",
     "농구영신 경기는 어느 팀끼리예요? A. 정관장 대 SK · B. 정관장 대 삼성 · C. 삼성 대 LG", size=20, gap=7)
e.ex("B1", "Choix multiple", "A", "Soirée de visionnage au CGV Yongsan, 20 h 30",
     "뷰잉파티는 어디에서 열려요? A. CGV 용산 · B. 안양 아레나 · C. 고척돔", size=20, gap=7)
e.ex("B1", "Choix multiple", "B", "Coup d'envoi avancé de 30 minutes",
     "시작 시각은 얼마나 앞당겨졌어요? A. 10분 · B. 30분 · C. 1시간", size=20, gap=7)
e.ex("B1", "Choix multiple", "A", "V-League : 1er match le 1er janv. après-midi",
     "V리그 새해 첫 경기는 언제예요? A. 1월 1일 오후 · B. 12월 31일 밤 · C. 1월 3일 아침", size=20, gap=7)
e.head("B　말 넣기", 25)
e.glossline("빈칸에 알맞은 말을 넣으세요.")
e.ex("B1", "Compléter la phrase", "31", "Basket du Nouvel An, 31 décembre",
     "농구영신은 12월 ___일 목요일 밤이에요.", instr="Texte à trous", size=20, gap=7)
e.ex("B1", "Compléter la phrase", "30", "Avancé de 30 minutes",
     "시작 시각은 ___분 앞당겨졌어요.", instr="Texte à trous", size=20, gap=7)
e.ex("B1", "Compléter la phrase", "삼성", "Adversaires : Seoul Samsung",
     "정관장의 상대는 서울 ___이에요.", instr="Texte à trous", size=20, gap=7)
e.ex("B1", "Compléter la phrase", "30", "Soirée de visionnage, 20 h 30",
     "뷰잉파티는 밤 8시 ___분에 열려요.", instr="Texte à trous", size=20, gap=7)
e.ex("B1", "Compléter la phrase", "1", "V-League, 1er janvier",
     "V리그 새해 첫 경기는 1월 ___일이에요.", instr="Texte à trous", size=20, gap=7)
e.head("C　문장 바꾸기", 25)
e.glossline("문장을 과거형으로 바꾸세요. 바꾼 문장은 모두 이 신문에 나온 일이에요.")
e.ex("B1", "Reformuler", "시작 시각이 앞당겨졌어요.", "Passé de 앞당겨지다 : 앞당겨졌어요",
     "시작 시각이 앞당겨져요. → ___", instr="Réécrire", size=20, gap=7)
e.ex("B1", "Reformuler", "관객이 새해를 맞았어요.", "Passé de 맞다 : 맞았어요",
     "관객이 새해를 맞아요. → ___", instr="Réécrire", size=20, gap=7)
e.ex("B1", "Reformuler", "경기가 열렸어요.", "Passé de 열리다 : 열렸어요",
     "경기가 열려요. → ___", instr="Réécrire", size=20, gap=7)
e.ex("B1", "Reformuler", "사람이 많이 모였어요.", "Passé de 모이다 : 모였어요",
     "사람이 많이 모여요. → ___", instr="Réécrire", size=20, gap=7)
e.match_set("B1", "Associer les mots",
            ["농구영신", "뷰잉파티", "V리그", "헬멧"],
            ["스키장에서 써요",
             "12월 31일 밤 9시 30분 경기예요",
             "1월 1일 오후 새해 첫 경기예요",
             "CGV 용산에서 큰 화면으로 봐요"],
            ["b", "d", "c", "a"],
            ["농구영신 = match du 31 décembre, 21 h 30, b", "뷰잉파티 = grand écran au CGV Yongsan, d", "V리그 = 1er janvier après-midi, premier match, c", "헬멧 = porté à la station de ski, a"],
            instr="Associez les paires", head="D　짝 맞추기")
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-seupocheu.svg")
print("P4 saved, exercises so far:", len(REG))
