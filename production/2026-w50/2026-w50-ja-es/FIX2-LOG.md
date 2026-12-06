# FIX2-LOG — W50 ja-es（2026-w50-ja-es，round2 三项轻微问题修复）

- 修复员：ja-es fix2 员；2026-12-05 10:11–10:15Z（取锁 10:11:30Z，渲染 10:11–10:13Z，门禁重跑至 10:14Z，释锁 10:15:19Z）。
- 依据：`proofread-round2.md`（结论未定稿，R2-M1–M3 三项轻微问题）；FIX1-LOG.md（fix1 五层验证全过，不得破坏）。

## 修复（三处，均在西语讲解层，不碰核心日文，不影响其他 ja 版）

| 项 | 位置 | 改动 |
|---|---|---|
| R2-M1（西语标点） | `content7.py:81` | `Estructura: … antes de … , por favor.` → `Estructura: … antes de …, por favor.`（去逗号前空格） |
| R2-M2（术语不一致） | `content8.py:69` | `El bonus de los funcionarios se paga el 10 de diciembre.` → `La prima de los funcionarios se paga el 10 de diciembre.`（答案键 A 不变） |
| R2-M3（注释不一致） | `content7.py:35` + `content7.py:40` | 桥接行 `ノミネート nominado` → `ノミネート ser elegido candidato`；B1 练习 107 键 `Nominado = elegido como candidato` → `Nominado = ser elegido candidato` |

- R2-M3 同源核查：P7 `nominado`（content7.py:35 桥接行）与 P8-107 `elegido como candidato`（content7.py:40 练习键，P8 答案 107 由该键生成）**同源，均在 content7.py**，两处一并改；P1 `ser elegido candidato`（content12.py:46 gloss）为基准，未动。改完全树核实：`ser elegido candidato` ×3（P1 / P7 桥接 / P8-107），`nominado`（小写）0、`elegido como candidato` 0、`El bonus` 0、` … ,` 0（text.md 去换行后计数 + content*.py grep 双重核实）。
- fix1 完好：`content56.py:155`「シリーズポイント — 2戦の合計点」、content8.py:80 选项 a「2戦の合計点」、content8.py:85「el total de puntos de 2 competiciones」均在位；全树 `6戦` 0 命中。

## 锁

- 锁目录 `hidden_files/w50/render.lock.d`（goals 侧唯一锁；未碰 tools 锁）。取锁时目录为空（无 owner.txt，无 holder），直接取锁，无需清 stale。
- 本轮 token：`ja-es-fix2-2026-12-05T10:11:30Z-pid13602`（holder 为本轮持有的 sleep 进程，取锁全程存活）。
- 取锁前内存：available 1080MB（≥500MB 门）；run.py 前 1019MB、render.py 前 971MB。
- 释锁：10:15:19Z，rm 前一刻重验 owner.txt token 与本轮 token 逐字一致后删除，holder 进程已杀，目录已空。

## 渲染（全量，rc 均为 0）

| 步骤 | 命令 | 结果 |
|---|---|---|
| run.py 全量 | `tools/venv/bin/python run.py` | rc=0，TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字）；FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE 均为 0。日志 `scratch-ja-es-fix2/run-fix2.log` |
| render.py | `tools/venv/bin/python render.py` | rc=0，8 张 cards + print PDF。日志 `render-fix2.log` |
| webpdf.py | `tools/venv/bin/python tools/webpdf.py svg Lucerna-VOL7-JA-ES-web.pdf`（TMPDIR 设在 scratch-ja-es-fix2/tmp，未用 /tmp） | rc=0，2,327,228 字节，51,378 text bytes。日志 `webpdf-fix2.log` |
| .text.md 重导 | `scratch-ja-fanout-B/export-textmd-fanout.py es` | 53,641 字节、4001 行 |

## 三产物（新 SHA）

| 产物 | SHA-256 | 字节 |
|---|---|---|
| print `Lucerna-VOL7-JA-ES.pdf` | `d3e6fae9418976fb7d3da33bdeda15dc1380f1cfd53cb6e43fb1a4de732d2cec` | 19,421,380 |
| web `Lucerna-VOL7-JA-ES-web.pdf` | `89db291ae2e75c9c6029cb2e810b25451b9badefe61afb8af283e76424e10419` | 2,327,228 |
| text `2026-w50-ja-es.text.md` | `0650939c8e95d45dbf50087a923c04bc242f3ebc3d45e965e07d2c188de6cddb` | 53,641 |

- print 比 fix1 版（`c255f851…`，19,421,377 字节）大 3 字节——仅为三处换字所致（`nominado`→`ser elegido candidato` 等拉长西语串，PDF 内嵌字体子集随之微变）。
- web 比 fix1 版（`1263e717…`，2,327,224 字节）大 4 字节；text.md 比 fix1 版（`b012cb3b…`，53,630 字节、4000 行）大 11 字节、多 1 行（同为换字所致）。
- ABSTRACT.txt 未动：SHA `b903892b…` 与 KIT §3 一致；无结尾换行是 round2 已裁定的「不是缺陷」，留原样。

