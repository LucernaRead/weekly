# proofread-round1 — 2026-w50-ru-es

**NOT final** — 2 blocking 缺陷（§4-2 P1 LINEX 遮挡、§4-3 P1 boxtitle 溢出）。独立校对，round1。

- 版：2026-w50-ru-es（ru-fanout-A 新建版；刊期 2026-12-07–2026-12-13，VOL.7）
- 校对对象：fix1 后新三产物（2026-12-05 17:57–18:01 UTC 渲染）
- 校对时间：2026-12-05（UTC 19:xx–20:xx，由 parent 派单；本报告所用时间均为 UTC）
- 方法：只读盘上产物，未重渲染，未用渲染锁；gates.py 与全部 post-render 门禁独立复跑；8 张卡逐张目检；fix1 宣称与 4 项遗留逐项独立核实。
- 未改动任何产品文件；未 commit、未 push、未跑 lint --write、未碰推循环/stash/他人锁。验证中间件在 /tmp/proof-ru-es-r1/（复跑的 text.md、diff/p8/edge/spill JSON、pdftotext 输出）。

## §1 三产物实测 SHA / 大小与任务书比对

| 产物 | 实测大小 | 实测 SHA-256 | 任务书 | 比对 |
|---|---|---|---|---|
| print PDF `Lucerna-VOL7-ru-es.pdf` | 20,552,515 B | `b674c891e12070181754c840daad3eebc93f7b8de4de9e85f6e9338309a7fb50` | 20,552,515 B / `b674c891…a7fb50` | ✓ 一致 |
| web PDF `Lucerna-VOL7-ru-es-web.pdf` | 2,840,631 B | `e64a21e6cf804368e9c7a069642921fed9a50b134468b461082a7b5930a7a71e` | 2,840,631 B / `e64a21e6…a7a71e` | ✓ 一致 |
| .text.md `2026-w50-ru-es.text.md` | 63,816 B | `c6933ec0c14f52863cb07c0dc4c3e1740f947c54d462da83435d4f59cc94a052` | 63,816 B / `c6933ec0…a052` | ✓ 一致 |

三产物 SHA 与大小逐项一致，可以开始校对，未触发“任一不符立即停报”。

## §2 门禁结果（独立复跑，逐项数字）

- **gates.py：17/17 PASS，rc=0。** 0 same-baseline collisions；0 page-frame crossings（min margins L/R/T/B = 47.0 / 18.2 / 35.0 / 31.0）；P1 top-strip gap 138.5px；TO-FILL 8；P6 chart-label coverage 0.0% ×4；gloss 21 项全存活；footer + page line 8/8；无 VOL.6/5/4 残留；P1 headline 48 字符（≤56）；images + credits 4/4；readers corner 四项全真；P7 quotes clear of preview box（max baseline 2372.67 < 2404）。
  - 例外说明：gates.py 其中一项 `P7 quotes 2x + page tag + note on P7` 显示 `0 quotes; []`——其正则 `[^»]+` 匹配不到含内层 `»` 的引文（如 `«Зенит» — …`），该项实际是空跑通过。已用正确解析独立验证：8 条引文全部 2×（源页 + P7 附注 + 页码标签），见 §5 P7。属门禁工具弱点，见 §6 O-2，非本版缺陷。
