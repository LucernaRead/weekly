# 校对报告 · 第三轮（round3）— 2026-W50 de-it

- 版：2026-w50-de-it（目标语德语 × 读者母语意大利语），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：round3（独立完整一轮，针对 round2 修复后成品；由第十五任恢复协调员 2026-12-02 13:30 UTC 派出）
- 校对时间：2026-12-02（UTC 13:3x–14:0x；多伦多 08:3x–09:0x）
- 依据：SOP.md（仓根正本，本地版 commit 1462daca；git fetch 失败、隧道断，以本地 SOP 为准）、WEEKLY-KIT.md、ABSTRACT.txt、DE-FIX2-SYNC-CHECK.md、proofread-round1.md、proofread-round2.md、SVG/PDF/.text.md/卡片实物、门禁工具独立重跑
- 只读核验：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未碰其他周、未发 Discord、未跑 lint --write、未手改 index.json、未取渲染锁、未 import 任何 content*.py

## 结论

**未定稿：1 个问题。**150 题逐题重推全部正确，全部日期与事实逐项新鲜核实无误（Spotify Wrapped 预测已于今日证实，见 §5 待填项），8 张卡逐张目检中 7 张干净，全部标准门禁独立重跑全绿，fix1–fix4 在源码/SVG/文本导出三层全部在位、旧串 0 残留。唯一问题是 **round2 的修复没有进渲染成品**：`content7.py:73` 已改为「die Kerze = la candela」，p7 SVG 已重建、.text.md 已重导，但两份 PDF 与 p7 卡片仍是 12-01 22:59/23:00 的旧渲染，印的仍是错误的「una luce di cera」（见问题清单第 1 项）。修后须重渲染并再做一轮全量校对方可定稿。

## 核对的三产物 SHA（实测）

- print PDF `Die-Lucerna-VOL7-de-it.pdf`：14,188,975 B，SHA-256 `03d127a016560e99dfe9558b725ed8e7e91c1dc5d7c4710aa860bcb4b2a8bbad`（与 KIT §9 一致；**但这是修前渲染**，见问题 1）
- web PDF `Die-Lucerna-VOL7-de-it-web.pdf`：1,674,815 B（< 7 MB），SHA-256 `7ae151418cda4ad224cc19f4276835cb058552a6878f66e2ac496a1a41a928bb`（与 KIT §9 一致；**同为修前渲染**）
- `.text.md` `2026-w50-de-it.text.md`：45,442 B，SHA-256 `6c110896fbaaced0534f11162b8cfbb1a30af4cbfb2b4f10bb4b2b24fa3c0d70`（与 KIT §1/§9 一致，KIT 文本行已由 kit-refresh 员于 13:26 刷新；KIT §「同步刷新」:157 与 §7 :214 两处历史快照保留旧值 45,448，正确未动）
- ABSTRACT.txt：SHA-256 `a940d3ea60ed8f8f9302f4b26b14b17ada94534f1fda7e0423c8c07707350e72`（与 KIT 一致；意大利语单行，无 ASCII 双引号，主题 + A2–B2 + 150 esercizi 齐全）

## 问题清单

### 1. round2 修复未进 PDF 与卡片：P7 工具箱仍印「die Kerze = una luce di cera」

- **位置**：P7「DER WERKZEUGKASTEN」框，`content7.py:73`；印在 `Die-Lucerna-VOL7-de-it.pdf`（p7）、`Die-Lucerna-VOL7-de-it-web.pdf`（p7）、`cards/p7-sprache.png` 上。
- **原文（成品中）**：`die Kerze = una luce di cera`
- **应为**：`die Kerze = la candela`（round2 问题 1 的修复，源码已改）
- **五层证据**：
  - 源码：`content7.py:73` = `die Kerze = la candela`；全版源码 `luce di cera` 0 处。
  - SVG：`svg/p7-sprache.svg` 含 `die Kerze = la candela` 1 处，`luce di cera` 0 处；该 SVG 于 12-02 04:10–04:11 重建，SHA `5889d69f7222626dcb528b21958a4bdeb7833362d9ef48a2b67fcbb7b062634d`（freeze baseline 8/8 复现，源码→SVG 一致）。
  - print/web PDF 文字层：`luce di cera` 各 1 处，`la candela` 各 0 处（default 与 -layout 双模式、PyMuPDF 逐页 sorted 文本三重核实）；两 PDF 均为 12-01 22:59/23:00 渲染，SHA 与 KIT §9 一致。
  - .text.md：`la candela` 1 处（:1373），`luce di cera` 0 处；于 12-02 01:46 重导。
  - 卡片：`cards/p7-sprache.png`（12-01 22:59）目检确认工具箱仍印 `die Kerze = una luce di cera`。
