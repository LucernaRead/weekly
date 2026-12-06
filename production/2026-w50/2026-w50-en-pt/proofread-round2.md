# 校对报告 — 2026-w50-en-pt（第 2 轮）

**校对员：** 独立第 2 轮校对（同步 + 重渲染后全量重校）
**日期：** 2026-12-05（13:46–15:30 UTC）
**对象：** `2026-w50-en-pt`（目标语英语，读者母语葡萄牙语），VOL.7，8 页，150 题
**依据：** SOP §8 全量校对；round1 报告（2026-12-01）+ FIX-SCOPE.md + CHECK-NOTES.md + SYNC-LOG.md（2026-12-05）+ core-en proofread-round7（2026-12-02）；本轮结论全部独立复核得出，未抄范围界定
**门禁日志：** `hidden_files/w50/scratch-en-pt-round2/gates/`

## 结论：定稿（本轮全量校对）

**一整轮零内容缺陷。** round1 唯一缺陷 F1（P8 Q126 双正确答案）已经不存在，本轮七层逐层复核全过；未发现任何新缺陷。机械门禁全部通过（见下），8 页卡面逐张目检干净。

**仍待填数（预期占位，非缺陷）：** T1–T4 4/4 仍在，截至本轮当日（2026-12-05）四项结果均未产生，待填状态正确。填数轮须在结果产生后逐项填入并按 SOP 重新校对，方可印刷——填数后复校不属于本轮定稿范围。

**新增观察 1 项（O4，非缺陷，不阻塞）：** WEEKLY-KIT.md 的 Deliverables 与 Core fingerprint 两节仍记同步前（fix5）产物 SHA/尺寸，与当前在盘产物不符；KIT 末尾 Sync 一节已记正确值。只须协调员更新 KIT 文字，不影响产品、不需重渲。

---

## 问题清单

**无内容缺陷。本轮问题清单为空。**

### F1 — P8 Q126（round1 缺陷，本轮确认已不存在，不列入问题）

- **原缺陷：** 题干 `"The energy bill rises by... A. 26% · B. £443 · C. £100"`，键 B；A（26%）与 B（£443）对同一张典型账单同时正确。
- **修法（core-en fix6，本版已同步）：** 题干改为 `"The energy bill rises by how much money... A. 26% · B. £443 · C. £100"`，键仍 B。
- **本轮七层逐层复核（全部独立重跑，与 FIX-SCOPE 一致）：**

| 层 | 位置 | 结果 |
|---|---|---|
| 源码（本版） | `content8.py:52` | 新题干在位，键 B，葡语 gloss `a conta sobe £443` 保留 |
| 源码（core 对照） | `core-en/content8.py:52` | 同题干、同键 B，gloss 英文 `the bill rises by £443` |
| 旧题干残留 | 两版 `content8.py` | `grep -c "rises by\.\.\."` 均为 0 |
| SVG | `svg/p8-test.svg` | 新题干 1 处，旧题干 0 处 |
| `.text.md` | `:959` / `:1285` | 新题干 EXERCISE 行；答案 `126. [B1] Escolha múltipla — B (a conta sobe £443)` |
| 印刷 PDF 文字层 | P8（pdftotext） | 新题干 1 处，旧题干 0 处；答案区 `126. B (a conta sobe £443)` 在位 |
| 网页 PDF 文字层 | P8（pdftotext） | 新题干 1 处，旧题干 0 处 |
| 卡面目视 | `cards/p8-test.png` | Q126 新题干肉眼可见：`The energy bill rises by how much money... A. 26% · B. £443 · C. £100` |

- **未误伤邻题：** P6 Q83（`content56.py:126`，`"The bill rises by... A. £100 · B. £443 · C. £274"`，键 B）原样未动；P6 正文（`content56.py:102`，`rises by 26% — from £1,723 a year to £2,166 a year. That is £443 more`）原样未动。
- **事实前提本轮新鲜核实（2026-12-05 当日公开来源）：** Ofgem 官方新闻稿（2026-11-25 公布，`https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027`）及多源一致确认：2027-01-01–03-31，典型 Direct Debit 双燃料年账单 £1,723 → £2,166，+26%，+£443。26% 与 £443 同时正确的前提成立；新题干 "how much money" 使 B 为唯一正确答案。

