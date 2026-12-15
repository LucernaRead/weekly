# NOT FINAL — 2026-w52-es-ko 独立校对 round 3（VOL.9，es×ko）

结论：NOT FINAL。前轮 6 组已修，整轮复验仍有下述问题，须修后重校。

## 问题清单（位置/原文/应为/证据）
1. P7 金句 8 韩注首个金额仍裸：«1등 40만 유로, 10분의 1 몫 한 장당
   세후 수령액 32만 8천 유로»——限定只修饰 세후 수령액，40만 유로
   无「10분의 1 몫 한 장에」限定（核心 P6：400.000 为 por décimo）。
   应为两处金额各带限定，如「1등은 10분의 1 몫 한 장에 40만 유로,
   세후 수령액은 한 장당 32만 8천 유로」。
2. KIT 计数不符：KIT 称 décimo 限定「19 visible places」，实测
   20 处（SVG 몫 计数 P1 6+P3 1+P7 2+P8 11=20；pdftotext 去空白
   后「10분의1몫」亦 20）。KIT 须改 20（修问题 1 后重数）。
3. P3 PARA SEGUIR 韩注丢限定：西语 «Tres planes para esta semana:»
   韩注只剩 «더 살펴보기:»，「이번 주 세 가지 계획」整串丢失；
   其余 corazón/금요일 25일/세 단어 써서 편집부에 均已补齐。
4. P4 And-you 韩注误译/丢限定：«la ves desde la acera» 译
   «길에서 봐요»——acera（인도/길가）变 길（道路），应为
   «길가에서 봐요»；«¿Qué equipo gana la jornada 18?» 译
   «18라운드 누가 이길까요?»，equipo 丢失，应保留「어느 팀이」。
5. P7 来信披露韩注丢截止锚：西语 «sin cartas reales al cierre»
   韩注 «실제 편지가 없어» 无 마감（al cierre）限定；编辑示例/
   无真实来信/最佳 글 7면 약속 VOL.10/편지를 보내 주세요 其余齐。

## 四 SHA 复核（亲自 sha256sum，与派单/KIT 一致）：text 57,414B b2601627…7590 ✓；print 528,297B 8fced383…52f6 ✓；
web q80 647,453B a999444c…d739 ✓；ABSTRACT 395B 8a2d8e3f…4b78 ✓
（单行韩语、无 ASCII 双引号、含刊名/VOL.9/主题/150문제/A2–B2）。

## 门禁复核摘要（自跑，scratch 副本重建）：occlusion 0 flags/NEW 0（selftest OK）；boxtitle 69/836 0 DEFECT；
spill 38 框 0 SPILL；p8 CLEAN 150/150 keydiff=[137,138] note-set
相等；freeze 新增 CJK 3,672/Latin 121（与 KIT 一致，121 串逐条为
gloss 词碎片/P8 重排，无新西语正文、无同串替换漏入）；checks PASS
（金句 8×2、footer×8、TO-FILL 10、Han 0）；style rc=0，P8 最小
10.12pt，badge 138 mismatch 0；scratch 重建 8 SVG 与版内逐字节同
（卡/PDF 不陈旧），TOTAL 150、页分布 10/18/18/18/18/18/12/38、
A2 48/B1 74/B2 28、题型计数与 KIT 一致、MODELO 89 词、无警告；
pdftotext print=web 57,582B 逐字节同，TO-FILL 各 10 且与核心逐字
同（29-N 未宣告、无官方席位）；双 PDF 8 页 1462.5×2025pt，
pdffonts 仅 KR 面（无 SC/TC/JP）；web fat→q80 diff 最差页
0.000148≤0.0005（q80，无 q85）；junction 576 处 min 0.843pt、
<0.5pt 为 0；date 核 12-22 Tue El Gordo、12-23 Wed 新国会、
12-25 Fri、12-27 Sun、12-31 Thu、2027-01-05 Tue/01-06 Wed/
03-22 Mon 均对；presidir 金句与 P6 均「의회 주재」一致；
연휴 0 处；人称 해요체/-세요 全版一致（합니다/입니다 0）；
text.md 首行含刊名/VOL.9、次行主题/日期/150문제/A2–B2，框题齐、
header/页眉/练习与答案标签均为韩语；8 卡逐张目检：badge/页脚
不压图、无溢出/重叠、框题与 header 右缘均在框内、VOL.10/VOL.9
不断行、无行首孤标点。税算 400,000−40,000=360,000×20%=72,000、
净 328,000，2등净 108,000 均对。
