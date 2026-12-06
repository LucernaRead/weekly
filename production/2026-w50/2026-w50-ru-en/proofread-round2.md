定稿（零问题）—— round1 的 2 项 BLOCKING（Legacy-2、Legacy-3）均已修并独立验证通过；其余门禁全绿；无新增 blocker

# proofread-round2 — 2026-w50-ru-en (VOL.7, 刊期 2026-12-07–2026-12-13)

- 版：ru-en（target ru × native en），ru-fanout-A 新建版。
- 校对时间：2026-12-05 22:2x–23:0x UTC（任务时间 17:23 EST = 22:23 UTC）。
- 校对对象：fix2 后重渲染的三产物（2026-12-05 19:27–19:33 UTC 渲染）。
- 方式：独立复跑——gates.py（补丁前后各一次）、check_edition_ru_A.sh §1–§10 全套、freeze baseline/diff + 元素级裁决、p8 compare、occlusion audit、boxtitle check、spill sweep、pdftotext（print/web，plain + layout）、fitz 字号普查、.text.md 全文通读（873 行）、P7 8 引文源码级手工核验、SVG/PNG 像素量测、8 张卡面逐张目检。未改动任何产品文件（本报告除外）；未 commit、未 push、未跑 lint --write、未碰推循环/stash/锁、无重渲染（只读盘上产物）。P7 Patch A 在本轮进行中由并行 agent 落到本版 gates.py（22:26），本轮不依赖其时序状态：P7 引文以手工核验为准，gates.py 补丁前后各跑一次（见 §2）。

## §1 三产物实测 SHA / 大小 vs 任务书

| 产物 | 任务书大小 | 实测大小 | 任务书 SHA-256 | 实测 SHA-256 | 比对 |
|---|---|---|---|---|---|
| print PDF `Lucerna-VOL7-ru-en.pdf` | 20,549,557 B | 20,549,557 B | `88f115bb…89ec524` | `88f115bb7d572e399ebd1b8990f67930e3ae7015d68ac73620670c19589ec524` | ✓ 一致 |
| web PDF `Lucerna-VOL7-ru-en-web.pdf` | 2,837,676 B | 2,837,676 B | `ed0ca396…f5ac0` | `ed0ca396471879577c888fe9a53f2823c507472706cd00f0e75eae393c1f5ac0` | ✓ 一致 |
| `.text.md` `2026-w50-ru-en.text.md` | 63,515 B | 63,515 B | `ff4d2cf8…e8267` | `ff4d2cf87f0a83a905878fc8c94d641712273f88fe63bcf4950a100fec3e8267` | ✓ 一致 |

三产物 SHA 与大小与任务书逐项相符；check 脚本 §1 重导出 .text.md 后复测 SHA 不变（`ff4d2cf8…8267`），三产物在全轮校对前后均未被改动。WEEKLY-KIT.md Deliverables 所载三产物 SHA/字节数与实测一致；文件 mtime 链与 fix2 时间线一致（content12.py 19:07 → svg 19:18 → cards 19:27–19:28 → print PDF 19:30 → web PDF 19:33 → text.md 19:36 → FIX2-LOG.md 19:48）。

## §2 fix2 核实结果（round1 的 2 项 BLOCKING）

### 2-1 Legacy-2 — P1 LINEX 横线：已修，通过（三重验证）

