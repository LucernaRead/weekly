NOT FINAL — 2026-w52-es-ru 独立校对 round3（2026-12-15，8 cards + print/web PDF + text 全量核，只读）

## 问题（1 类）

1. **俄语 serif 层词距塌陷（字体度量）**：serif 俄语（各版数字框/注框、P8 答案简析）落在 `Noto Serif CJK SC`（svglib serif 分支：Newsreader 无西里尔 → Noto Serif CJK SC），未按 core-ru 同级走 Noto Serif（Cyrillic）度量；渲染字宽大于 PIL 度量，词间空格被吃至近零。卡图放大实见：P5 «(Shopfully/YouGov;ищут идеи…»、«(OBS;ИИ на каком-либо…»（源文有空格）；P6 «председательствует старейший» 间隙近零；P8 答案 88 «Удерживают72 000»、91 «декабряпровозглашение»、128 «рассматриваютдаритьподержанный подарок»、129 «Tomásв понедельник»、135 «глаголвторым»。PDF 词框亦检出合并词（P6 председательствуетстарейший、P8 Учредительноезаседание / удержанныйналог），P8 西里尔词距最小约 1.5pt（10.12pt 字），远窄于 sans 层。须 serif 西里尔改 Noto Serif 度量（与核心同级）后整期重渲、再整轮复校。

## 已核无误（其余全项）

- 四 SHA/字节复算与派单/KIT 一致：text d1702d4aecc7ce68b5f872e5f13e228545d2a1d232f1272fe1b55617c1fd4e29 62,264B（首行 slug，紧随报头块 La Lucerna/VOL.9/EL GORDO·LAS CORTES·LA NAVIDAD 齐）；print 910bf2e563ec98062d72685c310a40df27d66a311bce9fa0c9304cb31ac3ed31 783,758B；web q80 27bc4bda9f1374577f3b77050671ccafed99ad077f5af1c43aed9d3dbff6f07e 547,293B；ABSTRACT 53256e8f4776e0d1e0169c057c47eff31bd6bac0f1202c3a0500272caca11cc6 600B（俄语单行、无 ASCII 双引号、含刊名/VOL.9/主题/150 题/A2–B2）。8 SVG SHA 与 KIT 一致。8 页，两 PDF 1462.5×2025pt，pdftotext print=web 逐字节一致 63,055B。
- 8 cards 逐张目检：徽章对图/对级（138 徽章错配 0）、页脚 8/8、VOL.9/VOL.10 无断行、框边不贴边、无溢出/重叠/压页脚，图片与出处齐（除上条词距）。
- 西语冻结、俄语讲解原生：freeze diff 新增 CJK 9（全 U+3000）、新增拉丁 203（重排西语碎片/家具）；p8 compare CLEAN、noted 150=150、keydiff=[137,138]（译俄题设计如此）；150 题编号连续，A2 48/B1 74/B2 28，范文 89 词，答案逐题复核（含税 400000−40000=360000、20%=72000、到手 328000、二奖税后 108000）。
- R2 五项 + 同类扫逐项核源在位：金句 7 主持+首轮+176/350、金句 4 de Navidad+首映、金句 8 税后限定；B2 桥注 также + es probable que/quizá + сослагательное 辖域；答案 79（>54% 2025）/118/128（рассматривают дарить）/67（средний）/21（обращение）限定齐，余答案税后/每 décimo（3/87）/样本（65/80/82）/五日内（92）/最后上课日（13）限定齐；读者园地截稿/示例/顺延 VOL.10 齐；P5 PARA SEGUIR 每件价+总价、西语剧+西语字幕齐；口号四处统一 «Делиться даёт нам жизнь»（P1 横幅/P7 金句/P8 114/137）；132 标题 «Два города, одно Рождество»；décimo 首释 1/10 билета（P1 注、145），presidir 主持义（P6 框、金句 7）齐；And-you/预告短串限定无丢（P4 PARA SEGUIR 无俄注为核心继承，核心亦无）。
- TO-FILL 10 逐字与核心/KIT 清单一致；29-N 宣告未完成、不印党派席位为正式结果（no imprime escaños… 在文）；El Gordo 周二 12-22、新 Cortes 周三 12-23 10:00，日期星期 date -d（Europe/Madrid）全对；读者角披露完整、人称（вы）一致；text.md box 标题齐（boxtitle 47 titles/501 行 0 DEFECT）。
- 机械门自跑：occlusion 0 flags（阳性对照 OK，NEW vs core 0）；spill 38 boxes 0 SPILL；style rc=0（纸色、徽章 138 错配 0、CJK 可见 0、P8 最小 10.12pt）；pdf_edge_scan 8 页 0 TOUCH/0 NEAR；checks.py PASS。KIT 实测数（题量/级别/流程端点/门禁/压缩 diff）与复测一致。

修复上条后须整轮复校至零问题方可 FINAL。本轮未改构建文件，未 insert/commit/push。
