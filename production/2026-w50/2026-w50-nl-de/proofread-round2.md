# 校对报告 Round 2 — 2026-w50-nl-de（目标语荷兰语 × 读者母语德语）

**FINAL**

- 校对员：独立校对员，第 2 轮（同步后全量重校；未参与本版渲染与 core-nl build 13 同步）
- 校对时间：2026-12-05（UTC 约 19:00–20:30）
- 版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-de/`
- 核心对照：`/home/hatch/workspace/weekly-git/production/2026-w50/core-nl/`（build 13）
- 结论：**FINAL — 定稿。零 blocking 缺陷。**
- round1 结论说明：round1（`proofread-round1.md`，2026-12-04）针对同步前产物，
  其「定稿」结论已过期；本轮针对同步后新三产物从头全量重做，不复用 round1 结论。
  本轮复核中 round1 的 150 题重推、日期表、事实核实等结论所涉正文除 Q36 外一字未动，
  逐项核对见 §4；Q36 改动本身见 §3。
- 门禁日志与中间件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-de-round2/`
 （freeze / p8 / occlusion / boxtitle / spill 日志、print-web 文字层 `-raw`/`-layout`
  四份、`old-norm.txt`/`new-norm.txt`）。本报告写在版目录下，未覆盖 round1 报告。

## 1. 三产物实测 SHA-256 与大小（与任务书逐项比对）

| 产物 | 大小（字节） | SHA-256（实测） | 任务书 | 比对 |
|---|---|---|---|---|
| print `De-Lucerna-VOL7-nl-de.pdf` | 11,378,586 | `d78e16eda17d40602134fae376223dbec6aedca8dfd90c83466d063f4f231d01` | 11,378,586 B / `d78e16ed…231d01` | ✓ 一致 |
| web `De-Lucerna-VOL7-nl-de-web.pdf` | 1,630,925 | `120fbe815a7555611fc8b51ae26a10742d467a26d6190b72f4b20f7c3c6c288a` | 1,630,925 B / `120fbe81…c6c288a` | ✓ 一致 |
| 文本 `2026-w50-nl-de.text.md` | 50,635 | `d6bc3a2a316f031e5b8603d1b06402360975c8383185cd32c52c28aaad66df48` | 50,635 B / `d6bc3a2a…66df48` | ✓ 一致 |

三产物时间戳 2026-12-05 18:41–18:42 UTC，与任务书一致。刊头 VOL.7、刊期
2026-12-07–13、副标「TEXT AUF NIEDERLÄNDISCH　ERKLÄRUNGEN AUF DEUTSCH」、
页脚「Seite N von 8」8 页齐全（逐页见 §4）。8 张 `svg/*.svg` 哈希与 KIT §9
逐字一致（p3 `8508550e…df12c`、p8 `8b1ba4ae…07e60d` 为同步后新值，其余 6 张不变）。

## 2. 门禁独立重跑（逐项数字；全部用 `tools/venv/bin/python`，out 目录在版外 scratch）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（核心 core-nl） | **8/8 OK**，rc=0；shipped 核心 SVG 重建后 sha256 全等，8 文件 re-hash 无改动 |
| `freeze.py baseline`（本版 nl-de） | **8/8 OK**，rc=0；重跑构建与 shipped 本版 SVG 全等 |
| `freeze.py diff`（核心 SVG vs 本版 SVG） | rc=0；新增拉丁串 **482** 条（德语讲解层，预期内）；新增 CJK 字符 **13** 个，全部为 U+3000 全角空格分隔符；荷兰语正文冻结 |
| `p8.py extract`（核心 P8） | **150/150** |
| `p8.py extract`（本版 P8） | **150/150** |
| `p8.py compare`（核心 vs 本版） | **CLEAN**；missing=[]、extra_count=0；keydiff=[137, 138]（E 翻译题答案键按读者语重定向，informational，非失败，与 KIT 一致） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | **25 titles、262 body lines、0 DEFECT、0 OBSERVE** |
| `spill_sweep.py` | **27 boxes、53 candidates、0 SPILL、53 OBSERVE**（均为 ABOVE 观察项，无溢出） |
| print/web 文字层 `-raw` | 各 **47,962 B，逐字节一致**（cmp 通过；SHA `8c553fa9335d0351b26061c4552879a48eb6336c446f110bac6f681f70db65e1`） |
| print/web 文字层 `-layout` | 各 **109,079 B，逐字节一致**（cmp 通过） |
| P8 最小字号（PyMuPDF 实测） | **10.125 pt**，P8 共 397 spans，中位 10.350 pt，0 spans < 9.75 pt；≥ SOP §1.1 下限 9.75 pt，低于 11.25 pt 目标，按 §1.1 步骤 4 放行；页尺寸 1462.5×2025.0 |

