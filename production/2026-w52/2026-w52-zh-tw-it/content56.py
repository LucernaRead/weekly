# -*- coding: utf-8 -*-
# W52 zh-tw core, VOL.9: P5 youth, P6 deep read.
# P5: final-exam week + twin-dome concerts + anime exhibitions.
# P6: holiday transport booking war (bar chart) + bridging leave +
#     a warmer winter that can still turn cold.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Giovani", "Lucerna", "第5版　期末考週　雙蛋演唱會　動畫展　Esami, due cupole e anime")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("期末考還沒考完，連假就來了", 32)
f.para("多所大學期末考落在這一週，台灣大學12月21日到25日期末考週，清華大學、中山大學12月21日到24日期末考。冬至吃湯圓那天要考試，平安夜還在考試，考完直接接聖誕連假和寒假。")
f.para("圖書館佔位、宿舍退宿、返鄉車票，是這一週校園的真實話題。清華大學12月28日寒假開始，考完試的人，行李一收就回家。")
f.gloss("Gli esami finali vanno dal 21 al 25 dicembre alla NTU e dal 21 al 24 dicembre alla NTHU e alla NSYSU; si dà l'esame anche il giorno del solstizio e la vigilia di Natale, poi si torna a casa per le vacanze invernali.")
f.title("雙蛋同晚，票都賣完了", 32)
f.para("12月26日（週六）和27日（週日），台北兩座蛋同晚開唱：米津玄師在臺北大巨蛋，兩場都晚上6點開演，票價1,800到5,980元，全場實名制，兩場票券已完售；他是第一位在大巨蛋開個人演唱會的日本個人歌手。")
f.para("Mr.Children在臺北小巨蛋，26日下午5點、27日下午4點開演，票價800到7,000元，台北是這次巡演的海外最終站。26日晚間首場，雙蛋同晚開唱，米津玄師大巨蛋兩場完售。同週末還有甜約翰十週年演唱會，歲末演出密度極高。")
f.gloss("26-27 dicembre: Kenshi Yonezu al Taipei Dome, tutto esaurito, e i Mr.Children alla Taipei Arena, ultima tappa estera del tour. Prima serata, 26 dicembre: entrambe le cupole in scena la stessa sera; Yonezu ha esaurito le due date.")
f.title("動畫展連假開展，片名台港不同", 32)
f.para("聖誕連假也是看展週：松山文創園區《排球少年!!》動畫10週年紀念展12月25日開展到明年3月28日，華山《膽大黨》動畫展同日開展，是海外首站。考完試、聽完演唱會，再去看展，連假三天排得滿滿的。")
f.para("電影譯名也是語言點：同一部片，台灣叫《沙丘：第三部》，香港叫《沙丘瀚戰：第三章》。學繁體中文，要分清台灣用語和香港用語，就像耶誕城和冬日小鎮。")
f.gloss("Le mostre di anime aprono il 25 dicembre a Taipei. I titoli cambiano tra Taiwan e Hong Kong: Dune - Parte tre è Shaqiu: Parte tre a Taiwan e Shaqiu Hanzhan: Capitolo tre a Hong Kong.")
f.title("歲末演出，連假排滿滿", 32)
f.para("雙蛋之外，同週末台北還有甜約翰十週年演唱會12月26日、27日在Legacy Taipei，鄭宜農12月27日在高雄開唱。從大巨蛋到小場地，歲末演出密度極高，搶不到票的人，還有展覽和耶誕城可以去。")
f.para("年輕人的連假行程表大概是這樣：週二吃湯圓，週四平安夜聚餐，週五看展，週六聽演唱會，週日看耶誕城最後一天。行程排滿，也要記得睡覺。")
f.gloss("Oltre alle due cupole, i Sweet John suonano il 26-27 dicembre al Legacy Taipei ed Enno Cheng il 27 dicembre a Kaohsiung. Anche un programma dei giorni liberi pieno ha bisogno di sonno.")
f.title("交換禮物，年輕人這樣玩", 32)
f.para("年輕人的交換禮物多了新玩法：預算先講好，抽籤用手機程式，禮物寄到超商再去取貨。最怕抽到用不到的東西，所以商品卡和福袋成了安全牌。平安夜聚會前先取貨，禮物才不會遲到。")
f.gloss("I giovani si scambiano i regali tirando a sorte col telefono e ritirando i pacchi nei minimarket; le carte regalo e le bustine fortunate sono la scelta sicura.")
f.box("練習例子　Esempio guidato", [
("演唱會票價1,800元，兩張一共3,600元。期末考12月21日到24日，一共4天。", "serif", False, INK, 22, 1.4),
("Calcola: due biglietti da 1.800 dollari taiwanesi; dal 21 al 24 dicembre sono quattro giorni.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Hai capito?", 25)
f.ex("B1", "單選", "A", "Esami NTU: 21-25 dicembre.",
"台灣大學期末考週是哪幾天？", opts=["A. 12月21日到25日", "B. 12月14日到20日", "C. 12月26日到27日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Yonezu: primo cantante solista giapponese a tenere un concerto da solista al Taipei Dome.",
"米津玄師在大巨蛋有什麼紀錄？", opts=["A. 第一位台灣歌手", "B. 第一位日本個人歌手", "C. 第一位開十場的歌手"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Mr.Children: ultima tappa estera.",
"台北對Mr.Children巡演是什麼站？", opts=["A. 第一站", "B. 中間站", "C. 海外最終站"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "La mostra Haikyu apre il 25 dicembre.",
"《排球少年!!》紀念展哪天開展？", opts=["A. 12月21日", "B. 12月25日", "C. 12月27日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Titolo a Hong Kong: Shaqiu Hanzhan: Capitolo tre.",
"《沙丘》第三部香港叫什麼？", opts=["A. 《沙丘瀚戰：第三章》", "B. 《沙丘：第三部》", "C. 《排球少年!!》"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Vacanze invernali NTHU: 28 dicembre.",
"清華大學寒假哪天開始？", opts=["A. 12月25日", "B. 12月27日", "C. 12月28日"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Completare", 25)
f.ex("B1", "完成句子", "期末考", "Esami finali questa settimana.",
"大學生這一週在考___。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "大巨蛋", "Yonezu canta al Taipei Dome.",
"米津玄師在臺北___開唱。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "小巨蛋", "I Mr.Children alla Taipei Arena.",
"Mr.Children在臺北___開唱。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "實名制", "Biglietti nominativi.",
"米津玄師演唱會全場___。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "25", "Le mostre di anime aprono il 25 dicembre.",
"動畫展12月___日開展。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "寒假", "Vacanze invernali dopo gli esami.",
"考完期末考，接著放___。", instr="Completare", size=22.5, gap=8)
f.head("算一算　Calcola", 25)
f.ex("B1", "單選", "B", "1.800 dollari taiwanesi per 2 fa 3.600.",
"票價1,800元，兩張一共幾元？", opts=["A. 1,800元", "B. 3,600元", "C. 5,980元"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Dal 21 al 24 dicembre sono quattro giorni.",
"期末考12月21日到24日，一共幾天？", opts=["A. 2天", "B. 3天", "C. 4天"], size=22.5, gap=8)
f.match_set("B1", "配對",
["期末考", "米津玄師", "Mr.Children", "排球少年"],
["12月21日起，考完接連假", "大巨蛋，兩場完售，實名制", "小巨蛋，海外最終站", "12月25日松山文創開展"],
["a", "b", "c", "d"],
["Esami: dal 21 dicembre, poi i giorni di riposo.",
"Yonezu: Taipei Dome, esaurito, biglietti nominativi.",
"Mr.Children: Taipei Arena, ultima tappa all'estero.",
"Haikyu: apre il 25 dicembre a Songshan."],
instr="Abbinare")
f.end_report()

rx = COLX[3]
image(p, "notes.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "期末考週，筆記寫滿一頁（資料照片）。考完就放連假。",
"Photo: Thought Catalog — CC0 (Unsplash)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "期末考小檔　Esami", 25, "sans", True, OLIVE); yy += 56
for t in [
"台大：12月21到25日期末考週",
"清大、中山：12月21到24日期末考",
"清大寒假：12月28日開始",
"校園話題：佔位、退宿、返鄉車票",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "期末考和演唱會撞在一起，你先讀書還是先搶票？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Prima gli esami o i biglietti del concerto?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 640, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "雙蛋小檔　Due cupole", 25, "sans", True, OLIVE); yy += 56
for t in [
"米津玄師：12月26、27日大巨蛋18:00",
"票價：1,800到5,980元，實名制完售",
"Mr.Children：12月26日17:00小巨蛋",
"Mr.Children：12月27日16:00小巨蛋",
"票價：800到7,000元，海外最終站",
"首場：12月26日晚間雙蛋同晚開唱",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "Yonezu ha esaurito il Taipei Dome; i Mr.Children sono all'ultima tappa estera del tour, a Taipei.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　Lettura approfondita", "Lucerna", "第6版　疏運訂票戰　拼假圖表　讀長條圖　La guerra delle prenotazioni, in cifre")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("先訂票，再排連假的行程", 32)
f.byline("本報訊　資料來源：台灣高鐵、台鐵疏運公告，2026年")
f.para("聖誕連假疏運12月24日（週四）到28日（週一），高鐵加開82班次，南下37班、北上45班，五天一共907班次，11月26日凌晨0時開放訂票；台鐵同期加開111列次，西線39列、東線72列。")
f.para("緊接著元旦疏運12月31日到1月4日，高鐵再加開74班、台鐵加開139列次，還有跨年散場加班車28列次。兩波疏運只隔三個上班日，訂票的人要一次想清楚：聖誕回家，還是跨年回家？")
f.gloss("Prima prenota i biglietti, poi organizza il programma dei giorni liberi: alta velocità +82 treni il 24-28 dicembre, +74 a Capodanno; ferrovie convenzionali di Taiwan +111 e +139. Ondate distanti tre giorni lavorativi.")
f.title("偏暖的冬天，為什麼還會冷", 32)
f.para("氣象署冬季展望說，超強聖嬰事件持續，12月到明年2月平均氣溫正常到偏暖、雨量正常到偏多。但平均偏暖不等於天天暖：冷空氣一波一波來，12月20日前後北部低溫可能下探14度，有機會達到大陸冷氣團等級。")
f.para("看冬天要看兩個尺度：季節平均說方向，逐日預報說今天穿什麼。連假出門，先查逐日預報，再決定外套帶多厚。")
f.title("拼假的人，訂票戰打兩波", 32)
f.para("拼假十天的人，訂票戰要打兩波：聖誕疏運先訂去程，元旦疏運再訂回程，中間只隔三個上班日。請假單還沒批，車票先買好，是這一週上班族的共同心情。")
f.gloss("Chi allunga il ponte affronta due ondate: andata a Natale, ritorno a Capodanno.")
f.gloss("Media invernale da normale a più calda, ma freddo possibile: la stagione dà la direzione, il giorno decide il cappotto.")
f.end_report()

# ---- chart: extra trains bar chart (official figures) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "連假加開班次　Treni aggiuntivi dei giorni di riposo consecutivi — cifre ufficiali", 27, "sans", True, OLIVE)
BARS = [("高鐵聖誕", 82), ("台鐵聖誕", 111), ("高鐵元旦", 74), ("台鐵元旦", 139)]
bx0, bw_max = MX + 190, 980
byy = chy + 70
for name, val in BARS:
    p.text(bx0 - 16, byy + 26, name, 22, "serif", True, INK, anchor="end")
    wbar = bw_max * val / 139.0
    p.rect(bx0, byy, wbar, 36, fill=OLIVE)
    p.text(bx0 + wbar + 14, byy + 27, f"{val}班" if "高鐵" in name else f"{val}列次", 22, "serif", False, INK)
    byy += 58
chart_end = byy + 6
p.text(MX, chart_end + 24, "高鐵聖誕加開82班、台鐵111列次；元旦高鐵74班、台鐵139列次。數字來自官方疏運公告。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Natale: alta velocità +82, ferrovie convenzionali +111. Capodanno: alta velocità +74, ferrovie convenzionali +139.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Leggi il grafico", 25)
e.ex("B2", "單選", "A", "La barra delle ferrovie convenzionali a Capodanno è la più lunga.",
"長條圖裡最長的是哪一條？", opts=["A. 台鐵元旦139列次", "B. 高鐵聖誕82班", "C. 高鐵元旦74班"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "111 meno 82 fa 29.",
"台鐵聖誕比高鐵聖誕多加開多少？", opts=["A. 19", "B. 29", "C. 39"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "82 più 74 fa 156.",
"高鐵兩波疏運一共加開幾班？", opts=["A. 82班", "B. 139班", "C. 156班"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "111 più 139 fa 250.",
"台鐵兩波疏運一共加開幾列次？", opts=["A. 250列次", "B. 139列次", "C. 111列次"], size=22.5, gap=8)
e.head("深讀測驗　Quiz di lettura", 25)
e.ex("B2", "單選", "B", "Alta velocità nel periodo di Natale: 907 treni in cinque giorni.",
"高鐵聖誕疏運五天一共幾班次？", opts=["A. 82班次", "B. 907班次", "C. 111班次"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Prenotazioni aperte alle 00:00 del 26 novembre.",
"高鐵聖誕疏運哪天開放訂票？", opts=["A. 12月24日", "B. 12月25日", "C. 11月26日凌晨"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Tre giorni lavorativi tra le ondate.",
"兩波疏運中間隔幾個上班日？", opts=["A. 三個", "B. 五個", "C. 七個"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Prospettive invernali: media da normale a più calda.",
"氣象署說這個冬天平均如何？", opts=["A. 特別冷", "B. 完全沒雨", "C. 正常到偏暖"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Le minime al nord potrebbero scendere fino a 14 gradi.",
"12月20日前後北部低溫可能下探幾度？", opts=["A. 20度", "B. 17度", "C. 14度"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Prima prenota i biglietti, poi organizza il programma dei giorni liberi.",
"排連假行程，先做什麼？", opts=["A. 先訂票", "B. 先買禮物", "C. 先看展覽"], size=22.5, gap=8)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("填一填　Completare", 25)
e.ex("B2", "完成句子", "82", "L'alta velocità aggiunge 82 treni a Natale.",
"高鐵聖誕疏運加開___班次。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "111", "Le ferrovie convenzionali aggiungono 111 treni a Natale.",
"台鐵聖誕疏運加開___列次。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "74", "L'alta velocità aggiunge 74 treni a Capodanno.",
"高鐵元旦疏運加開___班。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "139", "Le ferrovie convenzionali aggiungono 139 treni a Capodanno.",
"台鐵元旦疏運加開___列次。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "疏運", "Il trasporto dei giorni di riposo è shuyun.",
"連假加開班次，叫連假___。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "聖嬰", "Continua un forte El Niño.",
"超強___事件持續，冬天平均偏暖。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "28", "28 treni aggiuntivi per il rientro di Capodanno.",
"跨年散場加班車___列次。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "訂票", "Prima prenota i biglietti.",
"先___，再排連假的行程。", instr="Completare", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　I numeri", 25, "sans", True, OLIVE); yy += 56
for t in [
"高鐵聖誕：加開82班，五天907班",
"台鐵聖誕：加開111列次",
"高鐵元旦：加開74班",
"台鐵元旦：加開139列次",
"跨年散場：加班車28列次",
"拼假：請4天，連放10天",
"滿月：12月24日，八年來最大",
"耶誕城：45天，12月27日收官",
"雙蛋：12月26、27日同晚開唱",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "訂票三問　Tre domande", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，哪一波回家？聖誕還是跨年。第二，坐高鐵還是台鐵？加開班次都寫在圖上。第三，要不要拼假？請四天假，連放十天。三個問題想清楚，再打開訂票頁面。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Con quale ondata torni a casa? Alta velocità o ferrovie convenzionali? Allunghi il ponte o no?", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
