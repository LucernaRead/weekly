# Proofread Round 4 — 2026-w50-de-it（德语目标 × 意大利读者）

- 版：`2026-w50-de-it`，刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：round4 独立全量校对（SOP §8），2026-12-02
- 前情：round3 结论未定稿，唯一问题 1（round2 的 Kerze 修复未进 PDF/卡片）；fix1 closeout
  2026-12-02 15:53 已重渲染（13:54–13:56）并重跑 8 条门禁全绿。本轮在渲染成品上从头全量重核。
- **结论：定稿（本轮零新问题）**

## 0. 成品身份（与 KIT §9 一致）

| 成品 | 大小 | SHA-256（前 16 位） | 渲染时间 |
|---|---|---|---|
| print PDF `Die-Lucerna-VOL7-de-it.pdf` | 14,188,966 B | `b577dfaa59a2a67d…` | 2026-12-02 13:54 |
| web PDF `Die-Lucerna-VOL7-de-it-web.pdf` | 1,674,813 B | `b7d3bfe42153f489…` | 2026-12-02 13:56 |
| `2026-w50-de-it.text.md` | 45,442 B | `6c110896fbaaced0…` | — |
| `ABSTRACT.txt` | — | `a940d3ea60ed8f8f…` | — |

8 张 SVG SHA 与 KIT §9 全对（含 p7 `5889d69f…`）；8 张卡片尺寸与 KIT §9 全对
（p1 1,508,813；p2 833,231；p3 941,811；p4 1,245,999；p5 1,060,431；p6 890,857；
p7 821,884；p8 1,217,299），卡片渲染 13:52–13:53。
print/web 文本层默认 pdftotext 各 46,657 B 且字节相同，`-layout` 模式各 106,439 B 且字节相同。
相对 round3 的 46,663/106,445 少 6 字节，正好是 Kerze 修复（`una luce di cera` → `la candela`）。

## 1. Round3 问题 1 —— 已解决（重点复核）

- `die Kerze = la candela`：源码 1、SVG 1、print PDF 1、web PDF 1、`.text.md` 1；
  旧文 `luce di cera`：五层均为 0。
- P7 卡片目检：工具箱（DER WERKZEUGKASTEN）第二行明确印着 `die Kerze = la candela`。
  Round3 的缺陷已不存在。

## 2. 既往 fix 项五层复核（源码 / SVG / print / web / .text.md）

- **fix1**：`Donnerstag, dem 10. Dezember` 源码 3、SVG 3、print 2、web 2、`.text.md` 1
  （print/web 计 2 是因为 P3 电影句在默认 pdftotext 里被栏间交错拆开，已用栏排序重建确认在位）；
  框句 `Kündigen bis Donnerstag, 10. Dezember!` 五层全在；旧文
  `Mittwoch, dem 10. Dezember` / `Kündigen bis Mittwoch` 五层均为 0。
  剩余 `Mittwoch` 出现均为合法他日（12-02 Wrapped 预测、12-08/09 欧冠、泛指“某个周三”）。
- **E1**：`Beschlussempfehlung` 五层各 1；`Drucksache 21/9062` 源码/SVG/`.text.md` 各 1，
  PDF 计 0 仅因 pdftotext 断行（词均在位：`Haushaltsausschusses (Drucksache` … `21/9062).`）；
  `Wer 560,92 zitiert, zitiert einen alten Stand.` 源码/SVG 各 2、print/web 各 2；
  注释 `560,92 non è la decisione.` 五层各 1。
- **E2**：`Das Achtelfinale wird am 1. und 2. Dezember gespielt` 两 PDF 均在位（PyMuPDF 排序文本确认）。
- **E3**：`Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz`
  两 PDF 均在位（栏重建确认）；Q91 `la data è fissata` 五层各 1。
- **E4**：`la freccetta` 五层各 2。
- **fix3**：手球句 `Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden`
  两 PDF 均在位（栏重建确认）。
- **fix4**：`WRAPPED & DSCHUNGELCAMP` 五层各 1（早期脚本 SVG 计 0 只是 `&amp;` 转义假象）；
  P5 卡片目检框题单行无溢出。
- **P7 金句**：8 句逐字对照 P1–P6 源码全对；Muster 正文 100 词整。
- `TO-FILL` 字面：五层均为 0。
- core-de 的 `FIX1-LOG.md` / `FIX2-LOG.md` / `FIX3-LOG.md` / `FIX4-LOG.md` 均存在，
  FIX1（Donnerstag）与 FIX2（560,92 / Beschlussempfehlung）内容与本版核实结果一致。

## 3. 日期星期（`date -d`，Europe/Berlin，全核）

