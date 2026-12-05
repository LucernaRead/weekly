# SYNC-LOG — 2026-w50-fr-ko 同步核心 fix4（F7 + F8）与 Q117 复核

- **同步员**：fr-sync-D；任务时间：2026-12-02 16:54–17:10 EST（21:54–22:10 UTC）。
- **依据**：父线同步任务；核心 fix4（`core-fr/FIX4-LOG.md`，2026-12-02 16:13 UTC 落袋：F7 `content56.py:103`、F8 `content12.py:171`）；核心 fix3（Q117 `content8.py:101`，此前 fanout 时已带入）；SOP 本地版（`SOP.md`，开工已读全文）。VOL 7。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-sync-D/`（本轮 `take-lock.sh` / `build_edition.sh` / `gates_edition.sh` / `verify_fix.py` / `pre-sync/` SVG 快照 / `presync-sha256.txt`；上一任 fr-sync-D 员留下的脚本与快照，本轮复用；上一任只做了锁轮询至 19:26 UTC、未构建）。
- **本日志不宣布定稿**：同步完不等于定稿，须另派 round5 独立校对从头全量重校（SOP §8.4）。

## 一、同步前源码核验（动手前先查：三项均已在位，源码一行未改）

本版源码在接手时**已经是同步后状态**：`content12.py` / `content56.py` 的 mtime 均为 2026-12-02 18:50:24 UTC（四版同秒；fr-en/es/it/de 为同日 18:50:54、fr-pt 18:36:33、fr-ru 18:37:14、fr-zh-tw 18:58:31），即一次覆盖全部 11 个 fr 扩散版的批量操作在上一任取锁（18:52:03Z）之前已把 F7/F8 写进源码；上一任的 `presync-sha256.txt`（快照时）仍记旧 SHA（`content12.py 6c391b14…`、`content56.py aeddde46…`），与现值不符——此为批量同步所致，非快照错误。本轮核验后确认无需再改源码，只做重渲染 + 全部门禁 + 五层核验。

| # | 文件 | 同步前源码状态 | 核验 |
|---|---|---|---|
| Q117 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. jeudi 26`，已正确；`mercredi 26` 全版 0 处 | fanout 时已带入核心 fix3；SHA `9c32961c…086c4` 与 core-fr `content8.py` **逐字节相同**；答案键 B（`dimanche 29`）不动；Q119（:103，`C. jeudi 26`）本已正确，未动；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），未动 |
| F7 | `content56.py:103`（P6 首段） | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` | `content56.py` 与 core-fr **逐字节相同**（SHA `32439c8f…611e`），无任何 fanout 差异 |
| F8 | `content12.py:171`（P2 圣诞段末句） | `…Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` | `content12.py` 与 core-fr **逐字节相同**（SHA `46ce5357…97221`），无任何 fanout 差异 |
| 讲解层 | `expl.py` | 无 F7/F8 两句的对应译文（grep `471` / `Cofidis` / `rétablie` / `refusée par` / `suspension` 0 处），故未动 | F7/F8 句均为法语核心层原文；韩语讲解层无须改述 |

- 改后（即接手时）SHA：`content12.py 46ce5357…97221`（= core）、`content56.py 32439c8f…611e`（= core）、`content8.py 9c32961c…086c4`（= core）、`expl.py 66fa874e…7bb5f`（与 `presync-sha256.txt` 一致，未变）。
- `run.py` 全程 rc=0 即已通过源码解析与构建；三核心文件与 core-fr 的 diff 均为 0 行。

## 二、同步前产物核验（与 KIT §四一致，已核对再动手）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-ko.pdf`（8 页） | `ea8678b8bde7f455ad87015868058981d2a0fa454f0fe55915603e7231f62b37` | 13,391,644 B |
| web `La-Lucerna-VOL7-fr-ko-web.pdf`（8 页） | `658bb3704635b35acc31f8c63aa194e7bea8160dca013b80c410cf515697a1fb` | 1,438,334 B |
| `.text.md` `2026-w50-fr-ko.text.md` | `de2e7f84146ad7906cf3517eb722bd78bffc76f232c65fd9944635af232831ec` | 51,120 B |
| SVG p2 `p2-vie.svg`（预同步快照） | `a1b6171d81d538bd9ceb63016f3358df901d2ff17c96a694719c166ab941bf64` | — |
| SVG p6 `p6-politique.svg`（预同步快照） | `dbe055a37864ffef4d8560c56cc41fd9121f5b12bba31167d2152e6fc35b2e2b` | — |
| SVG p8 `p8-exercices.svg`（预同步快照） | `6f389dbe87f9104efba9b25a09331c54dd619a6b499de5e60307c9ecd13ae94b` | — |

