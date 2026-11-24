# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 6", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WEEKLY IN ENGLISH　每週一期　讀英語世界正在談的事", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK OF NOVEMBER 30 TO DECEMBER 6, 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "The Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "英語週報　VOL.6　橄欖球　網路星期一　聖誕", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "THE LEARNERS' WEEKLY — REAL LIFE, IN ENGLISH, FROM LONDON TO SYDNEY", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# dark band: nations championship final
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "THE FIRST NATIONS CHAMPIONSHIP FINAL!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "France against South Africa, Sunday, November 29, 4:40 p.m., Twickenham — the first final of a new tournament.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "11 月 29 日首屆決賽　法國對南非", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "決賽結果待補填，詳見第 4 版", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "THE BIG STORY　頭條", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "A First Final at Twickenham", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "By The Lucerna newsroom　Reading level: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("On Sunday, November 29, at 4:40 p.m., France play South Africa in the first final of the Nations Championship — rugby's new tournament. The game is at Twickenham, the home of English rugby, in London. Twelve teams played. Now only two are left.")
f.para("France topped the north: five wins, one loss, 26 points. South Africa finished first in the south with 22 points. France against South Africa: the first final of a new tournament. A final is the last game — and the first one is history.")
f.para("The final weekend has six games, all at Twickenham. On Friday, November 27, Italy play Fiji and Ireland play Australia. On Saturday, England play New Zealand for third place. On Sunday, Scotland play Argentina at 1:10 p.m. — and then, at 4:40 p.m., the final.")
f.box("THE RESULT — TO BE FILLED IN", [
("The final is played on Sunday, November 29, after this issue goes to press. The score and the first champion will be filled in here before printing. 決賽於 11 月 29 日星期日舉行，在本期截稿之後。比分與首屆冠軍將在付印前補填。", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("Also today, Monday, November 23, FIFA votes in Zurich on the 2035 Women's World Cup. England, Scotland, Wales and Northern Ireland bid together as “All Together”. The tournament would have 48 teams, 104 games and 39 days, in 19 stadiums. The four nations are the only bidders, so the vote is expected to be a formality. The result will be filled in here before printing. 【TO-FILL T2】")
f.para("And on Monday, November 30, two things happen on the same day: Cyber Monday, the last day of the sales, and St Andrew's Day, a bank holiday in Scotland. Welcome to VOL.6 — and to the first week of December.")
f.bridge("譯注｜a final 決賽 · a champion 冠軍 · a bid 申辦。")
f.box("THE WEEK IN NUMBERS　數字看本週", [
("Nov 29 — the first final（首屆決賽）", "serif", False, INK, 19, 1.3),
("Nov 30 — Cyber Monday（網路星期一）", "serif", False, INK, 19, 1.3),
("12 — teams in the tournament（12 隊）", "serif", False, INK, 19, 1.3),
("48 — teams at the World Cup（48 隊）", "serif", False, INK, 19, 1.3),
("19 — stadiums in the UK bid（19 座）", "serif", False, INK, 19, 1.3),
], tsize=20.5, gap=8)
f.head("TRY IT NOW　即學即練", 25, gap=8)
f.ex("A2", "完成句子", "Sunday", "星期日",
"The first Nations Championship final is on ___, November 29.", size=20.5, gap=9)
f.ex("A2", "完成句子", "South Africa", "南非",
"France play ___ in the final.", size=20.5, gap=9)
f.ex("A2", "完成句子", "Twickenham", "特威克納姆",
"The final is at ___.", size=20.5, gap=9)
f.ex("A2", "完成句子", "Monday", "星期一",
"Cyber Monday is on ___, November 30.", size=20.5, gap=9)
f.ex("B1", "完成句子", "48", "48 支球隊",
"The 2035 Women's World Cup would have ___ teams.", size=20.5, gap=9)
f.ex("B1", "完成句子", "final", "final = 決賽",
"A ___ is the last game of a competition.", size=20.5, gap=9)
f.end_report()

# ---- searches chart (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "SEARCHES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "OF THE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "本週英語世界熱搜　Google Trends 快照", 19, "sans", False, GREY)
gt = [
("nations championship", 250),
("cyber monday", 218),
("i'm a celebrity", 186),
("strictly musicals", 140),
("van gogh", 108),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 86
p.text(gx + 22, byy + 16, "Snapshots, late November:", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "search interest changes during the day.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "相對熱度示意，非精確搜尋量。", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN THIS ISSUE　本期目錄", 24, "sans", True, OLIVE)
som = [
("p.2", "Christmas markets", "A2"),
("p.3", "A Van Gogh for £145m", "A2→B1"),
("p.4", "Final weekend", "B1"),
("p.5", "Musicals Week", "B1"),
("p.6", "The winter bills", "B2"),
("p.7", "Phrases of the week", "A2→B2"),
("p.8", "Exercises & answers", "all"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "THE WORD OF THE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "“final”", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "the last game of a competition. “The final is on Sunday.”", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "決賽。A final is the last game, not the first game.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1862, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "rugby1905.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
"The All Blacks train in 1905 — rugby is an old game, and this final is a new one. On Sunday, France play South Africa in the first Nations Championship final at Twickenham.",
"Dave Gallaher (1873–1917) — public domain, via Wikimedia Commons")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-countries")
f2.head("ONE DAY, TWO EVENTS", 25)
f2.para("Monday, November 30, is two things at once: Cyber Monday, the last day of the sales — and St Andrew's Day, Scotland's national day and a bank holiday. One day, two reasons to stay at home — or to go out.", 22.5)
f2.para("Read page 2 for the markets — and the ceilidh.", 22.5)
f2.end_report()
# col 3 IN BRIEF
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "IN BRIEF　快訊", 24, "sans", True, OLIVE)
brefs = [
("FIFA", "Today, Nov 23: FIFA votes in Zurich on the 2035 Women's World Cup. The result will be filled in before printing. (p. 1)"),
("JUNGLE", "Sun, Dec 6, 9 p.m.: I'm a Celebrity, ep. 21 — final this week or next. (p. 5)"),
("STRICTLY", "Sat, Dec 5: Strictly Musicals Week. Semi-final list out Sunday night. (p. 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "LIGHTNING QUIZ　閃電問答", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "讀頭版，選出正確答案　答案見第8版", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "單選", "D", "國家錦標賽決賽11月29日",
"The Nations Championship final is on... A. Nov 27 · B. Nov 28 · C. Dec 6 · D. Nov 29", size=21)
qf.ex("A2", "單選", "C", "南非",
"France play ___ in the final. A. England · B. New Zealand · C. South Africa", size=21)
qf.ex("A2", "單選", "C", "2035 女足世界盃 48 隊",
"The 2035 Women's World Cup would have... A. 19 teams · B. 39 teams · C. 48 teams", size=21)
qf.ex("B1", "單選", "A", "網路星期一11月30日",
"Cyber Monday is on... A. Mon, Nov 30 · B. Fri, Nov 27 · C. Sun, Nov 29", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LIFE　生活", "The Lucerna", "LEVEL A2　Christmas markets　聖誕市集")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Christmas Markets Open — and Scotland Has Its Day", 32)
f.byline("By The Lucerna newsroom　Reading level: A2")
f.para("The markets are open. In London, Winter Wonderland opened on Thursday, November 19, in Hyde Park — and it stays open until Sunday, January 3. There are more than 200 stalls, an ice rink, a big wheel, and more than 150 rides. You must book a timed ticket before you go. Off-peak tickets start at £1.")
f.para("London has more markets. The Southbank Centre winter market opened on November 2. The Christmas tree in Trafalgar Square has stood since November 6. The Kingston market opened on November 12. A market is not only shopping — it is winter, outside, together.")
f.para("And on Monday, November 30, Scotland has its own day: St Andrew's Day. St Andrew is Scotland's patron saint, and the day is a bank holiday in Scotland. People celebrate with a ceilidh — a party with Scottish dancing — with bagpipes, and with a traditional dinner: haggis, neeps and tatties. Edinburgh has a week of celebrations and a street ceilidh. In St Andrews, The Big Hoolie has a torchlight parade and fireworks. St Andrew's Day opens Scotland's winter season: the Christmas markets, Hogmanay on December 31, and Burns Night on January 25.")
f.para("On Tuesday, December 1, there is another day to remember: World AIDS Day. It is held every year on December 1, since 1988. This year's theme, from UNAIDS, is “Ending AIDS starts with access”. The red ribbon is its sign. A ribbon is small — but the message is big.")
f.para("Advent began last Sunday. This week, light the second candle, and go to a market. Winter is here.")
f.box("THE CALENDAR　本週日曆", [
("Nov 30 — St Andrew's Day（聖安德魯日，蘇格蘭銀行假日） · Dec 1 — World AIDS Day（世界愛滋病日）", "serif", False, INK, 21.5, 1.4),
("Nov 19–Jan 3 — Winter Wonderland, Hyde Park（海德公園冬季樂園） · Dec 25 — Christmas Day, Friday（聖誕節，週五）", "serif", False, INK, 21.5, 1.4),
])
f.head("WHAT IS ON THIS WEEK?", 25)
f.para("Second story of the week — and it is on your screen. On Saturday, December 5, Strictly Come Dancing has Musicals Week, and on Sunday the semi-final list comes out. In the jungle, the final week begins. Page 5 has the television, page 3 has the films.", 23.5)
f.para("On television, the week is just as full. I'm a Celebrity is on every night from the jungle, and the shops are full every day. Advent continues on Sunday — and the second candle is lit.", 23.5)
f.para("How do you say the date of St Andrew's Day? “On Monday, November 30.” is the sentence of the week. The phrase box below shows three ways to say it.", 23.5)
f.gloss("a market 市集 · a stall 攤位 · a ceilidh 凱利舞會 · a ribbon 絲帶。")
f.end_report()

# col 3: image + facts (sequential, measured)
ix = COLX[3]
image(p, "market1869.jpg", ix, 200, CW, 440)
cy3 = caption(p, ix, 640, CW, "A Christmas market in Madrid in 1869 — the stalls, the crowds, and the turkeys. Markets are old; the lights are new. London's markets are open now.",
"Anonymous — public domain, via Wikimedia Commons")
sav = ["St Andrew's Day is Scotland's national day — and November 30 is a bank holiday there.",
"Winter Wonderland has more than 200 stalls and more than 150 rides.",
"World AIDS Day has been held on December 1 since 1988."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 14
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DID YOU KNOW?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "What does your family do in the first week of December? Do you go to a market, light a candle, or watch television? Write three sentences in English for VOL.7."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("你家 12 月第一週做什麼？寫三句英語寄給編輯部。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "AND YOU?　說說你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "你家 12 月第一週做什麼？寫三句英語寄給編輯部。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Say it wide box ----
dy = 1540
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "SAY IT: SEE YOU AT THE MARKET!　這樣說聖誕市集", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Three greetings for the season　三句節日問候", 20, "sans", False, GREY, anchor="end")

def phrase_panel(cx, label, sub, w=280):
    p.rect(cx - w // 2, dy + 66, w, 132, fill="#f0eee5")
    p.text(cx, dy + 126, label, 20, "serif", True, INK, anchor="middle")
    p.text(cx, dy + 168, sub, 20, "sans", False, GREY, anchor="middle")

phrase_panel(299, "Happy St Andrew's Day!", "聖安德魯日快樂！")
phrase_panel(750, "Merry Christmas!", "聖誕快樂！", w=380)
phrase_panel(1200, "See you at the market!", "市集見！")
lx = 1370
ly = dy + 66
for line in [
    ("a market", "= small shops outside（市集）"),
    ("a stall", "= a small shop（小攤位）"),
    ("a ceilidh", "= a dance party（舞會）"),
    ("a ribbon", "= a strip of cloth（絲帶）"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 230, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36

# ---- P2 exercises ----
ey = dy + 265
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCISES　第2版練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第8版　題目可跨級混排，按題號找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　THE DATE", 25, gap=11)
e.bridge("根據日期與時間，用英語補全句子。", gap=7)
e.ex("A2", "完成句子", "Monday", "聖安德魯日週一",
"St Andrew's Day is on ___, November 30.", instr="填空", size=20.5, gap=9)
e.ex("A2", "完成句子", "Tuesday", "世界愛滋病日週二",
"World AIDS Day is on ___, December 1.", instr="填空", size=20.5, gap=9)
e.ex("A2", "完成句子", "19", "11 月 19 日",
"Winter Wonderland opened on November ___.", instr="填空", size=20.5, gap=9)
e.ex("A2", "完成句子", "Friday", "聖誕節週五",
"Christmas Day is on ___, December 25.", instr="填空", size=20.5, gap=9)
e.ex("A2", "完成句子", "12", "11 月 12 日",
"The Kingston market opened on November ___.", instr="填空", size=20.5, gap=9)
e.head("B　WILL", 25, gap=11)
e.bridge("用 will + 動詞原形改寫（承諾）。", gap=7)
e.ex("A2", "句型轉換", "We will light the second candle on Sunday.", "light → will light",
"We (light) the second candle on Sunday. → ___", instr="改寫", size=21.5, gap=9)
e.ex("A2", "句型轉換", "Winter Wonderland will stay open until January 3.", "stay → will stay",
"Winter Wonderland (stay) open until January 3. → ___", instr="改寫", size=21.5, gap=9)
e.ex("A2", "句型轉換", "People will dance at the ceilidh.", "dance → will dance",
"People (dance) at the ceilidh. → ___", instr="改寫", size=21.5, gap=9)
e.ex("B1", "句型轉換", "Will they go to the market again?", "疑問句：will 提前",
"They (go) to the market again? → ___", instr="改寫", size=21.5, gap=9)
e.head("C　COMPREHENSION", 25, gap=11)
e.bridge("讀第 2 版文章，選出正確答案。", gap=7)
e.ex("A2", "單選", "A", "冬季樂園在海德公園",
"Winter Wonderland is in... A. Hyde Park · B. Trafalgar Square · C. Kingston", size=20.5, gap=9)
e.ex("A2", "單選", "B", "蘇格蘭銀行假日",
"St Andrew's Day is a bank holiday in... A. England · B. Scotland · C. Wales", size=20.5, gap=9)
e.ex("A2", "單選", "C", "世界愛滋病日 12 月 1 日",
"World AIDS Day is on... A. Dec 25 · B. Nov 30 · C. Dec 1", size=20.5, gap=9)
e.ex("A2", "單選", "B", "紅絲帶是愛滋病日標誌",
"The red ribbon is the sign of... A. Christmas · B. World AIDS Day · C. St Andrew's Day", size=20.5, gap=9)
e.head("D　THE WORDS", 25, gap=11)
e.match_set("A2", "詞彙配對",
["a market", "a stall", "a ceilidh", "a ribbon"],
["a thin strip of cloth",
"a small shop at a market",
"a Scottish dance party",
"a place with small shops outside"],
["d", "b", "c", "a"],
["market=市集 d", "stall=攤位 b", "ceilidh=凱利舞會 c", "ribbon=絲帶 a"],
instr="把詞和釋義配對", gap=10)
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
