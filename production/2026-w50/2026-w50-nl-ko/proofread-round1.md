# 校对报告 round 1 — 2026-w50-nl-ko（荷兰语 × 韩语读者，VOL.7）

- 校对员：独立校对（非修版员；未改动任何源码/产物）
- 校对时间：2026-12-05（UTC；sync-B 同步 core-nl build 13 之后）
- 校对范围：SOP §8 全量校对。版目录 `production/2026-w50/2026-w50-nl-ko/`。
- 本版目录下此前无 `proofread-round*.md` 文件，本轮为 round 1。
  （KIT §10 称“round2”是指把 core-nl build 13 的 round1 计在内；文件编号以磁盘为准。）
- 门禁日志与中间件：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-ko-round-syncb/`
  （`run_gates.sh`、`run_gates.log`，以 `=== ALL GATES DONE ===` 结尾）

## §1 产品与结论

### §1.1 实测三产物（校对开工时与写报告前两次实测一致）

| 产物 | 大小（字节） | SHA-256（实测完整值） |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-ko.pdf` | 13,204,222 | `3679fe5548ef550f65a0593982611537505b0960f2c4c5688c12809a360ec6ad` |
| web PDF `De-Lucerna-VOL7-nl-ko-web.pdf` | 1,880,621 | `c75ffb52bf42bb45a7e0417fe3270c280cb66404366a125e93a1e02710388a49` |
| `.text.md` `2026-w50-nl-ko.text.md` | 51,027 | `6db26b50ec2a6c5a9d3af6e1efb468dbbd09acf7edbe729f0bd89eac00a4e037` |

三者与任务书给出的 SHA 前缀/大小逐字节一致。8 页，1462.5 × 2025 pt。

### §1.2 结论

**定稿（零问题）**

本轮全量校对零 blocker：Q36 五层验证全过、门禁全绿、keydiff 全部 adjudicate 为预期差、
全版事实独立复核无矛盾、8 卡逐张目检干净。§9 所列为非 blocker 备注，不影响定稿。

## §2 Q36 五层验证 — 全部通过

同步唯一改动 Q36。新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`、
键 `af`，在以下五层各出现 ×1；旧题干 `Rond 19:50 uur ___ wij samen`、旧键
`36. tellen af` 在五层各出现 ×0：

1. 源码 `content34.py`
2. SVG `svg/p3-cultuur.svg`——按词级 `<text>` 节点 XML 解析后拼接验证，
   并核对位置上下文（位于 Q35 与 Q37 之间）。注：`scan_svg.py` 式固定字符串
   grep 对词级切分的 `<text>` 是假阴性，本轮未凭 grep 断言。
3. print PDF pdftotext
4. web PDF pdftotext
5. `.text.md` 第 168 行

语法核查：填入后 `Rond 19:50 uur tellen wij samen af` 正确（V2 `tellen`，
可分动词小品词 `af` 句末）；与 P3 正文 `Rond 19:50 uur tellen we samen af`
仅 we/wij 之差。P8 答案区第 36 条为 `36. af – aftellen: tellen af(분리 동사)`，
与键一致。

## §3 门禁重跑 — 全部独立重跑，全绿

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline` | 8/8 SVG 逐字节相同（`freeze-baseline-r1.log`）；跑后 shipped SVG 未变 |
| `tools/freeze.py diff` vs core-nl build 13 | 净增 CJK 3,296 字；净增拉丁字符串 126（分页面 p1 +154/−59，p2 +176/−52，p3 +106/−47，p4 +117/−44，p5 +169/−72，p6 +155/−48，p7 +303/−111，p8 +1122/−469）。与 sync-B 完全一致 |
| `tools/p8.py extract` | 150/150 |
| p8 vs core build 13 | CLEAN，missing=[]，extra=0，keydiff=[137, 138]（见 §4） |
| p8 vs 同步前 P8（`scratch-nl-sync-b/p8-before-ko.svg`） | CLEAN，keydiff=[36]（仅 Q36，预期内，见 §4） |
| `tools/occlusion_audit.py` | 自测 6 类全部触发、干净对照静默；实跑 **0 flags** |
| `tools/boxtitle_check.py` | 43 标题、499 正文行，**0 DEFECT、0 OBSERVE、0 marginal** |
| `tools/spill_sweep.py` | 27 框、128 候选，**0 SPILL**、128 OBSERVE |
| pdftotext print vs web | 默认模式逐字节一致 49,652 B；`-raw` 模式逐字节一致 48,626 B（与 sync-B 的 raw 抽取逐字节相同；48,626 与 49,652 之差只是 pdftotext 参数差异）；`-layout` 模式逐字节一致 106,965 B |
| P8 字号（PyMuPDF） | 答案区 698 spans，最小 10.12pt，中位 10.12pt，0 个低于 9.75pt；全页 918 spans 变体最小 10.125pt。均通过 |
| TO-FILL | print 0 处，`.text.md` 0 处 |
| 刊头 | `WEEK VAN 7 DECEMBER TOT EN MET 13 DECEMBER 2026` 在 print 中 ×1 |
| F1/F2/F3 计数（print） | `4–0 van Go Ahead` ×4 / `0–4 bij Go Ahead` ×0；`Flower In A Hurricane` ×4，`nummer 21` ×1，`nummer 26` ×1（均只在 Q124 干扰项中）；`Vrijdag 4 december is het 3voor12` ×1 / 过去时表述 ×0 |

