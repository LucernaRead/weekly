# SYNC-LOG — 2026-w50-fr-nl 同步核心 fix5（T1 + T2，Téléthon 日期错位）

- **同步员**：fr-nl fix5 同步员；任务时间：2026-12-05 14:04–14:20 UTC（取锁 14:04:02–14:07:47，渲染与门禁 14:08–14:14，日志与 KIT 更新 14:15–14:20，锁释放 14:20:39）。
- **依据**：父线同步任务；核心 fix5（`core-fr/FIX5-LOG.md`，T1 `content8.py:115`、T2 `content8.py:193`）；家族审计 `hidden_files/w50/scratch-fr-family-audit/FR-FAMILY-AUDIT.md`（13:49 UTC，称本版 fix4 在、fix5 缺——本轮逐项自验属实）；SOP 本地版（commit 1462daca）。VOL 7。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-nl-sync-fix5/`。
- **本日志不宣布定稿**：同步完不等于定稿，须另派 round5 独立校对从头全量重校（SOP §8.4）。

## 一、同步前源码核验（逐项自验，不只信审计结论）

| # | 文件 | 同步前源码状态 | 核验 |
|---|---|---|---|
| T1 | `content8.py:115`（C 阅读短文） | `…ils vont voir les lumières de Lyon et donnent au Téléthon.…`（旧句，1 处） | 缺 fix5，须同步 |
| T2 | `content8.py:193`（H 写作范文） | `…des bénévoles vendaient des gâteaux pour la recherche. J'ai donné au 36 37.…`（旧句，1 处） | 缺 fix5，须同步 |
| F7 | `content56.py:103` | `…annulée par le Sénat, défendue par les députés.`（新串在位） | fix4 已在 |
| F8 | `content12.py:171` | `…340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`（新串在位） | fix4 已在；`content12.py` 与 core 逐字节相同 |
| Q117 | `content8.py:101` | `C. jeudi 26`，`mercredi 26` 全版 0 处 | fix3 已在 |
| Q125–129 | `content8.py:116–121` | 键 A/B/A/A/A，未动 | 与核心一致 |
| 补丁 | `content8.py:210` / `content56.py:137` | P8 keys 字号 14.5pt（核心 15pt）、head_lire 23（核心 25） | 既有版内补丁，保留、未动 |
| 其余 | `content34.py` | 与 core 逐字节相同 | 无 fix5 改动（核心 fix5 恰 2 行源码，FIX5-LOG §2） |

- 改动：`content8.py` :115 / :193 两行自 core-fr 逐行原样复制（python 按行号替换，替换前断言旧串在位、核心行含新串）。改后 `diff core-fr/content8.py` 仅剩 :210 一行；`content12.py` / `content34.py` 与 core 逐字节相同；`content56.py` 与 core 仅 :137 一行。`ast.parse` 通过。
- 源码旧串残留：`donnent au Téléthon` / `J'ai donné au 36 37` / `vendaient des gâteaux` 在全部 `.py` 中 0 处；`36 37` 仅存 `content12.py:173/:178`（12 月 4–5 日正确日期句，未动）。

## 二、同步前产物核验（fix4 态，见本日志下半部 §三）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-nl.pdf`（8 页） | `3824d3ca98addd00c9809876dfbeb7a41e6120fabec7c109a509c6610497e13b` | 11,028,185 B |
| web `La-Lucerna-VOL7-fr-nl-web.pdf`（8 页） | `ac10d74687c04b88ee0a49ed4c95d393c609435eed90e207025611dae6d4ad12` | 1,129,476 B |
| `.text.md` `2026-w50-fr-nl.text.md` | `55e8aeea7f830d8e88f8ee899f09b9cafb3d3e0ce3abc781df6aaabe7ab1cac6` | 50,631 B |

## 三、构建（锁内串行；一次通过）

