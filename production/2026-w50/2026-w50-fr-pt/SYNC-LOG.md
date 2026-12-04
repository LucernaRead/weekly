# SYNC-LOG — 2026-w50-fr-pt 同步核心 fix3（Q117 干扰项 C 星期修正）

- **同步员**：fr-pt Q117 同步员；任务时间：2026-12-02 05:19–05:41 EST（10:19–10:41 UTC）。
- **依据**：父线同步任务；核心 fix3（`core-fr/FIX3-LOG.md`，2026-12-02 07:51 UTC 落袋）；SOP 本地版 commit 1462daca。fr-en、fr-de 同步已完成，修法与核验口径照抄其 SYNC-LOG。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-pt-sync-q117/`（本轮 `take-lock-q117.sh` / `build-q117.sh` / `gates-q117.sh` / `pre-sync/` 快照 / `pre-sync-sha256.txt` / `pre-sync-print.txt` / `pre-sync-web.txt` / `take-lock-q117.log` / `lock-token.txt`）。
- **本 KIT 不宣布定稿**：同步完不等于定稿，须另派 round3 独立校对从头全量重校（SOP §8.4）。

## 一、同步前产物核验（与 KIT 记录一致，已核对再动手）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-pt.pdf`（8 页） | `fba0f408482d7b3dd7729e584633ed51888a8a6f200aa2b6907ab8a831056317` | 11,030,614 B |
| web `La-Lucerna-VOL7-fr-pt-web.pdf`（8 页） | `2c4cdfc7c2fbc5222dd5be11302ba6a66fc4c2385d65d1a5573dd5a98708b88a` | 1,131,880 B |
| `.text.md` `2026-w50-fr-pt.text.md` | `107453527ab3895d9ed9f0a7b5158869d2a4287d73f997a88a8efeb46cab0b3f` | 50,439 B |
| SVG p8 `p8-exercices.svg` | `a17fb0bf2958b9800b2a5b61f8d824b31fd29d6e5e7194790ce23de5d4065208` | — |

- 上述四项与 `WEEKLY-KIT.md` §四（Q58 同步后指纹）逐字节相符；p1–p7 SVG SHA 亦与 KIT 一致（见 `pre-sync-sha256.txt`）。
- 预同步 print/web `pdftotext -layout` 各 106,471 字节，逐字节一致。
- 核心 fix3 产物（引自 `core-fr/FIX3-LOG.md` §3）：print `493db9bb1008676a67eb3aea67e9e5e639c05045d524a297eccbfc3a9ed41de2`、web `2b1fd97551528751c5e75d2115a9995e1f81720e6fc0394f9227a187da1a891f`、`.text.md` `5cfb66dd7bdea7e05854b3237b84ba1298091c51011658a66bd7ceacb49311a2`。

## 二、源码改动（恰好 1 行，已做；渲染待续派）

| # | 文件 | 改前 | 改后 | 依据 |
|---|---|---|---|---|
| 1 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. mercredi 26` | `... C. jeudi 26` | 核心 fix3 唯一改动；11 月 26 日实为星期四（`TZ='Europe/Paris' date -d 2026-11-26` → Thursday） |

- 与 `pre-sync/content8.py` diff 恰好 1 行（101c101）。
- 改后 `content8.py` SHA `9c32961cfd77370888b6ec17244b4a372b50eadcd7d3ace3c9a5770c714086c4`，与 fr-de 同步后 `content8.py` SHA 完全一致（两版共用同一核心层源码）。
- 答案键不动：117 仍为 B（`dimanche 29`）；Q119（`content8.py:103`，`C. jeudi 26`）本已正确，未动；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），未动。
- 核心未动；未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`；未碰其他周、未手改 `index.json`。

## 三、第 1 轮取锁记录（2026-12-02 10:20:38–10:40:49 UTC，未取到锁，20 分钟 cap 停手）

