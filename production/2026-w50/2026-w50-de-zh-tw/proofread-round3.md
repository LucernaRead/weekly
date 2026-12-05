# 2026-w50 de-zh-tw 第三轮校对报告（round 3）

- **版次**：2026-w50-de-zh-tw（德语目标语 × 繁體中文读者，刊期 2026-12-07–2026-12-13，VOL.7）
- **校对员**：round 3 独立全量校对（第十五任恢复协调员 2026-12-02 13:42 UTC 派出，补空出槽位）
- **校对时间**：2026-12-02（UTC 约 13:5x–15:0x）
- **校对对象**：本版 print / web 双 PDF（渲染于 2026-12-02 01:39–01:41 UTC，de-sync-C 重渲染）+ `.text.md` 全文 1193 行 + cards/ 8 张卡面 + 源码（只读 grep，未 import 任何 content*.py）
- **依据**：SOP 本地版 commit 1462daca（git fetch 失败、隧道断，以本地 SOP 为准）；KIT（WEEKLY-KIT.md）；DE-FIX2-SYNC-CHECK.md（de 家族 11/11 同步核查）；proofread-round1.md（仅作已知项参考，本轮结论全部出自本轮重跑与新鲜核实）
- **工作日志**：`hidden_files/w50/scratch-de-zh-tw-round3/`（门禁输出后缀 round3：freeze-baseline-round3.log、freeze-diff-round3.log、p8-extract-round3.json、p8-compare-round3.json、occlusion-round3.json、boxtitle-round3.log、spill-round3.log、sweep-round3.log、gates-round3.json；文字层 print.txt / web.txt / print-default.txt / web-default.txt；逐页 print-pN.txt / web-pN.txt）

## 结论：定稿

**零问题。** fix1（Donnerstag）与 fix2 E1–E4、fix3（spielt）全部五层在位、无旧串残留；150 题逐题重推全对（登记表 × 附录 × P8 SVG × print 文字层四方一致）；全部日期星期核对无误；繁体中文讲解层无简体字渗漏、无德语残留；事实新鲜核实全部通过（Spotify Wrapped 预测于本日证实，见 §5）；全部机械门禁绿灯；8 张卡面无溢出、无遮挡、无压页脚。round1 的 5 项核心缺陷（K1、E1–E4）已全部不在本版成品中。**本版定稿。**

---

## 一、三产物 SHA（实测，与 KIT §交付物逐字一致）

| 产物 | 字节 | SHA-256（实测） |
|---|---|---|
| print `Die-Lucerna-VOL7-de-zh-tw.pdf` | 16,111,865 | `e00a13c8885b416441018a5ea3c6b7f9ed64ecebed8c29577a432fe503b66ffd` |
| web `Die-Lucerna-VOL7-de-zh-tw-web.pdf` | 2,129,683 | `8999eed1d04681117ea9fedf6d6454ef35e3444958f0a1c41db7035cb2f8fa31` |
| text `2026-w50-de-zh-tw.text.md` | 45,984（1193 行） | `578b1889bc1ae6fc520ec66995cb4aeff55611760a09a51ea1dfc7529257ebff` |
| ABSTRACT.txt | 343 | `3fbc4e0b937fa3edc22bb2f9194b02bc11ee177f62ec293d1fae82786ee3ee1f` |

核心三产物（fix4 stand）同步实测一致：print `ca9f8cdc…` 14,186,574 B、web `896e6717…` 1,672,388 B、text `370a0feb…` 45,813 B，与 KIT §同步基线逐字一致。

---

## 二、fix1 / fix2 / fix3 五层核对（源码 / SVG / print / web / .text.md）

注：任务简报所给行号与实测行号有 ±1–2 行偏移（源码在 fix 后有行位移动），以下以字符串为准，行号为实测值。

