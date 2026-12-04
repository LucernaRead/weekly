# W50 ja-en proofread round1 报告

- **刊期**：2026-12-07–2026-12-13，**VOL.7**
- **校对员**：round1 独立校对（subagent）
- **日期**：2026-12-02
- **范围**：`production/2026-w50/2026-w50-ja-en/` 全量（源码 / SVG / print PDF / web PDF / .text.md / ABSTRACT.txt / WEEKLY-KIT.md）
- **前置**：本版由 core-ja round4 状态 fanout（2026-12-01 建版）；core-ja fix1（F1「6戦の合計点」→「2戦の合計点」）与 round5 定稿均在 2026-12-02 完成，**晚于本版建版**。本轮核查 fix1 是否落入本版。
- **结论：未定稿（1 个问题）**

> 唯一问题是 F1（GP 系列赛积分定义）以定稿前旧版形态完整继承在本版：P6 定义框、P8 配对选项 a、P8 答案 143 简析三处仍为「6戦 / 6 matches」，与 core-ja round5 定稿不一致。修法与 core fix1 完全相同（三处源码 6→2 + 重渲染）；修后须按 SOP §8 再走一整轮全量校对。

## 0. 三产物 SHA 核实

| 产物 | 字节 | SHA-256 | 核对 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-JA-EN.pdf` | 19,410,704 | `980b13e4e9d23c659a530d3ca65d621a1deccbef2f364ca18fcb98d837bbd270` | ✓ 与 KIT §3 一致 |
| web PDF `Lucerna-VOL7-JA-EN-web.pdf` | 2,317,589（< 7 MB） | `40383bc706f33cac22fb2aa00274ba4e29027f4376313ff69b2108fc80cf8c11` | ✓ 与 KIT §3 一致 |
| `.text.md` `2026-w50-ja-en.text.md` | 52,341（3989 行 + 末行无换行，KIT 记 3990 行） | `cc21f41d7f05ebf40132fb26acc81f2de4c9a010c974fc7ccc0c21721e2175a5` | ✓ 与 KIT §3 一致 |

## 1. 问题清单

### 问题 1（唯一）：F1「6戦の合計点」完整继承——GP 系列赛积分定义错误

ISU 花滑大奖赛每人最多参加 2 站，系列积分 = 2 站合计（core-ja FIX1-LOG §1.2：ISU 官方 "maximum of two events"、報知原文「2戦合計」；本报图表上限 30 = 15+15 只在 2 战合计下自洽）。本版三处仍为 6 战：

| 层 | 检查 | 结果 |
|---|---|---|
| 源码 | `content56.py:155`「シリーズポイント — 6戦の合計点」；`content8.py:80` F 组选项 a「6戦の合計点」；`content8.py` 答案 143 注「シリーズポイント = the total points from 6 matches a」；`6戦`/`6场` = 3 处 | ✗ 应为 2 戦 / 2 matches |
| SVG（去标签文本） | P6 ×1「6戦の合計点」；P8 ×1「6戦の合計点」+ ×1「6 matches」；`2戦`/`2 matches` = 0 | ✗ |
| print PDF（`pdftotext`） | 「6戦の合計点」×2；`2戦` ×0 | ✗ |
| web PDF | 与 print 完全相同 | ✗ |
| `.text.md`（换行展平后） | 「6戦の合計点」×2（第 2489、3559 行，行尾 "6" + 行首 "戦の合計点" 断行）；「6 matches」×1 | ✗ |

独立佐证（四路同指）：

- `verify_fanout_ja.py en`：**problems=1**——`content8.py: frozen rights changed: '2戦の合計点' -> '6戦の合計点'`（其余 0 残留中文源串、冻结角色全部一致）。
- 注册表对照（本轮 AST 注册表 vs core round5 注册表）：冻结字段（题号/页/级别/类型/键/题面/配对右项）**唯一差异就是 F 组右项** `2戦` → `6戦`（Q141–144 共用同一右项表）。
- freeze diff：对 **post-fix1 核心**为新增 Latin 418 串，对 **pre-fix1 核心快照**（`svg-prefix-fix1`）为 417 串——与 KIT §3/§4 的 417 逐字重合；差的 2 串正是 F1 碎片（P6「— 6」、P8「a. 6」）。即 KIT 的 417 是以定稿前核心为基线，未能暴露 F1；以定稿核心为基线即多出 F1 痕迹。
- 卡面目检：P6 右栏「GPのポイント」框与 P8 F 组 a 选项肉眼可见「6戦の合計点」（见 §6）。

影响范围：仅定义句本身错误。数字类题目不受影响：图表 30/30/28/28/24、Q52–56、Q88–97、Q93（30−28=2）均在 2 战合计下成立；答案键不变（F 组仍为 c/b/a/d，Q143 键仍为 a）。修法：照 core fix1，三处源码 6→2（`content56.py:155`、`content8.py:80`、`content8.py` 答案 143 注 "6 matches"→"2 matches"），重渲染三产物，另起一轮全量校对。

## 2. 150 题逐题重推——除问题 1 外全部通过

- AST 提取（`ex_audit-en1.py`，不执行源码）：**TOTAL 150**；按页 10/18/18/18/18/18/12/38；级别 A2 48 / B1 75 / B2 27；题型 fill-in 50 / multiple choice 51 / matching 12 / sentence building 8 / true-false 11 / cloze 13 / translation 4 / writing 1；与 core round5 逐项一致（题型名为英译，计数相同）。
- 单选题键分布：64 题（51 三选 + 13 二选）A 24 / B 23 / C 17 = 三选 A17/B17/C17 + 二选 A7/B6，与 KIT 一致，未回退。
- 注册表答案键 vs P8 印出答案键：**149/149 一致**；唯一差异 Q150（注册表「（open task — model text below）」vs P8「✓」——开放写作题，预期差异）。
- P8 印刷注释集 `p8.py extract`：**150/150**；`p8.py compare` vs core P8：**CLEAN**，keydiff=[137, 138, 139, 140]（E 节翻译题，英译键，预期；与 W49 一致）；自比对 CLEAN，keydiff=[]。
- 逐题重推要点（1166 视觉行 + 注册表全文已通读）：Q50 干扰项 B「219.02」为 AFP 通稿误值（键 C「305.31」无歧义）；Q30 干扰项 A「堺雅人と芦田愛菜」实为红白主持人（键 B 无歧义）；Q61 ×（12月13日无比赛/展演）、Q62 ○（日本女子占前三）、Q63 ○（三浦佳生 28 分第 2）、Q64 ×（12 月是赛季中段）、Q98 × / Q99 ○ / Q100 ○、Q113–120 曜日完形、Q129–132 阅读、Q133–136 造句、Q137–140 翻译、Q141–144 配对（流行語 c / 年賀状 b / シリーズポイント a / 締切 d，键对、唯定义句错）、Q145–149 对话完形（Q146「聞き」正确ます形词干；Q148「きれい」正确な形容词谓语）、Q150 范文。
- **H 范文 Q150 字数独立重数：175 字**（MODELO 8 句去空格后 `len = 175`，150–200 字区间内），与 P8 标注 "model text (175 characters)" 一致。范文文本逐字核对无误。
- 算术全验：1.2875+1.0875=2.375；5990−500=5490；30−28=2；15+15=30；15+13=28；13+11=24。
- P7 診所 4 项正确；P7 金句 8 句逐字出自本期正文，页码标注全部正确（第1/2/3/4/5/6/3/3面，见 §7）；P7 下期预告所列日期全部与 §5 核实结果一致。
- 选项换行检查（`wrap-check-en1.py`，新鲜注册表）：179 个单选选项 + 48 个配对右项，**0 失败**；28/28 权威列表整行在同一行。（注：初版脚本沿用中文题型名致 0 检出，已修正为英文题型名后重跑通过。）
- Q58（core-ja 继承项）：P4 B1 单选，键 C，「開幕」とは何ですか。A. 休みに入ること B. 大会が終わること C. 大会が始まること——题面/键/页/级别与 core round5 注册表逐字一致，注已正确译为英文 "Opening = the start of the competition"，P4 卡面在位。**无问题**（fr 家族 Q58 Lille/Marseille 式同步遗漏本版不存在）。

## 3. 机械门禁——除问题 1 外全绿

脚本 `run-gates-en1.sh`，完整日志 `gates-en1.log`（工作目录见 §10）；除 `verify_fanout_ja.py` 一处 RC=1（即问题 1）外，每门 RC=0。

| 门 | 结果 |
|---|---|
| `freeze.py baseline` | **8/8 SVG 字节一致**；shipped SVG 运行前后双哈希一致，未被改动 |
| `freeze.py diff`（定稿核心 → 本版） | 新增 CJK 14 字（见下）；新增 Latin 418 串（KIT 417 是对定稿前核心的数，差值 = F1 碎片，见 §1） |
| `freeze.py diff`（定稿前核心快照 → 本版） | 新增 Latin **417**，与 KIT §3/§4 逐字重合 |
| `p8.py extract` | 标注集 **150/150** |
| `p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**，missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 140]（预期） |
| `occlusion_audit.py` | 自测 6/6 类触发，干净对照静默；全 8 页 **0 flags**；`--core` 比对：core 0 flags，NEW vs core 0 |
| `checks-en1.py` | 8 个金句 BARE 各 ×2；禁则视觉行首命中 0；P6 图表矩形 30/30/28/28/24 |
| `bandscan-en1.py`（P1 顶条，en 版 center 含 "Weekly"） | 顶条碰撞 ok/ok；图表标签墨水末端 176.0/220.0 < 条形起点 338 |
| `sweep-en1.py` | **0 flags**（right>1890 或 y>2690） |
| `wrap-check-en1.py` | 179 选项 + 48 配对右项，**0 失败**；28/28 权威列表 |
| `lines-en1.py` | 1166 视觉行 → `ja-en-lines-en1.txt` |
| `pdf-check-en1.py` | 8 页；print/web 每页字符数一致 [2418, 2753, 2300, 2438, 2283, 2264, 3185, 9845]，总计 27,486；每页非空格字符多重集全等；**P8 最小字号 9.975 pt**（782 个跨度，0 个低于 9.75 pt 下限）；页尺寸 1462.5×2025 pt |
| `boxtitle_check.py` | 44 个标题，520 行正文，**0 DEFECT，0 OBSERVE，0 临界** |
| `spill_sweep.py` | 36 个框，128 个候选，**0 SPILL**，128 OBSERVE（仅信息性；含已修复的宝くじ gloss 单行在位） |
| `pdftotext` 三模式 print vs web | 默认 50,073 B / `-layout` 100,532 B / `-raw` 49,103 B，三模式均逐字节一致（`cmp` RC=0）；web PDF 2,317,589 B < 7 MB |
| `verify_fanout_ja.py en` | **problems=1**——F 组右项 `2戦` → `6戦`（即问题 1）；无残留中文源串 |