- **原因（日志核实）**：fix1 员（`scratch-de-it-fix1/`）01:45 改源码、01:46 重导 .text.md、04:10–04:11 重建 8 SVG，但 `render_fix1.sh`（04:52:48 起）全程未拿到渲染锁——日志 `it-render.log` 自 04:52:48 至 04:56:54 全部为 `lock held by 'it-fanout-B-2026-12-02T04:49:19Z'` / `'it-fanout-A-2026-12-02T04:40:13Z'`，无渲染行、无超时行、无后续日志；PDF 与卡片自此再未重渲染。
- **应改法**：取渲染锁 → `render.py`（逐页 + 合并）→ `tools/webpdf.py` → 复跑 §6 全部门禁 → 刷新 KIT §9（三产物 SHA、文字层字节、p7 SVG SHA，见问题 2）→ 再做一轮全量校对。注意：源码与 SVG 已是修复后状态，**无须再改源码**，只重渲染；渲染前核对 `content7.py:73` 仍为 `la candela`。

### 2. KIT §9 的 p7 SVG 哈希已过期（文档项，随重渲染一并刷新，不单独成问题）

- KIT §9 记 `p7-sprache.svg: 96c3b2142176c2f214f80288554c11f292d721994f46446fe278ac26d96d7406`（23:00 渲染值）；磁盘实测 `5889d69f7222626dcb528b21958a4bdeb7833362d9ef48a2b67fcbb7b062634d`。其余 7 张 SVG 哈希与 KIT 一致。
- 重渲染后 KIT §9 的 print/web SHA、文字层字节（现 46,663）与 p7 SVG SHA 均须按实测刷新；§7/§8 的 23:00 门禁值为历史快照，修后以新一轮门禁值为准。

## 1. 同步核验（fix1–fix4 五层对照，core-de fix4 成品为对照）

| 核验项 | 源码 | SVG | print/web PDF | .text.md |
|---|---|---|---|---|
| fix1 Donnerstag ×3（:169/:181/:241） | ✓ 3 处，旧串 0 | ✓ 4 处（含 P3 电影句） | ✓（分栏断行提取，逐行核实 3 处 + P3 句） | ✓ 4 行 |
| E1 560,92 定性句（:157 Beschlussempfehlung / Drucksache 21/9062 / 555,94） | ✓ | ✓（Beschlussempfehlung 1、Drucksache 1） | ✓（Beschlussempfehlung 1、Drucksache 断行在位、Wer 560,92 ×2） | ✓ |
| E1 P7 金句 7（:121） | ✓ 引句逐字一致，gloss `560,92 non è la decisione.` | ✓ | ✓（P7 卡面在位） | ✓（:1512） |
| E2 DFB-Pokal 将来时（:151 `wird … gespielt`） | ✓ | ✓ 1 | ✓（逐页 sorted 文本在位） | ✓（断行在位；flat 计数 0 为导出格式属性，sync-check 已裁定） |
| E3 Bundesrat（:160 18. Dezember 全会、同意非必需、只能 Einspruch） | ✓ | ✓ 1 | ✓ | ✓（18. Dezember 2 处） |
| E3 Q91 键 A（:253，注 `la data è fissata`） | ✓ | ✓（P8 答案区 1） | ✓（`la data è fissata` 1） | ✓（`91. A (la data è fissata)`） |
| E4 Pfeil（:45/:123；本版形态 `der Pfeil — la freccetta`） | ✓ | ✓（`la freccetta` 2） | ✓（`la freccetta` 2） | ✓（`la freccetta` 2） |
| fix3 手球（:150 `Deutschland spielt am Freitag`） | ✓ | ✓ 1 | ✓（分栏穿插提取，逐段核实） | ✓ |
| fix4 P5 框题（:35 `WRAPPED & DSCHUNGELCAMP` 23pt） | ✓ | ✓ 1 | ✓（P5 卡面无溢出） | — |
| R2 Kerze（:73 `la candela`） | ✓ | ✓ | **✗ 仍为 `luce di cera`（问题 1）** | ✓ |
| 旧串残留 | `Mittwoch, dem 10.` / `wurde … gespielt` / `spielte am Freitag` / `Darts-Wurf` / `aus dem Entwurf ist falsch` / `muss sich noch … befassen` / `Wer den Entwurf zitiert` / `luce di cera` 源码 + SVG + .text.md 均为 0；PDF 中仅 `luce di cera` 1 处（问题 1），其余 0 | — | — | — |

