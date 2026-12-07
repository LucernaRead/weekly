# 校对报告 round3 — 2026-w50-ja-pt（M1 后重校，post-fix confirmation）

- 校对员：W50 ja-pt round3（独立于 M1 builder）
- 校对时间：2026-12-07（UTC 约 08:00–08:30）
- 结论：**FINAL — 0 issues。定稿。**
- 校对范围：M1 重渲染后三产物（print PDF / web PDF / .text.md）+ 8 张 SVG + P1/P5/P7 改动卡面目检，对照 post-M1 核心 core-ja；M1 全部 14 处逐层复核；150 题全部重推。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-pt-round3-dec06/`（门禁日志 `gates-pt.log`、freeze diff `freeze-diff-round3-pt.json`、题核 `ex-audit-round3-pt.json` / `ex-audit-round3-core.json` 均存于此）
- 说明：round2 的 FINAL 确认随 M1 重渲染作废；本轮为 post-fix 全量重校，非抽查。

## 0. 基线 SHA（重测，与任务简报 + M1-FIX-LOG 逐位一致）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `Lucerna-VOL7-JA-PT.pdf` | `2d0b2993e17f431f89056f13abf595eb5319dd9794b6706516d3e1104d209a51` | 19,438,315 B |
| web `Lucerna-VOL7-JA-PT-web.pdf` | `19085b2ea965c56750d0f22aac07c1264779daf72927f6d0f45d6a91e7219b7a` | 2,372,326 B |
| `2026-w50-ja-pt.text.md` | `1368483bbf437cc9154cb917d956d042f96c3e3de71d64c4cce70372a06c17e7` | 53,853 B，3996 行 |
| core-ja print `Lucerna-VOL7.pdf` | `c74bb15531f5ca1a873eb7e51dbb3a0966dfed22c5c1bc9226937a2b30064f6c` | 19,578,412 B |
| core-ja web `Lucerna-VOL7-web.pdf` | `6f80eda619e216fc488d04bebbdb39d99a6fb447a4ca5aea1296885f349a878d` | — |
| core-ja text `2026-w50-ja-zh-cn.text.md` | `a3bc85ac6f34b575eb734bf384cb61e3eef20feb9129e514ece82e6e70889e50` | — |

## 1. M1 核对（14 处，源码 / SVG / print / web / text.md 五层全在位，键未变）

- content12.py :27（cover banner）、:40（P1 para 1）、:42（P1 para 3）、:54（ex 1 题干，键 1）、:58（ex 3 题干，键 7）、:127（P1 mini-feature）、:151（Q7，键 A）、:76（trend box `31組が挑んだ`）：源码全部过去式；text.md `発表されました` ×10、`挑んだ` ×1，print/web 两版 PDF 文本层计数相同；SVG 各对应页在位（p1/p3/p7/p8 含 `発表されました`，p1 含 `挑んだ`）。
- content7.py :33（P7 B1 lead `両方が発表されました`）、:116（P7 phrase quote + 葡文 gloss `foi anunciado` ×1，三层在位）。
- content56.py :17（P5 lede `開かれました` ×2 in text.md、`ありました`——源码/SVG/text.md/print 均在位，但跨行拆成 `ありま` + `した。`，属已知渲染分段类，非缺失；同类另见 P2 slot-6 `発表さ` + `れます` 拆行）。
- 旧未来式 0 残留：`挑む` ×0、`発表される` ×0；M1 前旧串源码 0 命中。
- KEEPERS 仍为未来式，未误改：`発表されます` ×4（:64 汉字练习题干、:173 slot-6、Q111、:123 quote），`é anunciado` ×4（全为 12 月 14 日漢字项）；`開かれます` ×2 均为 GP 决赛 12 月 10 日。

## 2. 时态一致性全扫（filled prose）

其余未来式全部对应真实未来事件：12 月 9 日 FNS 第 2 夜、12 月 10 日 GP 决赛与冬奖、12 月 14 日今年の漢字、12 月 19–20 日冬休み/敗者復活/M-1 决赛、12 月 31 日紅白、2027 年 2 月 J1 再开；`始まります` 5 处（年賀状 12 月 20 日、敗者復活 12 月 20 日、冬休み、J1 2027）与 `決まります`（敗者復活 12 月 20 日、漢字 12 月 14 日）均合规。`まだ発表されていません` 1 处为紅白曲目/曲順（12 月下旬才公布），事实正确。12 月 1 日/12 月 3 日相关行无未来式残留。

## 3. 未填槽（预期存在，非缺陷）

TO-FILL 恰好 2 处：slot 6 国家公务员冬奖平均额（content12.py:174）、M-1 敗者復活 1 组（content56.py:20）；`verify-fill.py pt` problems=0。

## 4. 150 题全部重推（对照当前 post-M1 核心）

- 总数 150（A2 48 / B1 75 / B2 27；页分布 10/18/18/18/18/18/12/38），题号 1–150 连续无缺重。
- 题干（body）150/150 与当前核心逐字一致（对 round2 的 pre-M1 核心核的差异恰为 M1 三处题干 :54/:58/:151）；键仅 5 处不同，全部预期：137–140 为母语翻译题答案（葡语句 vs 中文句）、150 为开放题标记语言。Q1 键 1、Q3 键 7、Q7 键 A——M1 未动键。
- P8：extract 150/150；compare vs 核心 CLEAN keydiff [137–140]，self CLEAN；Q150 范文 175 字与计数一致。

## 5. 机械门禁（独立重跑，全绿，27 步 RC=0）

`run-gates-round3.sh pt`（与 round2 同脚本，仅换输出目录；`ALL GATES round3-pt DONE 2026-12-07T08:24:11Z`）：

- ex_audit TOTAL 150；freeze baseline 8/8 SVG 逐字节一致；freeze diff vs 核心 CJK 17 / Latin 417——与 round2 逐项一致（U+3000 ×9、語 ×1、ま/す ×1、P8 片假名 ノ/ミ/ネ/ー/ト ×1；逐页 CJK 总量仅因 M1 时态加长而变：P1 +9、P5 +2、P7 +2，P7 葡文 gloss `é anunciado` → `foi anunciado`）；无新增中文讲解残留。
- occlusion 0 flags（阳性对照自检通过）；checks.py BARE 2（8 条家具句，KINSOKU 0）；bandscan OK；sweep 0 flags；wrap-check R4 0 remaining（28/28；MCQ 注册表 26+48）；lines 1207；pdf-check print=web 逐页（total 28212，P8 spans 785，min 9.975pt，0 below 9.75）；boxtitle 0 DEFECT（44 titles / 527 lines）；spill 0 SPILL（36 boxes / 126 OBSERVE）；verify_fanout pt problems=0；pdftotext 三模式 print=web 逐字节一致（51608 / 104508 / 50626）；verify-fill problems=0。
- run.py：TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE。

## 6. 目检（改动卡面 P1 / P5 / P7 逐张看过）

- P1：banner `発表されました`、trend box `31組が挑んだ`、Q7 `発表されましたか`、Q6 keeper `発表されます`（12 月 14 日）全部入框，无溢出。
- P5：lede `開かれました…ありました`、`準決勝の結果は、3日の夜に決まりました`、TO-FILL 败者复活桥在位；Q65–82 在位，无溢出。
- P7：B1 lead `両方が発表されました`、phrase quote `foi anunciado`、漢字 quote keeper `発表されます`（12 月 14 日）在位；Q105–112 在位，无溢出。

## 7. 其他核对

- ABSTRACT.txt：葡萄牙语单行，246 字节，无 ASCII 双引号，内容与本期一致。
- 无跨语种串词（`Zie pagina` / `См. стр` / TODO / FIXME / 旧修复串在源码与 .text.md 均为 0 命中）；web PDF 2,372,326 B（< 7 MB），带文字层。
- 红线遵守：未改源码、未重渲染、未 commit/push、未跑 lint --write、未碰推循环/stash/核心/其他版；渲染锁未取用（本轮无渲染需求）。

## 8. 观察（非 blocking，沿用 round2 §9）

- Q139 模范译文为略写 `Nomeações: 5 de novembro.`，未展开「流行語」限定与「发表されました」被动。事实（11月5日）正确，同型略写亦见于已过校对的 ja-fr / ja-es 版；题注 `Compare com a pág. 1` 指向 P1 全文语境。留待协调员决定是否在后续轮次统一改写为完整句，本轮不构成定稿阻断。

## 结论

**ja-pt FINAL（post-M1）。阻塞问题 0 条；观察 1 条（§8，非 blocking）。** M1 14 处五层全在位、键未变、keepers 未误改；时态全扫无其他未来式错置；150 题与当前核心仅预期 5 处键不同；全部机械门禁独立重跑全绿；freeze diff 与 round2 逐项一致；改动卡面目检通过。
