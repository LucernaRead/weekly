# FIX3-LOG — 2026-W50 · Deutsch × 简体中文 (2026-w50-de-zh-cn)

- **修复对象**：proofread-round4 唯一问题（2026-12-05 01:28 UTC）：P2 `译注｜` 注释框内德语词 `kündigen` 被无连字符断行拆成 `kü / ndigen`。
- **修复员**：de-zh-cn fix3（首任：源码修补 + SVG 重建，2026-12-05 01:39–01:55 UTC，等渲染锁未果中断；本任接续：A/B 核验、重建、渲染、门禁、目检、日志/KIT）。
- **状态（截至本文件最后更新）**：见 §0。

## §0 状态总览

- [x] 源码改动在位：`svglib.py:365–366,395–396` 词完整性修复的拉丁定义扩到带重音拉丁字母（§1）
- [x] A/B  blast-radius 核验：旧逻辑 vs 新逻辑重跑，仅 P2 一处不同，其余 7 页逐字节相同（§2）
- [x] `run.py` 全量重建 SVG：rc=0，TOTAL 150，零 FLOW OVERFLOW / TOO WIDE（§3）
- [x] 渲染已完成：取锁 04:37:10，print 04:38:39、web 04:39:20、`.text.md` 04:39:24，全部一次成功，04:39:24 验 tag 释放锁（§4）
- [x] `.text.md` 重导出：SHA 与 fix2 相同（内容串未动，见 §5）
- [x] 机械门禁全绿：freeze 8/8、occlusion 0、p8 150/150 EXTRA_ONLY（extra=[150]，与 round4/fix2 核验一致）、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐页逐字节相同（各 103,245 B）、P8 最小字号 9.75pt、`.text.md` 附录 distinct 150（§6）
- [x] 五层核查通过：源码 / SVG / print / web / `.text.md`（§7）
- [x] 8 卡目检通过：P1–P8 无溢出、无重叠；P2 修复处放大核验（§8）
- [x] KIT 已更新（§5 三产物新 SHA + §6 fix3 门禁小节）

**修完 ≠ 定稿**：本修复只清 round4 唯一问题；按 SOP §8.4，修复后须从头再做一轮全量校对（round5，协调员另派），零问题方可定稿。

## §1 源码改动（`svglib.py:365–366,395–396`，仅此一处；内容文字零改动）

- 根因：`wrap()` 的词完整性修复（W46 DE fix）只认 ASCII `[A-Za-z]` 为拉丁字母，`kündigen` 被看成 `ndigen`（`ü` 不在拉丁集里），kinsoku 单字 shedding 拆开的 `kü / ndigen` 未被识别为词中断行、未被接回。
- 修法（治本，round4 建议 (b)）：拉丁定义扩到带重音拉丁字母，`×`（U+00D7）与 `÷`（U+00F7）排除在外：
  - `svglib.py:365`：`_LATIN = "A-Za-zÀ-ÖØ-öø-ÿĀ-ſ"`
  - `svglib.py:366–369`：`_is_latin()` 同范围判定
  - `svglib.py:395–396`：`_frag_m` / `_head_m` 正则改用 `_LATIN`
- 未动：`content12.py`（gloss 原文 `content12.py:174` 一字未改）、`content34/56/7/8.py`、`bslib4.py`、core-de（与 `core-de/svglib.py` 的 diff 仅此 3 处）。
- 注：上一任 fix3 首任已做此改动（2026-12-05 01:39）；本任接续时先读盘上状态确认改动在位，未重复改。

## §2 A/B blast-radius 核验（本任，`scratch-de-zh-cn-fix3/`）

- 方法：`core-de/svglib.py` 经 diff 核实与本版改前 `svglib.py` 仅差 §1 的 3 处；暂存旧逻辑重跑 `run.py`（`run-old.log`，rc=0），8 SVG 存 `svg-old/`；与修复后 SVG（`svg-fixed/`）逐页 cmp。
- 结果：**仅 p2-leben.svg 不同，其余 7 页逐字节相同**。P2 差异恰为 5 个文本 run（行数 6 行不变、框高不变、其余 run 逐字相同）：
  - 旧 L1 行末 `· kü`（x=842.1，y=1325.46）→ 新 `·`
  - 旧 L2 行首 `ndigen`（x=556.5，y=1355.185）→ 新 `kündigen`；后随 `：结束合同` 由 x=621.8 移至 x=645.8
