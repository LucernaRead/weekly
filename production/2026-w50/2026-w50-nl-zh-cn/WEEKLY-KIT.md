# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：简体中文）

> 最小 KIT：本版在 nl-sync-B 同步时新建（2026-12-05）。fanout-B 未留 KIT；
> 仅含 §9 最终文件与 §10 同步记录；完整 fanout 规格/校对记录待 fanout 方补。
> 本版读者语即中文，与 core-nl 同一读者层：print PDF 与 core-nl build 13 逐字节相同。

## 9. 最终文件（2026-12-05 21:11 同步 core-nl build 13 后实测值）

- `De-Lucerna-VOL7-nl-zh-cn.pdf`（print）：13,143,614 字节，SHA-256 fe1e5ad8031cff36b144dded0a2a77422f6f3450f2e7dfa7599bbff1734bd689（与 core-nl build 13 print PDF 逐字节相同）
- `De-Lucerna-VOL7-nl-zh-cn-web.pdf`（web）：1,961,742 字节，SHA-256 349677371219b460127bb7f6f3de9e1733f363826768caa4f8e901f23ac918fd（核心 web 1,961,741 B `fb5e65cd…`，差 1 字节为 webpdf.py 重生成元数据差异，文字层一致）
- `2026-w50-nl-zh-cn.text.md`：46,867 字节，SHA-256 2ba33e5d3410f9aac20fccb8f93609acf76c5b007871c69d1ce05401400c3d07（核心 .text.md 46,276 B `8f241288…`，差 591 字节为导出器标点宽度不同：本版 `答案: 6 (...)` 半角，核心 `答案：6（...）` 全角；内容逐题相同）
- `ABSTRACT.txt`：**缺失**（fanout 遗留缺口，见 §10）。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,085,851；p2-leven.png 865,360；
  p3-cultuur.png 961,488；p4-sport.png 1,047,017；p5-jongeren.png 944,556；
  p6-verdieping.png 784,721；p7-taal.png 1,185,488；p8-toets.png 1,282,595。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: 64a844c368a2c52aa2d694a30ea27eb32798705e683fce14b43141e2c372e20e
- p2-leven.svg: e5473db00beeb2eda9340229c59a2cd30c9e70674ff8d444032f5d54b62a1455
- p3-cultuur.svg: 1173714993bd69d64bd7f8bd119fb9d43ccd3fddeda6e23213f5cbc279deb92c
- p4-sport.svg: d2bd8d2babdea73eb1740cc70a043f649309856ec1d361a45d4e8e88148941e7
- p5-jongeren.svg: c96f3bc939cfdc32b36ef5c16da8c14a5cfc78f84583e86425f6a8d537de79a9
- p6-verdieping.svg: eaaacf136e9943f5eed729025ce5023e9a4f064686b29ebad7228181b017d0c7
- p7-taal.svg: 5d9118721cd03f447a53ce9ab704d557452caf06a8e2cbb7052ae783ac48fcaa
- p8-toets.svg: 1d1cc5b7a604469b4687ef167d5aa81d124907f7f08c6a2de3e291f2d0c8de15
- 本 KIT、文本导出与构建源码均在 `production/2026-w50/2026-w50-nl-zh-cn/`；
  门禁日志在 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-sync-b/`
  （`*sync-zh-cn.log`、`print/web-sync-zh-cn.txt`、`products-after-zh-cn.sha256`）。

## 10. 同步 core-nl build 13（nl-sync-B，2026-12-05 21:04–21:11 UTC）

- 全记录：本版 `SYNC-LOG.md`；门禁日志见 §9 末行。
- 同步前三产物：print/web/.text.md 均不存在（首次渲染导出）；SVG 已存在（旧 Q36 + 旧 F2），重建后仅 p3/p7/p8 变化、其余 5 页逐字节相同。
- 源码改动：Q36（`content34.py:76-77` 题干 + 键 `tellen af` → `af`）+ **F2 五处逐字同步为 core 原文**（`content34.py:21` P3 段落、`:89` Q41、`:99` Q45 题干+键 `5`→`6`+注释；`content7.py:35` P7 例句、`:43` Q107）；F1/F3 源码核验在位、一字未改。F2 改动理由与逐项核验见 SYNC-LOG §七。
- 渲染：双锁 5 秒紧轮询 35 轮后 21:08:50Z 取锁（token `nl-sync-b-zh-cn-2026-12-05T21:05:59Z-pid-14797`），内存 1,834MB，render.py + webpdf.py 均 rc=0，21:11:00Z 验 token 后释放。
- 门禁全绿：freeze 8/8、freeze-diff vs 核心 +0/−0、p8 150/150（vs 核心 CLEAN keydiff=[]；vs 同步前 CLEAN keydiff=[36, 45]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print==web 文字层 raw 45,247 B / layout 101,508 B 逐字节一致、P8 最小 10.125pt、五层新旧串核查全过、8 卡逐张目检干净。
- **遗留缺口：ABSTRACT.txt 缺失**（fanout 未产出；insert.py 要求每版有读者语 abstract，须由 fanout/协调员补，不在本同步范围）。
- 同步完成 ≠ 定稿：仍须独立全量校对（round2）后才算交付。

## 11. 校对记录 — round2（独立全量重校，2026-12-05）

- 报告：本版 `proofread-round2.md`；门禁与核验日志在 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-zh-cn-round-syncb/`。
- **结论：定稿。阻断问题：0 个。**（注：版目录内此前无任何 proofread-round*.md；SYNC-LOG §六将本轮定为 round2，同批 sync-B 姊妹版亦以 round2 归档。）
- 三产物（本轮实测，与 §9 一致）：print `De-Lucerna-VOL7-nl-zh-cn.pdf` 13,143,614 B，SHA-256 `fe1e5ad8031cff36b144dded0a2a77422f6f3450f2e7dfa7599bbff1734bd689`（与 core-nl build 13 print PDF 逐字节相同）；web `De-Lucerna-VOL7-nl-zh-cn-web.pdf` 1,961,742 B，SHA-256 `349677371219b460127bb7f6f3de9e1733f363826768caa4f8e901f23ac918fd`；`.text.md` `2026-w50-nl-zh-cn.text.md` 46,867 B，SHA-256 `2ba33e5d3410f9aac20fccb8f93609acf76c5b007871c69d1ce05401400c3d07`。
- Q36 五层在位（新题干各 ×1、旧题干各 ×0，键 `af`）；F2 五处（P3 段落、Q41、Q45 键 6、P7 例句、Q107）逐字与 core build 13 原文一致，官方榜独立重验；受影响题逐题重推全对；150 题注册表/P8/`.text.md` 三方一致（A2 48/B1 71/B2 31，按页 10/18/18/18/18/18/12/38）。
- 门禁独立重跑全绿：freeze 8/8、freeze-diff vs 核心 +0/−0、run.py TOTAL 150 / FLOW OVERFLOW 0、p8 150/150（vs 核心 CLEAN keydiff=[]；vs 同步前 CLEAN keydiff=[36, 45]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print==web 文字层 raw 46,327 B / layout 101,508 B 逐字节一致、P8 最小 10.125pt、8 卡逐张目检干净、TO-FILL 0。
- 非阻断观察 4 项：Babydoll 拼写（官方 Baby Doll）、`.text.md` 与印刷版一处冒号标点差、Spotify 28 Nov 子句未直接核实（12-03 榜趋势一致）、ABSTRACT.txt 于本轮中途出现（2026-12-05 22:44 UTC，292 B）且其 `读真实新闻学荷兰语` 一句与用户 abstract 措辞规则不合、建议按 core 写法对齐。详见报告 §10。
