# 独立校对 Round 1 — 2026-w50-en-zh-cn

- 版：`2026-w50-en-zh-cn`（目标语 English，读者母语 Chinese (Simplified)），VOL.7，2026-12-07–13 刊期
- 校对员：独立校对（round1），2026-12-02
- 校对范围：本版全部内容（150 题、8 版、全部事实与日期、机械门禁、英语目标语层与简体中文讲解层）
- 依据：`SOP.md`（本地版 commit 1462daca；git fetch 失败，以本地版为准）

## 结论：未定稿

**发现 4 个问题，同一缺陷类（中文讲解层孤儿句号，见 §问题清单 F1–F4）。除此 4 处外，本轮核查的其余全部项目均通过。**

按 SOP §8，须修构建源码 → 整期重渲染 → 从头再做一轮全量校对，直到一整轮零问题才算定稿。

---

## 一、三产物 SHA 核实（与 KIT 一致）

| 产物 | SHA-256（实测） | KIT 记录 | 大小/页数 |
|---|---|---|---|
| Print PDF `The-Lucerna-VOL7-en-zh-cn.pdf` | `6657bfb5ea7097dbea2838e4838415aab10578af9c4e3eae7ed974e1f571c1e8` | 一致 | 17,851,571 B，8 页，1462.5×2025 pt |
| Web PDF `The-Lucerna-VOL7-en-zh-cn.web.pdf` | `4bdf5baa7b93001f16acae67afa3b9460f271d9f3ecaae90c0daeeb8bf9b9244` | 一致 | 1,976,313 B（< 7 MB），8 页 |
| Text `2026-w50-en-zh-cn.text.md` | `9ba0d41a0bb4f4b2516472876cea6ecf32d2cf1f0b973b928a11b20e67c74652` | 一致 | 52,205 B，1,333 行 |

另核：core 指纹与 KIT 一致（print `d7ae494e…af4d`、web `70fe3ccc…b924`、core text `e253ba97…f88`）；cards 8 个文件共 9,608,177 B，与 KIT 一致。

## 二、150 题逐题重推

方法：以 core registry（`hidden_files/w50/scratch-en/registry.json`，150 条）为基准，逐题对照 text.md 题面、文章、图表与 P8 答案附录重推；题干与核心逐字比对（diff：160 条 EXERCISE/MATCH 行与 core 完全相同，无增减；答案键与 registry 逐一比对）。

- 编号：答案附录 1–150 连续，无缺号、无重号；按页 10/17/18/18/18/18/12/39，与 registry 一致；按级 A2 59 / B1 67 / B2 24，与 registry 一致。
- 答案键：149/150 与 registry 完全一致；唯一差异为 Q150（开放写作题），键由 core 的英文 “open question — see the writing box; model text in the box” 译为中文 “开放题——见写作框；范文在框内”，属讲解层翻译，合法。级别 150/150 与 registry 一致。
- 选择题键位分布（51 题：选择 45 + 读图表 6）：A 12 / B 14 / C 13 / D 12，均衡，无一字母超 27%。
- 金句 8/8 逐字在位（出现次数 2, 2, 2, 2, 2, 2, 3, 2；第 7 句 3 次，含 P8 范文），与 core 记录一致。
- 写作范文 97 词（按 KIT 口径不计破折号；按空格切分 99 词，含 2 个独立破折号 token），与 core 范文逐字相同，在 80–100 词目标内。
- 逐题重推中逐项验算的要点（均通过）：Q34 “opens”（R4 修复后）、Q37 “is”（R2 修复后）、Q42–45 过去时、Q47/Q52 85th minute、Q83 与 Q126 的 £443（2166−1723=443；443/1723=25.7%≈26%）、Q94 “rises”/Q95 “rise”/Q99 “rose” 时态、Q100–107 drills 词库 8 词各用一次、Q108–111 改正错误、Q112–119 完形（主谓一致）、Q120–132、Q133–136、Q137–140 改写、Q141–144 与 Q24–27/Q38–41/Q56–59/Q74–77 四组配对（映射逐一核对无误）、Q145–149 对话（Q146 星期一、Q147 星期五、Q148 stamps 均与 Royal Mail 寄件日一致）。
- 数字验算：£6m/£3.6m=1.667（+67%）；700,000/7=100,000/天；练习账单 143×12=1,716，180−143=37，26%×143≈37.18；81−63=18 个百分点。均与正文一致。

