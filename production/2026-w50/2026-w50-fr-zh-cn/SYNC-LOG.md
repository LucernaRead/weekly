# SYNC-LOG — 2026-w50-fr-zh-cn 同步核心 fix5（Téléthon 日期错位）

- **同步员**：fr-sync-E-B2 续做员；任务时间：2026-12-05 07:03–07:19 UTC（取锁 07:04:19–07:13:02，渲染 07:13:05–07:14:50，门禁 07:14:53–07:15:10，日志与 KIT 更新 07:15–07:16）。
- **依据**：父线续做任务；核心 fix5（`core-fr/FIX5-LOG.md`：T1 `content8.py:115` 下午捐款句 → 圣诞市场买灯笼；T2 `content8.py:193` 范文晨句 → 法国小姐/德比预告）；W50 法语家族 fix5 同步盘点报告（`hidden_files/w50/scratch-fr-sync-audit/audit-report.md` §2 fr-zh-cn 节）；SOP 全文已读（本地版 commit 1462daca）。VOL 7。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-sync-E-B2/`（`poll-lock-1s.sh` / `build_edition.sh` / `gates_edition.sh` / `verify_fix5.py` / `build-zh-cn.log` / `gates-zh-cn.log` / `cards-zh-cn/`）。Sync-B 旧目录 `scratch-fr-sync-E-B/` 的脚本以 `weekly-git/tools/render.lock.d` 为锁，本轮未用（任务红线只用共享单锁）；本轮脚本只取 `hidden_files/w50/render.lock.d`，未查、未取另一把锁。
- **B4**：已知接受项，未动。
- **本日志不宣布定稿**：同步完不等于定稿，须另派 round4 独立校对从头全量重校（SOP §8.4）。本版盘上已有 round1–round3，下一轮为 round4（round3 结论未定稿 1 项，即 freeze-diff 对新核心 FAIL，正是 fix5 待同步的表现）。

## 一、同步前源码核验（动手前先查：两项均已在位，源码一行未改）

本版源码在接手时**已经是同步后状态**：`content8.py` mtime 2026-12-05 04:48:55（Sync-B 04:48:55 四版同改），新串各 1 处、旧串 3 处均为 0。本轮核验后确认无需再改源码，只做重渲染 + 重导 `.text.md` + 全部门禁 + 五层核验。

| # | 文件 | 同步前源码状态 |
|---|---|---|
| T1 | `content8.py:115`（C 阅读短文下午句） | `…L'après-midi, ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël.…` 新句在位 1 处；旧串 `donnent au Téléthon` 0 处 |
| T2 | `content8.py:193`（H 写作范文晨句） | `…Le matin, j'ai regardé la télévision : on présentait les candidates de Miss France et les équipes du derby.…` 新句在位 1 处；旧串 `J'ai donné au 36 37` / `vendaient des gâteaux` 各 0 处 |
| 讲解层 | `expl.py` | 两处改动句均为法语核心层原文；读者语注记不引用旧句（`n_read2`「下午出门去看灯光」与新句下午“去看灯”锚点一致），未动 |

## 二、同步前产物核验（fix4 态，见本日志下半部 §十三）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-zh-cn.pdf`（8 页） | `361327b29f38db05a0c201f6d7368eeb8c81bb2509c6177870faf144b5c7b035` | 12,487,254 B |
| web `La-Lucerna-VOL7-fr-zh-cn-web.pdf`（8 页） | `b6b0b1f6dc632398e74b3c0eebf105baa31cdd2ab4163316526f92527fd71f43` | 1,500,712 B |
| `.text.md` `2026-w50-fr-zh-cn.text.md` | `49d688a8ba7a7c9dedcd51377fcb24c9f4770721f470549e61306d1a6d332a22` | 49,766 B |

- 预同步 `.text.md` L1007 仍为旧 T1（`donnent au Téléthon`）、L1059 仍为旧 T2（`vendaient des gâteaux… J'ai donné au 36 37`），与旧 PDF 一致——产物过期，待重渲染。

## 三、构建（锁内串行；一次通过）

