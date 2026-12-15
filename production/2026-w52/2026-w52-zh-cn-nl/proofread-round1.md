# proofread-round1（builder 自校）— 2026-w52-zh-cn-nl VOL.9

2026-12-15。takeover builder 自校一轮（不自认证 FINAL，待独立校对）。
方法：核心 core-zh-cn 四 SHA 复算与核心 KIT 一致；荷语讲解层全量精读
（map.json 290 条替换逐条核 + text.md 逐页核）；机械门全跑（最终 SVG）；
cards 目检见 WEEKLY-KIT.md Measurements。

## 核对结论

- 核心层冻结：简体中文正文、题面、选项、范文、图表标签逐字未改。
  freeze diff 新增 CJK 98 字逐串裁定：净新增仅家具配对串
  「　简体中文正文　荷兰语讲解」每页 1 次（P1 另加刊头徽章同串，
  P1 净增 14、其余各 12）；其余含 CJK 的 added/removed 串为同一核心
  文字重新分段，removed 另含页脚页码与徽章「英语讲解」。无新目标语正文。
- 荷语讲解层全量精读：刊头徽章、栏头（中文栏名未改 + 荷语副题
  Voorpagina/Leven/Cultuur/Sport/Jeugd/Verdieping/Taalfocus/
  Toets en antwoorden）、Notities 词注、题干说明、P7 教学段/
  易错诊所/句式框/金句注、P8 150 条答案简析、图注讲解部、页脚
  （Pagina N van 8）——全荷语原生重写，人称一致（je/jij/jouw，
  无 u/uw），无英文残留（Li Bai/Harbin/CBA/vivo 为专名）。
- 键与限定：Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、
  Q122=B，与核心一致；哈尔滨 12-16 10:00 开园、298 元至 12-23（含）、
  328 元 12-24 起（P6 图注荷语行带 vanaf 24 december 限定）；
  vivo S70 3399 元起、12-18 开售。p8 compare CLEAN、keydiff=[]，
  note-set 150/150 与核心相等。
- TO-FILL-1…9 各恰出现 1 次，到期日与核心 KIT 表一致，未编数。
- 红线：无中国国内政治、无国际政治；简繁独立，未参考繁体版。
- 日期星期 date -d（Asia/Shanghai）复核：12-16 周三、12-18 周五、
  12-21 周一、12-22 周二、12-23 周三、12-24 周四、12-25 周五、
  12-27 周日、12-31 周四、2027-01-01 周五、01-03 周日，与版面一致。
- ABSTRACT.txt：荷语单行，无 ASCII 双引号，含刊名/目标语/A2–B2/
  150 题与真实主题（冰雪大世界 12-16 10:00 开园、298/328 票价、
  冬至、平安夜、贺岁档、滑雪、CBA、流行语、vivo S70 3.399 元起、
  冰雪经济）。首行 text.md 刊名/VOL.9/主题齐全。

## 机械门（自跑，最终 SVG）

- freeze baseline（前任）：8/8 SVG 逐字节相同，核心 SVG 未被改动。
- freeze diff --strict-cjk：rc=1，新增 98 字逐串裁定为家具配对串
  （见上），无新正文。
- p8 compare：CLEAN，150/150，missing=[] extra_count=0 uncertain=[]
  keydiff=[]。
- occlusion_audit：selftest 通过，0 flags。
- boxtitle_check：56 titles、630 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。
- spill_sweep：36 boxes，0 SPILL（100 OBSERVE 为邻框文本）。
- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38；完成句子 69、单选 49、词汇配对 20、完形单选 11、
  写作 1，范文 142 字），零 FLOW OVERFLOW / HEAD TOO WIDE。

## 保留项

- 页脚配对串含中文（同族版惯例，freeze 裁定见上）。
- P6 图注荷语行带「vanaf 24 december」限定，与 Q84/85/90 口径一致，
  事实无新增。

自校结论：本轮未发现其余问题；不自认证 FINAL，送独立校对。