- 锁：`render.lock.d/owner.txt`，token `fr-nl-sync-fix5 2026-12-05T14:04:02Z pid-17471`（前台 5 秒紧轮询，attempt 42 取到 14:07:47Z；此前持锁 `ko-sync-A-fix5-fr-20261205T1356Z-pid-6410` → `ru-it-fix1-13827-2026-12-05T13:55:47Z` 均为活锁，未动他人锁；40 分钟 cap 未触发）。内存门：构建前可用 1,620 MB（≥500）。
- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=1994.6）。零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。
- `render.py` rc=0（8 卡全出，print PDF 11,028,134 B）。
- `webpdf.py` rc=0 → web PDF 1,129,428 B（50,932 text bytes）。
- `.text.md` 重导 rc=0，diff 恰 2 行（L1007 T1、L1059 T2），50,631 → 50,644 B（+13 = T1 +22 与 T2 −9 之净值，与核心 fix5 同款净值一致）。
- 同步后三产物：

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-nl.pdf`（8 页） | `4cff54e85db4366d1f55fa8aad8daf06e143c6c02c54f5c7922bcc1f1f56e421` | 11,028,134 B |
| web `La-Lucerna-VOL7-fr-nl-web.pdf`（8 页） | `c370e4c3e116f504c17ce58965fb1e6eb485763956277b82c2273a88fef21aa6` | 1,129,428 B |
| `.text.md` `2026-w50-fr-nl.text.md` | `165d5451e0c6fb2a5bc447166a99e0b0d3bbb510d86de022e048634931f8a382` | 50,644 B |

- SVG 变化（相对同步前）：仅 p8 `473651b3787d141b86309a644ed0fe6805d26d5d6dbe3bc8f0293bb1d1ed9b26` → `132ef05835dabfdebbaec15941fe156ba90d8d71fbcedc790d86b0934e7097fc`；p1–p7 逐字节未变。

## 四、全部门禁（全绿；`gates_edition.sh nl`，14:13:12–14:13:43Z）

- freeze baseline：**8/8** SVG 字节一致（p1 `b19b4222778ec2b0`、p2 `1d2ab43a1528b26d`、p3 `6f6e78fb4765f199`、p4 `79cb308f1be53e70`、p5 `d49ce813bbb0e949`、p6 `c979a6427f86fce6`、p7 `b4709cdb50c522ae`、p8 `132ef05835dabfde`）；shipped core SVG 未被改写。
- freeze diff 对核心版：rc=0，新增 CJK 字符 37（全为 U+3000，与 fix4 同值）；新增拉丁串 497（荷兰语讲解层，与 fix4 同值；p8 +220/−213）。
- freeze diff pre-sync → post-sync：rc=0，**仅 p8 变化**（+12/−11 串，均为 T1/T2 重排片段：新增含 `achètent des` / `lumignons au marché de Noël` / `on présentait les candidates de Miss France`，移除含 `donnent au Téléthon` / `J'ai donné au 36 37` / `vendaient des gâteaux`）；CJK 新增 0；其余 7 页零增减。
- freeze audit v2（`audit_freeze_diff.py nl`）：326 frozen literals，changed 0；new digit tokens []；**AUDIT: PASS**。
- p8 extract：印出注记集 121/150（parse: joined）；p8 compare 对核心版：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[150]，与同步前及 fix4 一致）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：40 titles、284 body lines，**0 DEFECT**、0 OBSERVE、0 marginal。
- spill：33 boxes、118 candidates，**0 SPILL**（118 OBSERVE）。
- sweep（right>1890 或 y>2690）：**0 flags**。
- print/web 文字层：`pdftotext -layout` 各 105,346 字节，**逐字节一致**；无 layout 各 50,932 字节，**逐字节一致**（旧 50,917 B，+15 B 与两句改动一致）。
- P8 最小字号（PyMuPDF）：print/web 均为 **10.88pt**（min 10.88，低于 9.75 者 0；≥9.75pt 下限，未达 11.25pt 目标值，属 SOP §1.1 第 4 步让步，同前轮；P8 keys 字号 14.5pt）。
- TO-FILL 扫查：`.text.md` 中 0 处；VOL.8 16 处。

## 五、五层核验 T1 / T2（`verify_fix5.py nl`）

| 检查 | 源码 | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| T1 新 `achètent des lumignons au marché de Noël` | 1 | 1 | 0† | 0† | 1（:1007） |
| T1 旧 `donnent au Téléthon` | 0 | 0 | 0 | 0 | 0 |
| T2 新 `on présentait les candidates de Miss France et les équipes du derby` | 1 | 1 | 1‡ | 1‡ | 1（:1059） |
| T2 旧 `J'ai donné au 36 37` | 0 | 0 | 0 | 0 | 0 |
| T2 旧 `vendaient des gâteaux pour la recherche` | 0 | 0 | 0 | 0 | 0 |
| F7 新 `annulée par le Sénat`（未动） | 0* | 1 | 1 | 1 | 1 |
| F7 旧 `rétablie par le Sénat` | 0 | 0 | 0 | 0 | 0 |
| F8 新 `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`（未动） | 1 | 1 | 0† | 0† | 1 |
| F8 旧 `471,60` | 0 | 0 | 0 | 0 | 0 |
| Q117 新 `jeudi 26`（未动） | 4 | 4 | 4 | 4 | 4 |
| Q117 旧 `mercredi 26` | 0 | 0 | 0 | 0 | 0 |

- \* 源码层 F7 计 0 是 `verify_fix5.py` 的 `norm()` 伪影（与 fix4 同款）：直接对 `content56.py` 计数为 `annulée par le Sénat` 1、`défendue par les députés` 1。源码本身无问题。
- † print/web 层 T1 整串计 0 是 `-raw` 栏间交错所致，非缺失：T1 句在 raw 提取中拆为三片段——L2131 `…la CMP a échoué. L'après-midi, ils vont voir`、L2228 `les lumières de Lyon et achètent des`、L2250 `lumignons au marché de Noël. Le soir, ils…`，三片段顺序在位、print/web 逐行一致（diff 0 行）；F8 同款（fix4 已记）。T1 在 SVG 归一化层为整串 1 处。
- ‡ T2 新串在 print/web `-layout` 层计 0（同 † 栏间交错），在 `-raw` 归一化（空白折叠）后各为 1 处。
- 旧串扫查（`donnent au Téléthon` / `J'ai donné au 36 37` / `vendaient des gâteaux`）在版目录 `.py` / `.svg` / `.md` 中命中 0 个文件；仅有的历史提及在 SYNC-LOG 本节与 KIT §五的改动记录中（引述改前写法以说明本次改动，非现行内容）。
- Q125–129 键不变：125 A / 126 B / 127 A / 128 A / 129 A（`.text.md` L1093 答案行重验；与核心 fix5 一致）。
- D1/D2/L1 在位未动（fix4 已核，`expl.py:133` box_senat、`:297` n_fill5f、`:316` n_gp3；本次 freeze pre→post 仅 p8 变化，D1/D2/L1 所在页无增减）。

