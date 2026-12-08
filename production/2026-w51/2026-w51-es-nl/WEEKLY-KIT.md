# WEEKLY-KIT — La Lucerna · VOL.8 · 西班牙语周报 × 荷兰语读者版（W51）

刊期：2026-12-14（周一）至 2026-12-20（周日）。目标语：西班牙语（es）。
读者语：荷兰语（nl）。本版由已定稿 es 核心（`production/2026-w51/core-es/`，
FINAL，VOL.8，2026-12-07 定稿）扩散：目标语正文一字不动，只把讲解层重写为
荷兰语。构建者自查本（builder self-check），不是最终定稿——最终定稿由独立
校对员复核（协调员另派）。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif）。刊名 La Lucerna。VOL.8（台账
  `production/volumes.json`：2026-W51=8）。
- 构建：复制核心构建代码（`content12.py`、`content34.py`、`content56.py`、
  `content7.py`、`content8.py`、`bslib4.py`、`svglib.py`、`run.py`、`render.py`），
  用 `scratch-fanout-es-nl-dec08/make_map.py` 生成映射表（`map.json`，260 条）
  ＋ `apply_map.py`（整字面替换、计数校验、失配即停不写）逐条替换讲解层；
  页脚、页码行、词注前缀、P8 分隔线、P7 金句页码注按荷兰语家具改写
  （`La Lucerna　SPAANS WEEKBLAD VOL.8　TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS`；
  `Pagina {n} van {total}`；`Uitleg — `；`— Pagina {pg} —`）。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 74 /
  B2 28。按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。
  按题型（荷兰语）：Zinnen aanvullen 47、Meerkeuze 52、Woorden combineren 16、
  Gatentekst 13、Zinnen vormen 7、Zinnen omvormen 6、Juist of onjuist 4、
  Vertalen 4、Schrijven 1。范文 99 词（实测 `len(MODELO.split()) == 99`，
  与核心一致；范文逐词手数亦为 99，见 `proofread-round1.md`）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 print PDF P8 全部 span 最小值；
  SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录；
  与核心 10.12 pt、W50 es-nl 10.125 pt 一致）。
