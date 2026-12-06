# 校对报告 — La Lucerna · VOL.7 · 西班牙语周报 × 荷兰语读者版（2026-W50）· 第二轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-nl/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-nl.pdf`（2,095,992 B）、web PDF `La-Lucerna-VOL7-es-nl-web.pdf`（401,093 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-nl.text.md`（47,557 B）、`ABSTRACT.txt`、注册表 `registry.json`
- **校对员**：独立校对员（第 2 轮，与构建者无关），本轮只认渲染成品；第 1 轮报告与构建者 KIT 仅作问题清单参考，全部结论逐项重做、不轻信
- **校对日期**：2026-12-01
- **依据**：SOP 全文（本地版；§8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）；核心 KIT 与核心校对仅作交叉参考，不作证据
- **结论：定稿（填数前）。** 本轮完整全量校对发现 **0 个问题**。第 1 轮唯一问题 F1（Q75）已修复并五处逐一核实；其余 149 题、全部机械门禁、8 版目检均通过。TO-FILL 22 处仍为待填状态，属填数轮范围，不属于本轮定稿条件。

---

## 一、Q75 修复核验（第 1 轮 F1 的闭环，五处逐一确认）

第 1 轮唯一问题：P5 Q75 答案键 `jugando` 应为 `jugar`（`dejar de + 不定式`），且只改键仍与 C 组题头「用动名词补全句子」自相矛盾。本轮逐一核实修复：

| 核验处 | 结果 | 证据 |
|---|---|---|
| P8 SVG `svg/p8-ejercicios.svg` | ✓ 印 `75. jugar — dejar de + infinitief` | grep 命中 1 次；`jugando` 0 命中 |
| print PDF 文字层 | ✓ 含 `75. jugar` 1 次 | `pdftotext` 导出；`jugando` 0 命中 |
| web PDF 文字层 | ✓ 含 `75. jugar` 1 次 | `pdftotext` 导出；`jugando` 0 命中 |
| `.text.md` | ✓ 第 1711 行 `75. jugar — dejar de + infinitief` | grep 命中；`jugando` 0 命中 |
| `registry.json` | ✓ 第 75 条 `key: "jugar"`、`note: "dejar de + infinitief"` | JSON 实测；`jugando` 0 命中 |
| 题头桥接句（矛盾消解） | ✓ P5 C 组题头下紧贴一行 `Let op: na dejar de volgt de infinitief.`（SVG y=2331.2，题头 y=2301.5；`.text.md` 第 1030 行，紧随第 1029 行题头 `Vul aan met het gerundium (-ando / -iendo).`；print/web 文字层各 1 次） | P5 卡片目检：注意句印在题头正下方、Q75 上方，读者可见 |
| `jugando` 全版清零 | ✓ 印刷品 0 命中（P5/P8 SVG、`.text.md`、registry、print/web 文字层、`content56.py`、`content8.py` 全为 0） | 仅存提及为 KIT §7 与第 1 轮报告中的修复叙述文字，非印刷内容 |

另核：P5 正文原句 `la gente no deja de jugar con él` 与新键一致，同一版自相矛盾已消除；Q76–Q78（`estudiando`／`cantando`／`viajando`，`estar + 动名词`）仍正确，C 组其余题目不受影响。

---

