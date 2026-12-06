# FIX1-LOG — W50 es-ja：修同步前既有 boxtitle 溢出 D1、D2（2026-12-05）

- **任务**：修 proofread-round2.md（同步后重校）D1、D2——均为同步前既有、round3
  原始记录逐值相同（D1 +12.4px、D2 +8.7px），目检确认真实可见溢出。同步本身干净，
  只修这两处；其余内容、22 处 TO-FILL 一字不动。
- **执行**：es-ja fix1 agent，2026-12-05 15:45–15:50 UTC。
- **结论**：两处溢出清零（`boxtitle_check.py` rc=0：0 DEFECT、0 OBSERVE、0 marginal），
  其余门禁全绿，P5/P7 裁图目视确认溢出消失、无新溢出/重叠。**定稿与否由另派的
  round3 独立校对裁决，本轮不自评定稿。**
- **本版此前无 FIX*-LOG.md**：FIX1 为 es-ja 首份 fix 日志（KIT §10 提到的 es-pt
  FIX2-LOG、es-nl FIX1-LOG 是别版的日志，非本版）。

## 1. 修法（只改 2 行源码，其余不动）

| 缺陷 | 位置 | 改动 | 文件 |
|---|---|---|---|
| D1 | P5「TIKTOK EN CIFRAS」框末条日语注末行 `日）` 出框 +12.4px | `「GTA 6 Car Wash」の最初のテンプレートは11月14日` → `「GTA 6 Car Wash」の初テンプレートは11月14日`（`最初の`→`初`，省 2 全角字，约 42px；义不变：第一个模板是 11 月 14 日） | `content56.py:28` |
| D2 | P7「ERRORES TÍPICOS」标题末字 `い` 出框 +8.7px | `ERRORES TÍPICOS　よくある間違い` → `ERRORES TÍPICOS　よくある誤り`（`間違い`→`誤り`，省 1 全角字，约 23px；义不变：常见错误。采用 round2 报告建议的首选修法） | `content7.py:85` |

- 源码核查：D1/D2 旧串在 `content*.py` 中 0 残留，新串各 1 处；其余同步旧串
  7 处仍 0 命中、新串 6 处仍各 1 处；Q41 注、N1 gloss、`jugando` 0 命中均未动。
- 事实未动：两处只缩短日语讲解层，不改西班牙语正文、不改日期/事实（11 月 14 日、
  「初テンプレート」所指与改前同一条）。

## 2. 渲染（合规锁）

- 锁：两处均轮询（`tools/render.lock.d` 与 `hidden_files/w50/render.lock.d`），
  按 sync-B 协议取其一（任一锁即独占）。取锁时 tools 锁空闲、hidden 锁由
  `ko-sync-b-ko-nl-20261205T1542Z-pid-85144` 持有；15:45:38Z 取 tools 锁，
  token `es-ja-fix1-87976-20261205T154538Z`，等锁 1 轮（5 秒），未删任何他人锁。
  取锁后内存可用 1027MB（≥500MB 门），直接渲染。
- `run.py`（锁内重跑）：rc=0，TOTAL 150（A2 47 / B1 75 / B2 28；按页
  10/18/18/18/18/18/12/38；范文 99 词），0 FLOW OVERFLOW / 0 HEAD TOO WIDE；
  锁内 SVG 哈希与锁外重生成逐字节一致。
- SVG 变化仅 P5、P7（预期）：P5 `34b46b7d73c3da21` → `cd4bffa6e1ec3925`、
  P7 `0cfb2e2b2193dbb0` → `a247199571cb0e38`；其余 6 页逐字节未变。
- `render.py`：15:46:46Z 起，rc=0；8 张 cards + print PDF + web PDF 全出。
- `.text.md` 重导（`scratch-es-fanout-B/extract_text2_fanout.py`，与 sync-B 同一脚本
  同一调用）：diff vs 改前仅 2 行（905 行 D1、1322 行 D2），无重绕、无增删。
- 锁于 15:50:09Z 释放，释放前验 owner token 仍为本人 token。
- 日志：`hidden_files/w50/scratch-es-ja-fix1/render-fix1.log`（锁/内存/渲染全程）、
  `run-fix1-under-lock.log`、`render-fix1-render.log`、`export-fix1.log`。

## 3. 三产物（实测值，KIT §9 已同步更新）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-es-ja.pdf` | 7,267,446 | `12f39326b52373bafd90f9645761f1441c63d2028527cdf4b52f6d196363e0a1` |
| web PDF `La-Lucerna-VOL7-es-ja-web.pdf` | 865,224 | `3e49fd25b72f9beb9773ff042ab3961ea4d16fff95da422467ba7d3d40a14aa6` |
| `.text.md`（1,930 行） | 49,343 | `5789f56b7ed313af8b9ef3758cd96dca48d0d9d1ac778ea144daae3e89d28531` |

- 改前（KIT §9 旧值，见 `scratch-es-ja-fix1/pre-fix-sha.txt`）：print 7,268,057
  字节 `292dff02…`、web 866,225 字节 `15cd6cd6…`、text.md 49,352 字节 `b3e1c964…`。