### Q83 独立复议（本轮主动复查，非 round1 遗留，结论：非缺陷）

- **疑点：** P6 Q83 `"The bill rises by... A. £100 · B. £443 · C. £274"`，键 B；图表中另有一行 `Real winter bill rise: £274 for the median household in bands A–D`——£274 也是一个真实的涨幅数字，是否构成与 F1 同类的双正确答案？
- **裁定：非缺陷。** 与 F1 的本质区别：F1 的 26% 与 £443 是**同一张典型账单的同一涨幅**的两种单位表达，题干不限定单位即双正确；Q83 的 £443 与 £274 指代**不同对象**——£443 是图表首行 energy bill（Q82 已确立的 "the energy bill"，£2,166 典型账单）的涨幅，£274 则自带限定语 "for the median household in bands A–D"（A–D 段中位家庭的实际冬季账单涨幅）。题干 "The bill" 指代 Q82/图表首行的 energy bill，唯一对应 £443；£274 是合法干扰项（考学习者是否区分 headline cap 涨幅与分组实际涨幅），不是第二正确答案。£100 同理为政府补贴额。round1 与 FIX-SCOPE 的同一裁定成立，本轮独立复议维持。
- **佐证：** Nesta 口径（round1 已验）：A–D 段中位家庭今冬实际账单涨 £274，扣 £100 补贴后仍差 £174——£274 确为涨幅，但对象是中位家庭，不是题干的 the bill。

---

## 已知非缺陷 / 预期占位（本轮逐项复核，全部仍在、状态正确）

- **T1–T4 待填数（4/4 仍在，非缺陷）：** `.text.md` 中 ``–`` 各 1 处；`"TO BE FILLED"` 在 `.text.md`、print、web 文字层中各 4 处，SVG 中共 4 处（p1-front ×2、p4-sport ×1、p5-youth ×1）。本轮当日（2026-12-05）新鲜核实：SPOTY 主短名单仍未公布（12-07 揭晓；已公布的是另一奖项 World Sport Star 短名单，不得混淆）、Strictly Musicals Week 今晚（12-05）播出、结果明晚（12-06）揭晓、半决赛 12-12、I'm a Celebrity 决赛 12-07、英超 Matchweek 15 比赛 12-12–14——四项结果均未产生，待填正确。

| # | 位置 | 占位内容 | 结果产生时间 |
|---|---|---|---|
| T1 | P1 SPOTY | `THE WINNER — TO BE FILLED IN` | 短名单 12-07、冠军 12-13 |
| T2 | P5 Strictly | `SEMI-FINAL LIST — TO BE FILLED IN` | Musicals Week 结果 12-06 晚 |
| T3 | P1 I'm a Celebrity | `THE JUNGLE — TO BE FILLED IN` | 决赛 12-07（ITV 未确认） |
| T4 | P4 英超 | `MATCHWEEK 15 — TO BE FILLED IN` | 比赛 12-12–14 |

- **S1 — P1 IN BRIEF "Palace. (p. 5)" +10.4px 超出框底（已知非缺陷，core 继承）：** 本轮 `spill_sweep.py` 独立重跑：34 框、152 候选，恰好 1 处 SPILL（框底 y=2290.0，该行 y=2300.4，+10.40px），与 core-en round7 O7 同值；SVG 中该行本版与 core 各 1 处。卡面目视：该行在 IN BRIEF 框底边缘、可读、无重叠。不修（填数轮跟进）。

---

## 观察（非缺陷，不阻塞）

