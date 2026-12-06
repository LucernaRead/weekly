# SYNC-LOG — it-sync-B · 2026-w50-it-es

同步：core-it fix8 build 14 已落地（2026-12-05 01:53–01:54 UTC；最终裁定
01:50 UTC：**UEFA 排名 6ª 正确、Gubbio 点灯 18.20 正确**；01:30 的 7ª
裁定已撤销）。本版同步只涉及排名句一处，Gubbio 三处一字未动。
执行：it-sync-B（接续员），渲染 2026-12-05 04:15–04:17 UTC。

## 改动（仅一处；源码由前任员纠回，本轮核验在位、未再改源码）

| 位置 | 改动 |
|---|---|
| `content56.py:183`（P6 UEFA 排名盒） | `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` → `… è 6ª con 9,214 punti.` |

- 接续前核验：`content56.py:183` 已是 `6ª`（前任员 01:49 纠回）；
  全版 `content*.py` 内 `è 7ª con 9,214` ×0；`:184` 原有句
  `La 6ª giornata di Champions…` 一字未动；`content12.py`
  `18.20` ×3、`17.30` ×0。讲解层无西班牙语译文引用该排名句
  （意大利语核心句），故无第二处可改。
- 同步前盘上状态：源码 6ª、SVG 仍为 7ª（presync6-svg-es.txt 01:49
  快照，本轮渲染前复核哈希逐字节一致）、print/web PDF 仍印 7ª
  （旧 print `623fde56…` 12,073,086 B、web `9f2bc9ed…`）、
  `.text.md` 仍印 7ª（旧 `49c5c012…` 44,935 B）。
- 注：本版 round1 曾称“定稿”，01:50 终裁后该结论作废（成品印 7ª
  为错），待本次 6ª 同步 + round2 重校后重新确认。

## 渲染记录

- 取锁：`wait-lock-B6.sh es`（锁目录为任务指定的
  `weekly-git/tools/render.lock.d`，noclobber 原子建锁、读回校验），
  04:14:10Z 起轮询，04:15:01Z 取到（`it-sync-B-es
  2026-12-05T04:14:10Z pid=20819`；队列前为 it-ja-fix1b，约 50 秒
  释放）；渲染前可用内存 1229MB（≥500MB）。
- `render_one_6.sh es`：`run.py` rc=0、TOTAL 150、仅已知良性
  `FLOW OVERFLOW [P8-keys]` 一处（Q150 注记两行，见目检）；
  `render.py` rc=0（print + web 双出）；`export_it_A.py es`
  rc=0。渲染 04:15:09–04:17:05Z。
  渲染后核验：p6 SVG 含 `è 6ª con 9,214` ×1、全部 SVG 内 7ª ×0；
  p2 SVG `18.20` ×3、`17.30` ×0；`.text.md` 内 `6ª` ×1、`7ª` ×0、
  `18.20` ×3、`17.30` ×0（grep 与 Python 去 base64 交叉核验一致）；
  print PDF 文字层含 `è 6ª con 9,214` ×1。
- 锁释放：锁目录验 token 一致后删 `owner.txt`（任务指定的
  `tools/render.lock.d`；旧 `release-lock-B.sh` 指向另一锁目录，
  本轮未用）。锁目录留空，未动他人锁。

## 产物（2026-12-05 04:16–04:17 渲染，8 页）

| 产物 | 同步前 | 同步后 |
|---|---|---|
| print `La-Lucerna-VOL7-it-es.pdf` | 12,073,086 B，`623fde56…` | **12,073,089 B，`90edf6faed29c8a92e5cb6156bcfaa62436338914841967386c157e497f16654`** |
| web `La-Lucerna-VOL7-it-es-web.pdf` | 1,073,705 B，`9f2bc9ed…` | **1,073,705 B，`1d6218e44b00b7a316b85d1d4523a6f7c5beea3fbb1eaa78da26c1388bbbbb8c`** |
| `2026-w50-it-es.text.md` | 44,935 B，`49c5c012…` | **44,935 B，`7e41d24116c10174f2ba7034aa050af34cebf33ee5aaceb33f73dccef163739d`**，1323 行 |
| cards P1–P8 PNG | 合计 6,939,553 B | 合计 **6,939,735 B**（仅 p6 卡变） |

