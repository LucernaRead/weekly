# 校对报告 round 2 — 2026-w50-nl-zh-cn（目标荷兰语 × 读者简体中文，VOL.7）

**结论：定稿。阻断问题：0 个。**

- 校对对象：nl-sync-B 同步 core-nl build 13 后的本版（2026-12-05 21:04–21:11 UTC 渲染导出）。
- 校对日期：2026-12-05（UTC 21:43 起）。独立重校 agent，与 nl-sync-B 构建方无关；按 SOP §8，源码改动后须全新一轮全量校对。
- 只读校对：未改任何源码、未重渲染版内产物（freeze baseline 与 run.py 复现在 scratch 副本里跑）、未跑 `lint --write`、未跑 `insert.py`、未 commit/push、未发 Discord、未碰渲染锁、未碰推循环/stash、未写 ABSTRACT.txt。
- 门禁与核验日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-zh-cn-round-syncb/`（`print.txt`、`print-layout.txt`、`web.txt`、`web-layout.txt`、`print-p3-layout.txt`、`print-p7-layout.txt`、`freeze-baseline.log`、`freeze-diff.log`、`freeze-diff.json`、`p8-extract.json/.log`、`p8-compare-core.json/.log`、`p8-compare-before.json/.log`、`occlusion.log`、`occlusion-real.log`、`occlusion-real.json`、`boxtitle.log`、`spill.log`、`run-repro.log`）。
- **编号说明**：版目录内此前无任何 `proofread-round*.md` 文件（全仓检索亦无本版 round1 报告；fanout 未留校对记录，与 ABSTRACT.txt / KIT / `.text.md` 缺失同属 fanout 遗留缺口）。SYNC-LOG §六将本轮定为 round2；全部同批 sync-B 姊妹版（nl-ja/pt/de/en/es/fr/ru）亦以 round2 归档本轮。故本报告为 `proofread-round2.md`，不覆盖任何旧文件。

## 1. 三产物（实测 SHA，与任务简报及 SYNC-LOG §五逐项一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| 印刷 PDF `De-Lucerna-VOL7-nl-zh-cn.pdf` | 13,143,614 B | `fe1e5ad8031cff36b144dded0a2a77422f6f3450f2e7dfa7599bbff1734bd689` |
| 网络 PDF `De-Lucerna-VOL7-nl-zh-cn-web.pdf` | 1,961,742 B | `349677371219b460127bb7f6f3de9e1733f363826768caa4f8e901f23ac918fd` |
| `.text.md` `2026-w50-nl-zh-cn.text.md` | 46,867 B | `2ba33e5d3410f9aac20fccb8f93609acf76c5b007871c69d1ce05401400c3d07` |

- **print PDF 与 core-nl build 13 的 print PDF 逐字节相同**（同一 SHA-256、同一字节数 13,143,614）。
- web PDF 与核心的 web PDF 差 1 字节（核心 1,961,741 B `fb5e65cd…`）：本轮实测 print/web 文字层 raw 46,327 B 与 `-layout` 101,508 B 均逐字节一致（`cmp` 通过）；差值在 PDF 元数据/生成批次，不在内容。
- `.text.md` 与核心的 `.text.md` 差 591 字节（核心 46,276 B `8f241288…`）：本轮逐题比对后确认差值全部来自导出器版本差异（见 §5）：150 题题干/级别/题型/答案逐字相同；另本版导出多含 14 行图片说明 + 摄影 credit（7 图注 + 7 Foto 行，均在 print 文字层中，核心旧导出漏掉）与一行讲解标记前缀差异（本版 `讲解｜`，核心 `> `）。内容逐题相同，非事实差异。

## 2. Q36（本轮源码改动）— 五层在位，旧串 0 残留

- 新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`、键 `af`：源码 `content34.py:76-77`、SVG `svg/p3-cultuur.svg`、print 文字层、web 文字层、`.text.md`（行 168）各 1 命中，共 5/5 层在位。
- P8 答案 36：print/web 均为 `36. af — aftellen：tellen af（可分动词）`；`.text.md` 行 168 答案 `af (aftellen：tellen af（可分动词）)`；SVG `p8-toets.svg` 答案 `36. af — aftellen`。
- 填入后 `Rond 19:50 uur tellen wij samen af`：语法正确（V2 `tellen`，可分动词小品词 `af` 居句末）；与 P3 正文 `Rond 19:50 uur tellen we samen af` 呼应（仅人称 we/wij 之差）；练习仍考可分动词（须补出小品词）。
- 旧题干 `Rond 19:50 uur ___ wij samen`：五层均为 0 命中；旧键 `36. tellen af`：print/web/SVG/`.text.md` 均为 0 命中。
- 方法注：`pdftotext` 原始提取按栏混排，固定字符串断言对多栏页面是假阴性（F2 段落与 P7 例句在原始提取中亦不断句）；本轮改用 PyMuPDF 逐词坐标排序（栏内按 y、x 读序）+ SVG `<text>` 按文档序拼接 + `.text.md` 词序三重验证，不以 `scan_svg.py` 式固定字符串断言作结论。

