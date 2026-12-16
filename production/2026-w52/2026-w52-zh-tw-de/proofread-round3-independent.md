# NOT FINAL — W52 zh-tw-de 独立校对 round 3（2026-12-14）

独立校对员（全新派发、怀疑视角），只读，未改任何文件（除本报告）。
已读 SOP 全文、weekly-git/AGENTS.md、brief-proofreader.md、zh-tw 核心
KIT、本版 KIT/FIX-LOG/SYNC-LOG/proofread-round1/PROOFREAD-round2；
P1–P8 全文逐行（text.md 与核心逐行 diff）、8 张卡逐版目检、150 题与
答案键逐题对题面/原文/图表复核、机械门自跑。

## 问题（5 组，均为德语讲解层；繁中冻结层无问题）

1. **P4/P7「收官」译作 Finale，误作决赛** — text.md 行 2634
   `Eine Sportwoche, vom Marathon zum HBL-Finale`；行 4987
   `Vier Kontrastwörter: öffentlicher Feiertag, Familienessen, Sitz
   ohne Reservierung, Finale.` 繁中 P4 为女子組預賽第二階段
   12月19–27日、27日收官（阶段最后一天，非冠军决赛），P7 同栏
   明释「活動最後一天叫收官」；德语体育语境 Finale 指决赛，
   HBL-Finale 会让读者以为 27 日是 HBL 决赛。本版 P8 注 110
   已正确作 `Letzter Tag: shouguan`，与上两处不一致。
   应为：`… zum HBL-Abschluss`（或 `zum letzten HBL-Tag`）；
   P7 对比词表末词应为 `letzter Tag` / `Abschluss`。

2. **P3 圣诞老人见面会 gloss 把冬日小镇延长时段误附见面会** —
   行 1787–1791：`Treffen mit dem Weihnachtsmann laufen vom 23.
   bis 27. Dez. beim WinterFest in Hongkong, an Heiligabend bis
   1:30 Uhr.` 繁中原文：见面会 23–27 日；平安夜**冬日小鎮**
   延长到凌晨 1 點半。1:30 是小镇开放时段，原文未说见面会
   开到 1:30，gloss 作用域错误。
   应为：`Treffen mit dem Weihnachtsmann vom 23. bis 27. Dez.
   beim WinterFest in Hongkong, das an Heiligabend bis 1:30 Uhr
   geöffnet ist.`

3. **P5 期末考 gloss `lernen über` 误译** — 行 3305–3309：
   `Studierende lernen über Sonnenwende und Heiligabend, dann
   geht es in die Winterferien nach Hause.` 繁中为冬至、平安夜
   还在考试/复习（时间贯穿），德语 `über etwas lernen` 是
   「学习关于某事」，读成学生在学冬至与平安夜的知识，与
   期末考语境不符。
   应为：`Studierende lernen über Sonnenwende und Heiligabend
   hinweg …` 或 `… lernen auch an Sonnenwende und Heiligabend …`。

4. **P8 注 111 自由座「keine Buchung」与错选项矛盾** — 行 6538：
   `111. B — Sitze ohne Reservierung brauchen keine Buchung.`
   题干（行 5047–5061）正确答案 B「不用對號入座」，错选项 A
   「免費座位」。自由座仍须购票、只是不对号；`brauchen keine
   Buchung` 可读作无需订票/购票，与 A 的免费义相混，注把
   教学点弱化成错误方向。
   应为：`111. B — Nicht nummerierte Sitze: keine
   Sitzreservierung nötig.`（保留购票前提）。

5. **P8 注 99 跨年散場加班車弱化为「nach Neujahr」** — 行 6488：
   `99. 28 — 28 Spätzüge nach Neujahr.` 题干为「跨年散場
   加班車__列次」，正文为跨年夜散场后加开 28 列次；
   `Spätzüge nach Neujahr` 只剩「新年后的晚班车」，丢散场/
   倒数后加开义，时点亦可读作元旦之后。
   应为：`99. 28 — 28 zusätzliche Züge nach dem
   Silvester-Countdown.`

## 通过项（全量核过）

