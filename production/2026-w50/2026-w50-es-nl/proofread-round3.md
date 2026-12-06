# 校对报告 — La Lucerna · VOL.7 · 西班牙语周报 × 荷兰语读者版（2026-W50）· 第三轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-nl/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-nl.pdf`（2,095,994 B，SHA-256 `b02e22dc…d7a6d230`）、web PDF `La-Lucerna-VOL7-es-nl-web.pdf`（401,098 B，SHA-256 `6bcac348…ae04fe`）、8 页 SVG `svg/`、文本导出 `2026-w50-es-nl.text.md`（47,555 B，SHA-256 `0859b094…f40c3a`）、`ABSTRACT.txt`、注册表 `registry.json`
- **校对员**：独立校对员（第 3 轮，与构建者无关），本轮只认渲染成品；第 1/2 轮报告与构建者 KIT 仅作问题清单参考，全部结论逐项独立重做、不轻信；前任 round3 员的门禁日志（`scratch-es-nl-proof3/`，08:56，无报告）仅作参考，本轮全部机械门禁独立重跑
- **校对日期**：2026-12-01（UTC 11:00 前后）
- **依据**：SOP 全文（本地版 commit 1462daca；§8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）；核心 KIT 与核心校对仅作交叉参考，不作证据
- **结论：未定稿。发现 2 个问题（同属 P1 第 4 栏米色框出框，均须修后重渲染、再做一整轮全量校对）。** 其余全量重查（150 题逐题重推、日期星期、事实外部核实、8 版目检、其余机械门禁、C-1 与 Q75 落地）均通过。

---

## 一、问题清单（2 个缺陷 + 1 个观察项）

### D1（缺陷）— P1 第 4 栏荷兰语说明行出框约 25 px：`Om de week te begrijpen` 落在米色底框之外

- **位置**：P1 右栏 `CINCO CLAVES` 栏目标题下说明行，`Vijf aandachtspunten　Om de week te begrijpen`，基线 y=694，字号 19pt。
- **实测**：`tools/boxtitle_check.py`（本轮独立重跑，exit=1）：ink 右缘 1887.3，框右缘 1862，**超 +25.3 px**；核心同位置西班牙语原文 `Para entender la semana` 余量 −22.0 px——**相对核心为回归（regression）**，按工具裁定规则（STRADDLE rule：出框且相对核心/旧版回归即 DEFECT）判缺陷。
- **三重交叉验证**（非只信工具）：
  1. 渲染像素实测（P1 PNG 直接扫查）：y 660–720 波段内 x>1862 的深色墨点 **22 个，最远 x=1889**，与工具 ink 右缘 1887.3 吻合；同行米色 `#f0eee5` 像素最远只到 x≈1858–1861。
  2. 裁图目检（`mine/p1-defect1-crop.png`）：`begrijpen` 词尾明显落在米色框外的白纸上。
  3. 前任 round3 员 08:56 的 boxtitle 日志报出同一 flag（同一字符串、同一 +25.3 px），本轮独立重跑逐字节复现。
- **定性**：真缺陷，非测量伪报。同 es-ko 第 2 轮 M1（P1 第 4 栏韩语说明行出框 ~33 px，裁定为真实溢出、列为失败项，后由 fix1 缩短文本修好）**同一类问题、同一位置、同一框**。第 1/2 轮漏检的原因：其 sweep 阈值是内容右缘 1890（ink 1887.3 < 1890 故 0 flags），而框右缘是 1862；`occlusion_audit.py` 只查重叠、不查出框。本轮以 `boxtitle_check.py`（任务明确要求的门禁）补足该维度后检出。
- **修法建议**（供协调员，不在本轮改动）：缩短荷兰语说明（或按 P7 栏头先例只降字号），使 ink 右缘收进 1862 以内并留余量；修后仅 P1 SVG 变化，需重渲染 print/web PDF 并重做一整轮全量校对。

### D2（缺陷）— P1 第 4 栏目录栏头出框约 22 px：`In dit nummer` 落在米色底框之外