2026-11-27 五、11-29 日、11-30 一、12-02 三、12-04 五、12-06 日、12-07 一、12-08 二、
12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-18 五、12-20 日、12-21 一、
12-23 三、12-24 四——版内全部星期–日期配对正确，包括 fix1 的 12-10 周四、
手球 12-04 周五、12-06 周日、12-08 周二，及 P2 假期 12-21 周一 / 12-23 周三 /
12-24 周四。

## 4. 150 题独立重推（AST 提取 + 逐题重算）

- 提取：源码 AST 顺序提取，展开 `reg_ex` 列表推导（cloze_defs ×8、ddefs ×5），
  **总数 150，编号 1–150 连续无缺无重**。
- 分页：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38——与 KIT 一致。
- 级别：**A2 68 / B1 69 / B2 13**——与 KIT 一致。
- 逐题重推：算术（63+3,80=66,80；3,80×12=45,60；13.12.−2 日=11.12.；20.12.−13.12.=7 日；
  49→58=+9；58→63=+5；63→66,80=+3,80；3.500 kWh×1,95 ct×1,19≈81 €）、比较级 Q56–Q59、
  语法 Q93–Q96、Q101–Q112、Q133–Q140、Q145–Q149、配对 Q25–28、Q52–55、Q141–144、
  完形选项键 Q113–Q120（A,A,A,B,A,A,A,B）、对话 Q145–Q149（A,B,A,A,A）——
  **150 题答案键全部正确，无题级问题**。
- 答案附录：`.text.md` 中 149 组“题号+键”精确在位，Q136 因栏间交错断行
  （`136. Die` / `Familie geht am Sonntag auf den Weihnachtsmarkt.` 分行）已逐层确认在位；
  SVG 与 print PDF 的答案区 150 组全对（抽查 Q1、Q7、Q25、Q56、Q75、Q91、Q99、Q141、Q145、Q150）。

## 5. 事实新鲜核实（2026-12-02，公开来源）

- **预算/Begleitgesetz**：Bundestag 2026-11-27 通过 2027 预算，555,94 Mrd. €，
  316:260、无弃权，2026 年 524,54 Mrd.（+31,40）；560,92 是 Haushaltsausschuss
  Beschlussempfehlung（Drucksache 21/9062）；Stromsteuer 20,50→1 €/MWh，
  家庭 2,05→0,1 ct/kWh，含税约 2,3 ct，仅限 2027，Mindereinnahmen 4,98 Mrd. €；
  Zuckergetränkesteuer 自 2028-01-01；Spirituosensteuer +约 20% 自 2027 年 1 月；
  Bundeszuschuss zur Rente 削减；Bundesrat 2026-12-18 审议。版内
  “Einspruchsgesetz（无需同意、只能 Einspruch）”表述经核实正确
  （某低质聚合站称“仍须同意”是错的）。
- **Spotify Wrapped 2026**：2026-12-02（周三）发布；全球头名 Bad Bunny，第 5 次，
  195 亿次播放；统计窗口 1 月 1 日至 11 月中旬；2021–2025 各版均为 11 月 29 日–12 月 4 日
  之间的周三（2025-12-03、2024-12-04）。版内“五版均在周三”正确。
  （见 §9：正文预测措辞按刊期将过时，属 KIT 填充项，非本轮问题。）
- **德甲 MD13**：DFB Datencenter MD11 后积分与版内一致（Dortmund 24、Bayern 23、
  Freiburg 23、Leipzig 22、Leverkusen 22）；MD13 12-11–13：HSV–Schalke 周五 11.12 20:30、
  Hoffenheim–Bayern 周日 13.12 17:30、Mainz–Freiburg 周日 15:30、Dortmund–Augsburg
  周六 12.12 15:30——全部确认。
- **手球-EM 女 2026**：F 组 Bratislava；Deutschland–Schweden 周五 04.12 18:00、
  Deutschland–Serbien 周日 06.12 18:00、Slowakei–Deutschland 周二 08.12 18:00；
  前二进 Kattowitz 主轮；半决赛周五 18.12、决赛周日 20.12 18:00。
  （注：ran.joyn.de 一处把塞尔维亚场标为 15:30，handball-world 赛程表与
  teamdeutschland.de 均为 18:00；版内从多数/详细赛程表，不作问题。）
- **飞镖 WM 2026/27**：周五 11.12.2026 开赛，Alexandra Palace Great Hall（首次），
  每场逾 5.000 观众（原约 3.200），卫冕冠军 Luke Littler，至少九名德国人（纪录），
  抽签 2026-11-30，首场晚 20:00 CET。
