# SYNC-LOG — 2026-w50-nl-zh-cn 同步 core-nl build 13（nl-sync-B）

- 同步目标：core-nl build 13（print `fe1e5ad8…` 13,143,614 B；web `fb5e65cd…` 1,961,741 B；.text.md `8f241288…` 46,276 B；KIT §17；proofread-round1-build13.md 定稿）。
- 同步时间：2026-12-05 21:04–21:11 UTC。未 commit、未 push、未跑 lint --write、未动核心与其他版。

## 一、源码同步（Q36 + F2 五处；F1/F3 核验在位）

- Q36（`content34.py:76-77`）：题干 `Rond 19:50 uur ___ wij samen (aftellen).` → `Rond 19:50 uur tellen wij samen ___ (aftellen).`；
  键 `tellen af` → `af`；gloss 不变。改后新题干 ×1、旧题干 ×0、键 `af` ×1、旧键 ×0。
- **F2 五处逐字同步为 core 原文（本版唯一超出简报字面的改动，见 §七）**：`content34.py:21` P3 段落（Last Christmas 排名错误已纠正）、`:89` Q41 题干、`:99` Q45 题干 + 键 `5` → `6` + 注释；
  `content7.py:35` P7 完成时例句、`:43` Q107 题干。Q41/Q107 注释与键 `is geklommen` 不变；Q124 干扰项 21/26 保留。
- F1/F3 源码核验在位，一字未改：PSV 主场 `4–0 van Go Ahead`、3voor12 现在时 `Vrijdag 4 december is het 3voor12`。
- 接手时本版有源码 + `svg/` + `cards/`，但无 `.text.md`、无 PDF、无 KIT、无 ABSTRACT.txt：
  本次 `run.py` 重建 SVG 后渲染，并新导出 `.text.md`、新建最小 KIT。**ABSTRACT.txt 缺失是 fanout 遗留缺口，不在本同步范围，不伪造。**

## 二、渲染与锁

- `run.py`（无锁）：rc=0，TOTAL 150（页 10/18/18/18/18/18/12/38），零 FLOW OVERFLOW。
- 等锁：双锁（hidden_files/w50/render.lock.d + tools/render.lock.d），前台 5 秒紧轮询 35 轮（21:05:59→21:08:50Z），
  token `nl-sync-b-zh-cn-2026-12-05T21:05:59Z-pid-14797` 取锁。未删/改他人锁。
- 渲染时内存可用 1,834MB（≥500MB 门）。`render.py` rc=0（8 卡 + print PDF 13,143,614 B）；
  `webpdf.py` rc=0（web PDF 1,961,742 B，文字层 46,327 字节）。21:11:00Z 验 token 后双锁释放。
- `.text.md` 新导出（fanout-B `exportB.py zh-cn`）：rc=0，150 题全覆盖；导出前后 SVG 哈希逐字节相同。
  同步前无 .text.md，无从逐行 diff；改前/改后以 p8-compare-before 为准（§三）。

## 三、门禁（全部独立重跑，全绿）

| 门禁 | 结果 |
|---|---|
| freeze baseline | 8/8 SVG 字节一致 |
| freeze diff vs core build 13 | rc=0；+0 / −0 strings，新增 CJK 0 字、Latin 0（本版读者语即中文，与核心同一读者层，预期） |
| p8 extract | 150/150 |
| p8 compare vs 核心 | CLEAN，keydiff=[]（本版读者语即中文，与核心同一读者层，预期） |
| p8 compare vs 同步前 | CLEAN，keydiff=[36, 45]（仅 Q36 + F2 Q45，与 §一改动逐项对应，预期） |
| occlusion_audit.py | 自测 6 类全触发、干净对照静默；实测 0 flags |
| boxtitle_check.py | 25 titles，354 body lines，0 DEFECT，0 OBSERVE，0 marginal |
| spill_sweep.py | 27 boxes，68 candidates，0 SPILL，68 OBSERVE |
| print/web 文字层 | raw 45,247 B 逐字节一致；-layout 101,508 B 逐字节一致；8 页，1462.5 × 2025 pt |
| P8 最小字号 | 820 spans，最小 10.125pt，0 处 < 9.75pt |
| TO-FILL | print 0、.text.md 0（与核心一致） |

## 四、五层新旧串核查（源码 / SVG / print / web / .text.md）

