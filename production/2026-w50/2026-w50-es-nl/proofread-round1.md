# 校对报告 — La Lucerna · VOL.7 · 西班牙语周报 × 荷兰语读者版（2026-W50）· 第一轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-nl/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-nl.pdf`（2,095,961 B）、web PDF `La-Lucerna-VOL7-es-nl-web.pdf`（401,060 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-nl.text.md`（47,514 B）、`ABSTRACT.txt`、注册表 `registry.json`
- **校对员**：独立校对员（第 1 轮，与构建者无关），本轮只认渲染成品；构建者 KIT 仅作参考，全部结论自行核验
- **校对日期**：2026-11-30
- **依据**：SOP 全文（本地版 commit 1462daca，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）；核心 KIT 与核心校对 round1/round2 仅作交叉参考，不作证据
- **结论：本轮完整全量校对发现 1 个主要问题（F1，答案键错误）——不定稿。** 其余核验项全部通过（见 §三、§四）。按 SOP §8 循环规则：修复构建源码 → 整期重渲染 → 从头再做一轮全量校对，直到一整轮零问题。

---

## 一、机械门禁复跑结果（独立复跑，非轻信 KIT 输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | 日志 `scratch-es-nl-proof1/p8extract-proof1.log` |
| `tools/p8.py compare`（对照 freeze-baseline 复现核心 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（137/138 为翻译题，键本身即荷兰语句子，属工具说明的 informational 情形） | 日志 `scratch-es-nl-proof1/p8compare-baseline-proof1.log` |
| `tools/p8.py compare`（对照已发核心 `core-es/svg/p8-ejercicios.svg`） | **PARSE_FAIL**（core 侧文件只含 38 条答案，见 KIT §7 注；不是本版问题） | 日志 `scratch-es-nl-proof1/p8compare-proof1.log` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | 日志 `scratch-es-nl-proof1/occlusion-proof1.log`、`occlusion-proof1.json`（`flag_count: 0`） |
| `tools/freeze.py diff`（对照已发核心 SVG，freeze5） | exit 0；新增 CJK 字符 8，全部为全角空格 U+3000（家具分隔符）；新增 Latin 字符串 469（荷兰语讲解层，预期内）；长西班牙语删除串逐条核查，全部为重切分残片、原文完整保留在本版文本中（见 §四） | 日志 `scratch-es-nl-proof1/freeze5-proof1.log`、`freeze5-proof1.json` |
| `tools/freeze.py diff`（对照 freeze-baseline 复现核心，freeze4） | exit 0；结论相同（新增 CJK 8 = U+3000；新增 Latin 445） | 日志 `scratch-es-nl-proof1/freeze4-proof1.log`、`freeze4-proof1.json` |
| `sweep_text_overflow.py`（逐行测算字宽，查栏头/文本出框） | **0 flags**（right>1890 或 y>2690）；P7 两处栏头溢出修正已复核通过（见 §四） | 日志 `scratch-es-nl-proof1/sweep-proof1.log` |
| print/web PDF `pdftotext` | 通过：均为 **48,528 字节**，逐字节一致（`cmp` IDENTICAL）；均为 8 页，1462.5 × 2025 pt；TO-FILL 各 22 处 | `scratch-es-nl-proof1/print-proof1.txt`、`web-proof1.txt` |
| print/web PDF 文字层（PyMuPDF UTF-8 字节） | 通过：均为 **47,555 字节**，与 KIT §1/§7 所列值一致（pdftotext 的 48,528 字节为另一工具的计数口径，两工具下 print 与 web 均一致） | 本轮实测 |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（答案区 191 个 span 的最小值；中位数 10.125 pt），高于 SOP §1.1 下限 9.75 pt，与 KIT 一致 | 本轮实测（PyMuPDF） |
| 文件哈希与 KIT §9 核对 | 通过：print PDF SHA-256 `76ce9933…`、web PDF `31d5086f…`、`.text.md` `5ec56b6d…` 与 KIT §9 所列值逐个一致 | 本轮实测（`sha256sum`） |
| TO-FILL 残留 | **22 处**，`.text.md` / print 文字层 / web 文字层三处一致；分布 P1 7、P4 3、P6 12 | `grep -o TO-FILL` 逐处计数 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-nl-proof1/`。

附注：`tools/gates.py` 为 W47 荷兰语核心专用（硬编码 `2026-w47/core-nl`、VOL.4、`De-Lucerna-…` 文件名），不适用于 W50 es-nl，未跑；本轮按其门禁清单逐项用各共享工具单独复跑（上表），等效覆盖。

---

## 二、问题清单（1 项主要问题）

### F1（主要，阻塞定稿）：P5 Q75 答案键错误——`dejar de` 后须接不定式，键印 `jugando` 是错的

- **位置**：P5 练习 C「EL GERUNDIO」第 75 题；P8 答案区「— Pagina 5 —」第 75 条；注册表 `registry.json` 第 75 条；构建源码 `content56.py` 第 90–91 行。
- **题干（P5 印版，逐字）**：`La gente no deja de ___ a GTA VI. (jugar)`
- **现印答案键（P8 印版，逐字）**：`75. jugando — jugar → jugando`
- **正确键**：`jugar`。`dejar de + 不定式` 是固定结构（表示“不再做某事”）；`dejar de` 后绝不接动名词。`La gente no deja de jugar a GTA VI`（人们一直在玩 GTA VI）才是正确句子；`*no deja de jugando` 不合语法。
- **本版内部自相矛盾的证据（同一页上）**：P5 正文同一句的正确形式就印在同一版：`El juego no se apaga porque la gente no deja de jugar con él.`（P5 正文末段，逐字）——正文用 `jugar`，练习键却印 `jugando`，同一版自相矛盾。
- **与题组设计冲突**：Q75 所在的 C 组题头指令为 `Vul aan met het gerundium (-ando / -iendo)`（用动名词填空），但本题题干的 `dejar de` 强制要求不定式——本题按现有题干根本不属于动名词练习。同组 Q76–Q78 均无此问题（`estar + 动名词`：`estudiando`、`cantando`、`viajando`，三题全部正确）。
- **错误来源（核心级，非本版独有）**：核心 `core-es/content56.py` 第 91 行同一题干、同一键 `jugando`；核心校对 round2 §3.1 误将 Q75–Q78 一并判为正确（“动名词 Q75–78（jugando、estudiando、cantando、viajando）✓”）。本版由核心扩散，逐字继承该错误。本版构建者与核心 round2 均未发现。
- **建议修复**：核心级修复，须同步到核心与全部已扩散的 fan-out 版（本版不能只改荷兰语版，否则与核心脱钩）：
  1. 最小修复（保题干）：键改为 `jugar`，注改为 `dejar de + infinitivo`；并把本题移出 C 组动名词练习（或在题头加例外说明），否则题头指令与本题答案自相矛盾。
  2. 更干净的修复（保题组）：题干改用动名词支配结构，如 `La gente sigue ___ a GTA VI. (jugar)` → 键 `jugando`，与 C 组指令一致；但此改动须同步改 P5 正文呼应句与否由修复者定（正文 `no deja de jugar` 本身正确，无须动）。
  两种方案择一，不得只改键不改题头、也不得只改题干不改键。修复后按 SOP §8 重渲染并从头再做一轮全量校对。
- **参考**：Real Academia Española, *Nueva gramática de la lengua española*：`dejar de + infinitivo`；另见 P5 正文原句（本版内证）。

---

## 三、本轮全量校对覆盖与结果（SOP §8，从头全量，非只验已知点）

除 F1 外，本轮发现 **0 个新问题**。以下逐项为独立核验记录（非复述 KIT）：

### 3.1 全部 150 题答案逐题复核（逐题重推，非机械比对）

149/150 正确，唯一错误为 F1（Q75）。其余逐题重推记录（题号：重推结论）：

- P1（1–10）：1. `7` ✓（4–7 日）2. `23` ✓ 3. `16` ✓ 4. `22` ✓ 5. `350` ✓ 6. `176` ✓ 7. C ✓ 8. B ✓ 9. A ✓ 10. B ✓。
- P2（11–28）：11. `7` ✓ 12. `8` ✓ 13. `3` ✓ 14. `31` ✓ 15. `diciembre` ✓（月份小写，与 P2 课程一致）16. `he votado` ✓ 17. `has viajado` ✓ 18. `hemos visto` ✓ 19. `ha encendido` ✓ 20. `han comprado` ✓ 21. B ✓ 22. A ✓ 23. C ✓（四天 5–8 日）24. B ✓（11 月 21 日）；配对 25. c ✓ 26. a ✓ 27. b ✓ 28. d ✓。
- P3（29–46）：29. Verdadero ✓ 30. Falso ✓（El Gordo 为 22 日非 13 日）31. Verdadero ✓ 32. Falso ✓（词典 10 月 30 日发布）33. Verdadero ✓；34. `vela` ✓ 35. `belén` ✓ 36. `décimo` ✓ 37. `sillón` ✓ 38. `estreno` ✓；39. B ✓ 40. B ✓（99,990 词条）41. C ✓（三分之二）42. B ✓（周五 4 日）；43. `La tercera vela se enciende el domingo 13.` ✓ 44. `El Gordo se sortea el martes 22.` ✓ 45. `La RAE vota a su director el jueves 3.` ✓ 46. `Todos preguntan cuándo se enciende la vela.` ✓（间接疑问句不用问号）。
- P4（47–64）：47. A ✓ 48. B ✓（18:30）49. C ✓（21:00）50. B ✓（8 与 9 日）51. A ✓（12 月 1–3 日）；配对 52. b ✓ 53. d ✓ 54. a ✓ 55. c ✓；56. `más importante` ✓ 57. `muchísimos` ✓ 58. `peor` ✓ 59. `mejor` ✓；60. `El Barcelona ha sumado 12 puntos en la Champions.` ✓ 61. `El Madrid ha ganado cinco partidos.` ✓ 62. `La segunda ronda de la Copa ha empezado el 1 de diciembre.` ✓ 63. `El sorteo ha enfrentado al Sestao con el Villarreal.` ✓ 64. `El Real Madrid ha terminado primero la jornada 5.` ✓。
- P5（65–82）：65. A ✓（103,8M）66. C ✓（11 月 19 日）67. B ✓（«Candy»）68. C ✓（Bad Bunny 与 RaiNao）69. B ✓（exámenes）70. `emisora` ✓ 71. `canción` ✓ 72. `plantilla` ✓ 73. `exámenes` ✓ 74. `puente` ✓ **75. ✗ 见 F1** 76. `estudiando` ✓ 77. `cantando` ✓ 78. `viajando` ✓；79. Verdadero ✓ 80. Falso ✓（Judeline 唱 «Besito»）81. Verdadero ✓ 82. Falso ✓（«GTA 6 Car Wash» 为洗车视频，非赛车游戏）。
- P6（83–100）：83. B ✓（176）84. A ✓（350）85. C ✓（pactar）86. B ✓（4 天）87. C ✓（24 天）88. B ✓ 89. B ✓（周日 29 日 20:00 后）90. A ✓（按省分配）91. C ✓（3%）92. B ✓（provisional）93. B ✓（68,2%）94. A ✓（比 2023 年同期高约 15 个百分点）95. C ✓（稳定、多雾）96. B ✓（8–16 日）；97. `escrutinio` ✓ 98. `escaños` ✓ 99. `mayoría` ✓ 100. `pacto` ✓。
- P7（101–112）：101. `He votado` ✓ 102. `has viajado` ✓ 103. `hemos visto` ✓ 104. B ✓（Visto）105. `belén` ✓ 106. `villancico` ✓ 107. `alumbrado` ✓ 108. B ✓（un puesto）109. `human` ✓ 110. `mogging` ✓ 111. `arancel` ✓ 112. B ✓（12 月 1 日）。
- P8（113–150）：113. A ✓ 114. B ✓ 115. A ✓ 116. B ✓ 117. A ✓ 118. B ✓ 119. A ✓ 120. A ✓ 121. A ✓ 122. B ✓ 123. A ✓ 124. C ✓ 125. B ✓ 126. C ✓ 127. B ✓ 128. C ✓ 129. A ✓（Lucía）130. B ✓ 131. A ✓ 132. B ✓（«Dos ciudades, un puente»）133. `El domingo votamos en España.` ✓ 134. `El lunes hacemos puente en Madrid.` ✓ 135. `El viernes empieza la jornada 16.` ✓ 136. `¿A qué hora empieza el escrutinio?` ✓；翻译题 137. `Dinsdag is het feest van de Onbevlekte Ontvangenis.` ✓（«El martes es la Inmaculada.»）138. `Op maandag hebben we een brugdag in Madrid.` ✓（«El lunes hacemos puente en Madrid.»）139. `El escrutinio general es del 4 al 7 de diciembre.` ✓ 140. `Cada escaño tiene que contar.` ✓（«Elke zetel moet meetellen.»）；配对 141. b ✓ 142. c ✓ 143. d ✓ 144. a ✓；145. A ✓ 146. A ✓ 147. A ✓ 148. A ✓ 149. A ✓ 150. ✓（范文题，标注见范文）。

### 3.2 编号、级别、按版题量、题型

- 编号 1–150 连续无缺重（p8 extract 150/150；注册表 `registry.json` 150 条，`n` 1–150 连续）。
- 按级别（注册表实测）：**A2 47 / B1 75 / B2 28**，与 KIT 一致。
- 按版（注册表实测）：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150，与 KIT 一致。
- 按题型（注册表实测，荷兰语）：Zinnen aanvullen 47、Meerkeuze 51、Woorden combineren 12、Juist of onjuist 9、Zinnen vormen 7、Zinnen omvormen 6、Gatentekst 13、Vertalen 4、Schrijven 1，与 KIT 一致。
- P8 范文 «Mi puente de diciembre»：源码 `MODELO` 实测 **99 词**，与 KIT 一致；内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。

### 3.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、GTA VI 发售 11-19 周四、马德里灯光 11-21 周六）。

### 3.4 西班牙语正文冻结核查（freeze 差分 + 全文精读）

- freeze 差分 exit 0：新增 CJK 仅 8 个全角空格 U+3000（家具分隔符）；新增 Latin 469 条均为荷兰语讲解层；P1–P7 无长西班牙语删除串——仅有的 5 条长删除串（`mayoría absoluta es 176`、`Rosalía, Judeline, Bb trickz`、`una semana en España`、`escrutinio · escaño ·` 及 P8 的 6 条答案切分残片）逐条核查，原文均完整保留在本版文本中，属重切分残片，非内容丢失。
- 西班牙语正文与核心 round2 定稿一致（本版构建于核心 fix3 之前，但核心 fix3 的改动——Q75 除外——均不在本版西班牙语正文内；F1 的 Q75 错误在核心与本版中同源存在）。
- 全文精读（文本导出 1,932 行 + 8 张 PNG）：拼写、重音、性数配合、变位、标点、重复词、截断句无问题（F1 除外）。抽查：`dieciseisavos`、`previsiblemente`、`wéstern`、`turistificación`/`basuraleza` 拼写正确；`el puente` 阳性（P7 诊所 «La puente es larga» → «El puente es largo» 正确）；日期格式 «el 7 de diciembre»（P2 专栏与 P7 诊所一致）；`cuando + 将来虚拟式`（«Cuando se sepa el resultado» 正确）；P7 序数词与冠词（`la 24.ª edición`、`el tercer mandato`）正确。

### 3.5 讲解层：荷兰语原生、无中文残留、逐项对照正文

- `.text.md` 中 CJK 表意字符 **0 个**（仅 102 个全角空格 U+3000 作家具分隔符）；版源码 `content*.py`／`bslib4.py` 中汉字 **0 个**。
- P1–P7 全部译注/词表逐项核对，注释词均真实出现在正文里（如 P1 el escrutinio general / el voto exterior (CERA) / la proclamación / la mayoría absoluta；P2 el puente / trasladar / laborable / la Inmaculada；P3 la vela / la corona / el belén / el sillón / el estreno；P4 la jornada / la fase liga / el pleno de victorias / la eliminatoria / el modesto；P5 la emisora / la plantilla / el lavado de coches / repasar / el modo estudio；P7 belén / villancico / alumbrado / caseta / pista de hielo、human / mogging / maxxing）。
- 荷兰语为原生写法，无机器翻译腔，抽查：P7 金句译文（`De officiële telling is van 4 tot 7 december.`／`Het nieuwe parlement wordt geïnstalleerd op 23 december.`／`Een uitslag lezen is ook de datum ervan lezen.`）、P7 诊所说明（`Na he volgt het voltooid deelwoord.`／`Puente is mannelijk.`／`Na cuando volgt de toekomende tijd in de aanvoegende wijs.`）、P8 答案简析（`Herverkiezing: twee derde van de stemmen nodig`／`Een indirecte vraag heeft geen vraagteken`／`Zonder meerderheid: onderhandelen en een pact sluiten`／`Om 18:00 uur had al 68,2% van de kiezers gestemd`）、P2 桥假表（`maandag vrij: 9 regio's + Melilla`／`donderdag alleen Navarra: Franciscus Xaverius`）——语法、搭配、术语均正确。
- P8 答案简析 137/138 为荷兰语译文键（`Dinsdag is het feest van de Onbevlekte Ontvangenis.`／`Op maandag hebben we een brugdag in Madrid.`），与西班牙语原文对照准确；`hacer puente` → `een brugdag hebben` 译法正确。

