# WEEKLY-KIT — La Lucerna · VOL.7 · 西班牙语 × 简体中文读者版（W50，C 组）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：西班牙语（es）。
读者语：简体中文（zh-cn）。扩散版：西班牙语核心（`production/2026-w50/core-es/`，
round2 零问题定稿）＋讲解层简体中文。构建者自查本，不是最终定稿——最终定稿由
独立校对员复核。

## 1. 规格与扩散方法

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1。刊名 La Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 扩散方法：**恒等扩散**——核心讲解层本身就是简体中文（核心 KIT §2 P8：
  「每题一句中文简析」；核心 P1 刊语、家具、讲解均为简体中文），故本版构建
  代码与核心逐字相同（仅文件头注释改版名），`freeze.py diff` P1–P7 对核心
  已发 SVG 为 0 差异；P8 差异仅为答案编号方式（见 §7），内容与重建核心
  baseline 逐字相同。简繁中文各独立原生制作，绝不互译——本版未引用繁體版
  任何文字。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 47 / B1 75 /
  B2 28。按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。
  按题型：完成句子 47、单选 51、词汇配对 12、判断对错 9、造句 7、句型转换 6、
  完形单选 13、翻译 4、写作 1。范文 99 词。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测，SOP §1.1 下限 9.75 pt；低于
  11.25 pt 目标，按 §1.1 步骤 4 放行并记录；与核心同值）。
- 输出：print PDF `La-Lucerna-VOL7-es-zh-cn.pdf`（CairoSVG 全量渲染，8 页，
  3,880,559 字节；P1–P7 与核心逐字相同，P8 仅 Q75 注释语言与 Q41 新注不同，见 §9）；
  web PDF `La-Lucerna-VOL7-es-zh-cn-web.pdf`（`tools/webpdf.py`，756,173 字节，
  文字层与 print 版逐字节一致，见 §7）；文本导出
  `2026-w50-es-zh-cn.text.md`（SVG 导出，45,785 字节）；
  `ABSTRACT.txt`（简体中文读者版摘要，一行，无 ASCII 双引号，见 §9）。

## 2. 逐版内容（与核心一致）

内容、事实、日期、题量与核心 KIT §2 逐版相同（核心
`production/2026-w50/core-es/WEEKLY-KIT.md`），此处只记扩散层：

- P1 头版：讲解层为简体中文（头条、即学即练、本周五大看点、正式计票周、
  结果待填、讲解｜…正式计票 · 海外选票 · 宣布当选 · 绝对多数）；西班牙语
  正文、标题、TO-FILL 框与核心逐字一致。
- P2–P6：讲解、题型名、练习说明、图表注释为简体中文；西班牙语文章、赛程表、
  结果表、图表数字与核心一致；TO-FILL 22 处原样保留（见 §6）。
- P7 精讲：三级语言点讲解、易错诊所点评、本周生词释义、读者园地编辑部说明、
  金句译注、下期预告说明为简体中文；金句 8 条为本期正文原句（西班牙语），
  金句核查 8/8（正文 1 次＋P7 1 次）。
- P8 测评＋答案（38 题，A–H 与核心同结构）：题型名、答案分隔符为简体中文
  （— PÁGINA N —，与核心同式）；答案 1–150 全数印刷，每题一句中文简析；
  范文题标 ✓，范文 99 词。

## 3. 本周金句（与核心相同，见核心 KIT §3；中文译注见 P7）

1. «El escrutinio general es del 4 al 7 de diciembre.»（P1）
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）
3. «El martes 8 es festivo en toda España.»（P2）
4. «El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»（P2）
5. «La tercera vela se enciende el domingo 13 de diciembre.»（P3）
6. «La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»（P4）
7. «GTA VI salió el 19 de noviembre de 2026.»（P5）
8. «Leer un resultado es leer también su fecha.»（P6）

## 4. 趋势 / 事实来源

与核心 KIT §4 相同（趋势池 `hidden_files/w50/trends/es.md`、大选约束、日期核实、
待核实三项、红线）。扩散版不新增事实、不改写任何事实；讲解层只解释核心已有内容。

## 5. 图片

与核心 KIT §5 相同（P1 编辑部线描投票箱、P3 1853 年 Teatro Real 照片 PD、
P7 祈祷书、P8 天鹅钢笔、顶栏三色蛾；CC-BY-SA 的 Congreso 照片与 Ponzano 狮子
仍排除）。图片文件随构建代码复制，未改动。

