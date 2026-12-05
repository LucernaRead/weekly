# SYNC-LOG — 2026-w50-fr-ja 同步核心 fix4（F7 + F8）与 Q117 复核

- **同步员**：fr-sync-D；任务时间：2026-12-02 16:34–16:56 EST（21:34–21:56 UTC）。
- **依据**：父线同步任务；核心 fix4（`core-fr/FIX4-LOG.md`，2026-12-02 16:13 UTC 落袋：F7 `content56.py:103`、F8 `content12.py:171`）；核心 fix3（Q117 `content8.py:101`，此前 fanout 时已带入）；SOP 本地版（`SOP.md`，开工已读全文）。VOL 7。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-sync-D/`（本轮 `take-lock.sh` / `build_edition.sh` / `gates_edition.sh` / `verify_fix.py` / `pre-sync/` SVG 快照 / `presync-sha256.txt`；上一任 fr-sync-D 员留下的脚本与快照，本轮复用；上一任只做了锁轮询至 19:26 UTC、未构建）。
- **本日志不宣布定稿**：同步完不等于定稿，须另派 round5 独立校对从头全量重校（SOP §8.4）。

## 一、同步前源码核验（动手前先查：三项均已在位，源码一行未改）

本版源码在接手时**已经是同步后状态**：`content12.py` / `content56.py` 的 mtime 均为 2026-12-02 18:50:24 UTC（四版同秒；fr-en/es/it/de 为同日 18:50:54、fr-pt 18:36:33、fr-ru 18:37:14、fr-zh-tw 18:58:31），即一次覆盖全部 11 个 fr 扩散版的批量操作在上一任取锁（18:52:03Z）之前已把 F7/F8 写进源码；上一任的 `presync-sha256.txt`（快照时）仍记旧 SHA（`content12.py cd5cae50…`、`content56.py 704dde5f…`），与现值不符——此为批量同步所致，非快照错误。本轮核验后确认无需再改源码，只做重渲染 + 全部门禁 + 五层核验。

| # | 文件 | 同步前源码状态 | 核验 |
|---|---|---|---|
| Q117 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. jeudi 26`，已正确；`mercredi 26` 全版 0 处 | fanout 时已带入核心 fix3；SHA `9c32961c…086c4` 与 core-fr `content8.py` **逐字节相同**；答案键 B（`dimanche 29`）不动；Q119（:103，`C. jeudi 26`）本已正确，未动；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），未动 |
| F7 | `content56.py:103`（P6 首段） | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` | 与核心逐字相同；与 core-fr 的 diff 仅 2 处既有 fanout 字号补丁（`e6.head(head_lire)` 25→22、`g.head(head_opinion)` 25→20，见 KIT §三），F7 行本身逐字一致 |
| F8 | `content12.py:171`（P2 圣诞段末句） | `…Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` | 与核心逐字相同；与 core-fr 的 diff 仅 1 处既有 fanout 字号补丁（`f2.head(head_budget3)` 23→20），F8 行本身逐字一致 |
| 讲解层 | `expl.py` | 无 F7/F8 两句的对应译文（grep `471` / `Cofidis` / `rétablie` / `refusée par` / `suspension` 0 处），故未动 | F7/F8 句均为法语核心层原文；日语讲解层无须改述 |

- 改后（即接手时）SHA：`content12.py 0ed92f06…42223`、`content56.py 74d0c02e…f3e1`、`content8.py 9c32961c…086c4`（= core）、`expl.py 06ff376a…63c3e`（与 `presync-sha256.txt` 一致，未变）。
- `run.py` 全程 rc=0 即已通过源码解析与构建；`content12.py` / `content56.py` 与 core-fr 的 diff 除上述字号补丁外为 0 行。

## 二、同步前产物核验（与 KIT §四一致，已核对再动手）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-ja.pdf`（8 页） | `8ed757b084158a5e956ac8c4dd98a92d05bdfd2f2fb09f16366c13f13ce58802` | 16,653,037 B |
| web `La-Lucerna-VOL7-fr-ja-web.pdf`（8 页） | `843d39d9d1892253cb8a6bc7690079454d4e9da16d68a69b051ae590663ab4f2` | 1,581,973 B |
| `.text.md` `2026-w50-fr-ja.text.md` | `5043fbd8c45f7e2330f8d2e990cce8b84d91e39fe5f953452441f3a174b68123` | 51,856 B |
| SVG p2 `p2-vie.svg`（预同步快照） | `7ade78f0bc38b48e876c39dc0c2bd42cc3583cd7bf1ba192bdf1b21cad0ae13c` | — |
| SVG p6 `p6-politique.svg`（预同步快照） | `ceda29caff2389431ae167e9077c7d48d861f7085d05e4c2de2779346ae6da4e` | — |
| SVG p8 `p8-exercices.svg`（预同步快照） | `b04198016a32748b38ee63a851d14ac4375e053c73daa748090d174c3aec23f7` | — |

