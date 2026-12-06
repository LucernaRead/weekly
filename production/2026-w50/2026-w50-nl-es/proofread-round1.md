# 校对第 1 轮报告 — 2026-W50 nl-es

**结论：定稿**

- 阻塞性问题：**0**
- 非阻塞观察：**4**（见下文；均为风格/既有核心文本问题，不改版）
- 机械门禁：**全部通过**（freeze 8/8、p8 compare CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL）
- 150 题逐题重推：全部答案正确；题数与级别分布与 KIT 一致
- 事实：逐项以 2026-12-01 公开来源新鲜核实，全部属实

---

## 1. 核对对象（SHA-256 已验，与 KIT 一致）

| 文件 | SHA-256 | 大小 |
|---|---|---|
| print `De-Lucerna-VOL7-nl-es.pdf` | `1729406af00269c997bb39ba9ee6c78136b284b81848cabf4de0af26fbc45649` | 11,378,166 B |
| web `De-Lucerna-VOL7-nl-es-web.pdf` | `f587f431040b47596038233ead3c1ff6d5228acc828a763f5337f3688e88d50e` | 1,630,495 B |
| `.text.md` `2026-w50-nl-es.text.md` | `26b9577e00dbece34097a7d70f80c2ef927f9360e62032eed0b0eb71aebec328` | 50,440 B |

- 8 页，1462.5 × 2025 pts；print/web 文字层字节相同（各 48,915 B，`cmp` 无差异）
- `production/volumes.json`：2026-W50 = **7**（VOL.7 ✓）
- P8 最小字号 PyMuPDF 实测 **10.125 pt**（与 KIT 一致）
- ABSTRACT.txt：单行西班牙语，无 ASCII 双引号，内容与本期一致
- 刊期：2026-12-07–2026-12-13（masthead "WEEK VAN 7 DECEMBER TOT EN MET 13 DECEMBER 2026" ✓）

## 2. 机械门禁（独立重跑，新日志）

