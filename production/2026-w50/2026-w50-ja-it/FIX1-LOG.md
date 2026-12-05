# FIX1-LOG — W50 ja-it 修复（F1 + M3；F2 未改——见 §2 证据）

- 版：`2026-w50-ja-it`（日本語目標 × イタリア語母語、VOL.7、刊期 2026-12-07–2026-12-13）
- 修复员：ja-it fix1，2026-12-02
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-it-fix1/`
- 版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ja-it/`
- 问题来源：`proofread-round1.md`（2026-12-02 16:23，未定稿：F1、F2 阻断；M3 轻微）
- 改前三产物（与 round1 报告逐字节一致）：
  - print PDF `Lucerna-VOL7-JA-IT.pdf`：`fc3566ee386daf69c0ab60a1359d224505261bad98b9135e68b2b84a48905514`，19,413,749 B
  - web PDF `Lucerna-VOL7-JA-IT-web.pdf`：`e86e8da0a0c3a284a638bd099b7329f6dc814ff3ee6569ae303f9452c7ef0f5c`，2,320,034 B
  - `.text.md`：`b234f563f9ee03db8492b7a59a4bc6b2b1a59e0d2b42ad2c927ae68c71eab319`，53,323 B
  - 改前 8 SVG 快照：本目录 `p1..p8 *.svg`；改前 hash 清单：`prefix-hashes-fix1.txt`

## 0. 任务范围

- 修 F1（3 处）、F2（任务书列 6 处）、M3（1 处）；M2 不改；TO-FILL 1–6 不动。
- **实际执行：F1 全修、M3 全修；F2 一处未改。**理由见 §2：独立核实证明 round1 的 F2 前提是错的——本版现行写法（展演 12月12日夜、13日无競技无展演）与 ISU 官方时间表一致；按任务书改 F2 会把正确内容改错，包括把 Q118 的正确答案 B 改成错误答案 A。**此为本轮最重要结论，请协调员复核并立即知会 core-ja fix2（其正在并行对 core-ja 做同一 F2「修复」）。**

## 1. F1 独立核实（修前，2026-12-02 新鲜来源）

**结论：2戦合计正确，6戦合计错误。**与 core-ja fix1 结论一致。

- **ISU 官方**（isu-skating.com, "Figure It Out: How the ISU Grand Prix Series Works"）：
  - "As an athlete or team, you can compete in a maximum of two Grand Prix events during the season."
  - "First place gets 15 points, second place gets 13 points, third place gets 11 points, fourth place gets nine points, and so on. Those points are added together across your Grand Prix events to determine who qualifies for the Final."
  - "For example, if you win both your Grand Prix events, you get the maximum 30 points and your place in the Final is secured."
- **ISU 官方**（isu-skating.com, "The ISU Figure Skating Grand Prix Series Explained"）：系列赛共 6 站，但每人最多 2 站；"Skaters can compete in a maximum of two events of the series"。
- **US Figure Skating**："Each athlete or team is eligible to score points in up to two of the six scheduled events."
- 本报数字自证：島田麻央 30 = 15+15、中井亜美 30 = 15+15、千葉百音 28 = 15+13、三浦佳生 28 = 15+13——皆为两站组合；若为 6 戦合计，上限应为 90，领跑者 30 分不可能排第一。

### 1.1 F1 改动（3 处，最小改法）

| 位置 | 改前 | 改后 |
|---|---|---|
| `content56.py:155`（P6「GPのポイント」框） | `シリーズポイント — 6戦の合計点` | `シリーズポイント — 2戦の合計点` |
| `content8.py:80`（P8 F141–144 匹配选项 a） | `6戦の合計点` | `2戦の合計点` |
| `content8.py:85`（P8 答案 143 意大利语注释） | `シリーズポイント = il totale dei punti di 6 gare a` | `シリーズポイント = il totale dei punti di 2 gare a` |

- Q143 的 key 不变（仍为 a）；答案键、数字均不受影响。
- 改后全版源码核查：`6戦` 清零（`grep -n '6戦' content*.py` 无命中），`6 gare` 清零；`2戦の合計点` 恰为上述两处日文位置。
- 改后 SVG 核验（run.py 重渲后，文本节点拆分故按相邻节点核对）：P6 前一节点 `— 2` + `戦の合計点`；P8 前一节点 `a. 2` + `戦の合計点`；P8 答案注释 `= il totale dei punti di 2 gare a` 完整出现。

## 2. F2 独立核实（修前，2026-12-02 新鲜来源）——前提不成立，未改

### 2.1 结论