- 输出：print PDF `La-Lucerna-VOL8-es-nl.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `La-Lucerna-VOL8-es-nl-web.pdf`（`tools/webpdf.py`，文字层与
  print PDF 文字层字节一致）；文本导出 `2026-w51-es-nl.text.md`（源稿导出，
  52,667 字节）；`ABSTRACT.txt`（荷兰语读者版摘要，见 §9）。

## 2. 逐版内容（与核心一致，只列讲解层语言）

内容、标题、题面、事实、图片、TO-FILL 槽位全部与核心相同（见核心 KIT §2–§6）。
本版只改讲解层：各版栏目副标题、词注（`Uitleg — `）、练习题干说明、P7 语言专栏
讲解、易错诊所说明、本周金句译文、读者园地说明、下期预告、P8 答案简析与
「ANTWOORDEN」栏全部为荷兰语原生重写；西班牙语正文、标题、题干、选项、
图表文字一字未动（freeze 差分见 §7）。荷兰语讲解风格承 W50 es-nl 版
（`production/2026-w50/2026-w50-es-nl/`）：题型名、栏目副标题、家具措辞
均与 W50 同版对照。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；荷兰语译文见 P7 印版）

与核心 KIT §3 相同的 8 句（西班牙语原文逐字一致）；P7 每句附荷兰语译文与
页码注（`(Pagina {n})`）。程序核查：每句正文 1 次＋P7 1 次（核心已核查 8/8；
本版 freeze 差分证明金句原文未动，见 §7）。8 句译文全部 1 行（19.5pt，
884.5px 栏宽内实测 729–846px，含页码注）；其中 4 句为配合行宽缩短措辞
（见 FIX-LOG.md fix B），其余 4 句与映射表初版一致。

## 4. 趋势 / 事实来源

与核心 KIT §4 相同（目标语生态热度、趋势池、事实来源均属核心层，本版未改）。
讲解层翻译不引入核心报以外的事实。W51 内容为 12 月 14–20 日趋势选题；
西班牙大选填数属 W49/W50，不属本期（本期 P6 只留 29-N 结果框 TO-FILL，
见 §6）。

## 5. 图片（只用明确 PD/CC0，逐张核许可）

与核心 KIT §5 相同（图片、图说、出处均属核心层，本版未改；图说文字为西班牙语原文）。
核心 SVG 哈希（构建前/后复核，未变）：
P1 b033ef0674645354b279af81d4ae123604e62a46815c29a5958a86ba83e221fc、
P2 3e425bb1dd2e3d8435a9f47db78ae15c5034031c083a288b58ff5dc102739571、
P3 55d49cf2d7ea053ca419c76ea1f02fa7fdcec16806e575897b1d3d03d39b3f20、
P4 1f566725cdffd25b1f6d6c64745b56c568020345dec01556e13ad46b8a7867c7、
P5 26308f935092ecc20d451941765fa364d80c70463abea8183c574e0f37c4cb4f、
P6 eb77b14979e1950e7ba448e255ee8fd04fa84e585e1481842a716acda7c9264f、
P7 9f477b634704eb77cb3838038bd5f4941d44484597af2ceba0af41a5e1b9da0d、
P8 8cedb243ae0ac5544756c078d050bbacae7f903971324d40288c43f87ec27d5b。

## 6. TO-FILL（待补填清单）与填数流程

与核心 KIT §6 相同：**「[TO-FILL]」字样共 19 处**（SVG 内 19 处；
`.text.md` 内 19 处；与核心逐处一致）：P1 BREVES RAE 院长结果 1 处；
P3 事实框 Goya 提名＋Forqué 获奖者 2 处；P4 赛果 J16 3 处＋Champions J6
2 处；P6 29-N 结果框 10 处；P6 养老金确数 1 处。本版原样保留，未预写、
未改动。填数轮由协调员统一更新核心＋全部版本＋重校；填数时胜者须与 P6
正文一致（PP / Feijóo 为胜者，见核心 KIT §6）。

## 7. 构建命令与门禁输出（2026-12-08，build 3 终版）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # SVG 生成
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 锁下串行渲染
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w51/core-es/svg --edition-svg production/2026-w51/2026-w51-es-nl/svg --json <scratch>/freeze-diff-nl2.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w51/2026-w51-es-nl/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w51/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w51/2026-w51-es-nl/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w51/2026-w51-es-nl/svg
tools/venv/bin/python tools/spill_sweep.py production/2026-w51/2026-w51-es-nl
tools/venv/bin/python tools/boxtitle_check.py production/2026-w51/2026-w51-es-nl
```

- `run.py`（build 3）：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；
  A2 48 / B1 74 / B2 28；按版 10/18/18/18/18/18/12/38；MODELO 99 词；
  P7 col3 ends 1963.89；ALL DONE。P8-keys flow ends y=2548（bottom 2560）。
- `freeze.py baseline`（核心复现）：8/8 SVG 逐字节一致（构建前跑，核心 SVG
  未变）；`freeze.py diff`（对照已发核心 SVG）：rc=0；新增 CJK 字符 8，
  全部为全角空格 U+3000（家具分隔符）；新增 Latin 字符串 449（荷兰语讲解层，
  核心对照差分必然新增，`--strict-latin` 不适用）；删除字符串均为中文讲解层
  与版式重切分残片。核心正文冻结。
- `p8.py extract`：**150/150**，编号 1–150 连续无缺重。
- `p8.py compare`：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、
  keydiff=[137, 138]）。keydiff 137/138 为翻译题：键本身即译文句子，荷兰语版
  写荷兰语句子（"Dinsdag is het El Gordo." / "Donderdag klinken de liedjes."），
  属工具说明中「key diffs are informational」情形，非失败。
- 注册表对照（`.text.md` 导出脚本内，源码级 page/level/key）：keydiff
  [137, 138, 150]。150 号为开放写作题：注册表键为读者语提示
  （核心 "（开放题，范文如下）" → 本版 "(Open vraag; modeltekst
  hieronder)"），与 137/138 同类；其印版 P8 行在两版均为 "150. ✓ ＋注"
  形式（`p8.py` 的 `detect_note` 对 "✓" 开头段提取键 "✓"，故 SVG 级
  compare 不列 150 号）。三处均为讲解层语言键，非西班牙语内容差异。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls
  静默）；**0 flags**（build 2 的 8 处 P7 标记已修，见 FIX-LOG.md fix B）。
