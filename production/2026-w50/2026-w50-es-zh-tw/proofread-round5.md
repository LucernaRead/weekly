# 2026-w50-es-zh-tw 校对报告 · 第 5 轮

- **版**：`production/2026-w50/2026-w50-es-zh-tw/`（西班牙语目标 × 繁體中文读者）
- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对员**：独立校对员（第 5 轮；es-sync-C 同步后重校），2026-12-05（只读；未改任何版文件）
- **校对对象**：`production/2026-w50/2026-w50-es-zh-tw/`（print PDF / web PDF / `.text.md` / `ABSTRACT.txt` / 8 张 SVG + 8 张卡片），es-sync-C fix2+fix4 同步重渲染后版本
- **对照**：`production/2026-w50/core-es/`（核心 fix4 重渲染后，print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）
- **依据**：仓库 SOP.md 全文（本地 commit 1462daca 为准）§8 校对闭环；同步依据 SYNC-LOG（`hidden_files/w50/scratch-es-sync-c/SYNC-LOG.md`）+ 核心 FIX2/FIX4-LOG；本轮为全量校对，不信任第 1–4 轮的任何结论，逐项重做。
- **校对范围**：8 页 SVG + 8 张渲染卡 + print/web 双 PDF + `.text.md` + `ABSTRACT.txt`；150 题 p8 全量解析 + 重点题逐题独立重推；全部机械门禁只读重跑；`.text.md` 顺序 token 级 diff（改前 FIX-LOG 手修版 vs 新导出）
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-c-round2/`
  （`run_gates_round2.py`、`gates-round2.log`、`gates-zh-tw.json`、`freeze-diff-zh-tw.json`、`p8-extract-zh-tw.json`、`p8-compare-zh-tw.json`、`occlusion-zh-tw.json`、`sweep-round2.log`、`q41-line-probe.log`、`n1-measure.log`、`textmd-order-diff.log`、`view/`、`crops/` 均存于此）
- 文件名说明：任务书称本轮报告为 proofread-round2.md，但版目录内 `proofread-round2.md` 已存在（2026-12-01 同步前第 2 轮报告），覆盖会销毁审计历史；B 组同步后重校的先例（es-nl/es-pt）同样写的是下一顺序号（round4）。本轮按顺序号写为第 5 轮报告。

## 结论：未定稿（2 项缺陷，均为 `.text.md` 导出顺序回归；SVG/双 PDF 卡面均正确）

| # | 问题 | 位置 | 级别 | 状态 |
|---|---|---|---|---|
| T1 回归 | P4 赛程表副标题 `16輪十場比賽（賽程，賽果待填）` 脱离表头，落在正文与赛程表之间 | `.text.md` L754–767 | 回归（round3 已修、FIX-LOG 已复位，本次同步重导出后复发） | 待修 |
| T2 回归 | P6 图表标题后半句 `la mayoría absoluta es 176` 脱离表头，落在 TO-FILL 框之后 | `.text.md` L1227–1233 | 回归（同上） | 待修 |

**除上述 2 项外，本轮零新增问题。**round4 的 D3 + B1 + N1 已由本次同步全部修好（§二）；同步本身干净；150 题抽查重推全对；8 卡除两项 `.text.md` 缺陷外干净（缺陷只在 `.text.md`，卡面正确）；全部门禁除两项外全部通过。

---

## 一、文件身份核对

| 文件 | 实测 | 与 SYNC-LOG §5 / KIT §9 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-es-zh-tw.pdf` | SHA-256 `4d309d8760cfc8a87e9d100fb430e4505b2b003329b73fc5474e5f630760cefd`，3,951,509 B | 一致 |
| web PDF `La-Lucerna-VOL7-es-zh-tw-web.pdf` | SHA-256 `2c461f012daf0ed4b2f648aa374358cf0a0077394908a243d1c08d08144effac`，879,597 B | 一致 |
| `2026-w50-es-zh-tw.text.md` | SHA-256 `e9568549e3dcb34e371bf56d95b4a4249d61d07987eeadc71102c6b376b3e07c`，45,929 B，2,137 行，首行 `# 2026-w50-es-zh-tw` | 一致 |
| 8 张 SVG 哈希（12 位前缀） | P1 `8d7039c6b7df`、P2 `6d5dac85bb8b`、P3 `2ab0f09f7746`、P4 `ea6418da58d6`、P5 `1f6cceaff4ed`、P6 `01a3e44cff45`、P7 `a597194a8b73`、P8 `95bbe5172cfa` | 与 KIT §9 逐一一致 |
| `ABSTRACT.txt` | 一行繁體中文，无 ASCII 双引号，内容与本期相符（见 §七） | — |

