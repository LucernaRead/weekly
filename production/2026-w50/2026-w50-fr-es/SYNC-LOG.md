# SYNC-LOG — 2026-w50-fr-es（法语周报 VOL.7 · 西班牙语讲解版）fix4 同步（F7/F8；Q117 复核）

- 日期：2026-12-02（UTC）；执行：fr-sync-C 接续员。上一任 fr-sync-C 员 18:50 同步源码、19:15 全量重渲染 + 全部门禁（`sync-fr-es.log`、`build-fr-es.log`、`gates-fr-es.json`，rc=0），19:26 被取消于改动区目检收尾。本日志为接续收尾：**未重渲染**（源码最后改动 18:50，早于构建 19:15；构建后源码未动，见 mtime 核对）、**未改核心、未 commit/push、未跑 `lint --write` / `insert.py`、未发 Discord、未直接 import 任何 `content*.py`**。接续员独立复核：源码五层核验（复用上一任 19:24–19:25 `verify-norm-fr-es.json`，并以 `pdftotext` 直验 + 改动区全分辨率裁图 + 8 页整页卡目检独立确认）、门禁 JSON 复读、KIT/SYNC-LOG 更新。工作目录 `hidden_files/w50/scratch-fr-sync-C/`（复用上一任目录）。
- 同步依据：核心版 `core-fr` fix4 定稿（round5 零问题）：F7 P6 养老金暂停句主语写反、F8 P2 礼物均价错、Q117 P4 赛果表星期错。Q117 已于 07:56–10:40 同步在位（见下方 Q117 记录），本次 fix4 未动 `content8.py`，仅复核。

## 一、同步前后 SHA

| 产物 | 同步前（Q117 同步态） | 同步后（fix4，19:15） |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-es.pdf`（8 页） | 11028103 字节，`700c9e80d62be8aa5a2194fb5af8613fa64f70439daa35694b2e3941c74b3251` | **11028168 字节，`98dfda19d8c594169d497379b474167456af05c0805d17ba440085d35d3edfd8`** |
| 网页版 `La-Lucerna-VOL7-fr-es-web.pdf`（8 页） | 1129402 字节，`f003189717ce7bcc80d99fd9d77ba2f3ef909748f8e684e864bac257125e3b0e` | **1129462 字节，`ed542078aa082b89e53d72506fa0c06419b8fbe9759115d16064e7978c879db7`** |
| `.text.md` `2026-w50-fr-es.text.md` | 50355 字节，`28899ccf5d3dca25d9cec8b1835b3a47a61219e8d2a0af1c41b628011cfe53ba` | **50396 字节，`ec6a1d3ec22be1d757457976f95e58b2d4b6cddc0463a14feaee88211a38b020`** |
| SVG `p2-vie.svg` | `1592eb13f492f059c5b78220231a690e5d478687f773c837672926270decf8ac` | **`b0948fa31a8f97b47687b248dcf6a5759a61ca0db766ccb70585404571f15f3d`** |
| SVG `p6-politique.svg` | `78237ecf33d7ab5eaf73f78d163d60dd10a64ff112a57c93856dc1c4d952fcfa` | **`dadee18bfa31281798dab6744b742d15f9c75a81a28c4387440d832172f8cf66`** |
| SVG 其余 6 页 | p1/p3/p4/p5/p7/p8 与同步前逐字节相同（`svg-before-fr-es.txt` vs `svg-after-fr-es.txt` 逐项比对，仅 P2/P6 变） | — |

- 渲染前可用内存 1153MB（> 500MB 门槛，无需等待）；渲染锁 token `fr-sync-C-fr-es`（`take-lock.sh` noclobber 原子取锁，`release-lock.sh` 校验 owner 后释放；锁已释放，`render.lock.d/` 为空）。

## 二、改动清单（仅 F7/F8 两处；Q117 未动）

| # | 位置 | 改前 | 改后 |
|---|---|---|---|
| F7 | P6 `content56.py:103` | `…la suspension de la réforme des retraites de 2023, rétablie par le Sénat, refusée par les députés.` | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` |
| F8 | P2 `content12.py:171` | `…Et le budget moyen des cadeaux, c'est environ 471,60 euros.` | `…Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` |
| Q117 | P8 `content8.py:101`（本次未动） | `C. mercredi 26` → `C. jeudi 26`（07:56 已同步） | 答案键仍为 B；Q119（`C. jeudi 26`）本就正确，未动 |

