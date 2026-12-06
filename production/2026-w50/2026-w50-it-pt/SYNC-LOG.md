# SYNC-LOG — it-sync-B · 2026-w50-it-pt

同步：core-it round6 裁定（2026-12-02 16:26 UTC，见 hidden_files/w50/
ledger.md）：**Gubbio 点灯 18.20 正确、UEFA 排名 6ª 正确**；fix7
改错方向（17.30 / 7ª）。本版为 build 11 态（18.20 正确、7ª 错），
同步只改一处。执行：it-sync-B（接续员），渲染 2026-12-05 01:15–01:16 UTC。

## 改动（仅一处）

| 位置 | 改动 |
|---|---|
| `content56.py:183` | `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` → `… è 6ª con 9,214 punti.` |

- 源码改动由上一任员于 2026-12-02 18:37 UTC 落地（content56.py
  mtime 18:37:23Z）；本轮接续前独立重核：`content56.py` 内 `7ª`
  仅此 1 处（改后 `6ª` ×2：排名句 + 原有的 `La 6ª giornata di
  Champions…`）；全部 `content*.py` 内 `7ª` ×0；`content12.py`
  `18.20` ×3、`17.30` ×0。讲解层无 `7ª` 对应译文——该句为意大利语
  核心句，无读者语译文——故无第二处可改。
- `18.20` 三处一字未动。

## 渲染记录

- 取锁：`wait-lock-B.sh pt`，01:07:04Z 起轮询，约 01:14:56Z 取到
  （`it-sync-B-pt 2026-12-05T01:07:04Z pid=7448`，noclobber 原子建锁、
  读回校验；队列前为 en-sync-B-nl、ko-fanout-B2-it、de-C-etvous-verify
  ko）；渲染前可用内存 1943MB（≥500MB），磁盘 58G 空闲。
- `render_one_B2.sh pt`（本轮改编：pt render.py 自带 webpdf 构建，
  故跳过重复 webpdf 步；导出用 fanout-B `export_it_B.py`；18.20
  计数加 Python 去 base64 交叉核验）：`run.py` rc=0、TOTAL 150、零
  OVERFLOW；`render.py` rc=0（print + web 双出）；`export_it_B.py
  pt` rc=0。渲染 01:15:01–01:16:33Z。
- 锁释放：`release-lock-B.sh pt`，验 owner 仍为本人 token 后删锁，
  锁目录留空。
- 产物核验（渲染后）：p6 SVG 含 `è 6ª con 9,214` ×1、全部 SVG 内
  `7ª` ×0；p2 SVG `18.20` ×3、`17.30` ×0；`.text.md` 内 `6ª` ×1、
  `7ª` ×0、`18.20` ×3、`17.30` ×0（grep 与 Python 去 base64 交叉核验一致）。
- SVG 哈希（与 fix1b 快照比对）：变化 3 张——p1 `95660120…` →
  `7596ce1c…`、p5 `2577402c…` → `8e2daecc…`、p6 `d8e5bcde…` →
  `641e95a1…`；其余 5 张逐字节相同。p1/p5 变化**不是**同步改动，
  是 fix2 遗留源码首次渲染：`content12.py` 10:38 改动（R2-2）与
  `content56.py:48` E TU? 问句恢复意大利语（R2-1，FIX2-LOG 明言
  “只改源码，不渲染，渲染待同步一次做”）；p6 变化才是本次同步。

## 门禁（渲染后全部独立重跑）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build-13 SVG vs 本版） | rc=0；新增 CJK 36 字、新增 Latin 串 301；核心修正串恰为预期：added `18.20` ×3 + `6ª` 排名句 ×1，removed `17.30` ×3 + `7ª` 排名句 ×1，added 内 `17.30`/`7ª` 均为 0（注：核心 SVG 仍为 fix7 build 13；待 fix8 重渲染核心 build 14 后再对一次） |
| 冻结裁决 `adjudicate_it_B.py` | **PASS**（本轮改 run_gates_itB.py：pt/nl/ru 改走 B 组裁决器，见注） |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build-11 同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，209 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，62 candidates，62 OBSERVE） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页相同；pdftotext 各 **45,590 B，逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 150 题（export 登记表；答案附录 1–150） |

注：`run_gates_itB.py` 原版对非 ru 版走 fanout-C 的
`adjudicate_it_c.py`（CJK 向）；pt/nl 为拉丁读者语，改走 B 组
`adjudicate_it_B.py`（pt/nl/ru），存为 `run_gates_itB2.py`，
原版未动。

