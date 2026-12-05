# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE FOCUS =================
CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE　언어", "Die Lucerna", "A2 → B2　Sätze der Woche & Fehlerklinik　이번 주 문장과 오류 클리닉")

p.para(MX, 226, "Diese Seite gehört der Sprache: drei kleine Lektionen, die Sätze der Woche aus dieser Ausgabe, unsere Fehlerklinik — und Ihre Briefe.", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "Alles auf dieser Seite steht auf Deutsch: Lektionen, Beispiele, Übungen und die Leserbriefe. Die Erklärungen sind kurz und einfach — sie gehören zum Leseniveau der Spalte.", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
# --- col A2 ---
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　DAS WORTFELD LICHT", 24)
fa.para("So sprechen Sie über Licht: Die Kerze leuchtet. Die Kerze brennt. Man zündet die Kerze an. Das Licht ist hell und warm — gegen die Dunkelheit.")
fa.box("BEISPIELE", [("„Die Kerze leuchtet.“　„Am Sonntag zünde ich die dritte Kerze an.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", '빈칸 채우기', "leuchtet", '3인칭',
      "Die Kerze ___ hell.", instr='채우기', size=22, gap=8)
fa.ex("A2", '빈칸 채우기', "an", '분리동사: anzünden → zünde … an',
      "Am Sonntag zünde ich die dritte Kerze ___.", instr='채우기', size=22, gap=8)
fa.ex("A2", '빈칸 채우기', "Kerzen", '복수: 세 개의 촛불',
      "Auf dem Adventskranz brennen drei ___.", instr='채우기', size=22, gap=8)
fa.ex("A2", '객관식', "A", '반대말: dunkel',
      "„Hell“ ist das Gegenteil von... A. dunkel · B. warm · C. laut", size=22, gap=8)
fa.end_report()
# --- P7 image: reading room, below the A2 column (col 0 free space) ---
# W48: height 125 (was 145) — keeps the caption clear of the 1548 rule,
# same remedy as W47 D1 (150 -> 145). W49: 115 — the A2 column runs longer.
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 115)
cy7 = caption(p, COLX[0], iy7 + 120, CW,
              "워싱턴 미국 의회도서관의 큰 열람실.",
              "Foto: Carol M. Highsmith — public domain")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
# --- col B1 ---
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　KOMPOSITA BAUEN", 24)
fb.para("Lange Wörter baut man aus zwei Wörtern: Advent + Kranz = Adventskranz. Weihnachten + Markt = Weihnachtsmarkt. Strom + Steuer = Stromsteuer. Deutschland + Ticket = Deutschlandticket.")
fb.box("BEISPIELE", [("„Adventskranz“　„Weihnachtsmarkt“　„Stromsteuer“　„Deutschlandticket“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", '빈칸 채우기', "Adventskranz", "Advent + Kranz",
      "Drei Kerzen brennen auf dem ___.", instr='채우기', size=22, gap=8)
fb.ex("B1", '빈칸 채우기', "Weihnachtsmarkt", "Weihnachten + Markt",
      "Nürnberg hat den berühmtesten ___.", instr='채우기', size=22, gap=8)
fb.ex("B1", '빈칸 채우기', "Stromsteuer", "Strom + Steuer",
      "Die ___ sinkt 2027 auf 0,1 Cent.", instr='채우기', size=22, gap=8)
fb.ex("B1", '객관식', "A", "Deutschland + Ticket",
      "„Deutschlandticket“ heißt... A. Deutschland + Ticket · B. Deutschland + Steuer · C. Ticket + Markt", size=22, gap=8)
fb.end_report()
# --- col B2 ---
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　GERÜCHTE SAGEN", 24)
fc.para("Ein Gerücht sagen Sie mit „sollen“: „Michelle soll ins Camp ziehen.“ Das heißt: Jemand sagt es, aber niemand hat es bestätigt. Im Konjunktiv II wird es noch vorsichtiger: „Michelle würde ins Camp ziehen.“")
fc.box("BEISPIELE", [("„Michelle soll ins Camp ziehen.“　„Die Staffel soll 18 Folgen haben.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", '빈칸 채우기', "soll", '소문 표시',
      "Michelle ___ ins Camp ziehen.", instr='채우기', size=22, gap=8)
fc.ex("B2", '빈칸 채우기', "würde", 'würde + 부정사',
      "Michelle ___ ins Camp ziehen, wenn RTL sie einlädt.", instr='채우기', size=22, gap=8)
fc.ex("B2", '문장 만들기', "Es ist fraglich, ob RTL die Namen bestätigt.", 'ob절: 동사는 맨 뒤에',
      "Es ist fraglich: RTL bestätigt die Namen. (ob) → ___", instr='다시 쓰기', size=22, gap=8)
fc.ex("B2", '객관식', "B", '소문 표시',
      "„Michelle soll ins Camp ziehen“ heißt... A. Es ist sicher. · B. Es ist ein Gerücht. · C. Es ist falsch.", size=22, gap=8)
fc.end_report()

# --- col 3 rail: toolbox + readers + word (post-patch geometry: gap 6, pad 110) ---
ix = COLX[3]
tb = ["13. Dezember = 세 번째 대림절 일요일",
      "die Kerze = 양초",
      "anzünden = 촛불을 켜다",
      "Es steht noch aus. = 아직 결과가 없어요.",
      "sollen = 소문 표시: „Michelle soll ins Camp ziehen.“",
      "Meiner Meinung nach ... = 제 생각에는 ..."]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN", 23, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "편집부의 예시예요!"
defer = "Bis Redaktionsschluss sind keine echten Briefe oder Texte eingegangen — sie erscheinen in VOL.8."
disc_ko = "편집부 알림: VOL.6에서 약속한 실제 편지와 최고의 작문은 마감 때까지 오지 않았어요. 이번 호에는 예시를 싣고, 약속은 VOL.8로 이어져요."
reader = "„Liebe Lucerna, am Sonntag zünde ich die dritte Kerze an. Am Samstag endet Chanukka, am Sonntag ist Luciafest. Viele Grüße — die Redaktion“"
invite = "Schreiben Sie uns Ihre Sätze und Ihre Texte von Seite 8! Die besten echten Briefe drucken wir in VOL.8."
rh = 62 + 30 + len(wrap(label, "sans", True, 20, CW - 44)) * 29 \
    + len(wrap(defer, "serif", False, 20.5, CW - 44)) * 29.5 + 8 + len(wrap(disc_ko, "sans", False, 19.5, CW - 44)) * 27.69 + 8 \
    + len(wrap(reader, "serif", False, 21, CW - 44)) * 30 + 8 \
    + len(wrap(invite, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + 40 + 16
p.rect(ix, ry, CW, rh, fill="#f0eee5")
yy3 = ry + 16
p.text(ix + 22, yy3 + 26, "LESERBRIEFE", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 20, label, 20, "sans", True, OLIVE, CW - 44, 1.42)
yy3 = p.para(ix + 22, yy3 + 20.5, defer, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 19.5, disc_ko, 19.5, "sans", False, GREY, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 21, reader, 21, "serif", False, INK, CW - 44, 1.42) + 8
p.para(ix + 22, yy3 + 20.5, invite, 20.5, "serif", False, INK, CW - 44, 1.42)
wy3 = ry + rh + 16
p.rect(ix, wy3, CW, 150, fill=BOX)
p.text(ix + 22, wy3 + 40, "NOCH EIN WORT　한 단어 더", 22, "sans", True, OLIVE)
p.para(ix + 22, wy3 + 78, "«das Licht» (Seite 1): 밝고 따뜻해요, 어둠에 맞서요. 이번 주 세 축제가 이 빛을 기념해요.", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

# --- phrases of the week (verbatim from this issue) ---
py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE　이번 주 문장", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "Wörtlich aus den Artikeln dieser Ausgabe — die Seitenzahl steht dabei", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Am Sonntag, dem 13. Dezember, ist der dritte Advent.", "세 번째 촛불이 켜지는 일요일이에요.", "Seite 1 · A2"),
    ("Drei Feste, ein Thema: Licht in der dunklen Jahreszeit.", "대림절, 하누카, 루시아는 모두 빛을 기념해요.", "Seite 3 · A2"),
    ("Advent heißt Ankunft: Die Christen warten auf die Ankunft Jesu.", "Advent는 '누군가 온다'는 뜻이에요.", "Seite 3 · A2"),
    ("Ab 1. Januar 2027 kostet das Deutschlandticket 66,80 Euro im Monat — statt 63 Euro.", "표가 비싸져요: 63유로에서 66.80유로로.", "Seite 2 · A2"),
    ("Warum teilen alle ihre Top-Songs?", "Wrapped는 개인적인 건데, 그래도 모두가 공유해요.", "Seite 5 · B1"),
    ("Die besten zwei Teams jeder Gruppe erreichen die Hauptrunde in Kattowitz.", "각 조에서 가장 잘한 두 팀만 다음 라운드에 가요.", "Seite 4 · B1"),
    ("Wer 560,92 zitiert, zitiert einen alten Stand.", "560,92는 결정이 아니에요.", "Seite 6 · B2"),
    ("Die Politik rechnet, die Märkte leuchten: Der Dezember kann beides.", "정치도, 시장도 — 12월은 둘 다 할 수 있어요.", "Seite 6 · B2"),
]
for i, (q, zh, tag) in enumerate(phrases):
    cx = COLX[i % 4]; cyy = py + 56 + (i // 4) * 190
    quote = "„" + q + "“"
    qlines = len(wrap(quote, "serif", True, 20.5, CW))
    p.para(cx, cyy + 21, quote, 20.5, "serif", True, INK, CW, 1.38)
    t_y = cyy + 21 + (qlines - 1) * 28.3 + 36
    tlines = len(wrap(zh, "sans", False, 19, CW))
    p.para(cx, t_y, zh, 19, "sans", False, GREY, CW, 1.35)
    p.text(cx, t_y + (tlines - 1) * 25.6 + 30, tag, 18, "sans", True, OLIVE)

# --- error clinic ---
ey = 2020
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "FEHLERKLINIK　오류 클리닉", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Vier Fehler, die Lernende oft machen — erst selbst verbessern, dann vergleichen", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Sonntag die Kinder zünden die dritte Kerze an.", "Am Sonntag zünden die Kinder die dritte Kerze an.", "동사는 두 번째 자리에 와요 — 주어가 문장 맨 앞에 있지 않아도 그래요."),
    ("Der Staat sinkt die Stromsteuer.", "Der Staat senkt die Stromsteuer.", "sinken(자동사) — senken(타동사): 가격은 sinkt, 국가는 가격을 senkt."),
    ("Das Advent ist am Sonntag.", "Der Advent ist am Sonntag.", "Der Advent는 남성 명사예요, 중성이 아니에요. 하지만: das Adventswochenende."),
    ("Die Steuer sind zu hoch.", "Die Steuer ist zu hoch.", "die Steuer(단수) — die Steuern(복수): 단수와 복수를 섞지 마세요."),
]
for i, (wrong, right, note) in enumerate(clinic):
    cx = COLX[i]
    p.text(cx, ey + 84, "FALSCH", 19, "sans", True, OLIVE)
    yy = p.para(cx, ey + 112, wrong, 20.5, "serif", False, INK, CW, 1.38)
    p.text(cx, yy + 28, "RICHTIG", 19, "sans", True, OLIVE)
    yy = p.para(cx, yy + 56, right, 20.5, "serif", True, INK, CW, 1.38)
    p.para(cx, yy + 26, note, 19, "sans", False, GREY, CW, 1.35)

# --- next issue teaser ---
ty = 2400
p.rect(MX, ty, RIGHT - MX, 130, fill=CLOTH)
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　(VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Sonntag, 20. Dezember: Der vierte Advent beginnt. Dazu das Finale der Handball-EM (Sonntag, 20. Dezember) und die Ergebnisse vom 12. Spieltag, vom DFB-Pokal und von der Handball-EM — und Ihre Briefe: Die besten echten Briefe erscheinen in VOL.8! Die Weihnachtsferien beginnen am Montag, dem 21. Dezember.", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
