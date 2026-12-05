# 2026-w50-en-ja 校对报告 — Round 1

- **版**：2026-w50-en-ja（目标英语 × 读者日语）
- **刊期**：2026-12-07 – 2026-12-13，VOL.7
- **校对日期**：2026-12-01（UTC）
- **校对方式**：独立全量校对——150 题逐题重推、全部日期 `TZ='Europe/London' date -d` 核实、全部事实以公开来源新鲜核实、8 页逐页精读 + 8 卡逐张目检、门禁全部独立重跑（只读核验，不重渲染）
- **工作目录**：`~/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-ja-round1`（门禁重跑日志与中间文件：`gates-r1.json`、`gates-r1.log`、`run_gates.py`、`freeze-diff-r1.json`、`p8-extract-r1.json`、`p8-compare-r1.json`、`occlusion-r1.json`、`spill-r1/`、`boxtitle-r1/`）

## 结论：定稿

**问题数：0。** 未发现阻定稿的问题。以下三项 core-en 继承项均已逐项确认在本版在位，均不阻定稿（见 §5）；§6 所列为不阻定稿的观察项。

## 1. 产物 SHA 实测（与 WEEKLY-KIT.md 逐字一致）

| 产物 | 大小 | sha256 实测 | KIT |
|---|---|---|---|
| Print PDF `The-Lucerna-VOL7-en-ja.pdf` | 22,865,945 B | `5a41d2a2906ef8c9525173f38608a8d729e346d2fb9264c235b9984260525a21` | 一致 |
| Web PDF `The-Lucerna-VOL7-en-ja.web.pdf` | 2,049,361 B | `60339ee6f5cd305a8743333014ec3c89148b9bd3632f9d81703724af80e3525b` | 一致 |
| Text `2026-w50-en-ja.text.md` | 54,567 B | `fb4f6f3a253599ea47da1bb28d9e915820e4795fd6d885848db1be1ce43260c2` | 一致 |

ABSTRACT.txt：日语单行，322 B，sha256 `e89bad4201dd76cbdc7542b924b67e5b631e78678582406807e8dfe8f6dcabff`（与 KIT 一致）。

## 2. 门禁独立重跑（全部复核通过）

| 门禁 | 本轮实测 | KIT / 预期 |
|---|---|---|
| freeze baseline（core 自复现） | 8/8，core SVG 哈希逐字节一致，运行前后 core 未变 | 8/8 ✓ |
| freeze diff（core-en vs 本版） | 总新增 CJK 2,227 字，新增 Latin 串 172（unexpected 172，均为教学内容/术语碎片）；P1 +43/−24，P2 +45/−31，P3 +39/−25，P4 +36/−26，P5 +43/−26，P6 +35/−25，P7 +90/−48，P8 +351/−83（串实例数，含重复） | 见 §6 观察 O3（KIT 数字 2,234 为 caption 修复前的旧值，本轮 2,227 对应已发产物） |
| p8 extract | noted 92/150 | 92/150 ✓ |
| p8 compare | EXTRA_ONLY，missing=[]，extra=[1,3,4,6,7,9,11,14,15,19,46,47,71,90,92,95,97,100]（18 项），keydiff=[150]（Q150 key 翻译，合法） | 一致 ✓ |
| occlusion_audit.py | 0 flags；core 0，new 0（自检 planted classes 全部触发） | 0 ✓ |
| boxtitle_check.py | 20 titles，247 body lines，0 DEFECT，0 OBSERVE，0 marginal | 0 ✓ |
| spill_sweep.py | 34 boxes，160 candidates，**1 SPILL**，159 OBSERVE（rc=1 仅因该 1 项 SPILL 在位，即 §5 已知继承项） | 1 SPILL ✓ |
| print/web 文字层一致性 | 8/8 页，posdiff=0，msdiff=0；每页 token 数 P1 804、P2 870、P3 1013、P4 834、P5 932、P6 1047、P7 828、P8 1692 | 0 ✓ |
| pdftotext | print = web = 49,810 B，逐字节一致 | 一致 ✓ |
| P8 最小字号 | 答案区 min 11.25pt，median 11.25pt，spans 378 | ≥9.75pt ✓ |
| P8 level chips | core = 本版 = {A2:6, B1:12, B2:4} | 一致 ✓ |
| §1.1 SVG 审计 | off-palette={}，gold=False，stroked_rects=0，VOL.7=11（core 11），paper_fills=8，footer_dot=0 | ✓ |
| run-log 扫描（fan-out-B build-ja-rerun.log） | HEAD=0，FLOW=0，BOXTITLE=0，TOTAL exercises: 150 | ✓ |

