# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P8 test & keys (keys generated from the registry).
# Test flow A-E, then a writing strip (task + model + photo), then keys.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P8 · test & keys
CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　테스트와 정답", "Lucerna", "第8版　本週大測驗　全部答案　이번 주 큰 테스트와 모든 정답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　맞거나 틀리거나", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "12월 12일 오프닝은 GENBLUE 환람소웅, 피날레는 노광중이다.",
     "耶誕城演唱會12月12日由盧廣仲開場。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "Stray Kids 타이베이 공연 티켓은 이미 모두 매진됐다.",
     "Stray Kids台北演唱會門票已經賣完了。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "독일 크리스마스 마켓 타이베이 회장은 일요일 밤 8시까지지 9시가 아니다.",
     "德國聖誕市集台北場星期日到晚上9點。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "대설은 24절기의 21번째다.",
     "大雪是二十四節氣第21個。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "TPBL은 12월 12일에 2경기가 있지, 1경기가 아니다.",
     "TPBL 12月12日只有一場比賽。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "아바타 컬렉터스판은 12월 8일에 발매된다.",
     "阿凡達典藏版12月8日發行。(A. 錯 · B. 對)", size=13.8, gap=0)
f.head("B　本週大測驗　이번 주 큰 퀴즈", 21, OLIVE, 5)
f.ex("A2", "單選", "A", "《雙囍》는 3관왕으로 《功夫》와 공동 최다 수상작이다.",
     "《雙囍》得了幾項？ A. 3項 · B. 2項 · C. 4項", size=13.8, gap=0)
f.ex("A2", "單選", "A", "국화전은 11월 27일부터 12월 13일까지, 17일이다.",
     "菊展展了幾天？ A. 17天 · B. 16天 · C. 18天", size=13.8, gap=0)
f.ex("B1", "單選", "B", "중환 크리스마스 트리는 22m 높이다.",
     "香港冬日巡禮中環聖誕樹有多高？ A. 12米 · B. 22米 · C. 30米", size=13.8, gap=0)
f.ex("B1", "單選", "C", "소액주 신제도에서는 9시에 개장한다.",
     "零股新制幾點開盤？ A. 8點30分 · B. 9點10分 · C. 9點", size=13.8, gap=0)
f.ex("B1", "單選", "C", "AAA는 이틀 동안 티켓 10만 장이 매진됐다.",
     "AAA兩天一共賣出幾張門票？ A. 一萬張 · B. 五萬張 · C. 十萬張", size=13.8, gap=0)
f.ex("B1", "單選", "A", "독일 크리스마스 마켓 타이베이 회장은 일요일 밤 8시까지다.",
     "德國聖誕市集台北場星期日到幾點？ A. 晚上8點 · B. 下午5點 · C. 晚上9點", size=13.8, gap=0)
