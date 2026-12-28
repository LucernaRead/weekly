FINAL — 2027-w01-ru-it 独立校对 round 2，整轮零问题（2026-12-28）

# Independent proofread round 2 — 2027-w01-ru-it

对象：俄语核心 + 意大利语讲解层，VOL.11，2027-01-04–01-10。核心 core-ru（FINAL）。
方法：SOP 全文 + brief-proofreader + KIT + round1 + trend-ru + w53-promises（ru 条）先读；
渲染成品完整一轮，未改任何文件（本报告除外）、未发布、未 git；run.py 只在 scratch 副本跑
（hidden_files/w01/scratch-proof-ru-it-r2/，OUT 在副本内）。

## 全文精读
- text.md 922 行逐版精读（俄语拼写/配合/变位/标点/重复词/截断句；意大利语讲解层逐项对正文）。
  注释词均真实见于正文（сочельник/Святки/ярмарка/прокат/колядки/четверть/гадание/валенок/
  рюкзак/подъём/болельщик/ярус/трасса/вступать в силу/запланировано/тариф 等）；
  讲解全意大利语，无 Пояснение/英文讲解残留（俄语仅核心层与双语标题）。
- 意大利语家具/题型/图注/出处/徽章/页脚一致：TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO、
  Pagina N di 8 ×8、SETTIMANALE RUSSO VOL.11 ×8、Nota — 前缀、— PAGINA N —。
- ABSTRACT 意大利语单行、无 ASCII 双引号，主题/级别/150 题齐，星期 giovedì 7 gennaio 正确。
- 承诺兑现（ru）：Рождество 7 Jan、Vologda 闭幕 9 Jan、假期至 10 Jan、11 Jan 返工、
  Старый Новый год 13–14 Jan 预告、滑冰/游戏/«Алиса»征集续登、读者园地编辑示例+意大利语披露、
  无编造来信 — 全部兑现。金句 8 条各 ×2 逐字（check_core BAD 0，gloss fails 0）。

## 150 题逐题复算
- 编号 1–150 连续无缺重（答案区脚本核 150/150 顺序）；分布 10/18/18/18/18/18/12/38，
  A2 41 / B1 84 / B2 25，题型与 KIT 一致。逐题对题面/正文/图表复算，答案全对，无歧义题。
- 算术：28 935 − 27 093 = 1 842（+6,8%）；1 月 15 工作日 + 16 休息 = 31；
  假期 31 Dec–10 Jan = 11 天；范文 81 词（80–100 内）；图表最大值为 МРОТ 2027。
- 目录/跨版引用/页码/级别徽章与各版一致（Стр.2–8、Pagina 引用、金句页号）。

## 事实与星期新查
- date -d（Europe/Moscow）：2026-12-31 Thu、2027-01-04 Mon、01-06 Wed、01-07 Thu Рождество、
  01-08 Fri、01-09 Sat、01-10 Sun、01-11 Mon、01-13 Wed、01-14 Thu — 正文星期全对
  （含 P4 周五 8 Jan、P6 日历 пн–вс、P8 Маша 一周）。
- 新查来源核验：假期 11 天/1 月 15+16（Sport-Express、MK 生产日历）；МРОТ 27 093→28 935
  +6,8%、прожиточный минимум 20 227/22 047/17 395/19 620（Vedomosti、Banki.ru、Radio1）；
  Vologda 新年首都至 9 Jan、9 Jan 12:00 青年 ёлка/19:00 Ваня Дмитриенко 闭幕、 ярмарка
  11:00–21:00（dsbw、Ozon、MK Вологда）。与正文/trend-ru 一致，未发现事实错误。
- TO-FILL 恰 6 处，与 KIT 清单及 core 原文逐字一致、顺序一致、未填
  （P2 交通、P3 票房、P4 比分×3+天气/冰）。

## 8 版看图
- p1–p8 逐版目检：无溢出/重叠/压页脚/出边；图注与图相符（圣瓦西里雪景、Bolotnaya 红亭、
  Bilibin Morozko 1932 P7/P8），出处 CC0/公版保留；P7 下期预告带、P8 答案区完整可读。

## 机械门自重跑（scratch 副本，日志在 scratch-proof-ru-it-r2/）
- run.py（副本）：rc 0，TOTAL 150，0 FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE；8 SVG 与版目录逐字节相同。
- check_core.py：golden 8×2、BAD 0、gloss fails 0、orphan []、same-baseline collisions 0。
- occlusion_audit.py svg：selftest OK（COVER/LINEX/FOOTER/EDGE/TEXTX/BOXTITLE 六类全触发），0 flags。
- boxtitle_check.py：76 titles / 790 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep.py：34 boxes，0 SPILL（本轮计 172 candidates/OBSERVE，KIT 记 173；0 SPILL 结论不变）。
- p8.py compare vs core：CLEAN，missing=[] extra_count=0 uncertain=[] keydiff=[]（150/150）。
- freeze.py baseline（副本构建）：8/8 SVG byte-identical，core SVG 未被改动；
  freeze.py diff core-vs-edition：新增 CJK 仅 U+3000 共 47，新增 Latin 447 = 意大利语讲解层，裁定 PASS。
- pdftotext：print = web 逐字节相同（各 61,617 B，cmp clean）；TO-FILL ×6、Pagina N di 8 ×8。
- pdffonts：print 53 子集、web 58 子集，全部 emb/sub/uni=yes
  （Newsreader/Noto Sans/Noto Serif/UnifrakturMaguntia，CJK SC 仅 U+3000 分隔符）；
  两 PDF 均 8 页 1462.5×2025 pts。

## 四 SHA 复算（与派单/KIT 一致）
- text 2027-w01-ru-it.text.md 67,581 B
  468eafde9aeaf04865c2259fcf16419283d188747879c1ad71879609ae587c82
- print Lucerna-VOL11-ru-it.pdf 566,065 B
  6d549a34b3b4f2cb55d34c4d66d73fa94d92630dab9318242384942d3f8c7308
- web Lucerna-VOL11-ru-it.web.pdf 591,680 B
  b0ad3e1ac62f7d289e484a018a1453b75e11fb46a928cf0bb40e6d1957f66e38
- ABSTRACT.txt 489 B
  c3dc9bf8a463c13d3fdf4778688b5a58e94f4c3c7c53f3176759897f9e3f79bd

问题数：0。verdict FINAL。
