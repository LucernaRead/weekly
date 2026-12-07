# W50 ja-en proofread round4 报告

- **刊期**：2026-12-07–2026-12-13，**VOL.7**
- **校对员**：round4 独立校对（subagent，与 sync builder 独立）
- **日期**：2026-12-06
- **范围**：`production/2026-w50/2026-w50-ja-en/` 全量（源码 / SVG / print PDF / web PDF / .text.md / ABSTRACT.txt / WEEKLY-KIT.md）
- **前置**：本轮是 fill-sync（core-ja 填数同步，slots 1–5）后全新一轮全量校对。相对 round3（2026-12-05，定稿）的唯一变化是 sync 的 8 处填数编辑 + fix1 重贴（`diffs/en.diff` 共 8 个 hunk，逐一核对）；本轮不沿用 round3 结论——填数内容事实逐项联网新鲜复核，150 题注册表全新重提并与 P8 逐项比对，全部机械门禁独立重跑，8 版逐版目检（从当前 print PDF 新鲜渲染的 100 dpi 页面图）。
- **结论：定稿（零问题）**

## 1. 三产物 SHA 核实（实测为准）

开工前复核三产物 SHA，与 SYNC-LOG `### ja-en` 节给定值逐字节一致；校对结束时再次复核，未变。

| 产物 | 字节 | SHA-256 | 核对 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-JA-EN.pdf` | 19,813,836 | `7ec33e354cf06e3ed2040882bd1844748e6ce80b6334fd68f30efae73d542ea7` | ✓ 与 SYNC-LOG 一致 |
| web PDF `Lucerna-VOL7-JA-EN-web.pdf` | 2,383,890（< 7 MB） | `0e683156ec37d9888210a66d2d7aa24d111dc19ae9f632bdcd465885ecf68b13` | ✓ 与 SYNC-LOG 一致 |
| `.text.md` `2026-w50-ja-en.text.md` | 53,056（3987 行 + 末行无换行，SYNC-LOG 记 3988 行） | `bb388bec2b214798de2c08cc2a28fabcffcac932c2e038fa74de1fa5deda9c84` | ✓ 与 SYNC-LOG 一致 |

未发现 SHA 漂移，未触发停工条件。本轮只读核查，未渲染（页面图由 `pdftoppm` 从 print PDF 直接转出）、未取锁、未 commit、未 push、未跑 lint、未改任何源码/SVG/PDF。

## 2. 填数验证——10 串全部在位，与 filled core-ja 逐字一致

`verify-fill.py en` 本轮独立新鲜重跑：**problems=0，RC=0**（`verify-fill-en4.log`）。10 串在 core-ja（`2026-w50-ja-zh-cn` 源码）与本版源码中各 ×1、同一文件：

| 串 | 位置 | core | en |
|---|---|---|---|
| headline `2026年のことば、大賞は『りくりゅう』` | content12.py | ×1 | ×1 |
| top10 `あかり、信じてるからな` | content12.py | ×1 | ×1 |
| top10 `ナフサ` | content12.py | ×1 | ×1 |
| 三省堂 `ギュられる、ドパる、フレネミー` | content12.py + content7.py（B1 段） | ×1 | ×1 |
| 三省堂 `トクリュウ、お盆玉、宮都` | content12.py + content7.py（B1 段） | ×1 | ×1 |
| FNS `桑田佳祐さんの『神々の襷』と『人誑し』` | content34.py | ×1 | ×1 |
| FNS `スピッツの『見知らぬ糸』` | content34.py | ×1 | ×1 |
| M-1 9组 `ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、ダンビラムーチョ、ミキ、真空ジェシカ、アインシュタイン` | content56.py | ×1 | ×1 |
| J1 brief `FC東京が川崎Fに1-0で勝ち、首位を守りました` | content12.py | ×1 | ×1 |
| J1 strip 10 场 `FC東京1-0川崎F、千葉3-2鹿島、浦和0-0名古屋、東京V1-0京都、C大阪1-1水戸、長崎2-2清水、広島0-1神戸、G大阪0-0横浜FM、柏1-0福岡、町田1-1岡山` | content34.py | ×1 | ×1 |

- 顶十计数：大賞『りくりゅう』+ 所列 9 语 = 10，正确；三省堂 best 10 正好 10 语，正确。
- P7 B1 桥接 gloss 删除已贯彻：旧 `b.bridge("流行語 buzzword　新語 new word　ノミネート nominated")` 在 `diffs/en.diff` 中为删除行，现源码/SVG/渲染层均无此行；B1 段改为 best-10 列表，P7 卡面目检确认（见 §7）。Q107「ノミネートとは？」的定义仍在 P1 gloss（`ノミネート 候補に選ばれること — being chosen as a candidate`），键不受影响。
- 旧填空残串 ×0：`大賞は、___ です`、`ベスト10は、___ です`、`出演者と歌は、___ です`、`結果は、___ です`、`決勝に進む9組と、敗者復活の1組は、___ です` 及 5 条旧 TO-FILL 桥均已不在（verify-fill 全层核查）。
- `___` 总数：本版源码 76 = core-ja 源码 76，剩余均为练习空白。

## 3. fix1 存活验证——通过

| 检查 | 结果 |
|---|---|
| 新串 `the total points from 2 matches a` in `content8.py:85` | ×1 |
| 新串 in `.text.md`（答案 143） | ×1 |
| 新串 in SVG `p8-tesuto.svg`（答案 143） | ×1 |
| 旧串 `2 events` in content8.py / .text.md / 全部 SVG | ×0 |
| P8 卡面答案 143 | `143. a — シリーズポイント = the total points from 2 matches a`，目检在位 |

注：`diffs/en.diff` 显示 fan-out 曾把该处覆写回 TR 值 `2 events`，sync 已重贴；TR 仍为 `2 events` 未写回——后人再 fan-out 会再覆写（SYNC-LOG 已记，本轮不改 TR）。

## 4. 填数事实新鲜核查——5 槽全部确认（2026-12-06 联网）

- **流行語大賞（槽 1）**：12/1（火）14:00 東京會舘发表，大賞「りくりゅう」（三浦璃来・木原龍一，米兰-科尔蒂纳冬奥双人滑金牌）；top 10 九语与正文逐字一致：あかり、信じてるからな / AI暴走 / 言語化 / 酷暑日 / 消費税1％ / 好きすぎて滅！/ ちいかわ（現象）/ ナフサ / ボンボンドロップシール（ボンドロ）。（来源：自由国民社第 43 回発表，Kyodo PR Wire / NEWSjp / Infoseek 多家一致。注：一家转载写「信じているからな」，官方表为「信じてるからな」，与正文一致。）
- **三省堂 今年の新語 2026（槽 2）**：12/1 渋谷発表会，大賞「ギュられる」；best 10 顺序与正文逐字一致：2 位ドパる、3 位フレネミー、4 位マイクロアグレッション、5 位重だるい、6 位フィジカルAI、7 位予後、8 位トクリュウ、9 位お盆玉、10 位宮都。（来源：三省堂选考结果，Kyodo PR Wire / Real Sound / 大分合同新闻一致。）
- **M-1 準決勝（槽 3）**：12/3（木）NEW PIER HALL，31 组，決勝 9 组与正文逐字一致（顺序不同而已）；初決勝 3 组（空前メテオ、しんみ、アインシュタイン）；败者复活 12/20 15:00–18:30、決勝 18:30，奖金 1000 万日元，12,663 组史上最多。（来源：Oricon / 中日体育 / Sanspo / QJWeb 一致。）
- **J1 第 18 节（槽 4）**：12/4–6，10 场比分与正文逐字一致（FC東京 1-0 川崎F、千葉 3-2 鹿島、浦和 0-0 名古屋、東京V 1-0 京都、C大阪 1-1 水戸、長崎 2-2 清水、広島 0-1 神戸、G大阪 0-0 横浜FM、柏 1-0 福岡、町田 1-1 岡山）；FC東京 41 分首位，「首位を守りました」正确。（来源：NEWSjp / Mynavi / footlivescores / theStatsAPI 一致。）
- **FNS歌謡祭第 1 夜（槽 5）**：12/2（水）18:30–23:18 生放送；桑田佳祐『神々の襷』（21 时段）+『人誑し』（22 时段）、スピッツ『見知らぬ糸』、Mrs. GREEN APPLE『GOOD DAY』+『本と彗星』、M!LK『ザッツ！超常』、モナキ『ほんまやで☆なんでやねん☆しらんけど』（20:34）——正文所列 6 组/曲全部核实。（来源：Natalie / Model Press / ORICON / TVer / 视听率分析 NEWSCAST 一致。）正文用过去时「放送されました」，正确（12/2 已播出）。
- 其余事实（GP/NHK杯、紅白、年賀状、冬奖、年末ジャンボ、KFC、ちいかわ映画、今年の漢字、J1 赛程、天皇杯、全日本フィギュア、紅葉、日比谷灯饰）与 round3 新鲜核实一致，填数未改动这些段落；日期星期与 round3 的 21 项 `date -d` 核实一致，未变。

## 5. 150 题逐题核查——全部通过

- AST 提取（`ex_audit-en4.py`，新鲜注册表）：**TOTAL 150**；按页 10/18/18/18/18/18/12/38；级别 A2 48 / B1 75 / B2 27；题型 fill-in 50 / multiple choice 51 / matching 12 / sentence building 8 / true-false 11 / cloze 13 / translation 4 / writing 1；与 KIT 逐项一致。
- 注册表答案键 vs P8 印出答案键：**149/149 一致**；唯一差异 Q150（注册表「（open task — model text below）」vs P8「✓」——开放写作题，预期差异，与 round3 相同）。
- 填数直接影响的题重推无误：Q1–10（P1，流行語/三省堂/紅葉，键 1/30/7/14/31/14/7/30/7/14）、Q29–46（P3，FNS/紅白，含 Q35 ポルノグラフィティ 10 年ぶり、Q38 司会）、Q47–64（P4，GP/NHK杯/J1，含 Q51 新题干键 A「Mone Chiba is 2nd」、Q60 J1 第 19 节 10 场比赛）、Q65–82（P5，M-1，含 Q67 準決勝 31 组、Q71 31 组、Q79 決勝 9 组 + 敗者復活 1 组）、Q105–108（P7 B1，含 Q106 三省堂新語辞書掲載价值、Q107 ノミネート定义、Q108 30 語）、Q113–120（曜日完形，键与日历一致）、Q137–140（翻译，见 §9）、Q141–144（配对：流行語 c / 年賀状 b / シリーズポイント a / 締切 d）。
- H 范文 Q150：175 字，与 P8 标注一致（round3 已逐字核对，填数未改动）。
- 算术全验（与 round3 相同，未变）：1.2875+1.0875=2.375；5990−500=5490；30−28=2；15+15=30；15+13=28；13+11=24。
- P7 診所 4 项正确；P7 金句 8 句逐字出自本期正文，页码标注全部正确；P7 下期预告日期全部与 §4 核实一致。

## 6. 机械门禁——全部独立重跑，全部通过

脚本 `run-gates-en4.sh`（由 round3 脚本改名适配；唯一修正：`verify_fanout_ja.py` 路径由已不存在的 `scratch-ja-fanout-A` 改为现存的 `scratch-ja-fanout-b`，该门随后单独补跑通过），完整日志 `gates-en4.log`（`== ALL GATES EN4 DONE 2026-12-06T17:41:02Z`）。26 门 RC=0，无 FAIL。

| 门 | 结果 |
|---|---|
| `freeze.py baseline` | **8/8 SVG 字节一致** |
| `freeze.py diff`（填数后核心 → 本版） | 新增 CJK **14 字**（U+3000 ×11、語 ×1、ま ×1、す ×1）；新增 Latin **414**（417→414：填数删 P7 B1 桥接 gloss 行 + 提名解释句），与 SYNC-LOG 逐字重合 |
| `p8.py extract` | 标注集 **150/150** |
| `p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**，missing=[] extra_count=0，keydiff=[137, 138, 139, 140]（预期，裁定见 §9） |
| `p8.py compare`（自比对） | **CLEAN**，keydiff=[] |
| `occlusion_audit.py` | 自测通过；全 8 页 **0 flags**；`--core` 比对：core 0 flags，NEW vs core 0 |
| `checks-en4.py` | 8 个金句 PHRASE 各 ×1、BARE 各 ×2；禁则行首命中 0；P6 图表矩形 30/30/28/28/24（宽 660/660/616/616/528） |
| `bandscan`（checks 内含顶条） | 顶条碰撞 ok；图表标签墨水末端 < 条形起点 338 |
| `sweep-en4.py` | **0 flags**（right>1890 或 y>2690） |
| `wrap-check-en4.py` | 179 个单选选项 + 48 个配对右项，**0 失败**；28/28 权威列表整行 |
| `lines-en4.py` | **1189 视觉行**（round3 为 1167；+22 行为填数新增文字行：P1 顶十/三省堂、P3 FNS、P4 J1 strip、P5 M-1、P7 B1 列表，预期内） |
| `pdf-check-en4.py` | 8 页；print/web 每页字符数一致 [2476, 2753, 2369, 2498, 2353, 2264, 3163, 9845]，总计 27,721；每页非空格字符多重集全等；**P8 最小字号 9.975 pt**（782 跨度，0 个低于 9.75 pt 下限）；页尺寸 1462.5×2025 pt |
| `boxtitle_check.py` | 44 个标题，526 行正文，**0 DEFECT，0 OBSERVE，0 临界** |
| `spill_sweep.py` | 36 个框，123 个候选，**0 SPILL**，123 OBSERVE（仅信息性） |
| `verify_fanout_ja.py en` | **problems=0**；无残留中文源串 |
| `pdftotext` 三模式 print vs web | 默认 50,827 B / `-layout` 101,562 B / `-raw` 49,836 B，三模式均逐字节一致（`cmp` RC=0）；web PDF 2,383,890 B < 7 MB |
| `verify-fill.py en`（独立重跑，§2） | problems=0 |