- 上述与 `WEEKLY-KIT.md` §四逐字节相符（见 `presync-sha256.txt`；其余 5 张 SVG SHA 亦与 KIT 一致）。
- 预同步 `.text.md` L211 仍为旧 F8（`environ 471,60 euros.`）、L683 仍为旧 F7（`rétablie par le Sénat, refusée par les députés.`），与旧 PDF 一致——产物过期，待重渲染。

## 三、构建（锁内串行；EDQUOT 中断一次，等 3 分钟后重跑通过）

- 锁：`render.lock.d/owner.txt`，token `fr-sync-D 2026-12-02T21:34:28Z pid-4044`（`take-lock.sh` noclobber 原子创建，attempt 3 取到；此前持锁 `ja-it-fix1-2 2026-12-02T21:32:14Z pid-2466` 21:34:35Z 释放）。内存门：构建前可用 1,476 MB（≥500）。
- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=2038.0）。零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。P2 特写流终值 y=1488/1540——F8 新句多约 1 行，仍在限内。
- `render.py` **首次 rc=1**：写 `cards/p6-politique.png` 时 `CAIRO_STATUS_WRITE_ERROR`，同时 `tee build-ja.log` 报 `Disk quota exceeded`（EDQUOT；当时 df 107G/150G，配额线 ~105G 已用）。已按任务要求等 3 分钟后重跑 `render.py`（不硬锤），**重跑 rc=0**：8 卡全出，print PDF 16,653,112 B。首次失败不影响 SVG（`run.py` 已成）与 web PDF（首次 `webpdf.py` rc=0，由新 SVG 生成）。
- `webpdf.py` rc=0 → web PDF 1,582,037 B（52,383 text bytes）。
- `.text.md` 重导 rc=0，diff 恰 2 行（L211 F8、L683 F7），与 fr-pt fix4 完全一致。
- 同步后三产物：

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-ja.pdf`（8 页） | `ef0087a13b65aa5cee48f806fa64bd6e3856cfc5a8dfff0df8c45e120821cff9` | 16,653,112 B |
| web `La-Lucerna-VOL7-fr-ja-web.pdf`（8 页） | `052c9ebf292d3a5b027276a30861421861f9752a8ef7a2827b5a3c5a2989da32` | 1,582,037 B |
| `.text.md` `2026-w50-fr-ja.text.md` | `bc1146fc5b57659918ef828efd8a2f939280ce617591f22687549ad520b93d8c` | 51,897 B |

## 四、全部门禁（全绿；`gates_edition.sh ja`，21:42:59–21:44:03Z）

- freeze baseline：**8/8** SVG 字节一致（p1 `75661edc165c6174`、p2 `d3048aed069756d5`、p3 `df3913e940fcd77e`、p4 `db72ed89c1aa799b`、p5 `c628fb2d3a17c2d8`、p6 `e168f6cc5b98a92e`、p7 `29f18a0fafe5da5c`、p8 `b04198016a32748b`）；shipped core SVG 未被改写。
- freeze diff 对核心版：rc=0，新增 CJK 字符 3,577（均为日语讲解层，与同步前相同，F7/F8 为纯拉丁词改动）；新增拉丁串 294（讲解层）。
- freeze diff pre-sync → post-sync：rc=0，**仅 p2/p6 变化**——p2 新增 3 串（`2026.`、`baromètre Cofidis / CSA de novembre`、`cadeaux, c'est 340 euros, selon le`）、移除 1 串（`cadeaux, c'est environ 471,60 euros.`）；p6 新增 1 串（`de 2023, annulée par le Sénat, défendue`）、移除 1 串（`de 2023, rétablie par le Sénat, refusée`）；CJK 新增 0；其余 6 页零增减。
- p8 extract：印出注记集 121/150（parse: joined）；p8 compare 对核心版：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[150]，与同步前及 fr-pt fix4 一致）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：41 titles、403 body lines，**0 DEFECT**、0 OBSERVE、0 marginal。
- spill：33 boxes、129 candidates，**0 SPILL**（129 OBSERVE，均非溢出；候选数 127→129，系 F8 句变长新增 2 条，首条仍为 `[observe] 'que lui.'`，与旧版同）。
- sweep（right>1890 或 y>2690）：**0 flags**。
- print/web 文字层：`pdftotext -layout` 各 106,856 字节，**逐字节一致**；无 layout 各 52,383 字节，**逐字节一致**（旧 52,341 B，+42 B 与两句改动一致）。
- P8 最小字号（PyMuPDF）：print/web 均为 **11.25pt**（min 11.25，低于 11.25 者 0，低于 9.75 者 0；达 SOP §1.1 目标）。
- TO-FILL 扫查：`.text.md` 中 0 处。

## 五、五层核验 Q117 / F7 / F8（`verify_fix.py ja`）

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
| Q58 `Le Mans – Lille 2-1`（未动，已裁定正确） | 1 | 0† | 0† | 0† | 1 |

- \* 源码层 F7 两串计 0 是 `verify_fix.py` 的 `norm()` 伪影：它先对拼接源码做 `<[^>]+>` stripping，跨文件吞掉了 `content56.py` 的 F7 行；直接对 `content56.py` 计数为 `annulée par le Sénat` 1、`défendue par les députés` 1（NFC 已核）。SVG/print/web/`.text.md` 四层均为 1（除 † 项外），源码本身无问题。
- † print/web 层整串计 0 是行末换行 + `-layout` 栏间交错所致，非缺失：F7 在 print/web 中拆为 `…annulée par le Sénat, défendue` + 次行 `par les députés.`（与 fr-pt fix4 同一现象）；F8 拆为 L141 `cadeaux, c'est 340 euros, selon le` + L143 `baromètre Cofidis / CSA de novembre`（中间隔入 `LA SEMAINE EN CHIFFRES` 栏头行）；Q58 `Le Mans –` 与 `Lille 2-1` 分处 L374/L376，中间隔入他栏行。各片段均已逐项核对在位。
- 旧串扫查（`mercredi 26` / `471,60` / `rétablie par le Sénat`）在版目录 `.py` / `.svg` / `.md` 中命中 3 个文件，均为历史记录中的提及（`WEEKLY-KIT.md` §五 sync-Q117 记录、`proofread-round3.md` §Q117C、`proofread-round4.md` 五层表），非现行内容；现行产物 0 残留。

