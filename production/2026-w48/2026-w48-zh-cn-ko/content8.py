# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-ko/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　시험과 정답", "Lucerna", "第8版　本周大测验 + 全部答案　이번 주 큰 시험과 모든 정답")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　옳은지 틀린지", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "S16 결승에서 BLG가 GEN을 3-1로 이겼다.",
     "BLG 3比1打赢GEN，拿了冠军。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "GEN은 2위, BLG가 우승했다.",
     "GEN拿了冠军。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "11월 15일 북부 전역에서 난방이 시작됐다.",
     "北方供暖在11月22日开始。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "블랙프라이데이는 11월 27일, 금요일이다.",
     "黑五在11月27日。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "오페라 주간은 11월 29일에 폐막한다.",
     "粤剧周11月29日闭幕。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "창바이산은 11월 21일에 문을 열었다.",
     "长白山11月21日开板。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "1회 한도는 5,000위안, 연간 한도는 26,000위안이다.",
     "跨境单次不能超过26000元。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "6–10℃ 하락은 기상청의 예보이지 측정된 사실이 아니다.",
     "降温6到10℃是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　이번 주 큰 시험", 24, OLIVE, 5)
f.ex("A2", "单选", "B", "결승은 11월 15일 03:00 베이징 시간에 시작한다.",
     "决赛在北京时间哪天？ A. 11月14日凌晨3点 · B. 11月15日凌晨3点 · C. 11月8日早上6点", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Knight가 결승 최우수 선수상을 받았다.",
     "总决赛最有价值选手是谁？ A. Knight · B. Bin · C. Ruler", size=17.5, gap=0)
f.ex("B1", "单选", "A", "LPL의 네 번째 Worlds 우승이다.",
     "这是LPL的第几座冠军奖杯？ A. 第四座 · B. 第一座 · C. 第二座", size=17.5, gap=0)
f.ex("A2", "单选", "A", "11월 15일 북부 전역에서 난방이 시작됐다.",
     "北方供暖哪天全面开始？ A. 11月15日 · B. 11月22日 · C. 11月29日", size=17.5, gap=0)
f.ex("B1", "单选", "B", "하루에 물을 1.5~2리터 마시라.",
     "每天要喝多少水？ A. 0.5升 · B. 1.5到2升 · C. 5升", size=17.5, gap=0)
f.ex("B1", "单选", "A", "오페라 주간은 24일간 이어진다.",
     "粤剧周唱了多少天？ A. 二十四天 · B. 七天 · C. 三天", size=17.5, gap=0)
f.ex("B1", "单选", "A", "중국에서 블랙프라이데이는 주로 수입품을 사는 날이다.",
     "黑五主要买什么？ A. 进口货 · B. 国内的东西 · C. 二手书", size=17.5, gap=0)
f.ex("B1", "单选", "A", "발전소에는 약 2억 1천만 톤의 석탄이 있다.",
     "电煤库存有多少？ A. 2.1亿吨左右 · B. 2000亿立方米 · C. 40万吨", size=17.5, gap=0)
f.ex("B2", "单选", "A", "하이양 원자력 발전소는 주민 40만 명의 난방을 책임진다.",
     "海阳核电供热给多少居民？ A. 40万居民 · B. 49万户 · C. 80万人", size=17.5, gap=0)
