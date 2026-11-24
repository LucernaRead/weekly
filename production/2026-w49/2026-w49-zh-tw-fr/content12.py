# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6, issue week Mon 2026-11-30 to Sun 2026-12-06.
# All target text written natively for the Taiwan / Hong Kong ecosystem.
# W48 promises honoured: full Golden Horse 63 winners' list (P1 lead + P3),
# winners' films in cinemas (P3), Christmas markets and concerts (P2/P5),
# readers' letters disclosure (rolls to VOL.7).
# TO-FILL slots (never invented): Dec 5 concert-night live reports (P5),
# TPBL Dec 2/4/5-6 results (P4), early-December weather forecast (P2).
# No international politics; no Chinese domestic politics.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-fr/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P1 · front
CURPAGE[0] = 1
p = BSPage4()
# top strip (SOP 1.1): VOL left, region centre, dates right, full-width spaces
p.text(MX, 92, "VOL.6　繁體中文版", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "台灣　香港　TAÏWAN ET HONG KONG", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "2026年11月30日至12月6日", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, "serif", True, INK, anchor="middle", family="UnifrakturMaguntia")
p.text(975, 330, "繁體中文週報　VOL.6　金馬獎　演唱會　聖誕", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "繁體中文正文　法語講解 — Texte en chinois traditionnel avec explications en français, pour les lecteurs francophones", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.text(MX, 490, "頭條　À LA UNE", 17, "sans", True, OLIVE)
hl = "金馬63完整名單出爐"
p.text(975, 570, hl, 60, "serif", True, INK, anchor="middle", spacing=-0.7)
if text_w(hl, "serif", True, 60) > RIGHT - MX:
    print("P1 HEADLINE TOO WIDE", text_w(hl, "serif", True, 60))
p.text(975, 618, "11月22日台北流行音樂中心　《善男信女》最佳劇情片　《雙囍》《功夫》各3獎", 27, "serif", False, GREY, anchor="middle")

f = Flow(p, [(COLX[0], 3 * CW + 2 * GUT)], 660, 1935, tag="P1-lead")
f.title("金馬獎得獎名單出爐！", 32)
f.byline("Rédaction　Source : liste des lauréats du Comité exécutif des Golden Horse, 22 nov.")
f.para("第63屆金馬獎頒獎典禮在11月22日（週日）晚上舉行，地點在台北流行音樂中心，主題是「再見江湖」，主持人是香港演員柯煒林。《善男信女》奪得最佳劇情片，最佳導演是許承傑，最佳男主角是劉冠廷，最佳女主角是袁澧林，兩人都是第一次奪得最佳男女主角。")
f.para("《雙囍》和《功夫》各得3個獎，是本屆得獎最多的兩部片；《善男信女》《黑潮》《滄海琴聲》《狂忘警探》各得2個獎。香港電影一共得了6個獎，是相隔18年之後，再有香港電影奪得最佳劇情片。典禮全台有超過500萬人次收看，金馬官方社群在15小時內有超過730萬次觀看與觸及。")
f.para("得獎片陸續進戲院：《善男信女》11月20日已經在台灣上映，現正熱映中；《雙囍》可以在Netflix收看，《女孩》可以在LINE TV收看。得獎片見第3版。")
f.gloss("La 63e cérémonie des Golden Horse Awards a eu lieu dimanche 22 nov. au Taipei Music Center, sur le thème 「再見江湖」 (Farewell, Jianghu), présentée par Will Or. 《善男信女》 (We Are Born Good) a remporté le meilleur film ; Hsu Cheng-chieh a remporté la meilleure réalisation, Liu Kuan-ting le meilleur acteur et Angela Yuen la meilleure actrice — tous deux meilleurs acteur et actrice pour la première fois. 《雙囍》 et 《功夫》 ont mené avec 3 prix chacun ; les films de Hong Kong en ont remporté 6 au total. Plus de 5 millions de personnes ont regardé dans tout Taïwan.")
f.title("阿信第一次開個人演唱會", 32)
f.para("五月天主唱阿信12月6日（週日）晚上7點，在台北小巨蛋開個人演唱會，名字叫《ASHIN LIVE 阿信．創作現場｜不見不散》。阿信出道至今已經創作超過246首歌，包括寫給自己的歌，也包括寫給別人的歌。門票11月25日中午12點06分開賣，票價800元到4,500元。")
f.para("12月5日（週六）晚上，台北和香港同一晚有四場大秀：劉若英在小巨蛋、JANNABI在北流、Stray Kids在啟德、RubberBand在西九。12月5日是本週最密的一天，詳見第5版。")
f.gloss("Le chanteur de Mayday, Ashin, donne son premier concert en solo dimanche 6 déc. à 19 h 00 au Taipei Arena. Il a écrit plus de 246 chansons dans sa carrière — pour Mayday et pour d'autres chanteurs. Les billets ont été mis en vente le 25 nov. à 12 h 06, NT$800–4 500. Samedi 5 déc., quatre grands spectacles jouent la même nuit à Taipei et à Hong Kong — voir page 5.")
f.end_report()

rx = COLX[3]
by = 660
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "金馬得獎小表　Liste des lauréats", 25, "sans", True, OLIVE); yy += 56
for t in [
"最佳劇情片：《善男信女》",
"最佳導演：許承傑／《雙囍》",
"最佳男主角：劉冠廷／《雙囍》",
"最佳女主角：袁澧林／《第四幕》",
"最佳新導演：舒淇／《女孩》",
"最佳動畫片：《滄海琴聲》",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by2 = by + 488
p.rect(rx, by2, CW, 580, fill=BOX)
yy = by2 + 18
p.text(rx + 22, yy + 26, "本週大事　Cette semaine", 25, "sans", True, OLIVE); yy += 58
for t in [
"週一 11/30 新北耶誕城繼續亮燈",
"週三 12/2 TPBL國王主場",
"週四 12/3 台北耶誕愛無限開幕",
"週五 12/4 德國市集、Clockenflap開幕",
"週六 12/5 閱讀節、開唱夜、迪士尼音樂會",
"週日 12/6 阿信小巨蛋、足球輔大主場",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.3) + 9
by3 = by2 + 598
p.rect(rx, by3, CW, 250, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "本週一詞　Mot de la semaine", 25, "sans", True, OLIVE); yy += 56
p.para(rx + 22, yy + 21, "「首封」 — remporter un grand prix pour la première fois. 劉冠廷首封影帝，袁澧林首封影后。", 20, "sans", False, GREY, CW - 44, 1.35)

q = Flow(p, [(COLX[i], CW) for i in range(4)], 2035, 2560, tag="P1-quiz")
q.head("快速測驗　Quiz éclair", 25)
q.ex("A2", "單選", "B", "Le meilleur film est 《善男信女》.",
"金馬獎最佳劇情片是哪一部？", opts=["A. 《雙囍》", "B. 《善男信女》", "C. 《女孩》"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Le meilleur acteur est Liu Kuan-ting.",
"最佳男主角是誰？", opts=["A. 劉冠廷", "B. 許承傑", "C. 舒淇"], size=22.5, gap=8)
q.ex("A2", "單選", "B", "《雙囍》 et 《功夫》 ont remporté 3 prix chacun.",
"《雙囍》和《功夫》各得了幾個獎？", opts=["A. 2個", "B. 3個", "C. 4個"], size=22.5, gap=8)
q.ex("A2", "單選", "A", "Le concert en solo d'Ashin a lieu dimanche 6 déc.",
"阿信個人演唱會在哪天？", opts=["A. 12月6日", "B. 12月5日", "C. 11月25日"], size=22.5, gap=8)
q.head("標題填空　Mots des titres", 25)
q.ex("A2", "完成句子", "善男信女", "Le meilleur film est 《善男信女》.",
"最佳劇情片是《___》。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "劉冠廷", "Le meilleur acteur est Liu Kuan-ting.",
"最佳男主角是___。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "袁澧林", "La meilleure actrice est Angela Yuen.",
"最佳女主角是___。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "舒淇", "La meilleure nouvelle réalisatrice est Shu Qi.",
"最佳新導演是___。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "演唱會", "Ashin donne son premier concert en solo.",
"阿信第一次開個人___。", instr="Compléter", size=22.5, gap=8)
q.ex("A2", "完成句子", "首封", "Les gagnants pour la première fois sont 首封.",
"劉冠廷第一次拿影帝，叫___影帝。", instr="Compléter", size=22.5, gap=8)
q.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ============================================================ P2 · life
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　Vie quotidienne", "Lucerna", "第2版　冬天來了　德國市集　台北耶誕　L'hiver est là, le marché allemand et le Noël de Taipei")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P2-main")
f.title("冬天真的來了", 32)
f.para("11月22日（週日）清晨，平地最低溫6.6°C，出現在新竹縣關西鎮；高山上更冷，台中武陵只有0.1°C，南投奇萊稜線0.2°C。11月23日到29日那一週，又有兩波東北季風，先濕冷，後轉乾冷，低溫大約16到21°C。")
f.para("天氣越來越冷，保暖要先做好：頭、脖子和腳最重要。晚上可以用溫熱水泡腳10到15分鐘，讓身體暖起來，也比較好睡覺。早晚溫差大，外套要隨身帶，出門也要記得帶傘。12月初的天氣，氣象署的最新預報還沒出來，請見右邊的待補框。")
f.gloss("L'hiver est arrivé : le matin du dimanche 22 nov., la minimale en plaine était de 6,6 °C à Guanxi, à Hsinchu ; en haute montagne, elle est tombée à 0,1 °C à Wuling. Dans la semaine du 23 au 29 nov., deux autres poussées de mousson du nord-est ont suivi, avec des minimales autour de 16–21 °C. Garde la tête, le cou et les pieds au chaud ; un bain de pieds à l'eau chaude de 10 à 15 minutes aide à dormir.")
f.title("德國聖誕市集新北場，12月4日開幕", 32)
f.para("德國聖誕市集連續第七年在台舉辦，新北場12月4日（週五）到6日（週日）在市民廣場，4日、5日上午11點到晚上10點，6日上午11點到晚上9點。有德國香腸、豬腳、聖誕史多倫、德國啤酒和熱紅酒，還有德國商品和舞台活動。台北場12月11日到13日在圓山花博公園，桃園場12月18日到20日。")
f.para("台北耶誕季三線齊開：臺北耶誕愛無限12月3日（週四）到明年1月1日，在新生南路和大安森林公園一帶；繽紛耶誕玩台北12月4日（週五）到明年1月3日，在信義區，15家百貨一起亮燈；公館聖誕季12月5日（週六）到12月31日，在台北自來水園區。")
f.gloss("Le marché de Noël allemand revient à Taïwan pour la septième année : l'étape de New Taipei a lieu du 4 au 6 déc. au Civic Plaza, avec des saucisses allemandes, du jarret de porc, du stollen, de la bière et du vin chaud. La saison de Noël de Taipei s'ouvre sur trois fronts : Taipei Christmas Unlimited du 3 déc. au 1er janv., les lumières de Noël de Xinyi du 4 déc. au 3 janv. et la saison de Noël de Gongguan à partir du 5 déc.")
f.title("新北耶誕城本週續亮，演唱會下週登場", 32)
f.para("新北歡樂耶誕城展到12月27日，一共45天，今年第一次和卡娜赫拉的小動物聯名，市民廣場有巨型熱氣球主燈，還串聯新北7處燈區。每天下午5點30分到晚上11點亮燈，主燈秀每半小時一次，每次5分鐘。")
f.para("「萌幻巨星耶誕演唱會」12月12日（週六）、13日（週日）晚上6點到10點在市民廣場，卡司還沒公布。本週先去逛市集、看主燈秀，演唱會留到下週。")
f.gloss("New Taipei Christmasland continue jusqu'au 27 déc. — 45 jours — avec les Little Animals de Kanahei en vedettes, une grande lumière principale en montgolfière et sept zones de lumières partenaires. Les lumières sont allumées tous les jours de 17 h 30 à 23 h 00, le spectacle principal toutes les demi-heures pendant 5 minutes. Le concert vedette arrive les 12 et 13 déc. ; la distribution n'est pas encore annoncée.")
f.box("練習例子　Exemple d'exercice", [
("新北耶誕城11月13日開城，展到12月27日。11月13日到30日是18天，12月有27天，18加27等於45，一共45天。", "serif", False, INK, 22, 1.4),
("Exercice de calcul : du 13 au 30 nov., cela fait 18 jours, plus 27 en décembre = 45 jours au total.", "sans", False, GREY, 19.5, 1.35),
])
f.head("讀懂了嗎？　Tu as compris ?", 25)
f.ex("A2", "單選", "A", "La minimale en plaine était à Guanxi, à Hsinchu.",
"11月22日清晨，平地最低溫出現在哪裡？", opts=["A. 新竹關西", "B. 台中武陵", "C. 南投奇萊"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "La minimale en plaine était de 6,6 °C.",
"平地最低溫是幾度？", opts=["A. 6.6°C", "B. 0.1°C", "C. 16°C"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "Le marché de New Taipei a lieu du 4 au 6 déc.",
"德國聖誕市集新北場在哪幾天？", opts=["A. 12月11到13日", "B. 12月4到6日", "C. 12月18到20日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Taipei Christmas Unlimited ouvre le 3 déc.",
"台北耶誕愛無限從哪天開始？", opts=["A. 12月3日", "B. 12月4日", "C. 12月5日"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Le spectacle de lumières principal dure 5 minutes à chaque fois.",
"新北耶誕城主燈秀每次幾分鐘？", opts=["A. 5分鐘", "B. 30分鐘", "C. 1小時"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "Les lumières sont allumées tous les jours de 17 h 30 à 23 h 00.",
"耶誕城亮燈時間是？", opts=["A. 17:30到23:00", "B. 11:00到22:00", "C. 10:00到17:00"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column instead of orphaning the
# header at the column bottom (D6 class, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　Compléter", 25)
f.ex("A2", "完成句子", "關西", "La minimale en plaine était à Guanxi.",
"11月22日，平地最低溫出現在新竹___。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "保暖", "Habille-toi chaudement quand l'hiver s'installe.",
"天氣越來越冷，要注意___。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "熱紅酒", "Du vin chaud au marché allemand.",
"德國市集有熱___可以喝。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "耶誕", "Taipei Christmas Unlimited ouvre le 3 déc.",
"台北___愛無限12月3日開幕。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "主燈秀", "Le spectacle de lumières principal se répète toutes les demi-heures.",
"耶誕城的___每半小時一次。", instr="Compléter", size=22.5, gap=8)
f.ex("A2", "完成句子", "演唱會", "Le concert vedette a lieu les 12 et 13 déc.",
"新北耶誕城巨星___12月12日、13日登場。", instr="Compléter", size=22.5, gap=8)
f.head("算一算　Calcule", 25)
f.ex("A2", "單選", "B", "Du 13 au 30 nov., cela fait 18 jours, plus 27 en décembre = 45.",
"耶誕城11月13日到12月27日，一共幾天？", opts=["A. 44天", "B. 45天", "C. 46天"], size=22.5, gap=8)
f.ex("A2", "單選", "B", "De 17 h 30 à 23 h 00, toutes les demi-heures, soit 12 spectacles.",
"主燈秀17:30到23:00，每半小時一次，一共幾場？", opts=["A. 10場", "B. 12場", "C. 11場"], size=22.5, gap=8)
f.match_set("A2", "配對",
["關西", "主燈秀", "德國市集", "耶誕城"],
["11月22日清晨平地最冷的地方", "每半小時一次的燈光表演", "12月4到6日在市民廣場", "11月13日到12月27日亮燈"],
["a", "b", "c", "d"],
["關西 — Guanxi, où la minimale en plaine a été enregistrée.",
"主燈秀 — le spectacle de lumières principal.",
"德國市集 — le marché de Noël allemand.",
"耶誕城 — New Taipei Christmasland."],
instr="Associer")
f.end_report()

rx = COLX[3]
image(p, "rain.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "冷空氣一波波，雨天出門記得帶傘（資料照片）。天冷了，保暖先做好。",
"Photo: CorraleH — CC0 (Wikimedia Commons)")
by = 208 + 300 + 96
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "事實框　Faits de la semaine", 24, "sans", True, OLIVE); yy += 56
for t in [
"最低溫：11月22日清晨，關西6.6°C",
"保暖：頭、脖子、腳最重要；泡腳10到15分鐘",
"德國市集：12月4日到6日，市民廣場",
"耶誕城：11月13日到12月27日，一共45天",
"主燈秀：每天17:30到23:00，每半小時一次",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 250, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "你呢？　Et toi ?", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "天氣變冷了，你怎麼保暖？德國市集你最想吃什麼？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "Comment restes-tu au chaud quand il fait plus froid ? Qu'aimerais-tu le plus manger au marché allemand ?", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 558 + 250 + 18
p.rect(rx, by3, CW, 300, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "12月初天氣（待補）　Météo", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "氣象署一週預報目前只到11月29日。12月初的天氣，請等最新預報，截稿後補。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "TO-FILL : les prévisions hebdomadaires de l'Administration centrale de météorologie ne couvrent que jusqu'au 29 nov. Compléter les prévisions de début décembre dès leur publication.", 20, "sans", False, GREY, CW - 44, 1.3)
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