- 字节差分与修法逐字节吻合：web 文字层 50,589 → 50,580（−9 字节 = D1 省 2 字
  6 字节 + D2 省 1 字 3 字节）；text.md 49,352 → 49,343（同 −9 字节）。

## 4. 门禁（独立重跑，非轻信渲染日志）

脚本 `hidden_files/w50/scratch-es-ja-fix1/run_gates_fix1.py`，日志
`gates-fix1-phase1.log` / `gates-fix1-phase2.log`，JSON
`gates-fix1-phase1.json` / `gates-fix1-phase2.json`。

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（对照 fix4 核心 SVG） | rc=0；新增 CJK 3,238 字符（round2 为 3,241，−3 = D1 省 2 字 + D2 省 1 字，吻合）；新增 Latin 字符串 90（与 round2 相同） |
| `p8.py extract` | 150/150 |
| `p8.py compare`（对照 fix4 核心 P8） | **CLEAN**，missing=[]、extra=[]、keydiff=[137, 138]（翻译题，预期） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | **rc=0；32 titles、375 body lines、0 DEFECT、0 OBSERVE、0 marginal**（D1 +12.4px → 0、D2 +8.7px → 0，无新项） |
| `spill_sweep.py` | rc=0；**0 SPILL**、104 OBSERVE（与 round2 同数，均为工具已知邻框候选噪音） |
| 栏头出框扫查（`sweep_text_overflow`，right>1890 或 y>2690） | **0 flags** |
| print/web 文字层逐页比对 | 逐页相同（8/8 页）；`pdftotext` 均为 50,580 字节、`cmp` 相等 |
| P8 答案区最小字号 | 10.125pt（keys 区与整页最小同值，≥ SOP §1.1 下限 9.75pt） |
| TO-FILL | SVG=22、`.text.md`=22、print 文字层=22、web 文字层=22（预期 22 处） |
| 四层核查（SVG / .text.md / print / web） | 同步 7 旧串 0 命中、6 新串各 1 处；Q41 印 `41. B`、注 1 处；N1 gloss 1 处；Q75 印 `75. jugar`、`jugando` 0 命中；D1/D2 旧串 0 命中、新串在位（见 §5 注） |
| P3 图注 / BREVES 几何 | 图注首行右缘 1346.4pt（≤ 栏右缘 1396.5pt）；LA RAE 行下缘 1708.9pt（＜ 框底 1717.5pt） |

## 5. 目视确认（新 cards 裁图）

- P5 裁图 `scratch-es-ja-fix1/qc/ja-p5-d1-crop-fix1.png`（x 480–1500、y 300–780）：
  末行 `Wash」の初テンプレートは11月14日）` 末字 `）` 明确收进米色框内，框右缘留白清晰。
- P7 裁图 `scratch-es-ja-fix1/qc/ja-p7-d2-crop-fix1.png`（x 810–1950、y 400–620）：
  标题 `ERRORES TÍPICOS　よくある誤り` 末字 `り` 明确收进米色框内，框右缘留白清晰。
- P5/P7 整版卡面目检：除两处修法外其余内容未变，无新溢出/重叠（TIKTOK 框其余三条、
  ERRORES 框四组正误句、LA PALABRA 框、读者来信、金句区均完整）。

## 6. 注记（供 round3 校对参考，非缺陷）

- **D2 新串在 phase2 四层计数中显示 0 的原因（ checker 人工产物，非缺失）**：
  `run_gates_fix1.py` phase2 用字面串 `ERRORES TÍPICOS　よくある誤り`（含全角空格
  U+3000）去数经空白归一化（`" ".join(s.split())`，Python 视 U+3000 为空白）的层文本，
  故字面计数为 0。直接核实：print 文字层第 1851 行 `ERRORES TÍPICOS よくある誤り`；
  `.text.md` 第 1322 行含全角空格原串；SVG 含 `よくある誤り`。D2 新串四层均在位。
  同理 D1 新串 SVG 计数为 0：SVG 按换行把注文拆成多个 `<text>` run，全串在 SVG 源码中
  不连续（Q41 注 SVG 计数为 0 亦同因，round2 已有此模式）；`.text.md`/print/web 各 1 处。
- **registry.json 未动**：仍为同步前旧版（Q41 键 C + 旧注），见 round2 §八 O1；
  不在 KIT §9 清单内、不随版入仓、不影响读者面产物，本轮未动（重生成属禁跑操作）。
- **P8-keys flow 末行**：`run.py` 日志 `flow[P8-keys] ended col 3/3 y=2564 (bottom 2560)`，
  与改前一致，P8 SVG 逐字节未变，无 FLOW OVERFLOW 报告。
- **未做**：未跑 insert.py、未跑 `lint --write`、未 commit、未 push、未发 Discord；
  未动核心与其他版；未碰推循环/stash。

## 7. 遗留问题

- 无。两处缺陷已修清，门禁全绿。定稿裁决待 round3 独立校对（另派）。
- 填数轮 22 处 TO-FILL 仍待填，填数后按 SOP §8 须再做完整一轮全量校对（与本轮无关）。
