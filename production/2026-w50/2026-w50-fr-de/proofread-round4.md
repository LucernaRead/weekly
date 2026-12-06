# 独立校对报告 · 第 4 轮（fix5 同步后重校）— Le Lucerna 法语周报 VOL.7 · 德语（de）讲解版（2026-w50-fr-de）

- **结论：定稿。0 个问题。**
- **本轮针对 fix5 同步后新产物**（覆盖 round3 报告；round3 结论针对 Q117 同步后旧产物，已失效，不再适用）。
- **刊期**：2026-12-07–2026-12-13；VOL.7；8 版；150 题。
- **校对员**：独立校对员（第 4 轮重校，怀疑视角；fix5 同步后从头全量重校，不采信同步结论与旧 round3 结论）。
- **校对时间**：2026-12-05（UTC）。
- **校对范围**：SOP 全文已读（本地版）；print PDF + web PDF + 8 SVG + 8 PNG 卡 + `2026-w50-fr-de.text.md` 逐版精读；150 题逐题从题干 + 正文/图表独立重推再与 P8 答案键比对（机械 compare 不作答案正确性的证据）；德语讲解层逐项对照法语正文；事实与日期星期逐项核验（`date -d`，Europe/Paris；外部事实沿用 round3 已核实的 5 组检索 + 核心事实，本轮复核文中数字与之一致，未发现矛盾）；机械门禁独立复跑（见 §九）。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-de-round4/`（print.txt/web.txt、print-nl.txt/web-nl.txt、freeze-baseline*.log/json、freeze-diff*.log/json、p8-extract/compare、occlusion、boxtitle、spill、sweep、p8-fontsize、verify_round4*.py/log、run_gates_round4.sh、WORKLOG.md）。
- **说明**：只读核查，未改任何版文件（本报告除外，系派单要求的唯一写操作），未跑 insert.py，未 commit，未 push，未发 Discord，未重渲染成品，未取渲染锁（`freeze.py baseline` 在 scratch 副本里重建，工具自验 shipped SVG 未被改动）。

## 零、校对对象核对——三产物 SHA 与派单一致

| 产物 | 大小 | SHA-256 | 与派单 |
|---|---|---|---|
| print `La-Lucerna-VOL7-fr-de.pdf`（8 页，1462.5 × 2025 pt） | 11,031,731 B | `ae06ccac4f31b7a950cb4edd6fbcd49e9ae960357d56bb78bf19ac8ac6ae0faa` | 一致 |
| web `La-Lucerna-VOL7-fr-de-web.pdf`（8 页，1462.5 × 2025 pt） | 1,132,998 B | `1d39d627c0c65b3dae74d0599b60bfec9f066463fd905a035f3ad62bb3ada283` | 一致 |
| `.text.md` `2026-w50-fr-de.text.md` | 50,429 B | `8ce5e3f05a197e3644c94bee2c6c6224c58dfaec321b9da676b6627067272abd` | 一致 |

- SVG 哈希：P1–P7 与 fix4 态逐字节相同（p1 `2ada5665…`、p2 `198e80e1…`、p3 `ef0bd022…`、p4 `e9cda4c8…`、p5 `0c5503be…`、p6 `cce62ce1…`、p7 `8de1d819…`），仅 P8 变为 `7600839c…`——与 SYNC-LOG fix5 记录一致，同步改动确只在 P8。

## 一、fix5 同步逐项验证——T1/T2 五层在位，旧措辞 0 残留

核心 fix5 两项：T1（`content8.py:115` C 阅读短文下午句）、T2（`content8.py:193` H 写作范文晨句）。`expl.py` 未动。

| 措辞 | 源码 .py | SVG（归一化） | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| T1 新 `achètent des lumignons au marché de Noël` | 1 | 1 | 1（词序在位，见下） | 1（词序在位，见下） | 1 |
| T2 新 `on présentait les candidates de Miss France et les équipes du derby` | 1 | 1 | 1 | 1 | 1 |
| T1 旧 `donnent au Téléthon` | 0 | 0 | 0 | 0 | 0 |
| T2 旧 `J'ai donné au 36 37` | 0 | 0 | 0 | 0 | 0 |
| T2 旧 `vendaient des gâteaux` | 0 | 0 | 0 | 0 | 0 |
| `jeudi 26`（fix4 态不变） | 4 | 4 | 4 | 4 | 4 |
| `mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `rétablie par le Sénat` / `refusée par les députés`（F7 旧） | 0 | 0 | 0 | 0 | 0 |
| `471,60`（F8 旧） | 0 | 0 | 0 | 0 | 0 |
| F7 新 `annulée par le Sénat, défendue par les députés` | 1 | 1 | 词序在位 | 词序在位 | 1 |
| F8 新 `340 euros, selon le baromètre Cofidis / CSA de novembre 2026` | 1 | 1 | 词序在位 | 词序在位 | 1 |
| `117. B (Finale Sonntag, den 29.)` | 0† | 1 | 1 | 1 | 1 |
| `119. C (Der Ausschuss scheitert Donnerstag, den 26.)` | 0† | 1 | 1 | 1 | 1 |

- **T1 在 print/web 文字层的断行**：整句归一化计数为 0 是多栏排版提取所致，非缺失——print/web 原文第 2200 行以「`…et achètent des`」结尾，「`lumignons au marché de Noël. Le soir, ils`」在后续提取行；逐词顺序核验（achètent → des → lumignons → au → marché → de → Noël）两版均为 IN-ORDER；P8 卡面目视 C 节整句完整印出（见 §八）。F7/F8 两句在 print/web 文字层同样为栏间断行、逐词顺序在位，P2/P6 卡面目视完整。
- † 源码层为 0 是因为答案注记只以读者语译文登记在 `expl.py`（P8 印面为法语题干 + 读者语答案简析），与 round3 记录一致，非缺失。
- **答案键不动**：Q125–129 键不变（125 A / 126 B / 127 A / 128 A / 129 A），附录逐项核对一致（见 §二）；范文改后 96 词（空白符切分；去纯标点 token 为 91 词，两种口径均在 80–100 要求内）。
- **D1/D2/L1 与 m1 在位**：D1 `Der Text geht an den Vermittlungsausschuss.`（源码/SVG/print/web/`.text.md` 各 1 处；P6 卡面「LES PHRASES DES JOURNAUX」框内）；D2 `Zum Futuroscope gehen`（各 1 处；答案 72）；L1 `vier Infinitive: choisir`——该整串只在源码登记表（`expl.py`），P7 印为「`Grammatik: vier Infinitive — gagner, voter, s'illuminer, choisir.`」（源码/SVG/print/web/`.text.md` 各 1 处），答案 99 为 `choisir`（各层 8 处含该词）；m1 `13. Spieltag: Ergebnisse im VOL.8.`（各 1 处；P1 议程栏在位）。
- **fix1b 指示行在位**：`Ergänze den Dialog (Star Academy).` 源码/SVG/print/web/`.text.md` 各 1 处；P5 卡面目视完整，括号闭合、句号在位。
- **Q117/Q119 未动**：Q117 仍为 B（`dimanche 29`）；Q119 仍为 C（`jeudi 26`）；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），保留无误。