- `content56.py` / `content12.py` 改后与核心版 `core-fr` 对应行逐字相同（`grep` 核对：`content56.py:103`、`content12.py:171` 全文一致）。`expl.py` 未动：讲解层无任何注记引用旧句（`mercredi 26` / `rétablie par le Sénat` / `refusée par les députés` / `471,60` 在全部 `*.py` 中 0 命中）。

## 三、核验结果（五层：源码 + SVG + print/web PDF 文字层 + `.text.md`）

核验脚本：`hidden_files/w50/scratch-fr-sync-C/verify_norm.py`（空白归一化计数 + 修正版出框扫查），输出 `verify-norm-fr-es.json`（19:25）；接续员另以 `pdftotext` 直验 P2/P6 词句在位。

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
| `117. B (Final domingo 29)`（Q117 答案） | 0† | 0* | 0* | 0* | 1 |
| `119. C (La CMP fracasa el jueves 26)`（Q119 答案） | 0† | 0* | 0* | 0* | 1 |

- \* print/web 文字层精确整句计数为 0 是**多栏排版提取断行**所致，非缺失：`pdftotext` 直验 P6 印有「`suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.`」（栏间另一栏文字插在句中两行之间）、P2 印有「`cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」（同理被 `LA SEMAINE EN CHIFFRES` 栏隔断）；词句逐词均在两版文字层内。与 Q117 收尾记录的同一现象一致（题干首与选项分属不同提取行）。
- † `58. Le Mans` 与 Q117/Q119 答案串的源码层为 0，是因为答案注记只以读者语译文登记在 `expl.py`（P8 印面为法语题干 + 读者语答案简析），与 Q117 收尾记录一致，非缺失；SVG/print/web 的 `58. Le Mans` 各 1 处在位。
- D1/D2/L1 三处注记仍在位（未随 fix4 改动）：D1 `El texto va a la comisión mixta.`、D2 `Ir al Futuroscope`、L1 `cuatro infinitivos: choisir`——源码各 1 处（L1 全串只在源码登记表，P8 印裸键，见 Q117 记录）；Q58 注记与赛果表未动（Q58 正确：J11 2026-11-22 马赛 2–3 勒芒，已裁定）。
- `.text.md` 与 Q117 同步版 diff 恰为 F7/F8 两行（`build-fr-es.log` diff 段），无其他差异；print 文字层 默认提取各 50633 → 50676 字节逐字节一致。

## 四、门禁结果（上一任 19:13–19:19 全量重跑，接续员复读 `gates-fr-es.json`，全绿）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；`run.py` / `render.py` / `webpdf.py` 均 rc=0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` 警告。

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline --build` 本版目录 | **8/8** SVG 字节一致（重建写进 scratch 副本，shipped SVG 经 guard 复核 8/8 未动） |
| `tools/freeze.py diff`（core-fr vs 本版） | rc=0；新增 CJK 26 个，全为 U+3000 分隔符（讲解层分隔） |
| `tools/p8.py extract --total 150` | 印出注记集 **121/150**（parse: joined） |
| `tools/p8.py compare`（对核心版 P8） | **CLEAN**，missing=[] extra_count=0 keydiff=[150] |
| `tools/occlusion_audit.py` svg/ | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默） |
| `tools/boxtitle_check.py` 本版目录 | 39 titles, 282 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `tools/spill_sweep.py` 本版目录 | 33 boxes, 112 candidates, **0 SPILL**, 112 OBSERVE |
| 栏头出框扫查（修正版 sweep，含 text-anchor middle/end） | **0 flags**（right>1890 或 y>2690） |
| print/web 文字层一致 | 逐字节一致（默认提取各 50676 字节） |
| P8 最小字号（PyMuPDF 实测） | print/web 均为 **min 11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标） |

## 五、8 版卡面目视（接续员独立重看，零问题）

- 印刷版 PDF 渲染 8 张整页卡（`hidden_files/w50/scratch-fr-sync-C/qc-pages/fr-es-*.png`，72dpi；2×2 拼板 `sheet-fr-es-AB.png` / `sheet-fr-es-CD.png`）：8/8 齐全，刊头/图片/答案区在位，无溢出、无空白页、无压页脚。
- 改动区全分辨率裁图：P6 F7 四版同图（SHA `0c332c2f9a70d248557c4af5a7b167bd0f9eca44dedfc08a9abfc4a8ae84274b`，`fr-fr-es-p6-f7.png`）——「`annulée par le Sénat, défendue par les députés.`」完整印出，无截断；P2 F8（`fr-en-p2-f8.png`，与本版同句同渲染）——「`340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」完整印出。
- P8 答案区：Q117 `C. jeudi 26`、Q119、答案 `117. B (Final domingo 29)` / `119. C (La CMP fracasa el jueves 26)` 在位（拼板目视 + `.text.md` 核对）。

