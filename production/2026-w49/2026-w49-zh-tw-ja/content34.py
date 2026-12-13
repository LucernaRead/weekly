# -*- coding: utf-8 -*-
# W49 zh-tw core, VOL.6: P3 culture, P4 sport.
# P3: Golden Horse winning films in cinemas + Taiwan Reading Festival (15th)
#     + Hong Kong Disneyland Christmas concerts + WinterFest.
# P4: TPBL four games this week (results filled 2026-12-13) + football + basketball words.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/2026-w49-zh-tw-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P3 · culture
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　文化", "Lucerna", "第3版　得獎片　閱讀節　迪士尼　受賞作、読書フェスティバル、ディズニー")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 2560, tag="P3-main")
f.title("金馬得獎片進戲院", 32)
f.para("典禮結束之後，得獎片陸續進戲院。《善男信女》現正熱映中，台灣11月20日已經上映，香港10月29日就上映了。《雙囍》可以在Netflix收看，《女孩》2026年5月已經在LINE TV上架。得獎片進戲院，不要錯過。")
f.para("《滄海琴聲》得了最佳動畫片和最佳改編劇本兩個獎，已經在新加坡、西班牙放映，台灣正式上映的檔期還在安排中。想看的人，可以先留意戲院的最新公告。")
f.gloss("授賞式のあと、受賞作が映画館にやってくる。《善男信女》は台湾で上映中（11月20日から。香港では10月29日から）、《雙囍》はNetflixで、《女孩》は2026年5月からLINE TVで配信中。最優秀アニメーション賞と最優秀脚色賞の《滄海琴聲》はシンガポールとスペインで上映済み。台湾での公開日は未定。")
f.title("臺灣閱讀節，第15年", 32)
f.para("臺灣閱讀節邁入第15年，12月5日（週六）、6日（週日）在中正紀念堂，每天上午10點到下午5點。今年的主題是「閱見新視界」，有書香大市集、歡樂故事村、世界交享閱、好書交換、創客活動，親子、青年都可以去。")
f.para("台北市立圖書館的「城市書森」行動書車也在同一場地，是年度壓軸場，上午10點到下午6點，有覆面漂書、閱讀遊戲和書森占卜。喜歡書的人，這個週末不要錯過。")
f.gloss("台湾読書フェスティバルは今年で15周年。12月5・6日、中正紀念堂、毎日10:00〜17:00。テーマは「閱見新視界」（See New Horizons in Reading）。ブックマーケット、物語の村、本の交換、ものづくり活動がある。台北市立図書館の移動図書館も年末のフィナーレとして参加する。")
f.title("迪士尼聖誕音樂會，12月5日登場", 32)
f.para("香港迪士尼聖誕音樂 Live!只演四場，12月5日（週六）、6日（週日）晚上7點15分在城堡前舞台，是最後兩場。鋼琴家涂毓麟和超過100位香港兒童合唱團的成員一起演出，米奇、聖誕高飛、紅熊貓美美和伊莎貝拉第一次登台。座位區要另外買通行證，299港元起，要先預訂。")
f.gloss("香港ディズニーランドのクリスマスライブコンサートは4回だけ。最後の2回は12月5・6日19:15、城の前。ピアニストのOscar Taoが香港児童合唱団100人以上と共演。ミッキー、サンタグーフィー、レッサーパンダのメイ、イザベラが初めてステージに登場する。座席にはHK$299からの別パスが必要。事前に予約を。")
# Keep the WinterFest title with its paragraph + gloss: if less than 420px
# remains in this column, move the whole block to the next column.
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.title("香港冬日巡禮，三區小鎮", 32)
f.para("香港繽紛冬日巡禮從11月18日放到明年1月5日，是歷來最大的一次。中環皇后像廣場有22米高的戶外聖誕樹，是歷年最高的，還有12米蒸汽火車和聖誕市集，逢星期四到星期日開市。中環的光影表演每天晚上7點到11點，每30分鐘一場。尖沙咀和銅鑼灣兩區同步，全城有超過十萬份冬日優惠。")
f.gloss("香港ウィンターフェストは11月18日〜1月5日。過去最大規模で、クリスマスタウンは3か所。セントラルのスタチュー広場には史上最大の22メートルの屋外クリスマスツリーと12メートルの蒸気機関車、マーケット（木〜日）。ライトショーは19:00〜23:00、30分ごと。尖沙咀と銅鑼湾も参加。市内では10万件以上の冬の特典がある。")
f.head("讀懂了嗎？　分かったかな？", 25)
f.ex("A2", "單選", "A", "《善男信女》が最優秀作品賞と最優秀オリジナル脚本賞を受賞した。",
     "《善男信女》得了哪兩個獎？", opts=["A. 最佳劇情片、最佳原著劇本", "B. 最佳導演、最佳剪輯", "C. 最佳動畫片、最佳改編劇本"], size=22.5, gap=8)