- **位置**：P1 右栏 `EN ESTA EDICIÓN` 栏目标题，`EN ESTA EDICIÓN　In dit nummer`，基线 y=1352，字号 24pt。
- **实测**：`boxtitle_check.py`（本轮独立重跑）：ink 右缘 1883.7，框右缘 1862，**超 +21.7 px**；核心同位置 `En este número` 余量 −22.0 px——**相对核心为回归**，判 DEFECT。
- **三重交叉验证**：
  1. 渲染像素实测：y 1330–1375 波段内 x>1862 的深色墨点 **91 个，最远 x=1884**，与工具 ink 右缘 1883.7 吻合；同行米色像素最远到 x≈1861。
  2. 裁图目检（`mine/p1-defect2-crop.png`）：`nummer` 词尾（`r`）明显落在米色框外的白纸上。
  3. 前任 round3 员 08:56 的 boxtitle 日志报出同一 flag（同一字符串、同一 +21.7 px），本轮独立重跑逐字节复现。
- **定性**：真缺陷，同 D1 同类。修法同 D1（缩短措辞或降字号，收进 1862 以内）。

### O1（观察项，非缺陷）— P2 栏目标题出框约 103 px，核心同款 inherited

- `EL PUENTE, COMUNIDAD A COMUNIDAD`（P2 栏头，基线 y=237）：ink 右缘 1063.5，框右缘 961，超 +102.5 px；但**核心同位置超量完全相同（+102.5 px）**，按 STRADDLE rule 判 OBSERVE（inherited from core），不列为本版缺陷。
- 本轮另行核实：核心 P2 渲染卡同区域裁图（`mine/p2-core-observe-crop.png`）显示同一标题以同一方式出同一框，确为核心侧原样继承；本版未改动该标题一字。是否修核心侧属核心工作，不阻塞本版——但提请协调员注意：该标题在核心已定稿版上同样出框。

---