## 目检（8 卡逐张看过）

- P1：版面干净，无溢出/重叠；`IL GIRONE (TO-FILL)` 为核心原有占位，
  同步前即有，非本轮引入。
- P2：Gubbio 三处 `18.20` 在位（正文、侧栏 LO SAPEVI?、页底通栏标题
  `Lunedì 7 dicembre, ore 18.20`），无溢出。
- P3/P4：干净，无溢出；P3/P4 的 TO-FILL 均为核心原有占位。
- P5：E TU? 框已是 fix2 修复后的意大利语问句
  `E tu? Quale giovane cantante ti piace di più?`，无溢出。
- P6：UEFA 框 `L'Italia insegue il quinto posto` /
  `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` /
  `La 6ª giornata di Champions…` 三行均在框内，无溢出/重叠；
  classifica 图表、练习区、页脚 `Página 6 de 8` 正常。
- P7：三级语言点、ERRORI TIPICI、LA PAROLA、读者来信、下期预告均
  正常，无溢出。
- P8：150 题题面 + 全部答案与简析完整，无溢出、页脚正常。

## 最终文件（2026-12-05 01:16 UTC 实测）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-pt.pdf`（print） | 12,075,859（fix1b：12,075,802） | `2606557454a49cec9a500e9ac6d32de612e0d84e766c5b0a677cd5d204492d8b` |
| `La-Lucerna-VOL7-it-pt-web.pdf`（web） | 1,076,455（fix1b：1,076,399） | `bb0545f67d0c5870b18a799933d757aeac293cc7040d8b3e89ba4e5c5720827b` |
| `2026-w50-it-pt.text.md` | 44,834（fix1b：44,824），1323 行 | `5de5dff4aff9491095e92c6b1904e9102d5259ce3fcb267dc40dafb5ec0248dd` |
| `cards/` | 6,951,848 B（fix1b：6,949,833 B） | — |

### SVG SHA-256（同步后实测）

p1 `7596ce1ccc05980af577ec5f87cdc6186d3a021a6113a913ddf9a22d364a0bb1`、
p2 `b4e6f6f2a7230d322f031c1e61e23d6a6d1a9f274bf91201b7654a92580cac0c`、
p3 `1aed01c7f6065dc0f23399a1339e1f9115e7921c822f6ce0ce25d16e5720494e`、
p4 `5f3cdac33ee53dab02e0329a3bc79da2108fd200cbcf88ed9d94dd142750ef4f`、
p5 `8e2daecc79007918ca3e953e565896d6d5015f6bc8416c74ede8ed8ee7690288`、
p6 `641e95a18db4019e2b6a72bc41f1307c13067aa92ce754754708c5d8454fb918`、
p7 `c0c7389e5ad6ec40ab504f2ccef0c22ba9ac5832bdff1740719518b922986978`、
p8 `1d0b86749bd8671dc4867658dc1df186bc8b27662b19ce875000fc1256af01ff`。

## 未定稿声明

本版**未定稿**：同步完 ≠ 定稿，定稿须另派独立全量校对一整轮零问题。
本轮未跑 insert.py，未 commit，未 push，未发 Discord；未跑
`node lint.mjs --write`，未手改 index.json。

---

# 6ª 复核同步 — it-sync-C7a · 2026-12-05 01:49–01:51 UTC

## 两次裁定经过

- 2026-12-02 16:26 UTC：协调员裁定 **6ª 正确**（赛季系数表口径）；
  本版源码 12-02 18:37 改 7ª→6ª，上节 01:15–01:16 渲染即按 6ª 出品。
- 2026-12-05 01:30 UTC：协调员一度改裁 **7ª 正确**（所引「第 7」表为
  实时追踪器口径）；本版源码于 01:26:29 被改回 7ª（mtime 实测）。本轮
  接续员（it-sync-C7a）原拟按 7ª 重渲染，已取锁排队等候，未及渲染。
