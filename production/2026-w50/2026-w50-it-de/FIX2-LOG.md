# FIX2-LOG — 2026-w50-it-de（2026-12-05）

- 版：2026-w50-it-de（目标语 it，读者母语 de），VOL.7，刊期 2026-12-07–2026-12-13
- 任务：只修 round2 问题 R2-2（Q18 歧义），R2-1（Nota 词汇 5 词）由 core-it fix9 另修、**本任务未动**；重渲染 + 全部门禁
- **结论：已完成（2026-12-05 07:19 UTC）——源码唯一一处改动（Q18 题干加
  "(andare)" 提示，答案键 "andiamo" 不动），单锁 attempt 455 取到，
  render-fix2.sh 全绿（run.py TOTAL 150、render.py、.text.md 重导），
  三产物新 SHA 见 §4；全部门禁绿（freeze baseline 8/8、p8 CLEAN
  keydiff=[150]、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print/web
  文字层逐页一致、P8 最小字号 9.75pt、text.md 答案 150 distinct、19 项
  修复核查全 true），8 卡目检逐张通过，Q18 新题干在 P2 卡片上可见；
  WEEKLY-KIT.md 已更新。修完 ≠ 定稿，仍须 round3（另派）。**

## 1. 改动原文（唯一一处，content12.py:243）

- 改前：`"Noi ___ al mercatino di Bolzano.", instr="Einsetzen", size=20, gap=8)`
- 改后：`"Noi ___ (andare) al mercatino di Bolzano.", instr="Einsetzen", size=20, gap=8)`
- 体例核对：与 P3 练习 C（content34.py:93–99）一致——`"La Scala ___ (aprire)
  la stagione con «Otello»."`、`"Cinquant'anni fa la Prima ___ (andare) in
  televisione."`、`"Santa Lucia ___ (portare) i doni ai bambini."`、
  `"BookCity ___ (chiudersi) domenica 29 novembre."`，均为“空格 + 括号不定式”
  紧跟填空线后。Q18 同体例。
- 答案键不动：content12.py:242 仍为 `"andiamo", "andare: noi andiamo al
  mercatino"`；P8 答案 18 仍为 `18. andiamo — andare: noi andiamo al
  mercatino`（.text.md 与 P8 卡片均核实）。
- 未动 R2-1：P2/P4/P6 词汇表行（il presepe / il pareggio / la rimonta /
  il girone / la copertura）及相关课文、练习、答案均未改；除 content12.py
  这一行外无任何源码改动（`grep "Noi ___ al mercatino" content12.py` 改后
  0 命中；改前三产物 SHA 与 round2 报告逐字节一致，见 products-before.sha）。
- 未运行 `dump_reg.py`（禁令）；未改任何其他生产文件。

## 2. 渲染锁：单锁，attempt 455 取到（07:18:33 UTC）