- 注：本版 E4 的德语词为 `der Pfeil`（核心为 `der Wurfpfeil`，词框德语 gloss）；本版词框译作读者语 `la freccetta`、Q75 答案注同，语义即修复后含义，sync-check 已裁定两形态均成立，不构成未同步。`der Wurfpfeil` 字面在本版 0 处属预期。

## 2. 150 题逐题重推（全部正确）

- 编号连续 1–150，无缺重（p8.py extract：150/150；compare vs 核心：CLEAN，missing=[]、extra=[]、keydiff=[]；.text.md 答案附录 150 条，Q150 为开放写作题）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150。级别：A2 68 / B1 69 / B2 13（重数核实，与 KIT 一致）。
- 逐题复核要点（全部重算/重推通过；与 round1/round2 独立复核一致）：
  - 算术：63+3,80=66,80；3,80×12=45,60；13.12.−2 天=11.12.；20.12.−13.12.=7 天；49→58=+9；58→63=+5；63→66,80=+3,80；3500 kWh×1,95 ct×1,19≈81 €/年；1,95 ct×1,19≈2,3 ct。
  - 比较级：Q56 mehr（24>23）、Q57 später（17:30>15:30）、Q58 früher（飞镖周五 20:00 早于周日 17:30 顶赛）、Q59 mehr（10>8）。
  - 语法：Q93 wurde（被动）、Q94 ob、Q95 sucht、Q96 beginnt、Q101–112 词场/复合词/sollen/虚拟式、Q113–120 动词变位（zündet/endet/backt/schaut/beginnt/spielt/wird/denkt nach）、Q133–140 句序与主动句改写、Q145–149 对话人称（zünde/machst/warte/backe/gehe）全部正确。
  - Q99 `Mindestmaß`：欧洲最低税率 1 €/MWh = 0,1 ct/kWh，`Das europäische Mindestmaß liegt bei 0,1 Cent` 成立。
  - Q100：词框给单数 Kilowattstunde，答案为复数 Kilowattstunden，答案页明确注“(Plurale)”——属词框原形+屈折常规做法，不列为问题。
  - P8 范文 «Meine Woche im Advent» 独立数词：100 词，与标注一致（逐句重数：9+10+7+10+8+9+9+13+11+8+6）。
  - P7「本周金句」8 句逐字对 P1–P6 原文核对，全部逐字一致，页码标注正确（含同步后新句 7「Wer 560,92 zitiert, zitiert einen alten Stand.」）。
  - P7 Fehlerklinik 四组错/对全部正确：sinken/senken、der Advent（das Adventswochenende 例外正确）、die Steuer 单复数、动词第二位。
  - 意大利语讲解层：全部 gloss、题干、题型名、P8 简析逐条读过，除问题 1 外无德语残留简析，意大利语拼写/语法无误；P7 导语「corrispondono al livello della loro rubrica」措辞略生硬但意思清楚（round2 备注 2，不列为问题）。

## 3. 全部日期与星期核查（`date`，Europe/Berlin）

星期–日期配对全部正确：

