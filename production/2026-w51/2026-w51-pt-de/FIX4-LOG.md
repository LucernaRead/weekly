# FIX4-LOG — 2026-w51-pt-de (P4 strip dates + Q98 key plural)

- 日期：2026-12-09 (UTC)
- 依据：parent brief `hidden_files/w51/brief-fix-pt-final8-strip-q98-dec08.md`（parent decision 2026-12-09 00:35 UTC：in-map per edition 修正，core-pt 不动）；round-4 全量校对后待全新 round-5。
- SOP：SOP-2026-w51.md §8 校对闭环（发现问题 → 改源码 → 重渲染 → 重跑机械门 → 从头再做一轮全量校对至零问题才算定稿）。

## 缺陷 1 — Q98 key 单数 → 复数（P6 D，stem 要求复数）

- Stem（P6 D）："As ___ por covid-19 estão crescendo em dez estados."（主语复数、动词 estão crescendo）
- 旧 key：`internação`（单数）；正文本身写的是 "as internações … estão crescendo"。
- 修复（IN-MAP，只改本版，core-pt 不动）：
  - `content56.py:234`：key `"internação"` → `"internações"`；note `"internação = Krankenhausaufenthalt"` → `"internações = Krankenhausaufenthalt"`（key 复数化，德语 gloss 保持 mass-noun 原形，与 pt-fr 定稿做法一致）。
  - text.md `:1229` 同步：`98. [B2] Satz vervollständigen — internações (internações = Krankenhausaufenthalt)`。
  - 词库（word-bank）保持单数引用形，不动：`content56.py:126` gloss 行与 `:231` bridge 行（"internação · linhagem · adesão · reforço"）均未改；P8 印出 "98. internações — internações = Krankenhausaufenthalt"。
- 预期且已接受的 deliberate deviation：p8 compare keydiff=[98]（见下「机械门」）。

## 缺陷 2 — P4 赛程条（strip）两个日期错误

- 旧条：
  - `("Dom 06.12", "Portugal", "Benfica 4 × 0 Nacional")`
  - `("Dom 06.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem")`
- 独立网查核实（改前，两个来源以上）：
  - Benfica 4–0 Nacional：2026 年 12 月 5 日星期六，Liga Portugal 第 13 轮，Estádio da Madeira。来源：CD Nacional 官网（cdnacional.pt，赛后报道 "este sábado"，发布 2026-12-05T18:42:40Z）、LiveScore（Sat Dec 05 2026）、sportmetrics.org（"Saturday 5 December 2026, 15:30 UTC"）。
  - Grêmio 1–0 Mirassol：2026 年 12 月 2 日星期三，Brasileirão 第 38 轮，Arena do Grêmio。来源：Sportradar（"Wednesday, 2 December 2026 … Matchday 38 … 1–0"）、OneFootball（"02/12/2026 (quarta-feira), às 21h30 … 38ª rodada … GRÊMIO 1 x 0 MIRASSOL"）。
- 修复（IN-MAP，只改本版 `content34.py:156,158`，core-pt 不动；按 brief 允许的 "list separately" 做法，各自成行，其余 5 条不动）：
  - Benfica 行 → `("Sáb 05.12", "Portugal", "Benfica 4 × 0 Nacional")`
  - Grêmio–Mirassol 行 → `("Qua 02.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem")`
- 正文段落无误不动：P4 正文 "na jornada do fim de semana de 5 e 6 de dezembro … o Benfica goleou o Nacional por 4 a 0" 与 "o Grêmio se salvou ao vencer o Mirassol por 1 a 0" 本来就没写错星期，只改 strip。

## 两缺陷在 core-pt 与全部 11 个 pt 版中同样错误

- 核实：core-pt `content34.py:156,158` 两条 strip 行同样是 "Dom 06.12"；core-pt `content56.py:234` key 同样是单数 "internação"。
- 本次只修本版（2026-w51-pt-de），core-pt 未动；其余 10 个 pt 版的同类错误由各自的 fix agent 按同一 brief 处理。

## 改动清单（diff 摘要）