- **§1 text.md：** 用正确标题（`VOL.7 · Russian text · Spanish explanations`）重导出，与产品逐字节相同（63,816 B）；8 pages；284 blocks；44 个 `## ` 标题；答案 1–150 齐全（无缺失）；`Фото:` 0=0、`Картина:` 0=0、`Emparejamiento` 5=5、`Страница N` refs 8=8（均与 core 一致）。
- **§2 freeze baseline：8/8 SVGs byte-identical**（core 哈希与产品哈希逐页相同，repointed: none）。
- **§3 freeze diff：removed=671 added=334，bad_removed=11 bad_added=0 → FAIL。** 11 条见 §4-1 裁决。
- **§4 p8 compare：CLEAN 150/150**（core 150 noted / edition 150 noted；missing=[] extra=0 keydiff=[]）。
- **§5 occlusion audit：1 flag，`[LINEX] p1-pervaya.svg 'la misma ciudad.'`，line box [87.4, 1855.4, 1862.6, 1856.6] → FAIL。** 见 §4-2 裁决。
- **§6 boxtitle：1 DEFECT + 1 OBSERVE**（66 titles，741 body lines）→ FAIL。见 §4-3 裁决。OBSERVE 为 P1 [BODY] `2026 ` +16.7px，core 同值，系 core 继承，见 §6 O-5。
- **§7 print/web 文字层：print=web=57,884 B，plain 与 -layout 均逐字节相同；逐页 8/8 相同**（P1 3968 / P2 4093 / P3 3660 / P4 4155 / P5 3492 / P6 3782 / P7 4047 / P8 9284 B）；TO-FILL 8；两 PDF 各 8 页。
- **§8 P8 min font：9.75pt**（max 34.5pt，spans=998；≥9.75pt 下限）；每页 max text y 均为 1971.4pt。
- **§9 pdf edge scan：8 pages，0 TOUCH，0 NEAR**（min dist：top 54.0–56.9 / bottom 53.6 / left 65.9 / right 44.6–66.2 pt）。
- **spill_sweep.py：0 SPILL / 198 OBSERVE，rc=0。**（es 版无 fr 版的 P2 `souvenirs` 溢出；P2 词框 gloss `casitas, dulces y recuerdos` 在框内，y=1752.1 < 框底 1768.0。）
- **ABSTRACT.txt：280 B**，西语摘要，内容与本版一致（VOL.7、Spartak–Dinamo 德比、12 月 10 日三首映、莫斯科冰场与集市、GTA VI 与 AI agents、150 练习）。
- **Registry 150 条：** run.py `TOTAL exercises: 150`（A2 46 / B1 79 / B2 25；按页 10/18/18/18/18/18/12/38；按型 Completar 54 / Opción múltiple 55 / Emparejamiento 20 / Frases 12 / Transformación 4 / Parafrasear 4 / Redacción 1）；p8 compare 150/150；text.md 答案 1–150 齐全。三方一致。

## §3 fix1 核实结果

- **content8.py:116 已核实：** 第 116 行确为 `p.text(MX, 1302, "ОТВЕТЫ — SOLUCIONES — ORDENADAS POR PÁGINA; BUSCA EL NÚMERO DE EJERCICIO", 25, "sans", True, OLIVE)`（B 式，与任务书逐字一致）；第 117 行右注记未动。
- **标题宽度核实：** svglib.text_w（全串）= 1157.2px，与 fix1 宣称完全一致。SVG 实测：标题三 run 止于 x=1245.9，右注记首 run 起于 x=1306.1，**实际间隙 60.2px，无重叠**；gates 0 collisions 佐证；P8 卡目检间隙清晰（见 §5 P8）；qc-ru-es/crop-p8-title.png 复核一致。
- **fix1 日志数字问题（observation，非产品缺陷，见 §6 O-1）：** FIX1-LOG 称右注记“starts 1193.4”，但渲染出的 SVG 里注记起于 1306.1（text_w 全串 553.6px，end-anchored 于 1862 推算起点 1308.4）；按 FIX1-LOG 所写数字算（标题止于 1245.2，注记起于 1193.4）反而是 51.8px 重叠，与其“gap 63.2px”自相矛盾。结论（间隙清晰）正确且已独立证实（实测 60.2px），但日志中间数不可复现。
- **P8 keys flow 未移位：** keys 起始 y=1328 未动；keys 止于 y=2231.27，Morozko 图有绘制（止于 2572.87，距 2580 底线 7.1px），edge scan 0 TOUCH / 0 NEAR，P8 卡目检图与页脚无冲突。属版式后果（core 因 keys 止于 2359.91 无位而不绘），非内容变更。
- **FIX1-LOG / WORK-LOG 一致性：** 渲染时间、锁经过（attempt 3 取锁，内存 1203MB）、三产物 SHA/字节数、门禁数字（§1–§10、spill 0/198）均与盘上产物及本轮复跑一致。唯一出入：FIX1-LOG 称 margins 47.0/18.2/35.0/32.0，本轮复跑为 47.0/18.2/35.0/31.0——1px PIL 舍入差，无门禁影响（见 §6 O-3）。锁经过中 attempt 1 超时、attempt 2 被运行时重启杀死、attempt 3 取锁的记录与日志文件一致，无异常。

