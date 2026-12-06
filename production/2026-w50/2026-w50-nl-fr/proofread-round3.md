# 校对报告 Round 3 — 2026-w50-nl-fr（荷兰语 × 法语读者版）

**定稿：0 处缺陷**

校对员：独立校对（round 3）。校对时间：2026-12-05。SOP 依据：本地 `SOP.md`。
校对对象：sync-A 同步 core-nl build 13 后重渲染产物（2026-12-05 17:43–17:45 UTC，见 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-sync-a/SYNC-LOG.md`）。
只读校对：未改源码、未重渲染、未跑 `lint --write`、未 commit/push、未碰推循环 / stash / 核心 / 其他版。门禁日志见 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fr-round3/`。

---

## 0. 产物核对（SHA 逐字核对，全部与任务书 / KIT §9 / SYNC-LOG.md §4 相符）

| 产物 | 实测 | 结论 |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-fr.pdf` | SHA-256 `d51814f8454da389ec0b323e92f68e2fecf7c247edc3019d800ec5ec6b7a5902`，11,378,732 B，8 页，1462.5×2025 pt | 相符 |
| web PDF `De-Lucerna-VOL7-nl-fr-web.pdf` | SHA-256 `020a6b0cccc0e8735e5b8b0da106791adbdc51cdf3a1d0664175b33659167a26`，1,631,062 B（< 7 MB），8 页 | 相符 |
| `.text.md` `2026-w50-nl-fr.text.md` | SHA-256 `0929a1cfeba94c7da98e836e0267cad58f2c901d0eeaf768a75b05923bc8b59f`，50,600 B | 相符 |
| `ABSTRACT.txt` | SHA-256 `cd8a3b9b8401b94e3a27048aae1cc68c3bd49ddbe3c2714b1c55b50f870378a2`，单行法语摘要 | 与 KIT §9 一致 |
| 8 张 SVG | 哈希与 KIT §9 一字不差（p3 `e4ca29af…`、p4 `ae532055…`、p5 `28355b60…`、p7 `932a0c5b…`、p8 `6f3203cd…` 等） | 相符 |
| 8 张 cards | 字节数与 KIT §9 一致（p1 1,080,959；p8 1,210,201） | 相符 |

- VOL 号：台账 `production/volumes.json` 中 `2026-W50` = 7，刊头/页脚 VOL.7 一致。
- 文字层：print 与 web 两版 `pdftotext`（无 `-layout` 与 `-layout` 两套）逐页比对，8 页全部逐字节一致（`-raw` 合计 48,980 B，SHA-256 `7bf1b76e4ab150fe57939d5b3665c2618ba2fb5edaadb700beda0c1931a435b0`）。web PDF 带原生文字层，可入仓。
- 注：长句在多栏版面中被 `pdftotext` 按栏切断，直接 grep 整句为 0 属提取方式所致——以空白归一化后的 SVG 层 + 分栏文本核实，句子完整在位（见 §2）。

## 1. 机械门禁（全部独立重跑）

| 门禁 | 命令 | 结果 |
|---|---|---|
| `tools/freeze.py baseline` | 重跑构建 + 8 SVG sha256 比对 | **8/8 OK**，shipped SVG 逐字节复现（`freeze-baseline-r3.log`）；shipped core SVG 前后哈希不变 |
| `tools/freeze.py diff` | 核心 build 13 SVG vs 本版 SVG | rc=0；新增拉丁串 445 条（法语讲解层，预期内；与 sync-A 值相同）、新增 CJK 16 个，全为 U+3000 全角空格分隔符；移除串均为核心中文讲解层（`freeze-diff-r3.log`） |
| `tools/p8.py extract` | `--total 150` | core 150 noted、本版 150 noted |
| `tools/p8.py compare` | core vs 本版 | **CLEAN**：missing=[]、extra_count=0；keydiff=[137, 138]（E 翻译题按读者语重定向，informational；round2 的 45 已消除） |
| `tools/occlusion_audit.py` | 全版 SVG | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `tools/boxtitle_check.py` | 全版 | 19 titles、258 body lines、**0 DEFECT**、0 OBSERVE |
| `tools/spill_sweep.py` | 全版 | 27 boxes、51 candidates、**0 SPILL**、51 OBSERVE |

补充独立核验：
- P8 答案最小字号：PyMuPDF 实测 P8 共 395 spans，最小 10.125 pt、中位 10.350 pt，0 spans < 9.75 pt；符合 SOP §1.1 下限 9.75 pt（与核心同值）。
- 练习计数（从 `.text.md` 独立重数）：共 150 题，编号连续 1–150，无缺重（144 行 + 配对题 25–28、141–144 各占 1 行）；按版 P1 10、P2–P6 各 18、P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31；按题型与 KIT §1 一致。P8 范文实测正好 100 词。
- TO-FILL：`.text.md` 中无 `TO-FILL` 字样；`nog niet bekend`、`ter perse` 为截稿前未发生赛事的诚实披露（第 15 轮赛果、Thialf、阿布扎比 F1、年度歌曲得主等），预期内、不是缺陷。
- `.text.md` 中 CJK 表意字 0 个（仅 U+3000 分隔符）。
- 日期星期：`date -d`（Europe/Amsterdam）核实 12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二，全部与正文一致。

## 2. 同步改动五层逐项核实（sync-A 的 11 处：Q36 + F1×4 + F2×5 + F3×1）

### Q36（题干 + 键）

- 题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`、键 `af`：源码 `content34.py:76-77`、SVG p3、print 文字层、web 文字层、`.text.md` L168 各 1 处；旧题干 `Rond 19:50 uur ___ wij samen (aftellen).` 全树 0 处。
- P8 答案 36 印 `36. af —`：SVG p8、print、web 各 1 处。
- 语法：可分动词 `aftellen` 在主句中拆为 `tellen … af`，正确。

