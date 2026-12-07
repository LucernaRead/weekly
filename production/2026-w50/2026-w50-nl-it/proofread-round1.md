# 校对报告 Round 1 — 2026-w50-nl-it（目标语荷兰语 / 读者母语意大利语）

- **刊期**：2026-12-07 – 2026-12-13（VOL.7）
- **校对员**：独立校对，第 1 轮，怀疑视角（不采信旧结论，全部重跑重验）
- **校对日期**：2026-12-04
- **渲染版本**：2026-12-01 14:27–14:28，基于核心 build 11（**未同步核心 fix1 / build 12**，2026-12-02）
- **结论：未定稿（NOT FINALIZED）**

## 结论

**未定稿。** 3 个高优先级事实错误（全部源于未同步核心 fix1），印在正文、练习题干、答案键、金句里：

1. **F1 — PSV 比赛主客场与比分写反**：版面写 “PSV won met 0–4 bij Go Ahead Eagles”（客场 0–4 胜）；事实是 PSV **主场 4–0** 胜，Philips Stadion，2026-11-28。影响 P4 正文、Q57、P7 金句 #5、Q138（含意大利语 “in trasferta” 客场，同样错）。
2. **F2 — Top 40 第 48 周榜单错误**：版面写 Last Christmas #21、Mariah Carey #26（新入榜）；官方 Top 40 第 48 周：Babydoll #1（第四周），Flower In A Hurricane #7（上升 10 位，最快攀升），Last Christmas 与 Mariah Carey **不在榜上**。21/26 来自 buzzjack 论坛榜单，不是官方榜。影响 P3 正文、Q41、Q45（答案键 5 应为 6）、P7 perfectum 例句、Q107。
3. **F3 — P5 3voor12 音乐节时态错误**：截稿 11 月 30 日，音乐节是 12 月 4 日星期五（未来）；版面用过去时 “was het … speelden live … hoorde je … was”。核心 fix1 已改为现在时，本版未同步。

另有 1 个新发现的中等语言问题（Q36 空格装不下答案键）、1 个意大利语讲解层小毛病（LICHT 框同义反复）、1 个待核实的观察（stembus 投票时间 12:00–16:00 未找到来源），以及 2 项核心 round 5 遗留的非阻塞观察。门禁 8 项全部重跑：除 fix1 造成的预期差异外全部通过；8 张卡逐张目检无溢出/重叠/压字。

**定稿条件**：同步核心 fix1（F1/F2/F3 全点）+ 修 Q36，重新渲染后重校。

---

## 问题清单（逐项带证据）

### 高优先级

#### P1 — F1：PSV 主客场与比分写反（P4 正文、Q57、金句 #5、Q138）

- **版面原文**（`.text.md` L187，P4 卡片同文）：
  > “PSV won met 0–4 bij Go Ahead Eagles en staat bovenaan met 32 punten.”
- **事实**（2026-12-04 新鲜核实，psv.nl / ga-eagles.nl / soccernews.nl / sportradar）：
  - PSV – Go Ahead Eagles **4–0**，**主场** Philips Stadion，2026-11-28 18:45。soccernews.nl 第 14 轮赛果单：“Zaterdag 28 november, 18.45 uur: PSV 4-0 Go Ahead Eagles”。
  - psv.nl：“in eigen huis … 4-0”；ga-eagles.nl：“in het Philips Stadion … 4-0”。
- **影响位置**（4 处，全部须改）：
  1. P4 正文 L187（上引）。
  2. Q57（L223）：“PSV ___ (winnen) met 0–4 bij Go Ahead Eagles.” — 答案键 “won” 与错误题干自洽，但题干本身错。
  3. P7 金句 #5（L402）：“«PSV won met 0–4 bij Go Ahead Eagles en staat bovenaan met 32 punten» — Il PSV vince 4–0 in trasferta contro il Go Ahead Eagles e guida con 32 punti. (Pagina 4)” — 意大利语 “in trasferta”（客场）同样错；另 “vince”（现在时）译荷兰语过去时 “won”，属现在历史时风格，次于场地错误。
  4. Q138（L441，P8）：“PSV won met 0–4 bij Go Ahead Eagles en staat bovenaan met 32 punten. → ___ — Risposta: Il PSV vince 4–0 in trasferta contro il Go Ahead Eagles e guida con 32 punti.”