## §4 四项遗留逐项裁决

### 4-1 §3 diff adjudication：bad_removed=11 —— 假阳性，NOT blocking

- 现象：adjudicate_diff_A.py 报 11 条 BAD-REMOVED（`141. b — `、`142. a — `、`143. d — `、`144. c — `、`25. b — `、`28. a — `、`41. a — «`、`75. b — `、`76. d — `、`77. a — `、`78. c — `），bad_added=0。
- 独立证据：
  - 11 条碎片在 core P8 SVG 里各为独立元素，其后同一基线紧跟续词（`дерби` / `премьера` / `сеанс` / `агент` / `Парк` / `Петербург` / `«Вечера»` / `стрим` / `мем` / `саундтрек` / `агент`）——确为 core 侧 wrap-split 的行头。
  - 本版对应行把“题号 + 选项字母 + 首词”留在同一行（如 `141. b — derbi b`、`25. b — parque Gorki b`），钥匙内容完整，只是换行位置不同。
  - 判词器 `KEY_PREFIX = ^\d+\.\s[A-Z]\s—\s?` 只认大写选项字母，小写 a/b/c/d 必然落出 wrap-split 规则（代码已读 + 复跑重现 bad_removed=11）。
  - ru-en、ru-fr 的 check 日志里是**完全相同的 11 条碎片**——系统性工具缺陷，非本版内容问题。
  - 权威钥匙比对 p8 compare **CLEAN 150/150**（本轮复跑），钥匙逐字节等同 core。
- 裁决：**假阳性，不 blocking。** 修复应在共享工具 adjudicate_diff_A.py（`KEY_PREFIX` → `[A-Za-z]`），不在本版。

### 4-2 §5 occlusion LINEX 1（P1 `la misma ciudad.`）—— 真阳性，BLOCKING

- 现象：横线框 [87.4, 1855.4, 1862.6, 1856.6] 擦过 gloss 行 `la misma ciudad.`。
- 独立证据：
  - 实测几何：该横线为 `<line y1=1856 y2=1856 stroke-width=1.2>`，占 y ∈ [1855.4, 1856.6]；gloss 行基线 y=1869.9（19pt serif），ink box [1439.5, 1855.9, 1586.5, 1869.9]，ink 顶 1855.9 → **竖向重叠 0.7px，横线切掉 `l`/`d` 升部顶端约 0.7px**。上一行 gloss（基线 1844.3）无影响；P1-headline 流止于 y=1849 左右，不直接相关。
  - 目检：P1 卡 + qc-ru-es/crop-p1-bottom.png 均可见横线紧贴 `la misma ciudad.` 顶部、零间隙（`l` 升部顶到线）；不是“线在文字下方留有空隙”，是贴合。
  - core-ru 同审计 **0 flags**（本轮复跑）——属 fan-out 特有：西语 gloss 更长，折到第二行正好落在线下；ru-en（`from the same city.`）、ru-fr（`d'une même ville.`）为同一线框、三版同症，系系统性 fan-out 几何。
- 裁决：**真缺陷，blocking。** 量级小（~1px 擦碰，PIL 整数 bbox 精度边缘），但遮挡审计的职责正是捕捉此类接触，且仓库 AGENTS.md 的入仓门是“geometry-overlap audit with zero flags”——本版 1 flag 即不满足。需 fix2 在 content12.py 做版式手术（P1 headline/gloss 流），超出本轮范围；不由校对员修。

### 4-3 §6 boxtitle DEFECT 1（P1 `LOS MEDIOS` 超框 +9.8px）—— 真阳性，BLOCKING

