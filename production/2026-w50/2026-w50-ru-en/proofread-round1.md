NOT final — 2 blocking defects (Legacy-2, Legacy-3, both P1, pre-existing A-group build defects)

# proofread-round1 — 2026-w50-ru-en (VOL.7, 刊期 2026-12-07–2026-12-13)

- 版：ru-en（target ru × native en），ru-fanout-A 新建版；本版此前无校对报告，本轮为首次独立校对（round1）。
- 校对时间：2026-12-05 18:5x–19:1x UTC（任务时间 13:53 EST = 18:53 UTC）。
- 校对对象：fix1 后重渲染的三产物（2026-12-05 16:23–16:31 UTC 渲染）。
- 方式：独立复跑——gates.py、freeze baseline/diff + adjudicator、p8 compare、occlusion audit、boxtitle check、spill sweep、pdftotext（print/web）、fitz 字号普查、.text.md 逐项比对、SVG/PNG 像素量测、8 张卡面逐张目检。未改动任何产品文件；未 commit、未 push、未跑 lint --write、未碰推循环/stash/锁、无重渲染（只读盘上产物）。

## §1 三产物实测 SHA / 大小 vs 任务书

| 产物 | 任务书大小 | 实测大小 | 任务书 SHA-256 | 实测 SHA-256 | 比对 |
|---|---|---|---|---|---|
| print PDF `Lucerna-VOL7-ru-en.pdf` | 20,549,567 B | 20,549,567 B | `f9dc6a87…2056ad` | `f9dc6a879f4c65f20fe5bdd1ae6b668abe0a0407f07add89afdca822322056ad` | ✓ 一致 |
| web PDF `Lucerna-VOL7-ru-en-web.pdf` | 2,837,713 B | 2,837,713 B | `637cb3fa…c1f8` | `637cb3fa90d51a6d717623e7758a9813a4c255af34fbb3bb907fd5e6d037c1f8` | ✓ 一致 |
| `.text.md` `2026-w50-ru-en.text.md` | 63,515 B | 63,515 B | `ff4d2cf8…8267` | `ff4d2cf87f0a83a905878fc8c94d641712273f88fe63bcf4950a100fec3e8267` | ✓ 一致 |

三产物 SHA 与大小与任务书逐项相符，未发现产物被替换或损坏；继续校对。另：WEEKLY-KIT.md 所载三产物 SHA/字节数与实测一致；文件 mtime 链与 fix1 时间线一致（content8.py 15:58 → svg 16:24–16:26 → cards 16:27–16:28 → print PDF 16:29 → web PDF 16:31 → text.md 16:33 → FIX1-LOG.md 16:42）。

## §2 门禁结果（独立复跑，逐项数字）

### gates.py（版内，独立复跑）：17/17 PASS，rc=0

| 门 | 结果 | 数字 |
|---|---|---|
| P1 VOL.7 + week dates | PASS | top strip |
| P1 subtitle topics | PASS | masthead y=330 |
| footer+page line 8/8 | PASS | VOL.7 RU footer + page line 全 8 页 |
| no older edition label residue | PASS | 无 VOL.6/5/4 |
| TO-FILL count == 8 | PASS | count=8（分面：P1 3、P4 4、P6 1；均为预期占位） |
| P1 masthead lines fit 1820 | PASS | {330: 113.1, 372: 62.4} |
| P1 top-strip gap >= 40px | PASS | PIL gap = 143.2px |
| same-baseline ink collisions = 0 | PASS | 0 collisions（fix1 修的 P8 重叠已清） |
| page-frame ink crossings = 0 | PASS | 0 crossings；min margins L/R/T/B = [47.0, 18.2, 35.0, 31.0] |
| P6 chart-label coverage <30% | PASS | [('32%', 0.0), ('28%', 0.0), ('22%', 0.0), ('18%', 0.0)] |
| gloss items enumerated | PASS | {2: 5, 3: 5, 4: 3, 5: 5, 6: 3} total 21 |
| gloss headwords survive in render | PASS | 0 missing |
| P7 quotes 2x + page tag + note on P7 | PASS（空过，见 §6 观察-1） | 0 quotes（正则未命中；本轮已独立核验 8/8，见 §5 P7） |
| readers corner disclosure | PASS | 4/4 子项 True（信逐字、披露逐字、VOL.8、ПИСЬМА ЧИТАТЕЛЕЙ） |
| images embedded + credits 4/4 | PASS | P1 红场、P2 溜冰场、P4 1912 足球、P7 普希金 + 署名全在 |
| P7 quotes clear of preview box | PASS | max quote-region baseline 2372.67 < 2404 |
| P1 headline <= 56 non-space chars | PASS | 48 chars |

