FINAL
# proofread-round2-independent — 2027-w01-zh-cn-es（VOL.11，简体中文×西班牙语讲解）

独立校对（怀疑视角），全量零问题。对象四 SHA 复算与派单/KIT 一致：text 772be5ab982d4314f90f3d2fc59f860a042dcd3e8883c48a244f5c856713ea08 (50,836 B)；print 0761065dfbafe112ea0fb41b6072212e5690d17cd869af5e7e299126a0aa4e08 (878,553 B)；web 3834dbdf8c28d21553d1670bd94bbf6c448e8bbf0047bef7887be313c05ffb1a (716,194 B)；ABSTRACT 7aaed87725789138d9c5dc87bdbfedcf94e2e84381b58c48be1839eafe8cc4be (509 B，西语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题与本期真实主题)。核心 core-zh-cn text 复算 9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc，与 FINAL 一致。

## 全文精读（8 版，text.md 全量 + cards 逐版目检）
- 核心层简体中文：freeze diff 新增 CJK=0（P1 1183→1181 为家具「英语」译出，其余页 CJK 总数与核心相等）；繁体字抽查（體國這裡們為門開關時實買賣讀寫聽說話語詞節慶歡樂）全 0，未参考繁體版、简繁不互译。pdffonts print/web 均仅 NotoSerif/SansCJKsc（SC 面）+ Newsreader + UnifrakturMaguntia（web 为 Lucerna 前缀同组），无 TC/JP/KR 面；目检字形为简体面，CJK↔Latin 交界无吃空格，断行无 kinsoku 违规。
- 西语讲解层全量精读：重音/¿¡ 齐全（如 ¿Lo sabías?、¿Y tú?、Frío Menor、Pekín、pág.），性数/变位/标点无误；英文讲解残留扫描 the/and/with/week/answer/page/read/choose 全 0 命中；注释词（小寒/冰雪节/年货/返岗、上映/排片/选座/收官、主场/客场/对阵/开幕、祈愿/截止/报告/晒图、满减/返利/实付/百分点）均真实出现在对应版正文；讲解全西语、无他语残留。P7「luego ….»为省略号+句号四点，合西语规范。
- 目录/跨版引用/页码/徽章：P1 目录 2–8 版与各版标题、级别（A2→B1/B1/B2/A2→B2/全部）一致；快讯回指第 5/3/4 版正确；页脚第 N 版／共 8 版逐版正确；本周词「年货」与 P1/P2/P7 一致；P7 金句 8 条逐字出自本期（P6「先看规则，再看数字」见 P6 复盘 Dilo 行），页码标注正确。

## 答案逐题复核（150 题）
题号 1–150 连续无缺重（P1 10/P2–P6 各 18/P7 12/P8 38）；逐题对题面/正文/图表复核，答案键与简析全对。验算：满 200 减 30=15%、满 400 减 60=15%、实付 170/340；返利 5/500=1%、30/2000=1.5%、100/5000=2%、300/10000=3%、1200/30000=4%，4%−1%=3 个百分点；条形图比例与标注一致、来源与计算口径已注。范文实测 133 字（与题面 120–180 字及「modelo de 133 caracteres」一致）。配对题 25–28/43–46/61–64/79–82/97–100 键全对。p8.py compare：core 150 noted / edition 150 noted，CLEAN missing=[] extra=0 keydiff=[]。

## 事实与日期
date -d (Asia/Shanghai) 复核：01-04 Mon、01-05 Tue、01-06 Wed、01-07 Thu、01-08 Fri、01-09 Sat、01-10 Sun、01-14 Thu、01-15 Fri、01-20 Wed、01-22 Fri、01-31 Sun、02-05 Fri、02-06 Sat、02-13 Sat、02-14 Sun，与版面全部星期标注一致。天数验算：元旦假期 3 天、贺岁档 11-27–12-31 共 35 天、京东两段 19+31=50 天、春节假期 02-05–02-13 共 9 天、小寒+10 天=腊八 01-15、再+5 天=大寒 01-20，均合。事实与 trend-zh-cn.md 来源一致（冰雪节第 43 届 01-05 开幕、冰雪大世界第 28 届/125 万平方米/约 40 万立方米/328 元、天猫 01-07–01-31、京东 01-14 20:00–02-13/每满 200 减 30 上限 40000/多买多返五档、01-08 三部新片与导演主演、CBA 01-04 五场及 01-05/01-08 对阵、原神 7.3 上半祈愿 01-05 17:59 截止、听歌报告 12-26 08:00 第十年）；推算项（春运票）逐处标注推算、以 12306 为准；红线无触碰（无中国国内/国际政治）。

## TO-FILL 与承诺
TO-FILL-1..7 字面在版（text.md 8 处含 P6 对 TO-FILL-1 的回指），到期日与 KIT 一致（01-04×5、01-10、01-11），按派单不阻 FINAL，未编数。承诺兑现：冰雪节头条正面报道；读者园地编辑示例+披露、顺延 VOL.12（TO-FILL-7），P8 最佳作文同顺延，下期预告含来信/最佳作文；无编造来信。

## 机械门（独立重跑）
- occlusion_audit.py（selftest 通过）：0 flags。
- boxtitle_check.py：62 titles / 644 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- freeze.py diff --strict-cjk：TOTAL added CJK = 0。
- p8.py compare：CLEAN（见上）。
- pdftotext print/web 逐字节一致，各 50,133 B；pdfinfo 均 8 页 1462.5×2025pt。
- 8 cards 逐版目检：无溢出/重叠/压页脚；7 图图注与图相符、出处 CC0（Wikimedia Commons）齐全（Warren Tobias / Larry Qian / ViajeroExtraviado / Galen Crout / NeONBRAND / Mx. Granger / Tookapic）。

结论：整轮零问题，FINAL。未改任何文件（除本报告）、未发布、未 git。
