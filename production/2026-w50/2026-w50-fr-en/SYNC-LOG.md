# SYNC-LOG — 2026-w50-fr-en（法语周报 VOL.7 · 英语讲解版）fix4 同步（F7/F8；Q117 复核）

- 日期：2026-12-02（UTC）；执行：fr-sync-C 接续员。上一任 fr-sync-C 员 18:50 同步源码、19:12–19:13 全量重渲染 + 全部门禁（`sync-fr-en.log`、`build-fr-en.log`、`gates-fr-en.json`，rc=0），19:26 被取消于改动区目检收尾。本日志为接续收尾：**未重渲染**（源码最后改动 18:50，早于构建 19:12–19:13；构建后源码未动，见 mtime 核对）、**未改核心、未 commit/push、未跑 `lint --write` / `insert.py`、未发 Discord、未直接 import 任何 `content*.py`**。接续员独立复核：源码五层核验（复用上一任 19:24–19:25 `verify-norm-fr-en.json`，并以 `pdftotext` 直验 + 改动区全分辨率裁图 + 8 页整页卡目检独立确认）、门禁 JSON 复读、KIT/SYNC-LOG 更新。工作目录 `hidden_files/w50/scratch-fr-sync-C/`（复用上一任目录）。
- 同步依据：核心版 `core-fr` fix4 定稿（round5 零问题）：F7 P6 养老金暂停句主语写反、F8 P2 礼物均价错、Q117 P4 赛果表星期错。Q117 已于 07:56–10:40 同步在位（见下方 Q117 记录），本次 fix4 未动 `content8.py`，仅复核。

## 一、同步前后 SHA

| 产物 | 同步前（Q117 同步态） | 同步后（fix4，19:12–19:13） |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-en.pdf`（8 页） | 11027594 字节，`8f43d2ef48b645ccae8d621369f5ced68a3ef2c30f9542b139e9eedab5a3847b` | **11027665 字节，`924c742ff164ad2eb8587c8a7f9e9d2ec595bdd8365f36e3e7d22b065997c7b9`** |
| 网页版 `La-Lucerna-VOL7-fr-en-web.pdf`（8 页） | 1128844 字节，`c00e709bacf6adcfbb0838615db525ad78e23142894be3b17724259ff50faf9e` | **1128927 字节，`859cbe9c818001e290d9f4166281c0a55fe5f3e235c0ed15c245412eef234ceb`** |
| `.text.md` `2026-w50-fr-en.text.md` | 49549 字节，`301286cfa71ef1fe6e03c1a74d495401285a670b461d080e8e5f65954dce395f` | **49590 字节，`8c9e5069c14615b31943974ed415f31d20c109a991f2ec7805d4cfda0a1f7447`** |
| SVG `p2-vie.svg` | `62774a57ab32fe488ba9befe1e07aab882e8ceef21e1c4ea467dfa1bf924059c` | **`eaa8d73ab10d874a4a84a8412e2b9e485bccbc8b02b2edb86705727e72434894`** |
| SVG `p6-politique.svg` | `68d4cfb2d404580143f897aa7bc4ebd809ff24eabeaca1fc77cd63c012e9207d` | **`761370d61c83269b4bf507cc20a3d4958f99981dc847e3cf69100ca993731c40`** |
| SVG 其余 6 页 | p1/p3/p4/p5/p7/p8 与同步前逐字节相同（`svg-before-fr-en.txt` vs `svg-after-fr-en.txt` 逐项比对，仅 P2/P6 变） | — |

- 渲染前可用内存 676MB（> 500MB 门槛，无需等待）；渲染锁 token `fr-sync-C-fr-en`（`take-lock.sh` noclobber 原子取锁，`release-lock.sh` 校验 owner 后释放；锁已释放，`render.lock.d/` 为空）。

## 二、改动清单（仅 F7/F8 两处；Q117 未动）

| # | 位置 | 改前 | 改后 |
|---|---|---|---|
| F7 | P6 `content56.py:103` | `…la suspension de la réforme des retraites de 2023, rétablie par le Sénat, refusée par les députés.` | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` |
| F8 | P2 `content12.py:171` | `…Et le budget moyen des cadeaux, c'est environ 471,60 euros.` | `…Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` |
| Q117 | P8 `content8.py:101`（本次未动） | `C. mercredi 26` → `C. jeudi 26`（07:56 已同步） | 答案键仍为 B；Q119（`C. jeudi 26`）本就正确，未动 |

