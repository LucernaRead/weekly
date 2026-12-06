# Round 2 独立校对报告 — 2026-w50-en-nl（VOL.7，刊期 2026-12-07–2026-12-13）

**结论：定稿（阻塞问题 0 个）**

校对员：round-2 独立校对（新派、怀疑视角）。校对范围：print/web PDF、`.text.md`、KIT、SYNC-LOG、8 张卡片、core-en 对照；150 题逐题抽查重推 P8 键（A–H 全分区独立重推），全部关键日期 `date -d` 核实，机械门禁全部独立重跑。工作目录 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-nl-round2/`（门禁输出均带 `r2-` 前缀）。

## 校对原因

审计快照 c（2026-12-05 17:28 UTC）指出 en-nl 是全周唯一的 REPORT-NO-SHA——round1 报告全文无 SHA，且产物已于 2026-12-05 01:05–01:07 UTC 重渲染（core-en fix6 同步），round1 报告过期。本轮即该重校，从头再做一整轮。

## 三产物 SHA（实测，2026-12-05 ~17:56 UTC）

| 产物 | 大小 | SHA-256（全 64 位） |
|---|---|---|
| print `The-Lucerna-VOL7-en-nl.pdf` | 16,975,528 B | `d5ffb81e46794ef2667b9b2c70e033e770f61622a92cace78ede6aae5efe4982` |
| web `The-Lucerna-VOL7-en-nl.web.pdf` | 1,744,618 B | `6e69e0b04fa6145edd4ff34dc34fa8a2cb620442dd9aaafc906469f52d79c2bf` |
| text `2026-w50-en-nl.text.md` | 53,287 B，1,333 行 | `c20e51a43269d4f7805caacb5c9b72c3d48710d693e5237ecb52aafacff3a6dd` |

与 SYNC-LOG（fix6 同步重渲染）所载 8 位前缀逐项相符。core-en 磁盘现状（对照）：print 16,972,612 B `5ec73ee064e10b44126e603fe460ab62832cd6e22b6dafa3fd8b0b31dd842400`；web 1,741,683 B `6206b79a7e62227b8c39ab20738e23afdeda01f51edecb23ebbc78893fe0f319`；text 53,067 B `c3344bab92a8f30adc79287193e5bb24297c4e77c05d4f2dcdf22cba9c40ab3a`——与 core-en KIT fix6 节一致。

## 缺陷（1 项，非阻塞，处置已排定）

### D1：P1 "but ITV has not confirmed the date" 一句已过期

- 位置：两处。① P1 正文（text.md:49，中栏）："And on Monday, December 7, the jungle ends — or does it? The listings say the final of I'm a Celebrity is on Monday night at 9 p.m., but ITV has not confirmed the date." ② P1 T3 盒（text.md:53）："The final is listed for Monday, December 7, at 9 p.m. on ITV1, but ITV has not confirmed the date."
- 证据（本轮新鲜核实，2026-12-05）：bet365 新闻（约 12 月 3 日更新）："After weeks of speculation, ITV have now officially confirmed the date of this year's I'm a Celeb final, with the series scheduled to conclude on Monday 7th December"；radioessentials（12 月 1 日稿）："ITV confirming this year's final will take place on Monday December 7 at 9pm"；Capital / CST Online / tvradar 均列决赛为 12 月 7 日周一 21:00–22:40 ITV1/ITVX。该句在 round1 付印时（12 月 1 日）为真，现已过期。
- 定性：缺陷——当前印文与事实不符。但**非阻塞**，理由三条：① 属 core-en 继承项（core-en text.md:47/51 同句），fan-out 无权改 frozen 英文；② 处置已排定：T3 补填时同步修订该句，补填后强制完整一轮全量校对（本报告 §TO-FILL）；③ 先例：en-zh-cn round3 O2 对同一句作相同处置，该版结论定稿。
- 修法（补填轮必做，缺一不可）：补填 T3 时，T3 盒整盒重写为已确认的日期+冠军；**同时**修订正文句（text.md:49）——该句在 T3 盒之外，只改盒子修不到它。两处均改为已确认的表述，补填后重校时逐字复核。
- 注意：D1 不由本轮产物修复——本轮不改 core、不重渲染。

## 已知项（不阻定稿，填数轮处理）

### 已知-1：TO-FILL T1–T4（4 处，按设计未填）
- 位置：P1（SPOTY 冠军 T1）、P5（Strictly 半决赛名单 T2）、P1（丛林决赛 T3）、P4（Matchweek 15 赛果 T4）。
- 证据：`.text.md` 中 TO-FILL 4 处（T1–T4 各 1）、"TO BE FILLED IN" 4 处；print/web PDF 文字层各 4 处，一致。结果产生日为 12-06/07/12–14，填数轮事项。
- 修法：填数轮按实际结果填入，勿编造；填 T3 时同步修订 D1 两处；填数后须再做完整一轮全量校对。

### 已知-2：P1 spill `Palace. (p. 5)` +10.40px（round1 已知-2，无变化）
- 位置：P1 IN BRIEF 框，末行超出框底 10.40px。
- 证据：`spill_sweep.py` 本版 1 处 SPILL（34 boxes，155 candidates，1 SPILL，154 OBSERVE）；core-en 同法重跑复现完全相同的 1 处 SPILL（同一盒、同一行、同一 +10.40px），属 core-en 继承项。卡片目视：该行贴框缘，与下方 LIGHTNING QUIZ 带无碰撞，阅读无碍。
- 修法：填数轮随 core-en 一并处理。

## 已关闭（round1 缺陷清零核查）

### 已关闭-1：Q126 双正确答案（round1 已知-3）—— fix6 已修，五层落地
- 新题干在位：`The energy bill rises by how much money... A. 26% · B. £443 · C. £100`——`.text.md:959`、SVG p8、print P8、web P8、卡片 P8（目视）五处一致；键 B，荷兰语注 `126. B (rekening: +£443)`（`.text.md:1285`、P8 答案附录）。
- 旧题干 `The energy bill rises by...` 零残留（text.md / 全部 SVG / print 文字层均 0 命中，"energy bill rises by" 仅新题干 1 处）。
- Q83 未动：`The bill rises by... A. £100 · B. £443 · C. £274`（`.text.md:703`），键 B £443，练习账单数 £80+£63=£143/月、×12=£1,716/年无误。
- 唯一正确答案验证：Ofgem 2027-01-01 起典型账单 £1,723 → £2,166，涨幅 +£443；新题干问"how much money"，26% 为百分比、£100 为补贴额，均非金额涨幅——仅 B 正确。双答案已消除。

### 已关闭-2：round1 报告无 SHA——本轮补全
- 本报告载三产物全 64 位 SHA（见上表），与磁盘实测一致；审计 c 的 REPORT-NO-SHA 分类自本报告起失效。

## 与 round1 产品的异同（重渲染 vs 内容改动）

round1 报告未载 SHA，无法逐字节比对；但内容差异可由产物尺寸与 SYNC-LOG 精确锁定：

| 产物 | round1 时（KIT Deliverables 节，fix6 前） | 本轮实测（fix6 后） | 差值 |
|---|---|---|---|
| print | 16,975,513 B | 16,975,528 B | +15 B |
| web | 1,744,605 B | 1,744,618 B | +13 B |
| text | 53,272 B | 53,287 B | +15 B |
| print/web 文字层 | 48,354 B | 48,369 B | +15 B |

- **唯一内容改动：Q126 题干**——"how much money"（含前导空格共 15 字符）即 +15 B 的全部来源；text.md 与 core-en text.md 的差异仍为讲解层 + 该题干（freeze diff 新增 Latin 273、新增 CJK 9，全与 round1 一致）。
- 其余差值（web PDF +13 B vs 文字层 +15 B）为 webpdf.py 字体子集化非确定性所致，文字层逐字节一致——属重渲染所致，非内容改动。
- 结论：相对 round1 产品，本轮产品 = fix6 同步重渲染 + 仅 Q126 一处内容改动；其余内容与 round1 校对过的产品一致。

## en 核心 fix4 / fix5 在位核查

- **fix4 R4-F1（P3 Q34 提示词）**：题干 `The counting week (open) ___ on December 18.` 在位（text.md:379、SVG p3、print PDF）；键 "opens"，注 "open → opens" 未变。卡片 P3 目视在位。
- **fix4 R4-F2（85th minute）**：本版 `85th` 共 5 处——正文 ×2（text.md:445 同行两处）、Q47 选项（:471）、Q52 题干（:485）、P7 金句（:839）；`86th` 0 处（text.md / 全部 SVG / print 文字层）。core-en 为 6 处，差 1 处为 Q47 答案注——本版译为荷兰语 `de winnende try was in de 85e minuut`（text.md:1127），属预期翻译，非缺失。
- **fix5 R5-F1（P1 SEARCHES 副标题）**：已为缩短版的荷兰语译文 `Waar de wereld naar zoekt`（SVG p1，x=1461.5, y=694），在 panel 内，无溢出；旧长副标题 0 残留。

## 观察（2 项，不阻定稿）

### 观察-1：P7 Readers' Corner 英文段落未载入，标题无荷兰语注（round1 观察-1，无变化）
- freeze diff 复核：P7 `removed_strings` 35 条仍为英文社内段落（"VOL.6 promised real letters from VOL.7."、"No letters arrived by press time. …"、"This letter is written by the editor, only to show the shape. …" 等）及英文家具/说明被荷兰语替换；其余各页移除均为英文家具被荷兰语替换，无正文删改。属 W50 全周一致格式，非本版单版错误；荷兰语译文准确完整，VOL.6→VOL.7→VOL.8 承诺链连续正确。不由本版定夺，沿用 round1 处置（请协调员确认全周设计）。

### 观察-2：KIT 正文 Deliverables 节 SHA 陈旧（本轮新增，文档问题）
- KIT 正文 "Deliverables" 节仍列 fix6 前三产物 SHA（print `de6c48a1…` / web `c806ffe1…` / text `2d1fd256…`）及 fix5 时期 core fingerprint（core print `d7ae494e…`），与磁盘不符；以 KIT 内 "Sync: core-en fix6" 节（`d5ffb81e…` / `6e69e0b0…` / `c20e51a4…`）及 core-en KIT fix6 节为准。须 KIT 更新，不阻定稿（产物本身正确，SYNC-LOG 记录完整）。

## 事实抽查（本轮新鲜核实，2026-12-05）

- I'm a Celebrity 2026 决赛：ITV 已正式确认，12 月 7 日周一 21:00–22:40 ITV1/ITVX（bet365、Capital、radioessentials、tvradar、CST Online 一致）——即 D1。
- 日期 `date -d`（Europe/London）：2026-12-07 周一、12-13 周日、12-12 周六、12-06 周日、12-11 周五、12-18 周五、12-21 周一、12-24 周四、12-25 周五、12-19 周六、11-25 周三、11-27 周五、11-29 周日，全部正确。
- 其余事实沿用 round1 的 2026-12-01 新鲜核实（橄榄球决赛、WWC 2035、SPOTY、Strictly、飞镖、圣诞冠军单曲、Ofgem、Poundland、火车时刻表、Royal Mail、课纲改革等），本轮未发现与 round1 结论冲突的新情况（D1 除外）；P8 键重推（见下）与正文数字逐项一致。

## P8 键逐题重推（112–150，独立重推，不抄答案附录）

- **A 完形 112–119**：112 Sunday（12 月 13 日为周日）✓；113 writes（She + 三单）✓；114 starts（timetable 单数）✓；115 have（trains 复数）✓；116 start（darts 复数）✓；117 writes✓；118 change（shops 复数 + every day）✓；119 watches✓。
- **B 选择 120–128**：120 C（128 人）✓；121 B（Sun, Dec 13）✓；122 C（48 队）✓；123 B（Sat, Nov 28，英国上映日）✓；124 A（Fri, Dec 18）✓；125 B（计分周 12-18 至 12-24 23:59 截止）✓；126 B（£443，见已关闭-1）✓；127 D（Nov 25）✓；128 A（Sat, Dec 12）✓。
- **C 阅读 129–132**：129 B（Manchester 教师）✓；130 C（Monday, December 7）✓；131 C（a dart）✓；132 B（SPOTY）✓。
- **D 句子 133–136**：133 "The final will start at 5:45 p.m."✓；134 "France beat South Africa 40–34."✓；135 more✓；136 "The bid was passed by acclamation."✓。
- **E 复述 137–140**：开放题，附录示例与正文一致（Salford / Monday / 26% / December 18）✓。
- **F 配对 141–144**：final→c（last game）、shortlist→d（list of final names）、timetable→b（list of train times）、try→a（five points）✓。
- **G 对话 145–149**：145 Christmas✓；146 Monday（First Class 末日 12 月 21 日周一）✓；147 Friday（12 月 18 日为周五）✓；148 stamps✓；149 tomorrow✓。
- **H 写作 150**：开放题，模范作文 97 词（KIT 称 80–100 词，符）✓。
- registry（150 条）vs 答案附录：150/150 键一致；每页题数 10/17/18/18/18/18/12/39，合计 150；P8 分区 A 112–119、B 120–128、C 129–132、D 133–136、E 137–140、F 141–144、G 145–149、H 150，共 39。

## 机械门禁（全部独立重跑，输出见 scratch 目录 `r2-` 前缀文件）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core 自复现） | 8/8 SVG 逐字节一致（`r2-freeze-baseline.log`） |
| freeze diff（core vs 本版） | 新增 CJK 共 9，全为 U+3000（P1 2 个、其余每页 1 个，家具分隔符）；新增 Latin 273，全为荷兰语讲解层；removed_strings 均为英文家具/说明被荷兰语替换，无正文删改（`r2-freeze-diff-nl.json`） |
| p8 extract（本版 P8） | noted set 74/150（`r2-p8-extract-nl.json`） |
| p8 compare（core vs 本版） | CLEAN，missing=[]，extra=0，keydiff=[150]（Q150 key 翻译，合法）（`r2-p8-compare-nl.json`） |
| occlusion audit（真实审计，带 `--core`） | 0 flags，core 0，NEW vs core 0（`r2-occlusion-nl.json`） |
| boxtitle_check | 0 DEFECT，0 OBSERVE，0 marginal（20 标题，193 正文行）（`r2-boxtitle-nl.log`） |
| spill_sweep | 本版 1 SPILL（P1，已知-2）；core-en 同法复现相同 1 处（`r2-spill-nl.log` / `r2-spill-core.log`） |
| print/web 文字层 | `pdftotext` 各 48,369 B，`cmp` 逐字节一致，均为 8 页（`r2-print.txt` / `r2-web.txt`） |
| P8 最小字号 | PyMuPDF 实测 P8 287 spans，最小 11.25pt，0 spans < 11.25pt，达 SOP §1.1 目标 11.25pt（`r2-p8-font.log`） |
| .text.md ↔ PDF 文字层 | 答案附录 150 题号齐全；抽查 key（126. B、47. A、34. opens、150.）均在 P8 文本中；TO-FILL 4 处 md 与 PDF 一致；"ITV has not confirmed the date" 归一化后 print 文字层 2 处（正文 + T3 盒，见 D1） |

## 卡片目视（8 张全看）

P1–P8：无溢出、重叠、页脚侵入、截字。P1 SEARCHES 副标题荷兰语译文在框内；P1 IN BRIEF "Palace. (p. 5)" 行贴框缘（已知 spill，阅读无碍，与下方 LIGHTNING QUIZ 带无碰撞）。P3 Q34 "(open)"、Q32 "618 films" 干扰项在位；P4 "85th minute" ×2、Q47/Q52 在位，T4 盒在位；P5 T2 盒在位；P6 练习账单 £80+£63=£143、Q83 未动；P7 金句 8 句、"85th minute" 金句在位；P8 Q126 新题干在位，答案附录清晰，150 题齐全。目视无缺陷。

## 填数轮必做事项（本轮结论的条件）

1. 按实际结果填 T1–T4，勿编造。
2. 填 T3 时同步修订 D1 两处（T3 盒 + P1 正文句），均改为已确认的表述。
3. 填数后须再做完整一轮全量校对，方可付印。

## 未做事项（按任务红线）

未改版文件、未 commit、未 push、未跑 `lint --write`、未取渲染锁、未直接 import 本版 `content*.py`。无须渲染的门禁缺口：无。
