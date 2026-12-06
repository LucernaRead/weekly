# 2026-w50-es-zh-tw 校对报告 · 第 6 轮

- **版**：`production/2026-w50/2026-w50-es-zh-tw/`（西班牙语目标 × 繁體中文读者）
- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对员**：独立校对员（第 6 轮；round5 T1/T2 回归 `.text.md` 手工并回后重校），2026-12-05（只读；未改任何版文件）
- **校对对象**：`production/2026-w50/2026-w50-es-zh-tw/`（print PDF / web PDF / `.text.md` / `ABSTRACT.txt` / 8 张 SVG + 8 张卡片），round5 T1/T2 修复后版本
- **对照**：`production/2026-w50/core-es/`（核心 fix4 重渲染后，print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）
- **依据**：仓库 SOP.md 全文（本地 commit 1462daca 为准）§8 校对闭环；修复依据 `FIX-LOG.md`（2026-12-05 一节）+ `hidden_files/w50/scratch-es-ko-zh-tw-textmd-fix/WORK-LOG.md`；本轮为全量校对，不信任第 1–5 轮的任何结论，逐项重做。
- **校对范围**：8 页 SVG + 8 张渲染卡 + print/web 双 PDF + `.text.md` + `ABSTRACT.txt`；150 题 p8 全量解析 + 重点题逐题独立重推；全部机械门禁只读重跑；`.text.md` 修复前后逐行比对（修复前备份 vs 新档）。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ko-zh-tw-round5-6/`
  （`run_gates_round56.py`、`gates-round56-zh-tw.log`、`gates-zh-tw.json`、`freeze-diff-zh-tw.json`、`p8-extract-zh-tw.json`、`p8-compare-zh-tw.json`、`occlusion-zh-tw.json`、`sweep-round56.log`、`WORK-LOG.md` 均存于此）

## 结论：定稿（本轮零问题）

round5 的 2 项缺陷 T1/T2 已全部修好（§二）；es-sync-C 同步 6 项全部在位（§三）；150 题抽查重推全对（§四）；8 卡逐页目检干净（§六）；全部门禁通过（§五）。观察项见 §七，均非问题。导出器根治待办见 §八——警告已在位，不报为本版缺陷。

---

## 一、文件身份核对

| 文件 | 实测 | 与 FIX-LOG / KIT §9 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-es-zh-tw.pdf` | SHA-256 `4d309d8760cfc8a87e9d100fb430e4505b2b003329b73fc5474e5f630760cefd`，3,951,509 B | 一致 |
| web PDF `La-Lucerna-VOL7-es-zh-tw-web.pdf` | SHA-256 `2c461f012daf0ed4b2f648aa374358cf0a0077394908a243d1c08d08144effac`，879,597 B | 一致 |
| `2026-w50-es-zh-tw.text.md` | SHA-256 `cac26ce8e41294627a3ff48743c3c0891bbc20dfaadeabd6b44bf4967b93daca`，45,932 B，2,134 行，首行 `# 2026-w50-es-zh-tw` | 一致（修复后新值） |
| 8 张 SVG 哈希（12 位前缀） | P1 `8d7039c6b7df`、P2 `6d5dac85bb8b`、P3 `2ab0f09f7746`、P4 `ea6418da58d6`、P5 `1f6cceaff4ed`、P6 `01a3e44cff45`、P7 `a597194a8b73`、P8 `95bbe5172cfa` | 与 KIT §9 逐一一致 |
| `ABSTRACT.txt` | 一行繁體中文，无 ASCII 双引号，内容与本期相符（见 §七） | — |

- PDF/SVG 与 round5 实测逐字节相同（未动）；`.text.md` 仅 T1/T2 两处修复（§二）。
- SVG 变化范围：仅 P1/P2/P3/P8 与改前快照不同（预期四处）；P4–P7 与改前逐字节相同（逐文件 SHA-256 核对）。

---

## 二、round5 T1/T2 修复核验——两处均已修好

### T1——P4 赛程表副标题并回表头

- **并回行在位**：新 L753 `LA JORNADA 16　LOS DIEZ PARTIDOS　第16輪十場比賽（賽程，賽果待填）`（全角空格 U+3000 分隔），与 2026-12-01 复位行 L694 逐字一致。
- **碎片单独行已消失**：`16輪十場比賽（賽程，賽果待填）` 全文仅 1 处（并回行内）；单独行 0 处。
- **上下文**：并回行后即首场赛程 `VIE 11 · 21:00`；顺序正确。
- **PDF 文字层为准**：print/web 双 PDF P4 文字层均单行读出 `LA JORNADA 16 LOS DIEZ PARTIDOS 第16輪十場比賽（賽程，賽果待填）`；`.text.md` 并回行归一化（U+3000→半角空格）后与该行一致。