- **其余第 14 轮赛果已新鲜核实无误**：Groningen–Willem II 1–1、Excelsior–Telstar 1–0、Cambuur–Sparta 2–2、ADO–Utrecht 3–4、Fortuna–Heerenveen 1–2、Feyenoord–Ajax 1–1、PEC–AZ 1–1、NEC–Twente 0–1；积分榜 PSV 32、Twente 30、Ajax 29、AZ 27、Heerenveen 27、Feyenoord 26（AZ 第 4 / Heerenveen 第 5，净胜球 +12/+11）。Feyenoord–Ajax 细节亦核实：Brandt 4'、Valente 8'、Paes 67' 扑出 Ferri 点球（65' 判罚、67' 主罚）。

#### P2 — F2：Top 40 第 48 周榜单错误（P3 正文、Q41、Q45、P7 例句、Q107）

- **版面原文**（`.text.md` L138，P3 卡片同文）：
  > “Last Christmas van Wham! klimt naar nummer 21, en All I Want for Christmas Is You van Mariah Carey komt opnieuw binnen op nummer 26.”
- **事实**（2026-12-04 新鲜核实，官方 top40.nl）：
  - Top 40 第 48 周：**“Baby Doll” #1（第四周）**；**“Flower In A Hurricane” 上升 10 位至 #7，是本周最快攀升**；Last Christmas 与 Mariah Carey **不在第 48 周 Top 40 内**。
  - 21/26 的来源是 buzzjack 论坛的 POWER TOP 40 第 48 周榜单（2026-11-28）：Last Christmas #21、Mariah Carey #26（RE）—— 论坛榜，不是官方榜。
- **影响位置**（5 处，全部须改）：
  1. P3 正文 L138（上引）。
  2. Q41（L175）：“Last Christmas ___ (klimmen) naar nummer 21.” — 答案键 “is geklommen”。
  3. Q45（L181）：“Het verschil tussen nummer 26 en nummer 21 is ___ plaatsen.” — 答案键 **5**；按 fix1 正确榜单（#7 与 #1），正确差值为 **6**（7−1）。
  4. P7 B1 perfectum 例句（L359）：“«Last Christmas is geklommen naar nummer 21.»”
  5. Q107（L364）：“Last Christmas ___ (klimmen) naar nummer 21.” — 答案键 “is geklommen”。
- **不影响**：Q124（Babydoll #1，答案键 B）正确；21/26 仅作为 Q124 干扰项保留，fix1 明确保留。
- **未新鲜核实的子句**（同段 L138）：“Op Spotify stond Babydoll op 28 november ook op nummer 1 — met Last Christmas op 4 en Mariah Carey op 5.” 本轮未取到 11 月 28 日 Spotify 荷兰日榜快照；趋势上 plausibel（Spotify NL 日榜：12 月 2 日 LC #5、MC #7；12 月 3 日 LC #3、MC #7；Babydoll #1 稳定），但**无直接证据**。修 F2 时由修版人确认或删除该句，不在本轮记为已证实错误。

#### P3 — F3：P5 3voor12 音乐节时态错误（过去时写未来事件）

- **版面原文**（`.text.md` L235，P5 卡片同文）：
  > “Vrijdag 4 december was het 3voor12 Song van het Jaar-festival in TivoliVredenburg in Utrecht: IJSLAND, De Staat, J.Bernardt, IDA en Milolaathetlukken speelden live. Stemmen kon vanaf 9 november — op het festival hoorde je welk liedje het Song van het Jaar was.”
- **事实**：本期截稿 11 月 30 日；音乐节是 **2026-12-04 星期五**（截稿之后），TivoliVredenburg Utrecht（Pandora 厅），16:00 开门，19:00 开始倒数，约 22:15 宣布获胜者，3FM 直播。阵容经 TivoliVredenburg 官网 agenda 新鲜核实无误：IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken（确有此艺名）。投票自 11 月 9 日起。
- **问题**：截稿时音乐节尚未举行，须用现在时（核心 fix1 已改： “is het … spelen live … hoor je … is”）。版面三处过去时 “was / speelden / hoorde … was” 全错。

### 中等

#### P4 — Q36：空格位置装不下答案键（核心层问题，5 轮核心校对漏网）

- **版面原文**（`.text.md` L168，P3 卡片同文）：
  > “36. [B1 · Completare le frasi] Rond 19:50 uur ___ wij samen (aftellen). — Risposta: tellen af”
