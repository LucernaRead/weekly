# 校对报告 · 第 1 轮 — 2026-w50 西班牙语 × 韩语读者版（es-ko）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对员（第 1 轮），2026-11-30
- 校对对象：`production/2026-w50/2026-w50-es-ko/`（print PDF / web PDF / `.text.md` / `ABSTRACT.txt` / 8 张 SVG + 8 张卡片）
- 对照：`production/2026-w50/core-es/`（核心，填数前）
- 依据：`SOP.md` 全文（本地版 commit 1462daca）§8 校对闭环；本轮为全量校对，非抽查。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ko-proof1/`
  （freeze-diff.json、p8-extract/compare、occlusion.json、keycheck.log、reg-ko.json、
  spanish-body-check.log、p8-stems-check.log、q137-138.log、modelo-check.log、
  print.txt / web.txt 文字层均存于此）
- **结论：未定稿。** 本轮发现问题 **1 项（重大）**，0 项中等，0 项轻微。
  按 SOP §8 循环规则：修复源码 → 整期重渲染 → 从头再做第 2 轮全量校对，
  直到一整轮零问题才算定稿。

## 一、问题清单

### 重大

#### F1（重大）— P5 练习第 75 题答案键错误：`jugando` 应为 `jugar`

- **页码**：P5 练习 C「EL GERUNDIO」第 75 题；答案印在 P8「— 제 5 면 —」。
- **原文引用**（题干，P5）：
  > `La gente no deja de ___ a GTA VI. (jugar)`
- **原文引用**（答案键，P8）：
  > `75. jugando — jugar → jugando`
- **正确写法**：`75. jugar — dejar de + 不定式`
  即题面完整句应为 `La gente no deja de jugar a GTA VI.`。
- **为什么错**：
  1. `dejar de` 后接动词不定式，不接动名词。`no deja de jugando` 在西班牙语里不成立。
  2. 本期 P5 正文自己就是正确用法：`El juego no se apaga porque la gente no deja de jugar con él.`
     （`no deja de jugar`）——同一期里正文与答案键自相矛盾，读者按答案键学到的就是错句。
  3. 该题所在 C 节标题为「EL GERUNDIO / 동명사(-ando/-iendo)로 문장을 완성하세요」，
     答案键 `jugando` 看似贴合节标题，实为误导：这道题考的正是 `dejar de + 不定式` 这一固定搭配，
     正确答案只能是 `jugar`。
- **核实来源**：
  - 语法规则：`dejar de + infinitivo`（RAE《Nueva gramática》perífrasis verbales；
    另见 P5 正文原句 `no deja de jugar` 的自我印证）。
  - 本版 P8 SVG 与 `.text.md` 均印 `75. jugando`（已逐字核对，非导出误差）。
  - 独立复跑 `tools/keycheck_fanout.py`（REG vs P8 印刷键）：REG 第 75 题键即 `jugando`，
    说明错误在登记表一层，不在排版一层。
- **错误来源（重要）**：该错误**源自核心**，非本版扩散引入。核心 `2026-w50-es-es.text.md`
  第 1889 行同样印 `75. jugando — jugar → jugando`，题干亦相同；
  `tools/p8.py compare` 对本版判 CLEAN，正是因为两边错得一致——机械比对查不出这种错，
  只有逐题复核题干与答案的语义才能查出。
- **修复建议**：先修核心 P5 练习登记表第 75 题答案键（`jugar`），再重做全部 es 扩散版
  （ko 版及 zh-cn、zh-tw 等同题同错的版本须同步核查），整期重渲染后做第 2 轮全量校对。
  修复时一并考虑 C 节标题与该题的关系：若保留 `dejar de` 题干，节标题「用动名词填空」
  对该题不适用，可在题干或节说明里点明 `dejar de + 不定式` 为例外；或把该题移出动名词节。
  最小修复是只改答案键为 `jugar`。
- **分级理由**：答案键错误直接教错语法，且与本期正文矛盾；语言学习类出版物中答案键错误为重大。

## 二、已核实通过的项目（本轮全量核对，无问题）

### 1. 构建产物与 KIT 一致
- print PDF `La-Lucerna-VOL7-es-ko.pdf`：3,936,088 B，
  SHA-256 `9edc93eeca904c7627ed6cea699d9252a3f163df4d7626377b269e06ccb32a21` ✓
- web PDF `La-Lucerna-VOL7-es-ko-web.pdf`：671,979 B，
  SHA-256 `afd2fb19e3628d5d59fcb66448ca3be428e6c319e691ba33a41c72746f888145` ✓
- `.text.md`：48,775 B，1,896 行，
  SHA-256 `f71ac19f1553272d3cf70d5e9c14ef30d8ca0c48cb005fac2013eef9b7990c97` ✓
- 8 张 SVG 哈希与 KIT §9 逐一一致（P1 `5a3da8d0bfc9`、P2 `48246aa08b75`、P3 `648e943f1d2f`、
  P4 `f93b91f4e519`、P5 `24e3e4ad6fe3`、P6 `ce6222b6871a`、P7 `08fa7de15e88`、P8 `87b5e585c1f1`）✓
- 校对全程未改动任何版面文件：收尾复核时 PDF / `.text.md` / 8 张 SVG 哈希与开工时逐字节一致。
  （注：独立复跑 `keycheck_fanout.py` 时工具重跑了构建代码，SVG 按字节重生成后哈希不变。）

### 2. 目标语正文冻结（西班牙语一字不差）
- 独立跑 `tools/freeze.py diff`（核心已发 SVG vs 本版 SVG）：rc=0。
- 逐句核对：把核心 P1–P7 全部西班牙语句（归一化空白后）逐句在 ko 版同页全文中查找，
  **缺失 0 句**；移除串均为中文讲解层及重排断开的标点/数字碎片，新增串为韩语讲解与讲解中引用的西语词。
- P8：核心 P8 练习题干西班牙语部分（A–H 区，含 D/E/H 区造句、翻译、写作题干）逐项核对，
  全部在场；P8 答案键西班牙语部分与核心一致（除下述 137/138 两题的读者语重定向）。
- 金句 8/8：正文各 1 次＋P7 各 1 次，逐字一致（`tools/keycheck_fanout.py` 输出 `QUOTES defective: 0`）。
- 核心侧附带发现（非本版问题，记录在案）：核心已发 `svg/p8-ejercicios.svg` 只印本版 38 题
  （编号 1–38），与核心 PDF（150 题答案）及 KIT §9 哈希不一致——系有人单跑 `content8.py`
  覆盖所致；本轮自重建核心 baseline（`freeze.py baseline`：P1–P7 7/8 逐字节一致，
  P8 差异即此 stale 问题）复核，核心 PDF 本身不受影响。本版未动核心任何文件。

### 3. 150 题答案逐题复核
- 题量：TOTAL 150；按级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2 18、P3 18、P4 18、P5 18、
  P6 18、P7 12、P8 38——与 KIT 一致（独立复跑 `keycheck_fanout.py` 的 REG 统计）。
- `tools/p8.py extract`：本版 P8 **150/150**，编号 1–150 连续无缺重。
- `tools/p8.py compare`（vs 自重建核心 baseline P8）：**CLEAN**
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]）。
- keydiff [137, 138] 已逐题核实，**重定向正确**：
  - 137. `El martes es la Inmaculada. → ___`，答案 `화요일은 성모 무염시태 대축일이다.`
    （「Inmaculada」= 圣母无染原罪大瞻礼，译法正确）
  - 138. `El lunes hacemos puente en Madrid. → ___`，答案 `월요일에는 마드리드에서 연휴를 보낸다.`
    （`hacemos puente` = 连休/请桥假，译法正确）
  - 两题均为翻译题，答案本身按读者语（韩语）重定向，符合 fan-out 规则。
- 独立复跑 `tools/keycheck_fanout.py`（REG vs P8 印刷键）：KEY DIFFS 仅 1 项，
  为第 62 题解析伪报——键 `La segunda ronda de la Copa ha empezado el 1 de diciembre.`
  因在 P8 印成两行续行，正则未接续，报 MISSING；目检 P8 该行确有完整键，
  且 `p8.py` 计为 150/150。**非真实缺失。**
- 其余 149 题答案键逐题对照题干、原文与图表复核，全部正确（除上列 F1）：
  含 P1 填空/快问（1–10）、P2 日期/现在完成时/理解/配对（11–28）、P3 判断/填空/理解/
  造句/改写（29–46）、P4 理解/配对/比较级/现在完成时（47–64）、P5 理解/词汇/
  动名词/判断（65–82）、P6 读图/理解/参与率与天气/词汇（83–100）、P7 三级语言点
  （101–112）、P8 综合评估与写作（113–150）。
- 范文：P8 H 区范文 `Mi puente de diciembre`，从本版 SVG 实测 **99 词**，
  与 KIT 一致（80–100 词要求内）；范文内容与题干要求（lunes 7、martes 8、domingo 13）一致。

### 4. 韩语讲解层
- 全文 1,896 行逐版精读：讲解层（栏名、题型名、练习说明、词汇注释、语法点、易错诊所、
  金句译注、读者园地说明、下期预告、答案简析）均为韩语原生重写，准确通顺，
  未见机翻痕迹；术语统一（`el escrutinio general` = 공식 개표、`hacer puente` = 연휴、
  `la Inmaculada` = 성모 무염시태 대축일、`el décimo` = 복권 10분의 1장）。
- 金句韩语译注 8 条逐条核对，译文准确（如 `Leer un resultado es leer también su fecha.`
  → `결과를 읽으려면 날짜도 함께 읽어야 해요.`）。
- 中文残留：全版 SVG 汉字仅 **3 个**——`三` `色` `蛾`，均在 P1 三色蛾 SVG `<title>Lucerna 三色蛾</title>`
  元数据内，**不可见**（已核对源码上下文，不在任何 `<text>` 元素内，与核心同文）；
  `.text.md` 汉字 0 个。其余无中文残留。
- 注释的词均真实出现在正文里（SOP §8.1）：逐版抽查词表——P1（`el escrutinio general` /
  `el voto exterior` / `la proclamación` / `la mayoría absoluta`）、P2（`el puente` /
  `trasladar` / `laborable` / `la Inmaculada`）、P3（`la vela` / `la corona` / `el belén` /
  `el sillón` / `el estreno`）、P4（`la jornada` / `la fase liga` / `el pleno de victorias` /
  `la eliminatoria` / `el modesto`）、P5（`la emisora` / `la plantilla` / `el lavado de coches` /
  `repasar` / `el modo estudio`）、P7（`belén` / `villancico` / `alumbrado` / `caseta` /
  `pista de hielo` / `el décimo`）——均在场。
  （注：P3 `el estreno` 以复数 `estrenos` 形式出现在正文，词表给原形，属常规词目写法，不计问题。）

### 5. 西班牙语正文与事实
- 拼写、重音、性数配合、变位、标点逐版核对，无误。
- 日期/星期全部用 `date`（Europe/Madrid）核实：11-19 周四、11-21 周六、11-29 周日、
  12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-10 周四、
  12-11 周五、12-13 周日、12-14 周一、12-22 周二、12-23 周三——与正文写法一致。
- 数字核实：选民总数 38,728,356 = 35,958,711 + 2,769,645 ✓；350 席 = 176 + 174 ✓；
  11-29→12-23 共 24 天 ✓；El Gordo 每注 400,000 欧元、净得 328,000 欧元
  （40,000 以上部分扣 20%：400,000 − 72,000）✓；100,000 个号码 / 1,807 个奖 ✓；
  #gta6 103.8M / #huelga 96.6M / #mercadona 85.3M ✓；DLE 99,990 词条 / 约 209,000 义项 ✓；
  西甲第 16 轮 10 场赛程与欧冠第 6 轮 5 支西班牙球队赛程与核心一致 ✓。
- TO-FILL **22 处原样保留**，SVG / `.text.md` / print 与 web PDF 文字层四处计数一致
  （P1 7 处、P4 3 处、P6 12 处）；未预写任何选举正式结果；P1 结果框与 P6 结果表胜者
  须与 P6 正文一致（PP / Feijóo）的一致性要求仍待填数轮执行。
- P6 正文胜者表述（Sánchez 致电 Feijóo 祝贺）与核心一致；正文零席位数字（红线遵守）。

### 6. 版面（8 版卡片逐张目检）
- P1–P8 逐张看过：无溢出、无重叠、无压页脚、无细线穿字；页脚 `제 N 면／총 8 면` 完整；
  TO-FILL 框完整；图片（P1 投票箱线描、P3 1853 年 Teatro Real 照片及 PD 署名、
  P7 祈祷书、P8 天鹅钢笔）与出处齐全。
- P8 答案最小字号 PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt）✓。

### 7. 几何审计与文字层
- 独立跑 `tools/occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默），
  **0 flags** ✓。
