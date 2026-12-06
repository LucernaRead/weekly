# 校对报告 round1 — 2026-w50-ja-pt（日语→葡萄牙语）

- 校对员：W50 ja B 组 round1
- 校对时间：2026-12-05（UTC 约 14:10–15:30）
- 结论：**定稿。零 blocking 问题。**
- 校对范围：print PDF / web PDF / .text.md / 8 张 SVG + 8 张卡面全量独立复核，对照核心 core-ja。

## 1. 三产物 SHA 核对（与建版记录逐位一致）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `Lucerna-VOL7-JA-PT.pdf` | `fbb9a1c2712badbb4eddc48f1a6ce59a9f870972de9180d1988a85f7d355ec78` | 19,422,253 B |
| web `Lucerna-VOL7-JA-PT-web.pdf` | `41fffbe104362b12de9948db8e132f8dd0f7943830f4a17220082b5d342cf35e` | 2,329,598 B |
| `2026-w50-ja-pt.text.md` | `2ce851189a37b951d3373150a32aa17466e20f0bba261cf0ca525eaaac365c00` | 53,117 B，3,997 行 |

web PDF 的 SHA 不可复现（fontTools 子集化顺序随进程变化），本次未用 SHA 比对 web PDF；改比文字层与对象（见 §2）。

## 2. 门禁（独立重跑，全绿 13/13）

自建版日志以外独立重跑 `gates_post_ja.py pt`（脚本与运行日志存于
`scratch-ja-b-round1/`，不碰 fanout-b 原件），`rc=0`，OVERALL: ALL PASS：

- run_log_clean：HEAD=0 FLOW=0 BOXTITLE=0，TOTAL 150
- p8_extract：noted=150/150；p8_compare：CLEAN，keydiff=[137, 138, 139, 140]（见 §4）
- p8_keydist：单字母键 64 个，A24/B23/C17
- freeze_repro：run rc=0，SVG 8/8 逐字节一致
- print/web 文字：8/8 页，posdiff=0，msdiff=0；pdftotext 逐字节一致（50,844 B）
- p8_fontsize：答题区最小 9.98pt（门 ≥9.75pt），中位 9.98pt，265 spans
- p8_chips：A2 9 / B1 24 / B2 2 = 核心
- s11_svg：off-palette={}，无金色，无描边矩形，VOL.7=10（=核心），paper #fbfaf6  present，页脚无 ·
- spill_sweep：0 SPILL；occlusion：core 0 flags，NEW vs core 0；boxtitle：0 DEFECT

## 3. 目检（8 张卡面逐张看过）

p1-hyoushi / p2-kurashi / p3-bunka / p4-supotsu / p5-wakamono / p6-fukayomi / p7-kotoba / p8-tesuto 全部通过：无溢出、无遮挡、无错位、页脚清晰可读。
抽查要点：
- P1 「数字で見る今週 Em números」标题完整在框内；P7 「今週のフレーム Estrutura」标题完整在框内（建版修法①已落实，旧串 `A semana em números` / `Estrutura da semana` 在源码中已无残留）。
- P2 宝くじ词条三语释义单行在位：`Paga se acertares os números`（SVG y=1752.06 单行，无折行；旧串 `Um bilhete que paga se acertares os números` 已无残留）。
- P7 诊所注与框架注均为单行；来週预告框底 2584.1，页脚 y=2624，净空 39.9px，页脚 `Texto em japonês Explicações em português` 清晰。
- P8 答案区 150 题全部在位，字号无过小。

## 4. 题号与键（独立重推，非抄门禁）

- 源码 `e.ex`/`f.ex`/`match_set` 按注册顺序解析：150 题，键序列与核心逐题比对，仅 137–140 与 150 不同（见下）；练习键与 P8 抽取键逐题比对，仅 Q150 一处（开放题，P8 记 `✓`，与核心 P8 一致）。
- 137–140 为母语翻译题，答案为葡萄牙语句子，事实与核心一致：
  - 137 `O bônus dos funcionários é pago em 10 de dezembro.`（12月10日 ✓）
  - 138 `O FNS Kayōsai é transmitido na noite de 9 de dezembro.`（12月9日晚 ✓）
  - 139 `Nomeações: 5 de novembro.`（11月5日 ✓，见 §6 观察）
  - 140 `A temporada da J1 termina a 6 de junho de 2027.`（2027年6月6日 ✓）
- 150 开放题标记 `(tarefa aberta — texto modelo abaixo)`，与核心「（开放题，范文如下）」对应。
- 重点复核 Q51：题干 `NHK杯で、千葉百音は何位ですか。 A. 2位 B. 1位 C. 3位`，「NHK杯で、」限定语在位；键 A（2位），与正文「千葉百音は214.57点で2位です」一致；P8 答案 `51. A — Mone Chiba é 2.ª` 一致。
- 抽查重推（题干→正文→键）：Q7 A（12月1日）、Q8 B（30語）、Q9 C（夜7時）、Q47 C（12月10日）、Q49 B（島田麻央）、Q50 C（305.31点）、Q57 B（表彰台）、Q62 ○、Q65 C（12月3日）、Q84 C（2027年6月6日）、Q93 2点差、Q99 ○（2027年6月6日终了）、Q113 A（火）、Q145 A（水）——全部一致。
- 星期核对：12月1日火曜、12月3日木曜、12月9日水曜、12月10日木曜、12月14日月曜，均与刊期（12月7日周一）一致。

## 5. TO-FILL 占位（预期存在，非缺陷）

6 处，与核心同位置同结构：P1 流行语大赏、P1 新语（ベスト10）、P3 第 1 夜、P4 J1 第 18 节、P5 M-1 结果、P2 平均支给额。PDF 文字层与 .text.md 中均为 6 处。

## 6. 观察（非 blocking，不构成问题）

- Q139 模范译文为略写 `Nomeações: 5 de novembro.`，未展开「流行語」限定与「发表されました」被动。事实（11月5日）正确，且同型略写亦见于 ja-fr（`Nominations des mots à la mode : 5 novembre.`）、ja-es（`Nominaciones: 5 de noviembre.`）已过校对的版本；题注 `Compare com a pág. 1` 指向 P1 全文语境。留待协调员决定是否在后续轮次统一改写为完整句，本轮不定稿阻断。

## 7. 其他核对

- print/web 文字层逐位一致（门禁 §2）；PDF 文字层与 .text.md 字符集一致，TO-FILL 各 6 处；无跨语种串词（无 `Zie pagina` / `См. стр` 残留）；无 TODO/FIXME；ABSTRACT 为葡萄牙语，内容与本期一致。
- 旧修法残留检查：`A semana em números`、`Estrutura da semana`、`Um bilhete que paga se acertares os números` 在三版源码中均为 0 命中。
- 红线遵守：未改源码、未重渲染、未 commit/push、未跑 lint --write、未碰推循环/stash/核心/其他版。

## 结论

**ja-pt 定稿。** 阻塞问题 0 条；观察 1 条（§6，非 blocking）。
