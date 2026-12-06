# 校对报告 · 第 2 轮 — 2026-w50 西班牙语 × 韩语读者版（es-ko）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对员（第 2 轮），2026-12-01
- 校对对象：`production/2026-w50/2026-w50-es-ko/`（print PDF / web PDF / `.text.md` / `ABSTRACT.txt` / 8 张 SVG + 8 张卡片），同步重渲染后版本（KIT §9/§10）
- 对照：`production/2026-w50/core-es/`（核心 fix3 重渲染后）
- 依据：`SOP.md` 全文（本地版 commit 1462daca）§8 校对闭环；本轮为全量校对，非抽查，不信任第 1 轮的任何结论，逐项重做。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ko-proof2/`
  （print.txt / web.txt / print-plain.txt / web-plain.txt、freeze-diff.json/.log、
  freeze-baseline-core/、p8-extract.json/.log、p8-extract-core.json/.log、
  p8-compare.json/.log、occlusion.json/.log、pdf_checks.py、svg_overflow.py、
  pixel_edges.py、p1-flag-crop.png、p1-col4.png、p3-caption-crop.png、view-p1..p8.png 均存于此）
- **结论：未定稿。** 第 1 轮的 F1（Q75）已修复并核实（见 §二）；本轮新发现问题 **2 项（1 项中等、1 项轻微）**，0 项重大。
  按 SOP §8 循环规则：修复源码 → 整期重渲染 → 从头再做第 3 轮全量校对，
  直到一整轮零问题才算定稿。

## 一、问题清单

### 中等

#### M1（中等）— P1 第 4 栏韩语说明行出框约 33 px：行尾「호에.」整体落在米色底框之外

- **页码**：P1 右栏「CINCO CLAVES」米色框内最后一行（y=1300）。
- **原文引用**（该行全文，P1 SVG）：
  > `다섯 가지 핵심: 숫자는 지어내지 않고, 결과는 이번 호에.`
  > （「다섯 가지 핵심：数字不是编出来的，结果就在本期。」）
- **证据（四重独立验证，一致）**：
  1. **SVG 几何**：版式常量 `bslib4.py`：`PW=1950`，`MX=88`，`CW=422.5`，`GUT=28`，
     第 4 栏 `x=1439.5–1862`，内容右缘 `RIGHT=1862`；该行所在米色框
     `rect x=1439.5 y=588 w=422.5 h=720`，右缘同样是 1862。
     该行末词 `호에`（x=1857.7）与句号 `.`（x=1892.7）均已越过 1862；
     按布局自身字宽算行尾 advance 至 1897.4，**超框 35.4 px**。
  2. **PDF 文字层**（PyMuPDF span bbox，print PDF）：` 결과는이번호에` 超框 30.7 px、
     `.` 超框 35.4 px。
  3. **渲染像素实测**（cards/p1-portada.png）：该行墨迹最右至 x=1895，**超框 33 px**；
     2 倍放大裁图（`p1-flag-crop.png`）目检：`호에.` 两个字加句号全部落在米色底框外的白边上，
     与框内文字明显脱离。
  4. **栏头扫查重跑**：同步批扫查脚本（`sweep_text_overflow_syncC.py`）本轮重跑仍报 1 flag，
     即此句号（x=1892.7，y=1300，右缘 1897.4）；zh-cn / zh-tw 版 0 flags。
- **裁定**：**真实溢出，不是句号贴边未出框。** 溢出的不只是一个句号——末词 `호에` 的墨迹
  自 x≈1858 起就已出框，句号只是行尾的最后一画；整行比栏宽长约 35 px（行起 1461.5，
  栏内可用宽仅 400.5 px，行长 435.9 px）。本轮将其列为失败项（见 §五）。
- **来源**：P1 SVG 与改前逐字节相同（哈希 `5a3da8d0bfc9` 不变），系 fanout 既存缺陷，
  非 Q75 同步改动引入；第 1 轮 §二.6「无溢出」为漏查（该轮只做了目检，未跑出框扫查，
  且扫查脚本本身对韩文计量有误——见 §五注）。
- **修复建议**：缩短该行韩语译文（如「다섯 가지 핵심: 숫자는 지어내지 않아요. 결과는 이번 호에 있어요。」
  之外更短的写法，或删「다섯 가지 핵심：」改由栏名承接），或缩小该行字号、重排断行，
  使行尾落在 1862 以内；重渲染后做第 3 轮全量校对。
- **分级理由**：单行文字逃出底框、悬在右边距，正常阅读距离下可见；内容本身正确、
  未出纸面、未与其他内容重叠，故列中等而非重大。

### 轻微

#### m1（轻微）— P3 图注首行出框约 7 px：`Charles` 末尾字母 `s` 探出栏缘

- **页码**：P3 第 4 栏 Teatro Real 照片下图注首行（y=505）。
- **原文引用**（图注首行，P3 SVG）：
  > `El Teatro Real en 1853, fotografiado por Charles`
- **证据（三重验证，一致）**：
  1. **PDF 文字层**（PyMuPDF span bbox）：该行右缘超框 4.9 px。
  2. **渲染像素实测**（cards/p3-cultura.png）：该行墨迹最右至 x=1869，**超框 7 px**；
     2 倍放大裁图（`p3-caption-crop.png`）目检：`Charles` 的 `s` 微微探出照片右缘之外。
  3. **SVG 几何**：该行起于第 4 栏左缘 x=1439.5，栏右缘 1862；行长按 Newsreader 19 pt
     计约 427 px，略超栏宽 422.5 px。
- **来源**：核心同款元素（core-es P3 SVG 同为 x=1439.5、y=505、同一文本），系核心继承缺陷，
  非 ko 版扩散引入；核心 round2 定稿时亦未查出。本版印刷品同样带有该缺陷，故仍列为本版问题。
- **修复建议**：图注提前断行（如 `Charles` 移至次行）或字号微调，使首行收进 1862 以内；
  建议核心侧同步修正（协调员定夺，本版不越权）。
- **分级理由**：仅 7 px、一个字母的收笔探出栏缘，图注全文清晰可读、无重叠、无出纸面，
  正常阅读距离下几乎不可见，故列轻微。

## 二、Q75 修复核验（五处，全部通过）

第 1 轮 F1（P5 第 75 题答案键 `jugando` 应为 `jugar`）的修复，本轮逐处核实：

| 处 | 核验结果 |
|---|---|
| 1. P8 SVG | `75. jugar — dejar de + 부정사` ✓（tag-strip 后全文检索；`jugando` 0 命中） |
| 2. print PDF 文字层 | `75. jugar — dejar de + 부정사` ✓（pdftotext 49,885 B，全文 1 命中；`jugando` 0 命中） |
| 3. web PDF 文字层 | 同 print，逐字节一致 ✓（1 命中；`jugando` 0 命中） |
| 4. `.text.md` | L1680 `75. jugar — dejar de + 부정사` ✓（`jugando` 0 命中） |
| 5. 登记表 REG | 版内无独立 registry.json 文件；登记源 `content56.py` L90 已改为 `"jugar", "dejar de + 부정사"` ✓；`run.py` 重跑产物一致：`p8.py extract` 150/150，`p8.py compare` 对 fix3 核心 P8 CLEAN，Q75 键与核心 `75. jugar — dejar de + infinitivo` 一致。注：`scratch-es-fanout-C/reg-ko.json` 仍印 `jugando`，系 fanout 旧快照，未动，不属本版产物。 |

- **题头桥接句**：P5 SVG 已补读者母语注意句，全文在位——
  `동명사(-ando / -iendo)로 문장을 완성하세요. 단, dejar de 뒤에는 부정사가 옵니다.` ✓；
  P5 卡片目检可见该句 ✓。题干 `La gente no deja de ___ a GTA VI. (jugar)` 无误；
  正文 `El juego no se apaga porque la gente no deja de jugar con él.` 与答案键一致，矛盾消除。
- **`jugando` 全版 0 命中**：8 张 SVG、`.text.md`、print/web 文字层、`content56.py` 登记源均 0 命中 ✓。
- **其余 6 页 SVG 与改前逐字节相同**（P1 `5a3da8d0bfc9`、P2 `48246aa08b75`、P3 `648e943f1d2f`、
  P4 `f93b91f4e519`、P6 `ce6222b6871a`、P7 `08fa7de15e88`，与 KIT §9 改前值一致）；
  仅 P5（`08ad0a2b0538`）、P8（`2251fb9368ed`）因 Q75 改动变化 ✓。

## 三、150 题逐题重推结果（150/150 核实，无其他错误）

- 方法：以 P1–P7 练习题干（`.text.md` 全文 + SVG）为源，逐题独立推导正确答案，
  再与 `p8.py extract` 解析出的 P8 印刷键逐一对照；不采信第 1 轮的任何单题结论。
- 题量：TOTAL 150；按版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38；
  按级别 A2 47 / B1 75 / B2 28（与 KIT 一致）。
- `tools/p8.py extract`：本版 P8 **150/150**，编号 1–150 连续无缺重。
- `tools/p8.py compare`（vs fix3 核心 P8）：**CLEAN**
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]）。
- keydiff [137, 138] 已逐题核实，**重定向正确**（与第 1 轮结论相同，但为本轮独立复核）：
  - 137. `El martes es la Inmaculada. → ___`，答案 `화요일은 성모 무염시태 대축일이다.`（译法正确）
  - 138. `El lunes hacemos puente en Madrid. → ___`，答案 `월요일에는 마드리드에서 연휴를 보낸다.`（`hacemos puente` = 连休，译法正确）
  - 两题均为翻译题，答案本身按读者语（韩语）重定向，符合 fan-out 规则。
- 逐题重推要点（除 Q75 外全部与印刷键一致）：
  - P1（1–10）：填空 7 / 23 / 16 / 22 / 350 / 176 均与正文数字逐字对应；快问 7.C / 8.B / 9.A / 10.B 均与正文一致。
  - P2（11–28）：日期填空 7 / 8 / 3 / 31 / diciembre；现在完成时 he votado / has viajado / hemos visto / ha encendido / han comprado（ver→visto 不规则正确）；选择 21.B / 22.A / 23.C（5–8 日共 4 天）/ 24.B；配对 25.c / 26.a / 27.b / 28.d 全部贴合词义。
  - P3（29–46）：判断 29.V / 30.F（周二 22 日非周日 13 日）/ 31.V / 32.F（10 月 30 日非 12 月 3 日）/ 33.V；词填 vela / belén / décimo / sillón / estreno；39.B / 40.B（99,990 条目，209,000 为义项数）/ 41.C（三分之二）/ 42.B（«Trinidad» 周五 4 日）；造句 43/44/45 语序正确；46. 间接疑问句 `Todos preguntan cuándo se enciende la vela.`（cuándo 保留重音）正确。
  - P4（47–64）：选择 47.A / 48.B（18:30）/ 49.C（21:00）/ 50.B（8–9 日）/ 51.A；配对 52.b / 53.d / 54.a / 55.c；比较级 más importante / muchísimos / peor / mejor；现在完成时改写 60–64（ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado）变位正确。
  - P5（65–82）：65.A（103,8 M）/ 66.C（19 日）/ 67.B（«Candy»）/ 68.C（Bad Bunny y RaiNao）/ 69.B；词填 emisora / canción / plantilla / exámenes（examen→复数）/ puente；动名词 76. estudiando / 77. cantando / 78. viajando（estar + 动名词正确）；判断 79.V / 80.F（«Candy» 是 Rosalía 的）/ 81.V / 82.F（非赛车游戏）。
  - P6（83–100）：83.B（176）/ 84.A（350）/ 85.C / 86.B（4 天）/ 87.C（29 日→23 日共 24 天）/ 88.B / 89.B / 90.A / 91.C（3%）/ 92.B / 93.B（68,2%）/ 94.A（高约 15 点）/ 95.C / 96.B；词填 escrutinio / escaños / mayoría / pacto。
  - P7（101–112）：101. He votado / 102. has viajado / 103. hemos visto / 104.B（visto）/ 105. belén / 106. villancico / 107. alumbrado / 108.B / 109. human / 110. mogging / 111. arancel / 112.B（12 月 1 日）。
  - P8（113–150）：113.A / 114.B / 115.A / 116.B / 117.A / 118.B（12 月 6 日周日）/ 119.A / 120.A / 121.A / 122.B / 123.A / 124.C / 125.B / 126.C / 127.B / 128.C；阅读 129.A（Lucía）/ 130.B / 131.A / 132.B；造句 133–136 语序与标点正确；翻译 139. `El escrutinio general es del 4 al 7 de diciembre.` / 140. `Cada escaño tiene que contar.`（tener que 正确）；配对 141.b / 142.c / 143.d / 144.a；对话 145.A / 146.A / 147.A / 148.A / 149.A；150. 写作题为开放题，P8 印 `✓` 指范文在 H 区。
- 范文：P8 H 区范文 `Mi puente de diciembre`，从本版 SVG 实测 **99 词**（80–100 词要求内），
  内容含 lunes 7、martes 8、domingo 13，与题干要求一致。
- 第 62 题：第 1 轮所记 keycheck 解析伪报（答案折行续行，正则未接续）本轮确认仍为伪报：
  `p8.py` 计为 150/150，P8 印刷键 `La segunda ronda de la Copa ha empezado el 1 de diciembre.` 完整在位。非真实缺失。

## 四、已核实通过的项目（本轮全量核对，无问题）

### 1. 构建产物与 KIT 一致
- print PDF `La-Lucerna-VOL7-es-ko.pdf`：3,936,645 B，
  SHA-256 `45c83963db409e58dda2ff0bbee53f387deab8f568caa14909b061c1f1954ef0` ✓
- web PDF `La-Lucerna-VOL7-es-ko-web.pdf`：672,657 B，
  SHA-256 `c22a27fc1db6be31da074b9d98c566cef747f3cf5a2746681d9eb750a1912a2f` ✓
- `.text.md`：48,825 B，1,898 行，
  SHA-256 `5f3b0393e7264aac223de2ed9329a93925f5e6abbb9f6eb9fa909206dae5483d` ✓
- 8 张 SVG 哈希与 KIT §9 逐一一致（P1 `5a3da8d0bfc9`、P2 `48246aa08b75`、P3 `648e943f1d2f`、
  P4 `f93b91f4e519`、P5 `08ad0a2b0538`、P6 `ce6222b6871a`、P7 `08fa7de15e88`、P8 `2251fb9368ed`）✓
- 校对全程未改动任何版面文件：收尾复核时 PDF / `.text.md` / 8 张 SVG 哈希与开工时逐字节一致。

### 2. 目标语正文冻结（西班牙语一字不差）
- 独立跑 `tools/freeze.py diff`（fix3 核心 SVG vs 本版 SVG）：rc=0；
  新增 CJK 3,407 字为韩语讲解层，新增拉丁串 93 条为读者语讲解＋答案注释，均在预期内。
- 独立跑 `tools/freeze.py baseline`（核心代码重跑）：**8/8 SVGs byte-identical**，
  核心已发 SVG 在重跑前后哈希不变（第 1 轮所记核心 P8 stale 问题已随 fix3 重渲染消除，
  核心 P8 现哈希 `e942185a…`）。
- 移除串逐项核查：均为中文讲解层、重排断开的标点/数字碎片及 P8 答案重编号所致，
  **无一条西班牙语正文句被移除**。
- 金句 8/8：正文各 1 次＋P7 各 1 次，逐字一致（空白归一化后比对）。
- P8 level 芯片数与核心一致：A2 11 / B1 21 / B2 3。

### 3. 韩语讲解层
- 全文 1,898 行逐版精读：讲解层（栏名、题型名、练习说明、词汇注释、语法点、易错诊所、
  金句译注、读者园地说明、下期预告、答案简析）均为韩语原生重写，准确通顺，
  未见机翻痕迹；术语统一（`el escrutinio general` = 공식 개표、`hacer puente` = 연휴、
  `la Inmaculada` = 성모 무염시태 대축일、`el décimo` = 복권 10분의 1장）。
- 金句韩语译注 8 条逐条核对，译文准确。
- 中文残留：全版 SVG `<text>` 元素内汉字 **0 个**；仅 P1 三色蛾 SVG `<title>` 元数据内
  `三` `色` `蛾` 3 字，不可见，与核心同文。`.text.md` 汉字 0 个。
- 注释的词均真实出现在正文里：逐版抽查词表（P1–P7，见第 1 轮 §二.4 同表）均在场。

### 4. 西班牙语正文与事实
- 拼写、重音、性数配合、变位、标点逐版核对，无误。
- 日期/星期全部用 `date`（Europe/Madrid）独立核实：11-16 周一、11-19 周四、11-21 周六、
  11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、
  12-10 周四、12-11 周五、12-13 周日、12-14 周一、12-22 周二、12-23 周三——与正文写法一致。
- 数字核实：选民总数 38,728,356 = 35,958,711 + 2,769,645 ✓；350 席 = 176 + 174 ✓；
  11-29→12-23 共 24 天 ✓；El Gordo 每注 400,000 欧元、净得 328,000 欧元
  （40,000 以上部分扣 20%：400,000 − 72,000）✓；100,000 个号码 / 1,807 个奖 ✓；
  #gta6 103.8M / #huelga 96.6M / #mercadona 85.3M ✓；DLE 99,990 词条 / 约 209,000 义项 ✓；
  西甲第 16 轮 10 场赛程与欧冠第 6 轮 5 支西班牙球队赛程与核心一致 ✓。
- TO-FILL **22 处原样保留**，SVG / `.text.md` / print 与 web PDF 文字层四处计数一致
  （P1 7 处、P4 3 处、P6 12 处）；未预写任何选举正式结果。
- P6 正文胜者表述（Sánchez 致电 Feijóo 祝贺）与核心一致；正文零席位数字（红线遵守）。

### 5. 版面（8 版卡片逐张目检）
- P1–P8 逐张看过（除 M1/m1 两处出框外）：无其他溢出、无重叠、无压页脚、无细线穿字；
  页脚 `제 N 면／총 8 면` 完整；TO-FILL 框完整；图片（P1 投票箱线描、P3 1853 年 Teatro Real 照片及 PD 署名、
  P7 祈祷书、P8 天鹅钢笔）与出处齐全。
- P8 答案最小字号 PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt）✓。

### 6. 几何审计与文字层
- 独立跑 `tools/occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默），
  **0 flags** ✓。（注：该审计不判内容右缘，故 M1/m1 两处出框不在其检查范围内——
  出框由 §五的扫查＋像素实测裁定。）