- 锁：共享单锁 `hidden_files/w50/render.lock.d`，token `sync-E-B2-fr-zh-cn-2026-12-05T07:04:19Z pid-15574`（07:04:19Z 起 1 秒前台轮询，attempt 513、07:13:02Z 取到；等待期间锁主依次为 ko-it-fix1 → fr-sync-E2-ja → de-pt-fix2 → en-sync-B-ja，均未碰他人锁）。内存门：构建前可用 2,086 MB（≥500）。磁盘可用 56G。
- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=2057.5，Atget 图落位 y=2067.5）。零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。
- `render.py` rc=0（8 卡全出，print PDF 12,487,194 B）。
- `webpdf.py` rc=0 → web PDF 1,500,651 B（50,008 text bytes）。
- `.text.md` 重导 rc=0（547 条目、150 题），diff 恰 2 行（L1007 T1、L1059 T2），与核心 fix5 的 +22/−9 字节净值方向一致。
- 同步后三产物：

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-zh-cn.pdf`（8 页） | `ef81c22c3938ab972757c3eae9eed6a91833784469a8521db36f73173724998f` | 12,487,194 B |
| web `La-Lucerna-VOL7-fr-zh-cn-web.pdf`（8 页） | `d39747aad27de0d61ba8252cb578533522316e5e6e3d15bee8e3ce6c3ed71a70` | 1,500,651 B |
| `.text.md` `2026-w50-fr-zh-cn.text.md` | `edb1ed39ae53f4eac16a84038ae824f3143ee9d73f8600f5d5679a5e71090703` | 49,779 B |

- SVG：仅 p8 变化（`515a5b76…` → `3c7977deeb074df7c285216b05d37bc1ac0ee0824728aeb8f24f13e57ed236f3`），p1–p7 逐字节未变。

## 四、全部门禁（全绿；`gates_edition.sh zh-cn`，07:14:53–07:15:10Z）

- freeze baseline：**8/8** SVG 字节一致（shipped core SVG 未被改写）。
- freeze diff 对核心版：新增 CJK **2628**（与 fix4 态同值）、新增拉丁字符串 257（中文讲解层 fan-out 设计）。
- freeze diff 同步前/后：仅 p8 +12/−11 拉丁字串、CJK 0——恰为 T1/T2 两句重排，别无其他。
- p8 extract 121/150（parse: joined）；p8 compare **CLEAN**，missing=[] extra_count=0 keydiff=[150]（Q150 开放题，预期内）。
- occlusion **0 flags**（自检 6 类阳性对照全触发，干净对照静默）。
- print/web 文字层逐字节一致，pdftotext 各 **50,008 字节**，`-layout` 各 **105,429 字节**，equal=True。
- P8 keys-zone 最小字号 **11.25pt**（print/web 均同，898 spans；达 SOP §1.1 目标值）。
- TO-FILL 0；VOL.8 16 处。
- boxtitle：40 titles，384 body lines，**0 DEFECT / 0 OBSERVE / 0 marginal**。
- spill_sweep：33 boxes，128 candidates，**0 SPILL**（128 OBSERVE）。
- 栏头出框扫查（`sweep_fr_zh-cn_syncE2.py`，right>1890 或 y>2690）：**0 flags**。
- 8 卡目检（`cards-zh-cn/`，render.py 直出卡面 8 张逐张看过）：**零问题**。P8 C 节阅读短文新句（`achètent des lumignons au marché de Noël`）与 H 节范文新句（`on présentait les candidates de Miss France et les équipes du derby`）在卡面完整、无溢出、无重叠；答案区与 Atget 图位置未动；其余 7 版与 fix4 态卡面一致，无新增问题。

## 五、五层核验 fix5（`verify_fix5.py zh-cn`，VERIFY-OK）

| 检查 | 源码 | SVG | print | web | .text.md |
|---|---|---|---|---|---|
| T1 新串 `achètent des lumignons au marché de Noël` | 1 | 1 | 1 | 1 | 1 |
| T2 新串 `on présentait les candidates de Miss France et les équipes du derby` | 1 | 1 | 1 | 1 | 1 |
| 旧串 `donnent au Téléthon` / `J'ai donné au 36 37` / `vendaient des gâteaux` | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| `36 37`（仅正确日期句内） | — | — | 2 | 2 | 2（同句） |

- Q125–129 键：125 A / 126 B / 127 A / 128 A / 129 A（`.text.md`、print、web 三层一致；`125. A (早上起来先读报纸)`、`126. B (下午出门去看灯光)` 等注记在位）。
- 注：`verify_fix5.py`（E-B 原版）的 Q 键正则用了行首锚点 `^`，而本版答案附录为单行联排，初版报 Q125–129 key None 假 FAIL；已在 E-B2 副本中去掉行首锚点重跑为 VERIFY-OK，产品层无问题。`text.md has Answers appendix: False` 同为脚本字面 `Answers` 检索所致——本版附录标题为中文，150 题答案逐号齐全（导出器 547 条目、150 题），非缺失。
- 范文词数：改后 **96 词**（核心 FIX5-LOG §2），在 80–100 内；KIT 头行已由 97 词改为 96 词。
- F7/F8、Q117/Q119、Q58、D1/D2/L1 均未动（freeze pre/post 仅 p8 变化为证）。

