# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test & Antworten", "Lucerna", "第8版　本周大测验 + 全部答案　Der große Test und alle Antworten")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Richtig oder falsch", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "BLG schlug GEN im S16-Finale mit 3:1.",
     "BLG 3比1打赢GEN，拿了冠军。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "GEN wurde Zweiter; BLG holte den Titel.",
     "GEN拿了冠军。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "Am 15. Nov. begann die Heizung im ganzen Norden.",
     "北方供暖在11月22日开始。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Black Friday ist am 27. Nov., einem Freitag.",
     "黑五在11月27日。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Die Opernwoche schließt am 29. Nov.",
     "粤剧周11月29日闭幕。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Das Changbai-Gebirge öffnete am 21. Nov.",
     "长白山11月21日开板。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Pro Bestellung 5.000 Yuan; pro Jahr 26.000 Yuan.",
     "跨境单次不能超过26000元。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Der Abfall um 6–10℃ ist eine Vorhersage des Wetteramts, keine gemessene Tatsache.",
     "降温6到10℃是已经量完的事实。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　Das große Quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "B", "S16-Finale: 15. Nov., 03:00 Uhr Pekinger Zeit.",
     "决赛在北京时间哪天？ A. 11月14日凌晨3点 · B. 11月15日凌晨3点 · C. 11月8日早上6点", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Knight war der wertvollste Spieler des Finales.",
     "总决赛最有价值选手是谁？ A. Knight · B. Bin · C. Ruler", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Das ist der vierte Worlds-Titel der LPL.",
     "这是LPL的第几座冠军奖杯？ A. 第四座 · B. 第一座 · C. 第二座", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Am 15. Nov. begann die Heizung im ganzen Norden.",
     "北方供暖哪天全面开始？ A. 11月15日 · B. 11月22日 · C. 11月29日", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Trink jeden Tag 1,5 bis 2 Liter Wasser.",
     "每天要喝多少水？ A. 0.5升 · B. 1.5到2升 · C. 5升", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Die Opernwoche dauert 24 Tage.",
     "粤剧周唱了多少天？ A. 二十四天 · B. 七天 · C. 三天", size=17.5, gap=0)
f.ex("B1", "单选", "A", "In China ist Black Friday vor allem für Importwaren da.",
     "黑五主要买什么？ A. 进口货 · B. 国内的东西 · C. 二手书", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Die Kraftwerke lagern etwa 210 Millionen Tonnen Kohle.",
     "电煤库存有多少？ A. 2.1亿吨左右 · B. 2000亿立方米 · C. 40万吨", size=17.5, gap=0)
f.ex("B2", "单选", "A", "Das Kernkraftwerk Haiyang heizt für 400.000 Menschen.",
     "海阳核电供热给多少居民？ A. 40万居民 · B. 49万户 · C. 80万人", size=17.5, gap=0)