## §4 keydiff 裁决

### §4.1 [137, 138] vs core-nl build 13 — 预期差，通过

两题均为 E 节翻译题，键是同一荷兰语句子的读者语译文；两版译文各自正确：

- Q137：core（zh-cn）`前十名在 12 月 7 日周一 17:00 播出。` vs 本版（ko）
  `톱 10은 12월 7일 월요일 17:00에 방송돼요。`——均为
  `De top 10 hoor je op maandag 7 december om 17:00 uur.` 的正确译文。
- Q138：core `PSV 主场 4–0 战胜前进之鹰，以 32 分领跑。` vs 本版
  `PSV는 홈에서 고 어헤드 이글스를 4–0으로 이기고 32점으로 선두예요。`——均为
  PSV 句的正确译文。
- Q139/Q140 的键是荷兰语句子，两版完全相同；Q36 键两版相同（`af` = `af`）。

### §4.2 [36] vs 同步前 P8 — 预期内，通过

仅 Q36 一行改动（题干 + 键 `tellen af` → `af`），即本次同步的唯一改动。

## §5 全版事实核查 — 独立复核，全部确认

以下事实均由本轮独立检索复核（不复用旧轮结论），来源为官方/一手来源
（psv.nl、ga-eagles.nl、nec-nijmegen.nl、eerstekamer.nl、市政府公告、赛事官方数据等）
及多家交叉来源。星期用 `TZ=Europe/Amsterdam date -d` 逐个验算。

- **星期**：2026-11-28 六、11-29 日、11-30 一、12-01 二、12-04 五、12-06 日、
  12-07 一、12-08 二、12-11 五、12-12 六、12-13 日、12-14 一、12-15 二、
  12-19 六、12-25 五、2027-02-28 日——全部与报纸一致（含降临期主日
  11 月 29 日 / 12 月 6 日 / 12 月 13 日 / 12 月 20 日，故 12 月 13 日是
  降临期第三主日）。
- **F1 PSV 4–0 Go Ahead**（11 月 28 日周六，Philips Stadion，第 14 轮，
  半场 2–0；Kostić 30'、Van Bommel 36'/82'、Sildillia 90'）。
- **荷甲第 14 轮全部 9 场比分**与报纸完全一致（Groningen–Willem II 1–1、
  Excelsior–Telstar 1–0、PSV–GAE 4–0、Cambuur–Sparta 2–2、ADO–Utrecht 3–4、
  Feyenoord–Ajax 1–1、Fortuna–Heerenveen 1–2、PEC–AZ 1–1、NEC–Twente 0–1）；
  国家德比 Brandt 4'、Valente 8'、Ferri 点球 67' 被 Paes 扑出。
  14 轮后积分榜 PSV 32、Twente 30、Ajax 29、AZ 27、Heerenveen 27、Feyenoord 26——
  “zes punten verschil”（32→26）正确。
