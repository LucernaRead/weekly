# SYNC 日志 — 2026-w50 it-zh-cn（同步 core-it build 16：fix9 + fix10）

- 版：it-zh-cn（目标语意大利语，读者母语简体中文），VOL.7，刊期 2026-12-07–2026-12-13
- 执行：sync 员；日期 2026-12-05（UTC；America/Toronto 2026-12-05 午后）
- 目标：解决 proofread-round3 唯一未决项 **R3-1**（Nota 词汇 5 词不在本版课文正文），把本版同步到核心最新 build **16**（fix9 build 15 + fix10 build 16）。只同步 R3-1 相关核心改动 + 同批核心 build 的其他改动（fix10 Q18 题干），未顺手修版内其他观察项。
- 工作目录：版目录 `production/2026-w50/2026-w50-it-zh-cn/` + scratch
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-zh-cn-sync/`。
  未 commit、未 push、未跑 lint --write、未碰 rebase/stash/推循环、未动其他版/其他周、未动核心、未运行 dump_reg.py。
- **状态：同步完成——源码、渲染、门禁、卡面复核全部通过。同步完成 ≠ 定稿：定稿须另派独立第 4 轮全量校对，一整轮零问题才算定稿。**

## 前情：接手时盘上状态（先核验，再动手）

- 任务书给定的在盘三产物 SHA 与实测逐字节一致（10:56 版本）：print `c12d751c…` 13,335,713 B、web `da0719f2…` 1,377,804 B、text `1e4df28a…` 44,434 B。
- 前员 it-sync-C 已把 fix9+fix10 的 6 处源码改动落到本版（`apply_fix9fix10.py`，见 `scratch-it-sync-C/WORK-LOG.md`），并于 10:55–10:56 渲染出盘上三产物；门禁、目检、SYNC-LOG/KIT 因 cron 超时中断未做。本轮**未重跑 `apply_fix9fix10.py`**（改动已在位，重跑会因新句已存在而断言失败），而是逐项独立复核源码 + 重渲染 + 全部门禁 + 卡面复核。
- 本版无 SYNC-LOG.md（本次新建）；FIX1-LOG / FIX2-LOG 已读完：R3-1 未被 FIX1/FIX2 修过（两轮日志均明记 P-05 不动、待核心 fix9）；fix2 五层（附录 137/138/140 中文）仍在位，未重做（见下文复核）。

## 1. 核心侧最新 build 确认

- 盘上核心即 build 16，与 FIX10-LOG 逐字节一致：print `0b566ad7…` 12,066,379 B、web `719354c1…` 1,067,157 B、text `90914e84…` 44,032 B；核心 SVG 哈希与 FIX10-LOG 一致（p2 `45f190bd…`、p4 `565470fd…`、p6 `68758d92…`、p8 `71ddf923…`）。
- build 14 → 16 的核心改动，按 FIX9-LOG / FIX10-LOG 逐项核对，只有以下两批，别无其他：
  - fix9（build 15）：5 句正文插入（R3-1）。
  - fix10（build 16）：Q18 题干加 `(andare)` 一处；答案键未动。

## 2. 源码同步逐项核实（本轮独立复核，改动已在位）

| # | 核心改动 | 本版源码位置 | 核实 |
|---|---|---|---|
| 1 | P2 加句 `In molte piazze c'è anche il presepe, con le statuine e le luci.` | `content12.py:170` | 新句 ×1，旧锚 `in piazza Navona a Roma.")` ×0 ✓ |
| 2 | P4 加 `— due pareggi senza gol`（复数 pareggi） | `content34.py:124` | ×1，旧锚 ×0 ✓ |
| 3 | P4 加 `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.` | `content34.py:126` | ×1，旧锚 ×0 ✓ |
| 4 | P4 加 `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` | `content34.py:127` | ×1，旧锚 ×0 ✓ |
| 5 | P6 加 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` | `content56.py:126` | ×1，旧锚 ×0 ✓ |
| 6 | Q18 题干 `Noi ___ (andare) al mercatino di Bolzano.` | `content12.py:243–244` | 新题干 ×1，旧裸题干 ×0；键 `andiamo` 在位 ✓ |

- 讲解层未动：6 处改动全是冻结意大利语正文/题干，中文讲解一字未改。
- 遗留态复核（build 16 一致）：P6 印 `6ª`（源码 `:184`）、P2 `18.20` ×3、`17.30` ×0、`7ª` ×0（渲染后 SVG + text.md 均验）。

## 3. R3-1 解决核实：Nota 词汇现已全部在课文正文

- 方法：round3 的 `nota_check3.py`（原样复制为本 scratch 的 `nota_check_sync.py`），同一口径（逐页课文正文、剥离译注行、单复数变体）。
- 结果：P1/P2/P3/P5/P6 全部 IN PROSE；P4 `capolista` / `rimonta` / `girone` / `rigori` IN PROSE；仅 `pareggio` 仍被脚本报 MISSING——**脚本已知局限，非新缺失**：该词在正文以正确复数 `pareggi` 出现（`…Sassuolo–Napoli 0–0 — due pareggi senza gol.`，text.md:405），脚本的变体生成对 `-ggio` 词干有 bug（`pareggio` → `pareggii`，多一个 i），与 round3 报告的 `finalista → finalisti` 同类局限。已手工核实 `pareggi` 在 P4 课文正文（译注行已剥离）×1。
- 结论：R3-1 的 5 词现已全部在课文正文（presepe、pareggi、rimonta、girone、copertura）。fix2 五层仍在位：text.md 含 `阳性，不是阴性` / `阴性复数` / `未完成虚拟式`，P8 SVG 未变（`522b1977…`，与 FIX2 相同）。

## 4. 渲染（取锁 → run.py → render.py → webpdf.py → export）

- 锁：仅 goals 侧 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/render.lock.d`（`wait-lock-sync.sh`，5 秒紧轮询，上限 1000 轮 ≈ 83 分钟；未删/未改他人 owner.txt，未做 stale 清理）。
- 等锁：18:17:01Z 启动，第 510 轮 19:00:22Z 取到（token `it-zh-cn-sync 2026-12-05T18:17:01Z pid=19080`，读回验过）；期间锁主依次为 ko-pt-render → nl-sync-b-ko → zh-cn-sync-c → zh-cn-fr-fix1m01 → nl-sync-b-pt → zh-tw-fanout-d-it → nl-de-render → ru-fanout-B → ko-nl-fix1 → zh-tw-sync-a → zh-tw-fanout-d-it。
- 内存门：取锁后 available 1480MB（≥500MB，通过；渲染脚本内再验 1400MB）。
- 渲染 19:00:36–19:04:39Z（`render_one_sync.sh`，即 C9 渲染脚本拷到本 scratch、日志改指本 scratch）：`run.py` rc=0（TOTAL 150，0 FLOW OVERFLOW / HEAD TOO WIDE）→ `render.py` rc=0 → `webpdf.py` rc=0（45,144 text bytes）→ `export_it_c.py` rc=0 → `verify_fix9fix10.py` rc=0（6ª/18.20 遗留校验 + fix9 五句 + fix10 题干，text.md 与 print PDF 双验）。
- 放锁：19:05Z，验自己 token 后释放（owner.txt 已删，锁目录留空）；随后锁由他人接手（未动）。