## 六、8 卡目检（新渲染 `cards/*.png`，21:41–21:42）

- P1：干净，无溢出/重叠；`jeudi 26 novembre` 导读在位。
- P2：F8 新句完整无溢出——`Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` 栏内收尾正常；其余栏、图注、练习区干净。
- P3：干净，无溢出/重叠。
- P4：干净；Q58 赛果表 `Le Mans – Lille 2-1, le promu continue de surprendre` 与辩论框 `sa victoire contre Lille` 在位无改动。
- P5：干净，无溢出/重叠。
- P6：F7 新句完整无重叠——`…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` 首段收尾正常；日程表、练习区干净。
- P7：干净，无溢出/重叠。
- P8：Q117 `C. jeudi 26`、Q119 `C. jeudi 26` / A `mercredi 18` 在位；答案区密集但清晰，无溢出；Atget 照片正常。

## 七、收尾

- 本日志 + `WEEKLY-KIT.md` §四（新三产物 SHA/大小、P8 新 SVG 哈希、文字层字节数、`.text.md` 新 SHA/大小）及 §五（本条同步记录）已更新。
- 锁释放：释放前读 `owner.txt` 校验为本人 token 后只删 `owner.txt`（不碰共享目录）。
- 同步 ≠ 定稿：定稿须另派 round5 校对员从头全量重校零问题后裁定。