## 6. TO-FILL（待补填清单）

与核心 KIT §6 逐字相同：**「[TO-FILL]」字样共 22 处**（SVG、`text.md`、
PDF 文字层三处一致），数值槽位 17 个、标题/表头标记 5 个（P1 结果框 7 处、
P6 结果表 12 处、P4 赛果 3 处）。本版未预写任何一处；填数轮由协调员统一更新
核心＋全部版本＋重校。填数一致性要求（胜者须与 P6 正文一致，PP / Feijóo）
同样适用，见核心 KIT §6。

## 7. 构建命令与门禁输出（2026-11-30，构建＋接续核查两轮）

构建（上一任，15:43–15:44 渲染）：

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 需渲染锁，见 render_lock.sh
```

接续核查（本轮，未重渲染——产物与门禁日志逐项复核属实，见 §8）：

```sh
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg \
    --edition-svg production/2026-w50/2026-w50-es-zh-cn/svg
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-es-zh-cn/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 <重建核心 baseline>/svg/p8-ejercicios.svg \
    --edition-p8 production/2026-w50/2026-w50-es-zh-cn/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-es-zh-cn/svg
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 99 词；ALL DONE。
- `render.py`：print PDF 3,879,366 字节（与核心 print PDF 逐字节相同，SHA 见 §9）；
  web PDF 755,128 字节，文字层 46,464 字节；560 distinct chars，字体 Newsreader /
  Noto Sans CJK SC / Noto Serif CJK SC / UnifrakturMaguntia。
- `freeze.py diff`（vs 核心已发 SVG）：P1–P7 **0 差异**（恒等扩散的直接证据）；
  P8 ＋635/－76 串——仅为答案编号方式：核心已发 P8 只印本版 38 题（编号 1–38），
  本版印全卷 150 题（编号 1–150），句子本身相同。**vs 重建核心 baseline
  （`freeze.py baseline` 从当前核心代码重跑）：8 页全部 0 差异**——本版与当前
  核心代码输出逐字相同。
- `freeze.py baseline`（核心代码重跑，本轮复跑）：7/8 SVGs byte-identical；
  P8 DIFF——**不是本版问题**：核心已发 `svg/p8-ejercicios.svg`（13:56）只印
  本版 38 题（编号 1–38），而核心 PDF（13:23/13:24，文字层含 150 题答案、
  8 个 — PÁGINA — 分隔符）与核心 KIT §9 记录的 P8 哈希（e8c7d98f…，即重建值）
  均为全卷 150 题。系 13:56 有人单跑 `content8.py` 覆盖了核心 P8 SVG（单跑时
  REG 只有 P8 的 38 题）；核心 PDF 不受影响。本版未动核心任何文件，见 §8。
- `p8.py extract`：**150/150**（编号 1–150 连续无缺重）。
- `p8.py compare`：vs 核心已发 P8 SVG 为 **PARSE_FAIL（核心侧）**——核心已发
  P8 只有 38 条，工具要求 150 条，无法解析（见上条）；vs **重建核心 baseline
  P8：CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[]）。
- `keycheck_fanout.py`（REG vs P8 印刷键）：印刷答案 149＋#62 键在第二行续行
  （keycheck 正则未接续行，报 MISSING；`p8.py` 计为 150/150，目检 P8 卡
  62. 行确有「— empezar → ha empezado」）；金句核查 8/8。两条 UNPARSED 为
  答案跨行续行（Q139 键 "empezado"、Q97 注释 "general = 正式计票"），已核对无误。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- print/web PDF 文字层（PyMuPDF）：均为 45,260 字节，逐字节一致；均为 8 页。
- P8 答案最小字号：PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`extract_text2_fanout.py` 从当前 SVG 导出，45,602 字节、1,890 行；
  本轮从当前 SVG 重导比对，逐字节一致；TO-FILL 22 处。
- 渲染锁：本轮未补渲染，未取锁。上一任渲染（15:43–15:44）后已按合规脚本释放；
  合规 `render_lock.sh`（noclobber 原子创建、写完读回、存在即 10 秒轮询最多
  20 分钟、stale 仅 mtime 超 30 分钟且无 render.py 进程、放锁前验 owner）在
  `scratch-es-fanout-C/`，隔离测试 T1–T6 全过。如需补渲染，须用该脚本取锁，
  串行逐版、渲染前 `free -m` ≥500MB。