## 5. 重渲复现性：与 10:56 前员渲染逐项比对

| 产物 | 10:56（前员） | 本轮重渲 19:02–19:04 | 结论 |
|---|---|---|---|
| SVG 8 页 | postsync-svg-C9-zh-cn.txt | 逐字节相同 | ✓ run.py 确定性复现 |
| 印刷 PDF | 13,335,713 B `c12d751c…` | 13,335,713 B `c12d751c…` | ✓ 逐字节相同 |
| 正文 text.md | 44,434 B `1e4df28a…` | 44,434 B `1e4df28a…` | ✓ 逐字节相同 |
| 网页 PDF | 1,377,804 B `da0719f2…` | 1,377,801 B `c3d98995…` | △ 差 3 B，见下注 |

- 网页 PDF 注：`webpdf.py` 跨次运行**不逐字节确定**——本轮重渲后又单独重跑一次得 `a6ee329e…` 1,377,803 B（三次运行三值：1,377,804 / 1,377,801 / 1,377,803 B）。三次的提取文字层均为 45,144 B，且本轮 print/web 文字层逐页相同（见 §6），差异只在二进制封装层（字体子集化），不影响内容。**现行网页 PDF 以本轮 `c3d98995…` 为准**；此后核对网页 PDF 须以文字层为准，不以 SHA 为准。
- 卡片 SHA：P1 `33cc45e0`（与 FIX2 相同）、P2 `6240d5d4`（新）、P3 `77cd6873`（同）、P4 `010c0ec9`（新）、P5 `68f6f7e8`（同）、P6 `0ff8a3d1`（新）、P7 `3431ed99`（同）、P8 `a24663e0`（同）。仅 P2/P4/P6 变——恰好是 fix9+fix10 改动的 3 页，与源码改动范围一致。

