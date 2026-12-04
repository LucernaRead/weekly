# W50 de-en 第三轮校对报告（Round 3）

- 版次：2026-w50，刊期 2026-12-07–2026-12-13，VOL 7
- 版别：de-en（德语目标语 / 英语读者）
- 校对员：Round 3（独立完整一轮；由第十五任恢复协调员 2026-12-02 13:27 UTC 派出）
- 校对时间：2026-12-02（UTC 约 13:30–15:00）
- 核验范围：正文全文、150 题逐题重推、全部「星期 + 日期」配对、全部关键事实（多源 fresh 核实）、8 张卡面目检、全部标准门禁只读重跑、fix1/fix2/fix3/fix4 五层在位核查
- 任务边界：只读。未改任何源码/产物，未渲染，未取锁，未 commit/push，未跑 lint --write，未手改 index.json，未 import 任何 content*.py（源码只 grep/sed 读）。

## 结论：定稿

**本轮全量校对零问题。** Round 1 的全部阻塞项（K1、E1、E2、E3）与版级打磨项 S1、S2 均已修复并在源码 / SVG / print / web / text.md 五层在位；S3 按 KIT 记录有意跳过（见观察项 O2，属核心级改动，不在扩散范围）。150 题逐题重推全部一致，日期星期全部正确，关键事实多源核实全部确认（含本次新增的 E1/E3 事实），8 卡目检无溢出/遮挡/截断，全部机械门禁只读重跑全绿。

## 文件指纹（校对时版本，未改动；与 KIT §9 逐字一致）

- print PDF `Die-Lucerna-VOL7-de-en.pdf`：14,188,634 B，SHA-256 `f9f25dbb0a77c7e9b784a2131e60ad464256789928218ee3e32e99098c16428c`
- web PDF `Die-Lucerna-VOL7-de-en-web.pdf`：1,674,474 B，SHA-256 `2dfc366322f123fd77afcf6a7a95d15a5e8d698757e5088fdf11da1987389412`
- 文本导出 `2026-w50-de-en.text.md`：45,033 B，SHA-256 `812838c93940e3d3810f5733abbb79771954e6a0cd98fe721eaf265956b56ba1`
- `ABSTRACT.txt`：SHA-256 `e8ca80f585b2dd529ccd541a9f49a3523978a3beb1a5226fd26d8174b423c41c`（与 KIT §9 一致）
- 8 张 SVG SHA 与 KIT §9 逐个一致（p1 `2a745113…`、p2 `a9e550d3…`、p3 `4456d574…`、p4 `dc1952cc…`、p5 `5fc3a012…`、p6 `54d89a18…`、p7 `a5f48ff5…`、p8 `4316b816…`）
- 前提：de 家族同步核查（`hidden_files/w50/scratch-de-fix2-sync-check/DE-FIX2-SYNC-CHECK.md`）结论为本版 11/11 已同步；本轮在该前提上独立复核，本版五层证据见下表。

## fix1/fix2/fix3/fix4 五层在位核查