## 六、8 卡目检（新渲染 `cards/*.png`，14:12）

- P1–P7：SVG 与 fix4 态逐字节相同（freeze baseline p1–p7 哈希与 fix4 一致），卡面由同一 SVG 重渲，未重看。
- P8：T1 新句完整无溢出——C 节阅读短文 `…ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël. Le soir, ils préparent les cadeaux de Noël. « Gagner, voter, s'illuminer ! » dit Monsieur Martin.…` 栏内收尾正常；T2 新句完整无溢出——MODÈLE 框 `…on présentait les candidates de Miss France et les équipes du derby.…` 完整；Q117 `C. jeudi 26`、Q118 Téléthon 通用定义、Q125–129 题面与答案区键（125 A / 126 B / 127 A / 128 A / 129 A）在位；答案区密集但清晰，无溢出；Atget 照片正常。

## 七、收尾

- 本日志 + `WEEKLY-KIT.md` §一（范文 97→96 词）、§四（新三产物 SHA/大小、p8 新 SVG 哈希、文字层字节数、`.text.md` 新 SHA/大小、freeze diff 新计数）及 §五（本条同步记录）已更新。
- 锁释放：2026-12-05T14:20:39Z；释放前读 `owner.txt` 校验为本人 token 后只删 `owner.txt`（不碰共享目录）。
- 同步 ≠ 定稿：定稿须另派 round5 校对员从头全量重校零问题后裁定。

---

# SYNC-LOG — 2026-w50-fr-nl 同步核心 fix4（F7 + F8）

- **同步员**：fr-sync-D（D 组接续）；任务时间：2026-12-05 04:07–04:17 UTC（取锁 04:07:30–04:10:32，渲染与门禁 04:10–04:13，日志与 KIT 更新 04:17 前）。
- **依据**：父线同步任务；核心 fix4（`core-fr/FIX4-LOG.md`，F7 `content56.py:103`、F8 `content12.py:171`）；核心 fix3（Q117 `content8.py:101`，此前 Q117 同步时已带入）；SOP 本地版（`SOP.md`，开工已读全文，commit 1462daca）。VOL 7。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-sync-D/`（本轮复用前任留下的 `take-lock.sh` / `build_edition.sh` / `gates_edition.sh` / `verify_fix.py` / `pre-sync/` SVG 快照 / `presync-sha256.txt`；前任 12-02 22:25 曾启动本版构建，`run.py` rc=0 后 `render.py` 中断，本轮整轮重跑）。
- **本日志不宣布定稿**：同步完不等于定稿，须另派 round3 独立校对从头全量重校（SOP §8.4）。

## 一、同步前源码核验（动手前先查：三项均已在位，源码一行未改）

本版源码在接手时**已经是同步后状态**：`content12.py` / `content56.py` 的 mtime 均为 2026-12-02 18:50:24 UTC（四版同秒），即一次覆盖全部 11 个 fr 扩散版的批量操作已把 F7/F8 写进源码；上一任的 `presync-sha256.txt`（快照时）仍记旧 SHA（`content12.py 6c391b14…`、`content56.py aeddde46…`），与现值不符——此为批量同步所致，非快照错误。本轮核验后确认无需再改源码，只做重渲染 + 全部门禁 + 五层核验。

| # | 文件 | 同步前源码状态 | 核验 |
|---|---|---|---|
| Q117 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. jeudi 26`，已正确；`mercredi 26` 全版 0 处 | Q117 同步时已带入核心 fix3；此后核心 `content8.py` 又改了 :115/:193 两处（C 节阅读短文与范文各一句），与本版不同——不属 fix4 范围，本轮未动，留待父线另行裁决同步；Q119（:103，`C. jeudi 26`）本已正确，未动；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），未动 |
| F7 | `content56.py:103`（P6 首段） | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` | 与核心逐字相同；与 core-fr 的 diff 仅 1 处既有 fanout 字号补丁（`e6.head(head_lire)` 25→23，见 KIT §五），F7 行本身逐字一致 |
| F8 | `content12.py:171`（P2 圣诞段末句） | `…Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` | `content12.py` 与 core-fr **逐字节相同**（SHA `46ce5357…97221`） |
| 讲解层 | `expl.py` | 无 F7/F8 两句的对应译文（grep `471` / `Cofidis` / `rétablie` / `refusée par` / `suspension` 0 处），故未动 | F7/F8 句均为法语核心层原文；荷兰语讲解层无须改述 |

- 接手时 SHA：`content12.py 46ce5357…97221`（= core）、`content56.py d2034cf9…54ee`、`content8.py 244c35e8…6d1`、`expl.py 1bbb57cc…`（与 `presync-sha256.txt` 一致，未变）。
- `run.py` 全程 rc=0 即已通过源码解析与构建。

## 二、同步前产物核验（Q117 同步态，见本日志下半部 §三）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-nl.pdf`（8 页） | `b9f56c82c2ccd1cf734e94a702d08722b5b4b16750fc098e5f526dfcd5ccb2cf` | 11,028,112 B |
| web `La-Lucerna-VOL7-fr-nl-web.pdf`（8 页） | `74d61c4b54a9949cf302e78f2abf2a2aeb4189a5f2b0d6dad787c33511c5bbe9` | 1,129,397 B |
| `.text.md` `2026-w50-fr-nl.text.md` | `3bc1781ac6f50c052b4fe985fd3203f6d2ddebdb0d0b55c3e4e55aae032eab5e` | 50,590 B |

