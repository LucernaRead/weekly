# 校对报告 Round 4 — 2026-w50-es-zh-cn（西班牙语 × 简体中文）

- 刊期：2026-12-07–2026-12-13；VOL.7
- 校对员：round4 独立全量校对（es-sync-C 同步后重校），2026-12-05（只读；未改任何版文件）
- 校对对象：`production/2026-w50/2026-w50-es-zh-cn/`（print PDF / web PDF / `.text.md` / `ABSTRACT.txt` / 8 张 SVG + 8 张卡片），es-sync-C fix2+fix4 同步重渲染后版本
- 对照：`production/2026-w50/core-es/`（核心 fix4 重渲染后，print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）
- 依据：SOP 全文（本地 commit 1462daca）§8 校对闭环；同步依据 SYNC-LOG（`hidden_files/w50/scratch-es-sync-c/SYNC-LOG.md`）+ 核心 FIX2/FIX4-LOG；本轮为全量校对，不信任第 1–3 轮的任何结论，逐项重做。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-c-round2/`
  （`run_gates_round2.py`、`gates-round2.log`、`gates-zh-cn.json`、`freeze-diff-zh-cn.json`、`p8-extract-zh-cn.json`、`p8-compare-zh-cn.json`、`occlusion-zh-cn.json`、`sweep-round2.log`、`q41-line-probe.log`、`n1-measure.log`、`textmd-order-diff.log`、`view/`、`crops/` 均存于此）
- 文件名说明：任务书称本轮报告为 proofread-round2.md，但版目录内 `proofread-round2.md` 已存在（2026-12-01 同步前第 2 轮报告），覆盖会销毁审计历史；B 组同步后重校的先例（es-nl/es-pt）同样写的是下一顺序号（round4）。本轮按顺序号写为第 4 轮报告。

## 结论：定稿

**本轮全量校对发现 0 个问题。**round3 的 3 项（D3、BREVES 溢出、N1）已由本次同步全部修好（§二）；同步本身干净；150 题抽查重推全对；8 卡逐页目检干净；全部机械门禁独立重跑通过（§六）。22 处 TO-FILL 为待填数占位（填数后须按 SOP §8 再做完整一轮全量校对），不阻塞定稿。

## 校对对象（哈希已核验）

| 文件 | 大小 | SHA-256 | 与 SYNC-LOG §5 / KIT §9 |
|---|---|---|---|
| print `La-Lucerna-VOL7-es-zh-cn.pdf` | 3,880,559 B | `2a305d8c6e07b925333adc73d8eda981bf59b620db9c9d2e6611dbd8052a602d` | 一致 |
| web `La-Lucerna-VOL7-es-zh-cn-web.pdf` | 756,173 B | `df3701339474e4185280d304dbc926f80f1bd5d7960472ca758fdce590b202f4` | 一致 |
| `2026-w50-es-zh-cn.text.md` | 45,785 B，1,894 行，首行 `# 2026-w50-es-zh-cn` | `3c542379fa1dc1f5523e3173b44982f77fdb71e8b563e3bf109b3c64d83b965a` | 一致 |
| 8 张 SVG 哈希（12 位前缀） | P1 `6b2d410d8af8`、P2 `73cfc15c9317`、P3 `e5aa2eb85cf2`、P4 `8aa48ae348d5`、P5 `5059bce62354`、P6 `3a9c5eb2de8b`、P7 `cf3418269cbe`、P8 `1e031090f0f6` | 与 KIT §9 逐一一致 | — |

- SVG 变化范围：仅 P1/P2/P3/P8 与改前快照不同（预期四处）；P4–P7 与改前逐字节相同（逐文件 SHA-256 核对）。

## 一、es-sync-C 同步核验——全部在位，旧串 0 残留

| 同步项 | 源码 | SVG | `.text.md` | print | web |
|---|---|---|---|---|---|
| D3 `de Laura Alvea y José F. Ortuño`（`de Paz Vega` → 0） | 1 处新 / 0 处旧 | 1/0 | 1/0 | 1/0 | 1/0 |
| BREVES `El jueves 10, nuevo director. (Página 3)`（旧行 → 0） | 1/0 | 1/0 | 1/0 | 1/0 | 1/0 |
| N1 `EL PUENTE　各地放假一览`（`COMUNIDAD A COMUNIDAD` → 0） | 1/0 | 1/0 | 1/0 | 1/0 | 1/0 |
| D4-1 新 RAE 段 `no se presenta a la reelección` / `segunda votación entre Inés` | 各 1/0 | 各 1/0 | 各 1/0 | 各 1/0 | 各 1/0 |
| D4-3 Q41 题干 `la dirección se decide entre`、键 `41. B` | 各 1 处 | 各 1 处 | 各 1 处 | 各 1 处 | 各 1 处 |
| P3 图注 CW-8（zh-cn 由 CW 改为 CW-8） | `caption(p, ix, 481, CW - 8,` 1 处；`CW,` 0 处 | — | — | 图注首行右缘 1346.4pt ≤ 栏右缘 1396.5pt | 同 print |
| 旧串 7 处合计 | 全部 0 命中 | 全部 0 | 全部 0 | 全部 0 | 全部 0 |
| Q75 `75. jugar` / `jugando` | — | 1/0 | 1/0 | 1/0 | 1/0 |

