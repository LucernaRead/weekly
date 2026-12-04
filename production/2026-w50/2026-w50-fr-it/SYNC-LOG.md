# SYNC-LOG — 2026-w50-fr-it（法语周报 VOL.7 · 意大利语讲解版）fix4 同步（F7/F8；Q117 复核）

- 日期：2026-12-02（UTC）；执行：fr-sync-C 接续员。上一任 fr-sync-C 员 18:50 同步源码、19:16–19:17 全量重渲染 + 全部门禁（`sync-fr-it.log`、`build-fr-it.log`、`gates-fr-it.json`，rc=0），19:26 被取消于改动区目检收尾。本日志为接续收尾：**未重渲染**（源码最后改动 18:50，早于构建 19:16–19:17；构建后源码未动，见 mtime 核对）、**未改核心、未 commit/push、未跑 `lint --write` / `insert.py`、未发 Discord、未直接 import 任何 `content*.py`**。接续员独立复核：源码五层核验（复用上一任 19:24–19:25 `verify-norm-fr-it.json`，并以 `pdftotext` 直验 + 改动区全分辨率裁图 + 8 页整页卡目检独立确认）、门禁 JSON 复读、KIT/SYNC-LOG 更新。工作目录 `hidden_files/w50/scratch-fr-sync-C/`（复用上一任目录）。
- 同步依据：核心版 `core-fr` fix4 定稿（round5 零问题）：F7 P6 养老金暂停句主语写反、F8 P2 礼物均价错、Q117 P4 赛果表星期错。Q117 已于 07:56–10:40 同步在位（见下方 Q117 记录），本次 fix4 未动 `content8.py`，仅复核。

## 一、同步前后 SHA

| 产物 | 同步前（Q117 同步态） | 同步后（fix4，19:16–19:17） |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-it.pdf`（8 页） | 11026424 字节，`ee6bfc9013e12abe5db098805e98bb370fd1d57734b0b2f822c0fff13a74f89b` | **11026490 字节，`ca64890e2ddb9dca5841564ca9e7479eed05b462996e83c45eb4f7e4f0c2134a`** |
| 网页版 `La-Lucerna-VOL7-fr-it-web.pdf`（8 页） | 1127715 字节，`237d26b64a7de02a349bee10df0bcce805ba529d12d01d1219ff11f7a5410ad6` | **1127783 字节，`152e6a9e4d3940d1f81ae4bbf50975a10e625deb6b45d2d765991dbfd9c48d26`** |
| `.text.md` `2026-w50-fr-it.text.md` | 50126 字节，`09856c402a4af1830c673f20980fa13a22bd3ff601a2a7c09445d3761cb2c52a` | **50167 字节，`a1a2ce20e6122c2918ab6eb3fa1aa8e1eaa2a41bbeff81c1fe11e88c19d274c5`** |
| SVG `p2-vie.svg` | `f5ba0cd24ba9020a40216a5717e955a69d4518eba7774236800a44de204970da` | **`e51281211ab95b1927ffd67e73298a1a7e9c3a2238c18adf52005ce81baa1ed3`** |
| SVG `p6-politique.svg` | `11a19dc2aa50894aa0632abdb286cd5d737f5662d74b88b5dc1305a1dbf6f5f1` | **`74d1c63661ff064763231d41f19180f421e3c66be001ee8f3e98fcf3014d8d63`** |
| SVG 其余 6 页 | p1/p3/p4/p5/p7/p8 与同步前逐字节相同（`svg-before-fr-it.txt` vs `svg-after-fr-it.txt` 逐项比对，仅 P2/P6 变） | — |

- 渲染前可用内存 1024MB（> 500MB 门槛，无需等待）；渲染锁 token `fr-sync-C-fr-it`（`take-lock.sh` noclobber 原子取锁，`release-lock.sh` 校验 owner 后释放；锁已释放，`render.lock.d/` 为空）。

## 二、改动清单（仅 F7/F8 两处；Q117 未动）

| # | 位置 | 改前 | 改后 |
|---|---|---|---|
| F7 | P6 `content56.py:103` | `…la suspension de la réforme des retraites de 2023, rétablie par le Sénat, refusée par les députés.` | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` |
| F8 | P2 `content12.py:171` | `…Et le budget moyen des cadeaux, c'est environ 471,60 euros.` | `…Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` |
| Q117 | P8 `content8.py:101`（本次未动） | `C. mercredi 26` → `C. jeudi 26`（07:56 已同步） | 答案键仍为 B；Q119（`C. jeudi 26`）本就正确，未动 |

