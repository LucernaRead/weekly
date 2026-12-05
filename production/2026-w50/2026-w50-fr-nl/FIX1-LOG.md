# FIX1-LOG — 2026-w50-fr-nl（第 1 轮源码修复，fix1）

- 修复范围：仅 `expl.py` 六项（源码行号以当前文件为准）。第 4 轮接续员 2026-12-01 11:28 重渲染落地；本收尾员只做独立核验 + 写本文档 + 更新 WEEKLY-KIT，未重渲染、未取锁。
- 本轮不宣布定稿；定稿须另派独立校对一整轮全量零问题。

## 六项核验（逐项：源码 → 渲染成品）

1. D1 `box_senat`（expl.py:133）「De tekst gaat naar de gemengde commissie.」✓
   源码落位；P6 SVG（`p6-politique.svg`）含 `gemengde`，P6 词表框「— De tekst gaat naar de gemengde / commissie.」；`.text.md` 全句在列。
2. D2 `n_fill5f`（expl.py:297）「Naar het Futuroscope gaan」✓
   源码落位；P8 答案键 72 印为「72. aller (Naar het / Futuroscope gaan)」；`.text.md` 全句在列。
3. `band_p8`（expl.py:39）「EXERCICES & RÉPONSES　OEFENINGEN & ANTWOORDEN」✓
   源码落位；P8 SVG 带题「OEFENINGEN & ANTWOORDEN」（46pt bold，书衣绿带）。
4. `un point`（expl.py:158）旧释「een eenheid in het klassement」→「een eenheid in de stand」，不越框 ✓
   源码落位；P4 SVG 词表行「un point — een eenheid in de stand」（x=1461.5，21.5pt）；Newsreader 实测宽 344.2px ≤ 可用 400.5px（框右缘 1862）；旧释实测 409.3px，确实越框。SVG 全版无 `klassement`。
5. `un prime`（expl.py:165）旧释「de live-uitzending op zaterdag」→「de zaterdagavondshow」，不越框 ✓
   源码落位；P5 SVG 词表行「un prime — de zaterdagavondshow」（x=1461.5，21.5pt）；Newsreader 实测宽 342.3px ≤ 可用 400.5px；旧释实测 415.3px，确实越框。SVG 全版无 `live-uitzending`（`m_prime` :182 的「prime : de live-uitzending op zaterdag (a)」是另一条词汇注释，不在词表行内，不受此项约束）。
6. L1 `n_gp3`（expl.py:316）「vier infinitieven: choisir」✓
   源码落位；第 99 题（P7 跟练）键为 `choisir`，P7 印「Grammaticapunt: vier werkwoorden in de / infinitief — gagner, voter, s'illuminer, choisir.」；该注记按 `PRINT_NOTES` 设计未印入 P8（99 不在 121 印出注记集内，与核心版一致），故 `.text.md` 无此字串 diff 行，符合预期。

## 不得改动项

- expl.py:47 `g6` 中「de tekst gaat terug naar de Kamer」为正确语境，未改动 ✓（freeze diff 逐串核对：该串以「une nouvelle lecture : de tekst gaat / terug naar de Kamer」形态仍在 P6）。
- Q58 正确，不列为问题：P8 键「58. Le Mans (Le Mans wint in / Marseille)」，与核心版键一致（p8 compare keydiff 仅 [150]）。

## 重渲染成品（2026-12-01 11:28，第 4 轮）

