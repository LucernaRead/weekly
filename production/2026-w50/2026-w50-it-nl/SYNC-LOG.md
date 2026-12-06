# SYNC-LOG — it-sync-C7a · 2026-w50-it-nl

7ª 复核同步：协调员裁定（2026-12-05 01:30 UTC）**7ª 正确，6ª 错误**，
原 2026-12-02 16:26「6ª 正确」裁定撤销。报纸原句「Nel ranking
stagionale l'Italia è 7ª con 9,214 punti」——「ranking stagionale」指
赛季系数表；2026 年 11 月 26 日周四欧联/欧协联之后的赛季表为英格兰
10,708、葡萄牙 9,900、比利时 9,725、德国 9,571、土耳其 9,500、西班牙
9,281、**意大利 9,214 第 7**（六个独立来源一致）。「第 6」的表（意大利
9,214、西班牙 9,125）是五年系数欧冠附加名额表，是另一张表，不能作为
「第 6」的依据。执行：it-sync-C7a，2026-12-05 01:31–01:35 UTC。

## 改动（仅一处，源码级；产物未动）

| 位置 | 改动 |
|---|---|
| `content56.py:183` | `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` → `… è 7ª con 9,214 punti.` |

- 本版源码曾于 2026-12-02 18:37 UTC 被改 7ª→6ª，**未重渲染**——产物
  （2026-12-02 10:48 渲染）一直印 7ª。本轮改回 7ª 后源码与产物重新
  一致；`freeze baseline 8/8`（下）逐字节证实，**故未重渲染**。
- 改后核验：`content56.py` 内 `è 7ª con 9,214` ×1；全版 `content*.py`
  内 `è 6ª con 9,214` ×0、`7ª` ×1（仅排名句）；`La 6ª giornata di
  Champions…`（原有欧冠比赛日句）一字未动；`content12.py` `18.20` ×3、
  `17.30` ×0。讲解层无 `7ª` 对应译文——该句为意大利语核心句，无读者语
  译文——故无第二处可改。
- `18.20` 三处一字未动。

## 门禁（全部独立重跑，本轮）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（改回 7ª 的源码重跑与现产物逐字节相同；build-copy 已删，省盘） |
| freeze diff（core build-13 SVG vs 本版） | rc=0；新增 CJK 36 字（全为 U+3000 家具分隔符）、新增 Latin 串 375；核心修正串恰为预期：removed `17.30` ×3、added `18.20` ×3；added `6ª` 排名句 ×0、added `7ª` ×0、removed `7ª` ×0（7ª 排名句核心与本版相同，不进差分） |
| 冻结裁决 `adjudicate_it_B.py` | **PASS**（反向还原后与核心源码逐字节一致） |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build-11 同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，209 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，62 candidates，62 OBSERVE） |
| sweep_it_C7a（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页相同；pdftotext 各 **45,382 B，逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 150 题（export 登记表；答案附录 1–150） |

## 目检（8 卡逐张看过，本轮）

- P1：版面干净，无溢出/重叠；`IL GIRONE (TO-FILL)` 为核心原有占位。
- P2：Gubbio 三处 `18.20` 在位（正文、侧栏 LO SAPEVI?、页底通栏标题
  `Lunedì 7 dicembre, ore 18.20`），无溢出。
- P3/P4：干净，无溢出；TO-FILL 均为核心原有占位。
- P5：Sanremo 六进一、Mina 图正常，无溢出。
- P6：UEFA 框 `L'Italia insegue il quinto posto` /
  `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` /
  `La 6ª giornata di Champions…` 三行均在框内，无溢出/重叠；
  classifica 图表、练习区、页脚 `Pagina 6 van 8` 正常。
- P7：三级语言点、ERRORI TIPICI、LA PAROLA、读者来信、下期预告均
  正常，无溢出。
- P8：150 题题面 + 全部答案与简析完整，无溢出、页脚正常。

