# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7, issue week Mon 2026-12-07 to Sun 2026-12-13.
# All target text written natively for the Taiwan / Hong Kong ecosystem.
# W49 promises honoured: Dec 5 concert-night live reports (P5, filled 2026-12-06),
# German market Taipei opening (P1/P2), Christmasland star concert (P1 lead),
# readers' letters + best P8 writing (P7 disclosure, rolls to VOL.8).
# TO-FILL slots, filled 2026-12-06 (build 11) + refined 2026-12-07 (build 12):
# Dec 7-13 weather (Dec 13 daytime + Taipei lows from CWA Dec 6 23:00 forecast)
# (P2, CWA forecast; Dec 13 daytime still to refine), TPBL Dec 2/4/5 results
# (P4; Dec 6 games + squash finals pending, evening follow-up), Dec 5
# concert-night live reports + AAA Day 1 winners (P5; Ashin Dec 6 + AAA Day 2
# pending, evening follow-up).
# No international politics; no Chinese domestic politics.
# Explanation layer in Traditional Chinese (this core's reader language).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.7　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAIWAN E HONG KONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月7日至12月13日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "TEXTO EM CHINÊS TRADICIONAL　EXPLICAÇÕES EM PORTUGUÊS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "A notícia principal　THE BIG STORY", 17, "sans", True, OLIVE)
hl = "耶誕城演唱會週末登場"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "12月12、13日新北市民廣場　19組歌手　首次虛實共演", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("耶誕城演唱會，兩晚都不一樣", 32)
f.byline("本報訊　資料來源：新北市觀光旅遊局新聞稿，11月25日")
f.para("2026新北歡樂耶誕城「萌幻巨星耶誕演唱會」12月12日（週六）、13日（週日）晚上6點到10點，在新北市民廣場舉行，兩天一共19組歌手。12日由GENBLUE幻藍小熊開場，盧廣仲壓軸；13日由小男孩樂團開場，玖壹壹壓軸。盧廣仲和玖壹壹壓軸登場，兩晚的曲風都不一樣。")
f.para("12日還有耶誕城第一次「虛實共演」：虛擬歌手和真人歌手同台演出。新北歡樂耶誕城從11月13日展到12月27日，一共45天，今年的主題是「萌幻旅行」，和卡娜赫拉的小動物聯名。演唱會免費入場，現場人多，要早一點去。")
f.para("除了耶誕城，台北大巨蛋同一晚也有大秀：Stray Kids 12月12日晚上6點開唱，台灣只有這一場，門票還在賣。德國聖誕市集台北場開幕：12月11日到13日在圓山花博公園。詳見第5、6版。")
f.gloss("O concerto das estrelas da Christmasland de Nova Taipé realiza-se nas noites de 12 e 13 de dezembro: 19 artistas alternam-se no palco, com 盧廣仲 e os 玖壹壹 como grande final. A 12 há também a primeira atuação mista virtual-real: cantores virtuais e reais juntos. A Christmasland dura até 27 de dezembro, 45 dias no total, tema 「萌幻旅行」.")
f.title("Stray Kids大巨蛋開唱，門票還在賣", 32)
f.para("Stray Kids世界巡演〈RUN IT TAIPEI〉12月12日（週六）晚上6點在台北大巨蛋開唱，台灣只有這一場，票價2,880元到6,880元，VIP套票7,880元，門票還在賣。台北市政府把12月12日下午2點到晚上10點列為重大活動，散場時捷運國父紀念館站人會很多，要提早出門。")
f.para("德國聖誕市集台北場12月11日（週五）到13日（週日）在圓山花博公園長廊廣場，上午11點到晚上9點，星期日到晚上8點，一共84攤，是三場裡最多的。德國瓷器品牌MEISSEN和木製裝飾品牌Wendt & Kühn第一次來台灣參展，現場有德國師傅示範瓷偶彩繪。")
f.gloss("Os Stray Kids atuam a 12 de dezembro no Taipei Dome: é o único concerto em Taiwan, ainda há bilhetes à venda. O mercado alemão de Natal em Taipé é de 11 a 13 de dezembro no Yuanshan Expo Park: 84 bancas no total, domingo até às 20h00. A porcelana alemã MEISSEN expõe pela primeira vez em Taiwan.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Concerto de Natal　Concert file", 25, "sans", True, OLIVE); yy += 56
for t in [
"12月12日（六）18:00–22:00",
"開場：GENBLUE幻藍小熊",
"壓軸：盧廣仲，首次虛實共演",
"12月13日（日）18:00–22:00",
"開場：小男孩樂團，壓軸：玖壹壹",
"地點：新北市民廣場，免費入場",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "Os factos da semana　This week", 25, "sans", True, OLIVE); yy += 58
for t in [
"週一 12/7 大雪，零股9點開盤",
"週二 12/8 阿凡達典藏版發行",
"週五 12/11 德國市集台北場開幕",
"週六 12/12 TPBL本週四場開打",
"週六 12/12 耶誕演唱會、Stray Kids",
"週日 12/13 菊展閉幕，演唱會第二晚",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "A palavra　Word of the week", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「壓軸」 — o último cantor a subir ao palco. 盧廣仲 é o grande final do dia 12, os 玖壹壹 do dia 13.", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("Quiz rápido　Quick quiz", 25)
q.ex("A2", "單選", "B", "A 12 de dezembro, as GENBLUE 幻藍小熊 abrem o espetáculo.",
"耶誕城演唱會12月12日誰開場？", opts=["A. 盧廣仲", "B. GENBLUE幻藍小熊", "C. 玖壹壹"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "A 13 de dezembro, o grande final é dos 玖壹壹.",
"耶誕城演唱會12月13日誰壓軸？", opts=["A. 盧廣仲", "B. 小男孩樂團", "C. 玖壹壹"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "Os Stray Kids atuam no Taipei Dome.",
"Stray Kids台北演唱會在哪裡？", opts=["A. 台北小巨蛋", "B. 台北大巨蛋", "C. 台北流行音樂中心"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "O mercado alemão de Natal em Taipé tem 84 bancas no total.",
"德國聖誕市集台北場有幾攤？", opts=["A. 84攤", "B. 45攤", "C. 19攤"], size=22.5, gap=8)
q.head("Manchetes　Headline words", 25)
q.ex("A2", "完成句子", "19", "No concerto de Natal atuam 19 artistas em dois dias.",
"耶誕演唱會一共有___組歌手。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "幻藍小熊", "A 12 de dezembro, as GENBLUE 幻藍小熊 abrem o espetáculo.",
"12月12日由GENBLUE___開場。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "壓軸", "盧廣仲 é o grande final de 12 de dezembro.",
"盧廣仲是12月12日的___。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "賣完", "Os bilhetes dos AAA para dois dias já esgotaram todos.",
"AAA兩天的門票已經___。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "圓山花博", "O mercado alemão de Natal em Taipé é no Yuanshan Expo Park.",
"德國市集台北場在___公園。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "45", "A Christmasland vai de 13 de novembro a 27 de dezembro: 45 dias.",
"耶誕城展到12月27日，一共___天。", instr="Completar", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("Vida　Life", "Lucerna", "Página 2　Chega 大雪　Como vestir num inverno ameno　Novas regras em vigor　Snow, a warm winter and new rules")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("大雪報到，冬天可能是暖冬", 32)
f.para("大雪在12月7日報到。大雪是二十四節氣第21個，今年12月7日（週一）上午10點52分左右交節氣，農曆十月廿九。中央氣象署說，今年冬天可能是暖冬：超強聖嬰現象影響台灣，海洋聖嬰指標已經到2.5，暖冬機率高。")
f.para("暖冬不等於一直不冷。氣象署提醒，平流層異常增暖可能讓氣溫震盪加劇，還是要小心氣溫突然下降。12月2日起轉偏東南風，白天高溫可以到30°C；下一波比較明顯的天氣變化，可能在12月9日、10日左右。早晚溫差大，保暖先做好：頭、肚子和腳最重要。")
f.para("大雪吃什麼？老話說「冬天進補，開春打虎」，大雪適合平補：多吃黑色食物，像黑豆、黑芝麻、黑木耳，溫和不上火。天冷也要多喝溫水，少喝冰的。")
f.gloss("大雪 cai a 7 de dezembro: é o 21.º dos vinte e quatro termos solares. Este ano, por efeito de um El Niño fortíssimo, o inverno em Taiwan pode ser ameno, mas as temperaturas oscilam muito: cuidado com o frio súbito. A partir de 2 de dezembro os dias aquecem, com máximas até 30 °C.")
f.title("本週天氣：白天熱，早晚涼", 32)
f.para("氣象署11月27日發布的一個月展望說，12月5日到11日，全台平均氣溫偏高，雨量接近正常。11月30日到12月6日這一週，西半部白天高溫27到31°C，早晚17到21°C，日夜溫差超過10°C。白天熱、早晚涼，出門要帶一件外套，洋蔥式穿法最方便。")
f.para("第一週初東北季風增強，迎風面轉涼有短暫雨；之後受太平洋高壓影響，轉偏東南風，明顯回暖。第二週中後段，鋒面或華南雲系接近，全台降雨機率提高。12月9日鋒面通過，東北季風增強，北部轉涼，請見右邊的天氣框。")
f.gloss("De 5 a 11 de dezembro as temperaturas estão acima da média, a chuva perto do normal. De dia 27 a 31 °C, de manhã e à noite 17 a 21 °C: mais de 10 °C de diferença. A 9 de dezembro passa uma frente, a monção do nordeste reforça-se, o norte arrefece e aumenta a probabilidade de chuva.")
f.title("12月新制：零股9點開盤", 32)
f.para("12月7日（週一）起，盤中零股交易和整股同步：上午8點30分開放委託，9點開盤，舊制是9點委託、9點10分第一次撮合，收盤一樣是下午1點30分。零股就是不到一張的股票，小錢也可以買，適合小資族。")
f.para("同月其他新制：12月1日健康幣開放兌換，滿1,000幣可以用；國旅住宿補助延長到年底；LINE Pay Money納入TPASS 2.0回饋；12月3日EZ WAY擴大健保卡驗證。出門、買東西之前，先查新制怎麼用。")
f.gloss("A partir de 7 de dezembro, as ordens de 零股 podem ser colocadas a partir das 8h30 e o mercado abre às 9h00, como para as ações inteiras. Uma 零股 é menos de um lote: com pouco dinheiro também se podem comprar ações. Em dezembro entram em vigor outras novidades: 健康幣, subsídios para viagens em Taiwan, reembolsos TPASS.")
f.box("Exercício　Practice example", [
("白天31°C，早晚17°C，31減17等於14度。日夜溫差14°C。零股舊制9點10分第一次撮合，新制9點開盤，提早10分鐘。", "serif", False, INK, 22, 1.4),
("Calcula: quantos graus entre o dia e a manhã/noite? Quantos minutos mais cedo começam as novas regras do que as antigas?", "sans", False, GREY, 19.5, 1.35),
])
f.head("Percebeste?　Did you get it?", 25)
f.ex("A2", "單選", "A", "大雪 é o 21.º dos vinte e quatro termos solares.",
"大雪是二十四節氣第幾個？", opts=["A. 第21個", "B. 第20個", "C. 第22個"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Um El Niño fortíssimo pode tornar este inverno ameno.",
"今年冬天為什麼可能是暖冬？", opts=["A. 超強聖嬰現象", "B. 東北季風增強", "C. 太平洋高壓減弱"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "A partir de 2/12, as máximas podem chegar a 30 °C.",
"12月2日起白天高溫可以到幾度？", opts=["A. 21°C", "B. 30°C", "C. 17°C"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "As novas regras das 零股 começam a 7 de dezembro.",
"零股新制從哪天開始？", opts=["A. 12月1日", "B. 12月3日", "C. 12月7日"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Com as novas regras das 零股, o mercado abre às 9h00.",
"零股新制幾點開盤？", opts=["A. 9點10分", "B. 9點", "C. 8點30分"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "As 健康幣 podem usar-se a partir de 1.000.",
"健康幣滿幾幣可以用？", opts=["A. 1,000幣", "B. 100幣", "C. 500幣"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("Completar　Fill in", 25)
f.ex("A2", "完成句子", "報到", "大雪 é o termo solar de 7 de dezembro.",
"大雪在12月7日___。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "暖冬", "Este inverno pode ser ameno.",
"今年冬天可能是___。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "平補", "大雪: alimentação equilibrada, mais alimentos pretos.",
"大雪適合___，多吃黑色食物。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "溫差", "Entre o dia e a manhã/noite há mais de 10 °C de diferença.",
"白天高溫27到31°C，早晚17到21°C，日夜___超過10°C。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "一張", "零股 são ações por menos de um lote.",
"零股就是不到___的股票。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "委託", "Com as novas regras das 零股, as ordens começam às 8h30.",
"零股新制8點30分開放___。", instr="Completar", size=22.5, gap=8)
f.head("Calcula　Work it out", 25)
f.ex("A2", "單選", "B", "31 menos 17 é igual a 14.",
"白天31°C，早晚17°C，溫差幾度？", opts=["A. 10°C", "B. 14°C", "C. 12°C"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Das 9h10 às 9h00: 10 minutos mais cedo.",
"舊制9點10分第一次撮合，新制9點開盤，提早幾分鐘？", opts=["A. 10分鐘", "B. 30分鐘", "C. 20分鐘"], size=22.5, gap=8)
f.match_set("A2", "配對",
["大雪", "暖冬", "零股", "溫差"],
["12月7日報到，二十四節氣第21個", "超強聖嬰影響，氣溫偏高", "不到一張的股票，12月7日新制", "白天和早晚相差超過10°C"],
["a", "b", "c", "d"],
["大雪 — 7 de dezembro, o 21.º dos 24 termos solares.",
"暖冬 — El Niño fortíssimo, temperaturas acima da média.",
"零股 — ações abaixo de um lote, regras 7/12.",
"溫差 — entre o dia e a manhã/noite, mais de 10 °C de diferença."],
instr="Relacionar")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，早晚溫差大，出門記得帶外套（資料照片）。天冷了，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Caixa de factos　This week's facts", 24, "sans", True, OLIVE); yy += 56
for t in [
"大雪：12月7日上午10點52分左右",
"暖冬：超強聖嬰，海洋聖嬰指標2.5",
"天氣：白天27到31°C，早晚17到21°C",
"零股：12月7日起，8點30分委託、9點開盤",
"新制：健康幣12月1日、國旅補助到年底",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "E tu?　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "O tempo arrefeceu: como te aqueces? As novas regras das 零股 entraram em vigor: experimenta-as!", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Está frio: como te aqueces? Queres experimentar as novas regras?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 532, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "O tempo　Weather", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "12月7日、8日還是暖熱，台北白天30°C左右；12月8日鋒面接近，12月9日鋒面通過，東北季風增強，北部轉涼。12月10日到12日台北白天21到23°C，早晚19到20°C，北部、東半部有短暫雨。13日季風減弱、氣溫回升，台北19到25°C，多雲短暫雨。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "A 7 e 8 de dezembro continua quente, em Taipei até 32 °C. A 9 de dezembro passa uma frente; a monção arrefece o norte para 21–23 °C de 10 a 12 de dezembro, com chuvas breves. A 13 de dezembro a monção abranda, em Taipei 19–25 °C, chuvas breves.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