- Q41 注（任务重点 1）：`12月10日第二轮投票决出新院长`——源码 1 处；`.text.md` 1 处（L1682 单行）；print/web 文字层各 1 处；P8 PDF 该行 y0=1043.2pt，整注在同一行（span 重建：`41. B — 12` + `月` + `10` + `日第二轮投票决出新院长`），下一行即 `42. B —`，无续行、无溢出；P8-keys 末行下缘 1905.2pt ＜ 底限 1920pt（余 14.8pt）；人名 Fernández-Ordóñez 与 Cebrián 在题干西语选项（A. Muñoz Machado y Cebrián · B. Fernández-Ordóñez y Cebrián · C. Grijelmo y Fernández-Ordóñez）与 P3 新段末句中均在位；未缩短的直译全串 0 命中。
- N1 gloss（任务重点 3）：`各地放假一览` 原样保留（源码 1 处、SVG 1 处、`.text.md` 1 处、print/web 各 1 处）；print PDF 实测标题右缘 644.1pt，框右缘 720.75pt，余量 **102.2px**（与 SYNC-LOG 量算逐值一致）；卡面裁图目检标题一行收进奶油框内（见 §四）。
- 改前既有问题（任务重点 4）：round3 的 D3、BREVES 溢出、N1 已由本次同步全部修好——D3 新导演名四层在位、`de Paz Vega` 五层 0 残留；BREVES 新行单行在框内（span 下缘 1708.9pt ＜ 框底 1717.5pt；spill 0 SPILL；卡面裁图确认）；N1 框题缺陷清零（boxtitle 0 DEFECT，见 §六）。

## 二、150 题抽查重推（p8 全量解析 + 重点题独立重推）

- `tools/p8.py extract`：本版 P8 **150/150**（编号 1–150 连续无缺重）。
- `tools/p8.py compare`（vs 核心 fix4 P8）：**CLEAN**（missing=[]、extra=[]、keydiff=[]，与预期一致——答案注释与核心同文，故无差异）。
- 重点题独立重推（以 P1–P7 正文事实为准，不抄 P8）：
  - Q31 Verdadero（RAE 12 月 3 日确有投票）；Q41 B（新题干：12 月 10 日第二轮在 Fernández-Ordóñez 与 Cebrián 之间决出新院长）；Q42 B（《Trinidad》12 月 4 日周五上映）；Q45 `La RAE vota a su director el jueves 3.`（组句语序正确）；Q62 `La segunda ronda de la Copa ha empezado el 1 de diciembre.`（现在完成时、12 月 1 日）；Q75 `jugar`；Q113 A / Q114 B / Q115 A / Q116 B；Q126 C（176）/ Q127 B / Q128 C；Q137 `周二是圣母节。` / Q138 `周一我们在马德里连休。`（译法正确）；Q145–149 全为 A（décimo / cuesta / 22 / mercado / cierra，与 round3 一致）。
  - Q150 范文：P8 SVG 逐节点数出 **99 词**，与纸面标注「99 词」一致。
- 其余 130 题未逐题重推（本轮任务为抽查重推；round3 已做 150/150 全量重推且除三项核心级问题外零问题，同步只动了 P1/P2/P3/P8 的四处内容，P4–P7 SVG 逐字节未变——抽查重推覆盖全部被同步触动的题：Q41/Q42/Q31/Q45 所在的 P3 题组与 Q137/138）。

## 三、`.text.md` 顺序核查

- token 级 diff（改前快照 vs 新档）：除同步替换与 P3 段落重排外无顺序变化；P4 表头 `LA JORNADA 16　LOS DIEZ PARTIDOS　第16轮十场比赛（赛程，赛果待填）`（L697）与 P6 表头 `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`（L1134）均为完整一行——本版无 zh-tw/ko 的 T1/T2 型脱位。
- 简体中文讲解层：繁體探针字符 0 命中（沿用 round3 探针集）；内部词 TODO/FIXME/Lorem/placeholder/SOP 0 命中；ASCII 双引号 `"` 0 个。