- **问题**：空格在动词第二位（V2）；填入 “tellen af” 得 “Rond 19:50 uur tellen af wij samen”，不合语法；只填 “tellen” 则句子缺 “af”。可拆分动词的离合部分须在句末，不可能装进这个单空格。对照 Q42（“hebben meegezongen” 可整体装进单空格）无此问题。
- **来源**：核心正文同文，核心 round-1 修复引入，5 轮核心校对均未发现。本轮独立重推发现。
- **次要不一致**：P8 答案区第 36 条印为 “tellen af – aftellen: tellen (verbo separabile)”，`.text.md` 写为 “tellen af (aftellen: tellen af (verbo separabile))”—— 括号内 gloss 一处写 “tellen”、一处写 “tellen af”，文本层与印刷层不一致（修 Q36 时一并统一）。

### 低 / 观察

#### P5 — P2 LICHT 框意大利语 gloss 同义反复（小毛病）

- **版面原文**（P2 卡片 “KERSTMARKT IN VIER WOORDEN” 框，`.text.md` 对应行）：
  > “LICHT — het kaarslicht / Luce delle candele: la luce delle candele”
- **问题**：意大利语 gloss 只是标签自身的重复（“烛光：蜡烛的光”），无解释作用。核心中文原文同样是 “烛光：蜡烛的光”，属核心层小毛病。建议改为有信息量的 gloss，例如 “Luce delle candele: la luce calda delle candele accese”（或等效表述）。

#### P6 — Stembus 投票时间 12:00–16:00 未找到来源（观察级，非已证实错误）

- **版面原文**（P1）：“Elke dag van 12:00 tot 16:00 uur kon je er stemmen”。
- **核实**：本轮新鲜检索只找到一处时间：stembus 在各站停留 12:00–18:00（JFK via upcomingsounds）。未找到 12:00–16:00 投票窗口的来源。巴士停留 12–18 并不直接 contradict 12–16 的投票窗口，故记为**观察**（修版人须核对来源），不是已证实错误。
- 其余 Top 2000 事实均已新鲜核实：28 届；投票 11 月 30 日周一 08:45 – 12 月 7 日周一 16:00，最少 5 首、最多 35 首；top 10 于 12 月 7 日 17:00–18:00 公布；完整榜单 12 月 14 日；12 月 25 日 00:00 起播出，首次全程电视 NPO 3（开幕秀 12 月 24 日 23:00 NPO 1）；stembus 路线 12 月 5 日周六 Emmen 上午 + Groningen Markt 下午、12 月 6 日周日 Zwolle 上午 + Diepenheim 圣诞市场下午；Café 门票自 12 月 12 日周六 10:00 开售；2025 年 top 3：Bohemian Rhapsody / Piano Man / Hotel California（Wikipedia + Ziggo 多源一致）。

### 核心 round 5 遗留观察（非阻塞，照录）

- **O1**：“Babydoll” 一词拼法全版一致；官方 Top 40 写 “Baby Doll”（Spotify 显示 “Babydoll”）。仅内部一致性观察。
- **O2**：`.text.md` 与印刷版在 «de top 10» 本周词条有一处标点差异（`.text.md` 有冒号，P1 印刷版无）。细微，不阻塞。

---

## 门禁逐项结果（全部独立重跑）