- **O1 — P8 G 对话 Q146：** 仍在（`content8.py:123` 对话原文；答案 `146. [A2] Diálogo — Monday`，`.text.md:1325`）。答案 "Monday" 被下一行 "— Monday, December 21." 回显，属 core 对话设计软冗余，不修。
- **O2 — P5 "more than 5,000 fans in every session"：** 仍在（`content56.py:17` 正文 + `:78` 图注；`.text.md:555`、`:633`）。PDC 口径 36 场共约 180,000 人次（场均 5,000），无法证伪，不修。
- **O3 — core 既有写法 5 处（与 W49 一致，原样继承）：** P8 Q149 "tomorrow"（`content8.py:119`）；Q62/Q133 空格折行（`.text.md:1157` / `:1299`）；P2 "B WILL" 桥接断行（`content12.py:254`，`e.head("B　WILL", 25, gap=11)` 全角空格分隔符）；P3–P7 下栏留白；P4 "France take" 标题现在时（`content34.py:103` / `.text.md:447`）。均复核仍在，不修。
- **O4 — WEEKLY-KIT.md 两节记录过期（本轮新发现，观察项，不阻塞）：** Deliverables 一节（第 15/17/20 行）仍记同步前产物：print `f69020cc…`、16,982,261 B；web `930a3db7…`、1,751,328 B；`.text.md` `3bff05ef…`、54,078 B。Core fingerprint 一节（第 6/27–31 行）仍记 core fix5：print `d7ae494e…`、16,972,595 B；web `70fe3ccc…`；text `e253ba97…`、53,052 B。当前实测：本版 print `3bb5df73…`、16,982,278 B，web `e32749d6…`、1,751,356 B，`.text.md` `54e1afd2…`、54,093 B；core print `5ec73ee0…`、16,972,612 B，web `6206b79a…`、1,741,683 B，text `c3344bab…`、53,067 B（core 变化恰为 fix6 一行题干所致：text +15 B = "how much money" 15 字符）。KIT 末尾 Sync 一节已记本版正确值。**修法：** 协调员更新 KIT 上述两节文字即可；无产品影响，不需重渲、不触发重校。`insert.py` 按实测文件量 pdfBytes/pdfSha256，不取 KIT 值，故无入仓风险。

---

## 核实记录

### 1. 成品 SHA（与 SYNC-LOG 一致；round1 报告的 SHA 表已过期）

| 成品 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| print `The-Lucerna-VOL7-en-pt.pdf` | `3bb5df7396139befb429818227433ce19fb234d4a32db506078bf7ed4bcce075` | 16,982,278 B | 8 |
| web `The-Lucerna-VOL7-en-pt.web.pdf` | `e32749d693c19419c0f935abbe3e8fcd61200e3bf6ba08f077053c4cc3c44c11` | 1,751,356 B | 8 |
| `.text.md` | `54e1afd2df9f21beac51ccb6d70ec7da1fb41f70a7f86d825dd1c642c909ad9d` | 54,093 B | 1,333 行 |

`ABSTRACT.txt`（葡语单行，324 B，无 ASCII 双引号，真实话题 SPOTY/Strictly/圣诞冠军/法国–南非/冬季账单，A2–B2，150 题，答案 p.8）核实无误。源码中无 TODO/FIXME/XXX/Lorem/TBD 残留。

### 2. 机械门禁（独立重跑，日志见 `hidden_files/w50/scratch-en-pt-round2/gates/`）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（core-en 自复现） | **8/8 SVG 逐字节一致**，exit 0；core shipped SVG 未变（前后双重哈希）。注：core p8 哈希已由 fix6 改为 `756ec0cd…`（round1 时为 `9eb46649…`），基线复现的是新 core，8/8 仍过 |
| `freeze.py diff`（core vs 本版） | 新增 CJK 9（全为 U+3000，每页 1 个，p1 为 2 个）、新增拉丁串 268，与 KIT 一致；无正文删减 |
| `tools/p8.py compare`（core vs 本版 P8） | **EXTRA_ONLY**；missing=[]，extra=[95]，keydiff=[150]，与 KIT 一致（Q95 注释为印刷缩短；Q150 答案键已翻译） |
| `tools/p8.py extract`（本版 P8） | noted set **75/150**，与 KIT 一致 |
| `tools/occlusion_audit.py` | 自测通过（6 类植入全触发、干净对照静默）；**0 flags**；core 0 flags；NEW vs core 0 |
| `tools/boxtitle_check.py` | 20 标题、191 正文行；**0 DEFECT、0 OBSERVE、0 边缘** |
| `tools/spill_sweep.py` | 34 框、152 候选；**1 SPILL**（即上述已知 S1）；151 OBSERVE；exit 1 为工具的"发现 spill"码，非运行失败 |

### 3. 文字层对照（`.text.md` vs PDF 文字层）与题号/键核对

