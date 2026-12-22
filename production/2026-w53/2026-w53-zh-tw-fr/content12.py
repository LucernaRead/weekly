# -*- coding: utf-8 -*-
# W53 zh-tw core, VOL.10, issue week Mon 2026-12-28 to Sun 2027-01-03.
# Written natively for the Taiwan / Hong Kong ecosystem; never converted
# from zh-cn. Explanation layer in English (this core's reader language).
# W52 promises: Taipei 101 fireworks (P1/P3), Victoria Harbour countdown
# (P1/P3), readers' letters + best P8 writing (P7 disclosure, rolls VOL.11).
# TO-FILL: fireworks/crowds/sunrise actuals Jan 1; results Jan 3.
# No international politics; no Chinese domestic politics.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL.10　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAÏWAN ET HONG KONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月28日至2027年1月3日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(655, 262, "Lucerna", 196, "serif", True, INK, anchor="start", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.10　雙城倒數　三天連假　元旦曙光", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　法語講解　Texte en chinois traditionnel, notes en français", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　À LA UNE", 17, "sans", True, OLIVE)
hl = "一個午夜，兩座城市，三天連假"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "12月31日跨年夜　1月1日起三天連假　清晨追曙光", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("倒數之後，先散場，再看日出", 32)
f.byline("本報訊　資料來源：台北101、香港旅遊發展局、台北捷運，2026年")
f.para("12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。")
f.para("台北101今年主題「一起點亮未來」，1月1日零時施放，主秀約360秒、五大章節，A-Lin任音樂總顧問並配唱；市府前廣場跨年晚會12月31日晚上7點到隔天凌晨1點。香港維多利亞港午夜放15分鐘煙花，逾五萬枚、躉船聯同多艘浮船共23艘船隻、橫跨1.3公里海面，是歷來最大規模，兩岸有八大推薦觀賞位置。")
f.para("1月1日（週五）起，台灣和香港同日放假，一連三天到1月3日（週日）。台灣這天是開國紀念日，香港是一月一日公眾假期；12月31日跨年夜照常上班，請12月28日到31日四天假的人，從12月25日一路放到1月3日，共十天。連假怎麼過、散場怎麼走，詳見第2版。")
f.para("這一週的節奏被午夜切成兩半：跨年前上班、倒數、散場，跨年後放假、追曙光、迎新制。煙火實況與人潮數字，活動後補上 [TO-FILL 2027-01-01]。")
f.gloss("À minuit le jeudi 31 déc., Taipei 101 tire 360 secondes de feux d'artifice et le port de Hong Kong 15 minutes. Puis les deux villes prennent trois jours de congé, du 1er au 3 janv. Spectacle et foule réels : [TO-FILL 2027-01-01].")
f.title("新北提早跨年，元旦夜叱咤頒獎", 32)
f.para("全台最早的跨年煙火不在午夜：新北1314跨河煙火12月31日晚上8點27分施放13分14秒，諧音「一生一世」，親子家庭不用熬夜也能跨年。元旦夜換香港熱鬧：叱咤樂壇流行榜頒獎典禮1月1日晚上7點在亞洲國際博覽館舉行，「我最喜愛的歌曲」由現場觀眾即場投票。")
f.para("同一個連假，台灣職籃週末照常開打，五月天演唱會電影選在跨年夜上映，高三生則在倒數1月22日的學測。詳見第3版到第5版。")
f.gloss("Nouveau Taipei tire en premier, à 20 h 27, pendant 13 minutes 14 secondes. Le soir du 1er janv., Hong Kong remet les Ultimate Song Chart Awards, votés en direct par le public.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "本週日曆　La semaine", 25, "sans", True, OLIVE); yy += 56
for t in [
"週一 12/28 上班日，拼假者已在放假",
"週四 12/31 跨年夜，雙城倒數",
"週五 1/1 元旦連假開始，追曙光",
"週五 1/1 叱咤頒獎禮，晚上7點",
"週六 1/2 職籃週末賽事",
"週日 1/3 連假最後一天，銅鑼灣收官",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "熱搜榜　Recherches en vogue", 25, "sans", True, OLIVE); yy += 58
for t in [
"1. 101煙火360秒，哪裡看最清楚",
"2. 維港15分鐘，八大推薦觀賞位置",
"3. 拼假十天，請哪四天最划算",
"4. 北捷42小時不收班，散場這樣走",
"5. 元旦曙光幾點，阿里山還是海邊",
"6. 叱咤我最喜愛，即場投票投給誰",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週一詞　Mot de la semaine", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「倒數」 — 數著最後幾秒迎接新年。12月31日午夜，兩座城市一起倒數。", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　Quiz express", 25)
q.ex("A2", "單選", "B", "Taipei 101 : 360 secondes.",
"台北101煙火放幾秒？", opts=["A. 60秒", "B. 360秒", "C. 999秒"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "Le spectacle du port dure 15 minutes.",
"香港維港煙花放多久？", opts=["A. 5分鐘", "B. 10分鐘", "C. 15分鐘"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Congé du 1er au 3 janv.",
"元旦連假一共放幾天？", opts=["A. 三天", "B. 一天", "C. 十天"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "Nouveau Taipei tire à 20 h 27.",
"新北跨河煙火幾點施放？", opts=["A. 午夜零時", "B. 晚上8點27分", "C. 清晨6點"], size=22.5, gap=8)
q.head("標題填空　Mots des titres", 25)
q.ex("A2", "完成句子", "倒數", "Mot de la semaine : daoshu.",
"數著最後幾秒迎接新年，叫___。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "360", "Taipei 101 : 360 secondes.",
"台北101煙火放___秒。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "15", "Feux du port : 15 minutes.",
"香港維港煙花放___分鐘。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "三", "Trois jours de congé dès le 1er janv.",
"元旦連假一共放___天。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "十", "Le pont fait dix jours.",
"請四天假，可以連放___天。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "1314", "Nouveau Taipei : feux 1314.",
"新北跨河煙火叫___跨河煙火。", instr="Compléter", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vie", "Lucerna", "第2版　拼假十天　北捷散場　元旦曙光　Dix jours de congé, dispersion et aube")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("請四天假，可以連放十天", 32)
f.para("算法很簡單：12月28日（週一）到31日（週四）請假，就能從12月25日聖誕連假一路放到2027年1月3日。1月1日（週五）台灣是開國紀念日、香港是一月一日公眾假期，兩地同日放假，再接週末，剛好十天。")
f.para("不請假的人節奏完全不同：12月31日照常上班，下班直接去跨年場，午夜倒數，元旦再開始放假。同一座城市，兩種年末。")
f.gloss("Pose les 28-31 déc. et le congé s'étend à dix jours, du 25 déc. au 3 janv. Tu travailles le 31 ? Tu vas droit du bureau au compte à rebours.")
f.title("北捷四十二小時不收班，散場這樣走", 32)
f.para("倒數結束不是結束，散場才是工程。台北捷運12月31日早上6點到1月1日晚上12點，連續42小時不收班，小碧潭和新北投支線除外。1月1日零時到早上6點，由南京三民站或臺北小巨蛋站進站，當趟車資免費、不限站數。")
f.para("免費進站是分流設計：把人流從市政府站和國父紀念館站，引到松山新店線。信義計畫區12月31日晚上7點到1月1日凌晨3點分三階段交通管制，市府轉運站晚上7點起停止搭車，零時到凌晨1點半另有三條接駁專車。")
f.gloss("Le métro de Taipei reste ouvert 42 heures, du 31 déc. à 6 h au 1er janv. à minuit. Entre à Nanjing Sanmin ou Taipei Arena entre minuit et 6 h et le trajet est gratuit : c'est le plan de dispersion.")
f.title("元旦追曙光，第一道光幾點來", 32)
f.para("跨完年不睡覺，清晨再去等日出。臺北天文館資料：2027年元旦全國最早日出在花蓮馬西山一帶，早上6點28分；平地本島最早是屏東龍磐公園約6點33分，台北市約6點39分。民用曙光比日出早約24分鐘，天先亮，太陽後到。")
f.para("阿里山日出印象音樂會1月1日早上5點半到7點半在祝山觀日平台，免費但要買森林遊樂區門票、搭祝山線列車；祝山日出約7點05分，高山日出反而比平地晚。三仙台八拱橋整修封閉，只能在岸邊看。")
f.gloss("Premier lever de soleil : 6 h 28 dans les montagnes de Hualien, 6 h 33 au parc Longpan, 6 h 39 à Taipei. Le concert de l'aube à Alishan commence à 5 h 30 ; là-haut, le soleil se lève plus tard, vers 7 h 05.")
f.title("連假餐桌：倒數夜吃什麼", 32)
f.para("跨年夜的餐桌有兩種：一種在餐廳，市府廣場附近早早訂滿；一種在家，火鍋開著看倒數直播。香港人去維港兩岸等煙花，晚餐提早吃；台灣人下班趕場，晚餐常常邊走邊吃。")
f.para("元旦清晨追完曙光，再吃一頓熱早餐，連假才算正式開始。吃得多，也要走一走：河濱散步、海邊看光，都是新年第一天的儀式。")
f.gloss("Le dîner du compte à rebours, en deux versions : restaurants complets, ou fondue chinoise à la maison avec le direct. Après l'aube, un petit-déjeuner chaud ouvre le congé.")
f.title("連假還沒結束，春節車票要開賣", 32)
f.para("元旦連假最後一天，很多人已經在設鬧鐘：2027年春節連假2月4日到10日共七天，台鐵東部幹線1月4日開放訂票，高鐵和台鐵西部幹線1月5日零時開放預售。假期還沒結束，下一個倒數已經開始。")
f.gloss("Avant la fin du congé, les billets de la Fête du Printemps sortent les 4-5 janv. pour les vacances du 4 au 10 févr. Mets ton réveil.")
f.box("練習例子　Exemple", [
("請假4天，連假從3天變10天，多放7天。煙火360秒，等於6分鐘。", "serif", False, INK, 22, 1.4),
("À calculer : dix jours au lieu de trois ; 360 secondes font 6 minutes.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Tu as compris ?", 25)
f.ex("A2", "單選", "B", "Quatre jours posés font dix.",
"請幾天假可以連放十天？", opts=["A. 兩天", "B. 四天", "C. 七天"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Métro ouvert 42 heures d'affilée.",
"台北捷運跨年連續幾小時不收班？", opts=["A. 42小時", "B. 24小時", "C. 12小時"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Entrée gratuite : Nanjing Sanmin, Arena.",
"哪兩站進站當趟免費？", opts=["A. 市政府、國父紀念館", "B. 台北車站、西門", "C. 南京三民、臺北小巨蛋"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Aube la plus tôt à 6 h 28, Hualien.",
"元旦全國最早日出幾點？", opts=["A. 早上6點28分", "B. 早上7點05分", "C. 早上5點半"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Concert d'Alishan : 5 h 30-7 h 30.",
"阿里山日出音樂會幾點開始？", opts=["A. 早上6點39分", "B. 早上5點半", "C. 晚上7點"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Billets Fête du Printemps : 4-5 janv.",
"春節車票哪兩天開賣？", opts=["A. 12月31日、1月1日", "B. 1月2日、3日", "C. 1月4日、5日"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　À compléter", 25)
f.ex("A2", "完成句子", "拼假", "Le pont : pinjia.",
"請四天假連放十天，叫___。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "42", "Métro : 42 heures d'affilée.",
"北捷連續___小時不收班。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "散場", "Dispersion après le spectacle.",
"倒數結束，人潮離開叫___。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "曙光", "Première lumière : shuguang.",
"元旦清晨追的第一道光，叫___。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "6點39分", "Aube à Taipei vers 6 h 39.",
"台北市元旦日出約早上___。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "鬧鐘", "Mets un réveil pour les billets.",
"搶春節車票，先設___。", instr="Compléter", size=22.5, gap=8)
f.head("算一算　À calculer", 25)
f.ex("A2", "單選", "A", "10 moins 3 font 7.",
"連假從3天變10天，多放幾天？", opts=["A. 7天", "B. 4天", "C. 10天"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "360 secondes font 6 minutes.",
"360秒等於幾分鐘？", opts=["A. 3分鐘", "B. 6分鐘", "C. 36分鐘"], size=22.5, gap=8)
f.match_set("A2", "配對",
["拼假", "散場", "曙光", "分流"],
["請四天假，連放十天", "倒數後人潮離開信義區", "元旦清晨第一道光", "免費進站引開人流"],
["a", "b", "c", "d"],
["Pont : quatre jours posés, dix de congé.",
"Dispersion : la foule quitte Xinyi.",
"Aube : première lumière du 1er janv.",
"Déviation : l'entrée gratuite déplace la foule."],
instr="Associer")
f.end_report()

rx = COLX[3]
image(p, "sunrise.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "海邊日出（資料照片，非台灣實拍）。元旦清晨，很多人去等第一道光。",
"Photo : Belinda — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　Les faits", 24, "sans", True, OLIVE); yy += 56
for t in [
"拼假：請12月28到31日，連放十天",
"北捷：連續42小時不收班",
"免費進站：南京三民、臺北小巨蛋",
"日出：最早6點28分，台北6點39分",
"春節車票：1月4日、5日開賣",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "你呢？　Et toi ?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "跨年夜你會去現場倒數，還是在家看直播？元旦清晨，你起得來看日出嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Compte à rebours dans la foule ou à la maison ? Debout pour l'aube ?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 480, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "元旦天氣　[TO-FILL 2027-01-01]", 23, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "跨年夜與元旦清晨天氣如何、看不看得到日出，要等當日預報與實況。阿里山音樂會現場人數，活動後補上。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Météo du Nouvel An et visibilité de l'aube : [TO-FILL 2027-01-01].", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