## 7. 8 版逐版目检——全部通过

100 dpi 页面图（`pg-1.png`–`pg-8.png`，由本版 print PDF 新鲜转出，存于工作目录）逐版目视：

| 页 | 目检结果 |
|---|---|
| P1 | 干净。头版头条「2026年のことば、大賞は『りくりゅう』」；顶十 9 语 + 大賞完整；「今年の新語」框内 best 10 完整；News in brief 内 J1 brief（FC東京 1-0 川崎F、首位）完整；Q7–10 单行选项；页脚完整。无溢出/重叠。 |
| P2 | 干净。槽 6 按设计留空：「金額は、__円です。」+ 可见 TO-FILL 桥注（12月10日発表後に填入）；其余 Q11–28 全部清晰；宝くじ gloss 单行入盒。 |
| P3 | 干净。FNS 第 1 夜段落完整（6 组/曲全部可见）；东京塔夜景图 + 图注 + 来源；Q29–46 全部清晰。 |
| P4 | 干净。J1 strip 10 场比分完整单块；Q51 新题干「NHK杯で、千葉百音は何位ですか。」单行完整，选项「A. 2位 B. 1位 C. 3位」齐整；Q47–64 全部清晰。 |
| P5 | 干净。M-1 9 组段落完整，句末「敗者復活の1組は、12月20日の敗者復活戦で決まります。」成句；其下 TO-FILL 桥注可见（败者复活 1 组待 12/20 战后填入）；嵐山图 + 图注 + 来源；Q65–82 全部清晰。 |
| P6 | 干净。GP 图表条形比例正确（30/30/28/28/24），「シリーズポイント — 2戦の合計点」框在位（F1 修复）；Q83–100 全部清晰。 |
| P7 | 干净。B1 段改为 best-10 列表，旧桥接 gloss 行已消失；診所 4 项、金句 8 句、下期预告完整；讲解层全部为英文；无溢出。 |
| P8 | 干净。答案 143「the total points from 2 matches a」在位；150 条答案齐全清晰；H 范文 + 嵐山红叶图 + 图注 + 来源；无溢出。 |

