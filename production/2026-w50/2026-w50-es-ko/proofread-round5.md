# 校对报告 · 第 5 轮 — 2026-w50 西班牙语 × 韩语读者版（es-ko）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对员（第 5 轮；round4 D-new `.text.md` 手工并回后重校），2026-12-05
- 校对对象：`production/2026-w50/2026-w50-es-ko/`（print PDF / web PDF / `.text.md` / `ABSTRACT.txt` / 8 张 SVG + 8 张卡片），round4 D-new 修复后版本
- 对照：`production/2026-w50/core-es/`（核心 fix4 重渲染后，print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）
- 依据：SOP.md 全文（本地版 commit 1462daca）§8 校对闭环；修复依据 `FIX-LOG.md`（round4 D-new）+ `hidden_files/w50/scratch-es-ko-zh-tw-textmd-fix/WORK-LOG.md`；本轮为全量校对，不信任第 1–4 轮的任何结论，逐项重做。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ko-zh-tw-round5-6/`
  （`run_gates_round56.py`、`gates-round56-ko.log`、`gates-ko.json`、`freeze-diff-ko.json`、`p8-extract-ko.json`、`p8-compare-ko.json`、`occlusion-ko.json`、`sweep-round56.log`、`WORK-LOG.md` 均存于此）
- **结论：定稿（本轮零问题）。** round4 唯一的缺陷 D-new 已修好（§二）；同步 6 项全部在位（§三）；150 题抽查重推全对（§四）；8 卡逐页目检干净（§五）；全部门禁通过（§六）。观察项见 §七，均非问题。导出器根治待办见 §八——警告已在位，不报为本版缺陷。

## 一、文件身份核对（三产物 SHA 与 FIX-LOG / KIT §9 一致）

| 产物 | 大小 | SHA-256 | 与 FIX-LOG / KIT §9 |
|---|---|---|---|
| print `La-Lucerna-VOL7-es-ko.pdf` | 3,937,074 B | `a702587b52314a29f59e551a0cd04ef37d797d6a8f49904ddae3dfefd3fbfd55` | 一致 |
| web `La-Lucerna-VOL7-es-ko-web.pdf` | 673,377 B | `26d187c4ae0aba6127230e0ebd6cc24ee2228a5eca8c54ad67ed9c7c267711ba` | 一致 |
| `2026-w50-es-ko.text.md` | 49,582 B，2,655 行，首行 `# 2026-w50-es-ko` | `bdac141d26667bd046896ccd11a001c5c5e569419f23fb513ffcca026da545d0` | 一致（修复后新值） |
| 8 张 SVG 哈希（12 位前缀） | P1 `278ec07a1f02`、P2 `37ba8ca5c7c2`、P3 `b5c61867feff`、P4 `6554e2f7643f`、P5 `08ad0a2b0538`、P6 `ce6222b6871a`、P7 `08fa7de15e88`、P8 `f7d20f0e2cf0` | 与 KIT §9 逐一一致 | — |

- PDF/SVG 与 round4 实测逐字节相同（未动）；`.text.md` 仅 D-new 一处修复（§二）。
- 校对全程未改动任何版面文件（只读校对；本报告与 scratch 内的门禁文件除外）。

## 二、round4 D-new 修复核验——已修好

- **并回行在位**：新 L1510 `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`（全角空格 U+3000 分隔），与 zh-cn L1134、zh-tw 2026-12-01 复位行逐字一致。
- **碎片单独行已消失**：`la mayoría absoluta es 176` 全文仅 1 处（并回行内）；单独行 `la mayoría absoluta es 176` 0 处。
- **其余内容逐行不变**：修复前备份（`2026-w50-es-ko.text.md.before`，49,580 B / 2,656 行）与新档行多重集差 = 删 2 行（`EL CONGRESO: 350 ESCAÑOS`、`la mayoría absoluta es 176`）、增 1 行（并回行），即本次修复本身，无其他 hunks。
- **PDF 文字层为准**：print/web 双 PDF P6 文字层均单行读出 `EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176`；`.text.md` 并回行归一化（U+3000→半角空格）后与该行一致。
- **上下文**：并回行后即 TO-FILL 结果框，再后为图表标签 `EL CONGRESO　escaños`；顺序正确。

## 三、es-sync-C 同步核验——全部在位，旧串 0 残留

