# Independent proofread, round 2 — 2026-w51-ru-fr (2026-12-08)

独立校对（第 2 轮），从头 fresh 检查，不采信 builder 自校结论。所有渲染/门检查均用
`tools/venv/bin/python`；`run.py` 只在 scratch 拷贝里跑，未动 edition 目录；render
只在 scratch 里跑（锁已按规矩认领/释放，见下）。Scratch：
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof2-ru-fr-dec08/`
（`build/`、`run.log`、`gates.log`、`boxtitle.log`、`boxtitle-core.log`、`spill.log`、
`occlusion.log`、`p8-compare.log`、`p8-extract*.json`、`freeze-baseline.log`、
`freeze-diff.json`、`freeze-diff.log`、`adjudicate.log`、`junction.log`、
`textmd.log`、`render.log`、`pdf-print.txt`、`pdf-web.txt`、`pdf-print-layout.txt`、
`pdf-web-layout.txt`、`p6-palladium2.png`、`p7-katok2.png`、`p8-bottom.png`、
`p5-title.png`、`core-p5-title.png`）。

Round-1 independent 的唯一 issue（P7 gloss 孤字 "?"）与已知级联项（P6 钯日期）是本轮
的核查重点；其余内容自 round-1 起只改了这两行（见 §1 的 diff 证据），其余全量结论
由 round-1 的 878 行通读 + 本轮重跑的全部机械门共同承保。

## 1. 两处修复：逐字核实（源码 + SVG + 卡片 + .text.md + 两版 PDF）

### Fix A — P6 钯日期（`content56.py:130`）

- 源码：新句 «О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.» 与 core-ru `content56.py:130` 逐字节相同
  （`cmp`  verified IDENTICAL）。旧句 «Работа вышла 2 декабря…» 在源码中 0 次。
- 渲染：P6 SVG runs `сообщили` y=723.06、`Nature` y=759.54、`сентября` y=796.02；
  P6 卡片 crop（`p6-palladium2.png`，2× 放大目视）：三行干净呈现，无溢出、无重叠。
- PDF 文字层（plain + layout 两版）：新句碎片 «О работе сообщили» 1×、
  «сообщили 2 декабря» 1×、「Communications 11 сентября.」整行 present（layout
  lines 524–527，跨行断句故整句 grep 须用碎片）；旧句在 print/web 两版文字层中
  均为 0 次。
- `.text.md:469`：新句完整在列；旧句 0 次。

### Fix B — P7 gloss 孤字（`content7.py:70`，round-1 Issue 1）

- 源码：新 gloss ««На каток» — où aller ? «На катке» — où être ?» 与 W50 ru-fr
  `content7.py:70` 逐字节相同（`cmp` verified IDENTICAL）。旧 gloss 0 次。
- 渲染：P7 SVG y=600.52 行尾 «» — où»，y=627.04 元素为 `être ?`（两个 token，
  不再是 round-1 的 lone-«?» 元素）；P7 卡片 crop（`p7-katok2.png`，2× 放大目视）：
  第 1 行以 «— où» 结尾，第 2 行 «être ?»，孤字已消除。
- PDF 文字层：plain lines 1952–1953 同样断为 «— où» / «être ?»；layout lines
  613–614 同样；旧 gloss «На катке» — où ?» 在 print/web 两版中均为 0 次；
  layout 全文无任何仅含 «?» 的行。
- `.text.md:599`：新 gloss 在列；旧 gloss 0 次。

## 2. 文件 SHA（实测，与 KIT 一致）

| File | Bytes | SHA-256 (实测) |
|---|---|---|
| `Lucerna-VOL8-ru-fr.pdf` (print, slimmed) | 682,326 | `3a7783dd3adf788a04c5488182f5a64d1261ec0afde51861d5fc3ec921e57456` |
| `Lucerna-VOL8-ru-fr-web.pdf` (web) | 2,789,235 | `930cf45329b5bf9dafd40c8677668f62ccdd024caeaa910d29156d52156c8208` |
| `2026-w51-ru-fr.text.md` | 65,305 | `9992df6b1295c858933598b29833e22c2a7849d15ef8b2b7ec47c60b93a0e5d1` |
| `ABSTRACT.txt` | 442 | `56c503ad994f856317c1e9d1f43d3f8cbcd0c25ad29d1c490ddce612a12dc8a2` |

- print vs web：`pdftotext` plain 与 layout 均 byte-identical；各 8 页
  （1462.5 × 2025 pt）；TO-FILL 在 print 文字层 ×10，`.text.md` 中 ×10。
- `.text.md` 新导出复核：scratch 重导出（287 blocks，65,261 B）与 shipped 文件
  的 diff 仅为 `### ЗА И ПРОТИВ · POUR ET CONTRE` + 空行两行（lines 489–490）——
  已知 `ru_textmd.py` 24 pt `###` floor artifact（P6 标题 FIX3 后为 22 pt，标题在
  页上、导出时掉线）。Shipped 文件是准确的，header 应保留。两处修复行在新导出
  中亦一致，无其他差异。
