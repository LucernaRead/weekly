# FIX1-LOG.md — W50 Japanese (ja) fan-out, German reader edition (ja-de)

## 1. 修复对象（proofread-round1.md §一 F1，重大 · 事实错误）

ISU 大奖赛系列积分规则：每名选手最多参加 2 站，系列总分 = 2 站合计（最高 30 点 = 15+15）。
旧版三处全错（`6戦の合計点` / `6 Wettkämpfen`），答案键不变（仍为 a）。

| # | 位置 | 旧 | 新 |
|---|---|---|---|
| 1 | P6 右栏「GPのポイント」框 | `シリーズポイント — 6戦の合計点` | `シリーズポイント — 2戦の合計点` |
| 2 | P8 F 组 143 题选项 a | `a. 6戦の合計点` | `a. 2戦の合計点` |
| 3 | P8 答案 143 德语简析 | `= die Gesamtpunkte aus 6 Wettkämpfen a` | `= die Gesamtpunkte aus 2 Wettkämpfen a` |

同批源码另含 P7 德语两处修正（fix1 源码已改，本轮随重渲染落地）：
诊所第 4 条 `Das Zeitwort steht am Satzanfang.` → `Die Zeitangabe steht am Satzanfang.`；
Satzmuster 例句 `Muster: bitte bis … einreichen.` → `Muster: bitte bis … einwerfen.`；
读者来信栏 `MONA-KIs erster Kōhaku-Auftritt` → `Monakis erster Kōhaku-Auftritt`（P8 答案 81 同文）。

源码核实（重渲染前）：两版 `content56.py:155` 与 `content8.py:80` 均为 `2戦`，`6戦` 在
`content*.py` 中 0 命中；两版 SVG 逐行拼接核对 P6/P8 各 1 处 `2戦`；旧版 PDF 确含 F1
错误（print/web 各 2 处 `6戦`）。Q52–56、Q88–93、Q97 的数字（30/28/24、30−28=2、1 位 15 点）
在 2 战合计下全部成立，无需改任何数字或键。

## 2. 重渲染（2026-12-05，单锁协议）

- 锁：只取 goals 侧 `hidden_files/w50/render.lock.d`（mkdir + owner.txt 验 token 后释放）；
  未查/未取 `weekly-git/tools/render.lock.d`。`wait-render.sh` 已按单锁重写（前台 1 秒紧轮询，
  20 分钟上限）。本次等锁 1106 秒（依次排在 ko-it-fix1、fr-sync-E2-ja、de-pt-fix2、
  en-sync-B-ja、sync-E-B2-fr-zh-cn、it-de-fix2 之后，07:19:28Z 取到，未超 20 分钟上限），
  渲染前内存 available 1425 MB（≥500 MB 门）。
- 流程：`run.py`（07:19:28–07:19:54Z，rc=0，TOTAL 150，A2 48 / B1 75 / B2 27；
  页 10/18/18/18/18/18/12/38；题型 Ausfüllen 50、Auswahl 51、Zuordnen 12、Satz bilden 8、
  Richtig/Falsch 11、Lückentext 13、Übersetzen 4、Schreiben 1；零 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE）→ `render.py`（rc=0，cards 8 张 + print PDF）→
  `tools/webpdf.py svg`（rc=0，2,328,278 字节，50,782 text bytes）→
  `export-textmd-fanout.py de`（rc=0，53,007 字节、3975 行）。锁 07:20:59Z 验 token 后释放。
- 日志：`hidden_files/w50/scratch-ja-de-es-fix1/render-de-fix1.log`（+ `run-de-fix1.log` /
  `render-de-fix1-render.log` / `webpdf-de-fix1.log` / `export-de-fix1.log`）。

## 3. 新产物（旧产物对照）

| 产物 | 旧 SHA-256 / 字节 | 新 SHA-256 / 字节 |
|---|---|---|
| print `Lucerna-VOL7-JA-DE.pdf` | `ecff2cf43547d5cdf1182418f94e9bce9ed33463c239042f6b64268d2c90e3dd` / 19,421,070 | `d4a8f0e8ebe2bad5d05feb9c3b99ec480f34f83dd7149ef3711a81557df62c6b` / 19,421,062 |
| web `Lucerna-VOL7-JA-DE-web.pdf` | `16ff6108ce34b247f794a5b9b0bfe18268e712f0bc99f1c3200a5e8cf6643856` / 2,328,287 | `f63d03f83f19f68d4b9db37569ca470f3178390a87f8424c6a8673b62b2ea907` / 2,328,278 |
| text `2026-w50-ja-de.text.md` | `e54be60d6c306aea40730499cabad4bb4cd444a2a74dc20d8d90b94f334a65f2` / 53,007 | `66fbe47ac2e44c24a4cf3fcc315272cccc96c9d23031581cf1eba45acf10f6b9` / 53,007 |