- **欧洲赛场**：Real Madrid–PSV 5–1（Perišić 点球 32'，PSV 半场领先，
  下半场皇马进 5 球）；Feyenoord–Porto 0–1（第 2 分钟乌龙）；
  Sparta Praag–AZ 2–4（0–2 落后 → 2–4 逆转：Brunes 4'、Vydra 27'、
  Koopmeiners 52'、Daal 68'、Oufkir 73'/84'，已逐球确认）；
  NEC–Rennes 3–1；NEC 欧联 5 场 10 分、AZ 5 场 9 分。
  赛程：Feyenoord–Viking 12 月 8 日周二 18:45（Stavanger）、PSV–Atlético
  12 月 9 日周三 21:00、AZ–Sturm Graz 与 Ararat–NEC 12 月 10 日周四 18:45。
  P4 正文 “NEC – Stade Rennais 3–1” 中 Rennais 为俱乐部全名 Stade Rennais 的
  正确写法（卡片小字号下易误读，print 文字层已核实为 `Rennais`）。
- **F2 Top 40 第 48 周**（11 月 27 日周五发布）：Flower In A Hurricane 17→7
  （+10，最快上升）；Babydoll 第 1 名（第 4 周）。Last Christmas /
  All I Want for Christmas Is You 当周不在 Top 40。Q45 键 6（7−1）正确；
  Q124 键 B（#1）正确；#21/#26 为其他歌曲的排位（干扰项）。
- **F3 3voor12**：Song van het Jaar 音乐节 12 月 4 日周五，TivoliVredenburg
  Pandora 厅，16:00 开门，阵容 IJSLAND、De Staat、J.Bernardt、IDA、
  Milolaathetlukken；倒计时 19:00，获胜者约 22:15，3FM 直播；11 月 9 日起投票。
  现在时正确（发稿截止 11 月 30 日时音乐节尚未举行）。
- **Top 2000**：第 28 届；投票 11 月 30 日周一 08:45 – 12 月 7 日周一 16:00，
  最少 5 首 / 最多 35 首；Top 10 于 12 月 7 日周一 17:00–18:00 公布；
  完整榜单 12 月 14 日周一；广播 12 月 25 日周五 00:00 开始（Tim Op het Broek
  从 #2000 开始），NPO 3 首次 12 月 25 日 00:00 – 12 月 31 日全程电视直播；
  12 月 24 日周四 23:00 NPO 1 开幕秀是独立的前导节目。2025 年前三：
  Bohemian Rhapsody / Piano Man / Hotel California。Top 2000 Café 售票
  12 月 12 日周六 10:00。Stembus 路线 12 月 5 日周六 Groningen（Wintergoud）、
  12 月 6 日周日 Diepenheim。报纸“stembus 每天 12:00–16:00 开放”已由
  Heusden 与 Middelburg 两地市政府公告证实（均为 “van 12.00 tot 16.00 uur”）；
  某博客转述的 12:00–18:00 为误写，不采信。
- **Gouda bij Kaarslicht**：第 71 届，12 月 11 日周五 14:00–22:00，
  仪式 19:00–20:00 在 Waag 前（市政厅装修至 2027 年中），
  圣诞树来自 Kongsberg 20–30 米，传统自 1956 年，约 20,000 访客，
  倒计时约 19:50，Omroep West 直播。全部确认（含法语官方来源
  “Vers 19 h 50, nous compterons ensemble”）。
- **Dickens Festijn Deventer**：第 34 届，12 月 12–13 日周六–日，
  10:00–17:00，Bergkwartier，网上 €7.50 / 门口 €9，7 岁及以下免费，
  950+ 角色。
- **Belastingplan 2027**：Tweede Kamer 11 月 12 日以 76–74 通过；
  Eerste Kamer 辩论 12 月 7–8 日、投票 12 月 15 日；VVD 在 Eerste Kamer
  有 **9** 名参议员（初疑为 10 是错的——Jan Anthonie Bruijn 出任大臣后
  10→9，已由 Wikipedia 与 accountancyvanmorgen 证实）；
  Eerste Kamer 75 席 / Tweede Kamer 150 席；Eerste Kamer 只能通过或否决，
  不能修改。Q90 键 A（76–74）、Q92 键 A（9）正确。
- **Elmer 3voor12 Award 2026**：MAN, OH MAN!，第 23 位获奖者，
  11 月 26 日晚在 3FM 公布。
- **Expeditie Robinson 2026**：19 名选手 11 月 1 日周日始于马来西亚
  （南中国海）；每周日 20:00 RTL 4；4 集后出局 3 人：Maxime Meiland（第 2 集）、
  Eliyha Altena（第 3 集）、Omar Souidi（第 4 集）；第 7 集 12 月 13 日周日；
  决赛 2027 年 2 月 28 日周日。（注：Wikipedia 称 Meiland “首位被投出”，
  Ziggo 称其因伤退出——报纸只列姓名、未写原因，无冲突。）
