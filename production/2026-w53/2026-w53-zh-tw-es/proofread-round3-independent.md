FINAL

# W53 zh-tw-es 独立校对 round 3（繁體中文目标 × 西班牙语读者，VOL.10，2026-12-28–2027-01-03）

全量复校（不抽查）：8 版全部可见文本逐版精读、150 答案逐题对题面/原文/图表复核、事实日期星期 `date -d` 新查、8 卡逐版看图（含 P1 报头 zoom 裁图、P7 VOL.11 预告行、P8 答案区）、机械门自跑（scratch 副本重跑构建）。round 2 的 3 条问题已按裁定修复且零残留；ambiguity A–D 与 FIX-LOG 裁定记录一致（byline `，2026年` 三处、wage-renaming 2025 读法、film length 106、`20場指標晚會`，页面未改），不重报。本轮零问题，故 FINAL（TO-FILL 24 为到期填项，见下）。

## round 2 三条 fix 逐项核

1. P1 Notas「Hong Kong celebra los premios Ultimate Song Chart, con My Favourite Song votada en directo por el público.」在位（折行两行，框内不溢出）；P8 注 122「122. C — My Favourite Song, votada en directo.」在位单行。旧文「votados en directo por el público」「Premios votados en directo」在构建源、SVG 文本节点、`.text.md` 零残留。与 P5 讲解、注 66 一致。
2. P3 Notas「El de Hong Kong es en el puerto: 15 minutos desde 23 embarcaciones en total, gabarras con pontones, a lo largo de 1,3 km, con ocho puntos recomendados para mirarlo desde la orilla.」在位（小数逗号 1,3 km 正确，框内五行为止不溢出）；旧文「Hong Kong es en el puerto」「desde ocho puntos recomendados」零残留。
3. 「Pedir cuatro días de permiso hace diez días libres.」四处逐处在位：P7 金句西语行（带 (p. 2)，单行）、P8 注 11、132、148（各单行）；`.text.md` 计 4 处。旧文「Cuatro días libres hacen diez」零残留。与注 25、P2 讲解一致。
- fix 未引入溢出/重叠：occlusion/boxtitle/spill/edge 全门零标记（下），8 卡目检 P1/P3 讲解框、P7 金句行、P8 注行均完整在框内。渲染锁途中被回收一事已记 FIX-LOG；成品完整性由本轮独立重跑各门 + scratch 重建 SVG 与版目录 8/8 逐字节一致确认。

## 全量精读与复核

- 繁體冻结层：freeze diff --strict-cjk 新增 CJK 恰 36 字，全为西/班/牙/語（8 页页脚 + P1 副行「西班牙語講解」家具，KIT Exceptions 已裁定），无其他新增；正文/题干与 core-zh-tw 逐字一致，未译成西语、无简体残留（checks.py SIMP_ONLY_HITS []）。
- 西班牙语讲解层全西语（专名/拼音/场馆英文名除外）：语法、重音、性数配合逐处核无误；注释词均真实出现在正文；限定半句保留（「戰績排名以聯盟官方公告為準」「個別項目以公告狀態為準，未定案者不與已核定項目混寫」「首週票房有公布才寫」各 1 处，ABSTRACT「por encima de 30.000 NT$」）；数字千分位点/小数逗号正确（30.900 NT$、17.280、1.400、10.892、4,745 por ciento、2,61 millones、1,3 km；答案键内 30,900/1,400/1.3 为冻结键面，注文西语写法正确）。
- CJK：pdffonts print 仅 NotoSerif/SansCJKtc、web 仅 LucernaNoto*TC 子集（+ Newsreader/UnifrakturMaguntia/DejaVuSans-Bold），无 SC/JP 面，全部 emb/sub/uni；卡上错字形抽查（體/週/雙/連/曙/叱咤/躉船等）均为 TC 字形；kinsoku 按视觉行重构扫描全书 0（行首禁则、行末孤开括号、纯标点行均无；P7「做第二件。自己造一句：先 ___ ，再 ___ 。」为单行，节点坐标核实非行首逗号）；CJK↔Latin 节点内黏连 0，卡上交界空格正常。
- 150 答案逐题复核全对（含 999−360=639、13分14秒=794秒、30.900−29.500=1.400、30.900−20.008=10.892、360秒=6分钟、106分=1时46分、10−3=7、12/28→1/22=25天、12/30→1/3=4天、12/31→1/3=3天、范文 136 字在 120–180 内）；编号 1–150 连续（分版 10/18/18/18/18/18/12/38，A2 44/B1 74/B2 32），目录/跨版引用（詳見第2版、第3版到第5版）、页码 Página N de 8、级别徽章（style_check 138 徽章无 mismatch）逐处无误；P8 note-set equality：p8 compare CLEAN，150/150 noted，missing=[]，extra=0，keydiff=[]。
- 日期星期 `date -d` Asia/Taipei 新查全核：12/25 五、12/28 一、12/30 三、12/31 四、1/1 五、1/2 六、1/3 日、1/4 一、1/5 二、1/21 四、1/22 五、1/24 日、2/4 四、2/10 三、2/25 四、3/27 六，与正文一致。事实与趋势文件/core 一致（双城烟火秒数、23 艘、八观赏位、北捷 42 小时、曙光时刻、叱咤即場投票、五月天 162 场/106 分、学测日程、最低工資 29,500→30,900 等），未见新事实错误。
- 8 卡逐版看图：无溢出/重叠/压页脚；图注与图相符（P2 海邊日出资料照片 CC0、P3 约 1920 年维港旧照公版、P4 骑马篮球公版、P5/P8 笔记 CC0、P7 旧书 CC0）；P1 masthead 顶行/徽章/日期串 zoom 裁图无碰撞；P7「La próxima semana (VOL.11)」预告不破行。

