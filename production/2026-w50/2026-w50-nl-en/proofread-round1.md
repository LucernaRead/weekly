未定稿：3 个问题

校对员：round1 独立全量校对（怀疑视角、独立重做）。刊期 2026-12-07–2026-12-13，版 2026-w50-nl-en（荷兰语目标语 × 英语读者）。
校对日期：2026-12-01–02。SOP 依据：仓内 SOP.md（本地版，commit 1462daca）。

## 校对对象核对

- 印刷 PDF `De-Lucerna-VOL7-nl-en.pdf`：SHA-256 `20deed5181b2a326ad7ca9dfa592b1b010aefd887f410509c974d853ffe67080`，11,373,865 B，8 页 ✓（与任务书一致）
- 网页 PDF `De-Lucerna-VOL7-nl-en-web.pdf`：SHA-256 `7e0b6b725b487a5c12d9ed3cb1952435e42731f919b577c2cfc32518d992ad93`，1,626,175 B（< 7 MB），带文字层 ✓
- `.text.md` `2026-w50-nl-en.text.md`：SHA-256 `ba2a893f4c3bfa826355e1831d3d089e3a638b38d054d8f4bae5a192f038bd98`，48,036 B ✓
- 核心对照：任务书写的核心版路径 `production/2026-w50/2026-w50-nl-nl/` **不存在**；实际核心为 `production/2026-w50/core-nl/`（KIT 确认），本次校对以 `core-nl/` 为核心对照。
- ABSTRACT.txt：SHA-256 `bbac5728a509ab776fb1362e6916da32a5de15bd206eb8492c447d65ea6c6b09`，与 KIT 一致；英语单行、无 ASCII 双引号，内容与本期事实相符 ✓
- 台账：`production/volumes.json` 中 `2026-W50: 7`，VOL.7 ✓

## 问题 1（事实错误）：PSV 对 Go Ahead Eagles 的比赛场地写反——核心正文错误，波及 4 处

**位置**
- P4 正文：「PSV won met 0–4 bij Go Ahead Eagles en staat bovenaan met 32 punten.」
- P7 金句第 5 条（逐字引用 P4 该句）：「PSV won met 0–4 bij Go Ahead Eagles en staat bovenaan met 32 punten」＋英文译文「PSV win 4–0 away at Go Ahead Eagles and lead with 32 points.」
- Q57 题干：「PSV ___ (winnen) met 0–4 bij Go Ahead Eagles」（键 won 语法正确，但题干事实错）
- Q138 题干与英文参考答案：「PSV won met 0–4 bij Go Ahead Eagles en staat bovenaan met 32 punten. → __」，key「PSV win 4–0 away at Go Ahead Eagles and lead with 32 points.」

**证据**：该场为 PSV **主场**，2026-11-28 于 Eindhoven Philips Stadion 4–0 取胜。来源：psv.nl「in eigen huis」；ga-eagles.nl「in het Philips Stadion」；sportradar 赛程「At Philips Stadion in Eindhoven」；stadiro 2026-11-28 18:45 Philips Stadion。比分 4–0 本身正确，错在主客场与比分书写方向（客场写法应为 0–4，主场写法应为 4–0）。

**应改法**：核心与全部扩散版一律改为「PSV won met 4–0 van Go Ahead Eagles」（主场 Philips Stadion）；Q138 英文 key 改为 at home 方向（例：「PSV win 4–0 at home against Go Ahead Eagles and lead with 32 points.」）；P7 金句第 5 条同步改。按 SOP §8：改构建源码 → 整期重渲染 → 从头再做一轮全量校对。

## 问题 2（事实错误）：Top 40 第 48 周中 Last Christmas 与 Mariah Carey 的排位——取材用了错误的榜单，波及 5 处

**位置**
- P3 正文：「In de hitlijst van week 48, de Nederlandse Top 40, staat Babydoll … nog steeds op nummer 1. Last Christmas van Wham! klimt naar nummer 21, en All I Want for Christmas Is You van Mariah Carey komt opnieuw binnen op nummer 26.」
- Q41 题干：「Last Christmas ___ (klimmen) naar nummer 21.」
- Q45 题干：「Het verschil tussen nummer 26 en nummer 21 is ___ plaatsen.」
- P7 B1 perfectum 例句：「Last Christmas is geklommen naar nummer 21.」
- Q107 题干：「Last Christmas ___ (klimmen) naar nummer 21.」
- （同源但 key 不受影响：Q124 干扰项 A. nummer 21 / C. nummer 26 取自同一错误数字，正确答案 B. nummer 1 本身正确。）