- 印刷 PDF `La-Lucerna-VOL7-fr-nl.pdf`：8 页，11,028,117 字节，SHA-256 `71da053082e13627d20fab9b33a3e8665aa3d64a032ee225216112f25292f5c7`。
- 网页 PDF `La-Lucerna-VOL7-fr-nl-web.pdf`：8 页，1,129,402 字节（< 7 MB），SHA-256 `35b57153ad9fa89dcf30955fbacae38581445941bc985cc6e9d7d97f4058ade0`。
- `.text.md` `2026-w50-fr-nl.text.md`：50,600 字节，SHA-256 `78ce00fed0c7e67170476249c90cc8e7e482c92d83ba7eeb410a3d79aa7d8397`；与第 4 轮导出 `text-r4.md` 逐字节一致。
- 8 SVG SHA：p1 `b19b4222778ec2b0d39023da0bdef7bb97810b6ccdb9b5bb7a76b9577f4c350a`、p2 `004bde7598299f1bbbd5e17a5d5204d0a5b3d59c0e2bcca831401bec50eaa7d4`、p3 `6f6e78fb4765f199f9ca780adfae9816b5772d96da733f11e147e3a7dec78eac`、p4 `3fea5ffdfe196a37155e315f962abd38f4e3b97c17aa55de7d9a54bfeb63e428`、p5 `d49ce813bbb0e9490add0dba4439658887306c87ca04c654835c58e9778b587f`、p6 `fc65fe302ee612bb7dc60fee187b0b40076b5354dbf944ac812708a4b3222916`、p7 `b4709cdb50c522aee22abd33b6db8328388b619c3ef61b5289ef0f374ddde0da`、p8 `25c505c7a686a93e49652ce01ef43023cf641501729a01fac1a34e9b105455e8`（p1/p2/p3/p7 与 fix 前相同；p4/p5/p6/p8 因本轮修复变化）。

## 门禁（本收尾员独立重跑，verify-r5；全部只读）

| 门禁 | 结果 |
|---|---|
| freeze baseline（核心重跑） | 8/8 SVG byte-identical，rc=0 |
| freeze diff（核心 vs 本版） | 新增 CJK 37，全为 U+3000；新增 Latin 串 498（p1 +34/−25，p2 +53/−42，p3 +41/−37，p4 +59/−44，p5 +46/−35，p6 +38/−32，p7 +52/−36，p8 +221/−213），rc=0 |
| p8 extract（--total 150） | 印出注记 121/150（parse: joined），rc=0 |
| p8 compare（对核心 P8） | CLEAN，121=121，missing=[]，extra_count=0，keydiff=[150]，rc=0 |
| occlusion_audit.py | 自检 OK（6 类阳性对照全触发），0 flags，rc=0 |
| boxtitle_check.py | 40 titles，284 body lines，0 DEFECT，0 OBSERVE，0 marginal，rc=0 |
| spill_sweep.py | 33 boxes，117 candidates，0 SPILL，rc=0 |
| print/web 文字层 | pdftotext 逐字节一致（plain 各 50,891 字节；-layout 各 104,899 字节） |
| P8 最小字号（PyMuPDF） | print/web 均为 10.875pt，505 spans，0 spans < 9.75pt（≥ SOP §1.1 下限 9.75pt，未达 11.25pt 目标值，属第 4 步让步） |
| TO-FILL 计数 | `grep -c VOL.8`：`.text.md` 16 处，print PDF 文字层 16 处 |

注：第 4 轮 `gates-fix1-r4.log` 中 p8 extract（rc=2，参数误用）与 occlusion（rc=2，`--json-dir` 不支持）两项当时未跑出结论；本轮以正确参数独立重跑，结论如上表（extract 121/150、occlusion 0 flags），其余 r4 结论（freeze 8/8、p8 compare CLEAN、boxtitle 0、spill 0、文字层一致）本轮复核一致。

## 存档

- 第 4 轮：`hidden_files/w50/scratch-fr-nl-fix1/` 下 `render-fix1-r4.log`、`gates-fix1-r4.log`、`freeze-diff-r4.json`、`p8-compare-r4.json`、`text-r4.md`、`print-r4.txt`、`web-r4.txt`。
- 本轮独立核验：同目录 `verify-r5/` 下 `gates-verify-r5.log`、`freeze-diff-r5.json`、`p8-extract-r5.json`、`p8-compare-r5.json`、`occlusion-r5.json`、`print-r5.txt`、`web-r5.txt`、`print-layout-r5.txt`、`web-layout-r5.txt`、`p8-fontsize-r5.txt`。