- **SVG 层**：`p1-pervaya.svg` 横线为 `<line x1="88" y1="1880" x2="1862.0" y2="1880" stroke="#d8d2c4" stroke-width="1.2"/>`，线框 [1879.4, 1880.6]（源码 `content12.py:109` 亦为 `p.hline(MX, RIGHT, 1880, LINE, 1.2)`）。
- **墨迹层**（occlusion_audit.ink_box，独立量测）：gloss 行 1 baseline 1844.30，ink (1439.5, 1830.3, 1840.0, 1849.3)；行 2 `from the same city.` baseline 1869.95，ink (1439.5, 1855.95, 1606.75, 1874.7)——线框顶 1879.4 距 gloss 墨水底缘 1874.7 有 **4.7px 净空**；图顶 y=1886，线框底 1880.6 距图顶 **5.4px 净空**。
- **像素层**（cards/p1-pervaya.png 全分辨率）：横线占 y=1879–1880 两行（亮度 229/226/215），y=1875–1878 与 y=1881–1885 均为纸色（251/250/246），无 ink 行与线行相接；图自 y=1886 起。
- **裁图目检**（`p1-rule-crop.png`，y 1800–1960 放大）：横线在 `from the same city.` 下方留有清晰白隙、在红场图上方留有清晰白隙，无接触、无压字。
- **门禁**：occlusion audit 自检 OK，**0 flags**（round1 的 1 flag 已清）；gates 碰撞 0、页框穿越 0。
- 结论：**Legacy-2 已修，通过。**下行 +12px 未引入新问题：P1-snow 流止于 y=2173（限 2300）、quiz 流止于 y=2503（限 2560）、footer ink 顶 2611.5 不变，gates 17/17 旁证。

### 2-2 Legacy-3 — P1 boxtitle `IN THE NEWS`：已修，通过

- **SVG 层**：标题 run `IN THE NEWS` 为 **24pt** bold（源码 `content12.py:68` 亦为 24），ink 右缘 **1837.95**；cream 框 rect x=1439.5 w=422.5 → 右缘 **1862.0**，框内净空 **24.05px**（≈ core 的 22.0px）。另两框标题同为 24pt，一致。
- **裁图目检**（`p1-boxtitle-crop.png`）：`О ЧЁМ ПИШУТ　IN THE NEWS` 全在 cream 框内，右缘留白清晰，无溢出。
- **门禁**：boxtitle check **0 DEFECT**（66 titles，739 body lines）；唯一 OBSERVE 为 core 继承的 `2026 ` +16.7px（见 §6 观察-3）。
- 结论：**Legacy-3 已修，通过。**

## §3 门禁结果（独立复跑，逐项数字）

### gates.py（版内，独立复跑两次）

| 门 | 结果 | 数字 |
|---|---|---|
| P1 VOL.7 + week dates | PASS | top strip |
| P1 subtitle topics | PASS | masthead y=330 |
| footer+page line 8/8 | PASS | VOL.7 RU footer + page line 全 8 页 |
| no older edition label residue | PASS | 无 VOL.6/5/4 |
| TO-FILL count == 8 | PASS | count=8（分面：P1 3、P4 4、P6 1；均为预期占位） |
| P1 masthead lines fit 1820 | PASS | {330: 113.1, 372: 62.4} |
| P1 top-strip gap >= 40px | PASS | PIL gap = 143.2px |
| same-baseline ink collisions = 0 | PASS | 0 collisions |
| page-frame ink crossings = 0 | PASS | 0 crossings；min margins L/R/T/B = [47.0, 18.2, 35.0, 32.0] |
| P6 chart-label coverage <30% | PASS | [('32%', 0.0), ('28%', 0.0), ('22%', 0.0), ('18%', 0.0)] |
| gloss items enumerated | PASS | {2: 5, 3: 5, 4: 3, 5: 5, 6: 3} total 21 |
| gloss headwords survive in render | PASS | 0 missing |
| P7 quotes 2x + page tag + note on P7 | PASS（补丁后，见下） | **8 quotes**，全部 (2, True, True) |
| readers corner disclosure | PASS | 4/4 子项 True（信逐字、披露逐字、VOL.8、ПИСЬМА ЧИТАТЕЛЕЙ） |
| images embedded + credits 4/4 | PASS | P1 红场、P2 溜冰场、P4 1912 足球、P7 普希金 + 署名全在 |
| P7 quotes clear of preview box | PASS | max quote-region baseline 2372.67 < 2404 |
| P1 headline <= 56 non-space chars | PASS | 48 chars |