## 三、日期核实（`date -d`，Europe/London）

抽取 text.md 中全部 “Weekday, Month DD” 与 “Mon, Dec 7” 式日期共 74 处（含题干选项中的干扰项日期，如 Sat, Dec 5 / Tue, Dec 1 / Sun, Dec 6），逐一 `date -d` 核验：**0 处不符**。其中：2026-12-13 星期日、12-07 星期一、12-12 星期六、12-18 星期五、12-21 星期一、12-24 星期四、12-25 星期五、11-24 星期二、11-25 星期三、11-28 星期六、11-29 星期日、11-30 星期一、2027-01-01 星期五、2027-01-03 星期日、2027-01-04 星期一、2027-01-05 星期二、2027-01-06 星期三，均与正文一致。

## 四、事实新鲜核查（2026-12-02 实测）

- **SPOTY**：2026-12-13 星期日 17:45 Salford，BBC One + iPlayer；入围名单 12 月 7 日公布；5/9 奖项公众投票；新设 BBC Men's Footballer of the Year，名单 Bellingham、Kane、Mbappé、Rodri、Yamal，投票 11 月 27 日 9am 截止；Kane 获 2026 Ballon d'Or。来源：BBC/sportinglife/tvradar。**与正文一致。**
- **Ofgem 能源上限**：2026-11-25 宣布，2027-01-01–03-31 上限 +26%，典型账单 £1,723 → £2,166（+£443），£100 补贴约 2,000 万户。来源：ofgem.gov.uk 官方通稿。**与正文一致。**（练习账单 £143→£180/+£37 为标注的练习数字，非官方数字，无误。）
- **Poundland**：2026-11-25（星期三）进入破产管理，AlixPartners（Kennedy、Imison、Wall），约 600 家店，10,500–11,000 个岗位有风险（正文 “more than 10,000” 涵盖），门店继续营业，业主 Gordon Brothers。来源：The Grocer / GlobalData / Retail Gazette。**与正文一致。**
- **Nations Championship 决赛**：法国 40–34 南非，2026-11-29 星期日 Twickenham，半场 20–3，Attissogbe 第 85 分钟制胜达阵（非受争球），观众 64,017，法国升至世界第一。来源：Reuters/AP（devdiscourse/tsn）、rugbypass、Sporty。**“85th minute” 多源 corroborated，与正文一致。**
- **I'm a Celebrity 决赛**：截至 2026-12-02， listings 仍指向 12 月 7 日星期一 21:00–22:40 ITV1，ITV 仍未正式确认；系列 11 月 16 日星期一开播，首次淘汰 11 月 30 日星期一，Leigh Francis 第 3 集加入，AJ Odudu 回归，Ade Adepitan 首位轮椅使用者。来源：tvradar / bet365 / thetab。**正文的 hedged 写法（“listings say… ITV has not confirmed”）与现状完全相符。**
- 其余事实（WWC 2035、Strictly 半决赛 12 月 12 日、圣诞冠军单曲、烘焙大赛、影院票房、飞镖世锦赛、火车时刻表、邮政寄件日、学校假期、课程改革）无相反新鲜证据；均有 core 2026-11-30 的来源记录在 core KIT 中，本轮未发现过期或被推翻的陈述。

## 五、8 版逐版看图（cards P1–P8 全 viewed）

- **P1**：刊头、头条条、TO-FILL T1/T3、SEARCHES、IN THIS ISSUE、WORD OF THE WEEK、IN BRIEF、TRY IT NOW、LIGHTNING QUIZ 均干净；页脚 `第1版／共8版`。除 F1 与已知 K2 外无溢出、重叠、压页脚。
- **P2**：译注、SAY IT、DID YOU KNOW、AND YOU?、THE CALENDAR、练习 A–D 均干净；Q17 空格换行属已知排版模式。无溢出、重叠。
- **P3**：译注、FIVE SENTENCES 提示、COMING SOON、THE CAKE、图片与出处均干净；Q42/Q44 空格换行属已知模式。无溢出、重叠。
- **P4**：T4 盒、译注、提示、MATCHWEEK 15 边栏、图片与出处均干净；Q62 空格换行属已知模式。无溢出、重叠。
- **P5**：T2 盒、译注、提示、THE TREBLE、图片与出处均干净。无溢出、重叠。
- **P6**：译注、READ THE CHART、练习账单、THREE WINTER NUMBERS、WHAT IS A PRICE CAP? 均干净；除 F2 外无溢出、重叠。
- **P7**：6 个译注、语法栏、金句、THE DRILLS、ERROR CLINIC、TOOLBOX、READERS' CORNER、AN EXAMPLE LETTER、NEXT WEEK、Johnson 图片与出处均干净；除 F3、F4 外无溢出、重叠。
- **P8**：完形 A、选择 B、阅读 C、句子 D、改写 E、配对 F、对话 G、写作 H 与范文、答案附录（分隔符 — 第1–8版 —）均干净；末行答案距页脚约 65px，无压页脚（见 §七 K5）。无溢出、重叠。

