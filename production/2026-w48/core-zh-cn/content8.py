# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/core-zh-cn/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test & keys", "Lucerna", "第8版　本周大测验 + 全部答案　This week's test and every answer key")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　True or false", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "BLG beat GEN 3–1 in the S16 final.",
     "BLG 3比1打赢GEN，拿了冠军。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "GEN finished second; BLG won the title.",
     "GEN拿了冠军。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "Heating started across the north on Nov 15.",
     "北方供暖在11月22日开始。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Black Friday is on Nov 27, a Friday.",
     "黑五在11月27日。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "The opera week closes on Nov 29.",
     "粤剧周11月29日闭幕。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Changbai Mountain opened on Nov 21.",
     "长白山11月21日开板。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "The per-order limit is 5,000 yuan; 26,000 is the yearly limit.",
     "跨境单次不能超过26000元。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "The 6–10℃ drop is a forecast from the weather office, not a measured fact.",
     "降温6到10℃是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　The big quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "B", "The final starts at 03:00 Beijing time on Nov 15.",
     "决赛在北京时间哪天？ A. 11月14日凌晨3点 · B. 11月15日凌晨3点 · C. 11月8日早上6点", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Knight won the final's most valuable player award.",
     "总决赛最有价值选手是谁？ A. Knight · B. Bin · C. Ruler", size=17.5, gap=0)
f.ex("B1", "单选", "A", "This is the LPL's fourth Worlds title.",
     "这是LPL的第几座冠军奖杯？ A. 第四座 · B. 第一座 · C. 第二座", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Heating started across the north on Nov 15.",
     "北方供暖哪天全面开始？ A. 11月15日 · B. 11月22日 · C. 11月29日", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Drink 1.5 to 2 litres of water a day.",
     "每天要喝多少水？ A. 0.5升 · B. 1.5到2升 · C. 5升", size=17.5, gap=0)
f.ex("B1", "单选", "A", "The opera week lasts 24 days.",
     "粤剧周唱了多少天？ A. 二十四天 · B. 七天 · C. 三天", size=17.5, gap=0)
f.ex("B1", "单选", "A", "In China, Black Friday is mainly for imported goods.",
     "黑五主要买什么？ A. 进口货 · B. 国内的东西 · C. 二手书", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Power plants hold about 210 million tonnes of coal.",
     "电煤库存有多少？ A. 2.1亿吨左右 · B. 2000亿立方米 · C. 40万吨", size=17.5, gap=0)
f.ex("B2", "单选", "A", "Haiyang's nuclear plant heats 400,000 residents.",
     "海阳核电供热给多少居民？ A. 40万居民 · B. 49万户 · C. 80万人", size=17.5, gap=0)
f.ex("B2", "单选", "B", "The 6–10℃ drop is a forecast, not a measured fact.",
     "「降温6到10℃」是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=17.5, gap=0)
f.head("C　完成句子　Complete", 24, OLIVE, 5)
f.ex("A2", "完成句子", "冠军", "BLG won the title on Nov 15.",
     "BLG拿了___。", instr="Fill in", size=17.5, gap=0)
f.ex("A2", "完成句子", "15", "The S16 final is on Nov 15, Beijing time.",
     "决赛在11月___日凌晨3点。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "GEN", "The final is BLG vs GEN.",
     "决赛是BLG对___。", instr="Fill in", size=17.5, gap=0)
f.ex("A2", "完成句子", "供暖", "Heating started across the north on Nov 15.",
     "11月15日北方开始___。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "27", "Black Friday is on Nov 27.",
     "黑五11月___日星期五。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "29", "The opera week closes on Nov 29.",
     "粤剧周闭幕11月___日。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "6", "The forecast drop is 6–10℃ in general.",
     "一般降温___到10℃。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "2000", "Over 200 billion cubic metres of gas are secured.",
     "天然气资源超___亿立方米。", instr="Fill in", size=17.5, gap=0)
f.ex("B1", "完成句子", "5000", "The cross-border limit is 5,000 yuan per order.",
     "跨境单次不超过___元。", instr="Fill in", size=17.5, gap=0)
f.ex("A2", "完成句子", "冷", "After Minor Snow, the weather gets colder.",
     "小雪之后，天气会更___。", instr="Fill in", size=17.5, gap=0)
f.head("D　读一读，答一答　Read & answer", 24, OLIVE, 5)
f.para("小梅住在广州。11月15日星期日凌晨3点，小梅早起看了S16总决赛，BLG 3比1打赢了GEN。11月23日星期一，黑五正式期开始了，小梅在网上看了一件厚外套。11月27日星期五，小梅买了这件外套，花了300元。11月29日星期日，小梅穿上新外套，和妈妈一起去文化公园看菊花。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "A", "Xiao Mei lives in Guangzhou.",
     "小梅住在哪里？ A. 广州 · B. 北京 · C. 深圳", size=17.5, gap=0)
f.ex("A2", "单选", "A", "On Nov 15 she watched the S16 final.",
     "11月15日，小梅看了什么？ A. 总决赛 · B. 期中考试 · C. 运动会", size=17.5, gap=0)
f.ex("B1", "单选", "A", "She bought a thick coat.",
     "她买了什么？ A. 厚外套 · B. 书 · C. 帽子", size=17.5, gap=0)
f.ex("B1", "单选", "B", "She went to see the chrysanthemums with her mother.",
     "她和谁一起去看菊花？ A. 爸爸 · B. 妈妈 · C. 老师", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Order: final, then coat, then chrysanthemums.",
     "这段话的顺序是什么？ A. 先看决赛，再买外套，再看菊花 · B. 先去看菊花，再看决赛 · C. 先买外套，再看决赛", size=17.5, gap=0)
f.ex("B1", "完成句子", "广州", "Xiao Mei lives in Guangzhou.",
     "小梅住在___。", instr="Fill in", size=17.5, gap=0)
f.head("E　情景说话　In conversation", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "BLG won the final 3–1.",
     "— 决赛谁赢了？ — BLG赢了，3比1。(A. BLG · B. GEN)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Check the valve first, then the air vent.",
     "— 暖气不热，怎么办？ — 先看___，再看排气阀。(A. 阀门 · B. 电影票)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "A forecast is predicted, not yet fact.",
     "— 这条新闻说降温10℃，可信吗？ — 先看___，再看广告。(A. 预报 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Writing", 24, OLIVE, 5)
MODELO = ("这一周是冬天那一周。星期日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，我很高兴。"
          "星期一，北方开始供暖了，可是我住在广州，家里没有暖气，我加了一件厚外套。"
          "星期五是黑五，我在网上买了一件毛衣。星期日，我穿上新毛衣，和妈妈一起去文化公园看菊花。"
          "这一周，又忙又开心。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Writing — there is no single right answer. A {NCHARS}-character model follows.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Open task - the model answer is printed in section F above ({NCHARS} characters)",
     "写一写《冬天那一周》：决赛、供暖、黑五，这一周你做了什么？写 120~180 字。", instr="Writing", size=17.5, gap=0)
f.para("Model answer: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
# ---- P8 image (writing) in the free space at the bottom of col 3 ----
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）",
              "Photo: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))

# ================= keys =================
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　Answer keys — by page, with a note on every answer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "All notes in English　✓ = the writing task", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Page {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