- 只认 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/render.lock.d`；
  未查/未取 `tools/render.lock.d`。
- token `it-de-fix2-2026-12-05T07:10:51Z`，1 秒前台紧轮询，
  2026-12-05 07:10:51–07:18:33 UTC（455 次，未达 20 分钟 cap）。
- 等待记录（`wait-lock-single.log` 全文）：
  - 07:10:51–07:11:52 持锁 `de-pt-fix2 2026-12-05T07:04:05Z pid-15194`
  - 07:11:56–07:12:52 持锁 `en-sync-B-ja-2026-12-02T22:30:00Z-pid11149`
  - 07:13:03–07:18:33 持锁 `sync-E-B2-fr-zh-cn-2026-12-05T07:04:19Z pid-15574`
  - 07:18:33 锁空闲，attempt 455 取到，owner.txt 读回验 token 一致。
- 未删 stale、未碰他人 owner.txt。

## 3. 渲染（07:18:35–07:19:24 UTC）

- 渲染前内存：`free -m` available 1239 MB（≥500 MB 门）。
- `render-fix2.sh` 全绿：run.py rc=0（TOTAL 150，ALL DONE；仍有一条
  `!! FLOW OVERFLOW [P8-keys] col 3 y=2546 need 30 bottom 2552` 警告，与 KIT
  既有裁定一致：良性，P8 卡片目检确认 Q150 注记完整、与页脚间隔清晰）、
  render.py rc=0、export_it_A.py rc=0（text.md 44,999 B，1323 行，150 题）。
- SVG 指纹：仅 p2 变化（`f2ca56a4…`，旧 `4fdb6366…`）；p1/p3/p4/p5/p6/p7/p8
  与渲染前逐字节一致（见 svg-before.sha / svg-after.sha）。
- 锁 07:19:27 UTC 验 token 后释放（rm owner.txt + rmdir），无残留、无存活
  run.py/render.py 进程。

## 4. 三产物新指纹

| 产物 | 大小 | SHA-256（全） |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-de.pdf` | 12,073,925 B | `08012f6fd80e2b138414ae463d59ce453cf827af6baf6196ba8c0a17641857cd` |
| 网页 PDF `La-Lucerna-VOL7-it-de-web.pdf` | 1,074,546 B | `e0334a4f04be74e3ba7c9857d397904572d6ca1375f92338aee531a5999ad1eb` |
| 文本 `2026-w50-it-de.text.md` | 44,999 B / 1323 行 | `d2cc55cb3e38b8bc96662ab40cfe98a3bd027f87a94a01c3e811e752f45ee824` |

- 增量与旧版一致：print +11 B、web +23 B、text +9 B（"(andare)" 9 字节；
  web 另含字体裁切差异）。旧指纹 print `d0fc012c…` / web `0ac19154…` /
  text `9102fec2…` 已作废。
- 两份 PDF 均为 8 页，1462.5×2025 pt。

## 5. 门禁（`run-gates-fix2.py`，07:19–07:20 UTC，`gates-fix2.json`）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline（版内自复现） | **8/8 byte-identical**，rc 0（p2 新值 `f2ca56a4…`，其余与 round2 一致） |
| freeze.py diff（核心 vs 版内 SVG） | 新增 CJK 44（全 U+3000 全角空格）；新增 Latin **381**（较 fix1/round2 的 380 多 1：Q18 题干串旧串去、新串加，净 +1） |
| p8.py extract（版内 P8 SVG） | **150/150 记入**，rc 0 |
| p8.py compare（核心 vs 版内 P8） | **CLEAN**，missing=[]，extra=[]，keydiff=**[150]**（仅 Q150 开放题合法适配） |
| occlusion_audit.py（版内 svg） | 自检 OK（6 类植入全触发，干净对照静默）；**0 flags**（版内 0，core 0，NEW vs core 0） |
| boxtitle_check.py（版内） | **0 DEFECT**，24 标题，207 正文行，0 OBSERVE，0 marginal |
| spill_sweep.py（版内） | **0 SPILL**，29 框，61 候选，全 OBSERVE |
| print/web 文字层逐页一致 | `pdftotext -layout` 逐字节一致（各 100,673 B）；plain pdftotext 各 45,796 B 逐字节同（fix1 为 45,787 B，+9 B 恰为 "(andare)"）；PyMuPDF 各 93,984 B，8 页逐页相等 |
| P8 最小字号 | 印刷与网页均为 **9.75 pt**（等于 SOP §1.1 下限） |
| .text.md 答案附录 | **150 条，150 distinct**，missing=[]，extra=[] |
| 修复字符串核查（19 项） | **全 true**：fix1 的 14 项仍全 true；新增 Q18 三项——新题干在 text.md（`"18. Noi ___ (andare) al mercatino di Bolzano."`）、print PDF、web PDF 均在，旧题干在 text.md 0 命中；键 `"18. andiamo — andare: noi andiamo al mercatino"` 在 text.md |