- 锁：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/render.lock.d/owner.txt`；token `fr-pt-sync-q117 2026-12-02T10:20:38Z pid-22647`（见 `lock-token.txt`）。
- 取锁方式：noclobber 原子建 `owner.txt`，5 秒紧轮询 240 次（20 分钟 cap），超时停手；未删/覆盖任何他人锁，未 rmdir 共享锁目录。
- 锁主换手：`fr-es-sync-…-7777`（10:20）→ `nl-fanout-B-2026-12-02T10:05:45Z`（~10:21）→ `it-pt-fix1-2026-12-02T10:15:14Z`（~10:22）→ `core-ko-fix4-…-20611`（10:23–10:26）→ `fr-nl-sync-q117`（10:26–10:30，另一 Q117 同步）→ `de-pt-fix1-render-2026-12-02T1023Z`（~10:30）→ `fr-it-sync-2026-12-02T10:22:55Z`（10:31:43 起，超时时仍持有，已持 ~9 分钟）。
- 无一满足 stale 条件（持有者均 <30 分钟且有渲染进程），未强行取锁。
- 渲染前内存 available 1,158MB（≥500MB 门）、磁盘 45G 可用；渲染门满足，但未进入渲染。
- 停手时复核：三产物 SHA 与 §一完全一致，**未变**；`.text.md` 第 989 行仍为旧 Q117 行（重导待渲染后）。

## 四、续派待办

1. 源码改动已在位（§二），续派**无需重改**，先复核 `diff pre-sync/content8.py content8.py` 恰 1 行。
2. 取锁（noclobber 原子建 `owner.txt`，新 token；5 秒轮询、20 分钟 cap）。脚本已备好：`scratch-fr-pt-sync-q117/take-lock-q117.sh`（重跑前须更新 token 时间戳——脚本每次运行自动生成新 token）。
3. 持锁后跑 `build-q117.sh`（`run.py` → `render.py` → `webpdf.py` → `.text.md` 重导，导出头：标题 `Le Lucerna　SEMANÁRIO FRANCÊS VOL.7`、副标题 `Semana de 7–13 de dezembro de 2026　150 exercícios　A2–B2　Textos em francês　Explicações em português`；预期 `.text.md` diff 恰 1 行 L989），再跑 `gates-q117.sh`（freeze baseline 8/8、freeze diff 对核心与 pre/post、p8 extract/compare、occlusion、boxtitle、spill、栏头扫查、print/web 文字层一致、P8 最小字号）。
4. 五层验证 Q117（源码/SVG/print 文字层/web 文字层/`.text.md`：`mercredi 26` 各层 0、`jeudi 26` 各层在位），Q119 与答案键 B 不动。
5. 更新本日志 §五（同步前后 SHA、门禁结果、五层验证）与 `WEEKLY-KIT.md` §四（新 PDF SHA/大小、P8 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小）及 §九（Q117 同步记录）；锁释放前读 `owner.txt` 校验为本人 token 后只删 `owner.txt`。
6. 同步 ≠ 定稿：完成后另派 round3 全量校对（SOP §8.4）。

## 五、续派完成（2026-12-02 10:41:53–10:53:29 UTC，第 2 轮取锁，45 分钟 cap）

### 取锁时间线

- 第 2 轮 token `fr-pt-sync-q117 2026-12-02T10:41:53Z pid-43718`（`lock-token.txt` 已刷新，脚本 `take-lock-q117-45min.sh`，5 秒轮询、540 次/45 分钟 cap）。
- 锁主换手：`ja-fr-fix1 2026-12-02T10:22:31Z pid-24245`（10:41–10:43，取锁时正在跑 `render.py`）→ `fr-zh-cn-sync-q117 2026-12-02T10:42:00Z pid-42112`（10:43–10:46）→ `it-ru-render-2026-12-02T10:43:12Z-pid45447`（~10:46–10:47）→ `it-nl-fix1-render-2026-12-02T1038Z`（10:47:35–10:51）→ **10:51:54 attempt 120 取到锁**，等待约 10 分钟。
- 无一满足 stale 条件（持有者均 <30 分钟且有渲染进程），未强行取锁。渲染前内存 available 1,074MB（≥500MB 门）、磁盘 45G 可用。

### 渲染（10:51:58–10:53:02 UTC，全 rc=0）

- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=2116.0）。唯一警告 `HEAD TOO WIDE [P6-ex]` 为 FIX1 已裁定非缺陷（见 KIT §四），未新增警告。
- `render.py` rc=0 → print PDF 11,030,614 B；`webpdf.py` rc=0 → web PDF 1,131,892 B（50,728 text bytes）；`.text.md` 重导 rc=0，diff 恰 1 行 L989（`117. … C. mercredi 26` → `C. jeudi 26`）。

### 同步前后 SHA

| 产物 | 同步前 | 同步后 | 大小（后） |
|---|---|---|---|
| print `La-Lucerna-VOL7-fr-pt.pdf`（8 页） | `fba0f408…56317` | `64e887116dec76bf75f2295308c4f7b224c4e9af48472924427c7a07ffab57af` | 11,030,614 B（与旧同字节数，SHA 已变） |
| web `La-Lucerna-VOL7-fr-pt-web.pdf`（8 页） | `2c4cdfc7…8b88a` | `b8b37518030c09c9caa3d2d172d9d42fa8f8352e8d8a33ca6cac9390af25b9ad` | 1,131,892 B（+12 B） |
| `.text.md` `2026-w50-fr-pt.text.md` | `10745352…cab0b3f` | `f60d1c7db18b4a80fa2a99dd17da55e4d89b61bc99f4aa5c7df6e848f4317df4` | 50,436 B（−3 B） |
| SVG p8 `p8-exercices.svg` | `a17fb0bf2958b9800b2a5b61f8d824b31fd29d6e5e7194790ce23de5d4065208` | `64c7dd4fed89d804a0ab41a0ad1e6d4b475e81f8c39518e0a4e9354e59a8ea32` | — |

- p1–p7 SVG 与 pre-sync 快照逐字节相同（仅 p8 变化，与 Q117 所在页一致）。

### 门禁结果（`gates-q117.sh`，10:53:05–10:53:29 UTC，GATES_EXIT=0，全绿）

- freeze baseline（core-fr 重跑）：**8/8** SVG 逐字节一致；core  shipped SVG 未被改写。
- freeze diff 对核心版：rc=0，新增拉丁串 472（均为葡语讲解层）、新增 CJK 41（全 U+3000），与 Q58 同步后相同。
- freeze diff pre-sync → post-sync：rc=0，p1–p7 零增减；p8 仅 +1/−1 串：新增 `C. jeudi 26`、移除 `C. mercredi 26`。
- p8 extract：印出注记集 **121/150**（parse: joined）；p8 compare（对核心版 P8）：**CLEAN，missing=[]、extra_count=0、keydiff=[150]**（#150 写作题，core 法语键 vs 本版葡语键，FIX1 已裁定预期差异，非门禁失败）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：40 titles、278 body lines，**0 DEFECT、0 OBSERVE、0 marginal**。
- spill：33 boxes、112 candidates，**0 SPILL**（112 OBSERVE，均非溢出；首条 `[observe] 'que lui.'` 与旧版同）。
- 栏头扫查（right>1890 或 y>2690）：**0 flags**。
- print/web 文字层：`pdftotext -layout` 各 106,471 字节，逐字节一致；无 layout 版各 50,728 字节，逐字节一致（旧 50,731 B，−3 B 与 `mercredi`→`jeudi` 一致）。
- P8 最小字号（PyMuPDF）：print/web 均为 **11.25pt**（506 spans，0 个 <11.25pt），达 SOP §1.1 目标值。

### 五层验证 Q117（`mercredi 26` 各层 0，`jeudi 26` 各层在位）

| 层 | `mercredi 26` | `jeudi 26` | 备注 |
|---|---|---|---|
| 源码 `content8.py` | 0 | 2 | Q117:101 + Q119:103（Q119 本已正确） |
| SVG `p8-exercices.svg` | 0 | 2 | Q117 与 Q119 各一处 `C. jeudi 26`（pre-sync：`jeudi 26` 1 处、`mercredi 26` 1 处） |
| print 文字层 | 0 | 4 | P1 导读 `jeudi 26 novembre`、P6 正文、Q117、Q119 |
| web 文字层 | 0 | 4 | 同 print |
| `.text.md` | 0 | 4 | L41（P1 导读）、L105（P6）、L989（Q117）、L993（Q119） |

- 答案键不动：117 仍为 B（`dimanche 29`）；Q119（:103，`C. jeudi 26`，B1 键 C）未动。
- 未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`；未碰其他周、未手改 `index.json`。
- 锁于 10:54:29 验 token 后释放（仅删 `owner.txt`，锁目录留空）。**同步 ≠ 定稿，须另派 round3 全量校对（SOP §8.4）。**

