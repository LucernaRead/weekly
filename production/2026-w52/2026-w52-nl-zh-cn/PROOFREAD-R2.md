# FINAL — 2026-w52-nl-zh-cn 独立校对 R2（2026-12-14 EST）

完整一轮零问题。对象：8 cards + print/web PDF + text.md + ABSTRACT，对核心 core-nl（FINAL）核。

## 四 SHA（复算与派单/KIT 一致）
- text 51,938 B c4de5cbbedc5d3304e5946b4cdb8130f4dc6b9ad106a29f8316f41e44ebcb1cf
- print 2,253,023 B aa39829496bf0f1d0c902e7fa5e73247f8ec4654e9b4c25c0b9981f79ac4a471
- web q80 840,999 B 3a41e874dfc810bb29593261a15998032e87532a98813ae3643dcad1f9636a0e
- ABSTRACT 542 B 391abb7ae597b868e84d4763a34a8a64ad8beb6ea79db8a1f835e7da0aca7f41

## 内容核查
- 荷语冻结：content34/56/7/8、run/render/dump_reg 与核心逐字节同；content12/bslib4 仅家具配对串（P1 副题「荷兰语正文　简体中文讲解 — 为中文读者编写的版本」、8 版页脚「正文荷兰语　讲解简体中文」）；svglib 仅 D2 trailing-space 修复；assets 与核心全同。玻璃屋周四 12-24 20:00 收官、Top 2000 周五 12-25 00:00 开播，正文/数字盒/快讯/练习/答案全处一致。
- 简中讲解逐句对核心：核心讲解本为简中，除上家具串外无增删；繁体字扫描 0 命中；限定含当日（tot en met 3 januari/31 januari、open tot 27 december、tot 24 december 等）中注均保留、vanaf 12 jaar/16:00 起点义无误；人称（EN JIJ jij/你、als 倒装 doneer je/zing ik/wordt oudjaar）、数字（88=98−10、90、1981、26 球、7h41、168 uur、25.200）、时态（perfectum/verleden/gaan+不定式）逐项对。
- 金句 8 条逐字摘自 P1–P6 原文、中文注与 Pagina 标注全对；EN JIJ（P2/P5）荷中对应；下期预告 VOL.10（12-28 NK 决赛、Serious Request 终额、Top 2000 跨年收尾、读者信顺延）与 P7 承诺一致。
- 150 题：编号 1–150 连续无缺重；页分布 10/18/18/18/18/18/12/38；级别 A2 47/B1 71/B2 32；题型 完成句子 64、单选 45、完形单选 13、词汇配对 8、造句 8、判断对错 7、翻译 4、写作 1，与 KIT 实测一致；registry 与核心逐字节同。全部答案逐题复核（题面/原文/图表/算式），含 56 finales、110 doneer、111 zing、137–140 翻译、150 范文实测 92 词。P8 note-set 与核心集合相等（见 p8 门）。
- TO-FILL 9 处（T1、T2×2、T3×2、T4、T5、T6、T7）与 KIT 清单一致，text.md 与 web 文字层各 9。
- 日期星期 TZ=Europe/Amsterdam date -d 复核：12-15 Tue、18 Fri、20 Sun、21 Mon、23 Wed、24 Thu、25 Fri、27 Sun、28 Mon、31 Thu、1-3 Sun、1-4 Mon、1-8 Fri，全文无误。
- text.md：首行刊名/VOL.9/主题齐；练习标签全「练习 N [级别]」，无英文 EXERCISE 残留（25–28/141–144 配对亦然）；盒标题齐（DE WEEK IN CIJFERS、IN HET KORT、WIST JE DAT、UITSLAGEN RONDE 16、DE GRAFIEK、PAS OP、BRIEVEN VAN LEZERS、ZINNEN VAN DE WEEK、VOLGENDE WEEK、ANTWOORDEN 等均在）。
- ABSTRACT：简中单行、无 ASCII 双引号；含刊名/荷兰语/A2–B2/150 题，事实（玻璃屋至 12-24、Top 2000 12-25 零点、Jolene 98→10、6–5、Thialf、Winter Efteling 晚间票、烟花禁令）与正文一致。

## 机械门（自跑）
- freeze diff：added Latin 0、added CJK 118，全为家具配对串（P1 +34、P2–P8 各 +12，含全角空格计数），无其他增删。
- p8 compare：core 150 noted、edition 150 noted、CLEAN、missing=[]、extra=0、keydiff=[]。
- occlusion_audit：selftest OK、0 flags、NEW vs core 0。boxtitle：25 titles、330 body lines、0 DEFECT/0 OBSERVE。spill：26 boxes、0 SPILL、78 OBSERVE（均为相邻栏/盒题伪报，目检裁定无溢出）。
- 8 cards 逐版目检：无溢出/重叠/压页脚，图注出处齐、与图相符，P1 配对串与 8 版页脚配对可见。右缘 ink：8 版最右暗像素 x=1861/1950（余量 88），无出边。CJK↔Latin：SVG 文本节点内直接粘连 0，卡面交界空格正常（D2 修复有效）。
- PDF：print/web 均 8 页、1462.5×2025 pt；pdftotext print=web 逐字节同（50,622 B 各），web 文字层在。pdffonts：web/print 均 Newsreader、UnifrakturMaguntia、Noto Sans/Serif CJK SC 子集，仅 SC 面，无 TC/JP/KR 面。

## 观察（非问题）
- print 2,253,023 B 偏大（核心同量级），按派单发布时薄包门另行处理，校对不拦。