- 结论：修复只动 P2 注释框换行，无其他页面、无其他行的任何副作用。

## §3 SVG 重建（run.py，本任 04:2x UTC）

- 命令：`tools/venv/bin/python run.py`（日志 `scratch-de-zh-cn-fix3/run-fixed.log`）；rc=0；**零 FLOW OVERFLOW / TOO WIDE**；TOTAL 150。
- 8 个 SVG 与首任修复后产物逐字节相同（与 `svg-fixed/` cmp 全过）；P2 无 `· kü` 碎片、无独立 `ndigen` 元素。

## §4 渲染经过（锁队列，`render_fix3b.sh`，日志 `render2.log`）

- 渲染脚本：`scratch-de-zh-cn-fix3/render_fix3b.sh`（新写；上一任 `render_fix3.sh` 误指 goals 侧 `hidden_files/w50/render.lock.d`，已废弃不用——本任只用 `tools/render.lock.d`）。
- 锁：`tools/render.lock.d`，noclobber `owner.txt` + 读回验 token，5 秒紧轮询，20 分钟 cap；取锁前 `free -m` available 804MB（≥500MB）；未删他人锁。
- 等待：04:23:02 启动 → de-ko-fix3b（04:14 持有）→ it-en-fix1b → it-sync-B-nl 轮转；**04:37:10 取锁成功**（等待约 14 分钟，未超 cap）。
- `render_serial.py` p1–p8 逐页 exit=0（04:37:17–04:38:19，全部一次成功）；pdf 合并 **04:38:39** exit=0；`webpdf.py` **04:39:20** 一次成功（2,002,611 B，零 EDQUOT）；`.text.md` 重导出 **04:39:24**（150 题，登记表页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与 KIT 一致）。
- **04:39:24 验 owner.txt 仍是本 tag 后释放锁**；未动共享锁目录。
- 三产物新 SHA（全文，见 §5）。

## §5 三产物（重渲染后，2026-12-05 04:38–04:39 UTC）

- print `Die-Lucerna-VOL7-de-zh-cn.pdf`：15,658,941 B，SHA-256 `998866036ccea99cd765e8c32aa39dbbb98cc8771876aa2b2e4eaa1ade511d59`
- web `Die-Lucerna-VOL7-de-zh-cn-web.pdf`：2,002,611 B，SHA-256 `04ab91da9382afb67e00a9aa0c7fe21e00ea9fd58a67102fe7b58c258a2ff7ba`
- `.text.md` `2026-w50-de-zh-cn.text.md`：46,087 B，SHA-256 `c26b9697013d1bdfd86bdaeda40d6ef6f039915e73cdf25cd67e424b71e7ea17`（**与 fix2 相同**：内容串未动，换行只存在于 SVG 渲染层，导出文本不变）
- Cards：`cards/` P1–P8 PNG 1950×2700，共 8,964,340 B（fix2 重渲染）。
- 旧值（fix2，round4 核对）：print 15,658,945 B `715ab5d0…`；web 2,002,602 B `e9ff3203…`；`.text.md` 同上。

## §6 机械门禁（`gates_fix3.py`，日志 `scratch-de-zh-cn-fix3/gates/`，`gates.json`）

| 门禁 | 结果 |
|---|---|
| freeze baseline（本版重跑） | **8/8 SVG 逐字节一致**，rc=0 |
| freeze baseline（core-de 重跑） | **8/8 SVG 逐字节一致**，rc=0 |
| freeze diff（core-de SVG vs 本版 SVG） | rc=0（信息性；新增 Latin 串 230，含 `kündigen` 整词——较 round4 的 231 少 1，差值恰为修掉的 `· kü`/`ndigen` 碎片对；短纯拉丁新增串仅 `der/Advent/das/senkt/sinken/sinkt` 6 个整词，无碎片；CJK 新增按宽口径 2204 字，计数口径与 round4 略异，见注） |
| p8 extract | **150/150 keys**，noted 150，rc=0 |
| p8 compare | **EXTRA_ONLY**，missing=[]，extra=[150]，keydiff=[]，rc=0（与 round4、fix2 核验同一结果：第 150 题开放作文印刷注为本版多印，工具裁定可接受） |
| occlusion_audit | 自检 PASS；**0 flags**，rc=0 |
| boxtitle_check | 35 titles，302 body lines，**0 DEFECT，0 OBSERVE，0 marginal**，rc=0 |
| spill_sweep | 32 boxes，85 candidates，**0 SPILL，85 OBSERVE**，rc=0 |
| print/web 文字层 | pdftotext `-layout` 各 **103,245 B**，**逐页逐字节相同**（p1–p8 cmp 全过；round4/fix2 为 103,243 B，+2 B 为换行处空白重排，多重集字符差 0） |
| P8 最小字号（PyMuPDF） | print **9.75pt**、web **9.75pt**，全版最小亦 9.75pt，各 8 页 |
| `.text.md` 附录 distinct | **150**（1–150 齐全，无缺号；答案附录区正则提取） |

