# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5, issue week Mon 2026-11-23 to Sun 2026-11-29.
# All target text written natively for the Taiwan / Hong Kong ecosystem.
# W47 promises honoured: Golden Horse preview (full winners' report in VOL.6),
# parade report, steel festival closing (recap), readers' letters disclosure
# (rolls to VOL.6).
# NOTE (press time, before the Nov 22 evening ceremony): this issue previews
# the ceremony — nominees and what to watch — and names no winners; the
# headline, sub-headline and Notes all use preview wording, and the full
# winners' report is in VOL.6. No winner is invented anywhere.
# All exercises are winner-independent.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-en/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.5　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAIWAN AND HONG KONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年11月23日至11月29日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.5　金馬獎　遊行　聖誕", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　英語講解 — Traditional Chinese text with explanations in English, for English-speaking readers", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　THE BIG STORY", 17, "sans", True, OLIVE)
hl = "金馬63之夜，名單今晚揭曉"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "11月22日台北流行音樂中心　星光大道下午5點　典禮晚上6點30分", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("金馬獎得獎名單今晚揭曉！", 32)
f.byline("Staff report　Source: Golden Horse Executive Committee, Oct 1 nominations")
f.para("第63屆金馬獎頒獎典禮在11月22日（週日）晚上舉行，地點在台北流行音樂中心。典禮晚上6點30分開始，之前下午5點先走星光大道。今年的主題是「再見江湖」，主持人是香港演員柯煒林，第一次主持金馬獎。得獎名單在典禮當天晚上揭曉。")
f.para("《狂忘警探》入圍11項，是今年入圍最多的影片；《女孩》入圍10項，《善男信女》入圍9項。得獎名單要等典禮晚上才揭曉，完整名單下期再報。")
f.para("金馬獎，就是一年一度的大電影課：看片、聽影人分享、學電影怎麼拍。典禮結束之後，得獎片陸續進戲院，影迷可以再去戲院看一遍。")
f.gloss("The 63rd Golden Horse Awards will be held on Sunday, Nov 22 at the Taipei Music Center — red carpet 17:00, ceremony 18:30, themed 「再見江湖」 (Farewell, Jianghu), hosted by Will Or (Ko Wai-lam). The winners will be announced on the night itself.")
f.title("封王遊行，11月22日出發！", 32)
f.para("味全龍拿下隊史第6座總冠軍，封王遊行在11月22日（週日）下午2點出發。封王遊行從天母棒球場出發，終點是台北大巨蛋松菸大道。球團在11月21日、22日兩天，在天母棒球場辦球迷感謝祭：21日有草地音樂會，球迷可以在草坪上搭帳篷過夜；22日有球員互動、拍照和簽名，還有投打棒球教室。")
f.para("穿上紅色衣服，到路邊為龍隊喝采。遊行路線經過市區，想看遊行的人，要早一點到路邊找好位置，出門之前，也先查公車和捷運的最新公告。")
f.gloss("The Wei Chuan Dragons' championship parade set off on Sunday, Nov 22 at 14:00, from Tianmu Baseball Stadium to the Taipei Dome. A two-day fans' thanksgiving festival ran Nov 21-22 at Tianmu: a grass concert and overnight camping on the 21st, player activities on the 22nd. Wear red and cheer the Dragons on.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "遊行小檔　Parade file", 25, "sans", True, OLIVE); yy += 56
for t in [
"遊行：11月22日（日）下午2點出發",
"起點：天母棒球場；終點：台北大巨蛋松菸大道",
"感謝祭：11月21、22日，天母棒球場",
"21日：草地音樂會、草坪搭帳篷過夜",
"22日：球員互動、拍照、簽名、棒球教室",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "本週大事　This week", 25, "sans", True, OLIVE); yy += 58
for t in [
"週一 11/23 MegaBox聖誕開幕",
"週二 11/24 爵士閉幕，肯尼·基",
"週五 11/27 黑色星期五",
"週五 11/27 白沙道氣球預熱",
"週六 11/28 耶誕城電競總決賽第一天",
"週六 11/28 聖誕老人秘密王國開幕",
"週日 11/29 deTour閉幕、city'super嘉年華",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週一詞　Word of the week", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「揭曉」 — to announce (the winners). 得獎名單揭曉，叫揭曉。", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　Quick quiz", 25)
q.ex("A2", "單選", "B", "The ceremony is Sunday, Nov 22.",
"金馬獎頒獎典禮在哪天舉行？", opts=["A. 11月15日", "B. 11月22日", "C. 11月29日"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "The ceremony is at the Taipei Music Center.",
"頒獎典禮在哪裡舉行？", opts=["A. 天母棒球場", "B. 台北流行音樂中心", "C. 駁二"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "The film with 11 nominations is 《狂忘警探》.",
"今年入圍最多的影片是哪一部？", opts=["A. 《女孩》", "B. 《雙囍》", "C. 《狂忘警探》"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "The parade starts at Tianmu Baseball Stadium.",
"封王遊行從哪裡出發？", opts=["A. 台北大巨蛋", "B. 南港展覽館", "C. 天母棒球場"], size=22.5, gap=8)
q.head("標題填空　Headline words", 25)
q.ex("A2", "完成句子", "揭曉", "The winners' list is announced: 揭曉.",
"金馬獎得獎名單___。", instr="Fill in", size=22.5, gap=8)
q.ex("A2", "完成句子", "大巨蛋", "The parade ends at the Taipei Dome.",
"封王遊行終點是台北___松菸大道。", instr="Fill in", size=22.5, gap=8)
q.ex("A2", "完成句子", "感謝祭", "The thanksgiving festival thanks the fans.",
"球隊謝謝球迷的活動，叫___。", instr="Fill in", size=22.5, gap=8)
q.ex("A2", "完成句子", "紅色", "Wear red for the Dragons.",
"看遊行要穿___衣服，為龍隊喝采。", instr="Fill in", size=22.5, gap=8)
q.ex("A2", "完成句子", "星光大道", "The red carpet starts at 17:00.",
"典禮前，先走___。", instr="Fill in", size=22.5, gap=8)
q.ex("A2", "完成句子", "再見江湖", "This year's theme is 「再見江湖」.",
"今年金馬獎的主題是「___」。", instr="Fill in", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Life", "Lucerna", "第2版　小雪之後　黑色星期五　耶誕市集　After Xiaoxue, Black Friday and the Christmas market")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("小雪之後，冬天怎麼過", 32)
f.para("11月22日是小雪，是二十四節氣的第20個節氣，也是冬天的第2個節氣。小雪的意思是天氣更冷，開始下小雪——在台灣，小雪很少真的下雪，主要是提醒大家：冬天更深了。小雪之後，天氣一天比一天冷，保暖要先做好。")
f.para("小雪之後，東北季風越來越強。保暖要看三個地方：頭、脖子和腳。晚上可以用溫熱水泡腳10到15分鐘，讓身體暖起來，也比較好睡覺。早晚溫差大，外套要隨身帶，出門也要記得帶傘。")
f.gloss("Xiaoxue (Minor Snow) fell on Nov 22 — the 20th solar term and the second of winter: deeper winter, time to dress warmly. After Xiaoxue the northeast monsoon grows stronger and the weather gets colder day by day. Keep your head, neck and feet warm; a 10-15 minute warm foot soak in the evening helps you sleep.")
f.title("黑色星期五，先列清單再下單", 32)
f.para("11月27日（週五）是黑色星期五，一年一度的大減價日子。買東西之前，先列清單：真的需要的才買，不要看到便宜就下單。結帳之前，先比價、看退貨規定，台灣的消保法有7天鑑賞期：收到商品7天內，可以退貨。但是，有些商品是例外，例如拆封就不能退的個人衛生用品，買之前要先看清楚。")
f.box("練習例子　Practice example", [
("阿明在黑色星期五買了一副耳機1,200元、一個背包800元，加起來2,000元。包裹到了，他先點收再拆箱，發現耳機不合用，7天內申請退貨，吊牌沒有拆，店家讓他退貨，他拿回1,200元，實付800元。", "serif", False, INK, 22, 1.4),
("Practice numbers: NT$1,200 + NT$800 = NT$2,000; the NT$1,200 headphones returned in full, so he actually paid NT$800.", "sans", False, GREY, 19.5, 1.35),
])
f.title("新北耶誕市集開市，電競總決賽登場", 32)
f.para("新北歡樂耶誕城在11月13日開城，一直展到12月27日，一共45天。今年的主題是卡娜赫拉的小動物，市民廣場有巨型熱氣球主燈，還有粉紅郵輪、療癒森林、飄雪秀，另外串聯新北7處燈區。主燈秀每半小時一次，每次5分鐘，亮燈時間是每天下午5點30分到晚上11點。")
f.para("本週耶誕城更熱鬧：11月27日到29日有新北耶誕市集，結合亞洲電子競技公開賽，有特色店家、聖誕老人見面會和舞台互動；11月28日、29日，《特戰英豪》與《英雄聯盟》總決賽登場。市集每天上午11點到晚上10點，晚上去最漂亮。")
f.gloss("New Taipei Christmasland runs Nov 13-Dec 27 — 45 days — starring Kanahei's Little Animals. The main light show runs every half hour, 5 minutes each, from 17:30 to 23:00 daily. This week the Christmas market runs Nov 27-29 (11:00-22:00) with the Asian esports open, and the Valorant and League of Legends finals play Nov 28-29.")
f.head("讀懂了嗎？　Did you get it?", 25)
f.ex("A2", "單選", "B", "Xiaoxue is Nov 22.",
"小雪在哪天？", opts=["A. 11月16日", "B. 11月22日", "C. 11月29日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Xiaoxue is the 20th solar term.",
"小雪是二十四節氣的第幾個？", opts=["A. 第20個", "B. 第2個", "C. 第24個"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "Warm foot soaks last 10-15 minutes.",
"晚上用溫熱水泡腳，泡多久？", opts=["A. 1分鐘", "B. 1小時", "C. 10到15分鐘"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Black Friday is Friday, Nov 27.",
"黑色星期五在哪天？", opts=["A. 11月26日", "B. 11月27日", "C. 11月28日"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "The cooling-off period is 7 days.",
"台灣消保法的鑑賞期是幾天？", opts=["A. 3天", "B. 14天", "C. 7天"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Christmasland runs Nov 13-Dec 27.",
"新北耶誕城展到哪天？", opts=["A. 12月27日", "B. 11月22日", "C. 11月29日"], size=22.5, gap=8)
f.head("填一填　Fill in", 25)
f.ex("A2", "完成句子", "小雪", "Xiaoxue is the solar term after Lidong.",
"立冬之後的下一個節氣是___。", instr="Fill in", size=22.5, gap=8)
f.ex("A2", "完成句子", "保暖", "Dress warmly as winter deepens.",
"冬天更深了，要注意___。", instr="Fill in", size=22.5, gap=8)
f.ex("A2", "完成句子", "泡腳", "A warm foot soak helps you sleep.",
"晚上用溫熱水___10到15分鐘。", instr="Fill in", size=22.5, gap=8)
f.ex("A2", "完成句子", "點收", "Check the delivery before opening the box.",
"包裹到了，先___再拆箱。", instr="Fill in", size=22.5, gap=8)
f.ex("A2", "完成句子", "鑑賞期", "The 7-day cooling-off period.",
"收到商品7天內可以退貨，叫___。", instr="Fill in", size=22.5, gap=8)
f.ex("A2", "完成句子", "主燈秀", "The main light show repeats every half hour.",
"耶誕城的___每半小時一次。", instr="Fill in", size=22.5, gap=8)
f.head("算一算　Work it out", 25)
f.ex("A2", "單選", "B", "1,200 + 800 = 2,000 in total.",
"練習：耳機1,200元加背包800元，一共多少？", opts=["A. 1,000元", "B. 2,000元", "C. 3,000元"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "2,000 − 1,200 = 800 actually paid.",
"練習：退掉1,200元的耳機，阿明實付多少？", opts=["A. 800元", "B. 1,200元", "C. 2,000元"], size=22.5, gap=8)
f.match_set("A2", "配對",
["黑色星期五", "點收", "鑑賞期", "主燈秀"],
["一年一度的大減價日子", "收到包裹先對數量、看外箱", "收到商品後可以退貨的天數", "耶誕城每半小時一次的燈光表演"],
["a", "b", "c", "d"],
["黑色星期五 — Black Friday, the big sale day.",
"點收 — checking a delivery on arrival.",
"鑑賞期 — the cooling-off period.",
"主燈秀 — the main light show."],
instr="Match")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，雨天出門記得帶傘（資料照片）。小雪之後，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　This week's facts", 24, "sans", True, OLIVE); yy += 56
for t in [
"小雪：11月22日（日），二十四節氣第20個",
"保暖：頭、脖子、腳最重要；泡腳10到15分鐘",
"黑色星期五：11月27日（五），先列清單再下單",
"耶誕城：11月13日到12月27日，一共45天",
"主燈秀：每天17:30到23:00，每半小時一次",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "你呢？　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "黑色星期五你會買什麼？小雪之後，你怎麼保暖？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "What will you buy on Black Friday? How do you keep warm after Xiaoxue?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 460, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "耶誕市集小檔　Market file", 25, "sans", True, OLIVE); yy += 56
for t in [
"市集：11月27日到29日，每天11:00到22:00",
"地點：新北市民廣場周邊，結合電競公開賽",
"總決賽：11月28、29日，《特戰英豪》《英雄聯盟》",
"主燈秀：每日17:30到23:00，每半小時一次",
"每次5分鐘；周邊燈飾亮到23:00",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