## 八、接续员复核（2026-12-05 01:10 UTC，D 组接续）
- audit_freeze_diff v2（`scratch-fr-sync-D/audit_freeze_diff.py`，自 C 组复制）：326 frozen literals，changed 0；new digit tokens []；AUDIT: PASS（见 `audit-ja.log`）。
- verify_fix.py 五层重跑：旧串全 0，新串在位（F7/F8/P8 层拆行伪影已在 §五注记）；三产物 SHA 与本日志 §四记录一致，未变动。
- 目检复核：P1/P2/P6/P8 新渲染卡片逐张看过——P2 F8 新句、P6 F7 新句完整无溢出；P1 `jeudi 26 novembre`、P8 Q117 `C. jeudi 26` / Q119 在位；无重叠/溢出。

## 九、fix5 同步记录（2026-12-05，fr-sync-E2 续做员；同步 ≠ 定稿，须另派 round5 全量重校）

- **同步员**：fr-sync-E2（Sync-C 续做）；任务时间：2026-12-05 07:03–07:15 UTC。
- **依据**：父线续做任务；核心 fix5（`core-fr/FIX5-LOG.md`：T1 `content8.py:115` 阅读短文下午句 `donnent au Téléthon` → `achètent des lumignons au marché de Noël`；T2 `:193` 写作范文晨句 `des bénévoles vendaient des gâteaux… J'ai donné au 36 37` → `on présentait les candidates de Miss France et les équipes du derby`；Q125–129 键 A/B/A/A/A 不变）；审计报告 `hidden_files/w50/scratch-fr-sync-audit/audit-report.md` §2 fr-ja 节；SOP 本地版全文已读。VOL 7。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-sync-E-C/`（本轮 `take-lock-goals.sh` / `release-lock-goals.sh` / `build_sync_goals.sh` / `gates_sync.sh` / `verify_fix5.py` / `sha-after-ja.txt` / `build-ja.log` / `gates-ja.log` / `probe-cjk-ja.log`）。**锁协议更正**：前任 Sync-C 脚本（`take-lock.sh` / `build_sync.sh` / `release-lock.sh`）指向 `weekly-git/tools/render.lock.d`；按本次父线任务，唯一锁为 `hidden_files/w50/render.lock.d`，本轮改用新脚本取/放该锁，绝未查/取旧锁路径。
- **本日志不宣布定稿**：同步完不等于定稿，须另派 round5 独立校对从头全量重校（SOP §8.4）；盘上校对轮次：round1–round4 在盘，下一轮为 round5。

### 一、同步前源码核验（动手前先查：两处新句均已在位，源码一行未改）

| # | 文件 | 同步前源码状态 | 核验 |
|---|---|---|---|
| T1 | `content8.py:115`（C 阅读短文下午句） | `…ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël.…` | 新串 1 处；旧串 `donnent au Téléthon` 0 处；mtime 2026-12-05 04:53:33 UTC（前任 Sync-C 改完） |
| T2 | `content8.py:193`（H 写作范文晨句） | `…Le matin, j'ai regardé la télévision : on présentait les candidates de Miss France et les équipes du derby.…` | 新串 1 处；旧串 `J'ai donné au 36 37` / `vendaient des gâteaux` 各 0 处 |
| 讲解层 | `expl.py` | T1/T2 两句为法语核心层原文，无对应日语译文要改 | 未动 |

- 前任中断状态（审计报告 §2 fr-ja 节复核一致）：前任 04:56:14 取锁、04:56:16 启动渲染、04:56:36 释放锁（仅持锁 22 秒），`build-ja.log` 止于 `--- run.py ---` 之后无输出；SVG 与 pre-render 快照逐字节相同（p8 `b0419801…` 未变）。本轮从 `run.py` 重跑完整渲染（见 §三）。

### 二、同步前产物核验（与审计报告一致，已核对再动手）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-ja.pdf`（8 页） | `ef0087a13b65aa5cee48f806fa64bd6e3856cfc5a8dfff0df8c45e120821cff9` | 16,653,112 B |
| web `La-Lucerna-VOL7-fr-ja-web.pdf`（8 页） | `aa6cb6d5f72dd8ddaa3d39cbc2b18076587833299a1926b5f421fbb7dddbfa1c` | 1,582,040 B |
| `.text.md` `2026-w50-fr-ja.text.md` | `bc1146fc5b57659918ef828efd8a2f939280ce617591f22687549ad520b93d8c` | 51,897 B |

- 上述为 Q63 fix 态（KIT §四旧值）；print/web 文字层与 `.text.md` 仍含旧句 3 处，产物过期，待重渲染。

### 三、构建（锁内串行；前任中断后从 run.py 重跑，BUILD_RC=0）