- 上述与 `WEEKLY-KIT.md` §四逐字节相符（见 `presync-sha256.txt`；其余 5 张 SVG SHA 亦与 KIT 一致）。
- 预同步 `.text.md` L211 仍为旧 F8（`environ 471,60 euros.`）、L683 仍为旧 F7（`rétablie par le Sénat, refusée par les députés.`），与旧 PDF 一致——产物过期，待重渲染。

## 三、构建（锁内串行；EDQUOT 中断首轮，等 4 分钟后整轮重跑通过）

- 锁：`render.lock.d/owner.txt`，token `fr-sync-D 2026-12-02T21:54:39Z pid-13887`（`take-lock.sh` noclobber 原子创建，attempt 24 取到；此前持锁 `zh-cn-render6c-fr-a-2026-12-02T21:36:28Z-pid4833`）。内存门：构建前可用 1,852 MB（≥500）。
- **首轮构建（21:56:41–21:57:38Z）被 EDQUOT 击穿**：`run.py` rc=1（写 `svg/p1-une.svg` 时 `Disk quota exceeded`，SVG 全未更新）、`render.py` rc=1（写卡时 `CAIRO_STATUS_WRITE_ERROR`）、`webpdf.py` rc=0 但系旧 SVG 所出（1,438,335 B，SHA `64908ae7…`，已作废）；`.text.md` 重导 rc=0 并已安装新版（diff 恰 2 行 L211/L683），该步不受影响。
- 已按任务要求等 4 分钟（写盘探针恢复 WRITE-OK）后**整轮重跑 `build_edition.sh ko`（22:01:48–22:04:26Z），BUILD_RC=0**：`run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=2077.0），零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；`render.py` rc=0（8 卡全出，print PDF 13,391,685 B）；`webpdf.py` rc=0 → web PDF 1,438,364 B（51,527 text bytes）；`.text.md` 重导 rc=0，diff 0 行（与首轮已安装的新版逐字节一致，SHA `a8ce70c8…` 不变）。
- 同步后三产物：

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-ko.pdf`（8 页） | `19db7248376d0175277954ef7a5d9f05220984e079e52f52644290522a15aa81` | 13,391,685 B |
| web `La-Lucerna-VOL7-fr-ko-web.pdf`（8 页） | `92b692ff7c245f3a309175040fa8052561a724ad842fa302a7549c8e6569275c` | 1,438,364 B |
| `.text.md` `2026-w50-fr-ko.text.md` | `a8ce70c8079145adf2f4b05f26f2423a1d7fe80ba7239f4404c38385876513d4` | 51,161 B |

## 四、全部门禁（全绿；`gates_edition.sh ko`，22:04:32–22:05:33Z）

- freeze baseline：**8/8** SVG 字节一致（p1 `673e641d5f0fabfa`、p2 `7cd4c2b718fb11fb`、p3 `028600ebf3484bc5`、p4 `32e860ff56e42de6`、p5 `81926183506f2322`、p6 `89484c44f97baf33`、p7 `a79dda72bbb75311`、p8 `6f389dbe87f9104e`）；shipped core SVG 未被改写。
- freeze diff 对核心版：rc=0，新增 CJK 字符 2,866（均为韩语讲解层，与同步前相同，F7/F8 为纯拉丁词改动）；新增拉丁串 266（讲解层）。
- freeze diff pre-sync → post-sync：rc=0，**仅 p2/p6 变化**——p2 新增 3 串（`2026.`、`baromètre Cofidis / CSA de novembre`、`cadeaux, c'est 340 euros, selon le`）、移除 1 串（`cadeaux, c'est environ 471,60 euros.`）；p6 新增 1 串（`de 2023, annulée par le Sénat, défendue`）、移除 1 串（`de 2023, rétablie par le Sénat, refusée`）；CJK 新增 0；其余 6 页零增减。
- p8 extract：印出注记集 121/150（parse: joined）；p8 compare 对核心版：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[150]，与同步前及 fr-pt fix4 一致）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：48 titles、567 body lines，**0 DEFECT**、0 OBSERVE、0 marginal。
- spill：33 boxes、153 candidates，**0 SPILL**（153 OBSERVE，均非溢出；候选数 152→153，系 F8 句变长新增 1 条，首条仍为 `[observe] 'que lui.'`，与旧版同）。
- sweep（right>1890 或 y>2690）：**0 flags**。
- print/web 文字层：`pdftotext -layout` 各 105,961 字节，**逐字节一致**；无 layout 各 51,527 字节，**逐字节一致**（旧 51,481 B，+46 B 与两句改动一致）。
- P8 最小字号（PyMuPDF）：print/web 均为 **11.25pt**（min 11.25，低于 11.25 者 0，低于 9.75 者 0；达 SOP §1.1 目标）。
- TO-FILL 扫查：`.text.md` 中 0 处。