- `content56.py` / `content12.py` 改后与核心版 `core-fr` 对应行逐字相同（`grep` 核对：`content56.py:103`、`content12.py:171` 全文一致）。`expl.py` 未动：讲解层无任何注记引用旧句（`mercredi 26` / `rétablie par le Sénat` / `refusée par les députés` / `471,60` 在全部 `*.py` 中 0 命中）。

## 三、核验结果（五层：源码 + SVG + print/web PDF 文字层 + `.text.md`）

核验脚本：`hidden_files/w50/scratch-fr-sync-C/verify_norm.py`（空白归一化计数 + 修正版出框扫查），输出 `verify-norm-fr-it.json`（19:25）；接续员另以 `pdftotext` 直验 P2/P6 词句在位。

| 串 | 源码 | SVG | print 文字层 | web 文字层 | .text.md |
|---|---|---|---|---|---|
| `mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `rétablie par le Sénat`（旧） | 0 | 0 | 0 | 0 | 0 |
| `refusée par les députés`（旧） | 0 | 0 | 0 | 0 | 0 |
| `471,60`（旧） | 0 | 0 | 0 | 0 | 0 |
| `annulée par le Sénat, défendue par les députés`（F7 新） | 1 | 1 | 0* | 0* | 1 |
| `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`（F8 新） | 1 | 1 | 0* | 0* | 1 |
| `jeudi 26` | 4 | 4 | 4 | 4 | 4 |
| `58. Le Mans`（Q58 已裁定，正确） | 0† | 1 | 1 | 1 | 1 |
| `117. B (Finale domenica 29)`（Q117 答案） | 0† | 0* | 0* | 0* | 1 |
| `119. C (La CMP fallisce giovedì 26)`（Q119 答案） | 0† | 0* | 0* | 0* | 1 |

- \* print/web 文字层精确整句计数为 0 是**多栏排版提取断行**所致，非缺失：`pdftotext` 直验 P6 印有「`suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.`」（栏间另一栏文字插在句中两行之间）、P2 印有「`cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」（同理被 `LA SEMAINE EN CHIFFRES` 栏隔断）；词句逐词均在两版文字层内。与 Q117 收尾记录的同一现象一致（题干首与选项分属不同提取行）。
- † `58. Le Mans` 与 Q117/Q119 答案串的源码层为 0，是因为答案注记只以读者语译文登记在 `expl.py`（P8 印面为法语题干 + 读者语答案简析），与 Q117 收尾记录一致，非缺失；SVG/print/web 的 `58. Le Mans` 各 1 处在位。
- D1/D2/L1 三处注记仍在位（未随 fix4 改动）：D1 `Il testo va alla commissione mista.`、D2 `Andare al Futuroscope`、L1 `quattro infiniti: choisir`——源码各 1 处（L1 全串只在源码登记表，P8 印裸键，见 Q117 记录）；Q58 注记与赛果表未动（Q58 正确：J11 2026-11-22 马赛 2–3 勒芒，已裁定）。
- `.text.md` 与 Q117 同步版 diff 恰为 F7/F8 两行（`build-fr-it.log` diff 段），无其他差异；print 文字层 `-layout` 各 104216 → 106132 字节；默认提取各 50410 → 50454 字节逐字节一致。

