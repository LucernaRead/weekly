# -*- coding: utf-8 -*-
# W01 zh-tw core, VOL.11: P3 culture, P4 sport.
# P3: WinterFest closing Jan 5 + weiya + New Year markets + Minor Cold.
# P4: Hong Kong Tennis Open Jan 3-10 + pro basketball; W53 follow-ups.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　Cultura", "Lucerna", "第3版　冬日小鎮收官　尾牙刈包　年貨大街　WinterFest termina, weiya começa")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("冬日小鎮最後一夜，燈海到1月5日", 32)
f.para("香港冬日小鎮分批收官：銅鑼灣利園區1月3日（週日）已經結束，中環皇后像廣場和尖沙咀海濱光影到1月5日（週二）最後一夜。中環22公尺高的戶外聖誕樹還在，尖沙咀文化中心、藝術館和太空館外牆光影每晚6點到11點。")
f.para("最後機會的人潮最擠：先去中環看聖誕樹，再過海去尖沙咀看光影，一晚走完兩岸。1月6日起，燈海熄了，香港的年味換成年宵花市的攤位。")
f.gloss("O WinterFest fecha por etapas: Causeway Bay terminou a 3 jan.; Central e Tsim Sha Tsui vão até 5 jan., luzes das 18h às 23h. Faz as duas margens numa noite.")
f.title("尾牙吃刈包，虎咬豬咬住福氣", 32)
f.para("尾牙是農曆十二月十六，今年1月23日（週六）。商家在這天答謝土地公，再設宴慰勞員工；頭牙是農曆二月初二，土地公生日。做牙的節奏，一年從頭牙走到尾牙。")
f.para("刈包台語叫「虎咬豬」，麵皮夾滷五花肉、酸菜和花生粉，形狀像鼓鼓的錢包，諧音又像「福咬住」。潤餅捲起來像一捲鈔票。尾牙吃這兩樣，是把福氣和錢財一起咬住、捲起來。")
f.gloss("O weiya, a 23 jan., agradece ao Deus da Terra e ao pessoal. Gua bao, tigre morde porco, soa a segurar a fortuna; rolinhos parecem notas.")
f.title("兩座城市辦年貨，兩種走法", 32)
f.para("台北辦年貨去迪化街：年貨大街1月23日到2月4日，迪化街一段南北貨、糖果餅乾、肉乾和春聯擺滿騎樓；商圈公布中午12點到晚上12點，最後一天2月4日到晚上10點半，出門前以市府公告為準。世貿年貨大展1月15日到18日在室內，適合雨天集中比價。")
f.para("香港辦年貨去海味街買鮑魚、花膠，去花市買年花和揮春。一邊是老街騎樓，一邊是海味花市；先列清單、平日下午去，兩座城市都適用。")
f.gloss("Taipé compra na rua Dihua, 23 jan.-4 fev.; Hong Kong, nas ruas de marisco seco e mercados de flores. Lista primeiro, tarde de dia útil, nas duas cidades.")
f.title("小寒進補，熱湯先上桌", 32)
f.para("小寒1月5日，是一年最冷時段的開始，民間習慣吃熱的補一補：台灣人喝薑母鴨、羊肉爐，香港人煲老火湯、吃臘味飯。進補是文化說法，吃得暖、睡得好才是重點。")
f.para("小寒到大寒（1月20日）這半個月，圍巾和熱飲不離手；大寒之後立春2月4日，剛好是春節連假第一天。節氣和假期，在行事曆上接在一起。")
f.gloss("O Pequeno Frio abre o período mais frio: pato com gengibre em Taiwan, sopa cozinhada devagar em Hong Kong. Grande Frio a 20 jan., depois a primavera a 4 fev.")
f.title("送神、清屯，年味一步步來", 32)
f.para("尾牙之後，農曆十二月廿四送神日，今年1月31日（週日），家家戶戶清屯大掃除，準備迎新年。從搶票、尾牙、年貨到大掃除，一月的每一步，都是往除夕走。")
f.gloss("Depois do weiya vem o Dia da Despedida, a 31 jan., e a grande limpeza. Cada passo de janeiro caminha para a véspera de Ano Novo.")
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("讀懂了嗎？　Percebeste?", 25)
f.ex("A2", "單選", "C", "Central e TST terminam a 5 jan.",
"冬日小鎮中環和尖沙咀到哪天？", opts=["A. 1月3日", "B. 1月10日", "C. 1月5日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Gua bao: tigre morde porco.",
"刈包台語叫什麼？", opts=["A. 虎咬豬", "B. 龍咬珠", "C. 福咬錢"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Weiya: dia 16 do 12.º mês lunar.",
"尾牙是農曆哪一天？", opts=["A. 二月初二", "B. 十二月十六", "C. 十二月廿四"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Mercado da rua Dihua até 4 fev.",
"迪化街年貨大街到哪天？", opts=["A. 1月18日", "B. 1月23日", "C. 2月4日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Causeway Bay terminou a 3 jan.",
"冬日小鎮銅鑼灣區哪天收官？", opts=["A. 1月3日", "B. 1月5日", "C. 1月10日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Dia da Despedida cai a 31 jan.",
"送神日今年是哪天？", opts=["A. 1月23日", "B. 1月31日", "C. 2月5日"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Completa", 25)
f.ex("A2", "完成句子", "22", "Árvore de Central: 22 metros.",
"中環聖誕樹高___公尺。", instr="Completa", size=22.5, gap=8)
f.ex("A2", "完成句子", "諧音", "Tigre morde porco soa a fortuna.",
"「虎咬豬」是「福咬住」的___。", instr="Completa", size=22.5, gap=8)
f.ex("B1", "完成句子", "土地公", "Weiya agradece ao Deus da Terra.",
"尾牙商家答謝___，再慰勞員工。", instr="Completa", size=22.5, gap=8)
f.ex("B1", "完成句子", "騎樓", "Produtos enchem as arcadas.",
"迪化街年貨擺滿___。", instr="Completa", size=22.5, gap=8)
f.ex("B1", "完成句子", "收官", "Dia final: shouguan.",
"冬日小鎮中環1月5日___。", instr="Completa", size=22.5, gap=8)
f.ex("B1", "完成句子", "15", "Pequeno Frio ao Grande Frio: 15 dias.",
"小寒到大寒中間隔___天。", instr="Completa", size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　Faz as contas", 25)
f.ex("B1", "單選", "B", "23 jan. a 4 fev. são 13 dias.",
"年貨大街1月23日到2月4日共幾天？", opts=["A. 10天", "B. 13天", "C. 21天"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "Luzes das 18h às 23h são 5 horas.",
"光影每晚6點到11點共幾小時？", opts=["A. 5小時", "B. 6小時", "C. 11小時"], size=22.5, gap=8)
f.match_set("B1", "配對",
["冬日小鎮", "尾牙", "迪化街", "小寒"],
["中環、尖沙咀1月5日收官", "農曆十二月十六，1月23日", "年貨大街1月23日到2月4日", "1月5日，最冷時段開始"],
["a", "b", "c", "d"],
["WinterFest termina a 5 jan.",
"Banquete weiya a 23 jan.",
"Mercado da rua Dihua até 4 fev.",
"Pequeno Frio a 5 jan."],
instr="Liga")
f.end_report()

rx = COLX[3]
image(p, "harbour.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "維多利亞港舊照，約1920年（資料照片）。冬日小鎮最後一夜，燈在兩岸亮起。",
"Foto: Autor desconhecido — Domínio público (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "年味小檔　Ficha da festa", 25, "sans", True, OLIVE); yy += 56
for t in [
"冬日小鎮：中環、尖沙咀到1月5日",
"銅鑼灣：1月3日已收官",
"尾牙：1月23日，刈包加潤餅",
"年貨大街：1月23日到2月4日",
"送神日：1月31日，清屯大掃除",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "尾牙你最期待抽獎還是年終？年貨你去老街，還是室內大展？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Sorteio ou bónus? Rua antiga ou feira interior?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "日期小檔　Ficha de datas", 25, "sans", True, OLIVE); yy += 56
for t in [
"1月5日小寒，1月20日大寒",
"1月15日到18日世貿年貨大展",
"1月23日尾牙，年貨大街開跑",
"1月31日送神，2月4日立春",
"煙火人潮實況：[TO-FILL 2027-01-01]",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "冬日小鎮小檔　WinterFest", 25, "sans", True, OLIVE); yy += 56
for t in [
"銅鑼灣：1月3日已收官",
"中環、尖沙咀：到1月5日",
"光影：每晚6點到11點",
"聖誕樹：中環22公尺高",
"最後一夜：先中環，再尖沙咀",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("體育　Desporto", "Lucerna", "第4版　香港網球公開賽　職籃週末　Ténis em Victoria Park, basquetebol em casa")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("維園開打，香港網球公開賽決賽週日", 32)
f.byline("本報訊　資料來源：香港網球總會、TPBL公布賽程，2026年12月")
f.para("這一週香港的體育主角是網球。中銀香港網球公開賽1月3日到10日在銅鑼灣維多利亞公園舉行，是ATP 250男子賽事，室外硬地球場；正賽1月4日（週一）打到1月10日（週日）決賽，單打籤表28人。")
f.para("名單有世界排名第18的魯德和衛冕冠軍布勃利克，門票港幣290元到3,600元，賽事村免費開放。一月是硬地賽季開頭，球員在維園熱身，下一站是澳洲公開賽。")
f.gloss("Ténis domina Hong Kong: ATP 250 em Victoria Park, 3-10 jan.; final no domingo, com Ruud e Bublik, campeão em título.")
f.title("台灣職籃週末，兩天四場這樣看", 32)
f.para("台灣看籃球：TPBL 1月6日晚上7點國王作客攻城獅，在新竹；1月9日下午2點半特攻作客夢想家，在台中，下午5點海神作客攻城獅。1月10日戰神作客夢想家、雲豹作客攻城獅，P. LEAGUE+ 同週末也有賽事。")
f.para("網球決賽冠軍與職籃各場比分，賽後補上 [TO-FILL 2027-01-10]。戰績排名以聯盟官方公告為準。")
f.gloss("Basquetebol no fim de semana de 9-10 jan., em Taichung e Hsinchu, depois de Kings nos Lioneers a 6 jan. Campeão de ténis e resultados: [TO-FILL 2027-01-10].")
f.title("上期補報：跨年賽果一次交代", 32)
f.para("上期結果一次交代：TPBL 1月2日、3日比分與最佳球員，賽後補上 [TO-FILL 2027-01-03]；馬拉松冠軍、HBL八強、耶誕城人次，公布後補上 [TO-FILL 2026-12-27]。")
f.para("下週還有渣打香港馬拉松1月17日開跑，名額78,000個，尖沙咀彌敦道出發、維園衝線。這週先看網球，下週再看馬拉松。")
f.gloss("Resultados da edição anterior preenchem-se após os jogos: [TO-FILL 2027-01-03]. Na próxima semana, Maratona de Hong Kong a 17 jan., com 78 000 lugares.")
f.end_report()

# ---- chart: Dec 28-Jan 3 sport timeline ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "1月4日到1月10日賽程　Uma semana desportiva, do primeiro serviço à final", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 6.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for i, lab in enumerate(["1/4", "1/5", "1/6", "1/7", "1/8", "1/9", "1/10"]):
    x = X0 + i * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, lab, 20, "serif", False, INK, anchor="middle")
for i, name, anch, dx in [(1, "5日搶票查試場", "start", -100), (5, "9日職籃演唱會", "middle", 0), (6, "10日網球決賽", "end", 40)]:
    x = X0 + i * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x + dx, AXIS - 22, name, 21, "serif", True, INK, anchor=anch)
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "1/5 搶票、查試場、冬日收官　1/9 職籃與演唱會　1/10 網球決賽。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "5 jan.: bilhetes e exames; 10 jan.: final de ténis.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　Percebeste?", 25)
e.ex("B1", "單選", "C", "Quadro principal de ténis começa a 4 jan.",
"網球公開賽正賽哪天開始？", opts=["A. 1月3日", "B. 1月10日", "C. 1月4日"], size=22, gap=6)
e.ex("B1", "單選", "A", "Victoria Park, Causeway Bay.",
"網球公開賽在哪裡打？", opts=["A. 維多利亞公園", "B. 高雄巨蛋", "C. 台北大巨蛋"], size=22, gap=6)
e.ex("B1", "單選", "B", "Final no domingo, 10 jan.",
"網球決賽是哪一天？", opts=["A. 1月9日週六", "B. 1月10日週日", "C. 1月17日週日"], size=22, gap=6)
e.ex("B1", "單選", "C", "9 jan., 14h30: DEA nos Dreamers.",
"1月9日下午2點半哪一場？", opts=["A. 國王作客攻城獅", "B. 戰神作客夢想家", "C. 特攻作客夢想家"], size=22, gap=6)
e.ex("B1", "單選", "B", "Maratona a 17 jan., 78 000 lugares.",
"香港馬拉松哪天開跑？", opts=["A. 1月10日", "B. 1月17日", "C. 2月6日"], size=22, gap=6)
e.ex("B1", "單選", "A", "Campeão preenche-se após a final.",
"網球冠軍什麼時候補？", opts=["A. 決賽後補上", "B. 賽前猜好", "C. 不用補"], size=22, gap=6)
e.head("填一填　Completa", 25)
e.ex("B1", "完成句子", "10", "Final de ténis a 10 jan.",
"網球決賽在1月___日。", instr="Completa", size=22, gap=6)
e.ex("B1", "完成句子", "維多利亞公園", "Ténis em Victoria Park.",
"網球公開賽在___網球場。", instr="Completa", size=22, gap=6)
e.ex("B1", "完成句子", "新竹", "Lioneers jogam em Hsinchu.",
"攻城獅主場在___縣體育館。", instr="Completa", size=22, gap=6)
e.ex("B1", "完成句子", "作客", "Equipa visitante: zuoke.",
"去別隊主場比賽，叫___。", instr="Completa", size=22, gap=6)
e.ex("B1", "完成句子", "決賽", "Final: juesai.",
"最後一場定冠軍，叫___。", instr="Completa", size=22, gap=6)
e.ex("B1", "完成句子", "補報", "Reportagem de seguimento: bubao.",
"上期留下的結果，本期___。", instr="Completa", size=22, gap=6)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　Lê o gráfico", 25)
e.ex("B1", "單選", "C", "Linha do tempo termina a 10 jan.",
"時間軸最後一天是哪天？", opts=["A. 1月5日", "B. 1月9日", "C. 1月10日"], size=22, gap=6)
e.ex("B1", "單選", "B", "4 a 10 jan. distam 6 dias.",
"1月4日到1月10日，中間隔幾天？", opts=["A. 5天", "B. 6天", "C. 7天"], size=22, gap=6)
e.match_set("B1", "配對",
["網球公開賽", "攻城獅", "夢想家", "香港馬拉松"],
["維園1月3日到10日，週日決賽", "1月6日、9日、10日新竹主場", "1月9日、10日台中主場", "1月17日，名額78,000個"],
["a", "b", "c", "d"],
["Ténis: Victoria Park, final a 10 jan.",
"Lioneers: jogos em casa em Hsinchu.",
"Dreamers: jogos em casa em Taichung.",
"Maratona: 17 jan., 78 000 lugares."],
instr="Liga")
e.end_report()

rx = COLX[3]
image(p, "tennis.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "藍色硬地球場（資料照片，非維園實拍）。一月，球員在硬地熱身。",
"Foto: Wil Seaman — CC0 (Unsplash via Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "賽程小檔　Calendário", 25, "sans", True, OLIVE); yy += 56
for t in [
"1/4–1/10 網球正賽，維多利亞公園",
"1/6 19:00 國王作客攻城獅，新竹",
"1/9 14:30 特攻作客夢想家，台中",
"1/9 17:00 海神作客攻城獅，新竹",
"1/10 網球決賽，職籃兩場",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 932, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "賽果與補報　Resultados", 25, "sans", True, OLIVE); yy += 56
for t in [
"網球單打冠軍：[TO-FILL 2027-01-10]",
"網球雙打冠軍：[TO-FILL 2027-01-10]",
"1/9 特攻、夢想家：[TO-FILL 2027-01-10]",
"1/10 戰神、夢想家：[TO-FILL 2027-01-10]",
"1/10 雲豹、攻城獅：[TO-FILL 2027-01-10]",
"上期職籃比分：[TO-FILL 2027-01-03]",
"馬拉松冠軍：[TO-FILL 2026-12-27]",
"HBL八強與進度：[TO-FILL 2026-12-27]",
"耶誕城收官人次：[TO-FILL 2026-12-27]",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "Campeão e resultados a 10 jan.; edição anterior a 3 jan.", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 950, CW, 250, fill=BOX)
yy = by + 558 + 950 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "這週看球，你去維園看網球，還是去球場看職籃？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Ténis em Victoria Park, ou basquetebol?", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