- SVG 变化范围：仅 P1/P2/P3/P8 与改前快照不同（预期四处）；P4–P7 与改前逐字节相同（逐文件 SHA-256 核对）。

---

## 二、问题清单（含修法）

### T1 回归——P4 赛程表副标题脱离表头（`.text.md` 顺序错）

- **位置**：`.text.md` L754–767。
- **原文引用**（`.text.md` 新档）：
  ```
  L753 LA JORNADA 16
  L754 LOS DIEZ PARTIDOS　第
  L755 VIE 11 · 21:00
  ...（9 行赛程日期）
  L764 diciembre, ya con los cuatro equipos
  L765 de la Supercopa: Real Madrid,
  L766 Barcelona, Atlético y Real Sociedad.
  L767 16輪十場比賽（賽程，賽果待填）
  L768 Elche – Sevilla (abre la jornada 16)
  ```
- **证据**：
  1. 表头在 L754 被截断于 `第` 字（后半句缺失）；副标题碎片 `16輪十場比賽（賽程，賽果待填）` 出现在 13 行之后、赛程日期与 Supercopa 段落之后、赛场名之前——与 round3 T1 原文（「副标题脱离表头，落在正文与赛程表之间」）逐字同构。
  2. token 级 diff（改前 FIX-LOG 手修版 vs 新档）证实该碎片被**移动**了约 50 个 token：改前 L694 为完整一行 `LA JORNADA 16　LOS DIEZ PARTIDOS　第16輪十場比賽（賽程，賽果待填）`；新档中该行被拆为 `第`（L754）与碎片（L767）。
  3. print PDF 文字层同行读出正确：`LA JORNADA 16 LOS DIEZ PARTIDOS 第16輪十場比賽（賽程，賽果待填）`；P4 卡面目检表头为完整一行——缺陷只在 `.text.md`，SVG/双 PDF 正确。
- **根因**：FIX-LOG 的 T1/T2 修复是 2026-12-01 对 `.text.md` 的手工复位（未动源码、未修导出器）；本次同步重渲染后重导 `.text.md`（1,892 行 → 2,137 行），手工修复被重导出覆盖，缺陷原样复发。
- **修法**：将 `.text.md` L754 与 L767 两处合并为表头完整行（与改前 FIX-LOG 版 L694 同款）；治本须修导出器节点顺序（否则下次重导必复发）。只影响 `.text.md`，不动 SVG/双 PDF、不重渲染。

### T2 回归——P6 图表标题后半句脱离表头（`.text.md` 顺序错）

- **位置**：`.text.md` L1227–1233。
- **原文引用**（`.text.md` 新档）：
  ```
  L1227 EL CONGRESO: 350 ESCAÑOS
  L1228 [TO-FILL] votos / [TO-FILL] escaños ·
  L1229 PSOE: [TO-FILL] / [TO-FILL]
  L1230 Vox: [TO-FILL] / [TO-FILL] · Frente
  L1231 Amplio: [TO-FILL] / [TO-FILL] ·
  L1232 ¿Mayoría absoluta (176)? [TO-FILL]
  L1233 la mayoría absoluta es 176
  L1234
  L1235 EL CONGRESO
  ```
- **证据**：
  1. P6 SVG 同一视觉行有两个同 y 节点（y=1576）：`EL CONGRESO: 350 ESCAÑOS` 与 `la mayoría absoluta es 176`——两句本是一行表头；print PDF 文字层同行读出 `EL CONGRESO: 350 ESCAÑOS  la mayoría absoluta es 176`；P6 卡面目检表头为完整一行。
  2. `.text.md` 里后半句落在 TO-FILL 数据行之后、图表标题 `EL CONGRESO` 之前，阅读顺序错误——与 round3 T2 原文（「后半句脱离表头，落在 TO-FILL 框之后」）逐字同构。
  3. token 级 diff 证实该短语被**移动**了约 25 个 token：改前 L1131 为完整一行 `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`；新档中该短语落在 L1233。
  4. 姊妹版 zh-cn 同行在 `.text.md` L1134 为完整一行，证明导出器本可输出正确顺序。
