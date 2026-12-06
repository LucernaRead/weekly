定稿：0 个问题

校对员：round2 独立全量校对（怀疑视角、独立重做；sync-A 之后的重校）。刊期 2026-12-07–2026-12-13，版 2026-w50-nl-en（荷兰语目标语 × 英语读者）。
校对日期：2026-12-05。SOP 依据：仓内 SOP.md（§8 全量校对闭环）。

## 校对对象核对

- 印刷 PDF `De-Lucerna-VOL7-nl-en.pdf`：SHA-256 `f7ac3e1fac76b6e94394c77d4ece5faff7e9b18f87581370a6450bf759cfa159`，11,373,923 B，8 页 ✓（与任务书一致）
- 网页 PDF `De-Lucerna-VOL7-nl-en-web.pdf`：SHA-256 `c47a230600bf1d922e72b0c9b8a447881248c6a19db113c424947298d4b4d541`，1,626,227 B（< 7 MB），带文字层 ✓
- `.text.md` `2026-w50-nl-en.text.md`：SHA-256 `e290c19814b8667a4be794d7a1e2198eae23ef2d01cc7755ec73c9441c5efcdc`，48,101 B ✓
- 核心对照：`production/2026-w50/core-nl/` build 13（fix1 已定稿，round1 16:09 UTC 0 缺陷；FIX1-LOG.md 见 `hidden_files/w50/scratch-core-nl-fix2/`）。
- ABSTRACT.txt：SHA-256 `bbac5728a509ab776fb1362e6916da32a5de15bd206eb8492c447d65ea6c6b09`，与 KIT 一致；英语单行、无 ASCII 双引号，内容与本期事实相符 ✓
- 台账：`production/volumes.json` 中 `2026-W50: 7`，VOL.7 ✓

## round1 三处问题的关闭核实（五层逐项）

### Q36（键不可填 → 可填）

- 源码 `content34.py:76-77`：键 `"af"`，题干 `"Rond 19:50 uur tellen wij samen ___ (aftellen)."`，gloss 不变 ✓
- SVG p3：归一化文本含新题干 1 处 ✓（空位为独立元素，整句 grep 为 0 属正常）
- print 文字层：新题干 1 处 ✓；web 文字层与 print 逐字节一致 ✓
- `.text.md:168`：`36. [B1 · complete] Rond 19:50 uur tellen wij samen ___ (aftellen). — Correct: af` ✓
- P8 印刷答案：print/web 文字层均印 `"36. af — aftellen: tellen af (separable verb)"`，卡片 p8 目检确认 ✓
- 语法自验：`wij tellen samen af`——aftellen 为可分动词，现在时 af 置句末，键正确 ✓

### F1（PSV 主场 4–0）×4 处

- 源码：P4 正文 `content34.py:116`、Q57 `content34.py:181`、P7 金句第 5 条 `content7.py:122`（荷兰语引文 + 英译 `"PSV win 4–0 at home against Go Ahead Eagles and lead with 32 points."`）、Q138 `content8.py:71-72`，均为 `"PSV won met 4–0 van Go Ahead Eagles"`；旧写法 `"0–4 bij Go Ahead"` 全版源码 0 命中 ✓
- SVG：p4、p7、p8 各含新句（p4 一文件含正文 + Q57 两处）；print 文字层 `"PSV won met 4–0 van Go Ahead"` 3 处（Q57 题干为 `PSV ___ (winnen) met 4–0 …`，不含该整串，故为 3，正确）✓
- `.text.md:187/402/441`：P4 正文、P7 金句、Q138 均已改 ✓；print/web 层 Q138 答案印 `"138. PSV win 4–0 at home against Go Ahead Eagles and lead with 32 points."` ✓
- 事实新鲜核实（2026-12-05）：psv.nl 赛后文「in eigen huis een overtuigende overwinning … op Go Ahead Eagles」「4-0 overwinning」；ga-eagles.nl「in het Philips Stadion … met een 4-0 overwinning」；sportradar「At Philips Stadion in Eindhoven. Winner: PSV Eindhoven, 4-0.」✓

### F2（Top 40 第 48 周官方榜）×5 处