f.ex("B2", "单选", "B", "6–10℃ 하락은 예보이지 측정된 사실이 아니다.",
     "「降温6到10℃」是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=17.5, gap=0)
f.head("C　完成句子　문장 완성", 24, OLIVE, 5)
f.ex("A2", "完成句子", "冠军", "BLG는 11월 15일에 우승했다.",
     "BLG拿了___。", instr="채우라", size=17.5, gap=0)
f.ex("A2", "完成句子", "15", "S16 결승은 11월 15일, 베이징 시간.",
     "决赛在11月___日凌晨3点。", instr="채우라", size=17.5, gap=0)
f.ex("B1", "完成句子", "GEN", "결승은 BLG 대 GEN이다.",
     "决赛是BLG对___。", instr="채우라", size=17.5, gap=0)
f.ex("A2", "完成句子", "供暖", "11월 15일 북부 전역에서 난방이 시작됐다.",
     "11月15日北方开始___。", instr="채우라", size=17.5, gap=0)
f.ex("B1", "完成句子", "27", "블랙프라이데이는 11월 27일이다.",
     "黑五11月___日星期五。", instr="채우라", size=17.5, gap=0)
f.ex("B1", "完成句子", "29", "오페라 주간은 11월 29일에 폐막한다.",
     "粤剧周闭幕11月___日。", instr="채우라", size=17.5, gap=0)
f.ex("B1", "完成句子", "6", "전반적인 예보 하락은 6–10℃다.",
     "一般降温___到10℃。", instr="채우라", size=17.5, gap=0)
f.ex("B1", "完成句子", "2000", "2천억 세제곱미터가 넘는 가스가 확보됐다.",
     "天然气资源超___亿立方米。", instr="채우라", size=17.5, gap=0)
f.ex("B1", "完成句子", "5000", "국경 간 구매 한도는 1회 5,000위안이다.",
     "跨境单次不超过___元。", instr="채우라", size=17.5, gap=0)
f.ex("A2", "完成句子", "冷", "소설이 지나면 날씨가 더 추워진다.",
     "小雪之后，天气会更___。", instr="채우라", size=17.5, gap=0)
f.head("D　读一读，答一答　읽고 답하기", 24, OLIVE, 5)
f.para("小梅住在广州。11月15日星期日凌晨3点，小梅早起看了S16总决赛，BLG 3比1打赢了GEN。11月23日星期一，黑五正式期开始了，小梅在网上看了一件厚外套。11月27日星期五，小梅买了这件外套，花了300元。11月29日星期日，小梅穿上新外套，和妈妈一起去文化公园看菊花。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "A", "샤오메이는 광저우에 산다.",
     "小梅住在哪里？ A. 广州 · B. 北京 · C. 深圳", size=17.5, gap=0)
f.ex("A2", "单选", "A", "11월 15일에 S16 결승을 봤다.",
     "11月15日，小梅看了什么？ A. 总决赛 · B. 期中考试 · C. 运动会", size=17.5, gap=0)
f.ex("B1", "单选", "A", "두꺼운 외투를 샀다.",
     "她买了什么？ A. 厚外套 · B. 书 · C. 帽子", size=17.5, gap=0)
f.ex("B1", "单选", "B", "엄마와 함께 국화를 보러 갔다.",
     "她和谁一起去看菊花？ A. 爸爸 · B. 妈妈 · C. 老师", size=17.5, gap=0)
f.ex("B1", "单选", "A", "순서: 결승, 그다음 외투, 그다음 국화.",
     "这段话的顺序是什么？ A. 先看决赛，再买外套，再看菊花 · B. 先去看菊花，再看决赛 · C. 先买外套，再看决赛", size=17.5, gap=0)
f.ex("B1", "完成句子", "广州", "샤오메이는 광저우에 산다.",
     "小梅住在___。", instr="채우라", size=17.5, gap=0)
f.head("E　情景说话　대화에서", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "BLG가 결승에서 3-1로 이겼다.",
     "— 决赛谁赢了？ — BLG赢了，3比1。(A. BLG · B. GEN)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "먼저 밸브를 확인하고, 그다음 공기 빼는 곳을 보라.",
     "— 暖气不热，怎么办？ — 先看___，再看排气阀。(A. 阀门 · B. 电影票)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "예보는 예측된 것이지 아직 사실이 아니다.",
     "— 这条新闻说降温10℃，可信吗？ — 先看___，再看广告。(A. 预报 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　작문", 24, OLIVE, 5)
MODELO = ("这一周是冬天那一周。星期日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，我很高兴。"
          "星期一，北方开始供暖了，可是我住在广州，家里没有暖气，我加了一件厚外套。"
          "星期五是黑五，我在网上买了一件毛衣。星期日，我穿上新毛衣，和妈妈一起去文化公园看菊花。"
          "这一周，又忙又开心。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"작문에는 단 하나의 정답이 없다. {NCHARS}자 모범 답안이 이어진다.")
f.ex("B1", "写作", "(开放题，范文如下)", f"자유 과제 — 모범 답안은 위 F 부분에 있다({NCHARS}자)",
     "写一写《冬天那一周》：决赛、供暖、黑五，这一周你做了什么？写 120~180 字。", instr="쓰기", size=17.5, gap=0)
f.para("모델 답안: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
# ---- P8 image (writing) in the free space at the bottom of col 3 ----
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）",
              "사진: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))

# ================= keys =================
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　정답 — 쪽별, 모든 답에 설명 포함", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "모든 설명은 한국어로　✓ = 작문 과제", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg}쪽 —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "写作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, lh=1.16, gap=0, split=False)
af.end_report()
print("P8 keys flow ends col/y:", af.ci, round(af.y, 1))
p.foot(8)
p.save(f"{OUT}/p8-ceyan.svg")
print("P8 saved, exercises total:", len(REG))
from collections import Counter
print("levels:", Counter(e_["level"] for e_ in REG))
print("writing model chars:", NCHARS)