## 二、150 题逐题独立重推——149 题正确，0 题错误，Q150 开放题

- 方法：print PDF 文字层全文 + `.text.md` 逐版精读，每题从题干 + 正文/图表独立推导答案，再与 P8 答案键/答案注逐一比对；不以机械 `p8 compare CLEAN` 代替重推。
- 结果：**149/149 确定性答案正确，0 错误**；Q150 为开放写作题（« Mon samedi 12 décembre »，80–100 词），范文 96 词合规。
- 附录人工重验（派单指明的脚本 bug 不采信）：`run_gates_sync_E.py` 附录 distinct 计数报 `distinct=1` 系脚本 bug（答案分属多段落，`^(\d{1,3})\.\s` 的 `or` 短路只取首段行首号；SYNC-LOG 已注明脚本结论作废）。本轮改用 U+3000 分隔符锚定解析重验：**附录条目 150/150，无缺失、无重复、无超号**，逐号键值与本节独立重推逐一相符（见 `verify_round4b.log` 全文）。
- 配对题（字母–释义）：5 组全部对应——P2 Q22–25（22.a 23.b 24.c 25.d）；P4 Q49–52（49.a 50.b 51.c 52.d）；P5 Q73–76（73.a 74.b 75.c 76.d）；P6 Q85–88（85.a 86.b 87.c 88.d）；P8 Q140–144（140.a 141.b 142.c 143.d 144.e）。
- 词库双射：全卷 5 组 « Complétez avec » 逐一核对——P2 日期 {lundi, mardi, mercredi, dimanche}、P3 Q31–34 {27, 19, 9, 12}、P4 Q56–61 {29, Lens, Le Mans, Paris FC, 14e, Katowice}、P5 Q67–72 {samedi, comédie musicale, Soprano, 10, comparer, aller}、P6 Q92–96 {a échoué, ont adopté, va, peut, 18 avril 2027}，均与答案一一对应，无脱节。
- 易混点逐组核对：P2 未来最近时 Q15–18（va augmenter / allons fêter / vas prendre / allez visiter）、P7 Q97–104（a gagné / s'illumine / choisir / seront / plus âgée / vote / échouait / met）、P8 Q130–134（va revenir / venais / a goûté / Selon moi / vote）全部一致；Q135–139 改写题（déjà / plus vite / depuis / futur proche / encore）逐题核对，无不一致；Q113 « propose »（cinéma 单数）、Q114 « aimé »（avoir，无性数配合）、Q120 « irais »（si + imparfait → conditionnel）均正确。
- 抽查重推要点：Q5 201（201+124+15=340，含 15 票弃权）；Q6 33（J12 九场进球逐场加总 1+7+4+3+5+2+2+5+4=33）；Q10 B（13e journée 4–6 déc.，与 P4 正文一致）；Q19 B（1 501,94 €）；Q21 C（+3 200 %：(3600−110)/110≈3172%）；Q42 2（2025 两百万）；Q58 Le Mans（见 §三，按派单为正确，不列问题）；Q72 « aller »；Q77 « le prime »；Q78/Q146 « 21 h 10 »；Q109 lundi；Q117 B（dimanche 29；C jeudi 26 为星期正确、日期错误的合格干扰项）；Q119 C（jeudi 26；A lundi 16 星期对日期错、B mercredi 18 为参议院通过 Sécu 预算之日，非 CMP 失败日）；Q145–149 对话（quelle heure / 21 h 10 / un téléphone / devant la / prime）。
- 编号：题干 1–144 按版连续（P1 1–10 · P2 11–25 · P3 26–43 · P4 44–61 · P5 62–78 · P6 79–96 · P7 97–108 · P8 109–144），Q145–149 在 P8 G 节对话内（`(145)`–`(149)` 占位），Q150 为写作题；答案附录逐号核对 1–150 全在，无缺重。登记表（freeze 构建副本重跑 `run.py`）：TOTAL 150，分版 10/15/18/18/17/18/12/42，分级 A2 52 / B1 75 / B2 23（含 Q150 计 B1），与 KIT 一致。