- **根因**：同 T1（FIX-LOG 手工复位被本次同步重导出覆盖）。
- **修法**：将 `.text.md` L1233 并回 L1227 表头行（与改前 FIX-LOG 版 L1131、zh-cn L1134 同款）；治本须修导出器。只影响 `.text.md`，不动 SVG/双 PDF、不重渲染。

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

- Q41 注（任务重点 1）：`12月10日第二輪投票決出新院長`——源码 1 处；`.text.md` 1 处（L1872 单行）；print/web 文字层各 1 处；P8 PDF 该行 y0=1043.2pt，整注在同一行（span 重建：`41. B — 12` + `月` + `10` + `日第二輪投票決出新院長`），下一行即 `42. B —`，无续行、无溢出；P8-keys 末行下缘 1905.2pt ＜ 底限 1920pt（余 14.8pt）；人名 Fernández-Ordóñez 与 Cebrián 在题干西语选项与 P3 新段末句中均在位；未缩短的直译全串 0 命中。
- N1 gloss（任务重点 3）：`各地放假一覽` 原样保留（源码 1 处、SVG 1 处、`.text.md` 1 处、print/web 各 1 处）；print PDF 实测标题右缘 644.1pt，框右缘 720.75pt，余量 **102.2px**（与 SYNC-LOG 量算逐值一致）；卡面裁图目检标题一行收进奶油框内（见 §六）。
- 改前既有问题（任务重点 4）：round4 的 D3、B1、N1 已由本次同步全部修好——D3 新导演名四层在位、`de Paz Vega` 五层 0 残留；B1 新行单行在框内（span 下缘 1708.9pt ＜ 框底 1717.5pt；spill 0 SPILL；卡面裁图确认）；N1 框题缺陷清零（boxtitle 0 DEFECT，见 §五）。

---

## 四、150 题抽查重推（p8 全量解析 + 重点题独立重推）

- `tools/p8.py extract`：本版 P8 **150/150**（编号 1–150 连续无缺重）。
- `tools/p8.py compare`（vs 核心 fix4 P8）：**CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，与预期一致——翻译题答案按读者语重定向）。
  - 137. `El martes es la Inmaculada. → ___`，键 `週二是聖母始胎無玷瞻禮。`（译法正确）
  - 138. `El lunes hacemos puente en Madrid. → ___`，键 `週一我們在馬德里連假。`（译法正确）
- 重点题独立重推（以 P1–P7 正文事实为准，不抄 P8）：
  - Q31 Verdadero（RAE 12 月 3 日确有投票）；Q41 B（新题干）；Q42 B（《Trinidad》12 月 4 日週五上映）；Q45 `La RAE vota a su director el jueves 3.`；Q62 `La segunda ronda de la Copa ha empezado el 1 de diciembre.`；Q75 `jugar`；Q113 A / Q114 B / Q115 A / Q116 B；Q126 C（176）/ Q127 B / Q128 C；Q145–149 全为 A。
  - Q150 范文：P8 SVG 逐节点数出 **99 词**，与纸面标注「99 词」一致。
- 其余 130 题未逐题重推（本轮任务为抽查重推；round4 已做 150/150 全量重推且除三项核心级问题外零问题，同步只动了 P1/P2/P3/P8 的四处内容，P4–P7 SVG 逐字节未变——抽查重推覆盖全部被同步触动的题）。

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
| TO-FILL 残留 | **22 处**，SVG / `.text.md` / print / web 四处一致；分布 P1 7、P4 3、P6 12 |
| `.text.md` 顺序 token diff | **2 处移动**（即 §二 T1/T2 回归）；其余为同步替换、P3 段落重排与导出器空白 token 化差异（`第6版`→`第 6版` 等，仅为空格插入，字符相同，不计问题） |

---