- print / web PDF 文字层：`pdftotext` 各 **49,885 字节，逐字节一致**；
  PyMuPDF 位置排序后逐页比对，8 页全部相同；均为 8 页 ✓。
  字体：Newsreader / Noto Sans CJK KR / Noto Serif CJK KR / UnifrakturMaguntia ✓。
- ABSTRACT.txt：一行韩语摘要，无 ASCII 双引号，内容为本期真实主题（11-29 选举正式结果、
  12 月连休、El Gordo、欧冠与 GTA VI、150 题与全部答案）✓。

## 五、P1 句末句号 flag 裁定：真实溢出，列为失败项（M1）

同步批报告的 1 处栏头扫查 flag——P1 句末句号「.」（x=1892.7，右缘 1897.4）——本轮裁定如下：

- **结论：真实溢出，列为新发现问题 M1（中等），不是观察项。**
- **裁定依据**：
  1. 内容右缘是 1862（`RIGHT = MX + 4·CW + 3·GUT = 1862`），不是扫查阈值 1890；
     句号右缘 1897.4 超出内容缘 35.4 px，超出扫查阈值 7.4 px。
  2. 溢出的不只句号：末词 `호에` 自 x≈1858 起墨迹已出框，句号只是行尾最后一画；
     像素实测行墨迹最右至 x=1895（超框 33 px）。
  3. 该行位于米色底框内（框右缘 1862），行尾 `호에.` 全部落在框外白边上，
     2 倍放大裁图目检清晰可见，与框内文字脱离。
  4. 同步批扫查（1 flag）与本轮两套独立扫查（PyMuPDF span bbox、正确字体 SVG 扫查）
     及像素实测四方一致。
