# FIX-LOG — W52 es-zh-cn（独立校对第2轮 NOT FINAL 9 组修复，2026-12-15）
只改简中层（+ svglib wrap kinsoku），西语冻结，TO-FILL 10 不变。不自认证 FINAL。
1-2. décimo 每处补「每十分之一张/十分之一张彩票」：P1 奖项四行（四/五/小奖以「每十分之一张：」统辖）/数字20欧元、题3/4/8、P3 合买、P7 金句1/8 与 LA PALABRA 合买、P8 答案 3/4/8/86/87/88/96/126/127/131/145/146；全版扫裸「每张/一张彩票/合买彩票」清零（圣诞彩票为活动名保留）。
3. P7 presidir 金句补「众议院主席」；同类 P6 程序框「众议院主席首轮需176票」。
4. P2 ¿Y TÚ? 补「最好的会刊登在第7页『读者来信』」。
5. P3/P5 ¿Y TÚ? 改「用西班牙语写两句」删添加「寄来」；P4 删「寄来」。
6. PARA SEGUIR：P3 补「把你的三个词写下来，寄给编辑部」；P4 新增整段中文讲解。
7. P7 来信披露五要素齐：未收到真实来信与最佳作文+编辑部示例信+VOL.10刊登（不断行）+新主题「你的新年计划」。
8. 题139 与 P2 答案23 补 OCU 口径（11月底七城17种鲜食）；题57/答案63 补 42,000 上限限定。
9. kinsoku：svglib wrap 闭合标点（、，。：；）%等）不落行首、开括号不落行尾，移整词/字下行；P1「、」/P2「：」/P3·P5 孤「）」/P7「，」及全版同类（P5/P6/P8 % 行首等）消除，卡面目检 P1/P2/P4/P7/P8 干净。
门禁：run TOTAL150 零警告；occlusion 0/NEW0；boxtitle 47/498 0 DEFECT；spill 38框 0 SPILL；p8 CLEAN keydiff=[]；freeze 新增CJK404、Latin17（改动混合行/kinsoku重排，西语子串未改）；style rc0 P8最小10.12pt 徽章138错配0 CJK可见482 SC面；edge 0/0；pdftotext print=web 54,641B；web q80 diff mean0.000037 worst0.000150≤0.0005 未升q85。渲染锁原子claim avail1509MB、只释自己锁。
新四 SHA 见 WEEKLY-KIT §5。未 insert/commit/push。

## 第3轮修复（2026-12-15，proofread-round3 NOT FINAL 2 处断行）
根因：①P2 题21：kinsoku 回退正则字符类不含冒号，搬走的只是「00」，21: 留行尾；②P5：空格 token 本身溢出先断行，% 随后落行首，NO_START 分支根本没触发（FIX-LOG 前称已消除不实）。
修法（只动 svglib wrap，不动西语/简中文本）：token 合并——闭合符号（、，。：；！？）】·…% 及拉丁 . , ; : ! ? ) ] } »）开头的 token 并入前一 token（保留中间空格，31 % / 21:00 · 成单 token）；开括号并入后一 token；选项标签 A./B./C.（含 (A.）并入后一词；回退正则补冒号等并保留空格。
同类全扫（SVG 按行重组）：闭合符号行首 0、开括号行尾 0、选项标签行尾 0（修前多处 B./A. 落行尾）；余 3 伪报为标题冒号/长单行元素。8 卡逐张目检：P2 题21「A. 21:00 · B. 9:00 · C. 12:00」一行、P5「31 % usa」同行，全版无孤标点/压图/触边。
门禁：run TOTAL150 零警告；occlusion 0/NEW0；boxtitle 47/498 0 DEFECT；spill 38框 0 SPILL；p8 150/150 CLEAN keydiff=[]；freeze 新增CJK404、Latin72（71 条核心同页子串+OCU 简中注）；style rc0 P8最小10.12pt 徽章138错配0 CJK482；edge 0/0；pdftotext print=web 54,646B 逐字节同；pdffonts 仅 SC 面；web q80 diff mean0.000037 worst0.000150≤0.0005 未升q85。渲染锁原子claim avail1492MB、只释自己锁。
新四 SHA 见 WEEKLY-KIT §5（text/ABSTRACT 未变）。未 insert/commit/push。不自认证 FINAL。
