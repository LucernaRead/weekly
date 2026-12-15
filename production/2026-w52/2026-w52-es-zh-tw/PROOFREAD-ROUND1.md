# PROOFREAD-ROUND1 — 2026-w52-es-zh-tw（独立校对 round1）

**Verdict: NOT FINAL**（问题 4 组，见下；机械门全绿，西语正文冻结无误）

## 四 SHA 复算（与构建方/KIT 一致）
- text `a0308b18e0c4b77bafe7ab5368cb97b680e66d83d6fb208745779de1ec13876a` 53,519 B
- print `a826eb5c7897722b54a2f223dbbd0d1897ede8073ac6efad2ba1f9e246da1db6` 2,518,142 B
- web q80 `e4cc6cb4053fac7d72db37c20b07ee348238bb4df5af6822519f7a6ab7b8b1b5` 850,142 B
- ABSTRACT `83901814da2ed082a10086894d9ff2bbdbc053d3ceea06a3d02f3e55af8e1440` 358 B（繁中单行、无 ASCII 双引号、含 VOL.9/A2–B2/150 题/刊期）

## 问题（逐条）
1. **décimo 限定丢失/误译（繁中层）**：P1 講解「el décimo 彩票（十分之一張）」——décimo 是完整彩券（billete）的十分之一**份額**，非「十分之一張」。下游多处只写「每張/一張彩票」无限定，读者可误读为整張彩券（頭獎整張為 400 萬）：P1 LOS PREMIOS「頭獎每張40萬歐元」（二獎12.5萬、三獎5萬亦无每份限定）、EL SORTEO「每張20歐元」；P7 金句「頭獎每張彩票40萬歐元」「頭獎40萬歐元，扣稅後實領32.8萬歐元」（无 por décimo）；P8 答案 3「頭獎每張40萬歐元」、4「一張彩票20歐元」、87「每張免稅額40,000歐元」、145「一張彩票」、146「20歐元一張」。应统一为「每張 décimo（十分之一份額）」类表述。西语正文不动，只改繁中层。
2. **And-you 短串丢限定**：P3、P5 繁中「寫兩句寄來」丢西语原文的 en español（P2、P4 保留「用西班牙語寫兩句」，不一致）；P2 繁中丢「las mejores salen en la página 7, «Cartas de los lectores»」的读者刊登承诺。P3 PARA SEGUIR 繁中亦丢「Escribe tus tres palabras y envíalas a la redacción」。
3. **presidir 表述含混**：P6 程序框「176 — votos para presidir en primera votación（主席第一輪投票需176票）」可读作「主席的第一輪投票」；应如 P7 金句译法「第一輪當選主席需要176票」。注：mesa de edad「年齡主席團主持開場」、答案 90「由最年長議員主持」的主持义正确，无误。
4. **CJK 断行接缝**：P2 EN CASA「（三王節／：禮物與圓環蛋糕）」冒号落行首；P5 OTRAS CIFRAS 两处右括号孤行/「配／件）」断词。需调断行（kinsoku）。

## 已核无误
- 8 张卡逐张目检：徽章/页脚配对「正文西班牙語　講解繁體中文」+「第{n}頁／共8頁」逐页齐，VOL.9/VOL.10（P7 预告、读者信承诺）无断行错误，无溢出/重叠/压页脚，图片与出处齐（P1 Teatro Real 版画、P3 bombo、P5 摄影机、P7 祈祷书、P8 天鹅钢笔，线描均标注非照片），TC 字形（講解/週報/體育/練習）正确，无简体字混入，pdffonts 为 Noto Serif/Sans CJK TC + Newsreader + UnifrakturMaguntia（web 为 Lucerna*TC 子集）。
- 繁中讲解层台湾用语原生（社群網路/影集/實體店/當機/號碼布/休賽期），译注词均真出正文；简繁未互译痕迹。
- freeze diff 复测：新增 CJK 1,178（繁中层），新增 Latin 16 串为讲解层引西语词与 P8 简析前缀，正文冻结。
- 机械门重跑：occlusion 0 flags（阳性对照 OK）、boxtitle 47/480 0 DEFECT、spill 38 框 0 SPILL、edge scan 8 页 0 TOUCH/NEAR、style 徽章 138（A2 42/B1 71/B2 25）错配 0、P8 最小字 10.12pt；pdftotext print/web 各 53,922 B 逐字节一致；两 PDF 均 8 页。
- p8 compare：core/edition 各 150，CLEAN，missing=[]、extra=0、keydiff=[137,138]（翻译题繁中键，预期）；150 题 A2 48/B1 74/B2 28，编号连续，答案逐题复核（含 400,000 扣税实领 328,000、176=350 绝对多数、70/30、二奖实领 108,000）无误，P8 note-set 与核心相等，范文 89 词在 80–100 内。
- TO-FILL 10 处与 core-es 逐字一致（含 P4 裸 [TO-FILL] 1 处）；29-N 未印正式席位，P6 明示 12-14 截稿宣告未完成、无党派席位数字；El Gordo 12-22、新国会 12-23 构成、星期经 date -d 全核（12-21 周一至 12-27 周日、12-28/31、1-5/6、2027-3-22 均对）。
- text.md 首行「# La Lucerna　西班牙語週報 VOL.9」+ 8 个版面标题齐；读者角披露完整（P7 Marta 示例信标注编辑部所写、截稿无真实来信、承诺顺延 VOL.10）；KIT 实测数（题量/分级/门结果/SHA/字节）全对。

修复 1–4 后整期重渲染，再做一轮全量独立校对。
