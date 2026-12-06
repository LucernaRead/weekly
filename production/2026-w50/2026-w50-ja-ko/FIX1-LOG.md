# FIX1-LOG — 日语核心 F1 事实错误修复（GP 系列赛积分：6 战合计 → 2 战合计）

- 刊期：2026-w50（2026-12-07–2026-12-13），VOL.7
- 修复员：核心修复员（core-ja fix1），2026-12-02；收尾核验员（本轮）2026-12-02 07:00–07:10 UTC
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-core-ja-fix1/`
- 核心目录：`/home/hatch/workspace/weekly-git/production/2026-w50/core-ja/`
- 问题来源：ja-es round1 发现；core-ja 因 F1 于 2026-12-02 01:39 撤销定稿。core-ja round4 曾以「GP 系列赛共 6 站」裁定正确（proofread-round4.md:69），**该裁决已撤销**——「系列赛有 6 站」≠「积分加 6 站」，本轮不再以此为由拒绝修复。proofread-round4.md 本轮不动（round5 由协调员另派）。

## 0. 接手状态（收尾核验员接手时，2026-12-02 07:00 UTC）

- 源码三处已全部为 2 战/2 场：`content56.py:155` 与 `content8.py:80` 为「2戦の合計点」，`content8.py:85`（P8 答案 143 中文简析）为「シリーズポイント＝2场比赛的合计积分 a」；`content8.py` 与 `content56.py` 全文 grep「6场/6戦」0 命中。
- 渲染已落盘（05:00–05:01 UTC，见 §3.1），两版 PDF 文本核查：`2戦` 在 P6/P8 各 1 处、`2场` 在 P8 1 处，`6戦`/`6场` 0 处；print 与 web 两版 pdftotext 均为 48,369 字节。
- 生产目录 FIX1-LOG.md 缺失；门禁未重跑（`gates-fix1.log` 不存在）。本轮任务：只读重跑全部机械门禁，写生产 FIX1-LOG.md，更新 WEEKLY-KIT.md。
- 改前快照已存：`svg-prefix-fix1/`（8 页 SVG 副本）、`p8-prefix-fix1.svg`、`prefix-hashes-fix1.txt`。改前三产物与 FIX3 交付值逐字节一致：print PDF `b14f191b…`（19,560,702 B）、web PDF `9dd572c7…`（2,548,666 B）、`.text.md` `51e559ec…`（51,245 B）。

## 1. 独立复核（第 1 步，新鲜来源，2026-12-02）

### 1.1 结论

**2 战合计正确，6 战合计错误。**ISU 花滑大奖赛每人最多参加 2 站，名次分 15/13/11/9/7/5/4/3，系列总分 = 2 站合计；系列赛本身共 6 站，但每人只取其中最多 2 站的积分。

### 1.2 证据

- **ISU 官方**（isu-skating.com, "The ISU Figure Skating Grand Prix Series Explained", 2026/27）：
  - "Skaters can compete in a maximum of two events of the series"
  - "The ISU Figure Skating Grand Prix Series consists of six events in six countries"（6 站是系列赛规模，不是个人参赛数）
- **ISU 官方**（isu-skating.com, "Figure It Out: How the ISU Grand Prix Series Works"）：
  - "As an athlete or team, you can compete in a maximum of two Grand Prix events during the season."
  - "First place gets 15 points, second place gets 13 points, third place gets 11 points, fourth place gets nine points, and so on. Those points are added together across your Grand Prix events to determine who qualifies for the Final."
  - "For example, if you win both your Grand Prix events, you get the maximum 30 points and your place in the Final is secured."
- **U.S. Figure Skating**（usfigureskating.org, 2026-11-25）：
  - "The Grand Prix Series ... consists of six international events in a cumulative point-scoring format. Each athlete or team is eligible to score points in up to two of the six scheduled events. The top six point-earners in each discipline qualify for the ISU Grand Prix of Figure Skating Final 2026"
- **スポーツ報知原文**（hochi.news, 2026-11-27, NHK杯第1日）：
  - 「◇ＧＰシリーズ 各選手＆組は最大２試合に出場可能。６大会の順位をポイント（１位１５点、２位１３点、３位１１点、４位９点、５位７点、６位５点、７位４点、８位３点）換算し、２戦合計の成績上位６人が前半の世界一決定戦となるＧＰファイナル（１２月・中国）に進出する。」
- **日刊スポーツ**（2026-11-28, GPファイナル進出者一覧，系列赛全 6 战结束后）：
  - 男子〈1〉マリニン 30点、〈2〉三浦佳生 28点；女子〈1〉島田麻央 30点、〈2〉中井亜美 30点、〈3〉千葉百音 28点——与本报图表数字逐一吻合。
  - 岛田麻央：第2战スケートカナダ1位 + 第5战フィンランディア杯1位；中井亜美：第1战フランス杯1位 + 第4战スケートアメリカ1位；千叶百音：第3战中国杯優勝 + NHK杯2位。

### 1.3 本报数字自证（最高 30 = 15+15；若 6 战合计上限应为 90）

- 积分表（報知/ISU）：1位15、2位13、3位11、4位9、5位7、6位5、7位4、8位3。
- 島田麻央 30 = 15+15（两站冠军）；中井亜美 30 = 15+15（两站冠军）；千葉百音 28 = 15+13（冠军+亚军）；三浦佳生 28 = 15+13（15+13 是表中唯一加出 28 的组合）；長岡・森口組 24 = 15+9 或 13+11（两种两站组合均合法）。
- 本报图表上限 30 恰为 2 战合计上限（15+15）；若为 6 战合计，上限应为 90，领跑者 30 分在 6 战后不可能排第一——本报数字本身只在 2 战合计下自洽。

### 1.4 P8 相关各题数字核查（2 战合计下是否仍然成立）

全部成立，无数字因改法失效，无需改任何数字：

| 位置 | 数字 | 核查 |
|---|---|---|
| P6 图表 | 島田30 / 中井30 / 千葉28 / 三浦28 / 長岡・森口24 | 见 §1.3，逐一可由 15/13/11/9 表加出；日刊官方榜单逐一吻合 |
| P6 B 组填空 | 島田30、中井30、千葉28、三浦28、長岡・森口24 | 同上 |
| P6 B 组 | 島田比千葉多 2 分 | 30−28=2 ✓ |
| P6 C 组 | GP 1位 15 点 | 報知/ISU 1位15点 ✓ |
| P6 D 组判断 | 島田与中井同为 30 点 ○ | 两人均为 15+15 ✓ |
| P4 填空/判断 | 島田30、千葉28、三浦 28 点第 2 位 | 日刊：男子〈2〉三浦佳生 28点、女子〈3〉千葉百音 28点 ✓ |
| P4 单选 | 日本女子第 1 是島田麻央（键 B） | 日刊女子榜：〈1〉島田 30点、〈2〉中井 30点（同分，官方排序亦为島田在前——并列分 tiebreak 按两站总分高低）✓ |
| P6 词语框 | 「1位 — 15点」「2位 — 13点」 | 与积分表一致 ✓ |

- 其余「6」字：`content34.py:222`「J1第19節は、12月に何試合ですか。A. 8試合 B. 10試合 C. 6試合」是 J1 场次干扰项，与 GP 积分无关，未动。
- round4 报告 §1 的 GP 段落（P4 47–64、P6 83–100、P8 113–150 的数字核查）除「6戦合計」这一定义句外，数字本身均与本轮复核一致。

## 2. 改动（最小改法，仅三处源码，均为 6→2 的数字替换）

- `content56.py:155`（P6「GPのポイント」框）：
  `シリーズポイント — 6戦の合計点` → `シリーズポイント — 2戦の合計点`
- `content8.py:80`（P8 F 组配对 141–144，选项 a）：
  `6戦の合計点` → `2戦の合計点`
- `content8.py:85`（P8 答案 143 的中文简析）：
  `シリーズポイント＝6场比赛的合计积分 a` → `シリーズポイント＝2场比赛的合计积分 a`
- 答案键不变（仍为 a：流行語 c / 年賀状 b / シリーズポイント a / 締切 d）。
- M1–M3（ja-es 版内西语层小问题）不进核心，未动。
- 改后全仓核查：`6戦`/`6场` 在核心源码中已清零；`2戦の合計点` 恰为上述三处中的两处（:155、:80），第三处为中文简析「2场比赛的合计积分」。

### 2.1 :85 的修复时序（勘误：工作目录草稿 §2.1 已过时）

- 工作目录草稿（01:59 写）称 :85「仍为 6 场，未改」，并以任务书限定两处为由留待协调员定夺——该记载在 01:59 时属实。
- 协调员已定夺（ledger.md:1107）：:85 是「与 F1 同一错误第三处，不留：接续员一并改为 2 场（同一缺陷、同一修复，非新决策）」。
- 接续渲染员据此在渲染前改动 :85：`content8.py` mtime 2026-12-02 04:07:40Z，早于 04:59 的渲染；渲染产物（§3.1）经文本核查已含「2场」，证实渲染用的源码已含 :85 修复。
- 本轮收尾核验员未改任何源码：接手时三处已全为 2 战/2 场，无需重渲染。

### 2.2 未改事项

- KIT §3 第 135 行（趋势来源节）原写「シリーズポイント=6戦の合計点」——随本次 KIT 更新一并更正为 2 战合计（KIT 为本次任务明确授权写入的文件；FIX3 亦有更正 KIT 旧错句的先例）。proofread-round4.md 按任务书不动，其 :69 的已撤销裁决原文保留。
- 未跑 insert.py，未 commit，未 push，未跑 lint --write，未发 Discord，未手改 index.json（按任务书红线）。

## 3. 重渲染与门禁

### 3.1 重渲染（2026-12-02 04:59:32–05:01:09Z，锁 `core-ja-fix1-2026-12-02T04:50:28Z`）

- 取锁：noclobber 原子创建 owner.txt，04:50:28Z 起等，04:59:32Z 取到；取锁前可用内存 965 MB、取锁后 992 MB（均高于 500 MB 门）；渲染后验明 owner.txt 是自己的 token 才释放（05:01:09Z）。
- `run.py` RC=0（04:59:32–04:59:59Z，TOTAL 150）；`render.py` RC=0（04:59:59–05:00:26Z）；`webpdf.py` RC=0（05:00:26–05:01:09Z，48,369 text bytes）。
- 磁盘：渲染时 104G 已用 / 46G 可用（150G fs，70%）。

### 3.2 门禁只读重跑（收尾核验员，2026-12-02 07:00–07:07:39Z，`run-gates-fix1.sh`，日志 `gates-fix1.log`，TMPDIR 在工作目录内）

全部 16 门 RC=0，无失败。无 PDF 重渲染（无须持锁）。

| # | 门禁 | 结果 |
|---|---|---|
| 1 | `run.py`（SVG 重建） | TOTAL 150，A2 48 / B1 75 / B2 27，pages 10/18/18/18/18/18/12/38，model 175 chars，0 FLOW OVERFLOW / 0 HEAD TOO WIDE |
| 2 | `freeze.py baseline` | **8/8 SVGs byte-identical**；P1–P5、P7 与 FIX3 哈希逐字节一致，仅 P6、P8 变化（见 §4）；shipped SVGs 经重跑前后双哈希验证未被改动 |
| 3 | `freeze.py diff`（改前快照 → 新 SVG） | 恰为三处 intended 替换，别无其他：P6 `— 6`→`— 2`（1 换 1）；P8 `6`→`2`（答案 143 简析的数字位）与 `a. 6`→`a. 2`（F 组选项 a）（2 换 2）；其余 6 页 0 变化；每页 CJK 总数不变（P6 1298→1298，P8 2890→2890），新增 CJK 字符 0。工具附记新增 Latin 字符串 1（`a. 2`）标为 "unexpected"——该串即本次修复的选项标号，非 stray 字符串 |
| 4 | `p8.py extract --total 150` | noted set **150/150** |
| 5 | `p8.py compare`（FIX3 P8 vs 新 P8） | **CLEAN**，missing=[] extra_count=0 uncertain=[] **keydiff=[]**——无键变化 |
| 6 | `p8.py compare`（新 P8 vs 自身） | **CLEAN**，keydiff=[] |
| 7 | `occlusion_audit.py --selftest` | 自检 6/6（六类 planted 标记全触发，clean 对照静默） |
| 8 | `occlusion_audit.py`（全 8 页） | **0 flags** |
| 9 | `boxtitle_check.py` | 35 titles，483 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| 10 | `spill_sweep.py` | 36 boxes，126 candidates，**0 SPILL**，126 OBSERVE（均为 informational 邻位注记，0 溢出） |
| 11 | `ja-core-checks.py` | 8 golden phrases BARE 各恰 2×；kinsoku 行首命中 0；P6 chart rects 验证 30/30/28/28/24 |
| 12 | `ja-core-bandscan.py` | top strip collisions ok ok；chart labels 5 条全部 clear（ink end ≤220 < bar start 338） |
| 13 | `sweep-fix1.py`（溢出扫查） | **0 flags**（right>1890 或 y>2690） |
| 14 | `lines-fix1.py` | 1128 visual lines → `ja-core-lines-fix1.txt` |
| 15 | `export-textmd-core.py`（从终版 SVG 导出，永不从 PDF） | `2026-w50-ja-zh-cn.text.md`：51,245 bytes，4639 lines；含「2戦の合計点」×2（P6 框 + P8 选项 a）、「シリーズポイント＝2场比赛的合计积分」×1（P8 答案 143）；「6戦」/「6场」×0 |
| 16 | `pdf-check-fix1.py` + `pdftotext` 三模式 | 见 §3.3 |

### 3.3 PDF 文字层与 P8 字号（门禁 16）

- print 与 web 两版逐页字符数完全一致：[2144, 2326, 1936, 2208, 1932, 1986, 2462, 5893]，合计 20,887；8 页非空字符多重集全部相等（1921/2078/1720/1972/1712/1764/2248/5008）。
- pdftotext 三模式 print vs web 逐字节一致（`cmp` RC=0）：default 48,369 字节，`-layout` 87,934 字节，`-raw` 47,342 字节。web PDF 文字层非空且与 print 一致。
- P8 最小字号 **9.975 pt**（1364 spans，0 个低于 9.75 pt 底线），与 FIX3 持平；版面 1462.5×2025 pt，8 页。

## 4. 交付物（终版，三产物 SHA-256 全文）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7.pdf`（05:00:26Z） | 19,560,699 | `ee3ac2573ac9bec81bf61d59e9aebe217205dcdade66efc7be7f01128dc9ccc4` |
| web PDF `Lucerna-VOL7-web.pdf`（05:01:09Z） | 2,548,655（< 7 MB） | `80b23fa8505dba8623d60eff61fee973e3a6edfce1699def694a0ef860dc9b11` |
| `.text.md` `2026-w50-ja-zh-cn.text.md`（07:07:35Z 从终版 SVG 重导出） | 51,245（4639 lines） | `5327b6db5b58c9cc236a940af4623af2813aed39e1ade1180461481f9ad739f8` |

