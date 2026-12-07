# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P3 culture, P4 sport.
# P3: Hong Kong WinterFest + Shilin chrysanthemum show (closes Dec 13)
#     + Dec 11 films + Avatar collector's edition (Dec 8, not Dec 19).
# P4: TPBL Dec 12-13 games + last-week six results (Dec 2/4/5 filled 2026-12-06;
#     Dec 6 games + squash champions filled 2026-12-07 build 12, evening follow-up)
#     + Hong Kong squash + yacht show + basketball words.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("Cultura　Culture", "Lucerna", "Página 3　WinterFest　Encerramento da exposição de crisântemos　Filmes em estreia　WinterFest, chrysanthemums and films")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("香港冬日巡禮，三區小鎮", 32)
f.para("香港冬日巡禮有三區小鎮：中環、尖沙咀、銅鑼灣。11月18日到明年1月5日，是歷來最大的一次。中環皇后像廣場有22米高的戶外聖誕樹，是歷年最高的，還有12米蒸汽火車和聖誕市集，逢星期四到星期日開市。")
f.para("中環的燈光秀每天晚上6點到11點，每30分鐘一場。尖沙咀海濱每晚有投影，銅鑼灣11月25日起加入，全城有超過十萬份冬日優惠。香港這個冬天，三區都很好逛。")
f.gloss("O WinterFest de Hong Kong é em três zonas — Central, Tsim Sha Tsui e Causeway Bay — de 18 de novembro a 5 de janeiro: é o maior de sempre. Em Central há uma árvore de Natal de 22 metros e um comboio a vapor de 12 metros, um espetáculo de luzes a cada 30 minutos e mais de cem mil ofertas de inverno em toda a cidade.")
f.title("士林官邸菊展，最後一週", 32)
f.para("士林官邸菊展12月13日閉幕。2026士林官邸菊展11月27日到12月13日（週日）在士林官邸公園舉行，主題是「菊映方圓」，15大主題展區，展出約13萬盆菊花。去年菊展累計約45萬人次入園。")
f.para("展期間有攝影比賽、套色明信片，每週末還有花藝體驗課。交通：捷運淡水信義線士林站2號出口，步行約10分鐘。最後一週，想看菊花的人要把握時間。")
f.gloss("A exposição de crisântemos de Shilin vai de 27 de novembro a 13 de dezembro, tema 「菊映方圓」: 15 grandes áreas temáticas, cerca de 130 mil crisântemos. No ano passado, cerca de 450 mil visitantes. Saída 2 da estação de metro Shilin, cerca de 10 minutos a pé.")
f.title("12月11日電影上映，阿凡達出典藏版", 32)
f.para("台灣12月11日（週五）上映三部電影：《紐約古書店尋寶記》《暴雪》《M.I.S.S.I.O.N. 歌劇般的潛入搜查官》，最後一部是日本音樂喜劇，道枝駿佑主演。週末看電影，可以先選一部。")
f.para("《阿凡達：火與燼》典藏版12月8日（週二）發行數位版和4K UHD，裡面有12段刪減片段。注意：12月19日不是新上映，那是去年首映一週年。金馬得獎片還在熱議：Dcard電影板上，金馬63得獎名單是熱門話題，《雙囍》得了3項，與《功夫》並列本屆最多。")
f.gloss("A 11 de dezembro estreiam três filmes em Taiwan; a edição de colecionador de Avatar sai a 8 de dezembro, com 12 cenas cortadas. O dia 19 de dezembro marca um ano da estreia do ano passado, não é uma nova estreia. A lista de vencedores do Golden Horse 63 é muito comentada no fórum de cinema do Dcard; 《雙囍》 ganhou 3 prémios, tal como 《功夫》.")
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column (D6, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("Percebeste?　Did you get it?", 25)
f.ex("A2", "單選", "A", "《雙囍》 ganhou 3 prémios, tal como 《功夫》.",
     "《雙囍》得了幾項？", opts=["A. 3項", "B. 4項", "C. 2項"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "A árvore de Natal de Central tem 22 metros de altura.",
     "香港冬日巡禮中環聖誕樹有多高？", opts=["A. 22米", "B. 12米", "C. 30米"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "A exposição de crisântemos é no Parque Shilin.",
     "菊展在哪裡？", opts=["A. 中正紀念堂", "B. 圓山花博公園", "C. 士林官邸公園"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "A edição de colecionador de 阿凡達 sai a 8 de dezembro.",
     "阿凡達典藏版哪天發行？", opts=["A. 12月19日", "B. 12月8日", "C. 12月11日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "A 11 de dezembro estreiam três filmes.",
     "12月11日上映幾部電影？", opts=["A. 3部", "B. 2部", "C. 4部"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "O WinterFest tem três aldeias.",
     "冬日巡禮有幾個聖誕小鎮？", opts=["A. 2個", "B. 4個", "C. 3個"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("Completar　Fill in", 25)
f.ex("A2", "完成句子", "22", "A árvore de Natal de Central tem 22 metros de altura.",
     "中環聖誕樹有___米高。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "方圓", "O tema da exposição de crisântemos é 「菊映方圓」.",
     "菊展的主題是「菊映___」。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "8", "A edição de colecionador de 阿凡達 sai a 8 de dezembro.",
     "《阿凡達：火與燼》典藏版12月___日發行。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "3", "《雙囍》 ganhou 3 prémios, tal como 《功夫》.",
     "《雙囍》得了___項，與《功夫》並列本屆最多。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "13", "A exposição de crisântemos mostra cerca de 130 mil crisântemos.",
     "菊展展出約___萬盆菊花。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "蒸汽火車", "Em Central há um comboio a vapor de 12 metros.",
     "中環聖誕小鎮有一列12米___。", instr="Completar", size=22.5, gap=8)
# Keep the 算一算 header with its exercises (W48 Build 5).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("Calcula　Work it out", 25)
f.ex("B1", "單選", "B", "27–30 de novembro: 4 dias; mais 13 de dezembro: 17.",
     "菊展11月27日到12月13日，一共幾天？", opts=["A. 16天", "B. 17天", "C. 18天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "22 menos 12 é igual a 10.",
     "中環聖誕樹22米，蒸汽火車12米，聖誕樹比火車高幾米？", opts=["A. 10米", "B. 12米", "C. 8米"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["冬日巡禮", "菊展", "阿凡達", "雙囍"],
            ["中環22米聖誕樹，三區小鎮", "士林官邸，12月13日閉幕", "典藏版12月8日發行，有12段刪減片段", "金馬63得了3項，與《功夫》並列最多"],
            ["a", "b", "c", "d"],
            ["WinterFest: árvore de 22 m em Central, três aldeias.",
             "菊展 — em Shilin, encerra a 13 de dezembro.",
             "阿凡達 — colecionador 8/12, 12 cenas cortadas.",
             "雙囍 — 3 prémios nos Golden Horse 63, tal como 《功夫》."],
            instr="Relacionar")
f.end_report()

rx = COLX[3]
image(p, "stage.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的劇場舞台（資料照片）。從舞台到銀幕，故事一直在演。",
        "Photo: Webster & Stevens — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "WinterFest　WinterFest file", 25, "sans", True, OLIVE); yy += 56
for t in [
    "中環：22米聖誕樹，12米蒸汽火車",
    "燈光秀：18:00到23:00，每30分鐘一場",
    "市集：星期四到星期日",
    "尖沙咀：海濱投影",
    "銅鑼灣：11月25日起加入",
    "優惠：全城超過十萬份",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "E tu?　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "Qual aldeia de Natal escolhes? Os crisântemos fecham esta semana.", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Qual aldeia de Natal escolhes? Os crisântemos fecham esta semana.", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "Crisântemo　Chrysanthemum", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：11月27日到12月13日",
    "主題：菊映方圓",
    "展區：15大主題展區，約13萬盆",
    "人次：去年約45萬人次",
    "交通：士林站2號出口步行約10分鐘",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "Ficha filme　Film file", 25, "sans", True, OLIVE); yy += 56
for t in [
    "上映：12月11日三部電影",
    "典藏版：阿凡達12月8日，12段刪減片段",
    "注意：12月19日是去年首映一週年",
    "金馬：《雙囍》3項，與《功夫》並列最多",
    "熱議：Dcard電影板金馬名單熱帖",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("Desporto　Sport", "Lucerna", "Página 4　Quatro jogos da TPBL esta semana　Squash em Hong Kong　Four TPBL games and Hong Kong squash")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("TPBL本週四場，週末每天兩場", 32)
f.byline("本報訊　資料來源：TPBL賽程，2026–27賽季")
f.para("TPBL本週四場比賽：12月12日（週六）兩場，下午2點半新北中信特攻對桃園台啤永豐雲豹，下午5點福爾摩沙夢想家對新北國王；12月13日（週日）兩場，下午2點半特攻對高雄全家海神，下午5點夢想家對台北台新戰神。週末每天兩場，球迷可以看個夠。")
f.para("開季排名到11月28日：海神4勝2敗第1，國王3勝2敗第2。上週六場比賽的賽果（12月2日、4日、5日、6日），請見右邊的賽果框。12月12日到13日四場比賽的對戰組合，請見右邊的賽程小表。")
f.gloss("Esta semana, a TPBL tem quatro jogos: a 12 de dezembro dois (特攻–雲豹, 夢想家–國王), a 13 de dezembro dois (特攻–海神, 夢想家–戰神). Classificação do início da época: 海神 4 vitórias e 2 derrotas, 1.º; 國王 3 vitórias e 2 derrotas, 2.º.")
f.title("香港壁球公開賽收尾，遊艇展在西貢", 32)
f.para("香港壁球公開賽11月30日到12月6日舉行，本週收尾。香港國際遊艇展12月3日到6日在西貢舉行。壁球是香港主場賽事，遊艇展在西貢一帶。壁球決賽的情況，請見右邊的賽果框。")
f.gloss("O Hong Kong Squash Open vai de 30 de novembro a 6 de dezembro e termina esta semana; a Feira Internacional de Iates de Hong Kong é de 3 a 6 de dezembro em Sai Kung.")
f.title("籃球詞卡　Basketball words", 32)
f.para("主場：在自己的場地打球，叫主場；客場：去別人的場地打球，叫客場。例行賽：每一隊都要打36場的常規賽，叫例行賽。勝敗：贏了叫勝，輸了叫敗——海神4勝2敗，就是贏4場、輸2場。")
f.gloss("Quatro palavras: 主場 (jogar em casa), 客場 (jogar fora), 例行賽 (época regular), 勝敗 (ganhar e perder).")
f.end_report()

# ---- chart: Dec 11-13 TPBL timeline (3 days, 2 intervals) ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "Calendário de 11 a 13 de dezembro　Os jogos TPBL da semana — quatro jogos, dois por dia", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 2.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for d in range(11, 14):
    x = X0 + (d - 11) * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, f"12/{d}", 20, "serif", False, INK, anchor="middle")
EVENTS = [(12, "12日兩場"), (13, "13日兩場")]
for t, name in EVENTS:
    x = X0 + (t - 11) * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/12 特攻－雲豹、夢想家－國王 · 12/13 特攻－海神、夢想家－戰神。週末每天兩場。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "12月12日兩場（特攻對雲豹、夢想家對國王）；12月13日兩場（特攻對海神、夢想家對戰神）。", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("Percebeste?　Did you get it?", 25)
e.ex("B1", "單選", "C", "A 12 de dezembro, às 14h30, os 特攻 defrontam os 雲豹.",
     "TPBL 12月12日下午2點半誰對誰？", opts=["A. 夢想家對國王", "B. 特攻對海神", "C. 特攻對雲豹"], size=22, gap=6)
e.ex("B1", "單選", "A", "A 12 de dezembro há dois jogos da TPBL.",
     "12月12日有幾場TPBL比賽？", opts=["A. 2場", "B. 1場", "C. 3場"], size=22, gap=6)
e.ex("B1", "單選", "C", "Os 海神 têm 4 vitórias e 2 derrotas: estão em 1.º lugar.",
     "開季排名第1是誰？", opts=["A. 國王", "B. 戰神", "C. 海神"], size=22, gap=6)
e.ex("B1", "單選", "B", "Os 海神 começam a época com 4 vitórias e 2 derrotas.",
     "海神開季戰績是？", opts=["A. 3勝2敗", "B. 4勝2敗", "C. 2勝4敗"], size=22, gap=6)
e.ex("B1", "單選", "C", "O Open de squash realiza-se de 30 de novembro a 6 de dezembro.",
     "香港壁球公開賽哪天收尾？", opts=["A. 12月3日", "B. 12月5日", "C. 12月6日"], size=22, gap=6)
e.ex("B1", "單選", "A", "A feira de iates realiza-se em Sai Kung.",
     "香港國際遊艇展在哪裡？", opts=["A. 西貢", "B. 中環", "C. 銅鑼灣"], size=22, gap=6)
e.head("Completar　Fill in", 25)
e.ex("B1", "完成句子", "特攻", "A 12 de dezembro, os 特攻 defrontam os 雲豹.",
     "12月12日，___對雲豹。", instr="Completar", size=22, gap=6)
e.ex("B1", "完成句子", "國王", "A 12 de dezembro, os 夢想家 defrontam os 國王.",
     "12月12日，夢想家對___。", instr="Completar", size=22, gap=6)
e.ex("B1", "完成句子", "戰神", "A 13 de dezembro, os 夢想家 defrontam os 戰神.",
     "12月13日，夢想家對___。", instr="Completar", size=22, gap=6)
e.ex("B1", "完成句子", "1", "Os 海神 têm 4 vitórias e 2 derrotas: estão em 1.º lugar.",
     "海神4勝2敗，排第___。", instr="Completar", size=22, gap=6)
e.ex("B1", "完成句子", "6", "O Open de squash realiza-se de 30 de novembro a 6 de dezembro.",
     "香港壁球公開賽11月30日到12月___日舉行。", instr="Completar", size=22, gap=6)
e.ex("B1", "完成句子", "西貢", "A feira de iates realiza-se em Sai Kung.",
     "遊艇展在___舉行。", instr="Completar", size=22, gap=6)
# Keep the 看圖答題 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("Lê o gráfico　Read the chart", 25)
e.ex("B1", "單選", "C", "Na linha do tempo, a 12 de dezembro há dois jogos.",
     "時間軸上，12月12日有幾場比賽？", opts=["A. 1場", "B. 3場", "C. 2場"], size=22, gap=6)
e.ex("B1", "單選", "B", "De 11 a 13 de dezembro passam 2 dias.",
     "12月11日到12月13日，中間隔幾天？", opts=["A. 1天", "B. 2天", "C. 3天"], size=22, gap=6)
e.match_set("B1", "配對",
            ["特攻", "夢想家", "海神", "國王"],
            ["12月12日對雲豹，12月13日對海神", "12月12日對國王，12月13日對戰神", "開季4勝2敗，排第1", "開季3勝2敗，排第2"],
            ["a", "b", "c", "d"],
            ["Os 特攻 2×: 12/12 vs 雲豹, 13/12 vs 海神.",
             "Os 夢想家 2×: 12/12 vs 國王, 13/12 vs 戰神.",
             "海神 — os 海神, 4 vitórias e 2 derrotas, em 1.º lugar.",
             "國王 — os 國王, 3 vitórias e 2 derrotas, em 2.º lugar."],
            instr="Relacionar")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，TPBL本週又有四場比賽。",
        "Photo: Bain News Service — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Calendário TPBL　Games", 25, "sans", True, OLIVE); yy += 56
for t in [
    "12月12日（六）14:30 特攻－雲豹",
    "12月12日（六）17:00 夢想家－國王",
    "12月13日（日）14:30 特攻－海神",
    "12月13日（日）17:00 夢想家－戰神",
    "開季排名：海神4勝2敗第1，國王3勝2敗第2",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 958, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "Resultados　Results", 25, "sans", True, OLIVE); yy += 56
for t in [
    "12月2日：國王104比99戰神",
    "12月4日：國王98比79特攻",
    "12月5日：海神143比102雲豹",
    "半場84分、全場143分，破聯盟紀錄",
    "12月5日：攻城獅加時96比92勝戰神",
    "攻城獅隊史例行賽第100勝",
    "12月6日：海神109比107夢想家",
    "蘇文儒0.2秒準絕殺，海神4連勝",
    "12月6日：攻城獅87比78特攻",
    "陳力生20分，攻城獅主場二連勝",
    "女單冠軍：艾舒比妮3比2勝艾哈瑪美",
    "男單冠軍：阿薩爾3比0勝柯爾",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "Os Aquas venceram 109–107 com um cesto no último 0,2 segundos; os Lioneers 87–78. Squash: Asal e ElSherbini.", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 976, CW, 250, fill=BOX)
yy = by + 558 + 976 + 18
p.text(rx + 22, yy + 26, "E tu?　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "Quatro jogos esta semana: qual queres ver mais? Que equipa apoias?", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Quatro jogos esta semana: qual queres ver mais? Que equipa apoias?", 20, "sans", False, GREY, CW - 44, 1.3)
p.para(rx, by + 558 + 976 + 250 + 18 + 20, "Lembrete HBL: a segunda ronda masculina é de 14 a 20 de dezembro em Hsinchu; a segunda fase preliminar feminina é de 19 a 27 de dezembro, também em Hsinchu. Esta semana ainda não há jogos: até à próxima semana.", 20, "serif", False, GREY, CW, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
