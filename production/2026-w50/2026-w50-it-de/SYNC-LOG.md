# SYNC-LOG — 2026-w50-it-de（意大利语周报 VOL.7 · 德语讲解版）fix9+fix10 同步

## fix9+fix10 同步——core-it build 15/16 落地后重渲染（2026-12-05）

- 任务：it-sync-A（A 组 en/de/fr/es），把 core-it fix9（build 15：
  P2 `il presepe`、P4 `il pareggio`/`la rimonta`/`il girone`、P6
  `la copertura` 五词补入正文）+ fix10（build 16：Q18 题干加
  `(andare)`，`content12.py:243`，键 `andiamo` 不变）同步进本版。
  核心已于 2026-12-05 10:09 UTC round8 零问题定稿（build 16）。
- 源码改动（5 处，与核心逐字一致；讲解层未动）：`content12.py:170`
  presepe 句、`content34.py:123` pareggi 句、`content34.py:125`
  rimonta 句、`content34.py:126` girone 句、`content56.py:125`
  copertura 句。Q18 题干 `(andare)` 本版 round2 已有，未再改。
  改后逐行与核心核对，5 句正文 + 题干均与核心 build 16 逐字节
  相同，键 `andiamo` 不变。
- 渲染：10:32:01–10:33:02 UTC（锁 `hidden_files/w50/render.lock.d`，
  token `it-sync-A-2026-12-05T10:25:51Z pid=28123`，四版同一持有内
  串行）。run.py rc=0（TOTAL 150）、render.py rc=0、export rc=0；
  内存 1,667 MB。核验（空白归一化后计数）：6 串在 SVG 与 text.md
  各 ×1，旧裸题干 ×0；p8 SVG 与同步前逐字节相同
  （`277b2617…`）。SVG 仅 p2/p4/p6 变，p1/p3/p5/p7/p8 字节不变。
- 门禁（全部独立重跑，全绿；核心快照为 build 16）：freeze
  baseline **8/8**；freeze diff rc=0（新增 CJK 44、Latin 380）；
  p8 extract **150/150**、p8 compare **CLEAN**（missing=[]、
  extra=[]、keydiff=[150]）；occlusion **0 flags**；boxtitle
  **0 DEFECT**（24 titles，207 body lines）；spill **0 SPILL**
  （29 boxes，63 candidates，63 OBSERVE）；print/web 文字层各
  **46,167 B** 逐字节相同；P8 最小字号 **9.75pt**；`.text.md`
  答案 distinct 150。头条溢出扫查 0 flags。
- 目检（8 卡全看过，本轮）：p2 presepe 句 + Q18 `(andare)` 在位；
  p4 三句在位；p6 copertura 句在位；p1/p3/p5/p7/p8 无变化、无
  溢出、无遮挡。P8 答案 18 仍为 `andiamo`。
- 新产物：print `La-Lucerna-VOL7-it-de.pdf` 12,074,130 B，
  sha256 `4f8c1d51cc6e88ef4919664e1149baa71f759e2d6738ac2e0abf65802076f004`；
  web 1,074,762 B，
  `5a8f9d7dd9f1dbef2f0527a38b54ad2a1434d904d11d73b8b65b3147c33956a0`；
  text.md 45,351 B，1323 行，
  `ce68c6a06c5cecdb28049cf39bbeb5060b05d1c4a0ea41cf590a120b2038b0b1`；
  cards 合计 7,105,633 B。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
  日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-fix910-all.log`、
  `render-fix910-de.log`、`freeze-baseline-fix910-de.json/.log`、
  `freeze-diff-de.json`、`p8-extract-de.json`、`p8-compare-de.json`、
  `occlusion-de.json`、`boxtitle-de/`、`spill-de/`、`gates-fix910-de.json/.log`、
  `postsync-fix910-svg-de.txt`、`core-svg-snap-de/`、
  `sweep-fix910.log`、`normgrep.py`）。
