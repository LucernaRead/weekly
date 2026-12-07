# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P5 youth, P6 deep read.
# P5: Stray Kids Taipei Dome Dec 12 + Dec 5 concert-night review (filled 2026-12-06)
#     + AAA Kaohsiung review (Day 1 winners filled; Day 2 pending, evening
#     follow-up) + Ashin Dec 6 review (pending, evening follow-up).
# P6: Christmas-economy deep read — Dec 12, the busiest day; timeline Dec 7-13.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("Jovens　Youth", "Lucerna", "Página 5　Stray Kids　A noite dos concertos　AAA　Stray Kids, concert night and AAA")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("Stray Kids大巨蛋，12月12日開唱", 32)
f.para("Stray Kids台北只有一場：世界巡演〈RUN IT TAIPEI〉12月12日（週六）晚上6點在台北大巨蛋開唱，票價2,880元到6,880元，VIP套票7,880元，門票還在賣。台北市政府把12月12日下午2點到晚上10點列為重大活動，散場時捷運國父紀念館站人多，要提早出門。")
f.para("同一個巡演的香港站12月5日在啟德體育園，現場情況請見右邊的現場框。第一次在台北大巨蛋開專場，對歌迷來說，是今年最重要的一晚。")
f.gloss("Os Stray Kids atuam a 12 de dezembro no Taipei Dome: é o único concerto em Taiwan, ainda há bilhetes à venda. Preços de 2.880 a 6.880 dólares; à saída, a estação de metro Sun Yat-sen Memorial Hall estará cheia: sai mais cedo.")
f.title("12月5日，台港同夜開唱", 32)
f.para("12月5日（週六）晚上，台北和香港同一晚有四場大秀：劉若英《飛行日》巡演最終回，晚上6點30分在台北小巨蛋；韓國獨立搖滾JANNABI亞巡最終站，晚上6點在台北流行音樂中心；Stray Kids在香港啟德體育園；RubberBand《沐光公園》音樂會，晚上7點30分在西九文化區安盛竹翠公園。香港迪士尼聖誕音樂會最後兩場也在12月5日、6日晚上7點15分，鋼琴家涂毓麟和超過100位香港兒童合唱團一起演出。")
f.para("四場演出的現場情況，請見右邊的現場框。想去的人，要先查票價和交通：JANNABI票價1,980元到4,980元，Stray Kids香港站座位799港元到2,299港元，RubberBand票價580、780、980港元。")
f.gloss("Na noite de 5 de dezembro, Taipé e Hong Kong têm quatro grandes espetáculos na mesma noite: 劉若英 na Taipei Arena, os JANNABI no Taipei Music Center, os Stray Kids em Kai Tak, os RubberBand em West Kowloon. Os dois últimos concertos de Natal da Disney também são a 5 e 6 de dezembro, com o pianista 涂毓麟 e um coro infantil.")
f.title("AAA高雄兩天，阿信小巨蛋開唱", 32)
f.para("第11屆AAA亞洲明星盛典12月5日（週六）、6日（週日）在高雄國家體育場連續兩天舉行，首度雙日，兩天一共10萬張門票售罄。12月5日由TWICE子瑜和ZEROBASEONE成韓彬主持，台灣代表告五人登台；12月6日由IVE張員瑛和池昌旭主持，子瑜改以歌手身分演出。得獎名單請見右邊的現場框。阿信第一次個人演唱會《ASHIN LIVE 阿信．創作現場｜不見不散》12月6日（週日）晚上7點在台北小巨蛋，阿信出道至今創作超過246首歌曲，票價800元到4,500元。現場情況請見右邊的現場框。")
f.gloss("A 11.ª edição dos AAA Asia Artist Awards é a 5 e 6 de dezembro no Estádio Nacional de Kaohsiung: 100 mil bilhetes esgotados em dois dias. 子瑜 apresenta no primeiro dia e no segundo canta. O primeiro concerto a solo de 阿信 é a 6 de dezembro na Taipei Arena, bilhetes de 800 a 4.500 dólares.")
f.box("Exercício　Practice example", [
    ("Stray Kids台北場最高票價6,880元，最低2,880元，6,880減2,880等於4,000元。RubberBand兩張980港元的票，980加980等於1,960港元。", "serif", False, INK, 22, 1.4),
    ("Calcula: qual é a diferença entre o bilhete mais caro e o mais barato? Dois bilhetes de 980 dólares de Hong Kong: quanto ao todo?", "sans", False, GREY, 19.5, 1.35),
])
f.head("Percebeste?　Did you get it?", 25)
f.ex("B1", "單選", "A", "Os Stray Kids atuam em Taipé a 12 de dezembro.",
     "Stray Kids台北演唱會在哪天？", opts=["A. 12月12日", "B. 12月5日", "C. 12月13日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Os Stray Kids começam às 18h00.",
     "Stray Kids台北場幾點開始？", opts=["A. 18:30", "B. 18:00", "C. 19:30"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "劉若英 canta na Taipei Arena.",
     "12月5日劉若英在哪裡開唱？", opts=["A. 北流", "B. 啟德", "C. 台北小巨蛋"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Os bilhetes dos JANNABI começam nos 1.980 dólares.",
     "JANNABI台北場票價最低多少？", opts=["A. NT$800", "B. NT$1,980", "C. NT$4,980"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Os AAA realizam-se no Estádio Nacional de Kaohsiung.",
     "AAA今年在哪裡舉行？", opts=["A. 高雄國家體育場", "B. 台北小巨蛋", "C. 啟德體育園"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "O bilhete mais caro para 阿信 custa 4.500 dólares.",
     "阿信個人演唱會票價最高多少？", opts=["A. NT$800", "B. NT$1,980", "C. NT$4,500"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("Completar　Fill in", 25)
f.ex("B1", "完成句子", "大巨蛋", "Os Stray Kids atuam no Taipei Dome.",
     "Stray Kids台北場在___開唱。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "飛行日", "A última etapa da digressão 《飛行日》 de 劉若英.",
     "12月5日，劉若英《___》巡演最終回在小巨蛋。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "亞巡", "Os JANNABI encerram a digressão asiática.",
     "JANNABI這次是___最終站。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "沐光公園", "Concerto dos RubberBand, 《沐光公園》.",
     "RubberBand《___》音樂會在西九。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "10", "Em dois dias, os AAA esgotaram 100 mil bilhetes.",
     "AAA兩天一共___萬張門票售罄。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "246", "阿信 escreveu mais de 246 canções desde a estreia.",
     "阿信出道至今創作逾___首歌曲。", instr="Completar", size=22.5, gap=8)
f.head("Calcula　Work it out", 25)
f.ex("B1", "單選", "B", "6.880 menos 2.880 é igual a 4.000.",
     "Stray Kids最高6,880元，最低2,880元，相差多少？", opts=["A. NT$3,000", "B. NT$4,000", "C. NT$2,000"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "980 mais 980 é igual a 1.960.",
     "RubberBand兩張980港元的票，一共多少？", opts=["A. HK$980", "B. HK$2,940", "C. HK$1,960"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["劉若英", "JANNABI", "Stray Kids", "RubberBand"],
            ["小巨蛋18:30，巡演最終回", "北流18:00，亞巡最終站", "台北大巨蛋12月12日，台灣唯一一場", "西九19:30，《沐光公園》"],
            ["a", "b", "c", "d"],
            ["劉若英 — 《飛行日》 final, Taipei Arena 18h30.",
             "JANNABI em Taipé, 18h00: a última paragem da digressão asiática.",
             "Stray Kids, Taipei Dome 12/12: único concerto em Taiwan.",
             "Os RubberBand cantam 《沐光公園》 em West Kowloon às 19h30."],
            instr="Relacionar")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的維多利亞港（資料照片）。香港今昔，海一樣藍。",
        "Photo: Unknown author — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Ficha Stray Kids　Stray Kids file", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "E tu?　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "Dois espetáculos a 12 de dezembro: Natal ou Stray Kids?", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Dois espetáculos a 12 de dezembro: Natal ou Stray Kids?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 418, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "Noite de concertos　Concertos", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "Ao vivo　Live reports", 25, "sans", True, OLIVE); yy += 56
for t in [
    "劉若英：小巨蛋3小時、27首歌；4年53城112場巡演落幕。",
    "JANNABI唱了《淚橋》。Stray Kids香港30首歌，安可兩次，8人全員。",
    "RubberBand：西九3小時、29首歌，安可兩次，6號唱了《夢之延續》。",
    "AAA第一天大賞：ATEEZ、RIIZE、ITZY；影帝金宣虎、影后高允真。告五人得獎，高允真一人拿三獎。第二天：TXT、CORTIS、NMIXX。",
    "第二天演員大賞：朴志訓、邊佑錫、金裕貞；阿信33首歌，安可兩次。",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "5 de dezembro: 劉若英, 27 canções; JANNABI; Stray Kids, 30; RubberBand, 29. AAA: ATEEZ, RIIZE, ITZY, TXT, CORTIS, NMIXX. 阿信: 33.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("Leitura aprofundada　Deep read", "Lucerna", "Página 6　12 de dezembro em profundidade　Lê a linha do tempo　Dec 12 in depth, read the timeline")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("12月12日星期六，本週最忙的一天", 32)
f.byline("本報訊　資料來源：活動公告，2026年11月30日整理")
f.para("12月12日（週六）是本週最忙的一天：耶誕城巨星演唱會晚上6點到10點在新北市民廣場，Stray Kids晚上6點在台北大巨蛋，德國聖誕市集台北場上午11點到晚上9點在圓山花博公園。同一晚兩場大秀、一個市集，先選一件，其他的留到下次。")
f.para("耶誕經濟有多大？新北耶誕城展45天，德國聖誕市集台北場84攤，香港冬日巡禮全城超過十萬份優惠。一個週末能花多少？先看時間軸，再看預算：演唱會免費入場，市集要看想買什麼，Stray Kids門票2,880元起。出門前問三個問題：時間幾點？地點在哪裡？預算多少？問完再出門。")
f.gloss("12 de dezembro é o dia mais cheio da semana: concerto de Natal, Stray Kids e mercado no mesmo dia. A Christmasland dura 45 dias, o mercado alemão de Taipé tem 84 bancas, o WinterFest de Hong Kong tem mais de cem mil ofertas. Primeiro vê a linha do tempo, depois o orçamento, depois escolhe uma coisa. Isto é fazer uma escolha.")
f.end_report()

# ---- chart: Dec 7-13 timeline (7 days, 6 intervals) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "Linha do tempo de 7 a 13 de dezembro　Uma semana numa linha — as datas importantes", 27, "sans", True, OLIVE)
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
e.head("Lê a linha　Read the timeline", 25)
e.ex("B2", "單選", "A", "7 de dezembro é 大雪, e entram em vigor as novas regras das 零股.",
     "時間軸上，最早的是哪一件大事？", opts=["A. 大雪、零股新制", "B. 演唱會", "C. 市集開幕"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "De 7 a 8 de dezembro passa 1 dia.",
     "12月7日到12月8日，中間隔幾天？", opts=["A. 2天", "B. 1天", "C. 3天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "A exposição de crisântemos é o último evento na linha do tempo.",
     "時間軸上，最晚的是哪一件？", opts=["A. 阿凡達典藏版", "B. 市集開幕", "C. 菊展閉幕"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "De 11 a 13 de dezembro passam 2 dias.",
     "12月11日到12月13日，中間隔幾天？", opts=["A. 2天", "B. 1天", "C. 3天"], size=22.5, gap=8)
e.head("Quiz de leitura　Deep-read quiz", 25)
e.ex("B2", "單選", "B", "Noite de 12 de dezembro: concerto de Natal e Stray Kids.",
     "12月12日晚上6點，台北和新北各有一場大秀，哪兩場？", opts=["A. 菊展和市集", "B. 耶誕演唱會和Stray Kids", "C. AAA和阿信"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "O mercado alemão de Natal em Taipé tem 84 bancas.",
     "德國聖誕市集台北場有幾攤？", opts=["A. 45攤", "B. 19攤", "C. 84攤"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "A Christmasland dura 45 dias.",
     "新北耶誕城展幾天？", opts=["A. 45天", "B. 17天", "C. 7天"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "O concerto é das 18h00 às 22h00.",
     "耶誕演唱會12月12日幾點到幾點？", opts=["A. 17:30到23:00", "B. 18:00到22:00", "C. 19:00到22:00"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "O WinterFest tem mais de cem mil ofertas em toda a cidade.",
     "香港冬日巡禮全城有多少優惠？", opts=["A. 一萬份", "B. 十萬份", "C. 超過十萬份"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Primeiro pergunta a hora, o lugar e o orçamento.",
     "看活動之前，先問哪三個問題？", opts=["A. 時間、地點、預算", "B. 天氣、票價、交通", "C. 日期、人數、門票"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("Completar　Fill in", 25)
e.ex("B2", "完成句子", "時間軸", "Primeiro vê a linha do tempo, depois decide a que ir.",
     "先看___，再決定去哪一件。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "忙", "12 de dezembro é o dia mais cheio da semana.",
     "12月12日是本週最___的一天。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "取捨", "Num só dia não dá para ver tudo: é preciso escolher.",
     "同一天看不完所有活動，要學會___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "6", "O concerto começa às 18h00.",
     "耶誕城巨星演唱會12月12日晚上___點開始。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "花博", "O mercado alemão de Taipé é no Yuanshan Expo Park.",
     "德國市集台北場在圓山___公園。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "2,880", "Bilhetes Stray Kids a partir de 2.880 dólares.",
     "Stray Kids門票___元起。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "13", "A exposição de crisântemos dura só até 13 de dezembro.",
     "菊展12月___日閉幕。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "45", "A Christmasland dura até 27 de dezembro: 45 dias no total.",
     "耶誕城展到12月27日，一共___天。", instr="Completar", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Números　By the numbers", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "3 perguntas　Three questions", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，時間幾點？第二，地點在哪裡？第三，預算多少？三個問題問完，再出門。同一天看不完所有活動，先選一件最想看的，其他的看轉播、留到下次。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Antes de sair, pergunta três coisas: a que horas? Onde? Quanto custa? Escolhe primeiro a coisa que mais queres ver.", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