## 6. 门禁逐项结果（全部独立重跑，本 scratch 有日志）

| 门 | 工具/方法 | 结果 |
|---|---|---|
| freeze baseline 8/8 | `tools/freeze.py baseline`（--out 指本 scratch） | **PASS 8/8，rc=0**。核心 SVG 前后重哈希未动 |
| freeze diff 核心 vs 版 | `tools/freeze.py diff`（无 --strict-cjk） | **PASS rc=0**。新增 CJK **2476 字**（与 FIX2/round3 相同——同步加的是意大利语，CJK 零新增）；新增拉丁串 **247**（round3 为 260，−13：P2/P4/P6 的 reflow 回声随同步消失，回到 FIX1 的 246 + FIX2 的 +1）；p2 +51/−26、p4 +47/−23、p6 +38/−24（round3 的 −28/−38/−31 已复原）；核心 fix 串 17.30/7ª/18.20/6ª 在 diff 中均为 0 |
| p8 extract 150/150 | `tools/p8.py extract` | **PASS**。本版 150/150 |
| p8 compare vs 核心 | `tools/p8.py compare` | **CLEAN**。missing=[]，extra=[]，keydiff=[150]（Q150 写作题，无键，信息性） |
| occlusion audit | `tools/occlusion_audit.py`（--selftest） | **0 flags**，本版与核心各 0；自检 OK（6 类植入全部触发，干净对照静默） |
| boxtitle check | `tools/boxtitle_check.py` | **0 DEFECT**。24 标题，228 正文行，0 OBSERVE，0 marginal |
| spill sweep | `tools/spill_sweep.py` | **0 SPILL**。29 框，86 候选，86 OBSERVE |
| header-overflow sweep | `sweep_it_C.py`（right>1890 或 y>2690） | **0 flags**（注：首跑 rc=2 系门禁脚本拷到本 scratch 后路径未跟上——`sweep_it_C.py` 仍在 C scratch；拷入后重跑 rc=0） |
| print/web 文字层逐页一致 | PyMuPDF 逐页 + pdftotext | **PASS**。PyMuPDF 逐页 8/8 相同；pdftotext 各 45,144 B，逐字节相同 |
| P8 最小字号 ≥9.75pt | PyMuPDF 逐 span | **PASS**。print 与 web 最小值均为 **9.75pt**（恰为下限），keys 区最小值亦 9.75pt |
| .text.md 答案附录 150 distinct | 脚本统计 | **PASS**。150 个不同题号，missing=[]，extra=[]；TO-FILL 7 处；`6ª` ×3、`7ª` ×0、`18.20` ×3、`17.30` ×0 |
| 冻结裁决 adjudicate | `adjudicate_it_c.py` | **rc=1（工具本身的手工复核出口码），逐项已裁决——见下节**。Layer B（渲染串）：未解释 REMOVED **0**、ADDED **0**，干净 |

### adjudicate rc=1 的逐项裁决（非本轮同步引入）