### 3.6 目录、跨版引用、页码、金句、页脚

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7（«las mejores salen en la página 7, Cartas de los lectores»）、P3→P4、P4→P6 的版面指引均指向正确版面；P1 «UNA SEMANA, TRES CITAS» 三事（周一 7 桥假、周二 8 Inmaculada＋Barça–City、周日 13 第三支蜡烛＋Atlético–Valencia）与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场：La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu 均正确；周一 14 日 Espanyol–Celta 标注 «fuera de esta semana» 正确）。
- P7 本周金句 8/8：逐字核对正文与 P7——8 句均在 P1–P6 正文原句出现且与 P7 引用逐字一致，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。
- 页脚 `La Lucerna　SPAANS WEEKBLAD VOL.7　TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS` 与 `Pagina {n} van 8` 共 8 版齐全；刊头 VOL.7、刊期 «SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026» 正确；P1 顶栏 «TELWEEK　UITSLAG VOLGT NOG»（计票周，结果待公布）为荷兰语讲解层新增标签，措辞可接受。

### 3.7 事实抽查（对照趋势池 + 公开网络复核）

- 桥假九自治区＋梅利利亚名单与趋势池 T-02 一致；其余 8 个自治区＋Ceuta 周一上班，17 个自治区＋2 自治市总数自洽。
- 马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 冷杉 22.2 米；Plaza Mayor 市场 11-27–12-31、104 摊；Belén 500＋人物、约 130 m²；El Gordo 2,870M、205 系列、100,000＋1,807 新球、净奖 400,000－20%×(400,000－40,000)＝328,000 ✓。
- GTA VI 2026 年 11 月 19 日发售：公开复核通过——Rockstar 官方公告 «Grand Theft Auto VI will now release on Thursday, November 19, 2026»（https://www.rockstargames.com/newswire/article/ak3ak31a49a221/grand-theft-auto-vi-is-now-set-to-launch-november-19-2026）；Take-Two 2026 年 6 月 24 日通告同日。
- 年度词：Cambridge «human»、Collins «mogging»（11 月 3 日）、Dictionary.com «maxxing»（10 月 25 日）、Oxford 12 月 1 日公布、候选 doomerism / microdrama / post-literate / slopaganda——公开复核通过（https://www.thewordfinder.com/blog/word-of-the-year/；另见 https://intersub.cc/en/blog/word-of-the-year-2026）。注：个别次级来源把 Cambridge 公布日写为 11 月 17 日，多数来源与本报一致为 11 月 18 日，Q109 键（human）不受影响，不列为问题。
- 选民总数加法 35,958,711＋2,769,645＝38,728,356 ✓；11-29→12-23 共 24 天 ✓；D'Hondt 3% 门槛、350/176 ✓；68.2%（18:00）与「比 2023 年同一时刻高约 15 个百分点」与趋势池一致；P6 时间线 «23 DIC. — Se constituyen las nuevas Cortes, a las 10:00» 与趋势池 T-15（«constitución de las Cortes (23 dic, 10:00)»）一致。
- LaLiga J16 与欧冠 J6 全部赛程与时间、RAE 12-03 投票与三分之二规则、DLE 10-30 发布与 99,990 词条／约 209,000 义项、圣诞消费 482.90 欧元与 31% 用 AI，均与趋势池一致。

