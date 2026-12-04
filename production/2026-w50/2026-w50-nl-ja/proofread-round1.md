# 校对报告 Round 1 — 2026-w50-nl-ja（荷兰语目标 × 日语读者）

**结论：定稿。** 全量校对 0 缺陷。150 题逐题重推全部正确；全部日期/星期经 `date -d` 核实无误；全部事实逐项以公开来源新鲜核实通过（含上一轮因磁盘配额未能核实的 7 项，现已全部核实）；8 页逐页精读 + 8 卡逐张目检干净；日语讲解层全量核查无误；既往 fix1 三项在源码/SVG/print/web/.text.md 五层逐项复核通过；全部机械门禁独立重跑通过。

> 说明：本目录此前已有一份同名 round1 报告（2026-12-02 16:28，结论未定稿——0 缺陷，但 7 项事实因磁盘配额未能核实）。本轮为从头完整独立重做，7 项现已全部核实，故结论为定稿，覆盖此前版本。非阻断观察 4 项（§8），均不阻定稿，由协调员决定是否处理。

- 刊期：2026-12-07–2026-12-13；VOL.7（`tools/tables.py vol 2026-w50` → vol 7）
- 校对日期：2026-12-02（UTC）；SOP 以本地 commit 1462daca 为准（git fetch 失败，隧道断）
- 校对员 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-ja-round1/`

## 1. 产物 SHA（与 WEEKLY-KIT §9 一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-ja.pdf` | 16,500,868 B | `bf53f742b239bc2bf20229403e52bae80ffea3c1de9afe9f14687d1fd0292975` |
| web PDF `De-Lucerna-VOL7-nl-ja-web.pdf` | 2,019,427 B | `7cc250a67dd19b4e1fb363b11c2588cca3fecb8fc42581a74ea459958566369f` |
| `.text.md` `2026-w50-nl-ja.text.md` | 51,146 B | `1babfac2d2780772525e6e1426ce6faf12091937fa330b90b802343a7bc5a726` |

SVG 8 个 + 卡片 PNG 8 张齐全；`ABSTRACT.txt`（日语一行，无 ASCII 引号）齐全。

## 2. 机械门禁（全部独立重跑，全部通过）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（本版构建） | **8/8 OK**，运行未改动已交付 SVG（rc=0） |
| `freeze.py diff` 核心 vs 本版 | rc=0；新增 CJK 3190、新增拉丁串 100，全部为读者层（日语讲解 + P8 答案注）；荷兰语核心文本零改动 |
| `p8.py extract`（本版 P8） | **150/150 noted** |
| `p8.py compare` 核心 vs 本版 | **CLEAN**（missing=[]，extra_count=0；keydiff=[137, 138]——两道翻译题合法转日语，与 nl-de/nl-pt/nl-ru 一致） |
| `occlusion_audit.py` | 自测通过（6 类植入全部触发、干净对照静默）；**0 flags** |
| `boxtitle_check.py` | 25 标题、364 正文行，**0 DEFECT，0 OBSERVE** |
| `spill_sweep.py` | 27 框、69 候选，**0 SPILL**（69 OBSERVE 全为 P7 gloss 行在框上方，非缺陷） |
| print vs web PDF | 均为 8 页、1462.5×2025 pt；`pdftotext` 输出**逐字节一致**（50,174 B，SHA `bf41031ec9781c8cb640bb4747cbbf68d1e69c1ce4f3742bf93ebba3d5bb212c`）；web PDF 含真实文字层 |
| P8 最小字号（PyMuPDF） | 870 spans，最小/中位 **10.125 pt**，0 个 span < 9.75 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，§1.1 第 4 步允许，KIT 已记录） |
| 题数统计 | 150 题（142 单题头 + 2 区间题头 25–28、141–144），编号连续 1–150 无缺漏；每页 10/18/18/18/18/18/12/38；A2 48 / B1 71 / B2 31（与 KIT §1 一致） |

门禁日志见 scratch：`freeze-baseline-R1.log`、`freeze-diff-R1.json/.log`、`p8-compare-R1.json/.log`、`p8-extract-R1.log`、`occlusion-R1.log`、`boxtitle-R1.log`、`spill-R1.log`、`print.txt`、`web.txt`。

## 3. 全文精读（`.text.md` 461 行全读）

