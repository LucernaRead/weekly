# FIX1-LOG — 2026-W50 · Deutsch × 简体中文 (2026-w50-de-zh-cn)

- **派单**：协调员 2026-12-05 run-log 12:47 UTC 补派 de-zh-cn fix1：修 proofread-round4 唯一问题（P2 `译注｜` 注释框 `kündigen` 无连字符断行 `kü / ndigen`），优先方案 (a)（缩短该行中文使 `kündigen：` 整词落到第 2 行行首），不改共享 wrap/kinsoku 逻辑。
- **到场核实结论（本任，2026-12-05 11:48 UTC）**：该缺陷**已不存在**——fix3（2026-12-05 04:43 UTC，详见 FIX3-LOG.md）已用方案 (b)（`svglib.py` 拉丁定义扩到带重音字母）修好同一问题并重渲染，门禁全绿、KIT 已更新。本任**未执行方案 (a)**：`content12.py:174` 原文一字未动、未重渲染、未取渲染锁、未改任何产物。理由：五层证据（源码/SVG/print/web/卡面）均已证实 `kündigen` 为整词；再缩短中文属于无必要的正文改动，只会给已验证的产物制造新的重渲染与重校成本。本日志记录核实过程与结论，而非一次修复。
- **状态**：round4 唯一问题已修净（由 fix3 修净，本任独立复核确认）；修完 ≠ 定稿：按 SOP §8.4，仍须 round5 一整轮全量校对零问题方可定稿（协调员另派）。

## §0 派单时状态核实（先核实再动手）

- `svglib.py:365–366,395–396` 已含 fix3 的 (b) 修复（`_LATIN = "A-Za-zÀ-ÖØ-öø-ÿĀ-ſ"`）。
- `content12.py:174` gloss 原文与 round4 报告一致，一字未改：
  `f.gloss("das Abo：按月订的月票 · kündigen：结束合同 · zustimmen：对某事说同意 · die Suchanfrage：向搜索引擎提出的问题 · der Preisindex：显示物价如何上涨的数字。")`
- 三产物 SHA 与 FIX3-LOG §5 逐字节一致（核实前未动任何文件）：
  - print `Die-Lucerna-VOL7-de-zh-cn.pdf`：15,658,941 B，`998866036ccea99cd765e8c32aa39dbbb98cc8771876aa2b2e4eaa1ade511d59`
  - web `Die-Lucerna-VOL7-de-zh-cn-web.pdf`：2,002,611 B，`04ab91da9382afb67e00a9aa0c7fe21e00ea9fd58a67102fe7b58c258a2ff7ba`
  - `.text.md`：46,087 B，`c26b9697013d1bdfd86bdaeda40d6ef6f039915e73cdf25cd67e424b71e7ea17`（与 fix2 相同）
- WEEKLY-KIT.md 已含 fix3 小节与上述 SHA（KIT §9 / fix3 节）；本任未改 KIT（无新产物、无新 SHA 可写）。

## §1 独立复核（本任自写驱动，不抄 fix3 结论）

驱动：`hidden_files/w50/scratch-de-zh-cn-fix1/verify_fix1.py`，输出 `gates/`（`gates.json` + 各门禁日志）。只读核验，未重建、未渲染、未取锁、未写版目录（本日志除外）。**全部通过（ALL OK）**：

