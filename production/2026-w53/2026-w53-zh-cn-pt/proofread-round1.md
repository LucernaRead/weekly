# proofread-round1 — 2026-w53-zh-cn-pt builder 自校（不自认证 FINAL）

全量自校：8 版逐版看图 + 讲解层逐项对核心英文 + 机械门全跑。

## 发现并已修复（4 项，修复后整期重渲染、全门重跑）

1. P1 本周日历日期行「28 de dez. a 3 de jan.」boxtitle DEFECT
   over=+28.2px → 缩为「28 dez. – 3 jan.」，boxtitle 0 DEFECT。
2. P3 occlusion LINEX：「一起看。」被练习分隔线穿过——葡语词注变长
   使 feature flow 多一行。缩 P3 词注（gala/reservar o quarto/encerrar）
   并缩 P3「E tu?」一句，occlusion 0 flags。
3. 同上 P3「E tu?」缩短（na passagem de ano），限定无丢失。
4. P8 Q121 简析英文残留「Dec 17.」→「17 de dezembro.」；
   全文英文残留 grep（Dec/Jan/the/and you/answers on/fill in 等）0。

## 逐项核对（零问题）

- 冻结：freeze baseline 8/8；diff 新增 CJK 107 字全为家具配对串 +
  同文重分段，无新正文；题面/选项/范文/图表标签/键逐字节未动。
- 限定词：mais de 225%/70 filmes/mil milhões、cerca de 10%、até
  17 de dezembro、a partir de 24 de dezembro（328 yuans）、face ao
  mês/ano anterior、por volta de 17 de dezembro（P6 图注来源行）、
  calendário oficial da CBA（P4 赛程注）、31 edições até 2026/32.ª
  em 2027、75 em 100 planeiam——逐项与核心对照无丢失。
- 拼音 shàitú 晒图（核心缺调形 shàitu 未照抄）；其余拼音照核心。
- 词注词均真实出现在本版正文；P7 金句 8 条与本期文章逐字一致、
  页码标注正确；诊所 4 条注限定齐全。
- 答案：p8 compare CLEAN 150/150 keydiff=[]；编号连续、页分布与
  级别同核心。
- 日期星期 date -d（Asia/Shanghai）11 个日期与版面一致。
- TO-FILL-1 两处、2–7 各一处，字面标记与到期日同核心。
- .text.md 内部语义全类 grep 0；pdftotext print=web 逐字节一致；
  pdffonts 仅 SC 面 + Newsreader，无 TC/JP/KR。
- 保留项：Level 徽章、Photo: 署名行照 W52 pt 先例保留英文；
  Token/Chengdu/Genshin Impact 专名同形。

结论：自校零遗留问题，待独立校对整轮。未自认证 FINAL。