- `content56.py` / `content12.py` 改后与核心版 `core-fr` 对应行逐字相同（`grep` 核对：`content56.py:103`、`content12.py:171` 全文一致）。`expl.py` 未动：讲解层无任何注记引用旧句（`mercredi 26` / `rétablie par le Sénat` / `refusée par les députés` / `471,60` 在全部 `*.py` 中 0 命中）。

## 三、核验结果（五层：源码 + SVG + print/web PDF 文字层 + `.text.md`）

核验脚本：`hidden_files/w50/scratch-fr-sync-C/verify_norm.py`（空白归一化计数 + 修正版出框扫查），输出 `verify-norm-fr-en.json`（19:24）；接续员另以 `pdftotext` 直验 P2/P6 词句在位。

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
| `117. B (Final Sunday 29)`（Q117 答案） | 0† | 0* | 0* | 0* | 1 |
| `119. C (The joint committee fails Thursday 26)`（Q119 答案） | 0† | 0* | 0* | 0* | 1 |

- \* print/web 文字层精确整句计数为 0 是**多栏排版提取断行**所致，非缺失：`pdftotext` 直验 P6 印有「`suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.`」（栏间另一栏文字插在句中两行之间）、P2 印有「`cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」（同理被 `LA SEMAINE EN CHIFFRES` 栏隔断）；词句逐词均在两版文字层内。与 Q117 收尾记录的同一现象一致（题干首与选项分属不同提取行）。
- † `58. Le Mans` 与 Q117/Q119 答案串的源码层为 0，是因为答案注记只以读者语译文登记在 `expl.py`（P8 印面为法语题干 + 读者语答案简析），与 Q117 收尾记录一致，非缺失；SVG/print/web 的 `58. Le Mans` 各 1 处在位。
- D1/D2/L1 三处注记仍在位（未随 fix4 改动）：D1 `The bill goes to the joint committee.`、D2 `Go to Futuroscope`、L1 `four infinitives: choisir`——源码各 1 处（L1 全串只在源码登记表，P8 印裸键，见 Q117 记录）；Q58 注记与赛果表未动（Q58 正确：J11 2026-11-22 马赛 2–3 勒芒，已裁定）。
- `.text.md` 与 Q117 同步版 diff 恰为 F7/F8 两行（`build-fr-en.log` diff 段），无其他差异；print 文字层 `-layout` 各 104256 → 104472 字节；默认提取各 49754 → 49797 字节逐字节一致。

## 四、门禁结果（上一任 19:13–19:19 全量重跑，接续员复读 `gates-fr-en.json`，全绿）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；`run.py` / `render.py` / `webpdf.py` 均 rc=0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` 警告。

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline --build` 本版目录 | **8/8** SVG 字节一致（重建写进 scratch 副本，shipped SVG 经 guard 复核 8/8 未动） |
| `tools/freeze.py diff`（core-fr vs 本版） | rc=0；新增 CJK 33 个，全为 U+3000 分隔符（讲解层分隔） |
| `tools/p8.py extract --total 150` | 印出注记集 **121/150**（parse: joined） |
| `tools/p8.py compare`（对核心版 P8） | **CLEAN**，missing=[] extra_count=0 keydiff=[150] |
| `tools/occlusion_audit.py` svg/ | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默） |
| `tools/boxtitle_check.py` 本版目录 | 37 titles, 286 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `tools/spill_sweep.py` 本版目录 | 33 boxes, 112 candidates, **0 SPILL**, 112 OBSERVE |
| 栏头出框扫查（修正版 sweep，含 text-anchor middle/end） | **0 flags**（right>1890 或 y>2690） |
| print/web 文字层一致 | 逐字节一致（`-layout` 各 104256 → 104472 字节；默认提取各 49797 字节） |
| P8 最小字号（PyMuPDF 实测） | print/web 均为 **min 11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标） |

## 五、8 版卡面目视（接续员独立重看，零问题）

- 印刷版 PDF 渲染 8 张整页卡（`hidden_files/w50/scratch-fr-sync-C/qc-pages/fr-en-*.png`，72dpi；2×2 拼板 `sheet-fr-en-AB.png` / `sheet-fr-en-CD.png`）：8/8 齐全，刊头/图片/答案区在位，无溢出、无空白页、无压页脚。
- 改动区全分辨率裁图：P6 F7 四版同图（SHA `0c332c2f9a70d248557c4af5a7b167bd0f9eca44dedfc08a9abfc4a8ae84274b`，`fr-fr-en-p6-f7.png`）——「`annulée par le Sénat, défendue par les députés.`」完整印出，无截断；P2 F8（`fr-en-p2-f8.png`，与本版同句同渲染）——「`340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」完整印出。
- P8 答案区：Q117 `C. jeudi 26`、Q119、答案 `117. B (Final Sunday 29)` / `119. C (The joint committee fails Thursday 26)` 在位（拼板目视 + `.text.md` 核对）。