### C-1 同步重渲染（2026-12-01 08:58–08:59 UTC，见 §11）

- 改动：核心 fix1 两处（国王杯 1/16 决赛 15–17 日窗口）同步进本版源码，
  其余一字不动；Q75 `jugar` 完好。
- 构建：`run.py` 全量重跑 TOTAL 150，0 条 FLOW OVERFLOW / HEAD TOO WIDE；
  `render.py`（print 3,880,104 字节；web 755,813 字节，文字层 46,497 字节）；
  `.text.md` 从当前 SVG 重导，45,632 字节、1,891 行。
- 门禁（`run_gates_syncC1.py zh-cn`，日志 `gates-zh-cn.log` /
  `gates-zh-cn.json`，见 §11）：`freeze.py diff` rc=0（P1–P7 与核心零差异；
  P8 仅 Q75 注释语言不同）；`p8.py extract` 150/150；`p8.py compare`
  对核心 P8 **CLEAN**（missing=[]、extra=[]、keydiff=[]）；
  `occlusion_audit.py` 自检 OK，**0 flags**；栏头出框扫查
  （`sweep_text_overflow_syncC1.py`）**0 flags**；print/web PDF 文字层逐页
  相同（`pdftotext` 各 46,497 字节，逐字节一致）；P8 答案最小字号 10.125 pt
  （≥ SOP §1.1 下限 9.75 pt）；TO-FILL 22 处四处一致（SVG / `.text.md` /
  print / web）；C-1 旧串「el 16 y el 17」四处 0 命中，新串「del 15 al 17」
  P4 整串在位、P1 跨行折行在位（「del 15 al」＋次行「17.」）；Q75 `jugar`
  SVG 4 处、`jugando` 全版 0 命中。

## 8. 自校记录（构建者自查＋接续核查，SOP §8）

- 上一任进度核查（本轮复核，全部属实）：三版渲染 15:42–15:45 完成；zh-cn 版
  内容（恒等）、运行、渲染、门禁日志齐全。**初查时 zh-cn P1–P7 SVG 与核心
  逐字节相同、print PDF 与核心逐字节相同，曾疑为扩散未做；核查结论：不是
  缺陷，是恒等扩散的正确结果**——核心讲解层本身就是简体中文（核心 KIT §2
  P8「每题一句中文简析」），freeze vs 重建核心 baseline 8 页 0 差异为证；
  P8 与已发核心 SVG 的差异也已解释（核心已发 P8 stale，见 §7）。复用：zh-cn
  版 SVG/PDF/卡片/文本导出/ABSTRACT、freeze/occlusion/keycheck 日志、
  `render_lock.sh` 合规版；重做：无内容重做——本轮只做复核性重跑（freeze diff、
  p8 extract/compare、occlusion、print/web 文字层、P8 字号、文本导出重导比对），
  均未改动版面文件；新增：本 KIT、freeze-base2 重建核心 baseline 及
  p8-vs-baseline 比对（为核实核心已发 P8 stale 问题所做，见 §7）。
- 全文通读：`2026-w50-es-zh-cn.text.md` 全 1,890 行逐版读过；150 题答案逐题重推
  （注册表 vs 印刷键，`p8.py` 150/150）；金句 8/8；TO-FILL 22 处三处一致。
- 8 版卡片目检（P1/P6/P7/P8 逐张看过；P2–P5 由 occlusion 0 flags＋freeze
  裁定＋金句核查覆盖）：P1 顶栏/目录/词栏、P6 结果表与图表、P7 金句与来信、
  P8 答案区均实际看过，无溢出、重叠、压页脚；讲解层为简体中文，无繁體字残留
  （繁體探针字符零命中）；TO-FILL 框完整。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心文件；
  未预写 TO-FILL；`production/volumes.json` 未动。
- 定稿与否待独立校对复核，本构建不宣布定稿。

## 9. 最终文件（2026-12-05 fix2+fix4 同步重渲染后实测值，见新 §12；C-1 值见 §11 保留为历史）