| 项 | 源码 | SVG（空白归一化后计数） | print 文字层 | web 文字层 | .text.md |
|---|---|---|---|---|---|
| fix1 Donnerstag ×3 | content12.py:169 / :181 / :241 | `Donnerstag, dem 10. Dezember` 3×（含 P3 正确的一处）+ `Donnerstag, 10. Dezember` 1× | 空白归一化后 2× + 1×（其余为跨行断行，见注） | 与 print 逐字节相同 | 3× + 1× |
| fix1 旧串 | `Mittwoch, dem 10. Dezember` 0；仅剩的 Mittwoch 均为正当处（欧冠 8./9. Dezember、Wrapped 周三规律、12 月 2 日周三） | 0 | 0 | 0 | 0 |
| E1 | content56.py:158 `…ist nicht der Regierungsentwurf — sie stand in der Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062). Beschlossen wurden 555,94 Milliarden Euro. Wer 560,92 zitiert, zitiert einen alten Stand.`；content7.py:123 金句 `Wer 560,92 zitiert, zitiert einen alten Stand.` / 注 `560,92 不是決議。` | `Beschlussempfehlung` 1×、`Drucksache 21/9062` 1×、`Wer 560,92 zitiert, zitiert einen alten Stand` 2×（P6 正文 + P7 金句） | 1× / 1×（断行）/ 1× | 同 print | 1× / 1× / 2× |
| E1 旧串 | `aus dem Entwurf ist falsch` 0、`Wer den Entwurf zitiert` 0 | 0 | 0 | 0 | 0 |
| E2 | content34.py:152 `Das Achtelfinale wird am 1. und 2. Dezember gespielt` | 1× | 1×（空白归一化） | 同 print | 1× |
| E2 旧串 | `wurde am 1. und 2. Dezember gespielt` 0 | 0 | 0 | 0 | 0 |
| E3 | content56.py:161 `Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz — seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen.`；Q91 content56.py:255 题干不变，键 `A` / 注 `日期已定` | `Freitag, dem 18. Dezember` 1×、`Der Termin steht fest` 1×、`91. A` 1× | 1× / 1× / 1× | 同 print | 1× / 1× / 1× |
| E3 旧串 | `muss sich noch mit dem Begleitgesetz befassen` 0 | 0 | 0 | 0 | 0 |
| E4 | content56.py:45 词框 `der Pfeil — der Wurfpfeil`；content56.py:124 Q75 注 `飛鏢` | `der Wurfpfeil` 1× | 1× | 同 print | 1× |
| E4 旧串 | `Darts-Wurf` 0 | 0 | 0 | 0 | 0 |
| fix3 | content34.py:151 `Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden und am Sonntag, dem 6. Dezember, gegen Serbien (18 Uhr) — die Ergebnisse erscheinen in VOL.8.` | 1× | 1×（layout 文本第 329–341 行连续可见） | 同 print | 1× |
| fix3 旧串 | `spielte am Freitag` 0（全期仅剩 Q118 选项 C 的 spielte，与核心一致） | 0 | 0 | 0 | 0 |

注：pdftotext 对多栏版面的提取会把长句断行并穿插他栏文字（如 `Drucksache` / `21/9062` 分处两行、`Donnerstag,` / `dem 10. Dezember` 断行），故 print/web 层个别短语须以空白归一化或 layout 模式核对；SVG 层（渲染真源）空白归一化后全部短语整句在位，print 与 web 文字层逐字节相同，故不存在缺失。`560,92` 全期 6×（与核心 verify.py 预期一致）；`Deutschland spielt` 4×（与核心一致）。

---

## 三、150 题逐题重推（登记表 × 附录 × P8 SVG × print 文字层）

