# 校对报告 Round 1 — 2026-w50-nl-de（目标语荷兰语 × 读者母语德语）

- 校对员：独立校对员，第 1 轮，怀疑视角（不采信旧结论，全部独立重跑、重读、重核）
- 校对时间：2026-12-04（UTC 约 20:30–21:30，美国东部时间）
- 版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-de/`
- 核心对照：`/home/hatch/workspace/weekly-git/production/2026-w50/core-nl/`（round5 定稿，build 12）
- 依据：SOP.md §8 全量校对；Python 一律 `tools/venv/bin/python`；门禁日志与中间件在
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-de-round1/`
  （freeze 输出因工具要求 out 目录须在被复制的构建目录之外，放在该 hidden_files scratch 下；
  版内 `scratch-nl-de-round1/` 只放本报告引用的轻量日志）

## 结论：定稿

本轮全量校对**零阻塞问题**。门禁 8 项全绿，150 题逐题重推全对，日期星期全对，
事实抽查全部外部核实通过，8 卡逐张目检无溢出/重叠/压字/压框线，fix1 已同步到位，
TO-FILL 均有明确槽位与披露、无编造。按 SOP §8，本轮即为定稿轮。

**注意（与派单前提不符，独立核实后纠正）**：派单称“本版尚未同步 fix1”，
实测不成立——本版已含全部 fix1 改动（见 §5）。无需再同步 fix1。

## 1. 三产物 SHA-256 与大小（实测，与 KIT §9 逐字一致）

| 产物 | 大小（字节） | SHA-256（前 8 位 / 全值） |
|---|---|---|
| print `De-Lucerna-VOL7-nl-de.pdf` | 11,378,594 | `0846a163…` / `0846a1635fe7a21ec4f2bb4f9b8e998ec91230787ef37c2e4768c1f75ecfcab7` |
| web `De-Lucerna-VOL7-nl-de-web.pdf` | 1,630,945 | `44e499ed…` / `44e499ed633ed90fee6a72c4a3fa96c501ad0c51ee0bbacd58e17745f316aad7` |
| 文本 `2026-w50-nl-de.text.md` | 50,635 | `242cc20a…` / `242cc20aeb6ddadf34d3653d03c6f381bd21c5b03f4b55e8a292697889e5b17a` |

刊头 VOL.7、刊期 2026-12-07–13、副标「TEXT AUF NIEDERLÄNDISCH　ERKLÄRUNGEN AUF DEUTSCH」、
页脚「Seite N von 8」8 页齐全。`ABSTRACT.txt` 德语一行、无 ASCII 双引号，含 VOL.7、
日期、主题、A2–B2、150 Übungen。

## 2. 门禁独立重跑（逐项结果）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（核心 core-nl） | **8/8 OK**，rc=0；shipped 核心 SVG 重建后 sha256 全等，8 文件 re-hash 无改动 |
| `freeze.py baseline`（本版 nl-de） | **8/8 OK**，rc=0；重跑构建与 shipped 本版 SVG 全等 |
| `freeze.py diff`（核心 SVG vs 本版 SVG） | rc=0；新增拉丁串 482 条（德语讲解层，预期内）；新增 CJK 字符 13 个，全部为 U+3000 全角空格分隔符；荷兰语正文冻结 |
| `p8.py extract`（本版 P8） | **150/150** |
| `p8.py compare`（核心 vs 本版） | **CLEAN**；missing=[]、extra_count=0；keydiff=[137, 138]（E 翻译题答案键按读者语重定向，informational，非失败，与 KIT 一致） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | 25 titles、262 body lines、**0 DEFECT**、0 OBSERVE |
| `spill_sweep.py` | 27 boxes、53 candidates、**0 SPILL**、53 OBSERVE（均为 ABOVE 观察项，无溢出） |
| print/web 文字层 | `pdftotext` 各 48,907 字节，**逐字节一致**（cmp 通过） |
| P8 最小字号（PyMuPDF 实测） | **10.125 pt**，P8 共 397 spans，中位 10.350 pt，0 spans < 9.75 pt；≥ SOP §1.1 下限 9.75 pt，低于 11.25 pt 目标，按 §1.1 步骤 4 放行 |
| `.text.md` 答案附录 | 练习行 142 条 + 配对题头 2 组（25–28、141–144）覆盖 8 题 = **150 distinct（1–150 无缺无重）**；gloss 6、golden 8；范文空白符分词计 100 词（去破折号分词 98 词，仍在题干 80–100 词内）；CJK 0 字符；读者面无 TO-FILL 字样（0 次），「nog niet bekend」×4 |