## 最终文件（产物未动，2026-12-02 10:48 渲染件；本轮 01:35 UTC 实测）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-nl.pdf`（print） | 12,070,894 | `bf7a383df4a42bca9e019066831a25ee2b6223de568c03fa2127de439d5db94b` |
| `La-Lucerna-VOL7-it-nl-web.pdf`（web） | 1,071,515 | `2e6298f21d2278b6f74d69568ded02086d8b2417fc3d5240fe98c2355666c1a9` |
| `2026-w50-it-nl.text.md` | 44,610，1323 行 | `2fede336c2e777612a6e76bef7dccadc98c4fc57d29ae1c7cbcf9410a5c99ac4` |
| `cards/` | 6,933,558 B | — |

### SVG SHA-256（本轮实测，与 fix1 后 KIT 所载一致）

p1 `199aae3ab0a85ff6184b70eb26e02f235090d51fa863674f359b8a263ddfc13a`、
p2 `5d39052aad1f38104e60d6d3370bd1423f7396043ea1b4993a20a81acf31e88d`、
p3 `9239c2c42f267b1a694784b35e83a47ac91dace5514be8447c08941e503dda7f`、
p4 `917a8a84ae61b1a57f1a8e1b82db06b63313a57ed9882272ae975593e2184a9d`、
p5 `fb130333a8842a43902fac35cd741adc7cac7f8d6675df4cb66311f2197a8330`、
p6 `f3cc0b560b8a5cf59e7f042f430237332e7cfad9177d9d213796faa8425117de`、
p7 `d26e3a3e8d7198b4232cecad07adedcc76bfd22809565dba24859449ca2397c3`、
p8 `47ea7a009f59c606685219da7b2f0c4e8cbe60404562dbe4f59394815fe51027`。

## 注

1. 同步完不等于定稿：本版 round1 全量校由协调员另派（SOP §8.4）。
   本轮未跑 insert.py，未 commit，未 push，未跑 lint --write，未发
   Discord。KIT 已同步更新（本节）。
2. 本版源码 12-02 18:37 的 7ª→6ª 单改，曾使 `adjudicate_it_B.py`
   FAIL（源码与核心成品脱节）；本次改回 7ª 后 adjudicate 恢复 PASS。

## 日志

`hidden_files/w50/scratch-it-sync-C7a/`：`presync-svg-nl.txt`、
`driver-norender.sh` + `driver-norender-nl.log`、
`run_gates_C7a.py` + `gates-nl.json`、`freeze-baseline-nl.log`、
`freeze-diff-nl.json/.log`、`p8-extract-nl.json/.log`、
`p8-compare-nl.json/.log`、`occlusion-nl.json/.log`、
`boxtitle-nl.log`、`spill-nl.log`、`sweep-nl.log`、
`adjudicate-nl.log`、`run_pdf_gates_C7a.py` + `pdf-gates-nl.json`、
`gates/qc-nl/`（8 卡 + p1-top/p6-mid/p8-bottom 裁切）。

---

# SYNC-LOG 追补 — it-sync-B · 2026-w50-it-nl（6ª 同步，2026-12-05 04:35–04:37 UTC）

同步：core-it fix8 build 14 已落地（2026-12-05 01:53–01:54 UTC；最终裁定
01:50 UTC：**UEFA 排名 6ª 正确、Gubbio 点灯 18.20 正确**；01:30 的 7ª
裁定已撤销——本文件上文 C7a 的 7ª 同步记录随之作废）。本版同步只涉及
排名句一处，Gubbio 三处一字未动。执行：it-sync-B（接续员）。

## 改动（仅一处；源码由前任员纠回，本轮核验在位、未再改源码）

| 位置 | 改动 |
|---|---|
| `content56.py:183`（P6 UEFA 排名盒） | `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` → `… è 6ª con 9,214 punti.` |

- 接续前核验：`content56.py:183` 已是 `6ª`（前任员 01:49 纠回）；
  全版 `content*.py` 内 `è 7ª con 9,214` ×0；`:184` 原有句
  `La 6ª giornata di Champions…` 一字未动；`content12.py`
  `18.20` ×3、`17.30` ×0。讲解层无荷兰语译文引用该排名句
  （意大利语核心句），故无第二处可改。
