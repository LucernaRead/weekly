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
a.head("A2　冬至と月のことば", 24)
a.para("冬のことばを覚えましょう。『冬至』は、一年で昼がいちばん短い日です。『ゆず湯』は、ゆずを入れたお風呂です。『満月』は、丸い月です。今年の冬至は、12月22日です。", 21.5)
a.para("24日の夜は、スーパームーンです。月が大きく見えます。空を見上げましょう。", 21.5)
a.bridge("冬至 le solstice d’hiver　満月 la pleine lune　見上げる lever les yeux")
a.ex("A2", "Choix multiple", "A", "冬至 = jour le plus court de l’année",
     "『冬至』とは？ A. 一年で昼がいちばん短い日　B. 一年で昼がいちばん長い日　C. クリスマスの日", instr="Choix multiple", size=20.5, gap=6)
a.ex("A2", "Compléter", "ゆず湯", "Bain aux yuzus : ゆず湯",
     "ゆずを入れたお風呂を「___」と言います。", instr="Compléter", size=20.5, gap=6)
a.ex("A2", "Choix multiple", "A", "Super-lune la nuit du 24 décembre",
     "24日の夜、月はどうですか。 A. 大きく見えます　B. 見えません　C. 朝に見えます", instr="Choix multiple", size=20.5, gap=6)
a.ex("A2", "Compléter", "満月", "Lune ronde : 満月",
     "丸い月を「___」と言います。", instr="Compléter", size=20.5, gap=6)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　漫才のことば", 24)
b.para("漫才は、2人で笑わせる芸です。『ボケ』は、おかしいことを言う人です。『ツッコミ』は、ボケに答える人です。2人のテンポが大切です。", 21.5)
b.para("『敗者復活』は、一度敗けた人がもう一度挑戦することです。M-1の決勝は、12月20日でした。", 21.5)
b.ex("B1", "Choix multiple", "C", "ボケ＝celui qui lance les blagues",
     "『ボケ』は、だれですか。 A. 歌う人　B. 走る人　C. おかしいことを言う人", instr="Choix multiple", size=20.5, gap=6)
b.ex("B1", "Compléter", "ツッコミ", "Celui qui répond au ボケ : ツッコミ",
     "ボケに答える人を「___」と言います。", instr="Compléter", size=20.5, gap=6)
b.ex("B1", "Choix multiple", "A", "敗者復活＝deuxième chance après une défaite",
     "『敗者復活』とは？ A. 一度敗けた人がもう一度挑戦すること　B. 優勝すること　C. 歌うこと", instr="Choix multiple", size=20.5, gap=6)
b.ex("B1", "Compléter", "漫才", "Art comique à deux : 漫才",
     "2人で笑わせる芸を「___」と言います。", instr="Compléter", size=20.5, gap=6)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　物価のことば", 24)
c.para("『値上げ』は、値段が上がることです。『品目』は、ものの種類の数です。『家計』は、家のお金の出入りです。", 21.5)
c.para("12月の値上げは、167品目でした。一年では、20,368品目でした。数字は、比べる相手で見え方が違います。", 21.5)
c.bridge("原材料 les matières premières　人件費 les coûts de personnel　比べる comparer")
c.ex("B2", "Choix multiple", "B", "値上げ＝les prix augmentent",
     "『値上げ』とは？ A. 値段が下がること　B. 値段が上がること　C. 値段が変わらないこと", instr="Choix multiple", size=20.5, gap=6)
c.ex("B2", "Compléter", "品目", "Nombre de types d’articles : 品目",
     "ものの種類の数を「___」と言います。", instr="Compléter", size=20.5, gap=6)
c.ex("B2", "Choix multiple", "C", "家計＝budget du foyer",
     "『家計』とは？ A. 店の名前　B. 映画の題名　C. 家のお金の出入り", instr="Choix multiple", size=20.5, gap=6)
