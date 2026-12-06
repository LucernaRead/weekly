# FIX2-LOG.md — W50 Japanese (ja) fan-out, German reader edition (ja-de)

## 1. 修复对象（proofread-round2.md §一 M1，轻微 · 德语答案层）

P8 答案 139（E 节翻译题）为片段句，缺谓语。答案键不变（E 节无字母键），其余 149 条答案不受影响。

| # | 位置 | 旧 | 新 |
|---|---|---|---|
| 1 | P8 答案 139 德语钥（`content8.py:73`，`f.ex` 的 key） | `Schlagwort-Nominierungen: 5. November.` | `Die Schlagwort-Nominierungen wurden am 5. November verkündet.` |

注记 `Vergleiche Seite 1` 未动；题面（流行語のノミネートは、11月5日に発表されました）未动。
源码核实（重渲染前）：新句在 `content*.py` 中恰好 1 处（`content8.py:73`），旧片段在
`.py` 中 0 处；fix1 五处全部在位（`2戦の合計点` ×2：`content8.py`/`content56.py` 各 1；
`Die Zeitangabe steht am Satzanfang`、`einwerfen` 各 1；`Monakis erster` 在 `content56.py:113`；
旧串 `6戦`/`Zeitwort`/`einreichen`/`MONA-KI` 全部 0 处）。

前情：本轮 fix2 首派员已于 07:46:57Z 改好源码并备好渲染脚本与门禁脚本
（`scratch-ja-de-fix2/`：`wait-render-fix2.sh`、`gates_fix2.py`、fix1 态 SVG 快照
`svg-prefix-fix2/` + `p8-prefix-fix2.svg`），等锁 07:50–07:59（日志 540 秒）后中断、
未取到锁。本次为接续重派：复用其脚本（token 已换新、轮询按任务书改为 5 秒），源码改动
本身未再动（只改这一处）。

## 2. 重渲染（2026-12-05，单锁协议）

- 锁：只取 goals 侧 `hidden_files/w50/render.lock.d`（mkdir + owner.txt 验 token 后释放）；
  未查/未取 `weekly-git/tools/render.lock.d`。`wait-render-fix2.sh`（5 秒前台轮询，20 分钟上限）。
  本次等锁 137 秒（锁主 `ja-es-fix1-r3`，10:03:48Z 取到），渲染前内存 available 1184 MB（≥500 MB 门）。
- 流程：`run.py`（10:03:48–10:04:05Z，rc=0，TOTAL 150，A2 48 / B1 75 / B2 27；
  页 10/18/18/18/18/18/12/38；零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE）
  → `render.py`（rc=0，cards 8 张 + print PDF）
  → `tools/webpdf.py svg`（rc=0，2,328,291 字节，50,796 text bytes）
  → `export-textmd-fanout.py de`（rc=0，53,007→53,031 字节、3975→3977 行）。
  锁 10:05:02Z 验 token（`ja-de-fix2-r2-2026-12-05T10:01:31Z-pid6790`）后释放。
- 日志：`hidden_files/w50/scratch-ja-de-fix2/render-de-fix2.log`（+ `run-de-fix2.log` /
  `render-de-fix2-render.log` / `webpdf-de-fix2.log` / `export-de-fix2.log`）；
  首派员等锁日志另存 `render-de-fix2-attempt1.log`。

## 3. 新产物（旧产物对照）

| 产物 | 旧 SHA-256 / 字节 | 新 SHA-256 / 字节 |
|---|---|---|
| print `Lucerna-VOL7-JA-DE.pdf` | `d4a8f0e8ebe2bad5d05feb9c3b99ec480f34f83dd7149ef3711a81557df62c6b` / 19,421,062 | `745fa7979256f85091ec46fae0ee8eec66f4b8a4b2a972b97985a0991fb4c6a7` / 19,421,083 |
| web `Lucerna-VOL7-JA-DE-web.pdf` | `f63d03f83f19f68d4b9db37569ca470f3178390a87f8424c6a8673b62b2ea907` / 2,328,278 | `fd98825e32261c2773f4866e7ff2efa09020c0955851822b97072129de43f799` / 2,328,291 |
| text `2026-w50-ja-de.text.md` | `66fbe47ac2e44c24a4cf3fcc315272cccc96c9d23031581cf1eba45acf10f6b9` / 53,007 | `84f900c15d6ae9e6b1601da455b8bc24340deb752a4f0eaee6ca141b6dfdc997` / 53,031 |