## 六、8 页逐卡目检（`cards/*.png` 逐页看过；另有 P1 BREVES / P2 N1 / P3 D3-D4 / P8 Q41 四处放大裁图）

| 页 | 目检结果 |
|---|---|
| P1 `p1-portada.png` | 除 §二两项 `.text.md` 缺陷（卡面无）外干净：BREVES LA RAE 行单行在框内（裁图确认）；头条、五大看点、TO-FILL 框、页脚均无重叠/溢出 |
| P2 `p2-vida.png` | 除 N1 已修好外干净：框题 `EL PUENTE 各地放假一覽` 一行在框内（裁图确认）；O3 孤括号仍在（round4 已记，非阻塞）；中部留白带（O4，继承自核心） |
| P3 `p3-cultura.png` | 干净：D4 新 RAE 段完整三句；D3 `de Laura Alvea y José F. Ortuño` 在位（裁图确认）；Teatro Real 照片+图注正常；Q41 题干三选项完整 |
| P4 `p4-deporte.png` | **卡面干净**：表头 `LA JORNADA 16 LOS DIEZ PARTIDOS 第16輪十場比賽（賽程，賽果待填）` 为完整一行；10 场赛程表完整；C-1 `del 15 al 17` 在位。**卡面正确不掩盖 §二 T1：缺陷只在 `.text.md` 导出顺序** |
| P5 `p5-juventud.png` | 干净：Q75 桥接句在位；TIKTOK EN CIFRAS 框数字完整；中部留白带最大（O4） |
| P6 `p6-afondo.png` | **卡面干净**：`EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176` 表头一行为卡面正确；TO-FILL 结果框在位；350/176 柱状图与 1 天/4 天/24 天时间线正确。**卡面正确不掩盖 §二 T2：缺陷只在 `.text.md` 导出顺序** |
| P7 `p7-lengua.png` | 干净：金句 8 条+页码在位；读者来信明确标注为编辑部示例、承诺顺延 VOL.8；祈祷书图片+图注正常；下期预告 VOL.8 在位 |
| P8 `p8-ejercicios.png` | 干净：Q113–150 题干与 RESPUESTAS 参考答案区完整，无重叠；Q41 注一行在位（裁图确认）；Q137/138 繁體中文在位；范文 99 词标注在位；羽毛笔图片+图注正常 |

round4 非阻塞观察结转（均非问题）：O1 页眉繁體化（已裁定接受）、O2 KIT §2 措辞、O3 P2 孤括号、O4 各页中部留白带。

---

## 七、繁體中文讲解层核查

- **简体字探查**：对全部 8 个 SVG + `.text.md` 做简体字探查（探查字与 round4 同表）：**0 命中**。
- **Q137/138**：繁體中文译文正确（见 §四）。
- **页眉**：8 页页眉译为「西班牙語週報」，而 zh-cn 姊妹版保留英文页眉——round2 O1，协调员已裁定按现状接受，非问题。
- **KIT §2 表述**：P8 章节标题仍为西班牙语，仅类型标签/讲解/答案简析为繁體中文——round2 O2，措辞不精确，非内容问题。
- **ABSTRACT.txt**：一行繁體中文，无 ASCII 双引号，内容与本期相符：`La Lucerna 西班牙語週報：11 月 29 日大選官方結果、十二月連假、聖誕彩券 El Gordo、歐冠與 GTA VI，150 道 A2–B2 練習題，附全部答案。`

---

## 八、修复后要求

1. 修 §二 T1/T2（`.text.md` 两处并回表头行；治本须修导出器节点顺序，否则下次重导必复发；不动 SVG/双 PDF、不重渲染），修后复核 `.text.md` 全文顺序（本轮 token diff 方法）。
2. 按 SOP §8 循环规则，修后从头再做第 6 轮全量校对（不得只复核两处），直到一整轮零问题才算定稿。
3. 本报告不改源码、不重渲染、不 commit、不 push、不发 Discord、不跑 insert.py、不取渲染锁、未动核心文件、未手改 index.json、未预写 TO-FILL、未直接 import `content*.py`、未碰其他周、未碰其他版。只在 `production/2026-w50/2026-w50-es-zh-tw/`（写本报告）与 `hidden_files/w50/scratch-es-sync-c-round2/` 内工作。