- `spill_sweep.py`：**0 SPILL**，77 OBSERVE（build 2 的 1 处 P1 BREVES
  SPILL 已修，见 FIX-LOG.md fix C；该 SPILL 与核心原文同坐标同偏移，
  属核心既有版式缺陷，本版以纯版式改动修掉，西班牙语文本一字未动）。
- `boxtitle_check.py`：**0 DEFECT**，2 OBSERVE，均为核心既有：
  P2 "Kerstmarkten" over=+132px（核心 +112px）、P5 "Cijfers" over=+46.7px
  （核心 +17.7px）。
- 文本导出：`export_text_fanout_esnl.py`（stub-bslib4，仿 en-nl 版；
  补 `text_w`、`GUT`、`illus_*` no-op 与 Flow `y` 跟踪，es 源特有）从
  当前源稿导出，**重导逐字节一致**（52,667 字节，1,383 行）；
  SHA-256 a04f4c67495362019412870bf09dd2ab1d68895c77d09f8f9abd764a0ea0c3e7；
  TO-FILL 19 处；注册表 150 题，keydiff [137, 138, 150]（见上）。
- 源码中文残留：7 个构建源（`content12/34/56/7/8.py`、`bslib4.py`、
  `render.py`）中 CJK 行 0 条；`.text.md` 中 CJK 字符仅全角空格 U+3000
  （家具分隔符），无中文讲解残留。
- `checks.py`（本版自查脚本，仿 W51 es-en 版改写；SVG 文本核查）：**PASS**
  （rc=0）：8 句金句各 2 次（正文 1 次＋P7 1 次）；badge（P1 顶条
  "Elke week　Wat Spanjaarden lezen, in het Spaans"）1 次；页脚
  "SPAANS WEEKBLAD VOL.8" 8 次；TO-FILL 19 处；禁词 "2026-w51" / "W51" /
  "TODO" / 独立词 "cover" 均为 0；SVG 内 CJK 字符 0；页码行 "Pagina {n}
  van 8" 每页各 1 次。
- print/web PDF 文字层：逐页逐字节一致（PyMuPDF 提取，见
  `scratch-fanout-es-nl-dec08/verify_pdfs.py`）：各 49,055 字节，
  SHA-256 b8b0b5ff01d1f952ca07fc38fd33e72672155a073740a6147edc411fad66b591；
  TO-FILL 各 19 处。P8 最小字号 10.125 pt。
- P8 末行实测（MEASURED，非 flow 游标）：PDF 第 8 页末答案行（150 号）
  span origin y=1899.11pt，行内三 span（"150." / " ✓" /
  "Zie de modeltekst in deel H op deze pagina (99 woorden)"）同基线；
  SVG 末键行 y=2532.14（×0.75 = 1899.11，与 PDF 一致）。

### Build 4（2026-12-08，独立校对 round 2 的 2 处问题修复，见 FIX-LOG.md
### fix D/E；源改动仅 `content7.py` 两行）

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；
  A2 48 / B1 74 / B2 28；按版 10/18/18/18/18/18/12/38；MODELO 99 词；
  P7 col3 ends 1963.89（与 build 3 相同）；P8-keys flow ends y=2548
  （bottom 2560，与 build 3 相同——103 号注加长 7 字符后仍为两行，
  总行数未变，未吃掉 12px slack）。
- `freeze.py baseline`（核心复现）：8/8 SVG 逐字节一致；核心 SVG 未变。
- `freeze.py diff`：rc=0；新增 CJK 字符 8，全部为全角空格 U+3000；
  新增 Latin 字符串 450（build 3 为 449；+1 来自 "Cambridges" 注文本身，
  荷兰语讲解层）；核心正文冻结。
- `p8.py extract`：**150/150**，编号 1–150 连续无缺重。
- `p8.py compare`：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、
  keydiff=[137, 138]，与 build 3 相同）。
- `occlusion_audit.py`：自检 OK；**0 flags**。
- `spill_sweep.py`：**0 SPILL**，77 OBSERVE（与 build 3 相同）。
- `boxtitle_check.py`：**0 DEFECT**，2 OBSERVE（P2 "Kerstmarkten" +132px、
  P5 "Cijfers" +46.7px，均为核心既有）。
