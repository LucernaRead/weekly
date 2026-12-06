# 校对报告 Round 2 — 2026-w50-nl-fr（荷兰语 × 法语读者版）

**未定稿：10 处缺陷（3 组，均须同步核心 fix1 后重渲染）**

校对员：独立校对（round 2）。校对时间：2026-12-05。SOP 依据：本地 `SOP.md`（commit 1462daca）。
校对对象：P8 fix1 重渲染后产物（2026-12-05 13:32 UTC，见 `FIX1-LOG.md`）。
只读校对：未改源码、未重渲染、未跑 `lint --write`、未 commit/push、未碰推循环 / stash / 核心 / 其他版。

---

## 0. 产物核对（SHA 逐字核对，全部与 KIT §9 / FIX1-LOG.md §5 相符）

| 产物 | 实测 | 结论 |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-fr.pdf` | SHA-256 `284eea7049035164df537e3019012345b999d1cd2e958e3e7397c5f6b388f151`，11,378,672 B，8 页，1462.5×2025 pt | 相符 |
| web PDF `De-Lucerna-VOL7-nl-fr-web.pdf` | SHA-256 `0d96da9f8e1fd317edaf251bf0df49c407cb14346f0bafb4a0696d2a64274ced`，1,630,996 B（< 7 MB），8 页 | 相符 |
| `.text.md` `2026-w50-nl-fr.text.md` | SHA-256 `bef43738ec5030954ca6ffde7954e7dbc00aa79f05ba61040e513cb0d2bfcabb`，50,558 B | 相符 |
| `ABSTRACT.txt` | SHA-256 `cd8a3b9b8401b94e3a27048aae1cc68c3bd49ddbe3c2714b1c55b50f870378a2`，单行法语摘要 | 与 KIT 一致 |
| p8 SVG `svg/p8-toets.svg` | SHA-256 `5a1aa581403e5632281d9bafe85c34fd9d924c40152e67a93daa673a5a6a2ee1` | 与 KIT 一致 |
| cards 8 张 | 字节数与 KIT §9 一致（p8 1,210,473 B） | 相符 |

- VOL 号：台账 `production/volumes.json` 中 `2026-W50` = 7，刊头/页脚 VOL.7 一致。
- 文字层：print 与 web 两版 `pdftotext`（无 `-layout`）提取均为 48,925 字节，逐字节一致，SHA-256 `e8f7e9a1b9c3be24fb1c5ea0a47ae4d49ff26a8b4fc68516c16b75a08a4d8fd7`（与 KIT 所述一致）。web PDF 带原生文字层，可入仓。

## 1. 机械门禁（全部独立重跑，日志见 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fr-round2/`）

| 门禁 | 命令 | 结果 |
|---|---|---|
| `tools/freeze.py baseline` | 重跑构建 + 8 SVG sha256 比对 | **8/8 OK**，shipped SVG 逐字节复现（`freeze-baseline-r2.log`） |
| `tools/freeze.py diff` | 核心 SVG vs 本版 SVG | rc=0；新增拉丁串 469 条（法语讲解层，预期内；round1 为 445 条，+24 条系核心 fix1 后讲解层随之变动）；新增 CJK 16 个，全为 U+3000 全角空格分隔符（每版 2 个）；移除串均为核心中文讲解层（`freeze-diff-r2.log`） |
| `tools/p8.py compare` | `--total 150` | **CLEAN**：core 150 noted、edition 150 noted，missing=[]、extra_count=0；keydiff=[45, 137, 138]（45 见 §2 裁决；137/138 为 E 翻译题按读者语重定向，informational） |
| `tools/occlusion_audit.py` | 全版 SVG | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `tools/boxtitle_check.py` | 全版 | 19 titles、258 body lines、**0 DEFECT**、0 OBSERVE |
| `tools/spill_sweep.py` | 全版 | 27 boxes、51 candidates、**0 SPILL**、51 OBSERVE |

补充独立核验：
- P8 答案最小字号：PyMuPDF 实测 P8 共 395 spans，最小 10.125 pt、中位 10.350 pt，0 spans < 9.75 pt；符合 SOP §1.1 下限 9.75 pt（与核心同值）。
- 练习计数（从 `.text.md` 独立重数）：共 150 题，编号连续 1–150，无缺重；按版 P1 10、P2–P6 各 18、P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31；按题型 Compléter les phrases 65 / Choix unique 44 / Associer les mots 8 / Vrai ou faux 7 / Faire des phrases 8 / Texte à trous 13 / Traduction 4 / Écriture 1；与 KIT §1 一致。P8 范文实测正好 100 词。
- TO-FILL：`.text.md` 中无 `TO-FILL` 字样；`nog niet bekend`×4、`ter perse`×6 为截稿前未发生赛事的诚实披露（第 15 轮赛果、Thialf、阿布扎比 F1、年度歌曲得主等），预期内、不是缺陷。
- `.text.md` 中 CJK 表意字 0 个（仅 U+3000 分隔符，见 freeze diff）。