## 六、未做与锁释放

- 未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`、未改核心、未碰其他周、未手改 `index.json`、未发 Discord。
- 未 import 任何 content*.py（构建只用本版 run.py/render.py + tools/webpdf.py + 导出器 stub）。
- 锁释放：本版完成后**不释放**——按 Sync-D 前例（fix4 时 fr-nl 完成后不释放、直接串行本版），同一把锁串行续做 fr-zh-tw，全部完成后再读 `owner.txt` 校验为本人 token 后一次释放。
- 清理：`freeze-out-zh-cn/` 构建副本（可复现）门禁通过后删除；`pre-sync-svg-zh-cn/`（同步前 SVG 快照）与 `svg-before-zh-cn.txt` / `text-zh-cn.diff` 保留。
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P8 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小、P8 898 spans）与 §十四（fix5 同步记录；头行范文 97 词 → 96 词）。
- 同步完不等于定稿：须另派 round4 全量校对（SOP §8.4）后方可重新交付。

---

# SYNC-LOG — 2026-w50-fr-zh-cn 同步核心 fix4（F7 + F8）

- **同步员**：fr-sync-D（D 组接续）；任务时间：2026-12-05 04:07–04:17 UTC（取锁 04:07:30–04:10:32，本版渲染与门禁 04:14–04:16，日志与 KIT 更新 04:17 前；与 fr-nl 同一把锁串行）。
- **依据**：父线同步任务；核心 fix4（`core-fr/FIX4-LOG.md`，F7 `content56.py:103`、F8 `content12.py:171`）；核心 fix3（Q117 `content8.py:101`，此前 Q117 同步时已带入）；SOP 本地版（`SOP.md`，开工已读全文，commit 1462daca）。VOL 7。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-sync-D/`（本轮复用前任留下的 `take-lock.sh` / `build_edition.sh` / `gates_edition.sh` / `verify_fix.py` / `pre-sync/` SVG 快照 / `presync-sha256.txt`）。
- **B4**：已裁决为已知接受项（父线），不阻同步；本轮未动 B4。
- **本日志不宣布定稿**：同步完不等于定稿，须另派 round2 独立校对从头全量重校（SOP §8.4）。

## 一、同步前源码核验（动手前先查：三项均已在位，源码一行未改）

本版源码在接手时**已经是同步后状态**：`content12.py` / `content56.py` 的 mtime 均为 2026-12-02 18:50:24 UTC（四版同秒），即一次覆盖全部 11 个 fr 扩散版的批量操作已把 F7/F8 写进源码；上一任的 `presync-sha256.txt`（快照时）仍记旧 SHA（`content12.py 6c391b14…`、`content56.py aeddde46…`），与现值不符——此为批量同步所致，非快照错误。本轮核验后确认无需再改源码，只做重渲染 + 全部门禁 + 五层核验。

| # | 文件 | 同步前源码状态 | 核验 |
|---|---|---|---|
| Q117 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. jeudi 26`，已正确；`mercredi 26` 全版 0 处 | Q117 同步时已带入核心 fix3（当时与核心逐字节相同，见下半部 §一）；此后核心 `content8.py` 又改了 :115/:193 两处（C 节阅读短文与范文各一句），与本版不同——不属 fix4 范围，本轮未动，留待父线另行裁决同步；Q119（:103，`C. jeudi 26`）本已正确，未动；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），未动 |
| F7 | `content56.py:103`（P6 首段） | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` | `content56.py` 与 core-fr **逐字节相同**（SHA `32439c8f…611e`），无任何 fanout 差异 |
| F8 | `content12.py:171`（P2 圣诞段末句） | `…Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` | `content12.py` 与 core-fr **逐字节相同**（SHA `46ce5357…97221`），无任何 fanout 差异 |
| 讲解层 | `expl.py` | 无 F7/F8 两句的对应译文（grep `471` / `Cofidis` / `rétablie` / `refusée par` / `suspension` 0 处），故未动 | F7/F8 句均为法语核心层原文；中文讲解层无须改述 |

- 接手时 SHA：`content12.py 46ce5357…97221`（= core）、`content56.py 32439c8f…611e`（= core）、`content8.py 9c32961c…086c4`（Q117 态；与当前核心差 :115/:193 两处，见上表）、`expl.py 613e4015…`（与 `presync-sha256.txt` 一致，未变）。
- `run.py` 全程 rc=0 即已通过源码解析与构建。

