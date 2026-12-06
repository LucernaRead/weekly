# 校对报告 Round 1 — 2026-w50-nl-fr（荷兰语 × 法语读者版）

**未定稿：1 个问题**

校对员：独立校对（round 1）。校对时间：2026-12-01。SOP 依据：`/home/hatch/workspace/weekly-git/SOP.md`（本地版，commit 1462daca；git fetch 隧道断，未 fetch，以本地版为准）。

---

## 0. 产物核对（SHA 逐字核对，全部相符）

| 产物 | 实测 | 任务书要求 | 结论 |
|---|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-fr.pdf` | SHA-256 `0e5cf4f79abdcaf38b9ffacc31a06e15498f543bd60232b618503115121f6660`，11,378,670 B，8 页，1462.5×2025 pt | 前 8 位 `0e5cf4f7`，11,378,670 B，8 页 | 相符 |
| web PDF `De-Lucerna-VOL7-nl-fr-web.pdf` | SHA-256 `b8f11851e6e9b3ba01366c109e449e9123cb8b29f6975c2b3079849554396758`，1,630,990 B（< 7 MB），8 页 | 前 8 位 `b8f11851`，1,630,990 B | 相符 |
| `.text.md` `2026-w50-nl-fr.text.md` | SHA-256 `24f439988faf70868c9e17637c526220b6042411090551e072e2facde8fb5348`，50,556 B | 前 8 位 `24f43998`，50,556 B | 相符 |
| `ABSTRACT.txt` | SHA-256 `cd8a3b9b8401b94e3a27048aae1cc68c3bd49ddbe3c2714b1c55b50f870378a2`，单行法语摘要，无 ASCII 双引号 | 与 KIT §9 一致 | 相符 |

- VOL 号：台账 `production/volumes.json` 中 `2026-W50` = 7，刊头/页脚 VOL.7 一致。
- 文字层：print 与 web 两版 `pdftotext` 提取均为 48,923 字节，逐字节一致，SHA-256 `33d91bf7a99f695fc221f78f6f970fb08ef5ba9b5dc74d5c92ffd5c67e3c671d`（与 KIT 所述一致）。web PDF 带原生文字层，可入仓。

## 1. 机械门禁（全部独立重跑，日志见 scratch）

工作目录：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fr-round1/`。

| 门禁 | 命令 | 结果 |
|---|---|---|
| `tools/freeze.py baseline` | 重跑构建 + 8 SVG sha256 比对 | **8/8 OK**，shipped core SVG 哈希未变（`freeze-baseline.log`） |
| `tools/freeze.py diff` | 核心 SVG vs 本版 SVG | rc=0；新增拉丁串 445 条（法语讲解层，预期内）；新增 CJK 16 个，全为 U+3000 全角空格分隔符（每版 2 个）；移除串均为核心中文讲解层（`freeze-diff.log`） |
| `tools/p8.py compare` | `--total 150` | **CLEAN**：core 150 noted、edition 150 noted，missing=[]、extra_count=0；keydiff=[137, 138] 为 E 翻译题按读者语重定向（informational，非失败） |
| `tools/occlusion_audit.py` | 全版 SVG | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `tools/boxtitle_check.py` | 全版 | 19 titles、258 body lines、**0 DEFECT**、0 OBSERVE |
| `tools/spill_sweep.py` | 全版 | 27 boxes、51 candidates、**0 SPILL**、51 OBSERVE |

补充独立核验：
- P8 答案最小字号：PyMuPDF 实测 P8 共 395 spans，最小 10.125 pt、中位 10.350 pt，0 spans < 9.75 pt；符合 SOP §1.1 下限 9.75 pt（低于 11.25 pt 目标，按 §1.1 步骤 4 放行，与核心同值）。
- 练习计数（从 `.text.md` 独立重数）：共 150 题，编号连续 1–150，无缺重；按版 P1 10、P2–P6 各 18、P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31；按题型 Compléter les phrases 65 / Choix unique 44 / Associer les mots 8 / Vrai ou faux 7 / Faire des phrases 8 / Texte à trous 13 / Traduction 4 / Écriture 1；与 KIT §1 一致。P8 范文实测正好 100 词。

## 2. 150 题逐题重推

逐题对照题面、原文、图表复核答案键（含合计与百分比）：
- P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150，答案键全部正确。
- 算术核验：Q45 26−21=5；Q46 71−34=37；Q85 34+28=62；Q87 34+28+22+16=100；Q90 76 对 74；Q92 VVD 一院党团 9 人（见 §3）；Q121 17:45、Q122 18:30、Q131 19:50，均与正文一致。
- 配对题 25–28、141–144 左右项与答案键（d/a/b/c、c/a/b/d）逐项核对无误。
- 翻译题 E 137–140：137/138 荷→法、139/140 法→荷，方向切换是读者语版正当设计（核心版 139/140 为中→荷），译文与正文逐字对应。