- `checks.py`：**PASS**（rc=0）：8 句金句各 2 次；badge 1 次；页脚 8 次；
  TO-FILL 19 处；禁词 0；CJK-in-SVG 0；页码行每页各 1 次。
- print/web PDF 文字层：逐页逐字节一致，各 49,060 字节（build 3 为
  49,055；+5 字节 = 两处修复的净增），SHA-256
  24902592ebb33233e660d88411f3b64eaa15537f67328d1a101b68e39c6c5a86；
  TO-FILL 各 19 处；P8 最小字号 10.125 pt。
- P8 末行实测（MEASURED）：PDF 第 8 页末答案行 span origin y=1899.11pt
  （与 build 3 逐值相同）；SVG 末键行 y=2532.14（×0.75 = 1899.11）。
  103 号注在 P8 卡上为两行（"…(wij zullen / luisteren)"），110 号注为一行
  （"Cambridges woord van het jaar: human"），目检干净、无交叠。
- 旧串 0×：`(wij luisteren)` 与 `Cambridge’ woord` 在 8 张 SVG、`.text.md`、
  print PDF 文字层中均为 0 次；新串 `wij zullen luisteren`（`.text.md` 1 次；
  SVG/PDF 中因换行拆为两行，逐行核对一致）与 `Cambridges woord`
  （SVG/PDF/`.text.md` 各 1 次）均已入版。
- 文本导出重导：52,672 字节（build 3 为 52,667；+5），1,383 行；
  SHA-256 c283701c84c36e437f68506fbbdbea622fcd253f3611e7b9d8e3fd813833002d；
  注册表 150 题，keydiff [137, 138, 150]（与 build 3 相同）。
- 仅 P8 SVG 变化（build 3 93b85a3f… → build 4 f4f01934…）；P1–P7 SVG
  哈希与 build 3 逐字节相同。

### Build 5（2026-12-08，独立校对 round 3 的 3 处问题修复，见 FIX-LOG.md
### fix F/G/H；源改动仅 `content12.py:264`、`content8.py:65`、`content34.py:106` 各一行）

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；
  A2 48 / B1 74 / B2 28；按版 10/18/18/18/18/18/12/38；MODELO 99 词；
  P7 col3 ends 1963.89（与 build 4 相同）；P8-keys flow ends y=2548
  （bottom 2560，与 build 4 相同——三处注改动后行数均未变：14 号仍 1 行、
  45 号仍 2 行、135 号仍 2 行，各自 SVG y 与 build 4 逐值相同）。
- `freeze.py baseline`（核心复现）：8/8 SVG 逐字节一致；核心 SVG 未变。
- `freeze.py diff`：rc=0；新增 CJK 字符 8，全部为全角空格 U+3000；
  新增 Latin 字符串 450（与 build 4 相同——三处修复只替换已有注串内文字，
  未新增字符串）；核心正文冻结。
- `p8.py extract`：**150/150**，编号 1–150 连续无缺重。
- `p8.py compare`：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、
  keydiff=[137, 138]，与 build 4 相同）。
- `occlusion_audit.py`：自检 OK；**0 flags**。
- `spill_sweep.py`：**0 SPILL**，77 OBSERVE（与 build 4 相同）。
- `boxtitle_check.py`：**0 DEFECT**，2 OBSERVE（P2 "Kerstmarkten" +132px、
  P5 "Cijfers" +46.7px，均为核心既有）。
- `checks.py`：**PASS**（rc=0）：8 句金句各 2 次；badge 1 次；页脚 8 次；
  TO-FILL 19 处；禁词 0；CJK-in-SVG 0；页码行每页各 1 次。
- `style_check.py`：**ran, rc=0**（本版首次跑）：P1–P8 最小字号
  11.62/12.75/11.62/12.75/11.62/12.75/11.62/10.12pt；可见文本 CJK 字符 0；
  badge 138 个，无 mismatch；"fills outside palette" 所列为图表/图片色
  （P6 柱状图等），仅作记录，无 FAIL。
