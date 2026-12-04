# FIX2-LOG — 2026-W50 · Deutsch × Japanese (2026-w50-de-ja)

- **修复员**：de-ja fix2（subagent）；**收尾复核**：de-ja fix2 closeout（本文件 §7–§8）
- **修复对象**：proofread-round3.md R3-1（次要，布局）：P3 练习 B（WÖRTER AUS DEM TEXT）词框被分栏切断——第 1 行在第 1 栏底部，第 2 行「Lichtträgerin · Prolog」孤悬在第 2 栏顶部、压在 Q34 上方
- **修法**：B 块整体移至第 2 栏顶（round3 §2 建议；与 core 同栏、同列），使词框两行完整呈现在一栏内
- **状态（截至本文件最后更新）**：见 §0。

## §0 状态总览

- [x] 源码改动在位：`bslib4.py` 新增 `Flow.newcol()` + `content34.py:104` 调用，词框原串恰 1 处，零文字改动（§1）
- [x] `run.py` 全量重建 SVG：rc=0，零 FLOW OVERFLOW / TOO WIDE，TOTAL 150（§2）
- [x] 变化的 SVG 恰为 p3 一个（`e8280dcb…` → `299b8b1e…`），其余 7 个逐字节不变（§2）
- [x] SVG 级机械门禁全绿：freeze baseline 8/8、freeze diff rc=0、p8 extract 150/150、p8 compare CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、sweep 0 flags（§3）
- [x] `.text.md` 未变：SHA `17468b21…` 与 fix 前完全一致（§4）
- [x] **渲染已完成**：13:45:04 取锁，print 13:50:35、web 13:52:33，13:52:34 验 tag 释放锁；新 print SHA `97996a55…`、web `f211b84f…`（§5）
- [x] PDF 级门禁全绿：print/web pdftotext 字节一致（47,862 B），P8 最小字号 9.75pt；R3-1 定向复核通过（§6、§7）
- [x] 五层核查通过：源码 / SVG / print / web / `.text.md`（§8）
- [x] KIT 已更新（§5 三产物新 SHA + §6 fix2 门禁小节 + §7 fix2 条目）

**修完 ≠ 定稿**：本修复只清 R3-1；按 SOP §8.4，修复后须从头再做一轮全量校对（round4，协调员另派），零问题方可定稿。M1、M2（core 继承问题）未动，仍待核心编辑裁定。

## §1 源码改动（2 个版内本地文件；`tools/` 与 core 未动）

- `bslib4.py:106-118` 新增 `Flow.newcol()`：「移至下一栏顶（explicit keep-together break）；末栏 no-op；docstring 注明 Added for R3-1 (fix2)」。core-de 与兄弟版 de-en 的 `bslib4.py` 均无此方法——fix2 新增的版内本地方法，未进共享 `tools/`。
- `content34.py:101-105`：注释（R3-1 fix2：词框曾跨栏断裂）+ `e.newcol()`，在 `e.head("B　WÖRTER AUS DEM TEXT", 25)` 之前。B 块（标题 + bridge「枠の中の言葉で補いなさい。」+ 词框 para + Q34–38）整体自第 2 栏顶开始。
- 词框原串 `Adventskranz · Chanukkia · Schamasch · Lichtträgerin · Prolog` 在 `content34.py` 恰 1 处（para 行），无旧串/重复串残留。
- **零文字改动**：除上述两处外无源码改动（`content12/56/7/8.py`、`svglib.py`、`render.py` 等 mtime 均 ≤07:25，未动）；freeze diff CJK 2383 / Latin 195 与 fix1 轮完全一致（§3）。

## §2 SVG 重建（run.py，2026-12-02 13:47:52）

- 命令：`tools/venv/bin/python run.py`（`ja-render-fix2.log`）；rc=0；**零 FLOW OVERFLOW / TOO WIDE**；TOTAL 150（P3 exercises so far: 46）
- 变化的 SVG 恰为 1 个：p3-kultur `e8280dcb6bdacbd1…` → `299b8b1e9ffd2bd4…`；其余 7 个与 `sha-before-fix2.txt` 逐字节一致
- P3 练习区新布局：A 块整栏在第 1 栏，B 块自第 2 栏顶起（栏头 y=1839.245），C 块自第 3 栏顶起（同 y）；D 块标题 + 说明在第 3 栏底（y=2436.67 / 2483.17）、Q43–46 在第 4 栏顶——与 core-de 同形（core D 标题第 3 栏 y=2385.9、Q43 第 4 栏顶 y=1896.7），属继承版式，非 fix2 新状；D 标题相对 core 下移 50.8px 系 B 块改自栏顶起算的连带位移

## §3 SVG 级门禁（fix2 重跑，日志 `gates-ja-fix2.json` / `gates-ja-fix2.stdout.log`）

