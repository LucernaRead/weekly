# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Langue", "Lucerna", "語言聚焦　三個級別　三個主題　Trois niveaux, trois thèmes")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流星雨的話　Mots météores", 25)
a.para("Les étoiles filantes arrivent : apprends d'abord quatre mots : 流星雨, 極大期, 輻射點, 火流星.", 22)
a.expl("Quatre mots des étoiles filantes : 流星雨, 極大期, 輻射點, 火流星.")
a.para("流星雨 : beaucoup d'étoiles filantes ensemble ; 極大期 : le moment où elles sont les plus nombreuses ; 輻射點 : le point d'où elles semblent venir ; 火流星 : une étoile filante très brillante. Maximum des Géminides le 14 déc. à 22h00.", 22)
a.ex("A2", "完成句子", "極大期", "Maximum des Géminides le 14 déc. à 22h00.",
     "雙子座流星雨12月14日晚上10點到___。", instr="Compléter", size=22, gap=10)
a.ex("A2", "單選", "A", "L'origine des Géminides : l'astéroïde 3200 Phaéton.",
     "雙子座流星雨的母體是什麼？", opts=["A. 小行星3200法厄同", "B. 哈雷彗星", "C. 月亮"], size=22, gap=10)
a.ex("A2", "完成句子", "火流星", "Les Géminides montrent des 火流星 brillantes.",
     "雙子座流星雨常常出現明亮的___。", instr="Compléter", size=22, gap=10)
a.ex("A2", "單選", "C", "On voit les étoiles filantes à l'œil nu, pas besoin de télescope.",
     "看流星雨需要望遠鏡嗎？", opts=["A. 需要", "B. 需要兩支", "C. 不用，肉眼就能看"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。冬天冷了，在家讀一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　漲價與福袋的話　Mots prix", 25)
b.para("Fin d'année : les mots des prix et des lucky bags : 漲價, 福袋, 兌換, 刪帳號.", 22)
b.expl("Fin d'année : 漲價, 福袋, 兌換, 刪帳號.")
b.para("漲價 : plus cher ; 福袋 : un sac surprise ; 兌換 : échanger des points ; 刪帳號 : supprimer un compte. 50嵐 nord +5 NT$ le 30 déc. ; Health Coins dès 1 000 ; LINE sans téléphone : avant le 31 déc.", 22)
b.ex("B1", "完成句子", "漲價", "50嵐 dans le nord augmente ses prix le 30 déc.",
     "北區50嵐12月30日起___。", instr="Compléter", size=22, gap=10)
b.ex("B1", "單選", "B", "Un lucky bag Hi-Life coûte 249 NT$.",
     "萊爾富福袋一袋幾元？", opts=["A. 231元", "B. 249元", "C. 10元"], size=22, gap=10)
b.ex("B1", "完成句子", "兌換", "Health Coins échangeables à partir de 1 000 pièces.",
     "健康幣滿1,000幣可以___。", instr="Compléter", size=22, gap=10)
b.ex("B1", "單選", "A", "LINE Facebook seulement : numéro avant le 31 déc.",
     "LINE只綁臉書的帳號，幾號前要綁電話？", opts=["A. 12月31日", "B. 12月14日", "C. 12月20日"], size=22, gap=10)
b.para("Apprends d'abord 漲價, puis 福袋, puis 兌換 et 刪帳號.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　馬拉松的話　Mots de la course", 25)
c.para("Le marathon arrive : apprends les mots de la course : 封路, 起跑, 限額, 金標籤.", 22)
c.expl("Quatre mots du marathon : 封路, 起跑, 限額, 金標籤.")
c.para("封路 : fermer la route ; 起跑 : le départ ; 限額 : le nombre maximum de participants ; 金標籤 : le label World Athletics des grandes courses. Marathon de Taipei le 20 déc. à 6h30, complet limité à 9 000.", 22)
c.ex("B2", "單選", "C", "Le marathon de Taipei part le 20 déc. à 6h30.",
     "臺北馬拉松幾點起跑？", opts=["A. 上午9點", "B. 下午5點", "C. 上午6點半"], size=22.5, gap=10)
c.ex("B2", "完成句子", "封路", "Le jour du marathon, les routes sont fermées.",
     "馬拉松當天___管制，影響全市交通。", instr="Compléter", size=22, gap=10)
c.ex("B2", "單選", "B", "Le complet est limité à 9 000 coureurs.",
     "臺北馬拉松全馬限額幾人？", opts=["A. 19,000人", "B. 9,000人", "C. 2.8萬人"], size=22.5, gap=10)
c.ex("B2", "完成句子", "金標籤", "Le marathon de Taipei est une course labellisée or.",
     "臺北馬拉松是___賽事。", instr="Compléter", size=22, gap=10)
c.para("Pas besoin d'apprendre beaucoup de mots de course : quatre suffisent, et le marathon devient clair.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「流星雨12月14日白天看」", "→「極大期是12月14日晚上10點，白天看不到流星雨」", "Le maximum est à 22h00, pas le jour."),
    ("「50嵐漲價是全台一起漲」", "→「這次公告的是北區門市，南北售價本來就不一樣」", "Cette fois, ce sont les magasins du nord qui annoncent la hausse."),
    ("「臺北馬拉松12月19日開跑」", "→「12月19日是耶誕歡樂早餐跑，馬拉松是12月20日星期日早上6點半」", "Le 19 déc., c'est la course du petit-déjeuner ; le marathon, c'est le 20 déc."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易錯診所　Clinique des erreurs", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「越晚，流星越多。」La structure 越……越…… signifie que plus une chose augmente, plus l'autre augmente aussi. Fais ta propre phrase : ___越___，___越___."
wcn = "Structure : 越……越……. Essaie de faire une phrase avec."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Structure de phrase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月14日晚上，我想和爸爸去圓山河濱公園看雙子座流星雨，聽說每小時有150顆。12月20日早上，我想去市政府前廣場看臺北馬拉松起跑，幫跑者加油。——台北小讀者（編輯範例）」"
lcn = "Une lettre d'exemple de la rédaction, pas une vraie lettre. La promesse est reportée à VOL.9."
lt2 = "延期披露：VOL.7曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "讀者園地　Coin des lecteurs", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本週金句　Phrases de la semaine — mot pour mot des articles de ce numéro", 27, "sans", True, OLIVE)
quotes = [
    ("「雙子座流星雨今晚到極大」", "Les Géminides sont à leur maximum ce soir.", "p. 1"),
    ("「《沙丘》星期二先上，《復聯》星期三接著來」", "Deux films sortent deux jours de suite.", "p. 3"),
    ("「臺北馬拉松星期日早上六點半起跑」", "Le marathon part dimanche matin.", "p. 4"),
    ("「暖冬還沒走，首波冷氣團還沒來」", "L'hiver n'est pas encore vraiment arrivé.", "p. 2"),
    ("「劉德華星期五在紅館開唱」", "Andy Lau chante vendredi.", "p. 3"),
    ("「莫內《睡蓮》來台北了」", "Les originaux de Monet sont exposés à Taipei.", "p. 3"),
    ("「福袋一袋249元，頭獎是台積電股票」", "Le gros lot du lucky bag, c'est une action.", "p. 5"),
    ("「先看時間軸，再排一週的行程」", "Regarde d'abord la frise, puis planifie.", "p. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期預告　La semaine prochaine (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