| 项 | 源码 | SVG | print PDF 文字层 | web PDF 文字层 | text.md |
|---|---|---|---|---|---|
| fix1 Donnerstag ×3 | `content12.py:169/:181/:241`（`Mittwoch, dem 10. Dezember` 0 处；`content12.py` 仅剩 1 处 Mittwoch 为 P1 快讯「Dienstag und Mittwoch, 8./9. Dezember」，正确） | p2 flat：「Donnerstag, dem 10. Dezember」「Kündigen bis Donnerstag, 10. Dezember」均在 | flat 模式 2× + 框内 1×；`Mittwoch, dem 10. Dezember` 0 | 与 print 逐字节一致 | Donnerstag 4×；`Mittwoch, dem 10. Dezember` 0 |
| E1 560,92 来源 | `content56.py:157` 新文在；`content7.py:121` 新引句在；旧串 `aus dem Entwurf ist falsch` / `Wer den Entwurf zitiert` 0 | p6/p7 flat：「Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062)」「Wer 560,92 zitiert, zitiert einen alten Stand.」均在 | 「Wer 560,92 zitiert」1×（flat 2×）；Beschlussempfehlung / Drucksache / 21/9062 各 1×（跨行切分，见注） | 与 print 一致 | Beschlussempfehlung 1×；Wer 560,92 zitiert 1× |
| E2 DFB-Pokal 时态 | `content34.py:151`「wird … gespielt」在；旧串 `wurde am 1. und 2. Dezember gespielt` 0 | p4 flat：「Das Achtelfinale wird am 1. und 2. Dezember gespielt」在 | flat 模式 1× | 与 print 一致 | 经 SVG flat 核实（导出栏间穿插，见注） |
| E3 Bundesrat 日期 | `content56.py:160`「befasst sich am Freitag, dem 18. Dezember … Zustimmung nicht nötig, nur Einspruch」在；旧串 `muss sich noch … befassen` 0 | p6 flat 全句在 | 「Freitag, dem 18. Dezember」1×；「befasst sich」1×；「18. Dezember」2×（另 1× 为手球半决赛） | 与 print 一致 | 「18. Dezember」2× |
| E3/Q91 键 | `content56.py:253–254` 键 A，注「the date is set」；题干选项 B「Ein Termin steht noch nicht fest」仍在（预期：题干未改，只改键） | p8 extract：91 → A | 「91. A」1×；P8 附录「91. A (the date is set)」 | 与 print 一致 | 「91. A (the date is set)」在 |
| E4 der Wurfpfeil | `content56.py:45` 词框「der Pfeil — the dart」；`:123` 练习注「Pfeil / the dart」；旧串 `Darts-Wurf` 0 | p5 flat：「der Pfeil」在 | 「der Pfeil — the dart」1× | 与 print 一致 | 「the dart」2×；P8 附录「75. Pfeil (the dart)」 |
| fix3 手球时态 | `content34.py:150`「Deutschland spielt am Freitag, dem 4. Dezember」在；`content34.py` 内 `spielte` 0 处（全文仅剩 Q118 选项 C 的 spielte，属干扰项） | p4 flat：「Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden」在 | 栏间穿插切分（「Deutschland spielt」与「am Freitag, dem 4. Dezember, gegen」分处两栏提取块，见注）；「spielt」14× | 与 print 一致 | 第 693–694 行两行接续，全句在 |
| fix4 框题字号 | `content56.py:35` 框题 24→23pt（源码层，sync 报告已核） | boxtitle 门禁 0 DEFECT | P5 卡面目检：框题「WRAPPED & DSCHUNGELCAMP」在框内 | — | — |

注：PDF 文字层（default / -layout）中若干长句整句计数为 0，是栏间穿插提取所致，非缺失——已用 flat 模式（去换行）与 SVG 文本顺序提取双重核实，全句各成分均在位；同一现象在 core-de 与 de 家族各版皆然（同步核查报告 §1 同注）。

## Round 1 问题复核（全部关闭）

- **K1（P2 星期错误 ×3）**：已修复。见上表 fix1 行；`date -d`（Europe/Berlin）2026-12-10 为 Donnerstag；同期 P3 电影、P5 周计划均写 Donnerstag，一致。
- **E1（P6：560,92 来源标签）**：已修复。见上表；事实复核见「事实新鲜核实」第 1 条（Drucksache 21/9062 原件 + 官方投票页）。
- **E2（P4：DFB-Pokal 时态）**：已修复。「wird … gespielt」与「alle acht Ergebnisse erscheinen in VOL.8」不再矛盾。
- **E3（P6：Bundesrat 表述）**：已修复。新措辞与核实一致：Bundesrat 下次全体会议为 2026-12-18（周五），该法为 Einspruchsgesetz、无需其同意；Q91 键 A。
- **S1（页脚单复数）**：已修复。8 页页脚均为「TEXT IN GERMAN　EXPLANATIONS IN ENGLISH」，与 P1 刊头副标一致（卡面 P1–P8 逐页目视确认）。
- **S2（P7 工具箱英译）**：已修复。「Es steht noch aus. = The result is still pending.」（P7 卡面确认）。
- **S3（60% KI-Tools 来源年份）**：未改，按 KIT 记录有意跳过——改动会触及冻结德语正文，属核心级改动，不在扩散同步范围。记为观察项 O2，非阻塞。

## 150 题逐题重推：全部一致，无出入

- P1 Q1–10、P2 Q11–28、P3 Q29–46、P4 Q47–64、P5 Q65–82、P6 Q83–100、P7 Q101–112、P8 Q113–150：逐题由正文重推，答案与 P8 答案附录逐项一致；题号连续 1–150 无缺重（text.md 茎干编号全覆盖；`p8.py extract` 150/150）。
- 抽查算式复算：63+3,80=66,80；3,80×12=45,60；13.12−2d=11.12；20.12−13.12=7d；49→58 +9、58→63 +5、63→66,80 +3,80；555,94−524,54=31,40；1,95 ct×3.500 kWh×1,19 ≈ 81 €/年。
- P8 范文 «Meine Woche im Advent» 机数恰为 100 词（text.md 区块逐词计数）。
- P7「Sätze der Woche」8 句与 P1–P6 原文逐字核对一致（含新句 7）；P7 Fehlerklinik 4 组纠错（Verbzweit、senken/sinken、der Advent、die Steuer ist）均正确。
- P6 C/D 组题干-答案映射已用 SVG 文本顺序核实，无重复题干：93 wurde / 94 ob / 95 sucht / 96 beginnt / 97 Haushalt / 98 Stromsteuer / 99 Mindestmaß / 100 Kilowattstunden；「Die ___ für Haushalte beträgt 2,05 Cent」全版仅出现一次（Q98）。
- 讲解层抽查：全部词汇注释、语法讲解、答案简析的英语译文逐项核对，无德语残留简析（附录中 3 处德语词为答案本身引用的德语词：Plural、zünde 1st person、Plural: drei Kerzen）；P7 工具箱、P6 图表说明、P8 每题一句简析均与正文一致。