### check_edition_ru_A.sh §1–§10（读日志 + 逐项独立重跑，见下）

| 节 | 结果 | 数字（独立复跑核实） |
|---|---|---|
| §1 text.md export | PASS | 63,515 B，284 blocks（44 个 `##`），8 pages，answers 1–150 齐；`Фото:` 0=0、`Картина:` 0=0、match label `Matching` 5=5、`Страница N` refs 8=8（与 core 一致） |
| §2 freeze baseline | PASS | 8/8 SVGs byte-identical；core SVGs 未被改动（复跑尾行确认 p8 OK + 8 文件 re-hash） |
| §3 freeze diff adjudication | **FAIL** | removed=668 added=328，**bad_removed=11** bad_added=0（复跑一致；裁决见 §4-1：假阳性） |
| §4 p8 compare | PASS | **CLEAN 150/150**，missing=[] extra=[] keydiff=[]（复跑一致） |
| §5 occlusion audit | **FAIL** | selftest OK；**1 flag** [LINEX] P1 `from the same city.`（复跑一致；裁决见 §4-2） |
| §6 boxtitle check | **FAIL** | 66 titles，739 body lines，**1 DEFECT**（P1 `IN THE NEWS` +22.8px）+ 1 OBSERVE（复跑一致；裁决见 §4-3） |
| §7 print/web text layer | PASS | print=web=**57,252 B**，plain 与 -layout 均逐字节相同（本轮独立 pdftotext + cmp 确认）；TO-FILL 8 |
| §8 P8 min font | PASS | P8 min=**9.75pt** max=34.5pt spans=995；8 页 max text y 均为 1971.4pt（本轮 fitz 独立普查一致） |
| §9 pdf edge scan | PASS | 8 pages，**0 TOUCH，0 NEAR**（min right 44.6pt，P1） |
| §10 hashes | PASS | 与 §1 表一致 |

### spill sweep（独立重跑，`tools/spill_sweep.py`）

**0 SPILL / 200 OBSERVE，rc=0**（35 boxes，200 candidates 全为 OBSERVE；复跑与 fix1 JSON 一致）。200 个 OBSERVE 均为邻近命中（下一节标题、照片署名、gloss 行、邻框标题等），无一为真 spill；108 个负距离项为 ABOVE 类 signed distance（文本位于框顶之上，非溢出）。

### 注册表 / ABSTRACT

- Registry：run 日志 TOTAL **150**（A2 46 / B1 79 / B2 25；按页 10/18/18/18/18/18/12/38；类型 Sentence completion 54 / Multiple choice 55 / Matching 20 / Sentence building 12 / Rewrite 4 / Paraphrase 4 / writing 1；model essay 89 words）。P8 compare core 150 = edition 150 旁证。
- ABSTRACT.txt：266 B，内容为英文摘要（德比、12 月 10 日三首映、溜冰场/集市、GTA VI 与 AI agents；A2–B2；150 exercises；English-speaking learners），与本期内容一致。

## §3 fix1 核实结果

fix1 改动唯一一行 `content8.py:116`，盘上源码确为 B 式（俄语从句 + U+3000 已删，117 行右注记未动）：

```python
p.text(MX, 1302, "ОТВЕТЫ — ANSWER KEY — ARRANGED BY PAGE; FIND THE EXERCISE NUMBER", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Each answer comes with a one-line note in English　✓ marks the writing task", 19.5, "sans", False, GREY, anchor="end")
```

独立量测（p8-test.svg，svglib PIL ink bbox）：

- 标题分两 run：`ОТВЕТЫ` ink [88.0, 1284.0, 190.0, 1302.0]；`— ANSWER KEY — ARRANGED BY PAGE; FIND THE EXERCISE NUMBER` ink [196.1, 1284.0, 1127.1, 1307.0]。标题总宽 88.0 → 1127.1 = **1039.1px**（FIX1-LOG 称 1038.6px，0.5px 为量测口径差）。
- 右注记首 run `Each answer comes with a one-line note in English` ink 起于 **1165.2**。标题右缘 1127.1 → 注记左缘 1165.2，**ink 间隙 38.1px**（FIX1-LOG 称 advance 间隙 41.8px，注记起于 1168.4；口径差，结论一致）。
- 结论：重叠已修，间隙 38–42px ≫ 3px 阈值；gates 碰撞 0 旁证。P8 卡全分辨率裁图目检：标题与右注记间隙清晰、无接触。**fix1 核实通过。**
- P8 keys flow 起于固定 y=1328，未受标题改动影响；P1 文件未动（content12.py mtime 11:22，早于 fix1）。