- **四 SHA 复算与派单/KIT 一致**：text 50,762 B
  `686d5de18e4b405ee21b6b1d08cda3a59e4a7c7bb68dd0ed1a648bd17bf223cb`；
  print 1,145,126 B
  `abb3072d224702c3a190beed4b935a8c47fa69705f2267167c74f8e1d6cbe1b5`；
  web 913,264 B
  `9d6b9a2020e1ffa39b489251cdd0f5777bd11856aeb789817ea5a8f1a122b978`；
  ABSTRACT 536 B
  `dfbb8f2e5651e775e25d1c3cddd310b534dc844113b7699728db6514ba123216`。
  核心冻结 text 49,446 B
  `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
  复算一致。
- **繁中冻结逐字**：text.md 与核心逐行 diff，全部差异均为德语
  讲解/家具/徽章/页脚（Seite n von 8）/P8 注；文章、标题、题干、
  选项、配对、键、事实框、范文、预告无改动。CJK 多重集新增仅
  德/語各 9（徽章+页脚），本版 CJK 字符集 − 核心 = 空集；
  freeze diff --strict-cjk rc=1 为已裁定项（added CJK 18 全为
  德/語，added Latin 460 为德语讲解层），无简体混入。
- **150 题**：编号 1–150 连续（10/18/18/18/18/18/12/38），
  逐题对题面/原文/图表复核无误（含 500+500=1.000、10−3=7、
  1.280−180=1.100、111−82=29、82+74=156、111+139=250、
  1.800×2=3.600、45 天、28.000 人、69:66、4:3 七局、132 字
  范文）；p8 compare CLEAN，keydiff=[]，missing=[]，extra=0。
- **TO-FILL 19 原样同序**：P2×2、P3×1、P4×13、P5×3，与核心
  同分布，字面 `[TO-FILL YYYY-MM-DD]` 保留。
- **本轮 7 组修复已验在渲染成品**：P7 金句 (S. 1/2/2/3/1/4/5/6)；
  五事实框 -Fakten 无 Datei 残留；`Welches Geschenk fürchtest
  du zu ziehen?`；`Baum von über 22 Metern Höhe` + 注 32/127
  `über 22 Meter hoch`；`Die letzten acht Jungenteams`（八强=
  已晋级八队）；`öffentlicher Feiertag`（P7+注 109）；
  `82 zusätzliche Züge`/`erster japanischer Soloact im Dome`
  （注 66 范围在），无 Züge mehr/JP- 残留。
- **家族缺陷其余项通过**：香港假期未误作 26 日（25–27 frei，
  台湾 Verfassungstag/香港 Weihnachten，未称 Boxing Day）；
  连假作 drei freie Tage；NT$/HK$ 货币保留；故宫作
  Palastmuseum（未误作紫禁城）；台铁作 Taiwan Railway/TRA
  （未作传统铁路）；圣诞大餐作 Festmahl 且在平安夜后语境；
  沙丘第三部 gloss 给 Dune Part Three + 台 Shaqiu/港 Shaqiu
  Hanzhan；全/半马 Marathon/Halbmarathon 正确（9.000/19.000）。
- **日期星期** date -d（Asia/Taipei）：12-20 Sun、12-22 Tue、
  12-24 Thu、12-25 Fri、12-26 Sat、12-27 Sun、12-28 Mon、
  12-31 Thu、2027-01-01 Fri、01-03 Sun，与印刷及德语 gloss 一致。
- **几何/字体/PDF 门自跑**：occlusion_audit 0 flags（阳性对照
  fired）；boxtitle_check 46 titles、608 body lines、0 DEFECT/
  0 OBSERVE/0 marginal；spill_sweep 0 SPILL（159 OBSERVE）；
  checks.py PASS（8 金句各 2x、SIMP_ONLY_HITS []、图表值合）。
  8 卡逐版目检无溢出/重叠/压页脚，图片与图注/出处相符。
  print/web 均 8 页 1462.5×2025 pt，pdftotext -layout 逐字节
  一致（各 106,993 B）；pdffonts 仅 TC 面（NotoSerifCJKtc/
  NotoSansCJKtc、web LucernaNoto*TC）+ Newsreader/DejaVu/
  UnifrakturMaguntia，无 SC/JP 面；web 图 JPEG（q80 链）。
- **ABSTRACT/KIT/text.md**：ABSTRACT 德语单行、536 B、无 ASCII
  双引号，含 VOL.9、A2 bis B2、150 Übungen 与本期真实主题；
  KIT 本版自有、self-proof（proofread-round1）在；text.md
  框题齐全（Fakten der Woche/Ergebnisse/Zwei Kuppeln 等）。

## 结论

NOT FINAL：上列 5 组德语讲解层问题须修正后整期重渲染，并按
SOP §8.4 从头再做一轮全量独立校对，零问题方可 FINAL。
本轮只读，未 insert/commit/push。