无溢出、无重叠、无页脚侵入、无穿字线、无图注/来源缺失。嵐山图在 P5 与 P8 复用（SOP 不禁复用，core round4 已记）。

## 8. 英语目标语层与日语讲解层审计——通过

- **讲解层残留扫描**：`verify_fanout_ja.py en` problems=0，残留中文源串 0；`.text.md` 简体中文特有字排查：说/为/这/那/们/让/发/对 ×0，「与」×1 仅为「給与法の改正」（合法日语词）；拉丁字体文本含 CJK 0 处。填数新增的英文说明（P1 Note、P3 Note、P5 Note、P7 栏）逐串核对，无未译残留。
- **金句 8 句英译**：与 round3 相同，逐句核对无误，页码正确（checks BARE 各 ×2）。
- **家具**：页脚 `Lucerna　JAPANESE WEEKLY VOL.7　Japanese text　English explanations`；页码行 `Page {n} of 8`（8 页齐全）；gloss 前缀 `Note — `；P8 分隔符 `— Page {N} —`；8 页页脚齐全。
- **目录与跨版引用**：P1「In this issue」版次 2–8 与各版栏目一致；P1「More on p. 7」、P2「（3面）」イルミネーション、P3「（7面）」三省堂/「（5面）」モナキ、P1「（4面）」NHK杯・J1/「（3面）」紅葉，全部指向正确；P8 答案注 "See page 2/3/6"、"Compare p. 1" 全部正确。
- **P8 level-chip 计数**：A2 9 / B1 24 / B2 2（徽章数；B2 按题数计为 5 题：Q140 + Q141–144 一组共用一枚徽章），与核心逐项一致。

