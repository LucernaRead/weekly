FINAL

# W53 独立校对报告 round2 — 2026-w53-ru-fr（VOL.10，俄语目标 × 法语读者，刊期 2026-12-28 至 2027-01-03）

独立校对（新派、怀疑视角），全量不抽查。整轮零问题。

## 四 SHA 复算（与构建者自报、KIT 逐字一致）

- text `2026-w53-ru-fr.text.md` 69,797 B `8364437463ec65859bc10cf2803813a041dc42e7a5374f2bb497710dc8fdafa2`
- print `Lucerna-VOL10-ru-fr.pdf` 574,203 B `7d1791851bcf41037cc6752871ca36e0765c79607227e1fa653679412e195e9a`
- web `Lucerna-VOL10-ru-fr.web.pdf` 599,900 B `aee423805ac30351f8e52fc34538792e84d6f7bd7ae1ad8ce35579a7e4a68ff5`
- ABSTRACT `ABSTRACT.txt` 599 B `1199c2b733777e9ffd546817b09ea17043ca9527c2621ebe8d03102a24c93959`
- 核心四 SHA 与 core-ru KIT 权威值一致（构建者记录复核无误）。

## 全文精读

- 8 版全部可见文本逐版精读（渲染卡 + .text.md + pdftotext 三方对照）：俄语正文拼写/格/性数配合/标点/重复词/截断句无误；重复词扫描 0。
- 法语讲解层逐项对照正文：注释词均真实出现在正文（check_core gloss fails 0）；讲解全法语，无「Пояснение」等俄语讲解残留（grep 0）；法语重音/性数配合/变位逐处核无误；法语冒号前空格为法语规范（Niveau : / Note 类），冒号/分号接西里尔处已改写为破折号或法语注式，无粘连。
- standalone「sans」零残留（已改「chômé」，.text.md 与印刷层均核）；合法法语词按上下文无误判。
- ABSTRACT 法语单行，框架「150 exercices à partir des thèmes de cette semaine」逐字，限定词「environ cinq millions」保留，含刊名/目标语/A2–B2/150 题。
- excerpt 与 donor ru-en frontmatter 逐字一致；exercises=150。

## 西里尔接缝专项

- 自写双向字符几何扫描（SVG text runs，俄→拉与拉→俄，含 run 内与相邻 run）：116 边界，与构建者覆盖面一致；run 内西里尔-拉丁直接粘连 0；相邻 run 最小墨迹间隙 3.15 px（P8 y=1878.7「финиш」→ c），与构建者一致。
- advance 间隙 <2 px 三处（P7「et обещаю」、P3「XIX и」「XX века」）为左 run 尾随空格的测量口径，zoom 裁图目检空格正常、墨迹不粘。
- 空格塌陷/括号前后多余空格/粘连词/句号被吞全查：0（「___ .」为完形空位+句号，核心同式）；P8 答案注 150/150 全覆盖目检，注文空格正常。
- P1 y=1712 同基线「полночь/»与 core/ru-en 同样，卡面 zoom 核干净，为正常引号排版。

## 150 答案逐题复核

- 编号 1–150 连续无缺重（题干与答案表各实数 150）；分布 P1:10 P2:18 P3:18 P4:18 P5:18 P6:18 P7:12 P8:38；A2 41 / B1 84 / B2 25；题型 Compléter 54 / Choix 55 / Appariement 20（5 组）/ Phrases 12 / Transformer 4 / Reformuler 4 / Rédaction 1，与 KIT 一致。
- 全部答案对题面/原文/图表再验算无误，含 56 题 13:30 MSK=17:30 Новосибирск、83 题假期 4 天、84 题工作日 3 天、88 题差 1,842（28,935−27,093，+6.8% 复算 6.799%）；范文实数 89 词（80–100 内）。
- matching/cloze 题干保持冻结俄语；matching 左项日期（25–28、75–78）未译成法语，右项俄语；keydiff 为空。
- 目录 Стр.2–8 与级别、跨版引用（P1→P2/P6、P2/P3/P5→P7 VOL.11）、页码 Page N sur 8 ×8、级别徽章均正确。

## 事实与日期

- 日期星期用 date -d（Europe/Moscow）新核：2026-12-28 Mon、12-30 Wed、12-31 Thu、2027-01-01 Fri、01-02 Sat、01-03 Sun、01-04 Mon、01-07 Thu、01-09 Sat、01-10 Sun、01-11 Mon、01-14 Thu，与正文/日历条/预告全一致。
- 全部事实对 trend-ru.md 来源核验：11 时区/10 小时波次、四片 1 月 1 日、票房约 6,8/6,1 十亿卢布、МРОТ 27,093→28,935、прожиточный минимум 20,227（22,047/17,395/19,620）、信件 5,1→约 5,2 百万、列车五站、КХЛ 休赛与恢复，均与趋势文件一致，未预写结果。
- 来源限定半句逐处保留：「По российским СМИ, декабрь 2026 г.」、「environ 5,2 millions」、P6「Chiffres fédéraux fixés par la loi ; les retraites ne changent pas en janvier.」、note 146「jusqu'au 10 janvier inclus」、票房「около」。

## 8 版看图

- 逐版整页看图：无溢出、重叠、压页脚；图片与出处齐（P1 红场 CC0、P2 冰场 CC0、P7/P8 Morozko Bilibine 1932 公版），法语图注与图相符。
- P1 报头顶行 zoom 专项：左「VOL.10 ДЕСЯТЫЙ ВЫПУСК」、中徽章「TEXTES EN RUSSE　EXPLICATIONS EN FRANÇAIS」、右日期串「НЕДЕЛЯ С 28 ДЕКАБРЯ 2026 ГОДА ПО 3 ЯНВАРЯ 2027 ГОДА」三段完整可读、无文字-文字碰撞；蛾图在刊头线中央，不遮徽章（构建中删除的 y=452 徽章行现版不存在，配对由顶行+页脚承载，完整）。
- VOL.11 预告行两行排版与核心同式，未断行错位，页脚不侵。

## 机械门（自己重跑）

- occlusion_audit svg：selftest OK，0 flags。
- boxtitle_check：81 titles，840 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- p8.py compare：core 150 noted，edition 150 noted，CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]（150/150）。
- freeze.py diff：新增 CJK 仅 U+3000 ×47（逐页 11/6/4/6/4/6/6/4），新增 Latin 446（法语层）。
- freeze.py baseline（scratch）：8/8 SVG byte-identical，核心 SVG 未被改动。
- check_core.py：GOLDEN 8 每句 ×2，golden BAD 0，gloss fails 0，orphan []，same-baseline 仅 p1 y=1712 一处（目检干净）。
- pdftotext print/web：逐字节一致，各 64,873 B；两 PDF 均 8 页 1462.5×2025 pts；页脚/刊别各 ×8，TO-FILL ×10。

## .text.md 内部语义

- grep 全套 0：standalone serif/sans、色值 hex、字体名、build-log/registry 碎片、saved,/exercises so far/TOTAL exercises/MODEL words、flow tags（含 P*-col*）、wrap 字面量重复行、SOP/proofread/lint/scratch、FLOW/OVERFLOW。
- cloze/dialogue 题干齐全；金句来源 (Page 1)×2、(Page 2)–(Page 7) 各 1；TOC Стр.2–8 齐全。

## TO-FILL

- 10 处与 KIT/核心清单逐字一致（与核心 .text.md 的 TO-FILL 列表逐字相同），未填实，到期日（印前核/3 Jan 后填）正确。

结论：FINAL，零问题。