## 二、机械门禁复跑结果（独立复跑，非轻信 KIT 输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | 日志 `scratch-es-nl-proof2/p8extract-proof2.log` |
| `tools/p8.py compare`（对照当前已修复核心 `core-es/svg/p8-ejercicios.svg`） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（137/138 为翻译题，键本身即荷兰语句子，属工具说明的 informational 情形） | 日志 `scratch-es-nl-proof2/p8compare-proof2.log` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | 日志 `scratch-es-nl-proof2/occlusion-proof2.log`、`occlusion-proof2.json`（`flag_count: 0`） |
| `tools/freeze.py diff`（对照当前已修复核心 SVG） | exit 0；新增 CJK 字符 8，全部为全角空格 U+3000（家具分隔符）；新增 Latin 字符串 447（荷兰语讲解层，预期内）；长删除串逐条核查，全部为重切分残片／中文讲解层／家具译文，西班牙语正文无丢失（见 §四） | 日志 `scratch-es-nl-proof2/freeze-proof2.log`、`freeze-proof2.json`、`freeze-removed-long.log` |
| `sweep_text_overflow.py`（逐行测算字宽，查栏头/文本出框；仅跑 es-nl 一版） | **0 flags**（right>1890 或 y>2690） | 日志 `scratch-es-nl-proof2/sweep-proof2.log` |
| P7 栏头右缘实测（PIL 字宽测算） | 通过：`ERRORES TÍPICOS　Veelgemaakte fouten` 右缘 **1835.1**；`LA PALABRA　Het woord van de week` 右缘 **1834.5**；均在右栏盒内（盒右缘 1861，内容右缘 1890） | 日志 `scratch-es-nl-proof2/p7header-proof2.log`；P7 卡片目检两栏头完整在框内 |
| print/web PDF `pdftotext` | 通过：均为 **48,571 字节**，逐字节一致（`cmp` IDENTICAL）；均为 8 页，1462.5 × 2025 pt；TO-FILL 各 22 处 | `scratch-es-nl-proof2/print-proof2.txt`、`web-proof2.txt` |
| print/web PDF 文字层（PyMuPDF UTF-8 字节） | 通过：均为 **47,599 字节**，print 与 web 一致（第 1 轮实测 47,555 字节为修复前值；+44 字节 = 桥接句新增与 `jugando`→`jugar` 的净变化，与修复内容吻合） | 日志 `scratch-es-nl-proof2/p8fontsize-proof2.log` |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 391 个 span 的最小值；0 个 span < 9.75 pt），高于 SOP §1.1 下限 9.75 pt，与 KIT 一致 | 日志 `scratch-es-nl-proof2/p8fontsize-proof2.log` |
| 文件哈希与 KIT §9 核对 | 通过：print PDF SHA-256 `21985330…`、web PDF `49f52157…`、`.text.md` `d0e885e1…`、`ABSTRACT.txt` `e0eb11f2…`、8 张 SVG 哈希（P1 `b96ee371…`、P2 `0a038906…`、P3 `efbeb1c8…`、P4 `8c76a279…`、P5 `c0626811…`、P6 `e44c6c67…`、P7 `355f1a40…`、P8 `5aa741a2…`）与 KIT §9 所列值逐个一致 | 日志 `scratch-es-nl-proof2/hashes.log` |
| P8 印版答案 vs 注册表 | 通过：print 文字层解析出答案 150/150，编号 1–150 无缺；149/150 的键与注册表逐字一致，唯一例外 Q150 为范文指向（见 §三） | 日志 `scratch-es-nl-proof2/p8-vs-registry.log` |
| TO-FILL 残留 | **22 处**，`.text.md` / print 文字层 / web 文字层三处一致；分布 P1 7、P4 3、P6 12 | `grep -o TO-FILL` 逐处计数 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-nl-proof2/`。

附注：`tools/gates.py` 为 W47 荷兰语核心专用（硬编码 `2026-w47/core-nl`、VOL.4、`De-Lucerna-…` 文件名），不适用于 W50 es-nl，未跑；本轮按其门禁清单逐项用各共享工具单独复跑（上表），等效覆盖。

---

## 三、本轮全量校对覆盖与结果（SOP §8，从头全量，非只验已知点）

除 Q75 修复核验外，本轮发现 **0 个新问题**。以下逐项为独立核验记录（非复述 KIT 或第 1 轮）：

### 3.1 全部 150 题答案逐题重推（逐题重推，非机械比对）

150/150 正确。逐题重推记录（题号：重推结论）：

- P1（1–10）：1. `7` ✓（4–7 日）2. `23` ✓ 3. `16` ✓ 4. `22` ✓ 5. `350` ✓ 6. `176` ✓ 7. C ✓ 8. B ✓ 9. A ✓ 10. B ✓。
- P2（11–28）：11. `7` ✓ 12. `8` ✓ 13. `3` ✓ 14. `31` ✓ 15. `diciembre` ✓（月份小写，与 P2 课程一致）16. `he votado` ✓ 17. `has viajado` ✓ 18. `hemos visto` ✓ 19. `ha encendido` ✓ 20. `han comprado` ✓ 21. B ✓ 22. A ✓ 23. C ✓（四天 5–8 日）24. B ✓（11 月 21 日）；配对 25. c ✓ 26. a ✓ 27. b ✓ 28. d ✓。
- P3（29–46）：29. Verdadero ✓ 30. Falso ✓（El Gordo 为 22 日非 13 日）31. Verdadero ✓ 32. Falso ✓（词典 10 月 30 日发布）33. Verdadero ✓；34. `vela` ✓ 35. `belén` ✓ 36. `décimo` ✓ 37. `sillón` ✓ 38. `estreno` ✓；39. B ✓ 40. B ✓（99,990 词条）41. C ✓（三分之二）42. B ✓（周五 4 日）；43. `La tercera vela se enciende el domingo 13.` ✓ 44. `El Gordo se sortea el martes 22.` ✓ 45. `La RAE vota a su director el jueves 3.` ✓ 46. `Todos preguntan cuándo se enciende la vela.` ✓（间接疑问句不用问号）。
- P4（47–64）：47. A ✓ 48. B ✓（18:30）49. C ✓（21:00）50. B ✓（8 与 9 日）51. A ✓（12 月 1–3 日）；配对 52. b ✓ 53. d ✓ 54. a ✓ 55. c ✓；56. `más importante` ✓ 57. `muchísimos` ✓ 58. `peor` ✓ 59. `mejor` ✓；60. `El Barcelona ha sumado 12 puntos en la Champions.` ✓ 61. `El Madrid ha ganado cinco partidos.` ✓ 62. `La segunda ronda de la Copa ha empezado el 1 de diciembre.` ✓ 63. `El sorteo ha enfrentado al Sestao con el Villarreal.` ✓ 64. `El Real Madrid ha terminado primero la jornada 5.` ✓。
- P5（65–82）：65. A ✓（103,8M）66. C ✓（11 月 19 日）67. B ✓（«Candy»）68. C ✓（Bad Bunny 与 RaiNao）69. B ✓（exámenes）70. `emisora` ✓ 71. `canción` ✓ 72. `plantilla` ✓ 73. `exámenes` ✓ 74. `puente` ✓ **75. `jugar` ✓（第 1 轮 F1 已修复，见 §一）** 76. `estudiando` ✓ 77. `cantando` ✓ 78. `viajando` ✓；79. Verdadero ✓ 80. Falso ✓（Judeline 唱 «Besito»）81. Verdadero ✓ 82. Falso ✓（«GTA 6 Car Wash» 为洗车视频，非赛车游戏）。
- P6（83–100）：83. B ✓（176）84. A ✓（350）85. C ✓（pactar）86. B ✓（4 天）87. C ✓（11 月 29 日→12 月 23 日共 24 天，逐日验算）88. B ✓ 89. B ✓（周日 29 日 20:00 后）90. A ✓（按省分配）91. C ✓（3%）92. B ✓（provisional）93. B ✓（68,2%）94. A ✓（比 2023 年同期高约 15 个百分点）95. C ✓（稳定、多雾）96. B ✓（8–16 日）；97. `escrutinio` ✓ 98. `escaños` ✓ 99. `mayoría` ✓ 100. `pacto` ✓。
- P7（101–112）：101. `He votado` ✓ 102. `has viajado` ✓ 103. `hemos visto` ✓ 104. B ✓（Visto）105. `belén` ✓ 106. `villancico` ✓ 107. `alumbrado` ✓ 108. B ✓（un puesto）109. `human` ✓ 110. `mogging` ✓ 111. `arancel` ✓ 112. B ✓（12 月 1 日）。
- P8（113–150）：113. A ✓ 114. B ✓ 115. A ✓ 116. B ✓ 117. A ✓ 118. B ✓ 119. A ✓ 120. A ✓ 121. A ✓ 122. B ✓ 123. A ✓ 124. C ✓ 125. B ✓ 126. C ✓ 127. B ✓ 128. C ✓ 129. A ✓（Lucía）130. B ✓ 131. A ✓ 132. B ✓（«Dos ciudades, un puente»）133. `El domingo votamos en España.` ✓ 134. `El lunes hacemos puente en Madrid.` ✓ 135. `El viernes empieza la jornada 16.` ✓ 136. `¿A qué hora empieza el escrutinio?` ✓；翻译题 137. `Dinsdag is het feest van de Onbevlekte Ontvangenis.` ✓（«El martes es la Inmaculada.»）138. `Op maandag hebben we een brugdag in Madrid.` ✓（«El lunes hacemos puente en Madrid.»）139. `El escrutinio general es del 4 al 7 de diciembre.` ✓ 140. `Cada escaño tiene que contar.` ✓（«Elke zetel moet meetellen.»）；配对 141. b ✓ 142. c ✓ 143. d ✓ 144. a ✓；145. A ✓ 146. A ✓ 147. A ✓ 148. A ✓ 149. A ✓ 150. ✓（范文题，标注见范文）。

### 3.2 编号、级别、按版题量、题型

- 编号 1–150 连续无缺重（p8 extract 150/150；注册表 `registry.json` 150 条，`n` 1–150 连续；print 文字层解析答案 150/150）。
- 按级别（注册表实测）：**A2 47 / B1 75 / B2 28**，与 KIT 一致。
- 按版（注册表实测）：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150，与 KIT 一致。
- 按题型（注册表实测，荷兰语）：Zinnen aanvullen 47、Meerkeuze 51、Woorden combineren 12、Juist of onjuist 9、Zinnen vormen 7、Zinnen omvormen 6、Gatentekst 13、Vertalen 4、Schrijven 1，与 KIT 一致。
- P8 范文 «Mi puente de diciembre»：源码 `content8.py` 的 `MODELO` 经 AST 取值实测 **99 词**，与 KIT 一致；内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。

### 3.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、GTA VI 发售 11-19 周四、马德里灯光 11-21 周六）。日志 `scratch-es-nl-proof2/weekdays.log`。

### 3.4 西班牙语正文冻结核查（freeze 差分 + 全文精读）

- freeze 差分 exit 0：新增 CJK 仅 8 个全角空格 U+3000（家具分隔符）；新增 Latin 447 条均为荷兰语讲解层。
- 长删除串（≥20 字符）逐条核查，全部非内容丢失：P1–P7 的 `LUCERNA SPANISH WEEKLY`（页脚家具已译为 `SPAANS WEEKBLAD`）、`Para entender la semana`（栏目标题已译为荷兰语 `Om de week te begrijpen`）、`mayoría absoluta es 176`／`el escrutinio general `／`he/has/ha + -ado/-ido`／`Rosalía, Judeline, Bb trickz`／`el lavado de coches `／`una semana en España`／`· el pleno de victorias `／`escrutinio · escaño ·`（重切分残片，原文均完整保留在本版 SVG／文本中；`pleno de victorias` 在 P4 SVG 内即完整存在）；P8 的长删除串均为核心版中文注答案串（如 `75. jugar — dejar de + infinitivo`）被荷兰语注答案串替换所致，键本身（`jugar`、`he votado` 等）均完整保留。
- 全文精读（文本导出 1,933 行 + 8 张 PNG）：拼写、重音、性数配合、变位、标点、重复词、截断句无问题。抽查与第 1 轮一致：`dieciseisavos`、`previsiblemente`、`wéstern`、`turistificación`／`basuraleza` 拼写正确；`el puente` 阳性（P7 诊所 «La puente es larga» → «El puente es largo» 正确）；日期格式 «el 7 de diciembre»（P2 专栏与 P7 诊所一致）；`cuando + 将来虚拟式`（«Cuando se sepa el resultado» 正确）；P7 序数词与冠词（`la 24.ª edición`、`el tercer mandato`）正确。

### 3.5 讲解层：荷兰语原生、无中文残留、逐项对照正文

- `.text.md` 中 CJK 表意字符 **0 个**（仅 102 个全角空格 U+3000 作家具分隔符，无其他 CJK 区字符）；版源码 `content*.py`／`bslib4.py` 中汉字 **0 个**。
- P1–P7 全部译注/词表逐项核对，注释词均真实出现在正文里；荷兰语为原生写法，无机器翻译腔。抽查与第 1 轮一致：P7 金句译文、P7 诊所说明、P8 答案简析、P2 桥假表——语法、搭配、术语均正确。
- P8 答案简析 137/138 为荷兰语译文键，与西班牙语原文对照准确；`hacer puente` → `een brugdag hebben` 译法正确。
- `.text.md` 标题行已为正确 slug `# 2026-w50-es-nl`（KIT §7 所述旧标题错误已修正）。