## 四、门禁结果（上一任 19:13–19:19 全量重跑，接续员复读 `gates-fr-it.json`，全绿）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；`run.py` / `render.py` / `webpdf.py` 均 rc=0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` 警告。

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline --build` 本版目录 | **8/8** SVG 字节一致（重建写进 scratch 副本，shipped SVG 经 guard 复核 8/8 未动） |
| `tools/freeze.py diff`（core-fr vs 本版） | rc=0；新增 CJK 28 个，全为 U+3000 分隔符（讲解层分隔） |
| `tools/p8.py extract --total 150` | 印出注记集 **121/150**（parse: joined） |
| `tools/p8.py compare`（对核心版 P8） | **CLEAN**，missing=[] extra_count=0 keydiff=[150] |
| `tools/occlusion_audit.py` svg/ | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默） |
| `tools/boxtitle_check.py` 本版目录 | 37 titles, 282 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `tools/spill_sweep.py` 本版目录 | 33 boxes, 112 candidates, **0 SPILL**, 112 OBSERVE |
| 栏头出框扫查（修正版 sweep，含 text-anchor middle/end） | **0 flags**（right>1890 或 y>2690） |
| print/web 文字层一致 | 逐字节一致（`-layout` 各 104216 → 106132 字节；默认提取各 50454 字节） |
| P8 最小字号（PyMuPDF 实测） | print/web 均为 **min 11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标） |

## 五、8 版卡面目视（接续员独立重看，零问题）

- 印刷版 PDF 渲染 8 张整页卡（`hidden_files/w50/scratch-fr-sync-C/qc-pages/fr-it-*.png`，72dpi；2×2 拼板 `sheet-fr-it-AB.png` / `sheet-fr-it-CD.png`）：8/8 齐全，刊头/图片/答案区在位，无溢出、无空白页、无压页脚。
- 改动区全分辨率裁图：P6 F7 四版同图（SHA `0c332c2f9a70d248557c4af5a7b167bd0f9eca44dedfc08a9abfc4a8ae84274b`，`fr-fr-it-p6-f7.png`）——「`annulée par le Sénat, défendue par les députés.`」完整印出，无截断；P2 F8（`fr-en-p2-f8.png`，与本版同句同渲染）——「`340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」完整印出。
- P8 答案区：Q117 `C. jeudi 26`、Q119、答案 `117. B (Finale domenica 29)` / `119. C (La CMP fallisce giovedì 26)` 在位（拼板目视 + `.text.md` 核对）。

## 六、文件与未做事项

- 本日志：`production/2026-w50/2026-w50-fr-it/SYNC-LOG.md`（本节为 fix4 新增；下方 Q117 收尾记录原文保留）。
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P2/P6 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小）与 §五（fix4 同步记录）。
- 门禁与核验日志：`hidden_files/w50/scratch-fr-sync-C/`（`sync-fr-it.log`、`build-fr-it.log`、`run_gates_sync_C.py`、`gates-fr-it.json`、`freeze-baseline-fr-it.json`、`freeze-diff-fr-it.json`、`occlusion-fr-it.json`、`p8-compare-fr-it.json`、`p8-extract-fr-it.json`、`verify_norm.py`、`verify-norm-fr-it.json`、`sha-before-fr-it.txt`、`sha-after-fr-it.txt`、`svg-before-fr-it.txt`、`svg-after-fr-it.txt`、`qc-pages/`、`fr-fr-it-p6-f7.png`、`fr-en-p2-f8.png`、`chain.log`）。
- 未动：核心版 `core-fr`（只读核对）、fr-pt / fr-ru（已同步定稿，不碰）、fr-zh-tw（另一员收尾）、`proofread-round*.md`（历史记录）、其他周。
- 未做：`lint --write`、git add/commit/push、Discord 投递、定稿裁定——定稿由另派的各版 round2/round3 校对员裁定。

---
（以下为 Q117 同步收尾记录原文，保留不动。）

# SYNC-LOG — 2026-w50-fr-it（按核心版 fix3 同步 Q117 干扰项 C 星期修正）

- 日期：2026-12-02 10:22–10:40 UTC（取锁 10:22:55–10:31:43，渲染 10:33–10:35，门禁 10:36–10:37）。
- 依据：父线同步任务；核心 core-fr fix3（2026-12-02 07:51 落袋，见 `production/2026-w50/core-fr/FIX3-LOG.md`）；SOP 本地版 commit 1462daca，§8 校对闭环为准。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-it-sync-q117/`。
- 版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-fr-it/`。