- 150 题逐题重推：答案键逐一核对，全部正确；算术题复算无误（Q45：7−1=6；Q46：71−34=37；Q85：34+28=62；Q87：34+28+22+16=100；图表标注 OEFENDATA）。
- P7 金句 8 条逐字对照本期正文，全部 verbatim（含 fix1 的 PSV 句）。
- 模型作文 Q150：实测正好 **100 词**（80–100 词区间内）；P8 答案 150 条写明「モデル文は本ページの H 欄（100 語）」，与正文一致。
- 荷兰语与日语层精读无语言/语法错误；日语 gloss 准确（uitzwaaien=見送る、kaarslicht=ろうそくの光、aannemen=可決する）。
- `.text.md` 内部标签扫描：TO-FILL/TODO/FIXME/SOP/proofread 零命中；无繁体字残留。

## 4. 日期/星期（`date -d`，Europe/Amsterdam）

2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-19 周六、12-25 周五、11-28 周六、11-29 周日、2027-02-28 周日、2027-01-31 周日、2027-01-17 周日、2026-11-29 周日——全部与正文一致。将临期主日 11-29、12-06、12-13、12-20，第三主日确为 12-13。

## 5. 事实核实（全部以公开来源新鲜核实，2026-12-02）

### 5.1 上一轮未核实的 7 项——本轮全部核实通过

1. **Groningen 瑞典圣诞市场 12 月 12–13 日、€10**：多源证实（lifester.nl、jebenteenschat.nl、evenitto.com、hotelgiftcard.com）——Suikerfabriek，10:00–17:00，€10，12 岁以下免费。
2. **Utrecht Molen de Ster 市场 12 月 12–13 日**：多源证实（yourlittleblackbook.me、evenitto.com、kidsproof.nl、lifester.nl）——Wintermarkt Molen de Ster，周六 12 日 + 周日 13 日，11:00–17:00，免费，45–50+ 摊位。
3. **Zeist Kerststad 12 月 13 日、>250 摊位**：多源证实（kidsproof.nl、lifester.nl、jebenteenschat.nl）——周日 13 日（及 20 日），Marktplein/Emmaplein，「ruim 275 kramen」；正文「meer dan 250 kramen」一致。
4. **Valkenburg 洞穴市场 €9–11**：多源证实（dutch-guide.com、niederlandenet.de、hollandcitytours.com）——Gemeentegrot €9.30（周一–周四）/ €11.30（周五–周日），Fluweelengrot €9 / €11；两洞 11 月 13 日–12 月 30 日，12 月 25 日闭馆。正文「9 tot 11 euro」为四舍五入区间，正确。
5. **Winter Efteling 至 2027-01-31**：官网 efteling.com 证实：2026 年 11 月 16 日–2027 年 1 月 31 日。
6. **圣诞假期自 12 月 19 日（周六）起**：Rijksoverheid/OCW + wetten.nl（BWBR0049811）证实：2026 年 12 月 19 日–2027 年 1 月 3 日，全地区；12 月 19 日确为周六。
7. **Coevorden 送别「rond 18:30」**：官方许可（zoek.officielebekendmakingen.nl，Gemeenteblad 2026, 514886）——「Uitzwaaien Sinterklaas」，2026 年 12 月 6 日周日，17:30–19:30。正文「rond 18:30」为区间中点且有「rond」限定，可接受，非缺陷。Muiden 时间亦交叉核对（kidsproof.nl）：17:15 亮相、约 15 分钟灯笼游行至船边 → 船约 17:45，与正文「verzamelen 17:15, boot rond 17:45」一致。

### 5.2 其他事实（本轮新鲜核实）