- 仅 p6 SVG 变（`39aadd6072f35a7cad6609c69e284a4f734bb0e44ee3e324884e0c9b2d332b3c`），
  其余 7 张 SVG 与同步前逐字节相同（freeze baseline 8/8 证实）。

## 门禁（渲染后全部独立重跑，全绿；日志在 `hidden_files/w50/scratch-it-sync-B/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build-14 SVG vs 本版） | rc=0；核心修正串全 0（added 18.20 / 7ª / 6ª、removed 17.30 / 7ª 均为 0——核心已是 build 14 的 6ª/18.20 态，与本版一致）；新增 CJK 44 字（全为 U+3000 家具分隔符）、新增 Latin 串 312 |
| 冻结裁决 `adjudicate_it_A.py` | **PASS** |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[45, 134, 150]（信息性，与同步前同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，207 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，62 candidates，62 OBSERVE） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页相同；pdftotext 各 **45,651 B，逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 150 题（export 登记表；答案附录 1–150） |

## 目检（8 卡中 P6/P8 逐张看过，本轮）

- P6：UEFA 框 `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`
  清晰在框内，无溢出/重叠；`La 6ª giornata di Champions…` 下一行
  正常；整页干净。
- P8：答案区 113–150 与 RISPOSTE 附录完整；Q150 注记
  `150. (tema abierto, texto modelo abajo) – Texto modelo en el
  recuadro H (91 palabras)` 在右下角完整可见，未被截断——
  `FLOW OVERFLOW [P8-keys]`（y=2561，超底边 9px）为已知良性项，
  与同步前同款，版面实际无缺失；页脚正常。
- 其余 6 卡未逐张重检（本次为同步重渲染，仅 p6 SVG 变；门禁全绿），
  留待 round2 全量校对。

## 说明

- 未动：核心版 `core-it`（只读核对）、其他 it 版、其他周；未跑
  `lint --write` / `insert.py`，未 commit，未 push，未发 Discord，
  未运行 `dump_reg.py`。

---

## 复核重渲染（it-sync-A，2026-12-05 04:22–04:29 UTC）

- 原因：A 组派单与 B 轮重叠；按 A 组任务复核重渲染 + 独立重跑
  全部门禁，确认 B 轮产物。**本轮未改源码**（`content56.py:183`
  仍为 6ª，`content12.py` 18.20×3）。
- 取锁：`it-sync-A-2026-12-05T04:22:38Z pid=31129`，58 次 5 秒
  轮询后约 04:27:20 取到（锁目录为 A 组任务指定的
  `hidden_files/w50/render.lock.d`；其间锁主为 it-sync-C-zh-tw，
  随后 zh-cn-de-fix1b2；未删/未改他人 owner.txt）。渲染前内存
  1410MB 可用；释放前验 owner 一致，04:29:10 释放。
- 渲染：04:27:27–04:28:42；`run.py` rc=0、TOTAL 150（A2 47 /
  B1 70 / B2 33，model words 91）；`render.py` rc=0；
  `export_it_A.py` rc=0。`FLOW OVERFLOW [P8-keys]` 一处为已知
  良性（fan-out 2026-12-02 裁定；B 轮 P8 卡复核：Q150 注记右下角
  完整可见）。
- 核验：源码/SVG/print/web/`.text.md` 五层一致——`6ª con 9,214`
  各 1 处（`.text.md` 行 711）、`7ª` 全 0、`18.20` 各 3 处、
  `17.30` 全 0。print PDF 文字层实测 `è 6ª con 9,214` 1 处、
  `è 7ª con 9,214` 0 处、`18.20` 3 处。
- 门禁（全部独立重跑，全绿；核心快照为 fix8 build 14 态
  6ª + 18.20，与本版一致）：freeze baseline **8/8**；
  freeze diff rc=0（新增 CJK 44、Latin 312，与 B 轮相同）；
  p8 extract **150/150**、p8 compare **CLEAN**（missing=[]、
  extra=[]、keydiff=[45, 134, 150]，与 B 轮相同）；occlusion
  **0 flags**；boxtitle **0 DEFECT**（24 titles，207 body lines）；
  spill **0 SPILL**（29 boxes，62 candidates，62 OBSERVE）；
  print/web 文字层各 **45,651 B** 逐字节相同；P8 最小字号
  **9.75pt**；`.text.md` 答案 distinct 150。