- **年度词汇**：Cambridge `human`（11 月 18 日）、Collins `mogging`
  （11 月 3 日）、Oxford 获奖者 12 月 1 日公布（报纸未提词名、只写日期，正确）。
- **F1**：Antonelli 总冠军 427 分，Verstappen 第 2 名 316 分（卡塔尔站 11 月 27 日后）；
  阿布扎比收官战 12 月 6 日周日。
- **de Boo**：11 月初自行车训练中与 Kjeld Nuis 相撞锁骨骨折；
  缺席 Thialf 世界杯 12 月 4–6 日。
- **Sinterklaas**：12 月 6 日周日离开；Muiden Muiderslot 17:00 起免费入场，
  告别 17:15，灯光游行约 15 分钟至码头 → 船约 17:45。
  Coevorden 活动 12 月 6 日周日，许可窗口 17:30–19:30（报纸 “rond 18:30”
  落在窗口内；18:30 这一精确分钟未见直接来源，见 §9）。
- **圣诞市场**：Haarlem 12 月 11–13 日约 350 摊位免费；Dordrecht Decembermarkt
  12 月 10–13 日 Grote Kerk 周边；Leiden 12 月 11–13 日及 17–20 日；
  Groningen 瑞典市场 12 月 12–13 日 €10（Oude Suikerfabriek）；
  Utrecht Molen de Ster 12 月 12–13 日；Zeist 12 月 13 日 275+ 摊位
  （报纸写 “meer dan 250”——保守表述，正确）；
  Valkenburg 洞穴市场至 12 月 30 日 €9–11；Amsterdam Light Festival
  11 月 26 日–1 月 17 日；Winter Efteling 11 月 16 日–1 月 31 日。
- **算术复核**（正文逐项验算）：Q46 71−34=37 ✓；Q85 34+28=62 ✓；
  Q87 34+28+22+16=100 ✓（图表值 34/28/22/16，标注为 OEFENDATA 练习数据）。
  Q41/Q107 `is geklommen`（klimmen 取 zijn）✓；Q94 `verwerpt` ✓；
  Q105–112 完成时/被动态 ✓；Q139/Q140 反向翻译与荷兰语原文一致 ✓；
  P7 金句逐句对照来源页核实（如 #5 PSV 4–0，Pagina 4）。
- **A Christmas Carol 细节**（1843 年、1843 年 12 月 19 日出版、六周写成、
  Jacob Marley、三位幽灵）未另行联网复核，为通用知识，由 core 文本承接；
  若需可补核。

## §6 全文结构与韩语层

- `.text.md` 全文 461 行已通读。编号：142 条编号练习 + 25–28 与 141–144
  两组匹配题 = 150 题，无缺号、无重号。
- 难度分布：A2 48 / B1 71 / B2 31（正则计数 45/71/28，因两组 4 项匹配题题头各计一次）。
- Q150 范文经逐词数 = **100 词**，与 P8 标注一致。
- 分页分布 10/18/18/18/18/18/12/38；题型：완성하기 65 / 하나 고르기 44 /
  어휘 연결하기 8 / 참·거짓 7 / 문장 만들기 8 / 빈칸 채우기 13 / 번역 4 / 작문 1。
- 韩语层抽查：注释一致（如 Q36 `aftellen: tellen af(분리 동사)`——
  분리 동사 = 可分动词，正确）；Q137/Q138 译文自然；全文通读未发现韩语错误。
  未跑独立的韩语专项审计工具——检查方式为通读，非单独的韩语校对轮。

## §7 8 卡目检 — 全部干净

逐张目检 `cards/` 8 张 PNG（1950×2700）：