### 3.8 8 版逐版看图

8 张 PNG 全部目检，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 与扫查 0 flags 佐证）。图片与出处：P1 投票箱线描标注 «Ilustración de la redacción, no una fotografía»＋«Ilustración: La Lucerna»；P3 Teatro Real 1853 照片标注 «Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)»；P7 中世纪祈祷书图注 «Manuscrito medieval — dominio público»；P8 天鹅钢笔 «Pluma de cisne — dominio público (Wikimedia Commons)»。

---

## 四、核实通过清单

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；`.text.md` / print 文字层 / web 文字层三处计数一致，均为 22。无预写比分/席位/得票。
- **正文零席位数字（大选红线）**：PDF 文字层检索 132/133/134/184/186/187 均无命中——仅有的 132/133/134 出现为题号 132–134 本身。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求**：KIT §6 已写明填数轮胜者须与正文一致（PP / Feijóo 为胜者）；本版结果框仍为 TO-FILL，无矛盾可犯。
- **P7 栏头溢出修正已复核通过**：KIT §8 所述两处（`ERRORES TÍPICOS　Veelgemaakte fouten` 右缘曾 1946、超 85px；`LA PALABRA　Het woord van de week` 右缘曾 1903、超 42px）——本轮扫查 0 标记，P7 PNG 目检两栏头均完整在盒内（右缘约 1852／1851）；`occlusion_audit.py` 只查重叠、不查出框，本轮以扫查脚本补足该维度，未发现其他出框。
- **ABSTRACT.txt**：一行荷兰语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、brugweek、El Gordo、La Liga 第 16 轮、Champions、GTA VI）、150 题与 A2–B2 分级，事实只取本期内容。
- **P7 读者园地**：Marta 示例信明确标注 «（ejemplo, escrito por la redacción）»，附西班牙语＋荷兰语编辑部说明（无真实来信、承诺顺延 VOL.8），无编造来信。
- **P6 图表柱长非严格按比例**（核心 round2 §四已说明，仍成立）：«EL CONGRESO» 176/174 两柱与 «¿CUÁNDO SE SABE EL RESULTADO?» 1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **P7 牛津年度词一句的时态**（核心 round2 §五已说明，仍成立）：«Oxford anuncia la suya el 1 de diciembre»——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案不受影响，不列为问题。
- **P8 综合评估复测 P1–P7 事实属设计**：Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- **版式留白带**（核心 round1 F10，仍在）：P2/P3/P5/P6/P7 中部留白带仍在（P5 第 2–4 栏中部最明显）；SOP 未规定版面填满率，Round1 本身定性为不阻塞的版式观察，按原定处理，未改，不计入问题。

---

## 五、未验证清单

- 网站封面（cover.json / 封面块 / 动图）不在本版校对范围内，未核验。
- 实时外部事实中属填数轮范围者（Oxford 12 月 1 日公布结果、RAE 12 月 3 日投票结果、官方选举结果）——建版时尚未发生，趋势池为核验依据；其结果属于填数轮/下期核对范围，不属于本轮定稿条件。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push）。

---

## 六、结论

**本轮完整全量校对发现 1 个主要问题：F1（P5 Q75 答案键 `jugando` 应为 `jugar`，`dejar de + 不定式`）。结论：不定稿。**

F1 为核心级错误（核心 `content56.py` 同源），修复须在核心改源码并同步全部 fan-out 版，修复后重渲染并从头再做一轮全量校对（SOP §8 循环规则），直到一整轮零问题。F1 之外，本轮全量重查（150 题答案逐题重推、日期星期、级别徽章、讲解层、TO-FILL、金句、跨版引用、事实来源、8 版看图、全部机械门禁）未发现其他问题。

---

*校对员：独立校对员（W50 西班牙语 × 荷兰语版，第一轮）· 2026-11-30*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-nl-proof1/`*