- `La-Lucerna-VOL7-es-zh-cn.pdf`（print）：3,880,559 字节，SHA-256 2a305d8c6e07b925333adc73d8eda981bf59b620db9c9d2e6611dbd8052a602d
- `La-Lucerna-VOL7-es-zh-cn-web.pdf`（web）：756,173 字节，SHA-256 df3701339474e4185280d304dbc926f80f1bd5d7960472ca758fdce590b202f4
- `2026-w50-es-zh-cn.text.md`：45,785 字节，1,894 行，SHA-256 3c542379fa1dc1f5523e3173b44982f77fdb71e8b563e3bf109b3c64d83b965a
- `ABSTRACT.txt`：一行，简体中文读者版摘要，无 ASCII 双引号。
- 8 张 `cards/*.png`（1950×2700）与 8 张 `svg/*.svg`（SVG 哈希 12 位前缀：
  P1 6b2d410d8af8、P2 73cfc15c9317、P3 e5aa2eb85cf2、P4 8aa48ae348d5、
  P5 5059bce62354、P6 3a9c5eb2de8b、P7 cf3418269cbe、P8 1e031090f0f6；
  其中 P1–P7 与重建核心 SVG 哈希相同；P8 与重建核心 P8 的差异为 Q75 注释语言
  （本版「dejar de + 不定式」，核心「dejar de + infinitivo」）与 Q41 新注；freeze diff
  P8 +5/-12 串，含 Q41 新注）。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-es-zh-cn/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fanout-C/`
  （run-2026-w50-es-zh-cn.log、render-2026-w50-es-zh-cn.log、
  freeze-2026-w50-es-zh-cn.log、freeze2-2026-w50-es-zh-cn.log/.json、
  freeze2-2026-w50-es-zh-cn-vs-rebuilt.log/.json、p8-2026-w50-es-zh-cn.log、
  p8c2-2026-w50-es-zh-cn.log/.json、p8e2-2026-w50-es-zh-cn.log/.json、
  occlusion-2026-w50-es-zh-cn.json、occlusion2-2026-w50-es-zh-cn.log/.json、
  keycheck-zh-cn.log、reg-zh-cn.json、freeze-base2.log、
  freeze-base2/build-copy/svg/、render_lock.sh）。

## 10. Q75 同步收尾（2026-12-01，核心 fix3 对齐，C 组）

- 改动（只改 Q75 相关）：`content56.py` 登记源 Q75 答案键 `jugando`→`jugar`、
  注释 `jugar → jugando`→`dejar de + 不定式`；题头桥接句（L89）补 dejar de 提示：
  「用动名词（-ando / -iendo）补全句子，注意 dejar de 后接不定式。」
  （与核心句逐字同）。其余内容与 22 处 TO-FILL 不动；核心文件未动。
- 改后核验（五处一致）：P8 SVG、print 文字层、web 文字层、`.text.md` 均印
  `75. jugar — dejar de + 不定式`；`jugando` 全版 SVG / `.text.md` / 双 PDF
  文字层 0 命中；P5 SVG 桥接句全文在位；TO-FILL 精确计数 22 处，四处一致
  （SVG / `.text.md` / print / web）；其余 6 页 SVG 与改前逐字节相同。
- 重渲染：2026-12-01 02:10:46–02:11:49 UTC（合规锁 `es-sync-C`，单锁串行三版），
  `ALL 3 RENDERED OK 2026-12-01T02:13:35Z`；run.py 全量重跑 TOTAL 150，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE；P5/P8 卡片随之重生成
  （p5-juventud.png 692,599 字节，p8-ejercicios.png 1,278,255 字节）。
- 登记表：REG 由 run.py 全量重跑在进程内重建（版内无独立 registry.json 文件）；
  `scratch-es-fanout-C/reg-zh-cn.json` 为 fanout 旧快照（仍印 `jugando`），未动，
  在 C 组红线范围外。
- 门禁复跑（2026-12-01 02:16–02:17 UTC，`run_gates_syncC.py`）：
  `freeze.py diff` rc=0（P1–P7 与核心零差异；P8 仅 Q75 注释语言不同，见 §9；
  新增 CJK 3 字、新增拉丁串 1 条，均为 Q75 注释本身）；
  `p8.py extract` 150/150；`p8.py compare` 对 fix3 核心 P8 **CLEAN**
  （missing=[]、extra=[]、keydiff=[]，150 键含注释键全部一致）；
  `occlusion_audit.py` 自检 OK，**0 flags**；栏头出框扫查
  （`sweep_text_overflow_syncC.py`）**0 flags**；print/web PDF `pdftotext`
  46,499 字节、逐页文字相同；P8 答案最小字号 10.125 pt
  （≥ SOP §1.1 下限 9.75 pt）；`.text.md` 45,637 字节、1,891 行。
- 门禁日志在 `hidden_files/w50/scratch-es-sync-C/`（`gates-syncC.log`、
  `gates-zh-cn.json`、`freeze-diff-zh-cn.json`、`p8-extract-zh-cn.json`、
  `p8-compare-zh-cn.json`、`occlusion-zh-cn.json`、`sweep-sync-C.log`、
  `SYNC-LOG.md`）；渲染日志 `render-all-sync-C.log`、`run-sync-C-zh-cn.log`、
  `render-sync-C-zh-cn.log`。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心文件；
  未做校对结论（round1 漏查 Q75 的重校由协调员另派）。

## 11. C-1 同步（2026-12-01，es-en round2 核心级 C-1，C 组）

- 依据：es 核心 fix1（`content12.py:145` P1、`content34.py:126` P4 两处
  `"el 16 y el 17"` → `"del 15 al 17"`；四源一致 15–17 日窗口；核心 proof4
  0 问题重新定稿，print SHA `a1e525d0…`）。
- 改动（只改两处源码）：`content12.py:145`：
  `Los dieciseisavos, el 16 y el 17.` → `Los dieciseisavos, del 15 al 17.`；
  `content34.py:126`：
  `Los dieciseisavos son el 16 y el 17 de diciembre` →
  `Los dieciseisavos son del 15 al 17 de diciembre`。其余一字不动；
  Q75 `jugar` 四处完好，`jugando` 保持 0 命中；TO-FILL 22 处原样保留。
- 改后核验（四层一致）：旧串「el 16 y el 17」在 SVG / `.text.md` / print
  文字层 / web 文字层均为 0 命中；新串「del 15 al 17」P4 整串在位，
  P1 因栏宽折行分为「del 15 al」＋次行「17.」两行（SVG 逐元素核实），
  四层均在位；`jugar` SVG 4 处、`jugando` 全版 0 命中。
- 重渲染：2026-12-01 08:58–08:59 UTC（合规锁，第 2 次取锁尝试后取得，
  见 SYNC-LOG）；`run.py` 全量重跑 TOTAL 150，0 条 FLOW OVERFLOW /
  HEAD TOO WIDE；`render.py` 含 webpdf.py；`.text.md` 从当前 SVG 重导
  （旧版 diff 仅两处 C-1 句，其余逐字节相同）。
- 门禁复跑（2026-12-01，`run_gates_syncC1.py zh-cn`）：
  `freeze.py diff` rc=0（P1–P7 与核心零差异；P8 仅 Q75 注释语言不同，
  见 §9；新增 CJK 3 字、新增拉丁串 1 条，均为 Q75 注释本身）；
  `p8.py extract` 150/150；`p8.py compare` 对核心 P8 **CLEAN**
  （missing=[]、extra=[]、keydiff=[]）；`occlusion_audit.py` 自检 OK，
  **0 flags**；栏头出框扫查（`sweep_text_overflow_syncC1.py`）**0 flags**；
  print/web PDF `pdftotext` 各 46,497 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；TO-FILL 精确计数
  22 处，四处一致（SVG / `.text.md` / print / web）。
- 门禁日志在 `hidden_files/w50/scratch-es-c1-sync-C/`（`gates-zh-cn.log`、
  `gates-zh-cn.json`、`freeze-diff-zh-cn.json`、`p8-extract-zh-cn.json`、
  `p8-compare-zh-cn.json`、`occlusion-zh-cn.json`、`hashes-zh-cn.txt`、
  `run-zh-cn.log`、`render-zh-cn.log`、`SYNC-LOG.md`）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心文件；
  未做校对结论——修完 ≠ 定稿，round3 全量校对由协调员另派。

## 12. fix2+fix4 同步（2026-12-05，核心 fix2/fix4 对齐，C 组）

- 同步源：核心 fix2（2026-12-05 04:18 UTC，FIX2-LOG.md）+ fix4（2026-12-05 11:25 UTC，
  FIX4-LOG.md）；核心 round6 定稿（print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）。
  本版此前未同步 fix2/fix4（改前源码 7 处旧串全在位；本版无 FIX*-LOG）。
- 改动（只改核心层 6 行，其余内容与 22 处 TO-FILL 不动；核心文件未动）：
  - D3（`content34.py:25`）：《Trinidad》导演归属错——`de Paz Vega` →
    `de Laura Alvea y José F. Ortuño`（fix2）。
  - BREVES（`content12.py:148`）：LA RAE 简讯——旧行
    `El jueves 3 vota a su director: ¿renueva Muñoz Machado? (Página 3)` →
    `El jueves 10, nuevo director. (Página 3)`（fix4 改写，fix2 缩短版已并入）。
  - N1（`content12.py:186`）：P2 框题——`EL PUENTE, COMUNIDAD A COMUNIDAD` →
    `EL PUENTE`（fix2）。读者语 gloss `各地放假一览` 原样保留（PIL 量算新框题 advance 302.3px，框内余 ~102.2px；核心同框 gloss 即此串，实收余量 18.0px——本版 PIL 余量更大源于字体度量差异，门禁以 boxtitle_check 实测为准，见下）。
  - D4-1（`content34.py:23`）：P3 RAE 段重写——12-01 撤选、12-03 首轮无人过半、
    12-10 两人第二轮（fix4；逐字照搬核心）。
  - D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决
    `El jueves 10, la dirección se decide entre...`；注释按读者语译为
    「12月10日第二轮投票决出新院长」（注的语言随讲解层语言）。
  - Q41 中文注缩短（zh-cn 专有，见 SYNC-LOG §2）：直译注「12月10日第二轮在 Fernández-Ordóñez 与 Cebrián 之间决出新院长」全串 456.7px、P8 答案栏占 2 行，而改前 zh-cn P8-keys 仅余 19.7px（末行 span 下缘 1905.2pt，底限 1920pt），+1 行（约 20.9px）即溢出（ja 前例）；注缩短为「12月10日第二轮投票决出新院长」（全串 242.0px，1 行，与改前同行数），人名在题干西语选项与 P3 段中均在位。
  - P3 图注（`content34.py:34`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)`
    （fix2 第四项；任务书未单列、按核心现行源码照搬）。