- 预同步 `.text.md` L211 仍为旧 F8（`environ 471,60 euros.`）、L683 仍为旧 F7（`rétablie par le Sénat, refusée par les députés.`），与旧 PDF 一致——产物过期，待重渲染。

## 三、构建（锁内串行；一次通过）

- 锁：`render.lock.d/owner.txt`，token `fr-sync-D 2026-12-05T04:07:30Z pid-13059`（前台 5 秒紧轮询，attempt 41 取到 04:10:32Z；此前持锁 `it-en-fix1-2026-12-05T01:59:14Z` → `en-sync-C-ko-2026-12-05T04:07:59Z` 均为活锁，未动他人锁；20 分钟 cap 未触发）。内存门：构建前可用 1,479 MB（≥500）。
- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=1994.6）。零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。
- `render.py` rc=0（8 卡全出，print PDF 11,028,185 B）。
- `webpdf.py` rc=0 → web PDF 1,129,476 B（50,917 text bytes）。
- `.text.md` 重导 rc=0，diff 恰 2 行（L211 F8、L683 F7），与 fr-ja/fr-ko fix4 完全一致。
- 同步后三产物：

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-nl.pdf`（8 页） | `3824d3ca98addd00c9809876dfbeb7a41e6120fabec7c109a509c6610497e13b` | 11,028,185 B |
| web `La-Lucerna-VOL7-fr-nl-web.pdf`（8 页） | `ac10d74687c04b88ee0a49ed4c95d393c609435eed90e207025611dae6d4ad12` | 1,129,476 B |
| `.text.md` `2026-w50-fr-nl.text.md` | `55e8aeea7f830d8e88f8ee899f09b9cafb3d3e0ce3abc781df6aaabe7ab1cac6` | 50,631 B |

## 四、全部门禁（全绿；`gates_edition.sh nl`，04:12:58–04:13:32Z）

- freeze baseline：**8/8** SVG 字节一致（p1 `b19b4222778ec2b0`、p2 `1d2ab43a1528b26d`、p3 `6f6e78fb4765f199`、p4 `79cb308f1be53e70`、p5 `d49ce813bbb0e949`、p6 `c979a6427f86fce6`、p7 `b4709cdb50c522ae`、p8 `473651b3787d141b`）；shipped core SVG 未被改写。
- freeze diff 对核心版：rc=0，新增 CJK 字符 37（全为 U+3000，与 Q117 同步态同值）；新增拉丁串 497（荷兰语讲解层，与 Q117 同值）。
- freeze diff pre-sync → post-sync：rc=0，**仅 p2/p6 变化**——p2 新增 3 串（`2026.`、`baromètre Cofidis / CSA de novembre`、`cadeaux, c'est 340 euros, selon le`）、移除 1 串（`cadeaux, c'est environ 471,60 euros.`）；p6 新增 1 串（`de 2023, annulée par le Sénat, défendue`）、移除 1 串（`de 2023, rétablie par le Sénat, refusée`）；CJK 新增 0；其余 6 页零增减。
- freeze audit v2（`audit_freeze_diff.py nl`）：326 frozen literals，changed 0；new digit tokens []；**AUDIT: PASS**（见 `audit-nl.log`）。
- p8 extract：印出注记集 121/150（parse: joined）；p8 compare 对核心版：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[150]，与同步前及 fr-ja/fr-ko fix4 一致）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：40 titles、284 body lines，**0 DEFECT**、0 OBSERVE、0 marginal。
- spill：33 boxes、118 candidates，**0 SPILL**（118 OBSERVE，均非溢出；候选数 117→118，系 F8 句变长新增 1 条，首条仍为 `[observe] 'que lui.'`，与旧版同）。
- sweep（right>1890 或 y>2690）：**0 flags**。
- print/web 文字层：`pdftotext -layout` 各 105,078 字节，**逐字节一致**；无 layout 各 50,917 字节，**逐字节一致**（旧 50,876 B，+41 B 与两句改动一致）。
- P8 最小字号（PyMuPDF）：print/web 均为 **10.88pt**（min 10.88，低于 9.75 者 0；≥9.75pt 下限，未达 11.25pt 目标值，属 SOP §1.1 第 4 步让步，同前轮 Q117 的 10.875pt）。
- TO-FILL 扫查：`.text.md` 中 0 处。

## 五、五层核验 Q117 / F7 / F8（`verify_fix.py nl`）

| 检查 | 源码 | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| Q117 旧 `mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| Q117 新 `jeudi 26` | 4 | 4 | 4 | 4 | 4 |
| Q117 `C. jeudi 26` | 2 | 2 | 2 | 2 | 2 |
| Q117 旧 `C. mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| F7 旧 `rétablie par le Sénat` | 0 | 0 | 0 | 0 | 0 |
| F7 新 `annulée par le Sénat` | 0* | 1 | 1 | 1 | 1 |
| F7 新 `défendue par les députés` | 0* | 1 | 0† | 0† | 1 |
| F7 旧 `refusée par les députés` | 0 | 0 | 0 | 0 | 0 |
| F8 旧 `471,60` | 0 | 0 | 0 | 0 | 0 |
| F8 新 `340 euros, selon le baromètre Cofidis / CSA de novembre 2026` | 1 | 1 | 0† | 0† | 1 |
| Q119 A `mercredi 18`（未动） | 1 | 1 | 1 | 1 | 1 |
| Q58 `Le Mans – Lille 2-1`（未动，已裁定正确） | 1 | 1 | 0† | 0† | 1 |

- \* 源码层 F7 两串计 0 是 `verify_fix.py` 的 `norm()` 伪影：它先对拼接源码做 `<[^>]+>` stripping，跨文件吞掉了 `content56.py` 的 F7 行；直接对 `content56.py` 计数为 `annulée par le Sénat` 1、`défendue par les députés` 1。SVG/print/web/`.text.md` 四层均为 1（除 † 项外），源码本身无问题。
- † print/web 层整串计 0 是行末换行 + `-layout` 栏间交错所致，非缺失：F7 在 print/web 中拆为 `…annulée par le Sénat, défendue` + 次行 `par les députés.`（与 fr-ja/fr-ko fix4 同一现象）；F8 拆为 `cadeaux, c'est 340 euros, selon le` + `baromètre Cofidis / CSA de novembre`（中间隔入 `LA SEMAINE EN CHIFFRES` 栏头行）；Q58 `Le Mans –` 与 `Lille 2-1` 分处两行，中间隔入他栏行。各片段均已逐项核对在位。
- 旧串扫查（`mercredi 26` / `471,60` / `rétablie par le Sénat`）在版目录 `.py` / `.svg` / `.md` 中命中 3 个文件，均为历史记录中的提及（本 SYNC-LOG 下半部 Q117 记录、`WEEKLY-KIT.md` §五同步记录、校对记录），非现行内容；现行产物 0 残留。
- D1/D2/L1 在位未动（Q117 同步时已核，`expl.py:133` box_senat、`:297` n_fill5f、`:316` n_gp3；本次 freeze pre→post 仅 p2/p6 变化，D1/D2/L1 所在页无增减）。