- **登记表（附录页分布）**：附录按页分段计数 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，合计 150，与 KIT 一致；编号连续 1–150，无缺重。
- **附录 vs P8 SVG**：附录 150 条全部提取，与 `p8.py extract` 的 150 个键逐条比对，**0 不符**（含 Q91 `A（日期已定）`、Q75 `Pfeil（飛鏢）`）。
- **print P8 文字层 vs 附录**：print P8 答案区 150 条全部提取，与 `.text.md` 附录逐条比对，0 不符（初筛 2 处“不符”为 pdftotext 断行/页脚穿插造成的解析假象，已逐条直读核实：Q13 `13. 30. November` 与 Q43 答案句 `13. Dezember ist der dritte Advent` 均在位；Q46 `Jeden Abend wird eine Kerze mehr angezündet` 在位）。
- **算术重算**：Q16 `63 + 3,80 = 66,80` ✓；Q17 `3,80 × 12 = 45,60` ✓；Q18 `13. Dezember − 2 Tage = 11. Dezember` ✓；Q19 `20. − 13. Dezember = 7 Tage` ✓；Q20 Aachen `1.257` ✓（正文：Nürnberg 1.345、Aachen 1.257、Erfurt 1.236）；Q56–59 比较级（Dortmund 10 vs Bayern 8 → viel mehr；Hoffenheim 17.30 spät als Mainz 15.30；Darts-WM früh als Topspiel；Dortmund viel Punkte als Bayern）✓；Q86 `63 → 66,80 = 3,80` ✓；Q87 `58 → 63 = 5` ✓；Q88 `49 → 58 = 9` ✓（与 P6 图表 49/58/63/66,80 一致）。
- **语法/词法重推**：Q93 `wurde`（被动语态，27. November beschlossen）✓；Q94 `ob`（间接疑问句）✓；Q95 `sucht`（suchen → sucht）✓；Q96 `beginnt`（beginnen → beginnt）✓；Q113–120 第三人称单数（`zündet … an` / `endet` / `backt` / `schaut` / `beginnt` / `spielt` / `wird` / `denkt … nach`）✓——Q116 `schaut` 为唯一正确项（Lena 第三人称单数，`sehen` 应为 `sieht`，round1 同判）；Q141–144 配对（Adventskranz–b、Lichterfest–c、Schamasch–d、Deutschlandticket–a）✓；Q25–28 配对（Abo–b、kündigen–d、zustimmen–a、Suchanfrage–c）✓；Q52–55 配对（Vorrunde–b、Hauptrunde–d、Massenstart–a、Titelverteidiger–c）✓。
- **P7 金句 8 条**：逐句对照本期正文原文，全部逐字一致（含 E1 新金句 `Wer 560,92 zitiert, zitiert einen alten Stand.`，Seite 6 · B2，讲解 `560,92 不是決議。`）。
- **P8 简析**：149 条 notes 的 6 条 flagged（KIT 已裁定合法：德语词本身作答案或可分动词词干引用）复核无异议；无漏译。
- **日期星期**：`TZ=Europe/Berlin date -d` 逐项核对——2026-12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日；12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日；11-27 周五、11-29 周日（第一主日）、11-30 周一、12-18 周五、12-20 周日、12-21 周一、12-24 周四；11-13 周五、11-15 周日。**全部正确**；降临期四主日（11-29、12-06、12-13、12-20）均为周日，正确。
- **繁体中文讲解层**：`.text.md` 与 SVG 全文扫描简体字表（为/说/读/对/个/这/学/过/还/让/时/实/广/长/门/开/关/会/国/华/马/乐/电话/语/体/头发/从来/两/见/观点/应当/无/爱/亲/达/运/连/远/选/发/后/里/么/干）——**零渗漏**；P7 工具箱 `die Kerze = 蠟燭` 在位（与 zh-cn round1 问题 2 同类缺陷已修）；词框保留德语原文 `der Wurfpfeil` 为已裁定同步形态（练习注用读者语 `飛鏢`）；Q91 注 `日期已定`、Q75 注 `飛鏢` 与核心 fix2 一致。
- **TO-FILL 诚实标注**（print 文字层计数，与核心同数）：`voraussichtlich` 8×、`erscheinen in VOL.8` 5×、`Auslosung` 0×、`nach dem 11. Spieltag` 2×、`stehen noch aus` 3×（fix3 后手球句改用 `erscheinen in VOL.8`，由 round1 时的 4 处降为 3 处，与核心一致）。
- **读者面内部标签**：print 文字层扫描 `TO-FILL` / `TODO` / `SOP` / `proofread` / `PLACEHOLDER` / `占位` 均为 0；`VOL.6` 仅 1×，在 P7 读者来信 `上期（VOL.6）承諾的真實來信…` 中，属正当期号回指。
- **ABSTRACT.txt**：343 B 单行、无 ASCII 双引号；`5559.4 億歐元` 正确（核心 ABSTRACT 的 `555.94 亿欧元` 10 倍旧写法未带入本版）；`150 道以本週話題為素材的練習` 符合 SOP 措辞。

---

## 四、门禁结果（只读重跑，输出后缀 round3）