## 0. 事实核验

- `TZ='Europe/Paris' date -d 2026-11-26` → 星期四（Thursday）；2026-11-18 → 星期三；2026-11-29 → 星期日。
- Q117 题面「La finale du rugby, c'était...」，答案键 **B（dimanche 29）正确**，决赛确为 29 日。干扰项 C 原写作「mercredi 26」——26 日实为星期四，星期错配。
- 同步前本版与核心版 diff：除讲解层 `expl.py`、标题字号补丁 5 处（`content12.py:94` sommaire_title 24→23pt、`:126` head_budget3 23→21pt；`content34.py:75` head_mots_fetes 23→21pt、`:170` head_chiffres 23→20pt、`:175` head_mots_tennis 23→22pt）、`svglib.py` `_D5_READER = "latin"`、`render.py` 路径外，`content*.py` 仅 `content8.py:101` 一行不同——即 Q117 C 一处，别无漂移。
- 同步前三产物（已记录 `sha-before.txt`，与 KIT §四一致）：
  - 印刷 PDF `La-Lucerna-VOL7-fr-it.pdf` 11,026,424 字节，SHA-256 `385a4edd965f623ac517cf664f1ab315ca5efadf75f635fb049132a52a2fb455`。
  - 网页 PDF `La-Lucerna-VOL7-fr-it-web.pdf` 1,127,718 字节，SHA-256 `15a95843e809b3a363147c382bf7582aefad09737639f13a05ea520405e818e4`。
  - `.text.md` 50,129 字节，SHA-256 `6e1a284d5d1760b8dd672c6aab1ac8e0999e57b7a1925ee4a23c387ac1bf3fde`。

## 1. 改动清单（源码仅 1 行，别无他改）

