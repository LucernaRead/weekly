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

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-de/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.7　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAIWAN UND HONGKONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月7日至12月13日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　德語講解 — Traditioneller chinesischer Text mit Erklärungen auf Deutsch, für deutschsprachige Leser", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　TOPMELDUNG", 17, "sans", True, OLIVE)
hl = "耶誕城演唱會週末登場"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "12月12、13日新北市民廣場　19組歌手　首次虛實共演", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("耶誕城演唱會，兩晚都不一樣", 32)
f.byline("Redaktionsbericht — Quelle: Pressemitteilung des Tourismusbüros New Taipei, 25. Nov.")
f.para("2026新北歡樂耶誕城「萌幻巨星耶誕演唱會」12月12日（週六）、13日（週日）晚上6點到10點，在新北市民廣場舉行，兩天一共19組歌手。12日由GENBLUE幻藍小熊開場，盧廣仲壓軸；13日由小男孩樂團開場，玖壹壹壓軸。盧廣仲和玖壹壹壓軸登場，兩晚的曲風都不一樣。")
f.para("12日還有耶誕城第一次「虛實共演」：虛擬歌手和真人歌手同台演出。新北歡樂耶誕城從11月13日展到12月27日，一共45天，今年的主題是「萌幻旅行」，和卡娜赫拉的小動物聯名。演唱會免費入場，現場人多，要早一點去。")
f.para("除了耶誕城，台北大巨蛋同一晚也有大秀：Stray Kids 12月12日晚上6點開唱，台灣只有這一場，門票還在賣。德國聖誕市集台北場開幕：12月11日到13日在圓山花博公園。詳見第5、6版。")
f.gloss("Das Star-Konzert von New Taipei Christmasland läuft zwei Abende, am 12. und 13. Dez., mit 19 Acts im Wechsel; Crowd Lu und Nine One One sind die Schlussacts. Am 12. Dez. gibt es außerdem die erste Virtual-Live-Show: virtuelle und echte Sänger auf einer Bühne. Christmasland läuft bis 27. Dez., insgesamt 45 Tage, unter dem Motto „萌幻旅行“.")
f.title("Stray Kids大巨蛋開唱，門票還在賣", 32)
f.para("Stray Kids世界巡演〈RUN IT TAIPEI〉12月12日（週六）晚上6點在台北大巨蛋開唱，台灣只有這一場，票價2,880元到6,880元，VIP套票7,880元，門票還在賣。台北市政府把12月12日下午2點到晚上10點列為重大活動，散場時捷運國父紀念館站人會很多，要提早出門。")
f.para("德國聖誕市集台北場12月11日（週五）到13日（週日）在圓山花博公園長廊廣場，上午11點到晚上9點，星期日到晚上8點，一共84攤，是三場裡最多的。德國瓷器品牌MEISSEN和木製裝飾品牌Wendt & Kühn第一次來台灣參展，現場有德國師傅示範瓷偶彩繪。")
f.gloss("Stray Kids spielen am 12. Dez. im Taipei Dome, ihrer einzigen Show in Taiwan, und Karten sind noch zu haben. Der Taipeier Stopp des deutschen Weihnachtsmarkts läuft vom 11. bis 13. Dez. im Yuanshan Expo Park, insgesamt 84 Stände, sonntags bis 20:00 Uhr. Der deutsche Porzellanhersteller MEISSEN stellt zum ersten Mal in Taiwan aus.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "耶誕演唱會小表　Konzert", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "本週大事　Diese Woche", 25, "sans", True, OLIVE); yy += 58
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
p.text(rx + 22, yy + 26, "本週一詞　Wort der Woche", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「壓軸」 — der letzte Sänger, der auftritt.盧廣仲是12日的壓軸，玖壹壹是13日的壓軸。", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　Schnellquiz", 25)
q.ex("A2", "單選", "B", "GENBLUE eröffnen am 12. Dez.",
"耶誕城演唱會12月12日誰開場？", opts=["A. 盧廣仲", "B. GENBLUE幻藍小熊", "C. 玖壹壹"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "Nine One One sind der Schlussact am 13. Dez.",
"耶誕城演唱會12月13日誰壓軸？", opts=["A. 盧廣仲", "B. 小男孩樂團", "C. 玖壹壹"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "Stray Kids spielen im Taipei Dome.",
"Stray Kids台北演唱會在哪裡？", opts=["A. 台北小巨蛋", "B. 台北大巨蛋", "C. 台北流行音樂中心"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Weihnachtsmarkt Taipei: 84 Stände.",
"德國聖誕市集台北場有幾攤？", opts=["A. 84攤", "B. 45攤", "C. 19攤"], size=22.5, gap=8)
q.head("標題填空　Schlagzeilenwörter", 25)
q.ex("A2", "完成句子", "19", "Das Weihnachtskonzert hat an zwei Tagen 19 Acts.",
"耶誕演唱會一共有___組歌手。", instr="Lückentext", size=22.5, gap=8)
q.ex("A2", "完成句子", "幻藍小熊", "GENBLUE eröffnen am 12. Dez.",
"12月12日由GENBLUE___開場。", instr="Lückentext", size=22.5, gap=8)
q.ex("A2", "完成句子", "壓軸", "Crowd Lu ist der Schlussact am 12. Dez.",
"盧廣仲是12月12日的___。", instr="Lückentext", size=22.5, gap=8)
q.ex("A2", "完成句子", "賣完", "Die AAA-Karten für zwei Tage sind bereits alle ausverkauft.",
"AAA兩天的門票已經___。", instr="Lückentext", size=22.5, gap=8)
q.ex("A2", "完成句子", "圓山花博", "Weihnachtsmarkt Taipei: Yuanshan Expo Park.",
"德國市集台北場在___公園。", instr="Lückentext", size=22.5, gap=8)
q.ex("A2", "完成句子", "45", "Christmasland: 13. Nov.–27. Dez., 45 Tage.",
"耶誕城展到12月27日，一共___天。", instr="Lückentext", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Leben", "Lucerna", "第2版　大雪報到　暖冬怎麼穿　新制上路　Schnee, ein warmer Winter und neue Regeln")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("大雪報到，冬天可能是暖冬", 32)
f.para("大雪在12月7日報到。大雪是二十四節氣第21個，今年12月7日（週一）上午10點52分左右交節氣，農曆十月廿九。中央氣象署說，今年冬天可能是暖冬：超強聖嬰現象影響台灣，海洋聖嬰指標已經到2.5，暖冬機率高。")
f.para("暖冬不等於一直不冷。氣象署提醒，平流層異常增暖可能讓氣溫震盪加劇，還是要小心氣溫突然下降。12月2日起轉偏東南風，白天高溫可以到30°C；下一波比較明顯的天氣變化，可能在12月9日、10日左右。早晚溫差大，保暖先做好：頭、肚子和腳最重要。")
f.para("大雪吃什麼？老話說「冬天進補，開春打虎」，大雪適合平補：多吃黑色食物，像黑豆、黑芝麻、黑木耳，溫和不上火。天冷也要多喝溫水，少喝冰的。")
f.gloss("Am 7. Dez. beginnt „Großer Schnee“, der 21. der 24 Jahreszeiten. Wegen eines Super-El-Niño wird es in Taiwan wohl ein warmer Winter, doch die Temperaturen schwanken stark — also vor plötzlicher Kälte aufpassen. Ab 2. Dez. wird es tagsüber wieder wärmer, bis zu 30 °C.")
f.title("本週天氣：白天熱，早晚涼", 32)
f.para("氣象署11月27日發布的一個月展望說，12月5日到11日，全台平均氣溫偏高，雨量接近正常。11月30日到12月6日這一週，西半部白天高溫27到31°C，早晚17到21°C，日夜溫差超過10°C。白天熱、早晚涼，出門要帶一件外套，洋蔥式穿法最方便。")
f.para("第一週初東北季風增強，迎風面轉涼有短暫雨；之後受太平洋高壓影響，轉偏東南風，明顯回暖。第二週中後段，鋒面或華南雲系接近，全台降雨機率提高。12月9日鋒面通過，東北季風增強，北部轉涼，請見右邊的天氣框。")
f.gloss("Vom 5. bis 11. Dez. liegen die Temperaturen über dem Normalwert, der Regen nahe dem Normalwert. Tagsüber 27–31 °C, morgens und abends 17–21 °C — über 10 °C Unterschied. Am 9. Dez. zieht eine Front durch, der Nordostmonsun verstärkt sich, im Norden wird es kühler, die Regenwahrscheinlichkeit steigt.")
f.title("12月新制：零股9點開盤", 32)
f.para("12月7日（週一）起，盤中零股交易和整股同步：上午8點30分開放委託，9點開盤，舊制是9點委託、9點10分第一次撮合，收盤一樣是下午1點30分。零股就是不到一張的股票，小錢也可以買，適合小資族。")
f.para("同月其他新制：12月1日健康幣開放兌換，滿1,000幣可以用；國旅住宿補助延長到年底；LINE Pay Money納入TPASS 2.0回饋；12月3日EZ WAY擴大健保卡驗證。出門、買東西之前，先查新制怎麼用。")
f.gloss("Ab 7. Dez. nimmt der Odd-Lot-Handel ab 8:30 Uhr Aufträge an und öffnet um 9:00 Uhr — synchron mit dem Board-Lot-Handel. Ein Odd Lot ist weniger als ein Board Lot, also kann man auch mit wenig Geld Aktien kaufen. Im Dezember kommen weitere Neuerungen: Health Coins, Inlandstourismus-Zuschüsse, TPASS-Prämien und mehr.")
f.box("練習例子　Übungsbeispiel", [
("白天31°C，早晚17°C，31減17等於14度。日夜溫差14°C。零股舊制9點10分第一次撮合，新制9點開盤，提早10分鐘。", "serif", False, INK, 22, 1.4),
("Rechne aus: Wie viele Grad liegen zwischen Tag und Morgen/Abend? Wie viele Minuten früher ist das neue System als das alte?", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Alles verstanden?", 25)
f.ex("A2", "單選", "A", "„Großer Schnee“ ist der 21. der 24 Jahreszeiten.",
"大雪是二十四節氣第幾個？", opts=["A. 第21個", "B. 第20個", "C. 第22個"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Super-El-Niño: vielleicht warmer Winter.",
"今年冬天為什麼可能是暖冬？", opts=["A. 超強聖嬰現象", "B. 東北季風增強", "C. 太平洋高壓減弱"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Ab 2. Dez. kann es tagsüber bis zu 30 °C warm werden.",
"12月2日起白天高溫可以到幾度？", opts=["A. 21°C", "B. 30°C", "C. 17°C"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Neue Odd-Lot-Regeln ab 7. Dez.",
"零股新制從哪天開始？", opts=["A. 12月1日", "B. 12月3日", "C. 12月7日"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Odd-Lot-Handel ab 9:00 Uhr.",
"零股新制幾點開盤？", opts=["A. 9點10分", "B. 9點", "C. 8點30分"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Health Coins kann man ab 1.000 Stück einlösen.",
"健康幣滿幾幣可以用？", opts=["A. 1,000幣", "B. 100幣", "C. 500幣"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Lücken füllen", 25)
f.ex("A2", "完成句子", "報到", "„Großer Schnee“ ist der Jahreszeit-Beginn am 7. Dez.",
"大雪在12月7日___。", instr="Lückentext", size=22.5, gap=8)
f.ex("A2", "完成句子", "暖冬", "Dieser Winter wird wohl ein warmer Winter.",
"今年冬天可能是___。", instr="Lückentext", size=22.5, gap=8)
f.ex("A2", "完成句子", "平補", "Zu Großem Schnee: mild stärken, schwarz essen.",
"大雪適合___，多吃黑色食物。", instr="Lückentext", size=22.5, gap=8)
f.ex("A2", "完成句子", "溫差", "Tag und Morgen/Abend unterscheiden sich um über 10 °C.",
"白天高溫27到31°C，早晚17到21°C，日夜___超過10°C。", instr="Lückentext", size=22.5, gap=8)
f.ex("A2", "完成句子", "一張", "Odd Lot: weniger als ein Board-Lot.",
"零股就是不到___的股票。", instr="Lückentext", size=22.5, gap=8)
f.ex("A2", "完成句子", "委託", "Odd-Lot-Aufträge ab 8:30 Uhr.",
"零股新制8點30分開放___。", instr="Lückentext", size=22.5, gap=8)
f.head("算一算　Rechne aus", 25)
f.ex("A2", "單選", "B", "31 minus 17 ist 14.",
"白天31°C，早晚17°C，溫差幾度？", opts=["A. 10°C", "B. 14°C", "C. 12°C"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Von 9:10 Uhr bis 9:00 Uhr sind es 10 Minuten früher.",
"舊制9點10分第一次撮合，新制9點開盤，提早幾分鐘？", opts=["A. 10分鐘", "B. 30分鐘", "C. 20分鐘"], size=22.5, gap=8)
f.match_set("A2", "配對",
["大雪", "暖冬", "零股", "溫差"],
["12月7日報到，二十四節氣第21個", "超強聖嬰影響，氣溫偏高", "不到一張的股票，12月7日新制", "白天和早晚相差超過10°C"],
["a", "b", "c", "d"],
["Großer Schnee: 7. Dez., 21. der 24 Jahreszeiten.",
"Warmer Winter: Super-El-Niño, über Normal.",
"Odd Lots: unter ein Board-Lot; neu ab 7. Dez.",
"Tag vs. Morgen/Abend: über 10 °C."],
instr="Zuordnen")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，早晚溫差大，出門記得帶外套（資料照片）。天冷了，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　Fakten der Woche", 24, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "你呢？　Und du?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "天氣變冷了，你怎麼保暖？零股新制上路，你會想試試看嗎？寫信告訴我們，來信請見第7版讀者園地。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Kalt — wie hältst du dich warm? Neue Regeln — probierst du sie? Schreib uns!", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 532, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週天氣　Wetter", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "12月7日、8日還是暖熱，台北白天30°C左右；12月8日鋒面接近，12月9日鋒面通過，東北季風增強，北部轉涼。12月10日到12日台北白天21到23°C，早晚19到20°C，北部、東半部有短暫雨。13日季風減弱、氣溫回升，台北19到25°C，多雲短暫雨。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Am 7. und 8. Dez. noch warm, in Taipei bis 32 °C. Am 9. Dez. zieht eine Front durch; der Monsun kühlt den Norden am 10.–12. Dez. auf 21–23 °C ab, mit kurzen Regenschauern. Am 13. Dez. schwächt sich der Monsun ab, in Taipei 19–25 °C, kurze Schauer.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