- 现象：双语标题 `О ЧЁМ ПИШУТ　LOS MEDIOS` 超 cream 框右缘 +9.8px（回归于核心 −22.0px）。
- 独立证据：
  - 实测几何：cream 框 (1439.5, 588.0, 422.5, 700.0)，右缘 1862.0；标题 27pt bold，末 run `LOS MEDIOS` 止于 1872.1（advance 计 +10.1px；工具 true-ink 计 +9.8px，两法一致）。
  - Core 对照：core 同框标题止于 1660.8（右净空约 201px）——确为回归，非继承。
  - 目检：P1 卡 + qc-ru-es/crop-p1-newsbox.png 可见 `LOS MEDIOS` 的 `S` 探出奶油框、落在白纸上，读者可见。
  - 工具数字附注（见 §6 O-4）：工具打印的 `core -22.0px` 是左右两项取 max 的结果，其实是左右共有的 22px 左缩进，并非 core 的右净空（约 201px）；不影响 DEFECT 定性，但该数字低估了回归幅度。
- 裁决：**真缺陷，blocking。** 需 fix2（缩短标题 / 窄字面 / 加宽框——内容决定），超出本轮范围；不由校对员修。P1 [BODY] OBSERVE `2026 ` +16.7px 与 core 同值，系继承，不 blocking。

### 4-4 FIX1-LOG.md 与 WORK-LOG.md 核对 —— 记录与盘上产物一致（两处数字出入，均为 observation）

- FIX1-LOG 的缺陷根因、修法（仅 content8.py:116）、重渲染经过（锁 attempt 1 超时 / attempt 2 被重启杀死 / attempt 3 取锁）、门禁数字、产品 SHA 均与盘上产物及本轮复跑一致；WORK-LOG 的 ru-en/ru-es/ru-fr 三版记录与各自 FIX1-LOG 吻合（ru-es 与 ru-en/ru-fr 的 3 FAIL 同类；fr 独有的 P2 `souvenirs` spill 在 es 版不存在，已由 spill 0/198 复核）。
- 出入 1：fix1 的右注记起点数 1193.4 与 SVG 实测 1306.1 不符（见 §3、§6 O-1）。
- 出入 2：margins 底边 32.0（日志）vs 31.0（本轮复跑），1px 舍入差（见 §6 O-3）。
- 裁决：**记录基本可信，无 blocking 出入。** 两处出入均不改变任何门禁结论。

## §5 逐页核对结果

- **P1：** 内容完整（头条、导读、17 轮、Quiz 1–10、天气、СЛОВО НЕДЕЛИ、КОРОТКО）；Red Square 图 + credit 俱全；页脚 `Página 1 de 8`。**两处 blocking 缺陷**：§4-2 LINEX 擦碰、`LOS MEDIOS` 超框（§4-3）。另有 3 处 TO-FILL（比分、17 轮结果表、天气预报——门禁要求 TO-FILL 总数恰为 8，属设计状态，见 §6 O-6）。
- **P2：** 干净。词框 каток/ярмарка/подарок/сеанс 均在框内，西语 gloss 单行无溢出（es 无 fr 式 spill）；练习 11–28；rink 图 + credit 俱全；页脚 `Página 2 de 8`。
- **P3：** 干净。练习 29–46；中部右栏大片留白为 frozen core 版式（非缺陷）。页脚 `Página 3 de 8`。
- **P4：** 干净。16/17 轮表、football1912 图 + credit、练习 47–64；TO-FILL 3 处（设计状态）。页脚 `Página 4 de 8`。
- **P5：** 干净。练习 65–82；按设计无图；中栏 `В «Алисе AI» есть режим` 续至 P6。页脚 `Página 5 de 8`。
- **P6：** 干净。图表标签 32%/28%/22%/18% 均在柱外、无遮盖（gates 覆盖 0.0%）；日历条 7–13 着色正确；练习 83–100。页脚 `Página 6 de 8`。
- **P7：** 干净。读者信**恰为 1 封**（REPLACEMENT，非 addition）：编辑示例信逐字在版 + 西语披露逐字在版 + 承诺转 VOL.8；8 条引文独立验证全部 2×（源页 + P7 附注 + 页码标签）；Pushkin 肖像 + credit；练习 101–112；`СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.8)` band 在版。页脚 `Página 7 de 8`。
- **P8：** 干净。fix1 标题与右注记间隙 60.2px、目检清晰；练习 113–150；答案 1–150 四栏齐全（p8 compare CLEAN 150/150）；Morozko 插图 + 说明 + credit，与页脚无冲突；model essay 89 词。页脚 `Página 8 de 8`。
- **band 副标题：** 7 处全为俄语——P2 `УРОВЕНЬ A2　Катки и ярмарки: куда пойти 7–13 декабря`、P3 `УРОВЕНЬ A2 → B1　«Ёлки 13» и «Декабрьские вечера»`、P4 `УРОВЕНЬ B1　16-й тур: итоги + финал Гран-при`、P5 `УРОВЕНЬ B1　GTA VI, ИИ-агенты и новогодние песни`、P6 `УРОВЕНЬ B2　ИИ-агенты и добрые дела`、P7 `Три уровня, три темы`、P8 `Большой тест недели + все ответы`。✓
- **.text.md 与 PDF 内容一致性：** 逐项抽查 11 个标志串（P1 头条、P8 B 式标题、P7 信、P7 西语披露、P8/P7 band 副标题、页脚、引文 Q1/Q8、model essay 标记）——PDF 全 11 项在版；text.md 10 项在版，缺 2 项为版式家具（P8 右注记、页脚），与 core text.md 同样缺失一致，属导出定义（正文 + 练习，不含家具），非缺陷；PDF 文本行首答案号 1–150 齐全；TO-FILL 两边各 8。