- print/web PDF 文字层（**最终瘦身后文件**，PyMuPDF 提取）：逐页逐字节
  一致，各 49,088 字节（build 4 为 49,060；+28 = 三处修复的净增：
  14 号 +5 字节、45 号 +17 字节、135 号 +6 字节），SHA-256
  031739f8a48f3a9da7c527a0b32eb5e30486e8e4cd835fedb6a585f5cef296b7；
  TO-FILL 各 19 处；P8 最小字号 10.125 pt。
- 瘦身（build 5 新增；build 4 未瘦身，print 1,558,958 字节）：
  print 肥版 1,558,980 字节（SHA 2776c8b4…）→ `jpeg_passthrough.py`
  （A4 150 PPI q80）300,153 字节 → `font_dedup.py`（合并 3 个 CJK 族，
  5/8 页重映射）**256,934 字节 < 1MB**；web 肥版 412,749 字节
  （SHA 34234310…）→ `flate_to_jpeg.py` q80（3 张图转码）**276,075 字节**，
  web 不做 font_dedup。文字层逐字节一致：print 肥版 vs 瘦版（pdftotext
  各 50,122 字节）与 print vs web 瘦版（见上）均通过；肥版留存在
  `scratch-fix-es-nl-r3-dec08/fat-print-b5.pdf` / `fat-web-b5.pdf`。
- P8 末行实测（MEASURED，最终瘦身后 print PDF）：PDF 第 8 页末答案行
  span origin y=1899.11pt（与 build 4 逐值相同）；SVG 末键行 y=2532.14
  （×0.75 = 1899.11）；最低正文 span 为 111 号 y=1911.54pt，页脚线
  1947pt，留白 35.46pt。P8 卡直接从最终瘦身后 print PDF 渲染目检
  （`qc-p8-014.png` / `qc-p8-045.png` / `qc-p8-135.png` /
  `qc-p8-footer.png`）：三处修复均干净、无交叠，末行远离页脚线。
- 旧串 0×：`Plaza Mayor is open` 在 P8 SVG 为 0 次（全版仅剩 1 次 =
  正确的 P7 引文 "De markt op de Plaza Mayor is open van 27 november
  tot 31 december"，SVG + `.text.md` + PDF 文字层各 1 次）；
  `onderwerp + werkwoord + voorwerp` 在 8 张 SVG、`.text.md`、print PDF
  文字层中均为 0 次；新串 `Plaza de España is open`、`koppelwerkwoord`
  （SVG/PDF/`.text.md` 各 1 次）与 `Tijd vooraan, werkwoord, dan
  onderwerp`（`.text.md:1353` 1 次；SVG/PDF 中因换行拆为两行）均已入版。
- 文本导出重导：52,700 字节（build 4 为 52,672；+28，见上），1,383 行；
  SHA-256 7488c359c5d2298e774eee7a6c0b422ff9cdd290c256f68fc49ff5f496315a04；
  与 build 4 `.text.md` 的 diff 恰好为 3 行（1111/1173/1353），余文一字未动；
  注册表 150 题，keydiff [137, 138, 150]（与 build 4 相同）。
- round-2 修复 D/E 完好：103 号注在 build 5 PDF 文字层为
  "…(wij zullen\nluisteren)"（换行拆分，build 4 同），110 号注一行
  "Cambridges woord van het jaar: human"；旧串 `(wij luisteren)` /
  `Cambridge’ woord` 仍为 0 次。
- 仅 P8 SVG 变化（build 4 f4f01934… → build 5 47ca5aab…）；P1–P7 SVG
  哈希与 build 4 逐字节相同。

### Build 6（2026-12-08，Stranger Things 周年重构，见 FIX-LOG.md fix I；
### 源改动仅 `content56.py` 七处，西班牙语与 es-pt build 11 逐字一致）

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；
  A2 48 / B1 74 / B2 28；按版 10/18/18/18/18/18/12/38；MODELO 99 词；
  P7 col3 ends 1963.89（与 build 5 相同）；P8-keys flow ends y=2548
  （bottom 2560，与 build 5 相同——68 号注仍 1 行、69 号注仍 2 行）。