f.ex("A2", "單選", "A", "《善男信女》は11月20日に台湾で公開された。",
     "《善男信女》台灣哪天上映？", opts=["A. 11月20日", "B. 10月29日", "C. 12月5日"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "《雙囍》はNetflixで配信中。",
     "《雙囍》現在哪裡可以看？", opts=["A. Netflix", "B. LINE TV", "C. 戲院"], size=22.5, gap=8)
f.ex("B1", "單選", "B", "読書フェスティバルは中正紀念堂で開かれる。",
     "臺灣閱讀節在哪裡？", opts=["A. 市民廣場", "B. 中正紀念堂", "C. 中環PMQ"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "ディズニーのコンサートは19:15に始まる。",
     "迪士尼聖誕音樂會12月5日幾點開始？", opts=["A. 19:15", "B. 18:30", "C. 19:00"], size=22.5, gap=8)
f.ex("B1", "單選", "A", "セントラルの木は22メートルある。",
     "香港冬日巡禮中環聖誕樹有多高？", opts=["A. 22米", "B. 12米", "C. 30米"], size=22.5, gap=8)
# Keep the 填一填 header with its exercises: if <420px remain in this
# column, start the section in the next column (D6, W48 third-round proof).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("填一填　穴埋め", 25)
f.ex("A2", "完成句子", "滄海琴聲", "最優秀アニメーションは《滄海琴聲》。",
     "最佳動畫片是《___》。", instr="穴埋め", size=22.5, gap=8)
f.ex("A2", "完成句子", "Netflix", "《雙囍》はNetflixで配信中。",
     "《雙囍》現在可以在___收看。", instr="穴埋め", size=22.5, gap=8)
f.ex("B1", "完成句子", "LINE TV", "《女孩》は2026年5月からLINE TVで配信中。",
     "《女孩》2026年5月在___上架。", instr="穴埋め", size=22.5, gap=8)
f.ex("B1", "完成句子", "15", "読書フェスティバルは15周年。",
     "臺灣閱讀節邁入第___年。", instr="穴埋め", size=22.5, gap=8)
f.ex("B1", "完成句子", "涂毓麟", "ピアニストのOscar Taoが児童合唱団と共演する。",
     "鋼琴家___和兒童合唱團一起演出。", instr="穴埋め", size=22.5, gap=8)
f.ex("B1", "完成句子", "蒸汽火車", "セントラルには12メートルの蒸気機関車がある。",
     "中環聖誕小鎮有一列12米___。", instr="穴埋め", size=22.5, gap=8)
# Keep the 算一算 header with its exercises (W48 Build 5).
if f.bottom - f.y < 420 and f.ci < len(f.cols) - 1:
    f.ci += 1
    f.y = f.top
f.head("算一算　計算してみよう", 25)
f.ex("B1", "單選", "A", "競技部門賞24＋特別賞2＝26。",
     "金馬獎24項競賽獎加2項特別獎，一共幾項？", opts=["A. 26項", "B. 24項", "C. 22項"], size=22.5, gap=8)
f.ex("B1", "單選", "C", "3＋3＝6賞。",
     "《雙囍》和《功夫》各得3獎，兩部一共幾獎？", opts=["A. 3獎", "B. 5獎", "C. 6獎"], size=22.5, gap=8)
f.match_set("B1", "配對",
            ["善男信女", "雙囍", "女孩", "滄海琴聲"],
            ["最佳劇情片，11月20日台灣上映", "最佳導演，Netflix可以看", "最佳新導演，LINE TV可以看", "最佳動畫片，台灣檔期待定"],
            ["a", "b", "c", "d"],
            ["善男信女 — 最優秀作品賞、台湾公開は11月20日。",
             "雙囍 — 最優秀監督賞、Netflixで配信中。",
             "女孩 — 最優秀新人監督賞、LINE TVで配信中。",
             "滄海琴聲 — 最優秀アニメーション賞、台湾公開日は未定。"],
            instr="組み合わせ")
f.end_report()

rx = COLX[3]
image(p, "stage.jpg", rx, 208, CW, 300)
by = caption(p, rx, 208 + 300 + 6, CW, "一百多年前的劇場舞台（資料照片）。從舞台到銀幕，故事一直在演。",
        "Photo: Webster & Stevens — Public domain (Wikimedia Commons)") + 18
p.rect(rx, by, CW, 470, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "金馬得獎片小表　受賞作一覧", 25, "sans", True, OLIVE); yy += 56
for t in [
    "《善男信女》：台灣11月20日上映，熱映中",
    "《雙囍》：Netflix可以看",
    "《女孩》：LINE TV可以看",
    "《滄海琴聲》：台灣檔期待定",
    "最佳動畫片：《滄海琴聲》，不是《滄海情深》",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 488, CW, 250, fill=BOX)
yy = by + 488 + 18
p.text(rx + 22, yy + 26, "你呢？　あなたは？", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "你最想看哪一部得獎片？你去過臺灣閱讀節嗎？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "どの受賞作を一番見たい？台湾読書フェスティバルに行ったことはある？", 20, "sans", False, GREY, CW - 44, 1.3)
by3 = by + 488 + 250 + 18
p.rect(rx, by3, CW, 450, fill=BOX)
yy = by3 + 18
p.text(rx + 22, yy + 26, "閱讀節小檔　読書フェス紹介", 25, "sans", True, OLIVE); yy += 56
for t in [
    "日期：12月5日、6日，每天10:00到17:00",
    "地點：中正紀念堂，第15年",
    "主題：閱見新視界",
    "活動：書香大市集、好書交換、創客活動",
    "書車：城市書森，10:00到18:00",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
by4 = by3 + 468
p.rect(rx, by4, CW, 430, fill=BOX)
yy = by4 + 18
p.text(rx + 22, yy + 26, "迪士尼小檔　ディズニー紹介", 25, "sans", True, OLIVE); yy += 56
for t in [
    "音樂會：12月5日、6日，晚上7點15分",
    "地點：城堡前舞台，只演四場",
    "演出：涂毓麟、兒童合唱團、米奇",
    "座位區：通行證299港元起，要先預訂",
    "聖誕：11月17日到明年1月3日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ============================================================ P4 · sport
CURPAGE[0] = 4
p = BSPage4()
p.band("體育　スポーツ", "Lucerna", "第4版　TPBL四場　足球主場　TPBL 4試合とサッカーのホームゲーム")
f = Flow(p, [(COLX[i], CW) for i in range(3)], 208, 1020, tag="P4-main")
f.title("TPBL本週四場，國王主場雙戰", 32)
f.byline("編集部　出典：TPBL日程表、2026–27シーズン。")
f.para("2026–27年TPBL例行賽正在打，7隊參賽，每隊打36場。本週有四場比賽：12月2日（週三）晚上7點，新北國王對台北台新戰神，在新莊體育館；12月4日（週五）晚上7點，新北國王對新北中信特攻，也在新莊體育館。")
f.para("12月5日（週六）下午5點，新竹御嵿攻城獅對台北台新戰神，在新竹縣體育館；12月6日（週日）下午5點，攻城獅對新北中信特攻，也在新竹縣體育館。四場比賽的賽果，請見右邊的賽果框。")
f.gloss("TPBL 2026–27レギュラーシーズンは進行中。7チーム、各36試合。今週は4試合。新北キングスは台北台新マーズを12月2日（水）19:00に、新北CTBC DEAを12月4日（金）に迎える。どちらも新荘体育館。新竹ライオニアーズはマーズを12月5日（土）に、DEAを12月6日（日）に迎える。どちらも17:00、新竹県立体育館。")
f.title("足球：12月6日輔大主場", 32)
f.para("2026/27年台灣企業甲級足球聯賽12月6日（週日）下午4點有主場賽事：新北航源對大同石虎，地點在輔仁大學足球場。喜歡足球的人，週日下午可以去輔大看球。")
f.gloss("台湾フットボール・プレミアリーグ2026/27は12月6日（日）16:00にホームゲーム。新北航源対大同、輔仁大学スタジアム。")
f.title("籃球詞卡　バスケの言葉", 32)
f.para("主場：在自己的場地打球，叫主場；客場：去別人的場地打球，叫客場。例行賽：每一隊都要打36場的常規賽，叫例行賽。賽果：比賽的結果，叫賽果——本週四場的賽果，見右邊框。")
f.gloss("4つの言葉：主場（ホームゲーム）、客場（アウェーゲーム）、例行賽（レギュラーシーズン）、賽果（試合結果）。")
f.end_report()

# ---- chart: Dec 2-6 TPBL timeline (5 days, 4 intervals) ----
chy = 1070
p.hline(MX, COLX[0] + 3 * CW + 2 * GUT, chy - 18, OLIVE, 2)
p.text(MX, chy + 28, "12月2日到6日賽程　今週のTPBL日程 — 5日間で4試合", 27, "sans", True, OLIVE)
X0, X1 = MX + 100, COLX[0] + 3 * CW + 2 * GUT - 40
DAY = (X1 - X0) / 4.0
AXIS = chy + 96
p.hline(X0, X1, AXIS, INK, 2)
for d in range(2, 7):
    x = X0 + (d - 2) * DAY
    p.add(f'<line x1="{x}" y1="{AXIS - 8}" x2="{x}" y2="{AXIS + 8}" stroke="{INK}" stroke-width="2"/>')
    p.text(x, AXIS + 38, f"12/{d}", 20, "serif", False, INK, anchor="middle")
EVENTS = [(2, "國王－戰神"), (4, "國王－特攻"), (5, "攻城獅－戰神"), (6, "攻城獅－特攻")]
for t, name in EVENTS:
    x = X0 + (t - 2) * DAY
    p.add(f'<circle cx="{x}" cy="{AXIS}" r="9" fill="{OLIVE}" stroke="{INK}" stroke-width="1.5"/>')
    p.text(x, AXIS - 22, name, 21, "serif", True, INK, anchor="middle")
chart_end = AXIS + 62
p.text(MX, chart_end + 24, "12/2 國王－戰神 · 12/4 國王－特攻 · 12/5 攻城獅－戰神 · 12/6 攻城獅－特攻。12月2日、4日在新莊，12月5日、6日在新竹。", 21, "serif", False, GREY)
p.text(MX, chart_end + 56, "12月2日キングス対マーズ、12月4日キングス対DEAは新荘で。12月5日ライオニアーズ対マーズ、12月6日ライオニアーズ対DEAは新竹で。", 20, "sans", False, GREY)

e = Flow(p, [(COLX[i], CW) for i in range(3)], int(chart_end) + 64, 2560, tag="P4-ex")
e.head("讀懂了嗎？　分かったかな？", 25)
e.ex("B1", "單選", "A", "12月2日：キングス対マーズ。",
     "TPBL 12月2日誰對誰？", opts=["A. 國王對戰神", "B. 國王對特攻", "C. 攻城獅對戰神"], size=22, gap=6)
e.ex("B1", "單選", "A", "12月4日は新荘体育館。",
     "12月4日比賽在哪裡？", opts=["A. 新莊體育館", "B. 新竹縣體育館", "C. 輔仁大學"], size=22, gap=6)
e.ex("B1", "單選", "A", "12月5日：ライオニアーズ対マーズ。",
     "12月5日攻城獅對誰？", opts=["A. 戰神", "B. 特攻", "C. 國王"], size=22, gap=6)
e.ex("B1", "單選", "C", "サッカーの試合は16:00に始まる。",
     "12月6日足球賽幾點開始？", opts=["A. 17:00", "B. 19:00", "C. 16:00"], size=22, gap=6)
e.ex("B1", "單選", "A", "各チームは36試合を戦う。",
     "TPBL一季各隊打幾場？", opts=["A. 36場", "B. 30場", "C. 40場"], size=22, gap=6)
e.ex("B1", "單選", "A", "TPBLには7チームがいる。",
     "TPBL一共有幾隊？", opts=["A. 7隊", "B. 6隊", "C. 8隊"], size=22, gap=6)
e.head("填一填　穴埋め", 25)
e.ex("B1", "完成句子", "戰神", "12月2日：キングス対マーズ。",
     "12月2日，國王在主場打___。", instr="穴埋め", size=22, gap=6)
e.ex("B1", "完成句子", "特攻", "12月4日：キングス対DEA。",
     "12月4日，國王在主場打___。", instr="穴埋め", size=22, gap=6)
e.ex("B1", "完成句子", "新竹", "ライオニアーズは新竹でホームゲームを戦う。",
     "12月5日、6日，攻城獅在___縣體育館打主場。", instr="穴埋め", size=22, gap=6)
e.ex("B1", "完成句子", "航源", "航源対大同、12月6日。",
     "12月6日足球賽，新北___對大同石虎。", instr="穴埋め", size=22, gap=6)
e.ex("B1", "完成句子", "主場", "自分の本拠地で戦うことは主場。",
     "在自己的場地打球，叫___。", instr="穴埋め", size=22, gap=6)
e.ex("B1", "完成句子", "例行賽", "レギュラーシーズンは例行賽。",
     "TPBL常規賽，也叫___。", instr="穴埋め", size=22, gap=6)
# Keep the 看圖答題 header with its exercises (D6 class): if <420px
# remain in this column, start the section in the next column.
if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1:
    e.ci += 1
    e.y = e.top
e.head("看圖答題　図を読み取ろう", 25)
e.ex("B1", "單選", "A", "タイムラインの最初の試合は12月2日。",
     "時間軸上，本週第一場TPBL比賽是哪天？", opts=["A. 12月2日", "B. 12月4日", "C. 12月5日"], size=22, gap=6)
e.ex("B1", "單選", "B", "12月2日から6日までは4日間。",
     "12月2日到12月6日，中間隔幾天？", opts=["A. 3天", "B. 4天", "C. 5天"], size=22, gap=6)
e.match_set("B1", "配對",
            ["國王", "戰神", "特攻", "攻城獅"],
            ["12月2日、4日主場兩戰", "12月2日作客新莊，12月5日作客新竹", "12月4日作客新莊，12月6日作客新竹", "12月5日、6日新竹主場兩戰"],
            ["a", "b", "c", "d"],
            ["國王 — キングス、ホームゲーム2試合。",
             "戰神 — マーズ、アウェー2試合。",
             "特攻 — DEA、アウェー2試合。",
             "攻城獅 — ライオニアーズ、ホームゲーム2試合。"],
            instr="組み合わせ")
e.end_report()

rx = COLX[3]
image(p, "basketball.jpg", rx, 208, CW, 300)
caption(p, rx, 208 + 300 + 6, CW, "一百多年前，騎馬打籃球（資料照片）。一百年後，TPBL本週四場比賽。",
        "Photo: Bain News Service — Public domain (Wikimedia Commons)")
by = 208 + 300 + 132
p.rect(rx, by, CW, 540, fill=BOX)
yy = by + 18
p.text(rx + 22, yy + 26, "TPBL本週賽程　今週の試合", 25, "sans", True, OLIVE); yy += 56
for t in [
    "12月2日（三）19:00 國王－戰神，新莊",
    "12月4日（五）19:00 國王－特攻，新莊",
    "12月5日（六）17:00 攻城獅－戰神，新竹",
    "12月6日（日）17:00 攻城獅－特攻，新竹",
    "賽季：2026年10月17日到2027年5月16日",
]:
    yy = p.para(rx + 22, yy + 24, t, 22.5, "serif", False, INK, CW - 44, 1.32) + 8
p.rect(rx, by + 558, CW, 300, fill=BOX)
yy = by + 558 + 18
p.text(rx + 22, yy + 26, "本週賽果　今週の結果", 25, "sans", True, OLIVE); yy += 56
yy = p.para(rx + 22, yy + 24, "12月2日國王104比99勝戰神；4日國王98比79勝特攻；5日攻城獅延長96比92勝戰神；6日攻城獅87比78勝特攻。", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "12月2日Kings104–99Mars、4日98–79DEA、5日Lioneers延長96–92Mars、6日87–78DEA。", 20, "sans", False, GREY, CW - 44, 1.3)
p.rect(rx, by + 558 + 318, CW, 250, fill=BOX)
yy = by + 558 + 318 + 18
p.text(rx + 22, yy + 26, "你呢？　あなたは？", 25, "sans", True, OLIVE); yy += 54
yy = p.para(rx + 22, yy + 24, "本週四場比賽，你最想看哪一場？你支持哪一隊？", 22.5, "serif", False, INK, CW - 44, 1.36) + 4
p.para(rx + 22, yy + 21, "今週の4試合のうち、どれを一番見たい？どのチームを応援する？", 20, "sans", False, GREY, CW - 44, 1.3)
p.para(rx, by + 558 + 318 + 250 + 18 + 20, "HBL提醒：預賽11月26日打完，本週無賽事，下一階段12月14日到27日在新竹。", 20, "serif", False, GREY, CW, 1.3)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