- **2026-12-05 01:50 UTC：最终裁定 6ª 正确，01:30 的 7ª 裁定撤销。**
  决定性证据：UEFA 官网 2026-11-30 前后抓取「Association club
  coefficients - 2026/27 season (EPS)」：英格兰 10.500、葡萄牙 9.900、
  比利时 9.600、德国 9.571、土耳其 9.500、**意大利 9,214 第 6**、西班牙
  9.125；同页五年表西班牙 87.743 与 9.125 赛季值自洽。「第 7」表
  （英格兰 10.708、西班牙 9.281）是实时追踪器预先计入了尚未正式授予的
  奖励分（goaloo 11 月 27 日文明言欧冠球队已计入保底 6 分）；另有不含
  奖励分的第三种表（英格兰 9.722、意大利 8.357）同样排第 7——三种口径
  并存，唯有 UEFA 官方表是报纸「ranking stagionale」应取的口径。
  「赛前快照」理论已死：UEFA 官网 11 月 30 日前后抓取仍为
  10.500/9.125（周四赛后）；英格兰 +0.208（×9 队 = 1.872 分）不是
  整数比赛分，不可能是周四赛果增量。内证：框标题
  «L'Italia insegue il quinto posto»（追赶第 5）只有第 6 名才成立。
- 源码于 01:48:35（核心）/ 01:49:19（本版）被改回 6ª（mtime 实测）。
  本轮我未改源码——改向到达时源码已是 6ª，断言核验通过（见下）。

## 核验（本轮，未重渲染）

- 源码：`content56.py:183` 为 `… è 6ª con 9,214 punti.`；全版
  `content*.py` 内 `è 7ª con 9,214` ×0、`7ª` ×0；`La 6ª giornata di
  Champions…`（原有欧冠轮次句）一字未动；`content12.py` `18.20` ×3、
  `17.30` ×0。
- 现产物核验（任务要求先核验再定是否重渲）：print/web PDF P6 均印
  `6ª con 9,214`、`7ª con 9,214` 0 命中；`freeze baseline 8/8`
  （6ª 源码重跑与 01:16 产物逐字节相同），**故未重渲染**。
  01:30 改向期间排队的 7ª 渲染等待进程已在取锁前叫停，未动产物。

## 门禁（本轮全部独立重跑，6ª 源码 + 01:16 产物）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build-13 SVG vs 本版） | rc=0；新增 CJK 36 字、新增 Latin 串 301；核心修正串恰为预期：added `18.20` ×3 + `6ª` 排名句 ×1，removed `17.30` ×3 + `7ª` 排名句 ×1，added 内 `17.30`/`7ª` 均为 0 |
| 冻结裁决 `adjudicate_it_B.py` | **PASS** |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build-11 同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，209 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，62 candidates，62 OBSERVE） |
| sweep_it_C7a（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页相同；pdftotext 各 **45,590 B，逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt** |
| .text.md 答案 | 150 题（export 登记表；答案附录 1–150） |

## 目检（8 卡逐张看过，本轮）

- P1：版面干净，无溢出；`IL GIRONE (TO-FILL)` 为核心原有占位。
- P2：Gubbio 三处 `18.20` 在位，无溢出。
- P3/P4：干净，无溢出；TO-FILL 均为核心原有占位。
- P5：E TU? 框已是 fix2 修复后的意大利语问句，无溢出。
- P6：UEFA 框三行均在框内，无溢出/重叠；`è 6ª con 9,214 punti.` 在位；
  classifica 图表、练习区、页脚 `Página 6 de 8` 正常。
- P7：三级语言点、ERRORI TIPICI、LA PAROLA、读者来信、下期预告均正常。
- P8：150 题题面 + 全部答案与简析完整，无溢出、页脚正常。

## 最终文件（01:16 产物未动，本轮 01:50 UTC 实测，与上节一致）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-pt.pdf`（print） | 12,075,859 | `2606557454a49cec9a500e9ac6d32de612e0d84e766c5b0a677cd5d204492d8b` |
| `La-Lucerna-VOL7-it-pt-web.pdf`（web） | 1,076,455 | `bb0545f67d0c5870b18a799933d757aeac293cc7040d8b3e89ba4e5c5720827b` |
| `2026-w50-it-pt.text.md` | 44,834，1323 行 | `5de5dff4aff9491095e92c6b1904e9102d5259ce3fcb267dc40dafb5ec0248dd` |

## 日志（本轮）

