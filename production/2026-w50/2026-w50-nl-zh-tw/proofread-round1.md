# 校对报告 round 1 — 2026-w50-nl-zh-tw（同步 core-nl build 13 后）

**结论：定稿（零问题）。阻断问题：0 个。**

- 校对对象：nl-zh-tw 同步 core-nl build 13 后的首次渲染导出（2026-12-05 22:34–22:38 UTC，nl-sync-B 第四任 driver；见本版 `SYNC-LOG.md`）。
- 校对日期：2026-12-05（22:44–22:55 UTC）。独立全量校对，与同步方无关；按 SOP §8，源码改动后须全新一轮校对；事实核查用独立新鲜来源重验，不复用旧轮结论（旧轮结论仅作对照线索，凡引用的事实均在本轮重新核实）。
- 只读校对：未改任何源码、未重渲染、未跑 `lint --write`、未跑 `insert.py`、未 commit/push、未发 Discord、未碰渲染锁、未碰推循环/stash、未写 ABSTRACT.txt（缺失见 §9）。
- 门禁与核验日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-zh-tw-round-syncb/`（`print-round1.txt`、`print-round1-layout.txt`、`web-round1.txt`、`web-round1-layout.txt`、`core-print13-round1.txt`、`svg-p3-text.txt`、`svg-p8-text.txt`、`svg-p8-core-text.txt`、`svg-rest-text.txt`、`freeze-baseline-round1.log`、`freeze-diff-round1.log/.json`、`p8-extract-round1.log`、`p8-compare-core-round1.log`、`occlusion-round1.log`、`boxtitle-round1.log`、`spill-round1.log`、`compare_core_ed.py`、`textmd-core-vs-ed.diff`、`print-core-vs-ed.diff`、`svg_text.py`）。
- 编号说明：本版目录内此前无任何 `proofread-round*.md`（已查磁盘），故本轮为 `proofread-round1.md`。SYNC-LOG.md 称“仍须独立全量校对（round2）”是把核心的 round1-build13 计为第 1 轮；按任务书“查磁盘已有文件、用下一个顺延编号”，版目录内顺延编号为 round 1，特此说明，不覆盖、不改名。

## 1. 三产物（实测 SHA，与任务书前缀及 KIT §9 全部一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| 印刷 PDF `De-Lucerna-VOL7-nl-zh-tw.pdf` | 12,824,853 B | `1f18c3e6a2cf7fcc6f8005bec325d4f28988cc24b2a5c2ccabb4fca403c2b890` |
| 网络 PDF `De-Lucerna-VOL7-nl-zh-tw-web.pdf` | 2,047,475 B | `81ca79a825fcf914a9a1ef2002be75851ee58e5108142a6c08caedad3b0fb7f0` |
| `.text.md` `2026-w50-nl-zh-tw.text.md` | 46,910 B | `304e09bc9f39d2dd04d57882e785b0bb1ba8fda5dd0f3e143589bfadc38efc28` |

- 对照核心 build 13（实测复核：print `fe1e5ad8…` 13,143,614 B；web `fb5e65cd…` 1,961,741 B；`.text.md` `8f241288…` 46,276 B；与 SYNC-LOG 一致）。
- 文件名说明：print/web PDF 均以 `De-` 开头（`De-Lucerna-VOL7-nl-zh-tw*.pdf`），与任务书一致。

## 2. Q36（本轮唯一源码改动）— 五层在位，旧串 0 残留

新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`、键 `af`：

| 层 | 新题干命中 | 旧题干命中 | 备注 |
|---|---|---|---|
| 源码 `content34.py:76-77` | ×1（行 77） | ×0 | 键 `af` ×1（行 76），gloss `aftellen：tellen af（可分動詞）` |
| SVG `svg/p3-cultuur.svg` | ×1（文本抽取行 179） | ×0 | 词级 `<text>` 按文档顺序拼接后核验，非固定字符串断言（见下） |
| print 文字层 | ×1 | ×0 | `pdftotext -raw` |
| web 文字层 | ×1 | ×0 | 与 print 逐字节一致（§6） |
| `.text.md` | ×1（行 168） | ×0 | `36. [B1 · 完成句子] Rond 19:50 uur tellen wij samen ___ (aftellen). — 答案: af (aftellen：tellen af（可分動詞）)` |