## 六、机械门禁独立重跑（全部在本轮 scratch 下重跑，非复用 builder 日志）

输出：`hidden_files/w50/scratch-en-zh-cn-round1/r1/out/`（builder 原输出已另存 `r1/builder/` 备查）。

| 门禁 | 本轮独立重跑结果 |
|---|---|
| `freeze.py baseline`（core 自复现） | **8/8 SVG 字节一致**，core SVG 跑后复核无改动；哈希与 core KIT fix5 一致（p1 `8fcd92b1…` 等） |
| `freeze.py diff`（core vs 本版） | 与 builder 的 `freeze-diff-zh-cn.json` **逐字节一致**：新增 CJK 1,748 字、新增拉丁串 182（见 §八分类） |
| `p8.py extract` | noted set **101/150**，与 builder 一致 |
| `p8.py compare`（vs core） | **EXTRA_ONLY**，missing=[]，extra 27 项（已裁定接受，DECISION.md），keydiff=[150]（Q150 键已译中文，合法） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，clean 对照静默）；**0 flags**，core 0 flags，NEW vs core 0 |
| 右缘/底缘 sweep（`sweep_one.py`） | **0 flags**（right>1890 或 y>2690） |
| `boxtitle_check.py` | 20 titles、234 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| `spill_sweep.py` | 本版 **1 SPILL**（P1 +10.40px，见 K2）；core-en 同工具 **同样 1 SPILL**（同一盒、同一坐标），属继承项 |
| `gates_post.py`（全套） | **OVERALL: ALL PASS**：run_log_clean（HEAD/FLOW/BOXTITLE 0，TOTAL 150）；print/web 文字 8/8 页 posdiff=0 msdiff=0（P1 802/802 … P8 1700/1700）；pdftotext print=web=48,220 B 完全一致；P8 答案区最小字号 **11.25pt**（中位数 11.25pt，425 spans，达 SOP §1.1 目标）；P8 级别徽章 core=本版={A2:6, B1:12, B2:4}；§1.1 SVG 审计 off-palette={}、无金色、stroked_rects=0、VOL.7=11（core 11）、paper_fills=8、footer_dot=0 |

## 七、已知 core-en 继承项逐项核实（在位，已注明，不阻定稿）

