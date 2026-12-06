# FIX1 LOG — 2026-w50-en-it (round1 → fix1)

- 版：2026-w50-en-it（目标英语，读者意大利语），VOL.7，刊期 2026 年 12 月 7–13 日
- 依据：`proofread-round1.md`（2026-12-02 04:31，结论未定稿，2 个问题）
- 修复员：en-it fix1（第二任，scratch `scratch-en-it-fix1b`）
- 时间：2026-12-02 07:07–07:15 UTC（锁内渲染 07:07:17–07:10，门禁 07:11–07:12）
- SOP：本地 `SOP.md`（commit 1462daca；git fetch 失败，以本地版为准）

## 0. 接手状态（已核实）

- 上一任 fix1 员（04:34–04:35）已把两处源码改成修复后文案（`content12.py:84-85`、
  `content34.py:20`），但未渲染、未写日志、未留产物：三产物 SHA 与 round1 报告一致
  （print `d404abb0…`、web `3e26844c…`、text `34d9e205…`），SVG/PDF/text.md 内仍是旧文案。
- 本轮逐项核对 round1 报告原文后确认：源码现文案与 round1 要求的修复完全一致，
  且源码中已无旧字符串（`*.py` 全文 grep “while he was filming / di ricerca cambia /
  non numeri esatti di ricerca” 0 命中），故直接采用这两处源码改动，未另改他处；
  除这两行外未改动任何源码。全部验证与重渲染由本轮从头完成。

## 1. 修复 1（阻塞 · P1 SEARCHES 图注溢出）

- 位置：P1 右栏 SEARCHES OF THE WEEK 面板下方两行意大利语小字，`content12.py:84-85`
- 改动（仅缩短文案，字号/坐标不变）：
  - L84：`"L'interesse di ricerca cambia durante la giornata."`（18.5pt）
    → `"L'interesse cambia durante la giornata."`
  - L85：`"Interesse relativo, non numeri esatti di ricerca."`（19pt）
    → `"Interesse relativo, non numeri esatti."`
- 修复前实测（Newsreader Regular，PIL 10 倍精度；奶油面板右缘 1862.0，文字 x=1461.5）：
  旧 L84 行宽 411.3px（右缘 1872.8，溢出约 10.8px；round1 boxtitle 读数 over=+10.5px）、
  旧 L85 行宽 406.3px（右缘 1867.8，溢出约 5.8px；boxtitle over=+5.5px）。
- 修复后实测：新 L84 行宽 327.7px（右缘 1789.2，面板内余 72.8px）、
  新 L85 行宽 320.4px（右缘 1781.9，面板内余 80.1px）。
- 四层落地：源码 ✓ / SVG（`svg/p1-front.svg` 新文案 2 处，旧文案 0 处）✓ /
  print PDF 文字层 ✓ / web PDF 文字层 ✓ / text.md ✓。
- 像素核实（新卡 `cards/p1-front.png`）：L84 最右墨迹 x=1796、L85 x=1785，
  面板右缘 1862，分别留 66px / 77px。裁剪图目视确认两行收在奶油面板内：
  `scratch-en-it-fix1b/qc-p1-searches-caption-fix1.png`。
- 门禁：`boxtitle_check.py` **0 DEFECT，0 OBSERVE，0 marginal**（20 titles，190 body lines，
  rc=0；round1 为 2 DEFECT）。

## 2. 修复 2（次要 · P3 Moyin 时间措辞）

- 位置：P3 Bake Off 文章末段，`content34.py:20`（f.para 内句）
- 改动：`"He earned a first in his degree while he was filming."`
  → `"He went on to earn a first in his degree."`
  （BBC 原文：毕业论文在拍摄结束一个月后才交，一等学位是拍摄结束后获得的。）
- 四层落地：源码 ✓ / SVG（`svg/p3-culture.svg` y=2427.6/2464.1 行内
  “He went on to earn a / first in his degree.”）✓ /
  print PDF 文字层（空白折叠后命中）✓ / web PDF 文字层（同）✓ / text.md ✓；
  旧句 “while he was filming” 在 print/web 文字层均为 0 命中。
- 版式影响：该段在 P3-main col 0 仍占 10 行（末行 y=2537.1 “champion.” 不变），
  练习区行位置不变；Flow 末端位置不变，run log 0 FLOW OVERFLOW。

## 3. 渲染（持锁全量）

- 锁：`hidden_files/w50/render.lock.d/`，token `en-it-fix1b-2026-12-02T07:07:17Z`；
  07:07:17 轮询 1 次即获得（前一持有者 fr-pt-sync 刚释放），
  渲染后验 token 释放，锁目录未删、他人锁未动。
- 内存：渲染前可用 1,325–1,354 MB（>500 MB 门槛）；磁盘 104G/150G。
- 临时目录：`scratch-en-it-fix1b/tmp`（workspace 下，未用 /tmp）。
- 命令（`tools/venv/bin/python`）：`run.py` rc=0（TOTAL 150，0 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE）→ `render.py` rc=0 →
  `tools/webpdf.py svg/ The-Lucerna-VOL7-en-it.web.pdf` rc=0 →
  `export_text_fanout.py it` rc=0（registry keydiff vs core 仅 [150]）。