## 3. 150 题逐题重推

- 题号连续 1–150，无缺号、无重号；按页 P1 10 / P2 17 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 39；按级 A2 59 / B1 67 / B2 24。
- 全部 150 个 key 逐题对照题干与正文事实重推，正确；匹配题四组（P2 24–27 c/a/b/d；P3 38–41 b/d/a/c；P4 56–59 b/d/c/a；P5 74–77 c/b/d/a；P8 141–144 c/d/b/a）逐组核对；drills Q100–107 词库每词恰用一次。
- 金句 8/8 在正文逐字出现（第 7 句 ×3，与 core 一致）。
- MODEL 文（P8 写作范文）：按词数约定 97 词，在 80–100 目标内（naive split 得 99，因 2 个独立 em-dash token；KIT 的 97 正确）。
- Q82 选项 B「£1,716」为 P6 练习账单的刻意干扰项，图表写明 £2,166，设计合理。
- Q83 与 Q126 不冲突：Q83 选项全为 £ 金额（£100/£443/£274），£274 是另一量（bands A–D 住户实际冬季涨幅），B 唯一正确；Q126 见 §5。

## 4. 事实与日期核实（全部新鲜核实，不沿用旧报告）

- **日期**：全部日期以 `TZ='Europe/London' date -d` 核实星期，刊期 12-07 Mon – 12-13 Sun 及文中全部日期（12-06 Sun、12-11 Fri、12-12 Sat、12-18 Fri、12-21 Mon、12-23 Wed、12-25 Fri、12-28 Mon、2027-01-04 Mon、01-05 Tue、01-06 Wed、11-23 Mon、11-24 Tue、11-25 Wed、11-27 Fri、11-29 Sun、11-30 Mon、12-14 Mon 等）均与印出星期一致。
- **橄榄球**：决赛法国 40–34 南非，2026-11-29 周日 Twickenham；半场 20–3；Attissogbe 第 85 分钟制胜（uncontested scrum）；双方各 4 个 try；观众 64,017；法国升世界第一。决赛周六场（11-27 意大利 23–21 斐济、爱尔兰 38–14 澳大利亚；11-28 威尔士 40–10 日本、英格兰 8–26 新西兰；11-29 阿根廷 34–26 苏格兰）全部核实。来源：BBC、RugbyPass、Sportradar、Devdiscourse。
- **WWC 2035**：2026-11-23 周一特别大会确认，英格兰/北爱/苏格兰/威尔士联合主办，唯一有效申办、鼓掌通过，名「All Together」，FIFA 评分 4.3/5，48 队，英国自 1966 年首办世界杯；「19 to 22 stadiums in 16 cities」与 FA 的 22 座提议球场/16 城及他源的 19 座提议均一致。
- **Ofgem 上限**：2026-11-25 周三公布，2027-01-01–03-31，£1,723 → £2,166/年（+26%，+£443），Direct Debit 双燃料典型户。约 2,000 万户在标准可变电价上（Ofgem 新闻稿原文），「自 2023 年春季以来最高季度上限」与「自 2023 年第二季度以来最高」一致。来源：ofgem.gov.uk、UKEM、Glasgow Times。
- **£100 家庭能源补贴**：一次性 £100，英格兰市政税 A–D 档，2027 年 1 月起经市政发放，约 2,000 万户；财政大臣口径 £2.6bn（GOV.UK 指南英格兰部分 £2.2bn，文中用大臣口径，可接受）；bands A–D 住户中位数实际冬季涨幅 £274（Nesta）。
- **Poundland**：2026-11-25 周三进入破产管理，AlixPartners（Clare Kennedy、Daniel Imison、Kevin Wall），约 600 家英爱门店，10,000–11,000 岗位受险（文中「more than 10,000」），门店暂营业。
- **Bake Off S17**：Moyin Odeniran，22 岁，Loughton, Essex，决赛 2026-11-24 周二（Channel 4）胜出，胜 Tom Whittaker 与 Mo Mahir；柑橘庆典蛋糕、九个焦糖布丁甜甜圈、英国风景 showstopper；King's College London 政治经济专业，拍摄期间获一等学位。
- **圣诞冠军**：第 75 届；计票周 2026-12-18 周五至 12-24 周四 23:59；圣诞日 12-25 周五 BBC Radio 1 Official Chart 13:00–15:00 揭晓，自 2020 年以来首个圣诞日揭晓；Olivia Rodrigo "take me home (4 christmas)" 11 月 6 日周五发行，首周 No.8、其第 13 支 UK Top 10；Elton John & CMAT、Sam Fender 翻唱 Stones、James Blunt "Another Year"（11 月 27 日）、Jamie Miller、Hawkstone Farmers Choir（BGT 冠军）；Wham! "Last Christmas" 2023+2024 年 No.1；Kylie "XMAS" 去年夺冠。来源：Official Charts。
- **影院**：英国–爱尔兰周末 11 月 28–30 日：Wicked: For Good No.1 £7.7m（第二周末），累计 £32.1m；Zootropolis 2 No.2 £6m（618 影院），较首部 £3.6m（2016）+67%；全球 3 天 $497.2m（5 天 $556.4m），史上最大动画开画。来源：Screen Daily。
- **飞镖**：PDC 世锦赛 2026-12-11 周五 – 2027-01-03 周日，Alexandra Palace，首次用 Great Hall（此前 West Hall 19 年）；128 人；奖金 £5m，冠军 £1m；Littler 19 岁卫冕，2025 年 7–3 胜 van Gerwen、2026 年 7–1 胜 van Veen；抽签 2026-11-30 周一；平安夜/圣诞日/节礼日/除夕无赛。
- **SPOTY**：2026-12-13 周日 17:45 GMT，Salford，BBC One + iPlayer；9 奖中 5 项公众投票；候选名单 2026-12-07 周一公布；新增 BBC 年度男足球员提名 Bellingham、Kane、Mbappé、Rodri、Yamal；投票 11 月 27 日周五 9am 截止；Harry Kane 获 2026 金球奖。来源：BBC、Sporting Life。
- **SPOTY 候选人**：Amy Hunt 欧锦赛（伯明翰，8 月 10–16 日）4 金（100m、200m、4x100m、混合 4x100m，单届欧锦赛首人）；Josh Kerr 一英里世界纪录 3:42.66（伦敦钻石联赛 7 月 18 日周六）；Matt Weston 米兰–科尔蒂纳冬奥钢架两金（个人 + 混合团体）；Rory McIlroy 大师赛二连冠（4 月 12 日周日，胜 Scheffler 1 杆）。
- **Strictly**：半决赛 12 月 12 日周六 18:30，每对两支新舞；结果秀 12 月 13 日周日；主持 Emma Willis、Josh Widdicombe、Johannes Radebe；音乐剧周 12 月 5 日周六；决赛 12 月 19 日周六；Blackpool 11 月 21 日周六，八对；三对并列榜首 39/40——Cach Mercer & Maddie Ingoldsby Jive "Mambo No. 5"（9+10+10+10）、John Nellis & Katya Jones、Tabby Stoecker & Mark Karmalita；博彩热门 Lacey Turner。
- **I'm a Celebrity S26**：11 月 16 日周一 21:00 ITV1 开播；11 人进营，Leigh Francis 11 月 18 日周三加入（共 12 人）；首次淘汰 11 月 30 日周一（Leomie Anderson）；Ade Adepitan 首位轮椅营员；决赛档 2026-12-07 周一 21:00 ITV1 但 ITV 未确认——文中如实写明未确认。
- **Royal Mail 圣诞 2026（英国境内）**：2nd Class 12 月 18 日周五；Tracked 48 12 月 19 日周六；1st Class + Tracked 24 12 月 21 日周一；Special Delivery Guaranteed 12 月 23 日周三；12 月 25–28 日无收寄。
- **火车**：新时刻表 12 月 13 日周日；每周 2,000+ 班次、70 万+ 座位（公有运营商）；Southeastern +1,100 班/周；Northern 约 70 班/周（多为周日），曼彻斯特–利物浦–谢菲尔德 +16,000 座；Chiltern 约 60,000 座/周（141 班/周，59,481 座；工作日 +25 班；伦敦–西米德兰兹每小时两班）；时刻表每年两变（5 月、12 月）。DfT 11 月 30 日公布。
- **课程改革**：2026-11-30 周一公布（教育大臣 Lucy Powell）；十余年来最大改革；小学每日阅读乐趣时间、中学定期阅读时间；新增法定 Year 8 阅读检查；目标 2035 年阅读劣势差距减半；达标率 ≥80%（2026 年 75%；非弱势 81% vs 弱势 63%）；公民课小学起必修，数字/媒体/金融素养，口语小学末评估（"disagree agreeably"）；新职业 GCSE（机器人、AI、农业等）2029 年 9 月起；Progress 8 重做；全国阅读年（2026 年 1 月启动）转为永久全国阅读运动（+£650,000）；阅读乐趣 2026 年五年来首升。来源：GOV.UK、Schools Week、TES。
- **学校假期**：英格兰/威尔士多数 12 月 18 日周五放假，2027 年 1 月 4 日周一返校；北爱圣诞假 12 月 21 日周一 – 1 月 1 日周五；苏格兰 1 月 5 日周二（格拉斯哥）或 1 月 6 日周三（爱丁堡）返校；各地有别，文中已写明。
- **白圣诞**：Met Office 定义——12 月 25 日 24 小时内观测到一片雪花飘落。
- **John Lewis 广告**："Gloria and Pickles"，第 20 支圣诞广告，Sam Fender 翻唱 Rolling Stones "You Can't Always Get What You Want"，11 月 3 日上线。
- **英超第 15 轮**：12 月 12 日周六 Fulham–Brentford、Ipswich–Newcastle、Liverpool–Leeds 15:00、Man City–Chelsea 17:30；12 月 13 日周日 Arsenal–Bournemouth、Brighton–Everton、Sunderland–Forest 14:00、Coventry–Villa 16:30、Palace–Man Utd 19:00；12 月 14 日周一 Hull–Spurs 20:00——逐场核实无误。来源：NBC Sports、101greatgoals。
- **飞镖/Strictly 补充**：Phil Taylor 2004–2006 年三连冠（文中「Littler 之前首位三连冠者」无误）；Zootropolis 2 首周末 £6m 为 618 影院之数（Q32 选项 D「618 cinemas」正确，C「£3.6 million」为首部开画数，干扰项合理）。