## 二、同步前产物核验（Q117 同步态，见本日志下半部 §三）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-zh-cn.pdf`（8 页） | `26baf4c73e2221c9212611096d2ec24cc987839e5b6414d69104ba713ed0ea80` | 12,487,184 B |
| web `La-Lucerna-VOL7-fr-zh-cn-web.pdf`（8 页） | `debcb40543dd0c6d34262d647013ba4de0a2306152a5856e761326936c4db6f7` | 1,500,650 B |
| `.text.md` `2026-w50-fr-zh-cn.text.md` | `75cc9369e271414948180f5782af70fcf305e20fd4c996e07078188ac3e898eb` | 49,725 B |

- 预同步 `.text.md` L211 仍为旧 F8（`environ 471,60 euros.`）、L683 仍为旧 F7（`rétablie par le Sénat, refusée par les députés.`），与旧 PDF 一致——产物过期，待重渲染。

## 三、构建（锁内串行；一次通过）

- 锁：与 fr-nl 同一把锁，token `fr-sync-D 2026-12-05T04:07:30Z pid-13059`（04:10:32Z 取到，见 fr-nl 日志 §三；fr-nl 构建与门禁完成后不释放、直接串行本版）。内存门：构建前可用 1,443 MB（≥500）。
- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=2057.5）。零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。
- `render.py` rc=0（8 卡全出，print PDF 12,487,254 B）。
- `webpdf.py` rc=0 → web PDF 1,500,712 B（50,001 text bytes）。
- `.text.md` 重导 rc=0，diff 恰 2 行（L211 F8、L683 F7），与 fr-ja/fr-ko/fr-nl fix4 完全一致。
- 同步后三产物：

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-zh-cn.pdf`（8 页） | `361327b29f38db05a0c201f6d7368eeb8c81bb2509c6177870faf144b5c7b035` | 12,487,254 B |
| web `La-Lucerna-VOL7-fr-zh-cn-web.pdf`（8 页） | `b6b0b1f6dc632398e74b3c0eebf105baa31cdd2ab4163316526f92527fd71f43` | 1,500,712 B |
| `.text.md` `2026-w50-fr-zh-cn.text.md` | `49d688a8ba7a7c9dedcd51377fcb24c9f4770721f470549e61306d1a6d332a22` | 49,766 B |

## 四、全部门禁（全绿；`gates_edition.sh zh-cn`，04:15:49–04:16:41Z）

- freeze baseline：**8/8** SVG 字节一致（p1 `d575736207300191`、p2 `98afe135622f0096`、p3 `ff04f1ef2405ccf0`、p4 `4685c84dc455e22f`、p5 `90c8aae5bfac2ee8`、p6 `0b0bc5fce6084182`、p7 `35ae48678a7a8b82`、p8 `515a5b761f0615b2`）；shipped core SVG 未被改写。
- freeze diff 对核心版：rc=0，新增 CJK 字符 2,628（均为中文讲解层，与 Q117 同步态同值）；新增拉丁串 257（与 Q117 同值）。
- freeze diff pre-sync → post-sync：rc=0，**仅 p2/p6 变化**——p2 新增 3 串（`2026.`、`baromètre Cofidis / CSA de novembre`、`cadeaux, c'est 340 euros, selon le`）、移除 1 串（`cadeaux, c'est environ 471,60 euros.`）；p6 新增 1 串（`de 2023, annulée par le Sénat, défendue`）、移除 1 串（`de 2023, rétablie par le Sénat, refusée`）；CJK 新增 0；其余 6 页零增减。
- freeze audit v2（`audit_freeze_diff.py zh-cn`）：326 frozen literals，changed 0；new digit tokens []；**AUDIT: PASS**（见 `audit-zh-cn.log`）。
- p8 extract：印出注记集 121/150（parse: joined）；p8 compare 对核心版：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[150]，与同步前及 fr-ja/fr-ko/fr-nl fix4 一致）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：40 titles、384 body lines，**0 DEFECT**、0 OBSERVE、0 marginal。
- spill：33 boxes、128 candidates，**0 SPILL**（128 OBSERVE，均非溢出；候选数 127→128，系 F8 句变长新增 1 条，首条仍为 `[observe] 'que lui.'`，与旧版同）。
- sweep（right>1890 或 y>2690）：**0 flags**。
- print/web 文字层：`pdftotext -layout` 各 105,337 字节，**逐字节一致**；无 layout 各 50,001 字节，**逐字节一致**（旧 49,956 B，+45 B 与两句改动一致）。
- P8 最小字号（PyMuPDF）：print/web 均为 **11.25pt**（min 11.25，低于 11.25 者 0，低于 9.75 者 0；达 SOP §1.1 目标）。
- TO-FILL 扫查：`.text.md` 中 0 处。

## 五、五层核验 Q117 / F7 / F8（`verify_fix.py zh-cn`）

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
- † print/web 层整串计 0 是行末换行 + `-layout` 栏间交错所致，非缺失：F7 在 print/web 中拆为 `…annulée par le Sénat, défendue` + 次行 `par les députés.`（与 fr-ja/fr-ko/fr-nl fix4 同一现象）；F8 拆为 `cadeaux, c'est 340 euros, selon le` + `baromètre Cofidis / CSA de novembre`（中间隔入 `LA SEMAINE EN CHIFFRES` 栏头行）；Q58 `Le Mans –` 与 `Lille 2-1` 分处两行，中间隔入他栏行。各片段均已逐项核对在位。
- 旧串扫查（`mercredi 26` / `471,60` / `rétablie par le Sénat`）在版目录 `.py` / `.svg` / `.md` 中命中 4 个文件，均为历史记录中的提及（本 SYNC-LOG 下半部 Q117 记录、`WEEKLY-KIT.md` §五同步记录、`proofread-round2.md` Q117C 历史文字、`proofread-round1.md`），非现行内容；现行产物 0 残留。
- D1/D2/L1 在位未动（Q117 同步时已核，`expl.py:135` box_senat、`:270` n_fill5f、`:289` n_gp3；本次 freeze pre→post 仅 p2/p6 变化，D1/D2/L1 所在页无增减）。
- B4 未动（已知接受项，见本日志顶）。