- P8 答案 36：print/web 均为 `36. af — aftellen：tellen af（可分動詞）`（em-dash + 全角冒号，实测字符串；SYNC-LOG §四所引的 `–` + ` : ` 为转写近似，以实测为准）；SVG p8 词级拼接为 `36. af — aftellen ： tellen af （可分動詞）`，同一答案；旧键 `36. tellen af`：print/web/SVG/`.text.md` 均为 0 命中。
- 填入后 `Rond 19:50 uur tellen wij samen af`：语法正确（V2 `tellen`，可分动词小品词 `af` 居句末）；与 P3 正文 `Rond 19:50 uur tellen we samen af` 呼应（仅人称 we/wij 之差）；练习仍考可分动词（须补出小品词）。
- P3 卡面目检：Q36 渲染为 `Rond 19:50 uur tellen wij samen __ (aftellen).`，空位在句末，版式干净，无溢出（§7）。
- 方法注：SVG 的 `<text>` 为词级切分，`scan_svg.py` 式固定字符串断言对此为假阴性；本轮 SVG 层改用文档顺序拼接全部 `<text>` 节点后核验（`svg_text.py`），并以 print PDF `pdftotext` + `.text.md` 词序交叉验证。

## 3. F1/F2/F3（build 13 内容未动）— 独立新鲜来源重验，全部通过

### F1 — PSV 主场 4–0（P4 正文、Q57、P7 金句 #5、Q138）
- 独立网查（2026-12-05）：psv.nl 赛后 30-11-2026：`in eigen huis … 4-0 overwinning … negentiende keer op rij dat PSV in eigen huis wist te winnen van Go Ahead Eagles`；ga-eagles.nl 28-11-2026：`in het Philips Stadion … met een 4-0 overwinning de sterkste in Eindhoven`，`PSV – Go Ahead Eagles 4-0 (2-0)`；sportradar：`At Philips Stadion in Eindhoven. Winner: PSV Eindhoven, 4-0.` 周六 2026-11-28，第 14 轮；进球 Kostić 30'、Van Bommel 36'/82'、Sildillia 90'。
- 刊内在位：print `4–0 van Go Ahead` ×4、`0–4 bij Go Ahead` ×0、`PSV won met 4–0` ×3；P4 正文 `PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten`；Q57 键 `won`；P7 金句 #5 `«PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten» (第4頁)`；Q138 译文 `PSV 主場 4–0 戰勝前進之鷹，以 32 分領跑。`。全部正确。

### F2 — Top 40 第 48 周（官方榜）
- 独立网查（2026-12-05）：top40.nl（榜单新闻，2026-11-27 发布）：`Voor de vierde week op rij staat Baby Doll op nummer 1`；`Flower In A Hurricane … stijgt tien plaatsen naar nummer 7 en is daarmee de snelste stijger van de week.` 刊内 P3 正文 `Babydoll … nog steeds op nummer 1. Flower In A Hurricane stijgt tien plaatsen naar nummer 7.` 与 `Last Christmas van Wham! en All I Want for Christmas Is You van Mariah Carey staan deze week nog niet in de Top 40.` 正确（第 49 周新闻证实圣诞歌系之后才回榜）。
- 刊内在位：print `Flower In A Hurricane` ×4；`nummer 21` ×1、`nummer 26` ×1，均只在 Q124 干扰项中；Q41/Q107 键 `is geklommen`，Q45 键 `6`（7−1），Q124 键 `B`。全部正确。