## 六、文件与未做事项

- 本日志：`production/2026-w50/2026-w50-fr-en/SYNC-LOG.md`（本节为 fix4 新增；下方 Q117 收尾记录原文保留）。
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P2/P6 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小）与 §五（fix4 同步记录）。
- 门禁与核验日志：`hidden_files/w50/scratch-fr-sync-C/`（`sync-fr-en.log`、`build-fr-en.log`、`run_gates_sync_C.py`、`gates-fr-en.json`、`freeze-baseline-fr-en.json`、`freeze-diff-fr-en.json`、`occlusion-fr-en.json`、`p8-compare-fr-en.json`、`p8-extract-fr-en.json`、`verify_norm.py`、`verify-norm-fr-en.json`、`sha-before-fr-en.txt`、`sha-after-fr-en.txt`、`svg-before-fr-en.txt`、`svg-after-fr-en.txt`、`qc-pages/`、`fr-fr-en-p6-f7.png`、`fr-en-p2-f8.png`、`chain.log`）。
- 未动：核心版 `core-fr`（只读核对）、fr-pt / fr-ru（已同步定稿，不碰）、fr-zh-tw（另一员收尾）、`proofread-round*.md`（历史记录）、其他周。
- 未做：`lint --write`、git add/commit/push、Discord 投递、定稿裁定——定稿由另派的各版 round2/round3 校对员裁定。

---
（以下为 Q117 同步收尾记录原文，保留不动。）

# SYNC-LOG — 2026-w50-fr-en（法语周报 VOL.7 · 英语讲解版）Q117 同步收尾

- 日期：2026-12-02（UTC）；执行：Q117 同步收尾员。上一任同步员 07:54–07:59 已按核心版新裁定重渲染出新产物（见 §一），07:59:22 被取消，收尾未做。本日志只做收尾核验 + KIT/SYNC-LOG 更新：**未重渲染、未改核心、未 commit/push、未跑 `lint --write` / `insert.py`、未发 Discord、未直接 import 任何 `content*.py`**。收尾员独立重跑的核验与门禁日志在 `hidden_files/w50/scratch-fr-en-sync-q117/`（`*closeout*` / `*q117*`）。
- 同步依据：核心版 `core-fr` Q117 定稿——P8 评估 Q117 干扰项 C 须为 `jeudi 26`（11 月 26 日确为周四；旧写法 `mercredi 26` 星期错误）。答案键仍为 B（`n_mcq_b1`，`dimanche 22`）。

## 一、同步前后 SHA