## 5. 已知 core-en 继承项——逐项确认在位，均不阻定稿

1. **TO-FILL T1–T4（填数轮事项）**——在位，不阻定稿。
- T1：`svg/p1-front.svg`，「THE WINNER – TO BE FILLED IN … Both will be filled in here before printing. 」；T3：同页，「THE JUNGLE – TO BE FILLED IN … 」。
- T2：`svg/p5-youth.svg`，「SEMI-FINAL LIST – TO BE FILLED IN … 」。
- T4：`svg/p4-sport.svg`，「MATCHWEEK 15 – TO BE FILLED IN … 」。
- `.text.md` 中四处均在。填数轮修。
2. **P1 spill +10.40px「Palace. (p. 5)」**——在位，不阻定稿。
- 本轮 spill_sweep 独立重跑：34 boxes，160 candidates，唯一 1 SPILL——P1，BELOW，+10.4px，x=1461.5，y=2300.4，「Palace. (p. 5)」，box bottom 2290.0（`scratch-en-ja-round1/spill-r1/2026-w50-en-ja.json`）。与 core-en 继承项一致，位置与数值未变。
3. **Q126 双正确答案（A 26% 与 B £443 均真）**——在位，不阻定稿。
- `2026-w50-en-ja.text.md:1285`：「126. [B1] 選択問題 — B (請求額：+443ポンド)」；P8 印出题干「The energy bill rises by... A. 26% · B. £443 · C. £100」，key 为 B；但 A「26%」按正文（£1,723 → £2,166，+26%）亦为真。core-en 继承，填数轮修题干（改为只问金额或只问百分比）。