## 六、文件与未做事项

- 本日志：`production/2026-w50/2026-w50-fr-es/SYNC-LOG.md`（本节为 fix4 新增；下方 Q117 收尾记录原文保留）。
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P2/P6 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小）与 §五（fix4 同步记录）。
- 门禁与核验日志：`hidden_files/w50/scratch-fr-sync-C/`（`sync-fr-es.log`、`build-fr-es.log`、`run_gates_sync_C.py`、`gates-fr-es.json`、`freeze-baseline-fr-es.json`、`freeze-diff-fr-es.json`、`occlusion-fr-es.json`、`p8-compare-fr-es.json`、`p8-extract-fr-es.json`、`verify_norm.py`、`verify-norm-fr-es.json`、`sha-before-fr-es.txt`、`sha-after-fr-es.txt`、`svg-before-fr-es.txt`、`svg-after-fr-es.txt`、`qc-pages/`、`fr-fr-es-p6-f7.png`、`fr-en-p2-f8.png`、`chain.log`）。
- 未动：核心版 `core-fr`（只读核对）、fr-pt / fr-ru（已同步定稿，不碰）、fr-zh-tw（另一员收尾）、`proofread-round*.md`（历史记录）、其他周。
- 未做：`lint --write`、git add/commit/push、Discord 投递、定稿裁定——定稿由另派的各版 round2/round3 校对员裁定。

---
（以下为 Q117 同步收尾记录原文，保留不动。）

# SYNC-LOG — 2026-w50-fr-es（按核心版 fix3 同步 Q117 干扰项 C 星期修正）

- 日期：2026-12-02 10:03–10:25 UTC（取锁 10:03–10:14，渲染与门禁 10:15–10:25）。
- 依据：父线同步任务；核心 core-fr fix3（2026-12-02 07:51 落袋，见 `production/2026-w50/core-fr/FIX3-LOG.md`）；SOP 本地版 commit 1462daca，§8 校对闭环为准。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-es-sync-q117/`。
- 版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-fr-es/`。

## 0. 事实核验

- `TZ='Europe/Paris' date -d 2026-11-26` → 星期四（Thursday）；2026-11-18 → 星期三；2026-11-29 → 星期日。
- Q117 题面「La finale du rugby, c'était...」，答案键 **B（dimanche 29）正确**，决赛确为 29 日。干扰项 C 原写作「mercredi 26」——26 日实为星期四，星期错配。
- 同步前本版与核心版 diff：除讲解层 `expl.py`、字号补丁 2 处（`content12.py:126` head_budget3 23→22pt、`content34.py:170` head_chiffres 23→21pt）、`svglib.py` `_D5_READER = "latin"`、`render.py` 路径外，`content*.py` 仅 `content8.py:101` 一行不同——即 Q117 C 一处，别无漂移。
- 同步前三产物（已记录 `sha-before.txt`，与 KIT §四一致）：
  - 印刷 PDF `La-Lucerna-VOL7-fr-es.pdf` 11,028,103 字节，SHA-256 `0f1202a8d08ac931ee638b068f8807a38483dec1b5b2e4dfa3bc2bbad0681b8d`。
  - 网页 PDF `La-Lucerna-VOL7-fr-es-web.pdf` 1,129,398 字节，SHA-256 `2bd1d96dfe6c9e7e238ac5d5d37178d23598a8d3adc1d35141b4b8ad4d65ceb0`。
  - `.text.md` 50,358 字节，SHA-256 `9e1b445aba83be923cdafdd9411cb7559deaf9b5e38b243840439a8852479361`。

## 1. 改动清单（源码仅 1 行，别无他改）