| 产物 | 同步前（Q58 同步态，2026-12-01 17:21–17:23） | 同步后（2026-12-02 07:58–07:59） |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-en.pdf`（8 页） | 11,027,594 字节，`2381c336c262a73e1465961317fb83012318d5ca873ef81f1781c1a452aa53f0` | **11,027,594 字节，`8f43d2ef48b645ccae8d621369f5ced68a3ef2c30f9542b139e9eedab5a3847b`** |
| 网页版 `La-Lucerna-VOL7-fr-en-web.pdf`（8 页） | 1,128,861 字节，`12da58d0a88bb1ba3313dd251a5d95bc526c43425ef5cd89fa322fb529bc1361` | **1,128,844 字节，`c00e709bacf6adcfbb0838615db525ad78e23142894be3b17724259ff50faf9e`** |
| `.text.md` `2026-w50-fr-en.text.md` | 49,552 字节，`d28d8278c7d45aef7a995464ea9237dac10f078421025d6dee992f94dc12a302` | **49,549 字节，`301286cfa71ef1fe6e03c1a74d495401285a670b461d080e8e5f65954dce395f`** |
| SVG `p8-exercices.svg` | `7ceee6d1a2724f009ca473dee247045fdc15f952e0a5dfb0f9d875c12694d301` | **`fb78c5125921d8ae5bc8e42c17b4cd9aae20ec7fde2c3b0f62f93e8b429ba5f9`** |
| SVG 其余 7 页 | p1 `c0802af0…`、p2 `62774a57…`、p3 `747b9d9a…`、p4 `fffdceaa…`、p5 `00a039f5…`、p6 `68d4cfb2…`、p7 `a41843e8…` | 与同步前逐字节相同（收尾员以 `postsync-sha256.txt` 复核 + freeze 重建 guard 复核，8/8 未动） |

- 印刷版字节数与同步前相同（11,027,594）是巧合：`mercredi` → `jeudi` 少 2 字符，PDF 内部偏移/压缩后总长未变；SHA 已变，内容确已变（print 文字层 diff 见 §三）。

## 二、改动清单（仅 Q117 一处）

| # | 位置 | 改前 | 改后 |
|---|---|---|---|
| 1 | Q117 题干（`content8.py:101`） | `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. mercredi 26` | `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26` |

- 答案键仍为 B（`("A2", "B", E["n_mcq_b1"], …)` 未动）；Q119（`content8.py:103`，`C. jeudi 26`）本就正确，未动；`content8.py` 改后与核心版 `core-fr/content8.py` 逐字节相同。
- `.text.md` 与同步前 diff 恰为 Q117 一行（行 989），无其他差异；print 文字层与同步前 diff 恰为一行（`-layout` 行 809，同一题干行），无其他差异。
- 其余源码与核心版的差异仍为 KIT §三所列定稿差异：`content12.py` / `content34.py` 仅 5 处标题字号补丁、`expl.py`（英语讲解层）、`svglib.py`（`_D5_READER = "latin"` 一行）、`render.py`（BASE 路径与印刷 PDF 名两处）；`content56.py` / `content7.py` / `content8.py` / `bslib4.py` / `run.py` 与核心版逐字节相同（收尾员复核）。

## 三、核验结果（五层：源码 + SVG + print/web PDF 文字层 + `.text.md`）

核验脚本：`hidden_files/w50/scratch-fr-en-sync-q117/verify_q117.py`（日志 `verify-q117.log`）；D1/D2/L1 另有 `verify-d1d2l1.log`；文字层提取 `print-closeout.txt` / `print-closeout-raw.txt` / `web-closeout.txt` / `web-closeout-raw.txt`。

- Q117 新写法 `C. jeudi 26` 五层各 2 处（Q117 + Q119；SVG 层在 p8，print/web 文字层各 2）。全题干 `La finale du rugby, c'était... A. dimanche 22 B. dimanche 29 C. jeudi 26` 在源码/P8 SVG/`.text.md` 各 1 处；print/web 文字层因多栏排版题干首与选项落在不同提取行，精确整句计数为 0，但题干首 `La finale du rugby` 与 `C. jeudi 26` 均在两版文字层内（与 Q58 注记的栏间断行同类现象）。
- 旧写法 `mercredi 26` / `C. mercredi 26` **五层全 0**。`jeudi 26` 五层各 4 处（Q117 C + Q119 C + P1 混合委员会句 ×2），与核心版一致。
- 版目录内 `mercredi 26` 仅剩 1 处，不在五层之内：`proofread-round2.md:47` 引用旧题干原文（round2 记录称 Q117C 为“已知填数轮项，题干……`C. mercredi 26` 在位”）。这是历史校对记录对改前状态的引述，非产品层残留，未改动（历史记录不动）。
- D1/D2/L1 三处注记仍在位（未随同步改动）：
  - D1 `box_senat`（`expl.py:134`）：`The bill goes to the joint committee.`——源码/P6 SVG/print/web/`.text.md` 各 1 处；`goes back to the Assembly` 仅剩 g6 一处合法出现（`expl.py:48`，P6 NOTE 盒另一条，语境正确）：源码/P6 SVG/`.text.md`（行 693）各 1 处；print/web 文字层内该句因多栏排版被栏间内容隔断（`-layout` 行 573 附近 `to the Assembly` 与前半句分属不同提取行），精确子串计数为 0 是提取断行所致，词句均在文字层内（与 Q58 收尾记录的同一现象一致）。
  - D2 `n_fill5f`（`expl.py:298`）：`Go to Futuroscope`——源码/P8 SVG/print/web/`.text.md` 各 1 处；`Go to the cinema` / `Aller au cinéma` 五层全 0。
  - L1 `n_gp3`（`expl.py:317`）：`four infinitives: choisir`——源码 1 处；`four infinitives` 在 P7 正文语法点行（`Grammar point: four infinitives — gagner, voter, s'illuminer, choisir.`，`.text.md` 行 899）印出，源码 2 处（语法点行 + 注记）、P7 SVG/print/web/`.text.md` 各 1 处；`four tenses` 五层全 0。P8 答案 99 为裸键 `choisir`（`.text.md` 行 1089；PRINT_NOTES 设计 121/150，与核心版一致，非缺失），故 `four infinitives: choisir` 全串不印在 P8/print/web，此为设计，非缺失。
