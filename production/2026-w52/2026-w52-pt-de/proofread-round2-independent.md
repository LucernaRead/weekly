# NOT FINAL — 2026-w52-pt-de 独立校对 round 2（2026-12-14）

完整一轮独立校对（怀疑视角）：8 卡逐版目检 + text.md 全文（1,357 行）
+ 150 答案逐题对题面/原文/图表复核 + 机械门自跑。发现 1 个问题，
故 NOT FINAL；其余全部通过（见下）。

## 问题（1）

1. **P1 讲解 gloss 误译** — 位置：P1 正文下 gloss（卡 p1、text.md 第
   87–88 行）。
   原文：`feriado prolongado — der Feiertag am Wochenende`
   应为：`feriado prolongado — das lange Wochenende`（或
   `der verlängerte Feiertag`）。
   证据：核心 gloss 为 `o feriado colado no fim de semana`，P7 教学段
   明说「quando o feriado cola no fim de semana, é um feriado
   prolongado: sexta, sábado e domingo」，即周五假期与周末连成的
   三天长周末；德语 `der Feiertag am Wochenende` 字面是「落在周末的
   法定假日」（德语语境中通常意味着假日被周末吞掉、无额外休假），
   与原义相反，且与本版 Q116 答案注 `Langes Wochenende: drei Tage`
   自相矛盾。属讲解层误译葡语词义，须改后重渲染并重走一轮校对。

## 通过项

- **四 SHA 复算**：本版 text 50,723 B
  `52c7e9b2a91b8f31fe56089f8f17f2e858cc0aad152f85165b444af86a62cb2a`；
  print 963,176 B
  `82cb30a7bc0c921020cf84d310af5a50ea32b53e3a2878eb4b9210e2d2e81a60`；
  web 403,112 B
  `f0b399cfd10e3558d99dca1b7e46123f6ba4a37c81c3c4d9be5ab1efe248100c`；
  ABSTRACT 460 B
  `3c123af193ea4200ab630e2760e5f0309876f1f0b9b51a80e0cd552032da3b17`。
  核心四 SHA 亦复算与派单一致（text 51,695 B `9becced3…`、print
  960,965 B `ee624410…`、web 400,870 B `19e2a549…`、ABSTRACT 407 B
  `76ad746e…`）。
- **葡语正文冻结**：text.md 与核心逐行 diff，全部差异均为家具/讲解/
  指令/答案注/图注的德语层；文章、标题、题干、选项、配对定义、键、
  事实框、P7 教学段与易错诊所、范文、下期预告无一改动。同串误译
  风险点重点核过：Q134 键仍为葡语 `O Natal é na sexta, 25.`、Q146
  注为德语 `Weihnachten ist am Fr., 25.`；P5 事实框第三条仍为葡语
  `Em Portugal, as aulas voltam na segunda, 4 de janeiro.`、Q68 注
  为德语 `Portugal: Schule ab Mo., 4. Jan.`。freeze.py diff：added
  CJK 仅 6 × U+3000（P1–P6 HINWEIS 后分隔），added Latin 415 条全为
  德语讲解层/重排碎片。
- **讲解层**：全德语，无葡语讲解残留（葡语仅为被讲解的词/例句/标题）；
  除上列 1 处外，gloss、桥接段（P7 三段）、四处 «Und du?»、图注、
  读者园地标签与披露、150 条答案注均与葡语原文语义一致，无与更正
  矛盾处；首次（estreia = die erste Aufführung）、顺序（16./17. 非
  同日、Recife 居首）、期限（bis zum Redaktionsschluss、Öffnet am
  4. Jan., bis 2. März、El Niño gesamt bis Feb.）语义准确。
- **150 答案逐题**：编号 1–150 连续无缺重，级别徽章与页序（P1 1–10、
  P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、
  P8 113–150）正确；逐题对题面/原文/图表复核无误（含 79%+19%=98%、
  差 60 点、44,6%/35%/0,4%/103,7/250、1 em 50.063.860、88 dias、
  15 km/55.000、比较级 mais/menos、时态变位、配对 a–d）；Q150
  Modelltext 实数 86 词，与注一致。
- **TO-FILL 2 处**与核心逐字节同（P4 Intercontinental 决赛结果、
  P4 Liga Portugal 21/22/27 日结果），无练习依赖其结果。
- **P8 note-set**：p8.py compare CLEAN，core/edition 均 150 noted，
  missing=[]、extra_count=0、keydiff=[]。
- **日期星期** date -d（America/Sao_Paulo）核：2026-12-16 Wed、
  21 Mon、22 Tue、25 Fri、26 Sat、27 Sun、31 Thu、2027-01-01 Fri、
  01-04 Mon，与印刷一致。
- **几何门**：occlusion_audit 0 flags（selftest OK，core 0，NEW 0）；
  boxtitle_check 0 DEFECT / 0 OBSERVE / 0 marginal（20 titles）。
  8 卡目检无溢出、重叠、压页脚，图片与德语图注相符，出处齐全。
- **PDF**：print/web 均 8 页、1462.5×2025 pt；pdftotext plain
  51,794 B 逐字节同，-layout 107,940 B 逐字节同；TO-FILL 在印刷
  文本中恰 2 处；无 TODO/FIXME/VOL.7/W51/U+FFFD 泄漏（唯一 VOL.8
  为读者园地披露，正确）。
- **ABSTRACT**：德语单行、460 B、无 ASCII 双引号，含刊名、目标语、
  A2–B2、150 题与本期真实主题。

## 结论

NOT FINAL：仅 P1 `feriado prolongado` 德语 gloss 一处误译。改该
gloss（`das lange Wochenende`）后整期重渲染，并按 SOP §8.4 从头
再做一轮全量独立校对，零问题方可 FINAL。本轮只读，未改任何文件
（除本报告），未 insert/commit/push。
