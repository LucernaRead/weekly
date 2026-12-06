# W50 nl-es 校对报告 — Round 4（2026-12-05）

**结论：定稿 — 零问题。**

本轮为 sync-A（core-nl build 13 同步）之后的全量重校。Round 3 的"定稿"针对同步
前产物；同步改动仅 Q36 一处，本轮逐项核实该改动五层全部落地、其余内容零漂移，
并从头重做全量校对：三产物 SHA 核对、150 题、全部事实与日期、8 张卡片逐张目检、
全部机械门禁新跑、SVG→PDF 元素全扫——除 §9 的非阻塞观察（全部为 round 3 已记录
的遗留项，无新增）外全部通过，无新增问题。

---

## §1 核对对象（本次校对的产物）

| 产物 | SHA-256 | 大小 | mtime (UTC) |
|---|---|---|---|
| 印刷版 `De-Lucerna-VOL7-nl-es.pdf` | `c960016b1af0fd821998a829f5b27825d8ebbc6fa3154daa0a1eb5d40402d360` | 11,378,193 B | 2026-12-05 17:33 |
| 网页版 `De-Lucerna-VOL7-nl-es-web.pdf` | `a2fcc89f3585dfa741b5e637a344466754167915b14c081b1b945e32d2508c8b` | 1,630,533 B | 2026-12-05 17:34 |
| `2026-w50-nl-es.text.md` | `3ba0f157f4f80268e1c90062d3b752aa71cabd51e15e56c429de9806168b617a` | 50,493 B | 2026-12-05 17:34 |
| `ABSTRACT.txt` | `60c0e75f012601de0a4b5f5a6e6df23d7209ad31e9f0f07771bff558cdaff8e7`（未变） | 377 B | 2026-12-01 13:43 |

三产物 SHA 与任务书及 SYNC-LOG §4 逐字一致。8 张 cards 均为 2026-12-05 17:33
重渲染：p1 `7d693e55…`、p2 `6ea0d2a0…`、p4 `e9856b28…`、p5 `8a304517…`、
p6 `855d32fe…`、p7 `99fa3aaa…` 与 round 3 相同；p3 `34aa6ac5…`、p8 `624e87b8…`
变化——恰为 Q36 改动所及的两页（题干在 p3、答案在 p8），其余 6 页逐字节未变，
与 SYNC-LOG §2 "de/es 仅 p3、p8 变" 一致。8 张 SVG 哈希与 KIT §9 逐张一致。

---

## §2 同步改动 Q36 逐项核实（五层）

唯一改动：题干 `"Rond 19:50 uur ___ wij samen (aftellen)."` →
`"Rond 19:50 uur tellen wij samen ___ (aftellen)."`，键 `"tellen af"` → `"af"`。

| 层 | 核实结果 |
|---|---|
| 源码 `content34.py:76-77` | 新题干 1 处、键 `"af"` 1 处；旧题干 0 处、旧键 0 处 |
| SVG `p3-cultuur.svg` | 新题干 1 处（`tellen wij samen ___ (aftellen).`）；旧式 `___ wij samen` 0 处 |
| SVG `p8-toets.svg` | `36. af — aftellen: tellen af (verbo separable)` 在位 |
| print PDF 文字层 | 第 420 行题干、第 1253 行 `36. af —`，均在位 |
| web PDF 文字层 | 同上，行号逐字相同 |
| `.text.md` | 第 168 行新式；与同步前副本 diff **仅此 1 行**，字节数不变（50,493） |

语法复核：新式与 P3 正文原句 `"Rond 19:50 uur tellen we samen af, dan ontsteken
we de lichtjes in de boom."` 一致——可分动词 aftellen 的粒子 `af` 置于句末，
`tellen wij samen af` 语序正确；旧式 `"___ wij samen"` 填 `tellen af` 亦可成立，
但新式与正文逐字呼应，更优。Gloss `"aftellen: tellen af (verbo separable)"` 不变。
核心侧对照：core-nl `content34.py:76-77` 为同一新式（仅讲解层为中文），本版与
核心 build 13 逐字一致。