## 3. F2 五处（build-11 → build 13 同步）— 逐项与 core-nl build 13 原文比对，全部一致

- 源码层：`content34.py`、`content7.py`、`content12.py`、`content56.py`、`content8.py`、`bslib4.py`、`svglib.py` 与 core-nl 同名文件逐字节相同（`diff` 0 行）；`render.py` 仅输出文件名一行不同（`De-Lucerna-VOL7-nl-zh-cn.pdf` vs `De-Lucerna-VOL7.pdf`），非内容。F1/F3 源码核验在位、一字未改。
- **P3 段落**（`content34.py:21`）：`En de muziek? In de hitlijst van week 48, de Nederlandse Top 40, staat Babydoll van Jamie Miller nog steeds op nummer 1. Flower In A Hurricane stijgt tien plaatsen naar nummer 7. Last Christmas van Wham! en All I Want for Christmas Is You van Mariah Carey staan deze week nog niet in de Top 40. Op Spotify stond Babydoll op 28 november ook op nummer 1 — met Last Christmas op 4 en Mariah Carey op 5. December klinkt als Kerstmis.`——源码、SVG（joined-text）、print（坐标序 y=182→456 逐行在位）、web（同文字层）、`.text.md`（行 138）五层逐字一致。
- **Q41**（`content34.py:89`）：题干 `Flower In A Hurricane ___ (klimmen) naar nummer 7.`，键 `is geklommen`，注释 `klimmen 用 zijn：is geklommen` 不变；print 题干行 + P8 答案 `41. is geklommen` 在位。
- **Q45**（`content34.py:99`）：题干 `Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen.`，键 `5` → **`6`**，注释 `第 7 位与第 1 位相差 6 位`；print 题干行 + P8 答案 `45. 6 — 第 7 位与第 1 位相差 6 位` 在位；`.text.md` 行 181 一致。
- **P7 例句**（`content7.py:35`）：`«Flower In A Hurricane is geklommen naar nummer 7.»`——源码、SVG（joined-text）、print（坐标序 y=216→314 逐行在位）、web、`.text.md`（行 359）五层在位。
- **Q107**（`content7.py:43`）：与 Q41 同型题干，键 `is geklommen`；print 题干行 + P8 答案 `107. is geklommen` 在位；`.text.md` 行 364 一致。
- 旧错误全版 0 命中：`nummer 21` ×1、`nummer 26` ×1，均只在 Q124 干扰项中（print 行 2139–2140）；`op nummer 21` / `naar nummer 21` / `nummer 21 in de Top 40` 全版 0 命中。

## 4. 受影响题逐题重推 — 全部正确