---

# SYNC-LOG — 2026-w50-fr-pt 同步核心 fix4（round4 F7 + F8）

- **同步员**：fr-pt sync fix4；任务时间：2026-12-02 13:35–14:10 EST（18:35–19:10 UTC）。
- **依据**：父线同步任务；核心 fix4（`core-fr/FIX4-LOG.md`，2026-12-02 16:13 UTC 落袋）；fr-pt `proofread-round4.md` §2.1 F7（重大）+ §2.2 F8（中等）；SOP 本地版 commit 1462daca。round4 未定稿，本版此前交付已被协调员撤销，待本次同步 + 重校后恢复。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-pt-sync-fix4/`（本轮 `take-lock-fix4.sh` / `build-fix4.sh` / `gates-fix4.sh` / `pre-sync/` 快照 / `pre-sync-sha256.txt` / `pre-sync-print.txt` / `pre-sync-web.txt` / `take-lock-fix4.log` / `lock-token.txt`）。
- **本 KIT 不宣布定稿**：同步完不等于定稿，须另派 round5 独立校对从头全量重校（SOP §8.4）。

## 一、同步前产物核验（与 KIT §四一致，已核对再动手）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-pt.pdf`（8 页） | `64e887116dec76bf75f2295308c4f7b224c4e9af48472924427c7a07ffab57af` | 11,030,614 B |
| web `La-Lucerna-VOL7-fr-pt-web.pdf`（8 页） | `2fc7b236681599139b03fb2c7e80f688db449e89a62db53db93db2045c9402de` | 1,131,885 B |
| `.text.md` `2026-w50-fr-pt.text.md` | `f60d1c7db18b4a80fa2a99dd17da55e4d89b61bc99f4aa5c7df6e848f4317df4` | 50,436 B |
| SVG p2 `p2-vie.svg` | `6638714d870c1cb357274d50d41ebddf9800670902464c3566d620ce60de9cbf` | — |
| SVG p6 `p6-politique.svg` | `4d266248b85ddc95d36a73b5f3a08b9d13a8f32bf9bbf203da1a0bb2b8bb4f91` | — |
| SVG p8 `p8-exercices.svg` | `64c7dd4fed89d804a0ab41a0ad1e6d4b475e81f8c39518e0a4e9354e59a8ea32` | — |

