# SYNC-LOG — 2026-w50-nl-zh-tw 同步 core-nl build 13（nl-sync-B）

- 同步目标：core-nl build 13（print `fe1e5ad8…` 13,143,614 B；web `fb5e65cd…` 1,961,741 B；.text.md `8f241288…` 46,276 B；KIT §17；proofread-round1-build13.md 定稿）。
- 同步时间：2026-12-05 21:56–22:38 UTC（第四任 driver；见 §七）。未 commit、未 push、未跑 lint --write、未动核心与其他版。

## 一、源码同步（唯一真实改动 Q36；F1/F2/F3 核验在位）

- `content34.py:76-77`：题干 `Rond 19:50 uur ___ wij samen (aftellen).` → `Rond 19:50 uur tellen wij samen ___ (aftellen).`；
  键 `tellen af` → `af`；gloss 不变。改后新题干 ×1、旧题干 ×0、键 `af` ×1、旧键 ×0。
- F1/F2/F3 源码核验在位，一字未改：PSV 主场 `4–0 van Go Ahead`、Top 40 Flower #7（Q41/Q107 同型题干、Q45 键 `6`）、3voor12 现在时 `Vrijdag 4 december is het 3voor12`。
- 接手时本版有源码 + `svg/` + `cards/`，但无 `.text.md`、无 PDF、无 KIT、无 ABSTRACT.txt：
  本次 `run.py` 重建 SVG 后渲染，并新导出 `.text.md`、新建最小 KIT。**ABSTRACT.txt 缺失是 fanout 遗留缺口，不在本同步范围，不伪造。**

## 二、渲染与锁

- `run.py`（无锁）：rc=0，TOTAL 150（页 10/18/18/18/18/18/12/38），零 FLOW OVERFLOW。
- 等锁：双锁（hidden_files/w50/render.lock.d + tools/render.lock.d），前台 5 秒紧轮询 354 轮（22:01:01→22:30:39Z），
  token `nl-sync-b-zh-tw-2026-12-05T22:01:01Z-pid-2304` 取锁。未删/改他人锁。
- 渲染时内存可用 1,531MB（≥500MB 门）。`render.py` rc=0（8 卡 + print PDF 12,824,853 B）；
  `webpdf.py` rc=0（web PDF 2,047,475 B，文字层 46,475 字节）。22:37:38Z 验 token 后双锁释放。
- `.text.md` 新导出（fanout-B `exportB.py zh-tw`）：rc=0，150 题全覆盖；导出前后 SVG 哈希逐字节相同。
  同步前无 .text.md（本版目录未入 git，无 git 基线可 diff）；改前/改后以五层核查（§四）与 p8-compare-before 为准。

## 三、门禁（全部独立重跑，全绿）

| 门禁 | 结果 |
|---|---|
| freeze baseline | 8/8 SVG 字节一致 |
| freeze diff vs core build 13 | rc=0；新增 CJK 885 字（繁体讲解层）、Latin 0（预期） |
| p8 extract | 150/150 |
| p8 compare vs 核心 | CLEAN，keydiff=[137, 138]（翻译题，预期） |
| p8 compare vs 同步前 | CLEAN，keydiff=[]——注：p8-before-zh-tw.svg 系第四任 driver 21:56 由已同步 SVG 保存（第三任 driver 21:11 已重建 SVG），故改前/改后相同；真正的改前/改后以源码断言（Q36 恰改 1 处）与五层核查（§四）为准 |
| occlusion_audit.py | 自测 6 类全触发、干净对照静默；实测 0 flags |
| boxtitle_check.py | 25 titles，348 body lines，0 DEFECT，0 OBSERVE，0 marginal |
| spill_sweep.py | 27 boxes，68 candidates，0 SPILL，68 OBSERVE |
| print/web 文字层 | raw 45,377 B 逐字节一致；-layout 102,187 B 逐字节一致；8 页，1462.5 × 2025 pt |
| P8 最小字号 | 853 spans，最小 10.125pt，0 处 < 9.75pt |
| TO-FILL | print 0、.text.md 0（与核心一致） |