- `freeze.py baseline`（核心复现）：8/8 SVG 逐字节一致；核心 SVG 未变。
- `freeze.py diff`：rc=0；新增 CJK 字符 8，全部为全角空格 U+3000；
  新增 Latin 字符串 470（build 5 为 450；逐页 JSON 对比：P1–P4、P6、P7
  与 build 5 完全相同，只有 P5/P8 动了，且只动 Stranger Things 重排碎片）；
  核心正文冻结。
- 注册表对照（自有 scratch `registry-build5.json` vs
  `registry-build6.json`）：恰好 2 条改动——68 号注、69 号注；Q78 题干不
  存注册表（键 "esperando" 未变，符合要求）。
- `p8.py extract`：**150/150**，编号 1–150 连续无缺重。
- `p8.py compare`：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、
  keydiff=[137, 138]，与 build 5 相同）。
- `occlusion_audit.py`：自检 OK；**0 flags**（LINEX 仅见于自检行）。
- `spill_sweep.py`：**0 SPILL**，77 OBSERVE（与 build 5 相同）。
- `boxtitle_check.py`：**0 DEFECT**，2 OBSERVE（P2 "Kerstmarkten" +132px、
  P5 "Cijfers" +46.7px，均为核心既有；292 body lines）。
- `checks.py`：**PASS**（rc=0）：8 句金句各 2 次；badge 1 次；页脚 8 次；
  TO-FILL 19 处；禁词 0；CJK-in-SVG 0；页码行每页各 1 次。
- `style_check.py`：**ran, rc=0**：P1–P8 最小字号
  11.62/12.75/11.62/12.75/11.62/12.75/11.62/10.12pt（与 build 5 相同）；
  可见文本 CJK 字符 0；badge 138 个，无 mismatch。
- print/web PDF 文字层（**最终瘦身后文件**，PyMuPDF 提取）：逐页逐字节
  一致，各 49,202 字节（build 5 为 49,088；+114 = 七处重构的净增），
  SHA-256 dc20b97e41907aee48712d944e6d0d161b78bb361bffbb043eb40ab7ad7a989a；
  TO-FILL 各 19 处；P8 最小字号 10.125 pt。
- 瘦身（与 build 5 同流程）：print 肥版 1,559,078 字节（SHA d7b5c69e…）
  → `jpeg_passthrough.py`（A4 150 PPI q80）→ `font_dedup.py`
  **257,032 字节 < 1MB**；web 肥版 412,839 字节（SHA eb619dc6…）→
  `flate_to_jpeg.py` q80 **276,165 字节**，web 不做 font_dedup。文字层
  逐字节一致：print 肥版 vs 瘦版与 print vs web 瘦版均通过；肥版留存在
  `scratch-fix-es-nl-stranger-dec08/fat-print-b6.pdf` /
  `fat-web-b6.pdf`。
- P8 末行实测（MEASURED，最终瘦身后 print PDF）：PDF 第 8 页末答案行
  span origin y=1899.11pt（与 build 5 逐值相同）；SVG 末键行 y=2532.14
  （×0.75 = 1899.11）。P5/P8 卡目检：正文重排干净、末句 "¿qué pasó con
  Once y con Vecna?"；事实框 Stranger 条框内 4 行；shb、etvous＋荷兰语
  译文干净；Q68/Q78 题干干净；P8 68 号注一行、69 号注两行，无交叠。
- 旧串 0×："el viernes 25 de diciembre llega"、"el jueves 31 de
  diciembre, también"、"Todos están ___ el capítulo final"、"donderdag 31
  december"、"komt uit op 25 december" 在源码、8 张 SVG、`.text.md`、
  print/web PDF 文字层（按页核查）中均为 0 次；七处新串均已入版
  （SVG/PDF/`.text.md` 各 1 次，Q68 题干 "se estrenó el..." 在 `.text.md`
  为 2 次——题干 1 次＋D V/F 题 "El volumen 1 se estrenó…" 1 次）。
- 文本导出重导：52,814 字节（build 5 为 52,700；+114），1,383 行；
  SHA-256 7e1f3c1c2af5c7be99a8d0c0076e17b6f1b60cddde782e43a05a0a2dd83cbb00；
  与 build 5 `.text.md` 的 diff 恰好为 9 行（603/613/623/631/633/649/
  679/1219/1221），余文一字未动；注册表 150 题，keydiff [137, 138, 150]
  （与 build 5 相同）。