- `content56.py`：1 行（Q98 key + note）。
- `content34.py`：2 行（strip 两行日期）。
- `2026-w51-pt-de.text.md`：逐行 diff 仅 3 行变化（:455 `Dom 06.12` → `Sáb 05.12`；:467 `Dom 06.12` → `Qua 02.12`；:1229 Q98 复数化）；行数不变。
- `svg/p4-esporte.svg`、`svg/p6-aprofundamento.svg`、`svg/p8-avaliacao.svg`：run.py 重生成（其余 5 张 SVG 内容未变，由 run.py 同批重写）。
- `Lucerna-VOL8.pdf`（print）与 `Lucerna-VOL8.web.pdf`（web）：render.py + webpdf.py 重渲染。
- 未动：ABSTRACT.txt、core-pt、任何其他版、index.json（无 git 操作）。

## 渲染后核实（P4 strip，以 PDF 实测为准）

- print PDF P4（pdftotext，行序）：
  - `Sáb 05.12 — Portugal — Braga vence; Porto 2 × 2 Santa Clara`
  - `Sáb 05.12 — Portugal — Benfica 4 × 0 Nacional`
  - `Dom 06.12 — Copa do Brasil — Palmeiras 2 × 1 Grêmio — o penta, no Mané Garrincha`
  - `Qua 02.12 — Brasileirão — Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem`
- web PDF P4 strip 与 print 逐行一致；其余 5 条 strip 行未变。
- P8 print：`98. internações — internações = Krankenhausaufenthalt`；Q150 未回归：`150. ✓ Modelltext unten (100 Wörter)`，print 全文 "Texto modelo abaixo" 出现 0 次。

## 机械门（全部重跑，均过）

- 4 SHA 事先核实：开工前磁盘 SHA 与 brief 表逐项一致（text.md `36e57fea…`、print `21ab40c9…`、web `9ca92e5f…`、ABSTRACT `c5d62699…`）。
- freeze.py diff（core-pt svg vs 本版 svg）：rc=0。P4 由 fan-out 时的 +33/−31 变为 +35/−33，恰为两处日期改动（新增 "Sáb 05.12"/"Qua 02.12" 各一、减少 "Dom 06.12" 两处）；其余 7 页计数与 fan-out 基线完全一致；added CJK 仍为 6（与 fan-out 相同，均为 U+3000）。
- p8.py compare（core P8 vs 本版 P8，total 150）：rc=0，`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[98]` —— 仅 Q98 deliberate deviation。
- export registry cross-check（export_text_fanout.py）：150 题，`registry keydiff vs core (page/level/key): [98]`。
- occlusion_audit.py（真实跑，非 --selftest）：rc=0，selftest OK，`svg/: 0 flags`。
- pdftotext print vs web：字节完全一致（各 48,683 B）。
- Q150 未回归：text.md `:1333` 仍为 `150. ✓ Modelltext unten (100 Wörter)`；content8.py 未动。

## 新 4 SHA（入仓时重 pin）

| 文件 | SHA-256 | 字节数 |
|---|---|---|
| `2026-w51-pt-de.text.md` | `adf058a0e9c80f53d2bb0581d9764b34bfa9597debe60ef221e4b1bbd92211c8` | 51,606 |
| `Lucerna-VOL8.pdf`（print） | `f3dbd0021ab5549264755b3ac8f25c19461c7b5a5801dd145ca63f3202178e2f` | 9,430,379 |
| `Lucerna-VOL8.web.pdf`（web） | `b875ebfe83d3834636ccad5d45f308aaf822832dc08aa119e4746ba826f8349f` | 937,917 |
| `ABSTRACT.txt` | `c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d`（未变） | 235 |

旧 SHA（供对照）：text.md `36e57fea81145fa473205c5fd14a53b4d85ff6b6c72c5572487d62bac2738881`；print `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42`；web `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc`。

## 状态

- 未发布、未 commit、未碰 /home/hatch/workspace/weekly-direct；无 git 操作。
- 渲染锁：waiter 协议（owner.txt 原子 claim，5 秒轮询）；00:36:08Z 取得锁，render.py rc=0，webpdf.py rc=0，00:37:38Z 释放（仅释放自己的锁）。
- 工作记录：`hidden_files/w51/scratch-fix-pt-de-final-dec08/`（run.log、export.log、render-fix4.log、freeze-diff-fix4.json/log、p8-compare-fix4.json/log、occlusion-fix4.json/log、print.txt/web.txt、修前 text.md/PDF 备份、render_driver_fix4.sh）。
- 待 coordinator 安排全新 round-5 全量校对（按 SOP §8，修复后须从头再做一轮全量校对至零问题才算定稿）。