**Round 3 §3.1 遗留项已关闭**：本轮真 core baseline（core-nl 源码重建 vs 已发货
core SVG）为 **8/8**——核心 fix1 build 13 落地时 SVG 已重建，源码与 SVG 重新同步。
本版 Q36 现与核心一致，不再存在"核心改了、本版未同步"的状态。

---

## §3 未动项逐项核对

- **F1 PSV 主客场**：新/正确写法在位——P4 正文、Q57、Q138、P7 金句均为
  `"PSV won met 4–0 van Go Ahead Eagles"`，Q138 译文 `"en casa"`；旧写法
  `0–4 bij Go Ahead` 在 `content34.py`、`content7.py`、`content8.py` 中 0 命中。
- **F2 Top 40 第 48 周**：新/正确写法在位——P3 正文 Babydoll #1、Flower #7（+10）、
  Last Christmas 与 Mariah Carey 不在榜；Q41、Q45（键 6）、Q107、P7 完成时例句
  `"Flower In A Hurricane is geklommen naar nummer 7."` 均一致。
- **F3 3voor12 时态**：现在时写法在位——P5 正文 `"… spelen live. Stemmen kan …
  hoor je …"`（Q78 同），与 core 一致。
- **Q124**：干扰项 A `nummer 21` / C `nummer 26`、键 B 不动——`content8.py:40`、
  `.text.md:423`、P8 卡片三处一致。
- **Q45**：键 6 不动（`content34.py`、`text.md:181`、P8 印 `"45. 6 —"`）。
- **他版事项**：de P8 行距修正、es/fr P1 桥接行修正与本版无关，未动本版文件。
  （附带：本版 P1 桥接行 fix1 修正 `"Ver las páginas 2–6 para las fechas y horas."`
  在 P1 卡片 DEZE WEEK 框内在位，无超框。）
- **TO-FILL**：源码中仅 `content34.py:127` 一处代码注释；`.text.md` 中 4 处
  `"nog niet bekend"`（第 15 轮赛果、Thialf、F1 阿布扎比、3voor12 得主），P4
  卡片 `"UITSLAGEN: NOG ONBEKEND"` 框在位——均为预期占位，填数后须再校对。

---

## §4 机械门禁（本轮新跑）

日志在 `hidden_files/w50/scratch-nl-es-round4/proof-round4/`：

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（版自身重建） | **8/8 OK**，SVG 字节一致 |
| `freeze.py baseline`（真 core-nl 重建） | **8/8 OK**（round 3 时 6/8 的核心侧不同步已关闭，见 §2） |
| `freeze.py diff`（core build 13 vs 本版） | rc=0；+453 拉丁串，+16 CJK（全为 U+3000，每页 2 个）——与 round 1/2/3 相同 |
| `p8.py compare` | **CLEAN**，150/150 noted，keydiff=[137,138]（翻译键重定向，仅提示） |
| `occlusion_audit.py` | 自检 OK，**0 flags** |
| `boxtitle_check.py` | 19 标题，261 正文行，**0 DEFECT**，0 OBSERVE |
| `spill_sweep.py` | 27 框，51 候选，**0 SPILL**，51 OBSERVE |
| 印刷版 / 网页版文本层 | `cmp` 逐字节一致；raw 文本各 48,028 B（SHA `d568ea25…`，与 SYNC-LOG 一致）；默认模式各 48,981 B；8 页，1462.5×2025 pt |
| P8 最小字号（PyMuPDF） | **10.125 pt**，中位 10.35，397 spans，0 spans < 9.75 pt（SOP §1.1 下限 9.75；与 round 1/2/3 相同） |

---

## §5 150 题逐题重推

- 题量完整 1–150（含合并组 25–28、141–144）；按页 10/18/18/18/18/18/12/38；级别
  **A2 48 / B1 71 / B2 31**（程序化统计：带级别标签 142 题 + 合并组 25–28 为 A2、
  141–144 为 B2）；Q150 model essay **100 词**（程序化计数）。与 round 3 一致。