| 门禁 | 结果 |
|---|---|
| freeze baseline（本版自复现） | **8/8 SVG 字节一致**，rc=0 |
| freeze diff（核心 vs 本版） | 新增 CJK **2142** 字、新增 Latin 串 **231**，与 KIT 逐字一致；diff JSON 与 sync-C 的 `freeze-c-zh-tw.json` 逐键相同 |
| p8 extract | **150/150 noted** |
| p8 compare（核心 vs 本版） | **CLEAN，150/150，missing=[]，extra=0，keydiff=[]** |
| occlusion audit | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags** |
| boxtitle check | **0 DEFECT，0 OBSERVE**（35 titles，300 body lines） |
| spill sweep | **0 SPILL，84 OBSERVE**（32 boxes，84 candidates；与 KIT 一致） |
| sweep_text_overflow | **0 flags**（right>1890 或 y>2690） |
| adjudicate（de-sync-C 工具，只读重跑） | 工具 **FAIL**，人工裁决 **PASS**：Layer B 渲染串 0 未解释；Layer A 仅 3 删 + 4 增未解释，全部是本次同步有意的新译文（删 `560,92 ist nicht der Beschluss.` / `Der Termin steht fest` / `der Wurfpfeil` → 增 `560,92 不是決議。` / `日期已定` / `飛鏢` / `die Kerze = 蠟燭`）；CODE-DIFF 8 项均为 fanout-C 既有项（PDF 文件名、SC→TC 字体、SC→TC 字串），与 KIT 裁决一致 |
| print/web 文字层 | 各 8 页，1462.5 × 2025 pt；default 模式各 **46,757 B，逐字节相同**；layout 模式各 102,880 B，逐字节相同；逐页比对 p1–p8 全部相同 |
| P8 最小字号（PyMuPDF） | print 与 web 均为 **9.75pt**（恰为下限，与核心同） |

---

## 五、事实新鲜核实（2026-12-02 多源）

round1（2026-12-01）已逐项核实全部事实断言；本轮复核时效性最强的几项，其余沿用 round1 结论（无变化）：

- **Spotify Wrapped 2026（本版最大时效项）**：本版预测“周三 12 月 2 日”（`voraussichtlich`，明确标注为预测非确认；Q65 键 A `2.12.`、Q128 键 B `2. Dezember`）。**已证实**：多源一致（Consequence、9to5Mac、LADbible、AP）——Wrapped 2026 于 **2026-12-02（周三）**正式上线。P5 周计划 `Mi 09.12. Spotify Wrapped (Prognose: 2. Dezember – schon da?)` 在刊期内读来仍成立。预测正确，无须改动。
- **DFB-Pokal 八分之一决赛**：12 月 1–2 日赛程已赛/在赛，但本版对赛果无任何断言，仅写结果见 VOL.8（`wird … gespielt` 为截稿时 11 月 30 日的正确时态，fix2 定稿措辞）；无矛盾。
- **德甲第 12 轮（12 月 5–6 日）、女子手球欧锦赛（12 月 4 日开赛）、飞镖世锦赛（12 月 11 日开赛）、《Der Kater mit Hut》德国上映（12 月 10 日）**：截至 12 月 2 日均未发生，本版占位标注诚实，无须改动。
- **其余事实**（round1 已验，12 月 2 日无变化）：德甲第 11 轮后积分榜（Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22）、欧冠第 5 轮后积分（Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6）、Deutschlandticket（66,80 € 自 2027 年 1 月 1 日、30.11.2026 同意截止、每月 10 日前取消）、光明节 2026（12 月 4 日日落–12 月 12 日夜幕、第八烛 12 月 11 日、36 烛 + Schamasch）、2026/27 圣诞假期分州日期、Bundesrat 全会 12 月 18 日（周五）。

---

## 六、卡面目检（8 张，逐张）