- 新产物（现盘为准）：print `La-Lucerna-VOL7-it-es.pdf`
  12,073,089 B，
  sha256 `90edf6faed29c8a92e5cb6156bcfaa62436338914841967386c157e497f16654`
  （与 B 轮**逐字节相同**，确定性重建）；web 1,073,721 B，
  `28f80cb4a7ba142578990a99fe16f4f5cadc38d9fbe7ed402e6e6144b089bd57`
  （与 B 轮的 1,073,705 B 差 16 B，webpdf 输出非确定性字节差；
  文字层与 B 轮逐字节相同 45,651 B，门禁全绿）；text.md
  44,935 B，1323 行，
  `7e41d24116c10174f2ba7034aa050af34cebf33ee5aaceb33f73dccef163739d`
  （与 B 轮**逐字节相同**）；cards 合计 6,939,735 B（与 B 轮同）。
- 注意：B 轮取锁用的锁目录是 `weekly-git/tools/render.lock.d`，
  与 A 组任务指定的 `hidden_files/w50/render.lock.d` 不是同一
  个——两锁并行时渲染可能在墙钟上重叠（本轮未撞上：B 轮渲染
  时 hidden_files 锁由已死的 01:59  stale 锁占住、无存活渲染）。
  请协调员裁定统一锁目录；本员按任务指定目录执行，未改动。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
- A 轮日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-es.log`、
  `render-es.log`、`freeze-baseline-es.json/.log`、
  `freeze-diff-es.json`、`p8-extract-es.json`、`p8-compare-es.json`、
  `occlusion-es.json`、`boxtitle-es/`、`spill-es/`、
  `gates-es.json/.log`、`presync-svg-es.txt`、`postsync-svg-es.txt`、
  `core-svg-snap-es/`）。

## fix9+fix10 同步（it-sync-A，2026-12-05 10:34–10:35 UTC）

- 任务：core-it fix9（build 15：P2 `il presepe`、P4 `il pareggio`/
  `la rimonta`/`il girone`、P6 `la copertura` 五词补入正文）+
  fix10（build 16：Q18 题干加 `(andare)`，`content12.py:243`，
  键 `andiamo` 不变）同步进本版。核心 2026-12-05 10:09 UTC
  round8 零问题定稿（build 16）。
- 源码改动（6 处，与核心逐字一致；讲解层未动）：`content12.py:170`
  presepe 句、`content12.py:243` 题干 `(andare)`、`content34.py:123`
  pareggi 句、`content34.py:125` rimonta 句、`content34.py:126`
  girone 句、`content56.py:125` copertura 句。改后逐行与核心核对，
  5 句正文 + 题干均与核心 build 16 逐字节相同，键 `andiamo` 不变。
- 渲染：10:34:23–10:35:06 UTC（锁 `hidden_files/w50/render.lock.d`，
  token `it-sync-A-2026-12-05T10:25:51Z pid=28123`，四版同一持有内
  串行）。run.py rc=0（TOTAL 150）、render.py rc=0、export rc=0。
  核验（空白归一化后计数）：6 串在 SVG 与 text.md 各 ×1，旧裸题干
  ×0；p8 SVG 与同步前逐字节相同（`f8eb6040…`）。SVG 仅 p2/p4/p6 变，
  p1/p3/p5/p7/p8 字节不变。
- 门禁（全部独立重跑，全绿；核心快照为 build 16）：freeze
  baseline **8/8**；freeze diff rc=0（新增 CJK 44、Latin 312）；
  p8 extract **150/150**、p8 compare **CLEAN**（missing=[]、
  extra=[]、keydiff=[45, 134, 150]）；occlusion **0 flags**；
  boxtitle **0 DEFECT**（24 titles，207 body lines）；spill
  **0 SPILL**（29 boxes，64 candidates，64 OBSERVE）；print/web
  文字层各 **46,031 B** 逐字节相同；P8 最小字号 **9.75pt**；
  `.text.md` 答案 distinct 150。头条溢出扫查 0 flags。
- 目检（8 卡全看过，本轮）：p2 presepe 句 + Q18 `(andare)` 在位；
  p4 三句在位；p6 copertura 句在位；p1/p3/p5/p7/p8 无变化、无
  溢出、无遮挡。P8 答案 18 仍为 `andiamo`。
- 新产物：print `La-Lucerna-VOL7-it-es.pdf` 12,073,307 B，
  sha256 `8aaec26d22c852ccaee72d9415a2033c28a01ddde764d02476ef9bfd2b1fcaf5`；
  web 1,073,923 B，
  `3501cac3b366c85ddf991b32b8395e3e65ddec452f178f55599cf8928dc93284`；
  text.md 45,296 B，1323 行，
  `7b71f9b254c48a73c300727f665fe24d59cf9a637816a6c58d79d22427c98d07`；
  cards 合计 6,992,323 B。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
  日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-fix910-all.log`、
  `render-fix910-es.log`、`freeze-baseline-fix910-es.json/.log`、
  `freeze-diff-es.json`、`p8-extract-es.json`、`p8-compare-es.json`、
  `occlusion-es.json`、`boxtitle-es/`、`spill-es/`、`gates-fix910-es.json/.log`、
  `postsync-fix910-svg-es.txt`、`core-svg-snap-es/`、
  `sweep-fix910.log`、`normgrep.py`）。