**证据**：官方第 48 周荷兰 Top 40 完整榜单（top40.nl/top40/2026/week-48，2026-12-02 抓取）：Babydoll 第 1 名正确；但 1–40 位中**既无 Last Christmas，也无 All I Want for Christmas Is You**——两首歌当周根本不在官方 Top 40 前 40 内，更谈不上 #21/#26、「opnieuw binnen」（重回榜单）。而「21 / 26」两个数字与 BuzzJack 论坛个人榜「POWER TOP 40 – WEEK 48 2026」（buzzjack.com/forums/topic/290753-power-top-40-week-48-2026/，Personal Charts）**完全一致**（该榜 Last Christmas #21、Mariah Carey #26 RE，且第 1 名是 Tate McRae 而非 Babydoll，明显不是官方 Top 40）。疑似取材时误把论坛个人榜当作官方 Top 40。

**应改法**：按官方 Top 40 第 48 周榜重写 P3 该句（只保留已核实的 Babydoll 第 1 名；两首歌当周不在 Top 40 前 40 内）；Q41、Q45、Q107 题干与 P7 perfectum 例句随之改写（Q45 须换用文中真实存在的数字重算；Q124 干扰项建议换为其他真实排位数字）。若原意指 Streaming Top 40，须先核实该榜再改写，不得直接沿用 21/26。改后重渲染、重做全量校对。

## 问题 3（次要）：P5 3voor12 节时态与截稿时间矛盾

**位置**：P5 首段：「Vrijdag 4 december was het 3voor12 Song van het Jaar-festival … op het festival hoorde je welk liedje het Song van het Jaar was」（过去时）。

**证据**：本期 P4「UITSLAGEN: NOG ONBEKEND」栏明确写第 15 轮（12-04–06）、Thialf（12-04–06）、F1（12-06）与 Song van het Jaar 得主「ter perse nog niet bekend」，即截稿在 12 月 4 日之前；12 月 4 日晚的活动在截稿时尚未发生，应用现在/将来时。P5 用过去时与本期自身的截稿框架矛盾。

**应改法**：「was het」→「is het」，「hoorde je」→「hoor je」（或等效现在时表述）。改后重渲染、重做全量校对。

---

## 已核实通过

**机械门禁（全部独立重跑，日志见 `hidden_files/w50/scratch-nl-en-round1/`）**
- `tools/freeze.py baseline`：8/8 SVG byte-identical，rc=0
- `tools/freeze.py diff`（core-nl SVG vs 本版 SVG）：rc=0；新增拉丁串 441 条（讲解层，预期内）；新增 CJK 16 个，全部为 U+3000 全角空格
- `tools/p8.py compare`：CLEAN；core 150 noted、本版 150 noted；missing=[]、extra_count=0；keydiff=[137, 138]（E 翻译题按读者语重定向，informational）
- `tools/occlusion_audit.py`：自检 OK，0 flags
- `tools/boxtitle_check.py`：19 titles、258 body lines，0 DEFECT、0 OBSERVE
- `tools/spill_sweep.py`：27 boxes、49 candidates，0 SPILL；49 条 OBSERVE 已逐条扫过，28 ABOVE + 11 BELOW 均为栏目标题/说明行在框外正常落位（最大 +60.00px 为 HET WOORD / BRIEVEN VAN LEZERS 标题在框下），无真实溢出
- print/web PDF 各 8 页；`pdftotext` 各 47,631 字节，逐字节一致，SHA `82cd494cc9ea14978b869303a13c49e66b866da5493e6c6a34ec4180530339ef`
- P8 最小字号：SVG 最小 13.5px（= 10.125pt，KIT 值）；`pdftohtml -xml` 实测 print PDF 第 8 页最小嵌入字号 15pt；两者均高于 9.75pt 下限

**编号与题型**：150 题编号 1–150 连续无缺重；按版 P1 10、P2–P6 各 18、P7 12、P8 38；按题型 complete 65 / choice 44 / matching 8（2 组各 4 项）/ true or false 7 / make sentences 8 / cloze choice 13 / translate 4 / writing 1；按级别 A2 48 / B1 71 / B2 31（KIT 值）。