## 六、8 卡目检（新渲染 `cards/*.png`，04:11）

- P1：干净，无溢出/重叠；`jeudi 26 novembre` 导读在位。
- P2：F8 新句完整无溢出——`Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` 栏内收尾正常；其余栏、图注、练习区干净。
- P3：干净，无溢出/重叠。
- P4：干净；Q58 赛果表 `Le Mans – Lille 2-1, le promu continue de surprendre` 与辩论框 `sa victoire contre Lille` 在位无改动。
- P5：干净，无溢出/重叠。
- P6：F7 新句完整无重叠——`…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` 首段收尾正常；日程表、练习区干净。
- P7：干净，无溢出/重叠。
- P8：Q117 `C. jeudi 26`、Q119 `C. jeudi 26` / A `mercredi 18` 在位；答案区 `117. B (Finale zondag 29)`、`119. C (De CMP mislukt donderdag 26)` 在位；答案区密集但清晰，无溢出；Atget 照片正常。

## 七、收尾

- 本日志 + `WEEKLY-KIT.md` §四（新三产物 SHA/大小、p2/p6 新 SVG 哈希、文字层字节数、`.text.md` 新 SHA/大小、P8 最小字号）及 §五（本条同步记录）已更新。另更正 KIT §四一处旧值：p4 SVG SHA 由 `3fea5ffd…` 更正为 `79cb308f1be53e7058e2acc6487ba0da1820c66c4c32b8c3faba1ae266602689`（freeze baseline 与 Q117 同步前快照两处一致；KIT 旧值为 fanout-B 时期错记）。
- 锁释放：2026-12-05T04:19:02Z；释放前读 `owner.txt` 校验为本人 token 后只删 `owner.txt`（不碰共享目录）。
- 同步 ≠ 定稿：定稿须另派 round3 校对员从头全量重校零问题后裁定。

---

# SYNC-LOG — 2026-w50-fr-nl（按核心版 fix3 同步 Q117 干扰项 C 星期修正）

- 日期：2026-12-02 10:26–10:31 UTC（取锁 10:26:10–10:26:35，渲染与门禁 10:26–10:31；锁 10:30:15Z 释放）。
- 依据：父线同步任务；核心 core-fr fix3（2026-12-02 07:51 落袋，见 `production/2026-w50/core-fr/FIX3-LOG.md`）；SOP 本地版 commit 1462daca，§8 校对闭环为准。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-nl-sync-q117/`。
- 版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-fr-nl/`。
- 本 KIT 不宣布定稿：同步完不等于定稿，须另派 round3 全量校对（SOP §8.4）后方可重新交付。

## 0. 同步前核对（旧产物 SHA）