### F3 — 3voor12 现在时（P5）
- 独立网查（2026-12-05）：音乐节 **2026-12-04 星期五**，TivoliVredenburg Utrecht（Pandora 厅），16:00 开门，19:00 开始倒数，约 22:15 公布得主，3FM 直播；阵容 IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken；投票自 2026-11-09 起。
- 本期截稿 2026-11-30 在音乐节之前，现在时正确。P5 正文：`Vrijdag 4 december is het 3voor12 Song van het Jaar-festival in TivoliVredenburg in Utrecht: IJSLAND, De Staat, J.Bernardt, IDA en Milolaathetlukken spelen live. Stemmen kan vanaf 9 november — op het festival hoor je welk liedje het Song van het Jaar is.` 全部现在时，无过去时残留（print 现在时 ×1、过去时 ×0）。

### 其余事实抽查（本轮新核实）
- **Elmer 获 3voor12 Award 2026**：11 月 26 日晚 3FM 公布，`MAN, OH MAN!`，第 23 位得主（`Elmer is de 23e winnaar van de juryprijs`）。刊内 `De 3voor12 Award 2026 … ging naar Elmer — voor het album MAN, OH MAN! Elmer is de 23e winnaar van de prijs.` 正确（公布日在截稿 11 月 30 日之前）。
- **年度词**：Cambridge 2026 年度词 `human`（11 月 18 日公布）、Collins `mogging`（11 月 3 日公布）、Oxford 于 12 月 1 日公布得主。刊内 `Cambridge koos human, Collins koos mogging. Oxford maakte de winnaar bekend op 1 december.` 正确；未点 Oxford 得主名——截稿 11 月 30 日在公布之前，不点名正确。
- **Dickens Festijn**：2026 年第 34 届，12 月 12–13 日 10:00–17:00，Bergkwartier，€7,50 online / €9 门口、7 岁及以下免费、950 余名角色。刊内全部一致（`Honderden personages` 与 950 余名不矛盾；Q33 键 A 7,50 euro 正确）。
- **VVD 参议院党团**：9 名参议员（Eerste Kamer 75 席中 VVD 9 席），11 月 17 日决定支持 Belastingplan；辩论 12 月 7–8 日、表决 12 月 15 日。刊内 `De VVD-fractie in de Eerste Kamer, met negen senatoren, liet op 17 november al weten vóór te willen stemmen.` 及 Q88/Q89/Q92 全部正确。
- **Top 2000 第 28 届**：首届 1999 年，2026 年为第 28 届，算术一致；去年榜首 Bohemian Rhapsody、Piano Man、Hotel California 的名次顺序与 2024 年榜一致。
- **Gouda 第 71 届**：传统自 1956 年，2026−1956+1 = 71，算术一致。

## 4. 受影响题逐题重推 + 150 题键全序 — 全部正确

| 题 | 键 | 重推 |
|---|---|---|
| Q36 | `af` | `Rond 19:50 uur tellen wij samen af`（V2 + 句末小品词，见 §2） |
| Q41 | `is geklommen` | `Flower In A Hurricane ___ (klimmen) naar nummer 7.` — 完成时用 zijn（klimmen 表位移），官方榜 17→7 证实 |
| Q45 | `6` | `Het verschil tussen nummer 7 en nummer 1 is ___ plaatsen.` 7−1=6 |
| Q57 | `won` | `PSV ___ (winnen) met 4–0 van Go Ahead Eagles.` — 过去时，主场 4–0 已证实 |
| Q107 | `is geklommen` | 与 Q41 同型（P7 完成时练习），正确 |
| Q124 | `B` | `Babydoll staat in de Top 40 op... A. nummer 21 · B. nummer 1 · C. nummer 26` — 官方榜 #1；21/26 为干扰项 |
| Q138 | `PSV 主場 4–0 戰勝前進之鷹，以 32 分領跑。` | 原句 `PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten.`（P4 正文逐字一致） |

