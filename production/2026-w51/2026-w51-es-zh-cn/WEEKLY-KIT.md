# WEEKLY-KIT — La Lucerna · VOL.8 · 西班牙语周报 × 简体中文读者版（W51）

刊期：2026-12-14（周一）至 2026-12-20（周日）。目标语：西班牙语（es）。
读者语：简体中文（zh-cn）。扩散版：西班牙语核心（`production/2026-w51/core-es/`，
round-2 修正后定稿，见核心 KIT §10）＋讲解层简体中文。构建者自查本，不是最终
定稿——最终定稿由独立校对员复核。

扩散方法：**恒等扩散**——核心讲解层本身就是简体中文（核心 KIT §2 P8：
「每题一句中文简析」；核心 P1 刊语、家具、讲解均为简体中文），故本版构建
代码与核心逐字相同，仅两处版内改动（见 §7 / FIX-LOG.md）：P1 BREVES 框高
416→432（核心既有溢出，本版修掉）、P8 答案分隔符 `— PÁGINA N —` →
`— 第 N 版 —`（读者语家具），以及三处 P8 注释纠错（Q14/Q45/Q135，见 §8）。
简繁中文各独立原生制作，绝不互译——本版未引用繁體版任何文字；核心中文层
经繁體探针字符核查零命中（见 FIX-LOG.md Pass 0）。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif）。刊名 La Lucerna。VOL.8（台账
  `production/volumes.json`：2026-W51=8，本构建未动）。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 74 /
  B2 28。按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。
  按题型：完成句子 47、单选 52、词汇配对 16、造句 7、句型转换 6、判断对错 4、
  完形单选 13、翻译 4、写作 1。范文 99 词（实测 `len(MODELO.split()) == 99`）。
- P8 答案最小字号：10.12 pt（PyMuPDF 实测，SOP §1.1 下限 9.75 pt；低于
  11.25 pt 目标，按 §1.1 步骤 4 放行并记录；与核心同值）。
- 输出：print PDF `La-Lucerna-VOL8-es-zh-cn.pdf`（CairoSVG 全量渲染，8 页，
  瘦身后 530,173 字节，见 §9）；web PDF `La-Lucerna-VOL8-es-zh-cn-web.pdf`
  （`tools/webpdf.py`，瘦身后 658,431 字节，文字层与 print 版逐字节一致，
  见 §7）；文本导出 `2026-w51-es-zh-cn.text.md`（SVG 导出，51,118 字节，
  1,383 行）；`ABSTRACT.txt`（简体中文读者版摘要，一行，无 ASCII 双引号，
  见 §10）。**build 3**（2026-12-08）：Stranger Things 周年重构（见 §7 末
  / FIX-LOG.md Pass 4）——仅 content56.py 改动，仅 P5/P8 SVG 变化，
  P1–P4/P6/P7 与 build 2 逐字节相同；ABSTRACT 未变。

## 2. 逐版内容（与核心一致，只列讲解层语言）

内容、事实、日期、题量与核心 KIT §2 逐版相同，此处只记扩散层：

- P1 头版：讲解层为简体中文（头条、即学即练、本周五大看点、正式计票周、
  结果待填、讲解｜…正式计票 · 海外选票 · 宣布当选 · 绝对多数）；西班牙语
  正文、标题、TO-FILL 框与核心逐字一致。
- P2–P6：讲解、题型名、练习说明、图表注释为简体中文；西班牙语文章、赛程表、
  结果表、图表数字与核心一致；TO-FILL 19 处原样保留（见 §6）。
- P7 精讲：三级语言点讲解、易错诊所点评、本周生词释义、读者园地编辑部说明、
  金句译注、下期预告说明为简体中文；金句 8 条为本期正文原句（西班牙语），
  金句核查 8/8（正文 1 次＋P7 1 次）。