- 同步前盘上状态：源码 6ª、SVG 仍为 7ª（presync6-svg-nl.txt 01:49
  快照，本轮渲染前复核哈希逐字节一致）、print/web PDF 仍印 7ª
  （旧 print `bf7a383d…` 12,070,894 B、web `2e6298f2…`）、
  `.text.md` 仍印 7ª（旧 `2fede336…` 44,610 B）。

## 渲染记录

- 取锁：`wait-lock-B6.sh nl`（锁目录为任务指定的
  `weekly-git/tools/render.lock.d`，noclobber 原子建锁、读回校验），
  04:18:47Z 起轮询，04:35:48Z 取到（`it-sync-B-nl
  2026-12-05T04:18:47Z pid=26566`；队列：es-core-fix2 →
  de-ko-fix3b（持锁约 8.5 分钟，日志在写、活锁）→ it-en-fix1b
  （持锁约 8 分钟））；渲染前可用内存 882MB（≥500MB）。
- `render_one_6.sh nl`：`run.py` rc=0、TOTAL 150、零 OVERFLOW；
  `render.py` rc=0（print + web 双出）；`export_it_B.py nl`
  rc=0。渲染 04:35:54–04:37:05Z。
  渲染后核验：p6 SVG 含 `è 6ª con 9,214` ×1、全部 SVG 内 7ª ×0；
  p2 SVG `18.20` ×3、`17.30` ×0；`.text.md` 内 `6ª` ×1、`7ª` ×0、
  `18.20` ×3、`17.30` ×0（grep 与 Python 去 base64 交叉核验一致）；
  print PDF 文字层含 `è 6ª con 9,214` ×1。
- 锁释放：锁目录验 token 一致后删 `owner.txt`（任务指定的
  `tools/render.lock.d`；旧 `release-lock-B.sh` 指向另一锁目录，
  本轮未用）。锁目录留空，未动他人锁。

## 产物（2026-12-05 04:36–04:37 渲染，8 页）

| 产物 | 同步前 | 同步后 |
|---|---|---|
| print `La-Lucerna-VOL7-it-nl.pdf` | 12,070,894 B，`bf7a383d…` | **12,070,898 B，`22d03a7c8de8d60b12aa90b75582a76657abceec8bdcef51284ccb7edbf395b7`** |
| web `La-Lucerna-VOL7-it-nl-web.pdf` | 1,071,515 B，`2e6298f2…` | **1,071,513 B，`7a3a004a552fe38c8a200e18483e5f4e554810712d36af3dd16b310925a512c3`** |
| `2026-w50-it-nl.text.md` | 44,610 B，`2fede336…` | **44,610 B，`4edf057c8071c5c8c10930cf7deb38aa783021e6f50d7b5844c9d5648d6e541c`**，1323 行 |
| cards P1–P8 PNG | 合计 6,933,558 B | 合计 **6,933,744 B**（仅 p6 卡变） |

- 仅 p6 SVG 变（`f3cc0b56…` → `cb2087d9…`），其余 7 张 SVG 与同步前
  逐字节相同（freeze baseline 8/8 证实）。

## 门禁（渲染后全部独立重跑，全绿；日志在 `hidden_files/w50/scratch-it-sync-B/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build-14 SVG vs 本版） | rc=0；核心修正串全 0（added 18.20 / 7ª / 6ª、removed 17.30 / 7ª 均为 0——核心已是 build 14 的 6ª/18.20 态，与本版一致）；新增 CJK 36 字（全为 U+3000 家具分隔符）、新增 Latin 串 372 |
| 冻结裁决 `adjudicate_it_B.py` | **PASS** |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（信息性，与同步前同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，209 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，62 candidates，62 OBSERVE） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页相同；pdftotext 各 **45,382 B，逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 150 题（export 登记表；答案附录 1–150） |

## 目检（8 卡中 P6 逐张看过，本轮）

- P6：UEFA 框 `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`
  清晰在框内，无溢出/重叠；`La 6ª giornata di Champions…` 下一行
  正常；整页干净。
- 其余 7 卡未逐张重检（本次为同步重渲染，仅 p6 SVG 变；门禁全绿），
  留待 round1 全量校对。

## 说明