| 门禁 | 结果 |
|---|---|
| freeze baseline（本版重跑） | **8/8 SVG 逐字节一致**，rc=0 |
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增 CJK **2383**、新增拉丁串 **195**——与 fix1 轮完全一致（纯版式修复，无文字增删） |
| p8 extract | **150/150**（1–150 全在），rc=0 |
| p8 compare | **CLEAN**，missing=[] extra=[] keydiff=[]，rc=0 |
| occlusion_audit | 自检 OK；**0 flags**，rc=0 |
| boxtitle_check | 31 titles，322 body lines，**0 DEFECT，0 OBSERVE，0 marginal**，rc=0 |
| spill_sweep | 32 boxes，82 candidates，**0 SPILL，82 OBSERVE**，rc=0 |
| sweep_text_overflow_de | **0 flags**，rc=0 |

## §4 .text.md 未变

- 46,604 字节，SHA-256 `17468b21e284bb851050b3f33f54c7ba0bd096aa365c98fca9312aa940f5d3bb`，与 fix 前（`sha-before-fix2.txt`）完全一致——fix2 无文字改动，`.text.md` 无需重导出；词框行、bridge、B 标题均在文件内。

## §5 渲染经过（锁队列）

- 渲染脚本：`render_fix2.sh`（noclobber 原子取锁 + 读回验证；5 秒轮询；45 分钟 cap；无 stale 删除；TMPDIR 在 fix2 scratch 下，绝不用 /tmp；每步前测内存 ≥500MB；串行 render_serial.py 一页一进程 + pdf 合并 + webpdf.py）
- attempt1 10:25:42 启动，等 `en-zh-cn-fix1` 的锁；10:56:45 日志中断（运行环境重启），未取锁、未渲染、未动文件。
- attempt2 13:26:11 启动，等 `fr-zh-tw-sync-q117-r2` 的锁；13:29:24 日志中断（运行环境重启），同上。
- 成功轮 13:30:16 启动，等同一持有者；**13:45:04 取锁成功**（等待 14 分 48 秒；持有者 `fr-zh-tw-sync-q117-r2 2026-12-02T13:17:49Z pid-22049`）；内存门取锁时 1143MB、各页 1228–1391MB，均 ≥500MB。
- `run.py` 13:47:52 exit=0；`render_serial.py` p1–p8 逐页 exit=0；pdf 合并 13:50:35 exit=0；`webpdf.py` 13:52:33 exit=0。
- **13:52:34 验 owner.txt 仍是本 tag 后释放锁**；未删他人锁、未动共享锁目录。
- 三产物新 SHA（全文）：
  - print `Die-Lucerna-VOL7-de-ja.pdf`：16,933,733 字节，SHA-256 `97996a5558140a82903b984019449d78441329db5f5ad02ee58ba02d13aeb407`
  - web `Die-Lucerna-VOL7-de-ja-web.pdf`：2,007,540 字节，SHA-256 `f211b84f347831dff2966daeaccf95f0215540199ffd8e1bd680b758cb193e04`
  - `.text.md`：46,604 字节，SHA-256 `17468b21e284bb851050b3f33f54c7ba0bd096aa365c98fca9312aa940f5d3bb`（未变）
- cards p1–p8 亦随渲染更新（13:48–13:49，共 8,910,229 字节；fix1 时 8,916,985 字节）。

## §6 PDF 级门禁（渲染后重跑，`run_gates_fix2.py`）

| 门禁 | 结果 |
|---|---|
| print/web 文字层 | pdftotext **字节一致**（47,862 B 各，equal=True）；P1–P7 PyMuPDF 位置排序文本逐页一致；P8 仅差 5 个空格（web 19,765 vs print 19,760 字符；closeout 独立复核：去空白后完全一致、非空白字符多重集相等——webpdf.py 重发文本时的 span 边界空白伪影，与 fix1 轮同一现象；SOP 附则四以 pdftotext 为准，通过） |
| P8 最小字号 | keys-zone min **9.75pt**，page min 9.75pt——恰在 §1.1 下限（≥9.75pt） |
| R3-1 定向复核 | 见 §7 |

## §7 R3-1 定向复核：词框完整在同一栏（门禁 §13 + closeout 独立重验）

**SVG `p3-kultur.svg`**（B 块四要素全部在第 2 栏，栏左缘 x=538.5，自上而下）：

| 要素 | x | y |
|---|---|---|
| B 标题「B」字母 | 538.5 | 1839.245 |
| B 标题「WÖRTER AUS DEM TEXT」片段 | 584.5 | 1839.245 |
| bridge「枠の中の言葉で補いなさい。」 | 538.5 | 1885.745 |
| 词框第 1 行「Adventskranz · Chanukkia · Schamasch ·」 | 538.5 | 1944.47 |
| 词框第 2 行「Lichtträgerin · Prolog」 | 538.5 | 1971.47 |

