# WEEKLY-KIT — Die Lucerna · VOL.7 · 德语扩散版（W50，读者语：法语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：德语（de）。读者语：法语
（Français）。本版为 de 核心（`production/2026-w50/core-de/`，round3 零问题定稿，
填数前）的扩散版：德语正文一字不动（freeze diff + verify_de.py 见 §7），讲解层
（题目讲解、词汇注释、语法点、范文点评、读者园地说明等一切面向读者的解释文字）
按读者母语法语原生重写，非机翻、非德语讲解层搬运。构建者自查本，不是最终定稿——
最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif）。刊名 Die Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，协调员分配，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 de 核心构建代码。刊头副标为「TEXTES EN ALLEMAND　EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES LECTEURS FRANCOPHONES」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 68 / B1 69 / B2 13。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：Multiple Choice 52 /
  Lückentext 55 / Satzbau 13 / Richtig oder falsch 8 / Wortpaare 12 / Dialog 5 /
  Umschreiben 4 / Schreiben 1（与核心一致）。
  范文 100 词（核心实测，扩散未动）。
- P8 答案最小字号：9.75 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1
  步骤 4 放行并记录；与核心同值）。
- 输出：print PDF `Die-Lucerna-VOL7-de-fr.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `Die-Lucerna-VOL7-de-fr-web.pdf`（`tools/webpdf.py`，文字层 47,083 字节，
  与 print PDF 文字层字节一致）；文本导出 `2026-w50-de-fr.text.md`（SVG 导出，
  45,913 字节）；`ABSTRACT.txt`（法语读者版摘要，见 §9）。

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
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句法语简析；范文
  «Meine Woche im Advent» 100 词。

**讲解层（本版特有）**：全部解释文字用法语原生重写，包括 P1 桥接 gloss、每版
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
  „Wer 560,92 zitiert, zitiert einen alten Stand.“，法语 gloss「560,92 n'est pas
  la décision.」。E2：P4 DFB-Pokal „wird … gespielt"。E3：P6 Bundesrat「befasst
  sich am Freitag, dem 18. Dezember … Zustimmung nicht nötig, nur Einspruch」+
  Q91 键 A、注「la date est fixée」。E4：P5「der Pfeil — la fléchette」（Q75 答案注同步）。
- fix3：P4 手球句「Deutschland spielt am Freitag」。
- fix4：P5 框题「WRAPPED & DSCHUNGELCAMP」24→23pt。
- 本版 round1 版级问题一并修复：F2（round1）P1 横幅「TROISIÈME AVENT」→
  「TROISIÈME DIMANCHE DE L'AVENT」（+14 字符；spacing 5→3，27pt 全词保留，
  实测跨度 151..1799，未超 1862 右缘）；F3（round1）工具箱「die Kerze =
  une lumière en cire」→「die Kerze = la bougie」。
- 方式：手术式精确字符串替换（`scratch-de-sync-A/apply_sync_A.py`，新冻结句
  直接读核心原文防抄错，断言每处旧串恰出现一次），未重跑 `apply_fanout_de.py`；
  共享映射 `scratch-de-fanout-A/translations.json` + `supplement_de.json` 同步更新。

门禁（2026-12-01 22:46–22:47 UTC，`scratch-de-sync-A/gates-fr-final.log`）：

- `run.py`：TOTAL 150，0 FLOW OVERFLOW / HEAD TOO WIDE（`fr-run.log`）。
- `render.py`：22:46:03 取锁，22:46:56 rc=0；print PDF 14,193,352 字节；
  `webpdf.py` rc=0，web PDF 1,679,212 字节，文字层 47,206 字节。
- freeze diff rc=0；新增拉丁 342（fanout-A 为 343）；无冻结德语差分。
- p8 extract 150/150；p8 compare **CLEAN**（missing=[]、extra=[]、keydiff=[]）。
- occlusion 0 flags（自检 OK）；boxtitle 0 DEFECT（28 框题 / 238 正文）；
  spill_sweep 0 SPILL（82 OBSERVE）；sweep_text_overflow 0 flags。
- print/web PDF `pdftotext` 字节一致（47,206 字节）；P8 答案最小字号 9.75 pt。
- PDF 文字层核验：Donnerstag ×4（P2 三处同步句 + P3 Kino「Am Donnerstag,
  dem 10. Dezember」）、„Mittwoch, dem 10. Dezember" 0 处；「wird am 1. und 2.
  Dezember gespielt」「der Pfeil — la fléchette」「560,92 n'est pas la décision」
  「91. A (la date est fixée)」「75. Pfeil (la fléchette)」均在；「Deutschland
  spielt am Freitag」「befasst sich am Freitag, dem 18. Dezember」
  「Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062)」在 .text.md
  （SVG 导出）中逐句确认，PDF 列间提取中分行。
- 文本导出：`extract_text_de.py` 重导，46,031 字节。

## 收尾核验（de-sync-A closeout，2026-12-01 UTC，`scratch-de-sync-A/SYNC-LOG.md`）

- 内容核验（源码级 grep，逐项对核心 fix4 原文）：fix1 Donnerstag ×3（:169/:181/:241）、
  E1 :157 + P7 引句 :121、E2 :151、E3 :160 + Q91 键 A（:253，"la date est fixée"）、
  E4 Pfeil gloss :45/:123（"la fléchette"）、fix3 手球 "spielt" :150、fix4 框题 23pt :35——
  全部逐字一致；旧串 0 残留（仅剩的 "Mittwoch" 是 :134 欧冠句，核心同文）。
  .text.md 含全部同步句与 "91. A (la date est fixée)"；P7 八条 gloss 全为法语。
- 独立重跑全部门禁（`run_gates_closeout_A.py`，`gates-closeout-A.log`）：
  freeze baseline **8/8**（副本重建 8 SVG 与出品逐字节一致；此前 KIT 未记此项）；
  freeze diff rc=0（added Latin 342、CJK 6，均为 U+3000）；p8 extract 150/150；
  p8 compare **CLEAN**；occlusion 0 flags；boxtitle 0 DEFECT（28/238）；
  spill 0 SPILL（82 OBSERVE）；sweep 0 flags；print/web 文字层逐页一致（47,206 字节）；
  P8 最小字号 9.75 pt。重跑值与「同步刷新」节一致。
- 修完不等于定稿，round2 由协调员另派。

## 7. 构建命令与门禁输出（2026-12-01）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-de-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL7-de-fr-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-de/svg --edition-svg production/2026-w50/2026-w50-de-fr/svg
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-de-fr/svg/p8-uebungen.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-de/svg/p8-uebungen.svg --edition-p8 production/2026-w50/2026-w50-de-fr/svg/p8-uebungen.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-de-fr/svg --json <scratch>/occlusion-fr.json
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38（`fr-run.log`）。
- `render.py`：print PDF 14,193,352 字节；web PDF 1,679,212 字节，文字层 47,206 字节。
  渲染锁 `render_sync_A.sh`（noclobber 原子取锁、读回验 token、释放前验 token）：
  22:46:03 取锁成功，22:47:31 完成释放，rc=0。（同步刷新后数值；fanout-A 旧值：
  print 14,192,922、web 1,678,774、文字层 47,083。）
- `verify_de.py`（源码级审计，`scratch-de-fanout-A/verify_de.py`）：**problems 0**、
  map keys never applied 0；未译注释 44 条均为 pt 惯例数据/词形项（日期/数字/时刻/
  算式/单一名词/动词变位/复合词拆分/德语引文），留德语是已裁定惯例。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 342 条（同步刷新后；
  fanout-A 为 343 条），新增 CJK 字符 6 个，全部为 U+3000 全角空格分隔符（P1 3 个、
  P8 3 个，与 es-de 前例同类）；德语正文冻结（verify_de.py 冻结角色逐字相同为
  更强核查）。
- `p8.py extract`：150/150。`p8.py compare`：**CLEAN**（missing=[]、extra=[]、
  keydiff=[]）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- print/web PDF `pdftotext` 字节一致（47,206 字节），文字层相同。
- P8 答案最小字号 9.75 pt（PyMuPDF 实测，答案区最小 span；≥ SOP §1.1 下限 9.75 pt，
  与核心同值）。
- `sweep_text_overflow_de.py`：**0 flags**（右缘 >1890 或 y>2690）。
- 文本导出：`extract_text_de.py`（SVG 导出）46,031 字节（同步刷新后；fanout-A 为 45,913 字节）；Answers 附录 150/150；
  图片说明 3 条（DVIDS / Highsmith / 1905 足球照）；TO-FILL 字面 0 处（与核心一致，见 §6）。
- P8 简析逐条核对（pt-zh 漏译教训）：Answers 附录 157 条括号简析逐条扫描，
  无德语残留简析。
- Q75 核对：题干为名词词汇项 "Pfeil"，答案注 "(la fléchette)"（核心 "der Wurfpfeil"，同步刷新后），
  无不定式成分，不存在题干/答案注不定式不一致。
- 数字框冻结裁定：P6 数字框（recap 数字框）是冻结正文，三行一律留德语原文，
  绝不翻译（verify_de.py 冻结角色逐字相同已覆盖）。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：上一任 de-fanout-A（attempt 4）已建好 4 版源码（`apply_fanout_de.py`，
  AST 位置精确替换；translations.json 133+ 条目 + supplement_de.json 19 条补译），
  本轮接续员未重做已核实工作：复跑 verify_de.py 四版全绿（problems 0），复用
  8 SVG（run.py 已跑，TOTAL 150），只续做渲染 + 导出 + 门禁 + KIT。
- 渲染：fr 02:21:02–02:21:49，串行取锁，rc=0（等锁约 13 分钟，es-sync-C → fr-fanout-B2 →
  de-fanout-C 轮转后取锁成功，未超时）。
- 同步渲染：fr 22:14:37 起等锁，两轮共等约 31 分钟（首轮 20 分钟 cap 超时；次轮
  22:46:03 取锁成功），22:47:31 完成释放，rc=0（fr-ja → fr-ko → de-sync-C →
  ru-fanout-B → fr-nl → fr-ru → de-sync-B 轮转）。
- 8 卡目检（同步刷新后，2026-12-01 22:50 UTC，构建者自查）：8/8 逐卡看过（版式/
  图片/溢出），零问题。P1 新横幅「TROISIÈME DIMANCHE DE L'AVENT」完整无溢出；
  P2 三处 Donnerstag；P4「spielt」「wird … gespielt」；P5 框题在框内、la fléchette；
  P6 E1/E3/Q91 A；P7 新金句；P8 答案附录 91.A/75. 均落地。
- 同步刷新：见「同步刷新」节；未跑 insert.py、未 commit、未 push、未发 Discord。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。

## 9. 最终文件（2026-12-01 22:47 渲染后实测值，同步刷新后）

- `Die-Lucerna-VOL7-de-fr.pdf`（print）：14,193,352 字节，SHA-256 f1bdc413144a4ae162b19f45b0fdf0c483dccb1a2aae039d803ea1eff672df22
- `Die-Lucerna-VOL7-de-fr-web.pdf`（web）：1,679,212 字节，SHA-256 59384af4cb82ff662edd0ed357d6f765da9a4a92226b58c236e984b41bf70245
- `2026-w50-de-fr.text.md`：46,031 字节，SHA-256 ed1104e4c01c92f80f1970660479453454625dddb4bb7bb78a5409524994e88d
- `ABSTRACT.txt`：一行，法语读者版摘要，无 ASCII 双引号，SHA-256 02a3036e1029696a74280069ea80233c646c76c0899e0aa1d76344cf5b6763fb。
- 8 张 `cards/*.png`（1950×2700）：p1-front.png 1,509,319；p2-leben.png 851,959；
  p3-kultur.png 958,595；p4-sport.png 1,251,802；p5-jugend.png 1,074,617；
  p6-vertiefung.png 898,381；p7-sprache.png 831,351；p8-uebungen.png 1,211,649。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-front.svg: 045e600fb465d3d09eb35f42e381d1d4101a7164390abf2ffa7fcba1ec0f08d2
- p2-leben.svg: bf2503f39f5e4960e0681c761cec587b2056fe7ba1c383a3b42e0bdff9205053
- p3-kultur.svg: 68448d9bcf8698d8a33b255977c546b254424b7798bb589c2286782b70ab6430
- p4-sport.svg: 0f18b1ef69e44d999ef49e8db1cab8d2b903d8f1ee535fcba13ac8d582cced03
- p5-jugend.svg: 0388cdb97df6c2c5eb4ae8bbd313b55abd46001aca78d0eb7b0d13fba3da1723
- p6-vertiefung.svg: 53f6b3160a795f4eb539e2367984690ae31abe6182982c1aa66c000a437456d7
- p7-sprache.svg: 3cd9a1954428eec89d5c5ad0263bf78a99b2d8df39ba9da4b28336a3636494d5
- p8-uebungen.svg: f89f16f9332a90f82d34762cef5f89be2a569c3e95ce57731b00933b54b8cf40
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-de-fr/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-sync-A/`
  （`fr-render.log`、`gates-fr-final.log`、`gates-fr.json`、`freeze-diff-fr.json`、
  `p8-extract-fr.json`、`p8-compare-fr.json`、`occlusion-fr.json`、`boxtitle-fr.log`、
  `spill-fr.log`、`fr-run.log`；收尾重跑：`run_gates_closeout_A.py`、
  `freeze-baseline-A-fr.log`、`boxtitle-fr-closeout.log`、`spill-fr-closeout.log`、
  `gates-closeout-A.log`、`textmd-fr.txt`、`SYNC-LOG.md`）。
  旧版门禁日志在 `scratch-de-fanout-A/`（`fr-render.log`、`gates-fr.json`、
  `freeze-diff-fr.json`、`p8-extract-fr.json`、`p8-compare-fr.json`、`occlusion-fr.json`、
  `progress-A.md`）。
