FINAL

# VOL.10 zh-cn-de 独立校对 round2（2026-w53-zh-cn-de）

日期：2026-12-21。独立校对员（新派、怀疑视角），只校对、不改源、
不做 git、不发布。范围：SOP 全文、校对 brief、zh-cn-de WEEKLY-KIT、
core-zh-cn WEEKLY-KIT（冻结基准）、builder 自校 proofread-round1.md；
.text.md 全文逐版精读（3,961 行）、8 张 cards 逐版看图、150 题逐题
对题面/原文/图表复核、机械门自跑、日期星期 date -d（Asia/Shanghai）
复核、四 SHA 复算。整轮零问题。

## 四 SHA 核对（sha256sum + wc -c 实测，与派单/KIT 一致）

- text 2026-w53-zh-cn-de.text.md：52,811 B，
  6573737e952b44f0c46bb67a2b54dcb3bbf5469a5b276719f09e8458197af43f ✓
- print Lucerna-VOL10-zh-cn-de.pdf：898,393 B，
  40a3857bc6f62dd328f5c05d2b04d980d39ada5a582576c4c609a4d0446f8846 ✓
- web Lucerna-VOL10-zh-cn-de-web.pdf：735,968 B，
  f2478901a0a31162b1c34a930d63771b1fc9d2197a122789511dbefecc604ce4 ✓
- ABSTRACT.txt：505 B，
  9f5ed5af191194da03cc788b15a68cbe0593e98928bd12f1f97fc46a63e4e0c7 ✓
  （德语单行、无 ASCII 双引号；含刊名、目标语、A2–B2、150 题与
  本期真实主题：跨年出行、拼假、晚会/演唱会/贺岁档《沙丘3》、
  登高/CBA、年度字“智”/词“词元”、按平台口径读预订数字。）

## 扩散版门（自跑）

- freeze diff --strict-cjk（core-zh-cn/svg → zh-cn-de/svg）：rc=1，
  新增 CJK 合计 89 字，逐页逐串裁定——P1 12 字、P2–P8 各 11 字，
  新增 CJK 多重集每页恰为家具配对串「　简体中文正文　德语讲解」
  （P1 另含徽章同串净增的「德」一字，徽章「英语讲解」→「德语
  讲解」）；其余含 CJK 的 added/removed 串均为同一核心文字重新
  分段（P1「拼假」、P7 教学段重排，P7 另少一中文逗号，为德语
  列举标点）。移除 CJK 仅页脚「第N版／共8版」5 字/页 + P1 徽章
  「英」。简体正文、题面、选项、范文、图表标签、键与 core-zh-cn
  冻结，无新目标语正文。assets 与核心逐字节相同，svglib.py 与
  核心逐字节相同（D1/D2 修复在内）。
- p8 compare：CLEAN，core 150 noted / edition 150 noted，
  missing=[] extra_count=0 uncertain=[] keydiff=[]（P8 note-set
  equality 成立，印刷键与核心逐题相同）。
- occlusion_audit.py（阳性对照 selftest 通过）：0 flags。
  boxtitle_check.py：62 titles、684 body lines，0 DEFECT /
  0 OBSERVE / 0 marginal。spill_sweep.py：39 boxes，0 SPILL
  （140 OBSERVE 为邻框文本）。
- pdftotext print = web 逐字节一致，各 52,149 B（>0，文字层合格）；
  pdfinfo 两版均 8 页、1462.5×2025pt。
- pdffonts：print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；仅 SC 面，无 TC/JP/KR 面。

## 讲解层（全德语精读）

- 刊头徽章「简体中文正文　德语讲解 — VEREINFACHTER CHINESISCHER
  TEXT　ERKLÄRUNGEN AUF DEUTSCH」P1 可见；页脚「Seite N von 8」
  8 页齐全；栏头中文栏名照核心、德语副题（Leben / Kultur / Sport /
  Jugend / Tiefenlektüre / Sprachfokus / Test und Lösungen）齐全。
- 讲解层全德语、du 称呼一致（Sie/Ihnen/Ihre/Ihr 扫描 0 命中）；
  残留英文扫描仅 Level（栏头小字，照 W52 同版惯例）、Photo:
  （CC0 署名行）、专名（Token/CBA/BGM/AI/TV/VOL）与德语同形词，
  无英文讲解残留；builder 修复处 Q125 简析已为「Bis zum
  17. Dezember über 1 Milliarde Yuan.」，源/.text.md/pdftotext
  三处无旧英文。
- 术语与限定词逐项对照核心：拼假 = Urlaubstage an Feiertage
  hängen（P2 词语卡短式「Urlaub an Feiertage hängen」为卡面
  省略式，语法成立）、口径 = Berechnungsgrundlage、预订热度 =
  Buchungsinteresse、官宣 = offizielle Bekanntgabe、调休 =
  Ausgleichstag；über / etwa / bis zum / ab dem / gegenüber dem
  Vormonat / Vorjahr 均保留，平台名（Tongcheng/Meituan/CCTV）
  未丢。德语格式：日期（31. Dezember、1. bis 3. Januar）、
  百分比带空格（337 %）、千分位点（43.000）、小数逗号
  （1,25 Millionen）、时刻（19:30 Uhr）一致。