## 五、五层核验 Q117 / F7 / F8（`verify_fix.py ko`）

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

- \* 源码层 F7 两串计 0 是 `verify_fix.py` 的 `norm()` 伪影：它先对拼接源码做 `<[^>]+>` stripping，跨文件吞掉了 `content56.py` 的 F7 行；本版 `content56.py` 与 core-fr 逐字节相同，直接计数为 `annulée par le Sénat` 1、`défendue par les députés` 1。SVG/print/web/`.text.md` 四层均为 1（除 † 项外），源码本身无问题。
- † print/web 层整串计 0 是行末换行 + `-layout` 栏间交错所致，非缺失：F7 在 print/web 中拆为 `…annulée par le Sénat, défendue` + 次行 `par les députés.`（与 fr-pt fix4 同一现象）；F8 拆为 L142 `cadeaux, c'est 340 euros, selon le` + L144 `baromètre Cofidis / CSA de novembre`（中间隔入 `LA SEMAINE EN CHIFFRES` 栏头行）；Q58 `Le Mans –` 与 `Lille 2-1` 分处两行，中间隔入他栏行。各片段均已逐项核对在位。
- 旧串扫查（`mercredi 26` / `471,60` / `rétablie par le Sénat`）在版目录 `.py` / `.svg` / `.md` 中命中 3 个文件，均为历史记录中的提及（`WEEKLY-KIT.md` §五/§十一 Q117 同步记录、`proofread-round2.md:82` Q117C 与 `:87` 471.60 € 旧数讨论、`proofread-round4.md` 五层表），非现行内容；现行产物 0 残留。

## 六、8 卡目检（新渲染 `cards/*.png`，22:02）

- P1：干净，无溢出/重叠；`jeudi 26 novembre` 导读在位。
- P2：F8 新句完整无溢出——`Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` 栏内收尾正常；其余栏、图注、练习区干净。
- P3：干净，无溢出/重叠。
- P4：干净；Q58 赛果表 `Le Mans – Lille 2-1, le promu continue de surprendre` 与辩论框 `sa victoire contre Lille` 在位无改动。
- P5：干净，无溢出/重叠。
- P6：F7 新句完整无重叠——`…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` 首段收尾正常；日程表、练习区干净。
- P7：干净，无溢出/重叠。
- P8：Q117 `C. jeudi 26`、Q119 `C. jeudi 26` / A `mercredi 18` 在位；答案区密集但清晰，无溢出；Atget 照片正常。

## 七、收尾

- 本日志 + `WEEKLY-KIT.md` §四（新三产物 SHA/大小、P8 新 SVG 哈希、文字层字节数、`.text.md` 新 SHA/大小）及 §五 / §十三（本条同步记录）已更新。
- 锁释放：释放前读 `owner.txt` 校验为本人 token 后只删 `owner.txt`（不碰共享目录）。
- 同步 ≠ 定稿：定稿须另派 round5 校对员从头全量重校零问题后裁定。

## 八、接续员复核（2026-12-05 01:10 UTC，D 组接续）
- audit_freeze_diff v2（`scratch-fr-sync-D/audit_freeze_diff.py`，自 C 组复制）：326 frozen literals，changed 0；new digit tokens []；AUDIT: PASS（见 `audit-ko.log`）。
- verify_fix.py 五层重跑：旧串全 0，新串在位（F7/F8/P8 层拆行伪影已在 §五注记）；三产物 SHA 与本日志记录一致，未变动。
- 目检复核：P2/P6 新渲染卡片逐张看过——P2 F8 新句、P6 F7 新句完整无溢出；其余六卡沿用上一任员 §六全卡记录。

