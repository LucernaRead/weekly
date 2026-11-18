# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P5 youth, P6 deep read.
# P5: Hong Kong Christmas (WinterFest, Disneyland, esports finals at Christmasland).
# P6: Nov 23-29 deep read — one week, five big dates, timeline chart.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Juventude", "Lucerna", "第5版　香港聖誕　迪士尼　電競總決賽　O Natal de Hong Kong e as finais de esports")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("香港聖誕，中環先亮燈", 32)
f.para("香港聖誕，從中環開始。香港繽紛冬日巡禮的聖誕小鎮從11月18日開始，一直放到明年1月5日，一共49天，地點在中環皇后像廣場。巨型聖誕樹、燈飾和市集小木屋，全部免費入場，平日下午4點開到晚上11點30分，週末上午11點就開門。")
f.para("想逛街的人不要錯過：九龍灣MegaBox的聖誕音樂館從11月23日開始，一直放到明年1月3日；銅鑼灣白沙道11月27日到29日有氣球預熱活動；city'super的聖誕品味嘉年華在11月29日（週日）登場，地點在國際金融中心商場，中午12點到晚上9點。")
f.gloss("O Natal de Hong Kong começa em Central: a Christmas Town do WinterFest na Statue Square vai de 18 de nov. a 5 de jan. — 49 dias — entrada gratuita, com uma árvore gigante, luzes e barracas de mercado (dias úteis das 16h às 23h30, fins de semana a partir das 11h). O salão de música natalina do MegaBox abre em 23 de nov.; a Whitehead Road em Causeway Bay recebe um aquecimento com balões de 27 a 29 de nov.; o carnaval de Natal da city'super chega em 29 de nov. no IFC.")
f.title("迪士尼聖誕繼續，爵士音樂節閉幕", 32)
f.para("香港迪士尼聖誕從11月17日開始，一直放到明年1月3日，一共48天。魔雪奇緣世界有第一個冬日市集，11月19日起，城堡前有新的日間聖誕演出，米奇、米妮和史迪仔一起上台。晚上有聖誕樹亮燈禮，又有飄雪，又有無人機表演。")
f.para("第八屆國泰西九爵士音樂節在11月24日（週二）閉幕，肯尼·基在竹翠公園收尾。音樂節從11月13日開始，第一次橫跨兩個週末，是歷年最大的一次。聖誕音樂會在12月5日、6日還有兩場，喜歡音樂的人不要錯過。")
f.gloss("O Natal da Hong Kong Disneyland vai de 17 de nov. a 3 de jan. — 48 dias: primeiro mercado de inverno do World of Frozen, novo show diurno no castelo a partir de 19 de nov., e à noite, o acendimento da árvore, a neve e os drones. O 8º Cathay West Kowloon Jazz Festival termina na terça-feira, 24 de nov., com Kenny G no Bamboo Grove Park; os concertos de Natal voltam em 5 e 6 de dez.")
f.title("耶誕城電競總決賽，11月28日開打", 32)
f.para("喜歡打遊戲的人，新北耶誕城本週有大事：11月27日到29日，耶誕市集結合亞洲電子競技公開賽，有特色店家、聖誕老人見面會和舞台互動；11月28日、29日，《特戰英豪》與《英雄聯盟》總決賽登場。市集每天上午11點到晚上10點。")
f.para("打遊戲也要記得休息：看完比賽，就去市民廣場看主燈秀，燈光每半小時一次，每次5分鐘，亮到晚上11點。11月很熱鬧，出門之前，先列好想看的清單。")
f.gloss("Jogadores, anotem: o mercado de Natal de Nova Taipei (27 a 29 de nov., 11h às 22h) se junta ao aberto asiático de esports, e as finais de Valorant e League of Legends acontecem em 28 e 29 de nov. Depois das partidas, não perca o show de luzes na praça — a cada meia hora, 5 minutos, até as 23h.")
f.box("練習例子　Exemplo de prática", [
    ("阿芬想去中環聖誕小鎮，聖誕小鎮從11月18日到明年1月5日。11月18日到30日是13天，12月有31天，1月有5天，加起來一共49天。她選11月29日（週日）那天去，是本期出刊後的第一個週日。", "serif", False, INK, 22, 1.4),
    ("Números para praticar: de 18 a 30 de nov. são 13 dias, mais 31 em dezembro, mais 5 em janeiro = 49 dias. Ela vai no domingo, 29 de nov.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Entendeu?", 25)
f.ex("B1", "單選", "B", "A Christmas Town vai de 18 de nov. a 5 de jan.",
     "中環聖誕小鎮從哪天開始？", opts=["A. 11月17日", "B. 11月18日", "C. 11月23日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "A Christmas Town dura 49 dias.",
     "中環聖誕小鎮一共幾天？", opts=["A. 49天", "B. 48天", "C. 45天"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Kenny G fecha o festival em 24 nov.",
     "爵士音樂節誰收尾？", opts=["A. 戴安娜·克瑞兒", "B. 科里·黃", "C. 肯尼·基"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "As finais de esports acontecem em 28 e 29 de nov.",
     "耶誕城電競總決賽在哪兩天？", opts=["A. 11月27、28日", "B. 11月28、29日", "C. 11月29、30日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "O MegaBox abre seu salão de música natalina em 23 de nov.",
     "MegaBox聖誕音樂館從哪天開始？", opts=["A. 11月23日", "B. 11月18日", "C. 11月17日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "O carnaval é no domingo, 29 de nov., no IFC.",
     "city'super聖誕品味嘉年華在哪天？", opts=["A. 11月27日", "B. 11月29日", "C. 12月5日"], size=22.5, gap=8)
f.head("填一填　Completar", 25)
f.ex("B1", "完成句子", "市集", "World of Frozen recebe seu primeiro mercado de inverno.",
     "魔雪奇緣世界有第一個冬日___。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "亮燈禮", "A cerimônia de acendimento da árvore fecha a noite.",
     "晚上有聖誕樹___。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "爵士", "Jazz junto ao porto, grátis ao ar livre.",
     "西九音樂節是___音樂節。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "免費", "A entrada na Christmas Town é gratuita.",
     "中環聖誕小鎮入場是___的。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "總決賽", "As finais de esports acontecem em 28 e 29 de nov.",
     "11月28、29日，耶誕城有電競___。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "耶誕", "O mercado de Natal vai de 27 a 29 de nov.",
     "新北耶誕城有___市集。", instr="Completar", size=22.5, gap=8)
f.head("算一算　Calcule", 25)
f.ex("B1", "單選", "B", "De 17 a 30 nov. são 14 dias, mais 31 em dezembro, mais 3 em janeiro = 48.",
     "迪士尼聖誕11月17日到明年1月3日，一共幾天？", opts=["A. 38天", "B. 48天", "C. 58天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "De 18 a 30 de nov. são 13 dias, mais 31, mais 5 = 49.",
     "中環聖誕小鎮11月18日到明年1月5日，一共幾天？", opts=["A. 49天", "B. 48天", "C. 45天"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["市集", "亮燈禮", "爵士", "打卡"],
            ["賣東西、逛街的地方", "點亮聖誕樹的儀式", "一種自由的音樂", "拍照標記地點、分享到社群"],
            ["a", "b", "c", "d"],
            ["市集 — um mercado.",
             "亮燈禮 — a cerimônia de acendimento da árvore.",
             "爵士 — música jazz.",
             "打卡 — fazer check-in com uma foto nas redes sociais."],
            instr="Relacionar")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的維多利亞港（資料照片）。香港今昔，海一樣藍。",
        "Foto: autor desconhecido — domínio público (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "迪士尼聖誕小檔　Ficha da Disney", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：11月17日到明年1月3日，一共48天",
    "冬日市集：魔雪奇緣世界，第一個",
    "新演出：11月19日起，城堡前日間演出",
    "亮燈禮：晚上，聖誕樹亮燈、飄雪、無人機",
    "音樂會：11月21、22日和12月5、6日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　E você?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想看中環聖誕小鎮，還是迪士尼聖誕？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Você prefere ver a Christmas Town de Central ou o Natal da Disneyland?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 418, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "香港本週節目　Hong Kong", 25, "sans", True, OLIVE); yy += 56
for t in [
    "聖誕小鎮：11月18日起，中環",
    "MegaBox聖誕音樂館：11月23日起",
    "爵士閉幕：11月24日，肯尼·基",
    "白沙道氣球：11月27到29日",
    "city'super嘉年華：11月29日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 436
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "耶誕城電競時間表　Datas esports", 25, "sans", True, OLIVE); yy += 56
for t in [
    "市集：11月27日到29日，每天11:00到22:00",
    "總決賽：11月28日、29日",
    "《特戰英豪》總決賽、《英雄聯盟》總決賽",
    "主燈秀：每日17:30到23:00，每半小時一次",
    "每次5分鐘；看完比賽去看燈",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　Leitura aprofundada", "Lucerna", "第6版　11月23日到29日深讀　讀時間軸　Uma semana, cinco datas importantes")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("11月23日到29日，一週五件大事", 32)
f.byline("Reportagem da redação　Fonte: anúncios de eventos compilados em 16 de nov.")
f.para("11月23日（週一）到11月29日（週日），一週有五件大事：週一，九龍灣MegaBox聖誕音樂館開幕；週二，西九爵士音樂節閉幕，肯尼·基收尾；週五，黑色星期五，新北耶誕市集開市；週六，耶誕城電競總決賽第一天，聖誕老人秘密王國開幕；週日，deTour設計節最後一天，city'super聖誕品味嘉年華登場。")
f.para("怎麼辦？先選一件，再看轉播——五件事只能取捨。市集和設計節在街上，去現場最熱鬧；電競總決賽在家看轉播，結果一樣看得到；去不了的，留到下次。")
f.gloss("De segunda, 23, a domingo, 29 de nov., são cinco datas importantes: o MegaBox abre na segunda, o festival de jazz termina na terça, a Black Friday e o mercado de Natal abrem na sexta, as finais de esports e o Reino Secreto do Papai Noel abrem no sábado, e a deTour termina no domingo com o carnaval da city'super. Uma só pessoa não consegue ver tudo. Escolha uma, assista ao resto na tela e confira os horários antes de sair.")
f.end_report()

# ---- chart: Nov 23-29 timeline (7 days, 6 intervals) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "11月23日到29日時間軸　Uma semana numa linha do tempo — todas as datas importantes numa linha", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 6.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for d in range(23, 30):
    x = X0 + (d - 23) * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, f"11/{d}", 20, "serif", False, INK, anchor="middle")
EVENTS = [(23, "MegaBox開幕"), (24, "爵士閉幕"), (27, "黑色星期五"), (28, "電競總決賽"), (29, "設計節閉幕")]
for t, name in EVENTS:
    x = X0 + (t - 23) * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "11/23 MegaBox開幕 · 11/24 爵士閉幕 · 11/27 黑色星期五 · 11/28 電競總決賽 · 11/29 設計節閉幕。同一週，五件大事，先選一件。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Cronologia: MegaBox 23 de nov., jazz 24 de nov., Black Friday 27 de nov., finais 28 de nov., deTour 29 de nov.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Leia a linha do tempo", 25)
e.ex("B2", "單選", "A", "O MegaBox abre em 23 de nov., o primeiro marco.",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. MegaBox聖誕音樂館開幕", "B. 爵士音樂節閉幕", "C. 電競總決賽"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "De 23 a 27 de nov. são 4 dias.",
     "MegaBox 11月23日開幕，黑色星期五11月27日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "De 24 a 29 de nov. são 5 dias.",
     "爵士音樂節11月24日閉幕，設計節11月29日閉幕，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "A deTour termina em 29 de nov., o último marco.",
     "時間軸上，最晚的是哪一件？", opts=["A. 設計節11月29日閉幕", "B. 黑色星期五", "C. MegaBox開幕"], size=22.5, gap=8)
e.head("深讀測驗　Quiz de leitura", 25)
e.ex("B2", "單選", "B", "Uma só pessoa não consegue ver os cinco eventos numa semana.",
     "11月23日到29日五件大事，一個人看得完嗎？", opts=["A. 看得完，都在同一個地方", "B. 看不完，要選一件", "C. 看得完，都在早上"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Veja o mercado ao vivo, as finais na tela.",
     "看市集和看電競總決賽，最好的辦法是什麼？", opts=["A. 市集去現場，總決賽看轉播", "B. 兩件都不要看", "C. 只看黑色星期五"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "A deTour termina em 29 de nov.",
     "deTour設計節展到哪天？", opts=["A. 11月22日", "B. 11月24日", "C. 11月29日"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "O mercado de Natal vai de 27 a 29 de nov.",
     "新北耶誕市集在哪幾天？", opts=["A. 11月20到22日", "B. 11月27到29日", "C. 12月4到6日"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "O Reino Secreto do Papai Noel abre em 28 de nov.",
     "聖誕老人秘密王國從哪天開始？", opts=["A. 11月28日", "B. 11月23日", "C. 12月5日"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "O carnaval é no domingo, 29 de nov., no IFC.",
     "city'super聖誕品味嘉年華在哪裡舉行？", opts=["A. 中環皇后像廣場", "B. 九龍灣MegaBox", "C. 國際金融中心商場"], size=22.5, gap=8)
e.head("填一填　Completar", 25)
e.ex("B2", "完成句子", "時間軸", "Leia a linha do tempo para planejar a semana.",
     "先看___，再決定去哪一件。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "轉播", "Assista às finais na tela.",
     "電競總決賽在家看___就好。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "取捨", "Não dá para ver tudo: escolha.",
     "五件大事同一週，要學會___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "閉幕", "O festival de jazz termina em 24 de nov.",
     "爵士音樂節11月24日___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "開幕", "A Christmas Town abriu em 18 de nov.",
     "中環聖誕小鎮11月18日___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "市集", "O mercado de Natal vai de 27 a 29 de nov.",
     "11月27日到29日，新北有耶誕___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "4", "De 23 a 27 de nov. são 4 dias.",
     "MegaBox 11月23日開幕，黑色星期五11月27日，中間隔___天。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "5", "Cinco datas importantes caem na mesma semana.",
     "11月23日到29日一共有___件大事。", instr="Completar", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　Em números", 25, "sans", True, OLIVE); yy += 56
for t in [
    "五件大事：開幕、閉幕、黑色星期五、總決賽、嘉年華",
    "時間：11/23、11/24、11/27、",
    "11/28、11/29",
    "金馬報名：587部影片",
    "耶誕城：11月13日到12月27日，一共45天",
    "迪士尼聖誕：11月17日到1月3日，一共48天",
    "中環聖誕小鎮：11月18日到1月5日，一共49天",
    "設計節：11月20日到29日，一共10天",
    "主燈秀：每半小時一次，每次5分鐘",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "看活動三問　Três perguntas", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，時間幾點？第二，地點在哪裡？第三，只能選幾件？三個問題問完，再出門。同一週看不完五件大事，先選一件最想看的，其他的看轉播、留到下次。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Três perguntas antes de sair: a que horas? Onde? Quantos você realmente consegue ver? Escolha o que você mais quer; assista ao resto na tela.", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
