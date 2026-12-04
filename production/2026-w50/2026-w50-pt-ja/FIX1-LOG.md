# W50 pt-ja fix1 — boxtitle 溢出修复记录

- **修复员**：pt-ja fix1（2026-12-01 EST）
- **依据**：`proofread-round1.md`（未定稿，5 处真实缺陷 M1 + M2×4）；boxtitle 证据 `scratch-pt-ja-round1/boxtitle-ja.log`
- **渲染锁**：`render.lock.d`（owner pt-ja-fix1，2026-12-01T17:11:28Z 起锁，无等待；内存可用 1,289 MB）
- **修法**：缩短两处日译（意译保留原意），未加宽框、未改其他内容

## 修了什么（仅 5 处，源码 2 文件）

| 缺陷 | 位置 | 改前 | 改后 |
|---|---|---|---|
| M1 | P1 `content12.py:43`（`f.box` 标题） | `A SEMANA EM NÚMEROS　数字で見る一週間`（右溢 +51.1px，末字「間」截断且与右侧栏文本重叠） | `A SEMANA EM NÚMEROS　今週の数字` |
| M2 | P2 `content12.py:197` | `E VOCÊ?　あなたのことを話しましょう`（右溢 +44.0px） | `E VOCÊ?　あなたについて話そう` |
| M2 | P3 `content34.py:52` | 同上 | 同上 |
| M2 | P4 `content34.py:146` | 同上 | 同上 |
| M2 | P5 `content56.py:50` | 同上 | 同上 |

注：接手时版目录源码中 M2 四处已是短译「あなたについて話そう」（与 `scratch-pt-fanout-B/validate-ja/` 的长译版仅差这 5 行），但 SVG/PDF 仍是长译渲染；M1 当时源码为删 gloss 版（`f.box("A SEMANA EM NÚMEROS"`，无日译），fix1 改为保留 gloss 的短译「今週の数字」（与本版其余框题均带日译的体例一致，原意「本周的数字」不变）。最终源码与 fanout-B validate 版逐行 diff 恰为上述 5 行，无其他改动。重渲染后 SVG 中长译 2 串出现 0 次，短译 5 处各 1 次。

## 重渲染

- `run.py`：TOTAL 150（A2 48 / B1 71 / B2 31；与 round1 一致）
- `render.py`：cards 8 张 + print PDF
- `tools/webpdf.py`：web PDF 8 页
- `gen_textmd.py`（fanout-B `gen_textmd.py` + `cfg_ja.json`）：`.text.md` 再生成与旧文件**逐字节一致**（5 处标题不在 `.text.md` 文本块内，故文件本身无需改动）

## 门禁结果（全绿）

| 门禁 | 结果 |
|---|---|
| boxtitle_check.py | **0 DEFECT，0 OBSERVE，0 marginal**（24 titles，280 body lines；round1 为 5 DEFECT） |
| gates_core.py | **17/17 PASS，FAILURES: none**（与 round1 逐行一致；唯一数值变化：页框右缘最小余量 4.0px → 47.6px，即 M2 溢出消除） |
| freeze baseline（core-pt 复现） | **8/8 SVG 逐字节一致**；core SVG 跑前跑后无变化 |
| freeze diff（core vs ja） | 通过：新增 CJK 4,148 字（round1 4,163，差 −15 = 5 处短译缩减的字符数）；新增拉丁串 289 条，与 round1 一致；核心葡语正文零改动 |
| p8.py extract --total 150 | **150/150** |
| p8.py compare（core vs ja） | **CLEAN**：missing=[]，extra=0，keydiff=[] |
| occlusion_audit.py | 自检通过，**0 flags**（core 0，新增 0） |
| spill_sweep.py | **0 SPILL**（103 candidates 全为 OBSERVE，与 round1 相同） |
| print/web 文字层 | **一致**：pdftotext plain 各 50,421 B、-layout 各 105,078 B，diff 0 行 |
| P8 最小字号（PyMuPDF，web PDF p.8） | **10.125 pt**（≥9.75，与 round1 相同） |
| 目检（5 处裁图） | 5 张裁图逐张看过：P1 末字「字」、P2–P5 末字「う」均完整落在米色框内，框右有余白，无截断、无重叠 |

## 新 SHA（fix1 后）

- `2026-w50-pt-ja.text.md`：41,389 B；SHA-256 `206155f0722d17cd457f7fdc721d16709656fbcb70b5deeac5b81609b4f0eaa1`（未变）
- `A-Lucerna-VOL7.pdf`（print）：17,466,010 B，8 页；SHA-256 `c0e84f26fac20380015a0ce5c624af5dae88f97bae74e051cdf10434c9217e5d`
- `2026-w50-pt-ja.web.pdf`（web）：1,487,605 B（<7 MB），8 页；SHA-256 `305564af41a5cfadc673337a32eb48ebe232a7ef7911c1d355435222d2678572`

## 不动项（本次未碰）

- R3-n1（复仇者 17 日→16 日）、M9（P4 模拟器三数无具名来源）、TO-FILL A–G 12 处、观察项 O1–O3。
- 未 commit、未 push、未跑 lint --write、未碰其他周、未发 Discord。
- 既有警告（非本次引入）：`run.py` 的 `!! FLOW OVERFLOW [P8-keys] col 3 y=2552 need 16 bottom 2560` 与 fanout-B 渲染日志中同一行逐字相同，属 P8 既有状态；content8.py 未动，REG 仍为 150。

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ja-fix1/`（run/gates/render/webpdf/gen_textmd/boxtitle/p8/freeze/occlusion/spill/text-layer 日志、5 张目检裁图、本文件所引 SHA 清单）