- Hinweise 词注 6 处（P1–P6）词均真实出现在本版正文/练习
  （跨年夜/售罄/拼假/零点、候补/返程/返岗、晚会/官宣/锁房/
  收官、登高/主会场/对阵/峰值、词元/盘点/爱你老己/晒图、
  口径/月环比/同比/百分点），德语释义与正文义项相符；P7 金句
  8 条中文与核心逐字一致、页码 S. 1–6 正确。

## 150 题逐题复核

- 编号 1–150 连续无缺重（P1 10 / P2–P6 各 18 / P7 12 / P8 38）；
  级别徽章与题面相符；目录与跨版引用（答案见第8版、Lösungen auf
  Seite 8、siehe Seite 2 und 6、快讯第3/4/5版）正确。
- 全部答案对题面/原文/图表再验算：单选、完形、完成句子逐题与
  正文一致；五组词汇配对键（25–28 b/d/c/a、43–46 b/d/c/a、
  61–64 b/c/d/a、79–82 b/d/c/a、97–100 b/c/d/a）正确；P8 判断
  对错、大测验、完成句子、阅读（小林一周）、情景逐题正确；
  写作范文实测 126 字（要求 120–180 字），与核心冻结一致。
- 数字验算：430+487=917、2+4+3=9、337−325=12、337−316=21
  个百分点、哈尔滨高不到 100 个百分点（对「超过225%」只写
  不等式）、贺岁档 11-27 至 12-31 共 35 天、春节假 2-05 至
  02-13 共 9 天、125 万平方米 = 1,25 Millionen、4.3 万份 =
  43.000，均正确；预订热度未写成实际客流，口径/平台/日期标注
  齐全（P6 条形图「全部出发」轮廓条 + 延伸段、实际更高注明）。
- 日期星期 date -d（Asia/Shanghai）复核：2026-12-17 周四、
  12-21 周一、12-26 周六、12-28 周一、12-31 周四、2027-01-01
  周五、01-02 周六、01-03 周日、01-04 周一、01-05 周二、
  02-06 周六，与版面及德语简析一致。

## builder 修复处复检（round1 的 4 项）

1. 栏头「Lesen, wählen」（P2–P6）、P8 D 节「Antworten」、P7 B2
   「Jahresbild」均已印出且不溢出（看图 + boxtitle 0 缺陷）。
2. P3/P4 LINEX：occlusion 复跑 0 flags，P3 正文末行、P4 说说
   你自己框均不压练习分隔线（看图确认）。
3. Q125 简析德语已修复（见上）。
4. P4 孤行：特稿末段「…先过好元旦三天假。」整体在赛程栏头
   之上，无孤字落栏头之下（看图确认）。

## 8 版看图

cards 8 张逐版目检：无溢出、重叠、压页脚；CJK↔Latin 接缝
（Hinweise 词注、栏头、P7 教学段、P8 简析）无粘连/豆腐块；
7 图（烟花/上海夜景/爆米花/登山/手机/毛笔/写一写）图注与图面
相符、Photo 署名 + CC0 小字齐全；P4 赛程（含 1 月 2 日 4 场）、
P6 图表、P8 答案栏（末行不侵页脚）核对无误。

## TO-FILL / 承诺 / 红线

- TO-FILL-1 至 TO-FILL-7 照核心逐项字面印出（TO-FILL-1 两处、
  其余各一处，.text.md 与 pdftotext 实测 8 处），到期日未改，
  未预写任何结果（实际出行总量、晚会节目单、最终/首日票房、
  CBA 比分、登高人数、听歌热度、真实来信均未编造）。
- 读者园地：编辑示例信（小林）+ 中文披露照核心保留，德语披露句
  「bis zum 21. Dezember keine echten Briefe. Auf VOL.11
  verschoben, nicht abgesagt.」齐全；下期预告 VOL.11 照核心。
- 红线：目标中国不碰中国国内政治（政治/政府/国务院 grep
  0 命中），讲解层未引入政治框架；无国际政治；简繁独立；
  读者面无内部结构语义（SOP/proofread/geometry 等 grep
  0 命中；VOL/版号/补填框照惯例）。

## 保留项（已裁定，非缺陷）

- 「Level A2→B1」栏头小字、「Photo:」署名行照 W52 同版惯例保留。
- CJK↔Latin 交界冒号后无空格（Sag es:我…、Musterantwort:我的…）
  与核心版式一致，看图无粘连误读。
- P2 词语卡「Urlaub an Feiertage hängen / vier Tage machen neun」
  为卡面电报式短式，与核心卡面体例一致。

结论：整轮全量校对零问题，FINAL。