freeze diff 新增 CJK 14 字裁定（与 KIT §5 一致）：U+3000 ×11（页脚/刊头全角分隔符与日文栏目名）、語 ×1（P1 `流行語`，英文注中引用的日文词）、ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留。

## 4. 日期核实——21 个日期全部一致

`date -d`（Asia/Tokyo）逐项核对：12/1 火、12/2 水、12/3 木、12/4 金、12/5 土、12/6 日、12/7 月、12/9 水、12/10 木、12/12 土、12/13 日、12/14 月、12/19 土、12/20 日、12/23 水、12/27 日、12/31 木、2027-01-01 金、2027-02-13 土、2027-06-06 日、2027-06-07 月——与文中全部星期标注一致，**0 不符**。

## 5. 事实新鲜核查——除问题 1 外全部确认，无矛盾

2026-12-02 联网核查（core round5 已于同日全量新鲜核查；本轮对本版关键事实做 5 项现查复核，全部一致）：

- **流行語大賞**：12/1 14:00 发表，大賞「りくりゅう」，前十含 AI暴走/酷暑日/好きすぎて滅！/ちいかわ（現象）——与正文前提一致；TO-FILL 槽位 1 仍按设计留空（填数超出本轮范围，见 §9）。
- **三省堂 今年の新語 2026**：12/1 发表，大賞「ギュられる」，2 位「ドパる」、3 位「フレネミー」——与 round5 核实一致；TO-FILL 槽位 2 仍按设计留空。
- **FNS歌謡祭 2026**：第 1 夜 12/2（水）18:30–23:18、第 2 夜 12/9（水）18:30–21:54；主持 相葉雅紀/井上清華；18:30–19:00 关东本地；第 2 夜含 Ado、Creepy Nuts、ポルノグラフィティ、スピッツ、LiSA、モナキ——与正文逐字一致。
- **M-1 2026**：半决赛 12/3（木）16:00 NEW PIER HALL，31 组（30 组 + 外卡 エバース）；决赛 12/20（日）18:30；败者复活 12/20 15:00–18:30；奖金 1000 万日元；全国 98 家 AEON 影院直播；12,663 组史上最多；ドンデコルテ止步准准决赛——与正文逐字一致。
- **GP Final**：12/10–12 重庆（ISU 官方；12/10–13 为含 Junior/展演的会期口径）；展演 12/12 晚；12/13 无赛事——与正文及 Q61 答案一致。
- 其余事实（NHK杯比分、GP 积分表、J1 赛程、年賀状日程、ボーナス月数、年末ジャンボ、今年の漢字、天皇杯、全日本フィギュア、京都灯光、KFC）与 core round5 全量核查一致，本版为冻结原文，未引入新事实。**ABSTRACT.txt**：英语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 问，事实与正文一致。