## 三、Q58 裁决——正确，不列问题（按派单）

Q58「Lille a perdu contre Le Mans」是正确的：P4 赛果表（J12）印有 `Le Mans – Lille 2-1`，勒芒为升班马（le promu），辩论框亦称其「sa victoire contre Lille」。本轮复核：P4 辩论框 `sa victoire contre Lille`、Q58 题干 `Lille a perdu contre ___ , le promu.`、P8 注记 `Le Mans gewinnt gegen Lille` 三处在源码/SVG/印/网文字层/`.text.md` 各 1 处；P4 赛果表 `Le Mans – Lille 2-1`（J12）未动；答案键仍为 Le Mans。旧措辞 `Marseille a perdu` / `gewinnt in Marseille` / `victoire à Marseille` 全版 0 命中。

## 四、德语讲解层逐项核对——全部通过

- **expl.py 全量**：310 键，与核心 expl.py 逐键比对，0 缺失、0 多余（本轮以 AST 取值重算，修正了纯正则提取因单/双引号写法漏计的问题）；与核心的印刷等价性由 freeze diff 覆盖：新增拉丁字符串 487 条为德语讲解层（与 fix4 同数），移除串抽查（p1/p8）全部为讲解层/家具替换（法语注记、徽章、栏目家具 → 德语对应项），无正文法语串被移除。
- **数字保真**：逐键数字 token 比对（AST 取值 + 德语序数词尾点归一化后）：仅 6 处残余差异，逐条看过原文，全部为标点/翻译写法差异、数字值零改动——`band_p4_sub`（« Ligue 1, handball » vs « Ligue 1 und Handball » 尾逗号）、`bridge_read2/4/5`（法语 « page 2, » 尾逗号 vs 德语 « Seite 2 » 无逗号）、`dates3_note`（« samedi 5 » vs « Samstag, den 5., » 德语序数逗号）、`head_p2ex`（核心 `EXERCICES`，德版 `EXERCICES　ÜBUNGEN SEITE 2`，为德语栏头中的页码，非事实数字改动）；其余全部数字值零改动；`agenda_note` 为 13，与核心 `13e` 一致。
- **家具与标题**：刊头/页脚/页码行/栏目条/栏头全部为德语（« FRANZÖSISCHE WOCHENZEITUNG VOL.7 »、« Seite N von 8 » 8/8，print 文字层核对）；法语栏目标题按设计保留（目标语），德语副标齐全；print 文字层 CJK 0 处；« · » 0 处，全角空格分隔符合 §1.1；SVG 内字面 `TO-FILL` 0 处；VOL.8 提及 16 处，与 KIT 一致，全部为预告/指向，无预写结果。
- **德语正确性**：全部德语说明、指示、注释、答案注逐条读过，拼写与语法正确（例：« Der durchgestrichene Preis muss der niedrigste der letzten dreißig Tage sein »；« un prime: die Samstagabendshow »；« immunisé: geschützt, kann nicht gehen »；« une nouvelle lecture: der Text geht zurück an die Versammlung » 均准确）。
- **金句 8/8**：P7 八句逐字出自本期 P1–P6 正文（与 round3 同口径复核：P1 橄榄球、P3 灯光节、P1 四动词、P4 赛果、P5 Mandy、P6 预见句、P6 条件句、P3 灯笼句）。
- **事实与算术**：Smic 1 501,94 − 1 477,93 = 24,01 €/月 ✓；时薪 12,31→12,51 €（+1,6 %）✓；J12 9 场 33 球逐场加总一致 ✓；议会票数 115–1 / 458–0 / 201–124（+15 弃权）/ 194–119 与 round3 已核实的外网口径一致 ✓；« natalophobie » 3 600 vs 110/月 ≈ +3 200 %、350→12 300 ≈ +3 400 % ✓；1920→2026 = 106 年 ✓；Téléthon 自 1987 年第 40 届 ✓；橄榄球 40–34 计分自洽（4 达阵 + 4 附加 + 4 罚踢 = 40；4 达阵 + 4 附加 + 2 罚踢 = 34）✓。
- **图片**：6 张公共领域图（1920 年法国队、勃鲁盖尔《雪中猎人》、梅里爱《月球旅行记》、夏雷雅典娜喜剧院海报、利特雷版画、阿特热巴黎街景）均带法语图说 + 小字出处，与核心一致；8 张卡面目视均在位，无缺图。
- **ABSTRACT.txt**：一行德语（344 B），无 ASCII 双引号，事实只取本期内容（橄榄球 40–34、灯光节、预算回国民议会、法国小姐 2027 预告、150 题、A2–B2、12 月 7–13 日）。