- 全部 150 答案对照正文逐题重核，**全部正确**。算术重验：Q45 7−1=6，Q46 71−34=37，
  Q85 34+28=62，Q87 34+28+22+16=100。Q36 新键 `af` 见 §2。
- P8 键 vs `.text.md` 程序化比对：137 项 0 不一致；合并组 25–28（d/a/b/c）与
  141–144（c/a/b/d）、翻译题 137–140（全句答案）逐项手核一致；Q150 为开放写作，
  P8 以 "✓ Ver el texto modelo en la sección H (100 palabras)" 标注，按设计无单键。
  合计 **149/149 一致**。
- P7 8 条金句逐字核对原文页，全部一致，页码标注正确（含 PSV 4–0 句，p.4；
  "Op 6 december zwaaien we Sinterklaas uit…" 出自 P7 词汇节，标注 Pagina 7 正确）。

---

## §6 日期（`date -d`，Europe/Amsterdam，全部核实）

2026-12-07 周一、12-08 周二、12-09 周三、12-11 周五、12-12 周六、12-13 周日、
12-14 周一、12-15 周二、12-06 周日、12-04 周五、12-05 周六、2026-11-12 周四、
2026-11-17 周二、2026-12-19 周六、2027-02-28 周日、1843-12-19 周二、
2026-11-30 周一、2026-11-29 周日、2026-11-26 周四、2026-11-09 周一、
2026-11-01 周日。第三主日（12-13）与圣诞假期始于 12-19 周六亦与日历一致。
与 round 3 相同。

---

## §7 事实再核实

除 Q36 一行外，`.text.md` 与 round 2 逐字节相同（本轮以同步前副本 diff 确认仅
168 行一处改动），round 2 于 2026-12-05 用新鲜公开来源所做的全部事实核实继续
有效（Top 2000、Gouda、Dickens、第 14/16 轮、欧战、Belastingplan、Robinson、
年度词、F1、Thialf、圣诞市场、Sinterklaas、A Christmas Carol，见 round 2 §6）。
Q36 改动不涉事实——其新式直接取自 P3 正文原句（见 §2）。本轮另逐项复核核心
fix1 三项在本版的写法（见 §3），全部在位、无旧写法。

---

## §8 版式 / 目检（8 张卡片逐张看过）与 SVG→PDF 全扫

`cards/*.png` 全部目检：无溢出、无重叠、无缺图、页脚完整。P1 刊头/议程/数字框/
闪电测验齐全；P2 四词框与照片出处齐全；P3 Q36 新题干在位、Flower 句在位；
P4 PSV 句与 "UITSLAGEN: NOG ONBEKEND" 待定框在位；P5 3voor12 段与照片在位；
P6 图表 34/28/22/16 与 Q83–87 一致；P7 例句、金句与读者园地在位；P8 全部
150 题与答案在位，答案 36 印 "36. af —"、答案 45 印 "45. 6 —"。

SVG→PDF 程序化全扫：取每页 SVG 全部 `<text>` 元素（共 1832 个），去空白后在
两份 PDF 的全文（`pdftotext -raw`）中检索；字距归一化后 print 与 web 均为
**0 缺失**。唯一初筛命中为 P1 刊别 `"SEMANARIO NEERLANDÉS"`——该行在 PDF 中为
字距排版（raw 模式作 `S E M A N A R I O …` 抽出，默认模式第 11 行整句在位），
非缺失。计数口径说明：本轮 1832 为全部 `<text>` 元素数；round 3 的 1976
为另一计数口径（其日志另有 ≥20 字符子集 987 个亦 0 缺失），结论一致。
另：print/web 文本层逐字节一致（§4）。

占位：TO-FILL 在 `.text.md` 与 SVG 文本中为 **0 处**代码外占位（仅
`content34.py:127` 一处代码注释，见 §3）；SVG 中 "XXX"/"TBD" 命中均为
base64 图数据子串，非文本。