## 九、fix5 同步记录（2026-12-05，fr-sync-E2 续做员；同步 ≠ 定稿，须另派 round5 全量重校）

- **同步员**：fr-sync-E2（Sync-C 续做）；任务时间：2026-12-05 07:03–07:40 UTC。
- **依据**：父线续做任务；核心 fix5（`core-fr/FIX5-LOG.md`：T1 `content8.py:115` 阅读短文下午句 `donnent au Téléthon` → `achètent des lumignons au marché de Noël`；T2 `:193` 写作范文晨句 `des bénévoles vendaient des gâteaux… J'ai donné au 36 37` → `on présentait les candidates de Miss France et les équipes du derby`；Q125–129 键 A/B/A/A/A 不变）；审计报告 `hidden_files/w50/scratch-fr-sync-audit/audit-report.md` §2 fr-ko 节；SOP 本地版全文已读。VOL 7。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-sync-E-C/`（本轮 `take-lock-goals.sh` / `release-lock-goals.sh` / `build_sync_goals.sh` / `gates_sync.sh` / `verify_fix5.py` / `sha-after-ko.txt` / `build-ko.log` / `gates-ko.log` / `probe-cjk-ko.log`）。**锁协议更正**：前任 Sync-C 脚本指向 `weekly-git/tools/render.lock.d`；按本次父线任务，唯一锁为 `hidden_files/w50/render.lock.d`，本轮改用新脚本取/放该锁，绝未查/取旧锁路径。
- **本日志不宣布定稿**：同步完不等于定稿，须另派 round5 独立校对从头全量重校（SOP §8.4）；盘上校对轮次：round1、round2、round4 在盘，**`proofread-round3.md` 缺失**（仅 round1/2/4 在盘，见审计报告 §4；本轮不补写 round3，缺失原因留待协调员核查），下一轮为 round5（不得写成 round3）。

### 一、同步前源码核验（动手前先查：两处新句均已在位，源码一行未改）

| # | 文件 | 同步前源码状态 | 核验 |
|---|---|---|---|
| T1 | `content8.py:115`（C 阅读短文下午句） | `…ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël.…` | 新串 1 处；旧串 `donnent au Téléthon` 0 处；mtime 2026-12-05 04:53:39 UTC（前任 Sync-C 改完） |
| T2 | `content8.py:193`（H 写作范文晨句） | `…Le matin, j'ai regardé la télévision : on présentait les candidates de Miss France et les équipes du derby.…` | 新串 1 处；旧串 `J'ai donné au 36 37` / `vendaient des gâteaux` 各 0 处 |
| 讲解层 | `expl.py` | T1/T2 两句为法语核心层原文，无对应韩语译文要改 | 未动 |

- 前任状态（审计报告 §2 fr-ko 节复核一致）：前任只改了源码，渲染未开始（E-C 目录内无 `build-ko.log`、无 ko 锁记录）；三产物仍为 Q63 fix 态，待完整渲染。

### 二、同步前产物核验（与审计报告一致，已核对再动手）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-ko.pdf`（8 页） | `19db7248376d0175277954ef7a5d9f05220984e079e52f52644290522a15aa81` | 13,391,685 B |
| web `La-Lucerna-VOL7-fr-ko-web.pdf`（8 页） | `01576e317bf77e7c5092976340f6871adeab75423c9d0456e0bf6910dfefb6a9` | 1,438,375 B |
| `.text.md` `2026-w50-fr-ko.text.md` | `a8ce70c8079145adf2f4b05f26f2423a1d7fe80ba7239f4404c38385876513d4` | 51,161 B |

- 上述为 Q63 fix 态（KIT §四旧值）；print/web 文字层与 `.text.md` 仍含旧句 3 处，产物过期，待重渲染。

### 三、构建（锁内串行；BUILD_RC=0）