FIX1-LOG.md / WORK-LOG.md 与盘上产物核对：渲染时间线、gates 17/17、check 各节数字、§10 三 SHA、spill 0/200、registry 150 均与盘上产物及本轮复跑一致；ru-es/ru-fr 的同类遗留描述与本版无关，不影响本版结论。仅一处笔误（观察，非产品问题）：FIX1-LOG 称 margins "47.0/18.2/35.0/32.0"，实测 B margin 为 **31.0**（gates 复跑），32.0 应为转录笔误。

## §4 遗留项逐项裁决

### 4-1 §3 diff adjudication：bad_removed=11 —— 假阳性，NOT blocking

- 现象：freeze diff 判词器报 11 个 BAD-REMOVED（`141. b — `、`142. a — `、`143. d — `、`144. c — `、`25. b — `、`28. a — `、`41. a — «`、`75. b — `、`76. d — `、`77. a — `、`78. c — `），§3 FAIL。
- 证据（独立核验，非只信定性）：
  - `adjudicate_diff_A.py:27`：`KEY_PREFIX = re.compile(r"^\d+\.\s[A-Z]\s—\s?")`——只认大写选项字母，判词器的 wrap-split 豁免规则对小写 a/b/c/d 不生效。
  - 元素级核对：core P8 确有独立元素 `'25. b — '`（x=88.0, y=2078.2）与 `'141. b — '`（x=1439.5, y=2091.0）——core 在选项字母后断行；edition P8 无独立碎片元素，对应位置为 `'25. b — Gorky Park b'` 与 `'141. b — derby b'`——edition 把首词留在同一行。11 个碎片在 edition 的 joined 文本中全部存在（含后续词）。
  - p8 compare（独立重跑）：**CLEAN 150/150**，missing=[]、extra=[]、keydiff=[]——150 条钥匙与 core 逐字节相同；若真丢内容，key 必不同。
  - bad_added=0：无新增可疑内容。
- 裁决：**NOT blocking（假阳性）**。理由：内容零丢失，差异仅为断行位置不同 + 判词器正则漏小写。修的是共享工具（`KEY_PREFIX` → `[A-Za-z]`），不是本版产品；建议工具修好后重跑 §3 确认转绿，但不阻塞本版定稿。

### 4-2 §5 occlusion LINEX 1（P1 `from the same city.`）—— 真缺陷，BLOCKING

- 现象：occlusion audit 1 flag：`[LINEX] p1-pervaya.svg 'from the same city.' — later line box [87.4, 1855.4, 1862.6, 1856.6] crosses ink`。横线 y=1856 贯穿整页宽，P1 headline gloss 行 `from the same city.`（baseline y=1869.95）正在其下。
- 证据（独立像素量测，cards/p1-pervaya.png 全分辨率）：
  - SVG ink bbox：gloss 行 ink 顶 y=1855.9，线框底 y=1856.6——float 口径重叠 0.7px。
  - PNG 像素：横线为浅色线（亮度 226），占 y=1855–1856 两行；gloss 行实色 ink 自 y=1857 起；`f` 升部顶端的抗锯齿边缘在 y=1856 行呈亮度 170（同行无字处线为 226）。即：线与字**零间隙相接**，实色 ink 无重叠行，但升部尖端已触到线底。
  - 目检 P1 卡：横线紧贴 gloss 行升部上方通过，无可见空隙；文字本身完整可读，无字母被横穿。
- 裁决：**BLOCKING**。理由：(a) 仓库规则（weekly-git AGENTS.md）要求入仓版 geometry-overlap audit **zero flags**，本版为 1 flag——门禁未清，不能以“肉眼可读”豁免；(b) 零间隙本身就是真版式缺陷——线被放在了容不下它的缝里（headline 末行 baseline 1844.3 与 gloss 升部之间只剩约 11px），设计意图（线与文分隔）未达成；(c) fix1 方亦未将其视为可接受状态，留待 fix2 做 layout surgery。修法小（线下移数 px 或 gloss 行上移/重排），修后重跑 occlusion audit 至 0 flags 即可。

### 4-3 §6 boxtitle DEFECT 1（P1 `IN THE NEWS` 超框 +22.8px）—— 真缺陷，BLOCKING

