# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7, issue week Mon 2026-12-07 to Sun 2026-12-13.
# All target text written natively for the Taiwan / Hong Kong ecosystem.
# W49 promises honoured: Dec 5 concert-night live reports (P5, filled 2026-12-06),
# German market Taipei opening (P1/P2), Christmasland star concert (P1 lead),
# readers' letters + best P8 writing (P7 disclosure, rolls to VOL.8).
# TO-FILL slots, filled 2026-12-06 (build 11) + refined 2026-12-07 (build 12):
# Dec 7-13 weather (Dec 13 daytime + Taipei lows from CWA Dec 6 23:00 forecast)
# (P2, CWA forecast; Dec 13 daytime still to refine), TPBL Dec 2/4/5 results
# (P4; Dec 6 games + squash finals pending, evening follow-up), Dec 5
# concert-night live reports + AAA Day 1 winners (P5; Ashin Dec 6 + AAA Day 2
# pending, evening follow-up).
# No international politics; no Chinese domestic politics.
# Explanation layer in Traditional Chinese (this core's reader language).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-it/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.7　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　Taiwan e Hong Kong", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月7日至12月13日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　義大利語講解", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　Notizia principale", 17, "sans", True, OLIVE)
hl = "耶誕城演唱會週末登場"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "12月12、13日新北市民廣場　19組歌手　首次虛實共演", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("耶誕城演唱會，兩晚都不一樣", 32)
f.byline("本報訊　資料來源：新北市觀光旅遊局新聞稿，11月25日")
f.para("2026新北歡樂耶誕城「萌幻巨星耶誕演唱會」12月12日（週六）、13日（週日）晚上6點到10點，在新北市民廣場舉行，兩天一共19組歌手。12日由GENBLUE幻藍小熊開場，盧廣仲壓軸；13日由小男孩樂團開場，玖壹壹壓軸。盧廣仲和玖壹壹壓軸登場，兩晚的曲風都不一樣。")
f.para("12日還有耶誕城第一次「虛實共演」：虛擬歌手和真人歌手同台演出。新北歡樂耶誕城從11月13日展到12月27日，一共45天，今年的主題是「萌幻旅行」，和卡娜赫拉的小動物聯名。演唱會免費入場，現場人多，要早一點去。")
f.para("除了耶誕城，台北大巨蛋同一晚也有大秀：Stray Kids 12月12日晚上6點開唱，台灣只有這一場，門票還在賣。德國聖誕市集台北場開幕：12月11日到13日在圓山花博公園。詳見第5、6版。")
f.gloss("Il concerto delle star della Christmasland di New Taipei si tiene le sere del 12 e 13 dicembre: 19 artisti si alternano sul palco, con 盧廣仲 e i 玖壹壹 come gran finale. Il 12 c'è anche la prima esibizione mista virtuale-reale: cantanti virtuali e veri insieme. La Christmasland dura fino al 27 dicembre, 45 giorni in tutto, tema 「萌幻旅行」.")
f.title("Stray Kids大巨蛋開唱，門票還在賣", 32)
f.para("Stray Kids世界巡演〈RUN IT TAIPEI〉12月12日（週六）晚上6點在台北大巨蛋開唱，台灣只有這一場，票價2,880元到6,880元，VIP套票7,880元，門票還在賣。台北市政府把12月12日下午2點到晚上10點列為重大活動，散場時捷運國父紀念館站人會很多，要提早出門。")
f.para("德國聖誕市集台北場12月11日（週五）到13日（週日）在圓山花博公園長廊廣場，上午11點到晚上9點，星期日到晚上8點，一共84攤，是三場裡最多的。德國瓷器品牌MEISSEN和木製裝飾品牌Wendt & Kühn第一次來台灣參展，現場有德國師傅示範瓷偶彩繪。")
f.gloss("Gli Stray Kids suonano il 12 dicembre al Taipei Dome: è l'unico concerto a Taiwan, i biglietti sono ancora in vendita. Il mercatino tedesco di Natale a Taipei è dall'11 al 13 dicembre al Yuanshan Expo Park: 84 bancarelle in tutto, la domenica fino alle 20:00. La porcellana tedesca MEISSEN espone per la prima volta a Taiwan.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "耶誕演唱會小表　Concerto", 25, "sans", True, OLIVE); yy += 56
for t in [
"12月12日（六）18:00–22:00",
"開場：GENBLUE幻藍小熊",
"壓軸：盧廣仲，首次虛實共演",
"12月13日（日）18:00–22:00",
"開場：小男孩樂團，壓軸：玖壹壹",
"地點：新北市民廣場，免費入場",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "本週大事　Fatti della settimana", 25, "sans", True, OLIVE); yy += 58
for t in [
"週一 12/7 大雪，零股9點開盤",
"週二 12/8 阿凡達典藏版發行",
"週五 12/11 德國市集台北場開幕",
"週六 12/12 TPBL本週四場開打",
"週六 12/12 耶誕演唱會、Stray Kids",
"週日 12/13 菊展閉幕，演唱會第二晚",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週一詞　La parola", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「壓軸」 — l'ultimo cantante a salire sul palco. 盧廣仲 è il gran finale del 12, i 玖壹壹 del 13.", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　Quiz veloce", 25)
q.ex("A2", "單選", "B", "Il 12 dicembre aprono le GENBLUE 幻藍小熊.",
"耶誕城演唱會12月12日誰開場？", opts=["A. 盧廣仲", "B. GENBLUE幻藍小熊", "C. 玖壹壹"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "Il 13 dicembre il gran finale è dei 玖壹壹.",
"耶誕城演唱會12月13日誰壓軸？", opts=["A. 盧廣仲", "B. 小男孩樂團", "C. 玖壹壹"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "Gli Stray Kids suonano al Taipei Dome.",
"Stray Kids台北演唱會在哪裡？", opts=["A. 台北小巨蛋", "B. 台北大巨蛋", "C. 台北流行音樂中心"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Il mercatino tedesco a Taipei ha 84 bancarelle in tutto.",
"德國聖誕市集台北場有幾攤？", opts=["A. 84攤", "B. 45攤", "C. 19攤"], size=22.5, gap=8)
q.head("標題填空　Parole dei titoli", 25)
q.ex("A2", "完成句子", "19", "Al concerto di Natale si esibiscono 19 artisti in due giorni.",
"耶誕演唱會一共有___組歌手。", instr="Completare", size=22.5, gap=8)
q.ex("A2", "完成句子", "幻藍小熊", "Il 12 dicembre aprono le GENBLUE 幻藍小熊.",
"12月12日由GENBLUE___開場。", instr="Completare", size=22.5, gap=8)
q.ex("A2", "完成句子", "壓軸", "盧廣仲 è il gran finale del 12 dicembre.",
"盧廣仲是12月12日的___。", instr="Completare", size=22.5, gap=8)
q.ex("A2", "完成句子", "賣完", "I biglietti degli AAA per due giorni sono già tutti esauriti.",
"AAA兩天的門票已經___。", instr="Completare", size=22.5, gap=8)
q.ex("A2", "完成句子", "圓山花博", "Il mercatino tedesco a Taipei è allo Yuanshan Expo Park.",
"德國市集台北場在___公園。", instr="Completare", size=22.5, gap=8)
q.ex("A2", "完成句子", "45", "La Christmasland va dal 13 novembre al 27 dicembre: 45 giorni.",
"耶誕城展到12月27日，一共___天。", instr="Completare", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vita", "Lucerna", "第2版　大雪報到　暖冬怎麼穿　新制上路　Neve, inverno mite, nuove regole")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("大雪報到，冬天可能是暖冬", 32)
f.para("大雪在12月7日報到。大雪是二十四節氣第21個，今年12月7日（週一）上午10點52分左右交節氣，農曆十月廿九。中央氣象署說，今年冬天可能是暖冬：超強聖嬰現象影響台灣，海洋聖嬰指標已經到2.5，暖冬機率高。")
f.para("暖冬不等於一直不冷。氣象署提醒，平流層異常增暖可能讓氣溫震盪加劇，還是要小心氣溫突然下降。12月2日起轉偏東南風，白天高溫可以到30°C；下一波比較明顯的天氣變化，可能在12月9日、10日左右。早晚溫差大，保暖先做好：頭、肚子和腳最重要。")
f.para("大雪吃什麼？老話說「冬天進補，開春打虎」，大雪適合平補：多吃黑色食物，像黑豆、黑芝麻、黑木耳，溫和不上火。天冷也要多喝溫水，少喝冰的。")
f.gloss("大雪 cade il 7 dicembre: è il 21º dei ventiquattro termini solari. Quest'anno, per l'effetto di un El Niño fortissimo, a Taiwan l'inverno potrebbe essere mite, ma le temperature oscillano molto: attenzione ai freddi improvvisi. Dal 2 dicembre le giornate si scaldano, con massime fino a 30 °C.")
f.title("本週天氣：白天熱，早晚涼", 32)
f.para("氣象署11月27日發布的一個月展望說，12月5日到11日，全台平均氣溫偏高，雨量接近正常。11月30日到12月6日這一週，西半部白天高溫27到31°C，早晚17到21°C，日夜溫差超過10°C。白天熱、早晚涼，出門要帶一件外套，洋蔥式穿法最方便。")
f.para("第一週初東北季風增強，迎風面轉涼有短暫雨；之後受太平洋高壓影響，轉偏東南風，明顯回暖。第二週中後段，鋒面或華南雲系接近，全台降雨機率提高。12月9日鋒面通過，東北季風增強，北部轉涼，請見右邊的天氣框。")
f.gloss("Dal 5 all'11 dicembre le temperature sono sopra la media, le piogge quasi normali. Di giorno 27–31 °C, mattina e sera 17–21 °C: più di 10 °C di differenza. Il 9 dicembre passa un fronte, il monsone di nord-est si rafforza, il nord si raffredda e aumenta la probabilità di pioggia.")
f.title("12月新制：零股9點開盤", 32)
f.para("12月7日（週一）起，盤中零股交易和整股同步：上午8點30分開放委託，9點開盤，舊制是9點委託、9點10分第一次撮合，收盤一樣是下午1點30分。零股就是不到一張的股票，小錢也可以買，適合小資族。")
f.para("同月其他新制：12月1日健康幣開放兌換，滿1,000幣可以用；國旅住宿補助延長到年底；LINE Pay Money納入TPASS 2.0回饋；12月3日EZ WAY擴大健保卡驗證。出門、買東西之前，先查新制怎麼用。")
f.gloss("Dal 7 dicembre gli ordini sulle 零股 si possono inserire dalle 8:30 e il mercato apre alle 9:00, come per le azioni intere. Una 零股 è meno di un lotto: anche con pochi soldi si possono comprare azioni. A dicembre entrano in vigore anche altre novità: 健康幣, sussidi per i viaggi in Taiwan, rimborsi TPASS.")
f.box("練習例子　Esempio di esercizio", [
("白天31°C，早晚17°C，31減17等於14度。日夜溫差14°C。零股舊制9點10分第一次撮合，新制9點開盤，提早10分鐘。", "serif", False, INK, 22, 1.4),
("Calcola: quanti gradi tra il giorno e la mattina/sera? Di quanti minuti le nuove regole anticipano le vecchie?", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Hai capito?", 25)
f.ex("A2", "單選", "A", "大雪 è il 21º dei ventiquattro termini solari.",
"大雪是二十四節氣第幾個？", opts=["A. 第21個", "B. 第20個", "C. 第22個"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Un El Niño fortissimo potrebbe rendere mite quest'inverno.",
"今年冬天為什麼可能是暖冬？", opts=["A. 超強聖嬰現象", "B. 東北季風增強", "C. 太平洋高壓減弱"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Dal 2 dicembre le massime diurne possono arrivare a 30 °C.",
"12月2日起白天高溫可以到幾度？", opts=["A. 21°C", "B. 30°C", "C. 17°C"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Le nuove regole sulle 零股 iniziano il 7 dicembre.",
"零股新制從哪天開始？", opts=["A. 12月1日", "B. 12月3日", "C. 12月7日"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Con le nuove regole sulle 零股 il mercato apre alle 9:00.",
"零股新制幾點開盤？", opts=["A. 9點10分", "B. 9點", "C. 8點30分"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "I 健康幣 si possono usare da 1.000 in su.",
"健康幣滿幾幣可以用？", opts=["A. 1,000幣", "B. 100幣", "C. 500幣"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Completare", 25)
f.ex("A2", "完成句子", "報到", "大雪 è il termine solare del 7 dicembre.",
"大雪在12月7日___。", instr="Completare", size=22.5, gap=8)
f.ex("A2", "完成句子", "暖冬", "Quest'inverno potrebbe essere mite.",
"今年冬天可能是___。", instr="Completare", size=22.5, gap=8)
f.ex("A2", "完成句子", "平補", "Con 大雪 va bene un'alimentazione equilibrata: più cibi neri.",
"大雪適合___，多吃黑色食物。", instr="Completare", size=22.5, gap=8)
f.ex("A2", "完成句子", "溫差", "Tra giorno e mattina/sera ci sono più di 10 °C di differenza.",
"白天高溫27到31°C，早晚17到21°C，日夜___超過10°C。", instr="Completare", size=22.5, gap=8)
f.ex("A2", "完成句子", "一張", "零股 sono azioni per meno di un lotto.",
"零股就是不到___的股票。", instr="Completare", size=22.5, gap=8)
f.ex("A2", "完成句子", "委託", "Con le nuove regole sulle 零股 gli ordini partono alle 8:30.",
"零股新制8點30分開放___。", instr="Completare", size=22.5, gap=8)
f.head("算一算　Calcola", 25)
f.ex("A2", "單選", "B", "31 meno 17 fa 14.",
"白天31°C，早晚17°C，溫差幾度？", opts=["A. 10°C", "B. 14°C", "C. 12°C"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Dalle 9:10 alle 9:00: 10 minuti prima.",
"舊制9點10分第一次撮合，新制9點開盤，提早幾分鐘？", opts=["A. 10分鐘", "B. 30分鐘", "C. 20分鐘"], size=22.5, gap=8)
f.match_set("A2", "配對",
["大雪", "暖冬", "零股", "溫差"],
["12月7日報到，二十四節氣第21個", "超強聖嬰影響，氣溫偏高", "不到一張的股票，12月7日新制", "白天和早晚相差超過10°C"],
["a", "b", "c", "d"],
["大雪 — arriva il 7 dicembre, il 21º dei ventiquattro termini solari.",
"暖冬 — effetto di un El Niño fortissimo, temperature sopra la media.",
"零股 — azioni per meno di un lotto, nuove regole dal 7 dicembre.",
"溫差 — tra il giorno e la mattina/sera più di 10 °C di differenza."],
instr="Abbinare")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，早晚溫差大，出門記得帶外套（資料照片）。天冷了，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　Riquadro dei fatti", 24, "sans", True, OLIVE); yy += 56
for t in [
"大雪：12月7日上午10點52分左右",
"暖冬：超強聖嬰，海洋聖嬰指標2.5",
"天氣：白天27到31°C，早晚17到21°C",
"零股：12月7日起，8點30分委託、9點開盤",
"新制：健康幣12月1日、國旅補助到年底",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "天氣變冷了，你怎麼保暖？零股新制上路，你會想試試看嗎？寫信告訴我們，來信請見第7版讀者園地。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Fa freddo: come ti scaldi? Le nuove regole: vuoi provarle? Scrivicelo!", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 532, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週天氣　Meteo", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "12月7日、8日還是暖熱，台北白天30°C左右；12月8日鋒面接近，12月9日鋒面通過，東北季風增強，北部轉涼。12月10日到12日台北白天21到23°C，早晚19到20°C，北部、東半部有短暫雨。13日季風減弱、氣溫回升，台北19到25°C，多雲短暫雨。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Il 7 e l'8 dicembre ancora caldo, a Taipei fino a 32 °C. Il 9 dicembre passa un fronte; il monsone raffredda il nord a 21–23 °C dal 10 al 12 dicembre, con brevi piogge. Il 13 dicembre il monsone si attenua, a Taipei 19–25 °C, brevi piogge.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