| # | 文件 | 改前 | 改后 |
|---|---|---|---|
| 1 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. mercredi 26` | `... C. jeudi 26` |

- 全文：`La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26`。
- 答案键不动（仍为 B）；题面、A/B 选项、其他任何题目均不动。C 改后仍为错误答案（决赛是 29 日），仅星期正确。
- 未误改项：Q119（`n_mcq_b3`）A「mercredi 18」保留（11 月 18 日确为星期三）；Q119 C「jeudi 26」本已正确，未动。
- 改后 `content8.py` 与核心版逐字节相同；源码 `content*.py` / `expl.py` 中 "mercredi 26" 残留 0 处；全版目录内 "mercredi 26" 命中 0 处（历史校对记录中亦无引述——本版 round2 记录第 71 行所列「C（jeudi 26）」为 Q119 答案键，非 Q117）。
- 保留项：标题字号补丁 5 处、`_D5_READER = "latin"`、render.py BASE/文件名、D1/D2/L1（`expl.py` box_senat、n_fill5f、n_gp3）。

## 2. 渲染（锁 `render.lock.d/owner.txt`，第 106 次尝试取到，5 秒轮询约 8.8 分钟；到场时锁先后为 it-pt-fix1、core-ko-fix4、fr-nl-sync-q117、de-pt-fix1 的活锁，未动他人锁；渲染前可用内存 936MB，磁盘 45G 可用）

- 锁 token（实测值，见下注）：`fr-it-sync-2026-12-02T10:22:55Z`，取锁 10:22:55–10:31:43 UTC，释放 10:40 UTC（验 owner.txt 仍为己方 token 后删 owner.txt，未动共享锁目录）。
- 注：`take-lock.sh` 的 `TOKEN=` 行为动态赋值 `fr-it-sync-$(date …)`（Q58 同步脚本原样），本轮计划的 `fr-it-sync-q117-…` token（`token-planned.txt`）因 sed 模式未命中动态赋值行而未实际应用；锁文件实测 token 为脚本启动时刻戳 `fr-it-sync-2026-12-02T10:22:55Z`（od 原字节核实，owner.txt 首行/末行、`lock-token.txt`、take-lock.log 三处一致）。锁本身有效：owner.txt PID 与 take-lock 进程一致，取锁/释放均按协议。
- `run.py` RC=0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。唯一警告 `!! P7 LITTRE NOSPACE: y0= 1016` 为旧有警告（Q58 同步 build-sync.log 中同一行在位），非本次回归。
- `render.py` RC=0，8 张 cards + 印刷 PDF。
- `tools/webpdf.py` RC=0，8 页。
- `.text.md` 重导（`export_fr_w50.py`，W50_BUILD_DIR=本版目录，header 与现文件一致）：547 条目、150 题；与同步前 diff 恰为 1 行（L989 Q117）。

## 3. 同步后产物（以本节为准）

- 印刷 PDF `La-Lucerna-VOL7-fr-it.pdf` **11,026,424 字节，8 页**（与同步前同字节数：`mercredi` → `jeudi` 少 2 字符，PDF 内部偏移/压缩后总长未变；SHA 已变，内容确已变），SHA-256 `ee6bfc9013e12abe5db098805e98bb370fd1d57734b0b2f822c0fff13a74f89b`。
- 网页 PDF `La-Lucerna-VOL7-fr-it-web.pdf` **1,127,715 字节，8 页**（< 7 MB），SHA-256 `237d26b64a7de02a349bee10df0bcce805ba529d12d01d1219ff11f7a5410ad6`。
- `.text.md` **50,126 字节**（相对同步前 −3 字节，恰为 `mercredi` → `jeudi` 一处），SHA-256 `09856c402a4af1830c673f20980fa13a22bd3ff601a2a7c09445d3761cb2c52a`。
- SVG 变化（相对同步前）：仅 p8 `2b8b5eba52acc20d410ec1d3229c6dd2e1684f5eaa42bc106030ee8d390d83e` → `fc581f5d8c19de3986cb8b9ffef37234f9f0b3e4afae6a5a3b96ac48a6122bb1`；p1/p2/p3/p4/p5/p6/p7 逐字节未变。

## 4. Q117 五层核验（新措辞在位、旧措辞 0 残留；脚本 `verify_q117.py`，RC=0，ALL PASS，日志 `verify-q117.log`）

| 串 | 源码 | SVG | print 文字层 | web 文字层 | .text.md |
|---|---|---|---|---|---|
| `jeudi 26` | 4（Q117 C + Q119 C + P1 `jeudi 26 novembre` ×2） | 4 | 4 | 4 | 4（Q117 + Q119 + P1 L41 + P6 L105） |
| `mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| `mercredi 18`（Q119 A，未动） | 1 | 1 | 1 | 1 | 1 |
| `dimanche 29`（Q117 B） | 1 | 1 | 1 | 1 | 1 |
| `C. jeudi 26` | 2（Q117 C + Q119 C） | 2 | 2 | 2 | 2 |
| `C. mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| `La finale du rugby` | 2 | 2 | 2 | 2 | 2 |
| 答案 `117. B` + 注记 `Finale domenica 29` | 注记源码 2 处（`n_micro4a` + `n_mcq_b1`；`117. B` 前缀为渲染器生成） | 各 1 | 各 1 | 各 1 | `117. B (Finale domenica 29)` 1 处 |
| 答案 `119. C` + 注记 `La CMP fallisce giovedì 26` | 注记 1 处（`n_mcq_b3`） | 各 1 | 各 1 | 各 1 | `119. C (La CMP fallisce giovedì 26)` 1 处 |
| 题干前半 `La finale du rugby, c'était... A. dimanche 22` | 1 | 1 | 1 | 1 | 1 |

- 注：Q117 题干整串在 SVG/print/web 文字层中因折行分为两行（`... A. dimanche 22` / `B. dimanche 29　C. jeudi 26`），故整串计数为 0；各片段均在位，`jeudi 26` 计数如上。P8 卡面目检已见整题完整（见 §5）。
- print/web 文字层：`pdftotext -layout` 各 **104,216 字节，逐字节一致**；默认提取各 50,410 字节亦一致。
- D1/D2/L1 在位（未随同步改动）：`Il testo va alla commissione mista.`、`Andare al Futuroscope`、`quattro infiniti: choisir` 各层在位（`expl.py` 登记表；`#99` 不在 PRINT_NOTES 内，P8 只印 `99. choisir`，与 fix1 记录一致）。