`hidden_files/w50/scratch-it-sync-C7a/`：`presync-svg-6a-pt.txt`、
`driver-norender.sh` + `driver-norender-pt.log`、
`run_gates_C7a.py` + `gates-pt.json`、`freeze-baseline-pt.log`、
`freeze-diff-pt.json/.log`、`p8-extract-pt.json/.log`、
`p8-compare-pt.json/.log`、`occlusion-pt.json/.log`、
`boxtitle-pt.log`、`spill-pt.log`、`sweep-pt.log`、
`adjudicate-pt.log`、`run_pdf_gates_C7a.py` + `pdf-gates-pt.json`、
`gates/qc-pt/`（8 卡 + p1-top/p6-mid/p8-bottom 裁切）。
（注：本轮脚本目录名 `scratch-it-sync-C7a` 沿用 01:30 改向时所建，
脚本内容已换回 6ª 版——`render_one_C7a.sh` 与 `run_gates_C7a.py`
为 it-sync-B 6ª 原版的路径改编；`gates/qc-pt/` 为本轮新制。）

## 未定稿声明（重申）

同步完 ≠ 定稿，定稿须另派独立全量校对一整轮零问题。本轮未跑
insert.py，未 commit，未 push，未发 Discord；未跑
`node lint.mjs --write`，未手改 index.json。

---

## A 轮复核重渲染（it-sync-A，2026-12-05 04:44–04:49 UTC）

- 原因：A 组派单与 B 轮（01:15–01:16）重叠；按 A 组任务复核重渲染
  + 独立重跑全部门禁，确认 B 轮产物。**本轮未改源码**
  （`content56.py:183` 仍为 6ª，`content12.py` 18.20×3）。
- 取锁：`it-sync-A-2026-12-05T04:44:47Z pid=63064`，25 次 5 秒
  轮询后约 04:46:45 取到（锁目录为 A 组任务指定的
  `hidden_files/w50/render.lock.d`；其间锁主为 en-sync-C-zh-tw；
  未删/未改他人 owner.txt）。渲染前内存 1025MB 可用；释放前验
  owner 一致，04:49:27 释放。
- 渲染：04:46:50–04:48:49；`run.py` rc=0、TOTAL 150（A2 47 /
  B1 70 / B2 33，model words 91）；`render.py` rc=0；
  `export_it_B.py` rc=0；无 FLOW OVERFLOW / TOO WIDE 警告。
- 核验：源码/SVG/print/web/`.text.md` 五层一致——`6ª con 9,214`
  各 1 处（`.text.md` 行 711）、`7ª` 全 0、`18.20` 各 3 处、
  `17.30` 全 0。print PDF 文字层实测 `è 6ª con 9,214` 1 处、
  `è 7ª con 9,214` 0 处、`18.20` 3 处。
- 门禁（全部独立重跑，全绿；核心快照为 fix8 build 14 态
  6ª + 18.20，与本版一致）：freeze baseline **8/8**；
  freeze diff rc=0（新增 CJK 36、Latin 297）；p8 extract
  **150/150**、p8 compare **CLEAN**（missing=[]、extra=[]、
  keydiff=[150]）；occlusion **0 flags**；boxtitle **0 DEFECT**
  （24 titles，209 body lines）；spill **0 SPILL**（29 boxes，
  62 candidates，62 OBSERVE）；print/web 文字层各 **45,590 B**
  逐字节相同；P8 最小字号 **9.75pt**；`.text.md` 答案 distinct 150。
- 新产物（现盘为准）：print `La-Lucerna-VOL7-it-pt.pdf`
  12,075,859 B，
  sha256 `2606557454a49cec9a500e9ac6d32de612e0d84e766c5b0a677cd5d204492d8b`
  （与 B 轮 01:16 **逐字节相同**，确定性重建）；web 1,076,457 B，
  `49daba9c7e436183f0225352e13db12a2a317fa12eddb29250d932503ad18c97`
  （与 B 轮的 1,076,455 B 差 2 B，webpdf 输出非确定性字节差；
  文字层与 B 轮逐字节相同 45,590 B，门禁全绿）；text.md
  44,834 B，1323 行，
  `5de5dff4aff9491095e92c6b1904e9102d5259ce3fcb267dc40dafb5ec0248dd`
  （与 B 轮**逐字节相同**）；cards 合计 6,951,848 B（与 B 轮同）。
