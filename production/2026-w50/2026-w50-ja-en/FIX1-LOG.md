# FIX1-LOG — W50 ja-en（F1「6戦の合計点」→「2戦の合計点」）

- **版**：`production/2026-w50/2026-w50-ja-en/`，W50 刊期 2026-12-07–2026-12-13，VOL.7
- **事由**：proofread round1（2026-12-02）唯一未定稿项 F1——本版由 core-ja round4 状态 fanout，core fix1 未落入；P6 定义框、P8 F 组选项 a、P8 答案 143 注三处仍为「6戦 / 6 matches」。
- **执行**：接续员（2026-12-02 10:02–10:17 UTC）。上一任 fix1 员已于 2026-12-02 07:42 改完三处源码，但其渲染脚本在等锁中被取消（render-fix1.log 仅两行，SVG/PDF 仍为 2026-12-01 16:47 旧版）；本轮接续：核验源码 → 取锁 → 全量重渲染 → 重导 .text.md → 全部机械门禁重跑。
- **修完 ≠ 定稿**：本轮只修 F1，不做校对；按 SOP §8，修后须另起一整轮全量校对。

## 1. F1 三处落地（源码 → 三产物五层）

源码改动（上一任 07:42 已改，本轮核验无缺失、未再改源码；`content*.py` 中 `6戦`/`6 matches` 残留 0）：

| 处 | 文件:行 | 改前 → 改后 |
|---|---|---|
| P6 定义框 | `content56.py:155` | 「シリーズポイント — 6戦の合計点」→「シリーズポイント — 2戦の合計点」 |
| P8 F 组选项 a | `content8.py:80` | 「6戦の合計点」→「2戦の合計点」 |
| P8 答案 143 注 | `content8.py:85` | 「the total points from 6 matches」→「the total points from 2 matches」 |

三产物实测（print PDF 文字层 `pdftotext` 换行展平后计数；`.text.md` 同法）：

| 产物 | `2戦の合計点` | `6戦の合計点` | `2 matches` | `6 matches` |
|---|---|---|---|---|
| print PDF | ×2 | 0 | ×1 | 0 |
| web PDF | ×2 | 0 | ×1 | 0 |
| `.text.md` | ×2 | 0 | ×1 | 0 |

（注：`.text.md` 原始行中 "6戦" 连续串为 0 可能是换行切分所致——此处计数以换行展平后为准，并以 print PDF 文字层实测复核一致。）

答案键不变：F 组仍为 c/b/a/d，Q143 键仍为 a；其余数字（图表 30/30/28/28/24、Q52–56、Q88–97、Q93）不受影响。

## 2. 渲染（锁协议）

- 锁：`hidden_files/w50/render.lock.d/owner.txt`，noclobber 原子建锁，唯一 token `ja-en-fix1-2026-12-02T10:02:32Z`；5 秒轮询等锁约 10.5 分钟（其间 de-nl-fix1、fr-de-sync-q117 依次持有并释放，均未干扰）；**取锁 2026-12-02T10:13:04Z**，内存可用 1203MB（≥500MB 门）；渲染毕验 owner 仍为己方 token 后释放，**释放 2026-12-02T10:14:37Z**。未 rmdir 共享锁目录，未动他人 owner.txt。
- 步骤（`scratch-ja-en-fix1/wait-and-render-fix1.sh`，日志 `render-fix1.log`，DRIVER-EXIT=0）：
  - `run.py` RC=0：TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字），零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE。
  - `render.py` RC=0：8 张 cards + print PDF 19,410,701 字节。
  - `webpdf.py` RC=0：web PDF 2,317,581 字节，50,073 text bytes。
  - `export-textmd-fanout.py en` RC=0：`.text.md` 52,341 字节、3990 行。
- 磁盘：渲染前 104G/150G；渲染后 105G/150G。TMPDIR 设在 workspace scratch（`scratch-ja-en-fix1/tmp`），未用 /tmp。

## 3. 三产物 SHA-256（fix1 后新版）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-JA-EN.pdf` | 19,410,701 | `5d37e41777d69e343eca530f14a0eed66430b3171e9a56e91e2f3b32c2a03fb9` |
| web PDF `Lucerna-VOL7-JA-EN-web.pdf` | 2,317,581（< 7 MB） | `b4cec728c299bf885195e4b2651713d7f2bd3678f5c4c88c75918d9ff8ecde5a` |
| `.text.md` `2026-w50-ja-en.text.md` | 52,341（3990 行） | `4d23a5b8c0553e1ab98144e9351401e4d81574446832caa86a9ee5fb54dd7c86` |