- 上述与 `WEEKLY-KIT.md` §四（F6 重渲染后指纹）逐字节相符；其余 5 张 SVG SHA 亦与 KIT 一致（见 `pre-sync-sha256.txt`）。
- 预同步 print/web `pdftotext -layout` 各 106,471 字节，逐字节一致；无 layout 各 50,728 字节，逐字节一致。
- 核心 fix4 产物状态：core-fr 源码已修（FIX4-LOG §2：源码旧串 0 残留），其渲染由 `core-fr-fix4-render2` 另行完成（本轮取锁时正在持锁渲染，见 §三）。

## 二、源码改动（恰好 2 行；葡语讲解层无对应句，未动）

| # | 文件 | 改前 | 改后 | 依据 |
|---|---|---|---|---|
| F7 | `content56.py:103`（P6 首段） | `…la suspension de la réforme des retraites de 2023, rétablie par le Sénat, refusée par les députés.` | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` | 核心 fix4 F7；参议院取消暂停、议员维护暂停（FIX4-LOG §0） |
| F8 | `content12.py:171`（P2 圣诞段末句） | `Et le budget moyen des cadeaux, c'est environ 471,60 euros.` | `Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` | 核心 fix4 F8；Cofidis / CSA 2026-11-04 礼物单项平均 340 €（FIX4-LOG §0） |