以上数值与 SYNC-LOG §5 de 列、KIT §10 逐项一致。

## 3. Q36 五层核实（核心改动：题干 + 键）

新题干：`Rond 19:50 uur tellen wij samen ___ (aftellen).`，键 **`af`**，
gloss 不变（`aftellen: tellen af (trennbares Verb)`）。

| 层 | 新题干命中 | 旧题干命中 | 备注 |
|---|---|---|---|
| 源码 `content34.py:77` | 1 | 0 | 键 `"af"` 在位 |
| SVG `svg/p3-cultuur.svg` | 1 | 0 | 卡面目检亦见新题干（§4 P3） |
| print PDF 文字层 | 1 | 0 | |
| web PDF 文字层 | 1 | 0 | |
| `.text.md` 第 168 行 | 1 | 0 | `36. [B1 · Sätze vervollständigen] Rond 19:50 uur tellen wij samen ___ (aftellen). — Antwort: af (aftellen: tellen af (trennbares Verb)) [Ergänzen]` |

- P8 答案 36：print/web 文字层第 1260 行均为 `36. af — aftellen: tellen af (trennbares Verb)`；
  `36. tellen af` 在 print 文字层与 `.text.md` 中均为 0 处；SVG p8 内 `36. af` 1 处。
- `.text.md` diff vs 同步前副本（`scratch-nl-sync-a/text-before-nl-de.md`）：**仅 1 行（168，Q36）**，
  与 es 同模式（题干 +7 字、键 −7 字相抵，字节数不变 50,635）。
- 锚点（新 print 文字层，空白归一化后）：
  `PSV won met 4–0 van Go Ahead Eagles` 3 处（P4 正文、Q57 题干形式、P7 金句第 5 条；
  Q138 为德语译文答案，不计入荷兰语句数）；`Flower In A Hurricane stijgt tien plaatsen naar nummer 7` 1 处；
  `Vrijdag 4 december is het 3voor12 Song van het Jaar-festival`（现在时）1 处；
  旧 `PSV won met 0–4 bij Go Ahead` 0 处；旧 `Last Christmas … klimt naar nummer 21` 0 处；
  `nummer 26` 仅 1 处，为 Q124 干扰项 C（保留不动，与核心 build 13 一致）；
  Q45 键 `45. 6 —` 1 处；Q124 键 B 在位。
- 新旧文字层口径说明（独立复核，见 §5 观察 1）：新 `-raw` 47,962 B vs 12-02 旧值 48,907 B，
  去空白后字符总量新旧同为 38,158、字符多重集逐字相同——内容上仅 Q36 一处改动，
  945 字节差确为 pdftotext 提取口径差异（旧版刊头字距文本逐字母分行）。

## 4. 逐页核对（print/web 两 PDF 文字层 8/8 页；`.text.md` 与 PDF 内容逐项）

### 4.1 逐页文字层（`pdftotext -raw`，按换页符分 8 页）

