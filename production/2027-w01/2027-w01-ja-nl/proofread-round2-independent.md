NOT FINAL — 独立校对 round 2（2027-w01 ja-nl，VOL.11，刊期 2027-01-04–01-10）：全量校对发现 2 处荷兰讲解层问题（见下）；7 处 TO-FILL 按协调员裁定不阻 FINAL，不计入问题数。

范围：brief-proofreader、SOP 全文、WEEKLY-KIT、构建者 proofread-round1、trend-ja、w53-promises（ja+通用）、core-ja round3 独立报告先读；text.md 全文逐版精读 + 8 张 cards 逐版看图；150 题答案键与荷兰简析对题面/原文/图表逐题复核（scratch 副本 dump_reg 登记表，scratch 重建 8 SVG 与版目录逐字节相同）；日期星期 date -d Asia/Tokyo 新查；机械门自跑。未改任何文件（本报告除外），未发布，未做 git 操作；构建重跑只在 scratch 副本（hidden_files/w01/scratch-proof-ja-nl/build），未在版目录跑 run.py。

## 问题清单（2）

1. P2 讲解框：`松の内 Matsu no uchi — 必着 moet aankomen vóór.` 中「松の内」只给罗马字、无荷兰语释义（同框其余词均有释义；核心中文版释为「松之内（正月装饰期）」，ja-de/es/fr/ko 均给本地语释义）。应补释义，如 `松の内 periode van de nieuwjaarsversiering`。证据：content12.py:176、P2 卡面讲解框。
2. P8 答案 #48 简析：`in de Tokyo Gymnasium` 冠词错误——荷兰语 gymnasium 为 het-词，应为 `in het Tokyo Gymnasium`。证据：登记表 #48、P8 卡面答案区、content34.py:216。

## 四 SHA 复算（与派单/KIT 一致）

- text `2027-w01-ja-nl.text.md` 39,229 B `26d26f05603a2f384e16da40655cbabbbeb629cd8f792f3eb246082c21ec5bd3` ✔
- print `Lucerna-VOL11-JA-NL.pdf` `a5c8342f59bec6ef82e1779c2584d6ae33d8bc661df8a6e2f02bfd9ec6234300` ✔
- web `Lucerna-VOL11-JA-NL-web.pdf` `01f74295708a91334d6911c8be9760ae8347cb0a44130b3c1f0a90f82b0cee13` ✔
- ABSTRACT `ABSTRACT.txt` 460 B `61df9e8ee867a2fb787e2fe75f85f04d31408c27f17d095596bbdea10d8444ed` ✔（荷兰语单行、无 ASCII 双引号、含刊名/目标语/A2–B2/150 题与本期主题）
- core-ja text 复算 `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804` ✔ 与派单一致

## 机械门（自跑）

- scratch 重建：TOTAL 150（P1 10 / P2–P6 各18 / P7 12 / P8 38；A2 48 / B1 75 / B2 27），零 FLOW/HEAD 等警告，8 SVG 与版目录逐字节相同。
- freeze diff vs core `--strict-cjk`：added CJK 0，added Latin 398（荷兰讲解层）；日语核心层未新增字。
- p8.py compare：CLEAN，150/150 noted 两侧，keydiff [137,138,139,140] 为荷兰语翻译键，预期内。
- occlusion_audit：selftest OK，0 flags，NEW vs core 0。
- boxtitle_check：35 titles、479 body lines、0 DEFECT、0 OBSERVE。
- spill_sweep：35 boxes、122 candidates、0 SPILL。
- ja-core-checks：8 条金句 PHRASE=1 各一、kinsoku []、TO-FILL=7、VOL.11=10 / VOL.10=0。
- pdftotext print = web 逐字节一致，各 52,643 B（>0）；两 PDF 均 8 页、1462.5×2025 pt。
- pdffonts：print/web 均为 Noto Serif/Sans CJK JP + Newsreader（web 为 Lucerna 改名版），无 SC 面；荷兰语走 Newsreader、日语走 JP 面，CJK↔Latin 交界目检无吃空格。
- 题号 1–150 连续无缺重；目录（2–8 面）、级别徽章、跨版引用、Pagina n van 8 页码逐项对上。

## 文本/答案/事实

- 日语核心层与 core-ja 一致（freeze added CJK 0 + core round3 全量零新问题）；荷兰讲解层全量精读，除上述 2 处外无拼写/语法/残留他语讲解，注释词均真实出现在正文。
- 150 题键值逐题对原文/图表验算全对（含配对 P2 c/d/b/a、P3 c/d/a/b、P8 c/d/a/b；图表 7+2+1=10、名称 8/2/0 合计 10；范文 154 字在 150–200 内）；荷兰简析日期/数字/人名与日语原文一致，除 #48 冠词外无误。
- 日期星期 date -d Asia/Tokyo：2026-12-31 周四、2027-01-02 周六、01-03 周日、01-04 周一至 01-10 周日、01-11 周一、01-16 周六、01-17 周日、01-23 周六、01-24 周日，与全报标注一致；事实与 trend-ja/core 来源一致，未见编造。
- 图片 4 张 CC0（Syced / Ocdp / HAGAT hOMSZE / Kelly Sikkema），图注与图相符、出处齐；8 版逐版看图无溢出/重叠/压页脚。

## TO-FILL 与承诺

- TO-FILL 共 7 处，与 KIT 清单一致（P1 大発会股价、P3 二十歳のつどい现场、P3 紅白结果、P4 春高/花園/大学ラグビー/箱根冠军），按协调员裁定不阻 FINAL。
- W53 承诺（ja+通用）：仕事始め 1月4日为 P1 头条+P2 特稿+P7 A2 栏 ✔；读者来信无真实来信——P7 编辑示例+荷兰语披露、顺延 VOL.12，未编造 ✔；P8 最佳写作同样披露顺延，主题『私の今年の漢字』保留 ✔；VOL.12 预告含成人日・鏡開き 1月11日、高校サッカー决赛 1月11日、共通テスト 1月16–17日、读者来信+作文优秀作 ✔。

结论：NOT FINAL（2 处荷兰讲解层问题，见上）。修复后须整轮全量重校（SOP §8）。
