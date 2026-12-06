# FIX3-LOG.md — W50 Japanese (ja) fan-out, German reader edition (ja-de)

## 1. 修复对象（proofread-round3，Q51 题干）

P4 Q51 题干缺限定语：旧 `千葉百音は何位ですか。` 未点明 NHK杯（同页另有 GPファイナル成绩，易混）。
新 `NHK杯で、千葉百音は何位ですか。`（content34.py:200；core-ja FIX4 同步）。

## 2. 重渲染（2026-12-05，单锁协议）

- 锁：只取 goals 侧 hidden_files/w50/render.lock.d（mkdir + owner.txt 验 token 后释放）；未查/未取 weekly-git/tools/render.lock.d。
- 等锁：见 scratch-ja-de-fix3/render-de-fix3-resume4.log（1 秒前台紧轮询；本任为 resume4，新 90 分钟预算第 1 段 45 分钟）。等锁 2469 秒（22:33:11Z 起，23:14:20Z 取到；其间 23:05–23:14 锁空闲时连续 77 次取到又因 free 内存 <500MB 主动放锁重取，free 在 125–481MB 间波动，直至 527MB 才起 driver——量的是 free 列，不是 available）。
- 流程：run.py（23:14:20–23:14:34Z，rc=0，TOTAL 150，A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE）→ render.py（23:14:34–23:14:52Z，rc=0，cards 8 张 + print PDF 19,421,074 字节）→ tools/webpdf.py svg（23:14:52–23:15:16Z，rc=0，2,328,290 字节，50,801 text bytes）→ export-textmd-fanout.py de（rc=0，53,031→53,042 字节、3977 行）→ gates_fix3.py（23:15:16–23:15:46Z，rc=0，ALL PASS）。锁 23:15:47Z 验 token（`ja-de-fix3-resume4-2026-12-05T22:33:11Z-pid46097`）后释放。
- 日志：scratch-ja-de-fix3/render-de-fix3-resume4.log（+ run-de-fix3.log / render-de-fix3-render.log / webpdf-de-fix3.log / export-de-fix3.log / gates-fix3-resume4.log；gates 细日志 gates-de/gates-fix3.log）。

## 3. 新产物

| 产物 | 新 SHA-256 / 字节 |
|---|---|
| print `Lucerna-VOL7-JA-DE.pdf` | `99731bd8e4dd1108f64efbae87b2a7404621de8cd13890505ca7fff535adbd04` / 19421074 |
| web `Lucerna-VOL7-JA-DE-web.pdf` | `27dbc8c4dceace14befdf81343d35f78c5eea068b11b5d0c3e9fa2936a6f86d0` / 2328290 |
| text `2026-w50-ja-de.text.md` | `8af38838d2f4aafb4268b054eea6a6ff8855ab382c50e865ff5b580a5e07ae15` / 53042 |

（旧产物对照见 render-de-fix3-resume4.log 开头：print 19,421,083 B、web 2,328,291 B，fix2 态。）

## 4. 核验：Q51 新 stem 五层

| 层 | 新 stem `NHK杯で、千葉百音は何位ですか。` | 旧 stem（无 `NHK杯で、` 前缀） |
|---|---|---|
| 源码 content34.py:200 | 1 处 | 0 处 |
| SVG p4-supotsu.svg | 分片 `NHK` 节点紧邻 `杯で、千葉百音は何位ですか。` 各 1 处（分行） | 0 处（全 8 页） |
| print PDF（空白归一化） | 1 处 | 0 处 |
| web PDF（空白归一化） | 1 处 | 0 处 |
| .text.md（空白归一化） | 1 处（连同选项整串 `NHK杯で、千葉百音は何位ですか。A.2位B.1位C.3位` 1 处） | 0 处 |

## 5. 门禁（`gates_fix3.py`，日志 `scratch-ja-de-fix3/gates-de/gates-fix3.log`，ALL PASS，exit 0）

| 门禁 | 结果 |
|---|---|
| freeze baseline（clean dir 重跑 run.py，8 SVG sha256） | 8/8 byte-identical |
| freeze diff vs fix2 前快照（`scratch-ja-de-fix3/svg-prefix-fix3`） | 变更页仅 {4}；增 `NHK` + `杯で、千葉百音は何位ですか。`、减 ` ` + `千葉百音は何位ですか。`，恰为本题干，无其他串 |
| freeze diff vs 现行核心 | CJK added {U+3000 ×10、語 ×1、ま ×1、す ×1}（与 fix2 一致，未变）；旧 stem 无残留；Latin added 411（与 fix2 一致） |
| p8.py extract 150/150；compare vs 现行核心 | CLEAN，keydiff [137, 138, 139, 140]（预期）；vs fix2 前 P8 CLEAN，keydiff []（Q51 键 A 未变） |
| 单选键分布（64 单字母键） | A24 / B23 / C17，未回退；Q51=A |
| occlusion_audit.py（阳性对照先过） | rc=0，0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | rc=0，44 titles、516 body lines、0 DEFECT、0 OBSERVE |
| spill_sweep.py | 0 SPILL，129 OBSERVE（36 盒，与 fix2 一致） |
| overflow sweep（right>1890 或 y>2690） | 0 flags |
| print/web 文字逐位比对（PyMuPDF） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | 9.98 pt（≥ 9.75 pt 门；与 fix2 一致） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| ja-core-checks.py / ja-core-bandscan.py | rc=0 / rc=0 |
| .text.md P8 Answers 附录 | 1–150 全（150 个 distinct 编号） |
| pdftotext | print = web = 50,801 字节（fix2 为 50,796，+5） |

fix1/fix2 字符串回归：答案 139 新句 1 处、旧片段 0 处；`2戦` 2 处、`6戦` 0 处；`Die Zeitangabe steht am Satzanfang`、`einwerfen`、`Monakis erster` 各 1 处；`MONA-KI`/`Zeitwort`/`einreichen` 0 处。

## 6. 状态

修完，未定稿。须重校（另派 round4 全量校对一轮，零问题才算定稿）。
