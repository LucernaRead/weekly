# -*- coding: utf-8 -*-
# W53 zh-tw core, VOL.10: P3 culture, P4 sport.
# P3: two cities of fireworks + New Taipei 1314 + WinterFest closing.
# P4: pro basketball New Year weekend; W52 follow-up box (results TO-FILL).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Cultuur", "Lucerna", "第3版　雙城煙火　新北1314　冬日小鎮收官　Vuurwerk in twee steden")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("最長的煙火不在台北", 32)
f.para("跨年夜全台各地同步開唱，煙火秒數一場比一場長：高雄義大999秒、劍湖山888秒加600架無人機、屏東東港540秒，新北跨河煙火794秒，台北101反而只有360秒。最長的煙火不在首都，這是今年跨年夜的反直覺事實。")
f.para("卡司也分工：台北有A-Lin和YENA，台東有圭賢和告五人，台南有頌樂和玖壹壹，台中有周湯豪和美秀集團，高雄有日本樂團FLOW。20場指標晚會，選一場離家最近的。")
f.gloss("Het langste vuurwerk is niet in de hoofdstad: E-Da in Kaohsiung schiet 999 seconden, Janfusun 888 plus 600 drones, Donggang 540, Nieuw-Taipei 794, Taipei 101 slechts 360.")
f.title("新北1314，提早三個半小時跨年", 32)
f.para("第6屆「閃耀新北1314跨河煙火」12月31日晚上8點27分施放13分14秒，主題「仰望・河口的那道光」，展演範圍逾2公里，結合淡江大橋通車後的河口景致。1314諧音「一生一世」，20點27分對應2027年，數字全是祝福。")
f.para("下午4點起淡水金色水岸廣場有市集與舞台演出，紙風車劇團、YOYO家族、江美琪、范逸臣接力，淡水、八里雙岸有十大觀賞點。親子家庭看完煙火，還來得及回家睡覺。")
f.gloss("Nieuw-Taipei schiet om 20.27 uur 13 minuten en 14 seconden: 1314 klinkt als een leven lang samen, 20.27 verwijst naar 2027. Gezinnen hoeven niet op te blijven.")
f.title("兩座城市的煙火，兩種看法", 32)
f.para("台北101是高樓外牆的音樂煙火，主秀約360秒、五大章節〈啟航未來〉〈幸福在歌唱〉〈愛越滾越大〉〈島嶼心跳〉〈熱情不夜〉，A-Lin配唱，站在信義區抬頭看。香港是整片海港的煙花音樂匯演，15分鐘、逾五萬枚、躉船聯同多艘浮船共23艘船隻前後雙層，橫跨1.3公里，站在海濱看。")
f.para("香港兩岸設八大推薦觀賞位置，同步播放配樂；歌手在文化中心觀景台舞台獻唱，經電視與網上直播。會展外牆有巨型倒數時鐘，中環和尖沙咀有光影倒數。一邊是高樓，一邊是海港。")
f.gloss("Taipei 101 is een show op de torengevel, 360 seconden in vijf hoofdstukken. Hongkong is een havenshow: 15 minuten vanaf in totaal 23 vaartuigen, bakken met pontons, over 1,3 km, te zien vanaf acht aanbevolen plekken aan het water.")
f.title("冬日小鎮分批熄燈，銅鑼灣先收官", 32)
f.para("香港冬日小鎮在新年週分批收官：銅鑼灣利園區1月3日（週日）最後一天，中環皇后像廣場和尖沙咀文化中心光影到1月5日。跨年夜當晚尖沙咀光影因倒數暫停，中環小鎮延長到隔天凌晨1點半。")
f.para("中環22公尺高的戶外聖誕樹還在，銅鑼灣40公尺長的戶外精靈酒吧只到1月3日。聖誕燈海最後機會，打卡的人要先排順序：先銅鑼灣，再中環。")
f.gloss("WinterFest sluit in etappes: Causeway Bay eindigt op 3 jan, Central en Tsim Sha Tsui lopen tot 5 jan. Op oudejaarsavond blijft Central open tot 1.30 uur.")
f.title("跨年晚會，市府廣場唱到凌晨一點", 32)
f.para("台北市政府跨年晚會12月31日晚上7點到隔天凌晨1點，卡司含A-Lin、YENA、盧廣仲、5566、八三夭。午夜101煙火之後，晚會再唱一小時，散場人潮和北捷42小時不收班接在一起。")
f.gloss("Het oudejaarsconcert in Taipei loopt van 19.00 tot 1.00 uur op het plein bij het stadhuis; na het vuurwerk komt de uitstroom samen met de nachtmetro.")
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("讀懂了嗎？　Begrepen?", 25)
f.ex("A2", "單選", "C", "E-Da schiet 999 seconden, het langst.",
"全台最長的跨年煙火在哪裡？", opts=["A. 台北101", "B. 新北河口", "C. 高雄義大"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "1314 klinkt als een leven lang samen.",
"「1314」諧音是什麼意思？", opts=["A. 一生一世", "B. 一路順風", "C. 一元復始"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Havenshow: in totaal 23 vaartuigen.",
"香港維港煙花一共用幾艘船隻？", opts=["A. 8艘", "B. 23艘", "C. 101艘"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Show van 101 heeft vijf hoofdstukken.",
"台北101煙火有幾大章節？", opts=["A. 三大章節", "B. 四大章節", "C. 五大章節"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Causeway Bay eindigt op 3 jan.",
"冬日小鎮銅鑼灣區哪天收官？", opts=["A. 1月3日", "B. 1月5日", "C. 12月31日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Concert Taipei: 19.00–1.00 uur.",
"台北跨年晚會唱到幾點？", opts=["A. 午夜零時", "B. 凌晨1點", "C. 早上6點"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Vul in", 25)
f.ex("A2", "完成句子", "999", "E-Da: 999 seconden.",
"義大煙火放___秒，全台最長。", instr="Vul in", size=22.5, gap=8)
f.ex("A2", "完成句子", "諧音", "1314 is een klankgelijke wens.",
"1314是「一生一世」的___。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "躉船", "Bakken met pontons, 23 vaartuigen.",
"香港煙花由___聯同多艘浮船施放。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "海濱", "Kijken vanaf de waterkant.",
"維港煙花站在___看。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "收官", "Laatste dag: shouguan.",
"銅鑼灣區1月3日___。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "1.3", "Havenshow beslaat 1,3 km.",
"維港煙花橫跨___公里海面。", instr="Vul in", size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　Reken het uit", 25)
f.ex("B1", "單選", "B", "999 min 360 is 639.",
"義大999秒比101的360秒多幾秒？", opts=["A. 539秒", "B. 639秒", "C. 739秒"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "13 min 14 s is 794 seconden.",
"13分14秒等於幾秒？", opts=["A. 794秒", "B. 814秒", "C. 734秒"], size=22.5, gap=8)
f.match_set("B1", "配對",
["台北101", "維多利亞港", "新北1314", "冬日小鎮"],
["高樓外牆煙火，360秒", "海港煙花，15分鐘23艘船隻", "晚上8點27分，13分14秒", "銅鑼灣1月3日收官"],
["a", "b", "c", "d"],
["Taipei 101: torenshow, 360 seconden.",
"Victoria Harbour: 15 min, 23 vaartuigen.",
"Nieuw-Taipei 1314: show om 20.27 uur.",
"WinterFest: Causeway Bay eindigt 3 jan."],
instr="Koppel de woorden")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "維多利亞港舊照，約1920年（資料照片，非今年煙花實拍）。跨年夜，煙花在這片海面升起。",
"Foto: Onbekende auteur — Publiek domein (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "煙火小檔　Vuurwerkdossier", 25, "sans", True, OLIVE); yy += 56
for t in [
"台北101：午夜360秒，五大章節",
"維港：午夜15分鐘，逾五萬枚",
"新北：20:27施放13分14秒",
"義大999秒、劍湖山888秒",
"東港540秒，全台20場晚會",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　En jij?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "煙火你喜歡高樓版還是海港版？提早跨年和午夜倒數，你選哪一個？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Torenshow of havenshow? Vroeg of om middernacht?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "秒數小檔　Secondendossier", 25, "sans", True, OLIVE); yy += 56
for t in [
"義大999秒，劍湖山888秒加無人機",
"新北794秒，東港540秒",
"台北101 360秒，維港900秒",
"八大推薦觀賞位置在兩岸",
"實況與人潮：[TO-FILL 2027-01-01]",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "冬日小鎮小檔　WinterFest", 25, "sans", True, OLIVE); yy += 56
for t in [
"銅鑼灣：1月3日最後一天",
"中環、尖沙咀：到1月5日",
"跨年夜：中環延長到01:30",
"尖沙咀光影：跨年夜暫停",
"聖誕樹：中環22公尺高",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("體育　Sport", "Lucerna", "第4版　職籃元旦週末　上期補報　Profbasketbal in het feestweekend")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("連假球場不休息，職籃週末開打", 32)
f.byline("本報訊　資料來源：TPBL、P. LEAGUE+ 公布賽程，2026年")
f.para("元旦連假的體育主角是籃球。TPBL賽程：12月30日（週三）晚上7點攻城獅作客戰神，在和平籃球館；1月2日（週六）下午2點半國王作客海神，在高雄巨蛋，下午5點夢想家作客特攻，在新莊體育館。")
f.para("1月3日（週日）下午2點半戰神作客海神，下午5點攻城獅作客特攻，高雄巨蛋和新莊體育館連兩天有球看。P. LEAGUE+ 同週末也有賽事，洋基工程主場迎戰富邦勇士、台鋼獵鷹。")
f.gloss("Basketbal bepaalt het feestweekend: de TPBL speelt op 30 dec en daarna op 2–3 jan in de Kaohsiung Arena en de sporthal van Xinzhuang, met datzelfde weekend ook wedstrijden in de P. LEAGUE+.")
f.title("賽程這樣排，連假這樣看", 32)
f.para("連假看球是家庭行程的一部分：週六下午先看高雄巨蛋，晚上再看新莊；週日同樣兩場，收假前看完。賽程表本身就是閱讀練習：日期、時間、主場、客場，四樣看清楚就不會跑錯場館。")
f.para("1月2日到3日各場比分與最佳球員，賽後補上 [TO-FILL 2027-01-03]。戰績排名以聯盟官方公告為準。")
f.gloss("Twee wedstrijden per dag op 2–3 jan, eerst Kaohsiung, dan Xinzhuang. Uitslagen en beste spelers: [TO-FILL 2027-01-03].")
f.title("上期補報：馬拉松、HBL、耶誕城", 32)
f.para("上期留下的結果，本期補報欄一次交代：臺北馬拉松冠軍與完賽人數、HBL男子組八強與女子組進度、新北耶誕城收官人次、雙蛋首場歌單，截稿時仍待官方公布，公布後補上 [TO-FILL 2026-12-27]。")
f.para("補報不是取消：數字一公布，本欄就填。讀者若先看到官方消息，也歡迎來信告訴我們。")
f.gloss("De nog openstaande uitslagen van vorige keer — marathonkampioenen, HBL-lijsten, bezoekersaantal van Christmasland, setlists uit de twin-dome — vullen we in na de officiële bekendmaking: [TO-FILL 2026-12-27].")
f.end_report()

# ---- chart: Dec 28-Jan 3 sport timeline ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "12月28日到1月3日賽程　Een sportweek, van aftellen tot tip-off", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 6.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for i, lab in enumerate(["12/28", "12/29", "12/30", "12/31", "1/1", "1/2", "1/3"]):
    x = X0 + i * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, lab, 20, "serif", False, INK, anchor="middle")
for i, name, anch, dx in [(2, "30日戰神主場", "start", -100), (4, "1日元旦連假", "middle", 0), (6, "3日職籃收尾", "end", 40)]:
    x = X0 + i * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x + dx, AXIS - 22, name, 21, "serif", True, INK, anchor=anch)
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/30 攻城獅作客戰神　1/1 元旦連假開始　1/3 職籃週末收尾、連假最後一天。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "30 dec in Heping; 2–3 jan in Kaohsiung en Xinzhuang.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　Begrepen?", 25)
e.ex("B1", "單選", "C", "30 dec: Lioneers op bezoek bij Mars.",
"12月30日晚上哪一場？", opts=["A. 國王作客海神", "B. 夢想家作客特攻", "C. 攻城獅作客戰神"], size=22, gap=6)
e.ex("B1", "單選", "A", "2 jan, 14.30 uur: Kings bij Aquas.",
"1月2日下午2點半哪一場？", opts=["A. 國王作客海神", "B. 戰神作客海神", "C. 攻城獅作客特攻"], size=22, gap=6)
e.ex("B1", "單選", "B", "Kaohsiung Arena ontvangt op 2–3 jan.",
"海神主場在哪個場館？", opts=["A. 新莊體育館", "B. 高雄巨蛋", "C. 和平籃球館"], size=22, gap=6)
e.ex("B1", "單選", "C", "3 jan, 17.00 uur: Lioneers bij DEA.",
"1月3日下午5點哪一場？", opts=["A. 國王作客海神", "B. 夢想家作客特攻", "C. 攻城獅作客特攻"], size=22, gap=6)
e.ex("B1", "單選", "B", "Twee competities spelen dit weekend.",
"同週末還有哪個聯盟有賽事？", opts=["A. HBL", "B. P. LEAGUE+", "C. WTT"], size=22, gap=6)
e.ex("B1", "單選", "A", "Uitslagen volgen na de wedstrijden.",
"1月2日到3日比分什麼時候補？", opts=["A. 賽後補上", "B. 賽前猜好", "C. 不用補"], size=22, gap=6)
e.head("填一填　Vul in", 25)
e.ex("B1", "完成句子", "30", "Wedstrijd op 30 dec in Heping.",
"攻城獅12月___日作客戰神。", instr="Vul in", size=22, gap=6)
e.ex("B1", "完成句子", "高雄巨蛋", "Aquas speelt in de Kaohsiung Arena.",
"海神主場在___。", instr="Vul in", size=22, gap=6)
e.ex("B1", "完成句子", "新莊", "DEA speelt in Xinzhuang.",
"特攻主場在___體育館。", instr="Vul in", size=22, gap=6)
e.ex("B1", "完成句子", "作客", "Uitspelende ploeg: zuoke.",
"去別隊主場比賽，叫___。", instr="Vul in", size=22, gap=6)
e.ex("B1", "完成句子", "主場", "Thuishal: zhuchang.",
"自己城市的場館，叫___。", instr="Vul in", size=22, gap=6)
e.ex("B1", "完成句子", "補報", "Vervolgbericht: bubao.",
"上期留下的結果，本期___。", instr="Vul in", size=22, gap=6)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　Lees de grafiek", 25)
e.ex("B1", "單選", "C", "Tijdlijn eindigt op 3 jan.",
"時間軸最後一天是哪天？", opts=["A. 12月31日", "B. 1月1日", "C. 1月3日"], size=22, gap=6)
e.ex("B1", "單選", "B", "30 dec tot 3 jan is 4 dagen.",
"12月30日到1月3日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 6天"], size=22, gap=6)
e.match_set("B1", "配對",
["戰神", "海神", "特攻", "補報欄"],
["12月30日和平籃球館主場", "1月2日、3日高雄巨蛋主場", "1月2日、3日新莊主場", "馬拉松、HBL結果待公布"],
["a", "b", "c", "d"],
["Mars: 30 dec in Heping.",
"Aquas: 2–3 jan, Kaohsiung Arena.",
"DEA: 2–3 jan, Xinzhuang.",
"Vervolg: uitslagen nog niet bekend."],
instr="Koppel de woorden")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，連假週末在巨蛋看球。",
"Foto: Bain News Service — Publiek domein (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "賽程小檔　Speelschema", 25, "sans", True, OLIVE); yy += 56
for t in [
"12/30 19:00 攻城獅作客戰神",
"1/2 14:30 國王作客海神，高雄巨蛋",
"1/2 17:00 夢想家作客特攻，新莊",
"1/3 14:30 戰神作客海神，高雄巨蛋",
"1/3 17:00 攻城獅作客特攻，新莊",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 932, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "賽果與補報　Uitslagen", 25, "sans", True, OLIVE); yy += 56
for t in [
"1/2 國王、海神比分：[TO-FILL 2027-01-03]",
"1/2 夢想家、特攻：[TO-FILL 2027-01-03]",
"1/3 戰神、海神：[TO-FILL 2027-01-03]",
"1/3 攻城獅、特攻：[TO-FILL 2027-01-03]",
"最佳球員：[TO-FILL 2027-01-03]",
"馬拉松冠軍：[TO-FILL 2026-12-27]",
"HBL八強與進度：[TO-FILL 2026-12-27]",
"耶誕城收官人次：[TO-FILL 2026-12-27]",
"雙蛋首場歌單：[TO-FILL 2026-12-27]",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "Weekenduitslagen volgen op 3 jan; die van vorige keer zodra ze bekend zijn.", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 950, CW, 250, fill=BOX)
yy = by + 558 + 950 + 18
p.text(rx + 22, yy + 26, "你呢？　En jij?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "連假看球，你去高雄巨蛋還是新莊體育館？下午場還是晚上場？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Kaohsiung of Xinzhuang? Middag of avond?", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
