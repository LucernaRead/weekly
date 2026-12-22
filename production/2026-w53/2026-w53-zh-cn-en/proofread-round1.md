# proofread-round1 — 2026-w53-zh-cn-en（builder 自校，不自认证 FINAL）

日期：2026-12-22。范围：SOP 全文、fanout brief、核心 KIT（round6
FINAL）、trend-zh-cn 口径、同族 zh-cn-it 与 W52 zh-cn-en 家具；
.text.md 全文、8 张 cards 逐版看图、150 题编号/键/简析与核心比对。

## 结论

自校一轮无未修复问题；待独立校对整轮零问题后才可定稿。

## 逐项核对

- 核心四 SHA 复算一致（见 KIT）；核心无未注明新问题。
- 中文正文冻结：text.md 与核心 diff 仅 1 行（shàitu → shàitú）；
  freeze diff --strict-cjk 新增 CJK 0，P5 唯一 Latin 串变更即该词注。
  matching/cloze 题干中文冻结，来源限定半句（同程/美团/去哪儿/央视
  平台+口径+日期）原样保留；预订热度未写成实际客流。
- 英语讲解层：Notes 词注、题干说明、P7 教学段/易错诊所/句式框、
  金句英语注、读者园地披露、图注、P8 150 条简析逐项读过，无他语
  残留、无 joining/join leave/全国一起数残留（源/text.md/PDF 三处
  grep 0）；gloss 词均在正文出现（照核心词表）；拼音声调全
  （pīnjià、shàitú 等）。
- 150 题：编号连续，P1 10 / P2–P6 各 18 / P7 12 / P8 38，
  A2 59 / B1 65 / B2 26；p8 compare CLEAN 150/150 keydiff=[]。
  算术：430+487=917、337−325=12、337−316=21、Q91 界 100、
  2+4+3=9、贺岁档 35 天、春节假 9 天、范文 126 字。
- 日期星期 date -d（Asia/Shanghai）：12-17 周四、12-21 周一、
  12-26 周六、12-28 周一、12-31 周四、01-01 周五、01-02 周六、
  01-03 周日、01-04 周一、01-05 周二、02-06 周六，与版面一致。
- TO-FILL-1..7 原样携带（1 两处、余各一处，带到期日），未预写。
- .text.md 内部语义 grep 0（standalone serif/sans、色值、字体名、
  saved,/exercises so far/TOTAL exercises/MODEL words）；题干、
  金句来源 p.1–p.6、TOC 2–8 版页码齐全。
- 几何：occlusion 0 flags（selftest 通过）、boxtitle 0 DEFECT、
  spill 0 SPILL、style rc=0、edge 0 TOUCH/0 NEAR；8 卡目检无
  溢出/重叠/压页脚，图注与图面相符，CJK SC 面（pdffonts 核验）。
- PDF：print/web pdftotext 逐字节一致各 50,683 B；渲染差均值
  0.000435 ≤0.0005；P8 答案 9.975pt，末行 baseline 2475.7px。
- 红线：政治/政府/国务院/主席/战争/外交、China+/新大众文艺/
  中国人能飞 grep 全零；简繁独立，未参考繁體版。

## 保留项

- P1 大图降尺寸使逐页渲染差 0.001642（与核心同值），8 页均值
  0.000435 在门内，保留 q80。
- spill 144 OBSERVE 为邻框文本（与核心同），非缺陷。
