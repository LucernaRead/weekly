# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("語言　Langue", "Lucerna", "語言聚焦　三個級別　三個主題　Trois niveaux, trois thèmes")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　聖誕市集的話　Mots de Noël", 25)
a.para("Noël apporte ses propres mots. Cette semaine : 聖誕 (Noël), 市集 (marché), 燈飾 (lumières) et 熱紅酒 (vin chaud).", 22)
a.expl("Quatre mots de Noël de ce numéro : 聖誕, 市集, 燈飾, 熱紅酒.")
a.para("聖誕, c'est Noël — la saison commence à Taipei et à Hong Kong. 市集 est un marché — le marché allemand de New Taipei. 燈飾, ce sont les lumières de Noël. 熱紅酒, c'est du vin chaud, tiède et doux.", 22)
a.ex("A2", "完成句子", "燈飾", "Les lumières de Noël sont magnifiques.",
     "耶誕城的___很漂亮，晚上去最美。", instr="Compléter", size=22, gap=10)
a.ex("A2", "單選", "C", "Le marché de New Taipei est au Civic Plaza.",
     "德國聖誕市集新北場在哪裡？", opts=["A. 中環", "B. 駁二", "C. 市民廣場"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "Le vin chaud te réchauffe.",
     "德國市集有香腸、豬腳，還有熱___。", instr="Compléter", size=22, gap=10)
a.ex("A2", "單選", "B", "La saison de Noël de Gongguan ouvre le 5 déc.",
     "公館聖誕季從哪天開始？", opts=["A. 12月3日", "B. 12月5日", "C. 12月4日"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。12月5日，去閱讀節找一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　電影與音樂　Films et musique", 25)
b.para("Le cinéma et la musique partagent les gros titres de cette semaine. Groupe les mots et ils restent : cinéma （得獎、首封） et musique （最終回、開唱）.", 22)
b.expl("Groupe les mots : cinéma (得獎/首封), musique (最終回/開唱).")
b.para("得獎 signifie remporter un prix ; 首封 signifie remporter un grand prix pour la première fois. 最終回 est le dernier spectacle d'une tournée ; 開唱 signifie commencer à chanter.", 22)
b.ex("B1", "完成句子", "首封", "Une première victoire, c'est 首封.",
     "劉冠廷第一次拿影帝，叫___影帝。", instr="Compléter", size=22, gap=10)
b.ex("B1", "單選", "C", "《善男信女》 a remporté le meilleur film et le meilleur scénario original.",
     "《善男信女》得了哪兩個獎？", opts=["A. 最佳導演、最佳剪輯", "B. 最佳動畫片、最佳改編劇本", "C. 最佳劇情片、最佳原著劇本"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "La finale de la tournée, c'est 最終回.",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="Compléter", size=22, gap=10)
b.ex("B1", "單選", "C", "JANNABI commence à 18 h 00.",
     "JANNABI台北場幾點開始？", opts=["A. 19:30", "B. 19:00", "C. 18:00"], size=22, gap=10)
b.para("Astuce mémoire : apprends d'abord 首封, puis 最終回, puis 開唱.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　時間與選擇　Temps et choix", 25)
c.para("Pour planifier une semaine, il faut des mots du temps. Cette semaine : 時間軸 (frise chronologique), 取捨 (choisir), 同夜 (la même nuit) et 壓軸 (le numéro final).", 22)
c.expl("Quatre mots de planification de ce numéro : 時間軸, 取捨, 同夜, 壓軸.")
c.para("時間軸 est une frise chronologique — cinq grandes dates sur une ligne. 取捨 signifie choisir : on ne peut pas tout voir. 同夜 signifie la même nuit — 5 déc., quatre spectacles. 壓軸 est le numéro final d'un spectacle.", 22)
c.ex("B2", "單選", "C", "La TPBL commence le 2 déc., le premier repère.",
     "時間軸上，12月5日之前最早的是哪一件？", opts=["A. 開唱夜", "B. 阿信開唱", "C. TPBL開打"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "Lis la frise chronologique pour planifier ta semaine.",
     "先看___，再決定去哪一件。", instr="Compléter", size=22, gap=10)
c.ex("B2", "單選", "B", "Quatre grands spectacles jouent dans la nuit du 5 déc.",
     "12月5日同一晚有幾場大秀？", opts=["A. 2場", "B. 4場", "C. 6場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "On ne peut pas tout voir : choisis.",
     "八件大事同一天，要學會___。", instr="Compléter", size=22, gap=10)
c.para("Pas besoin de beaucoup de mots pour planifier — apprends-en quatre et la semaine te semblera plus proche.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「最佳動畫片是《滄海情深》」", "→「最佳動畫片是《滄海琴聲》」", "Le meilleur film d'animation est 《滄海琴聲》, aussi meilleur scénario adapté."),
    ("「HBL本週在新竹開打」", "→「HBL預賽11月26日打完，本週無賽事，下一階段12月14日才到新竹」", "Les préliminaires de la HBL se sont terminés le 26 nov. ; pas de match cette semaine, prochaine étape le 14 déc."),
    ("「德國聖誕市集台北場12月4日開幕」", "→「新北場12月4日開幕，台北場12月11日才開幕」", "Le marché allemand ouvre le 4 déc. à New Taipei ; l'étape de Taipei ouvre le 11 déc."),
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
wt = "「天氣越冷，耶誕城越熱鬧。」 — la structure 越…越… signifie plus X, plus Y. Fais la tienne : 天氣越冷，就越想喝熱紅酒。"
wcn = "Structure : 越…越… — plus X, plus Y. Fais ta propre phrase."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本週句式　Structure de phrase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：11月22日晚上，我和媽媽一起看金馬獎轉播，等得獎名單揭曉。12月5日，我想去中正紀念堂看臺灣閱讀節，下午去市民廣場逛德國聖誕市集。——台北小讀者（編輯範例）」"
lcn = "Une lettre d'exemple de la rédaction — pas une vraie lettre. VOL.5 promettait de vraies lettres à partir de ce numéro ; à la clôture, aucune n'était arrivée. La promesse est reportée à VOL.7."
lt2 = "延期披露：VOL.5曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。"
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
    ("「《善男信女》奪得最佳劇情片」", "We Are Born Good a remporté le meilleur film.", "p. 1"),
    ("「阿信第一次開個人演唱會」", "Ashin donne son premier concert en solo.", "p. 1"),
    ("「冬天真的來了」", "L'hiver est vraiment arrivé.", "p. 2"),
    ("「德國聖誕市集連續第七年在台舉辦」", "Le marché de Noël allemand revient à Taïwan pour la septième année.", "p. 2"),
    ("「《善男信女》現正熱映中」", "We Are Born Good est actuellement à l'affiche.", "p. 3"),
    ("「臺灣閱讀節邁入第15年」", "Le Festival de lecture de Taïwan fête ses 15 ans.", "p. 3"),
    ("「12月5日，台港同夜開唱」", "Le 5 déc., Taipei et Hong Kong chantent la même nuit.", "p. 5"),
    ("「先選一件，其他的留到下次」", "Choisis-en un et laisse le reste pour la prochaine fois.", "p. 6"),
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
p.text(MX + 28, py + 44, "下期預告　La semaine prochaine (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：12月5日四場演唱會現場情況、德國市集台北場開幕、新北耶誕演唱會，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
