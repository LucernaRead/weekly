# FINAL — W52 nl-ko 独立校对 round 2（2026-12-15，新派怀疑视角，只读）

对象：De Lucerna VOL.9（2026-12-21–27），荷兰语正文 × 韩语讲解，核心 core-nl。
范围：SOP/brief/仓规已读；8 卡逐版精读 + text.md 全文 + 答案 150 逐题对题面/原文；
机械门自跑（freeze/p8/occlusion/boxtitle/spill）；pdftotext/pdffonts/pdfinfo；四 SHA 复算。

## 四 SHA（复算 = 派单 = KIT）
- text 54,806 B `2f3ac156c98561a2dad07ef115c7a467c11d70ae5b86fcfa13a25c937ff19c94`
- print 874,321 B `e49072db4100da102727fa494eaa09ac8492196cfe53ddd3413fb0d79531872c`
- web q80 737,102 B `fe4506d80221f656ad21231220ac6a53db10e75a1584d359b01d0c4d99ba2145`
- ABSTRACT 660 B `db80a1cc1d7eedaf4a49aacb2e087d6fac5d720158cf3e7b29ef5b3366040e0f`
  （韩语单行、无 ASCII 双引号、含刊名/目标语/A2–B2/150 题、事实与本期一致）

## 上轮四处修复复核
1. text.md 首行已补主题「유리집에서 Top 2000으로」+ VOL.9 + 日期。✓
2. P6 图注已补「지난해와 비교한 순위 변화(NPO Radio 2)」锚点，框内两行、无溢出。✓
3. P8 答案 50 改写「NK 스케이팅 12월 27일 시작, 장소는 Thialf」，f↔에 交界消除；
   裁图目检交界干净（finale의 등 인접 run 亦无墨重叠）。✓
4. KIT freeze 计数已改为实测值（下）。✓

## 全轮核查（零问题）
- 8 卡：徽章/页脚配对每页可见（네덜란드어 본문　한국어 해설 + N/8 페이지）；
  框边/盒题对图、图注与图相符、出处齐；VOL.9/VOL.10 无断行；无溢出/压页脚/重叠。
- 荷语冻结：freeze added Latin 119 逐条裁定为 CJK 边界 run 碎片（词头/数字/家具），
  无新增荷语正文；added CJK 2,884（Hangul 2,876 + U+3000×8）= KIT 实测。
- 韩语讲解原生、无汉字/假名残留；연휴 0 处（feestdag=공휴일、jaarwisseling=연말연시，
  无连休误用）；주년 0 处，Top 2000 为 제28회（届，非周年）；크리스마스 방학 每处、
  无裸 겨울방학；1월 3일까지(3일 포함)、대부분 가게、겨울 휴식기、결승、
  avondticket 16:00부터 입장 + 12월 31일 없음 限定齐。
- 缩短改写/金句/And-you/预告无丢限定：金句 8 条荷语逐字摘自 P1–P6，韩译完整，
  F1만 + 最轻清单四项齐（스파클러/스냅 완두/당김 끈/작은 분수 폭죽）；
  EN JIJ 여러분은요 + 보내 주세요 人称一致；VOL.10 预告五项齐；
  读者园地 예시 편지 + 실제 편지 없음 披露齐，W51 nl 五承诺兑现（T2 待填明示）。
- 日期星期 TZ=Europe/Amsterdam date -d 全对（21 Mon、24 Thu 20:00 玻璃屋结束、
  25 Fri 00:00 Top 2000 起、26 Sat、27 Sun、28 Mon、1/3 Sun、1/4 Mon）。
- TO-FILL 9 处（T1×1 T2×2 T3×2 T4 T5 T6 T7）SVG 与核心逐字一致，text/双 PDF 均 9。
- 150 题编号连续无缺重，等级 A2 47/B1 71/B2 32 = KIT；答案逐题复核无误
  （含 88/90/1981 计算）；137/138 韩语键、139/140 韩语题干荷语键冻结。
- 门自跑：p8 compare CLEAN（150/150、missing=[]、extra=0、keydiff=[137,138]，
  note-set 按题号相等）；occlusion selftest OK、0 flags、NEW vs core 0；
  boxtitle 35 题/461 行 0 DEFECT/0 OBSERVE；spill 26 盒 0 SPILL（135 OBSERVE）。
- 双 PDF 均 8 页 1462.5×2025 pt；pdftotext print==web 逐字节一致（各 52,624 B）；
  pdffonts 双版仅 Noto Sans/Serif CJK KR 面，无 SC/TC/JP。
- KIT 实测数抽核与自跑一致：freeze 2,884/119、boxtitle 461、spill 26/135、
  pdftotext 52,624、四 SHA/字节数；渲染差为 KIT 记录值（print worst 0.000125、
  web worst 0.000291），本轮未重渲复测。

结论：FINAL。整轮零问题。