- **注意：WEEKLY-KIT.md §四在同步开始时仍是 Q58 同步前旧值**（印刷 `71da053082e13627d20fab9b33a3e8665aa3d64a032ee225216112f25292f5c7` / 11,028,117 字节、网页 `35b57153ad9fa89dcf30955fbacae38581445941bc985cc6e9d7d97f4058ade0`、`.text.md` `78ce00fed0c7e67170476249c90cc8e7e482c92d83ba7eeb410a3d79aa7d8397` / 50,600 字节、P8 SVG `25c505c7a686a93e49652ce01ef43023cf641501729a01fac1a34e9b105455e8`）——Q58 同步员未更新 KIT §四。**在盘旧产物与本日志原 Q58 SYNC-LOG 逐字节一致**（下表），以 SYNC-LOG 为准动手；KIT §四已随本次同步一并更新为同步后值（见 §五）。

| 产物 | 同步前（Q58 同步态，2026-12-01 22:34–22:38） |
|---|---|
| 印刷 PDF `La-Lucerna-VOL7-fr-nl.pdf`（8 页，11,028,112 字节） | `2df6e1106d49d702c7451db161e194522afd50d15f252effa16549e4fdc34475` |
| 网页 PDF `La-Lucerna-VOL7-fr-nl-web.pdf`（8 页，1,129,402 字节） | `7557c0c0ba512ffcf24f2dab7aded4ae2eaf028e9f168c318e3267810beff236` |
| `.text.md` `2026-w50-fr-nl.text.md`（50,593 字节） | `450e5d4e27ce287b2f52b402eebc7059f72bc0e36e4c668d4d8b149f50684200` |
| SVG p8 `p8-exercices.svg` | `685b51a6e877cc2c1fbf565b3acc746e410522fc5a7cf706ce4ed8086023872b` |
| SVG p1–p7 | p1 `b19b4222778ec2b0d39023da0bdef7bb97810b6ccdb9b5bb7a76b9577f4c350a`、p2 `004bde7598299f1bbbd5e17a5d5204d0a5b3d59c0e2bcca831401bec50eaa7d4`、p3 `6f6e78fb4765f199f9ca780adfae9816b5772d96da733f11e147e3a7dec78eac`、p4 `79cb308f1be53e7058e2acc6487ba0da1820c66c4c32b8c3faba1ae266602689`、p5 `d49ce813bbb0e9490add0dba4439658887306c87ca04c654835c58e9778b587f`、p6 `fc65fe302ee612bb7dc60fee187b0b40076b5354dbf944ac812708a4b3222916`、p7 `b4709cdb50c522aee22abd33b6db8328388b619c3ef61b5289ef0f374ddde0da` |

- 事实核验：`TZ='Europe/Paris' date -d 2026-11-26` → 星期四（Thursday）；2026-11-18 → 星期三；2026-11-29 → 星期日。
- Q117 题面「La finale du rugby, c'était...」，答案键 **B（dimanche 29）正确**，决赛确为 29 日。干扰项 C 原写作「mercredi 26」——26 日实为星期四，星期错配。

## 1. 改动清单（源码仅 1 行，别无他改）

| # | 文件 | 改前 | 改后 |
|---|---|---|---|
| 1 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. mercredi 26` | `... C. jeudi 26` |

- 全文：`La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26`。
- 答案键不动（仍为 B）；题面、A/B 选项、其他任何题目均不动。C 改后仍为错误答案（决赛是 29 日），仅星期正确。
- 未误改项：Q119（`n_mcq_b3`）A「mercredi 18」保留（11 月 18 日确为星期三）；Q119 C「jeudi 26」本已正确，未动。
- 与同步前 `content8.py` diff 恰好 1 行（101c101）。与核心版 `core-fr/content8.py` diff 仅剩 1 行：第 210 行 P8 keys 字号 14.5pt（本版）vs 15pt（核心）——为 KIT §五已记的 SOP §1.1 第 4 步让步，非 Q117 漂移。
- `content*.py` / `expl.py` 中 "mercredi 26" 残留 0 处；改后 `content8.py` SHA `244c35e898ca08e39f9a819db7aa09b4d7b4ea85bd2cccb47c19b239a629b6d1`。

## 2. 渲染（锁 token `fr-nl-sync-q117 2026-12-02T10:26:10Z pid-27168`）

- 取锁：前台 5 秒紧轮询，第 6 次尝试取到（10:26:35 UTC；到场时锁主为 `core-ko-fix4-20261202T101817Z-20611` 的活锁，未动他人锁）。45 分钟 cap 未触发。
- 释放：全部构建、门禁、核验、KIT 更新完成后，读 `owner.txt` 校验为本人 token 后删除（见 §六）。
- 渲染前可用内存 1,014MB（≥500MB），磁盘可用 45G。
- 构建（`render-q117.log`，解释器 `tools/venv/bin/python`）：
  - `run.py` rc=0，TOTAL 150（分版 10/15/18/18/17/18/12/42；A2 52 / B1 75 / B2 23），零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`（日志中唯一 `NOSPACE` 命中为导出器 stub 件的 `!! P7 LITTRE NOSPACE`，系 stub 下 Flow.y 固定 1000 的已知伪报；实建 P7 B1 流终 y=885.69、Littré 槽 y0=901.69，正常——与 fr-de 同述）。
  - `render.py` rc=0，8 张卡 1950×2700 + print PDF。
  - `webpdf.py` rc=0，`WROTE La-Lucerna-VOL7-fr-nl-web.pdf: 1129397 bytes, 50876 text bytes`。
  - `.text.md` 由导出器重导（`hidden_files/w50/scratch-fr/export_fr_w50.py`，`W50_BUILD_DIR`=本版目录）：rc=0，547 条目、150 题；与同步前 diff 恰好 1 行（L989 Q117）。