**round1 的 F2 是错的，本版现行写法是对的。展演（エキシビション / gala）在 12月12日（土）夜（当地时间 21:00–23:00），12月13日（日）无競技、无展演（仅场外会议）。**因此 6 处一处未改：

| 任务书所列位置 | 本版现行写法 | 核实结论 |
|---|---|---|
| `content34.py:179`（P4 总结栏） | 競技 12/10–12、12日夜展演、13日无競技无展演 | ✓ 与 ISU 时间表一致，不改 |
| `content34.py:37`（P3 日历） | `12日（土）GPファイナル最終日` | ✓ 競技最终日确为 12日，不改 |
| `content56.py:179`（P6 图表说明） | `GPファイナルは、12月10日から12日までです。` | ✓ 競技 12日止，不改 |
| `content8.py:27`（P8 Q118 题干，key B） | 最終日 12月12日（A. 日 B. 土），key B | ✓ B 正确；改成 A 会是错答案，不改 |
| `content34.py:225`（P8 答案 61 注释） | `Niente gare né gala il 13 dicembre; gala la sera del 12 dicembre` | ✓ 正确，不改 |
| `content8.py:26`（P8 答案 118 注释） | `Ultimo giorno della finale del GP: 12 dicembre (sabato)` | ✓ 正确，不改 |

星期核验（`date -d`，Asia/Tokyo）：12月10日木、12日土、13日日——与版内一致。

### 2.2 证据（按权威性排序）

1. **ISU 官方时间表（2026-11-03 版，最高权威）**，经 Golden Skate 全文转载（2026-11-29/30 更新，注「All times are local to Chongqing, China (UTC+8). Schedule is subject to change. For the latest updates, see the official ISU schedule」）：
   - 競技：12月10日（木）、11日（金）、12日（土）三天；
   - **12月12日（土）21:00–23:00 Exhibition Gala**；
   - 无 12月13日赛程。Golden Skate 同页 FAQ："The 2026-27 ISU Grand Prix of Figure Skating Final will take place December 10-12, 2026, in Chongqing, China."
   - 来源：https://www.goldenskate.com/events/2026-27-isu-grand-prix-final/
2. **figureskatejapan.com 详细时间表（日本时间）**，与 ISU 时间表逐项吻合（日本比重庆快 1 小时）：
   - 12/12（土）22:00–24:00 JST エキシビション（= 当地 21:00–23:00）；
   - 12/13（日）23:30–25:25 エキシビション**（録）**——即电视台的**录播**，不是现场展演。
   - 来源：https://figureskatejapan.com/competition/gpf2026.html
3. **freshcalendars.com**（引 ISU 2026-11-03 时间表）明确写道："The exhibition is Saturday night in Chongqing (Dec. 12), not Sunday. Sunday, Dec. 13 has only off-ice meetings." / "The ISU timetable marks competition on Dec. 10, 11 and 12… Sunday, Dec. 13 has only off-ice round-table meetings."
   - 来源：https://freshcalendars.com/news/figure-skating-grand-prix-final-2026-schedule-times-chongqing/
4. **ISU 官网赛事页**：日期栏 "10.12-12.12, 2026"；正文 "From 10 to 13 December 2026, the ISU Figure Skating Grand Prix Final lands in Chongqing"——10–13 日是含 13 日场外活动在内的赛事窗口，不是競技/展演日期。
   - 来源：https://isu-skating.com/en/figure-skating/events/eventdetail/isu-grand-prix-final-2026/
5. **Wikipedia "2026–27 Grand Prix of Figure Skating Final"**：Date: 10–12 December；"will be held from 10 to 12 December in Chongqing"；另条 "The 2026–27 Grand Prix and Junior Grand Prix Finals will be held from 10 to 13 December"（窗口口径）。
6. **U.S. Figure Skating**（2026-12-01）："the 2026 ISU Grand Prix of Figure Skating Final taking place Dec. 10-12 in Chongqing, China."

### 2.3 round1 F2 的错误来源分析

- round1 引用的「ISU 官方赛历 December 10-13」只是赛事窗口（含 13 日场外会议），不是展演日期；把窗口末日当成展演日是误读。
- round1 引用的 zutto-sports、skating-journal 等日本球迷站把**电视朝日 12月13日 23:30 JST 的录播**（figureskatejapan 明确标注「録」）当成了现场展演；zutto-sports 同页自相矛盾（首段写「ファイナルは 12月10日～12日」却在日程表列「12/13 14:00 エキシビジョン」，且把 12日误标为「日」），可信度低；「13日 14:00」无任何官方来源支撑。
- 正确的区分：**现场展演 12月12日夜（当地 21:00–23:00 = JST 22:00–24:00）→ 电视朝日录播 12月13日 23:30 JST**。本版写的是现场日期，故正确。

