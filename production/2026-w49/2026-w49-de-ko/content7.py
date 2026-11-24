# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE FOCUS =================
CURPAGE[0] = 7
p = BSPage4()
p.band("SPRACHE　언어", "Die Lucerna", "A2 → B2　Sätze der Woche & Fehlerklinik　이번 주의 문장과 오류 클리닉")

p.para(MX, 226, "Diese Seite gehört der Sprache: drei kleine Lektionen, die Sätze der Woche aus dieser Ausgabe, unsere Fehlerklinik — und Ihre Briefe.", 23, "serif", False, INK, RIGHT - MX, 1.4)
p.para(MX, 262, "이 페이지는 언어에 관한 페이지입니다: 세 가지 짧은 수업, 이번 주의 문장(이 호에서 그대로 인용), 오류 클리닉 — 그리고 독자의 편지.", 20, "sans", False, GREY, RIGHT - MX, 1.4)

CTOP, CBOT = 330, 1480
# --- col A2 ---
fa = Flow(p, [(COLX[0], CW)], CTOP, CBOT, tag="P7-A2")
fa.head("A2　NIKOLAUS SAGEN", 24)
fa.para("So sagen Sie Nikolaus: Am 6. Dezember ist Nikolaustag. Mit werden sprechen Sie über die Zukunft: Am 6. Dezember wird die zweite Kerze angezündet.")
fa.box("BEISPIELE　예", [("„Am 6. Dezember ist Nikolaustag.“　„Am 6. Dezember wird die zweite Kerze angezündet.“", "serif", False, INK, 21, 1.4)])
fa.ex("A2", "빈칸 채우기", "wird", "수동태: wird + 과거분사",
      "Am Sonntag ___ die zweite Kerze angezündet.", instr="채우세요", size=22, gap=8)
fa.ex("A2", "빈칸 채우기", "werden", "복수: werden",
      "Die Stiefel ___ am 5. Dezember vor die Tür gestellt.", instr="채우세요", size=22, gap=8)
fa.ex("A2", "빈칸 채우기", "wird", "werden + 부정사: 미래",
      "Der Nikolaus ___ am 6. Dezember kommen.", instr="채우세요", size=22, gap=8)
fa.ex("A2", "선택 문제", "A", "수동태",
      "„Die Kerze wird angezündet“ ist... A. Passiv · B. Perfekt · C. Futur", size=22, gap=8)
fa.end_report()
# --- P7 image: reading room, below the A2 column (col 0 free space) ---
# W48: height 125 (was 145) — keeps the caption clear of the 1548 rule,
# same remedy as W47 D1 (150 -> 145). W49: 115 — the A2 column runs longer.
iy7 = fa.y + 16
image(p, "lesesaal.jpg", COLX[0], iy7, CW, 115)
cy7 = caption(p, COLX[0], iy7 + 120, CW,
              "Der große Lesesaal der Library of Congress in Washington.",
              "Foto: Carol M. Highsmith — public domain")
print("P7 image ends", cy7, "(A2 flow ended", fa.y, ")")
# --- col B1 ---
fb = Flow(p, [(COLX[1], CW)], CTOP, CBOT, tag="P7-B1")
fb.head("B1　VERGLEICHE & GRÜNDE", 24)
fb.para("Vergleichen geht mit dem Komparativ: Der Dezember ist kälter als der November. Gründe geben Sie mit weil: Ich backe Plätzchen, weil der Nikolaus kommt — das Verb steht am Ende des Satzes.")
fb.box("BEISPIELE　예", [("„Der Dezember ist kälter als der November.“　„Ich backe Plätzchen, weil der Nikolaus kommt.“", "serif", False, INK, 21, 1.4)])
fb.ex("B1", "빈칸 채우기", "kälter", "kalt → kälter (12월이 11월보다 추워요)",
      "Der Dezember ist ___ (kalt) als der November.", instr="채우세요", size=22, gap=8)
fb.ex("B1", "빈칸 채우기", "weil", "weil: 이유",
      "Es wird früher dunkel, ___ die Tage kürzer werden.", instr="채우세요", size=22, gap=8)
fb.ex("B1", "바꾸어 쓰기", "Ich backe Plätzchen, weil der Nikolaus kommt.", "weil: 동사는 맨 끝",
      "Ich backe Plätzchen. Der Nikolaus kommt. (weil) → ___", instr="고쳐 쓰세요", size=22, gap=8)
fb.ex("B1", "선택 문제", "A", "kälter als = ~보다 더 춥다",
      "„Kälter als sonst“란... A. 평소보다 더 춥다 · B. 평소와 같다 · C. 평소보다 더 덥다", size=22, gap=8)