f.ex("B2", "單選", "C", "12월 12일 오후 2시 30분에는 특공 대 레오파즈 경기가 있다.",
     "TPBL 12月12日下午2點半誰對誰？", opts=["A. 夢想家對國王", "B. 特攻對海神", "C. 特攻對雲豹"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "12월 7일부터 12월 13일까지는 6일 간격이다.",
     "12月7日到12月13日，中間隔幾天？", opts=["A. 5天", "B. 7天", "C. 6天"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Stray Kids 타이베이 공연 티켓 최고가는 NT$6,880이다.",
     "Stray Kids台北場票價最高多少？", opts=["A. NT$2,880", "B. NT$7,880", "C. NT$6,880"], size=13.8, gap=0)
f.ex("B2", "單選", "B", "12월 13일은 구일일이 피날레를 장식한다.",
     "耶誕演唱會12月13日誰壓軸？ A. 盧廣仲 · B. 玖壹壹 · C. 小男孩樂團", size=13.8, gap=0)
f.head("C　完成句子　문장 완성하기", 21, OLIVE, 5)
f.ex("A2", "完成句子", "壓軸", "노광중은 12일의 피날레, 구일일은 13일의 피날레다.",
     "盧廣仲和玖壹壹___登場。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("A2", "完成句子", "報到", "대설은 12월 7일의 절기다.",
     "大雪在12月7日___。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "熱紅酒", "독일 마켓에서는 핫 와인을 마실 수 있다.",
     "德國市集有熱___。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "13", "국화전은 12월 13일까지다.",
     "菊展12月___日閉幕。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "TPBL은 이번 주에 4경기가 있다.",
     "TPBL本週有___場比賽。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "一", "Stray Kids는 타이베이에서 한 번만 공연한다.",
     "Stray Kids台北只有___場。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "時間軸", "먼저 타임라인을 보고, 어디에 갈지 정하자.",
     "先看___，再決定去哪一件。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "取捨", "같은 날에는 모든 행사를 다 볼 수 없다. 취사선택을 배우자.",
     "同一天看不完所有活動，要學會___。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B2", "完成句子", "委託", "신제도에서는 8시 30분부터 주문을 받는다.",
     "零股新制8點30分開放___。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B2", "完成句子", "45", "크리스마스랜드는 12월 27일까지, 45일이다.",
     "耶誕城展到12月27日，一共___天。", instr="빈칸 채우기", size=13.8, gap=0)
f.head("D　讀一讀，答一答　읽고 답하기", 21, OLIVE, 5)
f.para("阿明住在台北。12月12日（週六）上午，他去圓山花博公園逛德國聖誕市集，市集上午11點開到晚上9點。下午，他去士林官邸看菊展，菊展只展到12月13日。晚上，他去新北市民廣場看耶誕城演唱會，演唱會晚上6點開始，盧廣仲壓軸。同一天晚上，台北大巨蛋也有Stray Kids的演唱會，阿明只能選一件。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "아밍은 오전에 위안산 화보공원에서 마켓을 둘러본다.",
     "阿明上午去哪裡？ A. 士林官邸 · B. 新北市民廣場 · C. 圓山花博公園", size=13.8, gap=0)
f.ex("B1", "單選", "C", "독일 크리스마스 마켓은 오전 11시에 열린다.",
     "德國聖誕市集上午幾點開？ A. 10:00 · B. 9:00 · C. 11:00", size=13.8, gap=0)
f.ex("B1", "單選", "C", "아밍은 오후에 스린 관디에서 국화전을 본다.",
     "阿明下午去哪裡？ A. 中正紀念堂 · B. 台北大巨蛋 · C. 士林官邸", size=13.8, gap=0)
f.ex("B1", "單選", "A", "순서는 이렇다. 먼저 마켓, 그다음 국화전.",
     "這一天他的順序是？", opts=["A. 先逛市集，再看菊展", "B. 先看菊展，再逛市集", "C. 先看演唱會，再逛市集"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "아밍은 밤에 크리스마스랜드 콘서트를 본다.",
     "12日晚上，阿明去看什麼？ A. AAA頒獎典禮 · B. 金馬獎頒獎典禮 · C. 耶誕城演唱會", size=13.8, gap=0)
f.head("E　情景說話　상황 속에서 말하기", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "12월 12일은 GENBLUE 환람소웅이 오프닝을 장식한다.",
     "— 耶誕城演唱會誰開場？ — ___(A. 盧廣仲 · B. GENBLUE幻藍小熊)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "독일 크리스마스 마켓 타이베이 회장은 위안산 화보공원에 있다.",
     "— 德國聖誕市集台北場在哪裡？ — ___(A. 圓山花博公園 · B. 市民廣場)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "국화전은 스린 관디 공원에서 열린다.",
     "— 菊展在哪裡？ — ___(A. 中正紀念堂 · B. 士林官邸公園)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "TPBL은 12월 12일에 2경기가 있다.",
     "— TPBL 12月12日有幾場比賽？ — ___(A. 一場 · B. 兩場)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "소액주 신제도에서는 9시에 개장한다.",
     "— 零股新制幾點開盤？ — ___(A. 9點 · B. 9點10分)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "크리스마스랜드에는 콘서트뿐만 아니라 크리스마스 마켓도 있다.",
     "— 耶誕城不但有演唱會，還有什麼？ — ___(A. 游泳池 · B. 聖誕市集)", size=13.8, gap=0)
f.end_report()

# ================= F · writing strip (task + model) =================
# The notes photo fills the flow's last column below the last test item.
img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Photo: Taking notes with a pencil — CC0 (Unsplash)")
MODELO = ("早上我先查好時間和天氣，才出門。"
          "12月12日是星期六，也是德國聖誕市集台北場的第二天。上午，我打算去圓山花博公園逛市集，買一個聖誕裝飾。"
          "下午，我打算去士林官邸看菊展，菊花開得很美。晚上，我打算去新北市民廣場看耶誕城演唱會，看盧廣仲壓軸，全場一起唱。"
          "我很期待這一天，聖誕節快到了，出門要記得保暖。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30  # full-width strip below the test flow (bottom 1050)
# F separator stops at the end of column 3 (1411.5): the notes photo sits in
# column 4 (x 1439.5, y 976-1176) and the old full-width line at y=1064
# crossed straight through it (R3 D11). Keys separator below stays full-width.
p.hline(MX, COLX[2] + CW, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　寫一寫　써 보기", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(開放題，範文如下)", f"개방형 과제 — 모범 답안은 위 F란에 실려 있어요 ({NCHARS}자)")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "작문", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的一天：12月12日》：12月12日你打算做什麼？去了哪裡？出門前要查什麼？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "모범 답안：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

# ================= keys =================
ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "答案　정답 — 페이지 순서대로, 각 문항마다 짧은 한국어 설명과 함께", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "모든 설명은 한국어　✓ = 작문 모범 답안", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— 제{pg} —", 13.0, "sans", True, OLIVE, lh=1.12, gap=1, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, "sans", False, INK, lh=1.12, gap=1, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, exercises total:", len(REG))