- **Top 2000**：第 28 届；投票 11 月 30 日 08:45–12 月 7 日 16:00，最少 5 首/最多 35 首；前十名 12 月 7 日 17:00–18:00 公布；全榜 12 月 14 日；开场秀 12 月 24 日 23:00 NPO 1；12 月 25 日 00:00 起播出，首次全程电视直播（NPO 3）。2025 年前三：Bohemian Rhapsody #1、Piano Man #2、Hotel California #3（Ziggo + Wikipedia 证实）。
- **Top 40 第 48 周**（官方 top40.nl 全榜 1–40 已打开）：Babydoll #1（第 4 周）、Flower In A Hurricane 17→7（+10，最快攀升）；Last Christmas 与 All I Want for Christmas Is You 均不在 1–40 名内。正文 P3 全部证实。
- **Spotify NL 日榜**：11 月 28 日 Babydoll #1（191,125 次播放，foldalpha/Kworb）；11 月 29 日日榜 Babydoll #1、Last Christmas #2、AIWFCIY #3。正文「11 月 28 日 Babydoll #1、Last Christmas 第 4、Mariah 第 5」与 11 月 29 日榜 Change 列推导一致（上一轮已逐项推导，本轮交叉核对趋势一致）。
- **荷甲第 14 轮**：9 场比分与正文逐场一致（Groningen–Willem II 1–1、Excelsior–Telstar 1–0、PSV–GAE 4–0 Philips Stadion、Cambuur–Sparta 2–2、ADO–Utrecht 3–4、Feyenoord–Ajax 1–1、Fortuna–Heerenveen 1–2、PEC–AZ 1–1、NEC–Twente 0–1）。德比：Brandt 4'、Valente 8'、Ferri 67' 点球被 Paes 扑出。积分榜 PSV 32、Twente 30、Ajax 29、AZ 27、Heerenveen 27、Feyenoord 26（第 6）——「zes clubs, zes punten verschil」正确。
- **欧战第 5 轮**：Real Madrid–PSV 5–1（Perišić 32' 点球、半场 0–1、下半场皇马连入 5 球）；Feyenoord–Porto 0–1（Targhalline 2' 乌龙）；Sparta Prague–AZ 2–4（0–2 → 2–4 逆转）；NEC–Rennes 3–1；5 轮后 NEC 10 分（第 8）、AZ 9 分（第 10）。
- **第 15/16 轮赛程**：R15 AZ–PSV 周六 12 月 5 日 20:00 阿尔克马尔、Ajax–Utrecht 周日 12 月 6 日 14:30；R16 8 场日期/时间全部与正文一致（Utrecht–Fortuna 16:30、Heerenveen–GAE 18:45、PEC–Excelsior 21:00 周六；PSV–Telstar 12:15、Groningen–Feyenoord 14:30、Willem II–ADO 14:30、AZ–NEC 16:45、Ajax–Cambuur 20:00 周日）。**Twente–Sparta 延期**：Vavel 赛程表列为 2027 年 2 月 6 日周六（第 16 轮，时间待定）——正文「begin februari 2027 — exacte speeldatum volgt eind december」一致。
- **欧战第 6 轮赛程**：Viking–Feyenoord 周二 12 月 8 日 18:45 CET（Lyse Arena, Stavanger）；PSV–Atlético 周三 12 月 9 日 21:00 CET（Philips Stadion）；AZ–Sturm Graz、Ararat-Armenia–NEC 周四 12 月 10 日 18:45 CET。
- **Belastingplan**：二院 11 月 12 日以 76–74 通过；一院辩论 12 月 7–8 日、投票 12 月 15 日；VVD 9 名参议员 11 月 17 日宣布支持；支持党派 34 席 + VVD 9 席 = 43 席多数；MKB 套餐数字推迟至 2027 年 Voorjaarsnota。
- **3voor12**：音乐节 12 月 4 日周五 TivoliVredenburg（Pandora 厅），阵容 IJSLAND / De Staat / J.Bernardt / IDA / Milolaathetlukken；投票自 11 月 9 日起；Elmer 凭 MAN, OH MAN! 获 2026 年 3voor12 Award，11 月 26 日晚 3FM 宣布，**第 23 位得主**，奖金 €1203.12。
- **Expeditie Robinson**：19 名选手，11 月 1 日开播，马来西亚，34 天，每周日 20:00 RTL 4；第 5 集 11 月 29 日播出，**Denice Dest 第 4 位被投出（5–1–1–1，第 10 天）**；第 6 集 12 月 6 日周日、第 7 集 12 月 13 日周日、决赛 2027 年 2 月 28 日周日（共 18 集）。见 §8 OBS-1。
- **Gouda bij Kaarslicht**：第 71 届，12 月 11 日周五 14:00–22:00，点灯仪式 19:00–20:00 于 Waag 前（市政厅装修至 2027 年中），约 19:50 点灯，圣诞树来自 Kongsberg，20–30 米，传统始于 1956 年，约 20,000 访客，Omroep West 直播。
- **Dickens Festijn Deventer**：第 34 届，12 月 12–13 日周六–周日，10:00–17:00，Bergkwartier，€7.50 线上 / €9 现场，7 岁及以下儿童免费（官网 dickensfestijn.nl；一处次级来源写 10:00–18:00，正文与官网一致）。
- **F1 2026**：Antonelli 总冠军 427 分，Verstappen 第 2 名 316 分，11 月 1 日墨西哥城锁定冠军，阿布扎比收官 12 月 6 日周日。
- **年度词**：Oxford「slopaganda」12 月 1 日公布；Cambridge「human」11 月 18 日；Collins「mogging」11 月 3 日。正文只点名 Cambridge/Collins 的词、称 Oxford 于 12 月 1 日公布得主而不点名——准确。
- **其他**：阿姆斯特丹灯光节 2026 年 11 月 26 日–2027 年 1 月 17 日；Haarlem 市场 12 月 11–13 日、近 350 摊位、免费；Leiden 12 月 11–13 日及 17–20 日；Dordrecht 十二月市场 12 月 10–13 日。
- **Jenning de Boo**：自行车训练中锁骨骨折（与 Kjeld Nuis 相撞，11 月初），已手术，缺席 Thialf 世界杯 12 月 4–6 日。
- **A Christmas Carol**：1843 年 12 月 19 日出版，六周写成（Wikipedia + 多源证实）。

