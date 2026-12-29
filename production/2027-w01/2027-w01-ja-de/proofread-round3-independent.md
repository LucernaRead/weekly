FINAL — 独立校对 round 3（2027-w01 ja-de，VOL.11，刊期 2027-01-04–01-10）：全量零新问题；TO-FILL 7 处按协调员裁定为设计内待填、不阻 FINAL。round2 的 3 处德语问题 + 3 条观察已全部修复并复验。

范围：brief-proofreader、SOP 全文、WEEKLY-KIT、FIX-LOG、round2 报告、trend-ja、w53-promises（ja 条目）；text.md 全文精读（日语核心与 core-ja 逐行 diff 仅讲解层行不同，注释词均真实出现在正文、无中文讲解残留）；150 题答案对题面/原文/图表逐题复算（scratch 副本 dump_reg，配对 P2 c/d/b/a、P3 c/d/a/b、P8 c/d/a/b，○×判断，图表 7+2+1=10、名称 8+2=10，范文 154 字在 150–200 内）；8 张 cards 逐版看图；事实/星期新查；机械门自跑。未改任何文件（本报告除外），未发布，未 git；构建只在 scratch 副本（hidden_files/w01/scratch-proof-ja-de-r3/build），未在版目录跑 run.py。

## round2 修复复验（6/6）

- P4 連覇 Titelserie、挑む sich wagen（卡面 Anm. 行实见）；P6 图表副题 Tag der Feier in den 10 befragten Gemeinden；P8 #36 键 4.000（与简析一致）；P7 Satzmuster: Bitte … bis … .；P8 #48 Tokyo-Turnhalle。核心未动：core-ja text SHA 复算 1848326c…c804 与派单一致，TO-FILL 7 处与 core 逐字相同。

## 四 SHA 复算（与派单/KIT 一致）

- text `2027-w01-ja-de.text.md` 39,144 B `de84ca838c1f689ce06f311e2ff3441cfe620693140c788dfbe7fc96e8a7990c` ✔
- print `Lucerna-VOL11-ja-de.pdf` 748,010 B `18047fb136136327c6bcc7abe3047cc952bf814ec694f15e3034eb6a77b7646c` ✔
- web `Lucerna-VOL11-ja-de.web.pdf` 1,404,395 B `f76bc7083532864cefbcca9ff7c063b560be200db4f657f95a8836901d54dd23` ✔
- ABSTRACT `ABSTRACT.txt` 473 B `410b74bf188fa6cba4bb836dcd2014dfc553f76c2950b3c167c79cdd3996784f` ✔（德语单行、无 ASCII 双引号、含刊名/目标语/A2–B2/150 题/本周主题）

## 机械门（自跑）

- scratch 副本 dump_reg：TOTAL 150（P1 10 / P2–P6 各 18 / P7 12 / P8 38；A2 48 / B1 75 / B2 27；类型分布与 KIT 一致），零 FLOW OVERFLOW / HEAD TOO WIDE 等警告；重跑 8 SVG 与版目录逐字节相同。
- occlusion_audit：selftest OK，0 flags，NEW vs core 0。
- boxtitle_check：35 titles、492 body lines、0 DEFECT、0 OBSERVE。
- spill_sweep：35 boxes、123 candidates、0 SPILL（123 OBSERVE）。
- p8.py compare --total 150：CLEAN，150/150 noted 两边，keydiff [36, 137, 138, 139, 140]（#36 德语千分位 + E 组翻译键，预期）。
- freeze.py diff --strict-cjk：added CJK 共 12 = 7×U+3000（德语家具分隔）+ 節/目/範/囲/齢 各 1（P8 简析引用日语词 節目/範囲/成年年齢），无其他新增汉字/假名，与 KIT 裁定一致；Latin added 411 strings。
- pdftotext：print 与 web 逐字节一致，各 52,536 B（>0）；两 PDF 均 8 页。
- pdffonts print/web：仅 Noto Serif/Sans CJK JP 面 + Newsreader + UnifrakturMaguntia，无 SC 面 ✔。
- ja-core-checks（scratch 副本）：kinsoku 行首 0、8 条金句 PHRASE=1 各一（逐字摘自本期、页码引用 1/2/3/4/5/6/7/2 逐条对上）、TO-FILL=7、VOL.11=10 / VOL.10=0。
- 题号 1–150 连续无缺重；目录（2–8 面）与各版栏目/级别徽章、跨版引用逐项对上；页脚/页码行德语家具一致。

## 事实/日期核验（新查，不信 KIT 自述）

- date -d Asia/Tokyo：2026-12-31 周四，2027-01-02 周六、03 周日、04 周一、05 周二、06 周三、07 周四、08 周五、09 周六、10 周日、11 周一、16 周六、17 周日、23 周六、24 周日——与全报星期标注一致。
- 大発会：JPX 官方发布（2026-11-27）东京 1 月 4 日 8:40–9:00、一般人不可入场、直播 ✔（新查 jpx.co.jp）。
- 春高バレー第 79 回：1 月 4–10 日东京体育馆、男女各 52 共 104 队、8 日无赛、9 日准决赛、10 日决赛 ✔（新查）。
- 其余事实（花園第 106 回 51 队/决赛 1 月 7 日 14 时/桐蔭 3 连霸挑 4 连霸/前回 36–15、高校サッカー第 105 回 48 校/决赛 1 月 11 日 14:05、成人日 1 月第 2 周一=1 月 11 日、对象 2006-04-02–2007-04-01、成年年龄 2022-04-01 降至 18 岁而酒烟仍 20 岁、10 自治体 7/2/1 与名称 8/2/0 合计均为 10 且三处标注样本非全国、七草名单、十日戎 9 宵/10 本/11 残り福、共通テスト 1 月 16–17 日 9:30 开始・情報 2 日目 17–18 时・追试 1 月 23–24 日、ふるさと納税 1 月 10 日必着）与 trend-ja 来源一致，未见编造民调/引语/账号。
- 图片 4 张 CC0（Tokyo Tower Syced / osechi Ocdp / 清水寺 HAGAT hOMSZE / 麦克风 Kelly Sikkema），图注与图相符、未冒充当周实拍，出处齐（assets/CREDITS.md）；8 版逐版看图无溢出/重叠/压页脚，P6 图表条长与 7/2/1 成比例。

## TO-FILL 与承诺

- TO-FILL 共 7 处，与 KIT 清单一致且与 core 逐字相同：P1 大発会股价（1/4 后）、P3 二十歳のつどい现场（1/10–11 后）、P3 紅白结果（12/31 后）、P4 春高男女冠军（1/10 后）、P4 花園冠军（1/7 后）、P4 大学ラグビー冠军（1/10 后）、P4 箱根综合冠军（1/3 后）。按协调员裁定为设计内待填、不阻 FINAL；未编造结果。
- W53 承诺（ja+通用）逐条：仕事始め 1 月 4 日为 P1 头条+P2 特稿+P7 A2 栏 ✔；读者来信无真实来信——P7 编辑示例+德语披露、顺延 VOL.12，未编造 ✔；P8 最佳写作点评同样披露顺延，主题『私の今年の漢字』保留 ✔；VOL.12 预告含成人日・鏡開き 1 月 11 日、高校サッカー决赛 1 月 11 日、共通テスト 1 月 16–17 日、读者来信+第 8 版作文优秀作 ✔。

结论：FINAL（全量零新问题；TO-FILL 7 处按裁定不阻 FINAL，填入时按既有流程处理）。