- 改前对照（`prefix-hashes-fix1.txt`）：print `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 B）、web `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 B）、`.text.md` `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 B）。三产物字节数变化仅 −3 / −11 / 0（纯数字替换 6→2，不改版式）。
- SVG 哈希（改后，`freeze.py baseline` 8/8 验证）：P6 `51580b7cc682140da66e1a6e2990c62974b7fb1fade6d3f326734d073e4c15bb`（改前 `f7bb4251d2a78c5f4b8a8fd8f0b1d244a34f508aa4c2cec62f03465a2638fa59`）、P8 `c9fe15e27ad99d438e631b07e943e4d6198c05293f85bf31a5cdd53bfe4c86b4`（改前 `c1d68fb0d683f542635bee66ed1fa9988cd45a8b66deae4f657f6e6f5fb4a132`）；P1–P5、P7 与改前逐字节一致。
- WEEKLY-KIT.md 已更新：§3 第 135 行「6戦」→「2戦」；§8 追加 FIX1 重跑小节；§10 追加第 10 项（F1 已解决）。
- 审计轨迹（工作目录 `scratch-core-ja-fix1/`）：`gates-fix1.log`、`run-gates-fix1.sh`、`freeze-diff-fix1.json`、`p8-extract-fix1.json`、`p8-compare-fix1.json`、`p8-compare-self-fix1.json`、`occlusion-fix1.json`、`boxtitle-fix1/`、`spill-fix1/`、`ja-core-lines-fix1.txt`、`print-fix1-*.txt` / `web-fix1-*.txt`（三模式）、`render-fix1.log`、`webpdf-fix1.log`、`wait-mem3.log`、`prefix-hashes-fix1.txt`、`svg-prefix-fix1/`、`p8-prefix-fix1.svg`。37 MB 的 `freeze-out-fix1/`（baseline 副本）已按 KIT §9 先例清除——可由 `freeze.py baseline` 一键复现，8 个哈希已记入本 LOG 与 `gates-fix1.log`。

## 5. 说明

- **修完不等于定稿。**本 LOG 只记录修复与门禁结果，不作定稿结论；定稿须另走全量校对（round5 由协调员另派）。
- 本轮未 commit、未 push、未跑 `node lint.mjs --write`、未手改 index.json、未跑 insert.py、未发 Discord。