| 题 | 键 | 重推 |
|---|---|---|
| Q36 | `af` | `Rond 19:50 uur tellen wij samen af`（V2 + 句末小品词，见 §2） |
| Q41 | `is geklommen` | `Flower In A Hurricane ___ (klimmen) naar nummer 7.` — 完成时用 zijn（klimmen 表位移），官方榜 17→7 证实 |
| Q45 | `6` | `Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen.` 7−1=6 |
| Q57 | `won` | `PSV ___ (winnen) met 4–0 van Go Ahead Eagles.` — 过去时，主场 4–0 已证实（§6 F1） |
| Q107 | `is geklommen` | 与 Q41 同型（P7 完成时练习），正确 |
| Q124 | `B` | `Babydoll staat in de Top 40 op... A. nummer 21 · B. nummer 1 · C. nummer 26` — 官方榜 #1；21/26 为干扰项，官方榜实为 Somebody New / Dai Dai |
| Q138 | `PSV 主场 4–0 战胜前进之鹰，以 32 分领跑。` | 原句 `PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten.`（P4 正文逐字一致） |

- 算术重算：Q46 `71−34=37`、Q85 `34+28=62`、Q87 `34+28+22+16=100`，均对照 P6 图表（34/28/22/16，OEFENDATA 标注为练习数据）与 P6 正文重算正确；Q83 `34`、Q84 `28`、Q86 `22` 与图表一致。
- 配对题：Q25–28 键 `d/a/b/c`、Q141–144 键 `c/a/b/d`，均对照源码 `match_set` 选项表逐项核对正确。
- 抽查重推：完成时 Q105 `heb gestemd`、Q106 `zijn geweest`、Q109 `aangenomen`、Q110 `B`（被动）、Q111 `wordt`、Q112 `verworpen` 正确；判断 Q61–Q64、Q80–Q82 对照正文正确；对话 Q145–149 全 `A` 正确；造句 Q97–100、Q133–136、翻译 Q137–140 正确；范文 Q150 模型文实测 **100 词**（与 P8 注 `100 词` 一致）。
- P7 8 条金句：逐字核对原文与页码标签，全部准确（含 #5 PSV 4–0，Pagina 4）。

## 5. 150 题三方一致 — 注册表 / P8 / `.text.md`

- `.text.md` 独立解析：142 单题 + 2 组配对（Q25–28、Q141–144，共 8 项）= **150 题**；级别 A2 48 / B1 71 / B2 31；题型 完成句子 65 / 单选 44 / 词汇配对 8 / 判断对错 7 / 造句 8 / 完形单选 13 / 翻译 4 / 写作 1；按页 10/18/18/18/18/18/12/38。
- `.text.md` vs core `.text.md`：142 单题在归一化（全角/半角标点、答案前空格、末尾 `[填空]` 等题型标记）后 **0 实差异**；8 项配对 + 2 组标题逐字相同。剩余差异仅为导出器版本不同：本版多 14 行图片说明 + 摄影 credit（均在 print 文字层中）与 `讲解｜` / `> ` 标记前缀一处。
- P8：`p8.py extract` **150/150**；与核心 P8 比对 **CLEAN，keydiff=[]**；与同步前 P8 比对 **CLEAN，keydiff=[36, 45]**（仅 Q36 + F2 Q45，与 §2–§3 改动逐项对应，预期内）。
- 编号连续性：题号 1–150 无缺号、无重号（25–28、141–144 为配对组子项，见 §4）。

## 6. 事实与日期复核 — 独立新鲜来源重验