## 6. 8 版逐版目检——除问题 1 的两处可见位置外全部通过

150 dpi 卡片（`cards/p1–p8.png`，由本版 print PDF 渲染）逐版目视：

| 页 | 目检结果 |
|---|---|
| P1 | 干净。头版、TO-FILL 槽位 1–2 留空如设计、歌川広重浮世绘 + 图注 + 来源、Q7–10 单行选项、页脚完整。 |
| P2 | 干净。TO-FILL 槽位 6 留空、Q11–24 全部清晰、选项单行、无溢出。宝くじ gloss「A lottery: match the numbers, win money」单行入盒（KIT §4 修复在位）。 |
| P3 | 干净。TO-FILL 槽位 5 留空、东京塔夜景图 + 图注 + 来源、Q29–46 全部清晰。 |
| P4 | 干净。TO-FILL 槽位 4 留空、Q47–64 全部清晰；Q58 在位（见 §2）。 |
| P5 | 干净。嵐山图 + 图注 + 来源、TO-FILL 槽位 3 留空、Q65–82 全部清晰。 |
| P6 | **问题 1 可见**：右栏「GPのポイント」框印「シリーズポイント — 6戦の合計点」。其余干净：图表条形比例正确（30/30/28/28/24），标签清晰无重叠；Q83–100 全部清晰。 |
| P7 | 干净。診所 4 项、金句 8 句、下期预告完整，无溢出；讲解层全部为英文（见 §7）。 |
| P8 | **问题 1 可见**：F 组 a 选项「6戦の合計点」、答案 143 简析「the total points from 6 matches」。其余干净：150 条答案齐全清晰；H 范文 + 嵐山红叶图 + 图注 + 来源；无溢出。 |

