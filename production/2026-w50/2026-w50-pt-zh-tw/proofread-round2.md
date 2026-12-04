# 校对记录 — 2026-W50 葡萄牙语繁體中文版（pt-zh-tw）第 2 轮

- **版本**：`production/2026-w50/2026-w50-pt-zh-tw/`，刊期 2026-12-07–2026-12-13，VOL.7
- **校对员**：独立校对（第 2 轮，重派），2026-12-01
- **结论：未定稿** — 本轮发现 **1 个问题：輕微 1 项**（ex.112 答案簡析措辞与同组三条不一致且不精确）。按 SOP §8 循环规则，修复源码 → 整期重渲染 → 从头再做第 3 轮全量校对，一整轮零问题才算定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-zh-tw-proof2/`（沿用上一任目录：r2-print-p1–p8.txt、r2-web-p1–p8.txt、r2-svg-p1–p8.txt、r2-freeze-baseline/diff.log、r2-gates.log、r2-occlusion.log、r2-page-1–8.png；本轮新增 r2-check-edition.log、r2-freeze-baseline2/、sweep_r2.py 重跑结果）
- **SOP**：本地版 commit 1462daca，全文已读（git fetch 隧道断，以本地版为准）。

## 0. 产物核对（与 KIT §3、FIX1-LOG §4 对照）

| 产物 | 记录值 | 实测 | 结果 |
|---|---|---|---|
| print PDF `A-Lucerna-VOL7.pdf` | 15,427,810 B，SHA `1688529f…` | 15,427,810 B，`1688529fcbb7c35c1b4154760dc187d813e80d9a16f4b4bbf39f39dac3d57676` | ✓ 一致 |
| web PDF `2026-w50-pt-zh-tw.web.pdf` | 1,522,091 B，SHA `c26e9822…` | 1,522,091 B，`c26e98223066dc262e467c60eb7e1ae826817a398c61ac331ebbf79742f8002a` | ✓ 一致 |
| 页数 | 各 8 页 | print/web 各 8 页（pdftotext / PyMuPDF） | ✓ |
| `.text.md` | 35,063 B，865 行 | 35,063 B，865 行；`## Answers` 在第 849 行 | ✓ |

- print/web 提取文本逐字相同（各 102,674 字节；multiset 7,757 词，完全相等）。
- 校对对象即上述 fix1 后产物，未发现旧版混淆（初版 16:45 尺寸 15,429,532 / 1,523,189 B 已作废）。

## 1. fix1 逐项验证（全部通过）

### M1 — P8 答案簡析 8 处补译 ✓

渲染成品（print P8）逐条核实，8 处均为繁體中文，与 round1 要求一致：

| 题 | 印出（现） |
|---|---|
| ex.20 | `20. cai — cair 現在式（ele）：cai` |
| ex.36 | `36. acender — acender = 把燈點亮` |
| ex.40 | `40. acendeu — acender 過去式（ela）：acendeu` |
| ex.41 | `41. abriu — abrir 過去式（ele）：abriu` |
| ex.43 | `43. acendeu — acender 過去式（ela）：acendeu` |
| ex.74 | `74. chamada — chamada = 錄取名單` |
| ex.76 | `76. começará — começar 未來式：começará` |
| ex.95 | `95. acompanha — acompanhar 現在式：acompanha` |

- 全 P8 扫描：`no presente / no passado / no futuro / fazer a luz começar / a lista dos aprovados` 残留 **0 处**。

### m1 — P5「OS JOVENS EM NÚMEROS」数字框三行全葡语 ✓

按协调员 18:33 裁定（数字框是冻结正文，三行须留葡语；round1「补译第 1 行」的要求是错的，未执行）。渲染图 P5 右上框内三行：

- `A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.`
- `A Unesp tem 65.706 candidatos para 5.850 vagas.`
- `A CCXP26 foi de quinta, 3, a domingo, 6.`

与 `core-pt/content56.py:34–36` 的 `facts` 列表逐字节一致（本版 `content56.py:34–36` 同样一致）；框内无中文行。`.text.md` 第 463/465/467 行亦为此三行葡语原句。框外练习区 ex. 注释里的中文译句（`Unesp 有 65,706 名考生…`）是讲解层题注，不在框内，与裁定不冲突。

### m2 — P1 譯註桥接句 ✓

渲染图 P1 印出：`título — 冠軍的獎賞 · taça — 冠軍獎盃 · pênalti — 十二碼 · jogo único — 單場決出冠軍。`

- (a) `pênalti — 十二碼`：`11 米` 赘述已去掉 ✓。
- (b) 分隔符已统一为 ` — `（词头与释义之间）；条目之间用 ` · `，与 P2–P6 譯註框（`parcela — 付款的一部分 · desconto — …`）一致 ✓。
- `título — 冠軍的獎賞` 按 round1 裁定保留 ✓。