- **150 题键全序**：P8 提取 150/150（§6）；`.text.md` 150 题答案与核心逐题比对——键值（答案的荷兰语/数字/字母部分）150/150 相同，差异仅为讲解层简繁转换 + 括号全角/半角排版（核心用 `（）`、本版用 `()`，如 Q1 `7（…）` vs `7 (…)`）；配对题 Q25–28 键 `d/a/b/c`、Q141–144 键 `c/a/b/d` 与核心逐字相同；Q150 开放题，范文与核心为同一荷兰语文本，实测 **100 词**（与 P8 注 `100 詞` 一致）。
- **算术重算**：Q46 `71−34=37`、Q85 `34+28=62`、Q87 `34+28+22+16=100`、Q90 `A`（76–74），均对照 P6 图表（34/28/22/16，OEFENDATA 标注为练习数据）与 P6 正文重算正确；完成时/被动式抽查 Q105 `heb gestemd`、Q106 `zijn geweest`、Q109 `aangenomen`、Q110 `B`（被动）、Q111 `wordt`、Q112 `verworpen` 正确；判断 Q61–Q64、Q80–Q82 对照正文正确；对话 Q145–149 全 `A` 正确；造句 Q133–136、翻译 Q137–140 正确。
- **P7 8 条金句**：逐字核对原文与页码标签，全部准确（含 #5 PSV 4–0，第4頁；#3 `Op 6 december zwaaien we Sinterklaas uit…` 标第7頁——该句出自本页 A2 栏，页码正确）。
- **编号连续性**：print 答案区 1–150 无缺号、无重号，按页分组（第1頁…第8頁）；`.text.md` 1–150 全在；级别徽章 A2/B1/B2 与题面一致。
- **荷兰语内容同一性**：print 文字层拉丁词元多重集与核心 build 13 逐项相同，仅页脚家具不同（核心 `LUCERNA DUTCH WEEKLY`、本版 `正文荷蘭語 講解繁體中文`）及金句页码标注语言不同（核心 `(Pagina N)`、本版 `(第N頁)`），均为读者语家具的预期差异；`.text.md` 与核心的逐行 diff 仅为简繁转换 + Q36 一行 + 括号排版，无其他荷兰语内容差异。

## 5. 事实与日期复核

- 星期（`TZ='Europe/Amsterdam' date -d`）：2026-11-28 周六、11-30 周一、12-01 周二、12-04 周五、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-19 周六、12-25 周五、2027-02-28 周日 — 与刊内星期表述全部一致；刊期 `WEEK VAN 7 DECEMBER TOT EN MET 13 DECEMBER 2026`（周一至周日）正确；下期预告“圣诞假期 12 月 19 日周六开始”星期正确。
- 其余事实：荷甲第 14 轮比分与积分、欧战、Top 2000、高打烛光节、Robinson、牛津年度词、F1、de Boo、Belastingplan 细节等，均与定稿核心逐字相同；本轮新核实的 F1/F2/F3、Elmer、年度词、Dickens、VVD 见 §3。未发现矛盾。
- **注**：P4 TO-FILL 框内 `Antonelli is al kampioen (427 punten); Verstappen is tweede (316 punten)`——F1 决赛（12 月 6 日）结果在截稿时未知，框内已明确披露 `uitslag ter perse nog niet bekend`；冠军归属一句写在同一框内，属核心原文照搬，本版未改。F1 2026 积分榜无法以本轮检索直接复核，记为沿用核心内容的未独立复核项，不列为本版缺陷（见 §10 观察 4）。