- 注 14/45/135 未动：`.text.md` 1111/1173/1353 行逐字如 build 5。
- 仅 P5/P8 SVG 变化（P5 04d608fc… → 00558e9c…；P8 47ca5aab… →
  44d2aa91…）；P1–P4、P6、P7 SVG 哈希与 build 5 逐字节相同。

## 8. 自校记录（构建者自查，SOP §8）

- `proofread-round1.md`（2026-12-08）：全文通读 8 版（源稿导出 1,383 行
  ＋ SVG 文本核查）。**零问题**：西班牙语拼写/重音、数字一致性、P7 金句
  逐字性、答案 1–150 逐题核对、编号/级别/页码、日期/星期（`date -d`
  全验）、TO-FILL 19 处原样，全部通过。观察项 3 条（非缺陷）：P3
  "¿Y TÚ?" 荷兰语问句把片名译为 "Avengers: Doomsday" / "Dune: Deel drie"
  （读者层有意译法）；P2 "¿SABÍAS QUE…?" 框复述正文两事实（核心既有设计）；
  boxtitle 2 OBSERVE 与 P1 BREVES 框加高见 FIX-LOG.md。
- P7 目检：金句 8 句荷兰语译文全部 1 行（实测 729–846px，栏宽 884.5px）；
  下期预告带（py=2482.89，底 2578.89）与页脚线（y=2596）留白 17px；
  词盒、读者园地盒高度均为 wrap 计算值，无手工高度。
- P1 目检：BREVES 框加高后（底 2306）末行 "bajo la lluvia." 在框内，
  与 quiz 线（y=2312）留白 6px；spill 0 SPILL。
- P8 末行实测：见 §9（PDF span origin / SVG text y），非 flow 游标。

## 9. 最终文件（2026-12-08 12:07 UTC 渲染后实测值，build 6；瘦身后文件为准）

- `La-Lucerna-VOL8-es-nl.pdf`（print，瘦身后）：257,032 字节，
  SHA-256 64883261395e183c80eacf833fdd61049a79b56f709c50cd71811197e47d8fc8
  （肥版 1,559,078 字节，SHA-256
  d7b5c69e0e2577950898bca0db853c67e4950abb7b027ed8a74ee0530bc5316b；
  build 5 print 256,934 字节，SHA-256 e0c2dc5c…）
- `La-Lucerna-VOL8-es-nl-web.pdf`（web，瘦身后）：276,165 字节，
  SHA-256 a4b9401a39352c54f1ab553d72d6f97c2372f7e7dfb0cf45445b441c06a7f794
  （肥版 412,839 字节，SHA-256
  eb619dc6b7f76939f8b43c276eb3a9b56175ed61d30d8ad5cc862737295f4c76；
  build 5 web 276,075 字节，SHA-256 0e3e6910…）
- `2026-w51-es-nl.text.md`：52,814 字节，1,383 行，
  SHA-256 7e1f3c1c2af5c7be99a8d0c0076e17b6f1b60cddde782e43a05a0a2dd83cbb00
  （build 5 为 52,700 字节，SHA-256 7488c359…；diff 恰好 9 行）
- `ABSTRACT.txt`：一行，荷兰语读者版摘要，无 ASCII 双引号，285 字节，
  SHA-256 134c358f222b4fcf038624f1640a2987e543ae5a9a6190faf3001635384fb2c0
  （build 3 起未变）
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码逐字节复现；build 6 哈希）：
  P1 51347e2ce95154309673ffe5001200702c2a5c00179d6c88366cbb9b30508540、
  P2 8869db79882f648f9e462839db22b5d3b4bd6c23b8279d2ac1a529718e13cb21、
  P3 bf1b7d720f0e67d1d6f319a8e495e458b97051bcd3a8f5fc0591ee939c81d932、
  P4 92405146fa7bda1500902c9b71cb68fdfe89515b80a68a91d6a0c703a2fcdb07、
  P5 00558e9ca89a296f9c963ce85a7134bf2f97b64779ce227d3be26de51a8da65d、
  P6 a8c38b0d5d012511c8608622a4e2485444eb06fb9b81f185f1d4c878e854d13a、
  P7 2b4c140fd61969c84d074a88fcb2dd741abb66129926ce2cff5220c519550c1e、
  P8 44d2aa91b2ddf0818e88f94d7b3f7161bc8c18147b6e82ee97fe02669e24b8cf。
  （P1–P4、P6、P7 与 build 5 逐字节相同；仅 P5/P8 变化，build 5 P5 为
  04d608fc…、P8 为 47ca5aab…。）
