# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6, issue week Mon 2026-11-30 to Sun 2026-12-06.
# All target text written natively for the Taiwan / Hong Kong ecosystem.
# W48 promises honoured: full Golden Horse 63 winners' list (P1 lead + P3),
# winners' films in cinemas (P3), Christmas markets and concerts (P2/P5),
# readers' letters disclosure (rolls to VOL.7).
# Filled 2026-12-13: Dec 5 concert-night live reports (P5),
# TPBL Dec 2/4/5-6 results (P4), early-December weather forecast (P2).
# No international politics; no Chinese domestic politics.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.6　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAIWAN EN HONGKONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年11月30日至12月6日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.6　金馬獎　演唱會　聖誕", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　荷蘭語講解 — Tekst in traditioneel Chinees met uitleg in het Nederlands, voor Nederlandstalige lezers", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　HOOFDVERHAAL", 17, "sans", True, OLIVE)
hl = "金馬63完整名單出爐"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "11月22日台北流行音樂中心　《善男信女》最佳劇情片　《雙囍》《功夫》各3獎", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("金馬獎得獎名單出爐！", 32)
f.byline("Redactie　Bron: winnaarslijst van het Uitvoerend Comité van de Golden Horse, 22 nov.")
f.para("第63屆金馬獎頒獎典禮在11月22日（週日）晚上舉行，地點在台北流行音樂中心，主題是「再見江湖」，主持人是香港演員柯煒林。《善男信女》奪得最佳劇情片，最佳導演是許承傑，最佳男主角是劉冠廷，最佳女主角是袁澧林，兩人都是第一次奪得最佳男女主角。")
f.para("《雙囍》和《功夫》各得3個獎，是本屆得獎最多的兩部片；《善男信女》《黑潮》《滄海琴聲》《狂忘警探》各得2個獎。香港電影一共得了6個獎，是相隔18年之後，再有香港電影奪得最佳劇情片。典禮全台有超過500萬人次收看，金馬官方社群在15小時內有超過730萬次觀看與觸及。")
f.para("得獎片陸續進戲院：《善男信女》11月20日已經在台灣上映，現正熱映中；《雙囍》可以在Netflix收看，《女孩》可以在LINE TV收看。得獎片見第3版。")
f.gloss("De 63e Golden Horse Awards vonden plaats op zondag 22 nov. in het Taipei Music Center, met als thema 「再見江湖」 (Farewell, Jianghu), gepresenteerd door Will Or. 《善男信女》 (We Are Born Good) won de beste film; Hsu Cheng-chieh won de beste regie, Liu Kuan-ting de beste acteur en Angela Yuen de beste actrice — beiden voor het eerst beste hoofdrolspeler. 《雙囍》 en 《功夫》 leidden met elk 3 prijzen; Hongkongse films wonnen er 6 in totaal. Meer dan 5 miljoen mensen keken in heel Taiwan.")
f.title("阿信第一次開個人演唱會", 32)
f.para("五月天主唱阿信12月6日（週日）晚上7點，在台北小巨蛋開個人演唱會，名字叫《ASHIN LIVE 阿信．創作現場｜不見不散》。阿信出道至今已經創作超過246首歌，包括寫給自己的歌，也包括寫給別人的歌。門票11月25日中午12點06分開賣，票價800元到4,500元。")
f.para("12月5日（週六）晚上，台北和香港同一晚有四場大秀：劉若英在小巨蛋、JANNABI在北流、Stray Kids在啟德、RubberBand在西九。12月5日是本週最密的一天，詳見第5版。")
f.gloss("Mayday-zanger Ashin geeft zijn eerste soloconcert op zondag 6 dec. om 19:00 in de Taipei Arena. Hij heeft meer dan 246 liedjes geschreven in zijn carrière — voor Mayday en voor andere zangers. Kaarten gingen op 25 nov. om 12:06 in de verkoop, NT$800–4.500. Op zaterdag 5 dec. zijn er vier grote shows op dezelfde avond in Taipei en Hongkong — zie pagina 5.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "金馬得獎小表　Winnaarslijst", 25, "sans", True, OLIVE); yy += 56
for t in [
"最佳劇情片：《善男信女》",
"最佳導演：許承傑／《雙囍》",
"最佳男主角：劉冠廷／《雙囍》",
"最佳女主角：袁澧林／《第四幕》",
"最佳新導演：舒淇／《女孩》",
"最佳動畫片：《滄海琴聲》",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "本週大事　Deze week", 25, "sans", True, OLIVE); yy += 58
for t in [
"週一 11/30 新北耶誕城繼續亮燈",
"週三 12/2 TPBL國王主場",
"週四 12/3 台北耶誕愛無限開幕",
"週五 12/4 德國市集、Clockenflap開幕",
"週六 12/5 閱讀節、開唱夜、迪士尼音樂會",
"週日 12/6 阿信小巨蛋、足球輔大主場",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週一詞　Woord van de week", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「首封」 — voor het eerst een grote prijs winnen. 劉冠廷首封影帝，袁澧林首封影后。", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　Snelle quiz", 25)
q.ex("A2", "單選", "B", "Beste film is 《善男信女》.",
"金馬獎最佳劇情片是哪一部？", opts=["A. 《雙囍》", "B. 《善男信女》", "C. 《女孩》"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Beste acteur is Liu Kuan-ting.",
"最佳男主角是誰？", opts=["A. 劉冠廷", "B. 許承傑", "C. 舒淇"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "《雙囍》 en 《功夫》 wonnen elk 3 prijzen.",
"《雙囍》和《功夫》各得了幾個獎？", opts=["A. 2個", "B. 3個", "C. 4個"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Het soloconcert van Ashin is op zondag 6 dec.",
"阿信個人演唱會在哪天？", opts=["A. 12月6日", "B. 12月5日", "C. 11月25日"], size=22.5, gap=8)
q.head("標題填空　Koppenwoorden", 25)
q.ex("A2", "完成句子", "善男信女", "Beste film is 《善男信女》.",
"最佳劇情片是《___》。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "劉冠廷", "Beste acteur is Liu Kuan-ting.",
"最佳男主角是___。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "袁澧林", "Beste actrice is Angela Yuen.",
"最佳女主角是___。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "舒淇", "Beste nieuwe regisseur is Shu Qi.",
"最佳新導演是___。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "演唱會", "Ashin geeft zijn eerste soloconcert.",
"阿信第一次開個人___。", instr="Invullen", size=22.5, gap=8)
q.ex("A2", "完成句子", "首封", "De winnaars voor het eerst zijn 首封.",
"劉冠廷第一次拿影帝，叫___影帝。", instr="Invullen", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Leven", "Lucerna", "第2版　冬天來了　德國市集　台北耶誕　De winter is er, de Duitse markt en Taipei-kerstmis")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("冬天真的來了", 32)
f.para("11月22日（週日）清晨，平地最低溫6.6°C，出現在新竹縣關西鎮；高山上更冷，台中武陵只有0.1°C，南投奇萊稜線0.2°C。11月23日到29日那一週，又有兩波東北季風，先濕冷，後轉乾冷，低溫大約16到21°C。")
f.para("天氣越來越冷，保暖要先做好：頭、脖子和腳最重要。晚上可以用溫熱水泡腳10到15分鐘，讓身體暖起來，也比較好睡覺。早晚溫差大，外套要隨身帶，出門也要記得帶傘。12月初的天氣，氣象署11月28日已發布預報，請見右邊的回顧框。")
f.gloss("De winter is aangebroken: op de ochtend van zondag 22 nov. was de laagste temperatuur in het laagland 6,6 °C in Guanxi in Hsinchu; in de hooggebergten daalde hij tot 0,1 °C in Wuling. In de week van 23 tot 29 nov. volgden nog twee noordoostmoessonstoten, met minima rond 16–21 °C. Houd hoofd, nek en voeten warm; een warm voetenbad van 10 tot 15 minuten helpt bij het inslapen.")
f.title("德國聖誕市集新北場，12月4日開幕", 32)
f.para("德國聖誕市集連續第七年在台舉辦，新北場12月4日（週五）到6日（週日）在市民廣場，4日、5日上午11點到晚上10點，6日上午11點到晚上9點。有德國香腸、豬腳、聖誕史多倫、德國啤酒和熱紅酒，還有德國商品和舞台活動。台北場12月11日到13日在圓山花博公園，桃園場12月18日到20日。")
f.para("台北耶誕季三線齊開：臺北耶誕愛無限12月3日（週四）到明年1月1日，在新生南路和大安森林公園一帶；繽紛耶誕玩台北12月4日（週五）到明年1月3日，在信義區，15家百貨一起亮燈；公館聖誕季12月5日（週六）到12月31日，在台北自來水園區。")
f.gloss("De Duitse kerstmarkt keert voor het zevende jaar terug naar Taiwan: de stop in New Taipei loopt van 4 tot 6 dec. op het Civic Plaza, met Duitse worsten, varkensschenkel, stollen, bier en hete glühwein. Het kerstseizoen van Taipei opent op drie fronten: Taipei Christmas Unlimited van 3 dec. tot 1 jan., de kerstlichten van Xinyi van 4 dec. tot 3 jan. en het kerstseizoen van Gongguan vanaf 5 dec.")
f.title("新北耶誕城本週續亮，演唱會下週登場", 32)
f.para("新北歡樂耶誕城展到12月27日，一共45天，今年第一次和卡娜赫拉的小動物聯名，市民廣場有巨型熱氣球主燈，還串聯新北7處燈區。每天下午5點30分到晚上11點亮燈，主燈秀每半小時一次，每次5分鐘。")
f.para("「萌幻巨星耶誕演唱會」12月12日（週六）、13日（週日）晚上6點到10點在市民廣場，卡司還沒公布。本週先去逛市集、看主燈秀，演唱會留到下週。")
f.gloss("New Taipei Christmasland gaat door tot 27 dec. — 45 dagen — met de Little Animals van Kanahei in de hoofdrol, een groot hoofdlicht in de vorm van een luchtballon en zeven bijbehorende lichtzones. De lichten branden elke dag van 17:30 tot 23:00, de hoofdshow elk halfuur gedurende 5 minuten. Het sterrenconcert komt op 12 en 13 dec.; de bezetting is nog niet bekend.")
f.box("練習例子　Oefenvoorbeeld", [
("新北耶誕城11月13日開城，展到12月27日。11月13日到30日是18天，12月有27天，18加27等於45，一共45天。", "serif", False, INK, 22, 1.4),
("Rekenoefening: van 13 tot 30 nov. is 18 dagen, plus 27 in december = 45 dagen in totaal.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Begrepen?", 25)
f.ex("A2", "單選", "A", "De laagste temperatuur in het laagland was in Guanxi in Hsinchu.",
"11月22日清晨，平地最低溫出現在哪裡？", opts=["A. 新竹關西", "B. 台中武陵", "C. 南投奇萊"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "De laagste temperatuur in het laagland was 6,6 °C.",
"平地最低溫是幾度？", opts=["A. 6.6°C", "B. 0.1°C", "C. 16°C"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "De markt in New Taipei loopt van 4 tot 6 dec.",
"德國聖誕市集新北場在哪幾天？", opts=["A. 12月11到13日", "B. 12月4到6日", "C. 12月18到20日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Taipei Christmas Unlimited opent op 3 dec.",
"台北耶誕愛無限從哪天開始？", opts=["A. 12月3日", "B. 12月4日", "C. 12月5日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "De hoofdlichtshow duurt elke keer 5 minuten.",
"新北耶誕城主燈秀每次幾分鐘？", opts=["A. 5分鐘", "B. 30分鐘", "C. 1小時"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "De lichten branden elke dag van 17:30 tot 23:00.",
"耶誕城亮燈時間是？", opts=["A. 17:30到23:00", "B. 11:00到22:00", "C. 10:00到17:00"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Invullen", 25)
f.ex("A2", "完成句子", "關西", "De laagste temperatuur in het laagland was in Guanxi.",
"11月22日，平地最低溫出現在新竹___。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "保暖", "Kleed je warm als de winter dieper wordt.",
"天氣越來越冷，要注意___。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "熱紅酒", "Glühwein op de Duitse markt.",
"德國市集有熱___可以喝。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "耶誕", "Taipei Christmas Unlimited opent op 3 dec.",
"台北___愛無限12月3日開幕。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "主燈秀", "De hoofdlichtshow herhaalt zich elk halfuur.",
"耶誕城的___每半小時一次。", instr="Invullen", size=22.5, gap=8)
f.ex("A2", "完成句子", "演唱會", "Het sterrenconcert is op 12 en 13 dec.",
"新北耶誕城巨星___12月12日、13日登場。", instr="Invullen", size=22.5, gap=8)
f.head("算一算　Reken uit", 25)
f.ex("A2", "單選", "B", "Van 13 tot 30 nov. is 18 dagen, plus 27 in december = 45.",
"耶誕城11月13日到12月27日，一共幾天？", opts=["A. 44天", "B. 45天", "C. 46天"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Van 17:30 tot 23:00 elk halfuur, in totaal 12 keer.",
"主燈秀17:30到23:00，每半小時一次，一共幾場？", opts=["A. 10場", "B. 12場", "C. 11場"], size=22.5, gap=8)
f.match_set("A2", "配對",
["關西", "主燈秀", "德國市集", "耶誕城"],
["11月22日清晨平地最冷的地方", "每半小時一次的燈光表演", "12月4到6日在市民廣場", "11月13日到12月27日亮燈"],
["a", "b", "c", "d"],
["關西 — Guanxi, waar de laagste temperatuur in het laagland werd gemeten.",
"主燈秀 — de hoofdlichtshow.",
"德國市集 — de Duitse kerstmarkt.",
"耶誕城 — New Taipei Christmasland."],
instr="Combineren")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，雨天出門記得帶傘（資料照片）。天冷了，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　Feiten van de week", 24, "sans", True, OLIVE); yy += 56
for t in [
"最低溫：11月22日清晨，關西6.6°C",
"保暖：頭、脖子、腳最重要；泡腳10到15分鐘",
"德國市集：12月4日到6日，市民廣場",
"耶誕城：11月13日到12月27日，一共45天",
"主燈秀：每天17:30到23:00，每半小時一次",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "你呢？　En jij?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "天氣變冷了，你怎麼保暖？德國市集你最想吃什麼？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Hoe blijf je warm als het kouder wordt? Wat zou je het liefst eten op de Duitse markt?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 300, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "12月初天氣　Weer", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "氣象署11月28日預報：11月29日到12月5日大多多雲到晴，台東、恆春零星雨；30日起回暖，12月2日後白天26到29度。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Verwachting 28 nov.: 29 nov.–5 dec. bewolkt tot zonnig, buien alleen in Taitung/Hengchun; vanaf 30 nov. warmer, vanaf 2 dec. overdag 26–29 °C.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