无溢出、无重叠、无页脚侵入、无穿字线、无图注/来源缺失。嵐山图在 P5 与 P8 复用（SOP 不禁复用，core round4 已记）。

## 7. 英语目标语层与日语讲解层审计——通过

- **讲解层残留扫描**：`verify_fanout_ja.py en` 残留中文源串 0；拉丁字体（Newsreader/Noto Sans）文本含 CJK 0 处；逐串扫描全部讲解层（Note 框、词表英文释义、题干英文说明、答案英文简析、P7 金句英译、读者园地英文注）无中文/日文未译残留。de 家族 B 组 P7 gloss/Fehlerklinik 未译同类遗漏**本版不存在**：P7 診所 4 项英文说明齐全（"With 「明日」, use the future tense." / "Don’t add “です” after “ます”." / "Join two actions with the て-form." / "Put the time word first."），Frame of the week "Pattern: please post it by … ."、读者园地英文注 "A sample letter, not a real one. …" 均在位。
- **金句 8 句英译**：逐句核对，译文准确、页码正确——流行語 (p. 1)、ボーナス (p. 2)、FNS (p. 3)、GP (p. 4)、M-1 (p. 5)、Jリーグ (p. 6)、紅葉 (p. 3)、漢字 (p. 3)。
- **家具**：页脚 `Lucerna　JAPANESE WEEKLY VOL.7　Japanese text　English explanations`；页码行 `Page {n} of 8`；gloss 前缀 `Note — `；P8 分隔符 `— Page {N} —`；8 页页脚齐全。`.text.md` 中 VOL.7 ×10，VOL.6 ×1（仅「前号（VOL.6）」一处有意指代）。
- **P8 level-chip 计数**：A2 9 / B1 24 / B2 2，与核心一致。