- 源码：P3 正文 `content34.py:21`（Babydoll #1；Flower In A Hurricane +10 至 #7；Last Christmas 与 Mariah Carey「staan deze week nog niet in de Top 40」）、Q41 `content34.py:89`、Q45 `content34.py:98-99`（键 5→6，简析 `"The gap between number 7 and number 1 is 6 places"`）、P7 perfectum 例句 `content7.py:35`、Q107 `content7.py:43`，均为新写法；旧数字 21/26 在 content34.py/content7.py 中 0 命中（Q124 干扰项在 content8.py，见下）✓
- SVG：Flower 句 p3 ×2、p7 ×1（含例句 + Q107，分节点计）；print 文字层 `"Flower In A Hurricane"` 4 处（P3 正文、Q41、P7 例句、Q107）、`"nog niet in de Top 40"` 1 处 ✓
- `.text.md:138/175/359/364`：P3 正文、Q41、P7 例句、Q107 均已改 ✓；P8 印刷答案 print/web 层均印 `"45. 6 — The gap between number 7 and number 1 is 6 places"` ✓
- 事实新鲜核实（2026-12-05，官方榜 `top40.nl/top40/2026/week-48`，当日 18:07 UTC 抓取，全榜 1–40 逐位扫过）：#1 Baby Doll（Jamie Miller）、#7 Flower In A Hurricane（上周 17 → 本周 7，即 +10）；top40.nl 官方新闻亦称 Flower「stijgt tien plaatsen naar nummer 7 en is daarmee de snelste stijger van de week」；1–40 位中**无 Last Christmas、无 All I Want for Christmas Is You**，「nog niet in de Top 40」属实 ✓
- Q124 未动项：`content8.py:40` 干扰项 A. nummer 21 / C. nummer 26、键 B 保留；`.text.md:423` 与 P8 卡片一致 ✓。干扰项本身不主张 LC/MC 的排位（问的是 Babydoll 的排位，21/26 为错误选项），不构成事实错误 ✓

### F3（3voor12 现在时）×1 处

- 源码 `content56.py:17`：`"Vrijdag 4 december is het 3voor12 Song van het Jaar-festival … op het festival hoor je welk liedje het Song van het Jaar is."` 现在时 ✓
- SVG p5、print/web 文字层、`.text.md:235` 均已改 ✓；与本期 P4「UITSLAGEN: NOG ONBEKEND」栏的截稿框架（12-04 前截稿）一致 ✓

### .text.md diff vs 同步前

- 仅 11 行改动（与 SYNC-LOG 一致的行号 138、168、175、181、187、223、235、359、364、402、441），无其他改动 ✓

## 已核实通过

**机械门禁（全部独立重跑，日志见 `hidden_files/w50/scratch-nl-en-round2/`）**
- `tools/freeze.py baseline`：8/8 SVG byte-identical，rc=0
- `tools/freeze.py diff`（core-nl build 13 SVG vs 本版 SVG）：rc=0；新增拉丁串 441 条（讲解层，预期内）；新增 CJK 16 个，全部为 U+3000 全角空格
- `tools/p8.py compare`：CLEAN；core 150 noted、本版 150 noted；missing=[]、extra_count=0；keydiff=[137, 138]（E 翻译题按读者语重定向，informational）
- `tools/occlusion_audit.py`：自检 OK，0 flags
- `tools/boxtitle_check.py`：19 titles、258 body lines，0 DEFECT、0 OBSERVE
- `tools/spill_sweep.py`：27 boxes、50 candidates，0 SPILL；50 条 OBSERVE 已逐条扫过，均为栏目标题/图说/注释行在框外正常落位（最大 +60.00px 为 HET WOORD / BRIEVEN VAN LEZERS 标题在框下），无真实溢出
- print/web PDF 各 8 页；`pdftotext -raw` 各 46,720 字节，逐字节一致，SHA `2963f6611035cd57c56bdfdef33ae196b40c004361c3ecb53a631aa32c371f7e`；`-layout` 各 107,580 字节，逐字节一致，SHA `43622671f1fa4d015500a905acf40d0757c078e8911d344c18219c89cbd627b8`
- P8 最小字号：PyMuPDF 实测 print PDF 第 8 页 389 spans、最小 10.125pt、中位 10.350pt、0 spans < 9.75pt；`pdftohtml -xml` 实测最小嵌入字号 15pt；两者均高于 9.75pt 下限