### 2.4 对协调员的请求（须立即处理）

- **请复核本节证据；若复核确认，请立即叫停/纠正正在并行的 core-ja fix2 的 F2 部分**——core-ja 现行写法与本版相同（`content34.py:179` 同句），也是正确的；若按 round1 F2 改 core，会把核心改错，并污染全部 11 个 ja fan-out 版与后续校对。
- 本版 Q118 key B、Q61 key × 均正确，无需任何改动；P3「最終日」指競技最终日，表述成立。
- 若协调员坚持 F2 改法，请以 ISU 官方时间表（2026-11-03）原文为准再定夺，本轮按最高权威来源不改。

## 3. M3 改动（1 处）

- `content12.py:183`（P2）：`東京ミッドタウン日比谷のイルミネーションは、11月12日から始まっています。（3面）` → 删去 `（3面）`（句号结尾）。
- 理由：round1 已核实「日比谷」全版只出现一次，P3 无日比谷内容，指针悬空；删指针为最小改法（不在 P3 补内容，避免引入未经校对的新事实）。
- 其余两处 `（3面）`（`content12.py:123` 广重浮世绘图注、`content12.py:138` 紅葉简讯）未动：二者指向 P3 红叶/文化内容，P1 原始 joined 文本核验仍有 2 处，属有效交叉引用。

## 4. M2 / TO-FILL（未改，按任务书）

- M2（冬歇 19 日/20 日）：暂定观察，版内自洽，不改。
- TO-FILL 1–6：留空，非问题，不动。

## 5. 重渲染与门禁（2026-12-02 21:32–21:40 UTC，续作员 ja-it-fix1-2）

- 渲染前重测内存：取锁时 available 1488MB（≥500MB 门）；21:32 初测曾为 470MB，未取锁硬渲，等内存回升后才动手。
- 渲染锁：`render.lock.d/owner.txt`，noclobber 原子取锁 `ja-it-fix1-2 2026-12-02T21:32:14Z pid-2466`，owner 校验一致后释放（21:34 释放；随后 `fr-sync-D` 取锁，与本版无关，未碰）。
- 全量重渲染（`render-fix1-run2.sh`；注：既有 `render-fix1.sh` 不含 run.py，本轮按任务书补了 run.py 在前）：
  - `run.py` rc=0，TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字）
  - `render.py` rc=0，print PDF 19,413,572 B
  - `webpdf.py` rc=0，web PDF 2,319,859 B、51,039 text bytes
  - `export-textmd-fanout.py it` rc=0，`.text.md` 53,311 B、3997 行
  - 磁盘 EDQUOT 未在渲染中出现；门禁首跑末尾写 gates json 时曾报一次 `Errno 122 Disk quota exceeded`（boxtitle 当时 rc=1、defects=0），属瞬时配额峰值——随后 boxtitle 单跑 rc=0、门禁全量重跑 rc=0 全部通过，见下。
- 门禁（`gates_fix1.py it`，重跑 rc=0，OVERALL: ALL PASS；结果 `scratch-ja-it-fix1/gates/gates-ja-it.json`）：