fb.end_report()
# --- col B2 ---
fc = Flow(p, [(COLX[2], CW)], CTOP, CBOT, tag="P7-B2")
fc.head("B2　MEINUNG SAGEN", 24)
fc.para("Eine Meinung sagen Sie höflich so: Meiner Meinung nach ... Oder: Ich finde, dass ... — bei dass steht das Verb am Ende! Nicht sicher? Dann: Es ist fraglich, ob ...")
fc.box("BEISPIELE　예", [("„Meiner Meinung nach braucht der Dezember Stille.“　„Niemand weiß, ob die Stromsteuer nach 2027 niedrig bleibt.“", "serif", False, INK, 21, 1.4)])
fc.ex("B2", "빈칸 채우기", "ob", "ob: 간접의문문",
      "Ich weiß nicht, ___ der Bundestag die Stromsteuer-Senkung beschließt.", instr="채우세요", size=22, gap=8)
fc.ex("B2", "빈칸 채우기", "fraglich", "fraglich: 아직 의문임",
      "Es ist ___ , ob die Stromsteuer nach 2027 niedrig bleibt.", instr="채우세요", size=22, gap=8)
fc.ex("B2", "바꾸어 쓰기", "Ich finde, dass der Haushalt eine Einigung braucht.", "dass: 동사는 맨 끝",
      "Ich finde: Der Haushalt braucht eine Einigung. (dass) → ___", instr="고쳐 쓰세요", size=22, gap=8)
fc.ex("B2", "선택 문제", "B", "정중한 의견",
      "„Die Märkte brauchen Ruhe“ höflich sagen: A. „Ruhe, sofort!“ · B. „Meiner Meinung nach brauchen die Märkte Ruhe.“ · C. „Die Politik macht alles falsch.“", size=22, gap=8)
fc.end_report()

# --- col 3 rail: toolbox + readers + word (post-patch geometry: gap 6, pad 110) ---
ix = COLX[3]
tb = ["6. Dezember = 12월 6일",
      "der Nikolaus = 성 니콜라우스",
      "Das Ergebnis steht noch aus. = 결과는 아직 나오지 않았다 (마감 시점)",
      "Es wird gespielt. = 경기가 치러집니다(수동태)",
      "Meiner Meinung nach = 제 생각에는",
      "Es ist fraglich, ob ... = 아직 미정"]
tbh = 62 + sum(len(wrap(t, "serif", False, 20.5, CW - 44)) * 29.5 + 6 for t in tb) + 110
p.rect(ix, CTOP, CW, tbh, fill=BOX)
yy3 = CTOP + 16
p.text(ix + 22, yy3 + 26, "DER WERKZEUGKASTEN　도구 상자", 21, "sans", True, OLIVE)
yy3 += 52
for t in tb:
    yy3 = p.para(ix + 22, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 44, 1.42) + 6