**17/17 PASS，rc=0。**时序说明：本轮第一次跑 gates.py 时 P7 门仍为旧正则，报 `0 quotes; []`（空过，round1 §6 观察-1 同款）；P7 Patch A 由并行 agent 于 22:26 落到本版 `gates.py`（AST 提取 `content7.py` 的 `quotes` 列表 + `len == 8` 守卫），本轮随后重跑，P7 门报 8 quotes 且 8 条全部 (2, True, True)（每条在源页 + P7 各出现 2 次，页签 + 注释齐）。补丁只改 gates.py，不改产品：补丁 agent 的 before/after SHA 文件比对一致（本轮末尾复测三产物 SHA 仍与任务书一致）。P7 引文本身另有手工核验（§5），不依赖 gates 时序状态。

### check_edition_ru_A.sh §1–§10（本轮独立复跑，`scratch-ru-en-round2-fix2/check-2026-w50-ru-en.log`）

| 节 | 结果 | 数字（独立复跑核实） |
|---|---|---|
| §1 text.md export | PASS | 63,515 B，284 blocks（44 个 `##`），8 pages，answers 1–150 齐；`Фото:` 0=0、`Картина:` 0=0、match label `Matching` 5=5、`Страница N` refs 8=8（与 core 一致） |
| §2 freeze baseline | PASS | 8/8 SVGs byte-identical；core SVGs 未被改动 |
| §3 freeze diff adjudication | **FAIL** | removed=668 added=328，**bad_removed=11** bad_added=0（裁决见 §4-1：假阳性，NOT blocking） |
| §4 p8 compare | PASS | **CLEAN 150/150**，missing=[] extra=[] keydiff=[] |
| §5 occlusion audit | PASS | selftest OK；**0 flags** |
| §6 boxtitle check | PASS | 66 titles，739 body lines，**0 DEFECT**，1 OBSERVE（core 继承） |
| §7 print/web text layer | PASS | print=web=**57,251 B**，plain 与 -layout 均逐字节相同；TO-FILL 8；逐页字节 P1 6453 / P2 6556 / P3 5923 / P4 6590 / P5 5530 / P6 6020 / P7 6519 / P8 13660，与 fix2 一致 |
| §8 P8 min font | PASS | P8 min=**9.75pt** max=34.5pt spans=995；8 页 max text y 均为 1971.4pt |
| §9 pdf edge scan | PASS | 8 pages，**0 TOUCH，0 NEAR**（min ≥44.6pt） |
| §10 hashes | PASS | 与 §1 表一致 |

唯一 FAIL 行是 §3 adjudication（tee 复制后日志里出现 2 行同一 FAIL，实为 1 个）；脚本打印的 `CHECK rc=0` 不可信（已知 tee subshell 缺陷，以 FAIL 行计数为准，见 §6 观察-4）。注：首轮 exec 因 180s 工具超时在 §2 进行中被杀，本轮改后台重跑完整通过；期间 ru-es/ru-fr/zh-tw-pt/zh-tw-ko 的 freeze baseline 并行在跑，速度受影响但结果不受影响。

### spill sweep（独立重跑，`tools/spill_sweep.py`）

**0 SPILL / 200 OBSERVE，rc=0**（35 boxes，200 candidates 全为 OBSERVE；与 fix2 JSON 一致）。200 个 OBSERVE 均为邻近命中（下一节标题、照片署名、gloss 行、邻框标题等），无一为真 spill。

### 注册表 / ABSTRACT

- Registry：run 日志 TOTAL **150**（A2 46 / B1 79 / B2 25；按页 10/18/18/18/18/18/12/38；类型 Sentence completion 54 / Multiple choice 55 / Matching 20 / Sentence building 12 / Rewrite 4 / Paraphrase 4 / writing 1；model essay 89 words——本轮独立数字典验为 **89 词**）。P8 compare core 150 = edition 150 旁证。
- ABSTRACT.txt：266 B，内容为英文摘要（德比、12 月 10 日三首映、溜冰场/集市、GTA VI 与 AI agents；A2–B2；150 exercises；English-speaking learners），与本期内容一致。

## §4 遗留项逐项裁决

### 4-1 §3 diff adjudication：bad_removed=11 —— 假阳性，NOT blocking（独立再裁决）

