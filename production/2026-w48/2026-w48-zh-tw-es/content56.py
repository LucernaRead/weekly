# -*- coding: utf-8 -*-
# W48 zh-tw core, VOL.5: P5 youth, P6 deep read.
# P5: Hong Kong Christmas (WinterFest, Disneyland, esports finals at Christmasland).
# P6: Nov 23-29 deep read — one week, five big dates, timeline chart.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-tw-es/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Juventud", "Lucerna", "第5版　香港聖誕　迪士尼　電競總決賽　La Navidad de Hong Kong y las finales de esports")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("香港聖誕，中環先亮燈", 32)
f.para("香港聖誕，從中環開始。香港繽紛冬日巡禮的聖誕小鎮從11月18日開始，一直放到明年1月5日，一共49天，地點在中環皇后像廣場。巨型聖誕樹、燈飾和市集小木屋，全部免費入場，平日下午4點開到晚上11點30分，週末上午11點就開門。")
f.para("想逛街的人不要錯過：九龍灣MegaBox的聖誕音樂館從11月23日開始，一直放到明年1月3日；銅鑼灣白沙道11月27日到29日有氣球預熱活動；city'super的聖誕品味嘉年華在11月29日（週日）登場，地點在國際金融中心商場，中午12點到晚上9點。")
f.gloss("La Navidad de Hong Kong empieza en Central: la Christmas Town de WinterFest en Statue Square dura del 18 de nov. al 5 de ene. — 49 días — entrada gratuita, con un árbol gigante, luces y casetas de mercado (entre semana 16:00-23:30, fines de semana desde las 11:00). El salón de música navideña de MegaBox abre el 23 de nov.; Whitehead Road en Causeway Bay acoge un calentamiento con globos del 27 al 29 de nov.; el carnaval navideño de city'super llega el 29 de nov. a IFC.")
f.title("迪士尼聖誕繼續，爵士音樂節閉幕", 32)
f.para("香港迪士尼聖誕從11月17日開始，一直放到明年1月3日，一共48天。魔雪奇緣世界有第一個冬日市集，11月19日起，城堡前有新的日間聖誕演出，米奇、米妮和史迪仔一起上台。晚上有聖誕樹亮燈禮，又有飄雪，又有無人機表演。")
f.para("第八屆國泰西九爵士音樂節在11月24日（週二）閉幕，肯尼·基在竹翠公園收尾。音樂節從11月13日開始，第一次橫跨兩個週末，是歷年最大的一次。聖誕音樂會在12月5日、6日還有兩場，喜歡音樂的人不要錯過。")
f.gloss("La Navidad de Hong Kong Disneyland dura del 17 de nov. al 3 de ene. — 48 días: primer mercado de invierno de World of Frozen, nuevo espectáculo diurno en el castillo desde el 19 de nov., y por la noche, el encendido del árbol, la nieve y los drones. El 8.º Cathay West Kowloon Jazz Festival termina el martes 24 de nov. con Kenny G en Bamboo Grove Park; los conciertos de Navidad vuelven el 5-6 de dic.")
f.title("耶誕城電競總決賽，11月28日開打", 32)
f.para("喜歡打遊戲的人，新北耶誕城本週有大事：11月27日到29日，耶誕市集結合亞洲電子競技公開賽，有特色店家、聖誕老人見面會和舞台互動；11月28日、29日，《特戰英豪》與《英雄聯盟》總決賽登場。市集每天上午11點到晚上10點。")
f.para("打遊戲也要記得休息：看完比賽，就去市民廣場看主燈秀，燈光每半小時一次，每次5分鐘，亮到晚上11點。11月很熱鬧，出門之前，先列好想看的清單。")
f.gloss("Jugadores, tomad nota: el mercado navideño de Nueva Taipei (27-29 de nov., 11:00-22:00) se suma al abierto asiático de esports, y las finales de Valorant y League of Legends se juegan el 28-29 de nov. Después de los partidos, no os perdáis el espectáculo de luces en la plaza — cada media hora, 5 minutos, hasta las 23:00.")
f.box("練習例子　Ejemplo de práctica", [
    ("阿芬想去中環聖誕小鎮，聖誕小鎮從11月18日到明年1月5日。11月18日到30日是13天，12月有31天，1月有5天，加起來一共49天。她選11月29日（週日）那天去，是本期出刊後的第一個週日。", "serif", False, INK, 22, 1.4),
    ("Practicar números: del 18 al 30 de nov. son 13 días, más 31 en diciembre, más 5 en enero = 49 días. Va el domingo 29 de nov.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　¿Lo entendiste?", 25)
f.ex("B1", "單選", "B", "La Christmas Town dura del 18 de nov. al 5 de ene.",
     "中環聖誕小鎮從哪天開始？", opts=["A. 11月17日", "B. 11月18日", "C. 11月23日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "La Christmas Town dura 49 días.",
     "中環聖誕小鎮一共幾天？", opts=["A. 49天", "B. 48天", "C. 45天"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Kenny G cierra el festival el 24 nov.",
     "爵士音樂節誰收尾？", opts=["A. 戴安娜·克瑞兒", "B. 科里·黃", "C. 肯尼·基"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Las finales de esports se juegan el 28-29 de nov.",
     "耶誕城電競總決賽在哪兩天？", opts=["A. 11月27、28日", "B. 11月28、29日", "C. 11月29、30日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "MegaBox abre su salón de música navideña el 23 de nov.",
     "MegaBox聖誕音樂館從哪天開始？", opts=["A. 11月23日", "B. 11月18日", "C. 11月17日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "El carnaval es el domingo 29 de nov., en IFC.",
     "city'super聖誕品味嘉年華在哪天？", opts=["A. 11月27日", "B. 11月29日", "C. 12月5日"], size=22.5, gap=8)
f.head("填一填　Completar", 25)
f.ex("B1", "完成句子", "市集", "World of Frozen acoge su primer mercado de invierno.",
     "魔雪奇緣世界有第一個冬日___。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "亮燈禮", "La ceremonia de encendido del árbol cierra la noche.",
     "晚上有聖誕樹___。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "爵士", "Jazz junto al puerto, gratis al aire libre.",
     "西九音樂節是___音樂節。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "免費", "La entrada a la Christmas Town es gratuita.",
     "中環聖誕小鎮入場是___的。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "總決賽", "Las finales de esports se juegan el 28-29 de nov.",
     "11月28、29日，耶誕城有電競___。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "耶誕", "El mercado navideño dura del 27 al 29 de nov.",
     "新北耶誕城有___市集。", instr="Completar", size=22.5, gap=8)
f.head("算一算　Calcula", 25)
f.ex("B1", "單選", "B", "Del 17 al 30 nov. son 14 días, más 31 en diciembre, más 3 en enero = 48.",
     "迪士尼聖誕11月17日到明年1月3日，一共幾天？", opts=["A. 38天", "B. 48天", "C. 58天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Del 18 al 30 de nov. son 13 días, más 31, más 5 = 49.",
     "中環聖誕小鎮11月18日到明年1月5日，一共幾天？", opts=["A. 49天", "B. 48天", "C. 45天"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["市集", "亮燈禮", "爵士", "打卡"],
            ["賣東西、逛街的地方", "點亮聖誕樹的儀式", "一種自由的音樂", "拍照標記地點、分享到社群"],
            ["a", "b", "c", "d"],
            ["市集 — un mercado.",
             "亮燈禮 — la ceremonia de encendido del árbol.",
             "爵士 — música jazz.",
             "打卡 — registrarse con una foto en redes sociales."],
            instr="Relacionar")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的維多利亞港（資料照片）。香港今昔，海一樣藍。",
        "Foto: autor desconocido — dominio público (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "迪士尼聖誕小檔　Ficha de Disney", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "你呢？　¿Y tú?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想看中環聖誕小鎮，還是迪士尼聖誕？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "¿Preferirías ver la Christmas Town de Central o la Navidad de Disneyland?", 20, "sans", False, GREY, CW - 44, 1.3)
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
p.text(rx + 22, yy + 26, "耶誕城電競時間表　Fechas esport", 25, "sans", True, OLIVE); yy += 56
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
p.band("深讀　Lectura a fondo", "Lucerna", "第6版　11月23日到29日深讀　讀時間軸　Una semana, cinco grandes fechas")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("11月23日到29日，一週五件大事", 32)
f.byline("Reportaje de redacción　Fuente: anuncios de eventos recopilados el 16 de nov.")
f.para("11月23日（週一）到11月29日（週日），一週有五件大事：週一，九龍灣MegaBox聖誕音樂館開幕；週二，西九爵士音樂節閉幕，肯尼·基收尾；週五，黑色星期五，新北耶誕市集開市；週六，耶誕城電競總決賽第一天，聖誕老人秘密王國開幕；週日，deTour設計節最後一天，city'super聖誕品味嘉年華登場。")
f.para("怎麼辦？先選一件，再看轉播——五件事只能取捨。市集和設計節在街上，去現場最熱鬧；電競總決賽在家看轉播，結果一樣看得到；去不了的，留到下次。")
f.gloss("Del lunes 23 al domingo 29 de nov. hay cinco grandes fechas: MegaBox abre el lunes, el festival de jazz termina el martes, el Black Friday y el mercado navideño abren el viernes, las finales de esports y el Reino Secreto de Papá Noel abren el sábado, y deTour termina el domingo con el carnaval de city'super. Una sola persona no puede verlo todo. Elige una, mira el resto en pantalla y comprueba los horarios antes de salir.")
f.end_report()

# ---- chart: Nov 23-29 timeline (7 days, 6 intervals) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "11月23日到29日時間軸　Una semana en una línea de tiempo — todas las grandes fechas en una línea", 27, "sans", True, OLIVE)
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
p.text(MX, chart_end + 56, "Cronología: MegaBox 23 de nov., jazz 24 de nov., Black Friday 27 de nov., finales 28 de nov., deTour 29 de nov.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Lee la línea de tiempo", 25)
e.ex("B2", "單選", "A", "MegaBox abre el 23 de nov., el primer hito.",
     "時間軸上，最早開始的是哪一件大事？", opts=["A. MegaBox聖誕音樂館開幕", "B. 爵士音樂節閉幕", "C. 電競總決賽"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "Del 23 al 27 de nov. son 4 días.",
     "MegaBox 11月23日開幕，黑色星期五11月27日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Del 24 al 29 de nov. son 5 días.",
     "爵士音樂節11月24日閉幕，設計節11月29日閉幕，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "deTour termina el 29 de nov., el último hito.",
     "時間軸上，最晚的是哪一件？", opts=["A. 設計節11月29日閉幕", "B. 黑色星期五", "C. MegaBox開幕"], size=22.5, gap=8)
e.head("深讀測驗　Quiz de lectura a fondo", 25)
e.ex("B2", "單選", "B", "Una sola persona no puede ver los cinco eventos en una semana.",
     "11月23日到29日五件大事，一個人看得完嗎？", opts=["A. 看得完，都在同一個地方", "B. 看不完，要選一件", "C. 看得完，都在早上"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Mira el mercado en directo, las finales en pantalla.",
     "看市集和看電競總決賽，最好的辦法是什麼？", opts=["A. 市集去現場，總決賽看轉播", "B. 兩件都不要看", "C. 只看黑色星期五"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "deTour termina el 29 de nov.",
     "deTour設計節展到哪天？", opts=["A. 11月22日", "B. 11月24日", "C. 11月29日"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "El mercado navideño dura del 27 al 29 de nov.",
     "新北耶誕市集在哪幾天？", opts=["A. 11月20到22日", "B. 11月27到29日", "C. 12月4到6日"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "El Reino Secreto de Papá Noel abre el 28 de nov.",
     "聖誕老人秘密王國從哪天開始？", opts=["A. 11月28日", "B. 11月23日", "C. 12月5日"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "El carnaval es el domingo 29 de nov., en IFC.",
     "city'super聖誕品味嘉年華在哪裡舉行？", opts=["A. 中環皇后像廣場", "B. 九龍灣MegaBox", "C. 國際金融中心商場"], size=22.5, gap=8)
e.head("填一填　Completar", 25)
e.ex("B2", "完成句子", "時間軸", "Lee la línea de tiempo para planificar la semana.",
     "先看___，再決定去哪一件。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "轉播", "Mira las finales en pantalla.",
     "電競總決賽在家看___就好。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "取捨", "No puedes verlo todo: elige.",
     "五件大事同一週，要學會___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "閉幕", "El festival de jazz termina el 24 de nov.",
     "爵士音樂節11月24日___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "開幕", "La Christmas Town abrió el 18 de nov.",
     "中環聖誕小鎮11月18日___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "市集", "El mercado navideño dura del 27 al 29 de nov.",
     "11月27日到29日，新北有耶誕___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "4", "Del 23 al 27 de nov. son 4 días.",
     "MegaBox 11月23日開幕，黑色星期五11月27日，中間隔___天。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "5", "Cinco grandes fechas caen en la misma semana.",
     "11月23日到29日一共有___件大事。", instr="Completar", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　En cifras", 25, "sans", True, OLIVE); yy += 56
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
p.text(rx + 22, yy + 26, "看活動三問　Tres preguntas", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，時間幾點？第二，地點在哪裡？第三，只能選幾件？三個問題問完，再出門。同一週看不完五件大事，先選一件最想看的，其他的看轉播、留到下次。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Tres preguntas antes de salir: ¿a qué hora? ¿Dónde? ¿Cuántos puedes ver de verdad? Elige el que más quieras; mira el resto en pantalla.", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