- print / web PDF 文字层：`pdftotext` 各 **49,836 字节，逐字节一致**；均为 8 页 ✓。
  字体：Newsreader / Noto Sans CJK KR / Noto Serif CJK KR / UnifrakturMaguntia ✓。
- ABSTRACT.txt：一行韩语摘要，无 ASCII 双引号，内容为本期真实主题（11-29 选举正式结果、
  12 月连休、El Gordo、欧冠与 GTA VI、150 题与全部答案）✓。

## 三、观察项（不计问题，修复 F1 时可顺带看一眼）

1. **P2 / P5 / P6 / P7 中部留白带**：P2 中栏、P5 右栏、P6 中栏图表带上方、P7 三栏下半部
   有较大留白（与核心同版式；核心 round1 F10 已裁定为版式观察、SOP 未规定填满率、不阻塞）。
   本轮不计问题。
2. **keycheck 第 62 题解析伪报**：见 §二.3，非真实缺失；工具正则未处理答案折行续行，
   可由工具侧改进，不阻塞本版。

## 四、修复后要求

1. 修核心第 75 题答案键（`jugando` → `jugar`），重做全部 es 扩散版并整期重渲染。
2. 按 SOP §8 循环规则，从头再做第 2 轮全量校对（不得只复核第 75 题），直到一整轮零问题才算定稿。
3. 本报告不改源码、不重渲染、不 commit、不 push、不发 Discord、不跑 insert.py——
   修复工作由构建方/协调员执行。