## 6. 观察项（不阻定稿，供协调员知悉）

- **O1 — Q149 软歧义（core 已知观察）**：`2026-w50-en-ja.text.md:1331`，「149. [A2] 会話 — tomorrow」；对话「See you (149)___!」填 "soon" 在语义上亦可成立。core-en 已有此观察，本版未改。非缺陷。
- **O2 — 圣诞冠军博彩热门（时效性说法）**：`2026-w50-en-ja.text.md:339`，「Wham!, with "Last Christmas" — Number One in 2023 and 2024, and the bookmakers' favourite this year.」来源随日期冲突：11 月 13 日 energyradio 称 Sam Fender 1/2 热门；11 月 25 日 femalefirst 称 Wham! 4/6 热门。文中采用的是较新来源，且紧接着写明「this paper does not print betting odds as facts. The odds change every day」，已自我限定。不作缺陷。
- **O3 — KIT freeze-diff 数字滞后（KIT/门禁产物问题，非本版问题）**：fan-out-B 的 `gates/freeze-diff-ja.json` 与 KIT 引用的「新增 CJK 2,234 字」生成于 P1 SEARCHES 说明文字缩短之前；已发 P1 印的是短版「相対的な関心度であり、回数は目安です。」（SVG、`.text.md`、print PDF 三处一致，长版全版无残留）。本轮独立重跑 freeze diff 得新增 CJK **2,227 字**（差 7 字恰为两版说明文字之差：旧「相対的な関心度であり、正確な検索回数ではありません。」→ 新「相対的な関心度であり、回数は目安です。」）。已发产物自洽；建议下次刷新 KIT 时将该数改为 2,227。
- **O4 — core KIT 的「85th ×6」说法**：core KIT 称 "85th" 出现 6 次，但其自带 grep 实际为 5 行；本版 `.text.md` 中 "85th" 出现 4 行（第 47 题英文答案注在日语版中已翻译），"86th" 为 0。属 core KIT 文档笔误，非本版缺陷。
- **O5 — 两处排版小节（外观，非缺陷）**：P4 注「a try = ラグビーで5点；a scrum = 小さなミスの後にプレーを再開する方法；to host = 大会が開かれる場所になること。」换行后 lone「。」独占一行；P7 Readers' Corner 日文「VOL.6はVOL.7から本物の手紙を約束しました」是对 core 英文原句的忠实翻译。均不改。