- **注（扫查脚本的韩文计量缺陷）**：同步批扫查脚本的 CJK 正则未覆盖 Hangul 音节区
  （U+AC00–U+D7A3），韩文按缺字字体计量，宽度被严重低估——它只报出了拉丁句号，
  漏报了同行的 `호에`。本轮改用正确字体（Noto Sans/Serif CJK KR）重做扫查，
  并以 PyMuPDF span bbox 与卡片像素实测交叉验证，才完整定量。建议工具侧把 Hangul
  纳入 CJK 计量（不阻塞本版）。
- **同批其他候选的裁定**（本轮 PDF span 扫查共发现 6 个候选，逐一像素验证）：
  P1 刊头日期 `2026`（墨迹至 1852，未出框）、P1 Q10 行（墨迹至 1860，未出框）、
  P8 图注 `Pluma de cisne…`（墨迹至 1847，未出框）、P8 y1302 韩文行（墨迹至 1860，未出框）、
  P8 y827 行（墨迹恰触 1862，0 px，未出框）——5 处均非溢出，不列为问题。
  唯 P3 图注首行另查出真实溢出 7 px，列为 m1。

## 六、观察项（不计问题）

1. **P2 / P5 / P6 / P7 中部留白带**：与第 1 轮观察项相同（与核心同版式；SOP 未规定填满率，不阻塞）。
2. **keycheck 第 62 题解析伪报**：见 §三，非真实缺失；工具正则未处理答案折行续行，可由工具侧改进，不阻塞本版。
3. **`tools/gates.py` 不适用于本版**：该脚本硬编码 W47 nl（core-nl、`p8-toets.svg`、VOL.4 PDF 名），
   无法对 W50 es-ko 运行；本轮已用其等价单项门禁逐项覆盖（freeze diff / baseline、p8 extract / compare、
   occlusion、print-web 文字层、P8 字号、level 芯片数、TO-FILL），不缺项。