- **Deutschlandticket**：2027-01-01 起 66,80 €/月；涨价同意截止 2026-11-30
  （仅限 10 月 15 日前订户），否则订阅 2026-12-31 终止；每月 10 日前可取消；
  2026-12-31 前 63 €。
- **Der Kater mit Hut**：德国院线周四 2026-12-10，动画家庭片，Warner Bros.。
- **Chanukka 2026**：周五 2026-12-04 日落至周六 2026-12-12 夜幕；8 夜；第 8 烛周五 12-11；
  36 烛 + Schamasch（共 44）；两个 Shabbatot。
- **冬季两项**：Hochfilzen 04–06.12.2026；Le Grand-Bornand 10–13.12.2026；
  追逐赛周六 12.12；集体出发周日 13.12，女子 12:15。
- **Dschungelcamp 2027**：第 20 季，18 集（史上最长），2027 年 1 月；
  RTL 至今零人选确认；Bild 点名的 Michelle、Serkan Yavuz、Thomas Helmer（+Yasmina Filali）
  版内均标为未确认传闻，正确。（注：Serkan 2026-11-22 已否认参演，不改变“未确认传闻”定性。）
- **欧冠 MD6**：周二 08.12 Bayern–Slavia Praha、Man. United–Leipzig 20:00 GMT（=21:00 CET）；
  周三 09.12 Dortmund–Inter、Stuttgart–Lille 20:00 GMT；MD5 后 Dortmund 10、Bayern 8、
  Stuttgart 7、Leipzig 6——与版内一致。
- **DFB-Pokal**：16 强 2026-12-01–02（8 场）；8 强 2027-02-02/03 与 09/10。

## 6. 机械门禁（本轮独立重跑，全绿）

- freeze 基线：**8/8 SVG 字节相同**（源码重建副本比对）。
- freeze diff core-de vs 本版：rc=0；+334 拉丁字符串（意大利解释层，预期），
  +6 个 CJK 全为 U+3000 全角空格。
- p8 提取：**150/150 在位**（解析：joined）。
- p8 对照 core vs 本版：**CLEAN**（missing=[]、extra_count=0、keydiff=[]）。
- 几何遮挡审计：自测通过（6 类 planted 缺陷全触发、干净对照静默）；**0 旗标**。
- boxtitle 检查：28 标题、230 正文行，**0 DEFECT、0 OBSERVE、0 marginal**。
- spill 扫描：32 框、73 候选，**0 SPILL、73 OBSERVE**（非溢出类别，与既往轮次相同）。
- 文本溢出扫描：**0 旗标**。
- print/web 文本相同：True；pdftotext 46,657 = 46,657，equal=True。
- P8 答案区最小字号：**9.75 pt**（keys 区最小与全页最小均为 9.75 pt，正好是 SOP §1.1 下限，与 core 相同）。
- `.text.md` 启发式：150 条编号行，但报 missing=[150]、extra=[2027]——
  已知误报（fix1 closeout 已记录：`2027.` 来自 `1. Januar 2027` 换行；
  Q150 确实在位：`150. offene Aufgabe (da valutare liberamente)`；以权威 p8 提取 150/150 为准）。

## 7. 注释词存在性（SOP §8.1，脚本核查）

- 49 个注释词头：4 个表面缺失均为误报——`Kerze anmachen` 是短语注释
  （正文作 `Man zündet die Kerze an`）、`Scelte` 是意大利桥接标签（非德语注释）、
  `Es steht noch aus.` 是工具箱短语（正文作 `die Ergebnisse stehen noch aus`）、
  `Meiner Meinung nach ...` 是通用表达；无真实缺失。
- 练习词框 16/16 词均在正文出现（Adventskranz、Chanukkia、Schamasch、
  Lichtträgerin、Prolog、Wrapped、Top-Künstler、Gerücht、Prognose、Session、Pfeil、
  Haushalt、Stromsteuer、Mindestmaß、Kilowattstunde）。

## 8. 八页精读 + 八卡目检

- **P1**：干净。刊头、主横幅、头条、导读、三栏正文、DIE WOCHE IN ZAHLEN、
  FRAGEN DER WOCHE、IN DIESER AUSGABE、DAS WORT DER WOCHE、Christmarkt 图+图注、
  Blitzquiz 1–10 俱全，无溢出。页脚 `Pagina 1 di 8`。
- **P2**：干净。fix1 三处 Donnerstag 在位；RECHNEN 分隔线在末行之下（F1 修复保持）；
  练习 11–28 在位。页脚 `Pagina 2 di 8`。
- **P3**：干净。电影句 `Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut"` 在位；
  Chanukkia 图+图注在位；练习 29–46 在位。页脚 `Pagina 3 di 8`。