**编号与题型**：150 题编号 1–150 连续无缺重（142 题单行编号 + 25–28、141–144 两组配对题）；按版 P1 10、P2–P6 各 18、P7 12、P8 38；按题型 complete 65 / choice 44 / matching 8（2 组各 4 项）/ true or false 7 / make sentences 8 / cloze choice 13 / translate 4 / writing 1；按级别 A2 48 / B1 71 / B2 31（与 KIT 一致）。

**答案键逐题重推**：`.text.md` 461 行全文精读；150 题对照正文/图表重算，键全部正确。改动相关键逐项重推：Q36 af（可分动词句末）、Q45 7−1=6、Q41/Q107 is geklommen（klimmen 取 zijn）、Q57 won、Q138 at home 方向；其余键与 round1 结论一致（Q46 71−34=37、Q85 34+28=62、Q87 34+28+22+16=100；配对题 P2 Q25–28 d/a/b/c 与 P8 Q141–144 c/a/b/d；P7 金句 8 条逐字出自本期正文，逐条核对 P1/P3/P4/P5/P6/P7 页码标注无误；P8 范文 98–100 词，在 80–100 词要求内）。

**荷兰语正文冻结**：freeze diff 证明荷兰语正文与 core-nl build 13 一致（新增串均为英语讲解层；CJK 新增全为 U+3000 分隔符）。讲解层全英语，无中文残留；小标题 gloss 与核心一致，属版式家具，无缺译。

**日期星期**：改动句不涉新日期；其余日期与 round1 核验一致（全部用 `date -d` Europe/Amsterdam 核验通过），本轮未发现矛盾。

**事实逐项**：除 F1/F2 本轮新鲜核实外，其余事实与 round1 结论一致（round1 已逐项新鲜核实：Top 2000、荷甲第 14 轮比分与积分榜、欧战、Belastingplan、3voor12 Award、Robinson、Dickens/Gouda/圣诞市场、F1、年度词、《圣诞颂歌》1843 等），本轮全文重读未发现新增矛盾。

**8 张卡逐张目检**：p1-voorpagina、p2-leven、p3-cultuur、p4-sport、p5-jongeren、p6-verdieping、p7-taal、p8-toets（1950×2700）全部看过，无溢出、无重叠、无缺图、无文字压页脚；与 occlusion 0 flags 交叉一致。同步改动句在卡片上均已正确渲染呈现（P3 Top 40 新句 + Q36/Q41/Q45 新题干、P4 PSV 新句 + Q57、P5 现在时句、P7 金句 5 与 perfectum 新例句 + Q107、P8 答案 36/45/138）。

## 未独立核实、不计入问题的细节（与 round1 相同，沿用）

- Spotify 2026-11-28 日榜：报纸称 Babydoll 第 1、Last Christmas 第 4、Mariah Carey 第 5；本轮再查仍未取得 11-28 当日榜（仅取得 12-03 日榜 1/3/7 位及 beattracker 周榜，口径不同），无法证实也无法证伪，不计问题。
- round1 列出的其他未取得独立来源的数字（Valkenburg 票价、Zeist 摊位、Groningen 瑞典市场票价、Winter Efteling 截止日、Gouda 细节、Top 2000 stembus 路线等）均未证伪，不计问题。
- Q106「Wij ___ (gaan) naar Gouda」键「zijn geweest」：gaan 的完成时用 zijn geweest 属惯用表达，可接受，不计问题。

## 结论

**定稿：0 个问题。** 本轮为 sync-A 之后的全量重校：round1 的 3 处问题（F1/F2/F3）及 Q36 均已在源码、SVG、print 文字层、web 文字层、`.text.md` 五层逐项核实关闭，事实经新鲜来源复核无误；150 题重推导、机械门禁全套重跑、8 卡逐张目检全部通过。按 SOP §8，一整轮全量校对零问题，算定稿，可交付。