**答案键逐题重推**：P1–P8 全部 150 题对照正文/图表重算，键全部正确（Q57、Q138、Q41、Q45、Q107 的键本身语法/算术正确，错的是题干事实，见问题 1、2）。包括 Q45（26−21=5）、Q46（71−34=37）、Q85（34+28=62）、Q87（34+28+22+16=100）；配对题 P2 Q25–28（d/a/b/c）与 P8 Q141–144（c/a/b/d）按 SVG 内选项字母顺序逐项核对，正确；P7 金句 8 条逐字出自本期正文（P1/P3/P4/P5/P6/P7），第 5 条含问题 1 的场地错误；P8 范文约 98–100 词（去破折号计 98 词、含破折号 token 计 100 词），在 80–100 词要求内。

**荷兰语正文冻结**：en 版 `.text.md` 与核心中文版 `.text.md`（`core-nl/2026-w50-nl-zh-cn.text.md`）逐行 diff，荷兰语正文行零删除、零替换，只有英文讲解行插入。CJK 残留：各 SVG 仅 U+3000 分隔符；P1 另有「三色蛾」3 字，位于 SVG `<title>` 元数据（刊头蛾标），核心 SVG 同样有，非渲染文本，不算缺陷。

**讲解层语言**：英文讲解全母语，无中文残留；荷兰语仅出现在核心正文、标题、图说与双语栏目标题（如 `DE WEEK IN CIJFERS　IN NUMBERS`）中，属既定版式。小标题 gloss 缺口核查：对 `GOUDA IN CIJFERS`、`JONGEREN IN CIJFERS`、`WIST JE DAT?`、`DICKENS LEZEN`、`MEER LICHT IN DECEMBER`、`LEZEN EN LUISTEREN`、`DE STAND NA 14 RONDEN`、`UITSLAGEN: NOG ONBEKEND`、`JONGEREN EN DE MUZIEK`、`ZO STEM JE MEE`、`WAT GEBEURT ER NU?`、`VOOR WIE IS DIT BELANGRIJK?`、`WOORDEN VAN HET JAAR`、`BRIEVEN VAN LEZERS` 及 P8 各节标题（`VUL DE KRONIEK IN`、`ALGEMENE VRAGEN` 等）逐项 grep 本版与核心 SVG 对照：核心 SVG 同样为无 gloss 的裸标题，本版与之完全一致，属版式家具，无缺译。

**日期星期**：全部用 `date -d`（Europe/Amsterdam）核验通过：2026-12-07 周一、12-06 周日、12-13 周日、12-12 周六、12-11 周五、12-14 周一、12-25 周五、12-08 周二、12-09 周三、12-04 周五、12-15 周二、2026-11-12 周四、11-17 周二、12-01 周二、11-28 周六、2027-02-28 周日、2026-12-19 周六、11-01 周日、11-09 周一、12-05 周六、12-10 周四、11-29 周日、11-30 周一、12-20 周日、12-03 周四、11-23 周一。第三将临主日 12-13（将临主日为 11-29、12-06、12-13、12-20）正确。