### F1 — PSV 主场 4–0（4 处）

| 位置 | 新写法 | 五层 |
|---|---|---|
| P4 正文 | `PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten.` | 源码 `content34.py:116` / SVG p4 ×2 / print / web / `.text.md` L187 |
| Q57 题干 | `PSV ___ (winnen) met 4–0 van Go Ahead Eagles.`（键 `won` 不变） | 源码 `content34.py:181` / SVG p4 / print / web / `.text.md` L223 |
| P7 金句第 5 条 | 引文 `4–0 van Go Ahead Eagles` + 译文 `Le PSV gagne 4–0 à domicile contre les Go Ahead Eagles et mène avec 32 points.` | 源码 `content7.py:122` / SVG p7 / print / web / `.text.md` L402 |
| Q138 源句 + 法语答案 | 同上（`à domicile`） | 源码 `content8.py:71-72` / SVG p8 / print / web / `.text.md` L441 |

- 旧写法 `0–4 bij Go Ahead Eagles` / `gagne 4–0 à l'extérieur` 全树 0 处（`.text.md` 仅剩 1 处 `à l'extérieur`，是 Q50 AZ 客场胜布拉格斯巴达的正确表述，与 PSV 无关）。
- 事实独立复核（2026-12-05 当日新鲜来源）：psv.nl 官方赛后 «in eigen huis … 4-0»、«in het Philips Stadion»；ga-eagles.nl «in het Philips Stadion … 4-0»；sportradar «PSV Eindhoven defeated Go Ahead Eagles 4-0 at Philips Stadion»。2026-11-28 周六，Philips Stadion，主场 4–0，确认无误。

### F2 — Top 40 官方榜第 48 周（5 处）

