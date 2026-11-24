# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUGEND　젊은이", "Die Lucerna", "LEVEL B1　Spotify Wrapped, Wichteln & Dschungelcamp　연말 결산, 선물 교환과 정글 캠프")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P5-main")
f.title("Spotify Wrapped kommt — und die Wichtelzeit beginnt", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B1")
f.para("Am Mittwoch, dem 2. Dezember, kommt voraussichtlich Spotify Wrapped 2026 — die große Jahresbilanz: Welche Songs hast du am meisten gehört? Wer ist dein Top-Künstler? Spotify hat kein offizielles Datum genannt, aber seit 2021 erscheint Wrapped immer am Mittwoch nach dem amerikanischen Thanksgiving.")
f.para("So alt ist die Idee des Adventskalenders: Schon im Jahr 1903 gab es einen Adventskalender mit dem Titel „Im Lande des Christkinds“. Die Kinder konnten die Bilder ausschneiden und aufkleben. Das Bild auf dieser Seite zeigt ihn — über 120 Jahre alt, und die Idee lebt noch heute. Heute posten viele ihre Türchen-Videos auf TikTok.")
f.para("Und der Nikolaus? Am 6. Dezember ist Nikolaustag. Am Abend vorher stellen die Kinder ihre Stiefel vor die Tür. Am Morgen finden sie Schokolade, Nüsse und kleine Geschenke darin. In der Nacht vom 5. auf den 6. Dezember kommt er — leise, ohne Lärm.")
f.para("Und das Wichteln? In der Schule und im Büro wird in dieser Woche gewichtelt: Beim Wichteln zieht jeder einen Namen und schenkt dieser Person etwas Kleines. Beim Schrottwichteln sind die Geschenke lustig und nutzlos. Hauptsache, alle lachen.")
f.para("Was macht man nach der Schule im dunklen Dezember? Lesen, was man im Herbst begonnen hat, oder Plätzchen backen: Viele Familien backen in der Adventszeit Plätzchen — mit Mehl, Butter und Zimt. In vielen Familien brennt im Advent eine Kerze auf dem Tisch, und auf dem Kalender leuchtet ein Stern.")
f.para("Auch das Dschungelcamp gehört zur Woche: Die ersten Namen für das Dschungelcamp 2027 machen die Runde — „GZSZ-Star Dschungelcamp 2027“ war einer der meistgesuchten Begriffe in Deutschland. Das Camp startet traditionell im Januar; Namen nennen wir erst, wenn RTL sie bestätigt hat.")
f.gloss("das Wrapped = 연말 결산 · das Wichteln = 선물 교환 · das Schrottwichteln = 우스꽝스러운 선물 교환 · der Top-Künstler = 가장 많이 들은 아티스트 · das Thanksgiving = 추수감사절 (미국).")
f.end_report()

# col 3: facts + vocab + Und Sie (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Spotify Wrapped kommt voraussichtlich am 2. Dezember.",
         "Gezählt wird vom 1. Januar bis etwa Mitte November.",
         "Das Dschungelcamp startet traditionell im Januar."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WRAPPED & WICHTELN", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 facts ends", sy3 + sh)