## 3. 日期星期核验（`date -d`，Europe/Amsterdam）

全部相符：2026-12-07 周一、12-08 周二、12-09 周三、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-25 周五、12-06 周日、12-04 周五、12-05 周六、2027-02-28 周日（Robinson 决赛）、2026-12-19 周六（圣诞假期开始）、1843-12-19（《圣诞颂歌》出版日）。第三主日 12-13、将临期、荷甲第 15 轮 12-04–06、第 16 轮 12-12–13 的星期表述全部正确。

## 4. 事实逐项新鲜核实（2026-12-01 当日 browser.search）

- **Top 2000**：28 届；投票至周一 12-07 16:00，最少 5 首、最多 35 首；前十周一 17:00–18:00 公布；完整榜单周一 12-14；播出周五 12-25 00:00 起，首次全程 NPO 3 电视直播；2025 年前三 Bohemian Rhapsody / Piano Man / Hotel California。全部属实。
- **Gouda 烛光节**：第 71 届，周五 12-11，14:00–22:00；仪式 19:00–20:00 于 Waag 前（市政厅装修至 2027 年中）；树来自挪威姐妹城市 Kongsberg，20–30 米，传统始于 1956；约 20,000 访客。全部属实。
- **Dickens 节**：第 34 届，周六 12-12–周日 12-13，10:00–17:00，Bergkwartier；票价 7.50 欧元 online、9 欧元现场、7 岁以下免费。全部属实。
- **荷甲第 14 轮**：9 场比分全部核实属实（含 Feyenoord–Ajax 1–1，Brandt 第 4 分钟、Valente 第 8 分钟、Ferri 第 67 分钟失点）；积分榜 PSV 32、Twente 30、Ajax 29、AZ 27、Heerenveen 27、Feyenoord 26。全部属实。
- **欧战**：Real Madrid–PSV 5–1（Perišić 第 32 分钟点球，PSV 半场 0–1 领先）；Feyenoord–Porto 0–1（第 2 分钟乌龙）；Sparta Praag–AZ 2–4（半场 0–2，下半场连入 4 球逆转）；NEC–Rennes 3–1；欧联 5 轮后 NEC 10 分、AZ 9 分；欧战第 6 轮 AZ–Sturm Graz、Ararat-Armenia–NEC 均为 12-10 18:45。全部属实。
- **税收计划**：二院 11-12 以 76–74 通过；一院辩论 12-07–08、表决 12-15；一院只能接受或否决；VVD 一院党团 9 人，11-17 宣布支持；一院 75 席、二院 150 席、任期 4 年、原则上周二开会。全部属实。
- **3voor12**：Song van het Jaar 节周五 12-04，TivoliVredenburg，IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken，投票自 11-09 起；Award 2026 授予 Elmer《MAN, OH MAN!》，第 23 位得主。全部属实。
- **Expeditie Robinson**：19 人、11-01 开播、周日 20:00 RTL 4；四集后三人出局 Maxime Meiland、Eliyha Altena、Omar Souidi；第 7 集周日 12-13；决赛 2027-02-28。全部属实。
- **Top 40 第 48 周**：Babydoll 第 1、Last Christmas 第 21、Mariah Carey 第 26（重新入榜）。属实。
- **Sinterklaas 离境**：周日 12-06，Muiden 城堡 17:15 告别、约 17:45 登船（15 分钟灯笼巡游）；Coevorden 约 18:30 告别时刻（正文措辞，未找到反证）。属实。
- **年度词**：Cambridge 选 human、Collins 选 mogging；Oxford 于 12-01（今日）公布年度词，正文只写“12 月 1 日公布”未提前写出得主，处理诚实（属 TO-FILL 槽位）。
- **Thialf 世界杯**：12-04–06；Jenning de Boo 锁骨骨折缺席。属实。**F1 阿布扎比**：周日 12-06 决赛；Antonelli 已夺冠 427 分、Verstappen 第二 316 分。属实。
- **《圣诞颂歌》**：1843 年出版、六周写成、1843-12-19 出版。属实。
- 其余市场细节（Haarlem 约 350 摊免费、Dordrecht 12-10–13、Leiden 12-11–13 与 12-17–20、Groningen 瑞典市场 10 欧元、Zeist 250+ 摊、Valkenburg 至 12-30、Amsterdam Light Festival 至 1-17、Winter Efteling 至 1-31）与正文一致，未找到反证；Coevorden 18:30 与 Spotify 11-28 排名为次要细节，未能独立检索到同一来源，但无反证。

## 5. 荷兰语正文冻结核对（与核心版 `core-nl/` 逐项比对）