- P8 测评＋答案（38 题，A–H 与核心同结构）：题型名、答案分隔符为简体中文
  （`— 第 N 版 —`，本版改动，见 §7）；答案 1–150 全数印刷，每题一句中文简析；
  范文题标 ✓，范文 99 词。

## 3. 本周金句（与核心相同，见核心 KIT §3；中文译注见 P7）

1. «El Gordo deja 400.000 euros por décimo.»（P1）
2. «Los niños de San Ildefonso cantan los números y los premios, uno a uno, en directo por televisión y por radio.»（P1）
3. «El mercado de la Plaza Mayor abre del 27 de noviembre al 31 de diciembre.»（P2）
4. «La Fira de Santa Llúcia se celebra desde 1786.»（P2）
5. «La gala será el sábado 6 de febrero de 2027 en el Navarra Arena de Pamplona.»（P3）
6. «La jornada 17, la última antes del parón de Navidad, se juega el fin de semana del 19 y el 20 de diciembre.»（P4）
7. «El jueves 17 de diciembre se dan a conocer las 18 canciones candidatas del Benidorm Fest 2027.»（P5）
8. «En la primera votación, el candidato necesita la mayoría absoluta: 176 escaños de 350.»（P6）

## 4. 趋势 / 事实来源

与核心 KIT §4 相同（趋势池 `hidden_files/w51/trend-es.md`、W50 承诺兑现、
日期核实、事实核对要点、红线）。扩散版不新增事实、不改写任何事实；讲解层
只解释核心已有内容。三处 P8 注释纠错（Q14/Q45/Q135）只改讲解层分析，不改
任何事实（见 §8 / FIX-LOG.md）。

## 5. 图片

与核心 KIT §5 相同（P1 1890 年 Teatro Real 舞会版画 PD、P3 编辑部线描电影机、
P5 编辑部线描话筒、P7 祈祷书、P8 天鹅钢笔、顶栏三色蛾）。图片文件随构建代码
复制，未改动。

## 6. TO-FILL（待补填清单）

与核心 KIT §6 逐字相同：**「[TO-FILL]」字样共 19 处**（SVG 内 19 处、
`.text.md` 内 19 处；`content*.py` 代码内 19 处，另有 3 处文件头注释提及）：

1. **P1 BREVES**（1 处）：RAE 院长结果——12 月 10 日周四第二轮投票。
2. **P3 事实框**（2 处）：Goya 提名（周二 15 日 11:00）＋ Forqué 获奖者（周六 19 日晚）。
3. **P4 赛果**（5 处字样，2 组数）：J16 赛果（3 处）＋ Champions J6 赛果（2 处）。
4. **P6 结果框**（10 处字样）：标题标记 1、表头标记 1、数值槽 8 个。
5. **P6 养老金确数**（1 处）：2026-12-15 周二公布后填。

本版未预写任何一处；填数轮由协调员统一更新核心＋全部版本＋重校。填数一致性
要求（胜者须与 P6 正文一致，PP / Feijóo）同样适用，见核心 KIT §6。