- 与 `pre-sync/` 快照 diff 恰好 2 行（103c103、171c171）。
- 改后 `content12.py` SHA `46ce535771b02af73b2f8cb1e72510646a386ed82989b5614fc098445b797221`，与 core-fr `content12.py` SHA **完全一致**；`content56.py` SHA `da518512f6b4ef3451e48f7c65290f5cfeadb7a4d017cc269af7c4a06df51d45`，与 core-fr 仅差 137 行既有 fanout 差异（`e6.head(E["head_lire"], 22)` vs 核心 25，FIX1 栏头字号补丁，见 KIT §五）——F7 行本身与核心逐字相同。
- 葡语讲解层：`expl.py` 中无 F7/F8 两句的对应译文（仅无关的 `m_senateur` / `n_senat201` / `n_read3` 等条目），故未动 `expl.py`；F7/F8 句均为法语核心层原文。AST 解析通过（`ast.parse` content12/56，无语法错误）。
- Q63（F6）未动：`expl.py:288` `n_photo2`「Os alunos votaram」仍在位（复核见 §五）。
- 未动：Q79–84、Q92 及其他任何题目、正文、讲解层；未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`；未碰其他周、未手改 `index.json`。

## 三、取锁记录（2026-12-02 18:37:16–19:06:23 UTC，29 分钟等待）

- 锁：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/render.lock.d/owner.txt`；token `fr-pt-sync-fix4 2026-12-02T18:37:16Z pid-9030`（见 `lock-token.txt`）。
- 取锁方式：noclobber 原子建 `owner.txt`，5 秒紧轮询 540 次（45 分钟 cap）；**attempt 347 取到锁**，等待约 29 分钟。未删/覆盖任何他人锁，未 rmdir 共享锁目录。
- 锁主换手：`core-fr-fix4-render2 2026-12-02T18:36:10Z pid=8121`（18:37–18:42，取锁时正在跑 `render.py`）→ `fr-zh-tw-fix-q63`（~18:42–18:51）→ `fr-ru-sync-q117`（~18:51–19:02）→ `zh-cn-render6c-es-a`（~19:02）→ `zh-cn-render6c-es-b`（~19:03）→ `en-fix6`（~19:04）→ `it-sync-A`（~19:05）→ **19:06:23 取到锁**。
- 无一满足 stale 条件（持有者均 <30 分钟且有渲染进程），未强行取锁。
- 磁盘事件：18:54 取锁日志写盘报一次 `Disk quota exceeded`（tee 报错，循环本身未中断）；2 分钟后重测写盘恢复（瞬时峰值，df 107G/150G、43G 可用，配额线 ~105G 已用）。按红线未硬锤、未删他人文件。渲染前内存 available 948MB（≥500MB 门）、磁盘 43G 可用。

## 四、渲染（19:06:28–19:08:20 UTC，全 rc=0）

- `run.py` rc=0（TOTAL 150，按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23；P8 keys 流止于 col 3 y=2116.0）。唯一警告 `HEAD TOO WIDE [P6-ex]` 为 FIX1 已裁定非缺陷（见 KIT §四），未新增警告。P2 特写流终值 y=1488/1540——F8 新句多约 1 行，仍在限内。
- `render.py` rc=0 → print PDF 11,030,673 B；`webpdf.py` rc=0 → web PDF 1,131,945 B（50,771 text bytes）；`.text.md` 重导 rc=0，diff 恰 2 行（L211 F8、L683 F7）。

### 同步前后 SHA

| 产物 | 同步前 | 同步后 | 大小（后） |
|---|---|---|---|
| print `La-Lucerna-VOL7-fr-pt.pdf`（8 页） | `64e88711…56317` | `c56dbae273eac3204dd5f7e19bd77c93910d7cfd17e3b74cdfdeead483f161a4` | 11,030,673 B（+59 B） |
| web `La-Lucerna-VOL7-fr-pt-web.pdf`（8 页） | `2fc7b236…c9402de` | `3f14db1b956676cbc511153d4fc2c70861067459034354dcf89d59852f1af743` | 1,131,945 B（+60 B） |
| `.text.md` `2026-w50-fr-pt.text.md` | `f60d1c7d…cab0b3f` | `9f48531f943b383c0d40245146af84e7596bb30470c520de24886cb08b10545c` | 50,477 B（+41 B） |
| SVG p2 `p2-vie.svg` | `6638714d…` | `6526d5e05ac8b14b67e9d2d8c93a2c5e462719705f4296cec90a2a3a058446d5` | — |
| SVG p6 `p6-politique.svg` | `4d266248…` | `e98b5e16823a46797326dc1eb213ce2ff6ba6ca2d956788554581d73b55891e0` | — |
| SVG p8 `p8-exercices.svg` | `64c7dd4f…` | `64c7dd4fed89d804a0ab41a0ad1e6d4b475e81f8c39518e0a4e9354e59a8ea32`（不变） | — |

- p1/p3/p4/p5/p7 SVG 与 pre-sync 快照逐字节相同（仅 p2/p6 变化，恰为 F8/F7 所在页）。

### 门禁结果（`gates-fix4.sh`，19:08:29–19:09:10 UTC，全绿）