## 机械门（自跑，scratch=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-zh-tw-es-r3/）

- scratch 副本 `run.py`：TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE；重建 8 SVG 与版目录逐字节一致。`checks.py` PASS（8 金句各恰 2 次、SIMP_ONLY_HITS []、P4/P6 图表几何精确）。
- occlusion_audit svg：0 flags（阳性对照 selftest fired，六类齐）。
- boxtitle_check：46 titles，0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep：46 boxes，0 SPILL（152 OBSERVE）。
- style_check rc=0，徽章 138 无 mismatch；pdf_edge_scan 8 页 0 TOUCH / 0 NEAR。
- freeze diff --strict-cjk：新增 CJK 恰 36（西班牙語家具，见上）。
- p8 compare 对 core-zh-tw：CLEAN，keydiff=[]（见上）。
- pdftotext -layout print vs web：各 105,850 B，逐字节一致；两 PDF 均 8 页 1462.5×2025 pts。
- `.text.md` 内部语义 grep 全套 = 0（standalone serif/sans、hex 色值、字体名、build-log/registry、`saved,`/`exercises so far`/`TOTAL exercises`/`MODEL words`、flow tags 含 P*-col*、wrap 字面量、SOP/proofread/lint/scratch）；cloze 题干 `___` 共 62、dialogue 题干 6、金句出处 (p. 1)–(p. 6) 共 8 条、TOC Página 1–8 齐全。
- ABSTRACT：西语单行，框架句「150 ejercicios hechos a partir de los temas de esta semana」在位，限定语「por encima de 30.000 NT$」保留。
- TO-FILL 24 与 KIT 清单一致：P1×2、P2×2、P3×1 [2027-01-01]、P4×13（[2027-01-03] 周末比分 + [2026-12-27] W52 补报）、P5×6（[2027-01-01] 得奖 + [2027-01-03] 票房），与核心同页同日期，未预填（10 处在折行中拆分显示，标记完整）。

## 四 SHA 复核（自算，与声称及 KIT 一致）

- text `2026-w53-zh-tw-es.text.md` 94d67d66aee92eb55abe2b6fbf4b5800fedf508c83171bdee0924bd2e4925ed6，50,647 B ✓
- print `Lucerna-VOL10-zh-tw-es.pdf` 7069e6d428df940fff29c59850b3b6afc352ae41413177dd9bd8d5adc405a491，1,198,210 B ✓
- web `Lucerna-VOL10-zh-tw-es-web.pdf` 5c2a1ab3104d1bfe9512305879148fd394919db28d1cefb3708b2bc197a083a4，962,418 B ✓
- ABSTRACT `ABSTRACT.txt` 1a3cc1cf9d91f227763164443cc46afb01ffe321ada9b735199fd72da23f8f59，606 B ✓（未动）

结论：FINAL，零问题。TO-FILL 24 待到期日（2026-12-27 / 2027-01-01 / 2027-01-03）填实，填后按 SOP 再走一轮。未改任何生产文件、未发布；QC 裁图在 /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-zh-tw-es-r3/qc/。