- 锁：`hidden_files/w50/render.lock.d/owner.txt`，token `fr-sync-E2-ko-2026-12-05T07:10:22Z-pid27022`（`take-lock-goals.sh` noclobber 原子创建，attempt 891、等 910 秒取到，07:25:32Z，未超 20 分钟 cap；轮询期间锁主依次为 `de-pt-fix2` → `en-sync-B-ja-2026-12-02T22:30:00Z` → `sync-E-B2-fr-zh-cn` → `ja-de-es-fix1-de` → `it-fix9`）。内存门：构建前可用 938 MB（≥500）；磁盘可用 56G。
- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=2077.0）。零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。
- `render.py` rc=0（8 卡全出，print PDF 13,391,621 B）；`webpdf.py` rc=0（web PDF 1,438,300 B，51,542 text bytes）；`.text.md` 重导 rc=0，diff 恰 2 行（L1007 T1、L1059 T2），与核心 fix5 改动逐行一致。
- 同步后三产物（见 `sha-after-ko.txt`）：

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-ko.pdf`（8 页） | `5f30ad9cecbb9ad846b71c555d49fedc5e724c31d8e4f557ee1e8e3c712d63f3` | 13,391,621 B |
| web `La-Lucerna-VOL7-fr-ko-web.pdf`（8 页） | `59ae5a636b3963ae335a062fe1e6db2c0763c45d5a644fe979609a62bed7b462` | 1,438,300 B |
| `.text.md` `2026-w50-fr-ko.text.md` | `736abc8805fc6318caad76a24486c9487acef210c9282da042ec3f4017167ae8` | 51,174 B |

- SVG 变化（相对 Q63 态）：仅 p8-exercices `6f389dbe87f9104e` → `937f5462f780423e`；p1–p7 逐字节未变（`svg-before-ko.txt` vs `svg-after-ko.txt` 核对）。
- 尺寸说明：print −64 B、web −75 B，均为 fontTools 字体子集随机前缀所致（文字层逐字节一致，见 §四）；`.text.md` +13 B（T1 +22 B 与 T2 −9 B 之净值，与核心 fix5 的 +13 B 一致）。

### 四、全部门禁（全绿；`gates_sync.sh ko`，07:26:41–07:27:00Z）

- freeze baseline：**8/8** SVG 字节一致（p1 `673e641d5f0fabfa`、p2 `7cd4c2b718fb11fb`、p3 `028600ebf3484bc5`、p4 `32e860ff56e42de6`、p5 `81926183506f2322`、p6 `89484c44f97baf33`、p7 `a79dda72bbb75311`、p8 `937f5462f780423e`）；shipped core SVG 未被改写。
- freeze diff 对核心版：rc=0，新增 CJK 字符 2,866（均为韩语讲解层，与 Q63 轮相同）；新增拉丁串 266（讲解层；Q63 轮的 277 是核心已 fix5、本版未同步时的差值，本轮同步后差值消失，回到 fix4 值 266）。
- freeze diff pre-render → post-render：以构建脚本的 `svg-before-ko.txt` / `svg-after-ko.txt` 为准（仅 p8 变化，见 §三）；`gates_sync.sh` 内该步的快照系构建后复制、无判别力，不引用其 0 变化结论。
- p8 extract：印出注记集 121/150（parse: joined）；p8 compare 对核心版：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[150]，与同步前一致）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：48 titles、567 body lines，**0 DEFECT**、0 OBSERVE、0 marginal。
- spill：33 boxes、153 candidates，**0 SPILL**（153 OBSERVE，均非溢出；首条仍为 `[observe] 'regardant une finale.'`，与旧版同）。
- sweep（right>1890 或 y>2690）：**0 flags**。
- probe_cjk：3 hits「三」「色」「蛾」——**已知假报**（刊头飞蛾品牌字，KIT §六已裁定；核心版 P1 SVG 同样含 1 处，非韩语讲解层漏入汉字；`tools/probe_cjk.py` 不存在，改用 `scratch-fr-fanout-C/probe_cjk.py` 跑，见 `probe-cjk-ko.log`）。
- print/web 文字层：`pdftotext -layout` 各 106,063 字节，**逐字节一致**；无 layout 各 51,542 字节，**逐字节一致**；逐页 8/8 一致（P1 11,952 B、P2 12,687 B、P3 11,670 B、P4 12,618 B、P5 11,245 B、P6 11,973 B、P7 12,191 B、P8 21,727 B）。
- P8 最小字号（PyMuPDF）：print/web 均为 **11.25pt**（P8 各 921 spans，最小 11.25，低于 11.25 者 0，低于 9.75 者 0；达 SOP §1.1 目标）。
- `.text.md` 附录：distinct 150（1–150 无缺失）；TO-FILL 0 处；SVG 内 `TO-FILL` 0 处。
- Q125–129 键不变：125 A / 126 B / 127 A / 128 A / 129 A（`.text.md` 附录与核心版一致；P8 答案区目检亦见 A/B/A/A/A）。

### 五、五层核验 fix5（`verify_fix5.py ko` 原始整串计数 + 空白归一化复核）

- `verify_fix5.py` 原始整串计数报 8 项 FAIL（SVG/print/web 的 T1/T2 新串计 0、`36 37` 计 1 而非 2），**均为提取伪影，非缺失**（与 fr-ja 本轮完全相同，审计报告 §0 已预警此口径问题）：
  - SVG 层：`<text>` 节点拼接时行末不断空格——`achètent des` + `lumignons au marché de Noël` 在两节点相接处丢空格，`candidates de` + `Miss France…` 同理；两新句片段均在位。节点间补空格后重计：T1 新 1、T2 新 1、旧串全 0。
  - print/web `-raw` 层：两新句均在行末断行；空白归一化（`\s+` → 单空格）后重计：print/web 各 T1 新 1、T2 新 1；`36 37` 各 2 处，均在正确日期句内（P2 « deux jours de dons, les 4 et 5 décembre… Pour donner, on appelle le 36 37 »；P8 单页 `-raw` 中 T1/T2 各 1 处，`36 37` 0 处——36 37 句不在 P8，正确）。
- 归一化后五层核验全过：

| 检查 | 源码 | SVG（节点间补空格） | print 文字层（空白归一化） | web 文字层（空白归一化） | `.text.md` |
|---|---|---|---|---|---|
| T1 新 `achètent des lumignons au marché de Noël` | 1 | 1 | 1 | 1 | 1 |
| T1 旧 `donnent au Téléthon` | 0 | 0 | 0 | 0 | 0 |
| T2 新 `on présentait les candidates de Miss France et les équipes du derby` | 1 | 1 | 1 | 1 | 1 |
| T2 旧 `J'ai donné au 36 37` / `vendaient des gâteaux` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| `36 37`（仅正确日期句） | 0（content8.py 内） | — | 2 | 2 | 2 处日期句* |