- 现象：freeze diff 判词器报 11 个 BAD-REMOVED（`141. b — `、`142. a — `、`143. d — `、`144. c — `、`25. b — `、`28. a — `、`41. a — «`、`75. b — `、`76. d — `、`77. a — `、`78. c — `），§3 FAIL。round1 已裁决为假阳性；本轮独立再裁决一次，结论相同。
- 证据（本轮独立核验，非转抄 round1）：
  - `adjudicate_diff_A.py` 的 `KEY_PREFIX = re.compile(r"^\d+\.\s[A-Z]\s—\s?")`——只认大写选项字母；本轮实测 `KEY_PREFIX` 对 `'25. b — '` 不匹配、对 `'25. B — '` 匹配，证实判词器的 wrap-split 豁免规则对小写 a/b/c/d 不生效。
  - 元素级核对（本轮新写 `verify_bad_removed.py`，逐元素比对 core 与 edition 的 P8 SVG）：11 个碎片在 core 中均为独立元素，在 edition 中均为同 x 坐标的 joined 元素（碎片 + 首词），内容全部存在：
    - `25. b — ` → edition `25. b — Gorky Park b`（同位，dx=0, dy=0）
    - `28. a — ` → `28. a — St Petersburg a`（同位）
    - `41. a — «` → `41. a — «Evenings» a`（同位）
    - `75. b — ` → `75. b — stream b`、`76. d — ` → `76. d — meme d`、`77. a — ` → `77. a — soundtrack a`、`78. c — ` → `78. c — agent c`（同 x，dy=44.1，P8 版式重排）
    - `141. b — ` → `141. b — derby b`、`142. a — ` → `142. a — premiere a`、`143. d — ` → `143. d — session d`、`144. c — ` → `144. c — agent c`（同 x，dy=199.7，P8 版式重排）
    - y 方向位移只是 P8 布局重排（本版 P8 答案行更短、Morozko 图占位不同），x 相同、文本完整。
  - p8 compare（本轮独立重跑）：**CLEAN 150/150**，missing=[]、extra=[]、keydiff=[]——150 条钥匙与 core 逐字节相同；若真丢内容，key 必不同。
  - bad_added=0：无新增可疑内容。
- 裁决：**NOT blocking（假阳性）**。理由：内容零丢失，差异仅为断行位置不同 + 判词器正则漏小写。修的是共享工具（`KEY_PREFIX` → `[A-Za-z]`），不是本版产品；建议工具修好后重跑 §3 确认转绿，但不阻塞本版定稿。与 round1 §4-1 结论一致（独立再裁决）。

### 4-2 FIX2-LOG.md 与盘上产物一致性 —— 一致，NOT blocking

- 现象：须核对 fix2 记录与盘上产物是否一致。
- 证据：§1 三 SHA/大小逐项相符；§2 全部复跑数字与记录一致（gates 17/17、§1–§10、spill 0/200、registry 150、P8 CLEAN 150/150、P1 top-strip 间隙 143.2px）；§2-1/§2-2 的像素量测复核通过（横线 y=1880、净空 4.7/5.4px、标题 ink 右缘 1837.95、净空 24.05px，与记录逐项相符）；文件 mtime 链与记录时间线一致；§7 文字层 57,251 B 与记录一致。
- 一处口径说明（非出入）：FIX2-LOG 称 margins "47.0/18.2/35.0/32.0"，round1 称 fix1 实测 B margin 为 31.0——本轮在 fix2 产物上复跑 gates 两次均为 32.0；fix2 的 P1 +12px 下移改变了最小底边距的来源页，数字随产物变，无矛盾。
- 裁决：**NOT blocking**。记录真实可信。

## §5 逐页核对结果