## fix1 — Q45/Q134 答案键语言纠错（2026-12-05 11:24 UTC 重渲染）

- 缺陷：Q45/Q134 答案键印成西班牙语（`Santa Lucía es el domingo 13 de diciembre.` /
  `El sorteo es en Belfast.`），应为意大利语原文。round2 §10 与此前 SYNC-LOG/KIT
  把 keydiff=[45, 134, 150] 定性为“信息性”是误判——Q45/Q134 是答案键语言错误，
  Q150（开放写作注）才是信息性差异。旧定性作废，以本节 + `FIX1-LOG.md` 为准。
- 源码：前任员 2026-12-05 10:51 改两处（`content34.py:105` Q45 键 →
  `Santa Lucia è domenica 13 dicembre.`；`content8.py:62` Q134 键 →
  `Il sorteggio è a Belfast.`），因 cron 超时中断未渲染；本轮 fix1b 核验后取双锁
  重渲染（token `it-es-fix1b 2026-12-05T11:14:52Z pid=69516`，11:15:34 取 lock1、
  11:22:31 取 lock2，渲染前内存 1130MB；释放前逐字复核 token 一致）。
- 渲染：run.py rc=0（TOTAL 150；1 条 P8-keys FLOW OVERFLOW 警告，与前轮同款、
  Q150 注记完整，裁定良性）、render.py rc=0、export_it_A.py es rc=0。
  SVG 仅 p8-valutazione.svg 变（`f8eb6040…` → `852a6139…`），p1–p7 逐字节相同。
- 门禁（全部独立重跑，全绿；日志 `hidden_files/w50/scratch-it-fix1-q45/`）：
  核心快照与 fix910 一致；freeze baseline 8/8；freeze diff rc=0（新增 CJK 44、
  Latin 309）；p8 extract 150/150、p8 compare CLEAN（missing=[]、extra=[]、
  keydiff=[150]）；occlusion 0 flags；boxtitle 0 DEFECT（24 titles，207 body
  lines）；spill 0 SPILL（29 boxes，64 candidates，64 OBSERVE）；print/web
  文字层各 46,023 B 逐字节相同；P8 最小字号 9.75pt；`.text.md` 答案 distinct
  150；adjudicate_it_A.py es PASS。
- 新产物：print `La-Lucerna-VOL7-it-es.pdf` 12,073,285 B，
  sha256 `93cfcb3b5e73b20d4553e033eced8740ceb13c2cdc95e50fce1a04dd67dd9983`；
  web 1,073,907 B，
  `10f4acb203461ca215be1a4ff4e9bd4fc39393a19f0866fbe6225d6a9b4b5770`；
  text.md 45,291 B，1323 行，
  `792d59d689c9f40edb14debabc45d352e28d1ee4e39722bd0bae847eaef26876`；
  cards 合计 6,998,568 B。
- 本版仍**未定稿**（须另派 round3 独立全量校对一整轮零问题）；本轮未跑 insert.py，
  未 commit，未 push，未发 Discord；未跑 `node lint.mjs --write`，未手改 index.json。
