# FIX2-LOG — 2026-W50 · Deutsch × 繁體中文 (2026-w50-de-zh-tw)

- **修复对象**：proofread-round3 同款问题（与 de-zh-cn round3 13:51 UTC 同源）：P2 UND SIE 写作提示无中文翻译——`content12.py:204–210` 的 etvous 框只渲染德语原文，无翻译段落、无预留框高；三版同款 fanout 遗漏。
- **修复员**：de-c-etvous fix2（首任，源码 + SVG）+ fix2 续作（17th 任派，18:40 中断；`.text.md` 重导出）+ 本核验员（收尾：渲染、门禁、FIX2-LOG/KIT、8 卡目检）。
- **状态（截至本文件最后更新）**：见 §0。

## §0 状态总览

- [x] 源码改动在位：`content12.py:204–210` 翻译段落 + 框高公式（§1）
- [x] `run.py` 全量重建 SVG：rc=0，TOTAL 150，零 FLOW OVERFLOW / TOO WIDE（§2）
- [x] 渲染已完成：print 22:09:36、web 22:10:49（一次成功），22:10:49 验 tag 释放锁（§3）
- [x] `.text.md` 已重导出（16:27:20），含翻译句（§4）
- [x] 机械门禁全绿：freeze 8/8、occlusion 0、p8 extract 150/150、p8 compare CLEAN、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层一致（103,239 B）、P8 最小字号 9.75pt（§5）
- [x] 五层核查通过：源码 / SVG / print / web / `.text.md`（§6）
- [x] 8 卡目检通过：P1–P8 无溢出、无重叠（§7）
- [x] KIT 已更新（§3 三产物新 SHA + §5 fix2 门禁小节）

**修完 ≠ 定稿**：本修复只清 round3 唯一问题；按 SOP §8.4，修复后须从头再做一轮全量校对（round4，协调员另派），零问题方可定稿。

## §1 源码改动（`content12.py:204–210`，仅此一处；与 de-zh-cn 逐字同构，仅翻译句为繁體）

- 新增翻译段落（20pt sans，GREY，紧跟德语原文之后）：
  `你有德國月票嗎？取消還是繼續？想買什麼禮物？用德語寫兩句話發給我們。`
- 框高公式改为按两段文字计：
  `eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 12 + len(wrap("你有德國月票嗎？取消還是繼續？想買什麼禮物？用德語寫兩句話發給我們。", "sans", False, 20, CW - 44)) * 29 + 20 - 60`
  注释：公式多预留约 93px；`-60` 后保留约 33px 框底留白，同时给 P2 练习区腾空间。
- 框题同步为 `UND SIE?　你呢？`（原已有中文框题，未改）。
- 零其他文字改动：`content34/56/7/8.py` 未动；core-de 未动。

## §2 SVG 重建（run.py，2026-12-02 16:06–16:07 UTC）

- 命令：`tools/venv/bin/python run.py`（日志 `scratch-de-c-etvous-fix2/zh-tw-run.log`）；rc=0；**零 FLOW OVERFLOW / TOO WIDE**；TOTAL 150。
- 8 个 SVG 全部 16:06:37–16:07:14 重建；P2 变化（etvous 框增高 + 翻译行），其余 7 页为同源码重跑。
- P2 几何（实测 `svg/p2-leben.svg`）：etvous 框 `#f0eee5` x=1439.5、y=936.89、h=322.65（底 1259.54）；翻译行基线 y=1198.54，框底留白 61px；下框 DIE ADVENTSZEIT 自 y=1285.54 起，间距 26px——无溢出、无压框。

## §3 渲染经过（锁队列）