| 同步项 | 源码 | SVG | `.text.md` | print | web |
|---|---|---|---|---|---|
| D3 `de Laura Alvea y José F. Ortuño`（`de Paz Vega` → 0） | 1 处新 / 0 处旧 | 1/0 | 1/0 | 1/0 | 1/0 |
| BREVES `El jueves 10, nuevo director. (Página 3)`（旧行 → 0） | 1/0 | 1/0 | 1/0 | 1/0 | 1/0 |
| N1 `EL PUENTE　지역별 휴일 안내`（`COMUNIDAD A COMUNIDAD` → 0） | 1/0 | gloss 在位（见下）/0 | 1/0 | 1/0 | 1/0 |
| D4-1 新 RAE 段 `no se presenta a la reelección` / `segunda votación entre Inés` | 各 1/0 | 各 1/0 | 各 1/0 | 各 1/0 | 1/0 |
| D4-3 Q41 题干 `la dirección se decide entre`、键 `41. B` | 各 1 处 | 各 1 处 | 各 1 处 | 各 1 处 | 各 1 处 |
| P3 图注 CW-8（本版 FIX1 m1 已是 CW-8，同步只核验） | `caption(p, ix, 481, CW - 8,` 1 处；`CW,` 0 处 | — | — | 图注首行右缘 1346.4pt ≤ 栏右缘 1396.5pt | 同 print |
| 旧串 7 处合计 | 全部 0 命中 | 全部 0 | 全部 0 | 全部 0 | 全部 0 |
| Q75 `75. jugar` / `jugando` | — | 1/0 | 1/0 | 1/0 | 1/0 |

- Q41 注：`12월 10일 결선 투표에서 새 원장이 결정된다`——源码 1 处；`.text.md` 1 处；print/web 文字层各 1 处；P8 PDF 该行 span 重建（`41. B — 12` + `월` + `10` + `일결선투표에서새원장이결정된다`，y0 1039.0–1043.2pt，同一行），下一行即 `42. B —`，无续行、无溢出；P8-keys 末行下缘 1915.7pt ＜ 底限 1920pt（余 4.3pt，见 §七.1）；人名 Fernández-Ordóñez 与 Cebrián 在题干西语选项与 P3 新段末句中均在位；未缩短的直译全串 0 命中。
- N1 gloss：`지역별 휴일 안내` 原样保留（源码 1 处、`.text.md` 1 处、print/web 各 1 处；SVG 中按词拆为多个 `<text>` 元素，扁平化拼接后在位）；print PDF 实测 gloss 右缘 659.8pt，框右缘 720.75pt，余量 **81.3px**（与 round4 实测逐值一致）。
- D3 / BREVES：与 round4 结论相同，全部修好，无残留。

## 四、150 题抽查重推（p8 全量解析 + 重点题独立重推）

- `tools/p8.py extract`：本版 P8 **150/150**（编号 1–150 连续无缺重）。
- `tools/p8.py compare`（vs 核心 fix4 P8）：**CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，与预期一致——翻译题答案按读者语重定向）。
  - 137. `El martes es la Inmaculada. → ___`，键 `화요일은 성모 무염시태 대축일이다.`（译法正确）
  - 138. `El lunes hacemos puente en Madrid. → ___`，键 `월요일에는 마드리드에서 연휴를 보낸다.`（`hacemos puente` = 连休，译法正确）
