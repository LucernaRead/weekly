# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR　문화", "Die Lucerna", "A2 → B1　Drei Lichterfeste & der Christkindlesmarkt　세 가지 빛의 축제와 크리스마스 마켓")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Drei Lichterfeste — Advent, Chanukka, Lucia", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2 → B1")
f.para("Drei Feste, ein Thema: Licht in der dunklen Jahreszeit. Der Advent wartet auf Weihnachten: Jede Woche brennt eine Kerze mehr auf dem Adventskranz — am Sonntag, dem 13. Dezember, sind es drei. Advent heißt Ankunft: Die Christen warten auf die Ankunft Jesu.")
f.para("Chanukka ist das jüdische Lichterfest: Es erinnert an die Wiedereinweihung des Tempels in Jerusalem vor über 2.000 Jahren. Acht Nächte lang wird jeden Abend eine Kerze mehr an der Chanukkia angezündet — dazu kommt der Schamasch, die neunte Kerze, mit der man die anderen anzündet. Insgesamt brennen 36 Kerzen plus Schamasch. Chanukka endet am Samstag, dem 12. Dezember.")
f.para("Lucia ist das Fest der Lichtträgerin: Am 13. Dezember ziehen in Schweden weiß gekleidete Chöre mit Kerzen durch die Dunkelheit. Lucia trägt einen Kranz mit Kerzen auf dem Kopf. Dazu gibt es Lussekatter — Safrangebäck —, Pepparkakor und Glögg. Auch in Deutschland feiern schwedische Gemeinden in Hamburg, Berlin und Frankfurt Luciakonzerte.")
f.para("Was verbindet die drei Feste? Alle feiern Licht, wenn die Tage am kürzesten sind. Alle bringen Familien zusammen — zu Hause, am Tisch, mit Kerzen. Was sie unterscheidet: Advent und Lucia sind christliche Feste, Chanukka ist jüdisch. Jedes Fest hat seine eigene Geschichte, seine eigenen Lieder, sein eigenes Essen.")
f.para("Und der Christkindlesmarkt? Der Nürnberger Christkindlesmarkt ist der berühmteste Weihnachtsmarkt Deutschlands. Jedes Jahr eröffnet das Christkind den Markt mit einem Prolog — einem Gedicht vom Balkon der Frauenkirche. Der Hauptmarkt ist seit dem Mittelalter ein Treffpunkt der Stadt.")
f.para("Kino der Woche: Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut“ — der größte deutsche Kinostart der Woche. Ein Animationsfilm für die ganze Familie, mitten in der Adventszeit.")
f.gloss("die Ankunft: 오는 것 · die Wiedereinweihung: 성전을 다시 봉헌한 날의 축제 · der Schamasch: 하누키아의 아홉 번째 촛불 · die Lichtträgerin: 빛을 가져오는 여자 · der Prolog: 시로 여는 개막.")
f.end_report()

# col 2: Chanukka lamp image (below the article flow; dynamic y so it never overlaps the flow)
ix2 = COLX[2]
iy3 = f.y + 20
image(p, "chanukkia.jpg", ix2, iy3, CW, 200)  # 280 -> 200: the exercises must fit below the caption
cy3 = caption(p, ix2, iy3 + 200, CW,
        "은으로 만든 하누카 등, 토리노, 1830년경: 팔이 아홉 개 — 매일 저녁 촛불이 하나씩 늘어나요.",  # 2 lines; the end date is in the article
        "Leuchter: Pietro Borrani, Turin, um 1830 — CC0 (Metropolitan Museum of Art)")
print("P3 image at", iy3, "ends", cy3)

# col 3: facts + vocab + Und Sie + Tipp (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Drei Kerzen brennen am 13. Dezember auf dem Adventskranz.",
         "12. Dezember — acht Nächte, 36 Kerzen plus Schamasch.",
         "Luciafest ist jedes Jahr am 13. Dezember."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DREI LICHTERFESTE", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 facts ends", sy3 + sh)