**一次工具失误记录（已纠正，不影响结论）**：首次跑 `freeze.py baseline` 时把
`--out` 放在被复制的版目录内（版内 scratch），copytree 自我递归，写出 2.3G 嵌套目录、
rc=1。已立即删除该递归目录（磁盘恢复 96G→93G 已用中的一部分），改把 freeze 输出放到
hidden_files 下的 scratch 重跑，两次 baseline 均为 8/8 OK。教训：freeze 的 out 目录
绝不能放在 `--build` 指向的目录树内。

## 3. 150 题逐题重推（全对）

逐题对照题面、原文、图表重算，含：P1 1–10、P2 11–28、P3 29–46、P4 47–64、
P5 65–82、P6 83–100、P7 101–112、P8 113–150。抽查要点：

- 数字：Q45（7−1=6）、Q46（71−34=37）、Q85（34+28=62）、Q87（34+28+22+16=100）全对；
  P6 图表 34/28/22/16 合计 100，标注 OEFENDATA 练习数据。
- 语法：Q36 tellen af（aftellen 可分）、Q39 heeft gevierd、Q41/Q107 is geklommen
  （klimmen 用 zijn）、Q42 hebben meegezongen、Q57 won、Q58 maakte、Q59 verloor、
  Q60 scoorde、Q94 verwerpt、Q105 heb gestemd、Q106 zijn geweest、Q109 aangenomen、
  Q111 wordt、Q112 verworpen 全对。
- 判断：Q62（1–1 是平局非胜 → Niet waar）、Q63（NEC 欧战 5 场 10 分 → Waar）、
  Q81（Award 是最佳专辑非最佳歌曲 → Niet waar）、Q82（决赛 2027-02-28 非圣诞 → Niet waar）全对。
- 翻译：Q137/Q138 荷→德、Q139/Q140 德→荷全对；Q138 德语答案「Der PSV hat zu Hause
  mit 4–0 … gewonnen」中「zu Hause」经核实正确（见 §5）。
- 配对：25–28（d/a/b/c）、141–144（c/a/b/d）与 P8 SVG 内 a–d 选项原文逐项核对一致；
  选项原文在 SVG 内齐全（a. het licht van kaarsen… / b. de bus die stemmen ophaalt… /
  c. de tien beste liedjes… / d. het moment waarop de Kamer ja of nee zegt）。
- 金句：P7 8 条逐字取自本期正文（P1×2、P7×1、P3×1、P4×1、P5×1、P6×2），
  与正文逐字一致，德语简析页码（Seite 1/3/4/5/6/7）全对。
- 目录：P1 IN DEZE EDITIE 7 条页码与栏目名与各版一致（P7「Drie gereedschappen」
  对应 P7 副标「Drie niveaus, drie gereedschappen」）；P1 议程 MA 7 / DI 8 / WO 9 /
  VR 11 / ZA 12 与日期星期一致。

## 4. 日期星期表（TZ='Europe/Amsterdam'，`date -d` 全核）

| 日期 | 星期（实测） | 文中写法 | 结论 |
|---|---|---|---|
| 2026-12-06 | Sunday | Zondag 6 december（Sinterklaas 离境、Robinson 第 6 集播出日） | ✓ |
| 2026-12-07 | Monday | Maandag 7 december（Top 10 17:00、投票截止 16:00、一院辩论） | ✓ |
| 2026-12-08 | Tuesday | Dinsdag 8 december（一院辩论、Viking–Feyenoord） | ✓ |
| 2026-12-09 | Wednesday | Woensdag 9 december（PSV–Atlético 21:00） | ✓ |
| 2026-12-11 | Friday | Vrijdag 11 december（Gouda bij Kaarslicht） | ✓ |
| 2026-12-12 | Saturday | Zaterdag 12 december（Dickens、圣诞市场周末、Top 2000 Café 售票 10:00） | ✓ |
| 2026-12-13 | Sunday | Zondag 13 december（第三将临主日、Dickens、Robinson 第 7 集 20:00） | ✓ |
| 2026-12-14 | Monday | Maandag 14 december（完整榜单） | ✓ |
| 2026-12-15 | Tuesday | Dinsdag 15 december（一院表决） | ✓ |
| 2026-12-19 | Saturday | Zaterdag 19 december（圣诞假期开始，P7 下期预告） | ✓ |
| 2026-12-25 | Friday | Vrijdag 25 december（Top 2000 播出 00:00 起） | ✓ |
| 2026-11-28 | Saturday | Zaterdag 28 november（Spotify 榜单日；PSV–Go Ahead Eagles 比赛日，见 §5） | ✓ |
| 2026-12-01 | Tuesday | Dinsdag 1 december（牛津年度词公布日） | ✓ |
| 2026-12-04 | Friday | Vrijdag 4 december（3voor12 音乐节、荷甲第 15 轮首日、Thialf 首日） | ✓ |
| 2026-11-12 | Thursday | Donderdag 12 november（二院 76–74 通过税收计划；文中只写日期未写星期，无误） | ✓ |
| 2026-11-17 | Tuesday | Dinsdag 17 november（VVD 一院党团宣布支持；文中只写日期未写星期，无误） | ✓ |
| 2026-12-31 | Thursday | Donderdag 31 december（冬季 Efteling 至 1 月 31 日；文中未写星期） | — |
| 2027-01-17 | Sunday | Zondag 17 januari（阿姆斯特丹灯光节至 1 月 17 日；文中未写星期） | — |
| 2027-02-28 | Sunday | Zondag 28 februari 2027（Robinson 决赛） | ✓ |
| 2027-01-01 | Friday | Vrijdag 1 januari 2027（税收计划生效日；文中未写星期） | — |
| 1843-12-19 | Tuesday | 19 december 1843（《圣诞颂歌》出版日；文中只写日期） | ✓ |