- SVG 8 张与 B 轮 01:16 postsync 逐字节相同。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
- A 轮日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-pt.log`、
  `render-pt.log`、`freeze-baseline-pt.json/.log`、
  `freeze-diff-pt.json`、`p8-extract-pt.json`、`p8-compare-pt.json`、
  `occlusion-pt.json`、`boxtitle-pt/`、`spill-pt/`、
  `gates-pt.json/.log`、`presync-svg-pt.txt`、`postsync-svg-pt.txt`、
  `core-svg-snap-pt/`）。

## 同步 fix9+fix10（it-sync-B，2026-12-05 10:12–10:21 UTC）

核心：fix9 build 15（P2 `il presepe`、P4 `il pareggio`/`la rimonta`/
`il girone`、P6 `la copertura` 五词补入正文）+ fix10 build 16
（Q18 题干加 `(andare)`，键 `andiamo` 不变）；核心已于 2026-12-05
10:09 UTC round8 零问题定稿（build 16）。执行：it-sync-B。

## 改动（六处，意大利语冻结正文/题干照搬核心，讲解层未动）

| 位置 | 改动 |
|---|---|
| `content12.py:170` | P2 末句后加 `In molte piazze c'è anche il presepe, con le statuine e le luci.` |
| `content12.py:243` | Q18 题干 `"Noi ___ al mercatino di Bolzano."` → `"Noi ___ (andare) al mercatino di Bolzano."`（键 `andiamo` 不变） |
| `content34.py:123` | P4 `Sassuolo–Napoli 0–0` 后加 `— due pareggi senza gol.` |
| `content34.py:125` | P4 `poi Napoli–Milan alle 20.45.` 后加 `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.` |
| `content34.py:126` | P4 `I risultati saranno inseriti prima della stampa (TO-FILL).` 后加 `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` |
| `content56.py:125` | P6 `3,4 miliardi in più.` 后加 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` |

- 改动前核验：六处锚点与核心 fix 前文本逐字节一致；五句新句 +
  新题干在本版源码中均为 0 命中；Q18 键 `andiamo` 在位；`6ª`
  排名句在位。改动后核验（`apply_sync_fix9fix10.py` 断言）：
  六处各 ×1，旧裸题干 ×0，键与 `6ª` 完好。

## 渲染记录

- 取锁：`hidden_files/w50/render.lock.d`，`it-sync-B-fix9fix10
  2026-12-05T10:12:43Z pid=15243`，10:12:43Z 起轮询，10:15:19Z
  第 32 轮取到（前 holder `ja-es-fix2-2026-12-05T10:11:30Z-pid13602`
  自行释放）；取锁时可用内存 798MB（≥500MB）。
- 四版在同一持有内串行渲染：pt 10:15:25–10:16Z、ru、nl、ja
  10:21:00Z 全部完成；锁 10:21 后验 owner 一致释放，锁目录留空。
- `render_one_B3.sh pt`：渲染前内存 1009MB；`run.py` rc=0、
  TOTAL 150、零 OVERFLOW；`render.py` rc=0（print + web 双出）；
  `export_it_B.py` rc=0。渲染 10:15:25–10:16Z。
- 产物核验（`verify_fix9fix10.py`，SVG 按 ET 文本计、其余按
  核心 FIX9-LOG §4 法）：六句在 SVG（p2/p4/p6）/`.text.md`/
  print PDF 文字层中各 ×1；`7ª` ×0；旧裸题干 ×0；p6 SVG
  `è 6ª con 9,214` ×1；p2 `18.20` ×3（SVG/`.text.md` 均 ×3）。

## 门禁（渲染后全部独立重跑，核心 SVG 为 build 16）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build 16 SVG vs 本版） | rc=0；新增 CJK 36 字（全为 U+3000 家具分隔）、新增 Latin 串 297（讲解层）；核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0（核心已是 build 16 态，修正串两侧一致） |
| 冻结裁决 `adjudicate_it_B.py` | **PASS** |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build 11 同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，209 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，63 candidates，63 OBSERVE） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | PyMuPDF 逐页相同；pdftotext 各 **45,970 B，逐字节相同**；`pdftotext -layout` 两版亦逐字节相同（100,680 B） |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 1323 行，distinct 150，missing=[]、extra=[] |

## 目检（8 卡逐张）

- P1：干净，无溢出。P2：presepe 句在位（"In molte piazze c'è
  anche il presepe, con le statuine e le luci."）、Q18 题干
  `Noi ___ (andare) al mercatino di Bolzano.` 在位、Nota 词注盒
  完整、`18.20` 三处在位；无溢出/重叠。P3：干净，无改动。
  P4：三处补入均在位（pareggi / rimonta / girone）、Nota 盒完整、
  classifica + 赛程表 + 练习区完整；无溢出/重叠。
  P5：干净，无改动。P6：copertura 句在位、UEFA 框
  `è 6ª con 9,214 punti` 在位、图表 + 练习区完整；无溢出。
  P7：干净，无改动。P8：干净，150 答案 + 范文 + Vermeer 图完整。

## 最终文件（2026-12-05 10:16 UTC 实测）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-pt.pdf`（print） | 12,076,084 | `f50848efba82863f40768e7b44f72b7f30f5fa20c3a250f940efff482b955e04` |
| `La-Lucerna-VOL7-it-pt-web.pdf`（web） | 1,076,681 | `b07703a1bc670d22dc7b7f09c3be62dbffb386d35794a8ef5423566f9d66384c` |
| `2026-w50-it-pt.text.md` | 45,195（1323 行） | `951e1820fdedb16bf8542d655ce52cfea53cbbd88a70a3970141925286bfd375` |
| `cards/` | 7,005,189 B | — |