注：freeze diff 的 CJK 新增数本任按宽口径（含 CJK 标点/全角）计为 2204，round4 计 2174——口径不同所致，非内容变化（P2 改动不含任何 CJK 字；Latin 串 231→230 的差值与碎片修复精确对应）。

## §7 五层核查（kündigen 修复处逐层实测）

| 层 | 证据 |
|---|---|
| ① 源码 | `svglib.py:365–366,395–396` 拉丁定义在位（§1）；`content12.py:174` gloss 原文未动 |
| ② SVG | `svg/p2-leben.svg`：L1 `译注｜das Abo：按月订的月票 ·`（y=1325.46），L2 `kündigen：结束合同 ·`（y=1355.185，整词行首）；框 rect y=1286.96 h=234.85（底 1521.81），末行基线 y=1474.08，框底留白充足；无 `· kü`、无独立 `ndigen` 元素 |
| ③ print PDF | `pdftotext -layout -f 2` 第 49 行 `kündigen：结束合同 ·`；全页无 `· kü`、无 ` ndigen`、无行首 `ndigen` |
| ④ web PDF | 同 print，逐页逐字节相同（§6） |
| ⑤ `.text.md` | 第 197 行 gloss 整串在位（含 `kündigen：结束合同`）；SHA 与 fix2 相同 |

## §8 8 卡目检（`cards/*.png`，04:37–04:38 渲染）

- P1：干净，无溢出/重叠；头版、图说、BLITZQUIZ Q7–10 在位。
- **P2：修复处确认——注释框第 1 行 `译注｜das Abo：按月订的月票 ·`、第 2 行 `kündigen：结束合同 ·`，整词完整，框内 6 行齐全、框底留白正常，无溢出、无重叠（放大裁图 `scratch-de-zh-cn-fix3/p2-gloss-crop.png`）；Donnerstag ×3、UND SIE 翻译、练习 11–28 在位。**
- P3：干净；烛台图与图说在位；练习 29–46 在位。
- P4：干净；赛程表 11 行与正文一致；头球图与图说在位；练习 47–64 在位。
- P5：干净；周计划 Mo–So 七项全对；`der Pfeil — der Wurfpfeil` 在位；降临节日历图在位；练习 65–82 在位。
- P6：干净；数字框、票价柱状图（49/58/63/66,80）正确；Q91 选项 A 在位；练习 83–100 在位。
- P7：干净；金句 8 条、纠错诊所 4 组、读者来信披露句（中文）、阅览室图均在位；`die Kerze = 蜡烛` 在位；练习 101–112 在位。
- P8：密集但完整；练习 113–150、MUSTER 范文（100 词）、答案区 1–150 均在页内，无溢出；1905 年足球图在位；最小字号 9.75pt。

## §9 未改事项（留给协调员 / 重校轮）

1. 本修复只动 P2 注释框换行（§2 A/B 已证）；其余内容、核心、答案、事实一字未动。
2. 上一任 fix3 中间件处置：`render_fix3.sh`（误指 goals 侧锁目录）已废弃，本任新写 `render_fix3b.sh`；`gates_fix3.py`、`p2-leben-fixed.svg`、`run.log` 续用（前者本任实跑全绿，后两者与本任重建逐字节一致）；`render.log`（首任等锁记录）留存备查。
3. **修完 ≠ 定稿**：round5 由协调员另派（SOP §8.4），一整轮全量校对零问题方可定稿。
4. 本轮未跑 insert.py，未 commit，未 push，未跑 lint --write，未发 Discord。
