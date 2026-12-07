# 校对报告 round3 — 2026-w50-ja-ru（日语→俄语，M1 修复后复核）

- 校对员：W50 ja-ru round3（独立于 M1 builder）
- 校对时间：2026-12-06 UTC 约 19:30–20:30（门禁 2026-12-07 08:25 UTC 完成）
- 结论：**定稿。零 blocking 问题。**
- 校对范围：M1 重渲染后三产物 + 源码 + 8 张 SVG + 3 张改动页卡面（P1/P5/P7），对照 M1-FIX-LOG 与 core-ja；门禁独立重跑；150 题全量重推；时态一致性全版通查。

## 1. 基线 SHA 核对（与 M1-FIX-LOG ja-ru 节逐位一致；freeze baseline 重建后仍逐位不变，渲染确定性成立）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `Lucerna-VOL7-JA-RU.pdf` | `f167dd55430921c16121a5e9e62588766298755323dc91c193ba56ae5fdd7240` | 19,523,380 B |
| web `Lucerna-VOL7-JA-RU-web.pdf` | `9c84329a843eeddbd10f83b11aff9282bf831f54acff6cce6e2b2fc4b233a780` | 2,455,564 B |
| `2026-w50-ja-ru.text.md` | `51408f65c85a595384b6a911292cb256fb559b98d4caa41670801d1af9e4765e` | 62,299 B，6241 行 |

core-ja 复测一致：print `c74bb15531f5ca1a873eb7e51dbb3a0966dfed22c5c1bc9226937a2b30064f6c`、web `6f80eda619e216fc488d04bebbdb39d99a6fb447a4ca5aea1296885f349a878d`、text `a3bc85ac6f34b575eb734bf384cb61e3eef20feb9129e514ece82e6e70889e50`。KIT §3 已由 M1 agent 更新为新 SHA（未动）。

## 2. M1 核验（14 处，源码 / SVG / print 层 / web 层 / text.md 五层全在，键不变）

| 位置 | 改后形态 | 层验证 |
|---|---|---|
| content12.py:27 cover banner | 12月1日（火）午後2時、東京會舘で発表されました。 | P1 卡面 + print 层 + text.md 均在 |
| content12.py:40 P1 para 1 | 発表されました ×3（1日 / 東京會舘 / 11月5日ノミネート） | 同上 |
| content12.py:42 P1 para 3 | 1日の夜7時に発表されました | 同上 |
| content12.py:54 ex 1 stem，键 1 | 流行語の大賞は12月 ___ 日に発表されました | 键 1（12月1日）不变，P8 比对 CLEAN |
| content12.py:58 ex 3 stem，键 7 | 三省堂の新語は12月1日の夜 ___ 時に発表されました | 键 7（夜7時）不变 |
| content12.py:76 trend box | M-1準決勝 — 3日（木）31組が挑んだ | P1 卡面在位；text.md 挑む 0 残留 |
| content12.py:127 P1 mini-feature | 12月1日（火よう日）の夜7時に発表されました | P3 SVG + print 层在 |
| content12.py:151 Q7，键 A | 流行語の大賞はいつ発表されましたか。A. 12月1日 | 键 A 不变 |
| content7.py:33 P7 B1 lead | 12月1日に、両方が発表されました | P7 卡面 + print 层在 |
| content7.py:116 今週のフレーズ | 「…1日（火よう日）に発表されました。」/ Гран-при модных слов объявили во вторник, 1 декабря. | P7 卡面俄译在位；SVG объяви́ли在 |
| content56.py:17 P5 lede | 16時から…開かれました。…ライブビューイングもありました。 | P5 卡面 + SVG + text.md 在；print 层经分栏拼接确认 |

text.md 真值（去换行计数）：発表されました ×13（M1 10 处 + 既有 Nov 5/Nov 13 两处 + Q139），挑んだ ×1。

## 3. Keepers 仍为将来时（未误改）

- content12.py:64（今年の漢字 ex，Dec 14）、:173（slot-6，Dec 10）、content7.py:56（今年の漢字 ex）、:123（quote，Dec 14）——源码仍为発表されます。
- text.md 発表されます ×6：4 句 keepers（其中 slot-6 句出现两次：正文 + P8 答案区复述），无一处为 M1 应改句。
- text.md объявят ×4：全部为 Dec 14 今年の漢字语境；объявили ×1（P7 quote）。

## 4. 时态一致性通查（全部已填正文）

其余将来时动词逐一核对日期，均为真实未来事件，无错漏：放送されます（FNS 12月9日、紅白 12月31日）、始まります（年賀状 12月20日、敗者復活戦 12月20日、J1 2027年2月13日）、決まります（敗者復活 Dec 20、今年の漢字 Dec 14）、開かれます ×2（GPファイナル Dec 10–12）、支給されます（冬奖 Dec 10，slot-6 TO-FILL）。行われます / 開催されます 0 残留。

