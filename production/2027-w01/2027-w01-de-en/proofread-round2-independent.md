NOT FINAL

# 2027-w01 de-en 独立校对报告（round 2）

对象：VOL.11，2027-01-04–2027-01-10，德语核心 × 英语讲解。范围：`2027-w01-de-en.text.md` 全文精读、与 core-de 全量 diff、150 题逐题复核（编号 1–150 连续、答案/图表/合计/百分比、MUSTER 实数 100 词）、日期星期 `date -d`（Europe/Berlin，1月4日周一至1月10日周日，及11/13日、12月27日、1月3日均合）、事实抽查新源（6日三州 Feiertag 与 Sternsinger 69. Aktion/Guatemala/20*C+M+B+27、Schindler 12月27日首个德国 WM-Neun-Darter 4:2 Ratajski、Vierschanze Bischofshofen 女1月5日14.15/男1月6日16.30 均与正文合）、8 张卡逐版看图、print/web PDF、机械门重跑。未改任何生产文件（本报告除外）、未发布；`run.py` 未在版目录运行。

## 问题（2）

1. P7 导语（text.md:1261）原文：„Everything on this page is in German: lessons, examples, exercises and readers' letters. The explanations are short and simple — they match the level of their column.“ 应为：与本版实际相符的说法（如 lessons/examples/exercises in German, explanations in English）。证据：同页 DER WERKZEUGKASTEN、LESERBRIEFE 披露、NOCH EIN WORT、SÄTZE DER WOCHE 小注、FEHLERKLINIK 四条讲解均为英文，与「Everything … is in German」自相矛盾；系 core-de「Alles auf dieser Seite steht auf Deutsch」直译带入 fan-out，核心版为真、本版为假。
2. P8 答案 141 注释（text.md:1746）原文：„141. b (nicht arbeiten: b)“。应为英文注释，如 „(not working: b)“（与答案 25 同义注释的译法一致）。证据：讲解层应全英文（KIT/SYNC-LOG 自述 explanation layer fully English；其余 149 条注释已译），此条为德语残留，core-de 原文未译。

## 已核无问题

- 四 SHA 复算与派单/KIT 一致：text c7c05a890c9b3714ccbd59f69a812649140ec753b30840754da1e8411ec8d1e3；print 7137186e66dee0803bf85fca77bd4d893dee938a04e1d9ac2d852fddd7e9f2b0；web 443c03b29b5ff59dd38db89563ba158dae654b44e7b4dbf35960612221fda682；ABSTRACT 71d37cbdcc1fef38f7c1659684925bb272c5520a4309c46fb3bebacead9a3e12。core-de text 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90 复算一致。
- 核心德语层与 core-de diff：差异仅讲解层英译与家具（报头/页脚/徽章配对 GERMAN WEEKLY、TEXT IN GERMAN / EXPLANATIONS IN ENGLISH、Page N of 8），未见核心句被英译污染（fix1 的 17 处已恢复）；注释词均见于正文，图注与图相符、出处在图下（Photo: …）。
- TO-FILL 12 件/18 标记与 core KIT §5 一致、原文保留，按裁定不阻 FINAL；W53 承诺（Dreikönig/Sternsinger、Vierschanze、Tour de Ski、Bundesliga、读者来信示例+披露顺延 VOL.12）已兑现。
- 机械门重跑：occlusion_audit selftest OK、svg/ 0 flags；boxtitle_check 28 titles/228 body lines、0 DEFECT/0 OBSERVE；p8 compare CLEAN（core 150 = edition 150，missing=[]，extra=0，keydiff=[150] 仅注释译）；freeze diff added CJK = 6 个全角空格；pdftotext print = web 逐字节一致（45,426 B），两 PDF 均 8 页 1462.5×2025 pt，pdffonts 全 embedded/subset/unicode。
- 8 版看图：无溢出、重叠、压页脚；图表条长与数值相符（P5 55/44/41、P6 8/2/5/1）。

结论：2 处讲解层问题未清，本轮 NOT FINAL；修复后须整轮重校。
