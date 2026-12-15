FINAL — W52 nl-ru 独立校对 round 3（头部修复后整轮复校），2026-12-15。只读，未改版面/源码，未 insert/commit/push；本报告为唯一写入。

## 四 SHA 复算（与派单/KIT 一致）
- text 62,690B 46975cb6a462546290e5a4b40f4c82e197563d173ad728a204d403e7e12bb880
- print 1,170,122B 7f3d2682ca88ef79c79b534701b8ebace78862cbafbb6a4fad972350cd53f880
- web q80 758,551B 9966f83793cb4352fa3c2ecf736fcc35cbf940a276a00be2edbdb7a656cb1933
- ABSTRACT 835B a1f12ffeca98570e39c7d6bd2a50f7729ed97af0494d5d473f4afaee578284d8（俄语单行、无 ASCII 双引号、VOL.9/A2–B2/150 题、учите 与 вы 一致）

## 头部修复核验
- text:1 首行「# De Lucerna · VOL.9 — От «Стеклянного дома» к Top 2000 (21–27 декабря 2026)」刊名/VOL.9/主题/日期齐；:3/:5/:7 全俄语（目标语/读者语/A2–B2/150 题/导出说明）。
- EXERCISE 标签已俄语：УПРАЖНЕНИЕ×150、EXERCISE×0；题号 1–150 连续，答案 1–150 连续。
- 全 text 英文残留扫描：仅结构标记 ## Page P1–P8、专名 The Doors / Christmas Village；December 均为荷语 december；汉字 0、西里尔 8,914。

## 整轮已核无误
- 真渲染：8 卡 + 8 SVG 逐张均异于 core-nl；双 PDF 8 页 1462.5×2025pt，pdftotext print==web 逐字节同（60,957B），НИДЕРЛАНДСКИЙ×9、汉字 0；web pdffonts 含 Noto Sans/Serif CJK SC + Newsreader/UnifrakturMaguntia 子集。
- P6 图表注「источник: NPO Radio 2, десятка от 7 декабря」来源+12-7 十强齐，数值 Jolene +88/Avond +2/Black +1/Roller Coaster −2 与正文/答案 83–87 验算同（88+2=90）。
- P7 金句四项齐（бенгальские огни/хлопушки/хлопушки на шнурке/маленькие фонтанчики），荷语金句逐字出自 P1–P6；读者园地「ни настоящих писем, ни лучших текстов со с. 8…обещание на VOL.10」+披露「Пример от редакции, а не настоящее письмо…опубликуем в VOL.10!」，VOL.10 不断行；每周词「диджеи неделю ведут эфир ради благотворительности」dj/一周/慈善限定齐。
- KIT 实测：scratch 复跑 dump_reg TOTAL 150、A2 47/B1 71/B2 32、页分布 10/18/18/18/18/18/12/38、题型 64/45/13/8/8/7/4/1、范文 92 词，与 KIT 同。
- 荷语冻结：freeze diff 新增 CJK 9（全 U+3000）、新增 Latin 181（run 切分碎片）；p8 compare CLEAN 150=150、keydiff=[137,138]；TO-FILL 9（T1–T7 分布与 KIT 同，text/PDF 同）。
- 机械门自跑：occlusion_audit selftest OK、0 flags、NEW vs core 0；boxtitle_check 25 titles/301 body lines、0 DEFECT/0 OBSERVE；spill_sweep 26 boxes、0 SPILL/72 OBSERVE。
- 俄语逐行对荷语（讲解/桥接/家具/band sub/指令/答案注/金句/ABSTRACT）：无误译、丢限定、添核心外事实；缩写 NK/ЧМ/Подл./дек. 语境可解；人称全版 вы（ты/тебя/твой 0 次，命令式复数一致）。
- 日期星期 date -d（Europe/Amsterdam）：12-7/14/21 Mon、12-15 Tue、12-18 Fri、12-19 Sat、12-20 Sun、12-24 Thu（Glazen Huis 20:00 闭）、12-25 Fri 00:00 Top 2000 起、12-26 Sat、12-27 Sun、12-28 Mon、12-31 Thu、1-3 Sun、1-4 Mon、1-8 Fri、2-28 Sun 全对。
- 8 卡逐版目检：badge/页脚不压图、右缘不触边、band sub 不压标题、图与图注相符；西里尔词距裁图放大核（P1「поднялась на」、P8「жарка за столом」「Бенгальские огни」）空格窄但可见、非塌陷。

## 结论
FINAL。整轮零问题。