- 锁：`hidden_files/w50/render.lock.d/owner.txt`，token `fr-sync-E2-ja-2026-12-05T07:04:00Z-pid15091`（`take-lock-goals.sh` noclobber 原子创建，attempt 84、等 85 秒取到；此前持锁 `ko-it-fix1-2026-12-05T07:00:49Z`，其 `render.py` 进程当时仍在跑，07:05:25 释放）。内存门：构建前可用 2,142 MB（≥500）；磁盘可用 56G。
- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=2038.0）。零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。
- `render.py` rc=0（8 卡全出，print PDF 16,653,047 B）；`webpdf.py` rc=0（web PDF 1,581,965 B，52,400 text bytes）；`.text.md` 重导 rc=0，diff 恰 2 行（L1007 T1、L1059 T2），与核心 fix5 改动逐行一致。
- 同步后三产物（见 `sha-after-ja.txt`）：

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-ja.pdf`（8 页） | `c07ee357c7a963937b0a72d485ccf035e083b07314198eedc562a471659bbac0` | 16,653,047 B |
| web `La-Lucerna-VOL7-fr-ja-web.pdf`（8 页） | `e50564fc37eb498dd362e248d00a15c71068bf5fbca759eb43e62bae64fbab4d` | 1,581,965 B |
| `.text.md` `2026-w50-fr-ja.text.md` | `cd66e0896f66e9df368eb368ad8fa9a1910979c1f33b1b9f2d706f6ddf02a40b` | 51,910 B |

- SVG 变化（相对 Q63 态）：仅 p8-exercices `b0419801…` → `7c41864770972ad9`；p1–p7 逐字节未变（`svg-before-ja.txt` vs `svg-after-ja.txt` 核对）。
- 尺寸说明：print −65 B、web −75 B，均为 fontTools 字体子集随机前缀所致（文字层逐字节一致，见 §四）；`.text.md` +13 B（T1 +22 B 与 T2 −9 B 之净值，与核心 fix5 的 +13 B 一致）。

### 四、全部门禁（全绿；`gates_sync.sh ja`，07:08:02–07:08:31Z）

- freeze baseline：**8/8** SVG 字节一致（p1 `75661edc165c6174`、p2 `d3048aed069756d5`、p3 `df3913e940fcd77e`、p4 `db72ed89c1aa799b`、p5 `c628fb2d3a17c2d8`、p6 `e168f6cc5b98a92e`、p7 `29f18a0fafe5da5c`、p8 `7c41864770972ad9`）；shipped core SVG 未被改写。
- freeze diff 对核心版：rc=0，新增 CJK 字符 3,577（均为日语讲解层，与 Q63 轮相同）；新增拉丁串 294（讲解层；Q63 轮的 305 是核心已 fix5、本版未同步时的差值，本轮同步后差值消失，回到 fix4 值 294）。
- freeze diff pre-render → post-render：以构建脚本的 `svg-before-ja.txt` / `svg-after-ja.txt` 为准（仅 p8 变化，见 §三）；`gates_sync.sh` 内该步的快照系构建后复制、无判别力，不引用其 0 变化结论。
- p8 extract：印出注记集 121/150（parse: joined）；p8 compare 对核心版：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[150]，与同步前一致）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：41 titles、403 body lines，**0 DEFECT**、0 OBSERVE、0 marginal。
- spill：33 boxes、129 candidates，**0 SPILL**（129 OBSERVE，均非溢出；首条仍为 `[observe] 'regardant une finale.'`，与旧版同）。
- sweep（right>1890 或 y>2690）：**0 flags**。
- probe_cjk：**CLEAN**（total hits 0；`tools/probe_cjk.py` 不存在，改用 `scratch-fr-fanout-C/probe_cjk.py` 跑，见 `probe-cjk-ja.log`）。
- print/web 文字层：`pdftotext -layout` 各 106,945 字节，**逐字节一致**；无 layout 各 52,400 字节，**逐字节一致**；逐页 8/8 一致（P1 11,864 B、P2 12,648 B、P3 11,927 B、P4 12,690 B、P5 11,460 B、P6 11,769 B、P7 12,598 B、P8 21,989 B）。
- P8 最小字号（PyMuPDF）：print/web 均为 **11.25pt**（P8 各 879 spans，最小 11.25，低于 11.25 者 0，低于 9.75 者 0；达 SOP §1.1 目标）。
- `.text.md` 附录：distinct 150（1–150 无缺失）；TO-FILL 0 处；SVG 内 `TO-FILL` 0 处。
- Q125–129 键不变：125 A / 126 B / 127 A / 128 A / 129 A（`.text.md` 附录与核心版一致；P8 答案区目检亦见 A/B/A/A/A）。

### 五、五层核验 fix5（`verify_fix5.py ja` 原始整串计数 + 空白归一化复核）

- `verify_fix5.py` 原始整串计数报 8 项 FAIL（SVG/print/web 的 T1/T2 新串计 0、`36 37` 计 1 而非 2），**均为提取伪影，非缺失**（审计报告 §0 已预警此口径问题）：
  - SVG 层：`<text>` 节点拼接时行末不断空格——`achètent des` + `lumignons au marché de Noël` 在两节点相接处丢空格（`achètent deslumignons`），`candidates de` + `Miss France…` 同理；两新句片段均在位。节点间补空格后重计：T1 新 1、T2 新 1、旧串全 0。
  - print/web `-raw` 层：两新句均在行末断行（`achètent des\nlumignons…`、`présentait les candidates de\nMiss France…`）；空白归一化（`\s+` → 单空格）后重计：print/web 各 T1 新 1、T2 新 1；`36 37` 各 2 处，均在正确日期句内（P2 « deux jours de dons, les 4 et 5 décembre… Pour donner, on appelle le 36 37 »；P8 单页 `-raw` 中 T1/T2 各 1 处，`36 37` 0 处——36 37 句不在 P8，正确）。
- 归一化后五层核验全过：

| 检查 | 源码 | SVG（节点间补空格） | print 文字层（空白归一化） | web 文字层（空白归一化） | `.text.md` |
|---|---|---|---|---|---|
| T1 新 `achètent des lumignons au marché de Noël` | 1 | 1 | 1 | 1 | 1 |
| T1 旧 `donnent au Téléthon` | 0 | 0 | 0 | 0 | 0 |
| T2 新 `on présentait les candidates de Miss France et les équipes du derby` | 1 | 1 | 1 | 1 | 1 |
| T2 旧 `J'ai donné au 36 37` / `vendaient des gâteaux` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| `36 37`（仅正确日期句） | 0（content8.py 内） | — | 2 | 2 | 2 处日期句* |