- 未动：核心版 `core-it`（只读核对）、其他 it 版、其他周；未跑
  `lint --write` / `insert.py`，未 commit，未 push，未发 Discord，
  未运行 `dump_reg.py`。

---

## 复核重渲染（it-sync-A，2026-12-05 04:33–04:44 UTC）

- 原因：A 组派单与 B 轮重叠；按 A 组任务复核重渲染 + 独立重跑
  全部门禁，确认 B 轮产物。**本轮未改源码**（`content56.py:183`
  仍为 6ª，`content12.py` 18.20×3）。
- 取锁：`it-sync-A-2026-12-05T04:33:08Z pid=44354`，107 次 5 秒
  轮询后约 04:42:00 取到（锁目录为 A 组任务指定的
  `hidden_files/w50/render.lock.d`；其间锁主为 it-en-fix1b；
  未删/未改他人 owner.txt）。渲染前内存 1315MB 可用；释放前验
  owner 一致，04:44:35 释放。
- 渲染：04:42:09–04:43:59；`run.py` rc=0、TOTAL 150（A2 47 /
  B1 70 / B2 33，model words 91）；`render.py` rc=0；
  `export_it_B.py` rc=0；无 FLOW OVERFLOW / TOO WIDE 警告。
- 核验：源码/SVG/print/web/`.text.md` 五层一致——`6ª con 9,214`
  各 1 处（`.text.md` 行 711）、`7ª` 全 0、`18.20` 各 3 处、
  `17.30` 全 0。print PDF 文字层实测 `è 6ª con 9,214` 1 处、
  `è 7ª con 9,214` 0 处、`18.20` 3 处。
- 门禁（全部独立重跑，全绿；核心快照为 fix8 build 14 态
  6ª + 18.20，与本版一致）：freeze baseline **8/8**；
  freeze diff rc=0（新增 CJK 36、Latin 372，与 B 轮相同）；
  p8 extract **150/150**、p8 compare **CLEAN**（missing=[]、
  extra=[]、keydiff=[150]，与 B 轮相同）；occlusion **0 flags**；
  boxtitle **0 DEFECT**（24 titles，209 body lines）；spill
  **0 SPILL**（29 boxes，62 candidates，62 OBSERVE）；print/web
  文字层各 **45,382 B** 逐字节相同；P8 最小字号 **9.75pt**；
  `.text.md` 答案 distinct 150。
- 新产物（现盘为准）：print `La-Lucerna-VOL7-it-nl.pdf`
  12,070,898 B，
  sha256 `22d03a7c8de8d60b12aa90b75582a76657abceec8bdcef51284ccb7edbf395b7`
  （与 B 轮**逐字节相同**，确定性重建）；web 1,071,525 B，
  `c40480aa4c3f5c2d3746c1de3666faecc7b1c4ed0ae16a6a2ab0a11f495c5fba`
  （与 B 轮的 1,071,513 B 差 12 B，webpdf 输出非确定性字节差；
  文字层与 B 轮逐字节相同 45,382 B，门禁全绿）；text.md
  44,610 B，1323 行，
  `4edf057c8071c5c8c10930cf7deb38aa783021e6f50d7b5844c9d5648d6e541c`
  （与 B 轮**逐字节相同**）；cards 合计 6,933,744 B（与 B 轮同）。
- 仅 p6 SVG 变（`f3cc0b56…` → `cb2087d9…`），其余 7 张与
  12-02 presync 逐字节相同。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
