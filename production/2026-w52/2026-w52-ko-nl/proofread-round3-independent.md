FINAL — 2026-w52-ko-nl 独立校对 round 3（修复后全新完整一轮，新派怀疑视角，只读；唯一写入本报告）

日期：2026-12-14。对象：`/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-nl/`，
核心 core-ko（`/home/hatch/workspace/weekly-git/production/2026-w52/core-ko/`）。
已读 SOP 全文（`/home/hatch/workspace/weekly-direct/SOP.md`）、
`/home/hatch/workspace/weekly-git/AGENTS.md`、brief-proofreader.md、
WEEKLY-KIT.md、proofread-round2-independent.md、fix-round2.md。
成品上完整一轮：荷语讲解逐串对韩语核心（text.md 全文 + 150 条答案注释逐条 +
词表/栏头/说明框）、8 张 cards 逐张目检、机械门自跑。本轮零问题。

## 四 SHA 复算（与派单逐字一致）

- text 40,851 B `c41861d01fc401b1d4566e531cd7b4d2c7f28da64897d9e459c430f27d4de4ab`
- print 590,637 B `811afadaa2422fa48faea1eca30735b59bde727e2dd5eab1a45acb37d50350e5`
- web 1,180,309 B `79fa96d965f9902d2f66b8a6f32704d6ce8d2433576924cee2e96341b5a8ea73`
- ABSTRACT 536 B `d01588fe9762d76cfe94480bf703415397cb694512aa1ac3119c325aa45841f1`

## round2 六组修复核验（逐组在位，同类残留扫净）

1. 30주년：Q6 `dit jaar 30-jarig jubileum`、Q35 `30-jarig jubileum`（P8 印刷可见），
   无 `30e editie` 残留；与核心 30주년/30년의 지도 一致，非届数。
2. P7 读者园地：`de rubriek loopt door in VOL.10`，主语为栏目，与核心
   VOL.10으로 이어져요 一致；无 `voorbeeld schuift` 残留。
3. P5 下周预告：`de laatste avonden van de eindejaarsprijsuitreikingen,
   29 tot en met 31 december`，시상식 限定词在位；无 `eindejaarsseizoen` 残留。
4. 몰아보기：P7 金句 `kijken velen thuis series in één keer uit`、Q132
   `하은 kijkt zondag thuis series in één keer uit`，与词表
   `in één keer uitkijken` 一致；无裸 `thuis series.` 残留。
5. Q119 时态：`IJsbaan is op 18 december geopend`，与核心 개장했어요
   （过去时）一致；无 `IJsbaan opent` 残留。
6. P3 당신은?：`Welk optreden wil je aan het einde van het jaar het
   liefst zien?`，무대 词表 gloss `podium` 保留；无 `Welk podium` 残留。

## 全量复核（本轮）

- 연휴：全为三天连休（ABSTRACT `drie aaneengesloten vrije dagen`、P1 词表/
  本周词、Q23/Q106/Q117/Q141/Q149、Q140 荷语题干、P7 金句
  `tot en met zondag`）；`vrije kerstdagen` 仅对应核心 크리스마스 연휴
  （P2/P5 당신는?、P7 金句），无四天/两天误读。공휴일 = `wettelijke
  feestdag`，이브 = `vooravond`，区分无误。
- 30주년/처음(으로)/시상식/몰아보기/时态：처음으로 全为 `voor het eerst`
  （가요대전 이틀、ABSTRACT、Q31/Q43/Q109/Q139/Q143），지수 范围为
  `presenteert voor het eerst een eindejaarsfestival`（Q74/Q112）未误缩；
  시상식 = `prijsuitreiking`（P3 词表）、栏头 `Kaart van de
  eindejaarsshows`、P5 预告 `eindejaarsprijsuitreikingen` 一致；
  연장 전반 = `eerste helft verlenging`（Q48/Q62 + P4 词表）。
