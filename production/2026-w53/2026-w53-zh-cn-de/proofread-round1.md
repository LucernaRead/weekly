# VOL.10 zh-cn-de builder 自校 round1

日期：2026-12-21。范围：SOP 全文、fan-out brief、core-zh-cn KIT +
proofread-round6-independent（FINAL）、W52 zh-cn-de KIT（家具/术语惯例）；
8 张 cards 逐版看图；德语讲解层逐串精读（刊头徽章、栏头、Hinweise
词注、题干说明、P7 教学段/易错诊所/句式框/金句注、读者园地披露、
图注、页眉页脚、P8 150 条简析）；机械门自跑；日期星期 date -d
（Asia/Shanghai）复核；残留英文/红线 grep 全扫（构建源、.text.md、
pdftotext print/web）。不自认证 FINAL，待独立校对。

## 发现并已修复（整期重渲染后复检）

1. HEAD TOO WIDE ×7：A 节标题「Lesen und wählen」→「Lesen, wählen」
   （P2–P6，照 W52 同版惯例）；P8 D 节「Lesen und antworten」→
   「Antworten」；P7 B2 栏头「Momentaufnahme」→「Jahresbild」。
   修复后 run.py 零 FLOW OVERFLOW / HEAD TOO WIDE。
2. occlusion LINEX ×2：P3 正文末行压练习分隔线（德语词注变长）→
   缩短 P3 Hinweise；P4 说说你自己框压练习分隔线 → 缩短德语问句 +
   看比赛的中文三词注。复审 0 flags。
3. P8 Q125 简析残留英文「Over 1 billion yuan by Dec 17.」（无 CCTV
   的变体，翻译表漏网，看图发现）→「Bis zum 17. Dezember über
   1 Milliarde Yuan.」；残留英文 grep（源/.text.md/pdftotext）清零。
4. P4 特稿末段孤字「假。」落在赛程栏头之下 → 缩短 P4 Hinweise
   （5 行→3 行），末段整体回到栏头之上，看图确认。

## 全量自校（无问题项）

- 核心冻结：简体正文、题面、选项、范文、图表标签、键逐字节未动
  （freeze diff 裁定见 KIT）；150 题编号连续，P8 note-set 与核心
  CLEAN 150/150、keydiff=[]；范文 126 字未动。
- 德语讲解：全德语、du 称呼一致（Sie/Ihnen/Ihre 扫描 0 命中）；
  术语统一（拼假 = Urlaubstage an Feiertage hängen、口径 =
  Berechnungsgrundlage、预订热度 = Buchungsinteresse、官宣 =
  offizielle Bekanntgabe、调休 = Ausgleichstag）；日期德语格式
  （31. Dezember、1. bis 3. Januar、19:30 Uhr）、百分比带空格
  （337 %）、千分位点（43.000）、小数逗号（1,25 Millionen）；
  限定词未丢（über/约→etwa/bis zum/ab dem/gegenüber dem
  Vormonat/Vorjahr 逐项对照核心英文简析）。
- 生词 gloss 词均真实出现在本版正文（照核心，未增删词条）；
  P7 金句 8 条中文与核心逐字一致、页码 S. 1–6 正确；读者园地
  编辑示例（小林）+ 中文披露照核心保留，德语披露句补译
  （bis zum 21. Dezember keine echten Briefe, VOL.11）。
- TO-FILL-1 至 7 照核心印出（TO-FILL-1 两处、其余各一处，
  pdftotext 实测 8 处），到期日未改，未预写结果。
- 红线：目标中国不碰中国国内政治，讲解层未引入政治框架
  （政治/政府/国务院 grep 0 命中）；无国际政治；简繁独立
  （未参考繁體版）；读者面无内部结构标签。
- 字体：pdffonts print/web 均仅 SC 面（NotoSerifCJKsc /
  NotoSansCJKsc 及 Lucerna 改名版）+ Newsreader +
  UnifrakturMaguntia，无 TC/JP/KR 面；svglib.py 与核心逐字节
  相同（D1/D2 修复在内），CJK↔Latin 交界看图无吃空格/豆腐块。
- 图片：7 图照核心 CC0，Photo 署名行保留，图注中文照核心。
- 日期星期：12-17 周四、12-21 周一、12-26 周六、12-28 周一、
  12-31 周四、2027-01-01 周五、01-02 周六、01-03 周日、
  01-04 周一、01-05 周二、02-06 周六，与版面及德语简析一致。

## 保留项

- 「Photo:」署名行照 W52 同版惯例保留英文（CC0 署名）。
- 「Level A2→B1」栏头小字照 W52 惯例保留 Level。
- CJK↔Latin 交界冒号后无空格（Sag es:我…、Musterantwort:我的…）
  与核心版式一致（D2 尾空格处理），看图无粘连误读，保留。

结论：builder 自校一轮完成，上述 4 项已修复并整期重渲染复检；
未自认证 FINAL，待独立校对整轮零问题。
