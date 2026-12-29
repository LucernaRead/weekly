# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　ことば (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ことば　Langue", "Lucerna", "言語フォーカス　三つのレベル、三つのテーマ　Trois niveaux, trois thèmes")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　仕事始めのことば", 24)
a.para("仕事始めのことばを覚えましょう。『仕事始め』は、新年に初めて仕事をする日です。『大発会』は、証券取引所の年明け最初の取引です。『初市』は、市場の年明け最初の日です。", 21.5)
a.para("仕事始めは1月4日、初市は1月5日です。", 21.5)
a.bridge("仕事始め reprise du travail　大発会 première séance de Bourse　初市 premier marché de l’année.")
a.ex("A2", "Choix multiple", "A", "仕事始め＝premier jour de travail",
     "『仕事始め』とは？ A. 新年に初めて仕事をする日　B. 一年の最後の日　C. 祝日", instr="Choix multiple", size=20.5, gap=6)
a.ex("A2", "Compléter", "大発会", "Première séance de Bourse : daihakkai",
     "証券取引所の年明け最初の取引を「___」と言います。", instr="À compléter", size=20.5, gap=6)
a.ex("A2", "Choix multiple", "A", "Reprise le 4 janvier",
     "仕事始めはいつですか。 A. 1月4日　B. 1月7日　C. 1月11日", instr="Choix multiple", size=20.5, gap=6)
a.ex("A2", "Compléter", "初市", "Premier jour du marché : hatsuichi",
     "市場の年明け最初の日を「___」と言います。", instr="À compléter", size=20.5, gap=6)
a.para("挨拶は「あけましておめでとうございます」です。", 21.5)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　二十歳のことば", 24)
b.para("はたちは、二十歳の読み方です。『式典』は、自治体が開く行事です。『節目』は、人生の区切りのことです。", 21.5)
b.para("成人の日は1月11日です。二十歳のつどいは、週末に開かれます。", 21.5)
b.ex("B1", "Choix multiple", "C", "はたち＝lecture de vingt ans",
     "『はたち』とは？ A. 十八歳　B. 式典　C. 二十歳の読み方", instr="Choix multiple", size=20.5, gap=6)
b.ex("B1", "Compléter", "式典", "Cérémonie organisée par la collectivité",
     "自治体が開く行事を「___」と言います。", instr="À compléter", size=20.5, gap=6)
b.ex("B1", "Choix multiple", "A", "fushime＝étape marquante de la vie",
     "『節目』とは？ A. 人生の区切り　B. 振袖　C. 祝日", instr="Choix multiple", size=20.5, gap=6)
b.ex("B1", "Compléter", "11", "Jour de la majorité le 11 janvier",
     "成人の日は、1月 ___ 日です。", instr="À compléter", size=20.5, gap=6)
b.para("振袖を着る人も、スーツの人もいます。写真を撮って、家族に見せましょう。", 21.5)
b.para("節目の日は、お祝いの言葉をかけましょう。", 21.5)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　成年と範囲のことば", 24)
c.para("『成年年齢』は、大人として認められる年齢です。『対象』は、行事の相手になる人です。『範囲』は、調べた広さのことです。", 21.5)
c.para("成年年齢は18歳ですが、式典の対象は二十歳です。数字の範囲を見ましょう。", 21.5)
c.bridge("成年年齢 âge de la majorité　対象 personnes concernées　範囲 périmètre.")
c.ex("B2", "Choix multiple", "B", "seijin nenrei＝âge de la majorité",
     "『成年年齢』とは？ A. 式典の日　B. 大人として認められる年齢　C. 調べた広さ", instr="Choix multiple", size=20.5, gap=6)
c.ex("B2", "Compléter", "対象", "Personnes concernées : taishō",
     "行事の相手になる人を「___」と言います。", instr="À compléter", size=20.5, gap=6)
c.ex("B2", "Choix multiple", "C", "han’i＝périmètre de l’enquête",
     "『範囲』とは？ A. 大人の年齢　B. 行事の相手　C. 調べた広さ", instr="Choix multiple", size=20.5, gap=6)
c.ex("B2", "Compléter", "18", "Majorité à 18 ans",
     "成年年齢は ___ 歳です。", instr="À compléter", size=20.5, gap=6)
c.para("お酒とたばこは、二十歳からです。成年年齢と、健康の年齢は違います。", 21.5)
c.end_report()