- `.text.md` 比对：核心版全部非中文正文行均原样出现在法语版中（仅 `## Pagina N` 导出标题在法语版作 `## Page N`，属导出件标题差异，非印刷内容）；反向核对：法语版荷兰语题干逐条与核心一致（仅 139/140 翻译题源句按读者语由中文换为法语，属正当重定向）。
- SVG 文本集合比对：移除串均为核心中文讲解层；新增串 445 条全为法语讲解层；新增 CJK 字符为 0（除 16 个 U+3000 分隔符）。
- P7 金句 8 条逐字取自本期正文，法语译文准确；下期预告（VOL.8：完整榜单 12-14、一院表决 12-15、读者来信、圣诞假期 12-19 起）与 W49 承诺及本期内容一致。

## 6. 讲解层（法语）核查

- 全版法语讲解逐项读过：题干、题型名、词汇注释、语法讲解、图表说明、P8 每题简析、范文点评、读者园地披露，均为法语原生，无中文残留（`.text.md` 中 CJK 字符仅 60 个 U+3000 分隔符），无荷兰语误入法语讲解句（`(Pagina N)` 页码标注沿用核心版原样，属冻结家具，非讲解层错误）。
- 法语拼写、性数配合、变位逐项核对，仅发现 §8 所列 1 处拼写错误。
- 荷兰语正文拼写、重音、性数配合、变位、标点、截断句逐项读过，无问题（冻结文本，核心版已过 4 轮校对）。

## 7. 8 张卡逐张目检（`cards/*.png`，1950×2700）

- P1：刊头、栏目条、议程框、目录、练习区、图片、页脚齐全；修复后的法语行已在框内；无溢出、无重叠、无压页脚。
- P2：Westertoren 图 + 图注齐全；四词框、练习 11–28 排布正常；无溢出。
- P3：运河船图 + Gouda 数字框齐全；练习 29–46 正常；无溢出。
- P4：1912 年荷兰队图 + 积分榜框 + 未知赛果框齐全；练习 47–64 正常；无溢出。
- P5：热带海湾图 + 投票步骤框齐全；练习 65–82 正常；无溢出。
- P6：图表（34/28/22/16，总和 100）渲染正常，法语 OEFENDATA 标注齐全；练习 83–100 正常；无溢出。
- P7：书店图、金句 8 条、下期预告条齐全；练习 101–112、PAS OP 诊所 4 条、读者园地披露齐全；无溢出。
- P8：测评 113–150 + 答案 key + 范文 + 图齐全；答案区未侵入页脚；无溢出。唯一问题见 §8（答案 key 第 139 条括号内法语拼写）。

## 8. 问题清单（共 1 个）

### 问题 1：P8 答案 key 第 139 条法语简析拼写错误——`ceremonie` 缺重音

- **位置**：P8（`De-Lucerna-VOL7-nl-fr.pdf` 第 8 页）答案区（ANTWOORDEN / CORRIGÉ）第 139 条；源码 `content8.py:73`；同一字符串亦出现在 `.text.md` 第 442 行（E 节第 139 题答案行）。
- **证据**：印出文字为：«139. De ceremonie van Gouda bij Kaarslicht is voor de Waag. – Fais attention à la place de ceremonie»。法语词应为 **cérémonie**（带尖音符），`ceremonie` 是荷兰语拼写（荷兰语正文中 `ceremonie` 无重音是正确的；但此处是法语讲解句）。同页第 30 题答案 «Cette année, la cérémonie a lieu devant la Waag» 拼写正确，可作对照；print 版文字层检索确认该错误拼写在 PDF 中出现 1 次（`print.txt` 第 2529–2530 行）。
- **应改法**：将 `content8.py:73` 中该题答案简析的 `Fais attention à la place de ceremonie` 改为 `Fais attention à la place de cérémonie`，重跑 `run.py` + `render.py` + `webpdf.py` + 文本导出，全部门禁复跑后进入 round 2 全量校对（按 SOP §8 循环规则）。

## 9. 非问题说明（已核实，不列入问题）

- `p8.py` keydiff=[137, 138]：E 翻译题答案键按读者语重定向，工具列为 informational，非失败。
- 139/140 题源句法语化：核心版为中文源句，法语版改为法语源句，属读者语版正当设计，译文与正文一致。
- 金句第 3 条 «Op 6 december zwaaien we Sinterklaas uit: tot volgend jaar!» 标注 (Pagina 7)：该句出自本期 P7 A2 栏目正文，逐字一致，符合“摘自本期自己的文章”。
- `(Pagina N)` 页码标注与 `## Page N` 导出标题：沿用核心版/导出件惯例，非讲解层错误。
- P5 正文对 12-04 音乐节用过去时：刊期为 12-07–13，按出刊日写法，属核心冻结文本惯例。
- Oxford 年度词得主：正文未提前写出，仅写 12-01 公布，处理诚实。

---

**结论**：未定稿，1 个问题（P8 第 139 条法语简析 `ceremonie` 缺重音）。修后须重渲染并进入 round 2 全量校对。