### 3.6 目录、跨版引用、页码、金句、页脚

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7（«las mejores salen en la página 7, Cartas de los lectores»）、P3→P4、P4→P6 的版面指引均指向正确版面；P1 «UNA SEMANA, TRES CITAS» 三事（周一 7 桥假、周二 8 Inmaculada＋Barça–City、周日 13 第三支蜡烛＋Atlético–Valencia）与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场：La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu 均正确；周一 14 日 Espanyol–Celta 标注 «fuera de esta semana» 正确）。
- P7 本周金句 8/8：逐字核对正文与 P7——8 句均在 P1–P6 正文 SVG 原句出现且与 P7 引用逐字一致，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。注：`.text.md` 导出因栏位交错会把 P3 金句与 P6 金句拆散，属导出排序所致，以 SVG（印刷源）为准核实通过。
- 页脚 `La Lucerna　SPAANS WEEKBLAD VOL.7　TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS` 与 `Pagina {n} van 8` 共 8 版齐全；刊头 VOL.7、刊期 «SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026» 正确。

### 3.7 事实抽查（对照趋势池 + 第 1 轮已公开复核的来源，不重复联网）

- 桥假九自治区＋梅利利亚名单与趋势池 T-02 一致；其余 8 个自治区＋Ceuta 周一上班，17 个自治区＋2 自治市总数自洽。
- 马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 冷杉 22.2 米；Plaza Mayor 市场 11-27–12-31、104 摊；Belén 500＋人物、约 130 m²；El Gordo 2,870M、205 系列、100,000＋1,807 新球、净奖 400,000－20%×(400,000－40,000)＝328,000 ✓（逐项验算）。
- GTA VI 2026 年 11 月 19 日发售：第 1 轮已公开复核通过（Rockstar 官方公告）；本版正文与之一致。
- 年度词：Cambridge «human»、Collins «mogging»（11 月 3 日）、Dictionary.com «maxxing»（10 月 25 日）、Oxford 12 月 1 日公布、候选 doomerism / microdrama / post-literate / slopaganda——第 1 轮已公开复核通过；Q109–Q112 答案不受影响。
- 选民总数加法 35,958,711＋2,769,645＝38,728,356 ✓（逐项验算）；11-29→12-23 共 24 天 ✓；D'Hondt 3% 门槛、350/176 ✓；68.2%（18:00）与「比 2023 年同一时刻高约 15 个百分点」与趋势池一致；P6 时间线 «23 DIC. — Se constituyen las nuevas Cortes, a las 10:00» 与趋势池 T-15 一致。
- LaLiga J16 与欧冠 J6 全部赛程与时间、RAE 12-03 投票与三分之二规则、DLE 10-30 发布与 99,990 词条／约 209,000 义项、圣诞消费 482.90 欧元与 31% 用 AI，均与趋势池一致。

