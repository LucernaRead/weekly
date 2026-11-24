# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　言語", "De Lucerna", "言語に注目　Drie niveaus, drie gereedschappen　3レベル、3つの道具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　PAKJESAVONDWOORDEN", 24)
a.para("De woorden van deze week horen bij pakjesavond: pakjesavond, de surprise, het gedicht en de schoen. Pakjesavond is de avond van 5 december met de grote cadeaus. Een surprise is een cadeau in een gekke verpakking, met een gedicht erbij.", 21.5)
a.para("En de schoen: kinderen zetten 's avonds hun schoen bij de deur, met een wortel voor het paard en een verlanglijstje erin. 's Nachts komt Sinterklaas met een klein cadeautje. Onthoud ook: stemmen is kiezen — je stemt voor de Top 2000.", 21.5)
a.bridge("pakjesavond プレゼントの夜；de surprise 変装プレゼント。het gedicht 詩；de schoen 靴。")  # width scan (sans 20.5): default w=CW wraps to 2 clean lines (line 1 ends 。, line 2 starts het gedicht); w=400 left a leading ； on line 2.
a.ex("A2", "文の完成", "pakjesavond", "pakjesavond = プレゼントの夜",
     "Op 5 december is het ___.", instr="空所補充", size=20.5, gap=10)
a.ex("A2", "文の完成", "gedicht", "gedicht = 詩",
     "Bij een surprise hoort een ___.", instr="空所補充", size=20.5, gap=10)
a.ex("A2", "選択問題", "B", "サプライズは変わった包装に隠した贈り物",
     "«De surprise» is... A. een liedje · B. een cadeau in een gekke verpakking · C. een boek", size=20.5, gap=10)
