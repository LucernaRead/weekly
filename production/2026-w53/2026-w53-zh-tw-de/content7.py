# -*- coding: utf-8 -*-
# W53 zh-tw core, VOL.10: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Sprache im Fokus", "Lucerna", "語言聚焦　三個級別　三個主題　Drei Stufen, drei Themen")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　跨年的話　Neujahrswörter", 25)
a.para("跨年來了，先學四個詞：倒數、跨年、連假、曙光。", 22)
a.expl("Vier Neujahrswörter: daoshu, kuanian, lianjia, shuguang.")
a.para("倒數就是數著最後幾秒，跨年就是從舊年走到新年，連假是連著放好幾天假，曙光是清晨第一道光。12月31日午夜倒數，1月1日起三天連假。", 22)
a.ex("A2", "完成句子", "倒數", "Bis Mitternacht herunterzählen.",
"12月31日午夜，大家一起___。", instr="Lückentext", size=22, gap=10)
a.ex("A2", "單選", "A", "Lianjia: mehrere freie Tage.",
"「連假」是什麼意思？", opts=["A. 連著放好幾天假", "B. 連續上班", "C. 連續下雨"], size=22, gap=10)
a.ex("A2", "完成句子", "曙光", "Erstes Licht: shuguang.",
"元旦清晨追的第一道光，叫___。", instr="Lückentext", size=22, gap=10)
a.ex("A2", "單選", "C", "Countdown-Nacht ist Donnerstag.",
"今年跨年夜是星期幾？", opts=["A. 星期一", "B. 星期五", "C. 星期四"], size=22, gap=10)
a.end_report()
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。連假在家，讀一本好書。",
              "Foto: Eli Francis — CC0 (Unsplash über Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　散場考試的話　Menge, GSAT", 25)
b.para("這一週的話兩邊忙：散場、分流、學測、試場。", 22)
b.expl("Vier Wörter: Abgang, Umleitung, GSAT, Prüfungsraum.")
b.para("散場就是活動結束人潮離開，分流就是把人引到不同路線，學測是高中生升大學的考試，試場是考試的教室。散場走分流，考試先查試場。", 22)
b.ex("B1", "完成句子", "散場", "Menge geht: sanchang.",
"倒數結束，人潮離開叫___。", instr="Lückentext", size=22, gap=10)
b.ex("B1", "單選", "B", "Gratis-Einstieg lenkt Menge um.",
"免費進站是什麼設計？", opts=["A. 拼假", "B. 分流", "C. 收官"], size=22, gap=10)
b.ex("B1", "完成句子", "學測", "GSAT im Januar.",
"高三生1月22日考___。", instr="Lückentext", size=22, gap=10)
b.ex("B1", "單選", "A", "Räume ab 5. Jan. prüfen.",
"1月5日開放查什麼？", opts=["A. 應考資訊與試場", "B. 煙火秒數", "C. 車票價格"], size=22, gap=10)
b.para("先學散場，再學分流，然後是學測和試場。", 22)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　台港用語　Zwei Wortlisten", 25)
c.para("同一個新年，兩地說法不同：公眾假期、躉船、即場投票、收官。", 22)
c.expl("Vier Kontrastwörter: Feiertag, Lastkahn, Live-Wahl, Finale.")
c.para("香港說公眾假期，台灣說國定假日；香港煙花從躉船和浮船施放，台灣在河口看跨河煙火；叱咤我最喜愛即場投票；活動最後一天叫收官，銅鑼灣1月3日收官。", 22)
c.ex("B2", "單選", "C", "Hongkong sagt Feiertag.",
"香港怎麼說國定假日？", opts=["A. 連假", "B. 寒假", "C. 公眾假期"], size=22.5, gap=10)
c.ex("B2", "完成句子", "收官", "Letzter Tag: shouguan.",
"銅鑼灣區1月3日___。", instr="Lückentext", size=22, gap=10)
c.ex("B2", "單選", "B", "Live-Wahl des Publikums.",
"「即場投票」是什麼意思？", opts=["A. 事後投票", "B. 現場馬上投票", "C. 寄信投票"], size=22.5, gap=10)
c.ex("B2", "完成句子", "躉船", "Lastkähne mit Pontons.",
"維港煙花由___聯同多艘浮船施放。", instr="Lückentext", size=22, gap=10)
c.para("分清兩地用語，繁體中文就讀得更準。", 22)
c.end_report()

bx = COLX[3]
errs = [
    ("「101煙火是全台最長」", "→「義大999秒最長，101只有360秒」", "E-Da ist am längsten, nicht Taipei 101."),
    ("「1月1日台灣放假是因為元旦」", "→「台灣這天是開國紀念日，香港是一月一日公眾假期」", "Taiwan: Gründungstag; Hongkong: Feiertag."),
    ("「跨年夜不用上班」", "→「12月31日照常上班，下班才去倒數」", "31. Dez. ist Arbeitstag."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　Fehlerklinik", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「先散場，再看日出。」句式「先……再……」表示做事的順序：第一件做完，才做第二件。自己造一句：先___，再___。"
wcn = "Satzmuster: xian … zai … — erst das eine, dann das nächste."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Satzmuster", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月31日晚上，我想先去看新北1314煙火，不用熬夜；1月1日清晨，再去海邊等曙光。連假三天，一天倒數，一天看日出，一天在家休息。——淡水小讀者（編輯範例）」"
lcn = "Beispiel der Redaktion, kein echter Brief. Versprechen gilt für VOL.11."
lt2 = "延期披露：上期預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　Leserecke", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　Sätze der Woche — Wort für Wort aus den Artikeln dieser Ausgabe", 27, "sans", True, OLIVE)
quotes = [
    ("「一個午夜，兩座城市，三天連假」", "Eine Mitternacht, zwei Städte, drei freie Tage.", "S. 1"),
    ("「請四天假，可以連放十天」", "Vier Tage frei machen zehn.", "S. 2"),
    ("「北捷四十二小時不收班，散場這樣走」", "Nacht-Metro, Plan für den Abgang.", "S. 2"),
    ("「最長的煙火不在台北」", "Längstes Feuerwerk nicht in Taipeh.", "S. 3"),
    ("「連假球場不休息，職籃週末開打」", "Basketball das ganze Ferienwochenende.", "S. 4"),
    ("「五月天進戲院跨年」", "Mayday zählen im Kino herunter.", "S. 5"),
    ("「別人放連假，高三在倒數」", "Abschlussklassen zählen, keine Ferien.", "S. 5"),
    ("「新年第一天，薪水單先變了」", "Neues Jahr, zuerst neue Lohnabrechnung.", "S. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期預告　Nächste Woche (VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：1月4日、5日春節車票開賣，1月5日學測查試場，冬日小鎮結束，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