全部文中星期与日历一致，无一错。

## 5. fix1 同步核查（派单前提不成立的证据）

派单称本版尚未同步 fix1。独立核查：核心 `.text.md` 与本版 `.text.md` 逐句比对，
fix1 三处改动在本版**全部在位**，旧版措辞在本版**全部消失**：

| fix1 改动 | 核心 | 本版 |
|---|---|---|
| PSV 主场 4–0：「PSV won met 4–0 van Go Ahead Eagles」 | 有 | 有 |
| 旧版「0–4 bij Go Ahead」（客场） | 无 | 无 |
| Top 40 第 48 周：「Babydoll … nog steeds op nummer 1」「Flower In A Hurricane stijgt tien plaatsen naar nummer 7」 | 有 | 有 |
| 3voor12 音乐节现在时：「Vrijdag 4 december is het 3voor12 Song van het Jaar-festival」 | 有 | 有 |
| Q41/Q107「is geklommen」、Q45「6」、Q57「won」、金句第 5 条 PSV 4–0 | 有 | 有 |
| Q138 德语答案「Der PSV hat zu Hause mit 4–0 … gewonnen」 | —（核心为中文讲解） | 有 |

主客场事实亦经核心 round-1 来源核实（psv.nl / ga-eagles.nl：PSV–Go Ahead Eagles 4–0，
2026-11-28 周六，Philips Stadion 主场），故德语讲解「zu Hause」正确。
**结论：本版已同步 fix1，无 fix1 相关问题。**

## 6. 事实外部新鲜核实（2026-12-04 browser.search，逐项）