| 页 | 字符数 | 页脚 `Seite N von 8` | 内容抽查 |
|---|---|---|---|
| P1 | 4,260 | ✓ | 刊头、VOL.7、议程、目录、练习 1–10、照片+图说、闪电测验 7–10 |
| P2 | 4,670 | ✓ | 标题、正文、WIST JE DAT?、EN JIJ?、四词框、练习 11–28（含 25–28 配对 a–d） |
| P3 | 4,844 | ✓ | 新 Q36 题干、Flower #7 句、Dickens、GOUDA IN CIJFERS、练习 29–46 |
| P4 | 5,269 | ✓ | PSV 4–0 正文、积分榜、TO-FILL 框「UITSLAGEN: NOG ONBEKEND」+ 德语披露、练习 47–64 |
| P5 | 4,678 | ✓ | 3voor12 现在时、Award Elmer、Robinson 第 7 集、练习 65–82 |
| P6 | 4,835 | ✓ | 税收计划、图表 34/28/22/16 + OEFENDATA 标注、练习 83–100 |
| P7 | 5,744 | ✓ | A2/B1/B2、PAS OP 4 条、HET WOORD、读者园地（示例信 + 荷德双语披露 + VOL.8 承诺）、金句 8 条、VOLGENDE WEEK |
| P8 | 12,487 | ✓ | A–H 8 组（113–150）、答案附录 1–150、范文 100 词 |

### 4.2 `.text.md` 与 PDF 内容一致

- 注册表：`.text.md` 练习行 **142 条** + 配对题头 2 组（25–28、141–144）覆盖 8 题 =
  **150 distinct（1–150 无缺无重）**；CJK 0 个汉字（仅 U+3000 分隔符 ×60，见 §5 观察 2）；
  读者面无 TO-FILL 字样（0 次），「nog niet bekend」×4。
- 答案附录交叉核对：print 文字层答案区解析出 145 条（137–140、150 因 `-raw` 换行
  未被行解析器捕获，已逐条 grep 确认在位：137 德语译文、138 `Der PSV hat zu Hause mit 4–0 …`、
  139 `De ceremonie … is voor de Waag`、140 一院句、150 `✓ Mustertext … (100 Wörter)`）；
  与 `.text.md` 行内答案逐键比对，**0 处键不一致**；配对 141–144 键 c/a/b/d 两边一致。
- 数字答案复核：Q43 `71`、Q44 `34`、Q45 `6`、Q46 `37`（71−34）、Q84 `28`、Q85 `62`（34+28）、
  Q86 `22`、Q87 `100`（34+28+22+16），print 与 `.text.md` 一致。
- 练习题干：`.text.md` 142 条题干逐条在 PDF 文字层中核对——精确匹配 129 条，
  其余 13 条（`71 − 34 = ___.` 及 97–100、133–140 的 Sätze-bilden/翻译题，含 `→ ___` 跨行）
  为提取换行 artifact，按词子序列核对全部在位，**0 条真正缺失**。
- 逐页锚句：每页取 2 句 `.text.md` 正文句与对应 PDF 页逐字比对，16/16 在位（§4.1 表）。
- 范文：`.text.md` Tekstmodel 空白分词计 **100 词**（与 P8 答案 150 条 `100 Wörter` 一致）。
- 日期星期：`TZ='Europe/Amsterdam' date -d` 复核——2026-12-06 周日、12-07 周一、12-08 周二、
  12-09 周三、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-19 周六、
  12-25 周五、2026-11-28 周六、12-01 周二、12-04 周五、2027-02-28 周日；文中出现的
  星期+日期写法（Maandag 7 / Vrijdag 11 / Zaterdag 12 / Zondag 13 / Maandag 14 / Zondag 6 /
  Vrijdag 4 december）全部与日历一致。
- 150 题答案正确性：除 Q36 外正文一字未动，round1 的逐题重推结论（数字、语法、判断、翻译、
  配对、金句逐字）经本轮抽查复核无变化；Q36 新键 `af`：`aftellen` 为可分动词，
  主句现在时 `wij tellen … af`，分离前缀置句末，键正确。

### 4.3 8 卡目检（`cards/*.png` 逐张看过）