### T2——P6 图表标题后半句并回表头

- **并回行在位**：新 L1225 `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`，与 2026-12-01 复位行 L1131、zh-cn L1134 逐字一致。
- **碎片单独行已消失**：`la mayoría absoluta es 176` 全文仅 1 处（并回行内）；单独行 0 处。
- **上下文**：并回行后为 TO-FILL 结果框，再后为图表标签 `EL CONGRESO　escaños`；顺序正确。
- **PDF 文字层为准**：print/web 双 PDF P6 文字层均单行读出 `EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176`；`.text.md` 并回行归一化后与该行一致。

### 其余内容逐行不变

- 修复前备份（`2026-w50-es-zh-tw.text.md.before`，45,929 B / 2,137 行）与新档行多重集差 = 删 5 行（`LA JORNADA 16`、`LOS DIEZ PARTIDOS　第`、`16輪十場比賽（賽程，賽果待填）`、`EL CONGRESO: 350 ESCAÑOS`、`la mayoría absoluta es 176`）、增 2 行（两处并回行），即本次修复本身，无其他 hunks。

---

## 三、es-sync-C 同步核验——全部在位，旧串 0 残留

| 同步项 | 源码 | SVG | `.text.md` | print | web |
|---|---|---|---|---|---|
| D3 `de Laura Alvea y José F. Ortuño`（`de Paz Vega` → 0） | 1 处新 / 0 处旧 | 1/0 | 1/0 | 1/0 | 1/0 |
| BREVES `El jueves 10, nuevo director. (Página 3)`（旧行 → 0） | 1/0 | 1/0 | 1/0 | 1/0 | 1/0 |
| N1 `EL PUENTE　各地放假一覽`（`COMUNIDAD A COMUNIDAD` → 0） | 1/0 | 1/0 | 1/0 | 1/0 | 1/0 |
| D4-1 新 RAE 段 `no se presenta a la reelección` / `segunda votación entre Inés` | 各 1/0 | 各 1/0 | 各 1/0 | 各 1/0 | 各 1/0 |
| D4-3 Q41 题干 `la dirección se decide entre`、键 `41. B` | 各 1 处 | 各 1 处 | 各 1 处 | 各 1 处 | 各 1 处 |
| P3 图注 CW-8（zh-tw 由 CW 改为 CW-8） | `caption(p, ix, 481, CW - 8,` 1 处；`CW,` 0 处 | — | — | 图注首行右缘 1346.4pt ≤ 栏右缘 1396.5pt | 同 print |
| 旧串 7 处合计 | 全部 0 命中 | 全部 0 | 全部 0 | 全部 0 | 全部 0 |
| Q75 `75. jugar` / `jugando` | — | 1/0 | 1/0 | 1/0 | 1/0 |

- Q41 注：`12月10日第二輪投票決出新院長`——源码 1 处；`.text.md` 1 处（L1872 单行）；print/web 文字层各 1 处；P8 PDF 该行 span 重建（`41. B — 12` + `月` + `10` + `日第二輪投票決出新院長`，y0 1039.0–1043.2pt，同一行），下一行即 `42. B —`，无续行、无溢出；P8-keys 末行下缘 1905.2pt ＜ 底限 1920pt（余 14.8pt）；人名 Fernández-Ordóñez 与 Cebrián 在题干西语选项与 P3 新段末句中均在位；未缩短的直译全串 0 命中。
- N1 gloss：`各地放假一覽` 原样保留（源码 1 处、SVG 1 处、`.text.md` 1 处、print/web 各 1 处）；print PDF 实测 gloss 右缘 644.1pt，框右缘 720.75pt，余量 **102.2px**（与 round5 实测逐值一致）；卡面目检标题一行收进奶油框内（见 §六）。
- 改前既有问题：round4 的 D3、B1、N1 已由本次同步全部修好（与 round5 结论相同）。

---

## 四、150 题抽查重推（p8 全量解析 + 重点题独立重推）

- `tools/p8.py extract`：本版 P8 **150/150**（编号 1–150 连续无缺重）。
- `tools/p8.py compare`（vs 核心 fix4 P8）：**CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，与预期一致——翻译题答案按读者语重定向）。
  - 137. `El martes es la Inmaculada. → ___`，键 `週二是聖母始胎無玷瞻禮。`（译法正确）
  - 138. `El lunes hacemos puente en Madrid. → ___`，键 `週一我們在馬德里連假。`（`hacemos puente` = 連假，译法正确）