| 位置 | 新写法 | 五层 |
|---|---|---|
| P3 正文音乐段 | `Flower In A Hurricane stijgt tien plaatsen naar nummer 7. Last Christmas van Wham! en All I Want for Christmas Is You van Mariah Carey staan deze week nog niet in de Top 40.` | 源码 `content34.py:21` / SVG p3 / print / web / `.text.md` L138 |
| Q41 题干 | `Flower In A Hurricane ___ (klimmen) naar nummer 7.`（键 `is geklommen` 不变） | 源码 `content34.py:89` / SVG p3 / print / web / `.text.md` L175 |
| Q45 题干 + 键 | `Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen.`，键 5 → **6**，法语简析 `L'écart entre la 7e et la 1re place est de 6 places` | 源码 `content34.py:98-99` / SVG p3 / print / web / `.text.md` L181；P8 答案 45 印 `45. 6 —`（SVG p8 / print / web 各 1 处） |
| P7 完成时例句 | `Flower In A Hurricane is geklommen naar nummer 7.` | 源码 `content7.py:35` / SVG p7 / print / web / `.text.md` L359 |
| Q107 题干 | `Flower In A Hurricane ___ (klimmen) naar nummer 7.`（键 `is geklommen` 不变） | 源码 `content7.py:43` / SVG p7 / print / web / `.text.md` L364 |

- 旧写法 `Last Christmas … klimt naar nummer 21` / `komt opnieuw binnen op nummer 26` 全树 0 处。
- 事实独立复核（2026-12-05 当日新鲜来源）：top40.nl 官方新闻 «Baby Doll blijft stevig op 1»——Baby Doll 第 4 周居首；«Flower In A Hurricane … stijgt tien plaatsen naar nummer 7 en is daarmee de snelste stijger van de week»。Q45 算术 7−1=6 正确。round2 已逐位扫过官方 week-48 全榜 1–40（Last Christmas 与 Mariah Carey 本周不在榜），本轮复核关键位 #1/#7 与官方新闻稿一致，无反证。
- 未动项：Q124 干扰项 A `nummer 21` / C `nummer 26`、键 B（Babydoll #1）保留不动，`.text.md` L423、卡面 P8 均在位，正确。

### F3 — 3voor12 现在时（1 处）

- P5 正文：`Vrijdag 4 december is het 3voor12 Song van het Jaar-festival … spelen live. Stemmen kan vanaf 9 november — op het festival hoor je welk liedje het Song van het Jaar is.`——源码 `content56.py:17` / SVG p5 / print / web / `.text.md` L235 各 1 处；旧过去时 `was het 3voor12` 全树 0 处。音乐节 12-04 周五（`date -d` 已核星期），截稿日 11-30 之后，现在时正确。

### 版内层修复保留核实（round1 问题，fix1 已修）

- P8 答案 key 第 139 条法语简析 `place de cérémonie`：源码 `content8.py:73`、SVG p8、print、web、`.text.md` L442 各 1 处；`place de ceremonie`（无重音）0 处。
- 裸串 `ceremonie`（无重音）在树内仍有 4 处，全部是正确的荷兰语正文：P3 正文 2 处、Q30 题干 1 处、Q139 荷兰语答案 1 处——不得“清零”。

## 3. 150 题重推导（与核心 build 13 全文比对 + 独立抽查）

- 题干比对：本版 `.text.md` vs 核心 build 13 `.text.md`，144 行练习中题干分歧**仅 2 行**——Q139、Q140 源句法语化（核心为中文源句，法语版改为法语源句，属读者语版正当设计，译文与正文逐字对应）。其余 142 行荷兰语题干逐字一致。
- 答案键比对：147 个有键题中，键首词与核心 build 13 **仅 137、138 两处分歧**——均为 E 翻译题答案按读者语重定向（法语答案 vs 中文答案），预期内；Q150 自由写作为无键题。p8 compare 亦 CLEAN（keydiff=[137, 138]）。
- 独立抽查重推：Q44 71−34=37、Q45 7−1=6、Q46 71−34=37、Q85 34+28=62、Q87 34+28+22+16=100、Q90 76–74、Q121 B 17:45（Muiden 开船）、Q122 C 18:30（Coevorden）、Q131 B 19:50；配对题 25–28（d/a/b/c）、141–144（c/a/b/d）逐项核对无误；翻译题 E 137–140 方向切换（137/138 荷→法、139/140 法→荷）为读者语版正当设计，译文与正文逐字对应。
- 核心 build 13 已由核心 `proofread-round1-build13.md` 定稿（0 缺陷）；本版荷兰语题干与答案键与之逐字一致，故 150 题重推导无新增缺陷。
- 其余事实沿用 round1/round2 核实结论（Top 2000、Gouda 烛光节、Dickens 节、荷甲第 14 轮、欧战、税收计划、Robinson、Sinterklaas、年度词、Thialf、F1、《圣诞颂歌》等），本轮未发现反证；F1/F2 两项已于本轮独立重查官方来源（见 §2）。