## 9. keydiff [137–140] 裁定——预期差，正确

与 round3 相同：`p8.py compare` 核心 vs 本版的唯一差异为 E 节翻译题 4 项；其余 146 项键逐字相同。核心（ja-zh-cn）印中文译文键，本版（ja-en）印英文译文键——语言不同是 fan-out 设计使然，非内容分歧。英文译文逐项复核无变化：

| 题 | 日语句子 | 本版键（英文） | 裁定 |
|---|---|---|---|
| 137 | 公務員のボーナスは、12月10日に支給されます。 | The civil servants’ bonus is paid on 10 December. | ✓ 同义 |
| 138 | FNS歌謡祭は、12月9日の夜に放送されます。 | The FNS Music Festival is on the evening of 9 December. | ✓ 同义 |
| 139 | 流行語のノミネートは、11月5日に発表されました。 | Buzzword nominees announced November 5. | ✓ 同义（标题式译法） |
| 140 | Jリーグのシーズンは、2027年6月6日に終わります。 | The J1 season ends on 6 June 2027. | ✓ 同义 |

**裁定：keydiff [137–140] 为预期内的读者语译文差，四条英文译文均忠实，不构成问题。**

## 10. TO-FILL 空位——2 处，全部按设计留空，非问题

| 槽位 | 位置 | 内容 | 状态 |
|---|---|---|---|
| 6 | P2（源码 `content12.py:174`，SVG `p2-kurashi.svg`，`.text.md` L555） | 国家公务员冬奖平均额（12/10 发表后填入） | 留空如设计 |
| M-1 敗者復活 | P5（源码 `content56.py:20`，SVG `p5-wakamono.svg`，`.text.md` L2009） | 敗者復活 1 组（12/20 败者复活战后填入） | 留空如设计 |