## 5. 未填项（预期存在，非缺陷）

- TO-FILL 恰好 2 处：content12.py:174（slot 6 冬奖，Dec 10）、content56.py:20（M-1 敗者復活，Dec 20）。正文其余 `___` 均为练习填空。

## 6. 门禁（独立重跑，`scratch-ja-ru-round3-dec06/run-gates-round3.sh`，全绿）

`== ALL GATES round3-ru DONE 2026-12-07T08:25:17Z`，GATE FAILED 0 条：

- ex_audit TOTAL 150（A2 48 / B1 75 / B2 27；填空 50 / 单选 51 / 配对 12 / 造句 8 / 正误 11 / 完形 13 / 翻译 4 / 写作 1；与 round2 同构）
- freeze baseline 8/8 SVG 逐字节一致；freeze diff vs core CJK 18（U+3000 ×10、語 ×1、ま ×1、す ×1、P8 片假名 ト/ー/ノ/ミ/ネ ×1）/ Latin 47——与 M1-FIX-LOG 逐字一致
- p8 extract 150/150；compare vs core CLEAN，keydiff [137–140]（与 round2 相同，母语翻译题俄语句答案）；self CLEAN
- occlusion 0 flags；boxtitle 0 DEFECT（55 titles / 674 lines）；spill 0 SPILL（36 boxes / 191 OBSERVE）；sweep 0 flags；verify_fanout problems=0；verify-fill problems=0
- wrap-check R4 0 remaining；bandscan OK；lines 1206；KINSOKU 0；checks.py BARE 2（与 round2 一致）
- pdf-check print=web 逐页（total 27279）；P8 spans 1434，min 9.975pt，0 below 9.75
- pdftotext 3 modes print=web 逐字节一致（57827 / 107960 / 56811，与 M1-FIX-LOG 一致）
- run.py：TOTAL 150，zero FLOW OVERFLOW / HEAD TOO WIDE（freeze baseline 内含）

## 7. 练习重推（150 题全量）

- M1 改动的 3 题逐条重推：ex 1（键 1，12月1日 ✓）、ex 3（键 7，夜7時 ✓）、Q7（键 A，12月1日 ✓），均与 P1 正文一致，键未变。
- 其余 147 题：M1 未触及任何练习键/题面（改动限于 §2 的 14 处正文句 + 1 条俄译 gloss）；P8 compare CLEAN 佐证答案层未变；round2 的全量重推结论沿用。

## 8. 目检（改动页卡面逐张看过）

- P1：banner、para 1/3、三省堂段、trend box「31組が挑んだ」、ex 1/3、Q7 全部在位，无溢出、无遮挡；kanji ex keeper 将来时在位。
- P5：lede 过去时在位；TO-FILL 敗者復活桥在位（预期）；「M-1の数字」框 12,663 / 31 / 9 一致；`あなたは？` 框底 y≈1574，练习分隔线 y=2039.75，无碰撞。
- P7：B1 段、フレーズ quote + 俄译、kanji keeper 全部在位；预告框与页脚间隙清晰（round2 §4 结论沿用）。
- P2/P3/P4/P6/P8：M1 未改动，round2 目检结论沿用；门禁几何全绿。

## 9. 观察（非 blocking，沿用 round2 §8）

- Q32（紅白 12月31日未出现在 P3 正文段中，core 共有设计）、FNS モナキ曲名未逐字确认（无反证）、Q139 模范译文略写、P3 `あなたは？` 框底净空 1.55px——四条均与 round2 相同，M1 未触及，本轮不阻断。

## 10. 其他核对

- 无跨语种串词（sweep 0 flags）；无 TODO/FIXME；ABSTRACT 为俄语一段，与本期一致。
- 红线遵守：未改源码、未 commit/push、未跑 lint --write、未碰 index.json；门禁 freeze baseline 的 run.py 重建为工具内含步骤，产物 SHA 逐位不变。
- 本报告外的工作产物存于 `scratch-ja-ru-round3-dec06/`（门禁日志 `gates-ru.log`、各 gate JSON/txt、run-gates-round3.sh、verify-fill.py 副本）。注：首启门禁脚本时误用 `sh` 致 `Bad substitution`（脚本用 bash 语法），改 `bash` 重启后全绿，无产品影响。

## 结论

**ja-ru 定稿。** 阻塞问题 0 条；M1 14 处五层全验、keepers 完好、时态通查无错漏；观察 4 条（§9，非 blocking，均为 round2 已有观察的沿用）。