| 日期 | 星期（文中） | 核实 |
|---|---|---|
| 2026-11-27 | Freitag | ✓（预算表决日） |
| 2026-11-29 / 30 | Sonntag / Montag | ✓（第一主日 / 同意截止日） |
| 2026-12-02 | Mittwoch | ✓（Wrapped 发布日，见 §5） |
| 2026-12-04 | Freitag | ✓（Chanukka 首夜；手球德国–瑞典） |
| 2026-12-06 | Sonntag | ✓（手球德国–塞尔维亚） |
| 2026-12-07–13 | Mo–So | ✓（Wochenplan 全周） |
| 2026-12-08 / 09 | Dienstag / Mittwoch | ✓（手球、欧冠） |
| 2026-12-10 | Donnerstag | ✓（fix1 三处 + P3 电影上映日） |
| 2026-12-11 | Freitag | ✓（德甲、飞镖开幕、第八支 Chanukka 烛） |
| 2026-12-12 | Samstag | ✓（Chanukka 结束） |
| 2026-12-13 | Sonntag | ✓（第三主日、Luciafest、冬季两项首场大众出发） |
| 2026-12-18 | Freitag | ✓（Bundesrat 全会；见 §4） |
| 2026-12-20 / 21 | Sonntag / Montag | ✓（第四主日、手球决赛日/圣诞假期首日；下期预告） |
| 2026-12-23 / 24 | Mittwoch / Donnerstag | ✓（十州 23 日、巴伐利亚 24 日假期） |

## 4. 事实逐项新鲜核查（2026-12-02 检索，公开来源）

全部核实无误（Wrapped 见 §5 待填项）：

- **预算**：2026-11-27（周五）90 分钟终辩后通过，555,94 Mrd. €，316:260，无弃权，两名 CDU 议员投反对票，比 2026 年多 31,40 Mrd. €；560,92 Mrd. € 为草案阶段旧数；21/9062 为 Haushaltsausschuss Beschlussempfehlung 文号之一——bundestag.de（namentliche Abstimmung 316:260、无弃权、21/9062 在列）、dpa-AFX（317 票为已更正误报，316 为准）。
- **电力税**：20,50→1 €/MWh，家庭 2,05→0,1 ct/kWh（含增值税约 2,3 ct），仅限 2027 年（至 2027-12-31）；2027 年预算内 Steuermindereinnahmen 4,98 Mrd. €——bundestag.de hib、deutsche-energien-partner.de（Stand 01.12.）。
- **Bundesrat（E3 新事实）**：下次全会 2026-12-18（周五）；ZfK：Bundesrat 最迟 12-18 审议；Begleitgesetz 为 Einspruchsgesetz，同意非必需、只能 Einspruch——bundesrat.de（1070. Sitzung 20.11.；下次 Sitzung 18.12.）、ZfK、deutsche-energien-partner.de。
- **Deutschlandticket**：49（2023-05）→58（2025-01）→63（2026-01）→66,80（2027-01）；10.12.2026 前退订、10 月 15 日前订户须 11 月 30 日前同意续订否则 12 月 31 日终止——round1/round2 已核（deutschlandticket.de、bahn.de），本轮数字未变。
- **德甲第 13 轮**：Hamburg–Schalke 周五 12-11 20:30；周六 15:30 四场（Paderborn–Elversberg、Köln–Leipzig、Stuttgart–Union、Dortmund–Augsburg）、18:30 Gladbach–Frankfurt；周日 Mainz–Freiburg 15:30、Hoffenheim–Bayern 17:30、Bremen–Leverkusen 19:30；MD11 后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22——DFB Datencenter（13. Spieltag）、bundesliga.com、Ziggo（更新 30.11.）。
- **欧冠第 6 轮**：Bayern–Slavia、Man. United–Leipzig（12-08 21:00）、Dortmund–Inter、Stuttgart–Lille（12-09 21:00）；MD5 后积分 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6——round1/round2 已核，本轮赛程未变。
- **女子手球欧锦赛**：F 组布拉迪斯拉发，德国–瑞典 12-04、德国–塞尔维亚 12-06、斯洛伐克–德国 12-08，皆 18:00；前二进卡托维兹主轮；半决赛 12-18、决赛 12-20；队长 Antje Döll——ARD/kicker/handball-world.news/Dyn（2026-12-02  fresh）。
- **冬季两项 Le Grand-Bornand**：12-10–13，追逐赛周六 12-12，大众出发周日 12-13（女子 12:15）；Hochfilzen 12-04–06——round1/round2 已核。
- **飞镖世锦赛**：2026-12-11 开幕，Alexandra Palace Great Hall，每场次 5000+ 观众，卫冕冠军 Luke Littler，九名德国选手创纪录，首晚 20:00——round1/round2 已核。
- **DFB-Pokal**：16 强 12-01–02 八场，四分之一决赛 2027 年 2 月——round1/round2 已核。
- **Dschungelcamp 2027**：第 20 季、18 集史上最长、2027 年 1 月、RTL 至今零确认（2026-12-02 仍无确认：realitystar.de「Auch eine offizielle Bestätigung … steht weiterhin aus」；1und1「RTL hat die Besetzung bisher nicht bekannt gegeben」）；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer，文中已明确标注“未证实传闻”——新传闻名（Jochen Horst、Edda Pilz 等，12-02 新增）不影响文中三名的表述。
- **Chanukka 2026**：12-04 日落开始、12-12 周六夜幕结束，第八支烛 12-11（周五），两安息日、36 支烛+Schamasch——round1/round2 已核（hebcal、chabad）。
- **圣诞假期**：21 日五州、23 日十州、24 日巴伐利亚——round1/round2 已核（KMK）。
- **电影**：「Der Kater mit Hut」德国 2026-12-10 上映，动画片，华纳——berlin.de（Filmstart 10.12.26）、Kinopolis（Start 10.12.2026）、insidekino。
- **图片出处**：P1 纽伦堡 19 世纪石版画、P3 Borrani 都灵银质 Chanukkia（约 1830，CC0）、P4 DVIDS 美军足球赛（2010）、P5 Kepler《Im Lande des Christkinds》（1903）、P7 Highsmith 国会图书馆阅览室、P8 瑞士–法国（1905），署名与 KIT §5 一致。

