# 校对报告 round2 — 2026-w50-en-zh-tw

- 版：2026-w50-en-zh-tw（目标语英语，读者繁体中文，VOL.7，刊期 2026-12-07–13）
- 校对员：round2 独立校对（完整一轮，2026-12-02）
- 结论：**定稿（本轮零问题）**

## 结论

**定稿。本轮全量校对零问题。** fix1 六处全部落地（源码、SVG、print、web、`.text.md` 五层 + 新卡片放大目检逐项确认）；150 题逐题重推全部正确（除已知 core 继承项 Q126 外）；全部日期星期 `date -d` 核实无误；事实经联网新鲜抽查属实；8 张 fix1 新卡片逐版目检无溢出／重叠／压页脚；全部机械门禁独立重跑通过；繁体中文讲解层审计干净；TO-FILL T1–T4 全部在位。

已知 core-en 继承项 2 项（见末节），按任务要求不阻定稿，在此注明。

## 产物 SHA（本轮复测，与 FIX1-LOG 一致）

| 产物 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-zh-tw.pdf` | `1d1cab68e41090936fa7b579e8fb9feb28c36b489b086de84f105ae86496ee99` | 17,889,785 B | 8 |
| 网页 PDF `The-Lucerna-VOL7-en-zh-tw.web.pdf` | `d40cbe258fe2c048c2b9f40f7339ebd060e720c4e427a4d983f3e9a796e7d11f` | 2,039,558 B | 8 |
| 文本 `2026-w50-en-zh-tw.text.md` | `b529ec0c0526d220d956b60deec67dfde9243c3bffa516954e6f3cd3f78f745c` | 52,454 B | 1,333 行 |

## 问题清单

无。本轮未发现问题。

## 1. fix1 六项逐项验证（全部落地）

手法 (a) 加字改换行（#1、#2、#3、#5），(b) 删禁則标点／改标点（#4、#6）。五层逐项核对：源码字符串、SVG 文本节点坐标与行文、print PDF、web PDF（去空白全文检索）、`.text.md` 行号；另对 fix1 新卡片裁出六处放大图逐一目检。旧字符串在两版 PDF 全文检索中均已消失。

1. **P1 提示孤儿「。」**——源码 `content12.py:48`：`最終入圍名單。`。SVG `p1-front.svg`：y=1040.05 `最終入圍`，y=1069.78（x=989.0）`名單。`——「。」已贴住 `名單` 同行。print/web 去空白全文：新串在，旧串 `最終名單。` 不在。`.text.md:55`。卡片放大目检确认。
2. **P6 提示孤儿「。」**——源码 `content56.py:176`：`不得不付它為止。`。SVG `p6-deep.svg`：y=880.58 `…直到你不得不付它`，y=910.31 `為止。`——「。」已贴住 `為止` 同行。print/web：新串在，旧串 `不得不付它。` 不在。`.text.md:757`。卡片放大目检确认。
3. **P7 金句引言孤儿「。」**——源码 `content7.py:48`：`這樣寫出來。`。SVG `p7-lang.svg`：y=1167.54 `學會它們，你也能這樣寫`，y=1197.26 `出來。`——「。」已贴住 `出來` 同行。print/web：新串在，旧串 `這樣寫。` 不在。`.text.md:825`。卡片放大目检确认。
4. **P7 譯註行首「——」**——源码 `content7.py:29`：`時刻表、電影和節目都用現在簡單式，即使說的是未來。`。SVG `p7-lang.svg`：y=1500.36 `譯註｜時刻表、電影和節目都用現在簡單`，y=1530.08 `式，即使說的是未來。`——第二行以 `式` 开头，无 `——`。print/web：新串在，旧串 `——即使說的是未來` 不在。`.text.md:795`。卡片放大目检确认。
5. **P7 讀者來信行首「：」**——源码 `content7.py:103`：`截稿時未收到任何來信。…兌現承諾：請把你的來信…`。SVG `p7-lang.svg`：y=1068.5 `承諾：請把你的來信、三句話或五句話影評`——行首为 `承諾`，`：` 已回到行中。print/web：`兌現承諾：請把你的來信` 在，旧串 `截稿時未收到來信。本版` 不在。`.text.md:903`。卡片放大目检确认。
6. **P8 答案 150 行首「——」**——源码 `content8.py:130`：`開放題：見寫作框；範文在框內`。SVG `p8-test.svg`：y=2524.0 `150.` `開放題：`，y=2543.5 `見寫作框；範文在框內（按內容要點評分）`——第二行以 `見` 开头，无 `——`。print/web：新串在，旧串 `開放題——見寫作框` 不在。`.text.md:1333`。卡片放大目检确认。

## 2. 150 题逐题独立重推

- `.text.md` 全文 1,333 行逐行通读（P1–P8 + 答案 1–150）。
- 答案区编号 1–150 连续无缺重（Answers 节正则抽取 150 个，恰为 1–150）。
- 每页题量与 KIT 一致：P1 10（1–10）、P2 17（11–27）、P3 18（28–45）、P4 18（46–63）、P5 18（64–81）、P6 18（82–99）、P7 12（100–111）、P8 39（112–150），合计 150。
- 逐题按题干／正文／图表重推，全部正确（除已知继承项 Q126，见末节）。抽查要点：Q19/Q42/Q44/Q66/Q70/Q81/Q112–119 完形、Q126、Q141–144 配对、Q145–149 对话、Q150 开放写作；配对组 24–27、38–41、56–59、74–77、141–144 全部一致；P7 drills 8 个词库词（vote/charts/starts/shortlist/was/would/whether/streams）各用一次；8 句 P7 金句与来源页逐字核对（P1/P2/P3/P4/P5/P6/P6/P3，全部逐字一致）；P1「IN THIS ISSUE」页码正确；P2 日历日期一致。
- 算术复核：£1,723→£2,166 = +£443 = 25.7% ≈ 26% ✓；练习账单 £80+£63=£143/月 = £1,716/年，+26% ≈ £37/月 → £180 ✓；700,000/7 = 100,000 座位／天 ✓；阅读差距 81% vs 63% = 18 个百分点 ✓；6/3.6 = 1.667 ≈ +67% ✓。
- 范文 MODEL：与 core 文本逐字相同；空白切分 99 词（含 2 个独立 `—` 标记），去标点标记后 97 词，与 KIT「97 words」一致，落在题目要求的 80–100 词内。
- 英语拼写／标点通读：未发现拼写错误、重复词、截断句。Q81 “The public is voting every night.” 为现在进行式专项改写题，属可接受的临时习惯用法，core 原文如此，非本版问题。

## 3. 全部日期星期核实

`date -d`（Europe/London）逐一核对文中全部日期星期，全部一致：12 月 6 日周日、12 月 7 日周一、12 月 11 日周五、12 月 12 日周六、12 月 13 日周日、12 月 14 日周一、12 月 18 日周五、12 月 21 日周一、12 月 23 日周三、12 月 25 日周五、12 月 28 日周一、2027 年 1 月 4 日周一、1 月 5 日周二、1 月 6 日周三、11 月 6 日周五、11 月 21 日周六、11 月 23 日周一、11 月 24 日周二、11 月 25 日周三、11 月 28 日周六、11 月 29 日周日、11 月 30 日周一、2027 年 1 月 3 日周日、11 月 27 日周五、12 月 20 日周日、12 月 5 日周六、12 月 19 日周六、11 月 5 日周四、10 月 28 日周三、10 月 26 日周一、7 月 18 日周六、5 月 30 日周六。另由算术核对：2027 年 1 月 1 日周五（P2 北爱假期「12 月 21 日星期一至 1 月 1 日星期五」一致）。

## 4. 事实新鲜核实

round1 已于 2026-12-02 全量联网核查；本轮同日独立抽查关键事实簇，全部属实，无事实错误：

- Ofgem 价格上限：2026 年 11 月 25 日公布，2027 年 1 月 1 日–3 月 31 日 £1,723→£2,166（+26%，+£443），多源一致（Ofgem 通稿／Resolution Foundation／EnergySwitch）。
- Poundland：2026 年 11 月 25 日周三进入管理程序，AlixPartners 接管，约 600 店、10,000+ 岗位，门店暂营业。
- Nations Championship 决赛：11 月 29 日 Twickenham，法国 40–34 南非；半场 20–3；Attissogbe 第 85 分钟制胜（uncontested scrum 后）；双方各 4 个达阵；法国升世界第一。
- Strictly 第 24 季：主持 Emma Willis、Josh Widdicombe、Johannes Radebe；音乐剧周 12 月 5 日周六，半决赛 12 月 12 日周六，决赛 12 月 19 日周六；Maddie Ingoldsby 为本季新职业舞者之一。
- Bake Off 第 17 季：Moyin Odeniran（22 岁，Loughton，King's College London 政治经济系，一等学位）11 月 24 日周二夺冠，亚军 Tom Whittaker、Mo Mahir；决赛三项为 citrus celebration cake、crème brûlée doughnuts、British landscapes showstopper。
- 其余 round1 已核事实（金球奖 Kane、Littler 7–1 van Veen、Ofgem £100 补贴、Royal Mail 末班日期、国家课程改革 11 月 30 日、2035 女足世界杯 11 月 23 日、票房、铁路调图、圣诞冠军计票周等）本轮通读时未发现与已知事实矛盾之处；刊期为未来事件的表述（SPOTY／Strictly／丛林／Matchweek 15）均以 TO-FILL 占位，未作断言。

## 5. 8 张卡片逐张目检（fix1 新卡片）

P1–P8 整张卡片全部看过（fix1 渲染 07:51–52 产出，9,638,776 B）。P1 刊头／横幅／页脚干净（除已知继承 spill 外）；P2 干净（飞镖图＋出处齐全）；P3 干净（蛋糕图＋图注＋出处齐全；提示「五句話——誰…」的 `——` 位于行中）；P4 干净（1923 年足总杯决赛图＋出处齐全）；P5 干净（Alexandra Palace 图＋出处齐全）；P6 干净（提示「上限限制的是價格，不是你的帳單。」句号贴住行末）；P7 干净（Samuel Johnson 肖像图＋出处齐全；三处 fix1 均已确认）；P8 答案区流至 y≈2571，页脚上方无侵入，MODEL 框与国会图书馆主阅览室图＋出处齐全，Q150 已确认。无溢出／重叠／压页脚／图片缺出处。

## 6. 机械门禁（独立重跑，全部通过）

重跑环境：`hidden_files/w50/scratch-en-zh-tw-round2/gates/`；生产产物未动（freeze repro 仅在 scratch 重建）。

- `gates_post.py`：**OVERALL ALL PASS（9/9）**。run_log_clean（HEAD=0 FLOW=0 BOXTITLE=0；注：total150=False 仅因本轮 scratch 未拷 build 日志，实测 fix1 build 日志 `TOTAL exercises: 150` 且 0 FLOW/HEAD/BOX 错误，见工作日志）；p8_extract 96/150；p8_compare EXTRA_ONLY，missing=[]，extra 22 = [1,2,3,4,6,8,11,14,15,19,41,47,65,68,71,73,90,92,95,96,100,101]，keydiff=[150]（与 KIT 一致）；print_web_text 8/8 页 posdiff=0 msdiff=0（P1 802/802，P2 866/866，P3 1007/1007，P4 828/828，P5 925/925，P6 1043/1043，P7 814/814，P8 1714/1714）；pdftotext 两版完全一致（48,178 B）；**P8 答案区最小字号 11.25pt，中位 11.25pt，spans=398**（SOP §1.1 目标 11.25pt，下限 9.75pt）；p8_chips core=edition={A2:6, B1:12, B2:4}；§1.1 SVG 审计 off-palette={}，gold=False，stroked_rects=0，VOL.7=11（core 11），paper_fills=8，footer_dot=0。
- `freeze.py diff`：rc=0；新增 CJK 1,733 字（round1 为 1,722；+11 = 六处 fix1 改动所加），新增拉丁串 184（与 round1 一致）。
- `freeze.py` repro（scratch-only 重建 `run.py`，逐字节比对）：**8/8 SVG byte-identical**。
- `occlusion_audit.py`：自检通过（6 类植入全部触发，干净对照静默）；**0 flags**，core 0，NEW vs core 0。
- `sweep_one.py`（右缘 >1890 或 y>2690）：**0 flags**。
- `boxtitle_check.py`：20 标题，233 正文行，**0 DEFECT，0 OBSERVE**。
- `spill_sweep.py`：34 boxes，155 candidates，**1 SPILL**（已知继承项 P1 +10.40px，见末节），154 OBSERVE。

## 7. 繁体中文讲解层审计

- `freeze.py diff` 移除串分类：全部 8 页移除串逐项核对——均为家具／题干说明／译注层英文原文（`English Weekly VOL.7`、`English text and notes`、`Answers on page 8…`、`Complete the sentences…`、`Fill in`、`= 180, the perfect visit.` 等），无正文被移除；新增拉丁串 184 均为家具／译注前缀（`a try = `、`VOL.7`、kicker 等）。英文正文与 core 一致（`.text.md` 与 core 文本 diff 仅为讲解层替换）。
- 同类孤标点残留扫查：`scan_orphans.py` 本版 1,413 行，**DEFECT 0**；core-en 对照 1,438 行，DEFECT 0。排除类（非缺陷，与 core 模式一致）：P8 页分隔 `— 第N頁 —` ×8；`·` 开头行 ×5（P1/P3 选择题分隔换行、P8 答案分隔换行，core 亦有 5 行同类）。两版 PDF `pdftotext` 全文行首扫查：CJK 禁則标点行首 0 行。
- 简体字扫描（严格字表，含 为说读写听译证赛动运会几经对观视给龙马鸟鱼气风云电团员务处备复杂难尔罗达过还进长广问门关这发头边东乐欢买卖）：**0 命中**。
- 讲解层逐项对照：全部繁体中文译注／提示与所注正文逐项核对（P1 vote/shortlist；P2 timetable/seat/frost/parcel；P3 chart/single/stream；P4 try/scrum/host；P5 defend/treble/checkout；P6 price cap/bill/gap；P7 vote/chart 及语法注；答案注 1–150），词义与正文一致，无错注、无漏注。
- ABSTRACT.txt：327 B，单行，无 ASCII 双引号，繁体中文，含 SPOTY／Strictly／丛林／飞镖／圣诞冠军／能源账单、VOL.7、A2–B2、150 道练习。

## 8. TO-FILL T1–T4 逐项核对

`.text.md` 中各 ×1，全部在位，内容与 KIT 一致：

- **T1**（`.text.md:43–45`）：SPOTY 短名单 12 月 7 日周一公布、得主 12 月 13 日周日公布，付印前补填。P1 框「THE WINNER — TO BE FILLED IN」在位。
- **T2**（`.text.md:561–563`）：Strictly 半决赛名单 12 月 6 日周日晚（音乐剧周结果后）出，付印前补填；半决赛 12 月 12 日周六。P5 框「SEMI-FINAL LIST — TO BE FILLED IN」在位。
- **T3**（`.text.md:51–53`）：丛林决赛 listings 为 12 月 7 日周一晚 9 点 ITV1，但 ITV 未确认日期；日期＋得主付印前补填。P1 框「THE JUNGLE — TO BE FILLED IN」在位。
- **T4**（`.text.md:453–455`）：Matchweek 15 于 12 月 12–14 日进行，截稿后出结果，付印前补填赛果（赛程已印）。P4 框「MATCHWEEK 15 — TO BE FILLED IN」在位。

## 已知 core-en 继承项（在位，不阻定稿）

1. **P1 spill +10.40px**：独立重跑复现，同一 box／同一行／同一数值（`P1 box=(1439.5,1874.0,422.5,416.0) bottom=2290.0 / BELOW +10.40px … 'Palace. (p. 5)'`）。卡片目检：「Palace. (p. 5)」位于米色 IN BRIEF 框下方白纸上、绿色横线之上，可读，无重叠、无裁切。
2. **Q126 双正确答案**：在位。P8 Q126「The energy bill rises by… A. 26% · B. £443 · C. £100」，key 为 B，但 A（26%）按正文数字同样正确（£1,723→£2,166，+£443 = +25.7% ≈ 26%）。core 继承，keydiff=[150] 仅 Q150 翻译键。

## 工作记录

- scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-zh-tw-round2/`（gates/ 重跑输出、qc/ fix1 六处放大裁图 + P1 IN BRIEF 裁图、core-vs-edition-text.diff）。
- 本轮只校对，未改源码、未渲染生产产物（freeze repro 仅在 scratch 重建）、未取渲染锁、未 commit、未 push、未跑 `node lint.mjs --write`、未手改 `index.json`、未碰其他周。