- 改后核验（源码 + SVG + `.text.md` + print/web 文字层）：7 处旧串 0 命中
  （`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、
  `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、
  `dos tercios`、`El jueves 3 vota a su director`）；6 处新串各 1 处
  （`de Laura Alvea y`、`José F. Ortuño` 两半各 1 处——人名跨栏断开，两半顺序在位；
  `El jueves 10, nuevo director. (Página 3)`、`no se presenta a la reelección`、
  `segunda votación entre Inés`、`la dirección se decide entre`）；Q41 印 `41. B`；
  Q75 仍印 `75. jugar`，`jugando` 0 命中；TO-FILL 22 处四处一致。
  P3 图注首行右缘 1346.4pt（≤ 栏右缘 1396.5pt）；BREVES LA RAE 行
  下缘 1708.9pt（＜ 框底 1717.5pt）。
- 重渲染：2026-12-05 14:42–14:50 UTC（合规锁 `es-sync-c-fix24-35387-20261205T144200Z`，
  见 `render-all-sync-c.log`），`run.py` / `render.py` 均 rc=0，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150。
- 门禁（`run_gates_sync_c.py`，日志 `hidden_files/w50/scratch-es-sync-c/`）：
  `freeze.py diff` rc=0（对照 fix4 核心 SVG；P1–P7 0 差异（本版讲解层即核心简体中文）；P8 +5/-12 串为 Q41 新注）；
  `p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、
  keydiff=[]；zh-cn 答案注释与核心同文，故无 keydiff）；
  `occlusion_audit.py` 自检 OK、**0 flags**；`boxtitle_check.py` **0 DEFECT，0 OBSERVE**（N1 框题缺陷已清零，改前 +102.5px → 本轮 0 DEFECT）；
  `spill_sweep.py` **0 SPILL**；栏头出框扫查（`sweep_text_overflow_sync_c.py`）**0 flags**；
  print/web 文字层 46661/46661 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；
  `.text.md` 45785 字节、1894 行。
- 新产物 SHA/尺寸见 §9（print `2a305d8c…`、web `df370133…`、
  text.md `3c542379…`）。SVG 哈希变化仅 P1、P2、P3、P8（预期）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；
  freeze baseline 未重跑（属核心重渲染，超出同步范围；p8 compare 已对 fix4
  实测核心 P8 做对照，extract 150/150）。
- 后续：修完不等于定稿——本版待重校（协调员另派），一整轮零问题方可定稿。
