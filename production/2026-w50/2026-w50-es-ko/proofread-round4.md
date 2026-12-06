# 校对报告 · 第 4 轮 — 2026-w50 西班牙语 × 韩语读者版（es-ko）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对员（第 4 轮；es-sync-C 同步后重校），2026-12-05
- 校对对象：`production/2026-w50/2026-w50-es-ko/`（print PDF / web PDF / `.text.md` / `ABSTRACT.txt` / 8 张 SVG + 8 张卡片），es-sync-C fix2+fix4 同步重渲染后版本
- 对照：`production/2026-w50/core-es/`（核心 fix4 重渲染后，print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）
- 依据：SOP.md 全文（本地版 commit 1462daca）§8 校对闭环；同步依据 SYNC-LOG（`hidden_files/w50/scratch-es-sync-c/SYNC-LOG.md`）+ 核心 FIX2/FIX4-LOG；本轮为全量校对，不信任第 1–3 轮的任何结论，逐项重做。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-c-round2/`
  （`run_gates_round2.py`、`gates-round2.log`、`gates-ko.json`、`freeze-diff-ko.json`、`p8-extract-ko.json`、`p8-compare-ko.json`、`occlusion-ko.json`、`sweep-round2.log`、`q41-spans.log`、`q41-line-probe.log`、`n1-measure.log`、`textmd-order-diff.log`、`view/`、`crops/` 均存于此）
- 文件名说明：任务书称本轮报告为 proofread-round2.md，但版目录内 `proofread-round2.md` 已存在（2026-12-01 同步前第 2 轮报告），覆盖会销毁审计历史；B 组同步后重校的先例（es-nl/es-pt）同样写的是下一顺序号（round4）。本轮按顺序号写为第 4 轮报告。
- **结论：未定稿（1 项缺陷：ko-P6 `.text.md` T2 型脱位，见 §一 D-new）。** 除该项外，本轮零新增问题；round3 的 D3 + BREVES 两项已由本次同步全部修好；同步本身干净（§二）。

## 一、问题清单（1 项，`.text.md` 导出顺序问题，SVG/双 PDF 卡面均正确）

### D-new（新增）— P6 `.text.md` 图表标题后半句脱位：`la mayoría absoluta es 176` 落在 TO-FILL 框之后

- **位置**：`.text.md` L1510–L1518。
- **原文引用**（`.text.md` 新档）：
  ```
  L1510 EL CONGRESO: 350 ESCAÑOS
  L1511 [TO-FILL] votos / [TO-FILL] escaños ·
  L1512 PSOE: [TO-FILL] / [TO-FILL]
  L1513 Vox: [TO-FILL] / [TO-FILL] · Frente
  L1514 Amplio: [TO-FILL] / [TO-FILL] ·
  L1515 ¿Mayoría absoluta (176)? [TO-FILL]
  L1516 la mayoría absoluta es 176
  L1517
  L1518 EL CONGRESO
  ```
- **证据**：
  1. P6 SVG 同一视觉行有两个同 y 节点（y=1576）：`EL CONGRESO: 350 ESCAÑOS` 与 `la mayoría absoluta es 176`——两句本是一行表头；print PDF 文字层同行读出 `EL CONGRESO: 350 ESCAÑOS  la mayoría absoluta es 176`（卡面 P6 目检亦为一行，见 §五）。
  2. `.text.md` 里该后半句却落在 TO-FILL 数据行之后、图表标题 `EL CONGRESO` 之前，阅读顺序错误——与 zh-tw round3 T2（同款脱位，round3 定为缺陷、FIX-LOG 手工复位）逐字同构。
  3. 姊妹版 zh-cn 同行在 `.text.md` L1134 为完整一行（`EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`），证明导出器本可输出正确顺序；本版脱位不是不可避免的导出特性。
- **来源**：改前即有（改前 `.text.md` 快照 L1507/L1513 同款脱位；token 级 diff 显示同步未引入新的顺序变化），round1–3 均未发现，本轮新发现。不是本次同步引入，但是当前文件中的真实缺陷。
- **修法**：将 `.text.md` 该后半句并回表头行（与 zh-cn L1134 同款），或修导出器节点顺序使重导即正确；只影响 `.text.md`（网站正文），SVG/双 PDF 不动、不重渲染。修后须复核 `.text.md` 全文顺序（本轮 token diff 方法见 §七）。

## 二、es-sync-C 同步核验——全部在位，旧串 0 残留

| 同步项 | 源码 | SVG | `.text.md` | print | web |
|---|---|---|---|---|---|
| D3 `de Laura Alvea y José F. Ortuño`（`de Paz Vega` → 0） | 1 处新 / 0 处旧 | 1/0 | 1/0 | 1/0 | 1/0 |
| BREVES `El jueves 10, nuevo director. (Página 3)`（旧行 → 0） | 1/0 | 1/0 | 1/0 | 1/0 | 1/0 |
| N1 `EL PUENTE　지역별 휴일 안내`（`COMUNIDAD A COMUNIDAD` → 0） | 1/0 | gloss 在位（见下）/0 | 1/0 | 1/0 | 1/0 |
| D4-1 新 RAE 段 `no se presenta a la reelección` / `segunda votación entre Inés` | 各 1/0 | 各 1/0 | 各 1/0 | 各 1/0 | 各 1/0 |
| D4-3 Q41 题干 `la dirección se decide entre`、键 `41. B` | 各 1 处 | 各 1 处 | 各 1 处 | 各 1 处 | 各 1 处 |
| P3 图注 CW-8（本版 FIX1 m1 已是 CW-8，同步只核验） | `caption(p, ix, 481, CW - 8,` 1 处；`CW,` 0 处 | — | — | 图注首行右缘 1346.4pt ≤ 栏右缘 1396.5pt | 同 print |
| 旧串 7 处合计 | 全部 0 命中 | 全部 0 | 全部 0 | 全部 0 | 全部 0 |
| Q75 `75. jugar` / `jugando` | — | 1/0 | 1/0 | 1/0 | 1/0 |

- Q41 注（任务重点 1）：`12월 10일 결선 투표에서 새 원장이 결정된다`——源码 1 处；`.text.md` 1 处（L2268–2269 导出器折行，PDF 上为 1 行）；print/web 文字层各 1 处；P8 PDF 该行 y0=1043.2pt，整注在同一行（span 重建：`41. B — 12` + `월` + `10` + `일결선투표에서새원장이결정된다`），下一行即 `42. B —`，无续行、无溢出；P8-keys 末行下缘 1915.7pt ＜ 底限 1920pt（余 4.3pt，见 §六.2）；人名 Fernández-Ordóñez 与 Cebrián 在题干西语选项（A. Muñoz Machado y Cebrián · B. Fernández-Ordóñez y Cebrián · C. Grijelmo y Fernández-Ordóñez）与 P3 新段末句中均在位；未缩短的直译全串 0 命中。
- N1 gloss（任务重点 3）：`지역별 휴일 안내` 原样保留（源码 1 处、`.text.md` 1 处、print/web 各 1 处；SVG 中按词拆为多个 `<text>` 元素，扁平化拼接后在位）；print PDF 实测标题右缘 659.8pt，框右缘 720.75pt，余量 **81.3px**（与 SYNC-LOG 量算逐值一致）；卡面裁图目检标题一行收进奶油框内（见 §五）。
- ko 图注 CW-8（任务重点 2）：本版 FIX1 m1 已是 CW-8，同步未重复改；源码、SVG、卡面三层核验在位（§二表、§五）。
- 改前既有问题（任务重点 4）：round3 的 D3（导演归属）与 BREVES 溢出已由本次同步全部修好——D3 新导演名四层在位、`de Paz Vega` 五层 0 残留；BREVES 新行单行在框内（span 下缘 1708.9pt ＜ 框底 1717.5pt；spill 0 SPILL；卡面裁图确认）。

## 三、构建产物与 KIT §9 一致（三产物 SHA 实测）

| 产物 | 大小 | SHA-256 | 与 SYNC-LOG §5 / KIT §9 |
|---|---|---|---|
| print `La-Lucerna-VOL7-es-ko.pdf` | 3,937,074 B | `a702587b52314a29f59e551a0cd04ef37d797d6a8f49904ddae3dfefd3fbfd55` | 一致 |
| web `La-Lucerna-VOL7-es-ko-web.pdf` | 673,377 B | `26d187c4ae0aba6127230e0ebd6cc24ee2228a5eca8c54ad67ed9c7c267711ba` | 一致 |
| `2026-w50-es-ko.text.md` | 49,580 B，2,656 行，首行 `# 2026-w50-es-ko` | `536847af8dcd0e8878abc0bb88881fa318f07ca58254252d02f86554c3afadd3` | 一致 |
| 8 张 SVG 哈希（12 位前缀） | P1 `278ec07a1f02`、P2 `37ba8ca5c7c2`、P3 `b5c61867feff`、P4 `6554e2f7643f`、P5 `08ad0a2b0538`、P6 `ce6222b6871a`、P7 `08fa7de15e88`、P8 `f7d20f0e2cf0` | 与 KIT §9 逐一一致 | — |

- SVG 变化范围：仅 P1/P2/P3/P8 与改前快照不同（预期四处）；P4–P7 与改前逐字节相同（逐文件 SHA-256 核对）。
- 校对全程未改动任何版面文件（只读校对；本报告与 scratch 内的门禁文件除外）。

## 四、150 题抽查重推（p8 全量解析 + 重点题独立重推）

- `tools/p8.py extract`：本版 P8 **150/150**（编号 1–150 连续无缺重）。
- `tools/p8.py compare`（vs 核心 fix4 P8）：**CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，与预期一致——翻译题答案按读者语重定向）。
  - 137. `El martes es la Inmaculada. → ___`，键 `화요일은 성모 무염시태 대축일이다.`（译法正确）
  - 138. `El lunes hacemos puente en Madrid. → ___`，键 `월요일에는 마드리드에서 연휴를 보낸다.`（`hacemos puente` = 连休，译法正确）
- 重点题独立重推（以 P1–P7 正文事实为准，不抄 P8）：
  - Q31 Verdadero（RAE 12 月 3 日确有投票）；Q41 B（新题干：12 月 10 日第二轮在 Fernández-Ordóñez 与 Cebrián 之间决出新院长）；Q42 B（《Trinidad》12 月 4 日周五上映）；Q45 `La RAE vota a su director el jueves 3.`（组句语序正确）；Q62 `La segunda ronda de la Copa ha empezado el 1 de diciembre.`（现在完成时、12 月 1 日）；Q75 `jugar`；Q113 A / Q114 B / Q115 A / Q116 B；Q126 C（176）/ Q127 B / Q128 C；Q145–149 全为 A（décimo / cuesta / 22 / mercado / cierra，与 round3 一致）。
  - Q150 范文：P8 SVG 逐节点数出 **99 词**，与纸面标注「99 词」一致。
- 其余 130 题未逐题重推（本轮任务为抽查重推；round3 已做 150/150 全量重推且除 D3/BREVES 外零问题，同步只动了 P1/P2/P3/P8 的四处内容，P4–P7 SVG 逐字节未变——抽查重推覆盖全部被同步触动的题：Q41/Q42/Q31/Q45 所在的 P3 题组与 Q137/138）。

## 五、8 张卡片逐页目检（`cards/*.png`，1950×2700；另有 P1 BREVES / P2 N1 / P3 D3-D4 / P8 Q41 四处放大裁图）

| 页 | 目检结果 |
|---|---|
| P1 | 干净：BREVES 框 LA RAE 行单行在框内（裁图确认）；`del 15 al 17` 在位；TO-FILL 框完整；无溢出/重叠/压页脚 |
| P2 | 干净：N1 框题 `EL PUENTE 지역별 휴일 안내` 一行收进奶油框（裁图确认）；其余无溢出/重叠；中部留白带为核心布局（继承） |
| P3 | 干净：D4 新 RAE 段完整三句；D3 `de Laura Alvea y José F. Ortuño` 在位（裁图确认）；Teatro Real 照片图注三行齐整、首行右缘 1346.4pt；Q41 题干三选项完整 |
| P4 | 干净：赛程表头 `LA JORNADA 16 LOS DIEZ PARTIDOS 제16라운드 열 경기(일정, 결과는 아직)` 一行在位；10 场赛程表完整 |
| P5 | 干净：Q75 题干在位；TIKTOK EN CIFRAS 框数字完整；无溢出/重叠 |
| P6 | 干净（卡面）：`EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176` 表头一行为卡面正确；TO-FILL 结果框在位；350/176 柱状图与 1 天/4 天/24 天时间线正确。**卡面正确不掩盖 §一 D-new：缺陷只在 `.text.md` 导出顺序** |
| P7 | 干净：金句 8 条+页码在位；读者来信标注为编辑部示例；祈祷书图片+图注正常 |
| P8 | 干净：150 题全在版；Q41 注一行在位（裁图确认）；答案区完整，无重叠/压页脚；P8-keys 末行下缘 1915.7pt |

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
| TO-FILL | **22 处**，SVG / `.text.md` / print / web 四处一致（P1 7、P4 3、P6 12） |
| `.text.md` 顺序 token diff（改前快照 vs 新档） | 除同步替换与 P3 段落重排外无顺序变化（D-new 为改前即有，故 diff 中无移动——见 §一） |
| ABSTRACT.txt | 一行韩语摘要，无 ASCII 双引号，内容与本期相符 |

## 七、观察项（不计问题）

1. **P8-keys 余量仅 4.3pt**：keys 流末行下缘 1915.7pt，底限 1920pt。改前为 1906.4pt；同步后 +9.3pt（Q41 注行变长后的重排所致，同行数）。仍在限内、run.py 0 FLOW OVERFLOW，但余量已薄；后续重排（尤其填数轮）须复核该值，不得再增行。
2. **P4 `.text.md` 表头 gloss 碎行**：`.text.md` L942–949 表头韩语 gloss 被导出器拆为 8 行短碎片（`제` / `16라운드` / ` 열` / ` 경기` / `(일정` / `, 결과는` / ` 아직` / `)`）。阅读顺序未错（碎片相邻、无他内容插入）、print PDF 同行读出正确，不列为缺陷；与 P2 框题在 `.text.md` L256 的折行同类，属导出器韩语断行特性。D-new 的脱位与此不同：脱位是碎片被他内容隔开、顺序错误。
3. **zh-tw `.text.md` 空格 token 化差异**（本版无）：仅记录——zh-tw 新导出在 `第6版`、`（350` 等处插入空格，与手修旧档逐字不同，属导出器空白处理差异，不影响内容；本版 `.text.md` 无同类问题。
4. **P1 刊头日期墨迹至 1865px、P8 范文行贴边**：与 round3 观察项相同（核心同款刊头家具；范文行贴边未出框），不列为问题。
5. **P2/P5/P6/P7 中部留白带**：与 round3 观察项相同（核心布局），不阻塞。
6. **P6 胜者句与填数的一致性**：与 round3 观察项相同——填数轮填入官方最终数字时须复核 P6 胜者句，只认 JEC / Interior 最终公布。
7. **趋势快照类数字**（TikTok 标签量、圣诞消费调查）：与 round3 相同，未独立重验，仅核对内部一致性，无矛盾。

## 八、修复后要求

1. 修 §一 D-new（`.text.md` P6 表头后半句并回表头行，或修导出器后重导该文件；不动 SVG/双 PDF、不重渲染），修后复核 `.text.md` 全文顺序。
2. 按 SOP §8 循环规则，修后从头再做第 5 轮全量校对（不得只复核一处），直到一整轮零问题才算定稿。
3. 本报告不改源码、不重渲染、不 commit、不 push、不发 Discord、不跑 insert.py、不取渲染锁——修复工作由构建方/协调员执行。