- \* `.text.md` 内 `36 37` 2 处均在 P2 Téléthon 段（12 月 4–5 日句）；P8 新句内已无 Téléthon / 36 37。

### 六、8 卡目检（新渲染 `cards/*.png`，07:26）

- P1：干净，无溢出/重叠；`jeudi 26 novembre` 导读在位。
- P2：干净；Téléthon 段 36 37 仅在 12 月 4–5 日句内（« Vendredi 4 décembre, le Téléthon commence : deux jours de dons, les 4 et 5 décembre… Pour donner, on appelle le 36 37 »），无溢出。
- P3：干净，无溢出/重叠。
- P4：干净；Q58 赛果表 `Le Mans – Lille 2-1` 与辩论框 `sa victoire contre Lille` 在位无改动。
- P5：干净；Q63 题干 `Ydriss a été éliminé… B. par les élèves` 在位。
- P6：干净；F7 新句 `annulée par le Sénat, défendue par les députés` 在位无改动。
- P7：干净，无溢出/重叠；金句 « Gagner, voter, s'illuminer ! » 在位。
- P8：T1 新句完整无溢出（C 阅读短文：`…ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël. Le soir, ils préparent les cadeaux de Noël.`）；T2 新句完整无溢出（H 范文：`…on présentait les candidates de Miss France et les équipes du derby.`）；Q125–129 键 A/B/A/A/A 在位；答案区密集但清晰，无溢出；Atget 照片正常。

### 七、收尾

- 本日志 + `WEEKLY-KIT.md` §四（新三产物 SHA/大小、P8 新 SVG 哈希、文字层字节数、`.text.md` 新 SHA/大小、拉丁串 266 回落说明）及 §五（本条同步记录）与 §十四（本条同步记录）已更新。
- 锁释放：释放前读 `owner.txt` 校验为本人 token 后只删 `owner.txt`（不碰共享目录、不碰旧锁路径）。
- 同步 ≠ 定稿：定稿须另派 round5 校对员从头全量重校零问题后裁定（brief 须注明盘上缺 `proofread-round3.md`）。
