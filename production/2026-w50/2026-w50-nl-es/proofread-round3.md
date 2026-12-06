# W50 nl-es 校对报告 — Round 3（2026-12-05）

**结论：定稿 — 零问题。**

Round 2 的唯一阻塞项 B1（P3 正文缺 "Flower In A Hurricane stijgt tien plaatsen
naar nummer 7." 一句）已由重渲染修复并经本轮四层独立复核确认入版。本轮为从头
全量重校：三产物 SHA 核对、150 题、全部事实与日期、8 张卡片逐张目检、全部机械
门禁新跑、SVG→PDF 元素全扫——除 §9 的非阻塞观察外全部通过，无新增问题。

---

## §1 核对对象（本次校对的产物）

| 产物 | SHA-256 | 大小 | mtime (UTC) |
|---|---|---|---|
| 印刷版 `De-Lucerna-VOL7-nl-es.pdf` | `b26ec7688e3ecc6730d124990c154f5eb4f9c49be4fd1db6f09e112602cd2641` | 11,378,200 B | 2026-12-05 13:33 |
| 网页版 `De-Lucerna-VOL7-nl-es-web.pdf` | `e29581bf97e88c1efb9afe24117746fddc21c4ad4c01f76ec01e7f9c3a65fc40` | 1,630,545 B | 2026-12-05 13:34 |
| `2026-w50-nl-es.text.md` | `63914aeec0bfc465b67f7ed002246a2b298c34825cfba76ebaf5bbc26678aff8` | 50,493 B | 2026-12-05 01:09 |
| `ABSTRACT.txt` | `60c0e75f012601de0a4b5f5a6e6df23d7209ad31e9f0f07771bff558cdaff8e7`（未变） | 377 B | 2026-12-01 13:43 |

三产物 SHA 与 FIX2-LOG 逐字一致。8 张 cards 均为 2026-12-05 13:33 重渲染，
SHA 与 FIX2-LOG §3 一致（p1 `7d693e55…`、p2 `6ea0d2a0…`、p3 `299bfe2d…`、
p4 `e9856b28…`、p5 `8a304517…`、p6 `855d32fe…`、p7 `99fa3aaa…`、p8 `e8bd5649…`）。

---

## §2 B1 已修复（四层独立复核）

- **print PDF 文字层**：`pdftotext -raw` 第 327–328 行
  "op nummer 1. Flower In A Hurricane / stijgt tien plaatsen naar nummer 7."；
  `stijgt` 1 命中。
- **web PDF 文字层**：同上，第 327–328 行逐字相同；`stijgt` 1 命中。
- **两份文字层 `cmp` 逐字节一致**（本机 poppler 24.02.0 的 `-raw` 抽取各 48,028 B；
  FIX2-LOG 的 48,981 B 为默认模式抽取，内容相同——行号 327–328 与本轮 `-raw`
  结果一致，字节数差异仅为抽取模式）。
- **P3 卡片目检**：中栏 Top-40 段现为 "…op nummer 1. Flower In A Hurricane
  stijgt tien plaatsen naar nummer 7. Last Christmas van Wham! …"，该句在位。
- **SVG→PDF 全扫**（§8）：B1 的两个 text 元素在两份 PDF 中均存在。
- **出处恢复**：Q41（`Flower In A Hurricane ___ (klimmen) naar nummer 7`，答案
  is geklommen）与 Q45（`Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen`，
  答案 6）在 P3 正文现均有出处；Q107（P7，同题）不受影响。

---

## §3 机械门禁（本轮新跑）

日志在 `hidden_files/w50/scratch-nl-es-round3/proof-round3/`：

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（版自身重建） | **8/8 OK**，SVG 字节一致（与 round 2 / rerender 相同） |
| `freeze.py baseline`（真 core-nl 重建） | **6/8**，p3/p8 DIFF——见 §3.1，非本版问题 |
| `freeze.py diff`（core-nl vs 本版） | rc=0；+453 拉丁串，+16 CJK（全为 U+3000，每页 2 个）——与 round 1/2 相同 |
| `p8.py compare` | **CLEAN**，150/150 noted，keydiff=[137,138]（翻译键重定向，仅提示） |
| `occlusion_audit.py` | 自检 OK，**0 flags** |
| `boxtitle_check.py` | 19 标题，261 正文行，**0 DEFECT**，0 OBSERVE |
| `spill_sweep.py` | 27 框，51 候选，**0 SPILL**，51 OBSERVE |
| 印刷版 / 网页版文本层 | `cmp` 一致；raw 文本各 48,028 B；8 页，1462.5×2025 pt |
| P8 最小字号（PyMuPDF） | **10.125 pt**，中位 10.35，397 spans，0 spans < 9.75 pt（SOP §1.1 下限 9.75；与 round 1/2 相同） |

### §3.1 真 core baseline 6/8 的说明（核心侧，非本版缺陷）