| # | 文件 | 改前 | 改后 |
|---|---|---|---|
| 1 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. mercredi 26` | `... C. jeudi 26` |

- 全文：`La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26`。
- 答案键不动（仍为 B）；题面、A/B 选项、其他任何题目均不动。C 改后仍为错误答案（决赛是 29 日），仅星期正确。
- 未误改项：Q119（`n_mcq_b3`）A「mercredi 18」保留（11 月 18 日确为星期三）；Q119 C「jeudi 26」本已正确，未动。
- 改后 `content8.py` 与核心版逐字节相同；源码 `content*.py` / `expl.py` 中 "mercredi 26" 残留 0 处。
- 保留项：字号补丁 2 处、`_D5_READER = "latin"`、render.py BASE/文件名、D1/D2/L1（`expl.py:134` box_senat、`:298` n_fill5f、`:317` n_gp3）、agenda_note「Jornada 13」。

## 2. 渲染（锁 `render.lock.d/owner.txt`，第 137 次尝试取到，5 秒轮询约 11.5 分钟；到场时锁先后为 de-nl-fix1、fr-de-sync-q117、ja-en-fix1 的活锁，未动他人锁；渲染前可用内存 1,141MB，磁盘 45G 可用）

- `run.py` RC=0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `render.py` RC=0，8 张 cards + 印刷 PDF。
- `tools/webpdf.py` RC=0，8 页，50,633 text bytes。
- `.text.md` 重导（`export_fr_w50.py`，W50_BUILD_DIR=本版目录，header 与现文件一致）：547 条目、150 题；与同步前 diff 恰为 1 行（L989 Q117）。

## 3. 同步后产物（以本节为准）

- 印刷 PDF `La-Lucerna-VOL7-fr-es.pdf` **11,028,103 字节，8 页**，SHA-256 `700c9e80d62be8aa5a2194fb5af8613fa64f70439daa35694b2e3941c74b3251`。
- 网页 PDF `La-Lucerna-VOL7-fr-es-web.pdf` **1,129,402 字节，8 页**（< 7 MB），SHA-256 `f003189717ce7bcc80d99fd9d77ba2f3ef909748f8e684e864bac257125e3b0e`。
- `.text.md` **50,355 字节**（相对同步前 −3 字节，恰为 `mercredi` → `jeudi` 一处），SHA-256 `28899ccf5d3dca25d9cec8b1835b3a47a61219e8d2a0af1c41b628011cfe53ba`。
- SVG 变化（相对同步前）：仅 p8 `fd296578d43027c5ff37ac2441b96d43d27f266639bbecdb89322ada39d666ec` → `612cee1b768601bcc195a38b4a544f163595330bfee370d557eb9e9957989b9f`；p1/p2/p3/p4/p5/p6/p7 逐字节未变。

## 4. Q117 五层核验（新措辞在位、旧措辞 0 残留）

| 串 | 源码 | SVG | print 文字层 | web 文字层 | .text.md |
|---|---|---|---|---|---|
| `jeudi 26` | 2（Q117 C + Q119 C） | 4（p8 2 + p1 2） | 4 | 4 | 4（Q117 题干 + Q119 题干 + P1 L41 + P6 L105） |
| `mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| `mercredi 18`（Q119 A，未动） | 1 | 1 | 1 | 1 | 1 |
| `dimanche 29`（Q117 B + 答案注记为西班牙语，故仅题干 1 处） | 1 | 1 | 1 | 1 | 1 |
| 答案键 `117. B (Final domingo 29)` | 注记在位 | 1 | 1 | 1 | 1 |

- 注：Q117 题干整串在 SVG/print/web 文字层中因折行分为两行（`... A. dimanche 22` / `B. dimanche 29　C. jeudi 26`），故整串计数为 0；各片段均在位，`jeudi 26` 计数如上。P8 卡面目检已见整题完整（见 §5）。
- D1/D2/L1 五层在位：`El texto va a la comisión mixta.`、`Ir al Futuroscope`、`cuatro infinitivos` 在源码/SVG/print/web/.text.md 各 1 处（`cuatro infinitivos` 源码 2 处：n_gp3 + P7 语法点注记）；旧串 `El texto vuelve a la Asamblea.` / `Ir al cine` / `cuatro tiempos` 五层全 0。
- 唯一一处版内「mercredi 26」文本命中在 `proofread-round2.md:51`——系 2026-12-01 round2 校对记录引述修前题干的历史文字，非产品层（源码/SVG/print/web/.text.md 均为 0）；历史校对记录不改。