f.ex("B2", "单选", "B", "6–10℃ Abfall: Vorhersage, keine gemessene Tatsache.",
     "「降温6到10℃」是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=17.5, gap=0)
f.head("C　完成句子　Vervollständigen", 24, OLIVE, 5)
f.ex("A2", "完成句子", "冠军", "BLG holte den Titel am 15. Nov.",
     "BLG拿了___。", instr="Ergänzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "15", "Das S16-Finale ist am 15. November, Pekinger Zeit.",
     "决赛在11月___日凌晨3点。", instr="Ergänzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "GEN", "Das Finale ist BLG gegen GEN.",
     "决赛是BLG对___。", instr="Ergänzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "供暖", "Am 15. Nov. begann die Heizung im ganzen Norden.",
     "11月15日北方开始___。", instr="Ergänzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "27", "Black Friday ist am 27. Nov.",
     "黑五11月___日星期五。", instr="Ergänzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "29", "Die Opernwoche schließt am 29. Nov.",
     "粤剧周闭幕11月___日。", instr="Ergänzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "6", "Im Allgemeinen sagt die Vorhersage 6–10℃ weniger.",
     "一般降温___到10℃。", instr="Ergänzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "2000", "Über 200 Milliarden Kubikmeter Gas sind gesichert.",
     "天然气资源超___亿立方米。", instr="Ergänzen", size=17.5, gap=0)
f.ex("B1", "完成句子", "5000", "Pro Bestellung höchstens 5.000 Yuan.",
     "跨境单次不超过___元。", instr="Ergänzen", size=17.5, gap=0)
f.ex("A2", "完成句子", "冷", "Nach dem Kleinen Schnee wird das Wetter kälter.",
     "小雪之后，天气会更___。", instr="Ergänzen", size=17.5, gap=0)
f.head("D　读一读，答一答　Lesen & antworten", 22, OLIVE, 5)
f.para("小梅住在广州。11月15日星期日凌晨3点，小梅早起看了S16总决赛，BLG 3比1打赢了GEN。11月23日星期一，黑五正式期开始了，小梅在网上看了一件厚外套。11月27日星期五，小梅买了这件外套，花了300元。11月29日星期日，小梅穿上新外套，和妈妈一起去文化公园看菊花。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "A", "Xiao Mei lebt in Guangzhou.",
     "小梅住在哪里？ A. 广州 · B. 北京 · C. 深圳", size=17.5, gap=0)
f.ex("A2", "单选", "A", "Am 15. Nov. sah sie das S16-Finale.",
     "11月15日，小梅看了什么？ A. 总决赛 · B. 期中考试 · C. 运动会", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Sie kaufte einen dicken Mantel.",
     "她买了什么？ A. 厚外套 · B. 书 · C. 帽子", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Sie ging mit ihrer Mutter die Chrysanthemen ansehen.",
     "她和谁一起去看菊花？ A. 爸爸 · B. 妈妈 · C. 老师", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Reihenfolge: Finale, dann Mantel, dann Chrysanthemen.",
     "这段话的顺序是什么？ A. 先看决赛，再买外套，再看菊花 · B. 先去看菊花，再看决赛 · C. 先买外套，再看决赛", size=17.5, gap=0)
f.ex("B1", "完成句子", "广州", "Xiao Mei lebt in Guangzhou.",
     "小梅住在___。", instr="Ergänzen", size=17.5, gap=0)
f.head("E　情景说话　Im Gespräch", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "BLG gewann das Finale mit 3:1.",
     "— 决赛谁赢了？ — BLG赢了，3比1。(A. BLG · B. GEN)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Prüf zuerst das Ventil, dann das Entlüftungsventil.",
     "— 暖气不热，怎么办？ — 先看___，再看排气阀。(A. 阀门 · B. 电影票)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Eine Vorhersage ist vorhergesagt, noch keine Tatsache.",
     "— 这条新闻说降温10℃，可信吗？ — 先看___，再看广告。(A. 预报 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Schreiben", 24, OLIVE, 5)
MODELO = ("这一周是冬天那一周。星期日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，我很高兴。"
          "星期一，北方开始供暖了，可是我住在广州，家里没有暖气，我加了一件厚外套。"
          "星期五是黑五，我在网上买了一件毛衣。星期日，我穿上新毛衣，和妈妈一起去文化公园看菊花。"
          "这一周，又忙又开心。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Schreiben — es gibt keine einzige richtige Antwort. Ein Modell mit {NCHARS} Zeichen folgt.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Offene Aufgabe — die Musterantwort steht oben in Abschnitt F ({NCHARS} Zeichen)",
     "写一写《冬天那一周》：决赛、供暖、黑五，这一周你做了什么？写 120~180 字。", instr="Schreiben", size=17.5, gap=0)
f.para("Mustertext: " + MODELO, 18.5, lh=1.3, split=False)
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
p.text(MX, 1358, "答案　Antworten — nach Seiten, mit einem Hinweis zu jeder Antwort", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Alle Hinweise auf Deutsch　✓ = die Schreibaufgabe", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Seite {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