## 六、8 卡目检（新渲染 `cards/*.png`，04:14）

- P1：干净，无溢出/重叠；`jeudi 26 novembre` 导读在位。
- P2：F8 新句完整无溢出——`Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` 栏内收尾正常；其余栏、图注、练习区干净。
- P3：干净，无溢出/重叠。
- P4：干净；Q58 赛果表 `Le Mans – Lille 2-1, le promu continue de surprendre` 与辩论框 `sa victoire contre Lille` 在位无改动。
- P5：干净，无溢出/重叠。
- P6：F7 新句完整无重叠——`…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` 首段收尾正常；日程表、练习区干净。
- P7：干净，无溢出/重叠。
- P8：Q117 `C. jeudi 26`、Q119 `C. jeudi 26` / A `mercredi 18` 在位；答案区 `117. B (决赛在 29 日星期日)`、`119. C (混合委员会在 26 日星期四失败)` 在位；答案区密集但清晰，无溢出；Atget 照片正常。

## 七、收尾

- 本日志 + `WEEKLY-KIT.md` §四（新三产物 SHA/大小、p2/p6 新 SVG 哈希、文字层字节数、`.text.md` 新 SHA/大小）及 §十二后新增 fix4 补记已更新。
- 锁释放：2026-12-05T04:19:02Z；释放前读 `owner.txt` 校验为本人 token 后只删 `owner.txt`（不碰共享目录）。
- 同步 ≠ 定稿：定稿须另派 round2 校对员从头全量重校零问题后裁定。

---

# SYNC-LOG — 2026-w50-fr-zh-cn（按核心版 fix3 同步 Q117 干扰项 C 星期修正）

- 日期：2026-12-02 10:39–10:53 UTC（取锁 10:42:15–10:44:30，渲染与门禁 10:44–10:53）。
- 依据：父线同步任务；核心 core-fr fix3（2026-12-02 07:51 落袋，见 `production/2026-w50/core-fr/FIX3-LOG.md`）；SOP 本地版 commit 1462daca，§8 校对闭环为准。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-zh-cn-sync-q117/`。
- 版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-fr-zh-cn/`。
- 本 KIT 不宣布定稿：同步完不等于定稿，须另派 round2 全量校对（SOP §8.4）后方可重新交付。

## 0. 同步前核对（旧产物 SHA 与 KIT 记录）

- **KIT §四与在盘旧产物逐项一致**（逐字节核对通过，无需更正）：印刷 `86982ed8e326364945bf6181d588497e40dcb1b2cd03815f065b45095b57af6b` / 12,487,184 字节、网页 `68ab94628c7538cbe5aeb634f9fc02e618fbe939a8bc5bce58c62218866e319f` / 1,500,640 字节、`.text.md` `b138c6f67256155791a85fbebdac8451677e8cf50ce4db5fc5b03908d72ab70f` / 49,728 字节、8 张 SVG 与 KIT §四 freeze 列表逐字节一致。**与 fr-nl 版不同：fr-nl 的 Q58 同步员未更新 KIT §四，本版 Q58 同步（§十一）已正确更新 §四，本次无此问题**；KIT §四已随本次同步更新为同步后值（见 §五）。
- 事实核验：`TZ='Europe/Paris' date -d 2026-11-26` → 星期四（Thursday）；2026-11-18 → 星期三；2026-11-29 → 星期日。
- Q117 题面「La finale du rugby, c'était...」，答案键 **B（dimanche 29）正确**，决赛确为 29 日。干扰项 C 原写作「mercredi 26」——26 日实为星期四，星期错配。本版 round2（`proofread-round2.md:20-23`）已发现此问题并指向核心层修复。
- 同步前本版 `.text.md` 中 `mercredi 26` 恰 1 处（L989 Q117）；`jeudi 26` 3 处（L41、L105、L993 Q119 C）。