- **K1 TO-FILL T1–T4（4/4 在位）**：T1（SPOTY 入围名单+获奖者，P1）、T2（Strictly 半决赛名单，P5）、T3（丛林决赛日期+获奖者，P1）、T4（Matchweek 15 赛果，P4），text.md 中 `TO-FILL T1/T2/T3/T4` 各 1 处、`TO BE FILLED IN` 4 处。截至 2026-12-02，4 项结果均尚未产生（最晚的 Matchweek 15 在 12 月 12–14 日），留空正确；付印前须补填并再校对（core KIT 要求）。
- **K2 P1 spill +10.40px（在位，继承自 core）**：`spill_sweep.py` 在本版与 core-en 各跑出同一处：P1 盒 (1439.5, 1874.0, 422.5, 416.0) 底边 2290.0，末行 `Palace. (p. 5)` 基线 y=2300.4，低于盒底 10.40px。卡片目检确认：该行落在 IN BRIEF 米色盒外的白纸上，文字完整可读，与下方绿线及 LIGHTNING QUIZ 说明（y=2348）无任何重叠或碰撞。本版未改动该盒内容（英文正文与 core 逐字相同），溢出来自 core 版式本身。
- **K3 Q126 双正确答案（在位，继承自 core）**：P8 Q126 题干 “The energy bill rises by... A. 26% · B. £443 · C. £100”，键为 B；但正文同时写明 “the typical household bill rises by 26%” 与 “That is £443 more”，故 A（26%）同样正确。Registry 键 B、注 “the bill rises by £443” 与 core 一致，双正确属实。
- **K4 Q149 软歧义（在位，core KIT O5 已记录的已知非缺陷）**：对话 “See you (149)___! — Goodbye!” 键为 “tomorrow”，“soon” 同样可填（“See you soon!” 为惯用语）。与 W49 同类情况，core 明确列为已知、不改。
- **K5 P8 答案流 2571/2560（观察，非缺陷）**：本版 P8-keys 流末端 2571，超 2560 流限 11px（core 为 2493/2560）。卡片底缘目检：末行答案基线 y≈2558.8，距页脚基线 2624 约 65px，无压页脚；occlusion 审计 0 flags（无文字进入 y>2580 页脚带）。属流限小超，不构成可见缺陷。
- **K6 刊头分隔符 “·”（观察，非缺陷）**：刊头行 “英语周报 · VOL.7 · SPOTY · STRICTLY · THE JUNGLE” 用 “·” 分隔，系 core 家具原文（“ENGLISH WEEKLY · VOL.7 · …”）逐字继承，W50 其他 ×zh-cn 版亦同式；页脚、页码行已按 §1.1 用全角空格，无 “·”。

## 八、英语目标语层与简体中文讲解层审计