## 4. 法语讲解层（全文通读）

逐版读过题干、题型名、词汇注释、语法讲解、图表说明、P8 每题简析、范文点评、读者园地披露：无拼写、性数配合、变位问题，无中文残留，无荷兰语误入法语讲解句（`(Pagina N)` 页码标注沿用核心版原样，属冻结家具）。同步改动的法语译文（`à domicile` ×2、Q45 简析 `L'écart entre la 7e et la 1re place est de 6 places`）准确；Q138 法语答案与 P7 金句译文一致。

## 5. P7 金句 8 条

逐字取自本期正文，法语译文准确；PSV 句已为主场新写法（见 §2 F1）；下期预告（VOL.8）与本期内容一致。

## 6. 8 张卡逐张目检（`cards/*.png`，1950×2700）

- P1：刊头、栏目条、议程框、目录、练习区、图片、页脚齐全；无溢出、无重叠、无压页脚。（左栏句中断为跨栏续接，正常。）
- P2：Westertoren 图 + 图注齐全；四词框、练习 11–28 排布正常；无溢出。
- P3：运河船图 + Gouda 数字框齐全；练习 29–46 正常；新 F2 写法与 Q36 新题干在位；无溢出。
- P4：1912 年荷兰队图 + 积分榜框 + 未知赛果框齐全；练习 47–64 正常；新 PSV 主场写法与 Q57 新题干在位；无溢出。
- P5：热带海湾图 + 投票步骤框齐全；练习 65–82 正常；新 3voor12 现在时在位；无溢出。
- P6：图表（34/28/22/16，总和 100）渲染正常，法语 OEFENDATA 标注齐全；练习 83–100 正常；无溢出。
- P7：书店图、金句 8 条、下期预告条齐全；练习 101–112、PAS OP 诊所 4 条、读者园地披露齐全；新 Flower 例句、Q107、PSV 金句 `à domicile` 译文在位；无溢出。
- P8：测评 113–150 + 答案 key + 范文 + 图齐全；答案区未侵入页脚；无溢出。第 36 条印 `36. af`、第 45 条印 `45. 6`、第 138 条印 `à domicile`、第 139 条印 `cérémonie`，全部为新写法。

## 7. 非问题说明（已核实，不列入问题）

- `p8.py` keydiff=[137, 138]：E 翻译题答案键按读者语重定向，工具列为 informational，非失败。
- 139/140 题源句法语化：核心版为中文源句，法语版改为法语源句，属读者语版正当设计，译文与正文一致。
- Q124 选项 21/26：仅作干扰项，核心 build 13 亦保留，不动。
- Q36（`af`）：核心与本版一致且正确。
- Oxford 年度词得主：正文未提前写出，仅写 12-01 公布，处理诚实。
- P4 Q50 `à l'extérieur`：AZ 客场胜布拉格斯巴达，正确，与 F1 无关。
- 裸串 `ceremonie` ×4：均为荷兰语正文，正确（见 §2）。

---

**结论**：**定稿，0 个问题**。round2 的 10 处缺陷（F1 ×4、F2 ×5、F3 ×1）已由 sync-A 按核心 build 13 逐处同步并重渲染，本轮五层逐项核实全部在位、旧写法全树清零；Q36 同步亦在位；门禁全套重跑全绿；150 题重推导无缺陷；8 张卡逐张目检无溢出。该版可保留计入（已在台账内）。
