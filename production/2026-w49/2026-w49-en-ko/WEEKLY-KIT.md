# WEEKLY-KIT — The Lucerna English Weekly VOL.6 (2026-W49) — Korean edition

- slug：`2026-w49-en-ko`（fan-out 版；读者语韩语）
- 刊期：2026-11-30（周一）至 2026-12-06（周日）；VOL.6
- 8 页（1950×2700，4 栏），150 道练习（A2 59 / B1 67 / B2 24），写作范文 99 词（80–100）
- P1 主头条：A First Final at Twickenham
- 状态：**fan-out 自查定稿（渲染与门禁见 §7），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push；不提交任何东西）
- 核心版：`production/2026-w49/core-en/`（已定稿，三轮独立校对零问题，见核心 KIT 与 proof-en-r3.md；本版只改讲解层，英语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹：印版 `The-Lucerna-VOL6-en-zh-cn.pdf` 16,506,486 字节，SHA-256 `13ee2608cecdf138874826874061c205ac0666492baa0686708f82ef5ffd62a1`；网版 `The-Lucerna-VOL6-en-zh-cn.web.pdf` 2,007,753 字节，SHA-256 `93a3c37f0d27b929b955ef4460202549d3564d8ccc878a9009c141ec53573802`；文本导出 `2026-w49-en-zh-cn.text.md`，SHA-256 `48db91c36f1fb660eee5e2542211fb9bef376b299fce4a3d3d6f817ae291ff8b`；文字层印版/网版各 49,817 字节

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合
- 题型：完成句子 34、单选 41、句型转换 16、词汇配对 20、图表读数 6、金句填空 1、比较填空 1、将来时 1、被动语态 2、条件句 1、从句 1、纠错 4、完形填空 8、阅读理解 4、翻译 4、对话补全 5、写作 1
- 编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源；P8 印刷键与核心逐键比对一致（翻译题 137–140 与开放写作题 150 除外，见 §7）
- P7 金句 8 句全部逐字摘自本期正文（各句页码见 P7）；金句在正文中各出现恰好 2 次（正文 1 次 + P7 1 次）
- 英语正文 Newsreader；讲解层全部韩语；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "cjk"`；讲解层 Newsreader（CJK 读者语用对应 CJK 字形；俄语读者用 Noto Sans）；箭头 → 与 ✓ 由 Noto Sans/Serif CJK 回退渲染（核心版同款，无豆腐块）
- P8 答案键字号 13.5pt（W48 en 先例：读者语注释较长，15pt 会溢出；SOP 下限 9.75pt）；P8 答案注只印 PRINT_NOTES 所列 42 题 + 第 8 版全部（与核心印注集合一致，核心规则：注 ≤10 字或题型为改错/纠错/图表读数）

## §2 每版内容

（与核心版一致，见核心 KIT；讲解层译文见本版各页，英语正文、数字、事实未动。）

- **P1 头版**：首届国家锦标赛决赛（法国对南非，11 月 29 日周日 16:40，特威克纳姆；比分与首届冠军付印前补填 TO-FILL T1）；FIFA 2035 女足世界杯投票（11 月 23 日苏黎世，英苏威尔士北爱联合申办“All Together”，48 队，TO-FILL T2）；头条 + 热搜榜 + 目录 + 快讯；练习 1–10。
- **P2 生活**：圣诞市场开市 + 苏格兰圣安德鲁日（11 月 30 日）；日历（11 月 30 日–12 月 6 日）；SAY IT 圣诞市场三问候；练习 11–27。
- **P3 文化**：梵高《开花的栗树》1.45 亿英镑成交（苏富比纽约，11 月 19 日）；《魔法坏女巫》三天 1780 万英镑；《疯狂动物城 2》11 月 26 日上映（开画数字 TO-FILL T5）；圣诞第一之争；练习 28–45。
- **P4 体育**：决赛周末 + 两场德比（12 月 5–6 日英超第 14 轮；北伦敦德比 12 月 6 日 16:30；泰恩–威尔德比同日 14:00）；斯诺克英锦赛（11 月 28 日–12 月 6 日，约克）；练习 46–63。
- **P5 青年**：音乐剧之周（12 月 5 日）+ 半决赛名单（TO-FILL T3，12 月 6 日晚出炉；半决赛 12 月 12 日属 VOL.7）；丛林决赛日期（TO-FILL T4，12 月 6 日或 7 日）；练习 64–81。
- **P6 深读（B2）**：冬季账单（CPI 3.6%、柴油 199.5p、能源账单 £2,166 +26%、借款 £17bn、净债务 £3.1tn / 95.8% GDP）；EDITH 试验（近 70 万女性，NIHR 资助 £10m）；读图表；练习 82–99。
- **P7 语言**：本周词 final / record；语法 present / have done / if + would / the passive；易错诊所 4 条；金句 8 条；读者来信栏（编辑示例 + 双语披露）；下期预告 VOL.7；练习 100–111。
- **P8 测试与答案**：A 完形填空 8 / B 单选 9 / C 阅读理解 4 / D 造句 4 / E 翻译 4（韩语→英语）/ F 词汇配对 4 / G 对话补全 5 / H 写作“My Monday, November 30”+ 99 词范文；150 题答案全部按版面分页印出；练习 112–150。

## §3 趋势与事实来源（沿用核心 KIT §3，2026-11-23 核查，未重查）

- 国家锦标赛决赛（法国对南非，11 月 29 日周日 16:40，特威克纳姆）、英超第 13/14 轮赛程、SPOTY（12 月 13 日，索尔福德）、Strictly 音乐剧之周（12 月 5 日 19:05）、丛林第 26 季（11 月 16 日起）、Blackpool 39/40、梵高 $190.4m/£145m（苏富比纽约，11 月 19 日）、《魔法坏女巫》£17.8m/£18.9m、《疯狂动物城 2》（11 月 26 日，618 家影院）、圣诞第一之争、冬季账单（CPI 3.6%、柴油 199.5p、能源账单 £2,166 +26%、借款 £17bn、利息 £11.2bn、净债务 £3.1tn / 95.8% GDP）——全部出自趋势池。
- NHS EDITH 试验（近 70 万女性、30 个英国站点、NIHR 资助 £10m、华威/剑桥牵头、首站剑桥 Addenbrooke's、2025 年 2 月公布、约 3 年）与 FIFA 2035 投票、Centrica 老板“hugely concerned”（BBC 2026-11-22）、Blackpool Jive（11 月 21 日第 9 周）、丛林 11 人开局（Leigh Francis 第 3 集 11 月 18 日加入）均经核心轮次独立核实。
- 无国际政治、无编造事实、无编造民调/引言/账号。练习图表已标注为编辑部练习数据。

## §4 图片与授权（沿用核心 KIT，见 assets/CREDITS.md）

| 文件 | 页 | 内容 | 授权 |
|---|---|---|---|
| rugby1905.jpg | P1 | 1905 年巡回赛新西兰队训练 | Dave Gallaher，公有领域 |
| market1869.jpg | P2 | 1869 年马德里圣诞市场版画 | 佚名，公有领域 |
| vangogh.jpg | P3 | 《开花的栗树》，1890 | 梵高，公有领域 |
| whitehorse1923.jpg | P4 | 1923 年足总杯决赛人群（“白马决赛”） | 佚名，公有领域 |
| ballroom1920s.jpg | P5 | 1920 年代舞厅 | Topical Press Agency，公有领域 |
| johnson.jpg | P7 | 塞缪尔·约翰逊，1772 | Reynolds，公有领域 |
| readingroom.jpg | P8 | 美国国会图书馆主阅览室，2009 | Carol M. Highsmith，公有领域 |

P6 无照片（冬季账单图表 + “A PRACTICE BILL”练习账单盒，均已标注）。每图均有英语图注 + Artist 字段小字 credit。

## §5 构建与复现

- 构建代码：`production/2026-w49/2026-w49-en-ko/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python dump_reg.py` → `registry.json`（150 项）
  - 网版 PDF 只能用 `tools/webpdf.py svg The-Lucerna-VOL6-en-ko-web.pdf`
  - `.text.md` 用 `scratch-en-fanout/export_text_en.py` 从源码导出，绝不从 PDF 提取
  - 翻译映射：`scratch-en-fanout/map-ko.json`（W48 复用 mine48d_en.py + 本周新译 fresh-ko.json；英语正文、题干、答案、金句、范文与核心逐字一致，只重写讲解层）
  - 家具：bslib4.py 页脚改为本版家具（`The Lucerna　영어 주간지 VOL.6　텍스트는 영어　해설은 한국어`）、译注前缀改为 `해설 — `（f.bridge「讲解｜」前缀按 W48 en 先例译为读者语保留）；svglib.py：沿用 W48 en-ko 版（韩文字形索引；W49 核心 svglib 与 W48 字节一致）。
  - P8 答案区：PRINT_NOTES（42 题，见 scratch-en-fanout/print_notes.json，核心规则重算）+ 注文括号改为 ` (note)` + 键字号 13.5pt（W48 en 先例）
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7）
- `.text.md` 导出：`export_text_en.py <edition-dir> 2026-w49-en-ko "<title>" "<reader line>" "<ANS heading>"`（标题/读者行/答案标题见 gates_en.py 的 TITLES 表；gates_en.py 第 12 门实际跑的就是这条命令）
- 与核心的差异（`diff -rq`，不含 `__pycache__`）：
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko: 2026-w49-en-ko.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-en: 2026-w49-en-zh-cn.text.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/ABSTRACT.txt and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/ABSTRACT.txt differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko: The-Lucerna-VOL6-en-ko-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko: The-Lucerna-VOL6-en-ko.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-en: The-Lucerna-VOL6-en-zh-cn.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-en: The-Lucerna-VOL6-en-zh-cn.web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-en: WEEKLY-KIT.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/bslib4.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/bslib4.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/cards/p1-front.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/cards/p1-front.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/cards/p2-life.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/cards/p2-life.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/cards/p3-culture.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/cards/p3-culture.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/cards/p4-sport.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/cards/p4-sport.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/cards/p5-youth.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/cards/p5-youth.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/cards/p6-deep.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/cards/p6-deep.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/cards/p7-lang.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/cards/p7-lang.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/cards/p8-test.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/cards/p8-test.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/content12.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/content12.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/content34.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/content34.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/content56.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/content56.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/content7.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/content7.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/content8.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/content8.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/dump_reg.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/dump_reg.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/registry.json and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/registry.json differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/render.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/render.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svg/p1-front.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svg/p1-front.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svg/p2-life.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svg/p2-life.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svg/p3-culture.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svg/p3-culture.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svg/p4-sport.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svg/p4-sport.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svg/p5-youth.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svg/p5-youth.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svg/p6-deep.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svg/p6-deep.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svg/p7-lang.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svg/p7-lang.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svg/p8-test.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svg/p8-test.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-en/svglib.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-en-ko/svglib.py differ

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**（英文原信 + 韩语披露译文，见本版 P7；承诺顺延至 VOL.7）。P2「AND YOU?」栏继续征集：三句英语，最佳者登 VOL.7。

## §7 自查记录与门禁输出

### 门禁（gates_en.py ko）

- run TOTAL 150: PASS — in render log
- MODEL 99 words: PASS — in render log
- run zero OVERFLOW: PASS — clean
- golden 8/8: PASS — 8/8
- gloss words in text: PASS — 23 glossed, bad=[]
- p8 extract rc=0: PASS — rc=0
- p8 noted set present: PASS — noted=82
- p8_noted: 82
- p8 compare CLEAN: PASS — status: CLEAN keydiff=[137, 138, 139, 140, 150]
- keydiff only 137-140,150: PASS — keydiff=[137, 138, 139, 140, 150]
- occlusion rc=0: PASS — rc=0
- occlusion 0 flags: PASS — svg: 0 flags
- freeze rc=0: PASS — rc=0
- freeze direct sha256 8/8: PASS — core integrity: shipped core SVGs unchanged by the run (8 files re-hashed)
- print PDF exists: PASS — 17005947 B
- web PDF exists <7MB: PASS — 1947104 B
- web text layer non-empty: PASS — 52097 B
- print/web text multiset equal: PASS — print 8865 words, web 8865 words
- text_bytes_identical: True
- P8 min font >=9.75pt: PASS — min=10.12pt
- 150 keys identical to core: PASS — diffs=[137, 138, 139, 140, 150] translation-exempt=[137, 138, 139, 140, 150] bad=[] n_ed=150
- registry 150 keys: PASS — n=150
- numbering 1-150: PASS — 
- text.md export rc=0: PASS — rc=0 
- text.md exists: PASS — 61521 B
- text.md appendix 150: PASS — appendix lines=150
- text.md title: PASS — # The Lucerna — English Weekly VOL.6 (2026-W49, 30 November–6 December 2026)
- paper #fbfaf6: PASS — 
- no gold #f7f1e2: PASS — 
- VOL.6 in footer, no VOL.5: PASS — footer=The Lucerna　영어 주간지 VOL.6　텍스트는 영어　해설은 한국어
- residual scan: zero CJK in <text>: PASS — 0 hits
- residual scan: no other-language fresh value: PASS — 0 hits
- orphan line-starts 0: PASS — 0 lines
- orphan_lines: []
- box titles fit 404.5pt: PASS — 0 over

### 渲染内存实测（协调员新门 ≥500MB；每次起渲前可用内存）



### 自查（本版）

en-ko visual QC — 8/8 pages from print PDF at 100dpi (qc-ko/pg-1..8.png), 2026-11-24 ~05:17 UTC.
P1: clean. P1-headline flow ends y=1823 (= de, no map fix needed); RESULT/NUMBERS boxes, SEARCHES, IN THIS ISSUE, LIGHTNING QUIZ all fit; footer "The Lucerna 영어 주간지 VOL.6 텍스트는 영어 해설은 한국어" + "제 1 면／총 8 면".
P2: clean. AND YOU box ends 1495.75, well above the SAY IT rule (1528); "page 3 has the films." clears the rule; SAY IT gloss "a ceilidh = a dance party(댄스 파티)" fits on-page. CALENDAR box fits.
P3: clean. Van Gogh image + caption, COMING SOON box, FIVE SENTENCES fit.
P4: clean. THE FINAL box, DERBY WEEKEND, ONE SCREEN TWO SCREENS fit.
P5: clean. SEMI-FINAL LIST + FINAL DATE TO-FILL boxes fit; ballroom image + caption fine.
P6: clean. READ THE CHART baseline y=1132.65 (gate line 1351.5); chart text lines fit; THREE WINTER NUMBERS box fine.
P7: clean. Footer band present; col3 flow ends y=2335 (bottom 2560); AN EXAMPLE LETTER head "보기" fits.
P8: clean. Keys end y=2222 (bottom 2560); ANSWERS block complete, 150 keys; MODEL box fits.
Text review: .text.md 1407 lines; per-page boundaries identical to siblings (P1 L7, P2 L187, P3 L335, P4 L453, P5 L569, P6 L687, P7 L801, P8 L955); the extra 32 lines vs siblings are all inside the Answers section (starts L1107 vs L1075) — Korean answer glosses wrap longer in the export. 0 TODO, 0 hanja.
Note: P8-keys direct check — #139 looked MISSING even squashed, but both halves are present in order in the print text; the ANSWERS block is multi-column, so pdftotext separates the halves by ~34 lines of other answers. Check artifact, not a defect.

- text.md 讲解层逐行读过（英语正文由 freeze 8/8 + 150 键比对覆盖）；讲解层全韩语，无中文残留、无他语残留；英语正文、数字、事实与核心一致。
- SVG 提取文本扫描：仅英语 + 韩语文字；P1 仅有的汉字在 logo 内嵌 `<title>Lucerna 三色蛾</title>`（核心版同款，非渲染文本）。
- P8 113–150 键逐条核对：与 registry.json 及 P8 卡片答案栏一致；137–140 为韩语→英语翻译题（翻译豁免），150 为开放写作题（读者语说明，翻译豁免）。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.6 页脚，8 页无 VOL.5；Newsreader（英语）+ 韩语讲解层字体；P8 最小字号见门禁（SOP 下限 9.75pt）。
- 冻结：freeze baseline 8/8；golden 8/8；gloss 核验通过；p8 compare CLEAN。
- 已知沿用（不列为缺陷、不修，与核心一致）：P8 选项题体按普通段落折行，个别选项的词会跨行（核心 r3 报告观察项）。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> 2026년 11월 30일부터 12월 6일까지의 진짜 뉴스로 영어를 배웁니다: 럭비 결승, 사이버 먼데이, 크리스마스 마켓, 그리고 가장 비싼 고흐 — A2부터 B2까지 150문제, 한국어 해설 포함.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w49/2026-w49-en-ko/`
- 印版 PDF：`production/2026-w49/2026-w49-en-ko/The-Lucerna-VOL6-en-ko.pdf`——17005947 字节，8 页，SHA-256 `4f6ec8610d082c8306b6c35b1522e2b4cef7c591522f92807062071ab6dc7d55`
- 网版 PDF：`production/2026-w49/2026-w49-en-ko/The-Lucerna-VOL6-en-ko-web.pdf`——1947104 字节（<7MB），SHA-256 `f170fbbdb419e2ddf16fcd088f8326abd381c006f7097bcce87de55832b6843f`
- 8 SVG：`production/2026-w49/2026-w49-en-ko/svg/`（SHA-256 前 8 位：p1 e7d91dc6 / p2 5e1e3fe8 / p3 f226d8da / p4 d6687974 / p5 7b3971bd / p6 a3ca4e43 / p7 d9699755 / p8 d1a94424）；8 卡片：`cards/`
- 文本导出：`2026-w49-en-ko.text.md`（61521 字节 / 1407 行 / 150 题 / 附录 150 条）
- 摘要：`ABSTRACT.txt`（236 字节）；注册表：`registry.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47/W48 文件零改动；渲染锁已释放