- 重点题独立重推（以 P1–P7 正文事实为准，不抄 P8；日期以 Europe/Madrid 校历核对）：
  - Q1–30 全对：Q1 `7`、Q2 `23`、Q3 `16`、Q4 `22`、Q5 `350`、Q6 `176`、Q7 C、Q8 B、Q9 A、Q10 B、Q11 `7` / Q12 `8` / Q13 `3` / Q14 `31` / Q15 `diciembre`、Q16–20 现在完成时、Q21 B、Q22 A、Q23 C、Q24 B、Q25–28 配对 c/a/b/d、Q29 Verdadero、Q30 Falso（与 ko 版逐项相同，见 ko round5 §四）。
  - Q31 Verdadero（RAE 12 月 3 日周四确有投票，正文 `La RAE vota a su director el jueves 3.`；2026-12-03 经校历核为周四）；Q41 B（新题干：12 月 10 日第二轮在 Fernández-Ordóñez 与 Cebrián 之间决出新院长）；Q42 B（《Trinidad》12 月 4 日週五上映，2026-12-04 经校历核为週五）；Q45 `La RAE vota a su director el jueves 3.`；Q62 `La segunda ronda de la Copa ha empezado el 1 de diciembre.`；Q75 `jugar`；Q83–100 全对（Q83 B=176、Q84 A=350、Q85 C、Q86 B=4 天、Q87 C=24 天、Q88 B、Q89 B、Q90 A、Q91 C=3%、Q92 B、Q93 B=68,2%、Q94 A、Q95 C、Q96 B、Q97 `escrutinio` / Q98 `escaños` / Q99 `mayoría` / Q100 `pacto`）；Q113 A / Q114 B / Q115 A / Q116 B（114 `es` 为金句原句、115 `empieza`、116 B 週二——12 月 8 日经校历核为週二）；Q126 C（176）/ Q127 B（18:00 已投票 68,2%，正文在位）/ Q128 C（新词典 99,990 词条，正文在位）；Q145–149 全为 A（`décimo / cuesta / 22 / mercado / cierra`，与正文一致）。
  - Q150 范文：P8 SVG 逐节点数出 **99 词**，与纸面标注「99 词」一致。
- 其余题未逐题重推（本轮任务为抽查重推；round4 已做 150/150 全量重推且除三项核心级问题外零问题；本次修复只动 `.text.md` 两行，SVG/双 PDF 与 round5 逐字节相同——抽查重推覆盖全部被同步触动的题与 P6 图表题组）。

---

## 五、门禁复跑（只读，全部重跑）

| 门禁 | 复跑结果 |
|---|---|
| `tools/freeze.py diff`（vs 核心 SVG） | 通过，rc=0：新增 CJK 1,017 字、新增拉丁串 7 条（繁體讲解层，预期内）；长于 30 字符的移除串仅 P8 1 条（`75. jugar — dejar de + infinitivo`，核心版注释被本版 `75. jugar — dejar de + 不定式` 替代）；**无西班牙语正文句被移除** |
| `tools/p8.py extract --total 150` | 通过：**150/150** |
| `tools/p8.py compare`（vs 核心 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（预期） |
| `tools/occlusion_audit.py` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `tools/boxtitle_check.py` | **32 标题、346 正文行、0 DEFECT、0 OBSERVE、0 marginal** |
| `tools/spill_sweep.py` | **29 框、110 候选、0 SPILL、110 OBSERVE**（逐条过目：均为框题、图注、下节标题等已知观察项，无新增缺陷） |
| `sweep_text_overflow`（栏头扫查） | **0 flags**（right > 1890 或 y > 2690） |
| print/web PDF 文字层 | 通过：`pdftotext` 各 **46,879 字节，逐字节一致**；PyMuPDF 逐页比对 8/8 相同；各 8 页 |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt） |
| TO-FILL 残留 | **22 处**（17 × `[TO-FILL]` + 5 × `[TO-FILL — …]`），SVG / `.text.md` / print / web 四处一致；分布 P1 7、P4 3、P6 12 |
| `.text.md` 顺序核查 | T1/T2 两处已修（§二）；其余与修复前备份逐行一致 |

---

## 六、8 页逐卡目检（`cards/*.png` 逐页看过；另有 P1 BREVES / P2 N1 / P3 D3-D4 / P8 Q41 四处核对）