### F1 — PSV 主场 4–0（P4 正文、Q57、P7 金句 #5、Q138）
- 独立网查（2026-12-05）：psv.nl 赛后 30-11-2026：`in eigen huis … 4-0 overwinning … negentiende keer op rij dat PSV in eigen huis wist te winnen van Go Ahead Eagles`；ga-eagles.nl 28-11-2026：`in het Philips Stadion … met een 4-0 overwinning de sterkste in Eindhoven`，`PSV – Go Ahead Eagles 4-0 (2-0)`（Kostić 31'、Van Bommel 36'/86'、Sildillia 90'）；sportradar：第 14 轮，周六 2026-11-28，Philips Stadion，胜者 PSV 4-0。
- Klassieker细节亦核实：Feyenoord – Ajax 1–1（周日 11-29，De Kuip），Brandt 4'、Valente 8'，Ferri 67' 点球被 Paes（Ajax 门将）扑出；积分榜 PSV 32 / Twente 30 / Ajax 29 / Feyenoord 26（第 6）与刊内一致。
- 欧战：Real Madrid – PSV 5–1（Perišić 32' 点球先拔头筹，半场 PSV 0–1 领先）；Feyenoord – FC Porto 0–1；AZ 2–4 Sparta Praag（半场 0–2 落后逆转，AZ 5 场 9 分）；NEC 3–1 Stade Rennais（NEC 5 场 10 分）。Q63 `NEC heeft na vijf Europese wedstrijden 10 punten` 正确。
- 刊内在位：print `4–0 van Go Ahead` ×4、`0–4 bij Go Ahead` ×0；P4 正文 `PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten`；Q57 键 `won`；P7 金句 #5 逐字一致；Q138 译文正确。全部正确。

### F2 — Top 40 第 48 周（官方榜）
- 官方榜 `top40.nl/top40/2026/week-48` 全榜 1–40 独立读过（2026-12-05 22:55 UTC 抓取）：#1 Baby Doll（Jamie Miller，8 weken，连续第 4 周榜首）；#7 Flower In A Hurricane（Justice/Tame Impala/SZA/King Gizzard，17 → 7，5 weken）；#21 Somebody New（Sven Cilliers）；#26 Dai Dai（Shakira x Burna Boy）；**Last Christmas 与 All I Want for Christmas Is You 全榜无入榜**。top40.nl 新闻：`Voor de vierde week op rij staat Baby Doll op nummer 1`；`Flower In A Hurricane … stijgt tien plaatsen naar nummer 7 en is daarmee de snelste stijger van de week.` 旧 #21/#26 出自 BuzzJack 论坛个人榜，非官方榜。
- 刊内在位：print `Flower In A Hurricane` ×4；`nummer 21` ×1、`nummer 26` ×1，均只在 Q124 干扰项中；P3 正文 `Babydoll … nog steeds op nummer 1. Flower In A Hurricane stijgt tien plaatsen naar nummer 7.` 与 `Last Christmas van Wham! en All I Want for Christmas Is You van Mariah Carey staan deze week nog niet in de Top 40.` 正确。Q41/Q107 键 `is geklommen`，Q45 键 `6`（7−1），Q124 键 `B`。全部正确。

### F3 — 3voor12 现在时（P5）
- 独立网查（2026-12-05）：音乐节 **2026-12-04 星期五**，TivoliVredenburg Utrecht（Pandora 厅），16:00 开门，19:00 开始倒数，约 22:15 公布得主，3FM 直播；阵容 IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken；投票自 2026-11-09 起。
- 本期截稿 2026-11-30 在音乐节之前，现在时正确。P5 正文：`Vrijdag 4 december is het 3voor12 Song van het Jaar-festival in TivoliVredenburg in Utrecht: IJSLAND, De Staat, J.Bernardt, IDA en Milolaathetlukken spelen live. Stemmen kan vanaf 9 november — op het festival hoor je welk liedje het Song van het Jaar is.` 全部现在时，无过去时残留。