## 7. 日语讲解层核查

- **freeze-diff 移除串逐条分类**：每页移除串（P1 20、P2 23、P3 18、P4 19、P5 19、P6 19、P7 37、P8 81）均为英语讲解层字符串——版式（"English Weekly VOL.7"、"Page N of 8"、"— Page N —"）、指令（"Read the front page…"、"Complete the sentences…"、"Rewrite…"、"Match the words"、"Fill in"、"Correct it"）、注（"Note: …"）、Readers' Corner 英文、P8 英文答案注。表面上的正文移除均为重排碎片（如 P1 "A shortlist is short…"、P4 "The score is 1–0…" 均仍在日语版 SVG 与 `.text.md` 中，仅因日语前缀加入而重排）。**无正文丢失。**
- **新增日文串**：新增 CJK 2,227 字全部为日语讲解（标题注、指令、术语注、答案注）；新增 Latin 串 172 全部为英语教学内容碎片（术语 "a shortlist = "、"to vote = "、"will + "、词库 "vote / charts / starts / shortlist / was / would / whether / streams"、P8 答案注中引用的英语原句与 key），非未翻译的讲解。
- **英语残留扫描**：SVG 全页 grep "Note:"、"Answers on page 8"、"Read the…" 均为 0；"TODO/FIXME" 的三处命中均为内嵌图片 base64 数据中的偶然子串，非文本。`registry.json` 中 26 条无 CJK 的 note 均为英语动词形态公式（"run → will run"、"be → were"、"Stream a" 等），与 core 惯例一致，是教学内容本身，非未翻译讲解。`map_ja_notes.json` 154 条中 19 条无 CJK 值同属此类公式。
- **.text.md 与 print 文字层对照**：print/web PDF 文字层逐 token 一致（§2）；`.text.md` 150 题与 PDF 逐题对应；练习类型名已全译（選択問題、空欄補充、書きかえる、言葉を合わせる、グラフを読む、まちがいを直す、言いかえ、会話、金の文を完成させる、ライティング等）。

## 8. 八卡目检（逐张看过）

- **P1**：masthead、SEARCHES 栏短版说明文字在框内无溢出；IN BRIEF、LIGHTNING QUIZ、TO-FILL T1/T3 框均正常；无遮挡、无越界。
- **P2**：注、SAY IT 三格、THE CALENDAR 栏、练习区均正常；"B WILL" 指令两行换行正常（core 已知分栏）。
- **P3**：COMING SOON 栏、FIVE SENTENCES、注均正常；Q31–45 印出无误。
- **P4**：MATCHWEEK 15 栏、TO-FILL T4 框、注换行 lone「。」（见 O5）外无异常。
- **P5**：THE DARTS IN NUMBERS 栏、SEMI-FINAL LIST TO-FILL T2 框、THE TREBLE 注均正常。
- **P6**：A PRACTICE BILL 算术自洽（£80+£63=£143；26% 涨 £37 → £180；£1,716/年 = £143×12）；READ THE CHART 各数与正文一致。
- **P7**：WORDS/GRAMMAR/GOLDEN SENTENCES/ERROR CLINIC/READERS' CORNER/AN EXAMPLE LETTER 均正常；金句 8 句与正文逐字对应。
- **P8**：ANSWERS 区 11.25pt 密排但清晰；Q126 题干与 key 如 §5 所示；MODEL 文 97 词；Q150 注「自由回答：ライティング欄のモデル文参照（内容面で採点）」。

## 9. 结论重申

**定稿。** 产物 SHA 与 KIT 一致；门禁独立重跑全部通过（唯一 SPILL 为已知 core 继承项）；150 题逐题重推无误；全部事实与日期新鲜核实无误；日语讲解层无正文丢失、无英语说明残留；8 卡目检无溢出、无遮挡。继承项 T1–T4、P1 spill、Q126 双正确答案均在位、不阻定稿，留待填数轮处理。
