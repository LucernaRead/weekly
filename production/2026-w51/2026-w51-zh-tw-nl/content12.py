# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8, issue week Mon 2026-12-14 to Sun 2026-12-20.
# All target text written natively for the Taiwan / Hong Kong ecosystem.
# W50 promises honoured: German market Taoyuan Dec 18-20 (P3),
# HBL playoffs Hsinchu Dec 14-27 (P4), Taichung Christmas Carnival
# Dec 14-Jan 3 (P3), readers' letters + best P8 writing (P7 disclosure,
# rolls to VOL.9 — no real letter arrived by press time).
# P2 weather box filled 2026-12-15: qualitative CWA weekly outlook, no daily numbers.
# No international politics; no Chinese domestic politics.
# Explanation layer in Traditional Chinese (this core's reader language).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.8　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAIWAN EN HONGKONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月14日至12月20日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.8　流星雨　雙片對決　馬拉松", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "TEKST IN HET CHINEES (TRADITIONEEL)　UITLEG IN HET NEDERLANDS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "Het hoofdverhaal　THE BIG STORY", 17, "sans", True, OLIVE)
hl = "今晚流星雨，抬頭就能看"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "12月14日晚上10點極大　每小時上看150顆　月亮提早下山", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("今晚抬頭，看流星雨", 32)
f.byline("本報訊　資料來源：台北市立天文科學教育館預報，12月初")
f.para("雙子座流星雨今晚到極大，台北天文館預報12月14日（週一）晚上10點左右達極大，天頂每小時流星數上看150顆，是今年最後一場大型流星雨。雙子座流星雨是年度三大流星雨之一，速度中等，常常出現明亮的火流星，肉眼就能看。")
f.para("今晚最適合看流星雨：月亮大約晚上9點33分西落，整夜沒有月光干擾；到15日凌晨2時，輻射點過中天前後，數量最多。雙子座流星雨的母體是小行星3200法厄同，是少數不是彗星帶來的流星雨。")
f.para("去哪裡看？台北有雙溪、圓山、道南三座河濱公園；想看更多，就去合歡山鳶峰、墾丁龍磐、台東鹿野高台。流星雨不用望遠鏡，肉眼就能看。記得穿暖一點，帶一件外套。怎麼看流星雨，詳見第7版。")
f.gloss("Vanavond bereiken de Geminiden hun maximum: rond 22.00 uur op 14 december, tot 150 meteoren per uur. De maan gaat rond 21.33 uur onder, dus geen maanlicht de hele nacht; rond 02.00 uur op de 15e zijn er de meeste. De moeder is planetoïde 3200 Phaethon. Te zien vanuit de parken langs de rivier in Taipei, met het blote oog.")
f.title("雙片連兩天上映，影廳規格也對決", 32)
f.para("《沙丘：第三部》12月15日（週二）在台灣搶先上映，《復仇者聯盟：末日崛起》12月16日（週三）接著上映，比美國早兩天。北美兩片同日12月18日對決，台灣先看得到。")
f.para("影廳規格也在對決：台灣IMAX廳檔期給了《沙丘》，《復聯5》主打迪士尼影廳認證「INFINITY VISION」，是《復仇者聯盟》系列第一次不在IMAX放映。導演丹尼・維勒納夫受訪說，對同檔對決感到失望。雙片對決詳見第3版。")
f.gloss("《沙丘：第三部》 gaat op 15 december in première in Taiwan, 《復仇者聯盟：末日崛起》 op 16 december — twee dagen eerder dan in de VS. De Taiwanese IMAX-zalen zijn voor 《沙丘》; 《復聯5》 zet in op 「INFINITY VISION」 van Disney, de eerste keer dat de reeks niet in IMAX draait.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Meteorenzwerm　Meteor file", 25, "sans", True, OLIVE); yy += 56
for t in [
"極大：12月14日（一）22:00左右",
"數量：每小時上看150顆",
"月亮：約21:33西落，無月光干擾",
"最多：15日凌晨2時前後",
"母體：小行星3200法厄同",
"地點：河濱公園、合歡山、墾丁",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "Feiten van de week　This week", 25, "sans", True, OLIVE); yy += 58
for t in [
"週一 12/14 雙子座流星雨極大22:00",
"週二 12/15 《沙丘：第三部》上映",
"週三 12/16 《復聯5》上映、勇士主場",
"週五 12/18 劉德華紅館、德國市集桃園場",
"週六 12/19 勇士主場、耶誕早餐跑",
"週日 12/20 臺北馬拉松06:30、張杰啟德",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "Woord　Word of the week", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「極大期」 — de periode met de meeste meteoren. De Geminiden bereiken hun maximum op 14 december om 22.00 uur.", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("Snelle quiz　Quick quiz", 25)
q.ex("A2", "單選", "B", "Maximum Geminiden: 14 dec 22.00 uur.",
"雙子座流星雨極大期是幾點？", opts=["A. 晚上9點33分", "B. 晚上10點", "C. 凌晨2點"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "Tot 150 meteoren per uur.",
"雙子座流星雨每小時上看幾顆？", opts=["A. 15顆", "B. 50顆", "C. 150顆"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "《沙丘：第三部》 gaat op 15 december in première in Taiwan.",
"《沙丘：第三部》台灣哪天上映？", opts=["A. 12月15日", "B. 12月16日", "C. 12月18日"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "《復仇者聯盟：末日崛起》 gaat op 16 december in première.",
"《復仇者聯盟：末日崛起》台灣哪天上映？", opts=["A. 12月15日", "B. 12月16日", "C. 12月18日"], size=22.5, gap=8)
q.head("Koppenwoorden　Headline words", 25)
q.ex("A2", "完成句子", "150", "Tot 150 meteoren per uur.",
"雙子座流星雨每小時上看___顆。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "法厄同", "De moeder is planetoïde 3200 Phaethon.",
"雙子座流星雨的母體是小行星3200___。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "極大期", "Het maximum is op 14 december om 22.00 uur.",
"雙子座流星雨12月14日晚上10點到___。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "IMAX", "De Taiwanese IMAX-zalen zijn voor 《沙丘》.",
"台灣___廳檔期給了《沙丘》。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "18", "Beide films in Noord-Amerika op 18 dec in première.",
"北美兩片12月___日同日對決。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "2", "Rond 02.00 uur op de 15e zijn er de meeste.",
"到15日凌晨___時，流星數量最多。", instr="Invullen", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("Leven　Life", "Lucerna", "Pagina 2　De warme winter komt maar niet　LINE telt af　Nieuwe regels van kracht　A warm winter, a LINE deadline and new rules")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("12月還穿短袖，冬天去哪了", 32)
f.para("暖冬還沒走，首波冷氣團還沒來：台灣12月初持續偏暖，白天高溫31到32度，Threads上「冬季受害者」瘋傳，12月還穿短袖。截至12月7日，台北測站還沒有出現首波大陸冷氣團。")
f.para("冷氣團的定義是台北最低溫14度以下。台灣颱風論壇說，近30年平均首波報到時間是12月8日，今年可能更晚。預報說12月14日前後有降溫訊號，但強度未必達到冷氣團標準。")
f.para("暖冬不等於一直不冷。早晚溫差大，出門要帶一件外套，洋蔥式穿法最方便。頭、肚子和腳最重要，保暖先做好。")
f.gloss("Begin december blijft het warm in Taiwan: overdag 31 tot 32 °C, en in december draag je nog een T-shirt. Tot 7 december is er in Taipei nog geen eerste koufront van het vasteland geweest (dat telt pas bij een minimum onder 14 °C). Gemiddeld komt het eerste front in 30 jaar op 8 december; dit jaar misschien later, met rond 14 december een signaal van afkoeling.")
f.title("LINE刪帳號倒數，只綁臉書的要小心", 32)
f.para("LINE台灣9月4日公告：只連結Facebook、沒有設定電話號碼的帳號，要在台灣時間12月31日（週四）晚上11點59分前完成電話號碼設定，不然帳號會被系統刪除。貼圖、代幣、買過的東西、聊天紀錄、好友名單都救不回來。已經綁電話的用戶不受影響。")
f.para("官方提醒：綁定只在LINE App裡面操作，不要點外部連結，小心釣魚詐騙。一組電話只能綁一個帳號，幫長輩設定時，不要用自己的門號。")
f.gloss("Een LINE-account die alleen aan Facebook is gekoppeld, zonder telefoonnummer, moet vóór 31 december 23.59 uur een telefoonnummer instellen, anders wordt het account verwijderd: stickers, munten en chatgeschiedenis zijn dan niet meer te redden. Koppelen doe je alleen in de LINE-app; klik niet op links van buitenaf.")
f.title("健康幣可以換東西了，50嵐月底漲價", 32)
f.para("衛福部推動的「健康幣」12月1日起開放兌換：累積滿1,000幣的民眾，可以在全台超過1.5萬處合作通路折抵或兌換，品項有健康食品、運動課程、藥局保健品和部立醫院自費服務。截至11月27日，約96萬人參加，其中約29.9萬人已經達到兌換門檻。")
f.para("北區50嵐門市貼出公告：12月30日（週三）起全面調整售價，大部分品項漲5元。現在北區純茶中杯35元、珍珠紅茶中杯40元、波霸奶茶中杯50元。得正9月、茶湯會11月、春水堂11月都已經漲過了。")
f.gloss("Vanaf 1 december kun je 健康幣 inwisselen: vanaf 1.000 munten bij meer dan 15.000 verkooppunten in heel Taiwan; ongeveer 299.000 mensen hebben de drempel al gehaald. 50嵐 in het noorden verhoogt de prijzen vanaf 30 december: de meeste producten worden 5 dollar duurder; een medium bubble tea met zwarte thee kost nu 40 dollar.")
f.box("Oefenvoorbeeld　Practice example", [
("白天32°C，早晚17°C，32減17等於15度。日夜溫差15°C。珍珠紅茶中杯40元，漲5元變45元。", "serif", False, INK, 22, 1.4),
("Reken uit: hoeveel graden verschil is er tussen overdag en 's ochtends/'s avonds? Hoeveel kost de bubble tea met zwarte thee na de prijsverhoging?", "sans", False, GREY, 19.5, 1.35),
])
f.head("Begrepen?　Did you get it?", 25)
f.ex("A2", "單選", "A", "Begin december is het overdag in Taipei 31 tot 32 °C.",
"12月初台北白天高溫幾度？", opts=["A. 31到32度", "B. 14度", "C. 17度"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Een koufront telt pas bij een minimum onder 14 °C in Taipei.",
"首波冷氣團的定義是什麼？", opts=["A. 台北最低溫17度以下", "B. 台北最低溫14度以下", "C. 台北最低溫20度以下"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "De deadline voor LINE is 31 december om 23.59 uur.",
"LINE刪帳號期限是哪天？", opts=["A. 12月14日", "B. 12月30日", "C. 12月31日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Alleen Facebook, geen telefoonnummer: account wordt verwijderd.",
"哪一種LINE帳號會被刪除？", opts=["A. 只綁Facebook、沒綁電話", "B. 已經綁電話", "C. 沒有好友"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Vanaf 1.000 健康幣 kun je inwisselen.",
"健康幣滿幾幣可以兌換？", opts=["A. 100幣", "B. 1,000幣", "C. 500幣"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "50嵐 in het noorden verhoogt de prijzen vanaf 30 december.",
"北區50嵐哪天起漲價？", opts=["A. 12月14日", "B. 12月1日", "C. 12月30日"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("Invullen　Fill in", 25)
f.ex("A2", "完成句子", "短袖", "Begin dec overdag 31–32 °C, nog T-shirtweer.",
"12月還穿___，冬天去哪了？", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "14", "Een koufront telt pas bij een minimum onder 14 °C in Taipei.",
"冷氣團的定義是台北最低溫___度以下。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "31", "De deadline voor LINE is 31 december.",
"LINE刪帳號期限是12月___日。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "電話", "Alleen Facebook, geen telefoonnummer: account wordt verwijderd.",
"只綁Facebook、沒綁___的帳號會被刪除。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "1,000", "Vanaf 1.000 健康幣 kun je inwisselen.",
"健康幣滿___幣可以兌換。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "5", "De meeste producten van 50嵐 worden 5 dollar duurder.",
"50嵐大部分品項漲___元。", instr="Invullen", size=22.5, gap=8)
f.head("Reken uit　Work it out", 25)
f.ex("A2", "單選", "B", "32 min 17 is 15.",
"白天32°C，早晚17°C，溫差幾度？", opts=["A. 10°C", "B. 15°C", "C. 12°C"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "40 plus 5 is 45.",
"珍珠紅茶中杯40元，漲5元後變幾元？", opts=["A. 45元", "B. 50元", "C. 35元"], size=22.5, gap=8)
f.match_set("A2", "配對",
["暖冬", "冷氣團", "健康幣", "50嵐"],
["12月還穿短袖，白天31到32度", "台北最低溫14度以下，首波還沒來", "滿1,000幣可以兌換，12月1日起", "北區12月30日起漲價，大部分漲5元"],
["a", "b", "c", "d"],
["暖冬 — nog een T-shirt in december, overdag 31 tot 32 °C.",
"冷氣團 — Taipei onder 14 °C; eerste front nog niet.",
"健康幣 — inwisselen vanaf 1.000 munten, sinds 1 december.",
"50嵐 — noorden: +5 dollar vanaf 30 dec."],
instr="Combineren")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，早晚溫差大，出門記得帶外套（資料照片）。天冷了，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Feitenkader　This week's facts", 24, "sans", True, OLIVE); yy += 56
for t in [
"暖冬：12月初白天31到32°C",
"冷氣團：台北最低溫14°C以下才算",
"首波：近30年平均12月8日報到",
"LINE：12月31日23:59前綁電話",
"健康幣：滿1,000幣，逾1.5萬處兌換",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "En jij?　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "12月還穿短袖，你覺得暖冬好還是不好？LINE帳號綁電話了嗎？寫信告訴我們，來信請見第7版讀者園地。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Warme winter: goed of niet? LINE al gekoppeld? Schrijf het ons!", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 480, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "Weer　Weather", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "中央氣象署一週預報：12月14–15日鋒面通過、東北季風增強，北部轉涼有雨；16日季風減弱、天氣最穩定；17–18日水氣再增；19日下半天另一波鋒面到，20日最冷，北部低溫下探14度以下，可能成為入冬首波大陸冷氣團。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Weekbericht van het CWA: een front en een sterkere noordoostmoesson koelen het noorden op 14–15 december; 16 december is het stabielst; op 17–18 december keert vocht terug; op 19 december laat komt een nieuw front en 20 december is het koudst, met minima in het noorden onder 14 °C — mogelijk de eerste koude luchtmassa van het seizoen.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
