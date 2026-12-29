FINAL
# 独立校对 round2（2027-w01-zh-cn-fr，VOL.11）
对象：简体中文核心 × 法语讲解，刊期 2027-01-04–01-10，8 版 150 题。
依据：brief-proofreader.md、SOP 全文、对象 KIT/自校 round1/SYNC-LOG、core-zh-cn KIT、trend-zh-cn.md。
裁定适用：TO-FILL 7 项按设计不阻 FINAL（派单裁定）。

## 范围（全量）
- text.md 4001 行逐版精读：中文核心对照核心版、法语讲解层逐条核（拼写/重音/性数/变位/标点/重复/截断）。
- 注释词均真实见于正文（小寒/冰雪节/年货/返岗、上映/排片/选座/收官、主场/客场/对阵/开幕、祈愿/截止/报告/晒图、满减/返利/实付/百分点）；讲解全法语，无英文讲解残留（「英语」0 处）。
- 150 题逐题复核答案与法语简析：编号 1–150 连续，目录/跨版引用/页码/级别徽章一致；P7 金句 8 条逐字见于本期正文并标版号。
- 算术复核：满200减30=15%、实付170/340；返利 1%/1.5%/2%/3%/4%，4%−1%=3 个百分点；贺岁档 11-27–12-31 共35天；京东两段合计50天；125万㎡=1,25 million；超10亿元=plus d'1 milliard；春节假期 2-05–2-13 共9天。均无误。
- 日期星期 date -d（Asia/Shanghai）复核：01-04 Mon、01-05 Tue、01-07 Thu、01-08 Fri、01-09 Sat、01-10 Sun、01-15 Fri、01-20 Wed、02-06 Sat，与版面中法文一致。
- 事实对照 trend-zh-cn.md 已核条目（冰雪节第43届/冰雪大世界第28届/328元、年货节两平台日期与满减返利档位、1月8/9日新片、CBA 1月4日五场19:35、原神祈愿1月5日17:59、听歌报告12月26日第十年）；推算项均标推算/以官方为准，未编数。
- 承诺兑现：W53 预告（返岗/小寒/冰雪节开幕）正面兑现；读者园地披露顺延 VOL.12（编辑示例信已披露、TO-FILL-7）；W53 TO-FILL 到期项以 TO-FILL-1..6 承接。
- ABSTRACT 法语单行 524 B，无 ASCII 双引号，含 VOL.11、A2–B2、150 题与本期真实主题，无核心外事实。

## 机械门（独立重跑）
- occlusion_audit.py：selftest 通过，0 flags。
- boxtitle_check.py：62 titles / 648 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- freeze.py diff --strict-cjk（core-zh-cn → 本版）：新增 CJK=0（核心层未动、家具无新增汉字）。
- p8.py compare：core 150 noted / edition 150 noted，CLEAN missing=[] extra=0 keydiff=[]。
- pdftotext print/web 各 50,750 B，逐字节一致；pdfinfo 均 8 页 1462.5×2025pt。
- pdffonts：print NotoSerif/SansCJKsc + Newsreader + UnifrakturMaguntia；web Lucerna 前缀同组；无 TC/JP/KR 面（SC 分层正确）。
- cards 8 版逐版目检：无溢出/重叠/压页脚；7 图与图注相符、均标资料图与 CC0 出处（Warren Tobias/Larry Qian/ViajeroExtraviado/Galen Crout/NeONBRAND/Mx. Granger/Tookapic）。
- TO-FILL 计数与 KIT 一致：TO-FILL-1×2、2..7 各×1，字面保留带到期日，未编数。

## 四 SHA 复算（与派单/KIT 一致）
- text ee0b1b2f9f0d78771fdafbc600c2810730702eb379ae0b7309f22c1354f43673
- print 2a48313b692fdc000c4c975187786d0503d1f254b4aca6de4b0236a11bdf3621
- web 3f490488aace4030281a3c9b43e68b1643c6a360d139e26033eedd68ee206194
- ABSTRACT a096f8277b88f452f5a34b0c1a20ba8079d4a5af0f9f58abc2a273a74104d61e
- 核心 core-zh-cn text 复算 9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc，与派单一致。

## 结论
整轮零问题（TO-FILL 7 项按派单裁定不计）。verdict：FINAL。