**事实逐项新鲜核实通过**（2026-12-01/02 的 browser.search / browser.open 结果）：Top 2000 第 28 届、投票截止 12-07 16:00（最少 5、最多 35 首）、前十 12-07 17:00–18:00 公布、完整榜单 12-14、播出 12-25 00:00 起、首次全程 NPO 3 电视直播、Top 2000 Café 售票 12-12 10:00（仅线上）、2025 前三 Bohemian Rhapsody / Piano Man / Hotel California；荷甲第 14 轮全部 9 场比分与积分榜（PSV 32、Twente 30、Ajax 29、AZ 27、Heerenveen 27、Feyenoord 26，第 6 名 Feyenoord）——Klassieker Feyenoord–Ajax 1-1，Brandt 4'、Valente 8'、67' Paes 扑出 Ferri 点球（均经 eredivisie.nl / ajax.nl / 1908.nl 核实）；欧冠 Real Madrid–PSV 5-1（Perišić 点球半场 0-1 领先）、Feyenoord–Porto 0-1（第 2 分钟乌龙）、Sparta Praag–AZ 2-4（0-2 到 2-4 逆转）、NEC–Rennes 3-1、NEC 欧战 5 场 10 分、AZ 9 分；荷甲第 15 轮（AZ–PSV 12-05 20:00、Ajax–Utrecht 12-06 14:30）与第 16 轮全部 8 场时间（KPN 赛程）及 Twente–Sparta 推迟至 2027-02-06/07；欧冠第 6 轮 Viking–Feyenoord 12-08 18:45 Stavanger、PSV–Atlético 12-09 21:00（Ziggo 赛程核实）；Belastingplan 二院 2026-11-12 以 76–74 通过、VVD 一院党团 9 名参议员、2026-11-17 宣布支持；3voor12 Award 2026 授予 Elmer《MAN, OH MAN!》（第 23 位得主，2026-11-26 公布）、Song van het Jaar 节 12-04 TivoliVredenburg（IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken，投票自 11-09）；Expeditie Robinson 2026：19 人、2026-11-01 开播、周日 20:00 RTL 4、第 7 集 12-13、4 集后出局 3 人（Maxime Meiland、Eliyha Altena、Omar Souidi）、决赛 2027-02-28（第 18 集）；Dickens Festijn 第 34 届 12-12–13、10:00–17:00（官网 dickensfestijn.nl 确认）、€7.50 线上/€9 门口/7 岁以下免费；Gouda bij Kaarslicht 第 71 届 12-11、仪式 19:00、市政厅装修、仪式改至 Waag 前、树来自 Kongsberg；圣诞市场 Haarlem 12-11–13 约 350 摊免费、Dordrecht 12-10–13、Leiden 12-11–13 与 12-17–20、Groningen 瑞典市场 12-12–13、Utrecht Molen de Ster 12-12–13、Valkenburg 洞穴市场至 12-30、Amsterdam Light Festival 至 2027-01-17；Sinterklaas 12-06 离境，Muiden 17:15 集合、约 17:45–18:00 开船，Coevorden 17:30–19:30 活动；F1 Antonelli 已锁定 2026 冠军 427 分、Verstappen 316 分、阿布扎比决赛 12-06；Jenning de Boo 锁骨骨折缺席 Thialf 世界杯 12-04–06；年度词 Cambridge 选 human、Collins 选 mogging、Oxford 于 12-01 公布（报纸未写 Oxford 获奖词，仅写日期，正确）；《圣诞颂歌》1843 年、六周写成、12-19 出版。

**8 张卡逐张目检**：p1-voorpagina、p2-leven、p3-cultuur、p4-sport、p5-jongeren、p6-verdieping、p7-taal、p8-toets（1950×2700）全部看过，无溢出、无重叠、无缺图、无文字压页脚；与 occlusion 0 flags 交叉一致。问题 1、2、3 的错误句在卡片上均已渲染呈现（P3 Top 40 句、P4 PSV 句、P5 过去时句、P7 金句 5 与 perfectum 例句、P8 Q138 与 key 138），确认三者均在交付物中而非仅在 .text.md。

## 未独立核实、不计入问题的细节

- Spotify 2026-11-28 日榜：报纸称 Babydoll 第 1、Last Christmas 第 4、Mariah Carey 第 5；仅查到 11-29 日榜为第 1/2/3 位（checkleaked Spotify 荷兰 Top 200），11-28 当日榜未取得，无法证实也无法证伪，不计问题。
- 未取得独立来源的数字：Valkenburg 洞穴市场票价「9 至 11 欧元」、Zeist「250 个以上摊位」、Groningen 瑞典市场「10 欧元」、Winter Efteling「至 1 月 31 日」、Gouda「14:00–22:00」「约 20,000 游客」「树 20 至 30 米高」、市政厅装修「至 2027 年中」、Top 2000 stembus「周六 Groningen、周日 Diepenheim」路线。均未证伪，不计问题。
- Q106「Wij ___ (gaan) naar Gouda」键「zijn geweest」：gaan 的完成时用 zijn geweest 属惯用表达，可接受，不计问题。

## 结论

**未定稿：3 个问题。** 其中问题 1 为核心正文事实错误（PSV 主客场写反），问题 2 为取材榜单错误（Top 40 第 48 周排位），均须改构建源码后整期重渲染、从头再做一轮全量校对；问题 3 为次要时态矛盾，同批改。按 SOP §8，没有一整轮零问题的校对结论，不算定稿，不得交付。