- 现象：boxtitle check：`P1 [TITLE] DEFECT over=+22.8px (right) core=-22.0 | regression vs core | 'IN THE NEWS'`。源头 `content12.py:68` 双语框标题 `О ЧЁМ ПИШУТ　IN THE NEWS`（27pt bold）。
- 证据（独立量测）：
  - SVG：`IN THE NEWS` run ink [1687.8, 609.0, **1884.8**, 629.0]；cream 框 rect x=1439.5 w=422.5 → 右缘 **1862.0**。溢出 1884.8 − 1862.0 = **+22.8px**（与工具一致）。
  - PNG 像素：cream→white 交界在 x=**1862**（y=600 行亮度 238→250）；标题 ink 最右 x=**1881**（y 600–635 行）。像素口径溢出约 19px，与 SVG 口径 22.8px 一致（末字母抗锯齿差）。
  - 目检 P1 卡：标题尾部 `IN THE NEWS` 的末段明显探出 cream 框右缘、落在白底上，读者可见。
  - 回归性：core 同标题 −22.0px（框内留空 22px），本版 +22.8px——fan-out 加英文所致的回归，非 core 继承。
- 裁决：**BLOCKING**。理由：读者可见的溢出（约 5mm 文本在框外白底上），工具定级 DEFECT，且为对 core 的回归。修法：缩短标题 / 换窄字 / 加宽框（内容决定，fix1 未做，留 fix2）。

### 4-4 FIX1-LOG.md / WORK-LOG.md 与盘上产物一致性 —— 一致，NOT blocking

- 现象：须核对 fix1 两份记录与盘上产物是否一致。
- 证据：§1 三 SHA/大小逐项相符；§2 全部复跑数字与两份记录一致（gates 17/17、§1–§10、spill 0/200、registry 150、P8 CLEAN 150/150、P1 top-strip 间隙 143.2px、margins 除 B 项笔误外一致）；§3 标题量测复核通过（1039.1px vs 记录 1038.6px、间隙 38.1px ink vs 记录 41.8px advance，口径差）；文件 mtime 链与记录时间线一致；WORK-LOG 中 ru-es/ru-fr 的同类遗留（同 LINEX 框、同类 boxtitle、同 bad_removed=11）与本版三项一一对应，确为 A 组系统性问题，非本版独有。
- 裁决：**NOT blocking**。记录真实可信；唯一出入为 §3 所述 margins B 项转录笔误（31.0 vs 32.0），不影响任何结论。

## §5 逐页核对结果

| 页 | 核对内容 | 结果 |
|---|---|---|
| P1 pervaya | top strip VOL.7 + 日期 7–13 ДЕКАБРЯ 2026；masthead；头条 48 字；红场图 + 署名；QUIZ 框；footer + Page 1 of 8；文字层 TO-FILL 3 | 除 §4-2、§4-3 两处 blocking 外干净。TO-FILL 3 处为预期占位（天气、17 轮赛果表，12 月 7 日填）。masthead 副题 ФУТБОЛ/КИНО/ЗИМА 齐。 |
| P2 zhizn | 溜冰场图 + 署名；4 词框（каток/ярмарка/подарок/сеанс，gloss 两行内，无 fr 版 `souvenirs` 式溢出）；练习 A–D（11–28）；footer + Page 2 of 8；文字层 TO-FILL 0 | 干净。词框底缘无溢出（spill 0 旁证）。 |
| P3 kultura | 文化版；两 cream 框；练习 A–D（29–46，含 matching 39–42）；footer + Page 3 of 8；TO-FILL 0 | 干净。 |
| P4 sport | 1912 足球图 + 署名；16/17 轮赛表；练习 A–D（47–64）；footer + Page 4 of 8；TO-FILL 4 | 干净。TO-FILL 4 处为预期占位（17 轮赛果/比分，12 月 7 日填）。 |
| P5 molodezh | GTA VI / AI agents；三 cream 框；练习 A–D（65–82，含 matching 75–78）；无图（by design）；footer + Page 5 of 8；TO-FILL 0 | 干净。 |
| P6 razbor | 日历条 7–13（12 绿、13 黄）；图表 32/28/22/18% 标签零遮盖（gates 0.0%）；练习 A–C（83–100）；footer + Page 6 of 8；TO-FILL 1 | 干净。TO-FILL 1 处为预期占位（节日结果，12 月 7 日填）。 |
| P7 yazyk | band 副标题 `Три уровня, три темы`（俄语 ✓，SVG + 卡面双重确认）；A2/B1/B2 三栏；普希金图 + 署名；ERROR CLINIC；WORD OF THE WEEK；读者信为 **REPLACEMENT**（编辑示例信 + 英文披露逐字在版，gates 4/4）——非 addition，无真实来信；8 句 SENTENCES OF THE WEEK 逐句核验：源页 + P7 译文 + (Страница N) 全部 8/8 在；VOL.8 预告带；footer + Page 7 of 8；TO-FILL 0 | 干净。 |
| P8 test | fix1 标题已修（§3）；测试 A–H（113–150）；答案钥匙按页排列 150/150（附录 150 条与 P8 文字层逐条比对 150/150 在）；Morozko 插图（见 §6 观察-4）；footer + Page 8 of 8；TO-FILL 0；最小字号 9.75pt | 除标题已修外干净。钥匙列 4 末行 y=2116.8，图 y=2184.2–2384.2，间隙 67.4px，无重叠。 |

