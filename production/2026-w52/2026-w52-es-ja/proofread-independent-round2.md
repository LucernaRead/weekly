# FINAL — 2026-w52-es-ja 独立校对 round 2

独立校对（新派、怀疑视角，只读；除本报告外未改版）。上一轮
NOT FINAL 10 项已修后整轮重校：8 张渲染卡逐版目检 + text.md
全文逐句对西语 + 核心↔本版差分 + 150 题答案逐题 + ABSTRACT +
机械门自跑。整轮零问题，verdict FINAL。

## 上一轮 10 项复核（全部已修，同类扫净）

1. Q139 题干「生鮮食品17品目は前年比8.6%上昇している」现在时、
   范围（17品目・前年比）与键「La mesa de Navidad sube un
   8,6 %」一致；P2 LA MESA 盒「生鮮食品17品目が前年比で平均
   8.6%上昇」en un año 限定已补。
2. P3 ¿Y TÚ?「誰かと宝くじを共同で買いますか」是非问已恢复。
3. colapsar 三处全改ダウン（P5 讲解、P8 Q81、P7 金句
   「プラットフォームが一時ダウンした」）；崩壊 = 0。
4. Q101–103 简析确定表述（抽選される／私は夕食を食べるつもり／
   私たちは手紙を書く）；だろう = 0。
5. Q132「2つの都市とひとつのクリスマス」una Navidad 已正。
6. Q118「56%が中古の贈り物を検討」情态已回正（人気 = 0）。
7. Q140「絶対過半数がなければ合意しなければならない」
   pactar 已正；交渉しなければならない = 0。
8. Q22「カタルーニャとバレアレス諸島でのみ祝日」、Q84「下院は
   全350人」、Q92「国会構成後5日以内に議会グループを結成」
   主谓/指代已正。
9. P1 CIFRAS 括注「205系・番号10万・賞金球1,807個」1,807 已补。
10. P1 tocar「当たる（nos toca＝私たちに当たる）」人称例已补。

## 整轮核对无误

- 8 卡目检：无溢出/重叠/压页脚；等级徽标与图不重叠（P7/P8 图在
  栏内、徽标在题号行）；各盒右缘内收；CJK↔Latin 接缝可读
  （P8 答案区 décimo/数字与日语紧排但不叠字）；刊头
  「スペイン語の本文・日本語の解説」、每版页脚「本文はスペイン語
  解説は日本語」配对可见；图片出处与核心一致（Teatro Real
  1890 公版、时祷书、天鹅笔，P3/P5 编辑部插图已标注非照片）。
- 日语逐句对西语：无误译、添事实、缩短丢限定。限定/分母保留：
  56% 検討（Milanuncios/Appinio）、42.7% 分母 18〜24歳、
  31% 買い物のどこかの段階、73% 今も実店舗（OBS）、70.4%
  贈る予定、OCU 17品目・7都市・11月末・全国一律ではない、
  proclamación 12月14日の締め切り時点で未完了、不印官方席位、
  税引き後 per-décimo（Q3/Q87/Q96 含 125,000−17,000）、
  締め切りまでに含当日（P7 读者信示例披露完整，VOL.10 延期）。
- décimo/presidir 每处限定：décimo＝宝くじの10分の1券（P1 讲解
  「10分の1券」、P7 金句、Q145；Q3/Q4/Q87/Q126 为 1枚あたり
  金额语境）；presidir 176 票为「議長選出の第1回投票に必要な
  176票」（P6 盒）、金句「第1回投票で議長に選ばれるには176票、
  すなわち350議席の絶対過半数が必要」，与 investidura 的 176
  区分清楚。
- P7 金句 8 条西语短串逐字在核心正文中（程序核 8/8），日语译
  无添减；页码标注 P1/P1/P2/P3/P4/P5/P6/P6 正确。
- 西语冻结：text.md 拉丁 token 差分新增仅 ja（slug 1）、
  décimo（日语简析引词 5）、SNS（2），新增西语词型 0；
  TO-FILL 10（text/SVG/print/web 各 10）；首行刊名 La Lucerna、
  スペイン語週刊 VOL.9；assets 四文件 md5 与 core-es 全同。
- 150 题：编号 1–150 连续，分布 10/18/18/18/18/18/12/38；
  P8 note-set 答案逐题对题面/正文/图表复核无误（176=350/2+1、
  400,000−40,000=360,000、20%=72,000、余 328,000、概率
  10万分の1、192+178=370 等）；答案键与核心差分仅 137/138
  （日语翻译键）+ 150 写作标签，与派单/KIT 一致；模型文实测
  89 词。
- 日期星期 date -d（Europe/Madrid）复核：12-19 Sat … 12-27
  Sun、12-28 Mon、12-31 Thu、2027-01-02 Sat、01-04 Mon、
  01-05 Tue、01-06 Wed、01-07/08/11、03-22 Mon 全对。
- ABSTRACT 日语单行（1 行）、无 ASCII 双引号，主题与
  150問/A2–B2 与本期一致。
- KIT 实测抽验：题量分布、模型文 89 词、pdftotext 58,942 B、
  TO-FILL 10、字号下限（P8 10.12pt、余 11.62/12.75pt）、
  badges 138 mismatch 0、核心四 SHA 与 KIT 记载全同；
  spill 候选数自跑 190（KIT 旧测 191），0 SPILL 不变。
- JP 面唯一：pdffonts print/web 均为 NotoSans/Serif CJK JP
  子集，0 SC/TC/KR 面；Latin Newsreader、刊头
  UnifrakturMaguntia。

## 机械门（自跑）

- p8.py compare：CLEAN，150/150，missing=[] extra=0，
  keydiff=[137, 138]。
- occlusion_audit：selftest OK（6 类植入全触发），0 flags，
  NEW vs core 0。
- boxtitle_check：47 titles，549 body lines，0 DEFECT。
- spill_sweep：38 boxes，190 candidates，0 SPILL。
- freeze.py diff：added CJK 3,773（日语讲解层），added Latin
  strings 105（讲解词条碎片/P8 重排，与 KIT 裁定一致）。
  freeze baseline 本轮 280 秒超时无结果（CPU 竞争），未采信；
  核心完整性以核心四 SHA 与 KIT 全同替代核验。
- style_check rc=0：8 页，paper #fbfaf6，badges 138
  mismatch 0，字号下限 P8 10.12pt。
- pdftotext print vs web 字节一致（58,942 B）；双 PDF 均 8 页
  1462.5×2025 pt。

## 四 SHA 复算（与派单/KIT 一致）

- text 58,580 B 2914e9cc542d727c2d035d36da3c1e525768e9b0419987215c509bf6b73b983e
- print 751,742 B 39ce14a889433742263c79a40b47484a7b17251c2f7a16bc52f14b36c8a7354b
- web q85 867,095 B 5234124d9d2cf35402626112e17a022d30d3065b7ff022d318a4ffecc68dc332
- ABSTRACT 438 B 909f2b846c6a339245bbc894e83d9dc94921b6272af7989c7ba9c1d1e26a8cb3