## §6 其他发现的问题（逐项分级）

### Blocking（2 项）
- **B-1 — P1 LINEX 遮挡：** 横线切到 gloss 行 `la misma ciudad.` 升部顶端（重叠 0.7px，零间隙），occlusion 审计 1 flag。见 §4-2。
- **B-2 — P1 boxtitle 溢出：** `LOS MEDIOS` 超 cream 框右缘 +9.8px，落在白纸上，回归于 core。见 §4-3。

### Minor（0 项）
- 无。

### Observation（7 项）
- **O-1 — fix1 日志中间数不可复现：** FIX1-LOG 称右注记起于 1193.4、间隙 63.2px；SVG 实测注记起于 1306.1、间隙 60.2px；按日志数字算反而是重叠。结论正确、产品无问题，仅日志算术不自洽。建议 fix 流程复核日志数字再写。
- **O-2 — gates.py P7 引文检查空跑：** 正则 `[^»]+` 匹配不到含内层 `»` 的引文，该项显示 `0 quotes` 却 PASS。本轮已用正确解析独立验证 8/8 通过。建议修 gates.py 的引文正则（共享工具）。
- **O-3 — margins 底边 1px 出入：** FIX1-LOG 称 32.0，本轮复跑 31.0。PIL 舍入差，无门禁影响。
- **O-4 — boxtitle 的 core 基线数字易误读：** 打印的 `core -22.0px` 是左右共有的 22px 左缩进，不是 core 的右净空（实约 201px）；DEFECT 定性不受影响，但该数字低估了回归幅度。
- **O-5 — P1 [BODY] OBSERVE `2026 ` +16.7px：** 与 core 同值，core 继承，非缺陷。
- **O-6 — TO-FILL ×8 在版：** 门禁要求总数恰为 8（P1 3 处、P4 3 处、P6 1 处，余 1 处在正文流中），属设计状态（比分/赛果表/天气预报待填），非本轮缺陷；但读者面仍带占位符，提请协调员注意。
- **O-7 — P8 Morozko 图有绘制（core 不绘）：** keys 止于 y=2231.27 留出位置所致，edge scan 干净、卡面无冲突，属版式后果，非缺陷。

## 定稿结论

**NOT final。** fix1 的 P8 标题重叠已修好并独立证实（间隙 60.2px，目检清晰）；gates.py 17/17 PASS；p8 150/150、文字层 8/8、text.md、edge、spill 全部复跑通过；§3 diff 的 bad_removed=11 裁决为假阳性。但 **2 项 blocking 缺陷未修**（P1 LINEX 遮挡、P1 `LOS MEDIOS` 超框），且仓库入仓门要求 geometry-overlap 审计零 flag，本版为 1 flag——**不得定稿、不得入仓**，须 fix2 修掉 B-1、B-2 后再做一轮独立校对。

本报告为独立校对（round1）：全部数字均为本轮独立复跑/实测，非转述 fix1 日志；fix1 宣称与 4 项遗留已逐项核实，结论如上。