- 重点题独立重推（以 P1–P7 正文事实为准，不抄 P8；日期以 Europe/Madrid 校历核对）：
  - Q1–30 全对：Q1 `7`（周一 7 日放假）、Q2 `23`（新议会 12 月 23 日成立）、Q3 `16`（宣布当选 8–16 日）、Q4 `22`（El Gordo 周二 22 日）、Q5 `350`、Q6 `176`、Q7 C（计票 4–7 日）、Q8 B（宣布 12 月 8 日开始）、Q9 A（新议会 12 月 23 日）、Q10 B（El Gordo 周二 22 日）、Q11 `7` / Q12 `8` / Q13 `3`（周四 3 日 San Francisco Javier）/ Q14 `31`（市场至 31 日）/ Q15 `diciembre`、Q16–20 现在完成时（`he votado / has viajado / hemos visto / ha encendido / han comprado`）、Q21 B（9 自治区+梅利利亚）、Q22 A（圣母节全国放假）、Q23 C（连休 4 天）、Q24 B（彩灯 11 月 21 日）、Q25–28 配对 c/a/b/d（`puente→c / festivo→a / Inmaculada→b / trasladar→d`）、Q29 Verdadero（第三支蜡烛周日 13 日）、Q30 Falso（El Gordo 是周二 22 日、非周日 13 日）。
  - Q31 Verdadero（RAE 12 月 3 日周四确有投票，正文 `La RAE vota a su director el jueves 3.`；2026-12-03 经校历核为周四）；Q41 B（新题干：12 月 10 日第二轮在 Fernández-Ordóñez 与 Cebrián 之间决出新院长）；Q42 B（《Trinidad》12 月 4 日周五上映，2026-12-04 经校历核为周五）；Q45 `La RAE vota a su director el jueves 3.`（组句语序正确）；Q62 `La segunda ronda de la Copa ha empezado el 1 de diciembre.`（现在完成时、12 月 1 日）；Q75 `jugar`；Q83–100 全对（Q83 B=176、Q84 A=350、Q85 C=pactar、Q86 B=4 天、Q87 C=24 天、Q88 B=只发官方数据、Q89 B=周日 29 日 20:00、Q90 A=按省分配、Q91 C=3%、Q92 B=provisional、Q93 B=68,2%、Q94 A=比 2023 高约 15 点、Q95 C=稳定有雾、Q96 B=8–16 日、Q97 `escrutinio` / Q98 `escaños` / Q99 `mayoría` / Q100 `pacto`）；Q113 A / Q114 B / Q115 A / Q116 B（113 `brillan`、114 `es`（金句原句）、115 `empieza`（12 月 1 日开始）、116 B 周二（12 月 8 日经校历核为周二））；Q126 C（176）/ Q127 B（18:00 已投票 68,2%，正文在位）/ Q128 C（新词典 99,990 词条，正文在位，209.000 为释义数、系干扰项）；Q145–149 全为 A（`décimo / cuesta / 22 / mercado / cierra`，与正文一致：`El décimo sigue a 20 euros`、抽奖周二 22 日经校历核为周二）。
  - Q150 范文：P8 SVG 逐节点数出 **99 词**，与纸面标注「99 词」一致。
- 其余题未逐题重推（本轮任务为抽查重推；round3 已做 150/150 全量重推且除 D3/BREVES 外零问题；本次修复只动 `.text.md` 一行，SVG/双 PDF 与 round4 逐字节相同——抽查重推覆盖全部被同步触动的题与 P6 图表题组）。

## 五、8 张卡片逐页目检（`cards/*.png`，1950×2700；另有 P1 BREVES / P2 N1 / P3 D3-D4 / P8 Q41 四处核对）

| 页 | 目检结果 |
|---|---|
| P1 | 干净：BREVES 框 LA RAE 行单行在框内；`del 15 al 17` 在位；TO-FILL 框完整；头条、五大看点、快问 7–10 均在位；无溢出/重叠/压页脚 |
| P2 | 干净：N1 框题 `EL PUENTE 지역별 휴일 안내` 一行收进奶油框；其余无溢出/重叠；中部留白带为核心布局（继承） |
| P3 | 干净：D4 新 RAE 段完整三句；D3 `de Laura Alvea y José F. Ortuño` 在位；Teatro Real 照片图注三行齐整、首行右缘 1346.4pt；Q41 题干三选项完整；Q31 `La RAE vota a su director el jueves 3.` 在位 |
| P4 | 干净：赛程表头 `LA JORNADA 16 LOS DIEZ PARTIDOS 제16라운드 열 경기(일정, 결과는 아직)` 一行在位；10 场赛程表完整；`del 15 al 17` 在位 |
| P5 | 干净：Q75 桥接句在位（含 dejar de 提示）；TIKTOK EN CIFRAS 框数字完整；无溢出/重叠 |
| P6 | 干净：`EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176` 表头一行为卡面正确；TO-FILL 结果框在位；350/176 柱状图与 1 天/4 天/24 天时间线正确；Q83 `La mayoría absoluta son... A. 350 · B. 176 · C. 174` 在位 |
| P7 | 干净：金句 8 条+页码在位；读者来信标注为编辑部示例；祈祷书图片+图注正常；下期预告 VOL.8 在位 |
| P8 | 干净：150 题全在版；Q41 注一行在位；答案区完整，150 条答案齐全，无重叠/压页脚；P8-keys 末行下缘 1915.7pt；范文 99 词标注在位 |

