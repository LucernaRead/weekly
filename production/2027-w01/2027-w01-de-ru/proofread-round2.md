FINAL — 0 问题

# 2027-w01 de-ru 独立校对报告（round 2）

对象：VOL.11，2027-01-04–2027-01-10，目标语德语、讲解俄语，8 版 150 题。
范围：SOP 全文 + 校对 brief；text.md 全文逐版精读（俄语讲解层逐项对照德语正文、注释词均见于本期正文、无他语讲解残留，德语语法术语如 Konjunktiv II / Subjekt-Verb-Objekt 为术语保留）；150 题逐题复核（编号 1–150 连续，页分布 10/18/18/18/18/18/12/38，级别 A2 69/B1 68/B2 13，目录/跨版引用/页码/徽章一致，合计与百分比复算无误：16−3=13、8+2+5+1=16、66,80−63=3,80、31−29=2）；reg.json 与 core-de 对照 n/page/level 全同、key 仅 #150 标签俄译（offene Aufgabe→открытое задание）；MUSTER 实数 100 词；ABSTRACT 单行、无 ASCII 双引号、含刊名/VOL.11/A2–B2/150 题、事实与本期一致；图片 5 张图注与图相符、出处与 CREDITS.md 一致（KF public domain、Leonhard Lenz CC0、Anders Beer Wilse 1907 public domain、Carol M. Highsmith public domain、Nick2024a CC0）。
日期星期 `TZ='Europe/Berlin' date -d` 复核：2026-12-27 Sun、12-29 Tue、12-31 Thu；2027-01-01 Fri、01-03 Sun、01-04 Mon、01-06 Wed、01-10 Sun、01-11 Mon、01-13 Wed——与印出一致。核心层事实沿 FINAL core-de（round 3），本轮未发现讲解层引入新事实。
8 张版面图逐版看图：无溢出/重叠/压页脚；四处 «А вы?» 框词间空格正常（round1 修复已生效）；图注空格正常。

## 机械门（自跑）
- occlusion_audit.py：selftest OK，0 flags。
- boxtitle_check.py：28 titles、296 body lines、0 DEFECT/0 OBSERVE/0 marginal。
- p8.py compare：core 150 noted、edition 150 noted、CLEAN、missing=[] extra=0、keydiff=[150]（俄语标签）。
- freeze.py diff core→edition：新增 CJK=3，全为 U+3000（裁决：合法）；新增 Latin 182（俄语讲解内德语词，预期）。
- pdftotext print/web 逐字节一致，各 51,386 B，文字层非空；两 PDF 均 8 页、1462.5×2025 pt；pdffonts 全 embedded/subset/unicode。
- TO-FILL：text/print/web 各 18 标记、12 件，与 KIT 清单一致（裁决：设计内，不阻塞 FINAL）。
- 印刷 PDF 1,033,470 B（裁决：俄语版 Noto Sans 逐页子集成本，非缺陷，KIT 已记录）。

## 四 SHA 复核（与派单/KIT 一致）
- text 50,324 B — 5046fdda8fafd6812db6b1224ae92baab33cfa1d99e0cf08e8b20edf20bea99d
- print 1,033,470 B — d774710e4bee24f439eca5bbab4631396e4dc4666c18cf472f3d66e1b3a7e0b3
- web 591,326 B — 3980061b16e163d26e1b3bad5f93a7d3f5ef359bb0d44d02c3200a1156f57b62
- ABSTRACT 815 B — 2105c26f9a0570a9052e93e837058a30dad119cf40eec5e6cd9a0603007b6635
- 核心 de text 基准复核：1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90，未动。

结论：整轮零问题，FINAL。未改任何文件（本报告除外）、未发布。