- A 轮日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-nl.log`、
  `render-nl.log`、`freeze-baseline-nl.json/.log`、
  `freeze-diff-nl.json`、`p8-extract-nl.json`、`p8-compare-nl.json`、
  `occlusion-nl.json`、`boxtitle-nl/`、`spill-nl/`、
  `gates-nl.json/.log`、`presync-svg-nl.txt`、`postsync-svg-nl.txt`、
  `core-svg-snap-nl/`）。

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
- 四版在同一持有内串行渲染：pt 10:15:25–10:16Z、ru、nl
  10:18–10:19:47Z、ja 10:21:00Z 全部完成；锁 10:21 后验 owner
  一致释放。
- `render_one_B3.sh nl`：`run.py` rc=0、TOTAL 150、零 OVERFLOW；
  `render.py` rc=0（print + web 双出）；`export_it_B.py` rc=0。
- 产物核验（`verify_fix9fix10.py`，SVG 按 ET 文本计）：六句在
  SVG（p2/p4/p6）/`.text.md`/print PDF 文字层中各 ×1；`7ª` ×0；
  旧裸题干 ×0；p6 SVG `è 6ª con 9,214` ×1；p2 `18.20` ×3。

## 门禁（渲染后全部独立重跑，核心 SVG 为 build 16）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build 16 SVG vs 本版） | rc=0；新增 CJK 36 字（全为 U+3000 家具分隔）、新增 Latin 串 372（讲解层）；核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0 |
| 冻结裁决 `adjudicate_it_B.py` | **PASS** |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build 11 同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，209 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，64 candidates） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | PyMuPDF 逐页相同；pdftotext 各 **45,762 B，逐字节相同**；`pdftotext -layout` 两版亦逐字节相同（100,043 B） |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 1323 行，distinct 150，missing=[]、extra=[] |

## 目检（8 卡逐张）

- P1：干净，无溢出。P2：presepe 句在位、Q18 题干
  `Noi ___ (andare) al mercatino di Bolzano.` 在位、Nota 词注盒完整、
  `18.20` 三处在位；无溢出/重叠。P3：干净，无改动。
  P4：三处补入均在位（pareggi / rimonta / girone）、Nota 盒完整、
  classifica + 赛程表 + 练习区完整；无溢出/重叠。
  P5：干净，无改动。P6：copertura 句在位、UEFA 框
  `è 6ª con 9,214 punti` 在位、图表 + 练习区完整；无溢出。
  P7：干净，无改动。P8：干净，150 答案 + 范文 + Vermeer 图完整。

## 最终文件（2026-12-05 10:19 UTC 实测）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-nl.pdf`（print） | 12,071,124 | `5a44eb26d775032cf196088a4ee9db1eb5e20b8c3a4bd70a29d0deb7e16340cb` |
| `La-Lucerna-VOL7-it-nl-web.pdf`（web） | 1,071,758 | `bc0236492e5a9b866c6bf48311b1860fe989d32dca45c1f8c8a3f0acb3215a24` |
| `2026-w50-it-nl.text.md` | 44,971（1323 行） | `f24a23eb3f06bf0e63db2f71a34bfd10424c9777e4444007da0fa79cefbb52ac` |
| `cards/` | 6,984,409 B | — |

- SVG 8 张：仅 p2/p4/p6 变（`5d39052a…` → `9a73ef05…`、
  `917a8a84…` → `805e5c24…`、`cb2087d9…` → `72b7fca7…`），
  其余 5 张与同步前逐字节相同。

## 注

1. 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
   Discord；未跑 `node lint.mjs --write`，未手改 index.json。
   同步完 ≠ 定稿：round1 全量校由协调员另派（SOP §8.4）。

## 日志（本轮）

`hidden_files/w50/scratch-it-sync-B/sync-fix9fix10/`：
`apply_sync_fix9fix10.py` + `apply-sync910.log`、`wait-lock-sync910.sh` +
`mytoken-fix9fix10.txt`、`release-lock-sync910.sh`、`render_one_B3.sh` +
`verify_fix9fix10.py` + `render-nl-b3.log`、`run_gates_itB3.py` +
`run-gates-nl-b3.out` + `gates-nl.json`、`freeze-baseline-nl.log`、
`freeze-diff-nl.json/.log`、`p8-extract-nl.json/.log`、
`p8-compare-nl.json/.log`、`occlusion-nl.json/.log`、`boxtitle-nl/`、
`boxtitle-nl.log`、`spill-nl/`、`spill-nl.log`、`sweep-nl.log`、
`adjudicate-nl.log`、`run_pdf_gates_itB3.py` + `pdf-gates-nl.json`、
`layout-nl-print.txt`、`layout-nl-web.txt`、`postsync-svg-nl.txt`、
`adjudicate_it_B.py`、`map_it.py`、`apply_fanout_it.py`、`sweep_it_B.py`。