a.ex("A2", "文の完成", "schoen", "schoen = 靴",
     "Kinderen zetten hun ___ bij de deur.", instr="空所補充", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　HET PERFECTUM", 24)
b.para("Nederlands vertelt over het verleden met het perfectum: hebben of zijn + voltooid deelwoord. Voorbeelden: «Ik heb gestemd voor de Top 2000.» «Gijs Naber heeft Stefan de Walle opgevolgd.» «Last Christmas is geklommen naar nummer 13.»", 21.5)
b.para("Let op: zijn gebruik je bij gaan, komen, klimmen en blijven — «Ik ben naar Groningen gegaan.» Het voltooid deelwoord eindigt vaak op -d of -t: gestemd, gemaakt, gekeken. Of het is onregelmatig: gezongen, gewonnen, geschreven.", 21.5)
b.bridge("gestemd 投票した；gemaakt 作った；gekeken 見た；gezongen 歌った。現在完了形はすでに起こったことを表す。")  # v2: drops 现在 so 现在完成时 is not split across lines (orig wrapped 现在完 | 成时…). 3 lines, last line starts with 讲.
b.ex("B1", "文の完成", "heb gestemd", "stemmenの現在完了形：heb gestemd",
     "Ik ___ (stemmen) voor de Top 2000.", instr="空所補充", size=20.5, gap=10)
b.ex("B1", "文の完成", "heeft opgevolgd", "opvolgenの現在完了形：heeft opgevolgd",
     "Gijs Naber ___ (opvolgen) Stefan de Walle.", instr="空所補充", size=20.5, gap=10)
b.ex("B1", "文の完成", "is geklommen", "klimmenはzijnを使う：is geklommen",
     "Last Christmas ___ (klimmen) naar nummer 13.", instr="空所補充", size=20.5, gap=10)
b.ex("B1", "選択問題", "B", "heb gestemdは現在完了形",
     "«Heb gestemd» is... A. de verleden tijd · B. het perfectum · C. de toekomst", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ZINNEN MET ALS", 24)
c.para("Met «als» zeg je wanneer iets gebeurt, of wat er dan gebeurt: «Als het zaterdag is, is het pakjesavond.» «Als je stemt, kies je je favoriete liedjes.» De als-zin staat vooraan of achteraan; het werkwoord staat dan op de tweede plaats in de hoofdzin.", 21.5)
c.para("Voorbeeld: «Als de stembus in Groningen is, ga ik kijken.» «Ik ga kijken, als de stembus in Groningen is.» Een als-zin is geen reden — het is een voorwaarde: dit gebeurt, als dat gebeurt.", 21.5)
c.bridge("als もし、～のとき；als het zaterdag is 土曜日なら；als je stemt 投票するなら。", w=370)
c.ex("B2", "文の完成", "als", "als = もし、～のとき",
     "___ het zaterdag is, is het pakjesavond.", instr="空所補充", size=20.5, gap=10)
c.ex("B2", "選択問題", "B", "als節は条件を表し、疑問ではない",
     "«Als je stemt, kies je je favoriete liedjes» is... A. een vraag · B. een voorwaarde · C. een bevel", size=20.5, gap=10)
c.ex("B2", "文の完成", "ga", "als節の後の主文では、動詞が2番目に来る：ga ik",
     "Als de stembus in Groningen is, ___ ik kijken.", instr="空所補充", size=20.5, gap=10)
c.ex("B2", "文の完成", "is", "zijnはals節の末尾に置く：is",
     "Ik ga kijken, als de stembus in Groningen ___.", instr="空所補充", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«De pakjesavond speelt zaterdag.»", "→ Fout: pakjesavond is een avond, geen speler: «Pakjesavond is zaterdag.»", "パッケスアーフォントは夜のことであり、選手ではない。"),
    ("«Ik zet een schoen.»", "→ «De schoen zetten» vraagt een bezittelijk woord: «Ik zet mijn schoen.»", "mijn schoen（私の靴）と言う。"),
    ("«Ik heb gestemmen voor de Top 2000.»", "→ Het voltooid deelwoord is gestemd: «Ik heb gestemd.»", "stemmenの過去分詞はgestemd。"),
    ("«Als het zaterdag is, ik blijf thuis.»", "→ Na de als-zin staat het werkwoord vooraan: «... blijf ik thuis.»", "als節の後は動詞が先頭：blijf ik thuis。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　まちがいクリニック", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«pakjesavond» betekent: de avond van 5 december met de grote cadeaus."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("pakjesavond = パッケスアーフォント：12月5日の夜、大きなプレゼントの夜。", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　今週の言葉", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "pakjesavond = パッケスアーフォント：12月5日の夜、大きなプレゼントの夜。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Bram en ik leer Nederlands. Zaterdag is het pakjesavond: ik heb een surprise gemaakt met een gedicht van vier regels. En maandag stem ik voor de Top 2000!» — Bram (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.7."
dt_zh = "手紙も作文もまだなし — 例文。VOL.7へ。"
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("送ってください。VOL.7に掲載！", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "送ってください。VOL.7に掲載！", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo (W47: every page carries a public-domain image) ----
ix7, iw7 = span_x(0, 2)
image(p, "boeken.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Boeken in een boekwinkel. In december leest heel Nederland — en zingt mee met de Top 2000.",
              "Foto: Cristina Gottardi / Unsplash — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　今週の金言（今号の記事から一字一句）", 27, "sans", True, OLIVE)
quotes = [
    ("«Op zaterdag 5 december is het pakjesavond»", "12月5日土曜日はパッケスアーフォント。", "Pagina 1"),
    ("«De eerste aflevering trok 2,3 miljoen kijkers»", "初回は230万人が視聴した。", "Pagina 1"),
    ("«Stemmen kan tot maandag 7 december 16:00 uur»", "投票は12月7日月曜日16:00まで。", "Pagina 1"),
    ("«Op 5 december pakjesavond, op 6 december de tweede advent»", "12月5日はパッケスアーフォント、12月6日は待降節第2主日。", "Pagina 2"),
    ("«Bovenaan staat nog steeds Babydoll van Jamie Miller»", "Jamie MillerのBabydollが依然として首位。", "Pagina 3"),
    ("«PSV won met 1–4 bij NEC en staat bovenaan met 29 punten»", "PSVは敵地でNECに4–1で勝ち、29ポイントで首位。", "Pagina 4"),
    ("«De Top 2000 Stembus rijdt een week lang door Nederland»", "Top 2000投票バスは1週間かけてオランダを巡る。", "Pagina 5"),
    ("«Een traditie leeft als mensen haar blijven vieren»", "伝統は、人々が祝い続けると生き続ける。", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 90 + (16 if (i % 4) >= 3 else 0)
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　来週 (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Maandag 7 december hoor je de top 10 van de Top 2000 — en in december: meer Europees voetbal, op 8, 9 en 10 december. Verder: jullie brieven en de beste teksten van pagina 8. En de kerstmarkten gaan door. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