## 3. 同步后产物（以本节为准）

- 印刷 PDF `La-Lucerna-VOL7-fr-nl.pdf` **11,028,112 字节，8 页**，SHA-256 `b9f56c82c2ccd1cf734e94a702d08722b5b4b16750fc098e5f526dfcd5ccb2cf`。
- 网页 PDF `La-Lucerna-VOL7-fr-nl-web.pdf` **1,129,397 字节，8 页**（< 7 MB），SHA-256 `74d61c4b54a9949cf302e78f2abf2a2aeb4189a5f2b0d6dad787c33511c5bbe9`。
- `.text.md` **50,590 字节**（相对同步前 −3 字节，恰为 `mercredi` → `jeudi` 一处），SHA-256 `3bc1781ac6f50c052b4fe985fd3203f6d2ddebdb0d0b55c3e4e55aae032eab5e`。
- SVG 变化（相对同步前）：仅 p8 `685b51a6e877cc2c1fbf565b3acc746e410522fc5a7cf706ce4ed8086023872b` → `473651b3787d141b86309a644ed0fe6805d26d5d6dbe3bc8f0293bb1d1ed9b26`；p1/p2/p3/p4/p5/p6/p7 逐字节未变。

## 4. Q117 五层核验（`verify_q117.py`，归一化计数：SVG 去标签合空白；日志 `verify-q117.log`）

| 串 | 源码（全部 .py） | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| `mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `jeudi 26`（新） | 4（`content8.py` Q117 C + Q119 C；`content12.py` ×2「jeudi 26 novembre」） | 4（p1 2 + p8 2） | 4 | 4 | 4（L41、L105、L989、L993） |
| `C. jeudi 26` | 2（Q117 C + Q119 C） | 2（p8） | 2 | 2 | 2 |
| `C. mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `La finale du rugby`（题干首） | 2 | 2 | 2 | 2 | 2 |
| `mercredi 18`（Q119 A，未动） | 1 | 1（p8） | 1 | 1 | 1 |
| `dimanche 29`（Q117 B，答案） | 1 | 1（p8） | 1 | 1 | 1 |
| 答案键 `117. B (Finale zondag 29)` | —（`expl.py` 只存注记 `Finale zondag 29`，题号由构建生成） | 1 | 1 | 1 | 1 |
| 答案键 `119. C (De CMP mislukt donderdag 26)` | —（同上） | 1 | 1 | 1 | 1 |

- 注：Q117 题干整串在 SVG/print/web 文字层中因折行分为两行（`... A. dimanche 22` / `B. dimanche 29　C. jeudi 26`），故整串计数为 0；各片段均在位，`C. jeudi 26` 计数如上（与 fr-es 同类现象）。
- 版目录内 `mercredi 26` 在产品层与校对记录中 0 命中（`proofread-round*.md` 未引述旧题干，无历史残留；与 fr-en/fr-es 不同）。仅有的命中在本 SYNC-LOG 与 KIT §五的改动记录中——引述改前写法以说明本次改动，非产品层残留。
- D1/D2/L1 在位未动（`expl.py:133` box_senat、`:297` n_fill5f、`:316` n_gp3）：
  - D1 `De tekst gaat naar de gemengde commissie.`——源码 1、p6 SVG（归一化）1、print/web（plain）各 1、`.text.md` 1；`-layout` 为 0 系分栏排版跨行断开所致（与 fr-de 同述）。
  - D2 `Naar het Futuroscope gaan`——源码 1、p8 SVG（归一化）1、print/web（plain）各 1、`.text.md` 1；`-layout` 为 0 同上。
  - L1 `vier infinitieven: choisir`——源码 1（`expl.py:316`，第 99 题键注记，按 PRINT_NOTES 未印入 P8，与核心版一致）；P7 语法点以荷兰语印为「*Grammaticapunt: vier werkwoorden in de infinitief — gagner, voter, s'illuminer, choisir.*」（`.text.md` 行 899），故 `vier infinitieven: choisir` 全串不印在 P7/P8/print/web，此为设计，非缺失。旧串 `Naar de film gaan` / `vier tijden: choisir` 五层全 0。
  - g6 合法行 `de tekst gaat terug naar de Kamer`（`expl.py:47`，另一语境，未改动）——源码 1、print/web 各 1、`.text.md` 1。
- print/web 文字层：`pdftotext`（plain）各 50,876 字节逐字节一致；`-layout` 各 104,910 字节逐字节一致（`cmp` 通过；同步后两版互比 0 行差异）。
- 同步前后变化证据：`.text.md` diff 恰 1 行（L989）；freeze diff 同步前→同步后 p1–p7 每页 +0/−0、p8 仅 +1/−1 字符串（恰为一处换词），新增 CJK 0；SVG 仅 p8 变化（见 §三）。（同步前 print PDF 文字层未单独存快照，故未做印/网前后逐行 diff；以上三项已锁定恰一处变化。）