## 全部「星期 + 日期」配对：全部正确

（`date -d`，Europe/Berlin）Sonntag 13.12、Freitag 27.11、Dienstag 8.12、Mittwoch 9.12、Donnerstag 10.12（P2 ×3、P3 电影、P5 周计划）、Freitag 11.12、Samstag 12.12、Freitag 4.12、Sonntag 6.12、Montag 30.11、Montag 21.12、Sonntag 20.12、Freitag 18.12（Bundesrat + 手球半决赛）、Adventssonntage 29.11/6.12/13.12/20.12、P5 周计划 Mo 07.12–So 13.12、P2「elf Tage」（13.12→24.12）、P8 下期预告 Sonntag 20.12 / Montag 21.12 均正确。2026-12-10 为 Donnerstag（fix1 依据）。

## 事实新鲜核实（多源，2026-12-02）

Round 1 已核实项（预算、电力税、德甲、欧冠、手球、飞镖、冬季两项、电影、Dschungelcamp、Wrapped 规律、Chanukka、学校假期、Deutschlandticket、搜索排名、DFB-Pokal 赛程）本轮未发现反证；以下为本次重点复核的新事实与新鲜进展：

1. **E1（Drucksache 21/9062）**：bundestag.de 原件（dserver.bundestag.de/btd/21/090/2109062.pdf）确为「Beschlussempfehlung des Haushaltsausschusses (8. Ausschuss)」；其中 §1 将 555 435 744 000 改为 560 916 860 000（即 560,92 Mrd.）；bundestag.de 官方投票页确认 2026-11-27 表决 555,94 Mrd.、316:260、无弃权、90 分钟终辩；另 drucksachlich.de 确认 Regierungsentwurf 原为 555,44 Mrd.、委员会建议将其提至 560,92 Mrd.——正文新措辞逐字准确。（注：一家次级来源 business-panorama.de 误写 317 票赞成；官方页与多家来源均为 316，本版 316 正确。）
2. **E3（Bundesrat 12-18）**：Bundesrat 下次全体会议定于 2026-12-18（deutsche-energien-partner.de 引 ZfK「spätestens am 18. Dezember」；pedram-dadgar.de「next plenary session is scheduled for 18 December 2026」；bundesrat.de 检索列出 688/26 Haushaltsbegleitgesetz 2027）。2026-12-18 为周五 ✓。该法为 Einspruchsgesetz（无需 Bundesrat 同意、可提异议）与正文「seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen」一致。
3. **飞镖世锦赛开幕时间**：PDC 官方（tv.pdc.tv）与 Alexandra Palace 官网确认：2026-12-11（周五）19:00 GMT = 20:00 MEZ 首场，Great Hall 首次启用，单场 >5.000 观众，卫冕冠军 Luke Littler 首战 Christian Kist，128 人、抽签 11-30 已定——正文与 P4 赛程表「Fr 11.12. 20.00 Darts-WM: Eröffnung」准确。
4. **Spotify Wrapped 2026（KIT §6 TO-FILL 第 4 项，现可填）**：已于 2026-12-02（周三）上线（consequence.net「available as of today, December 2nd」；gistmatrix/AP「released Wrapped 2026 on Wednesday, 2 December 2026」；ladbible 2026-12-02 13:00 GMT「has just dropped」）。本版「tippen viele auf Mittwoch, den 2. Dezember — ausdrücklich eine Prognose」的预测被证实；截稿时「Spotify hat bis jetzt kein Datum genannt」在截稿时点为真，措辞仍准确。属补填轮事项，非本轮问题。
5. **DFB-Pokal 16 强（KIT §6 TO-FILL 第 2 项，部分可填）**：12-01 四场已有赛果——Bayern 6–1 Hertha、Stuttgart 2–1 Dresden、Kiel 5–2 Köln、Darmstadt 2–1 Gladbach（dfb.de、sportradar 多源一致）；12-02 四场（Leverkusen–Leipzig、Kaiserslautern–Freiburg、Frankfurt–Dortmund、Bochum–Augsburg）今晚进行。本版「alle acht Ergebnisse erscheinen in VOL.8」仍为真；属补填轮事项，非本轮问题。