- \* `.text.md` 内 `36 37` 2 处均在 P2 Téléthon 段（12 月 4–5 日句）；P8 新句内已无 Téléthon / 36 37。

### 六、8 卡目检（新渲染 `cards/*.png`，07:06）

- P1：干净，无溢出/重叠；`jeudi 26 novembre` 导读在位。
- P2：干净；Téléthon 段 36 37 仅在 12 月 4–5 日句内（« Vendredi 4 décembre, le Téléthon commence : deux jours de dons, les 4 et 5 décembre… Pour donner, on appelle le 36 37 »），无溢出。
- P3：干净，无溢出/重叠。
- P4：干净；Q58 赛果表 `Le Mans – Lille 2-1` 与辩论框 `sa victoire contre Lille` 在位无改动。
- P5：干净；Q63 题干 `Ydriss a été éliminé… B. par les élèves` 在位。
- P6：干净；F7 新句 `annulée par le Sénat, défendue par les députés` 在位无改动。
- P7：干净，无溢出/重叠；金句 « Gagner, voter, s'illuminer ! » 在位。
- P8：T1 新句完整无溢出（C 阅读短文：`…ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël. Le soir, ils préparent les cadeaux de Noël.`）；T2 新句完整无溢出（H 范文：`…on présentait les candidates de Miss France et les équipes du derby.`）；Q125–129 键 A/B/A/A/A 在位；答案区密集但清晰，无溢出；Atget 照片正常。

### 七、收尾

- 本日志 + `WEEKLY-KIT.md` §四（新三产物 SHA/大小、P8 新 SVG 哈希、文字层字节数、`.text.md` 新 SHA/大小、拉丁串 294 回落说明）及 §五（本条同步记录）已更新。
- 锁释放：释放前读 `owner.txt` 校验为本人 token 后只删 `owner.txt`（不碰共享目录、不碰旧锁路径）。
- 同步 ≠ 定稿：定稿须另派 round5 校对员从头全量重校零问题后裁定。
