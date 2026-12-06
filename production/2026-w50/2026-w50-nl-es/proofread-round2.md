# W50 nl-es 校对报告 — Round 2（2026-12-05）

**结论：未定稿 — 1 个阻塞问题。**

Round 1（2026-12-01 19:51，定稿）已过期：之后产品重渲染过，三产物 SHA 全变。本轮为从头全量重校。150 题、全部事实、全部日期、8 张卡片、全部机械门禁均已重做；除 §2 的一个问题外全部通过。但该问题是正文与练习之间的实质缺失，须修复并重新渲染后，再做一整轮全量校对（round 3）才能定稿。

---

## §1 核对对象（本次校对的产物）

| 产物 | SHA-256 | 大小 | mtime (UTC) |
|---|---|---|---|
| 印刷版 `De-Lucerna-VOL7-nl-es.pdf` | `6779747af700d5e08ff85bc51ad0a62963011b3073c129fd44d223cbbd14d889` | 11,378,140 B | 2026-12-02 22:11:54 |
| 网页版 `De-Lucerna-VOL7-nl-es-web.pdf` | `eaf03eeab639d7be5117a5fdf8a64b0fdf7b4a22dae7b209a0b85636a4f06d68` | 1,630,471 B | 2026-12-02 22:12:39 |
| `2026-w50-nl-es.text.md` | `63914aeec0bfc465b67f7ed002246a2b298c34825cfba76ebaf5bbc26678aff8` | 50,493 B | 2026-12-05 01:09:34 |
| `ABSTRACT.txt` | `60c0e75f012601de0a4b5f5a6e6df23d7209ad31e9f0f07771bff558cdaff8e7`（未变） | 377 B | 2026-12-01 13:43 |

Round 1 的 SHA（已作废）：print `1729406a…`、web `f587f431…`、text `26b9577e…`。版目录当前为 untracked（`?? production/2026-w50/2026-w50-nl-es/`）。

**关键时间线（本轮新发现的根因）：**

- 2026-12-02 22:10–22:12：cards 与两份 PDF 渲染（render-sync1.log 22:11:54，webpdf-sync1.log 22:12:39）。
- 2026-12-05 01:08:22–01:08:51：sync fix1 重建，8 个 SVG 全部重生成（p3-cultuur.svg 01:08:25）；01:09:34 导出新 `.text.md`（export-sync-fix1.log）。
- 01:11 重跑了 freeze / p8 / occlusion / spill 等门禁（`*-sync-fix1.log`），**但没有 `render-sync-fix1.log` / `webpdf-sync-fix1.log`**——渲染步骤在 fix1 重建后没有再跑。`claim_and_render_fix1.sh`（调 `render.py` + `webpdf.py`）存在，但无执行日志。
- 结果：**PDF 与 cards 停留在 12-02 22:11 的渲染，`.text.md` 与 SVG 是 12-05 01:08–01:09 的新版，两者不同步。**

---

## §2 阻塞问题（1 个）

### B1. P3 正文缺一句：两份 PDF 与卡片中都没有 "Flower In A Hurricane stijgt tien plaatsen naar nummer 7."

**事实：**

- `.text.md` 第 138 行（P3 正文）有这句，完整段落为：

  > En de muziek? In de hitlijst van week 48, de Nederlandse Top 40, staat Babydoll van Jamie Miller nog steeds op nummer 1. **Flower In A Hurricane stijgt tien plaatsen naar nummer 7.** Last Christmas van Wham! en All I Want for Christmas Is You van Mariah Carey staan deze week nog niet in de Top 40. Op Spotify stond Babydoll op 28 november ook op nummer 1 — met Last Christmas op 4 en Mariah Carey op 5. December klinkt als Kerstmis.

- 当前 SVG `svg/p3-cultuur.svg` 中也有这句，分两个 text 元素：`op nummer 1. Flower In A Hurricane`（y=333.44）与 `stijgt tien plaatsen naar nummer 7.`（y=369.92）。
- **两份 PDF 的文本层中都没有这句**：`pdftotext -raw` 全文 grep `stijgt` 零命中；去空白扁平化检索亦为唯一 MISS；逐元素全扫（§8）8 页 1040 个长文本元素中仅此 2 个元素缺失，print 与 web 两份 PDF 结果相同。
- **目检确认**：P3 卡片放大裁图（`scratch-nl-es-round2/proof-round2/p3-top40-crop.png`）显示正文段落从 "…nog steeds op nummer 1." 直接跳到 "Last Christmas van Wham! …"，无 Flower 句。