- freeze baseline（core-fr 重跑）：**8/8** SVG 逐字节一致（p2/p6 核心新 SHA 与本版新 SHA 相同）；core shipped SVG 未被改写。
- freeze diff 对核心版：rc=0，新增拉丁串 472（均为葡语讲解层）、新增 CJK 41（全 U+3000），与 Q117/F6 后相同；各页 +/− 串数与 round4 记录一致。
- freeze diff pre-sync → post-sync：rc=0，仅 p2/p6 变化——p2 新增 3 串（`2026.`、`baromètre Cofidis / CSA de novembre`、`cadeaux, c'est 340 euros, selon le`）、移除 1 串（`cadeaux, c'est environ 471,60 euros.`）；p6 新增 1 串（`de 2023, annulée par le Sénat, défendue`）、移除 1 串（`de 2023, rétablie par le Sénat, refusée`）。
- p8 extract：印出注记集 **121/150**（parse: joined）；p8 compare（对核心版 P8）：**CLEAN，missing=[]、extra_count=0、keydiff=[150]**（#150 写作题，core 法语键 vs 本版葡语键，FIX1 已裁定预期差异，非门禁失败）。
- occlusion：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- boxtitle：40 titles、278 body lines，**0 DEFECT、0 OBSERVE、0 marginal**。
- spill：33 boxes、114 candidates，**0 SPILL**（114 OBSERVE，均非溢出；候选数 112→114，系 F8 句变长新增 2 条，首条仍为 `[observe] 'que lui.'`，与旧版同）。
- 栏头扫查（right>1890 或 y>2690）：**0 flags**。
- print/web 文字层：`pdftotext -layout` 各 106,691 字节，逐字节一致；无 layout 版各 50,771 字节，逐字节一致（旧 50,728 B，+43 B 与两句改动一致）。
- P8 最小字号（PyMuPDF）：print/web 均为 **11.25pt**（506 spans，0 个 <11.25pt），达 SOP §1.1 目标值。

## 五、五层核验 F7/F8 + F6 复核

| 层 | 旧串 `471,60` | 旧串 `rétablie par le Sénat` | 旧串 `refusée par les députés` | 新串 F7 | 新串 F8 |
|---|---|---|---|---|---|
| 源码 `content*.py` / `expl.py` | 0 | 0 | 0 | `annulée par le Sénat` 1、`défendue par les députés` 1 | `340 euros, selon le baromètre Cofidis / CSA de novembre 2026` 1 |
| SVG `p2-vie.svg` / `p6-politique.svg` | 0 | 0 | 0 | `annulée par le Sénat` 1（`défendue` 行末 + 次行 `par les députés.`，换行所致，见注） | `340 euros` 1、`Cofidis / CSA` 1 |
| print 文字层 | 0 | 0 | 0 | `annulée par le Sénat` 1（同上换行） | `340 euros` 1、`Cofidis / CSA` 1 |
| web 文字层 | 0 | 0 | 0 | `annulée par le Sénat` 1（同上换行） | `340 euros` 1、`Cofidis / CSA` 1 |
| `.text.md` | 0 | 0 | 0 | `annulée par le Sénat, défendue par les députés` 1（L683） | `340 euros` 1（L211） |

- 注：F7 整句在 SVG/print/web 中因行末换行拆成两行——SVG 元素 `de 2023, annulée par le Sénat, défendue` + 下一元素 `par les députés.`；print/web L573–574 同样拆分。故整串 grep 在这三层计 0 是换行伪影，`défendue` 与 `par les députés` 各 1 处且相邻，已逐项核对在位，非缺失。
- 版内旧串全扫（源码/SVG/`.text.md`，不含 `__pycache__`）：唯一残留命中在 `proofread-round4.md`——校对记录原文引用缺陷句，属历史审计记录、非交付层，不改。
- 卡面目检：P2 卡（`cards/p2-vie.png`）F8 新句完整无溢出；P6 卡（`cards/p6-politique.png`）F7 新句完整无重叠。
- **F6 复核**：`expl.py:288` `n_photo2`「Os alunos votaram」仍在位；`.text.md` 中 0 处（预期：Q63 注记不印出，`PRINT_NOTES` 跳过 63，见 KIT §十）；Q63 键 B 未动；P5/P8 的 Jeunet 引用未动（均属 Q123/日程正当引用）。

## 六、收尾

- 未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`；未碰其他周、未手改 `index.json`。
- 锁于 19:09:10 验 token 后释放（仅删 `owner.txt`，锁目录留空）。
- `WEEKLY-KIT.md` §四指纹已刷新为本次实测（print `c56dbae2…`、web `3f14db1b…`、`.text.md` `9f48531f…`、p2/p6 新 SHA），并新增 §十一（fix4 同步记录）。
- **同步 ≠ 定稿，须另派 round5 全量校对（SOP §8.4）。**

