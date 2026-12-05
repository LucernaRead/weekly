# 2026-w50-en-ja 校对报告 — Round 4

- **版**：2026-w50-en-ja（目标英语 × 读者日语）
- **刊期**：2026-12-07 – 2026-12-13，VOL.7
- **校对日期**：2026-12-05（UTC）
- **校对方式**：独立全量校对——全文 1,333 行逐行精读、150 题逐题重推（registry 与答案节逐项比对）、全部日期 `TZ='Asia/Tokyo' date -d` 核实、重点事实新鲜检索复核、8 卡逐张目检、门禁全部独立重跑（只读核验，不重渲染；freeze repro 与 run-log 引用 sync-B 日志，见 §2）
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-ja-round4`（门禁重跑日志与中间文件：`print-r4.txt`、`web-r4.txt`、`print-plain-r4.txt`、`web-plain-r4.txt`、`freeze-diff-r4.json`、`freeze-diff-r4.log`、`freeze-removed-r4.txt`、`p8-extract-r4.json`、`p8-extract-r4.log`、`p8-compare-r4.json`、`p8-compare-r4.log`、`occlusion-r4.json`、`occlusion-r4.log`、`boxtitle-r4.log`、`boxtitle-r4/`、`spill-r4.log`、`spill-r4/`、`p8font-tokens-r4.log`）
- **轮次缺口注明**：盘上只有 `proofread-round1.md` 与 `proofread-round3.md`，**round2 报告缺失**。本轮写 round4，不补写 round2；该缺口不影响本轮结论（本轮全部独立重做，不依赖 round2）。
- **SOP**：本地 `/home/hatch/workspace/weekly-git/SOP.md` §8

## 结论：定稿

**本轮新发现问题数：0。** 两项检查器 artifact 均已独立裁定为非内容缺陷（§5）：p8_compare 在修复后的 `tools/p8.py` 下重跑已恢复 EXTRA_ONLY（missing=[]）；verify_f1 的 L3/L4 FAIL 是单行匹配 artifact，题干内容在 print/web 文字层中完整、分两行排版正确。另有一项实质进展：**Q126 双正确答案缺陷已由 F1 新题干解决**（§5.3，旧题干问法下 A 26% 与 B £443 均真；新题干问“how much money”，A 是百分比不是钱，B 唯一正确）。其余已知继承项（T1–T4、P1 spill）在位、状态未变，均不阻定稿（见 §6）；§7 所列为不阻定稿的观察项。

## 1. 产物 SHA 实测（与 SYNC-LOG / KIT 末尾同步注一致）

| 产物 | 大小 | sha256 实测 | 任务简报 / SYNC-LOG |
|---|---|---|---|
| Print PDF `The-Lucerna-VOL7-en-ja.pdf` | 22,865,964 B | `098f8ad5e0af5968ae0670f4de7fe0924f46c2a75a2a9a393f79d560ee9520da` | 一致 |
| Web PDF `The-Lucerna-VOL7-en-ja.web.pdf` | 2,049,378 B | `0162be818b0b2e5ae7aaaa5e27cc4c280f52afcae0e1cc8894579530247462bd` | 一致 |
| Text `2026-w50-en-ja.text.md` | 54,582 B / 1,333 行 | `0e4fa12ed72b6e3fac5f92f69a234495354e7c9057d4e71291c26b99e88dd002` | 一致 |

ABSTRACT.txt：日语单行，322 B，sha256 `e89bad4201dd76cbdc7542b924b67e5b631e78678582406807e8dfe8f6dcabff`（与 KIT / round1 / round3 一致，未变）；内容为本期真实主题（SPOTY、Strictly 準決勝、クリスマス・ナンバーワン、フランス対南アフリカ 40:34、冬の光熱費）+ A2–B2 + 150 問 + 日本語解説，无 ASCII 双引号。

**与 round3 产物的唯一差异**：本轮 print/web 文字层与 round3 的 `print-r3b.txt` / `web-r3b.txt` 逐行 diff，**仅 2 行不同**——P8 Q126 题干旧→新（§5）。其余 1,331 行逐字相同，证明 F1 同步除 Q126 外未动任何内容。

## 2. 门禁独立重跑

| 门禁 | 本轮实测 | 预期 |
|---|---|---|
| freeze diff（core-en vs 本版） | 新增 CJK 2,227 字，新增 Latin 串 172（unexpected 172，均为教学内容/术语碎片）；P1 +43/−24，P2 +45/−31，P3 +39/−25，P4 +36/−26，P5 +43/−26，P6 +35/−25，P7 +90/−48，P8 +351/−83（串实例数，含重复）；移除串 236 条逐条核对（见 §8），均为英语讲解层，无正文丢失 | 与 round1/round3 一致 ✓ |
| p8 extract | noted 92/150 | 92/150 ✓（Dec 1 状态恢复） |
| p8 compare（修复后 `tools/p8.py`） | **EXTRA_ONLY，missing=[]，extra=[1,3,4,6,7,9,11,14,15,19,46,47,71,90,92,95,97,100]（18 项），keydiff=[150]，rc=0** | 见 §5.1 ✓ |
| occlusion_audit.py | 0 flags；core 0，new 0（自检 planted classes 全部触发） | 0 ✓ |
| boxtitle_check.py | 20 titles，247 body lines，0 DEFECT，0 OBSERVE，0 marginal | 0 ✓ |
| spill_sweep.py | 34 boxes，160 candidates，**1 SPILL**，159 OBSERVE（rc=1 仅因该 1 项 SPILL 在位，即 §6 已知继承项） | 1 SPILL ✓ |
| print/web 文字层一致性 | 8/8 页逐页 token 数相等且排序后逐 token 一致（P1 812、P2 880、P3 1027、P4 849、P5 945、P6 1067、P7 838、P8 1713；与 round3 所列数相差约 +10–20 系 token 切分口径不同，print=web 逐页相等是本轮实测结论）；`diff` print/web pdftotext 输出为空 | 0 ✓ |
| pdftotext | print = web = 49,825 B，逐字节一致 | 一致 ✓ |
| P8 最小字号 | 答案区 min 11.25pt，median 11.25pt，spans=355（print 与 web 各自实测相同；SYNC-LOG 记 378，见 §7 O8） | ≥9.75pt ✓ |
| P8 level chips | core = 本版 = {A2:6, B1:12, B2:4} | 一致 ✓ |
| §1.1 SVG 审计 | off-palette={}，gold=False，stroked_rects=0，VOL.7=11（core 11），paper_fills=8，footer_dot=0 | ✓ |
| freeze repro（core 自复现 8/8）与 run-log 扫描 | 未重渲染（本轮不渲染）；引用 `scratch-en-sync-B/gates-ja.log`：freeze_repro 8/8，run_log_clean（HEAD/FLOW/BOXTITLE 0，TOTAL exercises: 150） | 引用 ✓ |

## 3. 150 题逐题重推（独立重推）

- 题号连续 1–150，无缺号、无重号；按页 P1 10 / P2 17 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 39；按级 A2 59 / B1 67 / B2 24（registry.json 150 条逐条核对，与 round1/round3 一致）。
- registry 与 `.text.md` Answers 节逐项比对：**0 不符**（level / type / key 全对；Q137–140 言いかえ题按自由表述核对）；Answers 节 150 条连续 1–150。
- 全部 150 个 key 逐题对照题干与正文事实重推，正确；匹配题五组（P2 24–27 c/a/b/d；P3 38–41 b/d/a/c；P4 56–59 b/d/c/a；P5 74–77 c/b/d/a；P8 141–144 c/d/b/a）逐组核对；drills Q100–107 词库（vote / charts / starts / shortlist / was / would / whether / streams）每词恰用一次。
- 金句 8/8 在正文逐字出现（第 7 句 ×3，与 core 一致，P6 两句）。
- MODEL 文（P8 写作范文）：97 词（naive split 99，因 2 个独立 em-dash token），在 80–100 目标内。
- Q82 选项 B「£1,716」为 P6 练习账单的刻意干扰项，图表写明 £2,166，设计合理；Q83 与 Q126 不冲突（§5.4）。
- Cloze Q112–119 逐项核对：112 Sunday（12-13 周日）、113 writes、114 starts、115 have（trains 复数）、116 start（The darts 复数，与正文 "the darts start" 一致）、117 writes、118 change、119 watches。

## 4. 事实与日期核实

- **日期**：全部日期以 `TZ='Asia/Tokyo' date -d` 核实星期，刊期 12-07 Mon – 12-13 Sun 及文中全部日期（12-06 Sun、12-11 Fri、12-12 Sat、12-18 Fri、12-21 Mon、12-23 Wed、12-25 Fri、12-28 Mon、2027-01-04 Mon、01-05 Tue、01-06 Wed、11-23 Mon、11-24 Tue、11-25 Wed、11-27 Fri、11-29 Sun、11-30 Mon、12-14 Mon、2027-01-03 Sun、11-21 Sat、11-28 Sat、11-16 Mon、11-18 Wed）均与印出星期一致。
- **算术**：£2,166−£1,723=£443，443/1,723=25.7%→26%（Ofgem 公布口径）；练习账单 £80+£63=£143，£143×12=£1,716，£180−£143=£37，37/143=25.9%≈26%；Zootropolis 2 £6m/£3.6m−1=+66.7%→67%；700,000/7=100,000/日。
- **Ofgem 上限（本轮新鲜检索复核）**：2026-11-25 周三公布，2027-01-01–03-31，£1,723 → £2,166/年（+26%，+£443），Direct Debit 双燃料典型户；约 2,000 万户在标准可变电价上。来源：Ofgem 新闻稿（Go.Compare、Energy Digital、energyswitch 转引）。
- **橄榄球（本轮新鲜检索复核）**：决赛法国 40–34 南非，2026-11-29 周日 Twickenham；半场 20–3；Attissogbe 第 85 分钟制胜（83 分钟 uncontested scrum 后 11 个 phase，Dupont 策动）；双方各 4 个 try；观众 64,017；法国升世界第一。来源：ESPN、RugbyPass、Devdiscourse、Sportradar、TSN。
- **Bake Off S17（本轮新鲜检索复核）**：Moyin Odeniran，22 岁，Loughton, Essex，决赛 2026-11-24 周二（Channel 4）胜出，胜 Tom Whittaker 与 Mo Mahir；柑橘庆典蛋糕、九个焦糖布丁甜甜圈、英国风景 showstopper；King's College London 政治经济专业，拍摄期间获一等学位。来源：Channel 4、BBC、Radio Times。
- **其余事实**：与 round3 逐项核对一致，且本轮 print 文字层 diff 证明除 Q126 外内容与 round3 产物逐字相同（§1），故 round3 的新鲜核实结论继续成立：WWC 2035（11-23 周一、唯一申办、鼓掌通过、4.3/5、48 队、19–22 座球场/16 城）；£100 补贴（英格兰 A–D 档、2027 年 1 月起、£2.6bn、£274 Nesta）；Poundland（11-25 周三、AlixPartners、约 600 店、10,000+ 岗位）；圣诞冠军（第 75 届、计票 12-18 周五–12-24 周四、12-25 周五 13:00–15:00 揭晓、Olivia Rodrigo 首周 No.8/第 13 支 Top 10）；影院（Wicked £7.7m 第二周末/£32.1m 累计、Zootropolis 2 £6m/618 馆/$497.2m 三天）；飞镖（12-11 周五–2027-01-03 周日、Great Hall 首次、128 人、£5m/£1m、Littler 7–3/7–1）；SPOTY（12-13 周日 17:45 GMT、Salford、9 奖 5 项公投、候选名单 12-07 周一、投票 11-27 周五 9am 截止）；Strictly（半决赛 12-12 周六 18:30 双舞、结果秀 12-13 周日、决赛 12-19 周六、Blackpool 11-21 周六八对、三对并列 39/40）；I'm a Celebrity S26（11-16 周一开播、Leigh Francis 11-18 周三加入、首次淘汰 11-30 周一、决赛档未确认已如实写明）；Royal Mail 圣诞截邮日；火车新时刻表（12-13 周日、2,000+ 班次/70 万+ 座位）；课程改革（11-30 周一、Year 8 阅读检查、2035 差距减半、80% 目标、81% vs 63%、2029 年新职业 GCSE、+£650,000）；学校假期；白圣诞定义；John Lewis "Gloria and Pickles"；英超第 15 轮逐场。
- **跨版引用**：IN THIS ISSUE 页码/标题/级别与各版一致；「Page 5 has the dancers」「Page 5 has the darts」「Page 1 has the votes」「(p. 4)」「(p. 5)」均指向正确版面；NEXT WEEK VOL.8（三事：Strictly 决赛周六、圣诞冠军计票周周五开、学校周五放假）与 P5/P3/P2 各文一致；「went to press on Monday, November 30, 2026」星期无误。

## 5. F1 新题干五层复核与两项检查器裁定

### 5.1 p8_compare SHORT → 已解决（检查器 artifact，工具已修）

- 本轮用修复后的 `tools/p8.py`（`FOOTER_RE` 现含 `Lucerna` 与 `\d+ / \d+ ページ`，第 85 行）独立重跑：`p8 extract` noted=92/150，`p8 compare` **EXTRA_ONLY，missing=[]，extra 18 项与 round1/round3 相同，keydiff=[150]，rc=0**。与 Dec 1 状态完全一致。
- Q150 的答案注内容本身无缺：在源码（`content8.py:130`）、SVG（`keys['150']`）、print/web P8 文字层（`150. 自由回答：ライティング欄のモデル文参照 (内容点で採点)`）、`.text.md` 答案节（150/150）四处均在。SYNC-LOG 的机理诊断（日语页脚行未被旧 `FOOTER_RE` 识别、尾部吞并致 `has_note` 翻转）与本轮重跑结果一致，裁定成立。

### 5.2 F1 新题干五层落地（全部通过）

| 层 | 新题干 `The energy bill rises by how much money... A. 26% · B. £443 · C. £100` | 旧题干 `The energy bill rises by... A. 26% · B. £443 · C. £100` |
|---|---|---|
| 源码 `content8.py:52` | 1 处，key B，日文 gloss「請求額：+443ポンド」原样 | 0 处 |
| SVG `svg/p8-test.svg` | 1 处 | 0 处 |
| print PDF 文字层 | 1 处（P8，见下） | 0 处 |
| web PDF 文字层 | 1 处，与 print 逐字节一致 | 0 处 |
| `.text.md` | 1 处（Q126 题干）；答案行 `126. [B1] 選択問題 — B (請求額：+443ポンド)` | 0 处 |

### 5.3 verify_f1 L3/L4 FAIL 裁定：内容正确，分两行可接受（检查器 artifact）

- 新题干在 print/web P8 文字层中完整在位，print 与 web 逐字节一致（本轮 `-layout` 提取第 799–800 行）：第 1 行 `The energy bill rises by how much money...`，第 2 行 `A. 26% · B. £443 · C. £100`，`選択肢：` 标签在第 801 行。`verify_f1.py` 要求题干单行连续匹配，故在位置排序提取下失败；SVG 与 `.text.md` 中题干连续存放，通过。
- **裁定**：题干一行、选项一行的两行排版是 P8 的正常排版（旧题干本身也是两行印出，见 §1 diff：旧版第 799–800 行同样折为两行），顺序正确、print/web 一致，读者阅读无歧义。不是内容缺陷，不改。
- **附带结论——Q126 双正确答案缺陷已解决**：旧题干 `The energy bill rises by...` 下，A 26%（百分比涨幅）与 B £443（金额涨幅）按正文均真，是 round1/round3 登记的已知缺陷。新题干问的是 **how much money**：A 26% 是百分比、不是钱，不能回答“多少钱”；C £100 是补贴、不是涨幅；只有 B £443 是金额涨幅。**key B 现为唯一正确答案**，该已知项自本轮起关闭，不再留待填数轮。

### 5.4 Q83 未动（五层复核）

- 源码 `content56.py:126`：`The bill rises by... A. £100 · B. £443 · C. £274`，key B，与 round3 记录逐字相同；print/web P6 文字层与 `.text.md` 各 1 处；答案行 `83. [B2] グラフを読む — B (請求額：+443ポンド)` 未变。本轮 print 文字层与 round3 的 diff 亦不含 Q83 行。Q83 与新 Q126 不冲突：Q83 选项全为 £ 金额（£274 是另一量），B 唯一正确。

### 5.5 既往 fix 项复核（core-en fix1–fix5、fan-out fix）

- 本轮 print 文字层与 round3 的 diff 仅 Q126 两行，证明其余全部 fix 项与 round3 复核状态相同（R1-F1–F6、R2-F1–F5、R3-F1、R4-F1–F2、R5-F1 及 P8-keys 缩短、P1 SEARCHES 短版说明均在位）。另抽查核实：`France led 20–3 at half-time` 在 core-en `content34.py:102` 正文与 `content7.py:53` 金句中各 1 处，本版与 core 逐字一致（round1 的 R2-F5 表述易误读，实际状态即正文 1 + 金句 1，core-faithful，非本版缺陷）。

## 6. 已知继承项——逐项确认在位，均不阻定稿

1. **TO-FILL T1–T4**——在位，不阻定稿。`.text.md` 中 "TO BE FILLED IN" 4 处；T1（P1 SPOTY 得主）、T2（P5 Strictly 半决赛名单）、T3（P1 丛林决赛）、T4（P4 Matchweek 15 赛果）。填数轮修。
2. **P1 spill +10.40px「Palace. (p. 5)」**——在位，不阻定稿。本轮 spill_sweep 独立重跑：34 boxes，160 candidates，唯一 1 SPILL——P1，BELOW，+10.4px，x=1461.5，y=2300.4，「Palace. (p. 5)」，box bottom 2290.0，与 core-en 继承项一致，位置与数值未变；P1 卡目检：该行位于 IN BRIEF 框底缘，完整可见、未被裁切、无重叠。
3. **Q126 双正确答案**——**已解决**（见 §5.3），不再列为待修项。

## 7. 观察项（不阻定稿，供协调员知悉；O1–O6 沿用 round1/round3，未新增问题）

- **O1 — Q149 软歧义（core 已知观察）**：`2026-w50-en-ja.text.md` 答案行 149，「149. [A2] 会話 — tomorrow」；对话「See you (149)___!」填 "soon" 在语义上亦可成立。core-en 已有此观察，本版未改。非缺陷。
- **O2 — 圣诞冠军博彩热门（时效性说法）**：P3 正文「Wham!, with "Last Christmas" — Number One in 2023 and 2024, and the bookmakers' favourite this year.」；文中紧接着写明「this paper does not print betting odds as facts. The odds change every day」，已自我限定。不作缺陷。
- **O3 — KIT freeze-diff 数字（已确认无误）**：KIT 引用的「新增 CJK 2,234 字」为 P1 SEARCHES 说明缩短前的旧值；已发产物为 2,227 字（本轮独立重跑与 round1/round3 一致）。已发产物自洽；建议下次刷新 KIT 时改为 2,227。
- **O4 — core KIT 的「85th ×6」说法**：本版 `.text.md` 中 "85th" 出现 5 处、"86th" 为 0（与 round3 一致）。属 core KIT 文档计数口径问题，非本版缺陷。
- **O5 — 两处排版小节（外观，非缺陷）**：P4 注换行后 lone「。」独占一行；P7 WORDS B1 chart 注框同样 lone「。」独占一行（P7 卡目检已见）。均不改。
- **O6 — 日语讲解层核查**：见 §8。
- **O7 — KIT §1 产品表 SHA 滞后（KIT 文档问题，非本版问题）**：`WEEKLY-KIT.md` 第 14–20 行产品表仍列 round3 旧 SHA（print `5a41d2a2…`、web `60339ee6…`、text `fb4f6f3a…`），而 KIT 末尾同步注（第 193–194 行）已记新 SHA（`098f8ad5…` / `0162be81…` / `0e4fa12e…`，与本轮实测一致）。建议下次刷新 KIT 时同步 §1 表。已发产物自洽，不阻定稿。
- **O8 — P8 答案区 spans 计数口径**：本轮 PyMuPDF 实测 print/web 各为 spans=355（min/median 均为 11.25pt），SYNC-LOG 记 378；最小/中位字号一致，门槛（≥9.75pt）通过。差值系 span 计数口径不同，非内容问题。

## 8. 日语讲解层核查

- **freeze-diff 移除串逐条分类**：本轮独立重跑 freeze diff，移除串 236 条已逐条读过（`freeze-removed-r4.txt`）：P1 20、P2 23、P3 18、P4 19、P5 19、P6 19、P7 37、P8 81——全部为英语讲解层字符串：版式（"English Weekly VOL.7"、"Page N of 8"、"— Page N —"）、指令（"Read the front page…"、"Complete the sentences…"、"Rewrite…"、"Match the words"、"Fill in"、"Correct it"）、注（"Note: …"）、Readers' Corner 英文、P8 英文答案注（含旧 Q126 英文注 "126. B (the bill rises by £443)"，已被日文注替换）。表面上的正文移除均为重排碎片（如 P1 "A shortlist is short…"、P4 "The score is 1–0…" 均仍在日语版 SVG 与 `.text.md` 中）。**无正文丢失。**
- **新增日文串**：新增 CJK 2,227 字全部为日语讲解（标题注、指令、术语注、答案注）；新增 Latin 串 172 全部为英语教学内容碎片（术语 "a shortlist = "、"to vote = "、"will + "、词库 "vote / charts / starts / shortlist / was / would / whether / streams"、P8 答案注中引用的英语原句与 key），非未翻译的讲解。
- **英语残留扫描**：SVG 全页 grep "Note:"、"Answers on page 8"、"Read the…" 均为 0；"TODO/FIXME" 均为 0。练习类型名已全译（選択問題、空欄補充、書きかえる、言葉を合わせる、グラフを読む、まちがいを直す、言いかえ、会話、金の文を完成させる、ライティング等）。
- **注与正文对照**：各注所释之词均真实出现在正文里（to vote / a shortlist；a timetable / a seat / frost / a parcel；a chart / a single / a stream；a try / a scrum / to host；to defend / a treble / a checkout；a price cap / a bill / a gap；vote / chart；present / have done / passive / if + would 各语法注与例句一致）。
- **.text.md 与 print 文字层对照**：print/web PDF 文字层逐 token 一致（§2）；`.text.md` 150 题与 PDF 逐题对应；练习类型名已全译。

## 9. 八卡目检（逐张看过）

- **P1**：masthead、SEARCHES 栏短版说明文字在框内无溢出；IN BRIEF、LIGHTNING QUIZ、TO-FILL T1/T3 框均正常；SPOTY 奖杯图 + 图注正常；spill 行「Palace. (p. 5)」在框底缘完整可见；无遮挡、无越界。
- **P2**：注、SAY IT 三格、THE CALENDAR 栏、练习区均正常；"B WILL" 指令两行换行正常；Flying Scotsman 图 + 图注正常。
- **P3**：COMING SOON 栏、FIVE SENTENCES、注均正常；Q31–45 印出无误；Q34 "(open)"、Q37 "is" 题干如修正后所示；蛋糕图 + 图注正常。
- **P4**：MATCHWEEK 15 栏、TO-FILL T4 框、85th 分钟各处、注换行 lone「。」（见 O5）外无异常；1923 白马决赛图 + 图注正常。
- **P5**：THE DARTS IN NUMBERS 栏、SEMI-FINAL LIST TO-FILL T2 框、THE TREBLE 注（含 checkout 句）均正常；Ally Pally 图 + 图注正常。
- **P6**：A PRACTICE BILL 算术自洽（£80+£63=£143；26% 涨 £37 → £180；£1,716/年 = £143×12）；READ THE CHART 各数与正文一致；Q82/Q83 选项印出无误，Q83 未动。
- **P7**：WORDS/GRAMMAR/GOLDEN SENTENCES/ERROR CLINIC/READERS' CORNER/AN EXAMPLE LETTER 均正常；金句 8 句与正文逐字对应；"Moyin has won Bake Off." 现在完成时例句在位；Johnson 肖像图 + 图注正常；chart 注框 lone「。」（见 O5）。
- **P8**：ANSWERS 区 11.25pt 密排但清晰；**Q126 新题干印出无误**（题干一行、选项一行，见 §5.3）；MODEL 文 97 词；Q150 注「自由回答：ライティング欄のモデル文参照（内容点で採点）」在答案区末行、页脚之上完整可见；G 组对话无 £2.50；阅读室图 + 图注正常。

## 10. 结论重申

**定稿。** 三产物 SHA 与 SYNC-LOG / 任务简报逐字一致；门禁独立重跑全部通过（p8_compare 在修复后的工具下恢复 EXTRA_ONLY；唯一 SPILL 为已知 core 继承项）；150 题逐题重推无误（registry 与答案节 0 不符）；与 round3 产物的文字层 diff 仅 Q126 两行；F1 新题干五层落地、旧题干 0 处、Q83 未动；verify_f1 L3/L4 裁定为检查器 artifact、内容正确；Q126 双正确答案缺陷已由新题干解决；全部日期与算术独立核验无误，Ofgem/橄榄球/Bake Off 三项重点事实新鲜检索复核无误；日语讲解层无正文丢失、无英语说明残留；8 卡目检无溢出、无遮挡。继承项 T1–T4、P1 spill 在位、状态未变、不阻定稿，留待填数轮处理。另注：round2 报告缺失（盘上仅 round1/round3），本轮未补写。