- 本轮另以 `--build production/2026-w50/core-nl --core-svg production/2026-w50/core-nl/svg`
  跑了真正的 core baseline：p3/p8 DIFF。差异仅一处：Q36 aftellen——已发货 core SVG
  （12-02 构建）为旧写法 "Rond 19:50 uur ___ wij samen (aftellen)." / 键 "tellen af"，
  而 core-nl/content34.py（12-05 01:52 被改）为新写法
  "Rond 19:50 uur tellen wij samen ___ (aftellen)." / 键 "af"。
  即核心侧源码已改、SVG 未重建，源码与已发货 SVG 未同步。
- 本版不受影响：本版 content34.py 仍是旧写法，与已发货 core SVG 一致，
  本版内部自洽（题干 "___ wij samen" + 键 "tellen af" + P8 "36. tellen af — aftellen"），
  freeze diff 与 p8 compare 均绿。核心 fix1 落地重建 core SVG 后，协调员须复核
  Q36 是否需同步（见 §9 观察 1）。本轮未动核心任何文件。
- 附带方法说明：round 2 与 rerender 日志中的 "freeze baseline 8/8" 实际跑的是
  **版自身** baseline（日志中 "core" 哈希即本版 SVG 哈希：p3 `4c1252a8…`、
  p8 `d016b784…`），证明的是本版可由自身源码逐字节重建——结论成立，只是口径；
  本轮已按两种口径各跑一次，版自身 8/8、真 core 6/8（上因）。

---

## §4 150 题逐题重推

- 题量完整 1–150（含合并组 25–28、141–144）；按页 10/18/18/18/18/18/12/38；级别
  **A2 48 / B1 71 / B2 31**；Q150 model essay **100 词**。与 round 2 一致。
- 全部 150 答案对照正文逐题重核，**全部正确**。算术重验：Q45 7−1=6，Q46 71−34=37，
  Q85 34+28=62，Q87 34+28+22+16=100。
- P8 键 vs `.text.md` 程序化比对：149/149 一致（Q150 为开放写作，P8 以
  "✓ Ver el texto modelo en la sección H (100 palabras)" 标注，按设计无单键）。
- P7 8 条金句逐字核对原文页，全部一致，页码标注正确（含 PSV 4–0 句，p.4；
  "Op 6 december zwaaien we Sinterklaas uit…" 出自 P7 词汇节，标注 Pagina 7 正确）。

---

## §5 日期（`date -d`，Europe/Amsterdam，全部核实）

2026-12-07 周一、12-08 周二、12-09 周三、12-11 周五、12-12 周六、12-13 周日、
12-14 周一、12-15 周二、12-06 周日、12-04 周五、12-05 周六、2026-11-12 周四、
2026-11-17 周二、2026-12-19 周六、2027-02-28 周日、1843-12-19 周二、
2026-11-30 周一、2026-11-29 周日、2026-11-26 周四、2026-11-09 周一、
2026-11-01 周日。第三主日（12-13）与圣诞假期始于 12-19 周六亦与日历一致。
与 round 2 相同。

---

## §6 事实再核实

`.text.md` 与 round 2 逐字节相同（SHA 不变），round 2 于 2026-12-05 用新鲜公开来源
所做的全部事实核实继续有效（Top 2000、Gouda、Dickens、第 14/16 轮、欧战、
Belastingplan、Robinson、年度词、F1、Thialf、圣诞市场、Sinterklaas、
A Christmas Carol，见 round 2 §6）。本轮另逐项复核核心 fix1 三项在本版的写法：

- **F1 PSV 主客场**：本版为新/正确写法——"PSV won met 4–0 van Go Ahead Eagles"
  （正文 p.4、Q57、Q138、P7 金句均一致，Q138 译文 "en casa"），无旧写法。
- **F2 Top 40 第 48 周**：本版为新/正确写法——Babydoll #1、Flower #7（+10）、
  Last Christmas 与 Mariah Carey 不在榜（正文 p.3、Q41/Q45/Q107、Q124 一致），无旧写法。
- **F3 3voor12 时态**：本版为 core 既定现在时写法——"Vrijdag 4 december is het …
  spelen live. Stemmen kan … hoor je …"（Q78 同），与 core 一致，无旧写法。

---

## §7 版式 / 目检（8 张卡片逐张看过）

`cards/*.png` 全部目检：无溢出、无重叠、无缺图、页脚完整。P3 Top-40 段 B1 句在位
（见 §2）；P4 PSV 句（"PSV won met 4–0 van Go Ahead Eagles…"）与
"UITSLAGEN: NOG ONBEKEND" 结果待定框（"nog niet bekend"，见 §8）在位；
P5 3voor12 段、P7 例句与金句、P8 全部答案均与 `.text.md` 一致。

---

## §8 `.text.md` / SVG vs PDF（程序化全扫）与占位