c.ex("B2", "Compléter", "167", "Décembre : 167 articles en hausse",
     "12月の値上げは ___ 品目でした。", instr="Compléter", size=20.5, gap=6)
c.end_report()

bx = COLX[3]
errs = [
    ("「年賀状を27日まで出します」", "→ 期限は『までに』：『27日までに出します』。", "La limite se dit avec 「までに」 : au plus tard le 27."),
    ("「クリスマスは平日だです」", "→ 『だ』はいりません：『平日です』。", "On ne combine pas 「だ」 et 「です」."),
    ("「月が大きいです、きれいです」", "→ い形容詞は『て』形にします：『大きくて、きれいです』。", "Les adjectifs en い se relient avec la forme en て."),
    ("「寒いです、ゆず湯に入ります」", "→ 理由は『ので』でつなぎます：『寒いので、ゆず湯に入ります』。", "Pour la cause, on relie avec 「ので」."),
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
wt = "『〜までに〜てください』 — 年賀状は27日までに出してください。"
wcn = "Structure : veuillez … au plus tard le …"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("今週のフレーム　Modèle de phrase"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「こんにちは。私は高校生です。私の今年の漢字は、「笑」です。20日の夜、家族とM-1の決勝を見ました。」— 読者の手紙の例"
ld = "※この手紙は編集部の例です。本当の読者の手紙と前号の作文の優秀作は、届きませんでした。VOL.10に載せます。新しいテーマは、『私の今年の漢字』です。"
lcn = "Lettre d’exemple de la rédaction, pas une vraie lettre ; la meilleure rédaction du numéro précédent n’est pas arrivée : les deux dans VOL.10. Nouveau thème : « Mon kanji de l’année »."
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
p.text(kb_x + 22, kb_y + 42, "「嵐」は、山と風の字", 26, "sans", True, OLIVE)
p.para(kb_x + 22, kb_y + 82, "「嵐」は、山の上に風がある字です。読み方は「あらし」です。台風や豪雨の強い風も、値上げの速さも、「嵐」と言えます。今年の漢字は、12月14日に清水寺で発表されました。自分の今年の漢字を、一字選んでみましょう。作文は 8面です。", 21.5, "serif", False, INK, kb_w - 44, 1.42)
print("P7 kanji box ends", kb_y + kb_h)

fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("今週のフレーズ　Phrases de la semaine (mot pour mot, tirées de ce numéro)"), 27, "sans", True, OLIVE)
quotes = [
    ("「M-1グランプリの決勝は、12月20日に行われました。」", "La finale du M-1 a eu lieu le 20 décembre.", "page 1"),
    ("「今年の漢字は「嵐」です。」", "Le kanji de l’année est « 嵐 ».", "page 1"),
    ("「12月22日は冬至です。」", "Le 22 décembre, c’est le solstice d’hiver.", "page 2"),
    ("「「嵐」は、45,473票で選ばれました。」", "« 嵐 » a été choisi avec 45 473 voix.", "page 3"),
    ("「全日本フィギュアは、12月24日に始まります。」", "Le championnat du Japon de patinage artistique commence le 24 décembre.", "page 4"),
    ("「ボンドロシールは、若者に人気です。」", "Les autocollants Bondoro sont populaires chez les jeunes.", "page 5"),
    ("「12月の値上げは、167品目です。」", "167 articles voient leur prix augmenter en décembre.", "page 6"),
    ("「漫才は、2人で笑わせる芸です。」", "Le manzai est un art comique à deux.", "page 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 118
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(cn + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 118 + 18
p.rect(MX, py, RIGHT - MX, 160, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("来週　La semaine prochaine (VOL.10)"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "紅白歌合戦（12月31日）、箱根駅伝（1月2日・3日）、大学ラグビー準決勝（1月2日）、仕事始め（1月4日）をお知らせします。読者の手紙と第8版の作文の優秀作も載せます。お楽しみに！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 160)
p.foot(7)
p.save(f"{OUT}/p7-kotoba.svg")
print("P7 saved, exercises so far:", len(REG))