**影响：**

- Q41（P3：`Flower In A Hurricane ___ (klimmen) naar nummer 7`，答案 is geklommen）与 Q45（P3：`Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen`，答案 6）在已渲染的 P3 版面上**无出处**——"#7" 这个信息只出现在练习题干本身和 P7 的 perfectum 例句（"Flower In A Hurricane is geklommen naar nummer 7"，在 P3 之后）。Q107（P7，同题）不受影响。
- P8 答案页的 41/45 答案（is geklommen / 6）与 `.text.md` 一致，无错；错的是 P3 正文缺失，不是答案。

**事实本身无误**：Flower In A Hurricane 在官方 Top 40 第 48 周确为 #7（自 #17 上升 10 位，见 §6 F2）。缺的是句子，不是事实。

**修复要求（属生产步骤，非校对员权限）：** 用当前 SVG 重新跑 `render.py` + `webpdf.py`（即 `claim_and_render_fix1.sh` 的流程）重生成两份 PDF 与 8 张 cards；之后须再做一整轮全量校对（round 3），确认 B1 已入版且无新问题，才能定稿。

---

## §3 机械门禁（本轮新跑，全部通过）

日志在 `hidden_files/w50/scratch-nl-es-round2/proof-round2/`：

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline` | **8/8 OK**，SVG 字节一致 |
| `freeze.py diff`（core-nl vs 本版） | rc=0；+453 拉丁串，+16 CJK（全为 U+3000，每页 2 个）——与 round 1 相同 |
| `p8.py compare` | **CLEAN**，150/150 noted，keydiff=[137,138]（翻译键重定向，仅提示） |
| `occlusion_audit.py` | 自检 OK，**0 flags** |
| `boxtitle_check.py` | 19 标题，261 正文行，**0 DEFECT**，0 OBSERVE |
| `spill_sweep.py` | 27 框，51 候选，**0 SPILL**，51 OBSERVE |
| 印刷版 / 网页版文本层 | `cmp` 一致；raw 文本各 48,918 B（round 1 为 48,915 B，+3 来自同步修正）；layout 抽取各 108,733 B；8 页，1462.5×2025 pt |
| P8 最小字号（PyMuPDF） | **10.125 pt**，中位 10.35，397 spans，0 spans < 9.75 pt（SOP §1.1 下限 9.75；低于 11.25 目标，KIT step-4  allowance，与 round 1 相同） |

---

## §4 150 题逐题重推

- 题量完整 1–150（含合并组 25–28、141–144）；按页 10/18/18/18/18/18/12/38；级别 **A2 48 / B1 71 / B2 31**；Q150  model essay **100 词**。与 build 日志（`build-sync1b.log` / `export-sync-fix1.log`）的统计一致。
- 全部 150 答案对照正文逐题重核，**除 B1 的出处问题外全部正确**。算术重验：Q45 7−1=6，Q46 71−34=37，Q85 34+28=62，Q87 34+28+22+16=100。
- P7 8 条金句逐字核对原文页，全部一致（含新 PSV 4–0 句，p.4；"Op 6 december zwaaien we Sinterklaas uit…" 出自 P7 词汇节，标注 Pagina 7 正确）。

---

## §5 日期（`date -d`，Europe/Amsterdam，全部核实）

2026-12-07 周一、12-08 周二、12-09 周三、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-06 周日、12-04 周五、12-05 周六、2026-11-12 周四、2026-11-17 周二、2026-12-19 周六、2027-02-28 周日、1843-12-19 周二、2026-11-30 周一、2026-11-29 周日、2026-11-26 周四、2026-11-09 周一、2026-11-01 周日。第三主日（12-13）与圣诞假期始于 12-19 周六亦与日历一致。

---

## §6 事实再核实（2026-12-05 新鲜公开来源，全部确认）

同步修正的三项（与 round-1 旧版的 11 行差异）：

- **F1 PSV 4–0 主场胜 Go Ahead Eagles**：psv.nl 官方战报 + 多家来源确认（Philips Stadion，11 月 28/29 日，32 分）。正文、Q57、Q138、P7 金句均已改对。
- **F2 官方 Top 40 第 48 周**：`top40.nl/top40/2026/week-48` 及新闻稿确认 Babydoll #1（第 4 周）、Flower In A Hurricane #7（自 #17，+10，最快攀升）；**Last Christmas 与 Mariah Carey 不在 1–40 名内**。Buzzjack "POWER TOP 40" 为个人论坛榜单，非官方榜，已正确排除。
- **F3 3voor12 Song van het Jaar 音乐节**：12 月 4 日，TivoliVredenburg；演出 IJSLAND / De Staat / J.Bernardt / IDA / Milolaathetlukken；投票自 11 月 9 日；Elmer 为第 23 届 Award 得主（11 月 26 日公布，专辑 MAN, OH MAN!）。

其余事实（抽查要点，均已用新鲜来源确认）：

- Top 2000：第 28 届；投票 11 月 30 日 08:45–12 月 7 日 16:00，5–35 首；top 10 于 12 月 7 日 17:00–18:00 公布；全榜 12 月 14 日；12 月 25 日 00:00 起播出，首次全程上 NPO 3 电视；stembus 12 月 5 日周六 Groningen（Markt，Wintergoud）/ 12 月 6 日周日 Diepenheim（kerstmarkt）；Café 门票 12 月 12 日周六 10:00 开售；2025 前三为 Bohemian Rhapsody / Piano Man / Hotel California。
- Gouda bij Kaarslicht：第 71 届，12 月 11 日 14:00–22:00，仪式 19:00–20:00 于 Waag 前（stadhuis 装修中），倒数约 19:50；树来自 Kongsberg，20–30 米；传统自 1956 年，荷兰最古老灯光节；约 20,000 访客；Omroep West 直播。
- Dickens Festijn：第 34 届，12 月 12–13 日 10:00–17:00，Bergkwartier；€7.50 网上 / €9 门口，≤7 岁免费；950+ 角色。
- Eredivisie 第 14 轮：9 场比分全对（Groningen–Willem II 1–1、Excelsior–Telstar 1–0、PSV–GAE 4–0、Cambuur–Sparta 2–2、ADO–Utrecht 3–4、Fortuna–Heerenveen 1–2、Feyenoord–Ajax 1–1、PEC–AZ 1–1、NEC–Twente 0–1）；积分 PSV 32 / Twente 30 / Ajax 29 / AZ 27 / Heerenveen 27 / Feyenoord 26（第 6）。Klassieker：Brandt 4'、Valente 8'、Ferri 67' 失点。
- 第 16 轮赛程与版面完全一致（周六 Utrecht–Fortuna 16:30、Heerenveen–GAE 18:45、PEC–Excelsior 21:00；周日 PSV–Telstar 12:15、Groningen–Feyenoord 14:30、Willem II–ADO 14:30、AZ–NEC 16:45、Ajax–Cambuur 20:00）；Twente–Sparta 推迟至 2027 年 2 月 6/7 日。某过期数据源仍列 Twente–Sparta 为 12 月 12 日 17:00，已排除。第 15 轮：AZ–PSV 12 月 5 日 20:00、Ajax–Utrecht 12 月 6 日 14:30。
- 欧战：Real Madrid–PSV 5–1（Perišić 32' 点球；下半场 Real 5 球：Valverde 50'、Bellingham 60'、Mbappé 64'/84'、Vinícius 87'）；Feyenoord–Porto 0–1（第 2 分钟乌龙）；Sparta Prague–AZ 2–4（0–2 → 2–4）；NEC–Rennes 3–1；欧联 5 轮后 NEC 第 8（10 分）、AZ 第 10（9 分）。12 月 8–10 日赛程：Viking–Feyenoord 12 月 8 日 18:45（Stavanger）、PSV–Atlético 12 月 9 日 21:00、AZ–Sturm Graz 与 Ararat-Armenia–NEC 12 月 10 日 18:45。
- Belastingplan：二院 11 月 12 日 76–74 通过；一院 12 月 7–8 日辩论、12 月 15 日投票；2027 年 1 月 1 日生效；VVD 占 9 席，11 月 17 日确认支持（Tanya Klip）；34+9=43 席过半（需 38）；一院只能通过或否决。
- Expeditie Robinson：19 名选手，11 月 1 日开播，马来西亚；第 7 集 12 月 13 日；决赛 2027 年 2 月 28 日（共 18 集）；前 4 集出局 3 人（Maxime、Eliyha、Omar）；第 5 集（11 月 29 日）Denice Dest 第 4 个出局——见 §9 观察 3。
- 年度词：Cambridge "human"（11 月 18 日）、Collins "mogging"（11 月 3 日）、Oxford 12 月 1 日公布获奖者（版面未点名获奖词，无误）。
- F1：Antonelli 总冠军 427 分，Verstappen 第二 316 分；阿布扎比站 12 月 6 日。
- Thialf：ISU 世界杯第 3 站，12 月 4–6 日；Jenning de Boo 锁骨骨折缺席。
- 圣诞市场：Haarlem 12 月 11–13 日约 350 摊免费；Dordrecht 12 月 10–13 日 Grote Kerk 周边；Leiden 12 月 11–13 日 + 17–20 日；Molen de Ster Utrecht 12 月 12–13 日；Valkenburg 洞穴至 12 月 30 日，€9–11（€9.30 起）；Amsterdam Light Festival 至 2027 年 1 月 17 日；Winter Efteling 至 2027 年 1 月 31 日；Zeist Kerststad 250+ 摊。
- Sinterklaas：Muiden 12 月 6 日，欢送 17:15，灯光游行约 15 分钟，船约 17:45 离开；Coevorden 欢送活动 17:30–19:30（市政许可；"rond 18:30" 在窗口内）。
- A Christmas Carol：六周写成，1843 年 12 月 19 日出版。
- ABSTRACT.txt：单行西班牙语，无 ASCII 双引号，内容与本期一致（Top 2000 top 10、市场、Gouda、Eredivisie 第 14 轮、Belastingplan、A2–B2、150 练习）。

主要来源链接：Top 40 官方榜 <https://www.top40.nl/top40/2026/week-48>；PSV 战报 <https://www.psv.nl/media/artikel/nabeschouwing-psv-voor-vierde-keer-op-rij-minstens-vier-keer-trefzeker>；3voor12 <https://www.lifester.nl/en/events/3voor12-song-van-het-jaar-2cpa5ex2fbk>；Elmer <https://frontview-magazine.be/nl/artikel/elmer-wint-3voor12-award>；Top 2000 <https://www.broadcastmagazine.nl/televisie-audio/audio/stembussen-voor-de-28e-npo-radio-2-top-2000-zijn-geopend/>；Café 售票 <https://songteksten.net/news/127857/stemmen-op-de-top-2000-kan-weer-vanaf-30-november.html>；Gouda <https://welkomingouda.nl/fr/evenementen/gouda-bij-kaarslicht>；Dickens <https://uitjeskiezer.nl/top-10/kerstmarkten-nederland.html>；第 14 轮积分 <https://www.soccernews.nl/news/dit-is-de-stand-in-de-eredivisie-voor-speelronde-15/>；第 16 轮 <https://www.kpn.com/entertainment/sport/voetbal/eredivisie/programma>；Belastingplan <https://www.taxlive.nl/nl/documenten/nieuws/ontwikkelingen-wijzigingen-en-beslismomenten-belastingplan-2027-op-een-rij/>；Robinson <https://en.wikipedia.org/wiki/Expeditie_Robinson_2026>；年度词 <https://www.englishclass101.com/blog/2026/12/01/word-of-the-year-2026/>；F1 <https://rnt-motorsports.com/abu-dhabi-grand-prix-2026-start-times/>；Thialf <https://news.bet365.nl/nl-nl/article/schaatsen-isu-world-cup-3-in-thialf-waar-wanneer-alles-wat-je-moet-weten/2026120112273353486>；市场 <https://www.maxvandaag.nl/sessies/themas/consument/deze-gratis-kerstmarkten-kunt-u-in-nederland-bezoeken/>；Muiden <https://muiderslot.nl/en/activiteit/st-nicholas-castle/>；Coevorden 许可 <https://zoek.officielebekendmakingen.nl/gmb-2026-514886.html>；A Christmas Carol <https://en.wikipedia.org/wiki/A_Christmas_Carol>。

---

## §7 版式 / 目检（8 张卡片逐张看过）

`cards/*.png` 全部目检：无溢出、无重叠、无缺图、页脚完整。改动区域逐一核对：P3 Top-40 段（除 B1 缺句外其余正确）、P4 PSV 句（"PSV won met 4–0 van Go Ahead Eagles…"）、P5 3voor12 段（现在时）、P7 例句与金句（"El PSV gana 4–0 en casa…"）、P8 Q138 答案均已入版。

---

## §8 `.text.md` vs PDF（程序化全扫）

方法：取每页 SVG 全部 ≥20 字符的 text 元素，去空白后在两份 PDF 的全文（`pdftotext -raw`）中检索。日志 `scratch-nl-es-round2/proof-round2/svg-vs-pdf-r2.log`。

结果：8 页共 1040 个长文本元素，**仅 2 个缺失**，即 B1 的同一句（P3）：`op nummer 1. Flower In A Hurricane` 与 `stijgt tien plaatsen naar nummer 7.`。其余 1038 个元素在 print 与 web 两份 PDF 中全部存在。另：print/web 文本层逐字节一致；`.text.md` 第 138 行的句子在 SVG 中存在（见 §2）。

（注：朴素逐行比对会因分栏交错与答案元数据产生大量假 MISS，本轮改用去空白元素级检索，已排除假阳性；P3/P5 的两处早先 "MISS" 经查均为 tspan 断行所致，片段本身在 SVG 与 PDF 中均存在——唯 B1 为真缺失。）

---

## §9 非阻塞观察（不影响定稿判断，随 round 3 复核即可）

1. **Q106**：题干 `(gaan)` → 答案 `zijn geweest`。严格 perfectum 应为 `zijn gegaan`；P7 B1 节例句本身即 "Ik ben naar Groningen gegaan"。`zijn geweest` 在荷兰语中是惯用说法（去了又回来了），可成立，但与本节例句不一致。观察项，非阻塞。
2. **P5 3voor12 现在时**："Vrijdag 4 december is het … spelen live. Stemmen kan … hoor je …"——12 月 4 日在刊期（12 月 7–13 日）之前，现在时描述的是已过去的事件；Q78 同病。这是 core-nl fix1 的既定写法（core round 5 已通过），fanout 不得偏离 core。观察项。
3. **Robinson 锚点**："na vier afleveringen zijn er drie uit" 字面为真，但第 5 集（11 月 29 日）已有 Denice Dest 第 4 个出局；到第 7 集（12 月 13 日）时数字已旧。KIT §6 称四集锚点为 core 既定写法。观察项。
4. **Round 1 遗留的 frozen core 细节**（仍在，无变化）：P2 "LICHT" 注释同义反复（"Luz de las velas: la luz de las velas"）；P1/P2 注释 "gratis gratis"；P1 "DE WEEK IN CIJFERS" 显示 "28 — e editie"（间距怪）。均为风格/排版冗余，非错误。
5. **Stembus 时间 "Elke dag van 12:00 tot 16:00 uur"**：round 1 已验；本轮未能从新鲜来源独立再证——仅找到一处称 bus 在各点 "tussen 12.00 en 18.00 uur"（指 bus 在场时间，非投票窗口），无反证。记为未独立再证，非阻塞。
6. **Spotify 11 月 28 日位次**（Babydoll #1、Last Christmas #4、Mariah Carey #5）：round 1 已验；本轮未能从公开档案直接再证 11 月 28 日当日榜（无反证；11 月 14 日→12 月 3 日趋势一致）。记为未独立再证，非阻塞。

---

## §10 方法与记录

- 全量重读 `.text.md`（461 行）+ 两份 PDF 文本层 + 8 张卡片；机械门禁 6 项新跑；事实用 2026-12-05 新鲜来源重核；日期 `date -d` 重核；SVG→PDF 元素级全扫 1040 项。
- 本轮未改任何源码、未重渲染、未 commit/push、未碰推循环与 stash，未跑 `lint --write`。只读 + scratch 日志。
- Scratch：`hidden_files/w50/scratch-nl-es-round2/proof-round2/`（`print.txt`、`web.txt`、`print-raw.txt`、`web-raw.txt`、`freeze-baseline-r2.log`、`freeze-diff-r2.log`、`p8-compare-r2.log`、`occlusion-r2.log`、`boxtitle-r2.log`、`spill-r2.log`、`svg-vs-pdf-r2.log`、`p3-top40-crop.png`）。
- **下一步**：生产方重渲染 PDF + cards 后，须再做一整轮全量校对（round 3）方可定稿。
