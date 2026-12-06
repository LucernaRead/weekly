# FIX1-LOG — 2026-w50-nl-fr（P8 第 139 条法语简析拼写修复）

**校对依据**：`proofread-round1.md`（2026-12-02，结论未定稿，仅 1 个问题）。
**修复日期**：2026-12-05（UTC）。**本轮不进入 round 2 全量校对**（重校是下一波的活）。
**未动**：未 commit、未 push、未跑 `lint --write`、未碰推循环 / stash / reset / abort。

## 1. 问题

P8 答案 key 第 139 条法语简析拼写错误：`Fais attention à la place de ceremonie`
（`ceremonie` 缺重音，荷兰语拼写误入法语讲解句）。应为 `cérémonie`。

## 2. 改动（仅一处）

- 源码 `content8.py:73`：`Fais attention à la place de ceremonie` →
  `Fais attention à la place de cérémonie`。
- 其余内容一字未动。核实：`place de ceremonie`（错误串）在源码 / SVG / print /
  web / `.text.md` 五层均为 0 命中；`place de cérémonie`（修正串）在五层各 1 处。
- 注意：裸串 `ceremonie`（无重音）在树内仍有 4 处，全部是正确的荷兰语正文，
  不得“清零”：P3 正文 2 处（content34.py）、Q30 题干 1 处、Q139 荷兰语答案
  `De ceremonie van Gouda bij Kaarslicht is voor de Waag.` 1 处。

## 3. 重渲染（串行渲染锁）

- 源码改动 + SVG 重生成 + 门禁初跑由上一任 fix1（2026-12-05 01:29–01:56Z）完成，
  其等锁脚本 90 分钟未取到锁即被收回，print/web PDF 仍为 12-01 旧件（含错）。
  本任接续：源码与 SVG 已含修正，**未再改源码**，只做渲染 + 导出复核 + 门禁复跑。
- 本任等锁：`claim_and_render_fix1b.sh`（5 秒紧轮询，90 分钟上限；noclobber 原子
  取锁、验 token 释放；stale 规则：锁龄 >30 分钟且无渲染进程才可清他人锁——未触发）。
  第一任后台脚本 13:21:35Z 起跑，约 5 分钟后被运行时 SIGTERM 收回（未取到锁、
  未删他人锁）；改用 setsid 脱离重起，13:31:41Z 取到锁（前一持锁者
  ja-fanout-b-2257），内存可用 1,863 MB（≥500 MB 门），13:32:40Z 完成释放。
- `render.py` rc=0（8 卡 + print PDF）；`webpdf.py` rc=0（文字层 48,925 字节）。
- `.text.md` 重导出（`export50.py fr`）：与上一任导出逐字节相同
  （SHA `bef43738…`，50,558 字节，150 题覆盖），未变。

## 4. 五层核实（`cérémonie` / `place de ceremonie`）

| 层 | `place de cérémonie` | `place de ceremonie` | 备注 |
|---|---|---|---|
| 源码 `content8.py:73` | 1 | 0 | 改动处 |
| SVG `svg/p8-toets.svg` | 1 | 0 | 分两 `<text>` 节点：`Fais ` + `attention à la place de cérémonie` |
| print PDF `De-Lucerna-VOL7-nl-fr.pdf` | 1（文字层第 2530 行） | 0 | 新件，见 §5 |
| web PDF `De-Lucerna-VOL7-nl-fr-web.pdf` | 1 | 0 | 新件，见 §5 |
| `.text.md` 第 442 行 | 1 | 0 | 第 139 条答案行 |

## 5. 最终产物（2026-12-05 13:32 UTC 渲染）

- print PDF `De-Lucerna-VOL7-nl-fr.pdf`：11,378,672 字节（旧件 +2），8 页，
  1462.5×2025 pt，SHA-256
  `284eea7049035164df537e3019012345b999d1cd2e958e3e7397c5f6b388f151`