- ABSTRACT.txt：法语、单行、无 ASCII 双引号、练习框架（«textes en russe avec
  explications en français… 150 exercices pour les francophones qui apprennent
  le russe»），含 VOL.8、A2–B2、150 exercices。未改动。

## 3. 机械门（本轮独立重跑，全部绿）

| Gate | Result |
|---|---|
| `run.py`（scratch 拷贝） | TOTAL 150（A2 41 / B1 84 / B2 25；按页 10/18/18/18/18/18/12/38），0 warnings / 0 FLOW OVERFLOW / 0 HEAD TOO WIDE；重建的 8 个 SVG 与 edition 的 `svg/` 逐字节相同 |
| `gates.py`（edition-local） | **17/17 PASS**（TO-FILL == 10；P7 quotes 8/8；P8/Morozko 等；FAILURES: none） |
| `freeze.py baseline`（core 从当前源码重跑） | **8/8 byte-identical**，core integrity intact（shipped core SVG 跑前跑后 hash 不变） |
| `freeze.py diff` + adjudication（本轮重跑 `adjudicate_w51.py`） | added CJK 51（全为 U+3000）；added Latin 381（全为法语解释层）；**bad_removed=0**；bad_added=10、a4_only=4——逐项裁定见 §4 |
| `p8.py extract` | core 150/150，edition 150/150 |
| `p8.py compare --total 150` | **CLEAN**（missing=[] keydiff=[]） |
| `occlusion_audit.py` | **0 flags**（selftest OK，六类阳性对照全触发） |
| `boxtitle_check.py` | 2 DEFECT：P1 [BODY] `2026 ` +16.7 px、P5 [TITLE] `КТО` +40.3 px——**另在 core-ru 上单独重跑：同样的 2 DEFECT、同样的数值**；P5 标题 crop 与 core 的同位置 crop 逐字节相同（SHA 一致）。两项均为核心继承，observe-do-not-fix，见 §5 |
| `spill_sweep.py` | **0 SPILL**（35 boxes，200 candidates） |
| `junction_check.py`（D2） | 同 round-1 的 4 个 <4 px 读数（`XVIII века` −0.40、`XXVI зимний` 0.00、`IX–XIII веков` 3.00、`GTA VI и` 3.80），全为 frozen core 俄语正文；P6 接点随钯句重排 y=403.9 → y=440.4，读数仍为 3.00 px。P3/P6/P7 卡片目视均为清晰正常词间空格 |
| P8 last baseline（真量度） | **y=2547.28**（ex. 120 «120. B — 10 janvier»），SVG `<text y>` 最大非页脚基线与 print PDF span origin（1910.46 pt ÷ 0.75）双重核实一致；guide 2560，**余量 12.7 px**。P8 min font 9.75 pt，全页 min font 9.75 pt；PDF edge scan：0 span 触页边 |
| Render 复核（scratch，锁 + 内存合规） | 锁认领时无 holder（`tools/render.lock.d` 不存在），available 779 MB ≥ 500 MB；`render.py` rc=0 后释放锁；scratch 新渲的 8 张卡片与 edition `cards/*.png` **SHA-256 逐张相同**；scratch fat PDF（19,709,122 B，与 builder 声称的 fat 尺寸一致）提取文本与 edition slim PDF 文本 byte-identical——slim 未损文字层 |

## 4. Freeze-diff 裁定（逐项独立核实，不采信 builder 说法）

`bad_removed=0`：无俄语正文被删。P6 的钯漂移已消除（P6 section 无 flags；
removed 的西里尔长词全为俄语解释层；added Cyrillic 在 P6/P7 为 0）。

`bad_added=10`：

- `('7', 'être ?', 1)`——**修复本身**。即 Fix B 的新 gloss 第二行，逐字出自
  `content7.py:70`（与 W50 同行 byte-identical）；adjudicator 的 map 仍带旧
  gloss，故无法匹配。预期项，非缺陷。
- 9 项 P8 Morozko 图注碎片（`Морозко`、`Билибина`、`Билибин`、`Ивана`、
  `Иллюстрация`、`иллюстрация`、`Зимняя`、`сказка`、`декабрю`）——**全部逐字出自
  `content8.py:136–137` 的图注**，该代码在 core 与 edition 中完全相同（条件绘图）：
  edition keys end y=2203.08，有空位故绘出（morozko ends 2544.68）；core keys
  end y=2346.41，无空位故跳过（core KIT 明记，core P8 SVG 中 `Билибин` 0 次、
  `<image>` 0 个；edition P8 SVG 中 `<image>` 1 个、图注在列）。与 W50 ru-fr
  同情况。非缺陷。

