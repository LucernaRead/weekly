# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　ことば (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ことば　Taal", "Lucerna", "言語フォーカス　三つのレベル、三つのテーマ　Drie niveaus, drie thema's")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流星群のことば", 24)
a.para("ふたご座流星群のことばを覚えましょう。『流星群』は、たくさんの流星が流れることです。『極大』は、いちばん多く見える時です。『月明かり』は、月の光です。ふたご座流星群は、三大流星群のひとつです。", 21.5)
a.para("流星は、ふたご座の方から流れてきます。14日の夜は、月明かりがありません。", 21.5)
a.bridge("流星群 een meteorenzwerm　極大 het maximum　月明かり maanlicht　見上げる omhoog kijken")
a.ex("A2", "meerkeuze", "A", "Een meteorenzwerm = veel vallende sterren",
     "『流星群』とは？ A. たくさんの流星が流れること　B. 月の光　C. 星座の名前", instr="meerkeuze", size=20.5, gap=6)
a.ex("A2", "zinnen aanvullen", "極大", "De meeste meteoren: dat heet het maximum",
     "流星が、いちばん多く見える時を「___」と言います。", instr="invullen", size=20.5, gap=6)
a.ex("A2", "meerkeuze", "A", "In de nacht van 14 december is er geen maanlicht",
     "14日の夜、月明かりはどうですか。 A. ありません　B. とても明るいです　C. 昼より明るいです", instr="meerkeuze", size=20.5, gap=6)
a.ex("A2", "zinnen aanvullen", "ふたご座", "De meteoren komen uit de richting Tweelingen",
     "流星は、___ の方から流れてきます。", instr="invullen", size=20.5, gap=6)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行語のふり返り", 24)
b.para("流行語大賞を、ふり返りましょう。大賞は、『りくりゅう』です。ミラノ・コルティナ冬季五輪のフィギュアスケートペアで、日本初の金メダルを取った三浦璃来選手と木原龍一選手の愛称です。", 21.5)
b.para("トップテンには、『言語化』もあります。「ことばにする」という意味です。『酷暑日』は、とても暑い日のことです。『ちいかわ（現象）』は、ちいかわの大きな人気のことです。", 21.5)
b.ex("B1", "meerkeuze", "C", "Rikuryū is de koosnaam van het kunstschaatspaar",
     "『りくりゅう』は、だれの愛称ですか。 A. 歌手の2人　B. 漫才の2人　C. フィギュアスケートのペアの2人", instr="meerkeuze", size=20.5, gap=6)
b.ex("B1", "zinnen aanvullen", "言語化", "Modewoord voor «in woorden uitdrukken»: gengoka",
     "「ことばにする」という意味の流行語は、「___」です。", instr="invullen", size=20.5, gap=6)
b.ex("B1", "meerkeuze", "A", "Een kokushobi is een snikhete dag",
     "『酷暑日』とは？ A. とても暑い日　B. とても寒い日　C. 雨の日", instr="meerkeuze", size=20.5, gap=6)
b.ex("B1", "zinnen aanvullen", "ちいかわ", "De populaire manga in de top 10 is Chiikawa",
     "トップテンに入った人気の漫画は、「___」です。", instr="invullen", size=20.5, gap=6)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　利上げのことば", 24)
c.para("『利上げ』は、金利を上げることです。『政策金利』は、中央銀行が決める金利です。『物価の上振れリスク』は、物価が上がりすぎるおそれです。", 21.5)
c.para("日銀は、12月17日と18日に会合を開きます。政策金利を1.25％程度から1.5％程度へ引き上げる方針です。実現すれば、1995年以来、約31年ぶりの水準です。", 21.5)
c.bridge("金利 de rente　引き上げる verhogen　水準 het niveau")
c.ex("B2", "meerkeuze", "B", "Een renteverhoging = de rente omhoog",
     "『利上げ』とは？ A. 金利を下げること　B. 金利を上げること　C. 金利を変えないこと", instr="meerkeuze", size=20.5, gap=6)
c.ex("B2", "zinnen aanvullen", "政策金利", "De rente van de centrale bank heet de beleidsrente",
     "中央銀行が決める金利を「___」と言います。", instr="invullen", size=20.5, gap=6)
c.ex("B2", "meerkeuze", "C", "Het risico dat de prijzen te hard stijgen",
     "『物価の上振れリスク』とは？ A. 物価が下がるおそれ　B. 物価が変わらないこと　C. 物価が上がりすぎるおそれ", instr="meerkeuze", size=20.5, gap=6)