## 门禁（`scratch-ja-es-fix2/gates_fix2.py`，日志 `gates-fix2.log` / `gates-fix2.json`）

脚本 verdict **ALL PASS**（初跑 1 项 FAIL 为脚本检查方法过严的伪报，见下「伪报」节；修正检查后全量重跑 ALL PASS）。

| 门 | 结果 |
|---|---|
| fix2 字符串（text.md + content*.py） | `ser elegido candidato` ×3、`Nominado = ser elegido candidato` ×1、`La prima de los funcionarios` ×1、`antes de …, por favor` ×1；`nominado` / `elegido como candidato` / `El bonus` / ` … ,` 均为 0；fix1 `2戦の合計点` ×2、`6戦` 0；ABSTRACT SHA 与 KIT 一致 |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | rc=0，TOTAL 150，HEAD/FLOW/BOXTITLE 均为 0，match 8/8 |
| freeze diff vs pre-fix2 SVG（`svg-prefix-fix2/`） | rc=0，变页仅 {7, 8}；增删字符串全集恰为四处既定改动——P7 `Estructura: … antes de … , por favor.`→`… antes de …, por favor.`、`nominado`→`ser elegido candidato`；P8 `107. A — Nominado = elegido como candidato`→`… = ser elegido candidato`、`137. El bonus de los funcionarios …`→`137. La prima de los funcionarios …`；无其他 |
| freeze diff vs 当前 core | rc=0，cjk_added_total = {U+3000: 10, 語: 1, ま: 1, す: 1} 与 round1/round2 一致；F1 残留 0（无 6戦 / 6 competiciones / 6場）；Latin added 429（与 round2 相同） |
| p8 extract + compare（vs core / vs pre-fix2） | rc=0，extract 150/150；vs core CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，与 round1/round2 完全相同）；vs pre-fix2 CLEAN，keydiff [137]（见下注） |
| 单选键分布 | 64 个单字母键 A24/B23/C17 |
| occlusion_audit.py（阳性对照先过） | rc=0，0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | rc=0，0 DEFECT（44 titles，522 body lines） |
| spill_sweep.py | rc=0，0 SPILL，128 OBSERVE |
| print/web 文字逐位比对（PyMuPDF） | 8/8 页，posdiff=0，msdiff=0（tokens P1 266、P2 332、P3 270、P4 272、P5 275、P6 271、P7 392、P8 2067；P7 由 391→392，系 `ser elegido candidato` 多一词所致，其余与 round2 逐页相同） |
| P8 答案区最小字号 | 9.98 pt（≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| pdftotext | print = web = 51,378 字节；web 2,327,228 字节 < 7MB |

注：p8 compare vs pre-fix2 keydiff [137] 是**既定改动本身**，不是回归——Q137 的印刷答案文本由 `El bonus …` 改为 `La prima …`（R2-M2），答案字母键 A 未变；compare 状态 CLEAN（missing=[]、extra=0），其余 149 题键全同。

### 伪报（初跑唯一 FAIL，已核实 + 修正脚本后重跑通过）

- `textmd 2戦の合計点 == 2 (fix1 intact)` 初跑 FAIL——脚本把换行替换为空格再计数，`— 2` / `戦の合計点` 折行后变成 `2 戦の合計点`，整串匹配不到。这是与 fix1 同款的折行伪报（round2 已裁定为排版现象、不是缺陷）。去换行后重计：`2戦の合計点` ×2、`6戦` ×0。已把该检查改为去换行计数，全量重跑 ALL PASS。

## 8 卡目检（cards/*.png 全量重渲后逐页看图）

- P1–P8 全部通过：无溢出、无重叠、无压页脚、无图片与出处问题。
- fix2 落地点目视确认：P7 B1 桥接行「ノミネート ser elegido candidato」；P7「今週のフレーム」框「Estructura: … antes de …, por favor.」；P8 答案 107「107. A — Nominado = ser elegido candidato」；P8 答案 137「137. La prima de los funcionarios se paga el 10 de diciembre. — Ver página 2」。
- fix1 落地点仍在目视确认：P6 右栏「GPのポイント」框「シリーズポイント — 2戦の合計点」；P8 F 组 143 选项 a「2戦の合計点」。
- 其余为既有版式/内容（TO-FILL 占位、P3/P4/P5 中部留白等），非本次改动，不属 fix2 范围，交 round3。

## 收尾

- 未做：无 git add/commit/push；无 lint --write；无 reset/stash；未碰其他周、未碰 tools 锁。
- 修完 ≠ 定稿；round3 另派。