- 词框两行同栏、连续（27px 行距）、紧贴 bridge 下方，Q34 紧随其后（同栏）；round3 的缺陷形态（第 1 行在第 1 栏底、第 2 行孤悬第 2 栏顶压 Q34）已消除。
- 门禁 `r3-1` 项 `same_column=False` 的说明：门禁脚本以「WÖRTER AUS DEM TEXT」片段的 x（584.5）与另三项的 x（538.5）直接比较，四值不全等即判 False；但该片段只是「B　WÖRTER AUS DEM TEXT」标题行的后半段——「B」字母本身在 x=538.5（栏左缘），标题片段因「B　」前缀右移 46px。按栏归属（x 落在第 2 栏 538.5–~940 内）判定，四要素同栏为真；`top_to_bottom=True`。门禁其余 12 项无此歧义。
- **print 与 web PDF 第 3 页**（PyMuPDF 逐 span，两份坐标逐项一致）：标题 x=438.4 y=1365.7（= SVG 584.5×0.75）、bridge x=403.9 y=1396.5、词框 1 行 x=403.9 y=1447.3、2 行 x=403.9 y=1467.6、Q34「34.」y=1507.4、Q34 题干 y=1528.7。词框两行同栏连续、位于 bridge 与 Q34 之间。
- **core 对照**：core-de 同词框两行亦在第 2 栏 x=538.5（y=1893.7 / 1920.7），连续未断裂；本版修后同栏同列（y=1944.5 / 1971.5，差值为 B 块自栏顶起算）。附注：core 自身的 B 标题在第 1 栏底（x=131.3, y=2490.32），本版 B 块整体在第 2 栏，比 core 更严格——符合 round3「B 块整体移至第 2 栏顶」的建议。

## §8 五层核查（closeout 独立重验，脚本 `verify_fix2_closeout.py` 在收尾 scratch）

| 层 | 核查 | 结果 |
|---|---|---|
| 源码 | `content34.py:101-105` 注释 + `e.newcol()`；`bslib4.py:106-118` `Flow.newcol()`；词框原串恰 1 处；零文字改动 | ✓ 在位 |
| SVG | p3 `299b8b1e…`（唯一变化）；其余 7 个与 fix 前逐字节一致；B 块四要素同在第 2 栏、自上而下 | ✓ 在位 |
| print PDF | P3 四要素坐标与 SVG 一致（×0.75）；Q34 紧随词框后同栏；pdftotext 47,862 B | ✓ 在位 |
| web PDF | P3 坐标与 print 逐项一致；pdftotext 与 print 字节一致 | ✓ 在位 |
| `.text.md` | SHA `17468b21…` 与 fix 前一致；词框行、bridge、B 标题均在内 | ✓ 在位 |
| SHA 与 KIT | 盘上重算的 8 个 SVG + 两 PDF + `.text.md` SHA 与 `gates-ja-fix2.json` 逐个一致；KIT §5 已刷新为 fix2 值 | ✓ 一致 |

- 门禁：12 项 rc=0 全绿；两项记录值已在 §6（P8 5 空格）与 §7（`r3-1 same_column=False` 为脚本比对口径所致，实质同栏）说明——均不触发重渲染（brief：任一门禁红或五层脱节才重渲染；此处无红、无脱节，故未重渲染）。
- M1（P4 赛程表漏瑞典场）、M2（Q99 Mindestmaß 正文未引入）未动：fix2 源码改动仅 §1 两处，仍待核心编辑裁定。

## §9 KIT 刷新

- Status 行 + fix2；§5 三产物新 SHA/字节数 + p3 SVG SHA + cards 总字节；§6 fix2 门禁小节；§7 fix2 条目 + 渲染锁记录。

## 附：文件位置

- 工作目录（fix2）：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ja-fix2/`（`render_fix2.sh`、`run_gates_fix2.py`、`gates-ja-fix2.json`、`gates-ja-fix2.stdout.log`、`occlusion-ja-fix2.json`、`p8-compare-ja-fix2.json`、`p8-extract-ja-fix2.json`、`ja-render-fix2.log`（成功轮）、`ja-render-fix2-attempt1.log`、`ja-render-fix2-attempt2-partial.log`、`sha-before-fix2.txt`、`freeze-diff-ja-fix2.json`）
- 收尾工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ja-fix2-closeout/`（`verify_fix2_closeout.py`、`verify_fix2_closeout.log`）
- 本日志：版目录 `FIX2-LOG.md`；版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-de-ja/`
- 未 commit、未 push、未跑 `node lint.mjs --write`、未手改 index.json、未 `git add`。