### 其余事实（独立网查 2026-12-05）
- **Gouda bij Kaarslicht**：第 71 届，周五 2026-12-11，14:00–22:00；仪式 19:00–20:00 于 Waag 前（市政厅装修至 2027 年中）；树自挪威姐妹城市 Kongsberg（传统自 1956 年），20–30 米高；约 20,000 访客。多源一致。
- **Dickens Festijn**：第 34 届，12–13 Dec，10:00–17:00，Bergkwartier；€7.50 网上 / €9 门口；7 岁及以下免费；950+ 人物。多源一致。
- **年度词**：Cambridge `human`（2026-11-18）、Collins `mogging`（2026-11-03）、Oxford 2026-12-01 公布（slopaganda）。刊内只写 `Oxford maakte de winnaar bekend op 1 december`、未点名得主——截稿 11-30 时点正确。
- **de Boo**：11 月初骑行摔车锁骨骨折、手术，缺席 Thialf 世界杯（12-04–06）及之前北京/带广两站；刊内 `Jenning de Boo mist Thialf: gebroken sleutelbeen` 正确。
- **F1**：Antonelli 427 分，已提前锁定世界冠军（墨西哥站，最年轻冠军）；Verstappen 316 分，第二锁定；阿布扎比决赛周日 2026-12-06。刊内 `Antonelli is al kampioen (427 punten); Verstappen is tweede (316 punten)` 与决赛 `uitslag ter perse nog niet bekend` 均正确。
- **星期**（`TZ='Europe/Amsterdam' date -d`）：2026-11-28 周六、11-30 周一、12-01 周二、12-04 周五、12-06 周日、12-07 周一、12-08 周二、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-19 周六、12-25 周五、2027-02-28 周日 — 与刊内星期表述全部一致；刊期 `WEEK VAN 7 DECEMBER TOT EN MET 13 DECEMBER 2026`（周一至周日）正确；下期预告“圣诞假期 12 月 19 日周六开始”星期正确。
- 其余事实（荷甲第 14 轮其余比分、Top 2000 28 届、Eerste Kamer 75 席/ Tweede Kamer 150 席、参议院只能通过或否决不能修改、Sinterklaas 12-06 离开、第三个将临主日 12-13、Robinson 决赛 2027-02-28 等）逐项对照正文与练习题重核，未发现矛盾；A Christmas Carol（1843 年，Dickens 六周写成，12 月 19 日出版）与刊内一致。

## 7. 门禁（全部独立重跑）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline | **8/8 SVG 字节一致**（源→SVG 复现；shipped SVG 跑后复核无变化） |
| freeze.py diff vs 核心 | **+0 / −0 strings**，新增 CJK 0 字、Latin 0 |
| run.py 复现（wrap-check） | **TOTAL 150**（页 10/18/18/18/18/18/12/38），**FLOW OVERFLOW 0** |
| p8.py extract | **150/150** |
| p8.py compare vs 核心 | **CLEAN**，missing=[]，extra=0，keydiff=**[]** |
| p8.py compare vs 同步前 | **CLEAN**，missing=[]，extra=0，keydiff=**[36, 45]**（唯一预期改动） |
| occlusion_audit.py | 自测 6 类全触发、干净对照静默；实测 **0 flags** |
| spill_sweep.py | 27 boxes，68 candidates，**0 SPILL**（68 OBSERVE） |
| boxtitle_check.py | 25 titles，354 body lines，**0 DEFECT**，0 OBSERVE，0 marginal |
| print/web 文字层 | raw 46,327 字节逐字节一致；`-layout` 101,508 字节逐字节一致；均为 8 页，1462.5 × 2025 pt |
| P8 最小字号（PyMuPDF，print p.8） | 820 spans，最小 **10.125pt**（SOP §1.1 下限 9.75pt），低于 9.75pt 的 0 |
| `.text.md` vs 核心 diff | 仅标点宽度/导出标记差异 + 14 行图片说明（见 §1、§5），150 题 0 实差异 |
| print 文字层 vs 核心 print | 同一 SHA，逐字节相同 |

- 方法注：`occlusion_audit.py --selftest` 只跑自检即退出（rc=0），不输出实测结论；本轮另以无 flag 方式重跑得 0 flags（`occlusion-real.log`）。`freeze.py baseline` 日志不含 run.py stdout，故 FLOW OVERFLOW 另在 freeze build-copy 里直接跑 `run.py` 复现得 TOTAL 150 / 0 溢出（`run-repro.log`）。

