# SYNC-LOG — 2026-w50-nl-ko 同步 core-nl build 13（nl-sync-B）

- 同步目标：core-nl build 13（print `fe1e5ad8…` 13,143,614 B；web `fb5e65cd…` 1,961,741 B；.text.md `8f241288…` 46,276 B；KIT §17；proofread-round1-build13.md 定稿）。
- 同步时间：2026-12-05 18:03–18:19 UTC。未 commit、未 push、未跑 lint --write、未动核心与其他版。

## 一、源码同步（唯一真实改动 Q36；F1/F2/F3 核验在位）

- `content34.py:76-77`：题干 `Rond 19:50 uur ___ wij samen (aftellen).` → `Rond 19:50 uur tellen wij samen ___ (aftellen).`；
  键 `tellen af` → `af`；gloss 不变。改后新题干 ×1、旧题干 ×0、键 `af` ×1、旧键 ×0。
- F1/F2/F3 源码核验在位，一字未改：PSV 主场 `4–0 van Go Ahead`、Top 40 Flower #7（Q41/Q107 同型题干、Q45 键 `6`）、3voor12 现在时 `Vrijdag 4 december is het 3voor12`。
- 接手时本版有源码 + `svg/` + `cards/`，但无 `.text.md`、无 PDF、无 KIT、无 ABSTRACT.txt：
  本次 `run.py` 重建 SVG 后渲染，并新导出 `.text.md`、新建最小 KIT。**ABSTRACT.txt 缺失是 fanout 遗留缺口，不在本同步范围，不伪造。**

## 二、渲染与锁

- `run.py`（无锁）：rc=0，TOTAL 150（页 10/18/18/18/18/18/12/38），零 FLOW OVERFLOW。
- 等锁：双锁（hidden_files/w50/render.lock.d + tools/render.lock.d），前台 5 秒紧轮询 145 轮（18:05:33→18:17:35Z），
  token `nl-sync-b-ko-2026-12-05T18:05:33Z-pid-2242` 取锁。未删/改他人锁。
- 渲染时内存可用 1,005MB（≥500MB 门）。`render.py` rc=0（8 卡 + print PDF 13,204,222 B）；
  `webpdf.py` rc=0（web PDF 1,880,621 B，文字层 49,652 字节）。18:19:04Z 验 token 后双锁释放。
- `.text.md` 新导出（fanout-B `exportB.py ko`）：rc=0，150 题全覆盖；导出前后 SVG 哈希逐字节相同。
  同步前无 .text.md，无从逐行 diff；五层核查（§四）以 print/web 层为准。

## 三、门禁（全部独立重跑，全绿）

| 门禁 | 结果 |
|---|---|
| freeze baseline | 8/8 SVG 字节一致 |
| freeze diff vs core build 13 | rc=0；新增 CJK 3,296 字（韩语讲解层）、Latin 126（预期） |
| p8 extract | 150/150 |
| p8 compare vs 核心 | CLEAN，keydiff=[137, 138]（翻译题，预期） |
| p8 compare vs 同步前 | CLEAN，keydiff=[36]（仅 Q36，预期——同步前 P8 已存在旧 Q36 键） |
| occlusion_audit.py | 自测 6 类全触发、干净对照静默；实测 0 flags |
| boxtitle_check.py | 43 titles，499 body lines，0 DEFECT，0 OBSERVE，0 marginal |
| spill_sweep.py | 27 boxes，128 candidates，0 SPILL，128 OBSERVE |
| print/web 文字层 | raw 48,626 B 逐字节一致；-layout 106,965 B 逐字节一致；8 页，1462.5 × 2025 pt |
| P8 最小字号 | 918 spans，最小 10.125pt，0 处 < 9.75pt |
| TO-FILL | print 0、.text.md 0（与核心一致） |

## 四、五层新旧串核查（源码 / SVG / print / web / .text.md）

- 新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`：五层各 1 命中。
- 旧题干 `Rond 19:50 uur ___ wij samen`：五层均为 0 命中。
- P8 答案 36：print/web 均为 `36. af – aftellen : tellen af(분리 동사)`；旧键 `36. tellen af` print 0 命中。
- F1：print `4–0 van Go Ahead` ×4、`0–4 bij Go Ahead` ×0。F2：print `Flower In A Hurricane` ×4、LC21 题干 ×0、`nummer 21` ×1、`nummer 26` ×1（均只在 Q124 干扰项中）。
  F3：print 现在时 ×1、过去时 ×0。

## 五、三产物（实测值，已写 KIT §9 + §10）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-ko.pdf` | 13,204,222 B | `3679fe5548ef550f65a0593982611537505b0960f2c4c5688c12809a360ec6ad` |
| web PDF `De-Lucerna-VOL7-nl-ko-web.pdf` | 1,880,621 B | `c75ffb52bf42bb45a7e0417fe3270c280cb66404366a125e93a1e02710388a49` |
| `.text.md` `2026-w50-nl-ko.text.md` | 51,027 B | `6db26b50ec2a6c5a9d3af6e1efb468dbbd09acf7edbe729f0bd89eac00a4e037` |

- 同步前：print/web/.text.md 均不存在（首次渲染导出）。
- SVG 变化：接手时已有 `svg/`（旧 Q36），本次重建后仅 p3/p8 变化（Q36 所在页）——其余 6 页与同步前逐字节相同（以 `svg-before-nl-ko.sha256` 对照）。
- 8 卡目检（逐张看过）：P1–P8 全部干净，无溢出/重叠/压线；P3 Q36 空位在句末、Q41/Q45 Flower #7，P4 PSV 主场 4–0，P5 3voor12 现在时，P7 金句 #5 PSV 4–0、Q107 Flower #7，P8 答案 36 `af`、45 `6`、138 韩语主场译文。

## 六、未解决缺陷

- **ABSTRACT.txt 缺失**（fanout 遗留缺口）：本版无 ABSTRACT.txt；insert.py 要求每版有读者语 abstract，须由 fanout/协调员补，不在本同步范围。
- 同步完成 ≠ 定稿：本版仍须独立全量校对（round2）后才算交付。
门禁日志：`hidden_files/w50/scratch-nl-sync-b/`（run-sync-ko.log、freeze-baseline/diff-sync-ko.log、p8-*-sync-ko.log、occlusion/boxtitle/spill-sync-ko.log、render-sync-ko.log、webpdf-sync-ko.log、export-sync-ko.log、print/web-sync-ko.txt、products-after-ko.sha256、svg-before/after-export-ko.sha256）。
