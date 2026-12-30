# -*- coding: utf-8 -*-
# W01 zh-tw core, VOL.11: P5 youth, P6 deep read.
# P5: YOASOBI Taipei Dome Jan 9-10 + GSAT lookup Jan 5 + WinterFest.
# P6: Spring Festival transport by the numbers (bar chart).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P5 · youth
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jongeren", "Lucerna", "第5版　大巨蛋兩夜　學測查試場　冬日收官　Koepelavonden en examenaftelling")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P5-main")
f.title("大巨蛋兩夜，實名票先取好", 30)
f.para("日本組合YOASOBI亞洲巨蛋巡迴來到台北：1月9日（週六）、10日（週日）晚上6點在台北大巨蛋開唱，下午3點開場，票價1,800元到6,880元，門票已售罄。這是巡迴的海外首站，兩夜都滿場。")
f.para("票是實名制，票面印姓名和證件號碼，入場核對正本，不能轉讓。取票去7-ELEVEN ibon機台：1月9日場1月2日起、1月10日場1月3日起，每筆訂單30元，現場沒有取票櫃檯。歌單與現場實況，演出後補上 [TO-FILL 2027-01-10]。")
f.gloss("YOASOBI speelt 9–10 jan. om 18 uur in Taipei Dome, uitverkocht, kaartjes op naam. Ophalen bij ibon vanaf 2 of 3 jan.; niet aan de zaal. Setlist: [TO-FILL 2027-01-10].")
f.title("查試場這天，先核對四件事", 32)
f.para("1月5日（週二）早上9點，學測應考資訊與試場分配表開放查詢。查的時候核對四件事：應試號碼、考試地點、試場、自己報考的科目和節次。報名時留手機號碼的考生，當天還會收到簡訊。")
f.para("先說清楚：1月5日是查試場，不是看試場。開放查看試場只有1月21日（週四）下午2點到4點。考試當天不用准考證，要帶有效證件正本，學生證不算；開考後超過20分鐘不得入場。")
f.gloss("5 jan. om 9 uur is opzoekdag: examennummer, locatie, lokaal, vakken. Lokaal bekijken alleen 21 jan. 14–16 uur. Neem origineel ID mee; studentenkaart telt niet.")
f.title("別人搶票，高三在倒數", 32)
f.para("別人搶春節車票，高三生在倒數學測：116學年度學測1月22日（週五）到24日（週日）連考三天，六科自由選考，國文分國綜、國寫兩節，成績2月25日公布。第一天考數學A和自然，第二天英文和國文，第三天數學B和社會。")
f.para("以1月4日計，距學測18天。查到試場之後，先把交通路線走一遍，考試當天早上少一個未知數，腦袋多一點空間給題目。")
f.gloss("Terwijl anderen kaartjes jagen, tellen examenkandidaten af: GSAT 22–24 jan., uitslag 25 feb. Vanaf 4 jan. nog 18 dagen. Loop de route één keer vooraf.")
f.title("這一週，年輕人這樣排", 32)
f.para("這一週的行程表大概是這樣：1月4日零時搶東部車票，1月5日零時搶西部和高鐵、早上查試場，週末去大巨蛋聽演唱會或去維園看網球。行程排滿，也要記得睡覺。")
f.para("香港年輕人1月5日晚上多了一個選擇：去中環和尖沙咀看冬日小鎮最後一夜。兩座城市，同一種熬夜。")
f.gloss("Het jongerenrooster: middernacht kaartjes, ochtend examen opzoeken, weekend koepel of tennis. Hongkong voegt de slotavond van WinterFest toe.")
f.title("上期補報：叱咤與電影結果", 32)
f.para("上期預告的結果補上：叱咤樂壇流行榜主要獎項與「我最喜愛的歌曲」得主，典禮後補上 [TO-FILL 2027-01-01]；五月天演唱會電影首週票房，有公布才寫 [TO-FILL 2027-01-03]。")
f.gloss("Uitslagen van vorige week: prijswinnaars [TO-FILL 2027-01-01]; Mayday-filmcijfers [TO-FILL 2027-01-03], alleen als gepubliceerd.")
f.box("練習例子　Oefenvoorbeeld", [
("演唱會下午3點開場、晚上6點開唱。1月4日到1月22日，一共18天。", "serif", False, INK, 22, 1.4),
("Reken uit: deuren 15 uur, show 18 uur; 18 dagen tot GSAT.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Begrepen?", 25)
f.ex("B1", "單選", "A", "YOASOBI: 9–10 jan., Taipei Dome.",
"YOASOBI演唱會何時何地？", opts=["A. 1月9日、10日，台北大巨蛋", "B. 1月5日，中環", "C. 1月17日，維多利亞公園"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Kaartjes op naam zijn niet overdraagbaar.",
"實名票有什麼規定？", opts=["A. 可以轉讓", "B. 不能轉讓，核對證件正本", "C. 現場買就好"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Opzoeken 5 jan., bekijken 21 jan.",
"開放查看試場是哪天？", opts=["A. 1月5日", "B. 1月22日", "C. 1月21日下午"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "Studentenkaart telt niet.",
"學測當天哪種證件不算？", opts=["A. 身分證", "B. 學生證", "C. 護照"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "GSAT: 22–24 jan., drie dagen.",
"學測哪幾天考試？", opts=["A. 1月22日到24日", "B. 1月5日到7日", "C. 2月4日到10日"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "Opzoeken opent 5 jan. om 9 uur.",
"學測哪天開放查應考資訊？", opts=["A. 1月21日", "B. 2月25日", "C. 1月5日"], size=22.5, gap=8)
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Vul in", 25)
f.ex("B1", "完成句子", "大巨蛋", "Taipei Dome: dajudan (grote koepel).",
"YOASOBI在台北___開唱。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "實名制", "Kaartverkoop op naam.",
"票面印姓名和證件號碼，叫___。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "ibon", "Kaartjes ophalen bij ibon.",
"演唱會票去7-ELEVEN的___機台取。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "應試號碼", "Controleer je examennummer.",
"查試場先核對___和考試地點。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "學測", "GSAT-aftelling voor examenkandidaten.",
"高三生倒數1月22日的___。", instr="Vul in", size=22.5, gap=8)
f.ex("B1", "完成句子", "試場", "Controleer lokaalindeling op 5 jan.",
"1月5日開放查應考資訊與___分配。", instr="Vul in", size=22.5, gap=8)
f.head("算一算　Reken uit", 25)
f.ex("B1", "單選", "B", "Deuren 15 uur tot show 18 uur: 3 uur.",
"下午3點開場到晚上6點開唱，中間幾小時？", opts=["A. 2小時", "B. 3小時", "C. 6小時"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "4 tot 22 jan. is 18 dagen.",
"1月4日到1月22日，一共幾天？", opts=["A. 15天", "B. 22天", "C. 18天"], size=22.5, gap=8)
f.match_set("B1", "配對",
["YOASOBI", "查試場", "學測", "冬日小鎮"],
["1月9日、10日大巨蛋，實名票", "1月5日早上9點開放查詢", "1月22日到24日連考三天", "中環、尖沙咀1月5日收官"],
["a", "b", "c", "d"],
["YOASOBI: Taipei Dome 9–10 jan.",
"Opzoeken: 5 jan., 9 uur.",
"GSAT: 22–24 jan., drie dagen.",
"WinterFest eindigt op 5 jan."],
instr="Combineer")
f.end_report()

rx = COLX[3]
image(p, "concert.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "等演唱會開始（資料照片，非大巨蛋實拍）。週末兩夜，燈亮起來。",
"Foto: Laura Wielo — CC0 (Unsplash via Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "學測小檔　GSAT-dossier", 25, "sans", True, OLIVE); yy += 56
for t in [
"考試：1月22日到24日連考三天",
"科目：六科自由選考",
"查應考資訊：1月5日早上9點起",
"看試場：1月21日下午2點到4點",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　En jij?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "週末你去大巨蛋、維園，還是留在家複習？學測倒數，你怎樣排？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Koepel, tennis of herhalen? Hoe plan jij?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 640, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "週末小檔　Weekenddossier", 25, "sans", True, OLIVE); yy += 56
for t in [
"YOASOBI：1月9日、10日18:00，大巨蛋",
"門票：已售罄，實名制不能轉讓",
"取票：ibon機台，每筆訂單30元",
"歌單實況：[TO-FILL 2027-01-10]",
"叱咤得獎名單：[TO-FILL 2027-01-01]",
"五月天電影票房：[TO-FILL 2027-01-03]",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
yy = p.para(rx + 22, yy + 21, "Setlist volgt op 10 jan.; vorige week op 1 en 3 jan.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ============================================================ P6 · deep read
CURPAGE[0] = 6
p = BSPage4()
p.band("深讀　Diep lezen", "Lucerna", "第6版　春節疏運　分兩天開賣　讀長條圖　Lentefestivalvervoer, in cijfers")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 860, tag="P6-main")
f.title("假期七天，疏運十天，東部十一天", 32)
f.byline("本報訊　資料來源：台鐵、高鐵訂票期程，2026年12月")
f.para("先把三個數字分清楚：春節連假2月4日到10日共七天；高鐵疏運期間2月2日到11日共十天，比連假前多兩天、後多一天，共多三天；台鐵東部幹線可訂2月1日到11日共十一天，西部幹線可訂2月2日到11日共十天。假期、疏運、可訂日期，是三件不同的事。")
f.para("為什麼分兩天開賣？東部幹線和跨線列車1月4日先開放，西部幹線1月5日才開放，把搶票人潮分到兩個午夜。加開班次和東線實名制列車截稿時尚未公布，公布後補上 [TO-FILL 2027-01-03]，未定案者不與已公布日期混寫。")
f.gloss("Drie getallen: 7 dagen vakantie (4–10 feb.), 10 dagen HSR-vervoer (2–11 feb.), 11 boekbare dagen oost (1–11 feb.). Verkoop over twee middernachten.")
f.title("讀懂訂票頁：三個日期先看", 32)
f.para("看訂票頁先看三個日期：開賣日、乘車日、付款期限。1月4日零時開賣，訂的是2月1日到11日的車；台鐵次日24時前付款，高鐵1月5日訂票1月7日前付款。訂到不付，票會被取消，這是常見誤會。")
f.para("去程回程一次訂好，再把訂位代號和付款期限記進行事曆。日期看懂了，票才真的進口袋。")
f.title("疏運，不只是連假那七天", 32)
f.para("用詞也是語言點：「疏運」是假期前後加開班次、疏導人潮的安排，期間比連假長。看新聞分清連假和疏運，才不會以為2月2日就開始放假。")
f.gloss("Controleer drie datums: verkoopdag, reisdag, betaaltermijn. Onbetaald wordt geannuleerd.")
f.gloss("Shuyun is de vakantievervoerregeling, langer dan de vakantie. 2 feb. is geen vrije dag.")
f.end_report()

# ---- chart: minimum wage bar chart (official figures) ----
chy = 900
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "假期與疏運天數　Vakantie- en vervoerdagen — officiële cijfers, lees de balken", 27, "sans", True, OLIVE)
BARS = [("春節連假", 7), ("高鐵疏運", 10), ("東部可訂", 11), ("學校寒假", 21)]
bx0, bw_max = MX + 190, 980
byy = chy + 70
for name, val in BARS:
    p.text(bx0 - 16, byy + 26, name, 22, "serif", True, INK, anchor="end")
    wbar = bw_max * val / 21.0
    p.rect(bx0, byy, wbar, 36, fill=OLIVE)
    p.text(bx0 + wbar + 14, byy + 27, f"{val}天", 22, "serif", False, INK)
    byy += 58
chart_end = byy + 6
p.text(MX, chart_end + 24, "春節連假7天、高鐵疏運10天、台鐵東部可訂11天、學校寒假21天。數字引官方期程。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "Vakantie 7 dagen, vervoer 10, oostelijk boeken 11, schoolvakantie 21.", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 96, 2560, tag="P6-ex")
e.head("看圖答題　Lees de grafiek", 25)
e.ex("B2", "單選", "A", "Balk van schoolvakantie is het langst.",
"長條圖裡最長的是哪一條？", opts=["A. 學校寒假21天", "B. 高鐵疏運10天", "C. 春節連假7天"], size=22.5, gap=8)
e.ex("B2", "單選", "B", "10 min 7 is 3.",
"高鐵疏運比春節連假多幾天？", opts=["A. 1天", "B. 3天", "C. 7天"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "21 min 11 is 10.",
"學校寒假比東部可訂多幾天？", opts=["A. 8天", "B. 9天", "C. 10天"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Oostlijn boekt vanaf 1 feb.",
"東部幹線可訂日期從哪天起？", opts=["A. 2月1日", "B. 2月4日", "C. 1月4日"], size=22.5, gap=8)
e.head("深讀測驗　Quiz diep lezen", 25)
e.ex("B2", "單選", "B", "HSR-vervoer 2–11 feb.",
"高鐵疏運期間是哪幾天？", opts=["A. 2月4日到10日", "B. 2月2日到11日", "C. 1月4日到10日"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Verkoop verdeeld over twee middernachten.",
"為什麼分兩天開賣？", opts=["A. 車不夠", "B. 假期太長", "C. 分散搶票人潮"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Vakantie 4–10 feb., zeven dagen.",
"春節連假是哪幾天？", opts=["A. 2月4日到10日", "B. 2月2日到11日", "C. 1月21日到2月10日"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "Onbetaalde boekingen worden geannuleerd.",
"訂到票不付款會怎樣？", opts=["A. 自動保留", "B. 變貴", "C. 被取消"], size=22.5, gap=8)
e.ex("B2", "單選", "C", "2 feb. is vervoer, geen vrije dag.",
"2月2日是什麼日子？", opts=["A. 除夕", "B. 連假第一天", "C. 疏運期間開始"], size=22.5, gap=8)
e.ex("B2", "單選", "A", "Extra treinen nog niet aangekondigd.",
"截稿時哪一項尚未公布？", opts=["A. 加開班次", "B. 開賣日期", "C. 連假天數"], size=22.5, gap=8)
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("填一填　Vul in", 25)
e.ex("B2", "完成句子", "七", "Zevendaagse vakantie.",
"春節連假共___天。", instr="Vul in", size=22.5, gap=8)
e.ex("B2", "完成句子", "十", "Tiendaagse vervoerperiode.",
"高鐵疏運期間共___天。", instr="Vul in", size=22.5, gap=8)
e.ex("B2", "完成句子", "十一", "Elf boekbare dagen in het oosten.",
"東部幹線可訂___天。", instr="Vul in", size=22.5, gap=8)
e.ex("B2", "完成句子", "21", "Schoolvakantie: 21 dagen.",
"學校寒假共___天。", instr="Vul in", size=22.5, gap=8)
e.ex("B2", "完成句子", "疏運", "Vakantievervoer: shuyun.",
"假期前後加開班次疏導人潮，叫___。", instr="Vul in", size=22.5, gap=8)
e.ex("B2", "完成句子", "訂位代號", "Noteer je boekingscode.",
"訂好票，把___記進行事曆。", instr="Vul in", size=22.5, gap=8)
e.ex("B2", "完成句子", "7", "HSR: betaal uiterlijk 7 jan.",
"高鐵1月5日訂票，1月___日前付款。", instr="Vul in", size=22.5, gap=8)
e.ex("B2", "完成句子", "兩個", "Twee middernachten verkoop.",
"搶票人潮分到___午夜。", instr="Vul in", size=22.5, gap=8)
e.end_report()

rx = COLX[3]
by = 208
p.rect(rx, by, CW, 760, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "數字一覽　In cijfers", 25, "sans", True, OLIVE); yy += 56
for t in [
"春節連假：2月4日到10日共七天",
"除夕2月5日，初一2月6日",
"高鐵疏運：2月2日到11日共十天",
"東部可訂：2月1日到11日共十一天",
"西部可訂：2月2日到11日共十天",
"東部開賣：1月4日零時",
"西部、高鐵：1月5日零時",
"學校寒假：1月21日到2月10日",
"學測：1月22日到24日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 760 + 18
p.rect(rx, by2, CW, 504, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "訂票三問　Drie vragen", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "第一，開賣日是哪天零時？第二，乘車日在哪個範圍？第三，付款期限到哪天？三個日期核對完，再把訂位代號收好。", 22, "serif", False, INK, CW - 44, 1.36) + 6
p.para(rx + 22, yy + 21, "Verkoopdag? Reisdag? Wanneer betalen?", 19.5, "sans", False, GREY, CW - 44, 1.35)
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