- 门禁前后 SVG sha256 与 `svg-after.sha` 一致；未运行 `dump_reg.py`；未改任何
  生产文件（除本 LOG 与 KIT 更新）。

## 6. 8 卡目检（2026-12-05 07:20 UTC，cards/ P1–P8 逐张看过）

| 卡 | 所见 | 结论 |
|---|---|---|
| p1-prima | 刊头、横幅、头条、ADESSO TU 1–6、LA SETTIMANA、IN QUESTO NUMERO、球场照片 + 说明、IN BREVE 三条意大利语；页脚 “Seite 1 von 8” | 无溢出/重叠/压字 |
| p2-vita | **Q18 现为 “Noi ___ (andare) al mercatino di Bolzano.”**（B 组第 3 题，一行排满、无折行、无溢出）；Gubbio 18.20 三处；Zajicek 画 + 说明；练习 A–D 齐全；页脚 “Seite 2 von 8” | 无溢出/重叠/压字；Q18 修复在卡片上可见 |
| p3-cultura | Verdi 肖像 + 说明；练习 C 体例可见（Q40 “(aprire)”、Q41 “(andare)”、Q42 “(portare)”、Q43 “(chiudersi)”），与 Q18 新体例一致 | 无溢出/重叠/压字 |
| p4-sport | 积分表、15 轮赛程表、练习 A–D（47–64）；Nota 框未动（R2-1 待 core-it fix9） | 无溢出/重叠/压字 |
| p5-giovani | Mina 1960 照片 + 说明；Q80 题干意大利语；练习 A–D（65–82） | 无溢出/重叠/压字；页中留白为版式，非缺陷 |
| p6-approfondimento | “Nel ranking stagionale l'Italia è **6ª** con 9,214 punti.”；条形图与积分一致；练习 83–100 | 无溢出/重叠/压字 |
| p7-lingua | 语法三栏、ERRORI TIPICI 4 项、FRASI 8 句、Manzoni 肖像 + 说明、下期预告框 | 无溢出/重叠/压字 |
| p8-valutazione | 150 题练习 A–H、答案区全 150 条、分隔符 “— SEITE N —”×8；答案 18 “andiamo – andare: noi andiamo al mercatino”在位、键未变；Q150 注记完整、与页脚间隔清晰（FLOW OVERFLOW 警告良性已确认）；Vermeer 图 + 说明 | 无溢出/重叠/压字 |

## 7. 工作文件

- 本 LOG：版内 `FIX2-LOG.md`。
- 门禁与核查日志：
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-de-fix2/`
  （`products-before.sha` / `svg-before.sha` / `products-after.sha` /
  `svg-after.sha` / `render-fix2.sh` / `run-fix2.log` / `render-fix2.log` /
  `textmd-fix2.log` / `render-fix2-mem.log` / `wait-lock-fix2.sh` /
  `wait-lock-single.log` / `lock-token.txt` / `run-gates-fix2.py` /
  `gates-fix2.json` / `gates-fix2.log` / `freeze-diff-de.json` /
  `p8-extract-de.json` / `p8-compare-de.json` / `occlusion-de.json` /
  `boxtitle-de/` / `spill-de/` / `freeze-baseline/` / `print.txt` / `web.txt` /
  `print-plain.txt` / `web-plain.txt`）
- 版内 scratch 空目录
  `/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-it-de/scratch-it-de-fix1/`
  未用（freeze --out 按任务书指 hidden_files scratch）。

## 8. 工作纪律

- 未做 git 操作：无 reset、无 stash、无 push、无 lint --write；未碰其他周、
  未动其他版。共享仓内其他文件的未提交改动（他版 agent 在跑）未碰。
- 修完 ≠ 定稿：R2-1（Nota 5 词）仍待 core-it fix9；全部修完后须 round3
  独立全量校对一整轮零问题才算定稿。