## 8. 8 张卡目检 — 全部干净

p1–p8 逐张读过：无溢出、无重叠、无压线文字、无缺图；Q36 改动在 P3 正确渲染（空位在句末）；P3 F2 段落、Q41/Q45 正确；P4 TO-FILL 框与中文说明完整；P5 3voor12 现在时；P7 金句区与读者来信（已标明编辑部示例信）完整、P7 完成时例句与 Q107 正确；P8 答案 36 `af`、45 `6`、138 中文主场译文正确；8 版页脚均为 `第N版／共8版`。

## 9. TO-FILL / 已知项 — 均不阻定稿

- `.text.md` 与 print 文字层中 `TO-FILL`/`TODO`/`FIXME`/`XXX`/`TBD` 均为 0 命中；无繁体字残留（传统字形单字扫描 0 命中）。
- P4 TO-FILL 框（第 15 轮赛果、Thialf、阿布扎比 F1、Song van het Jaar 得主）：印刷中明确披露 `ter perse nog niet bekend`，框底有中文说明“截稿时上述比分尚未产生，待结果公布后补填”——属截稿前未发生赛事的正常披露。`ter perse` 全刊 ×6、`nog niet bekend` ×1。
- P1 前十名、P7 牛津年度词得主未点名：同上，诚实披露。

## 10. 非阻断观察（4 项，不阻定稿）

1. **"Babydoll" 拼写**：全刊统一写作 `Babydoll`（一词，print ×5），官方 Top 40 站写作 `Baby Doll`；Spotify 渲染为 `Babydoll`。内部一致，仅为拼写变体（core round1-build13 同样记录）。
2. **`.text.md` 与印刷版一处标点差异**：`.text.md` 写 `«de top 10»: de tien beste liedjes aller tijden.`，印刷版 P1 将 `«de top 10»` 与 `de tien beste liedjes aller tijden.` 分两行绘制、中间无冒号。两处各自正确，不影响含义、事实、答案或版式（core round1-build13 同样记录）。
3. **Spotify 28 Nov 子句仍未直接核实**：P3 `Op Spotify stond Babydoll op 28 november ook op nummer 1 — met Last Christmas op 4 en Mariah Carey op 5`。28 Nov 当日榜单快照不可检索；12 月 3 日当日榜为 Babydoll #1、Last Christmas #3、Mariah Carey #7，趋势一致，未证实亦未证伪。本句自 build 11 已存在，不属本次同步范围（core round1-build13 同样记录）。
4. **ABSTRACT.txt 于本轮中途出现**（2026-12-05 22:44:28 UTC，292 B，SHA-256 `7436c43631a22b9322aa3a6fa6ae3c2620b9ee30f5d523aa98f2c5da65f53892`，另一 agent 补入；本轮开工时该文件不存在，我未写它）：内容日期（12 月 7–13 日）/题量（150 道）/级别（A2–B2）均与本版一致；但其中 `读真实新闻学荷兰语` 一句与用户 2026-10-28 的 abstract 措辞规则（禁写“读新闻学”类表述，改写为“以本周话题为素材的 N 道练习”）不合，core 摘要的合规写法为 `150 道以本周话题为素材的练习`。按任务范围，ABSTRACT.txt 不影响本轮校对，故列为观察、不阻定稿；建议补 ABSTRACT 的 agent 按 core 写法对齐一句。

## 11. 结论

**定稿。** Q36 改动五层在位、旧串 0 残留、填入语法正确；F2 五处逐字与 core build 13 原文一致且经官方榜独立重验；受影响 7 题逐题重推全部正确；150 题注册表/P8/`.text.md` 三方一致；门禁全部独立重跑通过；8 卡目检全部干净；TO-FILL 均为诚实披露。阻断问题 0 个，非阻断观察 4 项（均为已知项、拼写/标点变体，或中途补入文件的措辞建议）。