## 二、机械门禁复跑结果（本轮独立复跑，非轻信 KIT 或前任日志）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| 文件哈希与任务给定值核对 | 通过：print SHA `b02e22dc0c50d0b4…d7a6d230`、web SHA `6bcac348cc732c7a…ae04fe`、`.text.md` SHA `0859b094c1b44ee1…f40c3a`，三者与任务书逐字一致；尺寸 2,095,994 / 401,098 / 47,555 B 一致 | `sha256sum` 实测 |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `mine/p8-extract-mine.json` |
| `tools/p8.py compare`（对照当前核心 `core-es/svg/p8-ejercicios.svg`） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（137/138 为翻译题，键本身即荷兰语句子，属工具说明的 informational 情形） | `mine/p8-compare-mine.json` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `mine/occlusion-mine.json`（flag_count: 0） |
| `tools/freeze.py diff`（对照当前核心 SVG） | exit 0；新增 CJK 字符 8，全部为全角空格 U+3000（家具分隔符）；新增 Latin 字符串 447（荷兰语讲解层，预期内）；P1–P7 **0 条 ≥40 字符的西班牙语删除串**（无正文丢失）；P8 的 9 条长删除串均为中文注答案串被荷兰语注替换，键本身全部保留（p8 compare CLEAN 为权威结论） | `mine/freeze-mine.json` |
| `tools/boxtitle_check.py`（任务明确要求） | **不通过：2 DEFECT（D1、D2，见 §一）+ 1 OBSERVE（O1，核心继承）**；27 titles、271 body lines；**真实 exit code = 1** | `mine/boxtitle/2026-w50-es-nl.json`；像素复核见 §一 |
| `sweep_text_overflow.py`（逐行测算字宽，阈值 right>1890 或 y>2690） | **0 flags**（es-nl；同脚本另三版 pt/ru/ja 亦 0 flags）——但该阈值**测不出** D1/D2（ink 1887.3/1883.7 < 1890），故本轮以 boxtitle + 像素扫查补足 1862 框缘维度 | `mine/sweep-mine.log` |
| print/web PDF `pdftotext` | 通过：均为 **48,569 字节**，`cmp` 逐字节一致；均为 8 页，1462.5 × 2025 pt；TO-FILL 各 22 处 | `mine/print.txt`、`mine/web.txt`、`mine/pdf-mine.log` |
| P8 答案最小字号（PyMuPDF） | 通过：实测 **10.125 pt**（P8 391 个 span 的最小值；0 个 span < 9.75 pt），高于 SOP §1.1 下限 9.75 pt，与 KIT 一致 | `mine/pdf-mine.log` |
| P8 印版答案 vs 注册表 | 通过：`.text.md` 答案区 150 行、编号 1–150 连续，**150/150 的键与注册表逐字一致**（Q150 为范文指向，另核范文 99 词，见 §四） | `mine/p8-vs-registry-mine.log` |
| 注册表统计 | 通过：总数 150；级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；题型 Meerkeuze 51、Zinnen aanvullen 47、Gatentekst 13、Woorden combineren 12、Juist of onjuist 9、Zinnen vormen 7、Zinnen omvormen 6、Vertalen 4、Schrijven 1——全部与 KIT 一致 | 实测 |
| TO-FILL 残留 | **22 处**，SVG / `.text.md` / print 文字层 / web 文字层四处一致；分布 P1 7、P4 3、P6 12；无预写比分/席位/得票 | grep 计数 |
| `.text.md` CJK 检查 | 通过：CJK 表意字符 **0 个**，仅 102 个全角空格 U+3000（家具分隔符）；标题行已为正确 slug `# 2026-w50-es-nl` | `mine/p8-vs-registry-mine.log` |
| `ABSTRACT.txt` | 通过：一行荷兰语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、brugweek、El Gordo、La Liga 第 16 轮、Champions、GTA VI）、150 题与 A2–B2 分级；SHA `e0eb11f2…c6c5` 与 KIT §9 一致 | 实测 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-nl-proof3/mine/`（本轮全部输出；前任 round3 员 08:56 的 `gates-proof3.log` 等文件在同一 scratch 目录上层，未覆盖、未改动）。

附注：`tools/gates.py` 为 W47 荷兰语核心专用（硬编码 `2026-w47/core-nl`、VOL.4），不适用于 W50 es-nl，未跑；本轮按其门禁清单逐项用各共享工具单独复跑，等效覆盖。

---

## 三、重点核查：C-1 同步与 Q75（任务指定，三侧逐一核实）

### 3.1 C-1「del 15 al 17」（国王杯 1/16 决赛漏 12 月 15 日，核心 fix1）

| 核验侧 | 结果 |
|---|---|
| print PDF 文字层 | ✓ `del 15 al 17` 1 次（P4 连续句）；`del 15 al` 2 次（P1 换行拆分 + P4）；旧串 `el 16 y el 17` **0 命中** |
| web PDF 文字层 | ✓ 同 print（文字层逐字节一致）：`del 15 al 17` 1 次、`del 15 al` 2 次、旧串 0 命中 |
| `.text.md` | ✓ 同上：`del 15 al 17` 1 次、`del 15 al` 2 次、旧串 0 命中 |
| SVG（印刷源） | ✓ P4 `del 15 al 17 de diciembre` 连续 1 次；P1 因换行拆为 `del 15 al` + `17.`（与核心 fix1 本身一致，KIT §7 已说明）；其余 6 页 0 命中；旧串全版 0 命中 |
| 构建源码 | ✓ `content12.py:145`（P1）与 `content34.py:126`（P4）均已为新串（源码只读核查，未 import——任务禁令） |

外部核实：RFEF 官方口径「1/16 决赛于 12 月 15 日至 17 日举行」（rfef.es）；Eurosport 赛程「第二个 eliminatoria 12 月 1–3 日；dieciseisavos 12 月 15、16、17 日，已含四支 Supercopa 球队：Barcelona、Real Madrid、Atlético、Real Sociedad」——与本版 P4 正文（「28 eliminatorias…Los dieciseisavos son del 15 al 17 de diciembre, ya con los cuatro equipos de la Supercopa」）逐项一致。**C-1 落地通过。**

### 3.2 Q75 `jugar`（第 1 轮 F1 的闭环）

| 核验处 | 结果 |
|---|---|
| P8 SVG | ✓ 印 `75. jugar — dejar de + infinitief`；`jugando` 0 命中 |
| print PDF 文字层 | ✓ `jugar` 4 次（含 Q75 键 + P5 原句 `no deja de jugar` 等）；`jugando` 0 命中 |
| web PDF 文字层 | ✓ 同 print；`jugando` 0 命中 |
| `.text.md` | ✓ 第 1711 行 `75. jugar — dejar de + infinitief`；`jugando` 0 命中 |
| `registry.json` | ✓ 第 75 条 `key: "jugar"`、`note: "dejar de + infinitief"`；全文件 `jugando` 0 命中 |
| 构建源码 | ✓ `content56.py`、`content8.py`、`content12.py`、`content34.py` 中 `jugando` 均为 0 命中 |
| 题头桥接句（矛盾消解） | ✓ P5 C 组题头下紧贴一行 `Let op: na dejar de volgt de infinitief.`（`.text.md` 第 1030 行，紧随题头；P5 卡片目检：注意句印在题头正下方、Q75 上方，读者可见）；print/web 文字层各 1 次 |
| P5 正文原句 | ✓ `la gente no deja de jugar con él` 与新键一致；Q76–Q78（`estudiando`／`cantando`／`viajando`，`estar + 动名词`）仍正确，C 组其余题目不受影响 |

**Q75 修复闭环通过。**

---

## 四、本轮全量校对覆盖与结果（SOP §8，从头全量；除 §一 D1/D2 外发现 0 个新问题）

### 4.1 全部 150 题答案逐题重推（逐题重推，非机械比对）

150/150 正确（重推结论与 P8 印版答案、注册表三方一致）。逐题记录（题号：重推结论）：

- P1（1–10）：1. `7` ✓（4–7 日）2. `23` ✓ 3. `16` ✓ 4. `22` ✓ 5. `350` ✓ 6. `176` ✓ 7. C ✓ 8. B ✓ 9. A ✓ 10. B ✓。
- P2（11–28）：11. `7` ✓ 12. `8` ✓ 13. `3` ✓ 14. `31` ✓ 15. `diciembre` ✓（月份小写）16. `he votado` ✓ 17. `has viajado` ✓ 18. `hemos visto` ✓ 19. `ha encendido` ✓ 20. `han comprado` ✓ 21. B ✓ 22. A ✓ 23. C ✓（5–8 日共四天）24. B ✓（11 月 21 日）；配对 25. c ✓ 26. a ✓ 27. b ✓ 28. d ✓。
- P3（29–46）：29. Verdadero ✓ 30. Falso ✓（El Gordo 为 22 日非 13 日）31. Verdadero ✓ 32. Falso ✓（词典 10 月 30 日发布）33. Verdadero ✓；34. `vela` ✓ 35. `belén` ✓ 36. `décimo` ✓ 37. `sillón` ✓ 38. `estreno` ✓；39. B ✓ 40. B ✓（99,990 词条）41. C ✓（三分之二）42. B ✓（周五 4 日）；43. `La tercera vela se enciende el domingo 13.` ✓ 44. `El Gordo se sortea el martes 22.` ✓ 45. `La RAE vota a su director el jueves 3.` ✓ 46. `Todos preguntan cuándo se enciende la vela.` ✓（间接疑问句不用问号）。
- P4（47–64）：47. A ✓ 48. B ✓（18:30）49. C ✓（21:00）50. B ✓（8 与 9 日）51. A ✓（12 月 1–3 日）；配对 52. b ✓ 53. d ✓ 54. a ✓ 55. c ✓；56. `más importante` ✓ 57. `muchísimos` ✓ 58. `peor` ✓ 59. `mejor` ✓；60. `El Barcelona ha sumado 12 puntos en la Champions.` ✓ 61. `El Madrid ha ganado cinco partidos.` ✓ 62. `La segunda ronda de la Copa ha empezado el 1 de diciembre.` ✓ 63. `El sorteo ha enfrentado al Sestao con el Villarreal.` ✓ 64. `El Real Madrid ha terminado primero la jornada 5.` ✓。
- P5（65–82）：65. A ✓（103,8M）66. C ✓（11 月 19 日）67. B ✓（«Candy»）68. C ✓（Bad Bunny 与 RaiNao）69. B ✓（exámenes）70. `emisora` ✓ 71. `canción` ✓ 72. `plantilla` ✓ 73. `exámenes` ✓ 74. `puente` ✓ **75. `jugar` ✓（见 §三）** 76. `estudiando` ✓ 77. `cantando` ✓ 78. `viajando` ✓；79. Verdadero ✓ 80. Falso ✓（Judeline 唱 «Besito»）81. Verdadero ✓ 82. Falso ✓（«GTA 6 Car Wash» 为洗车视频，非赛车游戏）。
- P6（83–100）：83. B ✓（176）84. A ✓（350）85. C ✓（pactar）86. B ✓（4 天）87. C ✓（11 月 29 日→12 月 23 日共 24 天，逐日验算）88. B ✓ 89. B ✓（周日 29 日 20:00 后）90. A ✓（按省分配）91. C ✓（3%）92. B ✓（provisional）93. B ✓（68,2%）94. A ✓（比 2023 年同期高约 15 个百分点）95. C ✓（稳定、多雾）96. B ✓（8–16 日）；97. `escrutinio` ✓ 98. `escaños` ✓ 99. `mayoría` ✓ 100. `pacto` ✓。
- P7（101–112）：101. `He votado` ✓ 102. `has viajado` ✓ 103. `hemos visto` ✓ 104. B ✓（Visto）105. `belén` ✓ 106. `villancico` ✓ 107. `alumbrado` ✓ 108. B ✓（un puesto）109. `human` ✓ 110. `mogging` ✓ 111. `arancel` ✓ 112. B ✓（12 月 1 日）。
- P8（113–150）：113. A ✓ 114. B ✓ 115. A ✓ 116. B ✓ 117. A ✓ 118. B ✓ 119. A ✓ 120. A ✓ 121. A ✓ 122. B ✓ 123. A ✓ 124. C ✓ 125. B ✓ 126. C ✓ 127. B ✓ 128. C ✓ 129. A ✓（Lucía）130. B ✓ 131. A ✓ 132. B ✓（«Dos ciudades, un puente»）133. `El domingo votamos en España.` ✓ 134. `El lunes hacemos puente en Madrid.` ✓ 135. `El viernes empieza la jornada 16.` ✓ 136. `¿A qué hora empieza el escrutinio?` ✓；翻译题 137. `Dinsdag is het feest van de Onbevlekte Ontvangenis.` ✓ 138. `Op maandag hebben we een brugdag in Madrid.` ✓ 139. `El escrutinio general es del 4 al 7 de diciembre.` ✓ 140. `Cada escaño tiene que contar.` ✓；配对 141. b ✓ 142. c ✓ 143. d ✓ 144. a ✓；145. A ✓ 146. A ✓ 147. A ✓ 148. A ✓ 149. A ✓ 150. ✓（范文题，范文 99 词，本轮从 `.text.md` 导出行独立数词复核为 99，与 KIT 一致；范文内容自洽：周一 7 桥假、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。

### 4.2 编号、级别、按版题量、题型

见 §二注册表统计：编号 1–150 连续无缺重；级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；题型分布与 KIT 一致。

### 4.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、GTA VI 发售 11-19 周四、马德里灯光 11-21 周六）。日志 `mine/weekdays-mine.log`。

### 4.4 西班牙语正文冻结核查（freeze 差分 + 全文精读）

- freeze 差分 exit 0：新增 CJK 仅 8 个全角空格 U+3000（家具分隔符）；新增 Latin 447 条均为荷兰语讲解层；P1–P7 零长西班牙语删除串（见 §二）。
- 全文精读（文本导出 1,933 行 + 8 张 PNG）：拼写、重音、性数配合、变位、标点、重复词、截断句无问题。复核：第 1/2 轮抽查点（`dieciseisavos`、`previsiblemente`、`wéstern`、`turistificación`／`basuraleza` 拼写；`el puente` 阳性；`cuando + 将来虚拟式` «Cuando se sepa el resultado»；`la 24.ª edición`、`el tercer mandato`）均正确。
- P7 易错诊所四条改错均正确：«He votar» → «He votado»；«La puente es larga» → «El puente es largo»；«En diciembre 7 es festivo» → «El 7 de diciembre es festivo»；«Cuando se sabrá el resultado» → «Cuando se sepa el resultado»。

### 4.5 讲解层：荷兰语原生、无中文残留、逐项对照正文

- `.text.md` 中 CJK 表意字符 **0 个**（仅 102 个全角空格 U+3000 作家具分隔符）；版源码 `content*.py`／`bslib4.py` 中汉字 **0 个**（KIT 所述，本轮 grep 抽查 `content56.py`／`content8.py`／`content12.py`／`content34.py` 无 `jugando` 亦无中文串——注：源码未 import，仅 grep 只读核查）。
- P1–P7 全部译注/词表逐项核对，注释词均真实出现在正文里；荷兰语为原生写法。抽查：P7 金句译文、P7 诊所说明、P8 答案简析、P2 桥假表——语法、搭配、术语均正确；`hacer puente` → `een brugdag hebben` 译法正确。
- P8 答案简析 137/138 为荷兰语译文键，与西班牙语原文对照准确。

### 4.6 目录、跨版引用、页码、金句、页脚

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7（«las mejores salen en la página 7, Cartas de los lectores»）、P3→P4、P4→P6 的版面指引均指向正确版面；P1 «UNA SEMANA, TRES CITAS» 三事（周一 7 桥假、周二 8 Inmaculada＋Barça–City、周日 13 第三支蜡烛＋Atlético–Valencia）与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场：La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu 均正确；周一 14 日 Espanyol–Celta 标注 «fuera de esta semana» 正确）。
- P7 本周金句 8/8：逐字核对正文与 P7——8 句均在 P1–P6 正文出现且与 P7 引用逐字一致，页码标注正确（P1、P3、P1、P4、P2、P5、P2、P6）。注：`.text.md` 导出因栏位交错会把金句与练习行穿插，属导出排序所致，以 SVG（印刷源）为准核实通过。
- 页脚 `La Lucerna　SPAANS WEEKBLAD VOL.7　TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS` 与 `Pagina {n} van 8` 共 8 版齐全；刊头 VOL.7、刊期 «SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026» 正确。

### 4.7 事实外部核实（本轮新做联网核实；未核实项见 §六）

- **GTA VI 2026 年 11 月 19 日发售**：Rockstar 官网 + Take-Two 财报 + Xbox 商店一致为 2026 年 11 月 19 日（周四，与 `date` 核验一致）；本版正文与 Q66/Q120 一致。✓
- **Cambridge 年度词 «human»**：剑桥官网 2026 年 11 月 18 日公布，2026 年度词确为 human。✓
- **Collins 年度词 «mogging» 11 月 3 日**：AP 2026-11-03 报道，Collins 2026 年度词确为 mogging。✓
- **Dictionary.com 年度词 «maxxing»**：多源证实为 2026 年度词；日期在次级来源中有 10 月 25 日与 10 月 26 日两种说法，本版写 10 月 25 日——无一题以此日期为答案（Q112 只考 Oxford 的 12 月 1 日），不列为问题，见 §六。
- **Oxford 年度词**：短名单四词确为 doomerism / microdrama / post-literate / slopaganda，获胜者 12 月 1 日公布；本版只写「12 月 1 日公布、四位候选词」，未提前写获胜者，无误。✓
- **RAE 12 月 3 日投票**：EFE 系报道一致——RAE 将于 2026 年 12 月 3 日（周四）闭门投票决定 Santiago Muñoz Machado 是否续任第三任期，需三分之二多数；未通过则新程序「预定 12 月 10 日」（el 10 de diciembre）——与本版 P3 正文逐字吻合（「Necesita dos tercios… si no los logra, se abriría un nuevo proceso, previsiblemente el jueves 10」）。✓
- **国王杯 1/16 决赛 12 月 15–17 日**：RFEF 官方 + Eurosport 赛程一致（第二轮 12 月 1–3 日、28 场；1/16 决赛 12 月 15–17 日，四支 Supercopa 球队 Real Madrid、Barcelona、Atlético、Real Sociedad 此时加入）。✓（亦即 C-1 修复的外部依据，见 §三）
- **29-N 大选框架**：多家西语媒体在 11 月 28–30 日报道中明确提及「本周日西班牙大选」（elecciones generales de este domingo），29-N 为真实事件，非虚构；官方结果待填，TO-FILL 22 处诚实占位。✓
- **其余事实（与趋势池一致，本轮抽查未发现矛盾）**：桥假九自治区＋梅利利亚名单（9+1 对 8+1，总数 17+2 自洽）；马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 冷杉 22.2 米；Plaza Mayor 市场 11-27–12-31、104 摊；El Gordo 2,870M、205 系列、100,000＋1,807 新球、净奖 400,000－20%×(400,000－40,000)＝328,000（逐项验算 ✓）；选民总数 35,958,711＋2,769,645＝38,728,356（逐项验算 ✓）；11-29→12-23 共 24 天（逐日验算 ✓）；D'Hondt 3% 门槛、350/176；68.2%（18:00）；P6 时间线 «23 DIC. — Se constituyen las nuevas Cortes, a las 10:00»。
- **P6 图表柱长非严格按比例**（前轮已说明，仍成立）：«EL CONGRESO» 176/174 两柱与 «¿CUÁNDO SE SABE EL RESULTADO?» 1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **P7 牛津年度词一句的时态**（前轮已说明，仍成立）：«Oxford anuncia la suya el 1 de diciembre»——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案不受影响，不列为问题。

### 4.8 8 版逐版看图

8 张 PNG 全部目检。除 D1/D2（P1，见 §一）与 O1（P2，核心继承，见 §一）外，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 佐证）。分版记录：

- P1：版式、刊头、页脚、快讯、图表均正常；**唯 D1、D2 两处出框**（已裁图确认）。
- P2：**O1 一处**（栏目标题出框，核心同款）；其余正常，桥假两表、日期表、练习区均齐整。
- P3：正常；Teatro Real 1853 照片与出处标注（Charles Clifford，公版）齐全；无出框。
- P4：正常；10 场赛程表齐整；C-1 新串已落地（正文 «Los dieciseisavos son del 15 al 17 de diciembre»）；无出框。
- P5：正常；Q75 桥接句 `Let op: na dejar de volgt de infinitief.` 印在题头正下方、Q75 上方，读者可见；无出框。
- P6：正常；两图带数字标注；TO-FILL 结果框诚实占位；无出框。
- P7：正常；**两处曾溢出的栏头（`ERRORES TÍPICOS　Veelgemaakte fouten`、`LA PALABRA　Het woord van de week`）均完整在框内**（P7 栏头修正复核通过）；中世纪祈祷书图注 «Manuscrito medieval — dominio público» 齐全；金句 8 句、读者园地、预告均正常。
- P8：正常；练习 A–H 与答案区 150 条齐全，范文与天鹅钢笔图（公版）齐全；P8 最小字号 10.125 pt（见 §二）。

---

## 五、核实通过清单（除 §一外）

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG / `.text.md` / print 文字层 / web 文字层四处计数一致，均为 22。无预写比分/席位/得票。
- **正文零席位数字（大选红线）**：前轮已核实（184/186/187 均 0 命中；132/133/134 仅为题号本身），本轮 TO-FILL 计数与 P6 正文复核未发现新增席位数字。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求**：KIT §6 已写明填数轮胜者须与正文一致（PP / Feijóo 为胜者）；本版结果框仍为 TO-FILL，无矛盾可犯。
- **P7 读者园地**：Marta 示例信明确标注 «（ejemplo, escrito por la redacción）»，附西班牙语＋荷兰语编辑部说明（无真实来信、承诺顺延 VOL.8），无编造来信。
- **P8 综合评估复测 P1–P7 事实属设计**：Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- **版式留白带**（前轮已定性，仍在）：P2/P3/P5/P6/P7 中部留白带仍在；SOP 未规定版面填满率，前轮定性为不阻塞的版式观察，按原定处理，未改，不计入问题。
- **第 2 轮结论的复核**：第 2 轮称「定稿（填数前）、0 个问题」，其 150 题重推、日期、门禁结论本轮独立重做后基本复现一致；**唯 P1 栏头出框（D1/D2）为第 2 轮漏检**——漏检原因是其 sweep 阈值 1890 粗于框缘 1862，且 occlusion 不查出框；本轮按任务要求跑 `boxtitle_check.py` 后检出。另：第 2 轮报告提及的「M1 P1 句号出框已由 es-ko fix1 同款修法处理」是 es-ko 版的事（韩语说明行出框 ~33 px，fix1 缩短文本修好）；**本版 es-nl 的 P1 栏头 flag 是另一组真实问题（D1/D2），不是 es-ko M1 的复现，也未被修过**，须按同款修法（缩短措辞或降字号）处理。

---

## 六、未验证清单

- 网站封面（cover.json / 封面块 / 动图）不在本版校对范围内，未核验。
- 实时外部事实中属填数轮范围者（Oxford 12 月 1 日公布结果——本轮校对日即 12 月 1 日，获胜者本版未写、无需改；RAE 12 月 3 日投票结果、官方选举结果）——建版时尚未发生，趋势池为核验依据；其结果属于填数轮/下期核对范围，不属于本轮定稿条件（D1/D2 除外）。
- **DLE 第 24 版事实（10 月 30 日发布、99,990 词条、约 209,000 义项）本轮未及外部再核实**：一次检索调用失败（工具侧错误，按指令未重复），第 1/2 轮已按趋势池核实通过；Q40/Q128 答案（99,990）不受影响，不列为问题。
- Dictionary.com «maxxing» 公布日期在次级来源中有 10 月 25 日与 10 月 26 日两种说法，本版写 10 月 25 日；无一题以此日期为答案，不列为问题。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push、不跑 insert.py、不跑 lint --write；未直接 import 本版 `content*.py`，源码只读 grep 核查，未覆写 P8 SVG）。

---

## 七、结论与后续

**结论：未定稿。问题 2 个（D1、D2），观察项 1 个（O1，核心继承，不阻塞）。**

- 修 D1、D2：缩短 P1 第 4 栏两处荷兰语栏头措辞（`Om de week te begrijpen`、`In dit nummer`），或按 P7 栏头先例只降字号，使 ink 右缘收进框右缘 1862 以内并留余量；修后仅 P1 SVG 变化，须重渲染 print/web PDF（取锁串行），并**按 SOP §8 从头再做一整轮全量校对**，直到一整轮零问题才算定稿。
- O1（P2 栏目标题出框 +102.5 px）为核心同款继承，不阻塞本版；是否修核心侧请协调员定夺。
- 其余：150 题逐题重推全对；C-1「del 15 al 17」三侧落地、旧串清零；Q75 `jugar` 五处闭环、`jugando` 全版清零；日期星期全对；GTA VI、剑桥/柯林斯年度词、RAE 投票、国王杯窗口、29-N 框架均经外部核实无误；print/web 文字层逐字节一致、P8 最小字号 10.125 pt；TO-FILL 22 处诚实占位；8 版目检除 D1/D2/O1 外无问题。

---

*校对员：独立校对员（W50 西班牙语 × 荷兰语版，第三轮）· 2026-12-01*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-nl-proof3/mine/`（本轮独立重跑全部输出）；前任 round3 员 08:56 日志在同一 scratch 目录上层（`gates-proof3.log`、`freeze-proof3.json`、`p8-compare-proof3.json`、`occlusion-proof3.json`、`boxtitle/`），本轮复现了其 boxtitle 结论并以像素扫查与裁图三重确认。*
