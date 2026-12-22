# -*- coding: utf-8 -*-
# W53 zh-tw core, VOL.10: P5 youth, P6 deep read.
# P5: Ultimate Song Chart awards + Mayday film + GSAT countdown.
# P6: New Year rules, minimum wage first over NT$30,000 (bar chart).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Juventude", "Lucerna", "第5版　叱咤元旦夜　五月天電影　學測倒數　Prémios, um filme e exames")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("叱咤元旦夜，我最喜愛即場投票", 30)
f.para("香港人元旦夜的固定節目，是商業電台叱咤樂壇流行榜頒獎典禮：2027年1月1日（週五）晚上7點在亞洲國際博覽館舉行，門票已全部售罄。叱咤自1995年度起固定在翌年1月1日舉行，是香港唯一日期固定的流行音樂頒獎禮。")
f.para("最緊張的是「我最喜愛的歌曲」：投票分階段進行，最後五強在元旦夜由現場觀眾即場表決。賽前社群拉票，賽後名單公布，主要獎項得主典禮後補上 [TO-FILL 2027-01-01]。")
f.gloss("A noite de Ano Novo de Hong Kong pertence aos prémios Ultimate Song Chart, a 1 de jan. às 19h na AsiaWorld-Expo, esgotados. A «minha canção favorita» é votada ao vivo pelo público. Vencedores: [TO-FILL 2027-01-01].")
f.title("五月天進戲院跨年", 32)
f.para("今年跨年夜，五月天不在舞台上，而在大銀幕上：《五月天5525大電影：昨日重現》12月31日正式上映，把「回到那一天」巡迴162場演出濃縮成106分鐘；第二部《飛向未來》定檔2027年3月27日。")
f.para("12月15日台北大巨蛋巨大螢幕狂歡盛典，號召3.1萬名歌迷到場，團員宣布接下來休團兩年。休團前最後一個跨年，粉絲進戲院一起倒數、一起合唱。首週票房有公布才寫 [TO-FILL 2027-01-03]。")
f.gloss("Os Mayday passam a noite da contagem decrescente no grande ecrã: o filme-concerto estreia a 31 de dez., 162 espetáculos em 106 minutos, antes de uma pausa de dois anos. Números da estreia, só se forem publicados: [TO-FILL 2027-01-03].")
f.title("別人放連假，高三在倒數", 32)
f.para("別人放連假，高三生在倒數：116學年度學測2027年1月22日（週五）到24日（週日）連考三天，六科自由選考，國文分國綜、國寫兩節。應考資訊與試場分配1月5日（週二）早上9點開放查詢，1月21日下午看試場，成績2月25日公布。")
f.para("以12月28日計，距學測25天；元旦連假是考前最後一個三天假期。圖書館與自習室人潮、家長陪考安排，是校園真實話題。")
f.gloss("Enquanto os outros estão de folga, os alunos do último ano fazem a contagem decrescente: o GSAT decorre de 22 a 24 de jan., as salas de exame podem ser consultadas a partir de 5 de jan. e as notas saem a 25 de fev. Desde 28 de dez., faltam 25 dias.")
f.title("跨年夜，年輕人這樣過", 32)
f.para("年輕人的跨年行程表大概是這樣：12月31日下班下課先吃晚餐，晚上去市府廣場或進戲院，午夜倒數，凌晨搭42小時不收班的捷運回家，元旦清晨再去追曙光。行程排滿，也要記得睡覺。")
f.para("香港年輕人元旦夜多了一個選擇：去亞洲國際博覽館看叱咤，或在家看直播即場投票結果。兩座城市，同一種熬夜。")
f.gloss("O horário dos jovens: jantar, multidão da contagem decrescente ou cinema, metro toda a noite para casa, nascer do sol. Hong Kong junta a entrega de prémios. A mesma noite longa, duas cidades.")
f.title("打卡收官，最後機會這樣排", 32)
f.para("冬日小鎮銅鑼灣區1月3日收官，中環和尖沙咀到1月5日；連假最後一天先去銅鑼灣，收假後再補中環。最後機會的人潮最擠，早去比晚去好。")
f.gloss("Causeway Bay fecha a 3 de jan. e Central vai até 5 de jan.: faz primeiro o local que fecha e vai cedo.")
f.box("練習例子　Exemplo guiado", [
("電影106分鐘，等於1小時46分鐘。12月28日到1月22日，一共25天。", "serif", False, INK, 22, 1.4),
("Calcula: 106 minutos; de 28 de dez. a 22 de jan. são 25 dias.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Percebeste?", 25)
f.ex("B1", "單選", "A", "Prémios: 1 de jan., 19h, Expo.",
"叱咤頒獎典禮何時何地？", opts=["A. 1月1日晚上7點，亞洲國際博覽館", "B. 12月31日午夜，維港", "C. 1月3日下午，銅鑼灣"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Canção favorita votada ao vivo.",
"「我最喜愛的歌曲」怎樣決定？", opts=["A. 評審閉門決定", "B. 現場觀眾即場投票", "C. 抽籤決定"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Filme dos Mayday: estreia a 31 de dez.",
"五月天演唱會電影哪天上映？", opts=["A. 12月15日", "B. 1月1日", "C. 12月31日"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "162 espetáculos em 106 minutos.",
"電影把幾場演出濃縮成106分鐘？", opts=["A. 25場", "B. 162場", "C. 5525場"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "GSAT: 22–24 de jan., três dias.",
"學測哪幾天考試？", opts=["A. 1月22日到24日", "B. 1月5日到7日", "C. 2月4日到10日"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Consultar salas a partir de 5 de jan.",
"學測哪天開放查應考資訊？", opts=["A. 1月21日", "B. 2月25日", "C. 1月5日"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Completar", 25)
f.ex("B1", "完成句子", "叱咤", "Ultimate Song Chart: chizha.",
"香港元旦夜頒獎禮叫___樂壇流行榜。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "即場投票", "Votação ao vivo do público.",
"最後五強由現場觀眾___。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "戲院", "Contagem decrescente no cinema.",
"五月天今年在___裡跨年。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "休團", "Segue-se uma pausa de dois anos.",
"五月天宣布接下來___兩年。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "學測", "Contagem decrescente do GSAT.",
"高三生倒數1月22日的___。", instr="Completar", size=22.5, gap=8)
f.ex("B1", "完成句子", "試場", "Consulta a tua sala a 5 de jan.",
"1月5日開放查應考資訊與___分配。", instr="Completar", size=22.5, gap=8)
f.head("算一算　Calcula", 25)
f.ex("B1", "單選", "B", "106 minutos são 1 h 46 min.",
"106分鐘等於多久？", opts=["A. 1小時6分鐘", "B. 1小時46分鐘", "C. 2小時6分鐘"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "De 28 de dez. a 22 de jan. são 25 dias.",
"12月28日到1月22日，一共幾天？", opts=["A. 15天", "B. 22天", "C. 25天"], size=22.5, gap=8)
f.match_set("B1", "配對",
["叱咤", "五月天電影", "學測", "冬日小鎮"],
["1月1日晚上7點，即場投票", "12月31日上映，106分鐘", "1月22日到24日連考三天", "銅鑼灣1月3日收官"],
["a", "b", "c", "d"],
["Prémios: 1 de jan., 19h, voto ao vivo.",
"Filme dos Mayday: estreia a 31 de dez.",
"GSAT: 22–24 de jan., três dias.",
"WinterFest: Causeway Bay termina a 3 de jan."],
instr="Relacionar")
f.end_report()

rx = COLX[3]
image(p, "notes.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "學測倒數，筆記寫滿一頁（資料照片）。連假裡的高三教室。",
"Foto: Thought Catalog — CC0 (Unsplash)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "學測小檔　Ficha do GSAT", 25, "sans", True, OLIVE); yy += 56
for t in [
"考試：1月22日到24日連考三天",
"科目：六科自由選考",
"查試場：1月5日早上9點起",
"看試場：1月21日下午",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　E tu?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "元旦夜你看叱咤、進戲院，還是去追曙光？學測倒數，你怎樣排複習？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Prémios, cinema ou nascer do sol? Como fazes as revisões?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 640, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "元旦夜小檔　Noite de 1 de jan.", 25, "sans", True, OLIVE); yy += 56
for t in [
"叱咤：1月1日19:00，亞洲國際博覽館",
"門票：已全部售罄",
"我最喜愛：現場觀眾即場投票",
"得獎名單：[TO-FILL 2027-01-01]",
"五月天電影：12月31日上映，106分鐘",
"首週票房：[TO-FILL 2027-01-03]",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "Vencedores na noite de 1 de jan.; números do filme a 3 de jan.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　Leitura a fundo", "Lucerna", "第6版　新制上路　最低工資破三萬　讀長條圖　Novas regras, em números")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("新年第一天，薪水單先變了", 32)
f.byline("本報訊　資料來源：勞動部、行政院公告，2026年")
f.para("2027年1月1日起，最低工資月薪由29,500元調到30,900元，增加1,400元、調幅4.745%，首度突破三萬元；時薪由196元調到205元。這是連續第11年調漲，約261萬名勞工受惠，月薪調升金額為十多年來最多。")
f.para("同日勞保費率由12.5%調到13%，投保薪資第一級同步調整到30,900元。產假延長、育兒假等新制同日生效或預告中，個別項目以公告狀態為準，未定案者不與已核定項目混寫。")
f.gloss("Desde 1 de jan. de 2027, o salário mínimo sobe para 30.900 NT$ por mês e 205 NT$ por hora, mais 4,745 por cento, a 11.ª subida seguida, para cerca de 2,61 milhões de trabalhadores.")
f.title("讀懂薪水單：三個數字先看", 32)
f.para("看薪水單先看三個數字：本薪加經常性津貼有沒有達到30,900元，勞保投保薪資是不是30,900元這一級，勞保自付額有沒有跟著費率變。加班費不能拿來湊足最低工資，這是常見誤會。")
f.para("1月的薪資通常1月底或2月初發放，屆時逐項核對。數字看懂了，新制才真的進口袋。")
f.title("最低工資，不再叫基本工資", 32)
f.para("用詞也是語言點：以前叫「基本工資」，2025年1月1日起依《最低工資法》改稱「最低工資」。看新聞分清新舊名稱，才不會以為是兩種不同的錢。")
f.gloss("Verifica três números no recibo de vencimento: salário base mais subsídios regulares, escalão do salário segurado e a tua parte do seguro de trabalho. As horas extraordinárias não completam o salário mínimo.")
f.gloss("Também o nome mudou: «salário básico» passou a «salário mínimo» pela Lei do Salário Mínimo, desde 1 de jan. de 2025.")
f.end_report()

# ---- chart: minimum wage bar chart (official figures) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "最低工資月薪　Salário mínimo mensal — números oficiais, lê as barras", 27, "sans", True, OLIVE)
BARS = [("2007年", 17280), ("2016年", 20008), ("2026年", 29500), ("2027年", 30900)]
bx0, bw_max = MX + 190, 980
byy = chy + 70
for name, val in BARS:
    p.text(bx0 - 16, byy + 26, name, 22, "serif", True, INK, anchor="end")
    wbar = bw_max * val / 30900.0
    p.rect(bx0, byy, wbar, 36, fill=OLIVE)
    p.text(bx0 + wbar + 14, byy + 27, f"{val:,}元", 22, "serif", False, INK)
    byy += 58
chart_end = byy + 6
p.text(MX, chart_end + 24, "月薪2007年17,280元、2016年20,008元、2026年29,500元、2027年30,900元。數字引勞動部歷年公告。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Salário mínimo mensal: 17.280 em 2007 a 30.900 em 2027.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Lê o gráfico", 25)
e.ex("B2", "單選", "A", "A barra de 2027 é a mais longa.",
"長條圖裡最長的是哪一條？", opts=["A. 2027年30,900元", "B. 2016年20,008元", "C. 2007年17,280元"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "30.900 menos 29.500 são 1.400.",
"2027年比2026年月薪多幾元？", opts=["A. 900元", "B. 1,400元", "C. 4,745元"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "30.900 menos 20.008 são 10.892.",
"2027年比2016年月薪多幾元？", opts=["A. 8,892元", "B. 9,892元", "C. 10,892元"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Primeira vez acima de 30.000 NT$.",
"2027年月薪有什麼第一次？", opts=["A. 首度突破三萬元", "B. 首度調漲", "C. 首度超過時薪"], size=22.5, gap=8)
e.head("深讀測驗　Questionário a fundo", 25)
e.ex("B2", "單選", "B", "Mínimo por hora: 205 NT$.",
"2027年時薪調到幾元？", opts=["A. 196元", "B. 205元", "C. 261元"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Subida de 4,745 por cento.",
"月薪調幅是多少？", opts=["A. 1.4%", "B. 11%", "C. 4.745%"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "11.ª subida anual seguida.",
"最低工資連續第幾年調漲？", opts=["A. 第11年", "B. 第3年", "C. 第25年"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Cerca de 2,61 milhões de trabalhadores ganham.",
"約幾名勞工受惠？", opts=["A. 26萬名", "B. 61萬名", "C. 261萬名"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Seguro de trabalho: taxa de 13 por cento.",
"勞保費率調到多少？", opts=["A. 11.5%", "B. 12.5%", "C. 13%"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Horas extraordinárias não completam o mínimo.",
"哪一項不能拿來湊足最低工資？", opts=["A. 加班費", "B. 本薪", "C. 經常性津貼"], size=22.5, gap=8)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("填一填　Completar", 25)
e.ex("B2", "完成句子", "30,900", "Salário mínimo mensal: 30.900 NT$.",
"2027年月薪調到___元。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "205", "Salário mínimo por hora: 205 NT$.",
"2027年時薪調到___元。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "1,400", "Subida mensal de 1.400 NT$.",
"月薪增加___元。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "11", "11.ª subida seguida.",
"最低工資連續第___年調漲。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "最低工資", "Agora chama-se salário mínimo.",
"以前叫基本工資，現在叫___。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "薪水單", "Lê primeiro o recibo de vencimento.",
"新年第一天，___先變了。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "13", "Taxa do seguro: 13 por cento.",
"勞保費率調到___%。", instr="Completar", size=22.5, gap=8)
e.ex("B2", "完成句子", "261萬", "Cerca de 2,61 milhões de trabalhadores beneficiam.",
"約___名勞工受惠。", instr="Completar", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　Em números", 25, "sans", True, OLIVE); yy += 56
for t in [
"月薪：29,500元調到30,900元",
"時薪：196元調到205元",
"調幅：月薪4.745%，連11年調漲",
"受惠：約261萬名勞工",
"勞保費率：12.5%調到13%",
"101煙火360秒，維港15分鐘",
"北捷42小時不收班",
"拼假：請4天，連放10天",
"學測：1月22日到24日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "薪水單三問　Três perguntas", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，本薪加經常性津貼有沒有30,900元？第二，勞保投保薪資是不是新的一級？第三，自付額有沒有跟著費率變？三個問題核對完，再把薪水單收好。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Salário base? Escalão segurado? A tua parte?", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
