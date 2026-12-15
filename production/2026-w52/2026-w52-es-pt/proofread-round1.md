# Proofread round 1（构建者自校）— 2026-w52-es-pt

不自认证 FINAL。独立校对由协调员另派。

## 范围与方法

- 核心 core-es 四 SHA 与派单核对一致后，逐行读 core vs 本版
  content12/34/56/7/8.py + bslib4.py 全 diff（1192 行）：核心层
  西语逐字节未动，变更全在讲解层/家具/题型名/instr/简析。
- 150 题答案逐题对题面与正文复核（登记表 dump + P8 印刷键）；
  数值复算：400.000−40.000=360.000，20%=72.000，到手 328.000；
  125.000−17.000=108.000；176=350/2+1；56%>54%（2025）；
  192+178=370；概率 1/100.000、15.304 奖/系列。
- 日期星期 date -d（Europe/Madrid）全核：12-21 周一至 12-27
  周日、12-28 周一、12-31 周四、2027-01-05 周二、01-06 周三、
  03-22 周一，与正文/简析一致。
- 8 卡逐版看图：无溢出、重叠、压页脚，图片与出处齐，徽章与
  页脚葡语齐。

## 缺陷类专项

- se plantea 模态：P5 框与题 65/79/128 简析均 pondera（考虑），
  未弱化为 vai oferecer 断言。✓
- presentimiento/corazonada：pressentimento 全版一致（P1 注、
  P3 注与题 30/34、P7 题 108、P8 题 142），corazón→coração
  词内提示保留。✓
- 时态：ir a+infinitivo 对 vou/vais/vamos/vão/vai；pretérito
  perfeito composto；futuro jantarei/escreveremos/será sorteado；
  cuando+conjuntivo（sortee/constituyan/toque）；condicional de
  cortesia gostaria de ter。✓
- 截止：até 31 dez.、fecha a 23 dez.、inscrição até quarta 23
  às 23:00（核心原文）、Prazo para levantar até 22 de março de
  2027、grupos formam-se em cinco dias。✓
- 葡语数字：小数逗号 8,6%/42,7%/24,6%/70,4%/7,7%；2.870
  milhões；400.000/328.000/15.304/1.807 千分点；葡语注内
  56%/73% 无空格。✓
- 假朋友：ilusión→entusiasmo (não ilusão!)、hacer ilusión→
  deixar alguém entusiasmado、colapsar→bloquear (a plataforma)、
  encuesta→inquérito、presupuesto→orçamento、décimo→cautela da
  lotaria、besugo→goraz、almejas→amêijoas、pularda→franga
  engordada。✓
- 29-N：只同步状态（12-14 宣告未完成、12-12 JEC 驳回 Vox
  CERA 上诉），明文不印党派席位为正式结果；TO-FILL 10 处
  原样。✓
- 中文残留：content*.py 与 SVG 可见文本 CJK 汉字 0（freeze
  diff 新增 9 全 U+3000 家具空格）。✓

## 本轮发现并已修复

1. instr 人称混杂：Complete（41）/Emparelhe as palavras（3）/
   Decida（4）/Reescreva（6）与 tu 形式讲解并存 → 统一不定式
   Completar/Emparelhar/Decidir/Reescrever（与 Traduzir/
   Construir frases/Redação 同式）。改源后整期重跑 run.py +
   text 导出 + 全部门 + 渲染。
2. P4 框题 CORRER EN NAVIDAD 后葡语词为 Natal（前任为过
   boxtitle 超宽门截短，语义偏）→ Corrida，boxtitle 复跑
   47 titles 0 DEFECT/0 OBSERVE/0 marginal。

## 保留未改（观察项）

- P1 数字框葡语注未译 100.000 号码（西语同框有），信息略省
  非错误。
- 图注/出处行西语核心层（同家族惯例）；P7 示例信 Pekín 为
  核心原文并明示 exemplo。

## 机械门（复跑结果）

run TOTAL 150 零警告；freeze baseline 8/8；freeze diff 新增
CJK 9（U+3000）；p8 CLEAN 150=150 keydiff=[137,138]（葡语
翻译答案，预期）；occlusion 0；boxtitle 0；spill 0 SPILL；
style rc=0（P8 最小 10.12pt）；edge 0 TOUCH/0 NEAR；checks
PASS；pdftotext print=web 55,525 B cmp identical。

结论：自校一轮零遗留问题（上列观察项除外），可送独立校对。
