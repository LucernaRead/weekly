FINAL — 2026-w52-es-ru 独立校对 round4（round3 修复后整轮复校，2026-12-15，只读；8 cards + 双 PDF + text 全量）

## 四 SHA 复算（与派单/KIT 一致）
- text 62,264B d1702d4aecc7ce68b5f872e5f13e228545d2a1d232f1272fe1b55617c1fd4e29（与 round3 同值，内容文字未改）
- print 752,301B a82d993af7e8fa037722560bb0691a81abdd0249af05c3dd7c00b15aefc3551f
- web q80 565,995B dfd403720b978cf20a6b106e00373de5f0cb974029c31e5c412fdc285daff0d7
- ABSTRACT 600B 53256e8f4776e0d1e0169c057c47eff31bd6bac0f1202c3a0500272caca11cc6（俄语单行、无 ASCII 双引号、刊名/VOL.9/主题/150 题/A2–B2 齐）
- 8 页 1462.5×2025pt；pdftotext print=web 逐字节一致 63,155B。

## 修复点核（serif 西里尔词距）
- 8 cards 逐张目检：P5 «(Shopfully/YouGov; ищут идеи…»、«(OBS; ИИ на каком-либо…»，P6 «председательствует старейший»，P8 答案 88/91/128/129/135 词距正常。
- PDF 词框探针：Latin↔西里尔合并词 0（Tomás,Бильбао 类无）；round3 九个合并串全 0 命中；西里尔相邻词最小间隙 2.38pt（P8，10.12pt 字）。
- text/ABSTRACT SHA 与 round3 未变，修复只动渲染度量，内容文字未改属实。

## 整轮复校无误
- 8 cards：徽章对级/对位（138 徽章错配 0）、页脚 8/8 不压图框右缘不触边、无溢出/重叠/压页脚、图片与出处齐、VOL.9/VOL.10 不断行。
- 机械门自跑：occlusion 0 flags（阳性对照 OK，NEW vs core 0）；p8 compare CLEAN，noted 150=150，keydiff=[137,138]（译俄题设计如此）；freeze 新增 CJK 9（全 U+3000）、新增拉丁 203（重排西语碎片/家具）；boxtitle 47 titles/501 行 0 DEFECT；spill 38 boxes 0 SPILL；style rc=0（CJK 可见 0、P8 最小 10.12pt）；edge 8 页 0 TOUCH/0 NEAR；checks.py PASS。KIT 实测数与复测一致。
- 150 题编号连续，答案逐题对题面/原文复核（含税 400000−40000=360000、20%=72000、到手 328000；二奖税后 108000；176/350）。
- 怀疑类逐项：décimo 首释 «1/10 билета»（P1 注、145）及各处限定（每 décimo/税后/样本/五日内等）在位；presidir 主持义（P6 框 председательствует/председательства、金句 7）齐；缩写/短串限定无丢（8,6 %/56 %/−27 %/абсолютного большинства 在位）；俄语人称 вы 一致、无 ты 残留；box 标题齐；讲解不加核心外事实。
- text 首行裁定：首行 slug「# 2026-w52-es-ru」，紧随刊头块含 La Lucerna/VOL.9/EL GORDO·LAS CORTES·LA NAVIDAD 及俄语配对徽章——es 家族惯例，接受，非缺陷。
- 读者来信披露完整（示例/无真实来信/顺延 VOL.10，VOL.10 不断行）；TO-FILL 10 与核心逐字一致（diff 空）；29-N 宣告未完成、不印党派席位为正式结果（no imprime escaños… 在文）。
- 日期星期 date -d（Europe/Madrid）全对：El Gordo 周二 12-22 9:00 Teatro Real、新 Cortes 周三 12-23 10:00、Nochebuena 周四 24、Navidad 周五 25、San Silvestre 周日 27。

整轮零问题，FINAL。本轮未改构建文件，未 insert/commit/push。