| # | 门禁 | 结果 | 证据 / 说明 |
|---|------|------|-------------|
| G1 | freeze.py baseline | **通过 8/8** | rc=0。首跑因 `--out` 在 build 目录内触发已知递归复制坑（rc=1），已清理嵌套复制后改 `--out` 至 build 目录外同级 scratch 重跑通过。SVG hash 与 KIT §9 逐字节一致（p1 876bc245…、p2 a66eb770…、p3 d730fd53…、p4 a02fcc86…、p5 77c39344…、p6 f657dba3…、p7 6ca6f118…、p8 7079c6ec…）。日志：`scratch-nl-it-round1/freeze-baseline-round1.log` |
| G2 | freeze.py diff（核心 build 12 vs 本版） | **通过，差异 = 预期 fix1 差异** | rc=0。新增拉丁字符串 **473**（KIT 称 449，+24 的差值由 fix1 解释：本版的旧荷兰语字符串相对新核心计为新增；已逐条核对 `--json` diff，P3/P4/P5/P7 的新增串均为 F1/F2/F3 旧文）。新增 CJK 16，全为 U+3000 全角空格，与 KIT 一致。日志：`freeze-diff-round1.log/.json`、`freeze-diff-round1b.log` |
| G3 | p8.py extract + compare vs 核心 | **通过，150/150，CLEAN，keydiff=[45, 137, 138]** | 核心 150 题、本版 150 题，missing=[]、extra_count=0。KIT 称 keydiff [137, 138]；多出的 **45** 是 fix1 的 Top 40 键改动（核心 Q45 键现为 6，本版仍为 5）——即 P2 问题。137/138 为预期的意大利语翻译键重定向。日志：`p8-compare-round1.log` |
| G4 | occlusion_audit.py | **通过，0 flags** | 自检 6 类 planted 缺陷全部触发，干净对照静默。日志：`occlusion-round1.log` |
| G5 | boxtitle_check.py | **通过，0 DEFECT** | 19 标题、261 正文行，0 DEFECT、0 OBSERVE、0 marginal。日志：`boxtitle-round1.log` |
| G6 | spill_sweep.py | **通过，0 SPILL** | 27 框、52 候选、0 SPILL、52 OBSERVE。日志：`spill-round1.log` |
| G7 | print/web 文字层逐页一致 | **通过，字节一致** | pdftotext 原始输出各 48,469 字节，字节一致；`-layout` 输出各 108,309 字节，字节一致。双 PDF 均为 8 页，1462.5 × 2025 pt。文件：`print.txt`、`web.txt`、`print-layout.txt`、`web-layout.txt` |
| G8 | P8 最小字号 ≥ 9.75 pt | **通过，最小 10.125 pt** | PyMuPDF：395 spans，最小 10.125 pt，中位 10.35 pt，0 spans < 9.75 pt |
| G9 | `.text.md` 答案附录 150 distinct | **通过，150 distinct，0 缺失，0 重复** | 按页 10/18/18/18/18/18/12/38；142 行 “Risposta:” + 2 个范围标题（25–28、141–144）。金句 8 条；范文重数 100 词 |

