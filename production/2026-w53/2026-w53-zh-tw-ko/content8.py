# -*- coding: utf-8 -*-
# W53 zh-tw core, VOL.10: P8 test & keys (keys generated from registry).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("測驗與答案　시험과 정답", "Lucerna", "第8版　本週大測驗　全部答案　이번 주 시험과 모든 정답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　判斷對錯　맞는지 틀린지", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "101은 999초가 아니라 360초.",
"台北101煙火放999秒。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "연휴는 사흘.",
"元旦連假一共三天。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "12월 31일은 근무일.",
"12月31日跨年夜不用上班。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "코즈웨이베이는 1월 3일 종료.",
"冬日小鎮銅鑼灣區1月3日收官。(A. 對　B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "GSAT는 1월 5일이 아니라 22~24일.",
"學測1月5日考試。(A. 錯　B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "최저임금이 30,000 대만달러 초과.",
"最低工資月薪首度突破三萬元。(A. 錯　B. 對)", size=13.8, gap=0)
f.head("B　本週大測驗　이번 주 큰 퀴즈", 21, OLIVE, 5)
f.ex("A2", "單選", "B", "항구 쇼: 15분.",
"維港煙花放多久？ A. 6分鐘　B. 15分鐘　C. 42分鐘", size=13.8, gap=0)
f.ex("A2", "單選", "C", "가장 이른 일출 오전 6시 28분.",
"元旦最早日出幾點？ A. 05:30　B. 07:05　C. 06:28", size=13.8, gap=0)
f.ex("B1", "單選", "A", "신베이는 저녁 8시 27분.",
"新北煙火幾點施放？ A. 20:27　B. 午夜　C. 19:00", size=13.8, gap=0)
f.ex("B1", "單選", "C", "시상식은 관객 현장 투표.",
"叱咤我最喜愛怎樣決定？ A. 抽籤　B. 評審　C. 即場投票", size=13.8, gap=0)
f.ex("B1", "單選", "B", "메이데이 영화: 162회, 106분.",
"五月天電影濃縮幾場演出？ A. 25場　B. 162場　C. 20場", size=13.8, gap=0)
f.ex("B1", "單選", "A", "아쿠아스 홈: 가오슝 아레나.",
"海神主場在哪裡？ A. 高雄巨蛋　B. 新莊　C. 和平籃球館", size=13.8, gap=0)
f.ex("B2", "單選", "C", "월 최저 30,900 대만달러.",
"2027年月薪調到幾元？", opts=["A. 29,500元", "B. 20,008元", "C. 30,900元"], size=13.8, gap=0)
f.ex("B2", "單選", "B", "12월 31일부터 1월 3일까지 사흘.",
"12月31日到1月3日，中間隔幾天？", opts=["A. 2天", "B. 3天", "C. 4天"], size=13.8, gap=0)
f.ex("B2", "單選", "A", "MRT는 42시간 무휴 운행.",
"北捷連續幾小時不收班？ A. 42小時　B. 24小時　C. 15小時", size=13.8, gap=0)
f.ex("B2", "單選", "C", "춘절 표는 1월 4~5일.",
"春節車票哪兩天開賣？ A. 1月2日、3日　B. 12月31日、1月1日　C. 1月4日、5日", size=13.8, gap=0)
f.head("C　完成句子　빈칸 채우기", 21, OLIVE, 5)
f.ex("A2", "完成句子", "倒數", "자정에 카운트다운.",
"12月31日午夜，大家一起___。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("A2", "完成句子", "1", "연휴는 1월 1일 시작.",
"元旦連假1月___日開始。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "3", "코즈웨이베이는 1월 3일 종료.",
"銅鑼灣區1月___日收官。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "나흘 쉬면 열흘.",
"請___天假，可以連放十天。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "42", "MRT: 42시간 무휴 운행.",
"北捷連續___小時不收班。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "學測", "GSAT는 1월 22일부터.",
"高三生1月22日起考___。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "散場", "카운트다운 뒤 해산.",
"倒數結束，人潮離開叫___。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B1", "完成句子", "曙光", "1월 1일의 첫 빛.",
"元旦清晨追的第一道光叫___。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B2", "完成句子", "30,900", "월 최저 30,900 대만달러.",
"2027年月薪調到___元。", instr="빈칸 채우기", size=13.8, gap=0)
f.ex("B2", "完成句子", "205", "시간당 최저 205 대만달러.",
"2027年時薪調到___元。", instr="빈칸 채우기", size=13.8, gap=0)
f.head("D　讀一讀，答一答　읽고 답하기", 21, OLIVE, 5)
f.para("小安住在淡水。12月31日（週四）晚上8點27分，她和媽媽在河邊看新北1314煙火，13分14秒，不用熬夜。1月1日（週五）清晨，她去海邊等曙光，台北日出約早上6點39分。1月2日下午，她還要去高雄巨蛋看國王作客海神。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "샤오안은 1314 불꽃을 봐요.",
"小安12月31日晚上做什麼？ A. 看球　B. 等日出　C. 看煙火", size=13.8, gap=0)
f.ex("B1", "單選", "B", "불꽃은 저녁 8시 27분.",
"新北煙火幾點施放？ A. 午夜　B. 晚上8點27分　C. 清晨6點", size=13.8, gap=0)
f.ex("B1", "單選", "A", "1월 2일 가오슝에서 농구.",
"小安1月2日下午去哪裡？ A. 高雄巨蛋　B. 淡水河邊　C. 香港", size=13.8, gap=0)
f.ex("B1", "單選", "A", "불꽃, 일출, 그다음 농구.",
"這三件事的順序是？", opts=["A. 看煙火、等日出、看球", "B. 等日出、看煙火、看球", "C. 看球、看煙火、等日出"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "타이베이 일출 약 6시 39분.",
"台北元旦日出約幾點？ A. 06:28　B. 07:05　C. 06:39", size=13.8, gap=0)
f.head("E　情景說話　상황에 맞게 말하기", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "101은 360초.",
"— 101煙火放幾秒？ — ___(A. 999秒　B. 360秒)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "코즈웨이베이는 1월 3일 종료.",
"— 銅鑼灣最後一天？ — ___(A. 1月3日　B. 1月5日)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "메이데이는 영화관에.",
"— 五月天在哪裡跨年？ — ___(A. 大巨蛋　B. 戲院)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "GSAT는 1월 22일 시작.",
"— 學測哪天開考？ — ___(A. 1月5日　B. 1月22日)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "나흘 쉬면 열흘.",
"— 請幾天假連放十天？ — ___(A. 四天　B. 七天)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "먼저 해산, 그다음 새벽빛.",
"— 倒數之後先做什麼？ — ___(A. 先看日出　B. 先散場)", size=13.8, gap=0)
f.end_report()

img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "사진: 소트 카탈로그 — CC0 (언스플래시)")
MODELO = ("12月31日晚上，我打算先去淡水河邊看1314煙火，13分14秒，不用熬夜，"
          "回家再看台北101和維港倒數直播。1月1日清晨，我想去海邊等曙光，"
          "看新年第一道光，再吃一頓熱早餐。連假三天，一天倒數，一天看日出，"
          "一天在家休息、讀一本好書。新的一年，我想把中文學得更好，我很期待。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30
p.hline(MX, COLX[2] + CW, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, seg_title("F　寫一寫　쓰기"), 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(자유 과제, 모범 답안은 아래)", f"자유 과제예요. 모범 답안은 위에, {NCHARS}자예요.")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, mark_reader("쓰기"), 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的跨年夜與新年第一天》：跨年夜去哪裡？元旦清晨做什麼？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "範文：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, seg_title("答案　정답 — 면 순서대로, 모든 문제에 짧은 해설을 달았어요"), 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, mark_reader("해설은 한국어　✓는 모범 답안"), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(mark_reader(f"— {pg}면 —"), 13.0, "sans", True, OLIVE, lh=1.12, gap=1, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — " + mark_reader(e_['note'])
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ " + mark_reader(e_['note'])
        af.para(txt, 13.0, "sans", False, INK, lh=1.12, gap=1, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, exercises total:", len(REG))