## 5. 门禁（`gates_frit_q117.py` 10/10 PASS + 其余 canonical 门禁，全绿；日志 `gates-q117.log`、`gates-rest-q117.log`、JSON `gates-frit-q117.json`）

- freeze baseline **8/8**（逐页 OK；`freeze-baseline-q117.json`；构建副本 25M 已于门禁通过后清理，可复现）。
- freeze diff 对核心版：新增 CJK **28 个**（全部 U+3000，分版 4/6/4/4/5/2/2/1；与 KIT §四所记同值）；新增拉丁字符串 **483**（意大利语讲解层替换法语讲解层，fan-out 设计；与 KIT §四所记同值）。
- freeze diff 对同步前快照（`svg-before/`）：p1–p7 每页 +0/−0 字符串，p8 仅 +1/−1 字符串（恰为一处换词），新增拉丁字符串 1 个。
- p8 extract 121/150（parse: joined）；p8 compare **CLEAN**，missing=[] extra_count=0 keydiff=[150]（Q150 措辞差，与上轮同步同）。
- occlusion **0 flags**（自检 6 类阳性对照全触发，干净对照静默）。
- print/web 文字层逐字节一致，pdftotext 各 **50,410 字节**，equal=True；print/web 各页 token posdiff=0 msdiff=0。
- P8 keys-zone 最小字号 **11.25pt**（print/web 均同；≥9.75pt；SOP §1.1 目标值）。
- boxtitle：37 titles，282 body lines，**0 DEFECT / 0 OBSERVE / 0 marginal**。
- spill_sweep：33 boxes，111 candidates，**0 SPILL**（111 OBSERVE）。
- 栏头出框扫查（`sweep_text_overflow_fr_it.py`，right>1890 或 y>2690）：**0 flags**。
- P8 卡面目检（`cards/p8-exercices.png` 裁图 `p8-q117-crop.png` / `p8-answers-q117-crop.png`）：Q117 题干 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26` 完整、无溢出、无重叠；Q119 未动；答案区 `117. B (Finale domenica 29)`、`119. C (La CMP fallisce giovedì 26)` 在位，答案键 B 不动；Atget 图与图注在位，页脚「— Pagina 8 —」在位，零问题。

## 6. 未做

- 未 commit / push / insert.py / lint --write / 手改 index.json / 发 Discord。
- 未改核心（core-fr 源码、产物均未动；freeze baseline core integrity OK）。
- 未 import 任何 content*.py（构建只用本版 run.py/render.py + tools/webpdf.py + 导出器 stub）。
- 同步完不等于定稿：须另派 round3 全量校对（SOP §8.4）后方可重新交付。

## 7. 工作记录

- 本目录：`sha-before.txt`、`svg-sha-before.txt`、`svg-before/`（同步前 SVG 快照）、`sha-after.txt`、`take-lock.sh`、`take-lock.log`、`take-lock.out`、`lock-token.txt`、`token-planned.txt`、`build-q117.sh`、`build-q117.log`、`build-q117.out`、`textmd-diff-q117.txt`、`2026-w50-fr-it.text.md.new`、`gates_frit_q117.py`、`gates-q117.log`、`gates-frit-q117.json`、`gates-rest-q117.sh`、`gates-rest-q117.log`、`gates-rest-q117.out`、`freeze-baseline-q117.json`、`freeze-diff-q117.json`、`freeze-diff-before-q117.json`、`verify_q117.py`、`verify-q117.log`、`p8-q117-crop.png`、`p8-answers-q117-crop.png`、`work-log.md`。
- `freeze-baseline-q117/` 构建副本（25M，可复现）已于门禁通过后清理。
- 锁于门禁全部完成后校验 owner 释放（见 §2 锁号）。