- 渲染（`wait_and_render.sh`，锁 token `[fix-es-nl-stranger-dec08 pid 5654]`）：
  `run.py` 已在取锁前跑完（run6.log，rc=0）；11:59:50Z 开始等锁，
  12:05:53Z 取锁（轮询 5 秒，360 秒后取到，当时锁主
  fanout-es-zh-cn-dec08 刚释放），print/web 肥版均 12:06–12:07，
  `render.py` rc=0；同锁内跑 `slim6.sh`（rc=0），12:07:37Z 释放。取锁时
  可用内存 1,893MB（≥500MB 门）。
- 本 KIT、`ABSTRACT.txt`、`FIX-LOG.md`、`proofread-round1.md`、
  `proofread-round3.md`（build 5 自校）、`checks.py`、文本导出与构建源码均在
  `production/2026-w51/2026-w51-es-nl/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-es-nl-dec08/`
  （`build3.log`、`freeze-diff-nl2.json`、`p8-extract-nl2.txt`、
  `p8-compare-nl2.txt`、`occlusion-nl2.txt`、`spill-nl2.txt`、
  `boxtitle-nl2.txt`、`checks-nl.txt`、`verify-pdfs-nl.txt`、`render.log`、
  `map.json`、`apply_map.py`、`fix_notes.py`、`fix_p7.py`、
  `export_text_fanout_esnl.py`、`core-registry-es.json`）。Build 4 门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-nl-r2-dec08/`
  （`wait-and-render4.log`、`run4.log`、`render4.log`、`gates4.log`、
  `export4.log`、`checks4.txt`、`freeze-baseline4.txt`、`freeze-diff4.json`/
  `.txt`、`p8-extract4.txt`、`p8-compare4.txt`、`occlusion4.txt`、
  `spill4.txt`、`boxtitle4.txt`、`verify-pdfs4.txt`、`qc-p8-103.png`、
  `qc-p8-110-tail.png`、`qc-p8-footer.png`）。Build 5 门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-nl-r3-dec08/`
  （`wait-and-render5.log`、`run5.log`、`render5.log`、`slim.log`、
  `slim5.sh`、`gates5.log`、`export5.log`、`checks5.txt`、
  `freeze-baseline5.txt`、`freeze-diff5.json`/`.txt`、`p8-extract5.txt`、
  `p8-compare5.txt`、`occlusion5.txt`、`spill5.txt`、`boxtitle5.txt`、
  `style5.txt`、`verify-pdfs5.txt`、`fat-print-b5.pdf`、`fat-web-b5.pdf`、
  `p8-final.png`、`qc-p8-014.png`、`qc-p8-045.png`、`qc-p8-135.png`、
  `qc-p8-footer.png`）。Build 6 门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-nl-stranger-dec08/`
  （`wait-and-render6.log`、`run6.log`、`render6.log`、`slim.log`、
  `slim6.sh`、`gates6.log`、`export6.log`、`checks6.txt`、
  `freeze-baseline6.txt`、`freeze-diff6.json`/`.txt`、`p8-extract6.txt`、
  `p8-compare6.txt`、`occlusion6.txt`、`spill6.txt`、`boxtitle6.txt`、
  `style6.txt`、`verify-pdfs6.txt`、`fat-print-b6.pdf`、`fat-web-b6.pdf`、
  `registry-build5.json`/`registry-build6.json`、`text-build5.md`、
  `text-diff-b5-b6.txt`、`svg-hashes-build5.txt`/`-build6.txt`、
  `qc-p5-article.png`、`qc-p5-col3.png`、`qc-p5-ex.png`、`qc-p5-q68.png`、
  `qc-p8-068-069.png`）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；未做独立校对。
- 后续：build 6 已就绪，七处重构全部入版、全部门禁重跑通过；待独立校对
  round 5（一整轮零问题方可定稿）。