## 2. Q45 裁决：核心的 6 对，本版的 5 错

**裁决：核心 `45. 6` 正确；本版 `45. 5` 错误。不是核心级缺陷，本版须同步核心 fix1。**

- 本版题干（`.text.md` L181 / P3 练习区）：«Het verschil tussen nummer 26 en nummer 21 is ___ plaatsen.»，答案键 5。算术本身无误（26−21=5），错在题干数字与事实不符。
- 核心题干（现行 core-nl）：«Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen.»，答案键 6。算术无误（7−1=6）。
- 独立核实（2026-12-05 当日网查，官方来源）：
  - 荷兰官方 Top 40 第 48 周完整榜单（top40.nl/top40/2026/week-48，2026-11-28，逐条读过 1–40 名）：第 1 名 Baby Doll（Jamie Miller，第 4 周榜首）；第 7 名 Flower In A Hurricane（17→7，上升 10 位，本周最快攀升）；**第 21 名是 Somebody New（Sven Cilliers），第 26 名是 Dai Dai（Shakira x Burna Boy）**；Last Christmas（Wham!）与 All I Want for Christmas Is You（Mariah Carey）**全榜 1–40 名均无入榜**。官方新闻稿（top40.nl）亦证实 Baby Doll 第 4 周居首、Flower In A Hurricane 升 10 位至第 7。
  - 本版旧数 #21/#26 的出处：buzzjack 论坛个人榜 POWER TOP 40 week 48（Last Christmas #21、Mariah Carey #26 RE）——是论坛网友自制榜，不是官方 Dutch Top 40。核心 KIT §16 亦载明 build-11 的 #21/#26 即来自该论坛榜。
  - 因此本版 P3 正文 «Last Christmas … klimt naar nummer 21, en … Mariah Carey komt opnieuw binnen op nummer 26» 在“de Nederlandse Top 40”这一所指下是事实错误；核心改后的写法（Flower #7、两首圣诞歌本周不在榜）与官方榜一致。
- 结论：Q45 的 5 与 6 之争不在算术，在题干事实——核心的 6 是对的，本版的 5 须随 F2 同步修正（见 §5 问题 5）。

## 3. fix1 复核（round1 唯一问题，五层逐项核实——已关闭）

P8 答案 key 第 139 条法语简析 `ceremonie` → `cérémonie`（`content8.py:73`）：

| 层 | `place de cérémonie` | `place de ceremonie` |
|---|---|---|
| 源码 `content8.py:73` | 1 | 0 |
| SVG `svg/p8-toets.svg` | 1 | 0 |
| print PDF 文字层 | 1 | 0 |
| web PDF 文字层 | 1 | 0 |
| `.text.md` 第 442 行 | 1 | 0 |

- 裸串 `ceremonie`（无重音）在树内仍有 4 处，全部是正确的荷兰语正文，不得“清零”：P3 正文 2 处（`content34.py`）、Q30 题干 1 处、Q139 荷兰语答案 `De ceremonie van Gouda bij Kaarslicht is voor de Waag.` 1 处（SVG 上下文逐条核对过，均为荷兰语句）。
- round1 的 1 个问题已彻底修复关闭。

## 4. 核心 fix1 同步状态（全文比对）

- `diff` 核心 `.text.md` vs 本版 `.text.md`：荷兰语正文分歧**恰好 10 行**，与核心 fix1 build 12 的 10 处改动一一对应（核心 round5 已定稿；核心 KIT §16、核心 `proofread-round5.md` §2 逐项载明）。其余所有分歧仅为讲解层语言（法语 vs 中文），荷兰语题干与答案键逐字一致。
- 本版仍含全部 10 处旧写法，见 §5 问题清单。核心 fix1 在盘上已落地（核心 `content34.py:21/89/116`、`content56.py`、`content7.py`、`content8.py` 均为新写法；核心 `.text.md` / PDF 为 build 12，2026-12-02 渲染）。
- 任务书所列第四项“P4 Q36”：核查结果为**无分歧、无待同步项**。Q36（«Rond 19:50 uur ___ wij samen (aftellen).» → `tellen af`）在核心与本版逐字相同，可分动词 `aftellen` 在主句中拆为 `tellen … af`，语法正确；核心 KIT §16 亦载明 “P4 whole-paragraph re-check (no discrepancy, no extra edit)”——P4 整段复核无差异、无额外改动。Q36 不列入问题。

## 5. 问题清单（共 10 处，分 3 组；修法均为“按核心 fix1 build 12 同步改写”，本版不动核心）

### F1 — PSV 主客场颠倒（4 处；事实已独立核实）