words = ["der Adventskranz — der Kranz mit vier Kerzen",
         "die Chanukkia — der Leuchter mit neun Armen",
         "der Schamasch — die neunte Kerze",
         "die Lichtträgerin — Lucia mit dem Kerzenkranz",
         "der Prolog — die Eröffnung mit einem Gedicht",
         "das Lichterfest — ein Fest mit vielen Kerzen"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "FESTWÖRTER", 22, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "Und Sie? Welches Lichterfest feiern Sie? Advent, Chanukka oder Lucia? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 12 + len(wrap("어떤 빛의 축제를 지내요? 대림절, 하누카, 루시아? 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(ix + 22, yy3 + 20, "어떤 빛의 축제를 지내요? 대림절, 하누카, 루시아? 두 문장을 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: Wer Lucia erleben will — schwedische Gemeinden in Hamburg, Berlin und Frankfurt veranstalten Luciakonzerte am 13. Dezember."
sy3 = ey3 + eh + 26
sh = 45 + 33 + 30.53 * len(wrap(tipp, "serif", False, 21.5, CW - 44))
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER TIPP", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, tipp, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = cy3 + 26  # below the chanukkia image+caption (was hardcoded 1620)
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 3　3면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("맞는지 틀린지 정하세요.")
e.ex("A2", '참·거짓 가리기', "Richtig", '12월 13일',
     "Der dritte Advent ist am 13. Dezember.", instr='가리기', size=22, gap=8)
e.ex("A2", '참·거짓 가리기', "Falsch", '유대교 축제',
     "Chanukka ist ein christliches Fest.", instr='가리기', size=22, gap=8)
e.ex("A2", '참·거짓 가리기', "Richtig", '12월 12일',
     "Chanukka endet am 12. Dezember.", instr='가리기', size=22, gap=8)
e.ex("B1", '참·거짓 가리기', "Falsch", '팔이 아홉 개',
     "Die Chanukkia hat vier Arme.", instr='가리기', size=22, gap=8)
e.ex("A2", '참·거짓 가리기', "Richtig", '매년 12월 13일',
     "Das Luciafest ist jedes Jahr am 13. Dezember.", instr='가리기', size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("상자에서 골라 채우세요.")
e.para("Adventskranz · Chanukkia · Schamasch · Lichtträgerin · Prolog", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", '빈칸 채우기', "Adventskranz", '촛불 네 개',
     "Am 13. Dezember brennen drei Kerzen auf dem ___.", instr='채우기', size=22, gap=8)
e.ex("A2", '빈칸 채우기', "Chanukkia", '팔이 아홉 개',
     "Die ___ hat neun Arme.", instr='채우기', size=22, gap=8)
e.ex("A2", '빈칸 채우기', "Schamasch", '아홉 번째 촛불',
     "Der ___ ist die neunte Kerze.", instr='채우기', size=22, gap=8)
e.ex("A2", '빈칸 채우기', "Lichtträgerin", '빛을 전하는 사람',
     "Lucia ist die ___.", instr='채우기', size=22, gap=8)
e.ex("A2", '빈칸 채우기', "Prolog", '프롤로그',
     "Das Christkind eröffnet den Markt mit einem ___.", instr='채우기', size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("바른 답을 고르세요.")
e.ex("A2", '객관식', "B", '36개 + 샤마시',
     "Wie viele Kerzen brennen an Chanukka? A. 8 · B. 36 + Schamasch · C. 9", size=22, gap=8)
e.ex("A2", '객관식', "A", "Advent는 '도착'이라는 뜻",
     "Was heißt „Advent“? A. Ankunft · B. Licht · C. Kerze", size=22, gap=8)
e.ex("B1", '객관식', "C", '촛불 화환',
     "Was trägt Lucia auf dem Kopf? A. Hut · B. Mütze · C. Kerzenkranz", size=22, gap=8)
e.ex("A2", '객관식', "A", '12월 10일',
     "„Der Kater mit Hut“ startet am... A. 10.12. · B. 13.12. · C. 20.12.", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("단어를 바른 순서대로 놓으세요!")
e.ex("A2", '문장 만들기', "Am 13. Dezember ist der dritte Advent.", '동사는 2번째 자리',
     "am 13. Dezember / ist / der dritte Advent → ___", instr='순서 맞추기', size=22, gap=8)
e.ex("B1", '문장 만들기', "Die Kerzen leuchten in der dunklen Jahreszeit.", '주어-동사-목적어',
     "die Kerzen / leuchten / in der dunklen Jahreszeit → ___", instr='순서 맞추기', size=22, gap=8)
e.ex("A2", '문장 만들기', "Am 12. Dezember endet Chanukka.", '동사는 2번째 자리',
     "am 12. Dezember / endet / Chanukka → ___", instr='순서 맞추기', size=22, gap=8)
e.ex("B1", '문장 만들기', "Jeden Abend wird eine Kerze mehr angezündet.", '수동태',
     "jeden Abend / wird / eine Kerze mehr / angezündet → ___", instr='순서 맞추기', size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　스포츠", "Die Lucerna", "LEVEL B1　Bundesliga, Handball-EM & Wintersport　분데스리가, 핸드볼 유럽선수권과 동계 스포츠")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Hoffenheim gegen Bayern — und die Handball-EM geht weiter", 32)
f.byline("Von der Lucerna-Sportredaktion　Leseniveau: B1")
f.para("Der 13. Spieltag beginnt am Freitag: Hamburg gegen Schalke (20.30 Uhr). Am Samstag: Paderborn gegen Elversberg, Köln gegen Leipzig, Stuttgart gegen Union Berlin, Dortmund gegen Augsburg (15.30 Uhr), abends Gladbach gegen Frankfurt (18.30 Uhr). Am Sonntag spielen Mainz gegen Freiburg (15.30 Uhr), Hoffenheim gegen Bayern (17.30 Uhr) und Bremen gegen Leverkusen (19.30 Uhr).")
f.para("Tabelle nach dem 11. Spieltag: Dortmund 24, Bayern 23, Freiburg 23, Leipzig 22, Leverkusen 22. Die Ergebnisse des 12. Spieltags (4. bis 6. Dezember) stehen noch aus — sie erscheinen in VOL.8.")
f.para("Champions League: Am Dienstag, dem 8. Dezember, spielen Bayern gegen Slavia Prag und Man. United gegen Leipzig (21 Uhr). Am Mittwoch, dem 9. Dezember, Dortmund gegen Inter und Stuttgart gegen Lille. Stand nach dem 5. Spieltag: Dortmund 10, Bayern 8, Stuttgart 7, Leipzig 6.")
f.para("Handball-EM der Frauen: Die Vorrunde endet am Dienstag, dem 8. Dezember, gegen die Slowakei (18 Uhr) in Bratislava. Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden und am Sonntag, dem 6. Dezember, gegen Serbien (18 Uhr) — die Ergebnisse erscheinen in VOL.8. Die besten zwei Teams jeder Gruppe erreichen die Hauptrunde in Kattowitz. Halbfinale: 18. Dezember, Finale: 20. Dezember. Kapitänin ist Antje Döll.")
f.para("DFB-Pokal: Das Achtelfinale wird am 1. und 2. Dezember gespielt — alle acht Ergebnisse erscheinen in VOL.8. Viertelfinale erst im Februar 2027.")
f.para("Wintersport-Doppel: Biathlon in Le Grand-Bornand (10. bis 13. Dezember) — am Sonntag, dem 13. Dezember, die ersten Massenstarts. Hochfilzen-Ergebnisse (4. bis 6. Dezember) stehen noch aus. Und Darts: Die WM startet am Freitag, dem 11. Dezember, in London — mit Titelverteidiger Luke Littler, erstmals mit mindestens neun Deutschen.")
f.gloss("die Vorrunde: 첫 번째 라운드 · die Hauptrunde: 두 번째 라운드 · der Massenstart: 모두가 함께 출발하는 경기 · der Titelverteidiger: 지난번 우승자.")
f.end_report()

# col 3: kopfball image + Und Sie
bx = COLX[3]
image(p, "kopfball.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "경기 중 헤딩: 공중에서 벌이는 싸움은 이렇게 생겼어요 — 매 공마다 치열해요. 일요일 빅매치는 호펜하임 대 바이에른이에요. (Seite 4)",
              "Foto: DVIDS (Armed Forces Soccer Championship, Destin, Florida, 2010) — public domain")
ey3 = cy3 + 26
etvous = "Und Sie? Hoffenheim oder Bayern? Wer gewinnt das Topspiel am Sonntag? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 12 + len(wrap("호펜하임일까요, 바이에른일까요? 일요일 빅매치는 누가 이길까요? 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "UND SIE?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(bx + 22, yy3 + 20, "호펜하임일까요, 바이에른일까요? 일요일 빅매치는 누가 이길까요? 두 문장을 써서 보내 주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- results + fixture table (full width) ----
ty = 1140
p.text(MX, ty, "DER SPIELPLAN　(Ergebnisse: siehe VOL.8)　경기 일정", 26, "sans", True, OLIVE)
rows = [
    ("Fr 11.12.", "20.30", "Bundesliga: HSV – Schalke 04"),
    ("Sa 12.12.", "15.30", "Bundesliga: Paderborn – Elversberg · Köln – Leipzig · Stuttgart – Union · Dortmund – Augsburg"),
    ("Sa 12.12.", "18.30", "Bundesliga: Gladbach – Frankfurt"),
    ("So 13.12.", "15.30", "Bundesliga: Mainz – Freiburg"),
    ("So 13.12.", "17.30", "Bundesliga: Hoffenheim – Bayern"),
    ("So 13.12.", "19.30", "Bundesliga: Bremen – Leverkusen"),
    ("Di/Mi 08./09.12.", "21.00", "Champions League: Bayern – Slavia · Man. United – Leipzig · Dortmund – Inter · Stuttgart – Lille"),
    ("So 06.12.", "18.00", "Handball-EM: Deutschland – Serbien (Bratislava)"),
    ("Di 08.12.", "18.00", "Handball-EM: Deutschland – Slowakei (Bratislava)"),
    ("So 13.12.", "12.15", "Biathlon: Massenstart Frauen, Le Grand-Bornand"),
    ("Fr 11.12.", "20.00", "Darts-WM: Eröffnung im Alexandra Palace (London)"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 200, yy + 29, t, 20, "sans", False, GREY)  # was MX+185: date ink touched the time

    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Alle Zeiten in MEZ. Tabellenstand nach dem 11. Spieltag. Ergebnisse des 12. Spieltags, des DFB-Pokals und der Handball-EM (Schweden, Serbien) stehen noch aus — sie erscheinen in VOL.8."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 4　4면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("4면 기사를 읽고 바른 답을 고르세요.")
e.ex("B1", '객관식', "B", '일요일 12월 13일 17시 30분',
     "Wann ist das Topspiel Hoffenheim gegen Bayern? A. Freitag, 11. Dezember · B. Sonntag, 13. Dezember, 17.30 Uhr · C. Samstag, 12. Dezember", size=22, gap=8)
e.ex("B1", '객관식', "C", '24점',
     "Wer führt die Tabelle an? A. Bayern · B. Freiburg · C. Dortmund", size=22, gap=8)
e.ex("B1", '객관식', "B", '10점',
     "Wie viele Punkte hat Dortmund in der Champions League? A. 8 · B. 10 · C. 6", size=22, gap=8)
e.ex("B1", '객관식', "A", '슬로바키아와',
     "Gegen wen endet die Vorrunde der Handball-EM? A. gegen die Slowakei · B. gegen Schweden · C. gegen Serbien", size=22, gap=8)
e.ex("B1", '객관식', "C", '독일인 아홉 명',
     "Wie viele Deutsche sind erstmals bei der Darts-WM dabei? A. acht · B. fünf · C. mindestens neun", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", '어휘 연결하기',
            ["die Vorrunde", "die Hauptrunde", "der Massenstart", "der Titelverteidiger"],
            ["ein Rennen, bei dem alle zusammen starten",
             "die erste Runde eines Turniers",
             "der Sieger vom letzten Mal",
             "die zweite Runde, mit den besten Teams"],
            ["b", "d", "a", "c"],
            ['첫 번째 라운드: b', '두 번째 라운드: d', '모두 함께 출발: a', '지난번 우승자: c'],
            instr='단어와 뜻 연결하기')
e.head("C　KOMPARATIV", 25)
e.bridge("비교급으로 채우세요(원형은 괄호 안에 있어요).")
e.ex("B1", '빈칸 채우기', "mehr", "24 > 23",
     "Dortmund hat ___ (viel) Punkte als Bayern.", instr='채우기', size=22, gap=8)
e.ex("B1", '빈칸 채우기', "später", "17.30 > 15.30",
     "Hoffenheim gegen Bayern beginnt ___ (spät) als Mainz gegen Freiburg.", instr='채우기', size=22, gap=8)
e.ex("B1", '빈칸 채우기', "früher", '다트 경기가 빅매치보다 먼저',
     "Die Darts-WM startet ___ (früh) als das Topspiel Hoffenheim gegen Bayern.", instr='채우기', size=22, gap=8)
e.ex("B1", '빈칸 채우기', "mehr", "10 > 8",
     "In der Champions League hat Dortmund ___ (viel) Punkte als Bayern.", instr='채우기', size=22, gap=8)
e.head("D　DIE UHRZEITEN", 25)
e.bridge("위의 경기 일정을 읽고 바른 답을 고르세요.")
e.ex("B1", '객관식', "A", '금요일 20시 30분',
     "HSV–Schalke ist am Freitag um... A. 20.30 Uhr · B. 18.00 Uhr · C. 15.30 Uhr", size=22, gap=8)
e.ex("B1", '객관식', "B", '토요일 18시 30분',
     "Gladbach–Frankfurt ist am Samstag um... A. 15.30 Uhr · B. 18.30 Uhr · C. 20.30 Uhr", size=22, gap=8)
e.ex("B1", '객관식', "C", '화요일 18시',
     "Deutschland–Slowakei (Handball) ist am Dienstag um... A. 20.30 Uhr · B. 15.30 Uhr · C. 18.00 Uhr", size=22, gap=8)
e.ex("B1", '객관식', "A", '일요일 15시 30분',
     "Mainz–Freiburg ist am Sonntag um... A. 15.30 Uhr · B. 17.30 Uhr · C. 19.30 Uhr", size=22, gap=8)
e.ex("B1", '객관식', "C", '일요일 19시 30분',
     "Bremen–Leverkusen ist am Sonntag um... A. 15.30 Uhr · B. 17.30 Uhr · C. 19.30 Uhr", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
