FINAL — 0 问题

# Proofread round 2 (independent) — 2027-w01 de-nl VOL.11

独立校对（怀疑视角），按 SOP 全文与 brief-proofreader.md 执行；未改任何
生产文件、未发布。裁决套用派单已定项：TO-FILL 12 项/18 标记设计内、
不阻塞 FINAL；freeze 新增 CJK 4 全 U+3000 合法。

## 全量精读
- 全部可见文本逐版读完（text.md 1,762 行 + 8 张 cards 目检）：德语核心层
  与冻结核心一致（见 freeze/p8/reg 对照），荷兰语讲解层全荷兰语、无残留
  他语讲解（Notitie 注释、词表、桥句、题型/指令标签、图注、署名、栏目
  副题、页脚 DUITS WEEKBLAD / TEKSTEN IN HET DUITS / UITLEG IN HET
  NEDERLANDS、Pagina {n} van 8、答案简析、ABSTRACT 逐项核对）。
- 注释词均真实出现在本期正文；UND SIE? 四框正式 u 称呼一致
  （Begint uw / Bent u / Kijkt u / Houdt uw）；保留词 Driekoningen、
  driekoningentaart、nine-darter、deelstaat、werkplek、eindtoets、
  voorbeeldtekst 用法无误。无重复词、截断句、标点/拼写问题。
- ABSTRACT：单段荷兰语、无 ASCII 双引号，VOL.11、4–10 januari 2027、
  A2–B2、150 oefeningen 与真实主题齐全。

## 答案与编号（逐题复核 1–150）
- reg.json 编号 1–150 连续；页分布 10/18/18/18/18/18/12/38，级别
  A2 69 / B1 68 / B2 13，与核心逐题页/级别一致；答案键与核心逐题一致，
  唯一差异 #150 标签 offene Aufgabe → open opdracht（荷兰语，合法）。
- 算术/图表复算：16−3=13、8+2+5+1=16、66,80−63=3,80、Dry/Veganuary
  31 天、31−29=2 分、55/44/41% 条长与 8/2/5/1 条长均对；MUSTER 实测
  100 词。目录 S.2–S.8、跨版引用（Seite/pagina）、级别徽章无误。

## 事实与日期
- 日期星期 TZ='Europe/Berlin' date -d 复核：2026-12-27 Sun、12-29 Tue、
  12-31 Thu；2027-01-01 Fri、01-03 Sun、01-04 Mon、01-05 Tue、01-06 Wed、
  01-07 Thu、01-08 Fri、01-09 Sat、01-10 Sun、01-11 Mon、01-13 Wed，
  与印刷一致。事实与 trend-de.md 及核心 KIT 来源对照无出入（Dreikönig
  三 Länder、Sternsinger 69. Aktion/Guatemala、学校分批 8/2/5/1、价格
  14,60/66,80/633/259、Vierschanze/Tour de Ski/Biathlon/Bundesliga/
  Schindler Neun-Darter、FOM 5.211/5.184 与 55/44/41%）。
- 承诺：VOL.11 预告兑现；读者园地无真实来信、P7 印编辑示例+披露、
  TO-FILL 12 顺延 VOL.12，未编造来信。TO-FILL 18 标记在 text.md、
  print、web 三处均为 18，与 KIT 12 项清单一致、无一填入。

## 八版看图
- P1–P8 cards 逐版目检：无溢出、重叠、压页脚、截断；五图与图注/出处
  相符（P1 KF public domain、P3 Leonhard Lenz CC0、P4 Anders Beer
  Wilse 1907 public domain、P7 Carol M. Highsmith public domain、
  P8 Nick2024a CC0）。

## 机械门（独立重跑，scratch: hidden_files/w01/scratch-proof-de-nl-r2/）
- occlusion_audit.py：selftest OK，0 flags。
- boxtitle_check.py：28 titles、230 body lines，0 DEFECT/OBSERVE/marginal。
- p8.py compare：core 150 noted、edition 150 noted，CLEAN，
  missing=[] extra=0，keydiff=[150]。
- freeze.py diff：added CJK 4，全部 U+3000（P1 三、P8 一）；added Latin
  377（荷兰语讲解层，预期）。freeze.py baseline（核心）：8/8 SVG
  byte-identical，核心未被改动。
- verify.py rc=0（TOTAL 150、verbatim 8/8、MUSTER 100、P8 min 9.75pt、
  TO-FILL 18、SVG byte-identical）。
- pdftotext print = web byte-identical，45,912 B；两 PDF 均 8 页
  1462.5×2025 pt；pdffonts 全部 embedded/subset/unicode。

## 四 SHA 复核（与派单/KIT 一致）
- text 44,838 B — 1ff119b3f5bdeacc9074567a94d9a5e9ce7ae69cabe2b4094a11d4862691df64
- print 638,337 B — 6e384612ff75dee47d48c2388fb738fe7f898ecff6e182d23f7bb9f78e14b21b
- web 351,606 B — 890567338802ac046a20a19c125483731e9942bf2de2b6b8b3ab33f3d60aa502
- ABSTRACT 533 B — ff621de91b849b0423c7e4f663a34f2848d608b4eec83b476a288aaf132e4382
- 核心 de 文本 44,951 B — 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90（冻结基准吻合）

结论：整轮零问题，FINAL。