- 新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`：五层各 1 命中。
- 旧题干 `Rond 19:50 uur ___ wij samen`：五层均为 0 命中。
- P8 答案 36：print/web 均为 `36. af – aftellen : tellen af（可分动词）`；旧键 `36. tellen af` print 0 命中。
- F1：print `4–0 van Go Ahead` ×4、`0–4 bij Go Ahead` ×0。F2：print `Flower In A Hurricane` ×4、LC21 题干 ×0、`nummer 21` ×1、`nummer 26` ×1（均只在 Q124 干扰项中）。
  F3：print 现在时 ×1、过去时 ×0。
- F2 逐项目检（卡面）：P3 段落 "Flower In A Hurricane stijgt tien plaatsen naar nummer 7. Last Christmas van Wham! ... Op Spotify stond Babydoll op 28 november ook op nummer 1 – met Last Christmas op 4 en Mariah Carey op 5."；
  Q41/Q45 题干与键 `6`（注：第 7 位与第 1 位相差 6 位）；P7 例句 "Flower In A Hurricane is geklommen naar nummer 7."；Q107 同型题干。旧错误（Last Christmas #21）全版 0 命中。

## 五、三产物（实测值，已写 KIT §9 + §10）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-zh-cn.pdf` | 13,143,614 B | `fe1e5ad8031cff36b144dded0a2a77422f6f3450f2e7dfa7599bbff1734bd689` |
| web PDF `De-Lucerna-VOL7-nl-zh-cn-web.pdf` | 1,961,742 B | `349677371219b460127bb7f6f3de9e1733f363826768caa4f8e901f23ac918fd` |
| `.text.md` `2026-w50-nl-zh-cn.text.md` | 46,867 B | `2ba33e5d3410f9aac20fccb8f93609acf76c5b007871c69d1ce05401400c3d07` |

- **print PDF 与 core-nl build 13 的 print PDF 逐字节相同**（同一 SHA-256 `fe1e5ad8…`，同一字节数 13,143,614）——本版读者语即中文，与核心同一读者层，预期如此。
- web PDF 与核心的 web PDF 差 1 字节（核心 1,961,741 B `fb5e65cd…`；本版 1,961,742 B）：系 webpdf.py 重生成时的元数据差异（文字层 raw/layout 均与 print 逐字节一致，门禁全绿），非内容差异。
  .text.md 与核心的 .text.md 亦差 591 字节（核心 46,276 B `8f241288…`；本版 46,867 B）：导出器标点宽度不同（本版 `答案: 6 (...)` 半角，核心 `答案：6（...）` 全角），内容逐题相同（Q45 行内容一致，见 §四）。
- 同步前：print/web/.text.md 均不存在（首次渲染导出）。
- SVG 变化：接手时已有 `svg/`（旧 Q36 + 旧 F2），本次重建后 p3/p7/p8 变化（Q36、F2 所在页）——其余 5 页与同步前逐字节相同（以 `svg-before-nl-zh-cn.sha256` 对照）。
- 8 卡目检（逐张看过）：P1–P8 全部干净，无溢出/重叠/压线；P3 Q36 空位在句末、Q41/Q45 Flower #7、F2 段落正确，P4 PSV 主场 4–0，P5 3voor12 现在时，P7 金句 #5 PSV 4–0、Q107 Flower #7、完成时例句正确，P8 答案 36 `af`、45 `6`、138 中文主场译文。

## 六、未解决缺陷

- **ABSTRACT.txt 缺失**（fanout 遗留缺口）：本版无 ABSTRACT.txt；insert.py 要求每版有读者语 abstract，须由 fanout/协调员补，不在本同步范围。
- 同步完成 ≠ 定稿：本版仍须独立全量校对（round2）后才算交付。
门禁日志：`hidden_files/w50/scratch-nl-sync-b/`（run-sync-zh-cn.log、freeze-baseline/diff-sync-zh-cn.log、p8-*-sync-zh-cn.log、occlusion/boxtitle/spill-sync-zh-cn.log、render-sync-zh-cn.log、webpdf-sync-zh-cn.log、export-sync-zh-cn.log、print/web-sync-zh-cn.txt、products-after-zh-cn.sha256、svg-before/after-export-zh-cn.sha256）。

## 七、F2 偏差说明（必读：唯一超出简报字面的改动）

- 偏差：接手时 nl-zh-cn 的 F2 仍停留在 build-11（5 处错误），而任务是"同步到 core-nl build 13"（已定稿、F2 正确）。留着一个已证伪的事实（Last Christmas #21，与 top40.nl 核对不符）不叫同步。
- 处理：5 处逐字改成 core build-13 原文，未发明任何措辞；Q41/Q107 注释与键 `is geklommen` 不变；Q45 键 `5` → `6`、注释随之改为正确注；Q124 干扰项 21/26 保留。
- 门禁后果（与预期一致）：p8 新旧比对 keydiff=[36, 45]（其余版均为 [36]）；p8 与核心比对 keydiff=[]（其余版均为 [137, 138]，因翻译题不同；本版与核心同读者语）。
- 本版此前曾被第二任 driver（pid 2155，跳步异常）用旧 SVG 错渲一次：已于 20:08 杀停并删除 8 张错版卡（见 WORK-LOG §6）；本次为第三任 driver（pid 14797）正常重跑，run.py → 门禁 → 锁 → 渲染全程落地，SVG 经核验为新版（Q36 新题干 ×1、F2 Flower 段落正确）。