`a4_only=4`（`(Wikimedia Commons)`、`Иван`、`достояние`、`общественное`）——
同一 Morozko 图注的重排碎片（core SVG 元素中的子串），同上裁定，非缺陷。

Adjudicator 脚本本身报 `ADJUDICATION: FAIL`（因 bad_added > 0 的机械规则），
但上述 14 项经逐项源码核对后全部有合法来源；机械 FAIL ≠ 产品缺陷。

## 5. Boxtitle 两项（独立核实继承性）

- P5 [TITLE] `КТО` +40.3 px：24 pt 标题（`content56.py:51`）与 core 元素逐项相同；
  edition 与 core 的 P5 标题 crop **逐字节相同**；`boxtitle_check.py` 在 core-ru
  上单独跑出同样的 +40.3 px。Observe-do-not-fix（coordinator 2026-12-07 ruling），正确。
- P1 [BODY] `2026 ` +16.7 px：core 上单独跑出同样的 +16.7 px；P1 卡片目视
  «По российским СМИ, ноябрь — декабрь 2026 г.» 贴盒边、与 core 同形。继承，不动。

## 6. 卡片目检（8 张全看 + 4 张 2× crop）

- **P1**：干净。Masthead badge（`TEXTES EN RUSSE　EXPLICATIONS EN FRANÇAIS —
  L'ÉDITION POUR LES LECTEURS FRANCOPHONES`）可见；红场雪景图 + 出处；页脚 +
  `Page 1 sur 8`；无水印、无溢出。
- **P2**：干净。溜冰场红馆图与图注相符；习题 11–28 齐全；无溢出。
- **P3**：干净。`XVIII века` / `XXVI зимний` 接点目视为空格正常；习题 29–46 齐全。
- **P4**：干净。Kornev 三金（21,31 / 44,66 / 49,96）与正文一致；表格 TO-FILL
  齐全；习题 47–64 齐全。
- **P5**：干净（除 §5 的继承标题外）。习题 65–82 齐全；ex. 71 键 `трилогия`（答案区核对）。
- **P6**：干净。钯新句三行完整、无溢出（2× crop 已验）；日历条 14 пн…20 вс
  正确；图表 34/27/21/18% 与正文一致；`ЗА И ПРОТИВ　POUR ET CONTRE` 盒 fits；
  习题 83–100 齐全。
- **P7**：干净。Gloss 修复 2× crop 已验（«être ?» 两 token，孤字消除）；普希金
  肖像 band crop 与 core 同形（继承，round-1 已记）；8 条金句带页码；读者园地
  法语 disclosure 正确；下期预告 VOL.9；习题 101–112 齐全。
- **P8**：干净。Test 113–150 齐全；答案 150/150（`p8.py compare` CLEAN +
  底部 crop 目视：末键 «120. B — 10 janvier» 在上，Morozko 图 + 完整图注在下，
  均在页脚线之上）；范文 86 词在列；页脚 + `Page 8 sur 8`。
- 全版单 token 行扫描（P6/P7 SVG 按基线分组）：仅检出 A2/B1/B2 级别徽章元素
  （设计如此），无新的断行孤字。`.text.md` 习题编号 1–150 连续无缺重；
  英文词扫描 0 命中；内部标签（W51/2026-w51/cover/SOP/proofread/TODO）0 命中；
  lone-«?» 行 0 条。

## 7. 读者面核查

- 8 页；习题 150 道；pairing badge 在 P1 masthead 可见；页脚 + `Page N sur 8`
  8/8 齐全；P1 标题（«17 ДЕКАБРЯ — ДЕНЬ БОЛЬШОГО КИНО И БАЛЕТА!»）不含 masthead 名；
  讲解层为法语（round-1 全文通读 + 本轮 freeze-diff：新增拉丁串全为法语层）；
  内部标签/周次码/语言代码无一出现在读者面。

## Observations（非阻塞，不计入 verdict）

- P7 普希金肖像 band crop——与 core 同形，继承自核心，不动。
- P5 标题 +40.3 px 与 P1 正文 +16.7 px——均为核心继承（§5 已用 core 实测 +
  crop 逐字节核对），observe-do-not-fix，不动。
- P8 的 `15)` / `18)` / `21)` 独立成段——与 core P8 同位置同形，继承版式，不动。

## Issues found

None.

**Verdict: FINAL — 0 issues.**