| 页 | 目检记录 |
|---|---|
| P1 | 刊头、VOL.7、副标、横幅、议程框、目录、数字框、练习 1–6、照片+图说、快讯、闪电测验 7–10 均齐全，无溢出/重叠/压字/压页脚；第一栏末句跨栏接续正常 |
| P2 | 标题、正文三栏、照片+图说、WIST JE DAT?、EN JIJ?、四词框、练习 11–28（含 25–28 配对 a–d）均齐全，无溢出/重叠；HINWEIS gloss 框内完整 |
| P3 | 标题、三栏正文、DICKENS LEZEN、MEER LICHT IN DECEMBER、LEZEN EN LUISTEREN、照片+图说、GOUDA IN CIJFERS、练习 29–46 均齐全，无溢出/重叠；**Q36 新题干在位**；第 4 栏 GOUDA IN CIJFERS 框下有较大留白（版式留白，非溢出） |
| P4 | 标题、四栏正文、积分榜框、HINWEIS、照片+图说、TO-FILL 框（含德语披露）、练习 47–64 均齐全，无溢出/重叠；**卡面无异常**（像素与 12-02 freeze 副本逐像素相同，见 §5 观察 3） |
| P5 | 标题、正文、JONGEREN IN CIJFERS、EN JIJ?、ZO STEM JE MEE、照片+图说、练习 65–82 均齐全，无溢出/重叠；第 2 栏 HINWEIS 框下有较大留白（版式留白，非溢出） |
| P6 | 标题、正文、图表（34/28/22/16 柱状图 + OEFENDATA 标注）、VOOR OF TEGEN?、DE EERSTE KAMER 框、练习 83–100 均齐全，无溢出/重叠 |
| P7 | A2/B1/B2 三栏、PAS OP 4 条、HET WOORD、BRIEVEN VAN LEZERS（示例信 + 荷德双语披露 + VOL.8 承诺）、照片+图说、金句 8 条（含 PSV 4–0 句及德语简析）、VOLGENDE WEEK（VOL.8）横幅均齐全，无溢出/重叠；读者园地板底在金句分隔线之前 |
| P8 | A–H 全部 8 组（113–150）与答案附录 1–150（含范文 100 词）均齐全，无溢出/重叠；写作区与 141–144 配对区并列干净；答案 36 印 `36. af —` |

### 4.4 ABSTRACT.txt 与 registry

- `ABSTRACT.txt`：一行，352 字节，德语读者版摘要，无 ASCII 双引号，含 VOL.7、
  日期 7.–13. Dezember 2026、主题、A2–B2、150 Übungen。✓
- 8 张卡片字节与 KIT §9 逐字一致（p1 1,085,345；p2 878,423；p3 967,085；p4 1,054,091；
  p5 971,757；p6 797,978；p7 1,159,959；p8 1,246,970）。
- print 文字层汉字 0 个；`.text.md` 汉字 0 个（仅 U+3000 ×60）。

## 5. 发现的问题

### Blocking：无。0 项。

### Minor：无。

### Observation（非阻塞，记入记录，不构成定稿障碍）

1. **文字层字符总量数字 39,333 未能独立复现（SYNC-LOG §5 / KIT §10 的数字，非内容问题）**：
   同步日志与 KIT 称新旧文字层「去空白后字符总量同为 39,333」。本轮用四种方法独立重算
   （pdftotext `-raw`、`-layout`、PyMuPDF `get_text`、`get_text(sort=True)`），
   新旧两版去空白后字符量均为 **38,158**、字符多重集逐字相同。39,333 这个数本身未能复现
   （可能为另一口径的计数），但其承载的实质结论——「新旧内容除 Q36 外逐字相同」——
   已由更强证据独立证实（`.text.md` 仅 1 行 diff、SVG 仅 p3/p8 变、字符多重集相同、
   词多重集差异仅为刊头字距单字母分合）。不改产品、不改 KIT 数字亦可定稿；
   建议后续同步日志写明计数口径。
   另：`-raw` 提取的栏序在新旧两版间不同（同词异序），属 pdftotext 栏序 artifact，
   内容相同，目检卡面亦证实版式未变。
2. **`.text.md` 含 U+3000 ×60**：全部为双语标题分隔符（如 `KERSTMARKT IN VIER WOORDEN　Vier Schlüsselwörter`），
   汉字 0 个；与 freeze diff 新增 CJK 13 个全为 U+3000 同类。round1 所称「CJK 0 字符」
   应理解为「汉字 0」，严格计数下 U+3000 属于 CJK 区。既定分隔符惯例，非问题。
3. **p4 卡片 +3,178 字节已核实无异常**：KIT §10 观察称 p4 卡片 1,050,913 → 1,054,091 而 p4 SVG 哈希未变。
   本轮将新 p4 卡片与 12-02 freeze 副本（`scratch-nl-fanout-B/freeze-de-B2/build-copy/cards/p4-sport.png`，
   同为 1,054,091 B）逐像素比对：**像素逐字相同**，差异仅为 PNG 编码层（1,050,913 应为更早一次
   中间渲染的编码结果）；卡面目检亦干净。无异常，观察关闭。