## 四、8 张卡片逐页目检（`cards/*.png`，1950×2700；另有 P1 BREVES / P2 N1 / P3 D3-D4 / P8 Q41 四处放大裁图）

| 页 | 目检结果 |
|---|---|
| P1 | 干净：BREVES 框 LA RAE 行单行在框内（裁图确认）；`del 15 al 17` 在位；TO-FILL 框完整；无溢出/重叠/压页脚 |
| P2 | 干净：N1 框题 `EL PUENTE 各地放假一览` 一行收进奶油框（裁图确认）；其余无溢出/重叠；中部留白带为核心布局（继承） |
| P3 | 干净：D4 新 RAE 段完整三句；D3 `de Laura Alvea y José F. Ortuño` 在位（裁图确认）；Teatro Real 照片图注三行齐整；Q41 题干三选项完整 |
| P4 | 干净：赛程表头一行在位；10 场赛程表完整；C-1 `del 15 al 17` 在位 |
| P5 | 干净：Q75 题干在位；TIKTOK EN CIFRAS 框数字完整；无溢出/重叠 |
| P6 | 干净：`EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176` 表头一行为卡面正确；TO-FILL 结果框在位；350/176 柱状图与 1 天/4 天/24 天时间线正确 |
| P7 | 干净：金句 8 条+页码在位；读者来信标注为编辑部示例；祈祷书图片+图注正常 |
| P8 | 干净：150 题全在版；Q41 注一行在位（裁图确认）；答案区完整，无重叠/压页脚；P8-keys 末行下缘 1905.2pt |

## 五、机械门禁（只读重跑，本轮实测）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（fix4 核心 SVG vs 本版） | rc=0；P1–P7 **0 差异**；P8 +5/−12 串，唯一差异即 Q41 新注与 Q75 注释语言（新增 CJK 5 字，新增拉丁串 2 条）；长于 30 字符的移除串仅 1 条（`75. jugar — dejar de + infinitivo`，核心版注释被本版 `75. jugar — dejar de + 不定式` 替代）；**无一条西班牙语正文句被移除** |
| `p8.py extract --total 150` | **150/150** |
| `p8.py compare`（vs 核心 P8） | **CLEAN**；keydiff=[]（预期，见 §二） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | 32 titles、348 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| `spill_sweep.py` | 29 boxes、111 candidates，**0 SPILL**，111 OBSERVE（逐条过目：均为框题、图注、下节标题等已知观察项，无第二处溢出） |
| `sweep_text_overflow`（栏头扫查） | **0 flags**（right > 1890 或 y > 2690） |
| print/web PDF 文字层 | `pdftotext` 各 **46,661 字节，逐字节一致**；PyMuPDF 逐页比对 8/8 相同；各 8 页 |
| P8 答案最小字号 | PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt） |
| TO-FILL | **22 处**，SVG / `.text.md` / print / web 四处一致（P1 7、P4 3、P6 12） |
| ABSTRACT.txt | 一行简体中文摘要，无 ASCII 双引号，内容与本期相符 |

## 六、观察项（不计问题）

1. **Q145–149 对话五题答案全为 A**：round3 O3 已记（建议未来打乱选项顺序），不计问题。
2. **P2/P5/P7 中栏下方大面积留白**：round3 O4 已记（核心布局，继承自核心），非缺陷。
3. **Q62 答案键跨行续行**：round3 O6 已记（排版现象，键文本正确）。
4. **Dictionary.com「maxxing」公布日 25/26 日分歧、Cambridge「human」11-17/18 分歧**：round3 O1/O2 已记（纸面取 Dictionary.com 自身页面日期与多数源日期），不计问题。
5. **趋势快照类数字**（TikTok 标签量、圣诞消费调查）：round3 O5 已记（趋势池数据，未独立重验，仅核对内部一致性，无矛盾）。
6. **P6 胜者句与填数的一致性**：填数轮填入官方最终数字时须复核 P6 胜者句，只认 JEC / Interior 最终公布（与 ko round3 观察项相同）。

## 七、未做事项

未改任何版文件、未重渲染、未跑 insert.py、未跑 `lint --write`、未 commit、未 push、未发 Discord、未取渲染锁、未动核心文件、未手改 index.json、未预写 TO-FILL、未直接 import `content*.py`、未碰其他周、未碰其他版。只在 `production/2026-w50/2026-w50-es-zh-cn/`（写本报告）与 `hidden_files/w50/scratch-es-sync-c-round2/` 内工作。