### 3.8 8 版逐版看图

8 张 PNG 全部目检，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 与扫查 0 flags 佐证）。重点复核：**P7 两处栏头均完整在框内**（`ERRORES TÍPICOS　Veelgemaakte fouten`、`LA PALABRA　Het woord van de week`，字号已为修正后的 18.5／20，实测右缘 1835.1／1834.5，盒右缘 1861）。图片与出处：P1 投票箱线描标注 «Ilustración de la redacción, no una fotografía»＋«Ilustración: La Lucerna»；P3 Teatro Real 1853 照片标注 «Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)»；P7 中世纪祈祷书图注 «Manuscrito medieval — dominio público»；P8 天鹅钢笔 «Pluma de cisne — dominio público (Wikimedia Commons)»。

---

## 四、核实通过清单

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；`.text.md` / print 文字层 / web 文字层三处计数一致，均为 22。无预写比分/席位/得票。
- **正文零席位数字（大选红线）**：PDF 文字层检索 184/186/187 均 0 命中；132/133/134 各 2 次出现，均为题号 132–134 本身（P8 题干一次＋答案一次），无席位数字。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求**：KIT §6 已写明填数轮胜者须与正文一致（PP / Feijóo 为胜者）；本版结果框仍为 TO-FILL，无矛盾可犯。
- **P7 栏头溢出修正已复核通过**：本轮扫查 0 标记、PIL 实测右缘 1835.1／1834.5（盒内）、P7 PNG 目检两栏头均完整在盒内；`occlusion_audit.py` 只查重叠、不查出框，本轮以扫查脚本＋字宽实测补足该维度，未发现其他出框。
- **ABSTRACT.txt**：一行荷兰语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、brugweek、El Gordo、La Liga 第 16 轮、Champions、GTA VI）、150 题与 A2–B2 分级，事实只取本期内容；SHA 与 KIT §9 一致。
- **P7 读者园地**：Marta 示例信明确标注 «（ejemplo, escrito por la redacción）»，附西班牙语＋荷兰语编辑部说明（无真实来信、承诺顺延 VOL.8），无编造来信。
- **P6 图表柱长非严格按比例**（核心 round2 §四已说明，仍成立）：«EL CONGRESO» 176/174 两柱与 «¿CUÁNDO SE SABE EL RESULTADO?» 1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **P7 牛津年度词一句的时态**（核心 round2 §五已说明，仍成立）：«Oxford anuncia la suya el 1 de diciembre»——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案不受影响，不列为问题。
- **P8 综合评估复测 P1–P7 事实属设计**：Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- **版式留白带**（核心 round1 F10，仍在）：P2/P3/P5/P6/P7 中部留白带仍在（P5 第 2–4 栏中部最明显）；SOP 未规定版面填满率，第 1 轮本身定性为不阻塞的版式观察，按原定处理，未改，不计入问题。
- **PyMuPDF 文字层字节 47,599 vs 第 1 轮 47,555**：差值 +44 字节为 Q75 修复本身所致（桥接句新增＋键改动），print 与 web 双向一致，不构成问题。

