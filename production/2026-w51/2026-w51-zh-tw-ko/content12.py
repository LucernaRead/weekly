# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8, issue week Mon 2026-12-14 to Sun 2026-12-20.
# All target text written natively for the Taiwan / Hong Kong ecosystem.
# W50 promises honoured: German market Taoyuan Dec 18-20 (P3),
# HBL playoffs Hsinchu Dec 14-27 (P4), Taichung Christmas Carnival
# Dec 14-Jan 3 (P3), readers' letters + best P8 writing (P7 disclosure,
# rolls to VOL.9 — no real letter arrived by press time).
# P2 weather box filled 2026-12-15: qualitative CWA weekly outlook, no daily numbers.
# No international politics; no Chinese domestic politics.
# Explanation layer in Korean (fan-out from the zh-tw core, VOL.8).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, seg_title("VOL.8　繁體中文版"), 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, seg_title("台灣　香港　타이완과 홍콩"), 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, seg_title("2026年12月14日至12月20日"), 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, seg_prose("繁體中文週報　VOL.8　流星雨　雙片對決　馬拉松"), 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, seg_title("繁體中文正文　한국어 설명"), 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, seg_title("頭條　톱 기사"), 17, "sans", True, OLIVE)
hl = "今晚流星雨，抬頭就能看"
p.text(975, 570, seg_prose(hl), 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, seg_prose("12月14日晚上10點極大　每小時上看150顆　月亮提早下山"), 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("今晚抬頭，看流星雨", 32)
f.byline("편집부　출처: 타이베이시립천문과학교육관 예보, 12월 초.")
f.para("雙子座流星雨今晚到極大，台北天文館預報12月14日（週一）晚上10點左右達極大，天頂每小時流星數上看150顆，是今年最後一場大型流星雨。雙子座流星雨是年度三大流星雨之一，速度中等，常常出現明亮的火流星，肉眼就能看。")
f.para("今晚最適合看流星雨：月亮大約晚上9點33分西落，整夜沒有月光干擾；到15日凌晨2時，輻射點過中天前後，數量最多。雙子座流星雨的母體是小行星3200法厄同，是少數不是彗星帶來的流星雨。")
f.para("去哪裡看？台北有雙溪、圓山、道南三座河濱公園；想看更多，就去合歡山鳶峰、墾丁龍磐、台東鹿野高台。流星雨不用望遠鏡，肉眼就能看。記得穿暖一點，帶一件外套。怎麼看流星雨，詳見第7版。")
f.gloss("오늘 밤은 쌍둥이자리 유성우 극대기, 12월 14일 밤 10시경, 시간당 최대 150개. 달은 밤 9시 33분에 지고 밤새 달빛 방해가 없어 15일 새벽 2시경 가장 많다. 모체는 소행성 3200 파에톤. 타이베이 하천 공원에서 볼 수 있고, 맨눈으로 충분하다.")
f.title("雙片連兩天上映，影廳規格也對決", 32)
f.para("《沙丘：第三部》12月15日（週二）在台灣搶先上映，《復仇者聯盟：末日崛起》12月16日（週三）接著上映，比美國早兩天。北美兩片同日12月18日對決，台灣先看得到。")
f.para("影廳規格也在對決：台灣IMAX廳檔期給了《沙丘》，《復聯5》主打迪士尼影廳認證「INFINITY VISION」，是《復仇者聯盟》系列第一次不在IMAX放映。導演丹尼・維勒納夫受訪說，對同檔對決感到失望。雙片對決詳見第3版。")
f.gloss("《듄: 파트 3》은 12월 15일 대만에, 《어벤져스: 둠스데이》는 12월 16일에 개봉해 미국보다 이틀 빠르다. 대만 IMAX관은 《듄》에, 《어벤져스 5》는 「INFINITY VISION」을 내세우며 시리즈 최초로 IMAX가 아닌 곳에서 상영한다.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, seg_title("流星雨小表　유성우 파일"), 25, "sans", True, OLIVE); yy += 56
for t in [
"極大：12月14日（一）22:00左右",
"數量：每小時上看150顆",
"月亮：約21:33西落，無月光干擾",
"最多：15日凌晨2時前後",
"母體：小行星3200法厄同",
"地點：河濱公園、合歡山、墾丁",
]:
    yy = p.para(rx + 22, yy + 24, seg_prose(t), 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, seg_title("本週大事　이번 주 소식"), 25, "sans", True, OLIVE); yy += 58
for t in [
"週一 12/14 雙子座流星雨極大22:00",
"週二 12/15 《沙丘：第三部》上映",
"週三 12/16 《復聯5》上映、勇士主場",
"週五 12/18 劉德華紅館、德國市集桃園場",
"週六 12/19 勇士主場、耶誕早餐跑",
"週日 12/20 臺北馬拉松06:30、張杰啟德",
]:
    yy = p.para(rx + 22, yy + 24, seg_prose(t), 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, seg_title("本週一詞　이번 주 단어"), 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, seg_title("「極大期」 — 유성우가 가장 많이 떨어지는 때. 쌍둥이자리 유성우는 12월 14일 밤 10시에 극대기에 이른다."), 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　빠른 퀴즈", 25)
q.ex("A2", "單選", "B", "쌍둥이자리 유성우는 12월 14일 밤 10시에 극대기에 이른다.",
"雙子座流星雨極大期是幾點？", opts=["A. 晚上9點33分", "B. 晚上10點", "C. 凌晨2點"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "시간당 최대 150개의 유성이 떨어진다.",
"雙子座流星雨每小時上看幾顆？", opts=["A. 15顆", "B. 50顆", "C. 150顆"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "《듄: 파트 3》은 12월 15일 대만에 개봉한다.",
"《沙丘：第三部》台灣哪天上映？", opts=["A. 12月15日", "B. 12月16日", "C. 12月18日"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "《어벤져스: 둠스데이》는 12월 16일에 개봉한다.",
"《復仇者聯盟：末日崛起》台灣哪天上映？", opts=["A. 12月15日", "B. 12月16日", "C. 12月18日"], size=22.5, gap=8)
q.head("標題填空　헤드라인 단어", 25)
q.ex("A2", "完成句子", "150", "시간당 최대 150개의 유성이 떨어진다.",
"雙子座流星雨每小時上看___顆。", instr="빈칸 채우기", size=22.5, gap=8)
q.ex("A2", "完成句子", "法厄同", "모체는 소행성 3200 파에톤이다.",
"雙子座流星雨的母體是小行星3200___。", instr="빈칸 채우기", size=22.5, gap=8)
q.ex("A2", "完成句子", "極大期", "12월 14일 밤 10시에 극대기에 이른다.",
"雙子座流星雨12月14日晚上10點到___。", instr="빈칸 채우기", size=22.5, gap=8)
q.ex("A2", "完成句子", "IMAX", "대만 IMAX관은 《듄》에 배정됐다.",
"台灣___廳檔期給了《沙丘》。", instr="빈칸 채우기", size=22.5, gap=8)
q.ex("A2", "完成句子", "18", "북미에서는 두 영화가 12월 18일 같은 날 맞붙는다.",
"北美兩片12月___日同日對決。", instr="빈칸 채우기", size=22.5, gap=8)
q.ex("A2", "完成句子", "2", "15일 새벽 2시경 가장 많다.",
"到15日凌晨___時，流星數量最多。", instr="빈칸 채우기", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　생활", "Lucerna", "第2版　暖冬遲到　LINE倒數　新制上路　늦은 겨울, LINE 마감, 새 제도")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("12月還穿短袖，冬天去哪了", 32)
f.para("暖冬還沒走，首波冷氣團還沒來：台灣12月初持續偏暖，白天高溫31到32度，Threads上「冬季受害者」瘋傳，12月還穿短袖。截至12月7日，台北測站還沒有出現首波大陸冷氣團。")
f.para("冷氣團的定義是台北最低溫14度以下。台灣颱風論壇說，近30年平均首波報到時間是12月8日，今年可能更晚。預報說12月14日前後有降溫訊號，但強度未必達到冷氣團標準。")
f.para("暖冬不等於一直不冷。早晚溫差大，出門要帶一件外套，洋蔥式穿法最方便。頭、肚子和腳最重要，保暖先做好。")
f.gloss("대만은 12월 초에도 계속 따뜻해 낮 최고 기온이 31~32도, 12월인데도 반소매를 입는다. 12월 7일 기준으로 타이베이에는 아직 첫 대륙 한랭기단이 오지 않았다(타이베이 최저 기온 14도 이하여야 한랭기단이다). 최근 30년 평균 첫 도착은 12월 8일, 올해는 더 늦을 수 있고 12월 14일경 기온이 내려갈 조짐이 있다.")
f.title("LINE刪帳號倒數，只綁臉書的要小心", 32)
f.para("LINE台灣9月4日公告：只連結Facebook、沒有設定電話號碼的帳號，要在台灣時間12月31日（週四）晚上11點59分前完成電話號碼設定，不然帳號會被系統刪除。貼圖、代幣、買過的東西、聊天紀錄、好友名單都救不回來。已經綁電話的用戶不受影響。")
f.para("官方提醒：綁定只在LINE App裡面操作，不要點外部連結，小心釣魚詐騙。一組電話只能綁一個帳號，幫長輩設定時，不要用自己的門號。")
f.gloss("페이스북만 연결하고 전화번호를 설정하지 않은 LINE 계정은 12월 31일 밤 11시 59분까지 전화번호 설정을 마쳐야 한다. 그렇지 않으면 계정이 삭제되고 스티커, 코인, 채팅 기록을 되찾을 수 없다. 설정은 LINE 앱 안에서만 하고, 외부 링크는 누르지 말 것.")
f.title("健康幣可以換東西了，50嵐月底漲價", 32)
f.para("衛福部推動的「健康幣」12月1日起開放兌換：累積滿1,000幣的民眾，可以在全台超過1.5萬處合作通路折抵或兌換，品項有健康食品、運動課程、藥局保健品和部立醫院自費服務。截至11月27日，約96萬人參加，其中約29.9萬人已經達到兌換門檻。")
f.para("北區50嵐門市貼出公告：12月30日（週三）起全面調整售價，大部分品項漲5元。現在北區純茶中杯35元、珍珠紅茶中杯40元、波霸奶茶中杯50元。得正9月、茶湯會11月、春水堂11月都已經漲過了。")
f.gloss("건강 코인은 12월 1일부터 교환할 수 있고, 1,000코인이 되면 대만 전역 1만 5천여 곳에서 교환할 수 있으며 약 29만 9천 명이 이미 기준을 넘었다. 북부 50란은 12월 30일부터 가격이 올라 대부분 메뉴가 NT$5 오르고, 펄 홍차 미디엄은 지금 NT$40이다.")
f.box("練習例子　연습 예시", [
("白天32°C，早晚17°C，32減17等於15度。日夜溫差15°C。珍珠紅茶中杯40元，漲5元變45元。", "serif", False, INK, 22, 1.4),
("계산해 보자: 낮과 아침·저녁은 몇 도 차이 날까? 펄 홍차는 인상 후 얼마가 될까?", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　이해했나요?", 25)
f.ex("A2", "單選", "A", "12월 초 타이베이 낮 최고 기온은 31~32도다.",
"12月初台北白天高溫幾度？", opts=["A. 31到32度", "B. 14度", "C. 17度"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "한랭기단은 타이베이 최저 기온 14도 이하일 때를 말한다.",
"首波冷氣團的定義是什麼？", opts=["A. 台北最低溫17度以下", "B. 台北最低溫14度以下", "C. 台北最低溫20度以下"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "LINE 계정 삭제 마감은 12월 31일 밤 11시 59분이다.",
"LINE刪帳號期限是哪天？", opts=["A. 12月14日", "B. 12月30日", "C. 12月31日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "페이스북만 연결하고 전화번호를 설정하지 않은 계정은 삭제된다.",
"哪一種LINE帳號會被刪除？", opts=["A. 只綁Facebook、沒綁電話", "B. 已經綁電話", "C. 沒有好友"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "건강 코인 1,000개가 되면 교환할 수 있다.",
"健康幣滿幾幣可以兌換？", opts=["A. 100幣", "B. 1,000幣", "C. 500幣"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "북부 50란은 12월 30일부터 가격이 오른다.",
"北區50嵐哪天起漲價？", opts=["A. 12月14日", "B. 12月1日", "C. 12月30日"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　빈칸 채우기", 25)
f.ex("A2", "完成句子", "短袖", "12월 초 타이베이 낮 기온은 31~32도로 아직 반소매를 입는다.",
"12月還穿___，冬天去哪了？", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("A2", "完成句子", "14", "한랭기단은 타이베이 최저 기온 14도 이하일 때를 말한다.",
"冷氣團的定義是台北最低溫___度以下。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("A2", "完成句子", "31", "LINE 계정 삭제 마감은 12월 31일이다.",
"LINE刪帳號期限是12月___日。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("A2", "完成句子", "電話", "페이스북만 연결하고 전화번호를 설정하지 않은 계정은 삭제된다.",
"只綁Facebook、沒綁___的帳號會被刪除。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("A2", "完成句子", "1,000", "건강 코인 1,000개가 되면 교환할 수 있다.",
"健康幣滿___幣可以兌換。", instr="빈칸 채우기", size=22.5, gap=8)
f.ex("A2", "完成句子", "5", "50란 대부분 메뉴가 NT$5 오른다.",
"50嵐大部分品項漲___元。", instr="빈칸 채우기", size=22.5, gap=8)
f.head("算一算　계산해 보기", 25)
f.ex("A2", "單選", "B", "32 빼기 17은 15다.",
"白天32°C，早晚17°C，溫差幾度？", opts=["A. 10°C", "B. 15°C", "C. 12°C"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "40 더하기 5는 45다.",
"珍珠紅茶中杯40元，漲5元後變幾元？", opts=["A. 45元", "B. 50元", "C. 35元"], size=22.5, gap=8)
f.match_set("A2", "配對",
["暖冬", "冷氣團", "健康幣", "50嵐"],
["12月還穿短袖，白天31到32度", "台北最低溫14度以下，首波還沒來", "滿1,000幣可以兌換，12月1日起", "北區12月30日起漲價，大部分漲5元"],
["a", "b", "c", "d"],
["난동 — 12월인데도 반소매, 낮 기온 31~32도.",
"한랭기단 — 타이베이 최저 기온 14도 이하, 첫 기단은 아직 오지 않았다.",
"건강 코인 — 1,000개가 되면 교환할 수 있다, 12월 1일부터.",
"50란 — 북부 12월 30일부터 인상, 대부분 NT$5 오른다."],
instr="짝짓기")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，早晚溫差大，出門記得帶外套（資料照片）。天冷了，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, seg_title("事實框　이번 주 사실"), 24, "sans", True, OLIVE); yy += 56
for t in [
"暖冬：12月初白天31到32°C",
"冷氣團：台北最低溫14°C以下才算",
"首波：近30年平均12月8日報到",
"LINE：12月31日23:59前綁電話",
"健康幣：滿1,000幣，逾1.5萬處兌換",
]:
    yy = p.para(rx + 22, yy + 24, seg_prose(t), 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, seg_title("你呢？　여러분은요?"), 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, seg_prose("12月還穿短袖，你覺得暖冬好還是不好？LINE帳號綁電話了嗎？寫信告訴我們，來信請見第7版讀者園地。"), 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, seg_title("따뜻한 겨울이 좋나, 나쁘나? LINE 전화번호 연결했나? 적어서 보내 줘."), 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 480, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, seg_title("本週天氣　이번 주 날씨"), 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, seg_prose("中央氣象署一週預報：12月14–15日鋒面通過、東北季風增強，北部轉涼有雨；16日季風減弱、天氣最穩定；17–18日水氣再增；19日下半天另一波鋒面到，20日最冷，北部低溫下探14度以下，可能成為入冬首波大陸冷氣團。"), 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, seg_title("The CWA weekly forecast: a front and a stronger north-east monsoon cool the north on Dec 14–15; Dec 16 is the most stable day; moisture returns Dec 17–18; another front arrives late on Dec 19, and Dec 20 is the coldest day, with northern lows below 14°C — possibly the season's first cold air mass."), 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