## 4. 核验：答案 139 新句 / 旧片段（新产物直接验）

- 新句在 P8 答案区印为两行（栏宽所致，同一栏内连续两行）：
  `139. Die Schlagwort-Nominierungen wurden am 5. November` /
  `verkündet. — Vergleiche Seite 1`。SVG、`.text.md`、pdftotext 三处均为此分行形态，
  拼接后全串正确；同节 137/138/140 全句各 1 处，未动。
- SVG 拼接行：旧片段 `Schlagwort-Nominierungen: 5. November.` 全版 0 处；
  新句两半各 1 处；`6戦` 0 处、`2戦`（pdftotext）2 处。
- print PDF pdftotext：50,796 字节（= web，> 0；fix1 为 50,782，+14 即新句净增）。

## 5. 门禁（`gates_fix2.py de`，日志 `scratch-ja-de-fix2/gates-de/gates-fix2.log`，ALL PASS，exit 0）

| 门禁 | 结果 |
|---|---|
| freeze baseline（clean dir 重跑 run.py，8 SVG sha256） | 8/8 byte-identical |
| freeze diff vs fix1 前快照（`scratch-ja-de-fix2/svg-prefix-fix2`） | 变更页仅 {8}；增 2 串 / 减 1 串，恰为新句两半 vs 旧片段一行，无其他串 |
| freeze diff vs 现行核心 | CJK added {U+3000 ×10、語 ×1、ま ×1、す ×1}（与 fix1 一致，未变）；旧片段无残留；Latin added 411（fix1 为 410，+1 为新句换行多出的串） |
| p8.py extract 150/150；compare vs 现行核心 | CLEAN，keydiff [137, 138, 139, 140]（预期）；vs fix1 前 P8 CLEAN，keydiff [139]（仅本处） |
| 单选键分布（64 单字母键） | A24 / B23 / C17，未回退 |
| occlusion_audit.py（阳性对照先过） | rc=0，0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | rc=0，44 titles、516 body lines、0 DEFECT、0 OBSERVE |
| spill_sweep.py | 0 SPILL，129 OBSERVE（36 盒，与 fix1 一致） |
| overflow sweep（right>1890 或 y>2690） | 0 flags |
| print/web 文字逐位比对（PyMuPDF） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | 9.98 pt（≥ 9.75 pt 门；与 fix1 一致） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| ja-core-checks.py / ja-core-bandscan.py | rc=0 / rc=0 |
| .text.md P8 Answers 附录 | 1–150 全（150 个 distinct 编号） |

注：首轮门禁报 4 个 FAIL，全部是门禁脚本自身的分行检查误报（与 fix1 同类）——
新句在 SVG/`.text.md`/pdftotext 里跨两行，脚本按整串 `count(NEW)` 查不到；且 SVG
按 y 拼行时他栏文字会插进两半之间，整页 flatten 也拼不回。已按 fix1 的分片做法修
脚本：SVG 查两半分片各 1 处、`.text.md`/pdftotext 查空白归一化后的整串、freeze
`intended_subs` 补两半分片；重跑后 ALL PASS（exit 0）。内容本身首轮即正确，
freeze diff 与 p8 compare 首轮已证实。

## 6. 8 卡目检（新 print PDF，100 DPI，`scratch-ja-de-fix2/qc-de/p-1–p-8.png`）

8/8 逐页看过，无溢出、重叠、压页脚。重点确认：P8 答案 139 卡面印完整句
`Die Schlagwort-Nominierungen wurden am 5. November verkündet. — Vergleiche Seite 1`
（两行）；fix1 五处卡面均仍在位——P6 右栏「GPのポイント」框印
`シリーズポイント — 2戦の合計点`、P8 F-143 选项 a 印 `a. 2戦の合計点`、P8 答案 143 印
`die Gesamtpunkte aus 2 Wettkämpfen a`、P7 诊所第 4 条印
`Die Zeitangabe steht am Satzanfang.`、Satzmuster 印 `Muster: bitte bis … einwerfen.`、
P8 答案 81 印 `Monakis erster Kōhaku-Auftritt`。P6 图表柱形比例正确（30/30/28/28/24）。
P1/P3/P4/P5 的 TO-FILL 占位为填数前已知状态，非本次修复范围（proofread-round2 已记）。

## 7. 状态

修完，未定稿。须重校（另派全量校对一轮，零问题才算定稿）。KIT §3 门禁表与 §4 已按
本次新产物更新。