- 流感：住院主语齐全（`1.738 ziekenhuisopnames`、ABSTRACT 最高自 2020 年
  1 月、P6 栏头 `hoogste aantal in zeven jaar`、Q110/Q111）；의사환자
  분율 分母齐全（`54,1 per 1.000 polikl. patiënten` Q89/Q95/Q127、
  7–12 岁 `125,9 … het hoogst` Q90），`griepachtig` 非疑似病例；
  표본감시 = peilbewaking / 223 peilziekenhuizen；图表 441/460/930/
  1,361/1,738 与正文一致，Q87 差值 1,297、Q97/Q98/Q100 不等式验算对。
- 限定词/数字格式：`uiterlijk` 截止（Q15/Q28）、`tot en met` 含端点、
  다섯 해째 = `vijfde jaar`、학교마다 = `per school een andere
  startdatum`；150 条注释荷式数字（1.738 / 54,1 / 68,4% / 77,3% /
  21.20 uur / 1.00 uur ’s nachts / 1.000 won），扫无英式千分位/小数点残留。
- 栏头对核心栏：P2 생활 Leven / P3 문화 Cultuur / P4 스포츠 Sport /
  P5 청년 Jongeren / P6 깊이 읽기 Diep lezen / P7 말 공부 Taal /
  P8 시험과 답 Toets en antwoorden，副题逐项对应核心韩语副题
  （Dongji en kerstmarkten / Kaart van de eindejaarsshows /
  Wintersport en behoud van Gwangju / Bingewatchen en
  seizoensliedjes / Griep: hoogste aantal in zeven jaar /
  Drie niveaus, drie thema’s）；P1 徽章行荷语在蛾标两侧接缝干净、
  右缘完整，页脚/页码荷语无误。
- 150 题：reg.json 编号 1–150 连续，页分布 10/18/18/18/18/18/12/38，
  级别 A2 50 / B1 73 / B2 27；`p8.py compare` 自跑 CLEAN 150/150，
  missing=[] extra=0 keydiff=[137, 138, 139]（Q137–139 荷语键、
  Q140 NL→KO，派单许可项）；P8 印刷答案逐列目检与 reg 一致。
- 机械门自跑（rc 全 0）：`freeze.py diff` added CJK 90（P7 15 / P8 75，
  全为荷语注释中引用的韩字，无汉字）；`occlusion_audit.py` 0 flags
  （selftest fired，NEW vs core 0）；`boxtitle_check.py` 102 titles
  0 DEFECT / 0 OBSERVE / 0 marginal；`spill_sweep.py` 52 boxes
  0 SPILL（368 OBSERVE）；`check_core.py` gloss fails 0、P7 金句
  8/8 逐字、orphan 0、日期全对；`check_gloss.py` 3 misses 为
  -부터/-까지/-이래 连字符词头假阳性（正文中附着出现）。
- PDF：print/web 均 8 页 1462.5×2025 pt；pdftotext 两版逐字节一致
  53,208 B（>0）；pdffonts 两版只有 Newsreader / Noto Serif·Sans CJK
  **KR** / UnifrakturMaguntia，KR 面排韩文、无 SC 面；text.md 与 PDF
  文本汉字 0、U+FFFD 0。
- TO-FILL 共 7 处（P3×3、P4×2、P5×1、P6×1），与 KIT 清单及核心一致，
  标记与周边韩语原文未改，P3 확인하세요 框带荷语说明。
- cards 8 张逐张目检：无溢出、重叠、压页脚、右缘截断；图片与图注/出处
  相符（圣诞树/流感病毒/DDP/足球老照片/1893 冰球/滑雪坡），P5 预告框
  增行干净，TO-FILL 标记在流内干净。
- 日期星期 date -d 复核（Asia/Seoul）：2026-12-21 周一、12-22 周二、
  12-24 周四、12-25 周五、12-26 周六、12-27 周日、12-09 周三、
  12-12 周六、12-18 周五、2027-01-01 周五，与正文一致。
- ABSTRACT：荷语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题，
  事实只取本期（圣诞三连休、가요대전 首次两夜 44 组、동지 팥죽、
  光化门市场/清溪川灯、광주 잔류、圣诞剧/季节歌、流感 1.738 自
  2020 年 1 月以来最高），无核心外事实。

结论：FINAL。整轮零问题；本轮不改源、不 insert/commit/push。