## 5. 卡面目检（8/8，1 处缺陷即问题 1）

逐页查看渲染图 `cards/*.png`（均为 12-01 22:59 渲染）：

- P1：干净；头版、555,94 框、Blitzquiz Q7–10 完整；页脚 Pagina 1 di 8。
- P2：干净；F1 修复处目检确认：RECHNEN 分隔线已在「Besucherzahlen.」末行之下；三处 Donnerstag 在位；页脚 Pagina 2 di 8。
- P3：干净；电影句「Am Donnerstag, dem 10. Dezember」正确；Chanukkia 图 + 出处完整；页脚 Pagina 3 di 8。
- P4：干净；手球句「Deutschland spielt am Freitag」与 DFB-Pokal 将来时在位；赛程表完整；页脚 Pagina 4 di 8。
- P5：干净；fix4 框题「WRAPPED & DSCHUNGELCAMP」23pt 无溢出；「der Pfeil — la freccetta」在位；Wochenplan 完整；页脚 Pagina 5 di 8。
- P6：干净；E1 560,92 句与 E3 Bundesrat 句在位；价格走势图 49/58/63/66,80 完整；页脚 Pagina 6 di 8。
- P7：**缺陷**：工具箱「die Kerze = una luce di cera」已印出（即问题 1）；其余金句（含新句 7）、诊所、读者园地、下期预告完整；页脚 Pagina 7 di 8。
- P8：干净；答案附录 1–150 完整（「91. A (la data è fissata)」、「75. Pfeil (la freccetta)」在位）；范文 100 词；页脚 Pagina 8 di 8。