## 4. 核验：6戦 / 2戦（新产物直接验）

- SVG 拼接行：`6戦` 0 处；P6 `シリーズポイント — 2戦の合計点` 1 处；P8 `2戦の合計点` 1 处；
  P8 gloss `die Gesamtpunkte aus 2 Wettkämpfen a` 1 处、`6 Wettkämpfen` 0 处。
- `.text.md`：`6戦` 0 处；split 形 `— 2\n戦の合計点` 1 处、`a. 2\n戦の合計点` 1 处；
  `— 6` / `a. 6` 0 处；`2 Wettkämpfen` 1 处、`6 Wettkämpfen` 0 处；
  P7 `Die Zeitangabe steht am Satzanfang` / `einwerfen` / `Monakis erster` 各 1 处，
  `MONA-KI` / `Zeitwort` / `einreichen` 0 处。
- print PDF pdftotext：50,782 字节（= web，> 0）；`6戦` 0、`2戦` 2、
  `6 Wettkämpfen` 0、`2 Wettkämpfen` 1。
- ABSTRACT.txt 未动（单行、无 ASCII 双引号，德语刊头起首）。

## 5. 门禁（`gates_fix1.py de`，日志 `scratch-ja-de-es-fix1/gates-de/gates-fix1.log`，ALL PASS）

| 门禁 | 结果 |
|---|---|
| freeze baseline（clean dir 重跑 run.py，8 SVG sha256） | 8/8 byte-identical |
| freeze diff vs 改前快照（`scratch-ja-de-fix1/svg-prefix-fix1`） | 变更页 {6, 7, 8}（符合预期）；增减串仅为 §1 的 F1 三处分片 + P7 三处德语修正，无其他串 |
| freeze diff vs 现行核心 | CJK added {U+3000 ×10、語 ×1、ま ×1、す ×1}（与 KIT §3 一致）；无 F1 残留（无 `6戦` / `6 Wettkämpfen`） |
| p8.py extract 150/150；compare vs 现行核心 | CLEAN，keydiff [137, 138, 139, 140]（预期）；vs 改前 P8 CLEAN，keydiff [] |
| 单选键分布（64 单字母键） | A24 / B23 / C17，未回退 |
| occlusion_audit.py（阳性对照先过） | rc=0，0 flags |
| boxtitle_check.py | rc=0，0 DEFECT |
| spill_sweep.py | 0 SPILL，129 OBSERVE（36 盒） |
| overflow sweep（right>1890 或 y>2690） | 0 flags |
| print/web 文字逐位比对（PyMuPDF） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | 9.98 pt（≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| ja-core-checks.py / ja-core-bandscan.py | rc=0 / rc=0 |
| .text.md P8 Answers 附录 | 1–150 全（150 个 distinct 编号） |

注：首轮门禁报唯一 FAIL 是门禁脚本自身的子串检查误报——freeze diff 的增减串是
分片 run（`— 2` / `— 6`、`a. 2` / `a. 6`，数字 run 自成一个 `<text>`），不在脚本的
`intended_subs` 全串表里；拼接行核验（§4）已证实全串正确。已把 4 个分片补进
`gates_fix1.py` 的 `intended_subs`（附注说明），重跑后 ALL PASS（exit 0）。

## 6. 8 卡目检（新 print PDF，100 DPI，`scratch-ja-de-es-fix1/qc-de/p-1–p-8.png`）

8/8 逐页看过，无溢出、重叠、压页脚。重点确认：P6 右栏「GPのポイント」框印
`シリーズポイント — 2戦の合計点`；P8 F-143 选项 a 印 `a. 2戦の合計点`；P8 答案 143 印
`die Gesamtpunkte aus 2 Wettkämpfen a`；P7 诊所第 4 条印 `Die Zeitangabe steht am
Satzanfang.`、Satzmuster 印 `Muster: bitte bis … einwerfen.`；P8 答案 81 印
`Monakis erster Kōhaku-Auftritt`。P6 图表柱形比例正确（30/30/28/28/24）。
P1/P3/P5 的 TO-FILL 占位为填数前已知状态，非本次修复范围（proofread-round1 已记）。

## 7. 状态

修完，未定稿。须重校（另派全量校对一轮，零问题才算定稿）。KIT §3 门禁表与 §4 已按
本次新产物更新。