## 五、日期星期（`date -d`，Europe/Paris）——全部核对无误

2026-11-04 周三、11-09 周一（社议）、11-16 周一（Q119 A 干扰项，星期对日期错）、11-18 周三（Q119 B；参议院通过 Sécu 预算）、11-20 周五（欧国联抽签）、11-22 周日（Astérix avant-premières；Q117 A 干扰项，星期对日期错）、11-23 周一、11-25 周三（Smic 法令）、11-26 周四（CMP 失败/3% 税；Q117 C 与 Q119 C 均正确）、11-27 周五（斯特拉斯堡市场开市）、11-28 周六（星学院/Le Mans–Lille）、11-29 周日（橄榄球决赛；Q117 B 答案）、11-30 周一；12-01 周二、12-02 周三、12-03 周四、12-04 周五（Téléthon 开幕）、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-15 周二（CGT 预告截止口径）、12-17 周四（47 条期限）、12-18 周五、12-19 周六、12-20 周日（手球决赛）、10-08 周四、10-23 周五、09-30 周三、2027-01-03 周日、2027-01-04 周一、2027-01-02 周六（J14 后复赛周末）、2027-02-06 周六（法国–威尔士）、2027-04-18 周日（总统首轮）。文中所有星期与日期均与之相符，无一错配。