ry = CTOP + tbh + 16
label = "Ein Beispiel der Redaktion!"
defer = "Bis Redaktionsschluss keine Briefe oder Texte — sie erscheinen in VOL.7."
reader = "„Liebe Lucerna, am Sonntag zünde ich die zweite Kerze an. Am 5. Dezember stelle ich abends meine Stiefel vor die Tür. Viele Grüße — die Redaktion“"
invite = "Schreiben Sie uns Ihre Sätze und Ihre Texte von Seite 8! Die besten echten Briefe drucken wir in VOL.7."
chinese = "편집부의 예시이며, 진짜 편지가 아니다: 마감까지 진짜 편지나 작문이 도착하지 않았다. VOL.7 참조. 여러분의 작문을 보내 주세요. 우수한 작품은 VOL.7에 실린다."
rh = 62 + 30 + len(wrap(label, "sans", True, 20, CW - 44)) * 29 \
    + len(wrap(defer, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(reader, "serif", False, 21, CW - 44)) * 30 + 8 \
    + len(wrap(invite, "serif", False, 20.5, CW - 44)) * 29.5 + 8 \
    + len(wrap(chinese, "sans", False, 19.5, CW - 44)) * 28 + 40 + 16
p.rect(ix, ry, CW, rh, fill="#f0eee5")
yy3 = ry + 16
p.text(ix + 22, yy3 + 26, "LESERBRIEFE　독자의 편지", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 20, label, 20, "sans", True, OLIVE, CW - 44, 1.42)
yy3 = p.para(ix + 22, yy3 + 20.5, defer, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 21, reader, 21, "serif", False, INK, CW - 44, 1.42) + 8
yy3 = p.para(ix + 22, yy3 + 20.5, invite, 20.5, "serif", False, INK, CW - 44, 1.42) + 8
p.para(ix + 22, yy3 + 19.5, chinese, 19.5, "sans", False, GREY, CW - 44, 1.42)
wy3 = ry + rh + 16
p.rect(ix, wy3, CW, 150, fill=BOX)
p.text(ix + 22, wy3 + 40, "NOCH EIN WORT　한 마디 더", 22, "sans", True, OLIVE)
p.para(ix + 22, wy3 + 78, "«der Nikolaus» (3쪽): der Geschenkebringer am 6. Dezember. 성 니콜라우스.", 20.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", wy3 + 150)

# --- phrases of the week (verbatim from this issue) ---
py = 1560
p.hline(MX, RIGHT, py - 12, OLIVE, 2)
p.text(MX, py + 28, "SÄTZE DER WOCHE　이번 주의 문장", 28, "sans", True, OLIVE)
p.text(RIGHT, py + 28, "이 호에서 그대로 인용　출처는 괄호 안", 20, "sans", False, GREY, anchor="end")
phrases = [
    ("Der Nikolaus kommt in der Nacht vom 5. auf den 6. Dezember.", "성 니콜라우스는 12월 5일 밤에서 6일에 온다.", "Seite 3 · A2"),
    ("Am Dienstag, dem 1. Dezember, öffnet sich das erste Türchen des Adventskalenders.", "12월 1일 화요일, 대림절 달력의 첫 번째 작은 문이 열린다.", "Seite 2 · A2"),
    ("Der Striezelmarkt in Dresden ist der älteste Weihnachtsmarkt Deutschlands.", "드레스덴 크리스마스 시장은 독일에서 가장 오래된 크리스마스 시장이에요.", "Seite 2 · A2"),
    ("Die Märkte sind in dieser Woche in vollem Gang.", "이번 주에는 시장이 곳곳에서 열려 있다.", "Seite 2 · A2"),
    ("Hinter jedem Türchen wartet eine kleine Überraschung.", "작은 문 뒤에는 작은 깜짝 선물이 기다립니다.", "Seite 2 · A2"),
    ("Die Bayern spielen am Freitagabend gegen Paderborn.", "바이에른은 금요일 밤에 파더보른과 경기한다.", "Seite 4 · B1"),
    ("Die Politik rechnet, die Märkte leuchten: Der Dezember kann beides.", "정치는 돈을 세고, 시장은 불빛으로 빛난다: 12월에는 둘 다 있다.", "Seite 6 · B2"),
    ("Am Sonntag beginnt die zweite Adventswoche — mit Kerzen, Liedern und dem Nikolaus.", "일요일에 대림절 둘째 주가 시작된다 — 촛불과 노래, 성 니콜라우스와 함께.", "Seite 6 · B2"),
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
p.text(RIGHT, ey + 28, "학습자의 흔한 실수 네 가지　먼저 고치고, 그 다음 확인하세요", 20, "sans", False, GREY, anchor="end")
clinic = [
    ("Am Sonntag die Kinder zünden die zweite Kerze an.", "Am Sonntag zünden die Kinder die zweite Kerze an.", "동사는 두 번째: 주어가 맨 앞에 없어도 동사는 두 번째에 옵니다."),
    ("Halb neun ist 9.30 Uhr.", "Halb neun ist 8.30 Uhr.", "halb neun = 8시 30분(neun 전)."),
    ("Die Mannschaft ist nach Berlin gereist am Montag.", "Die Mannschaft ist am Montag nach Berlin gereist.", "Perfekt: 분사는 맨 끝"),
    ("Er fragt, ob spielt die Nationalelf am Montag?", "Er fragt, ob die Nationalelf am Montag spielt.", "ob절: 동사는 맨 끝"),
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
p.text(MX + 26, ty + 46, "IN DER NÄCHSTEN AUSGABE　다음 호 예고 (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 26, ty + 82, "Sonntag, 13. Dezember: Der dritte Advent beginnt. Dazu die Ergebnisse vom 12. Spieltag und vom DFB-Pokal, die Handball-EM geht weiter — und Ihre Briefe: Die besten echten Briefe erscheinen in VOL.7!", 21, "serif", False, "#cac8ba", RIGHT - MX - 52, 1.4)
p.foot(7)
p.save(f"{OUT}/p7-sprache.svg")
print("P7 saved, exercises so far:", len(REG))