方法：取每页 SVG 全部 `<text>` 元素，去空白后在两份 PDF 的全文
（`pdftotext -raw`）中检索。日志 `scratch-nl-es-round3/proof-round3/svg-vs-pdf-r3*.log`。

结果：8 页共 **1976 个 text 元素，0 缺失**（print 与 web 两份 PDF 均如此）；
≥20 字符长元素子集 987 个亦 0 缺失。round 2 的 1040 计数口径略有不同，
本轮全量 1976 覆盖其全部。另：print/web 文本层逐字节一致。

占位：TO-FILL 在 `.text.md` 与 SVG 文本中为 **0 处**；content34.py:127 一处为
代码注释（`# col 3: image + TO-FILL results box`），指 P4 "UITSLAGEN: NOG ONBEKEND"
结果待定框，版面以 "nog niet bekend" 明示，属预期占位（core-nl 同行亦有）。
SVG 中 "XXX"/"TBD" 命中均为 base64 图数据子串，非文本。

---

## §9 非阻塞观察（不影响定稿判断）

1. **核心侧 Q36 待同步**（见 §3.1）：core-nl/content34.py 已改为新写法
   （"tellen wij samen ___"，键 "af"），已发货 core SVG 仍是旧写法。
   核心 fix1 落地重建 core SVG 后，协调员须复核本版 Q36 是否需同步。
   本版当前自洽且与已发货 core 一致，不阻塞本次定稿。
2. **Q106**（round 2 观察 1，未变）：题干 `(gaan)` → 答案 `zijn geweest`。
   严格 perfectum 应为 `zijn gegaan`；P7 B1 节例句本身即 "Ik ben naar Groningen gegaan"。
   `zijn geweest` 在荷兰语中是惯用说法（去了又回来了），可成立，但与本节例句不一致。
   观察项，非阻塞。
3. **P5 3voor12 现在时**（round 2 观察 2，未变）：12 月 4 日在刊期（12 月 7–13 日）
   之前，现在时描述的是已过去的事件；Q78 同病。这是 core-nl fix1 的既定写法
   （core round 5 已通过），fanout 不得偏离 core。观察项。
4. **Robinson 锚点**（round 2 观察 3，未变）："na vier afleveringen zijn er drie uit"
   字面为真，但第 5 集（11 月 29 日）已有 Denice Dest 第 4 个出局；到第 7 集
   （12 月 13 日）时数字已旧。KIT §6 称四集锚点为 core 既定写法。观察项。
5. **Round 1 遗留的 frozen core 细节**（仍在，无变化）：P2 "LICHT" 注释同义反复
   （"Luz de las velas: la luz de las velas"）；P1/P2 注释 "gratis gratis"；
   P1 "DE WEEK IN CIJFERS" 显示 "28 — e editie"（间距怪）。均为风格/排版冗余，非错误。
6. **未独立再证项**（round 2 观察 5/6，未变）：Stembus投票窗口 "Elke dag van 12:00
   tot 16:00 uur" 与 Spotify 11 月 28 日位次（Babydoll #1、Last Christmas #4、
   Mariah Carey #5）本轮未从公开档案直接再证，无反证。记为未独立再证，非阻塞。
7. **ABSTRACT.txt**：单行西班牙语，无 ASCII 双引号，内容与本期一致（Top 2000 top 10、
   市场、Gouda、Eredivisie 第 14 轮、Belastingplan、A2–B2、150 练习），SHA 与 round 2 一致，未变。

---

## §10 方法与记录

- 全量重读 `.text.md`（461 行）+ 两份 PDF 文本层 + 8 张卡片；机械门禁 7 项新跑
  （含两种口径的 freeze baseline）；事实以 round 2 的 2026-12-05 新鲜来源核实为准
  （`.text.md` 逐字节相同）+ 本轮复核核心 fix1 三项；日期 `date -d` 重核；
  SVG→PDF 元素级全扫 1976 项；P8 键 vs `.text.md` 程序化比对 150 项。
- 本轮未改任何源码、未重渲染、未 commit/push、未碰推循环与 stash，未跑
  `lint --write`。只读 + scratch 日志 + 本报告。
- Scratch：`hidden_files/w50/scratch-nl-es-round3/`（`WORK-LOG.md`；
  `proof-round3/` 下 `print.txt`、`web.txt`、`print-raw.txt`、`web-raw.txt`、
  `freeze-baseline-r3.log`、`freeze-baseline-edition-r3.log`、`freeze-diff-r3.log`、
  `p8-compare-r3.log`、`p8-fontsize-r3.log`、`p8-vs-text-r3.log`、`occlusion-r3.log`、
  `boxtitle-r3.log`、`spill-r3.log`、`svg-vs-pdf-r3.log`、`svg-vs-pdf-r3-full.log`、
  `content-audit-r3.log`、`freeze-r3/`、`freeze-r3-edition/`）。
- **下一步**：本版已定稿，可按流程入仓（insert + commit + push 由生产方执行）。
