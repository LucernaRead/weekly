# WEEKLY-KIT — Die Lucerna · VOL.7 · 德语扩散版（W50，读者语：意大利语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：德语（de）。读者语：意大利语
（Italiano）。本版为 de 核心（`production/2026-w50/core-de/`，round3 零问题定稿，
填数前）的扩散版：德语正文一字不动（freeze diff + verify_de.py 见 §7），讲解层
（题目讲解、词汇注释、语法点、范文点评、读者园地说明等一切面向读者的解释文字）
按读者母语意大利语原生重写，非机翻、非德语讲解层搬运。构建者自查本，不是最终定稿——
最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif）。刊名 Die Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，协调员分配，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 de 核心构建代码。刊头副标为「TESTI IN TEDESCO　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 68 / B1 69 / B2 13。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：Multiple Choice 52 /
  Lückentext 55 / Satzbau 13 / Richtig oder falsch 8 / Wortpaare 12 / Dialog 5 /
  Umschreiben 4 / Schreiben 1（与核心一致）。
  范文 100 词（核心实测，扩散未动）。
- P8 答案最小字号：9.75 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1
  步骤 4 放行并记录；与核心同值）。
- 输出：print PDF `Die-Lucerna-VOL7-de-it.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `Die-Lucerna-VOL7-de-it-web.pdf`（`tools/webpdf.py`，文字层 46,657 字节，
  与 print PDF 文字层字节一致）；文本导出 `2026-w50-de-it.text.md`（SVG 导出，
  45,442 字节）；`ABSTRACT.txt`（意大利语读者版摘要，见 §9）。

## 2. 逐版内容

- P1 头版（A2）：「Drei Kerzen, drei Lichterfeste」。第三主日（周日 12-13）+ Luciafest +
  Chanukka 于周六 12-12 结束；2027 年联邦预算 555.94 亿欧元（316 票赞成 / 260 票反对）
  与电力税下调；本周词 «der Adventskranz»。插图：19 世纪纽伦堡圣诞市场石版画（见 §5）。
- P2 生活（A2）：Deutschlandticket 自 2027-01-01 起 66.80 欧元/月（原 63 欧元）；
  圣诞市场与礼物搜索（纽伦堡人均搜索最高）+ Rechnen 算术练习。
- P3 文化（A2→B1）：三光明节专题（Advent / Chanukka / Lucia）+ 纽伦堡 Christkindlesmarkt +
  电影「Der Kater mit Hut」（12-10 上映）。
- P4 体育（B1）：Bundesliga 第 13 轮（12-11–13，含 Hoffenheim–Bayern 周日 17:30）；
  女子手球欧锦赛（德国 F 组：瑞典 12-04、塞尔维亚 12-06 18:00、斯洛伐克 12-08）；
  欧冠第 6 轮（12-08–09）；冬季两项 Le Grand-Bornand；飞镖世锦赛（卫冕冠军 Luke Littler）。
- P5 青年（B1）：Spotify Wrapped（预测 12-02 周三，标注为预测非事实）；Dschungelcamp 2027
  第 20 季（18 集，史上最长；候选人一律标注未证实传闻）；礼物搜索 + Wochenplan（含周六
  12-12 与周日 12-13 两行）。
- P6 深读（B2）：2027 年预算深读（555.94 亿欧元；W49 草案数字 560.92 亿欧元已在本期正文
  中明确纠正为 Entwurf）+ Stromsteuer（2027 年降至 0.1 ct/kWh，仅限 2027 年）+
  Deutschlandticket 价格走势图（49 / 58 / 63 / 66.80）。
- P7 精讲（A2→B2）：A2 光之词场；B1 复合词；B2 传闻句式（sollen）；本周金句（见 §3）；
  易错诊所；读者园地（编辑部示例信 + 双语披露，无真实来信，承诺顺延 VOL.8）；
  下期预告（VOL.8）。
- P8 测评＋答案（38 题）：A 补全编年 8、B 常识 8、C 阅读 4、D 造句 4、E 翻译 4、
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句意大利语简析；范文
  «Meine Woche im Advent» 100 词。

**讲解层（本版特有）**：全部解释文字用意大利语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
简析与范文点评、读者园地披露。德语正文、标题、引文、金句一字不动。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致）

1. „Am Sonntag, dem 13. Dezember, ist der dritte Advent.“（P1）
2. „Drei Feste, ein Thema: Licht in der dunklen Jahreszeit.“（P3）
3. „Advent heißt Ankunft: Die Christen warten auf die Ankunft Jesu.“（P3）
4. „Ab 1. Januar 2027 kostet das Deutschlandticket 66,80 Euro im Monat — statt 63 Euro.“（P2）
5. „Warum teilen alle ihre Top-Songs?“（P5）
6. „Die besten zwei Teams jeder Gruppe erreichen die Hauptrunde in Kattowitz.“（P4）
7. „Wer 560,92 zitiert, zitiert einen alten Stand.“（P6；同步刷新后，见「同步刷新」节）
8. „Die Politik rechnet, die Märkte leuchten: Der Dezember kann beides.“（P6）

## 4. 趋势 / 事实来源（与核心一致）

- 趋势池：`goals/lucernaread-social-media-operations/hidden_files/w50/trends/de.md`
  （T1…T15、拟定 8 版结构、图片线索、红线过滤）。
- 日期 / 星期全部用 `date`（Europe/Berlin）核实：第三主日 12-13 周日；Chanukka
  5787 年 12-04 日落开始、12-12 周六结束；Luciafest 每年 12-13（2026 年为周日）。
- 事实核对要点：预算 2026-11-27 表决通过，555.94 亿欧元，316:260，无弃权，
  两名 CDU 议员投反对票，比 2026 年多 31.40 亿欧元；电力税 2027 年从 20.50 欧元/MWh
  降至 1 欧元/MWh（欧盟最低），家庭 2.05→0.1 ct/kWh，仅限 2027 年；Deutschlandticket
  49（2023-05）→ 58（2025-01）→ 63（2026-01）→ 66.80（2027-01）；Bundesliga 第 13 轮
  全部赛程与时间（见 §2 P4）；手球欧锦赛德国–塞尔维亚开球 18:00（核心 round1 已核
  实冲突并解决，见核心 KIT §7 V1）；DFB-Pokal 16 强 12-01–02 八场；冬季两项
  Le Grand-Bornand 12-10–13；飞镖世锦赛 12-11 开幕，卫冕冠军 Luke Littler，至少
  九名德国选手（纪录）；Spotify Wrapped 截至 11-30 未确认日期，12-02 周三为预测；
  Dschungelcamp 2027 年 1 月第 20 季，18 集，候选人全部未证实。
- W49 承诺兑现：第三主日 12-13 ✓（头条 P1、P2、P3）；预算表决结果 ✓（P1、P6，
  555.94 亿欧元，W49 草案数字已纠正）；手球欧锦赛继续 ✓（P4、P5 Wochenplan）。
- 红线：不碰国际政治；德国国内政治可以。

## 5. 图片（只用明确 PD/CC0，逐张核许可；与核心一致）

| 版 | 图片 | 许可 / 署名 |
|---|---|---|
| P1 | `assets/christmarkt.jpg`（1153×819）——19 世纪纽伦堡圣诞市场石版画 | PD（Commons API：LicenseShortName "Public domain"）；无名作者 |
| P3 | `assets/chanukkia.jpg`（1280×1708）——Pietro Borrani 都灵银质 Chanukkia，约 1830 年 | CC0（Commons API：LicenseShortName "CC0"） |
| P4 | `assets/kopfball.jpg`——DVIDS，美军足球锦标赛，Destin，Florida，2010 年 | PD |
| P5 | `assets/christkind.jpg`——Richard Ernst Kepler《Im Lande des Christkinds》，降临节日历 1903 年 | PD |
| P7 | `assets/lesesaal.jpg`——Carol M. Highsmith，国会图书馆主阅览室 | PD |
| P8 | `assets/fussball1905.jpg`——无名摄影师，瑞士对法国，1905 年 | PD |
| 顶栏 | `assets/lucerna-moth.svg` | 复用 W49 |

- 完整署名见 `assets/CREDITS.md`（核心目录）；每图配德语图说 + 小字出处（目标语原文，
  冻结正文）。
- 本期未用：`nikolaus.jpg`、`weihnachtsmarkt1930.jpg`、`fussball.jpg` 留在 `assets/`
  内未放置（见核心 KIT §4）。

## 6. TO-FILL（待补填清单）与填数流程（与核心一致，原样保留）

建版时（2026-11-30）以下结果尚不存在，全部留明确槽位，正文只写赛程/预告 +
「Ergebnis steht bei Redaktionsschluss noch aus」披露句，绝不编造赛果。
**源码与 SVG 内无字面 `TO-FILL` 字样**（核心 SVG 与本版 SVG `grep -o TO-FILL`
计数均为 0；文本导出同为 0）——de 核心的 9 项为 KIT 级占位（核心 KIT §8），
填数轮统一更新：

1. Bundesliga MD12 赛果（12-04–06 踢完）+ 新积分表（P4 表格标注为第 11 轮后）。
2. DFB-Pokal 16 强赛果（12-01–02）。
3. 手球欧锦赛赛果（德国–瑞典 12-04、德国–塞尔维亚 12-06）。
4. Spotify Wrapped：12-02 是否出现？只印已确认状态（预测已标注）。
5. 飞镖世锦赛抽签（11-30）+ 德国选手首轮对阵。
6. 冬季两项 Hochfilzen 赛果（12-04–06）。
7. Bundesrat 对 Haushaltsbegleitgesetz 2027 的日期/结果（核查来源中未找到）。
8. 真实读者来信（如有；否则编辑部示例 + 披露再续）。
9. MD12 后的 Bundesliga 积分表（P4 表格用 MD11 后数据）。

填数流程：填数人在对应 `content*.py` 的槽位填入数字/结果（保留「临时/正式」
标注与来源），重跑 `run.py`＋`render.py`，复跑 §7 全部门禁（freeze、p8 compare、
occlusion 0 标记、print/web 文字一致、P8 字号），确认无残留占位后再交独立校对。

## 同步刷新（2026-12-01，core-de round7 定稿后，de-sync-A）

核心改动（core-de FIX1–FIX4，`production/2026-w50/core-de/FIX1–FIX4-LOG.md`）逐版落地：

- fix1：三处「Mittwoch, dem 10. Dezember」→「Donnerstag, dem 10. Dezember」
  （P2 正文、P2 框「Kündigen bis …!」、P2 Achtung 段）；2026-12-10 为周四。
- fix2 E1：P6 560,92 句重写（非 Regierungsentwurf；为 Haushaltsausschuss
  Beschlussempfehlung，Drucksache 21/9062；已表决 555,94 Mrd.）；P7 金句 7 改为
  „Wer 560,92 zitiert, zitiert einen alten Stand.“，意大利语 gloss「560,92 non è
  la decisione.」。E2：P4 DFB-Pokal „wird … gespielt"。E3：P6 Bundesrat「befasst
  sich am Freitag, dem 18. Dezember … Zustimmung nicht nötig, nur Einspruch」+
  Q91 键 A、注「la data è fissata」。E4：P5「der Pfeil — la freccetta」（Q75 答案注同步）。
- fix3：P4 手球句「Deutschland spielt am Freitag」。
- fix4：P5 框题「WRAPPED & DSCHUNGELCAMP」24→23pt。
- 方式：手术式精确字符串替换（`scratch-de-sync-A/apply_sync_A.py`，新冻结句
  直接读核心原文防抄错，断言每处旧串恰出现一次），未重跑 `apply_fanout_de.py`；
  共享映射 `scratch-de-fanout-A/translations.json` + `supplement_de.json` 同步更新。
  本版无额外 round1 修复。

门禁（2026-12-01 22:59–23:00 UTC，`scratch-de-sync-A/it-render-driver.log`）：

- `run.py`：TOTAL 150，0 FLOW OVERFLOW / HEAD TOO WIDE（`it-run.log`）。
- `render.py`：22:59:49 rc=0；print PDF 14,188,975 字节；
  `webpdf.py` rc=0，web PDF 1,674,815 字节，文字层 46,663 字节。
- freeze diff rc=0；新增拉丁 334（fanout-A 为 332）；无冻结德语差分。
- p8 extract 150/150；p8 compare **CLEAN**（missing=[]、extra=[]、keydiff=[]）。
- occlusion 0 flags（自检 OK）；boxtitle 0 DEFECT（28 框题 / 230 正文）；
  spill_sweep 0 SPILL（73 OBSERVE）；sweep_text_overflow 0 flags。
- print/web PDF `pdftotext` 字节一致（46,663 字节）；P8 答案最小字号 9.75 pt。
- 文本导出：`extract_text_de.py` 重导，45,448 字节；"91. A (la data è fissata)"
  与 "75. Pfeil (la freccetta)" 均在答案附录。

## 收尾核验（de-sync-A closeout，2026-12-01 UTC，`scratch-de-sync-A/SYNC-LOG.md`）

- 内容核验（源码级 grep，逐项对核心 fix4 原文）：fix1 Donnerstag ×3（:169/:181/:241）、
  E1 :157 + P7 引句 :121、E2 :151、E3 :160 + Q91 键 A（:253，"la data è fissata"）、
  E4 Pfeil gloss :45/:123（"la freccetta"）、fix3 手球 "spielt" :150、fix4 框题 23pt :35——
  全部逐字一致；旧串 0 残留（仅剩的 "Mittwoch" 是 :134 欧冠句，核心同文）。
  .text.md 含全部同步句与 "91. A (la data è fissata)"；P7 八条 gloss 全为意大利语。
  一处同步前已存在的 fan-out 措辞差异已记入 SYNC-LOG 未改事项 3（手球句尾
  "die Ergebnisse stehen noch aus" vs 核心 "die Ergebnisse erscheinen in VOL.8"），
  请协调员裁定。
- 独立重跑全部门禁（`run_gates_closeout_A.py`，`gates-closeout-A.log`）：
  freeze baseline **8/8**（副本重建 8 SVG 与出品逐字节一致；此前 KIT 未记此项）；
  其余门禁复核与「同步刷新」节数值一致。旧版 `gates-it.json`（16:48，旧渲染值）
  已被本次重跑覆盖为 23:00 渲染值。
- 修完不等于定稿，round2 由协调员另派。

## 7. 构建命令与门禁输出（2026-12-01，同步刷新后终值）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-de-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL7-de-it-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-de/svg --edition-svg production/2026-w50/2026-w50-de-it/svg
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-de-it/svg/p8-uebungen.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-de/svg/p8-uebungen.svg --edition-p8 production/2026-w50/2026-w50-de-it/svg/p8-uebungen.svg --total 150
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-de-it --core-svg production/2026-w50/2026-w50-de-it/svg --out <scratch>/freeze-baseline-A-it
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-de-it/svg --json <scratch>/occlusion-it.json
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38（`it-run.log`；F1 修复后 P2-ex 止于 2285/2560，原 2245）。
- `freeze.py baseline`：**8/8 SVGs byte-identical**（副本重建，shipped SVG 完整性复核未变；
  `freeze-baseline-A-it.log`，收尾核验新增）。
- `render.py`：print PDF 14,188,975 字节；web PDF 1,674,815 字节，文字层 46,663 字节。
  渲染锁 `render_sync_A.sh`（noclobber 原子取锁、读回验 token、释放前验 token）：
  同步重渲 22:59:49–23:00:12，rc=0。（fanout-A 旧值：print 14,188,593、web 1,674,427、
  文字层 46,544；F1 修复重渲 02:38:06–02:38:45 亦 rc=0。）
- `verify_de.py`（源码级审计，`scratch-de-fanout-A/verify_de.py`）：**problems 0**、
  map keys never applied 0；未译注释 44 条均为 pt 惯例数据/词形项（日期/数字/时刻/
  算式/单一名词/动词变位/复合词拆分/德语引文），留德语是已裁定惯例。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 334 条（同步刷新后；
  fanout-A 为 332 条），新增 CJK 字符 6 个，全部为 U+3000 全角空格分隔符（P1 3 个、
  P8 3 个，与 es-de 前例同类）；德语正文冻结（verify_de.py 冻结角色逐字相同为
  更强核查）。
- `p8.py extract`：150/150。`p8.py compare`：**CLEAN**（missing=[]、extra=[]、
  keydiff=[]）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  同步刷新后 **0 flags**（F1 旧事见 §8）。
- print/web PDF `pdftotext` 字节一致（46,663 字节），文字层相同。
- P8 答案最小字号 9.75 pt（PyMuPDF 实测，答案区最小 span；≥ SOP §1.1 下限 9.75 pt，
  与核心同值）。
- `sweep_text_overflow_de.py`：**0 flags**（右缘 >1890 或 y>2690）。
- 文本导出：`extract_text_de.py`（SVG 导出）45,448 字节（同步刷新后；fanout-A 为 45,332 字节）；Answers 附录 150/150；
  图片说明 3 条（DVIDS / Highsmith / 1905 足球照）；TO-FILL 字面 0 处（与核心一致，见 §6）。
- P8 简析逐条核对（pt-zh 漏译教训）：Answers 附录 159 条括号简析逐条扫描，
  无德语残留简析。
- Q75 核对：题干为名词词汇项 "Pfeil"，答案注 "(la freccetta)"（核心 "der Wurfpfeil"，同步刷新后），
  无不定式成分，不存在题干/答案注不定式不一致。
- 数字框冻结裁定：P6 数字框（recap 数字框）是冻结正文，三行一律留德语原文，
  绝不翻译（verify_de.py 冻结角色逐字相同已覆盖）。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：上一任 de-fanout-A（attempt 4）已建好 4 版源码（`apply_fanout_de.py`，
  AST 位置精确替换；translations.json 133+ 条目 + supplement_de.json 19 条补译），
  本轮接续员未重做已核实工作：复跑 verify_de.py 四版全绿（problems 0），复用
  8 SVG（run.py 已跑，TOTAL 150），只续做渲染 + 导出 + 门禁 + KIT。
- **F1（真缺陷，已修）——P2 RECHNEN 分隔线压穿正文末行「Besucherzahlen.」**：
  首渲门禁 occlusion 1 flag（LINEX，p2-leben.svg：分隔线 box [87.0, 1506.6, 1863.0, 1508.6]
  穿过 "Besucherzahlen." 墨迹带 [88.0, 1503.2, 268.2, 1520.9]）；裁图目检确认线穿字
  中部，属实。根因：`content12.py` 的 RECHNEN 分隔线 y 只按 col-3 box4 末端算
  （`dy = sy3 + sh + 26`，线在 `dy - 12`）；意语版 box4 止于 1493.6（意语 UND SIE?
  文本较短），线落到 1507.6，而冻结德语正文末行基线在 1520.66（墨迹顶 1503.2）——
  线正好穿过该行；en/fr/es 三版 box4 止于 1524.13/1554.66/1524.13，线落在其下，
  侥幸未撞（核心 0 flags 同理）。修复（仅本版 `content12.py`）：
  `dy = max(sy3 + sh, f.y) + 26`（同时低于 box4 与 P2-feature flow 末端 1534）；
  重跑 run.py：仅 p2-leben.svg 变化（其余 7 张 SVG SHA 不变），TOTAL 150，
  P2-ex 止于 2285/2560，无溢出；重渲染 02:38:06–02:38:45 rc=0；复跑全部
  门禁：occlusion 0 flags，裁图复检「Besucherzahlen.」已干净、线在其下；
  print/web 文字一致 46,544 字节，P8 9.75 pt，sweep 0 flags。
  注意：同一公式在核心与 en/fr/es 三版中同样存在，但三版门禁全绿、未触发，
  本轮不动它们（不碰已定稿成品）；协调员如需统一修公式，属跨版事项。
- 8 卡目检：待独立校对轮；本轮门禁（occlusion 0 flags + sweep 0 flags + P8 字号
  9.75 pt + print/web 文字一致）已过，卡片文件齐全（见 §9）；P2 修复处已裁图目检。
- 同步刷新：见「同步刷新」节；同步重渲 it 22:59:49–23:00:12 rc=0，锁已释放。
  收尾核验见「收尾核验」节；未跑 insert.py、未 commit、未 push、未发 Discord。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。

## 9. 最终文件（2026-12-02 13:56 fix1 重渲后实测值）

- `Die-Lucerna-VOL7-de-it.pdf`（print）：14,188,966 字节，SHA-256 b577dfaa59a2a67d802020823f400d8fb53e9a2ccf75b951116e7fe0ebc4d226
- `Die-Lucerna-VOL7-de-it-web.pdf`（web）：1,674,813 字节，SHA-256 b7d3bfe42153f4898aef0a8e84fe0860703986cb1d3f852ebe015191d7869c59
- `2026-w50-de-it.text.md`：45,442 字节，SHA-256 6c110896fbaaced0534f11162b8cfbb1a30af4cbfb2b4f10bb4b2b24fa3c0d70
- `ABSTRACT.txt`：一行，意大利语读者版摘要，无 ASCII 双引号，SHA-256 a940d3ea60ed8f8f9302f4b26b14b17ada94534f1fda7e0423c8c07707350e72。
- 8 张 `cards/*.png`（1950×2700）：p1-front.png 1,508,813；p2-leben.png 833,231；
  p3-kultur.png 941,811；p4-sport.png 1,245,999；p5-jugend.png 1,060,431；
  p6-vertiefung.png 890,857；p7-sprache.png 821,884；p8-uebungen.png 1,217,299。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-front.svg: 10e3b87d900a4b12ceb30967b150f193a3a7962eaf5ecdefee49406fbd230d22
- p2-leben.svg: 1b802e04e43df274612829b892461e7414cd43c682c4069aeeca3e89b76dda54
- p3-kultur.svg: d0623d4b9f3158a9988e9463da20725925dccc3e1e2d22fd5a03c2a3ed3e2bfd
- p4-sport.svg: 18285879618cc8f28e228cffd732c25ae69141203e1d6a86f7cb57079a4823a6
- p5-jugend.svg: fd107fb352ea09555348a0c0d80398f67e4a1dc60815657b147ee98105fb6b85
- p6-vertiefung.svg: f77717947a152154e78bec9bf8f058a3743f80c637db8a012b5fd258b43013df
- p7-sprache.svg: 5889d69f7222626dcb528b21958a4bdeb7833362d9ef48a2b67fcbb7b062634d
- p8-uebungen.svg: e2d88f88591c3087f0314ad534934aaa30492c763f9a433be0becd1f335108b2
- 本 KIT、`FIX1-LOG.md`、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-de-it/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-it-fix1-closeout/`
  （fix1 收尾全部门禁重跑：`gates-fix1-closeout-run.log`、`gates-fix1.log`、`gates-it.json`、
  `freeze-baseline-fix1-it.log`、`freeze-diff-fix1-it.log`、`p8-extract-fix1-it.log`、
  `p8-compare-fix1-it.log`、`occlusion-fix1-it.log`、`boxtitle-fix1-it.log`、
  `spill-fix1-it.log`、`textmd-fix1-it.txt`；五层核查 `five_layer_check.py`；
  渲染日志在 `scratch-de-it-fix1/it-render.log`，print 13:54:42 / web 13:56:15 rc=0）。
  同步刷新门禁日志在 `scratch-de-sync-A/`（`it-render.log`、`it-render-driver.log`、`gates-it.json`、
  `freeze-diff-it.json`、`p8-extract-it.json`、`p8-compare-it.json`、
  `occlusion-it.json`、`boxtitle-it-closeout.log`、`spill-it-closeout.log`、
  `freeze-baseline-A-it.log`、`gates-closeout-A.log`、`textmd-it.txt`、
  `SYNC-LOG.md`）。
  旧版门禁日志在 `scratch-de-fanout-A/`（`it-render.log`、`gates-it.json`、
  `freeze-diff-it.json`、`p8-extract-it.json`、`p8-compare-it.json`、
  `occlusion-it.json`、`it-p2-linex-crop.png`（缺陷原图）、
  `it-p2-linex-fixed.png`（修复后裁图）、`progress-A.md`）。