- 渲染脚本：`render_fix2_retry.sh`（noclobber 原子取锁 + 读回验证；5 秒轮询；45 分钟 cap；每步 6 次重试、间隔 15 秒；渲染前测内存 ≥500MB）。
- 21:42:06 启动后等锁：`fr-sync-D`（21:34:28Z）→ `zh-cn-render6c-fr-a`（21:54:37 短暂持有）→ `fr-sync-D` 再取（21:56:39，渲染 fr-ko 至 22:04:24）；**22:08:10 取锁成功**（等待 26 分 04 秒）；取锁时可用内存 1010MB。
- `render_serial.py` p1–p8 逐页 exit=0（22:08:19–22:09:10）；pdf 合并 **22:09:36** exit=0；`webpdf.py` attempt 1 于 **22:10:49** 成功（无 EDQUOT 重试）。
- **22:10:49 验 owner.txt 仍是本 tag 后释放锁**；未删他人锁、未动共享锁目录。
- 三产物新 SHA（全文）：
  - print `Die-Lucerna-VOL7-de-zh-tw.pdf`：16,118,161 B，SHA-256 `fbe5fbf4046bbbf993d96401d4116cd46b6cefbb341296c6c93675181760f95e`
  - web `Die-Lucerna-VOL7-de-zh-tw-web.pdf`：2,137,924 B，SHA-256 `bfb294a4795d501491789ce9eba6f60d7215e73ee8e0b743764863592ad89248`
  - `.text.md` `2026-w50-de-zh-tw.text.md`：46,088 B，SHA-256 `316662c6580d7b8cd4747b81a5718ec66cbf438a9968d1a23e078291d854d3c0`

## §4 `.text.md` 重导出（16:27:20 UTC）

- 工具：`scratch-de-c-etvous-fix2/export_text_edition.py`（续作员）；含翻译句 `你有德國月票嗎？取消還是繼續？想買什麼禮物？用德語寫兩句話發給我們。`（grep 命中 1 次）。
- SHA 与 §3 一致（`316662c6…`），与 gates.json 记录一致；1195 行。

## §5 机械门禁（`gates_fix2.py` + boxtitle/spill，日志 `scratch-de-c-etvous-fix2/gates/zh-tw/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline（本版重跑） | **8/8 SVG 逐字节一致**，rc=0 |
| freeze diff（core-de SVG vs 本版 SVG） | rc=0（信息性：fanout 加入读者语串属设计） |
| p8 extract | **150/150**，rc=0 |
| p8 compare | **CLEAN**，missing=[] extra=[] keydiff=[]，rc=0 |
| occlusion_audit | 自检 PASS；**0 flags**，rc=0 |
| boxtitle_check | 35 titles，302 body lines，**0 DEFECT，0 OBSERVE，0 marginal**，rc=0 |
| spill_sweep | 32 boxes，85 candidates，**0 SPILL，85 OBSERVE**，rc=0 |
| print/web 文字层 | pdftotext 各 **103,239 B**，多重集字符差 **0**，均非空 |
| P8 最小字号（PyMuPDF） | print **9.75pt**、web **9.75pt**，各 8 页 |

## §6 五层核查（etvous 翻译句逐层实测）

| 层 | 证据 |
|---|---|
| ① 源码 | `content12.py:210` 翻译段落原文在位 |
| ② SVG | `svg/p2-leben.svg` 翻译行基线 y=1198.54，在 etvous 框内（框底 1259.54） |
| ③ print PDF | `pdftotext -layout -f 2 -l 2` 命中 1 次 |
| ④ web PDF | `pdftotext -layout -f 2 -l 2` 命中 1 次 |
| ⑤ `.text.md` | 命中 1 次 |

## §7 8 卡目检（`cards/*.png`，22:08–22:09 渲染）

- P1：干净，无溢出/重叠。
- **P2：UND SIE 框内德语提示 + 繁體中文翻译齐全，框底留白正常，与 DIE ADVENTSZEIT 框间距正常；练习区无压线。**
- P3：干净；P3 自有 UND SIE 框（另一提示，翻译在位，属原有内容，非本次修复）。
- P4：干净；P5：干净；P6：干净；P7：干净。
- P8：练习 113–150 与答案区完整，最小字号 9.75pt，页脚无侵入。