| 事实 | 核实结果 |
|---|---|
| Top 2000 第 28 届；投票至 12-07 16:00、最少 5 最多 35 首；前十 12-07 17:00–18:00；完整榜单 12-14；播出 12-25 00:00 起、NPO 3 全程电视首播 | ✓ 多家荷媒一致（broadcastmagazine.nl 等）；12-24 23:00 另有 NPO 1 开幕秀，报纸写的是榜单播出本身从 12-25 00:00 起，不矛盾 |
| 2025 前三：Bohemian Rhapsody / Piano Man / Hotel California | ✓ 与多家报道一致 |
| Gouda bij Kaarslicht 71 届、12-11 周五、14:00–22:00、仪式 19:00–20:00 于 Waag 前（市政厅修缮至 2027 年中）、亮灯约 19:50 | ✓ 官方 welkomingouda.nl（「Vers 19 h 50」）及多家来源一致；核心 KIT §4 已裁定 19:00 为仪式开始、19:50 为亮灯 |
| Dickens Festijn 34 届、12-12–13、10:00–17:00、Bergkwartier、€7.50 网上/€9 门口、7 岁以下免费 | ✓ 官方 dickensfestijn.nl 一致 |
| Top 40 第 48 周：Babydoll #1（第 4 周冠军）、Flower In A Hurricane 升 10 位至 #7（本周最快攀升） | ✓ top40.nl 官方文章一致；Last Christmas / Mariah Carey 不在当周荷兰 Top 40（fix1 按 top40.nl 官方榜核实） |
| 《圣诞颂歌》1843 年 12 月 19 日出版、六周写成；Scrooge、Marley、三鬼 | ✓ 公认事实 |
| Belastingplan：二院 11-12 以 76–74 通过；一院 12-07–08 辩论、12-15 表决；VVD 一院党团 9 人、11-17 宣布支持（34+9=43 席） | ✓ 多家荷媒一致（accountancyvanmorgen.nl、nextens.nl、taxlive.nl 等） |
| 一院 75 席、二院 150 席；参议员由省议会选出、任期 4 年、周二开会；一院只能接受或否决 | ✓ 宪法事实 |
| 3voor12 Award 2026：Elmer《MAN, OH MAN!》、第 23 位得主、最佳荷兰专辑评审奖 | ✓ 3voor12 / Wikipedia / 多家报道一致（11-26 揭晓） |
| 3voor12 音乐节 12-04、TivoliVredenburg（Pandora 厅）、IJSLAND / De Staat / J.Bernardt / IDA / Milolaathetlukken、投票自 11-09 | ✓ TivoliVredenburg 议程与 3voor12 公告一致；「J.Bernardt」「Milolaathetlukken」为艺名官方连写形式，无空格正确 |
| Expeditie Robinson：11-01 开播、19 人、马来西亚、每周日 20:00 RTL 4、第 7 集 12-13、决赛 2027-02-28；四集后三人出局（Maxime Meiland、Eliyha Altena、Omar Souidi） | ✓ Wikipedia 2026 季条目与 Ziggo 一致；「na vier afleveringen」锚定表述字面为真 |
| 年度词：Cambridge 选 human、Collins 选 mogging、Oxford 12-01 公布 | ✓ Cambridge（11-18）、Collins（11-03）、Oxford 12-01 公布（得主 slopaganda，报纸未写得主名，见 TO-FILL 登记） |
| Sinterklaas 离境：Muiden 12-06 17:15 告别、灯笼游行约 15 分钟后登船（约 17:45）；Coevorden 12-06 17:30–19:30 告别活动 | ✓ muiderslot.nl 与 Coevorden 官方许可（Gemeenteblad）一致；报纸「rond 17:45」「rond 18:30」在窗口内 |
| Thialf 世界杯 12-04–06；Jenning de Boo 因锁骨骨折缺席 | ✓ sportzine.nl / bet365 / Eurosport 一致 |
| F1 阿布扎比 12-06 14:00；Antonelli 已是冠军（427 分）、Verstappen 第二（316 分） | ✓ Wikipedia / AFP（12-03 积分榜）一致；冠军在墨西哥站已提前锁定 |
| 圣诞市场：Valkenburg 洞穴市场至 12-30；Dordrecht 12-10–13；Haarlem 12 月第二周末 | ✓ hollandcitytours.com 等一致；其余分市场细节（Leiden 两档、Groningen €10、Utrecht Molen de Ster、Zeist 250+ 摊位）为核心已核实项，本轮未发现反证 |
| 红线扫描 | ✓ 无国际政治；荷兰国内政治（税收计划）属目标国国内政治，允许；无编造民调/引语/赛果；读者园地明确标注编辑部示例信 + 德语披露 + VOL.8 承诺 |

## 7. TO-FILL 登记（只登记，不填数；与核心 KIT §4 一致）

| # | 项目 | 状态 |
|---|---|---|
| 1 | Top 2000 前十实榜 | 未知（12-07 17:00 公布，本轮校对时尚不存在）；正文只写预告 + 披露句，P7 预告 VOL.8 刊登 |
| 2 | 荷甲第 15 轮赛果（12-04–06） | P4「UITSLAGEN: NOG ONBEKEND」框 + 德语披露，无编造 |
| 3 | Thialf 世界杯赛果（12-04–06） | 同上框；de Boo 缺席一事已核实为真 |
| 4 | F1 阿布扎比站结果（12-06） | 同上框；冠军/亚军积分（427/316）已赛前锁定，核实为真 |
| 5 | 3voor12 年度歌曲得主（12-04） | 同上框；**校对后新知**：12-04 23:09 揭晓为 IJSLAND《TIJDSGEEST》（ditjesendatjes.nl）——仅登记，待填数轮处理，本轮不填 |
| 6 | 牛津年度词得主 | P7 只写「12 月 1 日公布」，未写得主名；**校对后新知**：12-01 公布为 slopaganda——仅登记，待填数轮处理 |
| 7 | 佛兰德年度词得主 | 文中未提及，无编造 |
| 8 | Single Top 100 排名 | 未采用，P3 用已核实的 Top 40 第 48 周榜 |
| 9 | Twente–Sparta 推迟 | **已解决**：正文明写推迟至 2027 年 2 月初、具体日期 12 月底公布 |
| 10 | Robinson 集数锚定 | **已解决**：正文与 Q69 均锚定「na vier afleveringen」、三人出局，字面为真 |

