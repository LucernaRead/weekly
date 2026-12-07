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

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.7　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　台湾と香港", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月7日至12月13日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　日本語講解", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　トップ記事", 17, "sans", True, OLIVE)
hl = "耶誕城演唱會週末登場"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "12月12、13日新北市民廣場　19組歌手　首次虛實共演", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("耶誕城演唱會，兩晚都不一樣", 32)
f.byline("編集部　出典：新北市観光旅遊局のプレスリリース、11月25日。")
f.para("2026新北歡樂耶誕城「萌幻巨星耶誕演唱會」12月12日（週六）、13日（週日）晚上6點到10點，在新北市民廣場舉行，兩天一共19組歌手。12日由GENBLUE幻藍小熊開場，盧廣仲壓軸；13日由小男孩樂團開場，玖壹壹壓軸。盧廣仲和玖壹壹壓軸登場，兩晚的曲風都不一樣。")
f.para("12日還有耶誕城第一次「虛實共演」：虛擬歌手和真人歌手同台演出。新北歡樂耶誕城從11月13日展到12月27日，一共45天，今年的主題是「萌幻旅行」，和卡娜赫拉的小動物聯名。演唱會免費入場，現場人多，要早一點去。")
f.para("除了耶誕城，台北大巨蛋同一晚也有大秀：Stray Kids 12月12日晚上6點開唱，台灣只有這一場，門票還在賣。德國聖誕市集台北場開幕：12月11日到13日在圓山花博公園。詳見第5、6版。")
f.gloss("新北クリスマスランドのスターコンサートは12月12・13日の2日間。19組のアーティストが出演し、盧廣仲と玖壹壹がそれぞれトリを務める。12日には初のバーチャル共演もあり、バーチャル歌手と生身の歌手が同じステージに立つ。クリスマスランドは12月27日まで、45日間。テーマは「萌幻旅行」。")
f.title("Stray Kids大巨蛋開唱，門票還在賣", 32)
f.para("Stray Kids世界巡演〈RUN IT TAIPEI〉12月12日（週六）晚上6點在台北大巨蛋開唱，台灣只有這一場，票價2,880元到6,880元，VIP套票7,880元，門票還在賣。台北市政府把12月12日下午2點到晚上10點列為重大活動，散場時捷運國父紀念館站人會很多，要提早出門。")
f.para("德國聖誕市集台北場12月11日（週五）到13日（週日）在圓山花博公園長廊廣場，上午11點到晚上9點，星期日到晚上8點，一共84攤，是三場裡最多的。德國瓷器品牌MEISSEN和木製裝飾品牌Wendt & Kühn第一次來台灣參展，現場有德國師傅示範瓷偶彩繪。")
f.gloss("Stray Kidsは12月12日、台北大巨蛋で歌う。台湾ではこの1回だけ。チケットはまだ販売中。ドイツのクリスマスマーケット台北会場は12月11〜13日、圓山花博公園。84店、日曜日は20時まで。ドイツの磁器MEISSENが初めて台湾に出展する。")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "耶誕演唱會小表　コンサート一覧", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "本週大事　今週の出来事", 25, "sans", True, OLIVE); yy += 58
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
p.text(rx + 22, yy + 26, "本週一詞　今週のことば", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「壓軸」 — 最後に出演する歌手のこと。12日は盧廣仲、13日は玖壹壹がトリを務める。", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　クイッククイズ", 25)
q.ex("A2", "單選", "B", "12月12日はGENBLUE幻藍小熊がオープニングを務める。",
"耶誕城演唱會12月12日誰開場？", opts=["A. 盧廣仲", "B. GENBLUE幻藍小熊", "C. 玖壹壹"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "12月13日は玖壹壹がトリを務める。",
"耶誕城演唱會12月13日誰壓軸？", opts=["A. 盧廣仲", "B. 小男孩樂團", "C. 玖壹壹"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "Stray Kidsは台北大巨蛋で歌う。",
"Stray Kids台北演唱會在哪裡？", opts=["A. 台北小巨蛋", "B. 台北大巨蛋", "C. 台北流行音樂中心"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "ドイツのマーケット台北会場は全部で84店。",
"德國聖誕市集台北場有幾攤？", opts=["A. 84攤", "B. 45攤", "C. 19攤"], size=22.5, gap=8)
q.head("標題填空　見出しのことば", 25)
q.ex("A2", "完成句子", "19", "クリスマスコンサートは2日間で19組。",
"耶誕演唱會一共有___組歌手。", instr="穴埋め", size=22.5, gap=8)
q.ex("A2", "完成句子", "幻藍小熊", "12月12日はGENBLUE幻藍小熊がオープニングを務める。",
"12月12日由GENBLUE___開場。", instr="穴埋め", size=22.5, gap=8)
q.ex("A2", "完成句子", "壓軸", "盧廣仲は12月12日のトリ。",
"盧廣仲是12月12日的___。", instr="穴埋め", size=22.5, gap=8)
q.ex("A2", "完成句子", "賣完", "AAAは2日間のチケットがすでにすべて売り切れた。",
"AAA兩天的門票已經___。", instr="穴埋め", size=22.5, gap=8)
q.ex("A2", "完成句子", "圓山花博", "ドイツのマーケット台北会場は円山花博公園にある。",
"德國市集台北場在___公園。", instr="穴埋め", size=22.5, gap=8)
q.ex("A2", "完成句子", "45", "クリスマスランドは11月13日から12月27日まで、45日間。",
"耶誕城展到12月27日，一共___天。", instr="穴埋め", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　暮らし", "Lucerna", "第2版　大雪報到　暖冬怎麼穿　新制上路　雪、暖かい冬、新しいルール")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("大雪報到，冬天可能是暖冬", 32)
f.para("大雪在12月7日報到。大雪是二十四節氣第21個，今年12月7日（週一）上午10點52分左右交節氣，農曆十月廿九。中央氣象署說，今年冬天可能是暖冬：超強聖嬰現象影響台灣，海洋聖嬰指標已經到2.5，暖冬機率高。")
f.para("暖冬不等於一直不冷。氣象署提醒，平流層異常增暖可能讓氣溫震盪加劇，還是要小心氣溫突然下降。12月2日起轉偏東南風，白天高溫可以到30°C；下一波比較明顯的天氣變化，可能在12月9日、10日左右。早晚溫差大，保暖先做好：頭、肚子和腳最重要。")
f.para("大雪吃什麼？老話說「冬天進補，開春打虎」，大雪適合平補：多吃黑色食物，像黑豆、黑芝麻、黑木耳，溫和不上火。天冷也要多喝溫水，少喝冰的。")
f.gloss("大雪は12月7日にやってくる。二十四節気の21番目。今年は強いエルニーニョの影響で、台湾は暖かい冬になりそうだ。ただ気温の上下は激しく、急に冷えることもある。12月2日から暖かくなり、昼間は30°Cまで上がる。")
f.title("本週天氣：白天熱，早晚涼", 32)
f.para("氣象署11月27日發布的一個月展望說，12月5日到11日，全台平均氣溫偏高，雨量接近正常。11月30日到12月6日這一週，西半部白天高溫27到31°C，早晚17到21°C，日夜溫差超過10°C。白天熱、早晚涼，出門要帶一件外套，洋蔥式穿法最方便。")
f.para("第一週初東北季風增強，迎風面轉涼有短暫雨；之後受太平洋高壓影響，轉偏東南風，明顯回暖。第二週中後段，鋒面或華南雲系接近，全台降雨機率提高。12月9日鋒面通過，東北季風增強，北部轉涼，請見右邊的天氣框。")
f.gloss("12月5〜11日は気温が高めで、雨は平年並み。昼間は27〜31°C、朝晩は17〜21°Cで、寒暖差は10°C以上。12月9日に前線が通過し、北東モンスーンが強まり、北部は涼しくなり、雨の確率が上がる。")
f.title("12月新制：零股9點開盤", 32)
f.para("12月7日（週一）起，盤中零股交易和整股同步：上午8點30分開放委託，9點開盤，舊制是9點委託、9點10分第一次撮合，收盤一樣是下午1點30分。零股就是不到一張的股票，小錢也可以買，適合小資族。")
f.para("同月其他新制：12月1日健康幣開放兌換，滿1,000幣可以用；國旅住宿補助延長到年底；LINE Pay Money納入TPASS 2.0回饋；12月3日EZ WAY擴大健保卡驗證。出門、買東西之前，先查新制怎麼用。")
f.gloss("12月7日から、少額株の取引は8時30分に注文を受け付け、9時に始まる。普通株と同じになる。少額株は1株単位に満たない株で、少額でも買える。12月には健康コインや旅行補助、TPASS特典などの新しい制度も始まる。")
f.box("練習例子　練習問題", [
("白天31°C，早晚17°C，31減17等於14度。日夜溫差14°C。零股舊制9點10分第一次撮合，新制9點開盤，提早10分鐘。", "serif", False, INK, 22, 1.4),
("算一算：白天和早晚相差幾度？新制比舊制提早幾分鐘？", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　分かったかな？", 25)
f.ex("A2", "單選", "A", "大雪は二十四節気の21番目。",
"大雪是二十四節氣第幾個？", opts=["A. 第21個", "B. 第20個", "C. 第22個"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "強いエルニーニョの影響で、今年の冬は暖かくなりそうだ。",
"今年冬天為什麼可能是暖冬？", opts=["A. 超強聖嬰現象", "B. 東北季風增強", "C. 太平洋高壓減弱"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "12月2日から、昼間の気温は30°Cまで上がる。",
"12月2日起白天高溫可以到幾度？", opts=["A. 21°C", "B. 30°C", "C. 17°C"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "少額株の新しい制度は12月7日から始まる。",
"零股新制從哪天開始？", opts=["A. 12月1日", "B. 12月3日", "C. 12月7日"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "少額株の新しい制度では9時に始まる。",
"零股新制幾點開盤？", opts=["A. 9點10分", "B. 9點", "C. 8點30分"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "健康コインは1,000コインたまると使える。",
"健康幣滿幾幣可以用？", opts=["A. 1,000幣", "B. 100幣", "C. 500幣"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　穴埋め", 25)
f.ex("A2", "完成句子", "報到", "大雪は12月7日の節気。",
"大雪在12月7日___。", instr="穴埋め", size=22.5, gap=8)
f.ex("A2", "完成句子", "暖冬", "今年の冬は暖かくなりそうだ。",
"今年冬天可能是___。", instr="穴埋め", size=22.5, gap=8)
f.ex("A2", "完成句子", "平補", "大雪のころは体にやさしい「平補」がいい。黒い食べ物を多く食べよう。",
"大雪適合___，多吃黑色食物。", instr="穴埋め", size=22.5, gap=8)
f.ex("A2", "完成句子", "溫差", "昼と朝晩の差は10°C以上。",
"白天高溫27到31°C，早晚17到21°C，日夜___超過10°C。", instr="穴埋め", size=22.5, gap=8)
f.ex("A2", "完成句子", "一張", "少額株とは、1株単位に満たない株のこと。",
"零股就是不到___的股票。", instr="穴埋め", size=22.5, gap=8)
f.ex("A2", "完成句子", "委託", "新しい制度では8時30分から注文できる。",
"零股新制8點30分開放___。", instr="穴埋め", size=22.5, gap=8)
f.head("算一算　計算してみよう", 25)
f.ex("A2", "單選", "B", "31−17＝14。",
"白天31°C，早晚17°C，溫差幾度？", opts=["A. 10°C", "B. 14°C", "C. 12°C"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "9時10分から9時へ、10分早くなる。",
"舊制9點10分第一次撮合，新制9點開盤，提早幾分鐘？", opts=["A. 10分鐘", "B. 30分鐘", "C. 20分鐘"], size=22.5, gap=8)
f.match_set("A2", "配對",
["大雪", "暖冬", "零股", "溫差"],
["12月7日報到，二十四節氣第21個", "超強聖嬰影響，氣溫偏高", "不到一張的股票，12月7日新制", "白天和早晚相差超過10°C"],
["a", "b", "c", "d"],
["大雪 — 12月7日にやってくる、二十四節気の21番目。",
"暖冬 — 強いエルニーニョの影響で気温は高め。",
"少額株 — 1株単位に満たない株、12月7日から新制度。",
"寒暖差 — 昼と朝晩の差は10°C以上。"],
instr="組み合わせ")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，早晚溫差大，出門記得帶外套（資料照片）。天冷了，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　今週の事実", 24, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "你呢？　あなたは？", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "天氣變冷了，你怎麼保暖？零股新制上路，你會想試試看嗎？寫信告訴我們，來信請見第7版讀者園地。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "寒いね。どうやって暖かくしている？新しい制度、試してみたい？書いて送って。", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 480, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週天氣　今週の天気", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "12月7日、8日還是暖熱，台北白天30°C左右；12月8日鋒面接近，12月9日鋒面通過，東北季風增強，北部轉涼。12月10日到12日台北白天21到23°C，早晚19到20°C，北部、東半部有短暫雨。13日季風減弱、氣溫回升，台北19到25°C，多雲短暫雨。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "12月7・8日はまだ暖かく、台北は32°Cまで上がる。9日に前線が通過し、北部は10〜12日に21〜23°Cまで下がり、にわか雨も。13日はモンスーンが弱まり、台北は19〜25°C、にわか雨。", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
