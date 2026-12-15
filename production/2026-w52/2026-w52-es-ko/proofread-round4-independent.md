# FINAL — 2026-w52-es-ko 独立校对 round 4（VOL.9，es×ko）

结论：FINAL。整轮全量独立校对零问题；不 insert/commit/push。

## 前轮 5 项修复复验（全部通过）
1. P7 金句 8 两金额各带限定（10분의 1 몫 한 장에 40만 유로/한 장당 32만 8천 유로）；金句 1 同。
2. KIT 计数 20 实测：SVG 몫 6+1+2+11=20，pdftotext 去空白亦 20，KIT 已改。
3. P3 PARA SEGUIR 이번 주 세 가지 계획 全串在位，其余限定齐。
4. P4 And-you：길가에서 봐요、18라운드에서는 어느 팀이 이길까요 齐。
5. P7 来信：마감까지 실제 편지가 없어… 약속은 VOL.10으로 이어져요 齐。

## 四 SHA 复核（亲自 sha256sum，与派单/KIT 一致）
text 57,494B 025fa3f7…ba0c ✓；print 528,734B 50bfd755…55f7 ✓；web q80 648,954B c90fe4bb…d160 ✓；ABSTRACT 395B 8a2d8e3f…4b78 ✓
（单行韩语、无 ASCII 双引号、含刊名/VOL.9/主题/150문제/A2–B2）。

## 整轮全量复核摘要（自跑门禁）
occlusion 0 flags/NEW 0（selftest OK）；boxtitle 69/845 0 DEFECT；
spill 38 框 0 SPILL；p8 CLEAN 150/150 keydiff=[137,138] note-set
相等（137/138 韩译键与题面核对无误）；freeze 新增 CJK 3,695/
Latin 121 与 KIT 一致，无新西语正文；checks PASS（金句 8×2、
footer×8、TO-FILL 10、Han 0）；style rc=0，badge 138 mismatch 0。
韩语讲解层逐条对核心：范围/分母/情态/总数/月份/期限限定齐
（OCU 17종·7도시·11월 말·전국 단일 가격 아님；56% Milanuncios/
Appinio 고려、42.7% 18–24세 Shopfully/YouGov、31% 구매의 어느 한
단계에서 AI/73% 오프라인 OBS；proclamación 12월 14일 마감 미완료；
décimo 20 处全带限定，含 P1 상금·P8 Q3/Q8/Q86/Q88/Q96/Q127）；
presidir 均为 의회 주재/연령 의장단이 주재，范围无误；여러분은
어때요 ×4 人称一致，해요체/-세요 全版一致（합니다/입니다 0），
연휴 0；无添加核心外事实；百分比集合与核心逐项相同；税算
400,000−40,000=360,000×20%=72,000、净 328,000，2등净 108,000 对。
锚点：El Gordo 12-22 Tue、新 Cortes 12-23 Wed 构成、29-N 官方
席位未宣告不印、TO-FILL 10（SVG/text/print/web 各 10，与核心同）；
date -d 核 12-21 Mon–12-27 Sun、12-31 Thu、2027-01-05 Tue/
01-06 Wed/03-22 Mon 均对。text.md 首行刊名/VOL.9、次行主题+
日期/150문제/A2–B2，页眉/框题/练习与答案标签均韩语，无英文 stub。
pdftotext print=web 57,660B 逐字节同；双 PDF 8 页 1462.5×2025pt，
pdffonts 仅 KR 面（无 SC/TC/JP）。8 卡逐张目检：徽章/页脚不压图、
右缘不触边、CJK↔Latin 交界无粘连、无行首孤标点、VOL.9/VOL.10
不断行、无溢出/重叠。
