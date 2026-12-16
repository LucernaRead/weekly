# FINAL — 2026-w52-ru-ko 独立校对 round 2（整轮复校）

对象：/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ru-ko/
核心：/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/（俄语冻结）
方法：SOP + AGENTS + brief-proofreader 全文先读；8 卡逐版目检、text.md 全文精读、
韩语层源字符串全量对照核心 diff、150 题逐题复核答案、机械门亲自重跑。只读，未改版面文件。

## 四 SHA 复核（亲自实测，与修复方报告及 KIT 一致）
- text 72,353B 6488b26d42aeacf0944e6e2d40ef8128772f8b6a33a8513a34f2d34eec81b47b
- print 890,764B 80ba9df5f9fce6fc08c4b771bc857cdfca420f13c88db39326954cf26330aac1（8 页，<1MB）
- web q85 940,099B bcb1fe5c724f24834f7c95307a43989a2f37ba669727fa7af67ffbfdd72e71be（8 页）
- ABSTRACT 586B 528bdb982b37d844efb8da7c176d832ea7263fd149f0546c580fef14d21bfea4（单行、无 ASCII 双引号）

## 本轮修复点逐项核实（且同类全版扫，零残留）
- 숫염소（P5，수염소 0）、언어학자（ex.106+答案）、뜨거운 차（ex.147+答案）、
  대여 스케이트（ex.128+答案）、작은 집단을 위한（니치 0，P7/ex.105/107/124 全同）、
  P6 图表题 4인분 레시피별 가격(루블) 限定恢复、링크 0 处→스케이트장 源 5 处
  （P2 读者呼吁×2、P2 图注、ex.132/148）、밝은색/노란색（P6）、
  ABSTRACT 크렘린의 대표 트리、P8 band 俄语副题+韩语
  （Большой тест недели + все ответы　이번 주의 큰 시험과 모든 정답）、
  KIT каникулы 计数：纸面 신년 연휴 4 处（P1 gloss、P2 band、P2 词表注、P7 金句）+ ABSTRACT 1 处，实测相符。

## 零问题声明（整轮）
- 韩语：错字/띄어쓰기/非标准词零；人称 여러분 全版一致、해요체 一贯（指令/框题/ABSTRACT/金句同）；
  연휴 仅 신년 연휴、겨울방학/시상식/주년 零处误用；выходной 쉬는 날 与 праздник 공휴일 始终分开。
- 限定不丢：金句 8 条、And-you（VOL.10(7면 독자 편지) 限定在）、teaser/图注/图表注（4인분、平均/低价两行）
  逐条对核心，范围/分母/情态/总数/日期锚点无弱化强化；讲解不加核心外事实。
- 俄语冻结：源 diff 仅讲解层行，P8 阅读段（Маша）逐字未动；TO-FILL 19 处与核心集合逐字相等、未填；
  西里尔词距与核心卡同（serif 西里尔走 Noto Serif 度量）；pdffonts 双 PDF 均 Noto Sans/Serif CJK KR，
  无 SC/TC/JP 面；韩↔西里尔/Latin 接缝邻接 0 处；断行无孤标点行首（check_core orphan []）。
- text.md：首行刊名+VOL.9+主题齐，标题 95=核心 95 且双语齐，无残留行；题号 1–150 连续，
  分级 A2 41/B1 84/B2 25、题型计数、范文 84 词与 KIT 实测相符；读者来信披露韩俄双全、VOL.10 不断行。
- 8 卡目检：badge/页脚不压图、无溢出重叠；P3 框题核心만 짧게 右缘贴框但未裁切（boxtitle marginal，放大目检确认）。
- 日期星期 date -d（Europe/Moscow）全核：12-21 周一…12-25 周五、12-31 周四、1-10 周日、1-11 周一、2027-02-06 周六。

## 门禁摘要（亲自重跑）
- occlusion_audit：selftest OK，0 flags；boxtitle：123 题/1036 行，0 DEFECT/0 OBSERVE/1 marginal（P3，同上）；
  spill_sweep：39 框 0 SPILL。
- p8 extract 150/150；p8 compare CLEAN missing=[] extra=0 uncertain=[] keydiff=[]。
- freeze diff：新增 CJK 3,005 / Latin 75，与 KIT 一致（韩语讲解层+家具）。
- check_core：golden 8 BAD 0、gloss fails 0、orphan []、collisions 0。
- pdftotext print=web 逐字节相同（66,170B），TO-FILL ×19 在提取文本中。

结论：FINAL。本轮整轮零问题；未 insert/commit/push。