| 产物 | 同步前（Q58 同步态，2026-12-01 22:54–22:56） |
|---|---|
| 印刷 PDF `La-Lucerna-VOL7-fr-zh-cn.pdf`（8 页，12,487,184 字节） | `86982ed8e326364945bf6181d588497e40dcb1b2cd03815f065b45095b57af6b` |
| 网页 PDF `La-Lucerna-VOL7-fr-zh-cn-web.pdf`（8 页，1,500,640 字节） | `68ab94628c7538cbe5aeb634f9fc02e618fbe939a8bc5bce58c62218866e319f` |
| `.text.md` `2026-w50-fr-zh-cn.text.md`（49,728 字节） | `b138c6f67256155791a85fbebdac8451677e8cf50ce4db5fc5b03908d72ab70f` |
| SVG p8 `p8-exercices.svg` | `7a99aad173d286c903497b8e4b1436fe48b44b9b292c6f70d2f99d73c43f595c` |
| SVG p1–p7 | p1 `d575736207300191…`、p2 `e13e91bac0372a24…`、p3 `ff04f1ef2405ccf0…`、p4 `4685c84dc455e22f…`、p5 `90c8aae5bfac2ee8…`、p6 `76683c78fdae8ebe…`、p7 `35ae48678a7a8b82…`（与 KIT §四 freeze 列表一致） |

## 1. 改动清单（源码仅 1 行，别无他改）

