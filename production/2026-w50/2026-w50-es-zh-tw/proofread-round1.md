# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 繁體中文讀者版（2026-W50）· 第一轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-zh-tw/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-zh-tw.pdf`（3,950,325 B）、web PDF `La-Lucerna-VOL7-es-zh-tw-web.pdf`（878,081 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-zh-tw.text.md`（45,630 B，1,891 行）、`ABSTRACT.txt`
- **校对员**：独立校对员（第 1 轮，与构建者无关），本轮只认渲染成品；未改源码、未重渲染、未 commit、未 push、未跑 insert、未发 Discord
- **校对日期**：2026-11-30
- **依据**：SOP 全文（以仓库 `SOP.md` 为准，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范）；核心 `production/2026-w50/core-es/` 及其 round2 校对报告（0 问题定稿）；构建者 KIT 仅作参考，全部结论自行核验
- **结论：本轮完整全量校对发现 0 个内容问题——建议定稿（填数前版本）。**22 处 TO-FILL 填数后须按核心 KIT §6 流程重渲染并再做完整一轮校对，见 §六。

---

## 一、机械门禁复跑结果（独立复跑，非轻信 KIT 输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| 文件哈希与 KIT §9 核对 | 通过：print / web PDF / 文本导出 SHA-256 与字节数与 KIT §9 **逐个一致**（print `a213148d…`、web `ed299c2f…`、text.md `9bcd038a…`）；8 个 SVG 哈希 12 位前缀与 KIT §9 **逐个一致**（P1 `d0daf0f89011`、P2 `e769d3b4f290`、P3 `79e039fd498d`、P4 `0b7f3ab73361`、P5 `6b9a6b6c8b6a`、P6 `01a3e44cff45`、P7 `a597194a8b73`、P8 `838d4c984651`） | 本轮实测 |
| `tools/freeze.py diff`（vs 核心已发 SVG） | 通过：P1–P7 西班牙语正文零改动（见 §二）；P8 差异为 38→150 题重编号所致（见 §二） | 日志 `scratch-es-zhtw-proof1/freeze-diff.log`、`.json` |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | 日志 `scratch-es-zhtw-proof1/p8-extract.log` |
| `tools/p8.py compare`（vs 重建核心 baseline P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题答案按读者语重定向，见 §四） | 日志 `scratch-es-zhtw-proof1/p8-compare.log`；baseline 取 `scratch-es-fix/freeze-verify/build-copy/svg/p8-ejercicios.svg`（与核心 PDF 一致的修复后重建值；KIT §7 所称 `freeze-base2/build-copy/` 目录已不存在，见 §七注） |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | 日志 `scratch-es-zhtw-proof1/occlusion.log`、`.json` |
| print/web PDF 文字层（PyMuPDF） | 通过：均为 **45,402 字节**，逐字节一致；均为 8 页，1462.5 × 2025 pt；TO-FILL 各 22 处 | 本轮实测 |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全页最小 span），≥ SOP §1.1 下限 9.75 pt；与核心同值 | 本轮实测（PyMuPDF） |
| TO-FILL 残留 | **22 处**，SVG / PDF 文字层 / 文本导出三处一致；分布 P1 7、P4 3、P6 12（与核心 round2 分布一致） | `grep -o TO-FILL` 逐 SVG、逐 PDF 页计数 |
| 文本导出重导比对 | 通过：`extract_text2_fanout.py` 从当前 SVG 重导，与已发 `2026-w50-es-zh-tw.text.md` **逐字节一致**（SHA-256 `9bcd038a…`） | 日志 `scratch-es-zhtw-proof1/reexport.log`、`.text.md` |
| REG 分布（构建者 `reg-zh-tw.json`） | 通过：共 150 题；A2 47 / B1 75 / B2 28；按版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38；按题型 完成句子 47、單選 51、詞彙配對 12、判斷對錯 9、造句 7、句型轉換 6、克漏字單選 13、翻譯 4、寫作 1；题号 1–150 无缺重 | 本轮实测（与 KIT §1 逐项一致） |
| 范文词数 | 通过：从 print PDF 文字层提取范文全文，`len(split()) == 99` | 本轮实测 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zhtw-proof1/`（`freeze-diff.log`、`.json`、`p8-extract.log`、`p8-compare.log`、`occlusion.log`、`.json`、`reexport.log`、`.text.md`）。

---

## 二、西班牙语正文冻结核查（freeze，逐句级）

`freeze.py diff`（`--json` 全量移除/新增串逐条核对）：

- **P1、P2、P4、P5、P6**：唯一移除的拉丁串是每页页眉 `LUCERNA SPANISH WEEKLY`，新增拉丁串为 0。西班牙语正文、标题、表格、练习题干在 SVG 文本节点级**逐字节未动**。
- **P3**：另有移除 `belén `、`· el estreno `、新增 `estreno `、`· el`——均为同一行重排造成的节点切分变化（繁体讲解变长改了换行点）。已在两版 SVG 中核对：`belén`、`estreno` 出现次数与上下文在核心与本版**完全相同**，词本身未动。
- **P7**：另有移除 `(Página N)` ×8（8 处金句页码引用，改为繁体 `（第N頁）`，见 §五）、`hielo `、`· alumbrado `、`· mogging/maxxing `、`· pista de`，新增 `alumbrado `、`mogging/maxxing `、`· pista de hielo`——同为节点切分变化。已核对：`pista de hielo`、`alumbrado`、`mogging/maxxing`、`hielo`（核心与本版 P7 各 1 次）在本版完整存在。
- **P8**：移除 40 条、新增 171 条拉丁串，全部是答案区由核心已发 P8 的 38 题（编号 1–38）改为本版全卷 150 题（编号 1–150）所致；句子本身与核心重建 baseline 逐条相同（`p8.py compare` CLEAN，见 §一）。核心已发 `svg/p8-ejercicios.svg` 只印 38 题是核心侧 stale 文件问题（KIT §7 已说明：13:56 有人单跑 `content8.py` 覆盖所致；核心 PDF 不受影响），**不是本版问题**，本版未动核心任何文件。

结论：西班牙语正文冻结成立；扩散层只动了中文讲解层、页眉与 P8 答案重编号。

---

## 三、全文通读（`2026-w50-es-zh-tw.text.md` 全 1,891 行逐版读过）

- **150 题答案逐题重推**（题干→注册表键→印刷键）：全部正确。含核心 round1 修复点在本版的落地：F1 Q63「El sorteo ha enfrentado al Sestao con el Villarreal」、F2 答案 73 `exámenes`、F3 P2「22,2 metros」、F5 P5 标题与正文均为「tres semanas después」、F6/F7 Q60–Q64 全部为出版前已完成事实（欧冠 J5、皇马 5 胜、国王杯第二轮 12-01 已开始、11-23 抽签、皇马 J5 第一）、F8 P6「el escrutinio en cada mesa」与 Q89/Q94/Q97/Q86 术语区分一致。旧错句（「El Sestao elimina al Espanyol」「22,2.」「El Barça ha visitado Málaga」「un mes después」）在 SVG、PDF 文字层、文本导出中均为 0 命中。
- **配对题**：Q25–28（c/a/b/d）、Q52–55（b/d/a/c）、Q141–144（b/c/d/a）与释义逐项对应，无错配。
- **日期/星期**（`date`，Europe/Madrid）：12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-13 周日、12-22 周二、12-23 周三、11-29 周日、11-19 周四——与正文、练习、时间线全部一致。
- **算术**：选民总数 35,958,711＋2,769,645＝38,728,356 已验；11-29→12-23 共 24 天已验；350−176＝174 已验；68.2% 与「约 15 个百分点」与核心一致。
- **跨版引用**：P1→P2/P3/P4/P6、P2→P7、P3→P4、P4→P6 均指向正确版面；P7 金句 8 条页码引用（第1頁×2、第2頁×2、第3頁、第4頁、第5頁、第6頁）与核心 KIT §3 逐条一致；金句 8/8（正文 1 次＋P7 1 次，逐字相同）。
- **繁体中文讲解层**：通读无误。用词为台港惯用写法（連假、調假、梅利利亞、聖母始胎無玷瞻禮、馬槽、彩券、罪惡城市、年度代表字、即學即練、頭條、正式計票週、結果待填）；「梅利利亞」全版一致（P2 框＋答案 21；SVG 中一次跨行切分，词形完整）。
- **简体探针**：对 80 个简体专用字（让读说国学发头乐对为时习练词译证观图书写东车门问间还这过边达运连进远选马风云龙电话语计认议讲许论设试详请调课当会广产开关后从尽应声体处备复长）扫描文本导出＋全部 8 个 SVG，**零命中**。
- **Q137/138 翻译题**（见 §四）：答案为繁体中文译句，与题干逐句对应；Q137「週二是聖母始胎無玷瞻禮。」比核心的「周二是圣母节。」更完整，无误。
- **ABSTRACT.txt**：一行，繁体中文读者版摘要，无 ASCII 双引号；内容与本期一致（11 月 29 日大选官方结果、十二月連假、聖誕彩券 El Gordo、歐冠與 GTA VI，150 道 A2–B2 練習題，附全部答案）。

---

## 四、P8 答案键核对（keydiff 说明）

- `p8.py compare` vs 重建核心 baseline：CLEAN，keydiff=[137, 138]。已逐条核对：核心 137/138 的答案是简体中文译句（「周二是圣母节。」「周一我们在马德里连休。」），本版按读者语重定向为繁体中文译句（「週二是聖母始胎無玷瞻禮。」「週一我們在馬德里連假。」），译句本身正确；139/140 两版同为西班牙语句子，完全一致。keydiff 属预期重定向，不判失败。
- Q62 键在 P8 卡上跨行续行（「62. La segunda ronda de la Copa ha empezado el 1 de diciembre. —」＋续行「empezar → ha empezado」）：`p8.py` 计为 150/150，PNG 目检确认两行均在，键完整；构建者 keycheck 正则未接续行而报 MISSING 属工具正则局限，非印刷问题。Q60/63/64、Q139 亦有同类跨行续行，键均完整。
- P8 答案区按版面分隔符为繁体「— 第N版 —」8 个，与注册表页码逐题一致（keycheck 的 PAGE 比对除 Q62 外 0 差异）。

---

## 五、8 版卡片目检（逐张看过，非只看数字）

| 版 | 目检结果 |
|---|---|
| P1 | 顶栏、头条、五大看点、结果框（7 处 TO-FILL）、本周词、BREVES、闪电问答 Q7–10 均完整，无溢出、重叠、压页脚；「講解｜…」两行完整；插图投票箱与图注完整 |
| P2 | 各地放假一览、¿SABÍAS QUE…?、HABLAR DEL PUENTE、譯註、¿Y TÚ?、日期表、练习 A–D 均完整；「22,2 metros」在图上；中部留白带见 §六 F10 |
| P3 | Teatro Real 1853 照片与图注、EL GORDO 三数据框（第三条为新球数据，F4 已修）、EL GORDO 剧院框、¿Y TÚ?、练习 A–D 均完整 |
| P4 | 十场赛程表完整（10 场＋时间＋球场备注）、赛果 TO-FILL 注完整、练习 A–D 均完整；Q60–64 题干为已完成事实 |
| P5 | 标题与正文「tres semanas después」（F5 已修）、TIKTOK 数字框、PUENTE O EXÁMENES、¿Y TÚ?、练习 A–D 均完整 |
| P6 | 结果表（12 处 TO-FILL）、350 席图（176/174）、1/4/24 天图、时间线、LEER UN RESULTADO、练习 A–D 均完整；「el escrutinio en cada mesa」（F8 已修）在图上 |
| P7 | 三级语言点、易错诊所、本周单字、读者园地（含编辑部说明与 VOL.8 承诺）、8 条金句＋繁体译注＋页码引用、下期预告、祈祷书图片与图注均完整 |
| P8 | A–H 测评区、范文（99 词）＋天鹅钢笔图、答案区 150 题＋「— 第N版 —」分隔符均完整；答案 62/63/64/137/138/150 在图上逐行核对无误；无溢出、压页脚 |

---

## 六、观察（非阻塞，不计入问题）

- **O1（与姊妹版不一致，页眉）**：本版把每页页眉 `LUCERNA SPANISH WEEKLY` 译为「西班牙語週報」（8 页全部），而姊妹版 zh-cn 保留了英文页眉。两种做法作为版式家具均可接受，但两版不一致；KIT §2 未提及页眉改动。是否统一由协调员定夺，本轮不阻塞。
- **O2（KIT 措辞不精确）**：KIT §2 称 P8「題型名為繁體中文」，实际 P8 的 A–H 分区标题（COMPLETA LA CRÓNICA、PREGUNTAS GENERALES 等）仍为西班牙语，与核心、zh-cn 一致；为繁体中文的是各题题型标注（填空/造句/翻譯/寫作等）、说明文字、答案简析与分隔符。P1–P7 同为「西语分区标题＋中文说明」的设计，非内容问题，只需 KIT 措辞日后写准。
- **O3（排版小瑕）**：P2「各地放假一覽」框内「（週一上班：其餘地區）」换行后右括号单独成行。纯外观，不阻塞。
- **O4（留白带，继承核心 round2 F10）**：P2/P3/P5/P6/P7 中部留白带仍在（P5 最明显）。核心 round2 已定性为非阻塞版式观察、按原定处理未改；本版同 pattern，不阻塞。

---

## 七、备注

- **磁盘配额瞬时峰值**：本轮开工时一次 `mkdir` 报 `Disk quota exceeded`（EDQUOT），重试后成功；其后全部写盘正常。属已知瞬时峰值（AGENTS.md 2026-11-18 条），未影响校对。
- **KIT §7 所述 freeze-base2 重建目录不存在**：`scratch-es-fanout-C/freeze-base2/build-copy/svg/` 已不在磁盘上（日志 `freeze-base2.log`、`p8-base2.log` 仍在）。本轮改用 `scratch-es-fix/freeze-verify/build-copy/svg/`（核心修复后重建 baseline，与核心 PDF 一致）做 `p8.py compare`，结果 CLEAN；另用 `freeze.py diff` 直接对核心已发 SVG 复核西班牙语冻结。结论不受影响，但 KIT §9 所列门禁日志路径中该目录日后引用时需注意。
- **未做**：未改源码、未重渲染、未 commit、未 push、未跑 insert.py / lint、未发 Discord、未动核心文件、未预写 TO-FILL；`production/volumes.json` 未动。

---

**定稿建议**：本轮 0 个问题，建议本版（填数前）定稿。填数轮按核心 KIT §6 流程填入 P1 结果框（胜者须与 P6 正文一致：PP / Feijóo）、P6 结果表、P4 赛果后，重渲染并再做完整一轮独立校对，确认 TO-FILL 残留为 0。
