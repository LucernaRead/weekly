# -*- coding: utf-8 -*-
# W01 zh-tw core, VOL.11, issue week Mon 2027-01-04 to Sun 2027-01-10.
# Written natively for the Taiwan / Hong Kong ecosystem; never converted
# from zh-cn. Explanation layer in English (this core's reader language).
# W53 promises: Spring Festival tickets Jan 4-5 (P1/P2/P6), GSAT exam
# information Jan 5 (P5; room viewing is Jan 21), WinterFest ends (P3/P5),
# reader letters + best P8 (P7 disclosure, rolls VOL.12).
# TO-FILL: ticket sell-outs Jan 5; W53 actuals Jan 1/3 follow-up boxes.
# No international politics; no Chinese domestic politics.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL.11　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAIWAN ET HONG KONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2027年1月4日至1月10日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(655, 262, "Lucerna", 196, "serif", True, INK, anchor="start", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.11　午夜搶票　學測查試場　冬日收官", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　Texte en chinois traditionnel, notes en français", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　À LA UNE", 17, "sans", True, OLIVE)
hl = "午夜搶票，春節先到行事曆"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "1月4日台鐵東部先開賣　1月5日西部與高鐵跟上", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("春節還沒到，車票先開賣", 32)
f.byline("本報訊　資料來源：台鐵、高鐵公布訂票期程，2026年12月")
f.para("1月4日零時，台鐵東部幹線春節車票先開賣。春節連假還要等一個月，返鄉的人這週先在午夜搶票：東部和跨線列車1月4日（週一）零時開放，可訂2月1日到11日；西部幹線1月5日（週二）零時開放，可訂2月2日到11日。")
f.para("高鐵同一天跟上：1月5日零時開放預售，春節疏運期間2月2日到11日共十天，去程回程一次訂。西部幹線和高鐵同日開賣，兩邊都要搶的人，要先排好順序。台鐵訂到的票，次日24時前要付款；高鐵1月5日訂票，1月7日前付款。")
f.para("2027年春節連假2月4日（週四）小年夜放到2月10日（週三），共七天；除夕2月5日，初一2月6日、初二2月7日落在週末，2月9日、10日補假。假期在二月，行事曆在一月就先忙起來。搶票攻略詳見第2版，疏運數字詳見第6版。")
f.para("加開班次與東線實名制列車，截稿時尚未公布，公布後補上 [TO-FILL 2027-01-03]；熱門班次售罄情況，開賣後補上 [TO-FILL 2027-01-05]。")
f.gloss("À minuit le 4 janv., les billets TRA de la ligne de l'Est pour la Fête du Printemps ouvrent d'abord ; ligne de l'Ouest et TGV suivent le 5 janv., pour les congés du 4 au 10 févr. Trains supplémentaires : [TO-FILL 2027-01-03] ; ruptures : [TO-FILL 2027-01-05].")
f.title("1月5日三件事：搶票、查試場、收官", 32)
f.para("1月5日（週二）是這一週最忙的一天：零時搶西部幹線和高鐵車票，早上9點學測開放查應考資訊與試場分配，晚上香港冬日小鎮中環和尖沙咀最後一夜，節氣小寒也在這天。搶票的人、考生、打卡的人，同一天各忙各的。")
f.para("週末換舞台和球場：1月9日、10日YOASOBI在台北大巨蛋開唱，香港網球公開賽1月10日決賽，台灣職籃週末照常開打。詳見第3版到第5版。")
f.gloss("Le 5 janv. cumule trois rendez-vous : billets à minuit, consultation des informations GSAT à 9 h, et dernière nuit de WinterFest à Central et Tsim Sha Tsui.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "本週日曆　Cette semaine", 25, "sans", True, OLIVE); yy += 56
for t in [
"週一 1/4 零時台鐵東部幹線開賣",
"週二 1/5 零時西部幹線、高鐵開賣",
"週二 1/5 早上9點學測查應考資訊",
"週二 1/5 小寒，冬日小鎮收官",
"週六 1/9 YOASOBI大巨蛋，職籃開打",
"週日 1/10 網球決賽，演唱會第二場",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "本週熱話　Sujets de la semaine", 25, "sans", True, OLIVE); yy += 58
for t in [
"1. 春節車票東部先搶，還是西部先搶",
"2. 1月5日零時，鬧鐘設幾點起床",
"3. 學測查到試場，先看哪幾件事",
"4. 冬日小鎮最後一夜，中環還是尖沙咀",
"5. YOASOBI實名票，證件帶哪一張",
"6. 網球決賽週日，維園看球這樣走",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週一詞　Mot de la semaine", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「搶票」 — 開賣一到就下手訂票。1月4日零時，全台一起搶春節車票。", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　Quiz rapide", 25)
q.ex("A2", "單選", "B", "Ligne de l'Est : ouverture le 4 janv.",
"台鐵東部幹線哪天開賣？", opts=["A. 1月1日", "B. 1月4日", "C. 2月4日"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "Ligne de l'Ouest et TGV : 5 janv.",
"西部幹線和高鐵哪天開賣？", opts=["A. 1月4日", "B. 1月10日", "C. 1月5日"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Congés de la Fête du Printemps : 7 jours.",
"春節連假一共放幾天？", opts=["A. 七天", "B. 三天", "C. 十天"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "Consultation GSAT dès 9 h le 5 janv.",
"學測查應考資訊幾點開放？", opts=["A. 零時", "B. 早上9點", "C. 晚上7點"], size=22.5, gap=8)
q.head("標題填空　Mots des titres", 25)
q.ex("A2", "完成句子", "搶票", "Mot de la semaine : qiangpiao.",
"開賣一到就下手訂票，叫___。", instr="Complète", size=22.5, gap=8)
q.ex("A2", "完成句子", "4", "Ligne de l'Est : 4 janv.",
"台鐵東部幹線1月___日開賣。", instr="Complète", size=22.5, gap=8)
q.ex("A2", "完成句子", "5", "Ligne de l'Ouest et TGV : 5 janv.",
"西部幹線和高鐵1月___日開賣。", instr="Complète", size=22.5, gap=8)
q.ex("A2", "完成句子", "七", "Sept jours, du 4 au 10 févr.",
"春節連假一共放___天。", instr="Complète", size=22.5, gap=8)
q.ex("A2", "完成句子", "十", "Période de transport TGV : dix jours.",
"高鐵春節疏運期間共___天。", instr="Complète", size=22.5, gap=8)
q.ex("A2", "完成句子", "零時", "Ventes ouvertes à minuit.",
"春節車票在午夜___開賣。", instr="Complète", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vie quotidienne", "Lucerna", "第2版　午夜搶票　小寒保暖　尾牙訂餐　Billets, Petit Froid et banquets")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("東部先搶一天，西部同日開賣", 32)
f.para("順序先看懂：1月4日（週一）零時台鐵東部幹線和跨線列車先開賣，可訂2月1日到11日；1月5日（週二）零時台鐵西部幹線開賣，可訂2月2日到11日，高鐵同日開放預售。回花蓮、台東的人，提早一天開搶。")
f.para("兩邊都要搶的人，先排順序再設鬧鐘：先訂最難買的那一段，付款期限記進行事曆。台鐵1月4日訂票，1月5日24時前付款；高鐵1月5日訂票，1月7日前付款。訂到不付，票會被取消。")
f.gloss("Ligne de l'Est d'abord le 4 janv., ligne de l'Ouest et TGV ensemble le 5 janv. Réservez le tronçon le plus demandé d'abord, et payez à temps : TRA le lendemain, TGV avant le 7 janv.")
f.title("小寒到，保暖先看三件事", 32)
f.para("1月5日是節氣小寒，晚上10點10分交節氣，是一年最冷時段的開始；下一個節氣大寒在1月20日。台灣和香港冬天不下雪，但濕冷一樣刺骨，圍巾、手套、熱飲先準備好。")
f.para("保暖看三件事：出門看天氣預報，室內開暖氣注意通風，長輩和幼兒多加一層。吃一碗熱湯、早點睡，比硬撐更管用。小寒之後，年味也一天天近了。")
f.gloss("Le Petit Froid tombe le 5 janv. et ouvre la période la plus froide ; le Grand Froid suit le 20 janv. Le froid humide mord dans les deux villes : écharpe, gants, boissons chaudes.")
f.title("尾牙季開跑，餐廳先訂起來", 32)
f.para("農曆十二月十六是尾牙，今年落在1月23日（週六）；公司行號的尾牙宴多半排在一月，熱門餐廳這週已經在接訂位。尾牙是商家答謝土地公、慰勞員工的一餐，抽獎和年終獎金是員工最期待的兩件事。")
f.para("尾牙桌上常見刈包和潤餅：刈包像鼓鼓的錢包，潤餅像一捲鈔票，都是討吉利。訂餐先問人數、預算和素食需求，抽獎獎品先列清單，年終獎金另外發，不要混在一起。")
f.gloss("Weiya, jour du banquet de fin d'année, tombe le 23 janv. ; les entreprises réservent tout janvier. Gua bao comme une bourse pleine et rouleaux de printemps comme des billets portent chance.")
f.title("年貨提前看，迪化街先暖身", 32)
f.para("春節在2月，年貨一月就先看：台北世貿年貨大展1月15日到18日在世貿一館，迪化街年貨大街1月23日到2月4日。南北貨、糖果、肉乾、春聯先列清單，平日下午去，比週末好走。")
f.para("香港人辦年貨去海味街和花市，台灣人去迪化街和市場。先比價、再下手，禮盒寄送日期先問清楚，免得除夕前還在等包裹。")
f.gloss("Les achats du Nouvel An commencent tôt : foire du World Trade du 15 au 18 janv., marché de la rue Dihua du 23 janv. au 4 févr. Liste d'abord, comparez les prix, allez-y un après-midi de semaine.")
f.title("寒假還沒到，學期先收尾", 32)
f.para("中小學第一學期1月20日（週三）休業式，寒假1月21日到2月10日共21天，2月11日開學。寒假最後一週就是春節連假，作業和返鄉行程要一起排，不要全擠在除夕前。")
f.gloss("L'école ferme le 20 janv. ; les vacances d'hiver courent du 21 janv. au 10 févr., Fête du Printemps en dernière semaine. Prévoyez devoirs et voyage ensemble.")
f.box("練習例子　Exemple", [
("春節連假7天，高鐵疏運10天，多3天。東部可訂11天，比西部多1天。", "serif", False, INK, 22, 1.4),
("Calculez : 7 jours de congés, 10 de transport ; l'Est réserve 11 jours.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Vous avez compris ?", 25)
f.ex("A2", "單選", "B", "La ligne de l'Est ouvre un jour plus tôt.",
"哪一條幹線先開賣？", opts=["A. 西部幹線", "B. 東部幹線", "C. 高鐵"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Petit Froid le 5 janv.",
"小寒是哪一天？", opts=["A. 1月5日", "B. 1月20日", "C. 2月4日"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Weiya le 23 janv.",
"今年尾牙是哪一天？", opts=["A. 1月5日", "B. 1月10日", "C. 1月23日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Marché Dihua du 23 janv. au 4 févr.",
"迪化街年貨大街何時開始？", opts=["A. 1月23日", "B. 1月4日", "C. 2月11日"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Vacances d'hiver dès le 21 janv.",
"中小學寒假哪天開始？", opts=["A. 1月10日", "B. 1月21日", "C. 2月4日"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Payez TRA avant minuit le lendemain.",
"台鐵訂票後何時前付款？", opts=["A. 一週內", "B. 上車前", "C. 次日24時前"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Complète", 25)
f.ex("A2", "完成句子", "返鄉", "Rentrer chez soi pour la fête.",
"春節回老家過年，叫___。", instr="Complète", size=22.5, gap=8)
f.ex("A2", "完成句子", "小寒", "Petit Froid : xiaohan.",
"1月5日的節氣叫___。", instr="Complète", size=22.5, gap=8)
f.ex("A2", "完成句子", "尾牙", "Banquet de fin d'année : weiya.",
"農曆十二月十六叫___。", instr="Complète", size=22.5, gap=8)
f.ex("A2", "完成句子", "刈包", "Gua bao comme une bourse pleine.",
"尾牙桌上像錢包的食物是___。", instr="Complète", size=22.5, gap=8)
f.ex("A2", "完成句子", "21", "Vacances d'hiver : 21 jours.",
"寒假一共___天。", instr="Complète", size=22.5, gap=8)
f.ex("A2", "完成句子", "鬧鐘", "Réglez un réveil pour les ventes de minuit.",
"午夜搶票，先設___。", instr="Complète", size=22.5, gap=8)
f.head("算一算　À vos calculs", 25)
f.ex("A2", "單選", "A", "10 moins 7 font 3.",
"疏運10天比連假7天多幾天？", opts=["A. 3天", "B. 7天", "C. 10天"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Du 1er au 11 févr. : 11 jours.",
"2月1日到11日一共幾天？", opts=["A. 10天", "B. 11天", "C. 21天"], size=22.5, gap=8)
f.match_set("A2", "配對",
["搶票", "小寒", "尾牙", "年貨"],
["開賣一到就下手訂票", "1月5日的節氣", "農曆十二月十六的宴席", "過年前買的南北貨和糖果"],
["a", "b", "c", "d"],
["Ruée sur les billets à minuit.",
"Petit Froid le 5 janv.",
"Banquet weiya le 23 janv.",
"Produits du Nouvel An avant la fête."],
instr="Associe")
f.end_report()

rx = COLX[3]
image(p, "train.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "拖著行李箱趕車（資料照片，非台灣車站）。春節返鄉，先搶到票再說。",
"Photo : Israel Sundseth — CC0 (Unsplash via Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　Faits de la semaine", 24, "sans", True, OLIVE); yy += 56
for t in [
"東部幹線：1月4日零時開賣",
"西部幹線、高鐵：1月5日零時",
"春節連假：2月4日到10日共七天",
"小寒：1月5日，大寒1月20日",
"尾牙：1月23日，餐廳先訂",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "你呢？　Et vous ?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "春節你回老家還是留在城市？搶票那天，你會熬夜等零時嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Chez soi pour la fête, ou rester en ville ?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 480, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "上期補報　[TO-FILL 2027-01-01]", 23, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "上期留下的實況：台北101與維港煙火人潮、元旦日出看不看得到、阿里山音樂會人數，活動後補上。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Foules des feux d'artifice et lever du soleil : [TO-FILL 2027-01-01].", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
