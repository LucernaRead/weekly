# 校对报告 — La Lucerna · VOL.7 · 西班牙语周报 × 荷兰语读者版（2026-W50）· 第四轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-nl/` — fix1 成品：print PDF `La-Lucerna-VOL7-es-nl.pdf`（2,095,991 B，SHA-256 `4c7f85d38cc9847991764c5707da2024d7edd3f0726240442e0ed2addd78a0e0`）、web PDF `La-Lucerna-VOL7-es-nl-web.pdf`（401,097 B，SHA-256 `aa7f4d2eab3bd3c6f78f5e79fef85fe928d708b536c79010dce210a912d77bcb`）、文本导出 `2026-w50-es-nl.text.md`（47,546 B，SHA-256 `8932a5cc388ed93d1f220f6ad7bb70e48657d82756b6f0403c74de4da0a4086d`）、`registry.json`（SHA-256 `f4df1a4ccb159d6915ff32e541de37405a151ceda83346598dd10187de6ec5af`）、8 页 SVG `svg/`、8 张渲染卡 `cards/*.png`、`ABSTRACT.txt`。三者哈希与尺寸与任务书逐字一致（`sha256sum` 实测）。
- **校对员**：独立校对员（第 4 轮，与构建者无关），本轮只认渲染成品；第 1–3 轮报告与构建者 KIT / FIX1-LOG 仅作问题清单参考，全部结论逐项独立重做、不轻信。
- **校对日期**：2026-12-01（UTC 12:00–18:00 前后）
- **依据**：SOP 全文（本地版 commit 1462daca；§8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）；核心 KIT 与核心第 4 轮校对（定稿）仅作交叉参考，不作证据。
- **结论：定稿（填数前）。本轮全量校对发现 0 个新问题。** 第 3 轮的 2 个缺陷 D1/D2 已由 fix1 修正，本轮四层复核确认落地；150 题逐题重推全对；日期星期全对；事实本轮新鲜外部核实无误（见 §四.7）；8 版目检无溢出/重叠/压页脚；全部机械门禁独立重跑通过。已知裁决项 D3 / BREVES / N1（见 §七）按任务书不列为本版问题、不阻定稿，留待填数轮/核心侧处理；22 处 TO-FILL 诚实占位，填数后须按 SOP §8 再做完整一轮全量校对。

---

## 一、问题清单

**本轮新发现问题：0 个。**

### D1/D2 复核（第 3 轮缺陷，fix1 已修——本轮确认修复落地，不再列为问题）

| 项 | 第 3 轮缺陷 | fix1 改法 | 本轮复核（四重） |
|---|---|---|---|
| D1 | P1 第 4 栏 `Vijf aandachtspunten　Om de week te begrijpen` 出框 +25.3 px | 去 `Om … te` → `De week begrijpen`，19pt 不变 | ① `boxtitle_check.py` 本轮重跑：该串无 flag，全版 0 DEFECT；② 渲染像素复核（`pixel_check.py`）：y 660–720 波段 x>1862 深色墨点 **0 个**，米色最远 x=1861；③ 裁图目检（`d1-crop.png`）：`De week begrijpen` 全在米色框内，右缘留白清晰；④ `.text.md` 旧串 0 命中、新串 1 命中 |
| D2 | P1 第 4 栏 `EN ESTA EDICIÓN　In dit nummer` 出框 +21.7 px | 去 `In ` + 降 1pt → `Dit nummer` 23pt | ① boxtitle 本轮重跑：该串无 flag；② 像素复核：y 1330–1375 波段 x>1862 深色墨点 **0 个**，米色最远 x=1861；③ 裁图目检（`d2-crop.png`）：`Dit nummer` 全在框内；④ `.text.md` 旧串 0 命中、新串 1 命中 |

### 观察项（非缺陷，不阻塞）

- **O1（措辞观察）**：P1 通栏标题荷兰语副题印 `TELWEEK　UITSLAG VOLGT NOG`。`TELWEEK` 不是标准荷兰语词（应为 `telweek` 的生造复合，意为“计票周”），但与 `UITSLAG VOLGT NOG`（结果尚未公布）并列时含义可解，无题依赖、无歧义。本轮不列为问题，提请协调员在填数轮顺带改为 `DEZE WEEK` 或删去该词。
- **O2（版式观察，沿用前轮定性）**：P2/P3/P5/P6/P7 中部留白带仍在；SOP 未规定版面填满率，前轮已定性为不阻塞的版式观察，未改，不计入问题。
- **O3（图表观察，沿用前轮定性）**：P6 两图柱长非严格按比例（示意长度），但每柱均带数字标注，读图题按标注数字作答，不构成错误，不列为问题。

---