| 页 | 目检结果 |
|---|---|
| P1 `p1-portada.png` | 干净：BREVES LA RAE 行单行在框内；头条、五大看点、TO-FILL 框、页脚均无重叠/溢出；快问 7–10 在位 |
| P2 `p2-vida.png` | 干净：框题 `EL PUENTE 各地放假一覽` 一行在框内；O3 孤括号仍在（round5 已记，非阻塞）；中部留白带（O4，继承自核心） |
| P3 `p3-cultura.png` | 干净：D4 新 RAE 段完整三句；D3 `de Laura Alvea y José F. Ortuño` 在位；Teatro Real 照片+图注正常（首行右缘 1346.4pt）；Q41 题干三选项完整 |
| P4 `p4-deporte.png` | **卡面干净**：表头 `LA JORNADA 16 LOS DIEZ PARTIDOS 第16輪十場比賽（賽程，賽果待填）` 为完整一行；10 场赛程表完整；C-1 `del 15 al 17` 在位 |
| P5 `p5-juventud.png` | 干净：Q75 桥接句在位（含 dejar de 提示）；TIKTOK EN CIFRAS 框数字完整；中部留白带最大（O4） |
| P6 `p6-afondo.png` | **卡面干净**：`EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176` 表头一行为卡面正确；TO-FILL 结果框在位；350/176 柱状图与 1 天/4 天/24 天时间线正确 |
| P7 `p7-lengua.png` | 干净：金句 8 条+页码在位；读者来信明确标注为编辑部示例、承诺顺延 VOL.8；祈祷书图片+图注正常；下期预告 VOL.8 在位 |
| P8 `p8-ejercicios.png` | 干净：Q113–150 题干与 RESPUESTAS 参考答案区完整，无重叠；Q41 注一行在位；Q137/138 繁體中文在位；范文 99 词标注在位；羽毛笔图片+图注正常 |

round5 非阻塞观察结转（均非问题）：O1 页眉繁體化（已裁定接受）、O2 KIT §2 措辞、O3 P2 孤括号、O4 各页中部留白带。

---

## 七、繁體中文讲解层核查 + 观察项

- **简体字探查**：对全部 8 个 SVG + `.text.md` 做简体字探查（探查字与 round5 同表）：**0 命中**。
- **Q137/138**：繁體中文译文正确（见 §四）。
- **页眉**：8 页页眉译为「西班牙語週報」，而 zh-cn 姊妹版保留英文页眉——round2 O1，协调员已裁定按现状接受，非问题。
- **KIT §2 表述**：P8 章节标题仍为西班牙语，仅类型标签/讲解/答案简析为繁體中文——round2 O2，措辞不精确，非内容问题。
- **ABSTRACT.txt**：一行繁體中文，无 ASCII 双引号，内容与本期相符：`La Lucerna 西班牙語週報：11 月 29 日大選官方結果、十二月連假、聖誕彩券 El Gordo、歐冠與 GTA VI，150 道 A2–B2 練習題，附全部答案。`
- **P8 练习题在 `.text.md` 中行交错**：`.text.md` P8 练习区题号呈 A/B 栏行交错（如 113、126、114、127、115、128、116…），修复前备份同款、两版同款；每题题干+选项本身连续完整，内容无增减、无错位，print PDF / SVG 顺序正确。属导出器栏位读取顺序特性，不列为缺陷（与 ko 版同款）。
- **P6 胜者句与填数的一致性**：填数轮填入官方最终数字时须复核 P6 胜者句，只认 JEC / Interior 最终公布（与 round5 观察项相同）。
- **趋势快照类数字**（TikTok 标签量、圣诞消费调查）：与 round5 相同，未独立重验，仅核对内部一致性，无矛盾。

---

## 八、导出器根治待办（已确认在位，不报为本版缺陷）

- 本次 T1/T2 修复只改 `.text.md`，未修导出器；下次任何重导出（同步重渲染、重导脚本）都会再次丢失本修复、两处缺陷原样复发——2026-12-01 的手工复位就是这样被本次同步重导出覆盖的。警告已写入本版 `FIX-LOG.md`（2026-12-05 一节）与 `WEEKLY-KIT.md` §13，本轮核实两处均在位。
- 治本须修导出器节点顺序（另派任务，本轮不做）；重导出前须先修导出器。本项不影响本版定稿——本版当前文件本身零问题。

---

## 九、结论

- **本版定稿。** 本轮全量校对零问题（round5 的 2 项缺陷 T1/T2 已修好并复核通过）。
- 本报告不改源码、不重渲染、不 commit、不 push、不发 Discord、不跑 insert.py、不取渲染锁、未动核心文件、未手改 index.json、未预写 TO-FILL、未直接 import `content*.py`、未碰其他周、未碰其他版。定稿后 insert / commit / push 由协调员按流程执行。
