# 自校 round 1 — es-it VOL.11（2027-w01，刊期 2027-01-04–01-10）

构建者自校一轮（续做接手：前任已完成讲解层意语翻译、run.py、text 导出与
freeze/occlusion/boxtitle/spill 初门；本轮补全量精读、卡片目检、渲染与
剩余门）。不自认证 FINAL，独立校对由协调员另派。

## 范围与方法

- text.md 全文精读（1,963 行）：西班牙语核心层与 core-es 对照（freeze diff
  新增串全为意大利语讲解/家具，新增 CJK 7 个全为 U+3000，无汉字），
  意大利语讲解层逐项核对正文（译注词均真实出现在正文：cabalgata、
  carroza、paje、víspera、caramelos、roscón、haba、figurita、corona、
  tique、bando、belén、escalera、balcón、octavos、sorteo、en abierto、
  jornada、carta、plazo、vale、cuesta de enero、décimo、reintegro、
  exento、gravamen、precio anterior 均在对应版正文出现）。
- 150 题答案逐题复核：对题面、原文与 P6 两图表复算（200.000−40.000
  =160.000，20%=32.000，净 168.000；第二奖净 68.000；37.922/serie；
  70% 奖池；abrigo 例 precio anterior=64）。编号 1–150 连续，目录
  Pág.2–8 与跨版引用（Página 4/6/8）正确，级别徽章与登记表一致
  （A2 43/B1 79/B2 28）。翻译题 137/138 意语参考答案、139/140 意语
  题面译西语，方向正确（p8 keydiff=[137,138] 为预期）。
- 日期星期 `date -d`（Europe/Madrid）复核：2027-01-04 周一至 01-10
  周日、01-11 周一、01-14 周四，与正文/目录/日程表一致。
- TO-FILL 11 处与核心逐字相同（grep 差分零差异），槽位未填、未改写；
  rebajas 日期为惯例表述（per consuetudine/costumbre）、roscón 价格为
  12 月快照、El Niño 与比赛结果未预写。
- 意语数字格式：讲解层用 euro/百分比紧贴（20%、70%），核心西语数字
  （200.000、37.922）原样保留。

## 发现与处置

1. 接手时 cards/ 为核心中文版旧卡（12:28 拷贝），SVG 已是意语版
   （12:47）但未渲染、无 PDF。本轮持渲染锁重跑 render.py 生成意语
   8 卡 + print/web PDF 后逐卡目检（见 KIT §7）。
2. p8-compare 初门日志（12:37）早于终版 SVG（12:47），本轮复跑：
   CLEAN，150/150，keydiff=[137,138] 预期。
3. 保留观察项（核心层原样，不改）：P2 ¿SABÍAS QUE…?、HABLAR DE LA
   SEMANA、Ojo 日期说明、P4 PARA SEGUIR 等西语框为核心层，与 es-fr/
   es-de 同法；P7 Marta 示例信西语正文冻结（含 Pekín 与全角括号），
   意语披露注在下；P1 目录 Pág.8 级别标 todos；P8 答案注尾字母
   （如「roscón=dolce dei Re d」）为核心排法。

## 结论

全量自校一轮：意语讲解层零问题，核心层未动，TO-FILL 11 处保留。
机械门结果见 WEEKLY-KIT.md §7。待独立校对，不自认证 FINAL。