PSV–Go Ahead Eagles 4–0，2026-11-28 周六，Philips Stadion（**主场**）。证据：psv.nl（«in eigen huis … 4-0»）、ga-eagles.nl（«in het Philips Stadion … 4-0»）、sportradar（PSV Eindhoven defeated Go Ahead Eagles 4-0 at Philips Stadion）。本版四处皆写成客场（`0–4 bij Go Ahead Eagles`），全错。

- **问题 1**：P4 正文段落（`.text.md` L187；`content34.py:116`；P4 卡）：«PSV won met 0–4 bij Go Ahead Eagles en staat bovenaan met 32 punten.» → 改为 «PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten.»（核心现行写法）。
- **问题 2**：Q57 题干（`.text.md` L223；P4 练习区）：«PSV ___ (winnen) met 0–4 bij Go Ahead Eagles.» → «PSV ___ (winnen) met 4–0 van Go Ahead Eagles.»（答案键 `won` 不变）。
- **问题 3**：P7 金句第 5 条（`.text.md` L402；P7 ZINNEN VAN DE WEEK 区）：引文 «PSV won met 0–4 bij Go Ahead Eagles en staat bovenaan met 32 punten» 及法语译文 «Le PSV gagne 4–0 à l'extérieur contre les Go Ahead Eagles…» → 引文改为 `4–0 van Go Ahead Eagles`，法语译文去掉 `à l'extérieur`、改为主场表述（核心：«PSV 主场 4–0 战胜前进之鹰»）。
- **问题 4**：Q138 翻译题源句与法语答案（`.text.md` L441；P8 E 节题干与答案区）：源句 «PSV won met 0–4 bij Go Ahead Eagles…» → «PSV won met 4–0 van Go Ahead Eagles…»；法语答案 «Le PSV gagne 4–0 à l'extérieur contre les Go Ahead Eagles et mène avec 32 points.» → 主场表述（核心答案键：主场 4–0）。

### F2 — Top 40 第 48 周榜单错误（5 处；事实已独立核实，见 §2）

官方榜（top40.nl week-48）：Babydoll #1、Flower In A Hurricane #7（17→7）；Last Christmas 与 Mariah Carey 本周不在榜。本版五处皆沿用论坛榜旧数。

- **问题 5**：P3 正文音乐段（`.text.md` L138；`content34.py:21`；P3 卡）：«Last Christmas van Wham! klimt naar nummer 21, en All I Want for Christmas Is You van Mariah Carey komt opnieuw binnen op nummer 26.» → 改为核心现行写法：«Flower In A Hurricane stijgt tien plaatsen naar nummer 7. Last Christmas van Wham! en All I Want for Christmas Is You van Mariah Carey staan deze week nog niet in de Top 40.»（Spotify 28-11 日榜句 `Last Christmas op 4 en Mariah Carey op 5` 两版一致，不动）。
- **问题 6**：Q41 题干（`.text.md` L175；P3 练习区）：«Last Christmas ___ (klimmen) naar nummer 21.» → «Flower In A Hurricane ___ (klimmen) naar nummer 7.»（答案键 `is geklommen` 不变）。
- **问题 7**：Q45 题干与答案键（`.text.md` L181；P3 练习区；P8 答案区第 45 条）：«Het verschil tussen nummer 26 en nummer 21 is ___ plaatsen.» → «Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen.»；答案键 5 → **6**（法语简析改为 «L'écart entre la 7e et la 1re place est de 6 places»）。裁决见 §2。
- **问题 8**：P7 完成时例句（`.text.md` L359；P7 B1 HET PERFECTUM 区）：«Last Christmas is geklommen naar nummer 21.» → «Flower In A Hurricane is geklommen naar nummer 7.»
- **问题 9**：Q107 题干（`.text.md` L364；P7 练习区）：«Last Christmas ___ (klimmen) naar nummer 21.» → «Flower In A Hurricane ___ (klimmen) naar nummer 7.»（答案键 `is geklommen` 不变）。
- 非问题：Q124 选项 A `nummer 21` / C `nummer 26` 两版相同，仅作干扰项，答案键 B（Babydoll #1）正确，不动。

### F3 — 3voor12 时态（1 处）

- **问题 10**：P5 正文段落（`.text.md` L235；`content56.py:17`；P5 卡）：«Vrijdag 4 december was het 3voor12 Song van het Jaar-festival … IJSLAND, De Staat, J.Bernardt, IDA en Milolaathetlukken speelden live. Stemmen kon vanaf 9 november — op het festival hoorde je welk liedje het Song van het Jaar was.» → 改为现在时（核心 fix1 F3）：«Vrijdag 4 december is het 3voor12 Song van het Jaar-festival … spelen live. Stemmen kan vanaf 9 november — op het festival hoor je welk liedje het Song van het Jaar is.»（音乐节 12-04 周五，截稿日 11-30 之后，按核心定稿的现在时写法。）

## 6. 其余核查（无问题）

- 150 题逐题重推：除 §5 所列 10 处外，答案键全部正确。抽查重推：Q46 71−34=37、Q85 34+28=62、Q87 34+28+22+16=100、Q90 76–74、Q121 B 17:45（Muiden 开船）、Q122 C 18:30（Coevorden）、Q131 B 19:50；配对题 25–28（d/a/b/c）、141–144（c/a/b/d）逐项核对无误；翻译题 E 137–140 方向切换（137/138 荷→法、139/140 法→荷）为读者语版正当设计，译文与正文逐字对应。
- 日期星期：round1 已用 `date -d`（Europe/Amsterdam）全数核实，本轮未改动处不再重验；无新日期引入。
- 事实：除 §5 三组外，其余事实沿用 round1 核实结论（Top 2000、Gouda 烛光节、Dickens 节、荷甲第 14 轮、欧战、税收计划、Robinson、Sinterklaas、年度词、Thialf、F1、《圣诞颂歌》等），本轮未发现反证；F1/F2 两项已于本轮独立重查官方来源（§2、§5）。
- 法语讲解层：逐版读过（题干、题型名、词汇注释、语法讲解、图表说明、P8 每题简析、范文点评、读者园地披露），除 §5 所列随荷兰语正文同步的译文外，无拼写、性数配合、变位问题，无中文残留，无荷兰语误入法语讲解句（`(Pagina N)` 页码标注沿用核心版原样，属冻结家具）。
- P7 金句 8 条：除问题 3（PSV 句）外，其余 7 条逐字取自本期正文，法语译文准确；下期预告（VOL.8）与本期内容一致。
- 荷兰语正文：除 §5 所列 10 处（须同步核心）外，与现行核心逐字一致（`diff` 全文比对，见 §4）。

## 7. 8 张卡逐张目检（`cards/*.png`，1950×2700）

- P1：刊头、栏目条、议程框、目录、练习区、图片、页脚齐全；修复后的法语行已在框内；无溢出、无重叠、无压页脚。
- P2：Westertoren 图 + 图注齐全；四词框、练习 11–28 排布正常；无溢出。
- P3：运河船图 + Gouda 数字框齐全；练习 29–46 正常；无溢出。（卡面可见问题 5/6/7 的旧写法，见 §5。）
- P4：1912 年荷兰队图 + 积分榜框 + 未知赛果框齐全；练习 47–64 正常；无溢出。（卡面可见问题 1/2 的旧写法。）
- P5：热带海湾图 + 投票步骤框齐全；练习 65–82 正常；无溢出。（卡面可见问题 10 的旧时态。）
- P6：图表（34/28/22/16，总和 100）渲染正常，法语 OEFENDATA 标注齐全；练习 83–100 正常；无溢出。
- P7：书店图、金句 8 条、下期预告条齐全；练习 101–112、PAS OP 诊所 4 条、读者园地披露齐全；无溢出。（卡面可见问题 3/8/9 的旧写法。）
- P8：测评 113–150 + 答案 key + 范文 + 图齐全；答案区未侵入页脚；无溢出。第 139 条已为修正后的 `cérémonie`（见 §3）；答案区第 45 条印 `45. 5`、第 138 条印 `à l'extérieur`，为 §5 问题 7/4 的旧写法。

## 8. 非问题说明（已核实，不列入问题）

- `p8.py` keydiff=[137, 138]：E 翻译题答案键按读者语重定向，工具列为 informational，非失败；keydiff 新增的 45 是 §2/§5 的 F2 缺陷，不是工具误报。
- 139/140 题源句法语化：核心版为中文源句，法语版改为法语源句，属读者语版正当设计，译文与正文一致。
- Q124 选项 21/26：仅作干扰项，核心 fix1 亦保留，不动。
- Q36（`tellen af`）：核心与本版一致且正确；“P4 Q36”无分歧、无待同步项（见 §4）。
- Oxford 年度词得主：正文未提前写出，仅写 12-01 公布，处理诚实。
- P5 正文对 12-04 音乐节用过去时：即问题 10（F3），已列入问题清单，不在此重复。

---

**结论**：**未定稿，10 个问题**（F1 PSV 主客场颠倒 ×4：P4 正文、Q57、P7 金句、Q138；F2 Top 40 第 48 周榜单错误 ×5：P3 正文、Q41、Q45、P7 例句、Q107；F3 3voor12 时态 ×1：P5 正文）。修法：按核心 fix1 build 12（核心 round5 已定稿）逐处同步改写，重渲染 print/web PDF + 重导出 `.text.md`，全部门禁复跑后进入 round 3 全量校对（按 SOP §8 循环规则）。round1 的 1 个问题（P8-139 `cérémonie`）已关闭；除上述 10 处外，本版其余内容零问题。