**Python**：一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。Scratch 目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-it/scratch-nl-it-round1/`（TMPDIR 指向该目录，未用 /tmp）。另有 freeze baseline 的 build 复制放在同级目录 `/home/hatch/workspace/weekly-git/production/2026-w50/scratch-nl-it-round1-freeze/`（scratch，可由协调员在报告后删除）。

---

## 三产物 SHA-256（前 8 位）与大小

| 产物 | SHA-256 前 8 位 | 大小 | 备注 |
|------|----------------|------|------|
| 印刷 PDF `De-Lucerna-VOL7-nl-it.pdf` | `5c91a4c3…` | 11,375,180 B | 与 KIT §9 一致 |
| 网页 PDF `De-Lucerna-VOL7-nl-it-web.pdf` | `1567a3c6…` | 1,627,502 B | 与 KIT §9 一致 |
| `.text.md` `2026-w50-nl-it.text.md` | `71d1c81e…` | 49,905 B | 与 KIT §9 一致 |

完整 SHA：`5c91a4c37d7b2a4a1ee26871935a85bb0c3eb28fb3d0da1c01aad6b32a9e788b` / `1567a3c6de6e785b2734f608dd0603ae08767db88495ea52ded88ce5ee55babb` / `71d1c81e2217d28d8bbb31efef8f9d1adb9dd7b5cb0b01165f4b9c6de1349f92`（`sha256sum` 实测）。

另：`ABSTRACT.txt` 在盘，一行意大利语，无 ASCII 双引号。`.text.md` 全文无 CJK/中文字符（freeze diff 显示各页 CJK 计数 14–19 全为 U+3000）；无 TO-FILL / TODO / FIXME / SOP / proofread 字样（grep 0 命中）。P1 目录标签 “Drie gereedschappen” 在 p1/p7 SVG 中存在；“Pagina N di 8” 每页 SVG 各一次。

---

## 150 题核对

- **150 distinct，0 缺失，0 重复。** 按页：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。
- **逐题重推**：全部 150 题的题干与答案键逐题重推；除下列外，键与题干、文章、正文事实一致：
  - **Q41、Q45、Q107**：键随 F2 错误榜单而错（见 P2）。
  - **Q57**：键 “won” 与错误题干自洽，但题干本身错（见 P1）。
  - **Q138**：意大利语译文含 “in trasferta” 客场错误（见 P1）。
  - **Q36**：空格装不下键（见 P4）。
  - **Q124**：Babydoll #1，键 B，正确。
  - **Q50**：题干 “AZ won in Praag met... A. 2–4 · B. 4–2 · C. 0–2”，键 A，正确；意大利语说明 “L'AZ ha vinto 4–2 in trasferta” 按意大利语胜者分数在前的惯例表述同一比分（Sparta Praag 2 – AZ 4），**不是错误**（本轮特意核对后排除）。
  - **Q62**：“Feyenoord won met 1–1 van Ajax”（vero/falso，false）—— “won met 1–1” 的别扭表述正是该题的判断点，无问题。
  - **Q81**：“De 3voor12 Award is de prijs voor het beste liedje”（vero/falso，false）—— Award 是最佳专辑奖，判断点正确。
  - **Q85**：34+28=62；**Q87**：34+28+22+16=100；**Q46**：71−34=37—— 图表题重算无误。
  - **Q25–28 / Q141–144**：两组匹配题的配对逐项核对无误（含 25-d、26-a、27-b、28-c；141-c、142-a、143-b、144-d）。
- **P8 答案区**：150 条答案全部在版，与 `.text.md` 附录一致（除 Q36 gloss 一处细微差异，见 P4）。

---

## 日期 / 星期核对表（TZ='Europe/Amsterdam' `date -d` 实测）

| 日期 | 星期（实测） | 版面写法 | 结果 |
|------|------------|---------|------|
| 2026-12-06 | 星期日 | “Zondag 6 december” 辛特克拉斯离开；Muiden 17:15 集合 | ✓ |
| 2026-12-07 | 星期一 | “Maandag 7 december” top 10 17:00 公布；投票 16:00 截止 | ✓ |
| 2026-12-08 | 星期二 | “Dinsdag 8 december” 费耶诺德–维京 18:45；Eerste Kamer 辩论第 2 天 | ✓ |
| 2026-12-09 | 星期三 | “Woensdag 9 december” PSV–马竞 21:00 | ✓ |
| 2026-12-10 | 星期四 | “Donderdag 10 december” 欧联 AZ–格拉茨风暴、Ararat–NEC 18:45 | ✓ |
| 2026-12-11 | 星期五 | “Vrijdag 11 december” Gouda 点灯 19:50；Dickens Festijn 开始 | ✓ |
| 2026-12-12 | 星期六 | “Zaterdag 12 december” Dickens 第 2 天；Café 售票 10:00；第 16 轮开始 | ✓ |
| 2026-12-13 | 星期日 | “Zondag 13 december” Robinson 第 7 集 20:00；第三个降临节星期日 | ✓ |
| 2026-12-14 | 星期一 | “Maandag 14 december” 完整 Top 2000 榜单公布 | ✓ |
| 2026-12-15 | 星期二 | “Dinsdag 15 december” Eerste Kamer 投票 | ✓ |
| 2026-12-19 | 星期六 | “Zaterdag 19 december” 圣诞假期开始（VOL.8 预告） | ✓ |
| 2026-12-25 | 星期五 | “Vrijdag 25 december” 播出 00:00 开始 | ✓ |
| 2026-11-12 | 星期四 | “12 november” Tweede Kamer 通过 belastingplan 76–74 | ✓（日期无星期宣称；星期实测仅备查） |
| 2026-11-17 | 星期二 | “17 november” VVD 9 名参议员宣布支持 | ✓（同上） |
| 2026-11-28 | 星期六 | “28 november” PSV–GAE；Spotify Babydoll #1 | ✓ |
| 2026-12-01 | 星期二 | “1 december” 牛津年度词公布 | ✓ |
| 2026-12-04 | 星期五 | “Vrijdag 4 december” 3voor12 音乐节 | ✓ |
| 2027-02-28 | 星期日 | “28 februari 2027” Robinson 决赛 | ✓ |
| 2027-01-01 | 星期五 | “1 januari 2027” belastingplan 生效（如通过） | ✓ |

- “Stemmen kon vanaf 9 november” 未附星期，无星期宣称可核（2026-11-09 为星期一，备查）。
- “A Christmas Carol … verscheen op 19 december 1843” 未附星期，无星期宣称可核；六周写成属实（Dickens 六周写成，1843-12-19 出版）。
- Twente–Sparta：版面写 “uitgesteld naar begin februari 2027 — de exacte speeldatum volgt eind december”；本轮新鲜核实：多源（sportradar / awaydaygrounds / sync2cal / sportsmole）一致为 **2027-02-06 星期六**，De Grolsch Veste。版面写法与截稿时状态一致，无问题（确切日期现已可知，修版人可酌情填入，但 TO-FILL 登记口径仍为“12 月底定”，不强制）。

---

## 8 卡目检记录（每页 1 张代表卡，逐张看过）

卡片文件：`cards/p1-voorpagina.png` … `cards/p8-toets.png`（各 1950×2700）。检查项：溢出 / 重叠 / 压字 / 压框线。

| 页 | 卡片 | 目检结果 |
|----|------|---------|
| P1 | p1-voorpagina.png | **无缺陷。** Masthead “SETTIMANALE OLANDESE VOL.7 TOP 2000 GOUDA” 干净；头条栏、DEZE WEEK 议程（MA 7 / DI 8 / WO 9 / VR 11 / ZA 12）、IN DEZE EDITIE 目录、HET WOORD VAN DE WEEK、口袋表照片与说明、NOG ÉÉN DAG STEMMEN、IN HET KORT、BLIKSEMQUIZ Q7–Q10 均无溢出/重叠。Q10 三行收尾在栏内。页脚 “Pagina 1 di 8”。 |
| P2 | p2-leven.png | **无视觉缺陷；内容问题 1 处（P5）。** 标题、文章三栏、Westertoren 照片与说明、WIST JE DAT?、EN JIJ?、DRIE DINGEN、ZO ONTHOUD JE HET、Nota、KERSTMARKT IN VIER WOORDEN 四框、OEFENINGEN Q11–Q28 均无溢出/重叠。LICHT 框 “Luce delle candele: la luce delle candele” 同义反复肉眼确认（见 P5）。中栏 Nota 框下方有空白，属正常留白。 |
| P3 | p3-cultuur.png | **无视觉缺陷；内容问题 2 处（P2、P4）。** 标题、Gouda 正文、Top 40 段落（F2 错误文字在版可见）、DICKENS LEZEN、MEER LICHT、LEZEN EN LUISTEREN、Nota、运河船照片、GOUDA IN CIJFERS 框（5 行全部完整）、OEFENINGEN Q29–Q46 均无溢出/重叠。Q36、Q45 题干在版清晰。 |
| P4 | p4-sport.png | **无视觉缺陷；内容问题 1 处（P1）。** 标题、DE STAND NA 14 RONDEN 框、1912 荷兰队照片、UITSLAGEN: NOG ONBEKEND 框（4 段 + 意大利语行完整）、Nota、OEFENINGEN Q47–Q64 均无溢出/重叠。Q57 题干 “met 0–4 bij Go Ahead Eagles” 在版清晰。左栏末句 “NEC heeft nu 10 / punten, AZ 9.” 系正常跨栏断句，非缺陷。 |
| P5 | p5-jongeren.png | **无视觉缺陷；内容问题 1 处（P3）。** 标题、3voor12/Robinson 正文（F3 过去时在版可见）、JONGEREN IN CIJFERS 框、EN JIJ?、热带海湾照片与说明、ZO STEM JE MEE（4 步）、JONGEREN EN DE MUZIEK、Nota、OEFENINGEN Q65–Q82 均无溢出/重叠。 |
| P6 | p6-verdieping.png | **无缺陷。** 标题、Belastingplan 正文三栏、DE GRAFIEK 条形图（34/28/22/16，条形比例正确，OEFENDATA 虚构数据声明在版）、VOOR OF TEGEN?、DE EERSTE KAMER 框（5 行完整）、WAT GEBEURT ER NU?、VOOR WIE IS DIT BELANGRIJK?、Nota、OEFENINGEN Q83–Q100 均无溢出/重叠。 |
| P7 | p7-taal.png | **无视觉缺陷；内容问题 2 处（P1、P2）。** 三栏语法（A2/B1/B2）、PAS OP! 框（4 条引文 + 箭头说明）、HET WOORD、BRIEVEN VAN LEZERS（含 “nog geen echte brieven” 披露）、WOORDEN VAN HET JAAR、书店照片、ZINNEN VAN DE WEEK 8 条金句（#5 F1 错误在版可见；#6 Elmer、#7 Eerste Kamer、#8 belasting 均与源文逐字一致）、VOLGENDE WEEK 深色条（3 行完整，无溢出）均无溢出/重叠。 |
| P8 | p8-toets.png | **无视觉缺陷；内容问题 3 处（P1、P2、P4）。** TOETS Q113–Q150、SCHRIJF ZELF 范文（100 词）与钢笔照片、ANTWOORDEN 答案区 150 条（4 栏，末行约 y=2450，页脚上方留白充足）均无溢出/重叠。答案区肉眼可见：45. “5 – La differenza tra il 26º e il 21º posto è di 5 posti”（F2）、57. “won – winnen, passato: won”（F1 题干）、138. “Il PSV vince 4–0 in trasferta…”（F1）、107./41. “is geklommen”（F2）、36. “tellen af – aftellen: tellen (verbo separabile)”（P4 gloss 差异）。 |

---

## TO-FILL 登记（核心 10 项，只登记，不填数）

| # | 项目 | 状态（本轮核实） |
|---|------|-----------------|
| 1 | Top 2000 top 10 实际名单 | 仍开放。版面未编造：P1 披露 “top 10 7 日 17:00 公布、完整榜单 14 日”；P4 TO-FILL 框在版。 |
| 2 | Eredivisie 第 15 轮比分（4–6 Dec） | 仍开放。P4 “UITSLAGEN: NOG ONBEKEND” 框在版，披露在版。 |
| 3 | Thialf 世界杯成绩（4–6 Dec） | 仍开放。同上框在版；Jenning de Boo 锁骨骨折缺席已在版内写明（新鲜核实：属实，见核心 KIT）。 |
| 4 | F1 阿布扎比结果（6 Dec） | 仍开放。同上框在版；Antonelli 已是冠军 427 分、Verstappen 第 2（316 分）已在版内写明——本轮未对该分差做新鲜核实，照录核心 KIT。 |
| 5 | 3voor12 Song van het Jaar 获胜者（4 Dec） | 仍开放。P4 同上框在版；P5 音乐节段落时态须随 fix1 改（见 P3）。 |
| 6 | 牛津年度词 2026 获胜者（12 月 1 日公布） | **现已可填：slopaganda**（OUP，2026-12-01 周二公布；候选：doomerism、microdrama、post-literate、slopaganda）。版面正确地未点名，仅写 “Oxford maakte de winnaar bekend op 1 december”。修版人按核心流程处理。 |
| 7 | 佛兰德斯 Kinder-/Tienerwoord van het Jaar 2026（亦 12 月 1 日） | 仍开放。版面未提及，无编造。 |
| 8 | Single Top 100 第 48/49 周排位（未取） | 仍开放。版面未提及。本轮附带核实：第 49 周 Single Top 100：Babydoll #1（第六周）、Last Christmas #3、Mariah Carey #7（GfK Dutch Charts / Nieuws.nl 报道）—— 供修版人参考，不由本轮填入。 |
| 9 | Twente–Sparta | **已更正**：推迟至 2027 年 2 月初；本轮新鲜核实确切日期为 **2027-02-06 星期六**，De Grolsch Veste。版面 P4 写法（“begin februari 2027 — de exacte speeldatum volgt eind december”）与截稿状态一致。 |
| 10 | Robinson | **已更正**：以 4 集为锚（Maxime Meiland、Eliyha Altena、Omar Souidi 出局；第 5 集 11 月 29 日 Denice Dest 第 4 个被投出至 wraakeiland）。版面 P5 写法一致；第 7 集 12 月 13 日周日 20:00 RTL 4、19 名候选人自 11 月 1 日、马来西亚、决赛 2027-02-28 均已新鲜核实。 |

---

## 本轮新鲜核实的其他事实（2026-12-04，browser.search）

- **Gouda 点灯**：第 71 届，2026-12-11 星期五 14:00–22:00，仪式 19:00–20:00 在 Waag 前（市政厅装修至 2027 年中），倒数 “Vers 19 h 50”（welkomingouda.nl 官网法语页）；树为 Kongsberg 赠礼，20–30 米；传统自 1956 年，荷兰最古老灯光节。
- **Dickens Festijn Deventer**：第 34 届，12–13 Dec，10:00–17:00，Bergkwartier，€7.50 线上 / €9 门口，7 岁以下儿童免费。
- **Belastingplan**：Tweede Kamer 11 月 12 日 76–74 通过；Eerste Kamer 辩论 12 月 7–8 日、投票 12 月 15 日；VVD 9 名参议员 11 月 17 日宣布支持（参议院领袖 Tanya Klip 确认）。
- **Sinterklaas Muiden**：12 月 6 日周日，场地 17:00 免费开放，17:15 Slotplein 出现，约 15 分钟灯光游行至船边；版面 “17:15 集合、约 17:45 上船” 一致。Coevorden：官方许可 17:30–19:30，版面 “约 18:30” 在窗口内。
- **Haarlem 圣诞市场**：11–13 Dec，约 350 摊位，免费。**Leiden**：11–13 + 17–20 Dec（与版面逐字一致）。**Dordrecht Decembermarkt**：10–13 Dec。**Utrecht Molen de Ster**：12–13 Dec。**Zeist**：12 月 13 日 250+ 摊位（版面 “meer dan 250 kramen”）。**Groningen 瑞典市场**：12–13 Dec、€10—— 日期与票价照录核心 11-30 核实，本轮未重新取到一手来源（见 P6 观察项精神：票价细节修版人可复核）。
- **Real Madrid–PSV 5–1**（11 月 24 日周二）：Perišić 32' 点球 0–1 领先半场；皇马下半场 5 球（Valverde 50'、Bellingham 60'、Mbappé 64'/84'、Vinícius 87'）。
- **Feyenoord–Porto 0–1**（11 月 24 日周二）：Targhalline 第 2 分钟乌龙；Ferri 88' 头球经 VAR 取消（球未完全过线）。
- **欧联第 5 轮**（11 月 26 日周四）：Sparta Praag–AZ 2–4（半场 0–2 落后，Daal、Oufkir ×2 逆转）、NEC–Rennes 3–1；积分 NEC 10 分（第 8）、AZ 9 分（第 10）。第 6 轮 12 月 10 日周四 18:45：AZ–Sturm Graz、Ararat-Armenia–NEC。
- **欧冠第 6 轮**：维京–费耶诺德 12 月 8 日周二 18:45，Lyse Arena Stavanger；PSV–马竞 12 月 9 日周三 21:00，Philips Stadion。
- **Elmer**：3voor12 Award 2026 得主，专辑 MAN, OH MAN!，第 23 位获奖者，11 月 26 日晚 3FM 宣布。
- **年度词**：剑桥 human（11 月 18 日）、柯林斯 mogging（11 月 3 日）、牛津 slopaganda（12 月 1 日）—— P7 写法正确。
- **目录 / IN HET KORT 页码引用**：P1 目录（P2 Kerstmarkten、P3 Gouda、P4 Europees voetbal、P5 Elmer en Robinson、P6 Belastingplan、P7 Drie gereedschappen、P8 Oefeningen）与内容一致；IN HET KORT 三条页码（TOP 2000·P.5、BELASTINGPLAN·P.6、VOETBAL·P.4）正确。
- **金句 #1–#8 逐字核对**：#1/#2/#3/#4/#6/#7/#8 与源页逐字一致；#5 与错误的 P4 正文逐字一致（随 F1 改）。
- **红线扫描**：无国际政治内容；目标国（荷兰）国内政治（Belastingplan）合规；无中国国内政治；无结构标记/内部流程语言外泄；无周次/语言代码外泄（VOL.7 为刊名一部分，合规）。

## 已核对排除的疑点（本轮特意核对后排除，不记为问题）

- Q50 意大利语 “L'AZ ha vinto 4–2”：意大利语胜者分数在前，表述的比分与荷兰语 “2–4”（主客场顺序）为同一赛果，正确。
- Twente–Sparta 在 P4 正文中的处理：正文明确写出推迟至 2027 年 2 月初，未将其列为 12 月 12 日 20:00 的比赛（旧版赛程表的写法已被更正）。
- “Milolaathetlukken”：确有此艺名（TivoliVredenburg 官网阵容单）。
- P4 “NEC heeft nu 10 / punten, AZ 9.”：正常跨栏断句，非溢出。
- P2/P3/P4 中栏下方的空白：正常留白，非缺内容（文章已完整，练习区另起）。

---

## 校对过程说明

- SOP §8 全量校对；先读 SOP 全文、版内 WEEKLY-KIT.md、协调员 brief、核心 KIT（含 §16 fix1）与核心 round-5 报告，再动手。
- 本报告未修改任何生产文件，未渲染，未跑 lint，未做 git 操作，未碰其他版/其他周。唯一写入文件：本报告 `proofread-round1.md`。
- 怀疑视角执行：核心 round-5 “定稿”结论未被采信—— 核心 build 12 的 fix1 尚未同步进本版（渲染于 12-01，fix1 完成于 12-02），本轮独立重验确认 3 处事实错误仍在版；Q36 为核心 5 轮均漏网的新发现。