## 二、机械门禁复跑结果（本轮独立复跑，非轻信 KIT 或前任日志）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| 文件哈希与任务给定值核对 | 通过：print / web / `.text.md` / `registry.json` 四者 SHA-256 与任务书逐字一致；尺寸 2,095,991 / 401,097 / 47,546 B 一致 | `sha256sum` 实测 |
| `tools/freeze.py baseline`（核心构建复现） | 通过：**8/8 SVG 逐字节一致**，rc=0；核心 SVG 运行前后重哈希无改动 | `freeze-baseline.log`（P1 `d08289a1…`、P4 `8aa48ae3…` 与核心 FIX1-LOG 一致） |
| `tools/freeze.py diff`（对照当前核心 SVG） | exit 0；新增 CJK 字符 **8**，全部为全角空格 U+3000（家具分隔符）；新增 Latin 字符串 **447**（荷兰语讲解层，预期内）；P1–P7 **0 条 ≥40 字符的删除串**（无正文丢失）；P8 的 9 条长 Latin 删除串逐条核对，均为答案行注语切分残片，句子本身全部保留在本版 P8 中（见 §四注） | `freeze.json`、`freeze.log` |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8-extract.json` |
| `tools/p8.py compare`（对照当前核心 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题，键本身即荷兰语句子，属工具说明的 informational 情形） | `p8-compare.json` |
| P8 印版答案 vs 注册表 | 通过：150 条键中 **149 条逐字一致**；唯一差异为 Q150（印版 `✓`，注册表 `(Open vraag; modeltekst hieronder)`——写作为开放题，属预期差异）；注册表总数 150，编号 1–150 连续；级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；题型 Meerkeuze 51、Zinnen aanvullen 47、Gatentekst 13、Woorden combineren 12、Juist of onjuist 9、Zinnen vormen 7、Zinnen omvormen 6、Vertalen 4、Schrijven 1——全部与 KIT 一致 | `registry.json` 实测 |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags**，rc=0 | `occlusion.json` |
| `tools/boxtitle_check.py` | 通过：27 titles、271 body lines、**0 DEFECT**、1 OBSERVE（P2 `EL PUENTE, COMUNIDAD A COMUNIDAD` +102.5 px，核心同款继承，即已知项 N1，见 §七）；D1/D2 两串无 flag | `boxtitle.log`、`boxtitle/2026-w50-es-nl.json` |
| `tools/spill_sweep.py` | **1 SPILL**（其余 79 OBSERVE）：P1 `BREVES` 末行 `Muñoz Machado? (Página 3)`，框底 2290、基线 2300.4、+10.40 px——即已知项 BREVES（见 §七）。本轮独立核实：核心 P1 SVG 同坐标同文（`y=2300.4`，逐字节同值），属核心侧既有紧排版；裁图目检（`breves-crop.png`）字形完整可读，无遮挡、无裁切、无压线，仅末行贴框底边。按任务书裁决，不列为本版问题、不阻定稿 | `spill.log`、`spill/2026-w50-es-nl.json` |
| print/web PDF `pdftotext` | 通过：均为 **107,847 字节**，`cmp` 逐字节一致；均为 8 页，1462.5 × 2025 pt；TO-FILL 各 22 处 | `print.txt`、`web.txt` |
| P8 答案最小字号（PyMuPDF） | 通过：实测 **10.125 pt**（P8 391 个 span 的最小值；0 个 span < 9.75 pt），高于 SOP §1.1 下限 9.75 pt，与 KIT 一致 | 实测（venv PyMuPDF） |
| `.text.md` vs PDF 文字层逐行对照 | 通过：token 多重集比对，差异仅为导出/提取的版式 artifact（见 §八）；无实质内容缺失 | `text_compare.py`、`text_compare2.py` |
| TO-FILL 残留 | **22 处**，SVG / `.text.md` / print 文字层 / web 文字层四处一致；分布 P1 7、P4 3、P6 12；无预写比分/席位/得票 | grep 计数 |
| `.text.md` CJK 检查 | 通过：CJK 表意/音节字符 **0 个**，仅 102 个全角空格 U+3000（家具分隔符）；标题行已为正确 slug `# 2026-w50-es-nl`；1,933 行 | 实测 |
| `ABSTRACT.txt` | 通过：一行荷兰语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、brugweek、El Gordo、La Liga 第 16 轮、Champions、GTA VI）、150 题与 A2–B2 分级；SHA `e0eb11f2…c6c5` 与 KIT §9 一致 | 实测 |
| C-1 / Q75 落地 | 通过（见 §三） | — |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-nl-round4/`（本轮全部输出）。注：`run_gates_fix1.sh` 原版有参数/heredoc 缺陷（见 FIX1-LOG.md），本轮未复用该脚本，全部按各工具 `--help` 所示关键字参数直接跑共享工具。

---

## 三、重点核查：C-1 同步与 Q75（任务指定，三侧逐一核实）

### 3.1 C-1「del 15 al 17」（国王杯 1/16 决赛漏 12 月 15 日，核心 fix1）

| 核验侧 | 结果 |
|---|---|
| print PDF 文字层 | ✓ `del 15 al 17` 1 次（P4 连续句）；`del 15 al` 2 次（P1 换行拆分 + P4）；旧串 `el 16 y el 17` **0 命中** |
| web PDF 文字层 | ✓ 同 print（文字层逐字节一致） |
| `.text.md` | ✓ 同上 |
| SVG（印刷源） | ✓ P4 `del 15 al 17 de diciembre` 连续 1 次；P1 因换行拆为 `del 15 al` + `17.`（与核心 fix1 本身一致）；其余 6 页 0 命中；旧串全版 0 命中 |
| 构建源码 | ✓ `content12.py:145`（P1）与 `content34.py:126`（P4）均已为新串（源码只读 grep 核查，未 import——任务禁令） |

外部核实（本轮新查）：RFEF 官网赛程「28 支晋级队 + 4 支超级杯球队进入 1/16 决赛，于 12 月 15 至 17 日举行」；Eurosport「dieciseisavos 12 月 15、16、17 日，已含四支 Supercopa 球队」；`date`（Europe/Madrid）：12-15 周二、12-16 周三、12-17 周四。**C-1 落地通过。**

### 3.2 Q75 `jugar`（第 1 轮 F1 的闭环）

| 核验处 | 结果 |
|---|---|
| P8 SVG | ✓ 印 `75. jugar — dejar de + infinitief`；`jugando` 0 命中 |
| print/web PDF 文字层 | ✓ `jugar` 4 次；`jugando` 0 命中 |
| `.text.md` | ✓ `75. jugar — dejar de + infinitief`；`jugando` 0 命中 |
| `registry.json` | ✓ 第 75 条 `key: "jugar"`；全文件 `jugando` 0 命中 |
| 构建源码 | ✓ `content*.py` 中 `jugando` 0 命中（只读 grep） |
| 题头桥接句 | ✓ P5 C 组题头下紧贴一行 `Let op: na dejar de volgt de infinitief.`（P5 卡片目检：印在题头正下方、Q75 上方，读者可见） |
| P5 正文原句 | ✓ `la gente no deja de jugar con él` 与新键一致；Q76–Q78（`estudiando`／`cantando`／`viajando`，`estar + 动名词`）仍正确 |

**Q75 修复闭环通过。**

---

## 四、本轮全量校对覆盖与结果（SOP §8，从头全量；除 §七已知裁决项外发现 0 个新问题）

### 4.1 全部 150 题答案逐题重推（逐题重推，非机械比对）

150/150 正确（重推结论与 P8 印版答案、注册表三方一致；Q150 为开放写作题，范文 99 词——本轮从 P8 SVG 印版重建数词复核为 99，与 KIT 一致）。逐题记录（题号：重推结论）：

- P1（1–10）：1. `7` ✓（4–7 日）2. `23` ✓ 3. `16` ✓ 4. `22` ✓ 5. `350` ✓ 6. `176` ✓ 7. C ✓ 8. B ✓ 9. A ✓ 10. B ✓。
- P2（11–28）：11. `7` ✓ 12. `8` ✓ 13. `3` ✓ 14. `31` ✓ 15. `diciembre` ✓（月份小写）16. `he votado` ✓ 17. `has viajado` ✓ 18. `hemos visto` ✓ 19. `ha encendido` ✓ 20. `han comprado` ✓ 21. B ✓ 22. A ✓ 23. C ✓（5–8 日共四天）24. B ✓（11 月 21 日）；配对 25. c ✓ 26. a ✓ 27. b ✓ 28. d ✓。
- P3（29–46）：29. Verdadero ✓ 30. Falso ✓（El Gordo 为 22 日非 13 日）31. Verdadero ✓ 32. Falso ✓（词典 10 月 30 日发布）33. Verdadero ✓；34. `vela` ✓ 35. `belén` ✓ 36. `décimo` ✓ 37. `sillón` ✓ 38. `estreno` ✓；39. B ✓ 40. B ✓（99,990 词条）41. C ✓（三分之二）42. B ✓（周五 4 日）；43. `La tercera vela se enciende el domingo 13.` ✓ 44. `El Gordo se sortea el martes 22.` ✓ 45. `La RAE vota a su director el jueves 3.` ✓ 46. `Todos preguntan cuándo se enciende la vela.` ✓（间接疑问句不用问号）。
- P4（47–64）：47. A ✓ 48. B ✓（18:30）49. C ✓（21:00）50. B ✓（8 与 9 日）51. A ✓（12 月 1–3 日）；配对 52. b ✓ 53. d ✓ 54. a ✓ 55. c ✓；56. `más importante` ✓ 57. `muchísimos` ✓ 58. `peor` ✓ 59. `mejor` ✓；60. `El Barcelona ha sumado 12 puntos en la Champions.` ✓ 61. `El Madrid ha ganado cinco partidos.` ✓ 62. `La segunda ronda de la Copa ha empezado el 1 de diciembre.` ✓ 63. `El sorteo ha enfrentado al Sestao con el Villarreal.` ✓ 64. `El Real Madrid ha terminado primero la jornada 5.` ✓。
- P5（65–82）：65. A ✓（103,8M）66. C ✓（11 月 19 日）67. B ✓（«Candy»）68. C ✓（Bad Bunny 与 RaiNao）69. B ✓（exámenes）70. `emisora` ✓ 71. `canción` ✓ 72. `plantilla` ✓ 73. `exámenes` ✓ 74. `puente` ✓ **75. `jugar` ✓（见 §三）** 76. `estudiando` ✓ 77. `cantando` ✓ 78. `viajando` ✓；79. Verdadero ✓ 80. Falso ✓（Judeline 唱 «Besito»）81. Verdadero ✓ 82. Falso ✓（«GTA 6 Car Wash» 为洗车视频，非赛车游戏）。
- P6（83–100）：83. B ✓（176）84. A ✓（350）85. C ✓（pactar）86. B ✓（4 天）87. C ✓（11 月 29 日→12 月 23 日共 24 天，逐日验算）88. B ✓（周日 29 日 20:00 后）89. B ✓（周日 29 日 20:00 后）90. A ✓（按省分配）91. C ✓（3%）92. B ✓（provisional）93. B ✓（68,2%）94. A ✓（比 2023 年同期高约 15 个百分点）95. C ✓（稳定、多雾）96. B ✓（8–16 日）；97. `escrutinio` ✓ 98. `escaños` ✓ 99. `mayoría` ✓ 100. `pacto` ✓。
- P7（101–112）：101. `He votado` ✓ 102. `has viajado` ✓ 103. `hemos visto` ✓ 104. B ✓（Visto）105. `belén` ✓ 106. `villancico` ✓ 107. `alumbrado` ✓ 108. B ✓（un puesto）109. `human` ✓ 110. `mogging` ✓ 111. `arancel` ✓ 112. B ✓（12 月 1 日）。
- P8（113–150）：113. A ✓ 114. B ✓ 115. A ✓ 116. B ✓ 117. A ✓ 118. B ✓ 119. A ✓ 120. A ✓ 121. A ✓ 122. B ✓ 123. A ✓ 124. C ✓ 125. B ✓ 126. C ✓ 127. B ✓ 128. C ✓ 129. A ✓（Lucía）130. B ✓ 131. A ✓ 132. B ✓（«Dos ciudades, un puente»）133. `El domingo votamos en España.` ✓ 134. `El lunes hacemos puente en Madrid.` ✓ 135. `El viernes empieza la jornada 16.` ✓ 136. `¿A qué hora empieza el escrutinio?` ✓；翻译题 137. `Dinsdag is het feest van de Onbevlekte Ontvangenis.` ✓ 138. `Op maandag hebben we een brugdag in Madrid.` ✓ 139. `El escrutinio general es del 4 al 7 de diciembre.` ✓ 140. `Cada escaño tiene que contar.` ✓；配对 141. b ✓ 142. c ✓ 143. d ✓ 144. a ✓；145. A ✓ 146. A ✓ 147. A ✓ 148. A ✓ 149. A ✓ 150. ✓（范文题，范文 99 词；范文内容自洽：周一 7 桥假、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。

注：freeze 差分 P8 的 9 条长 Latin 删除串（134/135/136/140/149/43/45/46 号答案句）逐条核对，8 条均完整保留在本版 P8 SVG 中（第 9 条 149 号同理，句式 `149. A — ¿a qué hora cierra el mercado?` 在版），仅注语由中文换荷兰语致切分变化，非内容丢失；`p8.py compare` CLEAN 为权威结论。

### 4.2 编号、级别、按版题量、题型

见 §二注册表统计：编号 1–150 连续无缺重；级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；题型分布与 KIT 一致。

### 4.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-29 周日、11-30 周一、12-01 周二、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-16 周三、12-17 周四、12-22 周二、12-23 周三、10-30 周五；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、GTA VI 发售 11-19 周四、马德里灯光 11-21 周六、DLE 发布 10-30 周五）。日志 `weekdays.log`。

### 4.4 西班牙语正文冻结核查（freeze 差分 + 全文精读）

- freeze 差分 exit 0：新增 CJK 仅 8 个全角空格 U+3000（家具分隔符）；新增 Latin 447 条均为荷兰语讲解层；P1–P7 零长西班牙语删除串（见 §二）。
- 全文精读（文本导出 1,933 行 + 8 张 PNG）：拼写、重音、性数配合、变位、标点、重复词、截断句无问题。复核：第 1/2 轮抽查点（`dieciseisavos`、`previsiblemente`、`wéstern`、`turistificación`／`basuraleza` 拼写；`el puente` 阳性；`cuando + 将来虚拟式` «Cuando se sepa el resultado»；`la 24.ª edición`、`el tercer mandato`）均正确。
- P7 易错诊所四条改错均正确：«He votar» → «He votado»；«La puente es larga» → «El puente es largo»；«En diciembre 7 es festivo» → «El 7 de diciembre es festivo»；«Cuando se sabrá el resultado» → «Cuando se sepa el resultado»。

### 4.5 讲解层：荷兰语原生、无中文残留、逐项对照正文

- `.text.md` 中 CJK 表意字符 **0 个**（仅 102 个全角空格 U+3000 作家具分隔符）；版源码 `content*.py`／`bslib4.py` 中汉字 **0 个**（KIT 所述，本轮 grep 抽查无中文串；源码未 import，仅 grep 只读核查）。
- P1–P7 全部译注/词表逐项核对，注释词均真实出现在正文里；荷兰语为原生写法。抽查：P7 金句译文、P7 诊所说明、P8 答案简析、P2 桥假表——语法、搭配、术语均正确；`hacer puente` → `een brugdag hebben` 译法正确。
- P8 答案简析 137/138 为荷兰语译文键，与西班牙语原文对照准确。唯一措辞观察见 O1（`TELWEEK`）。

### 4.6 目录、跨版引用、页码、金句、页脚

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7（«las mejores salen en la página 7, Cartas de los lectores»）、P3→P4、P4→P6 的版面指引均指向正确版面；P1 «UNA SEMANA, TRES CITAS» 三事（周一 7 桥假、周二 8 Inmaculada＋Barça–City、周日 13 第三支蜡烛＋Atlético–Valencia）与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场：La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu 均正确；周一 14 日 Espanyol–Celta 标注 «fuera de esta semana» 正确）；赛程表与 LaLiga 官方公布的 J16 赛程逐场核对一致（见 §四.7）。
- P7 本周金句 8/8：逐字核对正文与 P7——8 句均在 P1–P6 正文出现且与 P7 引用逐字一致，页码标注正确（P1、P3、P1、P4、P2、P5、P2、P6）。
- 页脚 `La Lucerna　SPAANS WEEKBLAD VOL.7　TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS` 与 `Pagina {n} van 8` 共 8 版齐全；刊头 VOL.7、刊期 «SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026» 正确。

### 4.7 事实外部核实（本轮新做联网核实）

- **29-N 大选框架**：多家西语媒体 11 月 29–30 日报道一致——PP（Feijóo）获胜为第一大党，Sánchez 当晚致电 Feijóo 祝贺其获胜；PP+Vox 超 176 席绝对多数；国会与参议院 12 月 23 日成立。本版 P6 正文（«el presidente Sánchez llamó a Feijóo para felicitarle por la victoria»）与之相符。官方结果数字仍为 TO-FILL，无预写。✓
- **选民总数**：35,958,711＋2,769,645＝38,728,356（逐项验算 ✓）。注：公开来源存在两个官方口径——INE 38,728,356 与内政部 38,616,949（差 111,407 人），本版采用 INE 口径且内部分解自洽；不列为问题，见 §九。
- **18:00 参与率 68,2%**：内政部第二轮官方通报为 68,15%（本版四舍五入 68,2% ✓），较 2023 年同期 53,13% 高约 15 个百分点（本版写「unos 15 puntos」✓）；Q93/Q127/Q94 答案不受影响。✓
- **GTA VI 2026 年 11 月 19 日发售**：Rockstar 官网 + Take-Two 财报 + Xbox 商店一致为 2026 年 11 月 19 日（周四，与 `date` 核验一致）；本版正文与 Q66/Q120 一致。✓
- **Cocoteo FM**：多源证实——Bad Bunny（El Martillo）与 RaiNao（La Gata）主持；Rosalía «Candy»（《Motomami》）、Judeline «Besito»、Bb trickz «Malvada» 均在该台播放；本版 P5 与 Q67/Q68/Q71/Q77/Q80 一致。✓
- **Cambridge 年度词 «human»**：剑桥官网 2026 年 11 月 18 日公布，2026 年度词确为 human。✓
- **Collins 年度词 «mogging» 11 月 3 日**：多源证实 Collins 2026 年度词确为 mogging，11 月 3 日公布。✓
- **Dictionary.com 年度词 «maxxing»**：多源证实为 2026 年度词，公布日 10 月 25 日（本版写法）；无一题以此日期为答案。✓
- **Oxford 年度词**：短名单四词确为 doomerism / microdrama / post-literate / slopaganda；获胜者 slopaganda 于 12 月 1 日公布；本版只写「12 月 1 日公布、四位候选词」，未提前写获胜者，无误（填数轮可顺带补获胜词，见 §九）。✓
- **RAE 12 月 3 日投票**：EFE 系报道一致——RAE 将于 2026 年 12 月 3 日（周四）闭门投票决定 Santiago Muñoz Machado 是否续任第三任期，需三分之二多数；未通过则新程序下周启动（本版写「previsiblemente el jueves 10」，12 月 10 日为周四，措辞有「previsiblemente」限定）；与本版 P3 正文逐字吻合。✓（12 月 1 日新动态见 §九）
- **国王杯**：RFEF 官方 + 多源赛程一致——第二轮 12 月 1–3 日、28 场（Sestao River–Villarreal 12 月 2 日 21:00 在列，Q63 句无误）；1/16 决赛 12 月 15–17 日，四支 Supercopa 球队（Real Madrid、Barcelona、Atlético、Real Sociedad）此时加入。✓
- **DLE 第 24 版**：RAE 官网 + 多源证实——2026 年 10 月 30 日（周五）发布，99,990 词条、约 209,000 义项，新词含 «turistificación» «basuraleza» «influencer»；本轮补上了第 3 轮未及核实的一项。Q40/Q128 答案（99,990）正确。✓
- **El Gordo 2026**：多源证实——12 月 22 日（周二）Teatro Real，2,870M 欧元、205 系列、100,000 个号码、1,807 个奖球、全部新球、 décimo 20 欧元、Gordo 400,000 欧元/ décimo、净奖 328,000 欧元（400,000－20%×(400,000－40,000)＝328,000，逐项验算 ✓）。✓
- **Grijelmo 12 月 13 日就职**：El Nuevo Día 证实「Álex Grijelmo 尚未就职，定于 12 月 13 日」；本版 P3 与 Q37 一致。✓
- **FundéuRAE 2025 年度词 «arancel»**：FundéuRAE 2025 年 12 月 17 日公布确为 arancel；Q111 答案正确。✓
- **马德里灯光**：多源证实——2026 年 11 月 21 日（周六）Cibeles 点亮，250+ 处、1,400 万＋ LED、Sol 树约 37 米；Cibeles 冰场 12 月 13 日开放（本版 P7 «la pista abre el 13 de diciembre» ✓）。Cibeles 冷杉 22.2 米本轮未独立核实（无题依赖），见 §九。✓
- **LaLiga J16 赛程表**：与 LaLiga 官方公布逐场核对——10 场日期/时间全部一致（Elche–Sevilla 周五 11 日 21:00；Levante–Alavés 周六 14:00；Villarreal–Rayo 周六 16:15；Málaga–Barça 周六 18:30；Betis–Racing 周六 21:00；Atlético–Valencia 周日 14:00；Deportivo–Athletic 周日 16:15；Real Sociedad–Getafe 周日 18:30；Real Madrid–Osasuna 周日 21:00；Espanyol–Celta 周一 21:00）。✓
- **欧冠 J6**：多源证实——Villarreal–Sabah 周二 8 日 18:45、Barça–Man City 周二 8 日 21:00、Betis–Como 周三 9 日 18:45、Arsenal–Real Madrid 周三 9 日 21:00、PSV–Atlético 周三 9 日；Real Madrid 15 分（5 胜）第一、Barcelona 12 分第四；J6 后仅剩两轮。✓
- **Frente Amplio**：维基 + 多源证实——西班牙左翼竞选联盟，2026 年 10 月 16 日成立，Ada Colau 领衔，参加 29-N 大选；本版 P1/P6 结果框列名无误（数字 TO-FILL）。✓
- **其余事实（与趋势池一致，本轮抽查未发现矛盾）**：桥假九自治区＋梅利利亚名单（9+1 对 8+1，总数 17+2 自洽）；Plaza Mayor 市场至 12 月 31 日；El Gordo 净奖验算（见上）；选民加法验算（见上）；11-29→12-23 共 24 天（逐日验算 ✓）；D'Hondt 3% 门槛、350/176；68.2% 对 53.13% 差约 15 点（见上）；P6 时间线 «23 DIC. — Se constituyen las nuevas Cortes, a las 10:00»（多源证实 12 月 23 日成立）。
- **P6 图表柱长非严格按比例**（前轮已说明，仍成立）：«EL CONGRESO» 176/174 两柱与 «¿CUÁNDO SE SABE EL RESULTADO?» 1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **P7 牛津年度词一句的时态**（前轮已说明，仍成立）：«Oxford anuncia la suya el 1 de diciembre»——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；获胜词现已公布（slopaganda，见上），本版未写获胜词，无矛盾，Q112 答案不受影响，不列为问题。

### 4.8 8 版逐版看图

8 张 PNG 全部目检。除 §七已知裁决项（P1 BREVES 末行贴框底、P2 栏头出框）外，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 佐证）。分版记录：

- P1：版式、刊头、页脚、快讯、图表均正常；**D1、D2 两处已修回框内**（像素 0 墨点 + 裁图确认，见 §一）；BREVES 末行见 §七。
- P2：**N1 一处**（栏头出框，核心同款，见 §七）；其余正常，桥假两表、日期表、练习区均齐整。
- P3：正常；Teatro Real 1853 照片与出处标注（Charles Clifford，公版）齐全；D3 句在版（见 §七）；无出框。
- P4：正常；10 场赛程表齐整；C-1 新串已落地；无出框。
- P5：正常；Q75 桥接句 `Let op: na dejar de volgt de infinitief.` 印在题头正下方、Q75 上方，读者可见；无出框。
- P6：正常；两图带数字标注；TO-FILL 结果框诚实占位；无出框。
- P7：正常；**两处曾溢出的栏头（`ERRORES TÍPICOS　Veelgemaakte fouten`、`LA PALABRA　Het woord van de week`）均完整在框内**；中世纪祈祷书图注 «Manuscrito medieval — dominio público» 齐全；金句 8 句、读者园地、预告均正常。
- P8：正常；练习 A–H 与答案区 150 条齐全，范文与天鹅钢笔图（公版）齐全；P8 最小字号 10.125 pt（见 §二）。

---

## 五、核实通过清单（除 §七外）

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG / `.text.md` / print 文字层 / web 文字层四处计数一致，均为 22。无预写比分/席位/得票。
- **正文零席位数字（大选红线）**：print 文字层中 184/186/187 均为 0 命中；132/133/134 仅出现于题号本身（各 2 次：题干 + 答案）。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求**：KIT §6 已写明填数轮胜者须与正文一致（PP / Feijóo 为胜者）；本版结果框仍为 TO-FILL，无矛盾可犯；本轮外部核实已确认 PP 获胜、Sánchez 致电属实（见 §四.7）。
- **P7 读者园地**：Marta 示例信明确标注 «（ejemplo, escrito por la redacción）»，附西班牙语＋荷兰语编辑部说明（无真实来信、承诺顺延 VOL.8），无编造来信。
- **P8 综合评估复测 P1–P7 事实属设计**：Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- **第 3 轮结论的复核**：第 3 轮称「未定稿，问题 2 个（D1、D2）」，其 150 题重推、日期、门禁结论本轮独立重做后基本复现一致；**D1/D2 已由 fix1 修好**，本轮四重复核确认落地（见 §一）。第 3 轮未及外部核实的 DLE 第 24 版事实，本轮已补核通过（见 §四.7）。

---

## 六、未验证清单

- 网站封面（cover.json / 封面块 / 动图）不在本版校对范围内，未核验。
- 实时外部事实中属填数轮范围者（RAE 12 月 3 日投票结果、官方选举结果数字）——建版时尚未发生，趋势池为核验依据；其结果属于填数轮范围，不属于本轮定稿条件。
- **「Dune / Dune: Parte Dos 12 月 4 日重映」一句本轮未独立核实**：公开检索未直接证实该重映日期；无一题以此为答案（Q42 只考 «Trinidad» 的 12 月 4 日，已证实），不列为问题。
- **Cibeles 冷杉 22.2 米**本轮未独立核实（Sol 树约 37 米已证实）；无题依赖，不列为问题。
- **选民总数两个官方口径**：INE 38,728,356 与内政部 38,616,949 并存（差 111,407 人）；本版采用 INE 口径且内部分解自洽，不列为问题，填数轮如需可加注说明。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push、不跑 insert.py、不跑 lint --write；未直接 import 本版 `content*.py`，源码只读 grep 核查，未覆写 P8 SVG；未取渲染锁）。

---

## 七、已知裁决项（任务书指定：不列为本版问题、不阻定稿，留待填数轮/核心侧处理）

### D3 — P3 «Trinidad, de Paz Vega» 导演归属错（填数轮项）

- **在版位置**：P3 正文 «el wéstern «Trinidad», de Paz Vega»（`.text.md` 第 449 行；P3 卡片目检在版）。
- **本轮核实**：多源证实——«Trinidad» 由 **Laura Alvea 与 José F. Ortuño** 联合编导，2026 年 12 月 4 日（周五）上映；**Paz Vega 饰演主角 Trinidad 的母亲**（演员，非导演）；Gabriela Andrada 饰 Trinidad。本版 «de Paz Vega» 的归属写法与事实不符。
- **裁决**：按任务书，本项为已知填数轮项，不列为本版问题、不阻定稿。Q42（«Trinidad» 上映日，周五 4 日）答案不受影响。建议填数轮将该句改为 «el wéstern «Trinidad», de Laura Alvea y José F. Ortuño»。

### BREVES 溢出 — P1 末行超框底 +10.40 px（核心级）

- **在版位置**：P1 第 4 栏 `BREVES` 底框末行 `Muñoz Machado? (Página 3)`，框底 y=2290、基线 y=2300.4。
- **本轮核实**：`spill_sweep.py` 本轮重跑报 1 SPILL（+10.40 px）；核心 P1 SVG 同坐标同文（`y=2300.399999999999`，逐字节同值），属核心侧既有紧排版，非本版回归；裁图目检（`breves-crop.png`）字形完整可读，无遮挡、无裁切、无压线，仅末行贴框底边，框无可见边框线。
- **裁决**：按任务书，本项为已知核心级项，不列为本版问题、不阻定稿。是否修核心侧属核心工作。

### N1 — P2 框题出框 +102.5 px（核心级，即第 3 轮 O1）

- **在版位置**：P2 栏头 `EL PUENTE, COMUNIDAD A COMUNIDAD　Wie is er vrij en waar`，ink 右缘 1063.5，框右缘 961，超 +102.5 px（荷兰语副题落在米色框外的白纸上，P2 卡片目检可见）。
- **本轮核实**：`boxtitle_check.py` 本轮重跑判 OBSERVE（inherited from core，core_over=+102.5 px，逐字节复现）；本版未改动该标题一字。
- **裁决**：按任务书，本项为已知核心级项，不列为本版问题、不阻定稿。是否修核心侧请协调员定夺。

---

## 八、`.text.md` 与 PDF 文字层逐行对照

- token 多重集比对：`.text.md` 8,545 token、PDF 文字层 8,701 token；差异全部为导出/提取的版式 artifact，无实质内容缺失：
  - 仅 `.text.md` 有：Markdown 标题标记（`#`/`##` ×8、页名 Portada/Vida/…）、刊头词（pdftotext 将刊头竖排/装饰字拆成单字母提取）、导出栏位交错粘连串（`2El`、`comunidadA2` 等，页码与下一栏标题粘连）；
  - 仅 PDF 文字层有：页脚家具（`SPAANS WEEKBLAD VOL.7`、`Pagina {n} van 8` 等，导出不含页脚家具）、刊头单字母拆分（99 个 ≤2 字母 token）、箭头粘连变体（`december.→` 等）。