## 8 张卡面目检：无溢出、无遮挡、无截断

p1-front、p2-leben、p3-kultur、p4-sport、p5-jugend、p6-vertiefung、p7-sprache、p8-uebungen 逐张查看：文字无溢出边框、无重叠、无截断；图片与图注完整；页脚齐全。P4 正文跨栏断句（"…stehen noch aus — sie / erscheinen in VOL.8."）为正常栏间续接。P5 框题「WRAPPED & DSCHUNGELCAMP」在框内（fix4）。P6 E1/E3 段落、图表、数字框均在位。P7 新金句 7 与 Fehlerklinik 在位。P8 答案附录小字完整、范文 100 词在位。

## 门禁结果（只读重跑，2026-12-02；脚本 `scratch-de-en-round3/run_gates_round3.py`，日志 `gates-round3.log`）

| 门禁 | 结果 |
|---|---|
| freeze diff（core→edition） | rc=0；新增拉丁 323、新增 CJK 6（全为 U+3000 全角空格）；德语核心正文无改动 |
| p8 提取 | 150/150 |
| p8 对比 | **CLEAN**（missing=[]、extra=[]、keydiff=[]） |
| occlusion | 自检 OK，**0 flags** |
| spill_sweep | **0 SPILL**（74 OBSERVE） |
| boxtitle_check | **0 DEFECT**（28 框题 / 228 正文） |
| print/web 文字层 | 逐页一致（8/8），pdftotext 均为 46,158 B，完全一致（default 与 -layout 双模式） |
| P8 最小字号 | **9.75pt**（≥ SOP §1.1 下限 9.75pt） |
| sweep_text_overflow | **0 flags** |
| text.md 答案计数 | 150/150（含「150. offene Aufgabe」） |
| 三产物 SHA | 与 KIT §9 逐字一致（见「文件指纹」） |

## 观察项（非阻塞，不影响定稿判定）

### O1 — 练习栏目标题跨栏（版式观感，P2/P3）

P2「D DIE WÖRTER」、P3「B WÖRTER AUS DEM TEXT」「C LESEVERSTEHEN」「D SÄTZE BAUEN」的栏目标题落在上一栏底部，内容在下一栏。全部内容在位、无重叠，属系统性版式习惯；如改版式需动构建代码，不属本轮校对范围。

### O2 — S3（60% KI-Tools 来源年份）沿用 Round 1 结论

「Rund 60 Prozent der deutschen Weihnachtseinkäufer nutzen KI-Tools für die Geschenkesuche。」未注来源年份（Google/Ipsos 调查，2025 年圣诞季数据）。KIT 已记录：加来源会改冻结德语正文，属核心级改动，不在扩散同步范围。非阻塞，留待核心处理或下期。

### O3 — TO-FILL 进展（补填轮事项，非问题）

KIT §6 的 9 项中，截至 2026-12-02：Spotify Wrapped 已于 12-02 上线（预测证实）；DFB-Pokal 12-01 四场赛果已知（见上）、12-02 四场今晚进行；飞镖抽签已于 11-30 完成。其余（德甲第 12 轮、手球 12-04/06、Hochfilzen、Bundesrat 结果、读者来信、第 12 轮后积分榜）仍待赛果/时间。正文「Ergebnis steht bei Redaktionsschluss noch aus」/「stehen noch aus」披露均如实，措辞在截稿时点准确。

### O4 — P4 赛程表范围（非问题）

「DER SPIELPLAN」表最早条目为 12-06（手球德国–塞尔维亚），未列 12-04 德国–瑞典手球赛与 12-01–02 DFB-Pokal 八场——两项均在正文与表下注脚中覆盖。表以刊期周为范围，未声称全量；不构成缺失。

## 未做事项（按任务边界）

- 未改任何文件、未渲染、未取锁、未 commit/push、未跑 lint --write、未手改 index.json、未 import 任何 content*.py。
- 未核查 de 家族其他 10 版（以同步核查报告为准）；未核查 W50 入仓状态（`issues/` 下尚无 2026-w50，以同步核查报告为准）。
- 门禁与核查产物存于 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-en-round3/`（`run_gates_round3.py`、`gates-round3.log`、`gates-en-round3.json`、`freeze-diff-en.json`、`p8-extract-en.json`、`p8-compare-en.json`、`occlusion-en.json`、`print.txt`/`web.txt`/`print-layout.txt`/`web-layout.txt` 及其 `.flat.txt`、`svg-*.flat.txt`）。
