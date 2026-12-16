# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8, issue week Mon 2026-12-14 to Sun 2026-12-20.
# All target text written natively for the Taiwan / Hong Kong ecosystem.
# W50 promises honoured: German market Taoyuan Dec 18-20 (P3),
# HBL playoffs Hsinchu Dec 14-27 (P4), Taichung Christmas Carnival
# Dec 14-Jan 3 (P3), readers' letters + best P8 writing (P7 disclosure,
# rolls to VOL.9 — no real letter arrived by press time).
# P2 weather box filled 2026-12-15: qualitative CWA weekly outlook, no daily numbers.
# No international politics; no Chinese domestic politics.
# Explanation layer in Portuguese (fan-out from the zh-tw core).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.8　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAIWAN E HONG KONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年12月14日至12月20日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.8　流星雨　雙片對決　馬拉松", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "TEXTO EM CHINÊS TRADICIONAL　EXPLICAÇÕES EM PORTUGUÊS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "A notícia principal　THE BIG STORY", 17, "sans", True, OLIVE)
hl = "今晚流星雨，抬頭就能看"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "12月14日晚上10點極大　每小時上看150顆　月亮提早下山", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("今晚抬頭，看流星雨", 32)
f.byline("本報訊　資料來源：台北市立天文科學教育館預報，12月初")
f.para("雙子座流星雨今晚到極大，台北天文館預報12月14日（週一）晚上10點左右達極大，天頂每小時流星數上看150顆，是今年最後一場大型流星雨。雙子座流星雨是年度三大流星雨之一，速度中等，常常出現明亮的火流星，肉眼就能看。")
f.para("今晚最適合看流星雨：月亮大約晚上9點33分西落，整夜沒有月光干擾；到15日凌晨2時，輻射點過中天前後，數量最多。雙子座流星雨的母體是小行星3200法厄同，是少數不是彗星帶來的流星雨。")
f.para("去哪裡看？台北有雙溪、圓山、道南三座河濱公園；想看更多，就去合歡山鳶峰、墾丁龍磐、台東鹿野高台。流星雨不用望遠鏡，肉眼就能看。記得穿暖一點，帶一件外套。怎麼看流星雨，詳見第7版。")
f.gloss("Hoje à noite é o máximo da chuva de meteoros Gémeos: por volta das 22h00 de 14 de dezembro, até 150 meteoros por hora. A Lua põe-se às 21h33 e não há luar a noite toda; até às 2h00 de dia 15, o número é maior. O corpo-mãe é o asteroide 3200 Faetonte. Vê-se dos parques ribeirinhos de Taipé, a olho nu.")
f.title("雙片連兩天上映，影廳規格也對決", 32)
f.para("《沙丘：第三部》12月15日（週二）在台灣搶先上映，《復仇者聯盟：末日崛起》12月16日（週三）接著上映，比美國早兩天。北美兩片同日12月18日對決，台灣先看得到。")
f.para("影廳規格也在對決：台灣IMAX廳檔期給了《沙丘》，《復聯5》主打迪士尼影廳認證「INFINITY VISION」，是《復仇者聯盟》系列第一次不在IMAX放映。導演丹尼・維勒納夫受訪說，對同檔對決感到失望。雙片對決詳見第3版。")
f.gloss("《沙丘：第三部》 estreia em Taiwan a 15 de dezembro, 《復仇者聯盟：末日崛起》 a 16, dois dias antes dos EUA. As IMAX ficam com 《沙丘》; 《復聯5》 usa o «INFINITY VISION», fora do IMAX pela primeira vez.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "Ficha meteoros　Meteor file", 25, "sans", True, OLIVE); yy += 56
for t in [
"極大：12月14日（一）22:00左右",
"數量：每小時上看150顆",
"月亮：約21:33西落，無月光干擾",
"最多：15日凌晨2時前後",
"母體：小行星3200法厄同",
"地點：河濱公園、合歡山、墾丁",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "Os factos da semana　This week", 25, "sans", True, OLIVE); yy += 58
for t in [
"週一 12/14 雙子座流星雨極大22:00",
"週二 12/15 《沙丘：第三部》上映",
"週三 12/16 《復聯5》上映、勇士主場",
"週五 12/18 劉德華紅館、德國市集桃園場",
"週六 12/19 勇士主場、耶誕早餐跑",
"週日 12/20 臺北馬拉松06:30、張杰啟德",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "A palavra　Word of the week", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「極大期」 — a altura em que há mais meteoros. O máximo dos Gémeos é às 22h00 de 14 de dezembro.", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("Quiz rápido　Quick quiz", 25)
q.ex("A2", "單選", "B", "O máximo dos Gémeos é às 22h00 de 14 de dezembro.",
"雙子座流星雨極大期是幾點？", opts=["A. 晚上9點33分", "B. 晚上10點", "C. 凌晨2點"], size=22.5, gap=8)
q.ex("A2", "單選", "C", "Até 150 meteoros por hora.",
"雙子座流星雨每小時上看幾顆？", opts=["A. 15顆", "B. 50顆", "C. 150顆"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "《沙丘：第三部》 estreia em Taiwan a 15 de dezembro.",
"《沙丘：第三部》台灣哪天上映？", opts=["A. 12月15日", "B. 12月16日", "C. 12月18日"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "《復仇者聯盟：末日崛起》 estreia a 16 de dezembro.",
"《復仇者聯盟：末日崛起》台灣哪天上映？", opts=["A. 12月15日", "B. 12月16日", "C. 12月18日"], size=22.5, gap=8)
q.head("Manchetes　Headline words", 25)
q.ex("A2", "完成句子", "150", "Até 150 meteoros por hora.",
"雙子座流星雨每小時上看___顆。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "法厄同", "O corpo-mãe é o asteroide 3200 Faetonte.",
"雙子座流星雨的母體是小行星3200___。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "極大期", "Chega ao máximo às 22h00 de 14 de dezembro.",
"雙子座流星雨12月14日晚上10點到___。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "IMAX", "As salas IMAX de Taiwan ficam com 《沙丘》.",
"台灣___廳檔期給了《沙丘》。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "18", "Na América do Norte, os dois filmes estreiam no mesmo dia, 18 de dezembro.",
"北美兩片12月___日同日對決。", instr="Completar", size=22.5, gap=8)
q.ex("A2", "完成句子", "2", "Até às 2h00 de dia 15, o número é maior.",
"到15日凌晨___時，流星數量最多。", instr="Completar", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("Vida　Life", "Lucerna", "Página 2　O inverno tarda a chegar　A contagem da LINE　Novas regras em vigor　A warm winter, a LINE deadline and new rules")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("12月還穿短袖，冬天去哪了", 32)
f.para("暖冬還沒走，首波冷氣團還沒來：台灣12月初持續偏暖，白天高溫31到32度，Threads上「冬季受害者」瘋傳，12月還穿短袖。截至12月7日，台北測站還沒有出現首波大陸冷氣團。")
f.para("冷氣團的定義是台北最低溫14度以下。台灣颱風論壇說，近30年平均首波報到時間是12月8日，今年可能更晚。預報說12月14日前後有降溫訊號，但強度未必達到冷氣團標準。")
f.para("暖冬不等於一直不冷。早晚溫差大，出門要帶一件外套，洋蔥式穿法最方便。頭、肚子和腳最重要，保暖先做好。")
f.gloss("Em Taiwan, o início de dezembro continua quente, com máximas de 31 a 32 °C: ainda se anda de manga curta em dezembro. Até 7 de dezembro, Taipé ainda não teve a primeira massa de ar frio do continente (só conta quando a mínima em Taipé desce abaixo de 14 °C). Em média, nos últimos 30 anos, a primeira chega a 8 de dezembro; este ano pode ser mais tarde, com um sinal de arrefecimento por volta de 14 de dezembro.")
f.title("LINE刪帳號倒數，只綁臉書的要小心", 32)
f.para("LINE台灣9月4日公告：只連結Facebook、沒有設定電話號碼的帳號，要在台灣時間12月31日（週四）晚上11點59分前完成電話號碼設定，不然帳號會被系統刪除。貼圖、代幣、買過的東西、聊天紀錄、好友名單都救不回來。已經綁電話的用戶不受影響。")
f.para("官方提醒：綁定只在LINE App裡面操作，不要點外部連結，小心釣魚詐騙。一組電話只能綁一個帳號，幫長輩設定時，不要用自己的門號。")
f.gloss("As contas LINE só ligadas ao Facebook, sem número de telefone, têm de concluir a ligação do telefone até às 23h59 de 31 de dezembro, ou a conta é apagada: autocolantes, moedas e conversas perdem-se. A ligação faz-se só dentro da app LINE; não cliques em ligações externas.")
f.title("健康幣可以換東西了，50嵐月底漲價", 32)
f.para("衛福部推動的「健康幣」12月1日起開放兌換：累積滿1,000幣的民眾，可以在全台超過1.5萬處合作通路折抵或兌換，品項有健康食品、運動課程、藥局保健品和部立醫院自費服務。截至11月27日，約96萬人參加，其中約29.9萬人已經達到兌換門檻。")
f.para("北區50嵐門市貼出公告：12月30日（週三）起全面調整售價，大部分品項漲5元。現在北區純茶中杯35元、珍珠紅茶中杯40元、波霸奶茶中杯50元。得正9月、茶湯會11月、春水堂11月都已經漲過了。")
f.gloss("As 健康幣 podem trocar-se a partir de 1 de dezembro: com 1.000 moedas, em mais de 15 mil lojas em Taiwan; cerca de 299 mil pessoas já atingiram o limite. A 50嵐 do norte aumenta os preços a 30 de dezembro: a maior parte sobe 5 dólares; o chá preto com pérolas médio custa agora 40 dólares.")
f.box("Exercício　Practice example", [
("白天32°C，早晚17°C，32減17等於15度。日夜溫差15°C。珍珠紅茶中杯40元，漲5元變45元。", "serif", False, INK, 22, 1.4),
("Calcula: quantos graus entre o dia e a manhã/noite? Depois do aumento, quanto custa o chá com pérolas?", "sans", False, GREY, 19.5, 1.35),
])
f.head("Percebeste?　Did you get it?", 25)
f.ex("A2", "單選", "A", "No início de dezembro, as máximas em Taipé são 31–32 °C.",
"12月初台北白天高溫幾度？", opts=["A. 31到32度", "B. 14度", "C. 17度"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Massa de ar frio: a mínima em Taipé desce abaixo de 14 °C.",
"首波冷氣團的定義是什麼？", opts=["A. 台北最低溫17度以下", "B. 台北最低溫14度以下", "C. 台北最低溫20度以下"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "A LINE apaga as contas a 31 de dezembro às 23h59.",
"LINE刪帳號期限是哪天？", opts=["A. 12月14日", "B. 12月30日", "C. 12月31日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "As contas só com Facebook, sem telefone, são apagadas.",
"哪一種LINE帳號會被刪除？", opts=["A. 只綁Facebook、沒綁電話", "B. 已經綁電話", "C. 沒有好友"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "As 健康幣 podem trocar-se a partir de 1.000.",
"健康幣滿幾幣可以兌換？", opts=["A. 100幣", "B. 1,000幣", "C. 500幣"], size=22.5, gap=8)
f.ex("A2", "單選", "C", "A 50嵐 do norte aumenta os preços a 30 de dezembro.",
"北區50嵐哪天起漲價？", opts=["A. 12月14日", "B. 12月1日", "C. 12月30日"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("Completar　Fill in", 25)
f.ex("A2", "完成句子", "短袖", "No início de dezembro, em Taipé faz 31 a 32 °C de dia: ainda se anda de manga curta.",
"12月還穿___，冬天去哪了？", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "14", "Massa de ar frio: a mínima em Taipé desce abaixo de 14 °C.",
"冷氣團的定義是台北最低溫___度以下。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "31", "O prazo para a LINE apagar contas é 31 de dezembro.",
"LINE刪帳號期限是12月___日。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "電話", "As contas só com Facebook, sem telefone, são apagadas.",
"只綁Facebook、沒綁___的帳號會被刪除。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "1,000", "As 健康幣 podem trocar-se a partir de 1.000.",
"健康幣滿___幣可以兌換。", instr="Completar", size=22.5, gap=8)
f.ex("A2", "完成句子", "5", "A maior parte dos artigos da 50嵐 sobe 5 dólares.",
"50嵐大部分品項漲___元。", instr="Completar", size=22.5, gap=8)
f.head("Calcula　Work it out", 25)
f.ex("A2", "單選", "B", "32 menos 17 é igual a 15.",
"白天32°C，早晚17°C，溫差幾度？", opts=["A. 10°C", "B. 15°C", "C. 12°C"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "40 mais 5 é igual a 45.",
"珍珠紅茶中杯40元，漲5元後變幾元？", opts=["A. 45元", "B. 50元", "C. 35元"], size=22.5, gap=8)
f.match_set("A2", "配對",
["暖冬", "冷氣團", "健康幣", "50嵐"],
["12月還穿短袖，白天31到32度", "台北最低溫14度以下，首波還沒來", "滿1,000幣可以兌換，12月1日起", "北區12月30日起漲價，大部分漲5元"],
["a", "b", "c", "d"],
["暖冬 — em dezembro ainda se anda de manga curta, 31 a 32 °C de dia.",
"冷氣團 — mínima em Taipé abaixo de 14 °C; a primeira ainda não chegou.",
"健康幣 — a partir de 1.000 moedas, desde 1 de dezembro.",
"50嵐 — no norte, aumento a 30 de dezembro, a maior parte mais 5 dólares."],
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
"暖冬：12月初白天31到32°C",
"冷氣團：台北最低溫14°C以下才算",
"首波：近30年平均12月8日報到",
"LINE：12月31日23:59前綁電話",
"健康幣：滿1,000幣，逾1.5萬處兌換",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "E tu?　Over to you", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "Ainda andas de manga curta em dezembro? Achas o inverno ameno bom ou mau?", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Já ligaste o telefone à LINE? Escreve-nos — canto dos leitores, página 7.", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 480, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "O tempo　Weather", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "中央氣象署一週預報：12月14–15日鋒面通過、東北季風增強，北部轉涼有雨；16日季風減弱、天氣最穩定；17–18日水氣再增；19日下半天另一波鋒面到，20日最冷，北部低溫下探14度以下，可能成為入冬首波大陸冷氣團。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Previsão semanal da CWA: uma frente e uma monção de nordeste mais forte arrefecem o norte a 14–15 de dezembro; 16 de dezembro é o dia mais estável; a humidade volta a 17–18; outra frente chega ao fim do dia 19 e 20 de dezembro é o dia mais frio, com mínimas no norte abaixo de 14 °C — possivelmente a primeira massa de ar frio da época.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