---

## 五、未验证清单

- 网站封面（cover.json / 封面块 / 动图）不在本版校对范围内，未核验。
- 实时外部事实中属填数轮范围者（Oxford 12 月 1 日公布结果、RAE 12 月 3 日投票结果、官方选举结果）——建版时尚未发生，趋势池为核验依据；其结果属于填数轮/下期核对范围，不属于本轮定稿条件。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push）。

---

## 六、结论

**本轮完整全量校对发现 0 个问题。结论：定稿（填数前）。**

第 1 轮唯一问题 F1（P5 Q75 答案键 `jugando` 应为 `jugar`，`dejar de + 不定式`）已修复：五处（P8 SVG、print 文字层、web 文字层、`.text.md`、registry.json）逐一核实均印新键 `75. jugar — dejar de + infinitief`，`jugando` 全版 0 命中；C 组题头下已补荷兰语注意句 `Let op: na dejar de volgt de infinitief.`，题头与答案不再矛盾。P7 两处栏头复核通过（实测右缘 1835.1／1834.5，均在盒内）。其余全量重查（150 题答案逐题重推、日期星期、级别徽章、讲解层、TO-FILL、金句、跨版引用、事实来源、8 版看图、全部机械门禁）未发现任何问题。TO-FILL 22 处待填数轮补填。

---

*校对员：独立校对员（W50 西班牙语 × 荷兰语版，第二轮）· 2026-12-01*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-nl-proof2/`*