- 新产物 SHA（旧 → 新）：
  - print `The-Lucerna-VOL7-en-it.pdf`：16,976,194 B → **16,976,176 B**，
    `135fe9fd552c4d0d3045e34771fff2a2e0db159ad91286f488b2f6403cba9ecd`
  - web `The-Lucerna-VOL7-en-it.web.pdf`：1,745,271 B → **1,745,249 B**，
    `ca506b3da72fab9d6be8aad5ee3d953ce4cdfc678df496f2aaea2ddbc5191e97`
  - text `2026-w50-en-it.text.md`：53,916 B → **53,882 B**（仍 1,333 行），
    `b653561847050f3ebfdf94ab866c8ffbfcee9fd763641851199216c2022e5dc2`
  - cards：9,358,719 B → **9,355,550 B**（P1–P8 PNG 1950×2700）
  - ABSTRACT.txt 未变：305 B，`2c9df5e8d0672c7afdfef68cada55feea1419404d3b31f53cab83df7e2d92b76`
- 仅改上述两项源码：除 `content12.py`、`content34.py` 各一行外，
  其余源码、图片、ABSTRACT.txt 均未动；core-en 未动（SVG 仍为 12-01 02:30 版）。

## 4. 门禁（全部重跑，新产物）

| 门禁 | 结果 |
|---|---|
| `gates_post.py` | **ALL PASS**。run_log_clean HEAD=0 FLOW=0 BOXTITLE=0 total150=True；p8 extract 74/150；p8 compare **CLEAN，keydiff=[150]**（Q150 开放写作题，key 已翻译，合法）；freeze repro **8/8 SVG 字节一致**；print/web 文字 8/8 页，posdiff=0，msdiff=0（各页 token 数 881/950/1061/894/981/1112/986/1868；P1 −4、P3 −1，均为本次缩句所致）；pdftotext print = web = **48,343 B，字节一致**；P8 答案区最小字号 **11.25pt**（中位 11.25pt，134 spans）；P8 level chips core = edition {A2:6, B1:12, B2:4}；§1.1 SVG 审计：off-palette {}，无金色，0 描边矩形，VOL.7 计数 11 = core 11，纸色 `#fbfaf6` 填充 8，footer `·` 0 |
| `freeze.py diff` core vs it | rc=0。新增 CJK 9 个，全部为 U+3000（SOP §1.1 分隔符，无 CJK 正文）；JSON 审计：删除 226 个字符串（每页 19/22/21/18/18/18/35/75），**最长仅 2 字符**，无正文被删；新增字符串无一长于 50 字符，均为意大利语讲解层；P1 新增列表含两行新图注原文。注：工具 stdout 的增删总数（274/266）与 JSON 明细（242/226）口径不同，系工具计数口径差异（round1 报告的 238 与 KIT 的 270 亦如此）；审计结论以 JSON 明细为准。P3 删除由 17→21（+4）为 Moyin 段换行位移的短碎片，无长串 |
| `occlusion_audit.py` | 自检 OK（6 类预埋全部触发），**0 flags**；core 0；NEW vs core 0 |
| `boxtitle_check.py` | **0 DEFECT，0 OBSERVE，0 marginal**（20 titles，190 body lines），rc=0 |
| `spill_sweep.py` | **1 SPILL，152 OBSERVE**；唯一 SPILL 与 round1 完全相同：P1 IN BRIEF 奶油框已知 core-origin 项（+10.40px，“Palace. (p. 5)”），**不在本轮修复范围**（见 KIT “Known defect”，须 core-fix）；无新增 SPILL |

## 5. 未动项（round1 已知，照旧）

- TO-FILL T1–T4（4/4 在位），填数轮事项。
- Q126 双正确答案（core-en 继承），填数轮修题干。
- P1 IN BRIEF spill +10.40px（core-origin，见上表）。

## 6. 状态

- fix1 完成：round1 的 2 个问题均已修复并四层落地，机械门禁全绿（除已知 core-origin
  spill 一项与 round1 完全相同）。
- **修完不等于定稿**：按 SOP §8，须另派 round2 从头全量重校一轮，零问题才算定稿。
  本日志不作定稿结论。

## 7. 日志与证据

- `hidden_files/w50/scratch-en-it-fix1b/`：`lock-wait.log`、`build-fix1.log`、
  `build-it-rerun.log`、`render-it.log`、`webpdf-it.log`、`export-it.log`、
  `gates.log`、`gates/`（gates-it.json、freeze-diff-it.json、p8-extract-it.json、
  p8-compare-it.json、occlusion-it.json、2026-w50-en-it.json）、
  `qc-p1-searches-caption-fix1.png`（P1 图注裁剪目视图）。
- 未 commit、未 push、未跑 `node lint.mjs --write`、未手改 index.json、未 `git add -A`。
