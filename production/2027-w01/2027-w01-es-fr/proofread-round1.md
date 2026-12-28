# 自校 round 1 — es-fr VOL.11（2027-w01，刊期 2027-01-04–01-10）

构建者自校一轮（不自认证 FINAL，待独立校对）：8 版可见文本逐版精读
（text.md + cards 逐版看图）、150 题答案逐题复核、机械门自跑、
TO-FILL 与承诺逐条核、四 SHA 复算。核心 core-es 独立 round3 FINAL，
四 SHA 与派单一致，核心未动。

## 文本与答案（全量）

- 讲解层全法语：译注、词表、题干说明、答案简析、图注家具、页眉页脚、
  刊别均为法语原生撰写；CJK 汉字可见字符 0（checks + style_check）。
  全部译注词（cabalgata/carroza/paje/víspera/caramelos、
  roscón/haba/figurita/corona/tique、bando/belén/escalera/balcón、
  octavos/sorteo/jornada、carta/plazo/vale/cuesta de enero、
  décimo/reintegro/exento/gravamen/precio anterior）均在正文真实出现。
- 西语核心层逐字冻结：freeze baseline 8/8、diff 新增 CJK 8 全 U+3000、
  新增 Latin 429 为法语讲解；p8 compare CLEAN，keydiff 仅 [137, 138]
  （法语参考答案），139/140 法语题干、西语答案不变。
- 150 题编号 1–150 连续（P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、
  P7 12、P8 38），答案逐题对题面/原文/图表复核全部正确；配对题
  25–28/52–55/141–144 映射无误；范文实测 83 词（要求 80–100）。
  法语简析与题面事实逐项相符（如 148 note 为 ¿Dónde está…? = où
  est…?，不误称名词；数字法语千分空格、百分比前空格）。
- 金句 8 句逐字摘自本期 P1–P6，法语译文与页码标注正确。
- 日期星期 Europe/Madrid `date -d` 复核：2027-01-04 周一 … 01-10
  周日、01-11 周一、01-14 周四，正文与法语注逐一相符。
- 数字复算：El Niño 头奖 200.000−40.000=160.000，20%=32.000，净
  168.000；二等 75.000 净 68.000；大衣练习例真原价 64、「antes 100」
  为假，图表标注 EJEMPLO。法语注数字（200 000 / 168 000 / 37 922 /
  20 % / 70 %）与核心一致。

## 机械门（自跑，输出在 scratch）

- run.py 零 FLOW OVERFLOW / HEAD TOO WIDE，TOTAL 150，MODELO 83 词。
- occlusion_audit 0 flags（阳性对照 OK）；boxtitle 48/290 0 DEFECT；
  spill 38 boxes 0 SPILL；style_check 8 页、徽章 141 错配 0、CJK 0、
  P8 最小 10.12pt；pdf_edge_scan 0 TOUCH 0 NEAR；checks PASS。
- pdftotext print/web 均 52,461 B，cmp 逐字节一致；pdffonts 双层齐全
  （Newsreader + UnifrakturMaguntia + Noto CJK SC 家具子集）。
- 渲染持 tools/render.lock.d（avail 509MB ≥500 门，自有锁已释）；
  print/web 均 flate_to_jpeg q80，文字层不变。

## 构建中修复（自校发现并已修，整期重渲后复核）

1. P2 gloss 法语过长致 FLOW OVERFLOW → 缩短 gloss 与框内法语括注。
2. P1 CINCO CLAVES 副题与收束行超框宽 → 缩短。
3. 六个框题法语部分超宽（boxtitle DEFECT 6、occlusion TEXTX 1）→
   缩短框题（Sommaire / Trois actes / Agenda / Chiffres / Erreurs /
   Mot de la semaine），复跑两门清零。

## TO-FILL 与承诺

- TO-FILL 共 11 处（SVG 与 text.md 均为 11：P1×1、P3×1、P4×6、P6×3），
  与核心同槽位逐字保留，均为刊期内未出结果，未编数。
- 读者来信：P7 编辑示例信（Marta）+ 西语披露 + 法语注，无真实来信
  不编造，承诺顺延 VOL.12（核心原样）。

## 看图（8 版逐版）

无溢出、重叠、压页脚；图片与出处、图注与图相符（P1 Velázquez PD、
P3 Alcoy CC0、P5 话筒线描标注非照片、P7/P8 PD）。P7 中栏下半留白
为核心版式密度，非缺陷。

结论：自校一轮零新问题（修复 3 类后），不自认证 FINAL，送独立校对。
未 insert、未 commit、未 push、index.json 未动。
