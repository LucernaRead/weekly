# SYNC-LOG — 2026-w50-nl-it 同步 core-nl build 13（nl-sync-B）

- 同步目标：core-nl build 13（print `fe1e5ad8…` 13,143,614 B；web `fb5e65cd…` 1,961,741 B；.text.md `8f241288…` 46,276 B；KIT §17；proofread-round1-build13.md 定稿）。
- 同步时间：2026-12-05 16:25–16:56 UTC。未 commit、未 push、未跑 lint --write、未动核心与其他版。

## 一、源码同步（唯一真实改动 Q36；F1/F2/F3 核验在位）

- 接手时源码 Q36 已是新版（2026-12-05 01:53 前任 fix2 改法，`content34.py:76-77`）：
  题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`、键 `af`、gloss `aftellen: tellen af (verbo separabile)` 不变。
  本轮未再改源码（apply_sync_b.py 复核：新题干 ×1、旧题干 ×0、键 `af` ×1、旧键 ×0）。
- F1/F2/F3 源码核验（改前，逐项 grep）：PSV 主场 `4–0 van Go Ahead` ×4、`0–4 bij Go Ahead` ×0；
  Top 40 `Flower In A Hurricane stijgt tien plaatsen naar nummer 7` ×1、Q41/Q107 同型题干 ×2、Q45 `Het verschil tussen nummer 7 en nummer 1` 键 `6`；
  3voor12 `Vrijdag 4 december is het 3voor12` 现在时 ×1、过去时 ×0。全部在位，一字未改。
- 注意：接手时本版 PDF 仍是 2026-12-01 旧版（旧 Q36 + 旧 F1/F2/F3 全错，print `5c91a4c3…`），
  而源码与 .text.md 已是新版——本次同步的实质就是把 PDF 追上源码。

## 二、渲染与锁

- `run.py`（16:25:53Z，无锁）：rc=0，TOTAL 150（页 10/18/18/18/18/18/12/38；A2 48 / B1 71 / B2 31；模型文 100 词），零 FLOW OVERFLOW。
- 等锁：双锁（hidden_files/w50/render.lock.d + tools/render.lock.d），前台 5 秒紧轮询 305 轮（约 25 分钟），
  16:54:11Z 取锁，token `nl-sync-b-it-2026-12-05T16:28:45Z-pid-21948`；期间锁主 zh-cn-sync-b-fix5-it → zh-cn-sync-a-de；未删/改他人锁。
- 渲染时内存可用 959MB（≥500MB 门）。`render.py` rc=0（8 卡 + print PDF 11,375,200 B）；
  `webpdf.py` rc=0（web PDF 1,627,526 B，文字层 48,521 字节）。16:56:09Z 验 token 后双锁释放。
- `.text.md` 重导出（fanout-A `export50.py it`）：rc=0，150 题全覆盖；导出前后 SVG 哈希逐字节相同；
  导出结果与同步前文件逐字节相同（SHA `1e70cc5a…` 不变——.text.md 在接手时已是新 Q36 版）。

## 三、门禁（全部独立重跑，全绿）

| 门禁 | 结果 |
|---|---|
| freeze baseline | 8/8 SVG 字节一致；shipped core SVG 跑后复核无变化 |
| freeze diff vs core build 13 | rc=0；新增 CJK 16 字（全 U+3000 换行）、Latin 449（讲解层翻译，预期） |
| p8 extract | 150/150 |
| p8 compare vs 核心 | CLEAN，keydiff=[137, 138]（翻译题，预期） |
| p8 compare vs 同步前 | CLEAN，keydiff=[]（同步前 P8 SVG 已是新 Q36，见 §一） |
| occlusion_audit.py | 自测 6 类全触发、干净对照静默；实测 0 flags |
| boxtitle_check.py | 19 titles，261 body lines，0 DEFECT，0 OBSERVE，0 marginal |
| spill_sweep.py | 27 boxes，52 candidates，0 SPILL，52 OBSERVE |
| print/web 文字层 | raw 47,547 B 逐字节一致；-layout 108,150 B 逐字节一致；8 页，1462.5 × 2025 pt |
| P8 最小字号 | 395 spans，最小 10.125pt，0 处 < 9.75pt |
| TO-FILL | print 0、.text.md 0（与核心一致：TO-FILL 框以荷兰语/意大利语披露措辞印出，非字面 TO-FILL 串） |

## 四、五层新旧串核查（源码 / SVG / print / web / .text.md）

- 新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`：五层各 1 命中。
- 旧题干 `Rond 19:50 uur ___ wij samen`：五层均为 0 命中。
- P8 答案 36：print/web 均为 `36. af — aftellen: tellen af (verbo separabile)`；旧键 `36. tellen af` print 0 命中。
- F1：print `4–0 van Go Ahead` ×4、`0–4 bij Go Ahead` ×0。F2：print `Flower In A Hurricane` ×4、LC21 题干 ×0、`nummer 21` ×1、`nummer 26` ×1（均只在 Q124 干扰项中）。
  F3：print 现在时 ×1、过去时 ×0。

## 五、三产物（实测值，已写 KIT §9 + 新增 §10）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-it.pdf` | 11,375,200 B | `46433e6e2895b78da221ca742a33740d6742a5bd236a55c562c0765ff27e907c` |
| web PDF `De-Lucerna-VOL7-nl-it-web.pdf` | 1,627,526 B | `478567d5c0c17f8f6252a85e613e26c544e455f084414feb784b6fcf7ba5d192` |
| `.text.md` `2026-w50-nl-it.text.md` | 49,944 B | `1e70cc5acc8d44191fc4a894c9fe67ef0811d60a34989d58c629a0ee247265c1` |

- 同步前：print `5c91a4c3…`（11,375,180 B）、web `1567a3c6…`（1,627,502 B）、.text.md `1e70cc5a…`（49,944 B，不变）。
- SVG 变化仅 p3/p4/p5/p7/p8（Q36、F1、F2、F3 所在页）；p1/p2/p6 与同步前逐字节相同。
- 8 卡目检（逐张看过）：P1–P8 全部干净，无溢出/重叠/压线；P3 Q36 空位在句末，P4 PSV 主场 4–0，P5 3voor12 现在时，P7 金句 #5 PSV 4–0、Q107 Flower #7，P8 答案 36 `af`、45 `6`、138 意大利语主场译文。

## 六、未解决缺陷

无。同步完成 ≠ 定稿：本版仍须独立全量校对（round2）后才算交付。
门禁日志：`hidden_files/w50/scratch-nl-sync-b/`（run-sync-it.log、freeze-baseline/diff-sync-it.log、p8-*-sync-it.log、occlusion/boxtitle/spill-sync-it.log、render-sync-it.log、webpdf-sync-it.log、export-sync-it.log、print/web-sync-it.txt、products-after-it.sha256、svg-before/after-export-it.sha256）。