- **P4**：干净。fix3 手球句与 E2 DFB-Pokal 句在位；赛程表完整无溢出；
  练习 47–64 在位。页脚 `Pagina 4 di 8`。
- **P5**：干净。fix4 框题 `WRAPPED & DSCHUNGELCAMP` 单行无溢出；E4 `der Pfeil — la freccetta`
  在位；WOCHENPLAN 完整；练习 65–82 在位。页脚 `Pagina 5 di 8`。
- **P6**：干净。E1 560,92 + Drucksache 21/9062 在位；E3 Bundesrat 句跨栏在位；
  价格柱状图 49/58/63/66,80 在位；练习 83–100 在位。页脚 `Pagina 6 di 8`。
- **P7**：干净。工具箱 `die Kerze = la candela` 在位（round3 缺陷已修）；
  8 句金句、Fehlerklinik、读者来信、VOL.8 预告俱全。页脚 `Pagina 7 di 8`。
- **P8**：干净。完形 113–120 含选项行与级别芯片、对话 145–149 含徽章条、
  Muster 100 词、答案附录 1–150 俱全。页脚 `Pagina 8 di 8`。
- 错字扫描：源码字符串扫描的 40 条命中全部是代码串/拼接假象
  （如 `sans sans`、双空格分隔符）；三处疑似正文双空格在源码中不存在，
  SVG 与 print 均为正确单空格；无真实错字。

## 9. 已知非问题（沿用 rounds 1–3，本轮重确认）

- **Wrapped 措辞将随刊期过时**：P5 正文仍写“Spotify 至今未公布日期……多人预测周三 12 月 2 日——
  明确是预测”，而 Wrapped 2026 实际已于 2026-12-02 发布。这是 KIT §6 TO-FILL 第 4 项，
  由填充轮（VOL.8）改为确认措辞；答案键（Q65 A、Q128 B = 2. Dezember）不受影响。
  同理 P5 Wochenplan `Mi 09.12. Spotify Wrapped (Prognose: 2. Dezember — schon da?)` 与
  P8 Muster/对话的 `kommt voraussichtlich`。非本轮问题。
- **“Rund 60 Prozent nutzen KI-Tools”**：源调查覆盖 2025 圣诞季；现在时泛化措辞为既定写法（rounds 1–3）。
- **P7 导语意大利文**：`corrispondono al livello della loro rubrica` 略别扭但清晰；非问题（round2 备注）。
- **手球句尾**：本版作 `die Ergebnisse stehen noch aus`，core-de 作
  `die Ergebnisse erscheinen in VOL.8`——既有 fan-out 措辞差异，留协调员定夺，非本轮问题。
- **de core ABSTRACT “555.94 亿欧元”10 倍错误**：填充轮修；本版 ABSTRACT.txt 无此错误。
- **KIT §6 TO-FILL 1–9 项**（MD12 赛果、DFB-Pokal 赛果、手球赛果、Wrapped 确认、飞镖抽签、
  Hochfilzen 赛果、Bundesrat 12-18 结果、真实读者来信、MD12 积分表）仍为 KIT 级占位；
  正文中无 `TO-FILL` 字面，只写赛程 + `Ergebnis steht bei Redaktionsschluss noch aus` 披露。
  填充轮在 VOL.8 前处理。
- **W49 承诺**：第三 Advent 12-13 ✓（P1/P2/P3）、预算结果 ✓（P1/P6）、手球 EM 继续 ✓（P4/P5）——均已兑现。
- **VOL.8 预告（P7）**：第四 Advent 周日 2026-12-20 ✓（周日）、手球决赛周日 2026-12-20 ✓、
  圣诞假期自周一 2026-12-21 ✓——一致。
- **ABSTRACT.txt**：意大利文单行，无 ASCII 双引号，含主题 + A2–B2 + 150 esercizi；与 KIT §1 一致。
- **图片版权**：`assets/CREDITS.md` 完整，6 图均为 PD/CC0，图下均印版权行
  （P1 Christmarkt 新图 W50 经 Wikimedia Commons API 核实为 PD）。

## 问题清单

**无新问题。** 本轮零发现，round3 唯一问题已解决，结论：**定稿**。

## 附：本轮工作记录

- 门禁重跑脚本与日志：`/tmp/r4-gates/`（`run_all.py`、patched `run_gates_de_r4.py`、
  各门禁日志、`gates-it.json`）；其余核查脚本与日志：`/tmp/r4-*.py`、`/tmp/r4-*.log`、
  `/tmp/r4-print.txt`、`/tmp/r4-web.txt`。
  （注：任务初段磁盘配额 EDQUOT 导致指派的 scratch 目录无法创建，核查产物暂存 /tmp；
  写本文件时写权限已恢复，故本文件直接写入版目录。）