## 六、`.text.md` 与 PDF 文字层逐行对照

- 印/网文字层：`pdftotext -layout` 两版各 **104,213 字节，逐字节一致**（`cmp` 通过）；无 `-layout` 各 **50,770 字节，逐字节一致**；各 8 页，1462.5 × 2025 pt；web PDF 1,132,998 B < 7 MB。
- 对照方法：`.text.md` 逐行在 SVG 文本中做 token 集合核对（题号徽章/标签与题干分属不同 text 元素、配对题词与释义分栏排布，须按集合而非整行子串核对；markdown 标记、填空线、`[Ergänze]` 等指示标签不计入）。结果：**仅 1 行超阈值**——L3 导出头行「Woche vom 7.–13. Dezember 2026　150 Übungen　A2–B2　Text auf Französisch　Erklärungen auf Deutsch」为不印出的导出头行（其要素以刊头形式印出：刊头、VOL.7、期号行等均在位），与 round3 同口径。**不列为问题**。
- `.text.md`：50,429 B，含 Answers 附录，150/150 逐号核对齐全（见 §二附录人工重验）；无中文指示残留。

## 七、事实外部核实

- 沿用 round3 已核实的核心事实（Smic 官站数字、灯光节 27 件/14 国、星学院 12-05 prime、Téléthon 40 届、Miss France Mandy 38 岁史上最年长、J12 赛果与积分榜、SNCF 圣诞票、12 月 9 日电影、Astérix 80 000 人次），本轮复核文中数字与之一致，未发现矛盾；fix5 两处改动不涉及新事实（T1 为阅读短文场景句、T2 为范文晨句，均为本期已有要素的重组：lumignons/圣诞市场、Miss France 候选人/derby 球队），无新增事实待核。
- 民调与研究的出处写法：沿用 round3 观察 3 裁定（见 §十观察 3），不作问题计。

## 八、8 版逐版看图——干净