4. **gloss 计数口径**：round1 称 gloss 6、KIT §7 称 gloss 5——前者含 P1 行内 gloss、
   后者仅计 5 个 HINWEIS 框；内容本身无缺失。口径差异，非问题。
5. **沿用 round1 观察项（内容未动，仍成立，非阻塞）**：P5 音乐节现在时（fix1 既定选择，
   以 11-30 付印日为准）；Robinson「na vier afleveringen」锚定；P1 SVG 源内不可见中文
   （三色蛾标志 `<title>`，读者面不可见）；P3/P5 版式留白；P1 播出句未提 12-24 开幕秀。
   本轮不重议，均不构成定稿障碍。

## 6. SYNC-LOG 与 KIT 核对

- SYNC-LOG §0：de 在同步前已是 build 12、仅 Q36 为旧——与 round1 §5 一致。✓
- SYNC-LOG §1.1：Q36 改动（键 `"tellen af"` → `"af"`、题干改动、gloss 不变）与源码实测一致。✓
- SYNC-LOG §2：SVG 仅 p3/p8 变——实测 8 张 SVG 哈希与 KIT §9 一致，p3/p8 为同步后新值。✓
- SYNC-LOG §4 de 行：三产物 SHA/字节与本轮实测逐字一致（见 §1）。✓
- SYNC-LOG §5 de 列：门禁数字与本轮独立重跑逐项一致（见 §2）；`.text.md` diff 仅 1 行（168）已独立复现。✓
- SYNC-LOG §6.1：渲染补完记录（等锁 525 轮、18:40–18:42Z、三产物 SHA、门禁全绿）与盘上产物一致；
  §6.2「仍须全量重校」即本轮，已完成。✓
- SYNC-LOG §7 / KIT §9 / §10：KIT 更新内容与盘上产物一致；§10 文字层字节说明的实质成立，
  仅 39,333 一数未能复现（见 §5 观察 1）。✓（带观察）
- 未做事项（纪律）：未改任何生产文件，未渲染（本轮只读盘上产物，未取渲染锁），未跑 lint，
  未做 git 操作，未碰推循环 / stash / 他人锁，未动其他版 / 核心。只写本报告
  `proofread-round2.md`；门禁日志在 hidden_files scratch 下。

## 定稿结论

**FINAL。** 本轮针对同步后新三产物全量校对：门禁 8 项全绿，Q36 五层核实全过，
150 题注册表完整、print/web/`.text.md` 三方答案键 0 不一致，8 页逐页核对通过，
8 卡逐张目检无溢出/重叠/压字，锚点 PSV 4–0 / Flower #7 / 3voor12 现在时在位，
ABSTRACT 与 registry 齐全。**零 blocking 缺陷，零 minor 缺陷**，5 项观察均为非阻塞记录。
按 SOP §8，本轮即为定稿轮。

---

**独立校对声明**：本轮校对员未参与本版渲染与 core-nl build 13 同步工作，
全部结论来自独立重跑与重读。核对的文件：三产物（print PDF、web PDF、`.text.md`，
SHA 见 §1）、8 张 `svg/*.svg`（哈希与 KIT §9 比对）、8 张 `cards/*.png`（逐张目检）、
源码 `content34.py`（Q36 行）、`WEEKLY-KIT.md`（§1/§7/§9/§10）、`ABSTRACT.txt`、
`SYNC-LOG.md`（`scratch-nl-sync-a`，§0–§7）、渲染 `WORK-LOG.md`（`scratch-nl-de-render`）、
同步前 `.text.md` 副本与旧 print 文字层副本（`scratch-nl-sync-a/text-before-nl-de.md`、
`scratch-nl-fanout-B/print-de.txt`）、12-02 p4 卡片 freeze 副本。
门禁工具均取自 `tools/`（`freeze.py` / `p8.py` / `occlusion_audit.py` /
`boxtitle_check.py` / `spill_sweep.py`），用 `tools/venv/bin/python` 运行。