## 5. 门禁（`run_gates_q117.py`，RC=0，全绿；日志 `gates-q117.log`、JSON `gates-q117.json`）

- freeze baseline **8/8**（逐页 OK；核心 SVG 未被改动，core integrity OK）。
- freeze diff 对核心版：新增 CJK **37** 个（仅 U+3000，与 Q58 同步态同值）；新增拉丁字符串 **497**（荷兰语讲解层，fan-out 设计；与 Q58 同值）。
- p8 extract 121/150（parse: joined）；p8 compare **CLEAN**，missing=[] extra_count=0 keydiff=[150]（Q150 开放题，预期内）。
- occlusion **0 flags**（自检 6 类阳性对照全触发，干净对照静默）。
- print/web 文字层逐字节一致，pdftotext 各 **50,876 字节**，`-layout` 各 **104,910 字节**，equal=True。
- P8 keys-zone 最小字号 **10.875pt**（print/web 均同；≥9.75pt 下限，未达 11.25pt 目标值，属 SOP §1.1 第 4 步让步，同前轮；P8 keys 字号 14.5pt）。
- TO-FILL 0/0/0/0；VOL.8 16 处。
- boxtitle：40 titles，284 body lines，**0 DEFECT / 0 OBSERVE / 0 marginal**。
- spill_sweep：33 boxes，117 candidates，**0 SPILL**（117 OBSERVE）。
- 栏头出框扫查（`sweep_fr_nl_q117.py`，right>1890 或 y>2690）：**0 flags**。
- P8 卡面目检（`q117-crop.png` / `q119-crop.png`）：Q117 题干 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26` 完整、无溢出、无重叠；Q118 亦完整；Q119 `... A. lundi 16　B. mercredi 18　C. jeudi 26` 未动；答案区 `117. B (Finale zondag 29)`、`119. C (De CMP mislukt donderdag 26)` 在位，答案键 B 不动。p1–p7 SVG 与同步前逐字节相同，卡面由同一 SVG 重渲，未重看（改动只在 p8）。

## 6. 未做与锁释放

- 未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`、未改核心、未碰其他周、未手改 `index.json`、未发 Discord。
- 未 import 任何 content*.py（构建只用本版 run.py/render.py + tools/webpdf.py + 导出器 stub）。
- 锁释放：2026-12-02T10:30:15Z；释放前读 `owner.txt` 校验为本人 token `fr-nl-sync-q117 2026-12-02T10:26:10Z pid-27168` 后删除。
- 清理：`freeze-baseline/` 构建副本（25M，可复现）已于门禁通过后删除；`svg-before/`（同步前 SVG 快照）与 `text-before.md` 保留。
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P8 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小、P8 最小字号）与 §五（Q117 同步记录；并注明 §四此前漏更新 Q58）。

## 7. 工作记录

- 本目录：`sha-before.txt`、`svg-sha-before.txt`、`text-before.md`、`content8.py.before`、`svg-before/`、`take-lock.sh`、`take-lock.log`、`lock-token.txt`、`render-q117.sh`、`render-q117.log`、`run-q117.log`、`render-py-q117.log`、`webpdf-q117.log`、`export-q117.log`、`text-q117.md`、`text-old.md`、`text-diff-q117.txt`、`sha-after.txt`、`svg-sha-after.txt`、`run_gates_q117.py`、`gates-q117.log`、`gates-q117.json`、`freeze-diff-q117.json`、`freeze-diff-pre-post.json`、`freeze-baseline-q117.json`、`p8-extract-q117.json`、`p8-compare-q117.json`、`occlusion-q117.json`、`2026-w50-fr-nl.json`（boxtitle/spill 输出）、`sweep_fr_nl_q117.py`、`sweep-q117.log`、`verify_q117.py`、`verify-q117.log`、`print-q117.txt` / `web-q117.txt` / `print-q117-layout.txt` / `web-q117-layout.txt`、`q117-crop.png`、`q119-crop.png`、`work-log.md`。
- 同步完不等于定稿：须另派 round3 全量校对（SOP §8.4）后方可重新交付。

## 8. 此前同步（Q58，2026-12-01 22:34–22:38，第 2 次重派）

按核心版 round4 定稿、协调员 14:22 裁决，Q58 三处由 Marseille 改回 Lille（P4 辩论框 `sa victoire à Marseille` → `sa victoire contre Lille`、Q58 题干 `Marseille a perdu contre ___ , le promu.` → `Lille a perdu contre ___ , le promu.`、P8 注记 `Le Mans win at Marseille` → `Le Mans beat Lille`）；同步后产物 print 11,028,112 字节 `2df6e1106d49d702c7451db161e194522afd50d15f252effa16549e4fdc34475`、web 1,129,402 字节 `7557c0c0ba512ffcf24f2dab7aded4ae2eaf028e9f168c318e3267810beff236`、`.text.md` 50,593 字节 `450e5d4e27ce287b2f52b402eebc7059f72bc0e36e4c668d4d8b149f50684200`、P8 SVG `685b51a6e877cc2c1fbf565b3acc746e410522fc5a7cf706ce4ed8086023872b`。门禁全绿（freeze 8/8、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0、spill 0、文字层一致、P8 10.875pt）。
