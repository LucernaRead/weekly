# proofread-round1（builder 自校）— 2026-w52-zh-cn-de VOL.9

2026-12-14。takeover builder 自校一轮（不自认证 FINAL，待独立校对）。
方法：核心 core-zh-cn 四 SHA 复算与 KIT/run-log 一致；版面 text.md 与核心
text.md 全量 diff 逐行精读（德语讲解层）；SVG 机械门全跑；cards 8 张目检。

## 核对结论

- 核心层冻结：简体中文正文、题面、选项、范文、图表标签逐字未改。
  freeze diff 新增 CJK 逐串裁定：净新增仅家具配对串
  「　简体中文正文　德语讲解」每页 1 次（P1 另加刊头徽章同串 1 次，
  合计新增 89 字 = P1 12 + 其余 7 页各 11）；其余含 CJK 的 added/removed
  串均为同一核心文字在 tspan 边界上的重新分段（P1 数字框、P5 词语卡、
  P6 联票、P7 教学段）；removed 另含页脚「第N版／共8版」→
  「Seite N von 8」、徽章「英语讲解」→「德语讲解」。无新目标语正文。
- 德语讲解层全量精读：刊头徽章、栏头（中文栏名未改 + 德语副题）、
  Hinweise 词注、题干说明、P7 教学段/易错诊所/句式框/金句注、
  P8 150 条答案简析、图注讲解部、页脚——全德语原生，无英文残留
  （Photo: 署名行与 Level 标签照核心惯例保留；Li Bai/Harbin 为专名）。
- 键与限定：Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、
  Q122=B，与核心一致；哈尔滨 12-16 10:00 开园、298 元至 12-23（含）、
  328 元 12-24 起，Q84/Q85/Q90/Q130/Q137 简析均带
  「ab dem 24. Dezember」限定；vivo S70 3399 元起、12-18 开售
  （Q68/Q77 简析已带）。p8 compare CLEAN、keydiff=[]。
- TO-FILL-1…9 各恰出现 1 次，到期日与核心 KIT 表一致，未编数。
- 红线：无中国国内政治、无国际政治；简繁独立，未参考繁体版。
- 日期星期 date -d（Asia/Shanghai）复核：12-16 周三、12-18 周五、
  12-20 周日、12-21 周一至 12-27 周日、12-22 周二、12-24 周四、
  12-25 周五、12-31 周四、2027-01-01 周五至 01-03 周日，与版面一致。
- ABSTRACT.txt：德语单行 603 B，无 ASCII 双引号，含刊名/目标语/
  A2–B2/150 题与真实主题（冰雪大世界 12-16 开园、298/328 票价、
  冬至、平安夜、贺岁档、滑雪、CBA、流行语、vivo S70、冰雪经济）。

## takeover 修复（3 处，前任遗留小瑕疵）

1. P1 日历注「Stand: 14. Dez. Eröffnung 16. Dez., 10 Uhr」补句末句号。
2. P7 读者园地编辑注补「nicht gestrichen」（对应中文「延期不是取消」，
   前任德语注漏译）。
3. P7 金句 1 德语注删扩写分句，回归纯译
   「Gäste in der Weihnachtswoche begrüßen.」。
修复后整期重跑 run.py（TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE）
并重跑全部机械门，结果见 WEEKLY-KIT.md Measurements。

## 机械门（自跑，最终 SVG）

- freeze baseline：8/8 SVG 逐字节相同，核心 SVG 未被改动。
- freeze diff --strict-cjk：rc=1，新增 89 字逐串裁定为家具配对串
  （见上），无新正文；与 W51 同版裁定一致。
- p8 compare：CLEAN，150/150，missing=[] extra=0 uncertain=[]
  keydiff=[]。
- occlusion_audit：selftest 通过，0 flags。
- boxtitle_check：56 titles、634 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。
- spill_sweep：36 boxes，0 SPILL（105 OBSERVE 为邻框文本）。
- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38；完成句子 69、单选 49、词汇配对 20、完形单选 11、
  写作 1，范文 142 字），零警告。

## 保留项

- 页脚配对串含中文（W51 同版惯例，freeze 裁定见上）。
- Photo: 署名行英文、Level 标签照核心惯例。
- P6 图注德语行带「ab dem 24. Dezember」限定（核心中文图注已有
  三百二十八元口径，德语行补限定与 Q84/85/90 一致，事实无新增）。

自校结论：本轮未发现其余问题；不自认证 FINAL，送独立校对。