---

## §9 非阻塞观察（不影响定稿判断；全部为 round 3 已记录的遗留项，无新增）

1. **Q106**（round 3 观察 2，未变）：题干 `(gaan)` → 答案 `zijn geweest`。
   严格 perfectum 应为 `zijn gegaan`；P7 B1 节例句本身即 "Ik ben naar Groningen gegaan"。
   `zijn geweest` 在荷兰语中是惯用说法（去了又回来了），可成立，但与本节例句不一致。
   观察项，非阻塞。
2. **P5 3voor12 现在时**（round 3 观察 3，未变）：12 月 4 日在刊期（12 月 7–13 日）
   之前，现在时描述的是已过去的事件；Q78 同病。这是 core-nl fix1 的既定写法
   （core round 5 已通过），fanout 不得偏离 core。观察项。
3. **Robinson 锚点**（round 3 观察 4，未变）："na vier afleveringen zijn er drie uit"
   字面为真，但第 5 集（11 月 29 日）已有 Denice Dest 第 4 个出局；到第 7 集
   （12 月 13 日）时数字已旧。KIT §6 称四集锚点为 core 既定写法。观察项。
4. **Round 1 遗留的 frozen core 细节**（仍在，无变化）：P2 "LICHT" 注释同义反复
   （"Luz de las velas: la luz de las velas"）；P1/P2 注释 "gratis gratis"；
   P1 "DE WEEK IN CIJFERS" 显示 "28 — e editie"（间距怪）。均为风格/排版冗余，非错误。
5. **未独立再证项**（round 3 观察 6，未变）：Stembus投票窗口 "Elke dag van 12:00
   tot 16:00 uur" 与 Spotify 11 月 28 日位次（Babydoll #1、Last Christmas #4、
   Mariah Carey #5）本轮未从公开档案直接再证，无反证。记为未独立再证，非阻塞。
6. **ABSTRACT.txt**：单行西班牙语，无 ASCII 双引号，内容与本期一致（Top 2000 top 10、
   市场、Gouda、Eredivisie 第 14 轮、Belastingplan、A2–B2、150 练习），SHA 与 round 3 一致，未变。
7. **Round 3 观察 1 已关闭**（见 §2）：核心侧 Q36 待同步问题随 core build 13 落地
   与本次同步消除；本版 Q36 现与核心逐字一致。

---

## §10 方法与记录

- 全量重读 `.text.md`（461 行）+ 两份 PDF 文本层 + 8 张卡片；机械门禁 8 项新跑
  （含两种口径的 freeze baseline）；事实以 round 2 的 2026-12-05 新鲜来源核实为准
  （`.text.md` 除 Q36 一行外逐字节相同，diff 已验）+ 本轮复核核心 fix1 三项与
  Q36 五层；日期 `date -d` 重核；SVG→PDF 元素级全扫 1832 项；P8 键 vs `.text.md`
  程序化比对 + 手核补齐 149 项。
- 本轮未改任何源码、未重渲染、未 commit/push、未碰推循环与 stash，未跑
  `lint --write`。只读 + scratch 日志 + 本报告。
- Scratch：`hidden_files/w50/scratch-nl-es-round4/`（`WORK-LOG.md`；
  `proof-round4/` 下 `print.txt`、`web.txt`、`print-raw.txt`、`web-raw.txt`、
  `freeze-baseline-edition-r4.log`、`freeze-baseline-core-r4.log`、
  `freeze-diff-r4.log`、`p8-compare-r4.log`、`p8-fontsize-r4.log`、
  `p8-vs-text-r4.log`、`p8_vs_text.py`、`occlusion-r4.log`、`boxtitle-r4.log`、
  `spill-r4.log`、`svg-vs-pdf-r4.log`、`svg_vs_pdf.py`、
  `freeze-r4-edition/`、`freeze-r4-core/`）。
- **下一步**：本版已定稿（同步后重校零问题），可按流程入仓（insert + commit + push 由生产方执行）。