### 附带 — ex.46 答案键 ✓

P8 印出 `46. O Natal é na sexta, 25 de dezembro. —主詞 + 動詞 + 時間`，为葡语句子，与核心一致；`tools/p8.py compare` keydiff 由 round1 的 `[46]` 变为 `[]`（见 §4）。

## 2. 问题清单

### 輕微

#### m1 — ex.112 答案簡析措辞与同组三条不一致，「未來式」未加限定

- 原文（P8 渲染图可见，`content7.py:59`）：`112. B — «quando» + 未來式 → 虛擬式未來式 «levantar»`
- 同组三条（P7 B2 栏虚拟式未来式练习 ex.109–111）的簡析写法均为 `«<连词>» + 虛擬式未來式：<原形>`：
  - `109. chegar — «quando» + 虛擬式未來式：chegar`
  - `110. ganhar — «se» + 虛擬式未來式：ganhar`
  - `111. tiver — «quem» + 虛擬式未來式：tiver`
- 问题有二：(a) 与同组三条写法不一致（109–111 用 `：` 直陈规则，112 独用 `→` 转折式）；(b) 「未來式」未加「虛擬式」限定——裸写「未來式」在葡语教学里指直陈式未来式（`levantará`），与本题要的虚拟式未来式（`levantar`）是两个时态，学习者按字面读会误解。箭头后的「虛擬式未來式」虽指明了目标，但前半句的术语仍不精确。
- 答案键本身正确：`«Quando levantar a taça, o Maracanã canta.»` 选 B `levantar` 无误（A `levanta` 为直陈式现在式，C `levante` 为虚拟式现在式）；与 P7 语法栏「Depois de «quando», «se» e «quem», o futuro pede o subjuntivo」一致。仅簡析措辞须改。
- 正确写法（与 109–111 同式）：`112. B — «quando» + 虛擬式未來式：levantar`
- 分级理由：輕微——答案键正确，不影响作答与判分；仅一句簡析的术语表述不精确且与同组不一致。
- 全 P8 其余「未來式/虛擬式未來式」簡析已逐条核对：ex.76–79（直陈式未来式，`começar 未來式：começará` 等）✓；ex.138（`未來式用 «vai + 不定詞»`）✓；仅 ex.112 偏离。

## 3. 已核实无问题的大项

### 3.1 目标语正文冻结

- `tools/freeze.py diff` 本轮重跑：exit 0；新增 CJK 2,935 字（P1 196 / P2 168 / P3 223 / P4 155 / P5 179 / P6 137 / P7 344 / P8 1,533），与 fix1 记录一致；逐页删除行均为讲解层/家具替换，无一句葡语正文改动或漏句。
- `tools/freeze.py baseline` 本轮重跑：**8/8 SVGs byte-identical**，核心 SVG 无改动（`r2-freeze-baseline2/`；上一任 02:07 的 `r2-freeze-baseline/` 同为 8/8，结论一致）。

### 3.2 150 题答案逐题复核（全部正确）

- 题干与 P8 答案键逐题对照（P1–P8 题面 × P8 答案区），键全部正确，编号 1–150 连续无缺重；配对题显示顺序与键一致（P2 ex.25–28 a/b/c/d、P4 ex.52–55 b/a/d/c、P8 ex.141–144 b/a/c/d）。
- 分级徽章独立重数（SVG 徽章与题号配对计数，共享徽章组 25–28、52–55、141–144 各按 4 题计）：**A2 48 / B1 71 / B2 31**，与 KIT 一致。
- `tools/p8.py compare` 本轮重跑：**CLEAN**，150/150 noted，missing=[] extra=0 uncertain=[] keydiff=[]。
- 重点复核：
  - Q75 类题干/答案注不定式一致性：ex.75 `portões — portão = 考場入口` ✓；ex.138 `未來式用 «vai + 不定詞»` ✓；ex.109–111 虚拟式未来式答案均为原形（chegar / ganhar / tiver）✓；ex.112 答案 `levantar` 正确，仅簡析措辞见 §2 m1。
  - ex.46 键为葡语句子（见 §1）；ex.127 `1,741`（千分位逗号）✓；ex.148 门票 `R$ 189–798` 仅见于该练习与答案，题内一致 ✓。
  - ex.150 范文：从 P8 SVG 原文重数，**85 词**（不含孤立破折号；原始 token 86 含 `—` 与 `×`），在 80–100 区间内，与 KIT 一致 ✓。
  - Beatriz 阅读段（P8 C 区）内部一致：住貝洛奧里藏特；12 月 7 日查 Unesp 成绩；12 月 8 日在貝洛奧里藏特放假（该市在 P2 的 13 首府名单内）；12 月 13 日参加 Unesp 第二阶段（与 P5「Unesp 第二阶段 12 月 13–14 日」一致）✓。