words = ["das Wrapped — 연말 결산", "das Wichteln — 선물 교환", "der Top-Künstler — 최다 청취 아티스트",
         "die Schokolade — 초콜릿", "die Kerze — 촛불", "der Stern — 별"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JUGENDWÖRTER　청소년 낱말", 24, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "Und Sie? Wer ist Ihr Top-Künstler 2026? Wichteln Sie in der Schule oder im Büro? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 29 * (len(wrap("2026년에 가장 많이 들은 아티스트는 누구예요? 학교나 직장에서 선물 교환을 해요? 독일어로 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) - 1)
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?　여러분은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "2026년에 가장 많이 들은 아티스트는 누구예요? 학교나 직장에서 선물 교환을 해요? 독일어로 두 문장을 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 undsie ends", ey3 + eh)

# ---- Advent calendar image (col 3, below the boxes) ----
iy5 = ey3 + eh + 26
image(p, "christkind.jpg", ix, iy5, CW, 280)
cy5 = caption(p, ix, iy5 + 280, CW,
              "Adventskalender aus dem Jahr 1903: „Im Lande des Christkinds“.",
              "Bild: Richard Ernst Kepler, 1903 — public domain")
print("P5 col3 image ends", cy5)

# ---- Wochenplan wide box (cols 0-2) ----
sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 300, fill=BOX)
p.text(sx + 24, 1162, "DER WOCHENPLAN DER REDAKTION　편집부의 한 주", 24, "sans", True, OLIVE)
planrows = [
    ("Mo 30.11.", "Wochenstart: Adventskranz fertig machen, zweite Kerze bereit legen."),
    ("Di 01.12.", "Erstes Türchen! DFB-Pokal: Bayern – Hertha (20.45 Uhr, RTL)."),
    ("Mi 02.12.", "Spotify Wrapped (voraussichtlich). DFB-Pokal: Frankfurt – Dortmund."),
    ("Do 03.12.", "Handball-EM der Frauen beginnt. Biathlon in Hochfilzen."),
    ("Fr 04.12.", "Barbaratag. Handball: Deutschland – Schweden. Bundesliga: Bayern – Paderborn."),
]
pyy = 1184
for t, txt in planrows:
    p.text(sx + 24, pyy + 24, t, 21, "sans", True, OLIVE)
    p.text(sx + 190, pyy + 24, txt, 21.5, "serif", False, INK)
    pyy += 45

# ---- P5 exercises ----
ey = 1756
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　5쪽 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8쪽　수준이 섞여 있습니다 — 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　LESEVERSTEHEN", 25, gap=6)
e.bridge("5쪽을 읽고 정답을 고르세요.", gap=6)
e.ex("B1", "선택 문제", "A", "Wrapped는 12월 2일 공개 예정",
     "Wann kommt Spotify Wrapped 2026 voraussichtlich? A. am 2. Dezember · B. am 29. November · C. am 6. Dezember", size=22, gap=6)
e.ex("B1", "선택 문제", "B", "«Im Lande des Christkinds» (1903)",
     "Wie heißt der Kalender aus dem Jahr 1903? A. „Weihnachtsmann“ · B. „Christkind“ · C. „Engel“", size=22, gap=6)
e.ex("B1", "선택 문제", "B", "성 니콜라우스는 12월 5일 밤에서 6일에 와요",
     "Wann kommt der Nikolaus? A. am 25. Dezember · B. in der Nacht zum 6. Dezember · C. am 1. Dezember", size=22, gap=6)
e.ex("B1", "선택 문제", "B", "선물 교환: 각자 이름 하나를 뽑아 작은 선물을 준다",
     "Was macht man beim Wichteln? A. Man singt. · B. Man zieht einen Namen und schenkt etwas. · C. Man backt Brot.", size=22, gap=6)
e.ex("A2", "선택 문제", "B", "대림절에는 모든 가정이 쿠키를 구워요",
     "Was backen viele Familien in der Adventszeit? A. Brot · B. Plätzchen · C. Kuchen zum Geburtstag", size=22, gap=6)
e.head("B　WÖRTER AUS DEM TEXT", 25, gap=6)
e.bridge("상자 속 단어로 완성하세요.", gap=6)
e.para("Wrapped · Wichteln · Top-Künstler · Schokolade · Kerze · Stern", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "빈칸 채우기", "Wrapped", "연말 결산",
     "Am 2. Dezember kommt voraussichtlich das Spotify ___.", instr="채우세요", size=22, gap=6)
e.ex("B1", "빈칸 채우기", "Top-Künstler", "가장 많이 들은 아티스트",
     "Wrapped zeigt deinen ___ des Jahres.", instr="채우세요", size=22, gap=6)
e.ex("B1", "빈칸 채우기", "Wichteln", "선물 교환",
     "Beim ___ zieht jeder einen Namen und schenkt etwas Kleines.", instr="채우세요", size=22, gap=6)
e.ex("B1", "빈칸 채우기", "Schokolade", "초콜릿",
     "Am Morgen finden die Kinder ___ in ihren Stiefeln.", instr="채우세요", size=22, gap=6)
e.ex("A2", "빈칸 채우기", "Kerze", "촛불",
     "Im Advent brennt eine ___ auf dem Tisch.", instr="채우세요", size=22, gap=6)
e.ex("A2", "빈칸 채우기", "Stern", "별",
     "Auf dem Adventskalender leuchtet ein ___.", instr="채우세요", size=22, gap=6)
e.head("C　SÄTZE MIT «WEIL»", 25, gap=6)
e.bridge("weil로 두 문장을 이으세요.", gap=6)
e.ex("B1", "바꾸어 쓰기", "Die Kinder freuen sich, weil der Nikolaus kommt.", "weil: 동사는 맨 끝",
     "Die Kinder freuen sich. Der Nikolaus kommt. (weil) → ___", instr="고쳐 쓰세요", size=22, gap=6)
e.ex("B1", "바꾸어 쓰기", "Sie bleibt zu Hause, weil sie Plätzchen backt.", "backt는 문장 끝에 둡니다",
     "Sie bleibt zu Hause. Sie backt Plätzchen. (weil) → ___", instr="고쳐 쓰세요", size=22, gap=6)
e.ex("B1", "바꾸어 쓰기", "Sie geht auf den Markt, weil sie einen Glühwein trinken will.", "will은 맨 끝",
     "Sie geht auf den Markt. Sie will einen Glühwein trinken. (weil) → ___", instr="고쳐 쓰세요", size=22, gap=6)
e.ex("B1", "바꾸어 쓰기", "Sie hört Musik, weil Spotify Wrapped kommt.", "kommt 는 문장 끝에 둔다",
     "Sie hört Musik. Spotify Wrapped kommt. (weil) → ___", instr="고쳐 쓰세요", size=22, gap=6)
e.head("D　RICHTIG ODER FALSCH?", 25, gap=6)
e.bridge("맞나요, 틀렸나요?", gap=6)
e.ex("A2", "맞다/틀리다", "Richtig", "Wrapped는 11월 중순까지 집계한다",
     "Wrapped zählt bis etwa Mitte November. Richtig oder falsch?", instr="맞나요, 틀렸나요?", size=22, gap=6)
e.ex("B1", "맞다/틀리다", "Falsch", "정글 캠프는 1월에 시작한다",
     "Das Dschungelcamp startet im Dezember. Richtig oder falsch?", instr="맞나요, 틀렸나요?", size=22, gap=6)
e.ex("A2", "맞다/틀리다", "Richtig", "우스꽝스러운 선물 교환: 웃기고 쓸모없는 것이 핵심이다",
     "Beim Schrottwichteln sind die Geschenke lustig und nutzlos. Richtig oder falsch?", instr="맞나요, 틀렸나요?", size=22, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jugend.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERTIEFUNG　심화", "Die Lucerna", "LEVEL B2　Haushalt 2027 & zwei Lichterfeste　2027년 예산과 두 빛의 축제")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P6-main")
f.title("Der Haushalt 2027: 560,92 Milliarden — und die Stromsteuer?", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B2")
f.para("Am Freitag, dem 27. November, stimmt der Bundestag über den Bundeshaushalt 2027 ab. Geplant sind Ausgaben von 560,92 Milliarden Euro — so viel wie noch nie. Die Gesamtneuverschuldung liegt bei rund 210,46 Milliarden Euro, mit Sondervermögen für Infrastruktur und Bundeswehr.")
f.para("Zweites Thema: die Stromsteuer. Kanzler Friedrich Merz will sie für alle senken — auf das europäische Mindestmaß von 0,1 Cent pro Kilowattstunde. Heute zahlen Haushalte 2,05 Cent. Am 13. November fehlte noch die Finanzierung. Doch in der Nacht zum 18. November einigte sich der Koalitionsausschuss: Ab 1. Januar 2027 sinkt sie für alle auf 0,1 Cent — zunächst für ein Jahr, bezahlt aus dem EEG-Konto. Die 5,525 Milliarden Euro pro Jahr (2027 bis 2029) für die Netzentgelte sind eine eigene, schon beschlossene Maßnahme.")
f.para("Drittes Thema: die kalte Progression. CSU-Chef Markus Söder fordert, sie auch 2027 auszugleichen (rund 4,2 Milliarden Euro). Hendrik Wüst und Gordon Schnieder (CDU) lehnen das ab, solange die Finanzierung offen ist. Das Ergebnis der Abstimmung steht bei Redaktionsschluss noch aus.")
f.para("Was heißt das für eine Familie? Ein Drei-Personen-Haushalt mit 4.000 Kilowattstunden im Jahr spart etwa 7,75 Euro im Monat — so rechnet Verivox. Nicht viel, sagen die einen. Ein wichtiges Signal, sagen die anderen.")
f.para("Zwei Lichterfeste in einer Woche: Der zweite Advent ist am Sonntag, dem 6. Dezember — die zweite Kerze brennt. Chanukka beginnt am Freitag, dem 4. Dezember — jeden Abend eine Kerze mehr, drei Kerzen am Nikolaustag. Zwei Feste, ein Licht in der dunklen Jahreszeit.")
f.para("Am Sonntag beginnt die zweite Adventswoche — mit Kerzen, Liedern und dem Nikolaus. Die Politik rechnet, die Märkte leuchten: Der Dezember kann beides.")
f.gloss("der Bundeshaushalt = 연방 예산 · die Gesamtneuverschuldung = 총 신규 부채 · das Sondervermögen = 특별기금 · die kalte Progression = 콜드 프로그레션 · das Netzentgelt = 망 이용 요금.")
f.end_report()

# col 3: numbers box + debate box (measured)
ix = COLX[3]
tl = [("560,92", "Milliarden Euro Ausgaben 2027 — Rekord."),
      ("210,46", "Milliarden Euro Neuverschuldung insgesamt."),
      ("5,525", "Milliarden Euro pro Jahr für die Netzentgelte."),
      ("2,05", "Cent Stromsteuer für Haushalte heute."),
      ("4,2", "Milliarden Euro für die kalte Progression.")]
tlh = 45 + 30.5 * len(tl) + 29.11 * sum(len(wrap(t, "serif", False, 20.5, CW - 152)) for yr, t in tl)
p.rect(ix, 200, CW, tlh, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DIE ZAHLEN　숫자", 24, "sans", True, OLIVE)
yy3 += 52
for yr, t in tl:
    p.text(ix + 22, yy3 + 21, yr, 21, "sans", True, OLIVE)
    yy3 = p.para(ix + 130, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 152, 1.42) + 10
print("P6 col3 numbers ends", 200 + tlh)
deb = "Haushalt: Rekordeausgaben — darüber streiten Union, SPD und Opposition. Stromsteuer: Die Senkung für 2027 steht — die Finanzierung danach fehlt."
hy3 = 200 + tlh + 26
hh = 140 + 29.82 * len(wrap(deb, "serif", False, 21, CW - 44)) + 27.69 * (len(wrap("예산: 기록적인 지출 — 연립 여당과 사민당, 야당이 이를 두고 논쟁한다. 전기세: 2027년 인하는 결정됐지만, 그 뒤의 재원이 없다. 콜드 프로그레션: 죄더는 보상을 원하고, 뷔스트와 슈나이더는 기다리려 한다.", "sans", False, 19.5, CW - 44)) - 1)
p.rect(ix, hy3, CW, hh, fill="#f0eee5")
yy3 = hy3 + 16
p.text(ix + 22, yy3 + 26, "DIE DEBATTE IN EINEM SATZ", 22.5, "sans", True, OLIVE)
yy3 += 50
yy3 = p.para(ix + 22, yy3 + 21, deb, 21, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "기록적인 예산을 두고 여야가 논쟁한다. 2027년 전기세 인하는 결정됐지만, 그 뒤의 재원이 없다.", 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", hy3 + hh)

# ---- Der Haushalt in der Woche wide box (cols 0-2) ----
sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 252, fill="#f0eee5")
p.text(sx + 24, 1162, "DER HAUSHALT IN DER WOCHE　이번 주 예산", 24, "sans", True, OLIVE)
p.text(sx + 24, 1210, "HAUSHALTSWOCHE — 24. BIS 27. NOVEMBER", 21, "sans", True, OLIVE)
p.text(sx + 24 + (swd - 48) // 2, 1210, "ADVENT — 6. DEZEMBER", 21, "sans", True, OLIVE)
pro = ["Freitag, 27. November: Schlussabstimmung über den Haushalt 2027.",
       "Danach: Bundesrat und Bundespräsident."]
contra = ["Zweiter Advent: die zweite Kerze brennt.",
          "Nikolaustag: die Stiefel sind gefüllt."]
pyy = 1232
for t in pro:
    pyy2 = p.para(sx + 24, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8
pyy = 1232
for t in contra:
    pyy2 = p.para(sx + 24 + (swd - 48) // 2, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8

# ---- practice chart (full width): opened Advent calendar doors ----
cy = 1420
p.hline(MX, RIGHT, cy - 12, OLIVE, 2)
p.text(MX, cy + 28, "WIE VIELE TÜRCHEN SIND SCHON OFFEN?　작은 문이 몇 개나 열려 있을까?", 26, "sans", True, OLIVE)
bars = [("1. Dezember", 1, "1"),
        ("6. Dezember", 6, "6"),
        ("12. Dezember", 12, "12"),
        ("24. Dezember", 24, "24")]
byy = cy + 54
for lab, v, zh in bars:
    p.text(MX, byy + 26, lab, 22, "serif", True, INK)
    p.text(MX + 360, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(MX + 470, byy + 4, v * 20, 30, fill=OLIVE)
    p.text(MX + 470 + v * 20 + 16, byy + 26, f"{v}", 22, "sans", True, OLIVE)
    byy += 46
p.text(MX, byy + 22, "KALENDERZÄHLUNG DER REDAKTION　편집부 달력 집계 — Geöffnete Türchen bis zu diesem Tag (1. Dezember = 1, 6. Dezember = 6 …). (그날까지 열린 작은 문의 수.)", 19.5, "sans", False, GREY)

# ---- P6 exercises ----
ey = 1752
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　6쪽 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8쪽　수준이 섞여 있습니다 — 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　DAS DIAGRAMM LESEN", 25, gap=6)
e.bridge("위의 달력 집계 그림을 보고 정답을 고르세요.", gap=6)
e.ex("B1", "선택 문제", "A", "12월 1일에 작은 문 1개가 열렸다",
     "Wie viele Türchen sind am 1. Dezember offen? A. 1 · B. 6 · C. 24", size=22, gap=6)
e.ex("B1", "선택 문제", "C", "12월 6일까지 작은 문 6개가 열렸다",
     "Wie viele Türchen sind am 6. Dezember offen? A. 1 · B. 12 · C. 6", size=22, gap=6)
e.ex("B1", "선택 문제", "B", "1+6=7",
     "Am 1. und am 6. Dezember zusammen sind ... Türchen offen. A. 5 · B. 7 · C. 13", size=22, gap=6)
e.ex("B2", "선택 문제", "A", "12월 24일에 가장 많이 열려 있다",
     "An welchem Tag sind die meisten Türchen offen? A. 24. Dezember · B. 12. Dezember · C. 6. Dezember", size=22, gap=6)
e.ex("B1", "선택 문제", "B", "12월 12일까지 12개가 열렸다",
     "Wie viele Türchen sind am 12. Dezember offen? A. 6 · B. 12 · C. 24", size=22, gap=6)
e.ex("B2", "선택 문제", "B", "1+6+12+24=43",
     "Die vier Werte zusammen ergeben... A. 41 · B. 43 · C. 45", size=22, gap=6)
e.head("B　LESEVERSTEHEN (B2)", 25, gap=6)
e.bridge("6쪽을 읽고 정답을 고르세요.", gap=6)
e.ex("B2", "선택 문제", "A", "2027년 예산 5609.2억 유로",
     "Wie hoch sind die Ausgaben im Haushalt 2027? A. 560,92 Milliarden Euro · B. 5,525 Milliarden Euro · C. 7,75 Milliarden Euro", size=22, gap=6)
e.ex("B2", "선택 문제", "B", "가정용 전기세 2.05센트",
     "Wie hoch ist die Stromsteuer für Haushalte heute? A. 0,1 Cent · B. 2,05 Cent · C. 5,4 Cent", size=22, gap=6)
e.ex("B2", "선택 문제", "B", "죄더는 콜드 프로그레션에 대한 보상을 요구한다",
     "Wer fordert den Ausgleich der kalten Progression? A. Hendrik Wüst · B. Markus Söder · C. Gordon Schnieder", size=22, gap=6)
e.ex("B1", "선택 문제", "C", "예산 최종 표결: 11월 27일",
     "Wann ist die Schlussabstimmung über den Haushalt? A. am 13. November · B. am 23. November · C. am 27. November", size=22, gap=6)
e.head("C　GRAMMATIK", 25, gap=6)
e.bridge("괄호 안의 형태로 채우세요.", gap=6)
e.ex("B2", "빈칸 채우기", "wird", "수동태: wird + 과거분사",
     "Der Bundeshaushalt ___ (werden) am 27. November verabschiedet.", instr="채우세요", size=22, gap=6)
e.ex("B2", "빈칸 채우기", "ob", "ob: 간접의문문",
     "Niemand weiß, ___ die Stromsteuer nach 2027 niedrig bleibt.", instr="채우세요", size=22, gap=6)
e.ex("B1", "빈칸 채우기", "sucht", "suchen → sucht",
     "Die Koalition ___ (suchen) noch eine Finanzierung für die Zeit nach 2027.", instr="채우세요", size=22, gap=6)
e.ex("B2", "빈칸 채우기", "beginnt", "beginnen → beginnt",
     "Mit dem zweiten Advent ___ (beginnen) die zweite Adventswoche.", instr="채우세요", size=22, gap=6)
e.head("D　WÖRTER DER DEBATTE", 25, gap=6)
e.bridge("상자 속 단어로 완성하세요.", gap=6)
e.para("Haushalt · Stromsteuer · Mindestmaß · Kilowattstunde", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "빈칸 채우기", "Haushalt", "연방 예산",
     "Der Bundestag stimmt über den ___ 2027 ab.", instr="채우세요", size=22, gap=6)
e.ex("B2", "빈칸 채우기", "Stromsteuer", "전기세",
     "Die ___ für Haushalte beträgt 2,05 Cent.", instr="채우세요", size=22, gap=6)
e.ex("B2", "빈칸 채우기", "Mindestmaß", "최저 기준",
     "Das europäische ___ liegt bei 0,1 Cent.", instr="채우세요", size=22, gap=6)
e.ex("B1", "빈칸 채우기", "Kilowattstunden", "킬로와트시(복수)",
     "Ein Drei-Personen-Haushalt verbraucht 4.000 ___ im Jahr.", instr="채우세요", size=22, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-vertiefung.svg")
print("P6 saved, exercises so far:", len(REG))