## 8. 继承项核查

- **Q58**：见 §2，在位且与核心逐字一致。**无问题**。
- **TO-FILL 槽位 1–6**：全部按设计留空，在位状态已逐项核实——槽位 1（P1 流行語大賞结果）、2（P1 三省堂ベスト10）、3（P5 M-1 结果）、4（P4 J1 第18節结果）、5（P3 FNS 第1夜）、6（P2 ボーナス平均額）。SVG 各 1 处（P1 ×2）、`.text.md` TO-FILL ×6、print/web PDF 文本一致。**非问题**；槽位 1–2 的 12/1 结果已公开（见 §5），填数超出本轮范围。
- **fix1 五层在位核查**：**未通过**——即问题 1。源码/SVG/print PDF/web PDF/`.text.md` 五层全部仍为旧版 6 戦/6 matches，`2戦`/`2 matches` 均为 0。

## 9. 沿用注记（非问题，与 core round5 状态相同）

1. P2「中央値は、30万円台です。」——正文未注明统计总体/来源（doda 调查 11/9 口径下 20 多岁/小企业为 ¥300k，整体中位数 ¥500k；教学点在任何口径下成立；无题目考查该句）。**不计为问题**。
2. P6「大企業は年間5.2か月から5.4か月、全産業は年間4.5か月から4.7か月です。」——未逐字核实（人事院 2026 年调查民间发放月数 4.72 个月为量级佐证；无题目考查该句）。**不计为问题**。
3. P1 顶条下三色蛾 logo 的非标准色（#4F765D/#84A283/#F1E8D4/#4D72B4/#7898CD/#D7B257/#EDD17F/#34483A）与 core-ja P1 逐字节相同，为核心继承设计（SOP §1.1 刊头三色蛾），非本版引入；无金色/红褐色正文用色。**不计为问题**。
4. KIT Latin 新增串 417 与本轮对定稿核心的 418 之差，系 F1 碎片所致（见 §1、§3），不是独立问题。

## 10. 工作目录与证据

- 本轮工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-en-round1/`——`gates-en1.log`、`run-gates-en1.sh`、`ex_audit-en1.py/.json/.txt`、`freeze-diff-en1.json`、`freeze-diff-en1-prefix.json`、`p8-extract-en1.json`、`p8-compare-en1.json`、`p8-compare-self-en1.json`、`occlusion-en1.json`、`occlusion-en1-core.json`、`ja-en-lines-en1.txt`、`ja-en-text-en1.txt`、`residual-scan-en1.txt`、`print-en1-*.txt` / `web-en1-*.txt`（三模式）、`shipped-svg-before-en1.txt` / `shipped-svg-after-en1.txt`（一致）、`boxtitle-en1/`、`spill-en1/`、`bandscan-en1.py`、`sweep-en1.py`、`wrap-check-en1.py`、`lines-en1.py`、`pdf-check-en1.py`、`checks-en1.py`。
- 34 MB 的 `freeze-out-en1/`（baseline 重建副本）已按 FIX1-LOG 先例清除——可由 `freeze.py baseline` 一键复现，8 个哈希已记入 `gates-en1.log`。
- 本轮未修改任何源码、SVG、PDF、KIT 或 ABSTRACT 文件；未 commit、未 push、未跑 lint、未跑 insert.py、未发 Discord。唯一写入生产目录的文件是本报告。