- web PDF `De-Lucerna-VOL7-nl-fr-web.pdf`：1,630,996 字节（旧件 +6，< 7 MB），8 页，
  SHA-256 `0d96da9f8e1fd317edaf251bf0df49c407cb14346f0bafb4a0696d2a64274ced`
- `.text.md` `2026-w50-nl-fr.text.md`：50,558 字节（旧件 +2），SHA-256
  `bef43738ec5030954ca6ffde7954e7dbc00aa79f05ba61040e513cb0d2bfcabb`
- print/web 文字层：各 48,925 字节（旧 48,923，+2），逐字节一致，SHA-256
  `e8f7e9a1b9c3be24fb1c5ea0a47ae4d49ff26a8b4fc68516c16b75a08a4d8fd7`
- SVG：仅 p8 变化（`p8-toets.svg` SHA `5a1aa581403e5632281d9bafe85c34fd9d924c40152e67a93daa673a5a6a2ee1`，
  旧 `9f6932c9…`）；其余 7 张 SVG 哈希与 KIT §9 所列一致。
- cards：仅 p8 变化（`p8-toets.png` 1,210,473 字节，旧 1,210,420）；其余 7 张
  字节数与 KIT §9 所列一致。
- P8 答案最小字号（PyMuPDF 实测新 print PDF）：395 spans，最小 10.125 pt、
  中位 10.350 pt，0 spans < 9.75 pt；与 round1 同值，符合 SOP §1.1 下限。

## 6. 门禁复跑（终版产物，日志见 `hidden_files/w50/scratch-nl-fr-fix1/`）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（`freeze-baseline-fix1b.log`） | **8/8 OK**，shipped SVG 逐字节复现；p8 哈希 `5a1aa581…` |
| `freeze.py diff`（`freeze-diff-fix1b.log`） | rc=0；新增 CJK 16 个，全为 U+3000；新增拉丁串 469 条（法语讲解层） |
| `p8.py compare --total 150`（`p8-compare-fix1b.log`） | **CLEAN**：core 150 / edition 150，missing=[]、extra_count=0；keydiff=[45, 137, 138] |
| `occlusion_audit.py`（`occlusion-fix1b.log`） | 自检 OK，**0 flags** |
| `boxtitle_check.py`（`boxtitle-fix1b.log`） | 19 titles、258 body lines、**0 DEFECT**、0 OBSERVE |
| `spill_sweep.py`（`spill-fix1b.log`） | 27 boxes、51 candidates、**0 SPILL**、51 OBSERVE |
| print/web 文字层一致性 | 48,925 字节，逐字节一致（见 §5） |

## 7. 观察（未改，留给协调员 / round 2）

- **keydiff 新增 45**：round1 时 keydiff=[137, 138]，本轮为 [45, 137, 138]。
  核心 `core-nl` 在 round1 之后改过 Q45 答案键：核心现印 `45. 6 — …`，本版印
  `45. 5 — L'écart entre la 26e et la 21e place est de 5 places`（round1 已验算
  26−21=5）。属核心层变动、本版未同步，compare 仍为 CLEAN（keydiff 仅作提示），
  本 fix 按任务只改 139 条一处，未动 Q45。是否跟进核心改动，由协调员定。
- **freeze-diff 拉丁串 445 → 469**：与上条同因（核心在 round1 后变动），非本 fix
  引入；CJK 口径不变（+16，全 U+3000）。
- **KIT §7/§9 已更新**：产物 SHA、文字层字节/SHA、p8 SVG 哈希、p8 卡字节数、
  keydiff 现值；§1 输出字节数同步更新。`build-fr-fix1.log` 等旧名日志仍指
  12-01 的 P1 修复轮，本轮日志为 `*-fix1b.log`。

## 8. 遗留

- 本版仍未定稿：须 round 2 全量校对零问题（SOP §8 循环规则）方可定稿入仓。
- 未做：未跑 `insert.py`、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动。