## 6. 门禁（全部独立重跑）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline | **8/8 SVG 字节一致**（源→SVG 复现；shipped SVG 跑后复核无变化） |
| freeze.py diff vs 核心 | 新增 CJK 885 字（繁体讲解层）、Latin 0（预期）；逐页与 sync-B 日志逐项一致 |
| p8.py extract | **150/150** |
| p8.py compare vs 核心 | **CLEAN**，missing=[]，extra=0，keydiff=**[137, 138]**（翻译题简繁转换，裁定见 §8） |
| occlusion_audit.py | 自测 6 类全触发、干净对照静默；实测 **0 flags** |
| spill_sweep.py | 27 boxes，68 candidates，**0 SPILL**（68 OBSERVE） |
| boxtitle_check.py | 25 titles，348 body lines，**0 DEFECT**，0 OBSERVE，0 marginal |
| print/web 文字层 | raw 45,377 字节逐字节一致；`-layout` 102,187 字节逐字节一致；均为 8 页，1462.5 × 2025 pt |
| P8 最小字号（PyMuPDF，print p.8） | 853 spans，最小 **10.125pt**（SOP §1.1 下限 9.75pt），低于 9.75pt 的 0 |
| wrap-check | tools/ 内无名为 wrap-check 的独立工具；以 run.py 日志 FLOW OVERFLOW / HEAD TOO WIDE 扫描（0 条，`TOTAL 150`）+ 8 卡逐张目检（§7，无折行溢出）代行 |
| 简体字残留扫描 | print 文字层与 `.text.md` 简体独用字（国/学/发/对/为/说/话/车/马/门/间/实/这/边/还/见/读/语/译/让/达/过/进/远/连/运/导等）均为 **0 命中** |
| TO-FILL | print 0、`.text.md` 0、SVG 0 |

## 7. 8 张卡目检 — 全部干净

p1–p8 逐张读过（`cards/*.png`，1950×2700）：无溢出、无重叠、无压线文字、无缺图、无压页脚；8 版页脚均为 `第N版／共8版`。

- P1：刊头 VOL.7、头条、议程、数字看本週、怀表照片与图注、闪电问答 Q7–Q10，干净。
- P2：Westertoren 照片、WIST JE DAT?、EN JIJ?、四关键词框、练习 Q11–28，干净。
- P3：运河船照片、GOUDA IN CIJFERS 框、Q36 空位在句末、Q41/Q45 Flower #7，干净。
- P4：1912 队照、UITSLAGEN: NOG ONBEKEND 框与中文说明、PSV 主场 4–0、练习 Q47–64，干净。
- P5：热带海湾照片、3voor12 现在时、JONGEREN IN CIJFERS 框、练习 Q65–82，干净。
- P6：图表柱形 34/28/22/16、VOOR OF TEGEN?、DE EERSTE KAMER 框、练习 Q83–100，干净。
- P7：三级别语法栏、PAS OP! 易错诊所、读者来信（已标明编辑部示例信）、书店照片、8 条金句 + 页码、下期预告，干净。
- P8：Q113–150 全在页内、钢笔照片、范文 100 词、答案区 1–150 全在页内（答案 36 `af`、45 `6`、138 繁体中文主场译文均在位），干净。

## 8. keydiff [137, 138] 裁定 — 预期差，非缺陷

- Q137：核心 `前十名在 12 月 7 日周一 17:00 播出。` vs 本版 `前十名在 12 月 7 日週一 17:00 播出。`——简繁转换 + 空格排版，同一译文；原句 `De top 10 hoor je op maandag 7 december om 17:00 uur.`，12 月 7 日确为周一，译文正确。
- Q138：核心 `PSV 主场 4–0 战胜前进之鹰，以 32 分领跑。` vs 本版 `PSV 主場 4–0 戰勝前進之鷹，以 32 分領跑。`——仅简繁转换；主场已由 §3 F1 独立网查证实，译文正确。
- Q139/Q140：核心与本版键相同（荷兰语答案，无 keydiff），正确。
- 附记（核查过程）：核心目录内旧诊断转储 `core-nl/print-p8.txt`（2026-11-30 第 6 版，已废弃）含有 `PSV won met 0–4 bij Go Ahead Eagles` 与 `客场` 字样；本轮已核实该文件非 build 13 产品——核心 build 13 print PDF（SHA `fe1e5ad8…` 已验）第 1333 行为 `138. PSV 主场 4–0 战胜前进之鹰，以 32 分领跑。`，P8 SVG 键亦为 `主场`。旧串仅存于废弃转储，不列为缺陷；本版三产物中 `客场`/`0–4` 均为 0 命中。