- SVG 8 张：仅 p2/p4/p6 变（`b4e6f6f2…` → `cd673f88…`、
  `5f3cdac3…` → `59c005aa…`、`641e95a1…` → `4d79f6c8…`），
  其余 5 张与同步前逐字节相同。

## 注

1. 首版 `render_one_B3.sh` 的 SVG 核验用原始子串计数：正文句在
   SVG 内跨行断开，五句误报 0、误触 VERIFY FAIL（渲染本身已成功，
   `.text.md` 与 print PDF 核验全过）。已改 ET 文本核验
   （`verify_fix9fix10.py`），重核全绿；脚本已修，后三版直接用修后版。
2. 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
   Discord；未跑 `node lint.mjs --write`，未手改 index.json。
   同步完 ≠ 定稿：round2 全量校由协调员另派（SOP §8.4）。

## 日志（本轮）

`hidden_files/w50/scratch-it-sync-B/sync-fix9fix10/`：
`apply_sync_fix9fix10.py` + `apply-sync910.log`、`wait-lock-sync910.sh` +
`mytoken-fix9fix10.txt`、`release-lock-sync910.sh`、`render_one_B3.sh` +
`verify_fix9fix10.py` + `render-pt-b3.log`、`run_gates_itB3.py` +
`run-gates-pt-b3.out` + `gates-pt.json`、`freeze-baseline-pt.log`、
`freeze-diff-pt.json/.log`、`p8-extract-pt.json/.log`、
`p8-compare-pt.json/.log`、`occlusion-pt.json/.log`、`boxtitle-pt/`、
`boxtitle-pt.log`、`spill-pt/`、`spill-pt.log`、`sweep-pt.log`、
`adjudicate-pt.log`、`run_pdf_gates_itB3.py` + `pdf-gates-pt.json`、
`layout-pt-print.txt`、`layout-pt-web.txt`、`postsync-svg-pt.txt`、
`adjudicate_it_B.py`、`map_it.py`、`apply_fanout_it.py`、`sweep_it_B.py`。

## 瘦身（it-pt slim，2026-12-05 17:17–17:20 UTC，第 5 次尝试）

- 路线：JPEG 重压（7 张入版图 A4×150 PPI q80，10 张未入版图原尺寸 q80），
  母带备份 `scratch-it-pt-slim/assets-before/`（17/17 sha256 核对一致）。
  取锁 `it-pt-slim5-2026-12-05T1716Z-pid64757`，约 15 秒取到；渲染
  17:17:20–17:19:29（run.py rc=0 TOTAL 150，render.py + export rc=0）。
- 实测：assets jpg 5,659,668 B → 2,790,110 B（省 50.7%）；插仓 commit
  3,982,925 B ≤ 5,000,000 B；print 12,076,084 B → 963,821 B
  `c588b0d9…`；web 1,076,681 B → 925,685 B `40d60e65…`；text 逐字节未变
  `951e1820…`（45,195 B，1323 行）。
- 门禁全绿：freeze 8/8、adjudicate PASS、p8 150/150 + compare CLEAN
  （keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、
  sweep 0 flags、print/web 文字层 45,970 B 逐字节相同（与瘦身前 md5 一致）、
  P8 最小字号 9.75pt；渲染差图外均 0.000000。
- 机具/日志：`scratch-it-pt-slim/render-slim.sh` + `render-slim.log` +
  `verify-slim.py` + `verify-slim.json`；`scratch-it-pt-ko-it-slim4/`
  `run-gates-it-pt-slim4.py` + `run-pdf-gates-it-pt-slim4.py` +
  `gates-pt.json` + `pdf-gates-pt.json`。本轮未 commit，未 push，未跑 lint。