## 8. 8 卡目检（cards/*.png 逐张看过）

| 页 | 目检记录 |
|---|---|
| P1 | 刊头、VOL.7、副标、横幅「DE TOP 10 WORDT MAANDAG BEKEND!」、议程框、目录、数字框、练习 1–6、照片+图说、快讯、闪电测验 7–10 均齐全，无溢出/重叠/压字/压页脚；第一栏末句跨栏接续正常 |
| P2 | 标题、正文三栏、照片+图说、WIST JE DAT?、EN JIJ?、四词框、练习 11–28（含 25–28 配对 a–d）均齐全，无溢出/重叠；HINWEIS gloss 框内完整 |
| P3 | 标题、三栏正文、DICKENS LEZEN、MEER LICHT IN DECEMBER、LEZEN EN LUISTEREN、照片+图说、GOUDA IN CIJFERS、练习 29–46 均齐全，无溢出/重叠；第 4 栏 GOUDA IN CIJFERS 框下有较大留白（版式留白，非溢出） |
| P4 | 标题、四栏正文、积分榜框、HINWEIS、照片+图说、TO-FILL 框「UITSLAGEN: NOG ONBEKEND」（含德语披露）、练习 47–64 均齐全，无溢出/重叠 |
| P5 | 标题、正文、JONGEREN IN CIJFERS、EN JIJ?、ZO STEM JE MEE、照片+图说、练习 65–82 均齐全，无溢出/重叠；第 2 栏 HINWEIS 框下有较大留白（版式留白，非溢出） |
| P6 | 标题、正文、图表（34/28/22/16 柱状图 + OEFENDATA 标注）、VOOR OF TEGEN?、DE EERSTE KAMER 框、练习 83–100 均齐全，无溢出/重叠 |
| P7 | A2/B1/B2 三栏、PAS OP 4 条、HET WOORD、BRIEVEN VAN LEZERS（示例信 + 荷德双语披露 + VOL.8 承诺）、照片+图说、金句 8 条、VOLGENDE WEEK（VOL.8）横幅均齐全，无溢出/重叠；读者园地板底在金句分隔线之前 |
| P8 | A–H 全部 8 组（113–150）与答案附录 1–150（含范文 100 词）均齐全，无溢出/重叠；写作区与 141–144 配对区并列干净 |

## 9. 观察项（非阻塞，记入记录，不构成定稿障碍）

1. **P5 音乐节段落时态**：12-04 音乐节在现在时叙述（「is het」「spelen live」），
   Q78 亦用将来时（「De Staat gaat vrijdag in Utrecht zingen」），而刊期为 12-07–13，
   读者阅读时该音乐节已结束。这是 fix1 的既定选择（以 11-30 付印日为准的现在时），
   且得主未知已由 P4 TO-FILL 框披露；记为观察，不改。
2. **Robinson「na vier afleveringen」**：第 6 集 12-06 已播出，刊期阅读时「四集后三人出局」
   须读者注意到「na vier afleveringen」的锚定才不显陈旧；表述字面为真，核心 round-1
   已定此锚定法；记为观察，不改。
3. **P1 SVG 源内不可见中文**：`svg/p1-voorpagina.svg` 三色蛾标志 `<title>Lucerna 三色蛾</title>`
   含 3 个汉字（与核心 SVG 完全相同，共享标志资产）；print/web PDF 文字层中出现 0 次，
   读者面不可见。KIT「残留汉字字面量 0」对可见文本与 .py 源码成立，对 SVG 源码字面不成立；
   属共享工具层遗留，不改本版。
4. **版式留白**：P3 第 4 栏、P5 第 2 栏框下留白较大；属排版留白，非溢出。
5. **P1 播出句**：只写榜单播出自 12-25 00:00 起，未提 12-24 23:00 NPO 1 开幕秀；
   句子本身关于榜单播出为真，不改。

## 10. 未做事项（纪律）

未改任何生产文件，未渲染，未跑 lint，未做 git 操作，未碰其他版/其他周。
只写本报告 `proofread-round1.md`。门禁日志在 hidden_files scratch 下；
一次 freeze 误操作产生的 2.3G 递归目录已删除（见 §2）。

## 11. 问题清单（阻塞问题）

**无。0 项。**