4. **P8 y827 行墨迹恰触内容右缘**（x=1862，0 px）：贴边但未出框，不列为问题；重排时可顺带留 1–2 px 余量。

## 七、门禁结果汇总

| 门禁 | 本轮独立重跑结果 |
|---|---|
| freeze.py diff（fix3 核心 vs 本版） | rc=0；新增 CJK 3,407 字（韩语讲解层），新增拉丁串 93 条（预期内） |
| freeze.py baseline（核心代码重跑） | 8/8 byte-identical；核心 SVG 重跑前后不变 |
| p8.py extract | 150/150 |
| p8.py compare（vs fix3 核心 P8） | CLEAN；keydiff=[137, 138]（翻译题重定向，预期） |
| occlusion_audit.py | 自检 OK，0 flags |
| print/web 文字层 | pdftotext 各 49,885 B 逐字节一致；PyMuPDF 逐页相同（8/8） |
| P8 最小字号 | 10.125 pt（≥ 9.75 pt） |
| TO-FILL | SVG / .text.md / print / web = 22 / 22 / 22 / 22 |
| Q75 `jugando` 命中 | SVG / .text.md / print / web = 0 / 0 / 0 / 0 |
| 栏头出框扫查 | P1 句号 flag 复现；本轮另以 PyMuPDF + 正确字体 SVG 扫查 + 像素实测交叉验证，确认 M1（+33 px）与 m1（+7 px） |
| 构建产物哈希 | 与 KIT §9 同步后实测值逐一一致；收尾复核与开工一致 |

## 八、修复后要求

1. 修 M1（P1 韩语说明行缩短/重排收进 1862 以内）与 m1（P3 图注首行收进 1862 以内，建议核心侧同步修），
   整期重渲染。
2. 按 SOP §8 循环规则，从头再做第 3 轮全量校对（不得只复核两处出框），直到一整轮零问题才算定稿。
3. 本报告不改源码、不重渲染、不 commit、不 push、不发 Discord、不跑 insert.py、不取渲染锁——
   修复工作由构建方/协调员执行。