8 张卡（cards/*.png）逐版目视：刊头/图片/答案区在位，无溢出、无重叠、无压页脚、无空白页。逐版要点：P1 刊头/议程「13. Spieltag」/1920 年法国队图/Quiz 在位；P2 日期表与练习 A–D、布鲁盖尔图注、F8 新句「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」在位；P3 词表与 ZOOM 框、梅里爱图注，Q37 在第三栏顶完整印出；P4 辩论框「sa victoire contre Lille」与 Q58 题干「Lille a perdu contre ___ , le promu.」完整、赛果表未动；P5 夏雷海报图注与 TV 词表、Q62–78 在位，末行指示 `Ergänze den Dialog (Star Academy).` 完整印出；P6 时间线表与练习、F7 新句「annulée par le Sénat, défendue par les députés」与 D1「Der Text geht an den Vermittlungsausschuss.」在位；P7 语法三栏与金句练习、« Grammatik: vier Infinitive »、利特雷图注；P8 C 节印有 T1 新句「achètent des lumignons au marché de Noël」、H 节范文（MODÈLE）印有 T2 新句「on présentait les candidates de Miss France et les équipes du derby」，答案区 `117. B (Finale Sonntag, den 29.)` / `119. C (Der Ausschuss scheitert Donnerstag, den 26.)` 在位，Q125–129 键在位，阿特热图在位。细线穿字、栏头出框均无（机械扫查见 §九）。

## 九、机械门禁——全部独立重跑，全绿

| 门禁 | 实测结果 |
|---|---|
| `tools/freeze.py baseline`（**本版构建**，`--build` 本版目录） | **8/8** SVG 字节一致（p1 `2ada5665c4fc820c`、p2 `198e80e117c7b2e7`、p3 `ef0bd022110fceb4`、p4 `e9cda4c8e90ea2b5`、p5 `0c5503be5da5cc93`、p6 `cce62ce1deeae9ca`、p7 `8de1d819a1853a97`、p8 `7600839cadee2941`）；shipped SVG 未被改动 |
| `tools/freeze.py diff`（核心 vs 本版） | 新增 CJK 字符仅 U+3000，共 32 个；新增拉丁串 487 条为讲解层翻译（预期内，与 fix4 同数） |
| `tools/p8.py extract --total 150` | 印出注记 **121/150**（parse: joined），与核心同一集合 |
| `tools/p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放题，无固定键，预期内） |
| `tools/occlusion_audit.py svg/` | **0 flags**；自检 OK（6 类阳性对照全部触发，干净对照静默） |
| `sweep_text_overflow.py`（PIL 实测字宽，text-anchor 感知版，right>1890 或 y>2690） | **0 flags**（派单注明的 p1-une.svg「Le Lucerna」伪报未再出现：该脚本已计 text-anchor="middle"，刊头真实跨度在版心内） |
| `tools/boxtitle_check.py`（本版目录） | **0 DEFECT**（37 titles、294 body lines、0 OBSERVE、0 marginal） |
| `tools/spill_sweep.py`（本版目录） | **0 SPILL**（33 boxes、113 candidates、113 OBSERVE，均为邻栏标题/图注/下一节标题等非溢出项） |
| P8 最小字号（PyMuPDF） | print/web 均为 **11.25 pt**（各 503 spans，达 SOP §1.1 目标值） |
| 页脚 | « Seite N von 8 » 8/8 |
| 印/网文字层一致 | `-layout` 各 104,213 B、`-layout` 外各 50,770 B，均逐字节一致 |

## 十、观察记录（非问题，不构成 findings，不需修复）

1. **HINWEIS 注释词与正文的关系**：与 round3 相同裁定，本轮复核确认——4 个法语词头只出现在自己的注释行、不出现在对应文章散文里（P2 « une revalorisation » / « un coup de pouce »、P4 « un quintuplé »、P5 « nommé »；« la collecte » 在 P8 Q118 选项中出现，« un corner » 在 P4 Q49 题中出现，全卷口径下算出现）。此点与核心版逐字相同，核心 round1 已就同一组词头裁定（配对/词汇框含少量正文外延词，属词汇教学设计，未作问题计）；德语释义本身全部正确。本轮不推翻该裁定。
2. **P8 注记简写体**：Q22 « don: gegebenes Geld (a) » 为简写体（与 Q144 « Geld, das zum Helfen gegeben wird » 同义），语法可接受，符合 KIT §六「答案注记为简写版」的设计，不改。
3. **民调与研究的出处写法**：P6 民调（« Deux instituts disent la même chose »，Le Pen 31–36 %、Mélenchon 17–19,5 %）与 P2 « natalophobie » 研究（« Une étude de novembre 2026 »）均未点名机构/研究名；区间与算术与公开口径相符，且文中未编造任何具名机构的数据。属核心版冻结写法，本轮不作问题计；若日后收紧出处规则，需在核心层统一处理。
4. **Q139 范文改写**：答案 « On ne connaît pas encore les résultats. » 是对 « les résultats ne sont pas connus pour l'instant » 的合理改写（encore 已用上），可接受的范文答案，不改。
5. **P3 Festwörter « une lumière — was Licht gibt »**：德语略生硬（« was Licht gibt »），但作为词表释义可接受，不改。
6. **P6 Q79–84 题干截断体**：题干以省略号截断（« Le 23 octobre : les recettes... »），为本版统一的选项题干写法，各版一致，非截断缺陷。
7. **导出器日志「!! P7 LITTRE NOSPACE」**：为导出器 stub 重跑的内部提示，非 `run.py` 警告（run.py 零警告）；P7 卡面已目视，Littré 框与图注均在位，无缺失。已知，不列为问题。
8. **pdftotext 断行伪报**：T1/F7/F8 三句在 print/web 文字层整句归一化计数为 0，均系多栏排版提取断行所致（逐词顺序核验 IN-ORDER，卡面目视完整），非缺失；P8 答案附录「117. B」断为两行同理，答案键在位，非缺失。
9. **L1 整串只在源码登记表**：`vier Infinitive: choisir` 带冒号的整串只在 `expl.py` 登记，印面为「Grammatik: vier Infinitive — gagner, voter, s'illuminer, choisir.」（各层 1 处）+ 答案 99 `choisir`；与 fix4 态相同，非缺失。
10. **已知填数轮项（不阻定稿）**：B4 与 Q117C 为填数轮项（12-04–07 后修），本轮只核实其在位，不重议、不列为问题。Q117C 已由核心 fix3 改为正确星期 `jeudi 26`，填数轮无需再动此项。

## 十一、结论

**定稿。问题清单：0 个。**

- fix5 同步逐项验证通过：T1/T2 新句五层在位（源码/SVG/印/网文字层/`.text.md`；T1 在 print/web 文字层为栏间断行，逐词顺序核对 + P8 卡面目视确认在位），旧措辞 `donnent au Téléthon` / `J'ai donné au 36 37` / `vendaient des gâteaux` 五层 0 残留；答案键 Q125–129 不变，范文 96 词合规；F7/F8、Q117/Q119、D1/D2/L1 与 m1=13、fix1b 指示行全部在位；同步改动确只在 P8（P1–P7 SVG 与 fix4 逐字节相同，P8 哈希 `7600839c…` 与 SYNC-LOG 一致）。
- 150 题独立重推 149/149 正确，Q150 范文 96 词合规；编号 1–150 连续无缺重；附录经人工重验（U+3000 锚定解析，脚本 distinct=1 结论作废）150/150 逐号齐全、无重复，键值与独立重推逐一相符；登记表 TOTAL 150（A2 52 / B1 75 / B2 23；分版 10/15/18/18/17/18/12/42）。
- 德语讲解层 310 键零缺失零多余、数字零改动（仅德语序数词尾点与翻译标点差异，逐条核过原文）；全部日期星期经 `date -d` 核验无误；核心事实与 round3 已核实的外网口径一致，无矛盾。
- 机械门禁全绿：freeze baseline（本版构建）8/8、freeze diff 仅 U+3000 新增 32 个 + 讲解层拉丁 487 条、p8 compare CLEAN（121/150，keydiff=[150] 预期内）、occlusion 0 flags（阳性对照自检 OK）、栏头扫查 0 flags（text-anchor 感知版，p1 伪报未再出现）、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致（各 104,213 B / 50,770 B）、P8 最小字号 11.25 pt、8 版卡面目检干净。
- **下一步**：按 SOP 定稿后流程交父线核验记账；B4 填数轮项按计划于 12-04–07 填数轮处理（Q117C 已由本次同步修正，无需再动）。