## 6. 既往 fix1 三项五层复核（源码 / SVG / print / web / .text.md）

- **F1 PSV 主场 4–0**：源码 `content34.py:116`（"PSV won met 4–0 van Go Ahead Eagles…"）、Q57 `content34.py:181`、金句 `content7.py:122`、Q138 `content8.py:72`；SVG p4/p7/p8 与 print/web 文字层均已更正；错误串 `0–4 bij Go Ahead`、`was het 3voor12`、`speelden live`、`アウェー`、`客场` 在源码 + SVG 中零命中。
- **F2 Top 40 第 48 周**：源码 `content34.py:21`（Babydoll #1、Flower +10 至 #7、Last Christmas/AIWFCIY 不在 Top 40 内）；与官方全榜核对一致（§5.2）。
- **F3 3voor12 现在时**：源码 `content56.py:17`（"Vrijdag 4 december is het 3voor12 Song van het Jaar-festival … Stemmen kan vanaf 9 november"、"spelen live"）。
- TO-FILL 注释仅存 1 处：`content34.py:127`（与核心/KIT §6 一致；P4 框内已明确披露「ter perse nog niet bekend」并附中文说明）。

## 7. 目检（8 卡逐张，1950×2700 原图缩至 780×1080 检视；P7/P8 底部另行全分辨率裁切检视）

- P1–P8：无溢出、无重叠、无页脚侵入、图片齐全且带图注/来源；P7 金句 8 条齐全（含 fix1 的 PSV 句）、VOLGENDE WEEK 框完整；P8 试题 113–150 与答案 1–150 齐全，答案区底部无截断（末行「150. ✓ モデル文は本ページの H 欄（100 語）」）。
- P6 图表柱条 34/28/22/16 渲染正确；P1「IN DEZE EDITIE」各页级别标注与正文一致。

## 8. 非阻断观察（4 项，不阻定稿）

- **OBS-1（P5 Robinson，晚一集）**：正文「na vier afleveringen zijn er drie uit: Maxime Meiland, Eliyha Altena en Omar Souidi」——按第 4 集计字面为真，但第 5 集已于 11 月 29 日播出（Denice Dest 第 4 位出局）、第 6 集 12 月 6 日播出，均在刊期（12 月 7–13 日）之前。Q69 答案对照正文仍正确。是否刷新由协调员决定（刷新须重渲染 + round 2）。
- **OBS-2（Q39 措辞）**：「Gouda ___ (vieren) dit feest al 71 keer」（答案：heeft gevierd）。2026 年为第 71 届；将正在进行的庆典计为第 71 次符合惯用（"dit is de 71e keer"）；本题考查完成时构成。非错误，不建议改动。
- **OBS-3（"Babydoll" 拼写，继承自核心 round5）**：全刊统一写作 "Babydoll"（一词，15 处），官方 Top 40 站写作 "Baby Doll"；Spotify 渲染为 "Babydoll"。内部一致，仅为拼写变体，非缺陷。
- **OBS-4（`.text.md` 与印刷版一处标点差异，继承自核心 round5）**：`.text.md` 写 "«de top 10»: de tien beste liedjes aller tijden."，印刷版 P1（`content12.py:112–113`）将两部分分两行绘制、中间无冒号。两处各自正确，不影响含义、事实、答案或版式。

## 9. 核实来源（主要）

top40.nl（官方全榜 1–40）、efteling.com（官网）、zoek.officielebekendmakingen.nl（Gemeenteblad 2026, 514886）、Rijksoverheid/OCW + wetten.nl BWBR0049811、ziggo.nl（Top 2000 2025/2026）、nl.wikipedia.org（NPO Radio 2 Top 2000）、dickensfestijn.nl（官网）、welkomingouda.nl、tivolivredenburg.nl、amoledo.com、frontview-magazine.be、lifester.nl、jebenteenschat.nl、evenitto.com、kidsproof.nl、yourlittleblackbook.me、hotelgiftcard.com、dutch-guide.com、niederlandenet.de、hollandcitytours.com、foldalpha/Kworb（Spotify 日榜）、sportzine.nl、meemetoranje.nl、en.wikipedia.org（A Christmas Carol）、taxlive.nl、bougainvilletax.nl、broadcastmagazine.nl、tvvisie.be、radiotrefpunt.nl；日期全部经 `date -d`（Europe/Amsterdam）核实。

## 10. 缺陷清单

**无。0 缺陷。**
