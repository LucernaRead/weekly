# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P5 youth, P6 deep read.
# P5: Stray Kids Taipei Dome Dec 12 + Dec 5 concert-night review (filled 2026-12-06)
#     + AAA Kaohsiung review (Day 1 winners filled; Day 2 pending, evening
#     follow-up) + Ashin Dec 6 review (pending, evening follow-up).
# P6: Christmas-economy deep read — Dec 12, the busiest day; timeline Dec 7-13.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-it/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Giovani", "Lucerna", "第5版　Stray Kids　開唱夜　AAA　Stray Kids, notte dei concerti, AAA")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("Stray Kids大巨蛋，12月12日開唱", 32)
f.para("Stray Kids台北只有一場：世界巡演〈RUN IT TAIPEI〉12月12日（週六）晚上6點在台北大巨蛋開唱，票價2,880元到6,880元，VIP套票7,880元，門票還在賣。台北市政府把12月12日下午2點到晚上10點列為重大活動，散場時捷運國父紀念館站人多，要提早出門。")
f.para("同一個巡演的香港站12月5日在啟德體育園，現場情況請見右邊的現場框。第一次在台北大巨蛋開專場，對歌迷來說，是今年最重要的一晚。")
f.gloss("Gli Stray Kids suonano il 12 dicembre al Taipei Dome: è l'unico concerto a Taiwan, i biglietti sono ancora in vendita. Prezzi da 2.880 a 6.880 dollari; all'uscita la stazione MRT Sun Yat-sen Memorial Hall sarà affollata: esci in anticipo.")
f.title("12月5日，台港同夜開唱", 32)
f.para("12月5日（週六）晚上，台北和香港同一晚有四場大秀：劉若英《飛行日》巡演最終回，晚上6點30分在台北小巨蛋；韓國獨立搖滾JANNABI亞巡最終站，晚上6點在台北流行音樂中心；Stray Kids在香港啟德體育園；RubberBand《沐光公園》音樂會，晚上7點30分在西九文化區安盛竹翠公園。香港迪士尼聖誕音樂會最後兩場也在12月5日、6日晚上7點15分，鋼琴家涂毓麟和超過100位香港兒童合唱團一起演出。")
f.para("四場演出的現場情況，請見右邊的現場框。想去的人，要先查票價和交通：JANNABI票價1,980元到4,980元，Stray Kids香港站座位799港元到2,299港元，RubberBand票價580、780、980港元。")
f.gloss("La sera del 5 dicembre Taipei e Hong Kong ospitano quattro grandi spettacoli nella stessa notte: 劉若英 alla Taipei Arena, i JANNABI al Taipei Music Center, gli Stray Kids a Kai Tak, i RubberBand a West Kowloon. Anche gli ultimi due concerti natalizi Disney sono il 5 e il 6 dicembre, con il pianista 涂毓麟 e un coro di bambini.")
f.title("AAA高雄兩天，阿信小巨蛋開唱", 32)
f.para("第11屆AAA亞洲明星盛典12月5日（週六）、6日（週日）在高雄國家體育場連續兩天舉行，首度雙日，兩天一共10萬張門票售罄。12月5日由TWICE子瑜和ZEROBASEONE成韓彬主持，台灣代表告五人登台；12月6日由IVE張員瑛和池昌旭主持，子瑜改以歌手身分演出。得獎名單請見右邊的現場框。阿信第一次個人演唱會《ASHIN LIVE 阿信．創作現場｜不見不散》12月6日（週日）晚上7點在台北小巨蛋，阿信出道至今創作超過246首歌曲，票價800元到4,500元。現場情況請見右邊的現場框。")
f.gloss("L'11ª edizione degli AAA Asia Artist Awards è il 5 e 6 dicembre allo Stadio Nazionale di Kaohsiung: 100.000 biglietti esauriti in due giorni. 子瑜 presenta il primo giorno e il secondo canta. Il primo concerto solista di 阿信 è il 6 dicembre alla Taipei Arena, biglietti da 800 a 4.500 dollari.")
f.box("練習例子　Esempio di esercizio", [
    ("Stray Kids台北場最高票價6,880元，最低2,880元，6,880減2,880等於4,000元。RubberBand兩張980港元的票，980加980等於1,960港元。", "serif", False, INK, 22, 1.4),
    ("Calcola: quanto differiscono il biglietto più caro e quello più economico? Due biglietti da 980 dollari di Hong Kong: quanto in tutto?", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Hai capito?", 25)
f.ex("B1", "單選", "A", "Gli Stray Kids suonano a Taipei il 12 dicembre.",
     "Stray Kids台北演唱會在哪天？", opts=["A. 12月12日", "B. 12月5日", "C. 12月13日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Gli Stray Kids iniziano alle 18:00.",
     "Stray Kids台北場幾點開始？", opts=["A. 18:30", "B. 18:00", "C. 19:30"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "劉若英 canta alla Taipei Arena.",
     "12月5日劉若英在哪裡開唱？", opts=["A. 北流", "B. 啟德", "C. 台北小巨蛋"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "I biglietti dei JANNABI partono da 1.980 dollari.",
     "JANNABI台北場票價最低多少？", opts=["A. NT$800", "B. NT$1,980", "C. NT$4,980"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Gli AAA si tengono allo Stadio Nazionale di Kaohsiung.",
     "AAA今年在哪裡舉行？", opts=["A. 高雄國家體育場", "B. 台北小巨蛋", "C. 啟德體育園"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Il biglietto più caro per 阿信 costa 4.500 dollari.",
     "阿信個人演唱會票價最高多少？", opts=["A. NT$800", "B. NT$1,980", "C. NT$4,500"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Completare", 25)
f.ex("B1", "完成句子", "大巨蛋", "Gli Stray Kids suonano al Taipei Dome.",
     "Stray Kids台北場在___開唱。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "飛行日", "L'ultima tappa del tour 《飛行日》 di 劉若英.",
     "12月5日，劉若英《___》巡演最終回在小巨蛋。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "亞巡", "I JANNABI chiudono il tour asiatico.",
     "JANNABI這次是___最終站。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "沐光公園", "Concerto dei RubberBand, 《沐光公園》.",
     "RubberBand《___》音樂會在西九。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "10", "In due giorni gli AAA hanno esaurito 100.000 biglietti.",
     "AAA兩天一共___萬張門票售罄。", instr="Completare", size=22.5, gap=8)
f.ex("B1", "完成句子", "246", "阿信 ha scritto più di 246 canzoni dal suo debutto.",
     "阿信出道至今創作逾___首歌曲。", instr="Completare", size=22.5, gap=8)
f.head("算一算　Calcola", 25)
f.ex("B1", "單選", "B", "6.880 meno 2.880 fa 4.000.",
     "Stray Kids最高6,880元，最低2,880元，相差多少？", opts=["A. NT$3,000", "B. NT$4,000", "C. NT$2,000"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "980 più 980 fa 1.960.",
     "RubberBand兩張980港元的票，一共多少？", opts=["A. HK$980", "B. HK$2,940", "C. HK$1,960"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["劉若英", "JANNABI", "Stray Kids", "RubberBand"],
            ["小巨蛋18:30，巡演最終回", "北流18:00，亞巡最終站", "台北大巨蛋12月12日，台灣唯一一場", "西九19:30，《沐光公園》"],
            ["a", "b", "c", "d"],
            ["劉若英 canta l'ultima tappa del tour 《飛行日》 alla Taipei Arena alle 18:30.",
             "I JANNABI a Taipei iniziano alle 18:00: è l'ultima tappa del tour asiatico.",
             "Gli Stray Kids suonano al Taipei Dome il 12 dicembre: l'unico concerto a Taiwan.",
             "I RubberBand cantano 《沐光公園》 a West Kowloon alle 19:30."],
            instr="Abbinare")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的維多利亞港（資料照片）。香港今昔，海一樣藍。",
        "Photo: Unknown author — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Stray Kids小檔　Stray Kids", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：12月12日（六）18:00",
    "地點：台北大巨蛋，台灣唯一一場",
    "票價：2,880到6,880元，VIP 7,880元",
    "門票：還在賣",
    "交通：捷運國父紀念館站，散場人多",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "12月12日兩場大秀，你最想去哪一場？耶誕演唱會還是Stray Kids？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Il 12 dicembre due spettacoli: concerto di Natale o Stray Kids?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 418, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "12月5日開唱夜一覽　Concerti", 25, "sans", True, OLIVE); yy += 56
for t in [
    "劉若英：小巨蛋18:30，巡演最終回",
    "JANNABI：北流18:00，亞巡最終站",
    "Stray Kids：香港啟德體育園",
    "RubberBand：西九19:30，《沐光公園》",
    "迪士尼：12月5、6日19:15，城堡前舞台",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 436
p.rect(rx, by4, CW, 731, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "現場與得獎　Dal vivo", 25, "sans", True, OLIVE); yy += 56
for t in [
    "劉若英：小巨蛋3小時、27首歌；4年53城112場巡演落幕。",
    "JANNABI唱了《淚橋》。Stray Kids香港30首歌，安可兩次，8人全員。",
    "RubberBand：西九3小時、29首歌，安可兩次，6號唱了《夢之延續》。",
    "AAA第一天大賞：ATEEZ、RIIZE、ITZY；影帝金宣虎、影后高允真。告五人得獎，高允真一人拿三獎。第二天：TXT、CORTIS、NMIXX。",
    "第二天演員大賞：朴志訓、邊佑錫、金裕貞；阿信33首歌，安可兩次。",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "5 dicembre: 劉若英 27 canzoni; JANNABI; Stray Kids 30; RubberBand 29. AAA: ATEEZ, RIIZE, ITZY, TXT, CORTIS, NMIXX. 阿信: 33.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　Lettura approfondita", "Lucerna", "第6版　12月12日深讀　讀時間軸　12 dicembre in profondità, leggi la linea del tempo")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("12月12日星期六，本週最忙的一天", 32)
f.byline("本報訊　資料來源：活動公告，2026年11月30日整理")
f.para("12月12日（週六）是本週最忙的一天：耶誕城巨星演唱會晚上6點到10點在新北市民廣場，Stray Kids晚上6點在台北大巨蛋，德國聖誕市集台北場上午11點到晚上9點在圓山花博公園。同一晚兩場大秀、一個市集，先選一件，其他的留到下次。")
f.para("耶誕經濟有多大？新北耶誕城展45天，德國聖誕市集台北場84攤，香港冬日巡禮全城超過十萬份優惠。一個週末能花多少？先看時間軸，再看預算：演唱會免費入場，市集要看想買什麼，Stray Kids門票2,880元起。出門前問三個問題：時間幾點？地點在哪裡？預算多少？問完再出門。")
f.gloss("Il 12 dicembre è il giorno più intenso della settimana: concerto di Natale, Stray Kids e mercatino nello stesso giorno. La Christmasland dura 45 giorni, il mercatino tedesco di Taipei ha 84 bancarelle, il WinterFest di Hong Kong offre più di centomila sconti. Prima guarda la linea del tempo, poi il budget, poi scegli una cosa sola. Questo è fare una scelta.")
f.end_report()

# ---- chart: Dec 7-13 timeline (7 days, 6 intervals) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "Linea del tempo 7–13 dicembre　Una settimana in una riga — tutte le date importanti in una linea", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 6.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for i, d in enumerate(["12/7", "12/8", "12/9", "12/10", "12/11", "12/12", "12/13"]):
    x = X0 + i * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, d, 20, "serif", False, INK, anchor="middle")
EVENTS = [(0, "大雪新制"), (1, "阿凡達"), (4, "市集開幕"), (5, "演唱會"), (6, "菊展閉幕")]
for idx, name in EVENTS:
    x = X0 + idx * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/7 大雪、零股新制 · 12/8 阿凡達典藏版 · 12/11 市集開幕 · 12/12 演唱會 · 12/13 菊展閉幕。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "本週大事：大雪、零股新制、阿凡達典藏版、市集開幕、演唱會、菊展閉幕。", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Leggi la linea", 25)
e.ex("B2", "單選", "A", "Il 7 dicembre è 大雪, e entrano in vigore le nuove regole sulle 零股.",
     "時間軸上，最早的是哪一件大事？", opts=["A. 大雪、零股新制", "B. 演唱會", "C. 市集開幕"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Dal 7 all'8 dicembre passa 1 giorno.",
     "12月7日到12月8日，中間隔幾天？", opts=["A. 2天", "B. 1天", "C. 3天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "La mostra dei crisantemi è l'ultimo evento sulla linea.",
     "時間軸上，最晚的是哪一件？", opts=["A. 阿凡達典藏版", "B. 市集開幕", "C. 菊展閉幕"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Dall'11 al 13 dicembre passano 2 giorni.",
     "12月11日到12月13日，中間隔幾天？", opts=["A. 2天", "B. 1天", "C. 3天"], size=22.5, gap=8)
e.head("深讀測驗　Quiz di lettura", 25)
e.ex("B2", "單選", "B", "La sera del 12 dicembre ci sono il concerto e gli Stray Kids.",
     "12月12日晚上6點，台北和新北各有一場大秀，哪兩場？", opts=["A. 菊展和市集", "B. 耶誕演唱會和Stray Kids", "C. AAA和阿信"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Il mercatino tedesco di Natale a Taipei ha 84 bancarelle.",
     "德國聖誕市集台北場有幾攤？", opts=["A. 45攤", "B. 19攤", "C. 84攤"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "La Christmasland dura 45 giorni.",
     "新北耶誕城展幾天？", opts=["A. 45天", "B. 17天", "C. 7天"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Il concerto è dalle 18:00 alle 22:00.",
     "耶誕演唱會12月12日幾點到幾點？", opts=["A. 17:30到23:00", "B. 18:00到22:00", "C. 19:00到22:00"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Il WinterFest offre più di centomila sconti in tutta la città.",
     "香港冬日巡禮全城有多少優惠？", opts=["A. 一萬份", "B. 十萬份", "C. 超過十萬份"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Prima chiedi orario, luogo e budget.",
     "看活動之前，先問哪三個問題？", opts=["A. 時間、地點、預算", "B. 天氣、票價、交通", "C. 日期、人數、門票"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("填一填　Completare", 25)
e.ex("B2", "完成句子", "時間軸", "Prima guarda la linea del tempo, poi decidi dove andare.",
     "先看___，再決定去哪一件。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "忙", "Il 12 dicembre è il giorno più intenso della settimana.",
     "12月12日是本週最___的一天。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "取捨", "In un giorno non si può vedere tutto: bisogna scegliere.",
     "同一天看不完所有活動，要學會___。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "6", "Il concerto inizia alle 18:00.",
     "耶誕城巨星演唱會12月12日晚上___點開始。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "花博", "Il mercatino tedesco di Taipei è allo Yuanshan Expo Park.",
     "德國市集台北場在圓山___公園。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "2,880", "Biglietti Stray Kids da 2.880 dollari.",
     "Stray Kids門票___元起。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "13", "La mostra dei crisantemi dura solo fino al 13 dicembre.",
     "菊展12月___日閉幕。", instr="Completare", size=22.5, gap=8)
e.ex("B2", "完成句子", "45", "La Christmasland dura fino al 27 dicembre: 45 giorni.",
     "耶誕城展到12月27日，一共___天。", instr="Completare", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　I numeri in breve", 25, "sans", True, OLIVE); yy += 56
for t in [
    "耶誕演唱會：12月12、13日，19組歌手",
    "Stray Kids：台北唯一一場，門票還在賣",
    "德國市集：台北場84攤，三場最多",
    "耶誕城：11月13日到12月27日，一共45天",
    "冬日巡禮：全城超過十萬份優惠",
    "大雪：12月7日，二十四節氣第21個",
    "零股：12月7日起，9點開盤",
    "菊展：約13萬盆，12月13日閉幕",
    "阿凡達：典藏版12月8日，12段刪減片段",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "看活動三問　Tre domande", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，時間幾點？第二，地點在哪裡？第三，預算多少？三個問題問完，再出門。同一天看不完所有活動，先選一件最想看的，其他的看轉播、留到下次。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Prima di uscire chiediti tre cose: a che ora? Dove? Quanto costa? Scegli prima la cosa che vuoi vedere di più.", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
