FINAL

# 2027-w01 de-en 独立校对报告（round 3，fix 后全轮）

对象：VOL.11，2027-01-04–01-10，德语核心 × 英语讲解。范围：text.md 全文精读、与 core-de 对照、150 题逐题复核（编号连续、答案/图表/合计/百分比、MUSTER 实数 100 词）、日期星期 date -d（Europe/Berlin：1月4日周一至1月10日周日、11/12/13日、12月27/29日均合）、事实新查源（Sternsinger 69. Aktion/Guatemala/Motto/20*C+M+B+27/12月29日 Münster 约1.000 人，bistum-essen.de；Schindler 12月27日首个德国 WM-Neun-Darter、4:2 Ratajski、首进 Achtelfinale，pdc-europe.tv，均与正文合）、8 张卡逐版看图、机械门重跑。未改生产文件（本报告除外）、未发布；run.py 未在版目录运行。

## 问题（0）

round 2 两处已清：P7 导语已改为「Lessons, examples, exercises and readers’ letters are in German; the explanations are in English…」，与同页实际相符；P8 答案 141 已改为「141. b (not working: b)」。旧文案在 text.md 中 0 残留，新文案在 P7/P8 卡面可见。讲解层全英文、无德语残留；注释词均见于正文；图注与图相符、出处在图下。

## 已核无问题

- 四 SHA 复算与派单/KIT 一致：text 410a08c222cc6fdadff27ed60bd52f09e27b59ee83767ca9761a0047d0686044；print dd7d36baed64ffd9c69b76f5d819f4f801bdb49230bfcc8e10ddf686df86f756；web 9a4a5cf921ba33e9fd298b9058339a990e0f627ceb95c8bfe1fccd7a1dc4876a；ABSTRACT 71d37cbdcc1fef38f7c1659684925bb272c5520a4309c46fb3bebacead9a3e12。core-de text 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90 复算一致，核心层未动。
- TO-FILL 12 件/18 标记原文保留，按裁定不阻 FINAL；W53 承诺（读者来信示例+披露顺延 VOL.12 等）已兑现。
- 机械门重跑：occlusion_audit selftest OK、svg/ 0 flags；boxtitle_check 28 titles/228 body lines、0 DEFECT/0 OBSERVE；p8 compare CLEAN（150=150，missing=[]，extra=0，keydiff=[150] 仅注释译）；freeze diff added CJK = 6 个全角空格；pdftotext print = web 逐字节一致（45,411 B），两 PDF 均 8 页 1462.5×2025 pt，pdffonts 全 embedded/subset/unicode。
- 8 版看图：无溢出、重叠、压页脚；图表条长与数值相符（P5 55/44/41、P6 8/2/5/1）。

结论：整轮零问题，FINAL（TO-FILL 填数后须重校触及页）。