日志目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-es-round1/proof-round1/`

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 OK** |
| freeze diff（vs core-nl） | rc=0；+453 Latin strings、+16 CJK（全为 U+3000，每页 2 个） |
| tools/p8.py compare | **CLEAN**；150/150；keydiff=[137,138]（翻译键重定向，仅提示信息） |
| tools/occlusion_audit.py | selftest OK，**0 flags** |
| tools/boxtitle_check.py | **0 DEFECT**（19 标题，261 正文行） |
| tools/spill_sweep.py | **0 SPILL**，51 OBSERVE |

## 3. 150 题逐题重推

- 编号完整 1–150（142 行单题 + 分组 25–28、141–144）
- 级别重算：**A2 48 / B1 71 / B2 31**，与 KIT 一致
- 模型范文 Q150（Tekstmodel）实数 **100 词**（初次 124 词为正则误捕尾部说明行）
- 全部答案逐题对照正文核对无误，包括：Q1–10（Top 2000）、Q11–24（圣诞市场）、Q25–28/Q141–144（配对）、Q29–33（Gouda）、Q34–42（填空/语法）、Q43–46（算术：26−21=5、71−34=37）、Q47–56（Eredivisie/欧洲赛）、Q57–60（过去时）、Q61–75（3voor12/Robinson/图表）、Q76–82（gaan + 不定式/阅读）、Q83–87（图表加总 34+28+22+16=100）、Q88–96（Belastingplan）、Q97–100（造句）、Q101–104（词汇）、Q105–112（语法）、Q113–120（阅读理解）、Q121–128（市场/榜单）、Q129–132（Sanne 阅读）、Q133–136（造句）、Q137–140（西荷翻译）、Q145–149（对话）、Q150（范文）
- 荷兰语语法抽查（完成时、被动态、过去时、句型 Q36–42、57–60、94、97–100、105–112、133–136；翻译 Q137–140）：全部正确
- P7 金句 8 句逐句核对原文，一字不差，页码标注全部正确（含 «Op 6 december zwaaien we Sinterklaas uit: tot volgend jaar!» 出自 P7 词汇节，标注 Pagina 7 正确）

## 4. 日期星期（`date -d`，Europe/Amsterdam）

全部核对无误：2026-12-07 一、12-08 二、12-09 三、12-11 五、12-12 六、12-13 日、12-14 一、12-15 二、12-06 日、12-04 五、12-05 六、2026-11-12 四、2026-11-17 二、2026-12-19 六、2027-02-28 日、1843-12-19 二。

## 5. 事实核实（2026-12-01 公开来源新鲜核实，全部属实）

- **Top 2000**：第 28 届；投票 11 月 30 日 08:45–12 月 7 日 16:00，最少 5 首、最多 35 首；top 10 于 12 月 7 日 17:00–18:00 公布；完整榜单 12 月 14 日；12 月 25 日 00:00 起播出，首次全程上 NPO 3 电视；Top 2000 Café 门票 12 月 12 日 10:00 线上开售（Hilversum）；投票巴士 12 月 5 日 Groningen（Grote Markt）/ 12 月 6 日 Diepenheim（圣诞市场），现场 12:00–16:00；2025 年前三：Bohemian Rhapsody / Piano Man / Hotel California
- **Gouda bij Kaarslicht**：第 71 届，12 月 11 日 14:00–22:00，点灯仪式 19:00–20:00 于 Waag（市政厅装修至 2027 年中），倒数约 19:50，圣诞树来自 Kongsberg（20–30 米），传统始于 1956，Omroep West 直播
- **Dickens Festijn Deventer**：第 34 届，12–13 日 10:00–17:00，Bergkwartier，€7.50 线上 / €9 现场，7 岁及以下免费，950+ 角色
- **Eredivisie 第 14 轮**：9 场结果全部吻合（含 Feyenoord–Ajax 1–1，Brandt 4'、Valente 8'、Paes 67' 扑出 Ferri 点球；PSV–GAE 4–0；NEC–Twente 0–1；ADO–Utrecht 3–4）；积分榜 PSV 32、Twente 30、Ajax 29、AZ 27、Heerenveen 27、Feyenoord 26（第 6）
- **欧洲赛**：Real Madrid–PSV 5–1（Perišić 32' 点球，下半场皇马 5 球）；Feyenoord–Porto 0–1（Targhalline 乌龙 2'）；Sparta Prague–AZ 2–4（0–2 落后逆转）；NEC–Rennes 3–1；5 轮后 NEC 10 分（第 8）、AZ 9 分（第 10）
- **第 15 轮（12 月 4–6 日）**：AZ–PSV 12 月 5 日 20:00、Ajax–Utrecht 12 月 6 日 14:30；**第 16 轮（12–13 日）** 赛程全部吻合，Twente–Sparta 推迟至 2027 年 2 月 6/7 日（文中 "begin februari 2027" ✓）
- **12 月 8–10 日欧战**：Viking–Feyenoord 12 月 8 日 18:45（Stavanger）；PSV–Atlético 12 月 9 日 21:00；AZ–Sturm Graz 与 Ararat-Armenia–NEC 12 月 10 日 18:45
- **3voor12**：2026 年奖授予 Elmer《MAN, OH MAN!》，第 23 位得主（11 月 26 日公布）；Song van het Jaar 音乐节 12 月 4 日 TivoliVredenburg（IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken）；投票自 11 月 9 日起
- **Expeditie Robinson**：2026 季 11 月 1 日开播，RTL 4 每周日 20:00，19 名选手，马来西亚 Langkawi 群岛拍摄；第 7 集 12 月 13 日；决赛 2027 年 2 月 28 日（共 18 集）；前 4 集后出局 3 人（Maxime、Eliyha、Omar）
- **Belastingplan**：二院 11 月 12 日以 76–74 通过；一院 12 月 7–8 日辩论、12 月 15 日表决，2027 年 1 月 1 日生效；VVD 占 9 席，支持于 11 月 17 日确认；34+9=43 构成多数；一院只能通过或否决、不能修改
- **Top 40 第 48 周**：Babydoll 第 1、Last Christmas 第 21、Mariah Carey 第 26（回归）
- **年度词**：Cambridge "human"、Collins "mogging"、Oxford "slopaganda" 于 12 月 1 日公布（文中仅提 Cambridge/Collins 并说 Oxford 于 12 月 1 日公布，未写胜出词——无误）
- **F1**：Antonelli 总冠军 427 分，Verstappen 第 2（316 分），阿布扎比决赛 12 月 6 日
- **Thialf 速滑世界杯第 3 站**：12 月 4–6 日；Jenning de Boo 锁骨骨折缺席
- **Sinterklaas**：12 月 6 日离境，Muiden 17:15 于 Muiderslot 集合、船约 17:45 出发；Coevorden 告别活动 17:30–19:30（文中 "rond 18:30" 合理）
- **圣诞市场**：Haarlem 11–13 日约 350 摊免费；Dordrecht Decembermarkt 10–13 日（Grote Kerk 周边）；Leiden 11–13 日 + 17–20 日；Valkenburg 洞穴市场 €9–11（至 12 月 30 日）；Groningen 瑞典市场 12–13 日 €10；Utrecht Molen de Ster 12–13 日免费；Zeist Kerststad 12 月 13 日 250+ 摊；最繁忙周末 11–13 日
- **其他**：寒假 12 月 19 日（周六）开始（官方规定，至 2027 年 1 月 3 日）；《圣诞颂歌》六周写成、1843 年 12 月 19 日出版；2026 年 12 月 13 日为将临期第 3 主日；Amsterdam Light Festival 至 2027 年 1 月 17 日；Winter Efteling 至 2027 年 1 月 31 日

## 6. 版面（8 页渲染图逐页目检）

P1–P8 逐页看过：无溢出、无重叠、无页脚侵入、无缺图；P8 答案清晰可读且与 .text.md 一致。

## 7. .text.md 与 PDF 文字层对照

- 程序化对照（PyMuPDF 按栏排序提取）：113 行荷兰语正文行中 111 行逐字命中；其余 2 行经片段核实亦在 PDF 中（跨栏断句所致，非内容差异）：
  - "En zaterdag 12 december om 10:00 uur begint de kaartverkoop voor het Top 2000 Café…"（P1 跨栏）
  - "Wat betekent dit voor jou? Belasting gaat over loon, sparen en kopen…"（P6 跨栏）
- P1 目录页码核对：p2 圣诞市场 ✓、p3 Gouda ✓、p4 欧洲足球 ✓、p5 Elmer 与 Robinson ✓、p6 Belastingplan ✓
- 文内互指核对："(meer op pagina 5)"（Top 2000，P5 有相关内容 ✓）、"zie pagina 4"（Eredivisie ✓）、"lees je op pagina 3"（Gouda ✓）、"pagina 7, Brieven van lezers" ✓；P1 "DEZE WEEK" 日程（MA 7 / DI 8 / WO 9 / VR 11 / ZA 12）全部与正文一致；"in de artikelen op pagina 2–6" ✓

## 8. 非阻塞观察（不改版，仅记录）

1. **P2 "LICHT" 词汇注释同义反复**："Luz de las velas: la luz de las velas"；P1/P2 注释 "gratis gratis"（荷兰词 = 西语译文）。风格冗余，符合注释格式，非错误。
2. **P1 "DE WEEK IN CIJFERS" 显示 "28 — e editie"**（间距怪异）。源自冻结核心荷兰语文本，非本 fanout 改动。
3. **Robinson 锚定 "na vier afleveringen zijn er drie uit"**：字面为真，但第 5 集已于 11 月 29 日播出、Denice Dest 为第 4 位出局者。KIT §6 说明四集锚定是核心有意措辞修正；本 fanout 无误，仅作观察记录。
4. **"De stembus reed vorige week"**：相对于刊期周（12 月 7–13 日），投票周（11 月 30 日–12 月 6 日）确为"上周"，表述正确。

## 9. 校对方法

- SOP.md 全文已读（本地版 commit 1462daca；git fetch 失败、隧道断，以本地 SOP 为准）
- 全部机械门禁独立重跑（未复用 builder 日志），新日志见 §2 目录
- 事实逐项以 2026-12-01 公开来源新鲜核实（见 §5）
- 未 import 任何 content*.py；未修改版文件；未 commit/push；未跑 lint --write / insert.py；未取渲染锁

---

*校对员：第 1 轮独立校对 · 2026-12-01 · W50 nl-es*