- print 与 web 的 `pdftotext` 输出**逐字节一致**（各 48,553 B，8 页）；web PDF 文字层非空，符合入仓文字层门。
- Answers 附录：`.text.md` 第 1033 行起恰 150 条，1–150 连续、无缺无重；与 `registry.json`（150 条，n 1–150 连续）逐条比对**0 不符**（键、注释、级别、题型四项全对）；print P8 答案区经空白归一化搜索，150 个键**0 缺失**。
- 每页题数（registry）：P1 10 / P2 17 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 39 = 150，与 core 一致。
- 150 题键逐题重推：全部 150 题的题干、选项、原文、图表逐题干核对无误（除 F1 已修外无双正确、无错键）。抽查重推要点：P1 Q1–Q10、P2 Q11–Q27（含 D 组匹配映射 c/a/b/d）、P3 Q28–Q45（含 Q44 "opened on November 21"）、P4 Q46–Q63（含 C 组 b/d/c/a、D 组比分）、P5 Q64–Q81（含 C 组 c/b/d/a）、P6 Q82–Q99（含练习账单 80+63=143/月、£1,716/年、+26%≈£37/月→£180/月，算术一致）、P7 Q100–Q111（8 个 drill 词各用一次：vote/charts/starts/shortlist/was/would/whether/streams）、P8 Q112–Q150（含 A 组 cloze 时态、F 组 c/d/b/a、G 组对话、H 写作）。
- 金句 8/8 在 print 文字层中逐字出现（片段搜索：各 ×2，No.7 "A school that reads together learns together." ×3；直接整句计数偏低是 pdftotext 栏位交错假象，已用片段搜索解决，与 round1 结论一致）。
- H 写作范文 97 词（字母数字 token；原始切分计 99，因两个独立 em-dash 计为 token），在 80–100 词要求内。

### 4. 逐页目视（8 张卡片，1950×2700 PNG）

P1–P8 全部干净：无溢出、无重叠、无页脚侵入、无截断（除已知 S1）。逐页备注：P1 TO-FILL 盒 T1/T3 在位，IN BRIEF "Palace. (p. 5)" 行在框底边缘、可读；P2 SAY IT 条带 "=..." 行位于奶油框下沿（spill sweep 的 OBSERVE，属条带设计，可读）；P3 Q42 箭头换行正常；P4 TO-FILL 盒 T4 与 MATCHWEEK 15 赛程盒在位；P5 TO-FILL 盒 T2 在位，Q78/Q79 箭头换行正常；P6 图表、练习账单、全部 18 题在位；P7 金句 8 条附页码出处、drills 词表、ERROR CLINIC、READERS' CORNER、NEXT WEEK VOL.8 在位，drills 引言尾词 "streams." 跨栏接续属正常流式排版；P8 Q126 新题干肉眼可见，答案区密集但 11.25pt 可读，页脚 "Página N de 8" 8 页全部正确。

### 5. 日期星期（全部以 `date -d` 核实，Europe/London）

2026-11-06 Fri、11-21 Sat、11-23 Mon、11-24 Tue、11-25 Wed、11-27 Fri、11-28 Sat、11-29 Sun、11-30 Mon、12-01 Tue、12-05 Sat、12-06 Sun、12-07 Mon、12-11 Fri、12-12 Sat、12-13 Sun、12-14 Mon、12-18 Fri、12-19 Sat、12-21 Mon、12-23 Wed、12-24 Thu、12-25 Fri、2027-01-01 Fri、01-03 Sun、01-04 Mon、01-05 Tue、01-06 Wed。刊内所有星期表述均正确（含：SPOTY 12-13 周日、短名单 12-07 周一、半决赛 12-12 周六、2nd Class 12-18 周五、1st Class 12-21 周一、学校返校 01-04 周一/01-05 周二/01-06 周三、飞镖决赛 01-03 周日）。

### 6. 事实核实（2026-12-05 公开来源新鲜核实；round1 的 2026-12-01 核实未发现过期项）