c.ex("B2", "zinnen aanvullen", "31", "Als het doorgaat, voor het eerst in zo'n 31 jaar",
     "利上げが実現すれば、約 ___ 年ぶりの水準です。", instr="invullen", size=20.5, gap=6)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「来週、京都へ行きました」", "→ 『来週』があるので未来形：『京都へ行きます』。", "Met «来週» gebruik je de toekomende tijd."),
    ("「日本語を勉強します、話します」", "→ 2つの動作は『て』でつなぎます：『勉強して、話します』。", "Verbind twee acties met de て-vorm."),
    ("「この映画はおもしろいです、長いです」", "→ い形容詞は『て』形にします：『おもしろくて、長いです』。", "Verbind i-bijvoeglijke naamwoorden met de て-vorm."),
    ("「雨が降っています、傘を持って行きます」", "→ 理由は『ので』でつなぎます：『雨が降っているので、傘を持って行きます』。", "Geef de reden aan met ので."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "まちがい診療所　Foutenkliniek", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "『〜を見に行きます』 — 流星群を見に行きます。M-1の決勝を見に行きます。"
wcn = "Structuur: … gaan kijken."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "今週のフレーム　Structuur", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「こんにちは。私は中学生です。私の今年の漢字は、「星」です。14日の夜、家族とふたご座流星群を見ます。」— 読者の手紙の例"
ld = "※この手紙は編集部の例です。本当の読者の手紙と前号の作文の優秀作は、届きませんでした。VOL.9に載せます。新しいテーマは、『私の今年の漢字』です。"
lcn = "Een voorbeeldbrief. Er kwamen geen brieven of opstellen; beide in VOL.9. Nieuw thema: «Mijn kanji van het jaar»."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20.5, CW - 44)) * 29 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26 + 16
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "読者の手紙　Brieven van lezers", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20.5, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- kanji box (spans cols 0-2, in the slack below the language columns) ----
kb_x, kb_w = MX, COLX[2] + CW - MX
kb_y, kb_h = 1180, 230
p.rect(kb_x, kb_y, kb_w, kb_h, fill=BOX)
p.text(kb_x + 22, kb_y + 42, "「今年の漢字」は、今日12月14日に発表", 26, "sans", True, OLIVE)
p.para(kb_x + 22, kb_y + 82, "発表は、12月14日（月よう日）、京都の清水寺です。1995年から続く、年末の風物詩です。応募の締切は、12月9日（水よう日）の午後6時でした。今年の漢字は、発表の後に、ここに入れます。自分の今年の漢字を、一字選んでみましょう。（8面の作文）", 21.5, "serif", False, INK, kb_w - 44, 1.42)
print("P7 kanji box ends", kb_y + kb_h)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "今週のフレーズ　Zinnen van de week (letterlijk uit dit nummer)", 27, "sans", True, OLIVE)
quotes = [
    ("「『VIVANT』は、公開3日で58億円を超えました。」", "VIVANT haalde in 3 dagen meer dan 58 miljard yen.", "p. 1"),
    ("「ふたご座流星群は、14日（月よう日）の夜に極大になります。」", "De Geminiden bereiken hun maximum in de nacht van maandag 14 december.", "p. 1"),
    ("「電気とガスの値引きは、12月から始まります。」", "De korting op elektriciteit en gas begint in december.", "p. 2"),
    ("「今年の漢字は、12月14日に発表されます。」", "De kanji van het jaar wordt bekendgemaakt op 14 december.", "p. 3"),
    ("「高校駅伝は、12月20日に京都で行われます。」", "De ekiden van de middelbare scholen wordt gehouden op 20 december in Kyoto.", "p. 4"),
    ("「M-1の決勝は、12月20日です。」", "De M-1-finale is op 20 december.", "p. 5"),
    ("「日銀は、12月17日と18日に会合を開きます。」", "De Bank of Japan vergadert op 17 en 18 december.", "p. 7"),
    ("「流星は、ふたご座の方から流れてきます。」", "De meteoren komen uit de richting van de Tweelingen.", "p. 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 118
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 118 + 18
p.rect(MX, py, RIGHT - MX, 160, fill=CLOTH)
p.text(MX + 28, py + 44, "来週　Volgende week (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "天皇杯準々決勝（12月23日）、全日本フィギュア（12月24〜27日）、スーパームーン（12月24日）、紅白歌合戦（12月31日）をお知らせします。読者の手紙と第8版の作文の優秀作も載せます。お楽しみに！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 160)
p.foot(7)
p.save(f"{OUT}/p7-kotoba.svg")
print("P7 saved, exercises so far:", len(REG))