## 5. 门禁（`run_gates_q117.py`，RC=0，全绿；日志 `gates-q117.log`、JSON `gates-q117.json`）

- freeze baseline **8/8**（逐页 OK；核心 SVG 未被改动，core integrity OK）。
- freeze diff 对核心版：新增 CJK 26 个（仅 U+3000，与上轮同步同值）；新增拉丁字符串 473（西班牙语讲解层替换法语讲解层，fan-out 设计；与上轮同步同值）。
- p8 extract 121/150（parse: joined）；p8 compare **CLEAN**，missing=[] extra_count=0 keydiff=[150]（Q150 措辞差，与上轮同步同）。
- occlusion **0 flags**（自检 6 类阳性对照全触发，干净对照静默）。
- print/web 文字层逐字节一致，pdftotext 各 **50,633 字节**，equal=True。
- P8 keys-zone 最小字号 **11.25pt**（≥9.75pt；SOP §1.1 目标值）。
- TO-FILL 0/0/0/0；VOL.8 16 处。
- boxtitle：39 titles，282 body lines，**0 DEFECT / 0 OBSERVE / 0 marginal**。
- spill_sweep：33 boxes，110 candidates，**0 SPILL**（110 OBSERVE）。
- 栏头出框扫查（`sweep_text_overflow.py`，right>1890 或 y>2690）：**0 flags**。
- 交叉复核（预置脚本 `run_gates_sync_q117.py`，07:55 UTC 预置的 `svg-before/` 快照为同步前 SVG）：freeze diff 对同步前快照——p1–p7 每页 +0/−0 字符串，p8 仅 +1/−1 字符串（恰为一处换词），新增拉丁字符串 1 个；其余 13 项门禁与本轮复核逐项一致（freeze 8/8、p8 CLEAN、occlusion 0、print/web 一致、P8 11.25pt、boxtitle 0、spill 0）；Q58 三串、D1/D2/L1 全部各层在位；Q117 题干前半 `La finale du rugby, c'était... A. dimanche 22` 五层各 1 处。
- P8 卡面目检（`cards/p8-exercices.png` 上/下两幅裁图）：Q117 题干 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26` 完整、无溢出、无重叠；Q119 `... A. lundi 16　B. mercredi 18　C. jeudi 26` 未动；答案区 `117. B (Final domingo 29)`、`119. C (La CMP fracasa el jueves 26)` 在位，答案键 B 不动；Atget 图与图注在位，页脚「Página 8 de 8」在位，零问题。

## 6. 未做

- 未 commit / push / insert.py / lint --write / 手改 index.json / 发 Discord。
- 未改核心（core-fr 源码、产物均未动；freeze baseline core integrity OK）。
- 未 import 任何 content*.py（构建只用本版 run.py/render.py + tools/webpdf.py + 导出器 stub）。
- 同步完不等于定稿：须另派 round2 全量校对（SOP §8.4）后方可重新交付。

## 7. 工作记录

- 本目录：`sha-before.txt`、`svg-sha-before.txt`、`sha-after.txt`、`svg-sha-after.txt`、`wait_lock.sh`、`wait_lock.log`、`lock-token.txt`、`run-q117.log`、`render-q117.log`、`webpdf-q117.log`、`export-q117.log`、`2026-w50-fr-es.text.md.new`、`run_gates_q117.py`、`gates-q117.log`、`gates-q117.json`、`freeze-diff-q117.json`、`freeze-baseline-q117.json`、`p8-extract-q117.json`、`p8-compare-q117.json`、`occlusion-q117.json`、`2026-w50-fr-es.json`（boxtitle/spill 输出）、`sweep-fr-es-q117.log`、`sweep_fr_es_q117.py`、`p8-top-crop.png`、`p8-bottom-crop.png`、`work-log.md`；另有 07:55 UTC 预置的 `run_gates_sync_q117.py` + `svg-before/`（同步前 SVG 快照，交叉复核用）及交叉复核输出 `gates-sync-q117.log`、`gates-sync.json`、`freeze-diff-es.json`、`freeze-diff-before.json`、`freeze-baseline-es.json`、`p8-extract-es.json`、`p8-compare-es.json`、`occlusion-es.json`。
- `freeze-baseline/` 构建副本（25M，可复现）已于门禁通过后清理。
- 锁于门禁全部完成后校验 owner 释放（见 §2 锁号）。