| # | 文件 | 改前 | 改后 |
|---|---|---|---|
| 1 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. mercredi 26` | `... C. jeudi 26` |

- 全文：`La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26`。
- 答案键不动（仍为 B）；题面、A/B 选项、其他任何题目均不动。C 改后仍为错误答案（决赛是 29 日），仅星期正确。
- 未误改项：Q119（`n_mcq_b3`）A「mercredi 18」保留（11 月 18 日确为星期三）；Q119 C「jeudi 26」本已正确，未动。
- 与同步前 `content8.py` diff 恰好 1 行（101c101）。改后 `content8.py` 与核心版 `core-fr/content8.py` 逐字节相同（diff rc=0）。
- `content*.py` / `expl.py` 中 "mercredi 26" 残留 0 处。

## 2. 渲染（锁 token `fr-zh-cn-sync-q117 2026-12-02T10:42:00Z pid-42112`）

- 取锁：前台 5 秒紧轮询，第 33 次尝试取到（10:44:30 UTC；到场时锁主依次为 `fr-it-sync` → `ja-fr-fix1` 的活锁，未动他人锁）。45 分钟 cap 未触发。注：第一版取锁脚本曾把时间戳缀进 owner.txt，会导致渲染脚本的精确比对释放失败——在取到锁前发现并停掉重起（修正版只写纯 token，与 fr-nl 做法一致）。
- 释放：全部构建、门禁、核验、KIT 更新完成后，读 `owner.txt` 校验为本人 token 后删除（见 §六）。
- 渲染前可用内存 1,312MB（≥500MB），磁盘可用 45G。
- 构建（`render-q117.log`，解释器 `tools/venv/bin/python`）：
  - `run.py` rc=0，TOTAL 150（分版 10/15/18/18/17/18/12/42；A2 52 / B1 75 / B2 23），零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。
  - `render.py` rc=0，8 张卡 1950×2700 + print PDF。
  - `webpdf.py` rc=0，`WROTE La-Lucerna-VOL7-fr-zh-cn-web.pdf: 1500650 bytes, 49956 text bytes`。
  - `.text.md` 由导出器重导（`hidden_files/w50/scratch-fr/export_fr_w50.py`，`W50_BUILD_DIR`=本版目录）：rc=0，547 条目、150 题；与同步前 diff 恰好 1 行（L989 Q117）。导出日志唯一 `NOSPACE` 命中为导出器 stub 件的 `!! P7 LITTRE NOSPACE`，系 stub 下 Flow.y 固定 1000 的已知伪报（与 fr-de/fr-nl 同述）。

## 3. 同步后产物（以本节为准）

- 印刷 PDF `La-Lucerna-VOL7-fr-zh-cn.pdf` **12,487,184 字节，8 页**（字节数与同步前相同，系 `mercredi` → `jeudi` 少 2 字符后 PDF 内部偏移/压缩总长未变；SHA 已变），SHA-256 `26baf4c73e2221c9212611096d2ec24cc987839e5b6414d69104ba713ed0ea80`。
- 网页 PDF `La-Lucerna-VOL7-fr-zh-cn-web.pdf` **1,500,650 字节，8 页**（< 7 MB），SHA-256 `debcb40543dd0c6d34262d647013ba4de0a2306152a5856e761326936c4db6f7`。
- `.text.md` **49,725 字节**（相对同步前 −3 字节，恰为 `mercredi` → `jeudi` 一处），SHA-256 `75cc9369e271414948180f5782af70fcf305e20fd4c996e07078188ac3e898eb`。
- SVG 变化（相对同步前）：仅 p8 `7a99aad173d286c903497b8e4b1436fe48b44b9b292c6f70d2f99d73c43f595c` → `515a5b761f0615b2d518d6c427be1fac2d0fee2ff250bfa2553420411039658e`；p1/p2/p3/p4/p5/p6/p7 逐字节未变。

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
| 答案键 `117. B (决赛在 29 日星期日)` | —（`expl.py` 只存注记，题号由构建生成） | 0* | 1 | 1 | 1 |
| 答案键 `119. C (混合委员会在 26 日星期四失败)` | —（同上） | 0* | 1 | 1 | 1 |

- 注：Q117 题干整串在 SVG/print/web 文字层中因折行分为两行（`... A. dimanche 22` / `B. dimanche 29　C. jeudi 26`），故整串计数为 0；各片段均在位，`C. jeudi 26` 计数如上（与 fr-es/fr-nl 同类现象）。`*` 答案键在 SVG 原始计数为 0，系答案行在 SVG 内按行断开为多个 `<text>` 元素、注记中文在换行处断开所致；print/web 文字层与 `.text.md` 均为 1，在位无误（同类断行现象见 D2）。
- 版目录内 `mercredi 26` 在产品层 0 命中；仅剩 `proofread-round2.md:20/21/23/97` 引述修前提干的历史文字（round2 记录称 Q117C 为本轮唯一问题并指向核心层修复），系历史校对记录，非产品层残留，未改动。
- D1/D2/L1 在位未动（`expl.py:135` box_senat、`:270` n_fill5f、`:289` n_gp3）：
  - D1 `法案送交混合委员会。`——源码 1、p6 SVG（归一化）1、print/web（plain 与 `-layout`）各 1、`.text.md` 1。
  - D2 `去 Futuroscope 看法国小姐晚会`——源码 1、p8 SVG（归一化）1、print/web 各 1、`.text.md` 1；SVG 原始计数为 0 系跨 `<text>` 元素断开所致（与答案键同类现象）。
  - L1 `四个不定式：choisir`——源码 1（`expl.py:289`，第 99 题键注记，按 PRINT_NOTES 未印入 P8，与核心版一致）；P7 语法点以中文印为「*语法｜四个不定式 — gagner, voter, s'illuminer, choisir.*」（`.text.md` 行 899），故 `四个不定式：choisir` 全串不印在 P7/P8/print/web，此为设计，非缺失。旧串 `法案回国民议会。` / `去电影院看场电影` / `四个时态：choisir` 五层全 0。
- print/web 文字层：`pdftotext`（plain）各 49,956 字节逐字节一致；`-layout` 各 105,377 字节逐字节一致（`cmp` 通过；同步后两版互比 0 行差异）。
- 同步前后变化证据：`.text.md` diff 恰 1 行（L989）；freeze diff 同步前→同步后 p1–p7 每页 +0/−0、p8 仅 +1/−1 字符串（恰为一处换词），新增 CJK 0；SVG 仅 p8 变化（见 §三）。（同步前 print PDF 文字层未单独存快照，故未做印/网前后逐行 diff；以上三项已锁定恰一处变化。）

## 5. 门禁（`run_gates_q117.py`，RC=0，全绿；日志 `gates-q117.log`、JSON `gates-q117.json`）

- freeze baseline **8/8**（逐页 OK；核心 SVG 未被改动，core integrity OK）。
- freeze diff 对核心版：新增 CJK **2628** 个（与 Q58 同步态同值）；新增拉丁字符串 257（中文讲解层 fan-out 设计）。
- p8 extract 121/150（parse: joined）；p8 compare **CLEAN**，missing=[] extra_count=0 keydiff=[150]（Q150 开放题，预期内）。
- occlusion **0 flags**（自检 6 类阳性对照全触发，干净对照静默）。
- print/web 文字层逐字节一致，pdftotext 各 **49,956 字节**，`-layout` 各 **105,377 字节**，equal=True。
- P8 keys-zone 最小字号 **11.25pt**（print/web 均同；达 SOP §1.1 目标值）。
- TO-FILL 0/0/0/0；VOL.8 16 处。
- boxtitle：40 titles，384 body lines，**0 DEFECT / 0 OBSERVE / 0 marginal**。
- spill_sweep：33 boxes，127 candidates，**0 SPILL**（127 OBSERVE）。
- 栏头出框扫查（`sweep_fr_zh_cn_q117.py`，right>1890 或 y>2690）：**0 flags**。
- P8 卡面目检（`q117-crop.png` / `q119-crop.png`）：Q117 题干 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26` 完整、无溢出、无重叠；Q118 亦完整；Q119 `... A. lundi 16　B. mercredi 18　C. jeudi 26` 未动；答案区 `117. B (决赛在 29 日星期日)`、`119. C (混合委员会在 26 日星期四失败)` 在 print/web 文字层在位，答案键 B 不动。p1–p7 SVG 与同步前逐字节相同，卡面由同一 SVG 重渲，未重看（改动只在 p8）。