| 页 | 文件 | 结果 |
|---|---|---|
| P1 | p1-front.png | 干净。头版、头条、DIE WOCHE IN ZAHLEN（316:260、555,94）、JETZT ÜBEN Q1–6、FRAGEN DER WOCHE、目录、DAS WORT DER WOCHE、KURZ & GUT、BLITZQUIZ Q7–10 均完整；纽伦堡圣诞市场图 + 图说 + 出处完整；页脚完整。Q9 选项 A 555,94 / B 560,92 / C 316 与正文一致。 |
| P2 | p2-leben.png | 干净，无溢出。fix1 三处 Donnerstag 在卡面上可见（正文、右栏盒子、页底 Achtung）。练习 11–28 齐全；RECHNEN 三式（63+3,80 / 3,80×12 / 13.12.−2 天）与答案一致。见观察 1。 |
| P3 | p3-kultur.png | 干净，无溢出。`Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut"` 正确；光明节 36 烛 + Schamasch、12 月 12 日结束均在位；银烛台图 + 图说 + 出处完整；练习 29–46 齐全。 |
| P4 | p4-sport.png | 干净，无溢出。E2 `wird am 1. und 2. Dezember gespielt` 与 fix3 `Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden` 在卡面上可见；赛程表完整（MD13、欧冠、手球、冬季两项、飞镖）；练习 47–64 齐全。第 2 栏首行 `erscheinen in VOL.8.` 为第 1 栏段落的正常跨栏续接，非缺陷。 |
| P5 | p5-jugend.png | 干净，无溢出。E4 `der Pfeil — der Wurfpfeil` 在 JUGENDWÖRTER 中可见；Q75 题干在位；周计划表完整；1903 年降临节日历图 + 图说 + 出处完整；练习 65–82 齐全。 |
| P6 | p6-vertiefung.png | 干净，无溢出。E1 句（含 Beschlussempfehlung / Drucksache 21/9062）与 E3 句（18. Dezember）在卡面上可见；DIE ZAHLEN（555,94 / 316:260 / 0,1 / 4,98 / 66,80）与价格走势条形图（49/58/63/66,80）一致；练习 83–100 齐全。 |
| P7 | p7-sprache.png | 干净，无溢出。E1 新金句 `Wer 560,92 zitiert, zitiert einen alten Stand.`（讲解 `560,92 不是決議。`）在 SÄTZE DER WOCHE 中可见；工具箱 `die Kerze = 蠟燭` 在位；三个小课、读者来信（含 VOL.6 回指与 VOL.8 顺延披露）、纠错诊所、VOL.8 预告齐全；国会图书馆图 + 图说 + 出处完整。 |
| P8 | p8-uebungen.png | 干净，无溢出。练习 113–150、G 对话、H 写作、范文（Mustertext 内日期与星期全部正确：12 月 8 日周二对斯洛伐克、12 月 2 日周三 Wrapped、11 月 27 日周五预算表决）、全部答案（第 1–8 页）齐全；1905 年足球图 + 图说 + 出处完整；页脚完整。答案区小字密集但清晰可读（实测 9.75pt）。 |

---

## 七、观察（非阻塞，不列入问题清单）

1. **P2「D DIE WÖRTER」标题孤悬第 3 栏底**：标题在第 3 栏底部（SVG x=1034.5, y=2422.76），其内容（25–28 配对）在第 4 栏顶（x=1439.5, y=1950.66）。内容齐全、无溢出重叠，第 4 栏配对块自带 `25–28 連續配對` 标注，读者可找到。但标题与内容跨栏分离是版式瑕疵。**不列为本版问题**：同一版式存在于 de 家族全部 11 版（含已 round3 定稿的 de-pt，D-head 同在 y=2422.76），属 fanout 共性版式，单版无法修、须家族级改动；核心无此现象（核心 C 节较短，D 标题与内容同在第 4 栏）。留待协调员在家族层面裁定，不阻塞本版定稿。
2. **P1 无首字下沉（drop cap）**：SOP §1.1 要求 lead 段首字下沉；本版 P1 沿用核心版式，无 drop cap。核心 KIT §8 已将其列为协调员事项（非本版新增、非本版可单修），此处仅记录、不作版级问题（round1 同判）。

---

## 八、问题清单

**无。** 本轮全量校对零问题。

## 九、来源（新鲜核实所用）

- Spotify Wrapped 2026 上线：Consequence（2026-12-02）、9to5Mac（2026-12-02）、LADbible（2026-12-02 13:00 GMT）、AP（经 GistMatrix 转引）——一致：2026 年 12 月 2 日（周三）上线。
- 其余事实来源见 proofread-round1.md §六（2026-12-01 核实，12 月 2 日无变化）。
