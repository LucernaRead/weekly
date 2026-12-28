# -*- coding: utf-8 -*-
# W52 zh-tw core, VOL.9: P3 culture, P4 sport.
# P3: winter solstice + two cities of Christmas lights + Nutcracker and
#     exhibition openings. P4: Taipei Marathon Dec 20 (results TO-FILL),
#     HBL follow-up, WTT Hong Kong finals results (W51 promise).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Cultura", "Lucerna", "第3版　冬至湯圓　兩城聖誕燈　胡桃夾子　Solstizio, luci e balletto")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("冬至吃湯圓，香港做冬吃團年飯", 32)
f.para("12月22日（週二）清晨4點50分交節，是北半球白天最短的一天。台灣稱冬節，前一晚全家搓湯圓，台語叫「挲圓仔」，當天早上拜祖先，紅白小湯圓叫冬節圓；客家多吃鹹湯圓，加肉絲、香菇、蝦米和茼蒿。")
f.para("香港稱做冬，重點是團年飯：海味、鮑魚上桌，飯後再吃湯圓。超市把做冬團年飯和聖誕大餐放在同一個檔期賣，一週之內，兩種節日餐桌疊在一起。")
f.gloss("Solstizio alle 4:50 di martedì 22 dicembre. A Taiwan dongjieyuan rossi e bianchi; famiglie hakka: tangyuan salati. Hong Kong: cena in famiglia.")
f.title("兩座城市的聖誕燈", 32)
f.para("新北歡樂耶誕城今年主題「萌幻旅行」，板橋市民廣場、站前廣場、萬坪公園、府中廣場四大燈區，每日下午5點半到晚上11點亮燈，12月27日（週日）最後一天。巨星耶誕演唱會12月12日、13日已經唱完，剩下的是看燈的人潮。")
f.para("香港冬日小鎮今年擴展到中環、尖沙咀、銅鑼灣三區：中環皇后像廣場有逾22公尺高的戶外聖誕樹，是旅發局歷年最高，九幢地標建築的光影表演每晚6點到11點、每30分鐘一場，12月24日到26日延長到凌晨1點。台灣說耶誕城，香港說冬日小鎮，名字不同，燈一樣亮。")
f.gloss("Christmasland: quattro quartieri di Banqiao, fino al 27 dicembre. WinterFest a Central, Tsim Sha Tsui e Causeway Bay; albero oltre i 22 metri.")
f.title("胡桃夾子尾場，展覽連假開展", 32)
f.para("香港芭蕾舞團《胡桃夾子》12月11日到27日在香港文化中心大劇院一共22場，27日（週日）下午2點半尾場。港版把故事搬到二十世紀初的香港，有跳舞的點心和賽馬騎師，票價港幣180到1,280元。")
f.para("台北的展覽選在連假開展：華山《與幾米頭碰頭》12月24日開展，松山文創園區《排球少年!!》動畫10週年紀念展12月25日開展；另一頭，故宮多檔展覽12月27日結束，連假最後一天是看展末班車。")
f.gloss("Lo Schiaccianoci dell'Hong Kong Ballet finisce il 27 dicembre, 22 spettacoli, nella Hong Kong dei primi del Novecento. A Taipei nuove mostre il 24-25 dicembre; le mostre del Museo del Palazzo Nazionale chiudono il 27 dicembre.")
f.title("聖誕檔展覽，連假開展潮", 32)
f.para("台北多檔大型展覽選在聖誕連假開展：華山《與幾米頭碰頭》沉浸展12月24日到明年2月14日，《國家地理影像方舟20週年特展》12月25日開展，富邦美術館《莫內到馬諦斯》12月12日起已經在展。")
f.para("開展和結束撞在同一週，看展的人要先排順序：先看12月27日結束的故宮，再慢慢看新開展的展覽。連假三天，一天看燈、一天看展、一天在家吃湯圓，剛剛好。")
f.gloss("A Taipei nuove mostre il 24-25 dicembre; le mostre del Museo del Palazzo Nazionale chiudono il 27: prima quelle in chiusura.")
f.title("冬日小鎮聖誕老人見面會", 32)
f.para("香港冬日小鎮12月23日（週三）起有聖誕老人見面會，一直到27日；平安夜冬日小鎮延長到凌晨1點半。尖沙咀文化中心、鐘樓一帶有光影表演，銅鑼灣的活動到明年1月3日。")
f.gloss("Babbo Natale dal 23 al 27 dicembre al WinterFest di Hong Kong, aperto fino all'1:30 della notte di Natale.")
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("讀懂了嗎？　Hai capito?", 25)
f.ex("A2", "單選", "A", "Solstizio: 22 dicembre, ore 4:50.",
"冬至交節是幾點？", opts=["A. 清晨4點50分", "B. 上午9點28分", "C. 晚上11點"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Lo stile hakka è salato.",
"客家冬至多吃哪種湯圓？", opts=["A. 紅白小湯圓", "B. 鹹湯圓", "C. 芝麻湯圓"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Christmasland: quattro quartieri.",
"新北耶誕城有幾個主要燈區？", opts=["A. 兩個", "B. 三個", "C. 四個"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Albero di Hong Kong: oltre 22 metri.",
"香港冬日小鎮的聖誕樹多高？", opts=["A. 逾22公尺", "B. 12公尺", "C. 45公尺"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Lo Schiaccianoci: 22 spettacoli.",
"港版《胡桃夾子》一共幾場？", opts=["A. 12場", "B. 22場", "C. 45場"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Le mostre del Museo del Palazzo Nazionale finiscono il 27 dicembre.",
"故宮多檔展覽哪天結束？", opts=["A. 12月24日", "B. 12月25日", "C. 12月27日"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Completare", 25)
f.ex("A2", "完成句子", "冬節圓", "Dongjieyuan rossi e bianchi.",
"台灣紅白小湯圓叫___。", instr="Completare", size=22.5, gap=8)
f.ex("A2", "完成句子", "做冬", "Hong Kong lo chiama zuodong.",
"香港稱冬至為___。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "27", "Il Christmasland chiude il 27 dicembre.",
"耶誕城12月___日最後一天。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "冬日小鎮", "Hong Kong: la cittadina WinterFest.",
"香港的聖誕活動叫香港___。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "22", "Lo Schiaccianoci ha 22 spettacoli.",
"《胡桃夾子》一共___場。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "1,280", "Biglietto più caro: 1.280 dollari di Hong Kong.",
"《胡桃夾子》票價最高港幣___元。", instr="Completare", size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　Calcola", 25)
f.ex("B1", "單選", "B", "Dal 13 novembre al 27 dicembre sono 45 giorni.",
"耶誕城11月13日到12月27日，一共幾天？", opts=["A. 30天", "B. 45天", "C. 60天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "1.280 meno 180 fa 1.100 dollari di Hong Kong.",
"《胡桃夾子》票價180到1,280元，相差幾元？", opts=["A. 1,100元", "B. 1,000元", "C. 1,280元"], size=22.5, gap=8)
f.match_set("B1", "配對",
["冬節圓", "做冬", "耶誕城", "冬日小鎮"],
["台灣紅白小湯圓，加添一歲", "香港團年飯，海味鮑魚上桌", "板橋四大燈區，12月27日收官", "中環、尖沙咀、銅鑼灣三區"],
["a", "b", "c", "d"],
["Dongjieyuan: palline rosse e bianche di Taiwan.",
"Zuodong: cena in famiglia a Hong Kong.",
"Christmasland: Banqiao, finisce il 27 dicembre.",
"WinterFest: Central, TST, Causeway Bay."],
instr="Abbinare")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "維多利亞港舊照，約1920年（資料照片，非今年冬日小鎮實拍）。聖誕週的香港，燈在三區亮起。",
"Photo: Unknown author — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "冬至小檔　Solstizio", 25, "sans", True, OLIVE); yy += 56
for t in [
"交節：12月22日（二）04:50",
"台灣：冬節圓，挲圓仔、拜祖先",
"客家：鹹湯圓，肉絲香菇蝦米",
"香港：做冬，團年飯加湯圓",
"俗諺：吃了冬節圓，加添一歲",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "湯圓你吃甜的還是鹹的？耶誕城和冬日小鎮，你想先去哪一個？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Tangyuan dolci o salati? Prima Christmasland o WinterFest?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "聖誕燈小檔　Le luci", 25, "sans", True, OLIVE); yy += 56
for t in [
"耶誕城：11月13日到12月27日，45天",
"亮燈：每日17:30到23:00",
"人次：到12月4日480萬，12月27日收官",
"冬日小鎮：中環、尖沙咀、銅鑼灣",
"光影秀：每晚18:00到23:00，每30分鐘",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "舞台小檔　Sul palco", 25, "sans", True, OLIVE); yy += 56
for t in [
"胡桃夾子：12月11到27日，22場",
"尾場：12月27日14:30，文化中心",
"票價：港幣180到1,280元",
"幾米展：12月24日華山開展",
"故宮：多檔展覽12月27日結束",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("體育　Sport", "Lucerna", "第4版　臺北馬拉松　HBL後續　WTT賽果　Maratona, HBL e tennis tavolo")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("臺北馬拉松風雨中跑完，女子破紀錄", 32)
f.byline("本報訊　資料來源：臺北馬拉松賽事簡章，2026年")
f.para("12月20日（週日）全馬已於6點30分自臺北市政府前市民廣場出發，終點臺北田徑場；半馬已於7點出發，終點南京東路四段。全馬名額9,000人、半馬19,000人，合計約2.8萬人，是世界田徑總會金標籤賽事。")
f.para("全馬限時5小時30分，半馬3小時。約2.8萬名跑者在濕冷風雨中起跑；男子冠軍肯亞Kipkorir（2:12:46），女子冠軍巴林Gashaw（2:22:43，破場地紀錄）。")
f.gloss("Maratona di Taipei domenica 20 dicembre, 6:30 dalla piazza del Municipio; circa 28.000 corridori alla partenza. Vincitori: Kipkorir 2:12:46, Gashaw 2:22:43 (record del percorso).")
f.title("HBL後續：女生組打到12月27日", 32)
f.para("上期預告的HBL複賽有後續：男子組12強複賽12月14日到20日在新竹縣立體育館，首日能仁家商上半場落後19分，下半場逆轉，以69比66擊敗衛冕軍松山高中。男子組八強為松山、彰縣成功、光復、東泰、南山、北市成功、能仁家商與三重商工。")
f.para("女子組預賽第二階段12月19日到27日同樣在新竹，12月27日外卡戰最終日，金甌女中以67比60擊敗南湖高中，搭上八強末班車。女子組八強為永仁、北一女、陽明、苗栗高商、南山、永平、新竹高商與金甌；新竹高商隊史首闖八強，淡水商工連續33年晉級八強的紀錄就此中斷。")
f.gloss("Ragazzi HBL dal 14 al 20 dicembre a Hsinchu; Nengren rimonta 19 punti e batte i campioni Songshan 69-66. Ragazze dal 19 al 27 dicembre. Le otto squadre maschili qualificate ai quarti: Songshan, Changhua Chenggong, Guangfu, Dongtai, Nanshan, Taipei Chenggong, Nengren, Sanchong. Otto squadre femminili: Yongren, Taipei First Girls, Yangming, Miaoli Commercial, Nanshan, Yongping, Hsinchu Commercial (prima volta) e Jin'ou, che ha battuto Nanhu 67-60.")
f.title("WTT香港總決賽，賽果來了", 32)
f.para("上期說「賽果請見下期」，現在補上：WTT香港總決賽12月9日到13日在啟德體藝館，12月13日（週日）決賽日，兩場單打決賽都打滿七局。女單孫穎莎4比3擊敗王藝迪，第四次奪冠；男單巴西的卡爾德拉諾4比3擊敗日本的戶上隼輔，第一次奪冠。")
f.para("混雙決賽，林昀儒和鄭怡靜1比3不敵王楚欽和孫穎莎，拿下亞軍。")
f.gloss("Finali WTT, Hong Kong 13 dicembre: Sun Yingsha batte Wang Yidi 4-3, quarto titolo record; Hugo Calderano batte Shunsuke Togami 4-3. Lin e Cheng argento nel doppio misto.")
f.end_report()

# ---- chart: Dec 20-27 sport timeline ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "12月20日到27日賽程　Una settimana di sport, dalla maratona alla chiusura dell'HBL", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 7.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for d in range(20, 28):
    x = X0 + (d - 20) * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, f"12/{d}", 20, "serif", False, INK, anchor="middle")
EVENTS = [(20, "20日馬拉松"), (20, ""), (27, "27日HBL女")]
for t, name, anch, dx in [(20, "20日馬拉松、HBL男收官", "start", -100), (24, "24日平安夜", "middle", 0), (27, "27日HBL女收官", "end", 40)]:
    x = X0 + (t - 20) * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x + dx, AXIS - 22, name, 21, "serif", True, INK, anchor=anch)
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/20 臺北馬拉松、HBL男子組收官　12/24 平安夜　12/27 HBL女子組收官。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Maratona e ragazzi HBL finiscono il 20 dicembre; le ragazze HBL il 27 dicembre.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　Hai capito?", 25)
e.ex("B1", "單選", "C", "Maratona: domenica 20 dicembre.",
"臺北馬拉松哪天起跑？", opts=["A. 12月21日", "B. 12月27日", "C. 12月20日"], size=22, gap=6)
e.ex("B1", "單選", "A", "La maratona intera parte alle 6:30, la mezza alle 7:00.",
"全馬幾點起跑？", opts=["A. 上午6點30分", "B. 上午7點", "C. 下午5點半"], size=22, gap=6)
e.ex("B1", "單選", "B", "Circa 28.000 posti in tutto.",
"臺北馬拉松大約有幾名跑者？", opts=["A. 9,000人", "B. 2.8萬人", "C. 19,000人"], size=22, gap=6)
e.ex("B1", "單選", "C", "Nengren ha battuto Songshan 69-66.",
"HBL首日能仁家商以幾分擊敗松山？", opts=["A. 66比69", "B. 80比68", "C. 69比66"], size=22, gap=6)
e.ex("B1", "單選", "B", "Sun Yingsha ha vinto 4-3.",
"WTT女單冠軍是誰？", opts=["A. 王藝迪", "B. 孫穎莎", "C. 鄭怡靜"], size=22, gap=6)
e.ex("B1", "單選", "A", "Calderano ha vinto il titolo maschile.",
"WTT男單冠軍是誰？", opts=["A. 卡爾德拉諾", "B. 戶上隼輔", "C. 林昀儒"], size=22, gap=6)
e.head("填一填　Completare", 25)
e.ex("B1", "完成句子", "20", "Giorno della maratona: 20 dicembre.",
"臺北馬拉松12月___日開跑。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "9,000", "Posti maratona intera: 9.000.",
"全馬名額___人。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "新竹", "L'HBL si gioca a Hsinchu.",
"HBL複賽在___縣立體育館。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "69", "Nengren ha segnato 69 punti.",
"能仁家商以___比66擊敗松山。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "七", "Entrambe le finali sono andate al settimo set.",
"WTT兩場單打決賽都打滿___局。", instr="Completare", size=22, gap=6)
e.ex("B1", "完成句子", "亞軍", "Lin e Cheng hanno preso l'argento.",
"林昀儒和鄭怡靜混雙拿下___。", instr="Completare", size=22, gap=6)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　Leggi il grafico", 25)
e.ex("B1", "單選", "C", "Le ragazze HBL finiscono il 27 dicembre.",
"時間軸上，HBL女子組哪天收官？", opts=["A. 12月20日", "B. 12月24日", "C. 12月27日"], size=22, gap=6)
e.ex("B1", "單選", "B", "Dal 20 al 27 dicembre sono 7 giorni.",
"12月20日到12月27日，中間隔幾天？", opts=["A. 6天", "B. 7天", "C. 8天"], size=22, gap=6)
e.match_set("B1", "配對",
["馬拉松", "HBL男", "HBL女", "WTT"],
["12月20日06:30，約2.8萬人", "12月14到20日新竹，能仁逆轉松山", "12月19到27日新竹", "孫穎莎、卡爾德拉諾奪冠"],
["a", "b", "c", "d"],
["Maratona intera: 20 dicembre, 6:30; mezza 7:00; 28.000 posti.",
"Ragazzi HBL: Hsinchu, sorpresa Nengren.",
"Ragazze HBL: 19-27 dicembre, Hsinchu.",
"WTT: campioni Sun e Calderano."],
instr="Abbinare")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，HBL在新竹打聖誕週。",
"Photo: Bain News Service — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "馬拉松小檔　Maratona", 25, "sans", True, OLIVE); yy += 56
for t in [
"起跑：12月20日（日）06:30",
"起點：臺北市政府前市民廣場",
"終點：全馬臺北田徑場",
"人數：全馬9,000、半馬19,000人",
"冠軍：男Kipkorir、女Gashaw",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 932, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "賽果小檔　Risultati", 25, "sans", True, OLIVE); yy += 56
for t in [
"WTT女單：孫穎莎4比3王藝迪",
"WTT男單：卡爾德拉諾4比3戶上隼輔",
"WTT混雙：林昀儒、鄭怡靜亞軍",
"HBL男：能仁69比66松山（首日）",
"HBL男八強：松山、彰縣成功、光復、東泰、南山、北市成功、能仁、三重",
"HBL女：12月19到27日新竹",
"HBL女八強：永仁、北一女、陽明、苗商、南山、永平、新竹高商、金甌",
"馬拉松冠軍：Kipkorir、Gashaw",
"耶誕城：12月27日收官，到12月4日480萬人次",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "WTT: Sun e Calderano hanno vinto al settimo set. Vincitori maratona: Kipkorir e Gashaw; otto squadre HBL decise. Otto femminili decise il 27 dicembre; la città di Natale ha chiuso il 27 dicembre (4,8 milioni di visite al 4 dicembre).", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 950, CW, 250, fill=BOX)
yy = by + 558 + 950 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "馬拉松你跑全馬還是半馬？HBL和WTT，你先看哪一個？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Maratona o mezza maratona? Prima HBL o tennis tavolo?", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