| 卡 | 文件 | 目检结果 |
|---|---|---|
| P1 | p1-voorpagina.png | 干净。刊头、Top 10 横幅、议程栏、图片说明与 BLIKSEMQUIZ 均完整；图片版权行在位 |
| P2 | p2-leven.png | 干净。无溢出；中栏留白为正常版式；练习 A–D（Q11–28）完整 |
| P3 | p3-cultuur.png | 干净。Q36 在版面上为 `Rond 19:50 uur tellen wij samen __ (aftellen).`，与 §2 一致；无溢出 |
| P4 | p4-sport.png | 干净。比分栏、赛程栏、练习 A–D（Q47–64）完整；“Stade Rennais” 文字层已核实（见 §5） |
| P5 | p5-jongeren.png | 干净。图片（热带海湾）版权行在位；练习 A–D（Q65–82）完整 |
| P6 | p6-verdieping.png | 干净。图表 34/28/22/16 与 OEFENDATA 标注完整；练习 A–D（Q83–100）完整 |
| P7 | p7-taal.png | 干净。金句栏 8 句与来源页标注一致；读者来信样信、图片版权行在位 |
| P8 | p8-toets.png | 干净。测试题 Q113–150 与答案区 150 条全部在位，无截断；Q36 答案 `36. af – aftellen: tellen af(분리 동사)` 在位；Q150 范文 100 词（见 §6） |

8 张图片版权行全部在位（p1 pocket watch：photo-nic.co.uk nic chiro / Unsplash – CC0；
p2 Westertoren：Wim van Rossem / Anefo, National Archief – CC0；
p3 运河船：W. Punt / Anefo, Nationaal Archief – CC0；
p4 1912 年队照：Spaarnestad Photo / Wikimedia Commons – publiek domein；
p5 热带海湾：Elise Iovenko / Unsplash – CC0；
p7 书店：Cristina Gottardi / Unsplash – CC0；
p8 钢笔书本：Aaron Burden / Unsplash – CC0）。
无溢出、无重叠、无页脚侵入、无文字截断。

## §8 wrap-check（换行检查）

`tools/` 中无独立的 wrap-check 工具（已查 `tools/README.md` 与 `gates.py`——
后者为 W47 专用、硬编码路径）。本轮按以下四项执行 wrap-check，均通过：

1. `spill_sweep.py`：0 SPILL（见 §3）。
2. `occlusion_audit.py`：0 flags（见 §3）。
3. print 与 web 两个 PDF 的 `-raw` 文字层均 0 行以连字符 `-` 结尾——
   无单词被断行连字符切断；两版文字层逐字节一致。
4. §7 的 8 卡逐张目检：无文字被截断、无答案行被切断。

## §9 备注（非 blocker，不影响定稿）

1. **ABSTRACT.txt**：任务下达时缺失（fanout 遗留缺口，另一 agent 在补）。
   本轮写报告前核查：该文件已由补 abstract 的 agent 补上——359 字节，
   2026-12-05 22:44，内容为本版韩语 abstract（Top 2000、Gouda、荷甲 14 轮、
   Belastingplan、150 题、A2–B2）。本轮未校对该文件内容（非本轮范围），
   仅记录其现已存在；KIT §9/§10 中“缺失”的表述为同步时的状态，本轮不改动。
2. **Stembus 开放时间**：报纸 “Elke dag van 12:00 tot 16:00 uur” 已由
   Heusden 与 Middelburg 两地市政府公告证实；某博客转述的 12:00–18:00
   为误写（见 §5）。此前未决细节已解决，无问题。
3. **Sparta–AZ 0–2 → 2–4 逆转流程**：本轮已逐球确认（见 §5）。
   此前未直接确认的细节已解决，无问题。
4. **Coevorden 告别时刻 “rond 18:30”**：落在市政府许可窗口 17:30–19:30 内，
   但 18:30 这一精确分钟未见直接来源。表述为约数（rond），在窗口内，
   不构成事实错误，记一笔即可。
5. **A Christmas Carol 细节**：见 §5 末行，未另行联网复核，为通用知识。

## §10 校对方法

- 独立复核：事实逐项重新检索，不复用 core-nl build 13 校对轮或 sync-B 的结论；
  门禁全部用共享工具重跑（`tools/freeze.py`、`tools/p8.py`、
  `tools/occlusion_audit.py`、`tools/boxtitle_check.py`、`tools/spill_sweep.py`），
  自写脚本仅作补充。
- Q36 字符串验证：源码 + SVG（XML 解析拼接词级 `<text>`）+ print/web pdftotext +
  `.text.md` 词序，五层交叉核对；未凭固定字符串 grep 断言 SVG。
- 星期用 `TZ=Europe/Amsterdam date -d` 逐个验算；比分与赛程逐项对照官方/赛事来源。
- 未做：不改源码、不渲染、不 commit、不 push、不跑 `lint --write`、
  不动 ledger/run-log、不碰渲染锁与推循环；未写 ABSTRACT.txt。