逐项核对补充（跨页）：

- print/web 文字层：plain 与 -layout 均逐字节相同，57,252 B，8 页；TO-FILL 分面 P1 3 / P4 4 / P6 1，合计 8，与 gates 一致。
- .text.md 与 PDF 内容一致：8 个 `## Page N` 齐；P1 头条、P7 信 + 披露、P7 band 副题、P8 标题 + 注记、footer 逐字在 PDF 文字层；附录 `## Answers` 150 条（`N. key — note`）与 P8 文字层逐条比对 **150/150 在**；`Фото:` 0、`Картина:` 0、`Matching` 5、`Страница N` 8，均与 core 计数一致。
- P8 150/150：p8 compare CLEAN（独立重跑），钥匙与 core 逐字节相同；最小字号 9.75pt（≥ 9.75 门）。
- 8 张卡面逐张目检：P1–P8 整体干净、版式连贯；除 P1 两处 blocking（§4-2、§4-3）外未见重叠、溢出、截断、错图、错字。

## §6 其他发现的问题

1. **observation** — gates.py `P7 quotes 2x` 门空过：正则要求引文紧接 `»` 后即结束（`\("«([^»]+)»", …`），但 8 句引文中 6 句在 `»` 后还有文字，故匹配 0 句、检查空过 PASS。产品本身无问题（§5 P7 已独立核验 8/8）。建议工具修正则，非产品缺陷。
2. **observation** — `check_edition_ru_A.sh` 打印的 `CHECK rc=0` 不可信：FAIL 在 `{ … } | tee` 子 shell 里丢失，脚本实际以 FAIL 退场时仍打印 rc=0。须数日志里的 FAIL 行（本轮 3 个 FAIL = §3/§5/§6）。工具 bug，非产品问题。
3. **observation** — boxtitle [BODY] OBSERVE `2026 ` +16.7px：与 core 完全相同（core +16.7px），core 继承，非 fan-out 缺陷。不 blocking。
4. **observation** — P8 有 Morozko 插图，core P8 无图：版式差异（fan-out 加图），非内容变更；位置干净（钥匙止于 y=2116.8，图止于 2384.2，edge scan 0/0），卡面目检无碰撞。不 blocking。
5. **observation** — FIX1-LOG margins 转录笔误：B margin 实测 31.0，记录作 32.0（§3）。记录笔误，不影响结论。

§6 合计：0 blocking、0 minor、5 observation。

## 定稿结论

**NOT final。** Blocking 缺陷 2 项，均为 P1 上 fix1 前已存在的 A 组 build 缺陷：

1. **Legacy-2（§4-2）**：P1 横线与 gloss 行 `from the same city.` 零间隙相接，occlusion audit 1 flag——须修后重跑 audit 至 0 flags。
2. **Legacy-3（§4-3）**：P1 框标题 `IN THE NEWS` 超出 cream 框右缘 +22.8px，读者可见溢出、对 core 回归——须缩短标题/换窄字/加宽框。

其余全部通过：gates 17/17、fix1 标题修复核实通过、P8 150/150、print/web 文字层 8/8 一致、.text.md 与 PDF 一致、spill 0、edge 0/0、最小字号 9.75pt、ABSTRACT 与 registry 150 条齐、P7 读者信为 REPLACEMENT 且 band 副标题为俄语、8 卡目检除上述两处外干净；§4-1（bad_removed=11）裁决为判词器假阳性，不 blocking。

下一步：fix2 修上述 2 项（均在 P1，content12.py：横线/gloss 间距、框标题宽度），重渲染后重跑全部门禁至 occlusion 0 flags + boxtitle 0 DEFECT，并修 adjudicator `KEY_PREFIX`（`[A-Z]` → `[A-Za-z]`）使 §3 转绿；然后 round2 复核。按仓库规则（proofread-until-zero + geometry audit zero flags），本版在 fix2 之前不得入仓。

---
独立校对声明：本轮为独立校对——全部数字均为本轮独立复跑/量测/目检所得（非转抄 fix1 记录）；fix1 记录仅作比对基准。未改动任何产品文件（本报告除外）；未 commit、未 push、未跑 lint --write、未碰推循环/stash/他人锁、未重渲染。