| 页 | 核对内容 | 结果 |
|---|---|---|
| P1 pervaya | top strip VOL.7 + 日期 7–13 ДЕКАБРЯ 2026；masthead；头条 48 字；红场图 + 署名；QUIZ 框；footer + Page 1 of 8；文字层 TO-FILL 3 | 干净。两处 round1 blocking 均已修（§2）。TO-FILL 3 处为预期占位（天气、17 轮赛果表，12 月 7 日填）。masthead 副题 ФУТБОЛ/КИНО/ЗИМА 齐。 |
| P2 zhizn | 溜冰场图 + 署名；4 词框（каток/ярмарка/подарок/сеанс，gloss 两行内）；练习 A–D（11–28）；footer + Page 2 of 8；文字层 TO-FILL 0 | 干净。词框底缘无溢出（spill 0 旁证）。 |
| P3 kultura | 文化版；两 cream 框；练习 A–D（29–46，含 matching 39–42）；footer + Page 3 of 8；TO-FILL 0 | 干净。 |
| P4 sport | 1912 足球图 + 署名；16/17 轮赛表；练习 A–D（47–64）；footer + Page 4 of 8；TO-FILL 4 | 干净。TO-FILL 4 处为预期占位（17 轮赛果/比分，12 月 7 日填）。 |
| P5 molodezh | GTA VI / AI agents；三 cream 框；练习 A–D（65–82，含 matching 75–78）；无图（by design）；footer + Page 5 of 8；TO-FILL 0 | 干净（ex 69 见 §6 观察-1，core 继承）。 |
| P6 razbor | 日历条 7–13（12 绿、13 黄）；图表 32/28/22/18% 标签零遮盖（gates 0.0%）；练习 A–C（83–100）；footer + Page 6 of 8；TO-FILL 1 | 干净。TO-FILL 1 处为预期占位（节日结果，12 月 7 日填）。图表四项和 100%。 |
| P7 yazyk | band 副标题 `Три уровня, три темы`（俄语 ✓，SVG + 卡面双重确认）；A2/B1/B2 三栏；普希金图 + 署名；ERROR CLINIC；WORD OF THE WEEK；读者信为 **REPLACEMENT**（编辑示例信 + 英文披露逐字在版，gates 4/4）——非 addition，无真实来信；8 句 SENTENCES OF THE WEEK 逐句核验（见下）；VOL.8 预告带；footer + Page 7 of 8；TO-FILL 0 | 干净。 |
| P8 test | fix1 标题仍修好（§3 复核：标题 ink 右缘 1127.1，右注记起于 1165.2，间隙 38.1px；裁图目检间隙清晰）；测试 A–H（113–150）；答案钥匙按页排列 150/150（附录 150 条与 P8 文字层逐条比对 150/150 在）；Morozko 插图（见 §6 观察-5）；footer + Page 8 of 8；TO-FILL 0；最小字号 9.75pt | 干净。钥匙末行（150 题）baseline y=2145.0，图 y=2184.2–2384.2（本轮 SVG 实测），间隙 39.2px，无重叠。 |

逐项核对补充（跨页）：

- print/web 文字层：plain 与 -layout 均逐字节相同，57,251 B，8 页；TO-FILL 分面 P1 3 / P4 4 / P6 1，合计 8，与 gates 一致。
- .text.md 与 PDF 内容一致：8 个 `## Page N` 齐；P1 头条、P7 信 + 披露、P7 band 副题、P8 标题 + 注记、footer 逐字在 PDF 文字层；附录 `## Answers` 150 条（`N. key — note`）与 P8 文字层逐条比对 **150/150 在**；`Фото:` 0、`Картина:` 0、`Matching` 5、`Страница N` 8，均与 core 计数一致。
- 练习编号连续性：1–10 / 11–28 / 29–46 / 47–64 / 65–82 / 83–100 / 101–112 / 113–150，全 150 题无断号、无重号；级别徽章与页头一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2）。
- 日期/星期独立复核（`date -d`，Europe/Moscow）：2026-12-06 周日（德比日）、12-07 周一（刊首）、12-10 周四（三首映日）、12-12 周六（工作日）、12-13 周日；11-28 周六、11-29 周日、11-30 周一（16 轮）、12-04 周五、12-05 周六、12-17 周四、12-20 周日——全部与正文星期表述一致。
- 算术复核：«Зенит» 11 胜 1 平 4 负 = 16 场，11×3+1 = **34 分** ✓；图表 32+28+22+18 = **100%** ✓；Трусова 两银 = 13+13 = **26 分** ✓；范文 89 词（80–100 区间内）✓。
- 答案逐题复核：150 条 key 逐条对题面/原文/图表验算，除 §6 观察-1（ex 69，core 继承）外全部可从正文或图表导出；matching 五组（25–28、39–42、57–60、75–78、141–144）键与正文事实逐一对应。
- 8 张卡面逐张目检：P1–P8 整体干净、版式连贯，未见重叠、溢出、截断、错图、错字。