- **Ofgem（F1 前提 + P6 全页）：** 官方新闻稿 2026-11-25 公布，cap +26%，2027-01-01 至 03-31，典型 Direct Debit 双燃料 £1,723 → £2,166/年（+£443）；"约 2,000 万户在 standard variable tariff"为 Ofgem 原话；£443 ≈ £37/月亦有多源确认。P6 正文、图表、Q82–Q84、练习账单全部一致。
- **SPOTY：** 主短名单截至 2026-12-02 核查时仍未公布、12-07 揭晓； show 12-13 周日 17:45 Salford，BBC One + iPlayer；9 奖中 5 项公众投票；新增 BBC 年度男足球员奖，5 名候选 Bellingham / Kane / Mbappé / Rodri / Yamal，投票 2026-11-27 周五 9am 截止（多源确认）；Kane 获 2026 金球奖（25 年来首位英格兰人）。
- **Strictly：** Musicals Week（四分之一决赛）2026-12-05 周六 19:05， results show 12-06 周日 19:15；半决赛 12-12 周六 18:30，决赛 12-19 周六；六对组合名单与刊内一致（Cach Mercer & Maddie Ingoldsby 等）；黑池 11-21 三方并列榜首 39/40（round1 已验）。
- **Wicked: For Good：** 2026-11-21 周五英美同步上映（Q44 "opened on November 21" 正确）；第二周末（11-28–30）£7.7m、累计 £32.1m，与"第二周末"表述一致。
- **其余 round1 已验事实未发现过期：** Nations 决赛法国 40–34 南非（11-29 周日，85 分钟制胜达阵，六场比分全对）；2035 女足世界杯（11-23 确认，48 队、19–22 场馆、16 城、4.3/5）；圣诞冠军单曲第 75 届（计票 12-18–24，12-25 当天揭晓）；Bake Off Moyin 11-24 夺冠；Poundland 11-25 进入破产管理（约 600 店、10,000+ 岗位）；Royal Mail 截邮日（2nd Class 12-18、Tracked 48 12-19、1st Class 12-21、Special Delivery 12-23、12-25–28 无收寄）；铁路新时刻表 12-13（每周 2,000+ 班次、70 万+ 座位）；课程改革 11-30（Year 8 阅读检查、2035 年达标率 ≥80%、£650,000）；Zootropolis 2（11-28 上映，618 影院 £6m，全球 3 天 $497.2m，动画片史上最大开画）。本轮未逐项重搜（事实未过期、无反向信号），重点事实（Ofgem、SPOTY、Strictly、Wicked）已当日新鲜核实。

### 7. 已核查并排除的疑点（非问题）

- P6 Q83 £274 干扰项：见上文"Q83 独立复议"，非缺陷。
- P2 SAY IT 条带保留英文注释、Kicker "·" 分隔符、P1 SEARCHES 说明缩短、P8 Q59/Q105 注释缩短：均与 round1 结论一致（跨版惯例 / KIT 执行），无动作。
- P5 "on Sunday, December 13, the results show decides who goes through to the final"：半决赛 12-12 周六、results show 12-13 周日，赛制表述正确。
- P8 G 对话 Q145 "Will it arrive by Christmas? — Yes, by Monday."：周一（12-21）早于圣诞节，逻辑成立。

---

## 待办（供填数轮 / 协调员）

1. 填 T1–T4（结果产生后：T2 12-06 晚、T1/T3 12-07、T4 12-12–14），填数时当日重新核实结果，填后重新校对方可印刷。
2. 更新 WEEKLY-KIT.md 两节过期记录（O4）：Deliverables 一节改为当前三产物 SHA/尺寸；Core fingerprint 一节改为 core fix6 当前值（print `5ec73ee0…`、16,972,612 B；web `6206b79a…`、1,741,683 B；text `c3344bab…`、53,067 B）。纯文字更新，不需重渲。
3. 跟进已知 spill S1（P1 "Palace. (p. 5)" +10.4px，填数轮若动 P1 可顺带复核；不单独开 fix）。

---

## 红线遵守

未改源码、未渲染、未 commit/push、未跑 lint --write、未碰推循环/stash@{0}/核心/其他版/其他周。只写了本报告（版目录）与门禁日志 + WORK-LOG.md（round2 工作目录）。`freeze.py baseline` 仅在 round2 工作目录下重建 core 副本比对，shipped core SVG 经前后双重哈希确认未变。
