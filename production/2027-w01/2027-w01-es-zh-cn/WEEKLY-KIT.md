# WEEKLY-KIT — La Lucerna 西班牙语周报 VOL.11（2027-w01，es-zh-cn）

刊期 2027-01-04（周一）至 2027-01-10（周日），date -d Europe/Madrid 核验。
目标语 es，读者母语 zh-cn。核心 core-es FINAL（proofread-round3-independent
零问题），核心文本 SHA be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976
构建前后复算一致，核心未动。未发布、未 git，待独立校对，不自认证 FINAL。

## Spec / Contents
8 版 1950x2700，150 题（P1 10/P2 18/P3 18/P4 18/P5 18/P6 18/P7 12/P8 38；
A2 43/B1 79/B2 28），范文 83 词。内容同核心：P1 三王巡游、P2 国王饼/返校/打折、
P3 Alcoy、P4 国王杯+西甲19轮、P5 写信/退换、P6 El Niño 与原价法、P7 三级语言点、
P8 评估+全部答案。图片同核心授权（Velázquez PD、Alcoy CC0 Zarateman、P5 编辑部
线描、P7/P8 PD），无新图。趋势池 hidden_files/w01/trend-es.md（核心已研，复用）。

## 讲解层
核心讲解层本为简体中文原生（承 W53 先例），逐字保留；本版仅加报头可见配对徽章
「西班牙语正文　简体中文讲解 — 给简体中文读者的版本」与页脚「正文西班牙语　讲解
简体中文」（W53 es-zh-cn 先例），ABSTRACT 改简体中文单行。简繁独立、未参 zh-tw、
未互译；繁体样本字扫描 0。翻译题 137/138 答案键中文、139/140 中文题干反译西语，
按 W53 先例合法。CJK 字体 SC 面（Noto Serif/Sans CJK SC），pdffonts 核对齐全。

## TO-FILL（11 处原样保留）
P1x1 巡游出席/天气；P3x1 Alcoy 氛围/出席；P4x6 国王杯/西甲比分；P6x3 El Niño
中奖号码+打折确认日期/销售。无答案依赖。

## Build / repro
scratch 拷贝构建（不在版目录跑 run.py）：scratch-fanout-es-zh-cn/build 内
tools/venv/bin/python run.py（TOTAL 150 零警告）→ dump_reg.py → export_text.py
→ render_driver.sh（渲染锁原子 mkdir+owner.txt、available 2832MB 时取得、只删自有锁；
render.py 出 cards/print/web + flate_to_jpeg q80）→ 同步 svg/cards/PDF/text 回版目录。
门：freeze baseline 8/8、freeze diff 新增拉丁串 0（新增 CJK 127 仅徽章+8 页脚）、
p8 extract 150/150、p8 compare CLEAN keydiff=[]、occlusion 0 flags、
boxtitle 48 titles 0 DEFECT、spill 38 boxes 0 SPILL、style rc0（P8 最小 10.12pt、
徽章141错配0）、edge 0 TOUCH/0 NEAR、pdftotext print=web 52146 B 逐字节同。
P8 答案末行 baseline y=2550.38（同核心），页脚线 2596。

## Measurements / SHA-256
- text 2027-w01-es-zh-cn.text.md 51264 B 00ab573434c2f41c8b24a500e87ea1e72c8b99f42ea44f9dd017af507de4ba65
- print La-Lucerna-VOL11-es-zh-cn.pdf 2481563 B 7c26231d0d24a2319669326b7fb511c2b3be92c9241f71dfe8ef5371dab08115
- web La-Lucerna-VOL11-es-zh-cn-web.pdf 709058 B 2477a9004a30704cd01cf71aafd87f47fc7e7d21a72b2f977c7158349c9260c5
- ABSTRACT.txt 305 B 3d68e30938b88ff2f897ca9363516e5829aa0bf8c8998de24f2bd3b104e15d08

## Proofread record
自校 proofread-round1.md（非 FINAL）：全量文本差分仅徽章/页脚、150 题登记表同核心、
8 卡逐版目检无溢出/重叠/压页脚。待独立校对。