| 门禁 | 结果 |
|---|---|
| run_log_clean（HEAD/FLOW/BOXTITLE） | HEAD=0 FLOW=0 BOXTITLE=0，TOTAL 150 ✓ |
| freeze repro（8 SVG sha256） | 8/8 ✓ |
| p8 extract | 150/150 ✓ |
| p8 compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期）✓ |
| 单选键分布 | 64 个单字母键 A24/B23/C17 ✓ |
| print/web 文字逐位比对 | 8/8 页，posdiff=0，msdiff=0 ✓ |
| pdftotext 一致 | print = web = 51,039 B，identical ✓ |
| P8 答案区最小字号 | 9.98pt（中位 9.98pt，265 spans；≥9.75pt 门）✓ |
| P8 level-chip vs core | A2 9 / B1 24 / B2 2，两边一致 ✓ |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」✓ |
| spill_sweep | 0 SPILL ✓ |
| occlusion_audit | 0 flags；core 0 flags；NEW vs core 0 ✓ |
| boxtitle_check | 0 DEFECT（44 titles，522 body lines；首跑 rc=1 系瞬时 EDQUOT，重跑 rc=0）✓ |
| 8 卡目检（cards/*.png 逐页看图） | 8/8 通过：P1 无溢出；P2 日比谷句以句号结尾、无（3面）；P3 日历「12日（土）GPファイナル最終日」在位；P4 总结栏「12日夜展演、13日無競技無展演」在位；P5 无溢出；P6 「GPのポイント」框「シリーズポイント — 2戦の合計点」在位、图表说明「12月10日から12日まで」在位；P7 无溢出；P8 Q118「12月12日（A. 日 B. 土）」、141–144 选项 a「2戦の合計点」、答案 143「= il totale dei punti di 2 gare a」、答案 118「Ultimo giorno della finale del GP: 12 dicembre (sabato)」、答案 61「Niente gare né gala il 13 dicembre; gala la sera del 12 dicembre」全部在位，无溢出、无压页脚 |

## 6. 改后三产物（2026-12-02 21:32–21:34 UTC 重建，实测）

| 产物 | SHA-256 | 大小 | 时间（UTC） |
|---|---|---|---|
| print PDF `Lucerna-VOL7-JA-IT.pdf` | `837e6a629cd3f48e6de865d6c00baa8212f0f761e46ccc4177f422ee65575f89` | 19,413,572 B | 21:33 |
| web PDF `Lucerna-VOL7-JA-IT-web.pdf` | `467ba64dd56784270597da5662fef6edd87d59c50d60b2d8183e1bd617b5b2a3` | 2,319,859 B（< 7MB） | 21:34 |
| `.text.md` `2026-w50-ja-it.text.md` | `07f1240e0bcbba7517af60253becc4380452b75432d80cda0c0a177728eb3b00` | 53,311 B、3997 行 | 21:34 |

- 与改前三产物比较：print 19,413,749 → 19,413,572 B（−177 B）；web 2,320,034 → 2,319,859 B（−175 B）；text.md 53,323 B / 3998 行 → 53,311 B / 3997 行（−12 B / −1 行）。三者 SHA 全部变化，符合 F1（3 处）+ M3（1 处）最小改动。
- SVG 同步重建（21:32，run.py）：p1 `5118aa76…defc13`、p2 `76a3ac68…502cf`、p3 `dd225494…5b11d`、p4 `e2496e31…eda7`、p5 `cfff395a…8b768c`、p6 `569a199a…01147aa`、p7 `506b3c74…b5b84b`、p8 `02b35c11…0f2e8b`（完整值见本轮核验命令输出；改前 SVG 快照在工作目录 `p1..p8 *.svg`、改前 hash 清单 `prefix-hashes-fix1.txt`）。
- F1/M3 五层核验（源码 → SVG → print PDF 文字层 → web PDF 文字层 → .text.md）：
  - 源码层：`6戦` 0 命中、`6 gare` 0 命中；`2戦の合計点` 在 content56.py:155、content8.py:80；`2 gare` 在 content8.py:85；content12.py:183 日比谷句无（3面），全版仅 content12.py:123/138 两处有效（3面）保留。
  - SVG 层：P6 前一节点 `— 2` + `戦の合計点`；P8 前一节点 `a. 2` + `戦の合計点`；P8 答案节点 `= il totale dei punti di 2 gare a` 完整；P2 文本节点拼接后日比谷句完整、（3面）0 处。
  - print PDF 文字层（归一化后）：`2戦の合計点`=2、`6戦`=0、`2 gare`=1、`6 gare`=0；日比谷句=1；（3面）=2（仅两处有效引用）。
  - web PDF 文字层：与 print 逐项相同（`2戦の合計点`=2、`6戦`=0、`2 gare`=1、`6 gare`=0；日比谷句=1；（3面）=2）。
  - .text.md 层（归一化后）：`2戦の合計点`=2、`6戦`=0、`2 gare`=1、`6 gare`=0；日比谷句=1；（3面）=2。
- F2 未动确认（本轮重验，源码 + PDF 文字层）：content34.py:179 总结栏、content34.py:37 日历、content56.py:179 图表说明、content8.py:27 Q118（key B）、content34.py:225 答案 61、content8.py:26 答案 118 六处原文一字未改；PDF 文字层「12日（土よう日）の夜は、エキシビションです」=1、「13日（日よう日）は、競技もエキシビションもありません」=1、Q118 题干在位。
- 定稿状态：本轮只做重渲染 + 门禁 + 目检；**未定稿**，定稿由 round2 校对员裁定。

## 7. 交付物与红线遵守

- 未跑 `lint --write`、未 `git add`、未 commit、未 push、未 reset/stash、未碰其他周与 core-ja、未发 Discord。
- 渲染锁：noclobber 原子取锁、owner 校验后释放；临时目录只用 workspace 下 scratch，未用 /tmp 放大文件；渲染前重测内存。
- 未直接 import content*.py（只做 AST/文本核查与 run.py 正常执行）。
