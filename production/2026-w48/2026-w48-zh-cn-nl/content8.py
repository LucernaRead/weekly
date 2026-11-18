# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-nl/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test & antwoorden", "Lucerna", "第8版　本周大测验 + 全部答案　De grote test en alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Waar of niet waar", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "BLG versloeg GEN met 3-1 in de S16-finale.",
     "BLG 3比1打赢GEN，拿了冠军。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "GEN eindigde als tweede; BLG won de titel.",
     "GEN拿了冠军。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "Op 15 nov. ging de verwarming aan in het hele noorden.",
     "北方供暖在11月22日开始。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Black Friday is op 27 nov., een vrijdag.",
     "黑五在11月27日。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "De operaweek sluit op 29 nov.",
     "粤剧周11月29日闭幕。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Het Changbai-gebergte opende op 21 nov.",
     "长白山11月21日开板。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Per bestelling 5.000 yuan; per jaar 26.000 yuan.",
     "跨境单次不能超过26000元。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "De daling van 6–10℃ is een voorspelling van het weerbureau, geen gemeten feit.",
     "降温6到10℃是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　De grote quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "B", "De finale begint 15 nov. om 03:00 Peking-tijd.",
     "决赛在北京时间哪天？ A. 11月14日凌晨3点 · B. 11月15日凌晨3点 · C. 11月8日早上6点", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Knight won de MVP-prijs van de finale.",
     "总决赛最有价值选手是谁？ A. Knight · B. Bin · C. Ruler", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Dit is de vierde Worlds-titel van de LPL.",
     "这是LPL的第几座冠军奖杯？ A. 第四座 · B. 第一座 · C. 第二座", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Op 15 nov. ging de verwarming aan in het hele noorden.",
     "北方供暖哪天全面开始？ A. 11月15日 · B. 11月22日 · C. 11月29日", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Drink elke dag 1,5 tot 2 liter water.",
     "每天要喝多少水？ A. 0.5升 · B. 1.5到2升 · C. 5升", size=17.5, gap=0)
f.ex("B1", "单选", "A", "De operaweek duurt 24 dagen.",
     "粤剧周唱了多少天？ A. 二十四天 · B. 七天 · C. 三天", size=17.5, gap=0)
f.ex("B1", "单选", "A", "In China is Black Friday vooral voor geïmporteerde spullen.",
     "黑五主要买什么？ A. 进口货 · B. 国内的东西 · C. 二手书", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Centrales: ongeveer 210 miljoen ton kolen.",
     "电煤库存有多少？ A. 2.1亿吨左右 · B. 2000亿立方米 · C. 40万吨", size=17.5, gap=0)
f.ex("B2", "单选", "A", "De kerncentrale van Haiyang verwarmt 400.000 inwoners.",
     "海阳核电供热给多少居民？ A. 40万居民 · B. 49万户 · C. 80万人", size=17.5, gap=0)
f.ex("B2", "单选", "B", "De daling van 6–10℃ is een voorspelling, geen gemeten feit.",
     "「降温6到10℃」是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=17.5, gap=0)
f.head("C　完成句子　Aanvullen", 24, OLIVE, 5)
f.ex("A2", "完成句子", "冠军", "BLG won de titel op 15 nov.",
     "BLG拿了___。", instr="Vul in", size=17.5, gap=0)
f.ex("A2", "完成句子", "15", "De S16-finale is op 15 nov., Peking-tijd.",
     "决赛在11月___日凌晨3点。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "GEN", "De finale is BLG tegen GEN.",
     "决赛是BLG对___。", instr="Vul in", size=17.5, gap=0)
f.ex("A2", "完成句子", "供暖", "Op 15 nov. ging de verwarming aan in het hele noorden.",
     "11月15日北方开始___。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "27", "Black Friday is op 27 nov.",
     "黑五11月___日星期五。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "29", "De operaweek sluit op 29 nov.",
     "粤剧周闭幕11月___日。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "6", "In het algemeen is de voorspelde daling 6–10℃.",
     "一般降温___到10℃。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "2000", "Meer dan 200 miljard kubieke meter gas is veiliggesteld.",
     "天然气资源超___亿立方米。", instr="Vul in", size=17.5, gap=0)
f.ex("B1", "完成句子", "5000", "Grensoverschrijdend: 5.000 yuan per bestelling.",
     "跨境单次不超过___元。", instr="Vul in", size=17.5, gap=0)
f.ex("A2", "完成句子", "冷", "Na Kleine Sneeuw wordt het weer kouder.",
     "小雪之后，天气会更___。", instr="Vul in", size=17.5, gap=0)
f.head("D　读一读，答一答　Lees, antwoord", 24, OLIVE, 5)
f.para("小梅住在广州。11月15日星期日凌晨3点，小梅早起看了S16总决赛，BLG 3比1打赢了GEN。11月23日星期一，黑五正式期开始了，小梅在网上看了一件厚外套。11月27日星期五，小梅买了这件外套，花了300元。11月29日星期日，小梅穿上新外套，和妈妈一起去文化公园看菊花。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "A", "Xiao Mei woont in Guangzhou.",
     "小梅住在哪里？ A. 广州 · B. 北京 · C. 深圳", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Op 15 nov. keek ze naar de S16-finale.",
     "11月15日，小梅看了什么？ A. 总决赛 · B. 期中考试 · C. 运动会", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Ze kocht een dikke jas.",
     "她买了什么？ A. 厚外套 · B. 书 · C. 帽子", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Ze ging met haar moeder naar de chrysanten kijken.",
     "她和谁一起去看菊花？ A. 爸爸 · B. 妈妈 · C. 老师", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Volgorde: de finale, dan de jas, dan de chrysanten.",
     "这段话的顺序是什么？ A. 先看决赛，再买外套，再看菊花 · B. 先去看菊花，再看决赛 · C. 先买外套，再看决赛", size=17.5, gap=0)
f.ex("B1", "完成句子", "广州", "Xiao Mei woont in Guangzhou.",
     "小梅住在___。", instr="Vul in", size=17.5, gap=0)
f.head("E　情景说话　In gesprek", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "BLG won de finale met 3-1.",
     "— 决赛谁赢了？ — BLG赢了，3比1。(A. BLG · B. GEN)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Controleer eerst de kraan en dan de ontluchting.",
     "— 暖气不热，怎么办？ — 先看___，再看排气阀。(A. 阀门 · B. 电影票)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Een voorspelling is voorspeld, nog geen feit.",
     "— 这条新闻说降温10℃，可信吗？ — 先看___，再看广告。(A. 预报 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Schrijven", 24, OLIVE, 5)
MODELO = ("这一周是冬天那一周。星期日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，我很高兴。"
          "星期一，北方开始供暖了，可是我住在广州，家里没有暖气，我加了一件厚外套。"
          "星期五是黑五，我在网上买了一件毛衣。星期日，我穿上新毛衣，和妈妈一起去文化公园看菊花。"
          "这一周，又忙又开心。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Schrijven — er is geen enkel juist antwoord. Een model van {NCHARS} tekens volgt.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Open opdracht — modelantwoord hierboven, sectie F ({NCHARS} tekens).",
     "写一写《冬天那一周》：决赛、供暖、黑五，这一周你做了什么？写 120~180 字。", instr="Schrijven", size=17.5, gap=0)
f.para("Voorbeeldtekst: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
# ---- P8 image (writing) in the free space at the bottom of col 3 ----
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）",
              "Foto: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))

# ================= keys =================
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　Antwoorden — per pagina, met een toelichting bij elk antwoord", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Alle toelichtingen in het Nederlands　✓ = de schrijfopdracht", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