### P7 8 条引文手工核验（AST + 源码 + PDF 文字层三重）

gates.py 旧正则要求整句 «» 包裹，W50 ru 引文多为裸句，故该门曾空过；本轮按任务书要求手工核验为准（另 gates.py Patch A 补丁后亦报 8/8，见 §3）。

| # | 引文（P7） | 源页 | 源码出处（逐字子串） | 英文注释准确性 |
|---|---|---|---|---|
| 1 | «Зенит» — первый после 16 туров | 1 | content12.py:39 `«Зенит» — первый после 16 туров, 34 очка.`（引文截去尾句 `, 34 очка`） | "top of the league: 34 points" ✓（正文 34 分） |
| 2 | 10 декабря — день трёх премьер | 1 | P1 正文原句，全句命中 | "film, ice and the Grand Prix" ✓（Ёлки 13 + Щелкунчик + Гран-при） |
| 3 | Самый длинный каток — в Коломенском | 2 | P2 正文原句，全句命中 | "1.7 kilometres long" ✓ |
| 4 | «Ёлки 13» — тринадцатая часть главного новогоднего фильма страны | 3 | P3 正文原句，全句命中 | "already 16 years old" ✓（首部 2010 年） |
| 5 | Глушенков забил два гола | 4 | content34.py:118 `Максим Глушенков забил два гола.`（引文略去名字 Максим） | "brace against CSKA" ✓（дубль，4:1 胜 ЦСКА） |
| 6 | Играть можно только на PS5 и Xbox | 5 | content56.py:18 `Играть можно только на PS5 и Xbox Series X\|S: …`（引文截去 ` Series X\|S`）；PDF -layout 文字层亦全句命中 | "only on consoles" ✓ |
| 7 | GigaChat 4 сам планирует работу | 6 | P6 正文原句，全句命中 | "works on its own" ✓ |
| 8 | 12 декабря — обычный рабочий день | 2 | content12.py:165 `12 декабря — обычный рабочий день.` 全句命中 | "On Saturday, it's off to work" ✓（12 月 12 日为周六、工作日） |

核验方法：PDF plain 文字层因多栏穿插，4 条（#1、#5、#6、#8）未直接命中，改用 -layout 文字层 + 内容源码逐字比对——4 条在源码中均为逐字子串（#6 在 -layout 层亦直接命中）。8 条引文全部逐字出自所标源页正文，英文注释全部与正文事实相符，页签 8/8 正确。渲染检查：P7 引文区裁图目检（`p7-quotes-crop.png`）8 条 + 注释 + 页签清晰无重叠，距 VOL.8 预告带（max baseline 2372.67 < 2404）有空隙。3 条为截取式引用（#1 截尾句、#5 略名字、#6 截后缀），词序逐字、含义无损，属常规引用做法，记为 §6 观察-2，不算缺陷。

## §6 其他发现的问题