- print/web 文字层：`pdftotext -layout` 各 104,256 字节逐字节一致；默认提取各 49,754 字节亦一致。

## 四、门禁结果（收尾员独立重跑，全绿）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；日志在 `hidden_files/w50/scratch-fr-en-sync-q117/`（`*closeout*` / `*q117*`）。上一任同步员的驱动在 07:59:22 被取消于 SVG 比对中途，门禁当时未及跑；以下为收尾员 10:03–10:05 的独立重跑。

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline --build` 本版目录 | **8/8** SVG 字节一致（`freeze-baseline-q117.log`；重建写进 scratch 副本 `freeze-out-q117/`，shipped SVG 经 guard 复核 8/8 未动） |
| `tools/freeze.py diff`（core-fr vs fr-en） | rc=0；新增 CJK 33 个，全为 U+3000 分隔符（与 Q58 同步态一致） |
| `tools/p8.py extract --total 150` | 印出注记集 **121/150**（parse: joined） |
| `tools/p8.py compare`（对核心版 P8） | **CLEAN**，missing=[] extra_count=0 keydiff=[150] |
| `tools/occlusion_audit.py` svg/ | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默） |
| `tools/boxtitle_check.py` 本版目录 | 37 titles, 286 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `tools/spill_sweep.py` 本版目录 | 33 boxes, 110 candidates, **0 SPILL**, 110 OBSERVE |
| 栏头出框扫查（`sweep_text_overflow.py`） | **0 flags**（right>1890 或 y>2690） |
| P8 最小字号（PyMuPDF 实测） | print/web 均为 **min 11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标） |

## 五、文件与此前同步

- 本日志：`production/2026-w50/2026-w50-fr-en/SYNC-LOG.md`（本版改写为 Q117 收尾；Q58 同步记录摘要如下，原文被本版取代）。
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P8 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小）与 §五（Q117 同步记录）。
- 门禁与核验日志：`hidden_files/w50/scratch-fr-en-sync-q117/`（`do-sync.log`、`build-q117.log`、`render-q117.log`、`webpdf-q117.log`、`export-q117.log`、`verify_q117.py`、`verify-q117.log`、`verify-d1d2l1.log`、`print-q117.txt` / `web-q117.txt` / `print-presync.txt` / `web-presync.txt`、`presync/`、`presync-sha256.txt`、`postsync-sha256.txt`、`closeout-sha256.txt`、`gates-closeout.sh`、`gates-closeout.log`、`freeze-baseline-q117.*`、`freeze-diff-q117.*`、`freeze-out-q117/`、`p8-extract-q117.*`、`p8-compare-q117.*`、`occlusion-q117.*`、`boxtitle-q117.log`、`spill-q117.log`、`sweep-q117.log`、`measure-p8-q117.log`、`closeout.log`；上一任同步员原日志未动）。
- 未动：核心版 `core-fr`（只读核对）、`FIX1-LOG.md`（历史记录）、`proofread-round*.md`（历史记录）、Q58 同步员原日志 `hidden_files/w50/scratch-fr-en-sync/`。
- 此前同步（Q58，2026-12-01）：按核心版 round4 定稿、协调员 14:22 裁决，Q58 三处由 Marseille 改回 Lille（P4 辩论框 `sa victoire à Marseille` → `sa victoire contre Lille`、Q58 题干 `Marseille a perdu contre ___ , le promu.` → `Lille a perdu contre ___ , le promu.`、P8 注记 `Le Mans win at Marseille` → `Le Mans beat Lille`）；同步后产物 print 11,027,594 字节 `2381c336c262a73e1465961317fb83012318d5ca873ef81f1781c1a452aa53f0`、web 1,128,861 字节 `12da58d0a88bb1ba3313dd251a5d95bc526c43425ef5cd89fa322fb529bc1361`、`.text.md` 49,552 字节 `d28d8278c7d45aef7a995464ea9237dac10f078421025d6dee992f94dc12a302`、P8 SVG `7ceee6d1a2724f009ca473dee247045fdc15f952e0a5dfb0f9d875c12694d301`。
- 收尾不等于定稿：重校（round2 后的再校）另派。