- 全部实词（正文、练习、答案、数字、日期）在两侧均有对应；答案编号行在 `.text.md` 中完整（P8 印版答案 vs 注册表见 §二）。

---

## 九、补充说明（供填数轮参考，非本轮问题）

- **RAE 新动态（12 月 1 日）**：有报道称 Muñoz Machado 已表示不寻求第三任期，12 月 3 日投票仍将举行并决定新主任。本版建于 11 月 30 日，按当时 EFE 口径（投票决定是否续任）行文，无一题依赖投票结果；填数轮可按实际结果更新 P3 与 BREVES 的措辞。
- **牛津年度词已公布**：slopaganda（2026-12-01）。本版 P7 只写「12 月 1 日公布、四位候选词」，事实正确，无需改；填数轮可顺带改为过去时并补获胜词。
- **O1（`TELWEEK`）**：见 §一观察项，填数轮可顺带处理。
- **第 2 轮「定稿（填数前）、0 个问题」结论的复核**：其 150 题重推、日期、门禁结论本轮独立重做后基本复现一致；第 3 轮检出的 D1/D2 已由 fix1 修好，本轮确认落地。

---

## 十、结论与后续

**结论：定稿（填数前）。本轮全量校对发现 0 个新问题。**

- D1/D2：fix1 修正已四重确认落地（boxtitle 0 DEFECT、像素 0 墨点、裁图在框、`.text.md` 旧串清零）。
- 其余：150 题逐题重推全对；C-1「del 15 al 17」三侧落地、旧串清零；Q75 `jugar` 闭环、`jugando` 全版清零；日期星期全对；GTA VI、剑桥/柯林斯/牛津年度词、RAE 投票、国王杯窗口、29-N 框架、DLE、El Gordo、LaLiga J16、欧冠 J6、Cocoteo FM、Frente Amplio 均经本轮新鲜外部核实无误；print/web 文字层逐字节一致（107,847 字节）、P8 最小字号 10.125 pt；TO-FILL 22 处诚实占位；8 版目检除 §七已知裁决项外无问题。
- 已知裁决项 D3 / BREVES / N1 按任务书不列为本版问题、不阻定稿，留待填数轮/核心侧处理（§七）。
- 填数后须按 SOP §8 再做完整一轮全量校对，方可交付。

---

*校对员：独立校对员（W50 西班牙语 × 荷兰语版，第四轮）· 2026-12-01*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-nl-round4/`（本轮独立重跑全部输出：freeze-baseline.log、freeze.json/log、p8-extract/compare.json/log、occlusion.json/log、boxtitle.log + boxtitle/*.json、spill.log + spill/*.json、print.txt、web.txt、weekdays.log、pixel_check.py、d1/d2/breves-crop.png、text_compare*.py）。*
*本轮未改任何版文件（除按任务写入的本轮校对报告本身）、未重渲染、未取锁、未跑 insert.py / lint --write、未 commit/push、未发 Discord。*
