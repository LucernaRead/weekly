# NOT FINAL — W52 nl-ko 独立校对 round 1（2026-12-14）

校对版：nl-ko（荷兰语正文、韩语讲解，VOL.9，2026-12-21–27），核心 core-nl FINAL round3。
范围：8 张卡片 + 双 PDF 全文精读、韩语讲解层逐句对核心语义、150 题答案逐题复核、
TO-FILL 9 处逐字、机械门重跑（occlusion / p8 / freeze / boxtitle / spill）、
pdftotext print/web、pdffonts、CJK↔Latin 交界墨迹测量、KIT 计数实测、四 SHA 复算。

## 问题清单（4 条）

1. **text.md 首行标题缺主题**（2026-w52-nl-ko.text.md 第 1 行）
   现为 `# De Lucerna · VOL.9 — 2026년 12월 21–27일`，只有刊名 + VOL.9 + 日期，
   无本期主题（如 ABSTRACT 首句「유리집에서 Top 2000으로」）。首行标题应完整含主题。

2. **P6 图注韩语缩写丢限定词**（P6 DE GRAFIEK 盒）
   韩语图注「실제 데이터: 순위 변화(NPO Radio 2).」丢了核心图注的比较锚点
   「vergeleken met vorig jaar / 与去年相比」——图上 88 / 2 / 1 / −2 是与去年相比的
   名次变化，韩语层只说「순위 변화」，读者无从知道比较基准。其余各版图注均保留
   「与去年相比」限定，本版独缺。应补「지난해와 비교한」一类限定。

3. **P8 答案 50 CJK↔Latin 交界墨迹重叠**（P8 答案区）
   「50. A — NK 스케이팅 12월 27일 Thialf에서 시작」中 Latin 尾字母 f 与韩语 에
   墨迹相触：按原字体（Newsreader / Noto Serif CJK KR，13.5px）测 SVG 相邻 run
   墨迹间隙为 −1.65px，卡片裁图目视 f 的横笔已压进 에。全版其余交界间隙
   ≥ −0.2px（亚像素），唯此处为实重叠。应在 Thialf 与 에서 之间留间隙或改写。

4. **KIT freeze 计数与实测不符**（WEEKLY-KIT.md Measurements）
   KIT 记「added CJK 2,880 chars … added Latin strings 117」；本轮重跑
   `freeze.py diff` 实测 added CJK 合计 2,876（含 U+3000 ×8，即 Hangul 2,868）、
   added Latin strings 118。KIT 计数未按最终 SVG 实测，应更正为实测值。

## 已核通过（摘要）

- 四 SHA 与派单/KIT 一致：text bb11f4e5…54,745B；print 8ccd3694…874,050B；
  web ab69139e…736,687B；ABSTRACT db80a1cc…660B（单行、无 ASCII 双引号）。
- 限定词：크리스마스 방학 每处（无裸 겨울방학）、공휴일（无 연휴）、제28회、
  F1만 + 金句最轻清单四项齐（스파클러/스냅 완두/당김 끈/작은 분수 폭죽）、
  1월 3일까지(3일 포함) 两处、16:00부터 입장 + 12월 31일 없음、대부분 가게、
  겨울 휴식기、결승；金句 8 条荷兰语逐字摘自 P1–P6、韩译完整；EN JIJ 해요체 +
  보내 주세요，指令层 ~세요 一致（含盒标题/ABSTRACT/金句人称无冲突）。
- TO-FILL 9 处（T1×1、T2×2、T3×2、T4、T5、T6、T7）与核心逐字一致，
  SVG/text.md/双 PDF 均为 9。
- 150 题编号连续无缺重；等级 A2 47 / B1 71 / B2 32、页分布与题型计数与 KIT 一致；
  答案逐题对题面/原文复核无误（含 88/90/1981 等计算）；Q137/138 韩语键、
  Q139/140 韩语题干荷兰语键冻结。
- p8 compare CLEAN（150/150，missing=[]，extra=0，keydiff=[137,138] 为批准项）；
  occlusion_audit selftest OK、0 flags、NEW vs core 0；boxtitle 35 标题/458 行
  0 DEFECT；spill 26 盒 0 SPILL。盒标题与核心栏内容对齐（P1「이번 주 숫자」等），
  盒子副行/标题右缘不贴边。
- pdftotext print == web 逐字节一致（各 52,594B）；双 PDF 均 8 页 1462.5×2025pt；
  pdffonts 双版均为 Noto Sans/Serif CJK KR 面，无 SC/TC/JP 面；韩字字形 KR 面目视无误；
  韩语层无汉字/假名残留。
- 报头/页脚配对徽章每页可见（네덜란드어 본문　한국어 해설 + N / 8 페이지）；
  8 卡逐版看图无溢出/压页脚（问题 3 除外）；日期星期 TZ=Europe/Amsterdam
  date -d 核验全对（21 Mon、24 Thu、25 Fri、26 Sat、27 Sun、28 Mon、1/3 Sun、1/4 Mon）。
- P8 末条答案基线 y=2535.64、页脚线 2596，与 KIT 实测一致。

结论：NOT FINAL。修上列 4 条后须整轮重校。