旧版（round1 核实）SHA 已作废：print `980b13e4…bbd270`、web `40383bc7…c80cf8c11`、text.md `cc21f41d…e2175a5`。

## 4. 机械门禁（全部重跑，全部通过；`run-gates-fix1.sh`，日志 `gates-fix1.log`，GATES-EXIT=0）

| 门 | 结果 |
|---|---|
| `ex_audit-fix1.py`（AST 注册表） | TOTAL 150；页 10/18/18/18/18/18/12/38；A2 48 / B1 75 / B2 27 |
| `freeze.py baseline` | **8/8 SVG 字节一致**；shipped SVG 运行前后未被改动 |
| `freeze.py diff`（定稿后核心 → 本版） | 新增 CJK **14 字**（U+3000 ×11、語 ×1、ま/す ×1，与 KIT §5 裁定一致）；新增 Latin **417**——与 KIT §3 的 417 逐字重合（round1 对定稿核心测得 418，差的 1 串正是 F1 碎片；现已消除） |
| `freeze.py diff`（定稿前核心快照 `svg-prefix-fix1` → 本版） | 新增 Latin **418**（与 round1 一致，作交叉对照） |
| `p8.py extract` | 标注集 **150/150** |
| `p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**，missing=[] extra_count=0，keydiff=[137, 138, 139, 140]（E 节翻译题英译键，预期） |
| `p8.py compare`（自比对） | **CLEAN**，keydiff=[] |
| `occlusion_audit.py`（阳性对照先过） | 自测 6/6 类触发，干净对照静默；全 8 页 **0 flags**；`--core` 比对：core 0 flags，NEW vs core 0 |
| `checks-fix1.py` | 8 金句 PHRASE 各 ×1、BARE 各 ×2；禁则行首命中 0；P6 图表矩形 30/30/28/28/24（宽 660/660/616/616/528） |
| `bandscan`（checks 内含顶条） | 顶条碰撞 ok/ok；图表标签墨水末端 < 条形起点 338 |
| `sweep-fix1.py` | **0 flags**（right>1890 或 y>2690） |
| `wrap-check-fix1.py` | 179 选项 + 48 配对右项，**0 失败**；28/28 权威列表整行 |
| `lines-fix1.py` | 1166 视觉行 → `ja-en-lines-fix1.txt` |
| `pdf-check-fix1.py` | 8 页；print/web 每页字符数一致 [2418, 2753, 2300, 2438, 2283, 2264, 3185, 9845]，总计 27,486；每页非空格字符多重集全等；**P8 最小字号 9.975 pt**（782 跨度，0 个低于 9.75 pt 下限）；页尺寸 1462.5×2025 pt |
| `boxtitle_check.py` | 44 个标题，520 行正文，**0 DEFECT，0 OBSERVE，0 临界** |
| `spill_sweep.py` | 36 个框，128 个候选，**0 SPILL**，128 OBSERVE（仅信息性；含已修复的宝くじ gloss 单行在位） |
| `verify_fanout_ja.py en` | **problems=0**（round1 为 problems=1，即 F1；现已清零）；无残留中文源串 |
| `pdftotext` 三模式 print vs web | 默认 50,073 B / `-layout` 100,532 B / `-raw` 49,103 B，三模式均逐字节一致（`cmp` RC=0）；web PDF 2,317,581 B < 7 MB |

## 5. 清理与未动项

- `freeze-out-fix1/`（34M，baseline 重建副本）已删——可由 `freeze.py baseline` 一键复现，8 个哈希已记入 `gates-fix1.log`。
- 未 commit、未 push、未跑 lint --write、未跑 insert.py、未发 Discord、未碰其他周、未动其他版。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-en-fix1/`——`render-fix1.log`、`gates-fix1.log`、`run-gates-fix1.sh`、`wait-and-render-fix1.sh`、`ex-audit-fix1.json/.txt`、`freeze-diff-fix1.json`、`freeze-diff-fix1-prefix.json`、`p8-extract-fix1.json`、`p8-compare-fix1.json`、`p8-compare-self-fix1.json`、`occlusion-fix1.json`、`occlusion-fix1-core.json`、`ja-en-lines-fix1.txt`、`ja-en-text-fix1.txt`、`print-fix1-*.txt` / `web-fix1-*.txt`（三模式 + 核查用）、`boxtitle-fix1/`、`spill-fix1/` 及各门脚本。
- WEEKLY-KIT.md §3 已同步更新为 fix1 后 SHA 与门禁数；§5 增补本 fix1 记录。