### 3.3 日期与星期（全部用 `date -d` 核实，America/Sao_Paulo）

11-28 週六、11-29 週日、11-30 週一、12-02 週三、12-03 週四、12-05 週六、12-06 週日、12-07 週一、12-08 週二、12-13 週日、12-14 週一、12-15 週二、12-16 週三、12-17 週四、12-18 週五、12-20 週日、12-21 週一、12-25 週五、12-26 週六、11-01 週日、2027-01-26 週二、2027-01-27 週三、2027-02-11 週四——与正文、P7 下期预告（VOL.8）全部一致。数字验算：1621×1.0493×1.023 = 1740.04 → 1741 ✓；120/1621 = 7.40% ✓；「12 月 10 日距圣诞 15 天」✓；ex.11 簡析「20 日是週日」✓（12-20 为週日）。

### 3.4 繁體中文讲解层

- 简繁扫描：`check_edition.py` 的简体专用字检查结果为 **zh-tw simplified-only chars found: none**；本轮另用简体高置信字表扫 SVG 全文，仅 1 处疑似（P3 的「同」）——核实为误报，「同樣」是繁簡同形字，P3 图注「在聖保羅點亮同樣的光」写法正确。
- 譯註 25 条（P2–P6 各 5 条）+ P1 桥接句 4 条全部在渲染中存活，词头均真实出现于对应正文；`gates.py` 的 `gloss headwords survive in render: 0 missing` ✓。
- P7 金句 8 条逐字与源文章核对无误（见下），各出现 2 次 + `(Página n)` 标注 + 繁中讲解齐全：
  1. «Grêmio × Palmeiras: a final em jogo único» (P1) · 2. «o Palmeiras venceu o Estudiantes por 1 a 0» (P1) · 3. «a segunda parcela do 13º chega na sexta, 18» (P2) · 4. «no domingo, 13, acende-se a terceira vela» (P3) · 5. «dez jogos, uma taça e duas vagas no Z-4» (P4) · 6. «a final e a Fuvest no mesmo dia» (P5) · 7. «o mínimo previsto é de R$ 1.741» (P6) · 8. «A árvore do Ibirapuera tem 57 metros» (P3)。
- P7 三段语法小结确已译为繁中；`ERROS COMUNS` 四条纠错与正文事实一致（2025→2026、11 月→12 月、週日→週三、週六→週日）；读者园地葡语范文与葡语说明原文逐字保留，繁中标签与说明准确，VOL.8 顺延承诺与 P7 下期预告一致。
- 图注 5 条译为繁體中文（round1 已裁定接受，brief 列入讲解层）：P1/P3/P5/P7/P8 逐条核对无误，人名/作品名译法符合台港习惯，出处行保留原文，图片授权信息完整。
- P7 语法正文三段保留葡萄牙语（round1 已裁定接受，W49 先例）。

### 3.5 TO-FILL 与版式细节

- TO-FILL：源码 12 处，print/web PDF 文本各 **12 处**，分布与核心一致（P1:2 / P4:6 / P5:4，含 A–G 7 项原样保留，未预写 12-02/06 赛果）。
- 页脚 `A Lucerna 葡萄牙語週報 VOL.7 正文葡萄牙語 講解繁體中文` + `第{n}版／共8版` 8 页齐全；VOL.7 与台账一致；P1 顶带、副题、刊别无误；P1 头条去空格 34 字（≤56）。
- ABSTRACT.txt：繁體中文单行、无 ASCII 双引号，含刊名、目标语、A2–B2、150 题与本期真实主题，符合 SOP §9。

### 3.6 机械门禁（本轮独立重跑，全部通过）

| 门禁 | 本轮重跑结果 |
|---|---|
| `gates.py`（版内） | **17/17 PASS**，FAILURES: none（P1 顶带间隙 278.1px；同基线墨水碰撞 0；页框侵入 0；P6 图表标签遮挡 0%；术语 25 条全存活；P7 引文 8 条各 2 次 + 页码 + 繁中讲解；读者角 5/5；图片+来源 5/5） |
| `tools/p8.py compare` | **CLEAN**，150/150，keydiff=[] |
| `tools/occlusion_audit.py` | **0 flags**（自检阳性对照通过，6 类 planted 标记全触发） |
| `tools/freeze.py baseline` | **8/8** byte-identical |
| `tools/freeze.py diff` | exit 0，新增 CJK 2,935 |
| 溢出扫查 `sweep_r2.py`（右缘/页脚/页边） | **flags: 0** |
| print/web 文字层一致 | 逐字相同（102,674 字节；7,757 词 multiset 相等） |
| P8 最小字号（PyMuPDF，web P8） | **10.125 pt**（SOP §1.1 让步下限 9.75 pt 之内；最大 34.5 pt） |

