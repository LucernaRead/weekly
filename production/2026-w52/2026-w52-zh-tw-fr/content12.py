# -*- coding: utf-8 -*-
# W52 zh-tw core, VOL.9, issue week Mon 2026-12-21 to Sun 2026-12-27.
# Written natively for the Taiwan / Hong Kong ecosystem; never converted
# from zh-cn. Explanation layer in English (this core's reader language).
# W51 promises: winter solstice Dec 22 (P1/P3), Christmas Eve full moon
# Dec 24 (P2), HBL follow-up (P4), WTT Hong Kong finals results (P4),
# readers' letters + best P8 writing (P7 disclosure, rolls to VOL.10).
# TO-FILL: P2 weather Dec 21-27; P4 marathon/HBL results; P1/P3
# Christmasland final attendance; P5 twin-dome first-night setlists.
# No international politics; no Chinese domestic politics.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL.9　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAÏWAN ET HONG KONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月21日至12月27日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.9　冬至湯圓　聖誕連假　雙蛋演唱會", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　法語講解　Texte en chinois traditionnel, notes en français", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　À LA UNE", 17, "sans", True, OLIVE)
hl = "湯圓還沒吃完，聖誕連假就來了"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "12月22日冬至　12月25日起三天連假　12月27日耶誕城收官", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("節日排太密，行程排不完", 32)
f.byline("本報訊　資料來源：行政院人事行政總處、香港勞工處，2026年")
f.para("12月22日星期二吃湯圓，12月25日星期五開始放三天假。冬至、平安夜、聖誕連假，一個接一個，這一週的台灣和香港，節日比上班日還多。")
f.para("12月22日（週二）清晨4點50分交冬至。台灣人吃紅白小湯圓，叫冬節圓，俗話說「吃了冬節圓，加添一歲」；香港人做冬，全家吃團年飯。冬至落在平日，白天上班上課，晚上才圍桌吃飯。")
f.para("12月25日（週五）起，台灣和香港同日放假，一連三天到27日（週日）。台灣這天是行憲紀念日，去年起列為國定假日，今年第一次碰上星期五，自然連成三天；香港是聖誕節和聖誕節後第一個周日兩個公眾假期。連假怎麼過、車票怎麼訂，詳見第2版和第6版。")
f.para("這一週也是訂票和寄禮物的倒數週：交換禮物最晚週三寄出，連假車票早在11月就開賣。節日排太密，行程要先排好，湯圓才吃得安心。")
f.gloss("Tangyuan le mardi 22 déc., puis trois jours de congé dès le vendredi 25 déc. Taïwan mange des dongjieyuan au solstice ; à Hong Kong, dîner familial de retrouvailles. Les deux sont en congé du 25 au 27 déc.")
f.title("連假最後一天，耶誕城收官、雙蛋開唱", 32)
f.para("耶誕城最後一天是12月27日：2026新北歡樂耶誕城11月13日點燈，板橋四大燈區亮到27日（週日）晚上11點，一共45天，到12月4日已經有480萬人次到訪。跨年夜不開放，想看燈的人要趕在連假最後一天。")
f.para("同一個週末，台北兩顆蛋都滿了：米津玄師12月26日、27日在臺北大巨蛋開唱，Mr.Children同兩天在臺北小巨蛋。連假最後兩天，板橋看燈、台北聽歌，行程排得滿滿的。詳見第3版和第5版。")
f.gloss("Le Christmasland de Nouveau Taipei ferme le dimanche 27 déc. après 45 jours et 4,8 millions de visites au 4 déc. Le même week-end, Kenshi Yonezu au Taipei Dome, Mr.Children à la Taipei Arena.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "本週日曆　Cette semaine", 25, "sans", True, OLIVE); yy += 56
for t in [
"週一 12/21 大學期末考週開始",
"週二 12/22 冬至04:50，吃湯圓、做冬",
"週四 12/24 平安夜，八年來最大滿月",
"週五 12/25 台港同日放假，連假開始",
"週六 12/26 雙蛋演唱會首場",
"週日 12/27 耶誕城收官、雙蛋第二場",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "熱搜榜　Recherches populaires", 25, "sans", True, OLIVE); yy += 58
for t in [
"1. 冬至湯圓，甜的還是鹹的",
"2. 交換禮物，預算多少才不失禮",
"3. 耶誕城最後一天，人會不會太多",
"4. 雙蛋演唱會，票都賣完了",
"5. 拼假十天，請哪四天最划算",
"6. 平安夜滿月，哪裡看最清楚",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週一詞　Mot de la semaine", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「連假」 — 連著放好幾天假。12月25日到27日，台港都有三天連假。", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　Quiz éclair", 25)
q.ex("A2", "單選", "B", "Solstice d'hiver : mardi 22 déc.",
"冬至是哪一天？", opts=["A. 12月21日星期一", "B. 12月22日星期二", "C. 12月25日星期五"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "Le congé court du 25 au 27 déc.",
"聖誕連假一共放幾天？", opts=["A. 一天", "B. 兩天", "C. 三天"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Christmasland ferme le 27 déc.",
"新北耶誕城最後一天是哪天？", opts=["A. 12月27日", "B. 12月25日", "C. 12月31日"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "Yonezu joue au Taipei Dome.",
"米津玄師在哪裡開唱？", opts=["A. 臺北小巨蛋", "B. 臺北大巨蛋", "C. 板橋市民廣場"], size=22.5, gap=8)
q.head("標題填空　Mots des titres", 25)
q.ex("A2", "完成句子", "湯圓", "Taïwan mange des tangyuan au solstice.",
"冬至這天，台灣人吃___。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "團年飯", "Hong Kong : dîner de retrouvailles.",
"香港做冬，全家吃___。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "25", "Le congé commence le 25 déc.",
"聖誕連假12月___日開始。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "45", "Christmasland dure 45 jours.",
"新北耶誕城一共亮燈___天。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "480萬", "4,8 millions de visites au 4 déc.",
"耶誕城到12月4日已有___人次到訪。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "連假", "Mot de la semaine : lianjia.",
"連著放好幾天假，叫___。", instr="Compléter", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vie", "Lucerna", "第2版　交換禮物　拼假十天　平安夜滿月　Cadeaux, dix jours libres et pleine lune")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("交換禮物寄件倒數，週三是最後機會", 32)
f.para("交換禮物是聖誕週的固定節目：同事、同學、朋友抽籤決定送給誰，預算常見200、300、500、1,000元，聚會多排在12月24日平安夜或25日。不知道抽到誰，超商福袋和商品卡是最安全的選擇。")
f.para("要寄禮物的人注意時間：黑貓宅急便本島最晚12月23日（週三）下午5點前交件，7-ELEVEN交貨便最晚12月22日（週二）下午5點前交寄，才能在12月24日收到。連假三天物流可能順延，太晚寄，禮物就變成跨年禮物了。")
f.gloss("Échanges de cadeaux : budgets souvent plafonnés à 200, 300, 500 ou 1 000 NT$. Pour une arrivée au plus tard le 24 déc., envoyer au plus tard le 23 déc. à 17 h par T-Cat, ou le 22 déc. par 7-ELEVEN.")
f.title("請四天假，可以連放十天", 32)
f.para("算法很簡單：12月28日（週一）到31日（週四）請假，就能從12月25日聖誕連假一路放到2027年1月3日。1月1日（週五）台灣是開國紀念日、香港是一月一日公眾假期，兩地同日放假，再接週末，剛好十天。")
f.para("拼假的人多，車票就難訂。高鐵和台鐵的疏運班次、訂票時間，第6版一次講清楚。先想好要不要拼假，再決定票怎麼買。")
f.gloss("Poser les 28-31 déc. et le congé de Noël s'étend à dix jours, du 25 déc. au 3 janv., car le 1er janv. est un jour férié officiel à Taïwan comme à Hong Kong.")
f.title("平安夜抬頭，八年來最大滿月", 32)
f.para("平安夜有八年來最大滿月：12月24日（週四）上午9點28分月球達到「望」，距離地球約35萬6,738公里，是2018年以來最大的滿月，比今年5月最小的滿月大得多。平安夜晚上月亮升起，看起來又圓又亮。")
f.para("冷空氣也來湊熱鬧。氣象署說這個冬天平均偏暖，但12月20日前後有一波冷空氣，北部晚間低溫可能下探14度。冬至前後吃麻油雞、薑母鴨進補，再穿暖一點出門看月亮。")
f.gloss("Pleine lune de la veille de Noël, 24 déc. à 9 h 28, la plus grande depuis 2018, à environ 356 738 km. Un coup de froid peut porter les minimales du nord près de 14 degrés.")
f.title("連假餐桌：湯圓之後吃大餐", 32)
f.para("這一週的餐桌最忙：週二冬至吃湯圓，週四平安夜聚餐，週五到週日連假再吃聖誕大餐。香港超市把做冬團年飯和聖誕大餐放在同一個檔期，台灣餐廳的聖誕套餐也早早訂滿。")
f.para("吃得多，也要動一動。連假去板橋看燈、去河濱公園散步，或是跟著馬拉松跑者早起，都是把節日吃進去、再走出來的好方法。")
f.gloss("Une semaine, trois grandes tables : tangyuan du solstice, dîner de la veille de Noël, puis festin des fêtes. Marche sous les lumières pour digérer.")
f.title("跨年倒數，先訂餐廳和飯店", 32)
f.para("連假還沒開始，跨年已經在排隊：12月31日（週四）台北101煙火主題「一起點亮未來」，主秀約360秒，市府跨年晚會晚上7點到隔天凌晨1點；香港維多利亞港也有跨年倒數煙花。這一週正是訂餐廳、訂飯店、查交通管制的規劃期。")
f.gloss("Le Nouvel An se prépare cette semaine : feux d'artifice de Taipei 101 le 31 déc. et compte à rebours du port à Hong Kong.")
f.box("練習例子　Exemple guidé", [
("禮物預算500元，兩份一共1,000元。請假4天，連假從3天變10天，多放7天。", "serif", False, INK, 22, 1.4),
("Calcule : deux cadeaux à 500 NT$ ; dix jours libres au lieu de trois.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Tu as compris ?", 25)
f.ex("A2", "單選", "A", "Délai T-Cat : 23 déc., 17 h.",
"黑貓宅急便最晚哪天交件？", opts=["A. 12月23日下午5點前", "B. 12月24日晚上", "C. 12月27日"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Quatre jours posés font dix.",
"請幾天假可以連放十天？", opts=["A. 兩天", "B. 四天", "C. 七天"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Pleine lune : 24 déc., 9 h 28.",
"平安夜滿月幾點達到「望」？", opts=["A. 晚上9點28分", "B. 清晨4點50分", "C. 上午9點28分"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Plus grande pleine lune depuis 2018.",
"這次滿月是幾年來最大？", opts=["A. 八年來最大", "B. 三年來最大", "C. 十年來最大"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Budgets cadeaux : 200 à 1 000.",
"交換禮物常見預算最高多少？", opts=["A. 100元", "B. 1,000元", "C. 5,000元"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Le 1er janv. est un jour férié officiel des deux côtés.",
"1月1日台港有什麼共同點？", opts=["A. 都要上班", "B. 都吃湯圓", "C. 都放假"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Compléter", 25)
f.ex("A2", "完成句子", "抽籤", "Échange de cadeaux : tirage au sort.",
"交換禮物先___，決定送給誰。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "23", "Délai T-Cat le 23 déc.",
"黑貓宅急便最晚12月___日交件。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "十", "Dix jours libres d'affilée.",
"請四天假，可以連放___天。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "滿月", "Pleine lune la veille de Noël.",
"平安夜有八年來最大___。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "14", "Minimales du nord près de 14 degrés.",
"北部晚間低溫可能下探___度。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "麻油雞", "Poulet à l'huile de sésame pour se réchauffer.",
"冬至前後吃___、薑母鴨進補。", instr="Compléter", size=22.5, gap=8)
f.head("算一算　Calcule", 25)
f.ex("A2", "單選", "B", "500 plus 500 égale 1 000.",
"禮物預算500元，兩份一共幾元？", opts=["A. 500元", "B. 1,000元", "C. 1,500元"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "10 moins 3 égale 7.",
"連假從3天變10天，多放幾天？", opts=["A. 7天", "B. 4天", "C. 10天"], size=22.5, gap=8)
f.match_set("A2", "配對",
["交換禮物", "拼假", "滿月", "進補"],
["抽籤決定送給誰，預算200到1,000元", "請12月28到31日四天，連放十天", "12月24日，八年來最大", "冬至吃麻油雞、薑母鴨"],
["a", "b", "c", "d"],
["Échange de cadeaux : tirage au sort, 200-1 000 NT$.",
"Congé-pont : 28-31 déc., dix jours libres.",
"Pleine lune : 24 déc., plus grande en 8 ans.",
"Plats réchauffants : poulet au sésame, canard au gingembre."],
instr="Associer")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，早晚溫差大，出門記得帶外套（資料照片）。",
"Photo : CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　Faits de la semaine", 24, "sans", True, OLIVE); yy += 56
for t in [
"寄件：黑貓12月23日17:00前交件",
"拼假：請12月28到31日，連放十天",
"滿月：12月24日09:28，八年來最大",
"距離：月球約35萬6,738公里",
"冷空氣：北部低溫可能下探14度",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "你呢？　À toi", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "交換禮物你最怕抽到什麼？十天連假，你會出國還是回家？寫信告訴我們，來信請見第7版讀者園地。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Quel cadeau redoutes-tu de tirer ? Dix jours libres : voyage ou maison ?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 480, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週天氣　先暖後冷", 23, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "氣象署預報臺北市：21日13–16度、22日16–21度、23日17–24度、24日19–24度、25日14–20度、26日13–14度、27日13–16度；25日起轉冷，北部有短暫雨。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Prévisions Taipei 21-27 déc. : 13-16, 16-21, 17-24, 19-24, 14-20, 13-14, 13-16 °C ; plus froid dès le 25, pluie brève au nord.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