| 核查 | 结果 |
|---|---|
| 三产物 SHA 与 fix3 值一致 | ✅ print `99886603…`、web `04ab91da…`、text `c26b9697…` |
| `kündigen` print/web 文字层（P2） | ✅ 两版均含整词 `kündigen：结束合同`，无 `· kü`、无行首 `ndigen` |
| `kündigen` SVG（P2） | ✅ 注释框第 2 行行首为整词 `kündigen`；全版 SVG 无 `· kü`、无独立 `ndigen` 元素 |
| `kündigen` 卡面（P2 目检） | ✅ `cards/p2-leben.png` 放大裁图（`scratch-de-zh-cn-fix1/p2-gloss-crop.png`）：第 1 行末 `das Abo：按月订的月票 ·`，第 2 行行首 `kündigen：结束合同 ·`，整词在位 |
| 全版行末拉丁碎片重扫（8 版 SVG + 8 core-de SVG，行末碎片 + 次行首续接拼成词典词） | ✅ **0 对**。另 freeze diff 机器证据：`latin_added_total` 230（round4 为 231，−1 恰为碎片对合为整词）；unexpected 拉丁串含整词 `kündigen`，无 `· kü`、无 `ndigen` |
| `freeze.py baseline`（本版自复现） | ✅ **8/8 SVG 字节一致** |
| `freeze.py baseline`（core-de 自复现） | ✅ **8/8 SVG 字节一致** |
| `p8.py extract` / `compare` | ✅ **150/150 keys**，noted 150；compare **CLEAN**，missing=[]，extra=[]，keydiff=[]（见 §2 注：fix3/round4 时为 EXTRA_ONLY extra=[150]） |
| `occlusion_audit.py` | ✅ 自检 PASS，**0 flags** |
| `boxtitle_check.py` | ✅ 35 titles，302 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| `spill_sweep.py` | ✅ 32 boxes，85 candidates，**0 SPILL，85 OBSERVE**（与既往轮次相同 85 项，已裁定非溢出） |
| print/web 文字层（pdftotext -layout，多重集比对） | ✅ 各 **103,245 B**，字符差 **0**（与 fix3 一致；round4 为 103,243 B，+2 B 为换行处空白重排） |
| P8 最小字号（PyMuPDF） | ✅ print **9.75pt**、web **9.75pt**，全版最小亦 9.75pt，各 8 页 |
| `.text.md` 答案附录 | ✅ distinct **150**（1–150 齐全，无缺号） |

注：驱动初版两处误报均为驱动自身缺陷、非版缺陷，已修正并重跑全绿：(1) 碎片扫描初版把行末合法德语短词（In/Die/Am/Der 等）全当碎片，改用“碎片+续接拼成词典词、且两段各自不成词”的 round4 口径后为 0 对；(2) `.text.md` 附录计数初版只认行首编号，附录编号实为行中 `· N.` 形式，改按附录行提取后为 150。

## §2 与 fix3/round4 的一处差异说明（非问题）

- p8 compare：本任 **CLEAN**（extra=[]），fix3（04:39 UTC）与 round4 均为 **EXTRA_ONLY**（extra=[150]，第 150 题开放作文印刷注本版多印）。原因已定位：core-de P8 现也印有 `150. offene Aufgabe (frei bewerten)`（core-de SVG 命中 1 处，与本版相同），即核心侧此后补上了该注，extra 随之消失。missing=[]、keydiff=[] 两边一致，150/150 不变。属更干净的结果，不构成问题。

## §3 未做事项

1. 未执行方案 (a)：`content12.py` 未改、未重渲染、未取渲染锁（锁当时由 `it-en-fix2` 持有，亦未碰他人锁）。
2. 未改 KIT：无新产物、无新 SHA；KIT 现有 fix3 小节与 SHA 已是最新。
3. 未 commit、未 push、未跑 lint --write、未碰推循环 / stash / reset / abort、未动 weekly-git 的 git 状态（版目录仍为 untracked 整目录，与到场时一致；其他版的 git 改动非本任所为）。
4. 未校对：重校是 round5 的活（协调员另派）；本任只做 fix1 派单范围内的核实。

## §4 遗留问题

- 无新增遗留。唯一待办仍是 fix3 已记的：round5 一整轮全量校对，零问题方可定稿。
- 协调员注意：fix1 与 fix3 为重复派单（同一 round4 问题派了两次，fix3 已于 04:43 UTC 修完，fix1 派单记于 run-log 12:47 UTC）。本任以核实收尾，未重复修；建议核对派单台账，避免同问题再派。