## 6. 未做与锁释放

- 未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`、未改核心、未碰其他周、未手改 `index.json`、未发 Discord。
- 未 import 任何 content*.py（构建只用本版 run.py/render.py + tools/webpdf.py + 导出器 stub）。
- 锁释放：2026-12-02T10:53Z 前后；释放前读 `owner.txt` 校验为本人 token `fr-zh-cn-sync-q117 2026-12-02T10:42:00Z pid-42112` 后删除。
- 清理：`freeze-baseline/` 构建副本（27M，可复现）已于门禁通过后删除；`svg-before/`（同步前 SVG 快照）与 `text-before.md` 保留。
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P8 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小）与 §十二（Q117 同步记录；并注明 §四同步前与在盘一致、无 fr-nl 式漏更新）。

## 7. 工作记录

- 本目录：`sha-before.txt`、`svg-sha-before.txt`、`text-before.md`、`content8.py.before`、`svg-before/`、`take-lock.sh`、`take-lock.log`、`lock-token.txt`、`render-q117.sh`、`render-q117.log`、`run-q117.log`、`render-py-q117.log`、`webpdf-q117.log`、`export-q117.log`、`text-q117.md`、`text-old.md`、`text-diff-q117.txt`、`sha-after.txt`、`svg-sha-after.txt`、`run_gates_q117.py`、`gates-q117.log`、`gates-q117.json`、`freeze-diff-q117.json`、`freeze-diff-pre-post.json`、`freeze-diff-pre-post.log`、`freeze-baseline-q117.json`、`p8-extract-q117.json`、`p8-compare-q117.json`、`occlusion-q117.json`、`2026-w50-fr-zh-cn.json`（boxtitle/spill 输出）、`sweep-q117.log`、`sweep_fr_zh_cn_q117.py`、`verify_q117.py`、`verify-q117.log`、`print-q117.txt` / `web-q117.txt` / `print-q117-layout.txt` / `web-q117-layout.txt`、`q117-crop.png`、`q119-crop.png`、`work-log.md`。
- 同步完不等于定稿：须另派 round2 全量校对（SOP §8.4）后方可重新交付。

## 8. 此前同步（Q58，2026-12-01 22:54–22:56）

按 core-fr fix2（Q58 canonical 为 Lille，14:22 裁决）全量重渲染，详见 `hidden_files/w50/scratch-fr-zh-cn-sync/SYNC-LOG.md` 与 KIT §十一。Q58 三处 Lille 在位；同步后产物 print 12,487,184 字节 `86982ed8e326364945bf6181d588497e40dcb1b2cd03815f065b45095b57af6b`、web 1,500,640 字节 `68ab94628c7538cbe5aeb634f9fc02e618fbe939a8bc5bce58c62218866e319f`、`.text.md` 49,728 字节 `b138c6f67256155791a85fbebdac8451677e8cf50ce4db5fc5b03908d72ab70f`、P8 SVG `7a99aad173d286c903497b8e4b1436fe48b44b9b292c6f70d2f99d73c43f595c`。门禁全绿（freeze 8/8、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0 DEFECT、sweep 0、print/web 文字层一致、P8 11.25pt）。