## 6. 标准门禁（本轮独立重跑，日志在 `scratch-de-it-round3/`）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline | **8/8 SVGs byte-identical**（副本重建，repointed files: none；p7 复现值为修复后 SHA `5889d69f…`，源码→SVG 一致） |
| freeze.py diff（核心 vs 本版） | rc=0；新增拉丁串 334 条（意大利语讲解+答案注释，预期内）；新增 CJK 字符 6 个，全为 U+3000 全角空格分隔符（P1 3、P8 3） |
| p8.py extract | 150/150（parse: joined） |
| p8.py compare | **CLEAN**（missing=[]、extra=[]、keydiff=[]） |
| occlusion_audit.py | 自检 OK（6 类 planted 全触发，clean controls 静默）；本版 **0 flags** |
| boxtitle_check.py | **0 DEFECT, 0 OBSERVE, 0 marginal**（28 titles, 230 body lines） |
| spill_sweep.py | **0 SPILL, 73 OBSERVE**（候选均为 ABOVE/SIDE 等非 spill 类别，与 sync 口径一致） |
| sweep_text_overflow_de.py | **0 flags**（右缘 >1890 或 y>2690） |
| print/web 文字层 | pdftotext 各 46,663 字节，逐页 8/8 完全一致；`-layout` 模式各 106,445 字节亦逐字节一致；web PDF 8 页、带文字层 |
| P8 答案最小字号 | **9.75 pt**（≥ SOP §1.1 下限 9.75 pt，与核心同值） |
| TO-FILL 字面 | py 0 / svg 0 / textmd 0 |

注：门禁全绿不等于定稿——门禁跑的是当前 SVG（已修复）与当前 PDF（未重渲染）；PDF 与卡片的滞后（问题 1）不在门禁覆盖范围内，由本轮五层对照与卡面目检查出。

## 7. 已知裁决与待填项（不重议、不列为问题）

1. de 核心 ABSTRACT「555.94 亿欧元」10 倍错——填数轮统一修；本版 ABSTRACT.txt 未动、无此错。
2. 手球句尾措辞差异（本版「die Ergebnisse stehen noch aus」vs 核心「die Ergebnisse erscheinen in VOL.8」，同步前已存在，填数轮统一修核心措辞时一并同步）。
3. KIT §6 的 9 项 TO-FILL（MD12 赛果、DFB-Pokal 赛果、手球赛果、Wrapped 确认、飞镖抽签、Hochfilzen 赛果、Bundesrat 日期/结果、真实来信、MD12 后积分表）仍为 KIT 级占位，源码/SVG/文本导出中无字面残留，正文只写赛程/预告 +「Ergebnis steht bei Redaktionsschluss noch aus」披露句，按填数流程在 VOL.8 前处理，不属本轮问题。
4. **Wrapped 确认（TO-FILL 第 4 项）本轮新鲜进展**：Spotify Wrapped 2026 已于今日 2026-12-02 正式发布（9to5Mac、Consequence、delamar「seit dem 2. Dezember offiziell verfügbar」、NME、Engadget 多源一致；全球头名 Bad Bunny）。文中预测日期（12 月 2 日，周三）证实正确；但「Spotify hat bis jetzt kein Datum genannt」「ausdrücklich eine Prognose, keine Bestätigung」等表述在刊期（12-07–13）将已过时。填数轮须按 TO-FILL 第 4 项把表述翻为已确认状态（日期与答案键不变：Q65 A、Q128 B 仍为 2. Dezember）。
5. 「约 60% 用 KI 工具」一句的来源调查针对 2025 年圣诞季（Google/Ipsos，2025-10–2026-01）；文中现在时表述属概括性写法，数字本身与来源一致，不列为问题（round1/round2 同）。
6. W49 承诺兑现核查：第三主日 12-13 ✓（P1/P2/P3）、预算表决结果 ✓（P1/P6，W49 草案数已纠正）、手球欧锦赛继续 ✓（P4/P5）。

## 修复指向（供协调员）

1. 重渲染 de-it：取渲染锁 → `render.py` → `tools/webpdf.py` → 复跑 §6 全部门禁（freeze baseline/diff、p8 extract/compare、occlusion、boxtitle、spill、sweep、印/网文字层逐页一致、P8 字号）→ 刷新 KIT §9（三产物 SHA、文字层字节、p7 SVG SHA）→ 再派一轮全量校对。渲染前核对 `content7.py:73` 仍为 `la candela`；源码无须再改。
2. 填数轮：按 KIT §6 逐项填数，含 Wrapped 表述翻为已确认（§7.4）与 Bundesrat 12-18 结果。
3. 除问题 1–2 外，本轮未发现任何须改动的内容；其余各层（源码、SVG、.text.md、门禁、事实、日期、卡面 P1–P6/P8）均已验过。
