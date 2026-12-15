NOT FINAL — W52 nl-ru 独立校对 round 2（修复后整轮复校），2026-12-15。只读，未改版面/源码，未 insert/commit/push；本报告为唯一写入。

## 阻断问题（1）
### F1. text.md 头部英文导出桩未译，与 KIT「英文残留行已重导出」不符
- `2026-w52-nl-ru.text.md:1` `# De Lucerna · VOL.9 — 21–27 December 2026`（December 为英文月名；荷语 december／俄语 декабря）。
- `:3` `Edition … Dutch text with Russian explanations. Exported from the production source manuscript…`
- `:5` `Target: Dutch. Reader language: Russian (ru). Levels A2–B2. 150 exercises.`
- `:7` `Source manuscript export: headings, paragraphs and exercises in original order… Answers appended from the exercise registry.`
- 证据：同族 nl-it/nl-ja/nl-ko/nl-zh-cn 的 text 头部均为读者语；本版 KIT 称 text 英文桩（answer note/answers heading/page footer）已改俄语——该三处确已俄语（:1103/:1105/:1107、页脚 Страница N из 8），但头部四行漏改。text.md 是读者面正文（lint rule 9），须译俄语后重导出，text SHA 随之变更并更新 KIT 四 SHA，再整轮复校。
- `## Page P1…P8`（:9 等）为结构标记，与同族一致，不计缺陷。

## 已核无误（整轮）
- 真渲染：8 卡 + 8 SVG 逐张 md5 均异于 core-nl；双 PDF 8 页 1462.5×2025pt，pdftotext print==web 逐字节同（60,957B），俄语 НИДЕРЛАНДСКИЙ×9、汉字 0、西里尔 8,241；web pdffonts 含 Noto Sans/Serif CJK SC（俄语 serif 面）+ Newsreader/UnifrakturMaguntia 子集。
- 四 SHA 复算与派单/KIT 一致：text 60,458B 77473e29…a83d3；print 1,170,122B 7f3d2682…f880；web q80 758,551B 9966f837…1933；ABSTRACT 835B a1f12ffe…284d8（俄语单行、无 ASCII 双引号、VOL.9/A2–B2/150 题、人称 учите 与 вы 一致）。
- 修复点：P6 图表注「источник: NPO Radio 2, десятка от 7 декабря」来源+12-7 十强齐（卡面目检）；P7 金句 F1 四项齐（бенгальские огни/хлопушки/хлопушки на шнурке/маленькие фонтанчики）；读者园地「ни настоящих писем, ни лучших текстов со с. 8…обещание на VOL.10」+披露「Пример от редакции, а не настоящее письмо…опубликуем в VOL.10!」，VOL.10 不断行；每周词「диджеи неделю ведут эфир ради благотворительности」dj/一周/慈善齐；KIT 为本版实测（登记表 scratch 复跑 TOTAL 150、A2 47/B1 71/B2 32、页分布 10/18/18/18/18/18/12/38 与 KIT 同）。
- 荷语冻结/题量：题号 1–150 连续；freeze diff 新增 CJK 9（全 U+3000）、新增 Latin 181（run 切分碎片）；p8 compare CLEAN 150=150、keydiff=[137,138]（150 写作键差异见 KIT 登记表 [137,138,150]）；TO-FILL 9（text/PDF 同，T1–T7 分布与 KIT 同）。
- 机械门自跑：occlusion_audit selftest OK、0 flags、NEW vs core 0；boxtitle_check 25 titles/301 body lines、0 DEFECT/0 OBSERVE；spill_sweep 26 boxes、0 SPILL/72 OBSERVE。
- 俄语逐行对荷语（讲解/桥接/家具/band sub/指令/答案注/金句/ABSTRACT）：除 F1 外无误译、丢限定、添核心外事实；缩写 NK/ЧМ/Подл./дек. 语境可解；人称全版 вы（ты/тебя/твой 0 次，命令式复数一致）。
- 日期星期 date -d（Europe/Amsterdam）复核：12-21 Mon、12-24 Thu（Glazen Huis 20:00 闭）、12-25 Fri 00:00 Top 2000 起、12-26 Sat、12-27 Sun、12-28 Mon、12-31 Thu、1-3 Sun、1-4 Mon、1-8 Fri、2-28 Sun，及 12-7/14 Mon、12-15 Tue 全对。
- 8 卡逐版目检：badge/页脚不压图框、右缘不触边、band sub 不压标题、图与图注相符；西里尔词距抽测 P1「поднялась на」墨迹间隙 4px（正常空格，非塌陷）。

## 结论
NOT FINAL。仅 F1 一处（text 头部英文桩）；修复后 text SHA 变更，须整轮复校。