bx = COLX[3]
errs = [
    ("「申請書を1月10日まで出します」", "→ 期限は『までに』：『1月10日までに出します』。", "Échéance : made ni, au plus tard."),
    ("「成人の日は祝日だです」", "→ 『だ』はいりません：『祝日です』。", "On ne combine pas da et desu."),
    ("「七草がゆが温かいです、おいしいです」", "→ い形容詞は『て』形にします：『温かくて、おいしいです』。", "Adjectifs en -i : forme en -te pour relier."),
    ("「寒いです、温かい服を着ます」", "→ 理由は『ので』でつなぎます：『寒いので、温かい服を着ます』。", "Pour la cause, on relie par node."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("まちがい診療所　Erreurs à éviter"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, mark_reader(cn), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "『〜までに〜てください』 — 申請書は1月10日までに出してください。"
wcn = "Structure : veuillez … au plus tard le …"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("今週のフレーム　Modèle de phrase"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「こんにちは。私は学生です。私の今年の漢字は、「始」です。1月4日、仕事始めの日に、新しい計画を立てました。」— 読者の手紙の例"
ld = "※この手紙は編集部の例です。本当の読者の手紙と前号の作文の優秀作は、届きませんでした。VOL.12に載せます。テーマは、『私の今年の漢字』のままです。"
lcn = "Lettre d’exemple de la rédaction ; le meilleur texte précédent n’est pas arrivé : rendez-vous au VOL.12. Thème inchangé : Mon kanji de l’année."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20.5, CW - 44)) * 29 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26 + 16
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("読者の手紙　Courrier des lecteurs"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20.5, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(lcn), 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

kb_x, kb_w = MX, COLX[2] + CW - MX
kb_y, kb_h = 1180, 230
p.rect(kb_x, kb_y, kb_w, kb_h, fill=BOX)
p.text(kb_x + 22, kb_y + 42, "「始」は、始まりの漢字", 26, "sans", True, OLIVE)
p.para(kb_x + 22, kb_y + 82, "仕事始め、初市、初詣。1月は「始」と「初」の月です。「始」は、始めることです。「初」は、初めてのことです。自分の今年の漢字を、一字選んでみましょう。理由も一緒に書きましょう。作文は 8面です。", 21.5, "serif", False, INK, kb_w - 44, 1.42)
print("P7 kanji box ends", kb_y + kb_h)

fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("今週のフレーズ　Phrases de la semaine (mot pour mot, tirées de ce numéro)"), 27, "sans", True, OLIVE)
quotes = [
    ("「1月4日（月よう日）は、仕事始めです。」", "Le lundi 4 janvier, c’est la reprise du travail.", "page 1"),
    ("「七草がゆを朝に食べて、一年の健康を願います。」", "Le matin, on mange la bouillie aux sept herbes en souhaitant une année de santé.", "page 2"),
    ("「成人の日は、1月11日（月よう日・祝日）です。」", "Le Jour de la majorité est le lundi 11 janvier, jour férié.", "page 3"),
    ("「桐蔭学園（神奈川）は、3連覇中です。」", "Tōin Gakuen (Kanagawa) en est à trois titres de suite.", "page 4"),
    ("「大学入学共通テストは、1月16日（土よう日）と17日（日よう日）です。」", "L’examen commun d’entrée à l’université a lieu les 16 et 17 janvier.", "page 5"),
    ("「十八歳で大人、二十歳で祝う。」", "Adulte à 18 ans, célébré à 20 ans.", "page 6"),
    ("「はたちは、二十歳の読み方です。」", "Hatachi est la lecture du mot pour vingt ans.", "page 7"),
    ("「仕事始めの週は、5日間働きます。」", "On travaille cinq jours la semaine de la reprise.", "page 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 118
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(cn + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 118 + 18
p.rect(MX, py, RIGHT - MX, 160, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("来週　La semaine prochaine (VOL.12)"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "成人の日と鏡開き（1月11日）、高校サッカーの決勝（1月11日）、大学入学共通テスト（1月16日と17日）をお知らせします。読者の手紙と第8版の作文の優秀作も載せます。お楽しみに！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 160)
p.foot(7)
p.save(f"{OUT}/p7-kotoba.svg")
print("P7 saved, exercises so far:", len(REG))