1. **observation** — ex 69（P5）答案无法从正文导出，core 继承：题面 `Какая песня была №1 в чарте «Яндекс Музыки»?`（key B «Зима в сердце»），但 P5 正文只列三首歌（«Новогодняя»、«Зима в сердце»、«Опять метель»），无任何排名表述；core P5 亦然（core 全文仅 1 处 "№1"，即该题本身）。本轮曾做一次公开搜索核查：未证实 «Зима в сердце» 在 2026 年 12 月初登顶 Яндекс Музыки（Apple Music 俄罗斯榜同期约第 90 位；Yandex 榜单数据不公开），故不能断言 key 错误，只能断言**无法从本期正文导出**。定性：core 层内容问题，fan-out 逐字忠实于 core；在本版内修正会造成与 core 的正文分歧（freeze diff 将报真 body-text change），须由 core 团队定夺（改题面或在正文补排名依据），并同步全部 11 个 fan-out 版。不阻塞本版定稿（理由见定稿结论）。
2. **observation** — P7 引文 #1/#5/#6 为截取式引用（见 §5 表）：在 "дословно"（逐字引用）标题下截去尾句/名字/后缀，词序逐字、含义无损，属常规引用做法，不算缺陷；若求全严谨可在 core 层加省略号，此处不改。
3. **observation** — boxtitle [BODY] OBSERVE `2026 ` +16.7px：与 core 完全相同（core +16.7px），core 继承，非 fan-out 缺陷。不 blocking。
4. **observation** — `check_edition_ru_A.sh` 打印的 `CHECK rc=0` 不可信：FAIL 在 `{ … } | tee` 子 shell 里丢失，脚本实际以 FAIL 退场时仍打印 rc=0（本轮日志：2 行同一 FAIL，`CHECK … rc=0`）。须数日志里的 FAIL 行（本轮 1 个唯一 FAIL = §3 假阳性）。工具 bug，非产品问题。
5. **observation** — P8 有 Morozko 插图，core P8 无图：版式差异（fan-out 加图），非内容变更；位置干净（钥匙末行 baseline y=2145.0，图顶 2184.2、图止于 2384.2，间隙 39.2px；edge scan 0/0），卡面目检无碰撞。不 blocking。
6. **observation** — gates.py P7 Patch A 在本轮校对进行中落盘（22:26）：本轮第一次 gates 跑仍为旧正则（P7 门报 `0 quotes` 空过），补丁后重跑报 8 quotes 全过；补丁 agent 已验产品 SHA 前后不变，本轮末尾亦复测三产物 SHA 与任务书一致。校对结论不依赖 gates 时序状态（P7 以手工核验为准）。

§6 合计：0 blocking、1 项 core 层转交（观察-1）、5 observation。

## 定稿结论

**定稿（零问题）。** round1 的 2 项 BLOCKING 均已修并独立验证通过（§2：横线 y=1880 三重验证 + boxtitle 24pt 框内 24.05px；occlusion 0 flags、boxtitle 0 DEFECT）；其余全部通过：gates 17/17（补丁后 P7 门 8/8）、freeze baseline 8/8、p8 CLEAN 150/150、print/web 文字层 8/8 一致、.text.md 与 PDF 一致、spill 0、edge 0/0、最小字号 9.75pt、ABSTRACT 与 registry 150 条齐、P7 读者信为 REPLACEMENT 且 band 副标题为俄语、8 引文手工核验 8/8、8 卡目检干净；§4-1（bad_removed=11）独立再裁决为判词器假阳性，不 blocking。

关于观察-1（ex 69）：它是 core 层的问题而非本版问题——本版逐字忠实于 core，改它等于制造与 core 的分歧；且公开来源无法证实 key 错误，只能证实正文未给依据。因此不列为本版 blocker，转交 core 团队定夺（若 core 改题，全周 11 版同步改）；不影响本版定稿。按仓库规则（proofread-until-zero + geometry audit zero flags），本版已满足入仓条件（TO-FILL 8 项按设计留空，12 月 7 日填，不属缺陷）。

下一步：按既定流程入仓（insert.py bundle/逐版，另行安排；本轮不 commit、不 push）。

---
独立校对声明：本轮为独立校对——全部数字均为本轮独立复跑/量测/目检所得（非转抄 fix2 记录）；fix2 记录仅作比对基准。未改动任何产品文件（本报告除外）；未 commit、未 push、未跑 lint --write、未碰推循环/stash/他人锁、未重渲染。工作目录：`hidden_files/w50/scratch-ru-en-round2-fix2/`（check 日志、diff/p8 JSON、freeze、edge、spill、量测脚本、裁图、缩略图）。