该脚本规则为“有未解释字面即 exit 1，供人工复核”（无自动 PASS）。13 条未解释字面全部是 FIX1/FIX2 已有且已记录的讲解层改动，无一条来自本次同步（本次同步 CJK 零新增、拉丁串不增反降）：

- REMOVED 3 条：核心 content8.py 的 Q117/118/119 答案键意大利语原句（`Il mercatino del Duomo apre il 1º dicembre` / `La finale di Sanremo Giovani è l'11 dicembre` / `Gli emendamenti alla manovra sono circa 6.558`）——FIX1 已将其答案简析改写为中文（`米兰大教堂圣诞市场12月1日开市。`等），键值（1º/11/6.558）未动；`p8.py compare` CLEAN 佐证键一致。
- ADDED 10 条：全部是 FIX1/FIX2 的中文讲解串（137/138/140 三句、117/118/119 三句、答案 100、P2/P5 E TU? 两句、P5 练习桥接句），FIX1-LOG/FIX2-LOG 逐条有据。
- CODE-DIFF 4/3：版内 render.py 与核心 render.py 的 docstring 差异 + 核心路径字面——代码文件说明文字，非渲染文本；自 fan-out 起即存在。
- 结论：裁决 FAIL 仅为该工具对既有讲解层的复核出口码；渲染层（Layer B）0/0 干净，本次同步未引入任何未解释串。

## 7. 卡面复核（P2/P4/P6，本轮重渲卡片逐张看过）

| 卡 | 所见 | 结论 |
|---|---|---|
| P2 `6240d5d4` | 新句 `In molte piazze c'è anche il presepe, con le statuine e le luci.` 在 mercatini 段末干净呈现；译注框仍在第三栏顶（核心 build 15 同款版式，FIX9-LOG 已裁定干净）；Q18 新题干 `Noi ___ (andare) al mercatino di Bolzano.` 干净呈现，无重排；18.20 三处、E TU? 三行末句号已依附 | 通过，无溢出/重叠/压字 |
| P4 `010c0ec9` | `due pareggi senza gol`（赛果段）、`sogna la rimonta sulla Lazio capolista`（德比段）、`l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.`（欧战段末）三句均干净呈现；译注框 `la capolista · il pareggio · la rimonta · il girone · i rigori` 在第三栏完整；积分榜 7 行、第 15 轮赛程表、练习 47–64 齐全 | 通过，无溢出/重叠/压字 |
| P6 `0ff8a3d1` | 新句 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` 在税制段干净呈现；UEFA 框印 **6ª**；柱状图、练习 83–100 齐全；中栏译注框下留白与核心 build 15/16 同款，属版式 | 通过，无溢出/重叠/压字 |

其余 5 卡 SHA 与 FIX2 逐字节相同（P1/P3/P5/P7/P8），未重看（源码未动页）。

## 三产物指纹（同步后新值；旧值见下注）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-zh-cn.pdf` | 13,335,713 B | `c12d751c3dc757c1a45075134ab5137be2c6a79b2b1cdd4b941d6674fd6c86ea` |
| 网页 PDF `La-Lucerna-VOL7-it-zh-cn-web.pdf` | 1,377,801 B | `c3d989957106916d4cc4aef2871e75c865375db6cff44b4edd3e4671af80bed6` |
| 正文 `2026-w50-it-zh-cn.text.md` | 44,434 B，1329 行 | `1e4df28a24f6936c945815ff4b68ee38feeb15d6d99acac4d50df497c15a7fb2` |

注：FIX2 旧值——print 13,335,492 B `5727be9e…`、web 1,377,586 B `fab51e9e…`、text.md 44,073 B `2c29b6d7…`（round3 核对基准）。网页 PDF 另有 10:56 值 1,377,804 B `da0719f2…`（见 §5 注：webpdf 跨次运行不逐字节确定，以本轮 `c3d98995…` 为准）。

## 未定稿声明

同步完成 ≠ 定稿。R3-1 已解决（5 词全部进课文正文，门禁全绿，三卡面复核通过）；TO-FILL 7 处仍待填数；须另派独立第 4 轮全量校对，一整轮零问题才算定稿。