### 3.7 8 版逐版看图（print PDF 渲染 PNG，`r2-page-1–8.png`）

P1–P8 逐版目检：无溢出、无重叠、无压页脚、无细线穿字；图片+出处 5/5；P6 图表标签遮挡 0%；P8 答案区在页脚带之上收尾。P3/P6 中栏留白较大，系核心版式（短文章 + 练习区固定起排），非缺失或溢出。两处曾疑为问题、经核实不是问题的项：(a) P8 簡析 `prever現在式`、`Fuvest第二階段` 等缺空格均为 `pdftotext -layout` 提取假象，SVG 原文均有空格（如 `119. A — Fuvest ` 含尾空格、`93. prevê — prever ` 含尾空格）；(b) P5 中栏栏首「primeira fase e os locais da segunda fase」是 Unesp 段落跨栏续接（栏序阅读无误），「A segunda fase é no domingo, 13」指 Unesp 第二阶段，与 Fuvest 第二阶段（12 月 6–7 日）不冲突。

## 4. 观察项（非版面问题，不阻塞定稿；请协调员处理）

### (1) `check_edition.py` FAIL (22)——翻译表未随 fix1 更新

本轮重跑 `scratch-pt-fanout-C/check_edition.py`（edition + zh-tw）：exit=1，`FAIL (22)`。22 项逐条核对，**全部是 fix1 改动与 round1 已接受项**，在渲染成品中均已验证正确，无一处是版面错误：

- REMOVED（7 项）：被 fix1 删掉的葡语旧 note（`cair no presente (ele): cai`、`acender = fazer a luz começar`、`acender no passado (ela): acendeu`（2 次）、`abrir no passado (ele): abriu`、`chamada = a lista dos aprovados`、`começar no futuro: começará`、`acompanhar no presente: acompanha`）。
- ADDED（14 项）：fix1 的繁中译文（`cair 現在式…`、`acender = 把燈點亮`、`chamada = 錄取名單` 等）、P1 桥接句、P2 副题与 E VOCÊ 行、P3 图注「格拉德·范·洪特霍斯特…」、P7 语法小结（含「縮合符」）、ex.127 簡析、svglib 标点串。
- CJK chars outside tables/furniture/core：`筆`（第二筆）、`范`（范·洪特霍斯特）、`縮`/`合`（縮合符）——均为正确繁體字。
- 该工具的关键子项通过：`zh-tw simplified-only chars found: none`。

结论：FAIL 反映的是 `tables_zh_tw.py` 未随 fix1 同步新字面量（工具以表为准，表外即判 unexplained），不是成品质检问题。SOP §8 的强制机械门是 freeze / p8 / occlusion（+版内 gates），四项本轮全绿，故不列为阻塞问题。但 KIT §4「check_edition.py … PASS」的说法在 fix1 后已不准确——请协调员将 fix1 新字面量补入翻译表后重跑，或更正 KIT §4 的表述。完整日志见 `r2-check-edition.log`。

### (2) `freeze-zh-tw.json` 裁定记录仍是 fix1 前版本

`scratch-pt-fanout-C/freeze-zh-tw.json` 内含旧串（如 `pênalti——11 `、`título——`），未随 fix1 更新；`freeze.py diff` 本身 exit 0、当期新增 CJK 数与 fix1 记录一致，不影响结论，仅记录滞后，请协调员随 (1) 一并更新。

## 5. 复核说明（本轮方法）

- SOP 全文已读；校对按 SOP §8 全量执行，非抽查：8 页 print 文本逐页精读 + 8 张整版渲染图逐版目检 + 150 题答案逐题复核 + 全部日期/星期/数字独立验算 + 译注词头逐项对照正文。
- 只读核查：未改任何版文件，未跑 insert.py，未 commit、未 push，未发 Discord，未重渲染，未取锁；临时文件一律在 workspace 下 scratch，未用 /tmp。
- 上一任 round2 校对员的提取与门禁日志（2026-12-01 02:05–02:09）已复用并抽查复核：SHA、产物尺寸、gates 17/17、occlusion 0、freeze baseline 8/8、freeze diff（CJK 2,935）本轮全部独立重跑，结论一致；print/web 文本、TO-FILL、P8 字号本轮亦独立重跑验证。
- round1 的两处偏离裁定（图注译繁中、P7 语法正文留葡语）本轮复核维持接受，不改。
