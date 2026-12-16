# 自校 round 1 — W52 zh-cn-fr（VOL.9，builder takeover 自校，不自认证 FINAL）

对象：简体中文正文（core-zh-cn 冻结）+ 法语讲解层。方法：核心
round 4 FINAL 报告 + KIT 核对；text.md 法语行全量抽取精读（612 行）；
与核心 text diff 逐项核（仅讲解层变化）；残留英文扫描；150 题键与
P8 简析逐条对正文；TO-FILL/日期/票价专项；机械门复跑；8 张 cards
目检（渲染后）。

## 结论（自校一轮）

- 核心冻结：正文、题面、选项、范文、图表标签、键未改；freeze diff
  新增 CJK 89 字 = 家具配对串「　简体中文正文　法语讲解」每页 1 次
  （P1 另加徽章同串，P1 共 12、其余各 11），无新目标语正文，
  与 zh-cn-de 同裁定。svglib.py 与核心逐字节相同（D1/D2 修复在）。
- 法语讲解原生、通顺：刊头徽章、栏头副题、Notes 词注、题干说明、
  P7 教学段/易错诊所/句式框/金句法语注、读者园地披露、图注、
  页脚「Page N sur 8」、P8 150 条简析全法语；残留英文扫描
  （the/and/with/reading/explanations/choose/complete 等）0 命中
  （Photo:/CC0/CBA/vivo 等专名除外）。
- 票价含界：298 元 12-16 至 12-23（含）、328 元 12-24 起，正文/
  Q4/Q9/Q84/Q85/Q90/Q121/Q122/简析/ABSTRACT 一致；开园 12-16
  10:00。vivo S70 3399 元起、12-18 开售。
- TO-FILL-1…9 各恰出现 1 次，到期日与核心 KIT 一一对应，未编数。
- 红线：无中国国内政治、无国际政治；简繁独立，未参考繁体版。
- 日期星期 date -d（Asia/Shanghai）：12-16 周三、12-21 周一至
  12-27 周日、12-22 周二、12-24 周四、12-25 周五、12-31 周四、
  2027-01-01 周五，与版面一致。
- 保留项：P7「On utilise plus l'IA, et l'on valorise plus le fait
  main…」plus 后置表「更多」，与核心 "People use AI more, and
  value … more" 一致，语法成立，保留；P7 易错诊所/简析「Noël
  n'est pas un jour férié sur le continent」jour férié 本身即法定
  假日，与核心「法定假日」一致，保留；「Le fait main est aussi
  une forme de soin」为金句法语注（认真→soin 用心），保留待独立
  校对裁定。
- ABSTRACT：法语单行 619 B，无 ASCII 双引号，含刊名/目标语/
  A2–B2/150 题/真实主题（哈尔滨 298/328 含界、冬至、平安果、
  贺岁档、滑雪/CBA、手搓、vivo S70、冰雪经济）。

机械门与渲染实测见 WEEKLY-KIT.md Measurements。待独立校对。

## takeover3 复核（2026-12-15）
前任 SYNC-LOG 称已渲染与实况不符（无 cards/PDF/KIT），不采信；法语层
与 8 SVG 经审计可信续用。复核：map 294 条限定词对应（dès/jusqu'au/
plus de/près de/officiel/données d'exercice 等无丢失）、tu 一致
（vous 0 命中）、繁体扫描 0、英文残留 0、TO-FILL 9 各 1 次。
修复 1 处：P7 披露「aucune vraie lettre au 14 déc.」→「aucune vraie
lettre reçue au 14 déc.」（补截至义，VOL.10 仍整行）。重跑 run.py
TOTAL 150 零警告、dump_reg、全门（p8 CLEAN keydiff=[]、occlusion 0、
boxtitle 0/0/0、spill 0、freeze 新增 CJK 89 家具串）、渲染
print+web+8 卡、pdftotext print=web、渲染差 0.000426 q80、8 卡目检
badge/页脚不压图框不触边。实测见 WEEKLY-KIT.md。待独立校对。