## 六、机械门禁（只读重跑，本轮实测）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（fix4 核心 SVG vs 本版） | rc=0；新增 CJK 3,405 字、新增拉丁串 94 条（韩语讲解层，预期内）；长于 30 字符的移除串逐项核查：P1 1 条（韩语讲解引用的西语词重排碎片 `4–7 — diciembre: el escrutinio general`）、P8 9 条（答案注释语言重定向：`102. has viajado…`、`75. jugar — dejar de + infinitivo` 等核心版注释被韩语注释替代）；**无一条西班牙语正文句被移除** |
| `p8.py extract --total 150` | **150/150** |
| `p8.py compare`（vs 核心 P8） | **CLEAN**；keydiff=[137, 138]（预期，见 §四） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | 43 titles、536 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| `spill_sweep.py` | 29 boxes、157 candidates，**0 SPILL**，157 OBSERVE（逐条过目：均为框题、图注、下节标题等已知观察项，无第二处溢出） |
| `sweep_text_overflow`（栏头扫查） | **0 flags**（right > 1890 或 y > 2690） |
| print/web PDF 文字层 | `pdftotext` 各 **50,040 字节，逐字节一致**；PyMuPDF 逐页比对 8/8 相同；各 8 页 |
| P8 答案最小字号 | PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt） |
| TO-FILL | **22 处**（17 × `[TO-FILL]` + 5 × `[TO-FILL — …]`），SVG / `.text.md` / print / web 四处一致（P1 7、P4 3、P6 12） |
| `.text.md` 顺序核查 | D-new 一处已修（§二）；其余与修复前备份逐行一致 |
| ABSTRACT.txt | 一行韩语摘要，无 ASCII 双引号，内容与本期相符 |
| 韩文汉字探查 | 本版 SVG 仅剩 3 个汉字，均在 P1 三色蛾 SVG `<title>` 元数据内（`三色蛾`，与核心同文、不可见）；其余 7 页 0 汉字 |

## 七、观察项（不计问题）

1. **P8-keys 余量仅 4.3pt**：keys 流末行下缘 1915.7pt，底限 1920pt。与 round4 相同（同步后 +9.3pt 所致，同行数）；仍在限内、run.py 0 FLOW OVERFLOW，但余量已薄；后续重排（尤其填数轮）须复核该值，不得再增行。
2. **P4 `.text.md` 表头 gloss 碎行**：`.text.md` L942–949 表头韩语 gloss 被导出器拆为 8 行短碎片。阅读顺序未错（碎片相邻、无他内容插入）、print PDF 同行读出正确，不列为缺陷；与 P2 框题在 `.text.md` L256 的折行同类，属导出器韩语断行特性。与 round4 §七.2 相同。
3. **P8 练习题在 `.text.md` 中行交错**：`.text.md` P8 练习区题号呈 A/B 栏行交错（如 113、126、114、127、115、128、116…），修复前备份同款、两版同款；每题题干+选项本身连续完整，内容无增减、无错位，print PDF / SVG 顺序正确。属导出器栏位读取顺序特性，不列为缺陷。
4. **P1 刊头日期墨迹至 1865px、P8 范文行贴边**：与 round4 观察项相同（核心同款刊头家具；范文行贴边未出框），不列为问题。
5. **P2/P5/P6/P7 中部留白带**：与 round4 观察项相同（核心布局），不阻塞。
6. **P6 胜者句与填数的一致性**：与 round4 观察项相同——填数轮填入官方最终数字时须复核 P6 胜者句，只认 JEC / Interior 最终公布。
7. **趋势快照类数字**（TikTok 标签量、圣诞消费调查）：与 round4 相同，未独立重验，仅核对内部一致性，无矛盾。

## 八、导出器根治待办（已确认在位，不报为本版缺陷）

- 本次 D-new 修复只改 `.text.md`，未修导出器；下次任何重导出（同步重渲染、重导脚本）都会再次丢失本修复、缺陷原样复发。警告已写入本版 `FIX-LOG.md` 与 `WEEKLY-KIT.md` §14（2026-12-05），本轮核实两处均在位。
- 治本须修导出器节点顺序（另派任务，本轮不做）；重导出前须先修导出器。本项不影响本版定稿——本版当前文件本身零问题。

## 九、结论

- **本版定稿。** 本轮全量校对零问题（round4 唯一缺陷 D-new 已修好并复核通过）。
- 本报告不改源码、不重渲染、不 commit、不 push、不发 Discord、不跑 insert.py、不取渲染锁——定稿后 insert / commit / push 由协调员按流程执行。