## 7. 构建命令与门禁输出（2026-12-08，build 2 终版）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # SVG 生成
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 锁下串行渲染
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w51/core-es --core-svg production/2026-w51/core-es/svg --out <scratch>/freeze1
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w51/core-es/svg --edition-svg production/2026-w51/2026-w51-es-zh-cn/svg --json <scratch>/freeze-diff-final.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w51/2026-w51-es-zh-cn/svg/p8-ejercicios.svg --total 150 --json <scratch>/p8-extract-final.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w51/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w51/2026-w51-es-zh-cn/svg/p8-ejercicios.svg --total 150 --json <scratch>/p8-compare-final.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w51/2026-w51-es-zh-cn/svg --json <scratch>/occlusion-final.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w51/2026-w51-es-zh-cn
tools/venv/bin/python tools/spill_sweep.py production/2026-w51/2026-w51-es-zh-cn
tools/venv/bin/python tools/style_check.py production/2026-w51/2026-w51-es-zh-cn/La-Lucerna-VOL8-es-zh-cn.pdf production/2026-w51/2026-w51-es-zh-cn/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w51/2026-w51-es-zh-cn
```

构建 scratch：`hidden_files/w51/scratch-fanout-es-zh-cn-dec08/`（`fix1.py`、
`fix2.py`、`apply_d2.py`、`apply_d2c.py`、`extract_cjk.py`、`cjk-inventory.txt`、
`three_way_check.py`、`measure_junctions.py`、`export_text_fanout.py`、
`dump_reg.py`、`registry.json`、`render_driver.sh`、`build1/2.log`、
`freeze1/`、`freeze-diff-final.json`、`p8-extract/compare-final.json`、
`occlusion-final.json`、`boxtitle/spill-final.log`、`threeway-final.log`、
`junctions.json`、`edge-scan(-shipped).log`、`style(-shipped).log`、
`fat-print/web-b2.pdf`、`slim-print(-dedup).pdf`、`slim-web.pdf`、
`print/web*.txt`、`edition-svg-build1/2/final/postrender.sha256`）。

- `run.py`（build 2）：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；
  A2 48 / B1 74 / B2 28；按版 10/18/18/18/18/18/12/38；按题型 完成句子 47、
  单选 52、词汇配对 16、造句 7、句型转换 6、判断对错 4、完形单选 13、翻译 4、
  写作 1；MODELO 99 词；ALL DONE。Flow ends：P2 col3 1072.83、P3 col3 1499.25、
  P4 col3 1105.0、P5 col3 1402.75、P6 col3 1416.45、P7 col3 1963.89（与核心
  逐值相同）、P8-keys flow cursor 2471/2560（核心 2486；分隔符改短所致）。
- `freeze.py baseline`（核心复现）：**8/8 SVGs byte-identical**
  （repointed files: none）；核心完整性确认（shipped core SVGs 构建前后
  未变）。
- `freeze.py diff`（对照已发核心 SVG）：rc=0。P1–P7 **0 差异**（恒等扩散
  的直接证据；BREVES 框高改动不涉文字、D2 只改 x 坐标）；P8 +61/−13 串，
  新增 CJK 25 字：`第`×8、`版`×8（P8 分隔符 `— 第 N 版 —`）、`西`/`班`/`牙`
  各 1（Q14 注：西班牙广场）、`时`/`间`/`状`各 1＋`系`×2（Q135 注）、
  `系`已计＋`表`×1（Q45 注）——**全部为讲解层**，新增 Latin 字符串 0。
  删除串恰为 8 条旧分隔符 `— PÁGINA N —` 与 5 条重切分残片。核心正文冻结。
  （注：任务书「新增 CJK 须为 0 汉字」按字面与读者语分隔符指令不可兼得——
  本版执行了明确的分隔符指令，并将 25 字新增逐字裁定为讲解层家具/注释，
  除此以外新增汉字为 0。见 FIX-LOG.md Pass 1。）
- `p8.py extract`：**150/150**，编号 1–150 连续无缺重。
- `p8.py compare`：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、
  keydiff=[]）。
- 三向键核查（`three_way_check.py`，本版改写 es-ko 版：分隔符正则改为
  `— 第 \d+ 版 —`，按基线分组后剔除分隔符行；类型名 `完成句子`）：
  (a) 注册表键 vs 核心 150/150；(b) P8 SVG 印刷键 150/150，注册表 vs
  印刷键 150/150；Q150 注册表键 `（开放题，范文如下）`，印版行
  `✓ 范文见本版 H 区（99 词）`（预期）；(c) key-in-article 150 checked，
  0 missing。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls
  静默）；**0 flags**。
- `boxtitle_check.py`：**0 DEFECT**，2 OBSERVE，均为核心既有、与核心逐值
  相同：P2 +112.0px（`圣诞集市一览`）、P5 +17.7px（`数字`），溢出进空栏。
- `spill_sweep.py`：**0 SPILL**，99 OBSERVE。核心同扫为 1 SPILL
  （P1 BREVES `bajo la lluvia.` +10.40px，框底 2290.0）——本版框高
  416→432 后清零（框底 2306；下一行 y=2348）。
- D2 交界扫描（`measure_junctions.py`，本版改写 es-ko 版：韩文正则改为
  汉字 `[\u4e00-\u9fff]`，渲染卡片实测）：141 个交界，**0 处 ≤1px**
  （最小间隙 4px，分布 4–23px）。D2＋D2b＋D2c 已移植进本版 `svglib.py`
  副本（核心未动），源字符串未改。
- `pdf_edge_scan.py`（已交付 PDF）：8 页，**0 TOUCH，0 NEAR**。
- `style_check.py`（已交付瘦身后 print PDF）：rc=0；8 页；P1 最小 11.62 pt、
  P2 12.75、P3 11.62、P4 12.75、P5 11.62、P6 12.75、P7 11.62、**P8 10.12 pt**；
  纸色 #fbfaf6；VOL.4/5 计数 0；CJK 可见字符 491；徽章 138 个
  （A2 42 / B1 71 / B2 25），错配 0；徽章非 ASCII 0。「fills outside palette」
  11 色全部为继承项，与核心 KIT §7 所列逐色一致（顶栏 moth SVG 自带色 8 色
  ＋#cac8ba＋#f4efe0/#efe8d2）。
- print/web PDF `pdftotext` 字节一致（48,649 字节，瘦身前后均一致；肥版与
  瘦身版文字层逐字节相同，见瘦身记录）。
- P8 末行基线**实测**（非 flow cursor）：PDF span origin 1903.53 pt =
  SVG y 2538.04（Q74 答案行 `74. capítulo — capítulo final = 大结局`，
  第 2 栏）；页脚线 SVG y 2596 → **58.0 px 间隙**。末分隔符
  `— 第 8 版 —` 基线 SVG y 2533.56（62.4 px 间隙）；Q150 行基线
  SVG y 2454.58（141.4 px 间隙）。Flow cursor 2471 仅作参照。
- 渲染（`render_driver.sh`，锁 `tools/render.lock.d`）：build-2 驱动
  10:32:35Z 启动，轮询 5 秒等锁（先后经 fix-es-nl-r3、fix-es-fr-spill、
  es-it-correction 三任锁主），10:39:57Z 取锁（取锁时可用内存 1,804MB，
  ≥500MB 门），`render.py` rc=0 于 10:41:57Z，10:41:57Z 释放（owner.txt
  核对无误）。肥版 print 3,362,908 字节、web 794,317 字节（文字层
  48,649 字节）。渲染后 SVG 哈希与 build 2 逐字节相同（build2 ==
  postrender）。build-1 渲染（10:26:26Z 取锁即得，rc=0 10:28:05Z，
  print 3,362,726 字节）因 fix2 三处注释改动已作废，肥版未保留。
- 瘦身：print 经 `tools/jpeg_passthrough.py`（A4×150 q80）
  3,362,908 → 2,104,082 B，再经 `tools/font_dedup.py` → **529,217 B
  （< 1 MB）**；web 经 `tools/flate_to_jpeg.py`（q80）794,317 →
  657,643 B（web 未用 font_dedup）。每步文字层与肥版逐字节相同；
  瘦身后 style_check / edge scan / print-web 文字比对在已交付文件上
  重跑，全绿。肥版留 scratch（`fat-print-b2.pdf`、`fat-web-b2.pdf`）。
- 文本导出：`export_text_fanout.py`（stub-bslib4，仿 es-ko 版；读者语
  Simplified Chinese (zh-cn)）从当前源稿导出，51,006 字节、1,383 行、
  150 题；注册表 keydiff vs 核心 []；TO-FILL 19 处。
- 检查工具说明：本版跑过的检查工具为上述共享工具（`tools/` 下
  freeze.py / p8.py / occlusion_audit.py / boxtitle_check.py /
  spill_sweep.py / style_check.py / pdf_edge_scan.py /
  jpeg_passthrough.py / font_dedup.py / flate_to_jpeg.py）＋本版
  scratch 内自写的三项补充脚本（`three_way_check.py`、
  `measure_junctions.py`、`export_text_fanout.py`）。本版**没有**
  edition-local `checks.py`，KIT 不写此类 PASS 行。`tools/checks.py`
  不存在。

## 7b. 构建命令与门禁输出（2026-12-08，build 3 终版；Stranger Things 周年重构）

构建 scratch：
`hidden_files/w51/scratch-fix-es-zh-cn-stranger-dec08/`（`fix3.py`、
`content56-build2.py`、`dump_reg_b3.py`、`registry.json`、
`build2-svg/`（build-2 SVG 重建）、`build3.log`、`build2-recon.log`、
`freeze1/`、`freeze-diff-b3.json`、`freeze-diff-core-b3.json`、
`p8-extract/compare-b3.json`、`occlusion/boxtitle/spill-b3.log`、
`threeway-b3.log`、`junctions-b3.log`、`junctions.json`、
`render_driver_b3.sh`、`render-b3.log`、`fat-print/web-b3.pdf`、
`slim-print/web-b3.pdf`、`slim-print-dedup-b3.pdf`、
`print/web-fat/shipped-b3.txt`、`edition-svg-build2/3/postrender.sha256`、
`text-build3.md`）。

- `run.py`（build 3）：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；
  A2 48 / B1 74 / B2 28；按版 10/18/18/18/18/18/12/38；按题型与 build 2
  逐值相同；MODELO 99 词。Flow ends：P5 col3 1433.28（build 2：1402.75，
  etvous 框多一行）、P5-main 1214（底 1560）、P5-ex 2288（底 2580）、
  P6/P7 与 build 2 逐值相同（P7 col3 1963.89）、P8-keys 2471/2560。
- SVG 差分 vs build 2：仅 p5/p8 变化（见 §9）；P1–P4/P6/P7 逐字节相同。
- `freeze.py baseline`（核心复现）：**8/8 SVGs byte-identical**，核心
  SVG 构建前后未变。
- `freeze.py diff` build 2 → build 3：rc=0。P1–P4/P6/P7 **0 差异**；
  P5 +24/−22 串、P8 +8/−2 串，逐串核对全部为 Stranger Things 重构行；
  新增 CJK 12 字（P5 年/四/一/前/重/，；P8 年×2/首/播/三），全为重构
  注释；新增 Latin 19 串全在 P5，为重构西班牙语原文（内容修正，非
  恒等扩散）。freeze diff 核心 → build 3：P5 同数（核心 P5 ＝ build-2
  P5），P8 +69/−15。**P5 现与核心有意不同——核心仍带旧错，本版在核心
  重构前不得从核心重扇。**
- `p8.py extract`：**150/150**；`compare` vs 核心：**CLEAN**，
  keydiff=[]。
- 三向键核查：(a) 注册表键 vs 核心 150/150；(b) P8 SVG 印刷键 150/150，
  注册表 vs 印刷键 150/150；(c) key-in-article 150 checked，0 missing。
  注册表键与 build 2 逐键相同 150/150；仅注释 68/69 变化。
- `occlusion_audit.py`：**0 flags**。`boxtitle_check.py`：**0 DEFECT**，
  2 OBSERVE（与 build 2/核心逐值相同）。`spill_sweep.py`：**0 SPILL**。
- D2 交界扫描（新鲜渲染卡片实测）：141 个交界，**0 处 ≤1px**，
  0 none-measured（最小间隙 4px，分布与 build 2 逐值相同）。注意：先在
  旧卡片上跑出过 1 处 0px 假阳性（P5 gloss 行，卡片仍是 build-2 渲染），
  重渲后消失——交界扫描必须在新鲜卡片上跑。
- 渲染（`render_driver_b3.sh`，锁 `tools/render.lock.d`）：驱动
  12:02:40Z 启动，等 fix-es-en-stranger-dec08 锁主，12:03:41Z 取锁
  （可用内存 1,251MB，≥500MB 门），`render.py` rc=0 12:05:52Z，
  12:05:52Z 释放（owner.txt 核对无误）。肥版 print 3,363,873 字节、
  web 795,105 字节（文字层 48,756 字节）。渲染后 SVG 哈希与 build 3
  逐字节相同（build3 == postrender）。
- 瘦身：print 经 `tools/jpeg_passthrough.py` 3,363,873 → 2,105,047 B，
  再经 `tools/font_dedup.py` → **530,173 B（< 1 MB）**；web 经
  `tools/flate_to_jpeg.py`（q80）795,105 → 658,431 B（web 未用
  font_dedup）。每步文字层与肥版逐字节相同；肥版留 scratch
  （`fat-print-b3.pdf`、`fat-web-b3.pdf`）。
- 文本导出：51,118 字节（+112 vs build 2）、1,383 行、150 题；注册表
  keydiff vs 核心 []；TO-FILL 19 处。
- 瘦身后已交付文件上重跑，全绿：`style_check.py` rc=0（P8 最小
  10.12 pt、徽章 138、错配 0）；`pdf_edge_scan.py` 8 页，0 TOUCH，
  0 NEAR；print/web 文字层逐字节一致（48,756 字节）。
- P8 末行基线**实测**（PyMuPDF，已交付 print PDF）：PDF span origin
  1903.53 pt = SVG y 2538.04（Q74 答案行，第 2 栏）；页脚线 SVG y 2596
  → **58.0 px 间隙**（与 build 2 逐值相同）；Q150 行基线 SVG y 2454.58。
- 七项重构逐项核验（源稿 + text.md + 注册表 + 渲染卡片 P5/P8 目检 +
  print/web 两版 PDF 文字层第 5 页提取）：新串各 1×，旧串 0×。
  全文档 `pdftotext` 会跨栏穿插行序，多行长串须按页核验，不以全文档
  grep 为准。

## 8. 自校记录（构建者自查，SOP §8）

- 自校第一轮：`proofread-round1.md`（2026-12-08，构建者自校第一轮）。
  全文通读 `.text.md` 1,383 行＋ 8 张卡片逐张目检；星期用 `date -d`
  （Europe/Madrid）复核 18 个日期全对；数字全套交叉核对；TO-FILL 19 处
  原样；金句 8/8；范文 99 词；答案抽查 25 条重推全对。**结论：NO OPEN
  FINDINGS**（零未决问题）。
- 本轮修掉的三处 P8 注释错（均在自校第一轮之前、build 2 已修，见
  FIX-LOG.md Pass 2）：Q14 La Navideña 广场错（马约尔广场→西班牙广场，
  协调员 scope addition 1）；Q135 系动词句误标宾语（协调员 scope
  addition 1）；Q45 同类系动词句误标（协调员 scope addition 2；本构建
  在核查 scope addition 1 时已按同一缺陷类先修，协调员随后追认）。
- 8 版卡片目检：P1–P8 全部通过（刊头、版式、事实、日期一致性、答案抽查
  均无误；BREVES 框内 `bajo la lluvia.` 已收进框内；P8 答案区末行距页脚
  线 58.0 px）。
- 保留未改项（见 proofread-round1.md O1–O8）：P1 奖金框全角/半角括号混用、
  P3 byline 折行、P7 诊所末条折行（均为核心原文，逐字保留）；boxtitle
  2 OBSERVE 与核心逐值相同；Q150 印版行特殊形式；P7 来信全角括号为核心
  西班牙语正文；P2 ¿Y TÚ? 中文行略去第 7 版分句（与 es-it 同式）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心文件；
  未预写 TO-FILL；`production/volumes.json` 未动。
- **build 3**（2026-12-08）：Stranger Things 周年重构后，build 2 的
  round-2 FINAL 结论在实质上不再成立——定稿与否待新一轮独立校对复核，
  本构建不宣布定稿。
- 定稿与否待独立校对复核，本构建不宣布定稿。

## 9. 最终文件（2026-12-08 12:05:52Z 渲染后实测值，build 3；瘦身后文件为准）

- `La-Lucerna-VOL8-es-zh-cn.pdf`（print，瘦身后）：530,173 字节，
  SHA-256 `8b84e193c357967efeddab7e60f9a1fa99e6a5622684e110cfc4e0b5d235b70e`
  （肥版 3,363,873 字节，见 scratch `fat-print-b3.pdf`；build 2 为
  529,217 字节，`11d85578…`，已作废）
- `La-Lucerna-VOL8-es-zh-cn-web.pdf`（web，瘦身后）：658,431 字节，
  SHA-256 `96122cd379751482a960f18c3a96d35b3865973f532251f542a2ef96a643525e`
  （肥版 795,105 字节，见 scratch `fat-web-b3.pdf`；build 2 为
  657,643 字节，`7006af77…`，已作废）
- `2026-w51-es-zh-cn.text.md`：51,118 字节，1,383 行，
  SHA-256 `2c57eedc5df5db1e5f04b5ac40824c85d10ecd64e379f184443d866ff32a6443`
  （build 2：51,006 字节，`c6f4032e…`，已作废）
- `ABSTRACT.txt`：一行，简体中文读者版摘要，无 ASCII 双引号，254 字节，
  SHA-256 `0746c2143f1ed03aee2b8237b83a2a24afe16b477f3857be9e0e8bc8fba166ae`
  （与 build 2 相同，未变）
- 8 张 `svg/*.svg`（build 3 ＝ 最终；渲染后哈希逐字节相同）：
  p1 `655b4f29e4952062c7286b47a835db56e9cf0ea1a7cf98e5fd292e9f307c1992`、
  p2 `248b8ee565cfb4f418ad1b4c0787f5cf819cc9473e169c8f613e881ee0da5481`、
  p3 `f0ccf7c6027a959d23180c05f77a5a5186af9d32569e35c94431f28a4bf61c6f`、
  p4 `206c083184f1d67ac518608761d52d7d7303029a9353dc275563584612c8c621`、
  p5 `577cf6b0fbdc19367fd01c15b19a66d287356fad9631388920744be4a600b473`、
  p6 `eb77b14979e1950e7ba448e255ee8fd04fa84e585e1481842a716acda7c9264f`、
  p7 `a5cd0863660677f27f86e3683815f1037a5a29a09e7d4e2b30280264028886ab`、
  p8 `72ac7e6f1785aa2f28f5b68030bc77583f479022d534846302007ef1953293b0`。
  （P1–P4/P6/P7 与 build 2 逐字节相同；仅 P5/P8 变化，build 2 为
  p5 `0c96f87d…`、p8 `9d5da80a…`。）
- 8 张 `cards/*.png`（1950×2700，build-3 渲染）与构建源码
  （`content12/34/56/7/8.py`、`bslib4.py`、`svglib.py`、`run.py`、
  `render.py`、`dump_reg.py`）均在
  `production/2026-w51/2026-w51-es-zh-cn/`；门禁日志见 §7/§7b scratch
  目录。

## 10. ABSTRACT.txt（简体中文，一行）

La Lucerna 西班牙语周报：12月22日 El Gordo 彩票开奖、街头圣诞集市、戈雅奖与福尔克奖、西甲与国王杯、贝尼多姆音乐节与首相任命投票——读西班牙语新闻、做150道 A2–B2 练习，附全部答案。