## 四、五层新旧串核查（源码 / SVG / print / web / .text.md）

- 新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`：五层各 1 命中。
- 旧题干 `Rond 19:50 uur ___ wij samen`：五层均为 0 命中。
- P8 答案 36：print/web 均为 `36. af – aftellen : tellen af（可分動詞）`；旧键 `36. tellen af` print 0 命中。
- F1：print `4–0 van Go Ahead` ×4、`0–4 bij Go Ahead` ×0。F2：print `Flower In A Hurricane` ×4、LC21 题干 ×0、`nummer 21` ×1、`nummer 26` ×1（均只在 Q124 干扰项中）。
  F3：print 现在时 ×1、过去时 ×0。

## 五、三产物（实测值，已写 KIT §9 + §10）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-zh-tw.pdf` | 12,824,853 B | `1f18c3e6a2cf7fcc6f8005bec325d4f28988cc24b2a5c2ccabb4fca403c2b890` |
| web PDF `De-Lucerna-VOL7-nl-zh-tw-web.pdf` | 2,047,475 B | `81ca79a825fcf914a9a1ef2002be75851ee58e5108142a6c08caedad3b0fb7f0` |
| `.text.md` `2026-w50-nl-zh-tw.text.md` | 46,910 B | `304e09bc9f39d2dd04d57882e785b0bb1ba8fda5dd0f3e143589bfadc38efc28` |

- 同步前：print/web/.text.md 均不存在（首次渲染导出）。
- SVG 变化：接手时已有 `svg/`（旧 Q36），本次重建后仅 p3/p8 变化（Q36 所在页）——其余 6 页与同步前逐字节相同（以 `svg-before-nl-zh-tw.sha256` 对照）。
- 8 卡目检（逐张看过）：P1–P8 全部干净，无溢出/重叠/压线；P3 Q36 空位在句末、Q41/Q45 Flower #7，P4 PSV 主场 4–0，P5 3voor12 现在时，P7 金句 #5 PSV 4–0、Q107 Flower #7，P8 答案 36 `af`、45 `6`、138 繁体中文主场译文。

## 六、未解决缺陷

- **ABSTRACT.txt 缺失**（fanout 遗留缺口）：本版无 ABSTRACT.txt；insert.py 要求每版有读者语 abstract，须由 fanout/协调员补，不在本同步范围。
- 同步完成 ≠ 定稿：本版仍须独立全量校对（round2）后才算交付。
门禁日志：`hidden_files/w50/scratch-nl-sync-b/`（run-sync-zh-tw.log、freeze-baseline/diff-sync-zh-tw.log、p8-*-sync-zh-tw.log、occlusion/boxtitle/spill-sync-zh-tw.log、render-sync-zh-tw.log、webpdf-sync-zh-tw.log、export-sync-zh-tw.log、print/web-sync-zh-tw.txt、products-after-zh-tw.sha256、svg-before/after-export-zh-tw.sha256）。

## 七、Driver 中断与重起（本版经过）

- 第三任 driver（pid 14797）：21:11:16Z 起 zh-tw，run.py + SVG 门禁全过（TOTAL 150、freeze 8/8、p8 vs 核心 [137,138]），等锁至 480×5s 时约 21:53Z 被运行时重启杀死（未取锁、未渲染）。
- 第四任 driver（21:56 重起，pid 2304，nohup5.out）：跳过 done ×6 后重跑 zh-tw——run.py 2,154 B、TOTAL 150、门禁全绿（本次已在头两分钟内验过 run-sync-zh-tw.log 非空，见 WORK-LOG §6），354×5s 等锁后 22:30:39Z 取锁渲染，本版 DONE 22:38:49Z。
- 注：第四任保存的 p8-before-zh-tw.svg 取自第三任已重建的 SVG（新 Q36），故 p8-compare-before keydiff=[]；真正的改前/改后以源码断言与五层核查为准（§一、§四）。