- **Freeze-diff 分类**：新增 CJK 1,748 字全部为讲解层（家具、译注、提示、练习说明、答案注释）；新增拉丁串 182 个逐一分类，全部属于以下三类，无新增英文正文、无新增英文讲解：(a) 中文插入把 core 长串切开后留下的英文片段（如 P1 “A shortlist is short: only the final / names are on it.” 被 “入围名单。” 切开；P8 答案行被中文注释切开的键与英文词，如 “(was/were +”、“(tomorrow =”）；(b) 中文句内的数字与标点（如 “11月底” 中的 “11”、“treble 20 = 180” 中的数字段、“。”“——”）；(c) 家具（VOL.7/VOL.8、页码数字）。删去的 core 串均为被中文替换的英文讲解串；题干、文章、答案键的英文原文零删改（text.md diff：205 个改动块中纯英文改动仅 4 处，均为文件头标题/目标语·读者语说明行，非正文）。
- **讲解层对照**：50 个译注词条逐一核对，**50/50 的词真实出现在正文里**，无悬空注释；P7 词条、语法规则中文说明与正文用例一致；Readers' Corner 中文译文与 core 英文逐句对应（VOL.6 承诺、截稿时无来信、VOL.8 起刊登、仅在提供姓名城市时署名）。
- **简繁独立**：讲解层逐字扫描繁体独有字（讓/關/邊/過/這/個/讀/語/學/會/們/來/還/頭/長/問/開/電/話/說/認/識/時/間/實/對/後/為/無/現/見/親/馬/鳥/魚/黃/黑/點/黨/發/裏/麼/廣/廠/廢/憑/機/樂/錄/價/買/賣/費/資/質/運/進/遠/選/際/標/錢/鐵/鏡/門/聞/陽/陰/雲/飲/飯/館/願/類/飛/餘/乾/蘭/廟/慶/曆/賓/齋/鬱/憂/慮/憲/憶/應等），text.md 与 8 个 SVG **0 命中**，讲解层为简体中文原生。
- **家具**：每版页脚 “The Lucerna　英语周报 VOL.7　正文英语　讲解简体中文” + “第{n}版／共8版”（SVG 中分 run 排布，实测在位）；译注前缀 “译注｜” P2–P6 各 1 处、P7 6 处（P1 用 “提示：”、P8 答案注释直接附注，符合本版体例）；P8 分隔符 “— 第{n}版 —” 8 处在位。
- **ABSTRACT.txt**：简体中文单行，314 B，无 ASCII 双引号，含真实主题（SPOTY、《舞动奇迹》、丛林决赛、飞镖世锦赛、圣诞冠军单曲、冬季能源账单）、刊名、VOL.7、A2–B2、150 道练习、简体中文讲解；与 KIT 记录一致。
- **残留扫描**：TODO/FIXME/“Note: Note”/SOP/insert.py/cover.json/Lorem/XXX/TBD 在 text.md 中均为 0；“VOL.6” 1 处为 Readers' Corner 的合法引用（core 原文亦有）。

## 九、问题清单（全部问题，共 4 处，同一缺陷类）

缺陷类：**中文讲解层孤儿句号**——中文句的句号 “。” 被换行甩到行首（独占一行或位于下一行行首）。Core 的孤儿标点扫描标准为 “no line starts with punctuation”，本版 core 层 0 命中；以下 4 处均在 fan-out 新增的中文讲解层，由独立扫描（逐节点按 y 分组 adjudication，排除同行 run 切分假阳性）检出并经卡片目检确认。

### F1（P1）提示行孤儿句号

- 位置：P1，TRY IT NOW 上方提示行；SVG `p1-front.svg`，x=989.0，y=1069.8。
- 原文（text.md:55）：`提示：to vote = 选择；a shortlist = 最终名单。`
- 现象：句号 “。” 独占一行（上一行以 “最终名单” 结尾），卡片上清晰可见。
- 建议修法：缩短该行（如删 “最终” 或改写），使 “。” 不单独换行；重渲染后复查。

### F2（P6）提示行孤儿句号

- 位置：P6，A BILL IS A NUMBER 栏下提示行；SVG `p6-deep.svg`，x=1439.5，y=910.3。
- 原文（text.md:757）：`提示：账单只是一个数字——直到你不得不付它。`
- 现象：句号 “。” 独占一行（上一行以 “付它” 前的文字结尾），卡片上清晰可见。
- 建议修法：同 F1，缩短或改写该行。

### F3（P7）金句栏眉孤儿句号

- 位置：P7，GOLDEN SENTENCES 栏眉中文说明；SVG `p7-lang.svg`，x=538.5，y=1197.3。
- 原文（text.md:825）：`金句（本报原句）——学会它们，你也能这样写。`
- 现象：句号 “。” 独占一行（上一行以 “这样写” 前的文字结尾），卡片上清晰可见。
- 建议修法：同 F1，缩短或改写该行（如删 “你也能这样写” 中的一词）。

### F4（P7）Readers' Corner 孤儿句号

- 位置：P7，READERS' CORNER 中文段；SVG `p7-lang.svg`，x=1439.5，y=1035.1。
- 原文（text.md:903）：`VOL.6承诺自VOL.7起刊登真正的读者来信。截稿时未收到来信。本版继续兑现承诺：请把你的来信、三句话或五句话影评寄给编辑部。真正的来信将自VOL.8起刊登，只在你提供姓名和城市时才署名。`
- 现象：第二行以 “。” 开头（“。截稿时未收到来信。本版继续兑现承诺：”），即第一句的句号被甩到行首，卡片上清晰可见。
- 建议修法：同 F1，调整该段措辞或断句，使行首不出现 “。”。

**核查说明**：全版孤儿标点终扫结果为恰好 4 处（另有 2 处同行 run 切分假阳性已排除：P2 AND YOU 末尾 “投给VOL.8。” 的 “。” 与 P7 词库行末尾 “streams。” 的 “。” 均与前文同行，非孤儿；`` 的 “】” 亦为同行 run 切分）。无其他行首标点（，。；：、！？））问题。

---

## 附：核查输出位置

- 本报告：`production/2026-w50/2026-w50-en-zh-cn/proofread-round1.md`
- 独立重跑门禁与核查脚本：`hidden_files/w50/scratch-en-zh-cn-round1/r1/out/`（`freeze-baseline-r1.log`、`freeze-diff-r1.json`、`p8-extract-r1.json`、`p8-compare-r1.json`、`occlusion-r1.json`、`sweep-r1.log`、`boxtitle-r1.log`、`gates-post-r1.log`、`text-checks.json`、目检裁图 `crop-p1-*.png`/`crop-p8-bottom.png`/`crop-p6-orphan.png`/`crop-p7-*.png`）；builder 原门禁输出另存 `r1/builder/` 备查。
- 本轮未改动任何源码，未渲染，未 commit，未 push，未跑 `node lint.mjs --write`，未手改 `index.json`，未 `git add -A`；未直接 import 本版 `content*.py`（150 题重推以 registry + text.md + P8 SVG 为准）。