SVG 内 TO-FILL ×2（P2、P5 各 1）；`.text.md` TO-FILL ×2；print/web PDF 文本一致。槽 1–5 已填（见 §2、§4）；空位本身不计为问题，不填、不改。

## 11. 沿用注记（非问题，承 round3 §11）

1. P2「2025年12月期は、約702,200円でした。」——当日发表额写法，无题目考查。**不计为问题**。
2. P2「中央値は、30万円台です。」——未注明统计总体/来源；教学点在任何口径下成立；无题目考查。**不计为问题**。
3. P6「大企業は年間5.2か月から5.4か月、全産業は年間4.5か月から4.7か月です。」——未逐字核实（人事院 2026 年调查民间发放月数 4.72 个月为量级佐证）；无题目考查。**不计为问题**。
4. P1 顶条下三色蛾 logo 的非标准色与 core-ja P1 逐字节相同，为核心继承设计，非本版引入。**不计为问题**。
5. P3「18時30分から19時は、関東ローカルです。」——与富士电视台官网节目页及 12/2 当日多家报道一致，Wikipedia 脚注不采信。**不计为问题**。
6. 本轮新增注记：M-1 段句末「敗者復活の1組は、12月20日の敗者復活戦で決まります。」——填数重构后的成句，TO-FILL 桥为其下独立注行，空位不造成病句。**不计为问题**。

## 12. 工作目录与证据

- 本轮工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-en-round4/`——`gates-en4.log`、`gates-en4-driver.log`（DRIVER EXIT 2 仅因 `verify_fanout_ja.py` 路径过期，该门随后单独补跑通过，见 `gates-en4.log` 末尾）、`run-gates-en4.sh`、`ex_audit-en4.py/.json/.txt`、`freeze-diff-en4.json`、`p8-extract-en4.json`、`p8-compare-en4.json`、`p8-compare-self-en4.json`、`occlusion-en4.json`、`occlusion-en4-core.json`、`ja-en-lines-en4.txt`、`ja-en-text-en4.txt`、`print-en4-*.txt` / `web-en4-*.txt`（三模式）、`boxtitle-en4/`、`spill-en4/`、`bandscan-en4.py`、`sweep-en4.py`、`wrap-check-en4.py`、`lines-en4.py`、`pdf-check-en4.py`、`verify-fill-en4.log`、`pg-1.png`–`pg-8.png`（100 dpi 目检图）。
- `freeze-out-en4/`（34 MB baseline 重建副本）已按 round2/round3 先例清除——可由 `freeze.py baseline` 一键复现，8 个哈希已记入 `gates-en4.log`。
- 本轮未修改任何源码、SVG、PDF 或 ABSTRACT 文件；未 commit、未 push、未跑 lint、未跑 insert.py、未发 Discord、未改 WEEKLY-KIT.md。唯一写入生产目录的文件是本报告。
