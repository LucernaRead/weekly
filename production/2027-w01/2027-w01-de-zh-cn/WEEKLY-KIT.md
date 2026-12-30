# WEEKLY-KIT — Die Lucerna 德语周报 VOL.11（2027-w01，de-zh-cn）

刊期 2027-01-04（周一）至 2027-01-10（周日），date -d Europe/Berlin 核验。
目标语 de，读者母语 zh-cn。核心 core-de FINAL（独立 round3 零问题），核心四 SHA
构建前后复算一致（见 SYNC-LOG.md），核心未动。未发布、未 git，待独立校对，
不自认证 FINAL。

## Spec / Contents
8 版 1950x2700，150 题（P1 10/P2 18/P3 18/P4 18/P5 18/P6 18/P7 12/P8 38；
A2 69/B1 68/B2 13），范文 100 词。内容、趋势、图片授权、TO-FILL、W53 承诺
兑现同核心 KIT §2/§4/§5/§6；趋势池 hidden_files/w01/trend-de.md（核心已研，复用）。

## 讲解层
德语核心层逐字节不动（正文、题面、选项、答案键）；讲解层全简体中文原生：
注框词条带释义、词表、题干说明、题型/指令、答案简析、工具箱、错误诊所注、
图注出处、家具。报头可见配对徽章「德语正文　简体中文讲解 — 给简体中文读者的
版本」，页脚「正文德语　讲解简体中文」8/8。简繁独立、未参 zh-tw、未互译；
繁体样本字扫描 0。CJK 字体 SC 面（Noto Serif/Sans CJK SC，_D5_READER=cjk，
CJK kern-off 测量移植，D2 尾空格修复核心已有、交界卡检），pdffonts 无 TC。

## TO-FILL（12 项 / 18 标记原样保留）
同核心 KIT §5 清单（P1 1–4、P3 2–4、P4 5–11、P5 9、P6 11、P7 12），无答案依赖。

## Build / repro
scratch 拷贝构建（不在版目录跑 run.py）：scratch-fanout-de-zh-cn/build 内
tools/venv/bin/python run.py（TOTAL 150 零警告）→ dump_reg.py → verify.py
→ render_driver.sh（渲染锁原子 mkdir+owner.txt、available 1513MB 时取得、
只删自有锁；render.py 出 cards/print + webpdf + flate_to_jpeg q80）→ 同步
svg/cards/PDF/text/reg/gates 回版目录。翻译表 map.json 178 条两阶段核次数
（392 处替换）+ 图表标签/诊所注两处定点修正。
门：freeze baseline 8/8、freeze diff 新增 CJK 2083（讲解层）、新增拉丁碎片
逐条裁定为核心词条/键（6 处换行重组）、p8 compare CLEAN keydiff=[150]
（写作题键译名）、occlusion 0 flags、boxtitle 30 titles 0 DEFECT、spill
32 boxes 0 SPILL、verify rc0（金句 8/8、TO-FILL 18、P8 最小 9.75pt）、
pdftotext print=web 45,521 B 逐字节同、flate q80 文字层逐字节同且渲染差
print ≤0.000126 / web ≤0.000367。P8 答案末行 baseline y=2557.54（页脚线 2596）。

## Measurements / SHA-256
- text 2027-w01-de-zh-cn.text.md 44,825 B 80bd6606630fdcf5828003d92ac96ae45a195a4ee7e019caf725762db777856a
- print Die-Lucerna-VOL11-de-zh-cn.pdf 1,762,263 B afbc8bf7f30fa4d0e592dfe0a4321359e51c6b83039e1c2324b76e20b822375e
- web Die-Lucerna-VOL11-de-zh-cn-web.pdf 647,903 B 75ddaca23c85de93df99f307cdc20ae97cc990502718bd666a8d6cd4cee04a87
- ABSTRACT.txt 369 B 79546a015869a4f87be5fcb3b30d1c838bb853db0bf17be25e122aeacf8e3a29

## Proofread record
自校 proofread-round1.md（非 FINAL）：全量文本差分、150 题登记表、8 卡逐版
目检无溢出/重叠/压页脚。待独立校对。
