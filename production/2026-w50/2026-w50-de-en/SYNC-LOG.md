# SYNC-LOG — de-en（W50，读者语：英语）

同步刷新：core-de round7 定稿（2026-12-01 14:27 UTC，print
`ca9f8cdc29655ba35d3dc1571e1812244e99d736dd19c15c4e4af4f2f2467248`）
→ de-en。执行：de-sync-A，2026-12-01 17:09–17:15 UTC。

## 核心改动落地（fix1–fix4）

| 改动 | 位置 | 新文 |
|---|---|---|
| fix1 | P2 正文 / P2 框 / P2 Achtung 段 | Donnerstag, dem 10. Dezember（×3） |
| fix2 E1 | P6 | 560,92 出自 Haushaltsausschuss Beschlussempfehlung（Drucksache 21/9062）；已表决 555,94 Mrd. |
| fix2 E1 | P7 金句 7 | „Wer 560,92 zitiert, zitiert einen alten Stand.“ + gloss「560.92 is not the decision.」 |
| fix2 E2 | P4 | DFB-Pokal「Das Achtelfinale wird am 1. und 2. Dezember gespielt」 |
| fix2 E3 | P6 + Q91 | Bundesrat「befasst sich am Freitag, dem 18. Dezember … Zustimmung nicht nötig, nur Einspruch」；Q91 键 A，注「the date is set」 |
| fix2 E4 | P5 词框 + Q75 答案注 | der Pfeil — the dart |
| fix3 | P4 | Deutschland spielt am Freitag（手球） |
| fix4 | P5 框题 | WRAPPED & DSCHUNGELCAMP 24→23pt |

## 本版 round1 版级问题

- S1：页脚 `bslib4.py:74`「TEXTS IN GERMAN」→「TEXT IN GERMAN」（与 P1 kicker 一致）。
- S2：工具箱「Es steht noch aus. = The result is still pending.」
- S3：跳过——给 60% KI-Tools 句加来源会改冻结德语正文，属核心级改动，不在扩散同步范围。

## 方式

手术式精确字符串替换（`scratch-de-sync-A/apply_sync_A.py`，新冻结句直接读
核心原文防抄错，断言每处旧串恰出现一次）。未重跑 `apply_fanout_de.py`。
共享映射 `scratch-de-fanout-A/translations.json` + `supplement_de.json` 同步更新。
旧串 0 残留核验通过（Mittwoch×3、「aus dem Entwurf ist falsch」、
「muss sich noch mit dem Begleitgesetz」、「Deutschland spielte」、
「wurde am 1. und 2. Dezember gespielt」、Darts-Wurf/旧 Pfeil gloss、
「Wer den Entwurf zitiert」、旧 Q91 注）。唯一残留「spielte」为 Q118 选项 C
（语法练习题，有意不动，与核心一致）。

## 门禁（2026-12-01 17:09–17:10 UTC）

- run.py：TOTAL 150，0 FLOW OVERFLOW / HEAD TOO WIDE。
- render.py 17:08:43 取锁、17:09:19 rc=0；webpdf.py rc=0。
- freeze diff rc=0；新增拉丁 323（round1 为 324：−3 P2 Mittwoch 差分消失，
  +2 P4 行重排）；无冻结德语差分。
- p8 extract 150/150；p8 compare CLEAN（missing=[]、extra=[]、keydiff=[]）。
- occlusion 0 flags（自检 OK）；boxtitle 0 DEFECT（28 框题 / 228 正文）；
  spill_sweep 0 SPILL（74 OBSERVE）；sweep_text_overflow 0 flags。
- print/web PDF pdftotext 字节一致（46,158 字节）；P8 答案最小字号 9.75 pt。
- PDF 文字层核验：Donnerstag ×4、「Mittwoch, dem 10. Dezember」0 处；
  上表全部新句 +「91. A (the date is set)」「75. Pfeil (the dart)」均在。
- 8 卡目检 8/8，零问题（P1 页脚、P2 三处 Donnerstag、P3 Kino、P4 spielt/wird、
  P5 框题+the dart、P6 E1/E3/Q91、P7 新金句+pending、P8 答案附录）。

## 最终文件（2026-12-01 17:09 UTC 实测）

- print `Die-Lucerna-VOL7-de-en.pdf`：14,188,634 B，
  SHA-256 `f9f25dbb0a77c7e9b784a2131e60ad464256789928218ee3e32e99098c16428c`
- web `Die-Lucerna-VOL7-de-en-web.pdf`：1,674,474 B，
  SHA-256 `2dfc366322f123fd77afcf6a7a95d15a5e8d698757e5088fdf11da1987389412`
- `2026-w50-de-en.text.md`：45,033 B，
  SHA-256 `812838c93940e3d3810f5733abbb79771954e6a0cd98fe721eaf265956b56ba1`

门禁日志：`hidden_files/w50/scratch-de-sync-A/`（`en-render.log`、
`gates-en-final.log`、`gates-en.json`、`freeze-diff-en.json`、`en-run.log`）。
KIT §3/§7/§8/§9 已同步更新。未 commit、未 push、未跑 lint --write、
未发 Discord；ABSTRACT「555.94 亿欧元」本轮未动（填数轮项）。