## 9. TO-FILL / 已知项 — 均不阻定稿

- `TO-FILL`/`TODO`/`FIXME`/`XXX`/`TBD`：print、`.text.md`、SVG 均为 0 命中；简体字残留 0 命中（§6）。
- P4 TO-FILL 框（第 15 轮赛果、Thialf、阿布扎比 F1、Song van het Jaar 得主）：印刷中明确披露 `ter perse nog niet bekend`，框底有中文说明“截稿時上述比分尚未產生，待結果公布後補填”——属截稿前未发生赛事的正常披露。`ter perse` 全刊 ×6、`nog niet bekend` ×1。
- P1 前十名、P7 牛津年度词得主未点名：同上，诚实披露（牛津得主公布日在截稿之后，见 §3）。
- **ABSTRACT.txt 缺失**（fanout 遗留缺口）：本版目录无 ABSTRACT.txt；insert.py 要求每版有读者语 abstract，须由 fanout/协调员另行补，不在本校对范围。本轮未写 ABSTRACT.txt，仅记一笔。**此缺口阻 insert，不阻本轮校对结论**（校对对象为三产物本身；是否可入仓由协调员按 insert 门槛定）。

## 10. 非阻断观察（6 项，不阻定稿；均与定稿核心逐字相同，非本版新引入）

1. **"Babydoll" 拼写**：全刊统一写作 `Babydoll`（一词，print ×5），官方 Top 40 站写作 `Baby Doll`；Spotify 渲染为 `Babydoll`。内部一致，仅为拼写变体（核心 round1-build13 同样记录）。
2. **`.text.md` 与印刷版一处标点差异**：`.text.md` 写 `«de top 10»: de tien beste liedjes aller tijden.`，印刷版 P1 将 `«de top 10»` 与 `de tien beste liedjes aller tijden.` 分两行绘制、中间无冒号。两处各自正确，不影响含义、事实、答案或版式（核心 round1-build13 同样记录）。
3. **Spotify 28 Nov 子句仍未直接核实**：P3 `Op Spotify stond Babydoll op 28 november ook op nummer 1 — met Last Christmas op 4 en Mariah Carey op 5`。28 Nov 当日榜单快照不可检索；12 月 3 日当日榜为 Babydoll #1、Last Christmas #3、Mariah Carey #7（核心 round1-build13 实测），趋势一致，未证实亦未证伪。本句自 build 11 已存在，不属本次同步范围。
4. **F1 2026 积分（427/316）未独立复核**：见 §5 注。冠军归属句在 TO-FILL 框内、与“决赛结果未知”的披露并列；是否事后补填由协调员定，不阻本轮定稿。
5. **3voor12 Song van het Jaar 得主现已公布**（本轮核查时新事实，非缺陷）：音乐节 12 月 4 日晚已举行，得主为 IJSLAND（`TIJDSGEEST`，核心 round1-build13 §10.4 已记）。本期截稿 11 月 30 日在先，刊内 `ter perse nog niet bekend` 的披露在截稿时点正确；是否事后补填由协调员定，不阻本轮定稿。
6. **答案区个别注释放置空格与核心一致**：如 print `16. kerstmarkt — kerstmarkt =聖誕市集`、`94. verwerpt — verwerpen現在時：verwerpt`（`=`/`verwerpen` 后无空格），核心 print 同行逐字相同，属共享排版，非本版缺陷。

## 11. 结论

**定稿（零问题）。** Q36 五层全过、旧串零残留；F1/F2/F3 及抽查事实均经本轮独立新鲜来源重验证实；150 题键全序与核心一致（除简繁转换外）；全部机械门禁独立重跑全绿；8 卡逐张目检干净；keydiff [137, 138] 已裁定为预期简繁差；TO-FILL 0 处。唯一遗留缺口为 ABSTRACT.txt 缺失（fanout 遗留，见 §9），须补齐后方可 insert，不影响本轮校对结论。
