NOT FINAL — 独立校对 round 2（2027-w01 ja-de，VOL.11，刊期 2027-01-04–01-10）：德语讲解层 3 处问题（见下）+ 7 处 TO-FILL 按设计待填；其余全量零问题。修复 + TO-FILL 填入后须整轮重校（SOP §8）。

范围：brief-proofreader、SOP 全文、WEEKLY-KIT、构建者 proofread-round1、trend-ja、w53-promises（ja+通用）、core-ja round3 先读；text.md 全文精读（日语核心+德语层逐项对照，注释词均真实出现在正文、无中文讲解残留）；150 题答案对题面/原文/图表逐题复算（scratch 副本 dump_reg 登记表，含配对 P2 c/d/b/a、P3 c/d/a/b、P8 c/d/a/b，○×判断，图表 7+2+1=10、8+2=10，范文 154 字在 150–200 内）；8 张 cards 逐版看图；事实/星期新查；机械门自跑。未改任何文件（本报告除外），未发布，未 git；构建只在 scratch 副本（hidden_files/w01/scratch-proof-ja-de/build，OUT 为副本内 svg/），未在版目录跑 run.py。

## 问题清单（3）

1. P4 注释框 `挑む Ziel`（content34.py:154，卡面 Anm. 行）：误译。挑む＝挑战/尝试（核心中文注释「挑战」），德语 Ziel 是名词「目标」，词性与义项皆错，读者会学错。应为动词形式，如 `挑む sich an etwas wagen` / `herausfordern`（按版面长度取舍）。
2. P4 同框 `連覇 Serie`：不完整/误导。連覇＝连冠（核心「连冠」），Serie 仅「系列」，不含「连续夺冠」义；且与 P8 #57 简析 `Titelserie = Siege in Folge` 自相不一致。应为 `連覇 Titelserie`（与 #57 统一）。
3. P6 图表德语副题 `Feiertag der 10 befragten Gemeinden`（对应日语「調べた10自治体の式典の日」）：误译。式典の日＝式典举办日，Feiertag＝法定假日；1月10日并非假日，此副题会让读者误以为 10 自治体的假日分布。应为 `Tag der Feier in den 10 befragten Gemeinden` 一类。

## 观察（不阻断，供协调员裁定）

- P8 #36 印刷键 `4,000`：德语千分位应为 `4.000`（其简析已写 `Kyoto: 4.000 Personen`，键与简析不一致；日语正文 `4,000人` 为冻结核心，不在此列）。
- P7 句型框 `Satzmuster: Bitte … vor … .` 对应『〜までに〜てください』：までに 为「不迟于（含当日）」，vor 易读成「在……之前（不含）」；可考虑 `Bitte … bis …`。
- P8 #48 简析 `Harukō in der Tokyo Gymnasium-Halle`：英文 Gymnasium 混入德语句（且德语 Gymnasium 指中学）；可改为 `in der Tokyo-Turnhalle` 或保留专名加注。

## 四 SHA 复算（与派单/KIT 一致）

- text `2027-w01-ja-de.text.md` 39,133 B `d92ca6373d9f6f9e20ede3903c232dcd72ce74e2cd680257ec4683bb3282c47b` ✔
- print `Lucerna-VOL11-ja-de.pdf` 747,905 B `457666b684d86d70bad1b6963d9d96e54a3c2a0a6f6099b096246925795a558a` ✔
- web `Lucerna-VOL11-ja-de.web.pdf` 1,404,292 B `ab8ea0fb591b8f4b12de6b765a345e28f9ebc83ec8621de19875e5859817009f` ✔
- ABSTRACT `ABSTRACT.txt` 473 B `410b74bf188fa6cba4bb836dcd2014dfc553f76c2950b3c167c79cdd3996784f` ✔（德语单行、无 ASCII 双引号、含刊名/目标语/A2–B2/150题/本周主题）

## 机械门（自跑，scratch 副本改 OUT）

- scratch 副本 dump_reg/run：TOTAL 150（P1 10 / P2–P6 各18 / P7 12 / P8 38；A2 48 / B1 75 / B2 27；类型分布与 KIT 一致），零 FLOW OVERFLOW / HEAD TOO WIDE 等警告；重跑 8 SVG 与版目录逐字节相同。
- occlusion_audit：selftest OK，0 flags，NEW vs core 0。
- boxtitle_check：35 titles、491 body lines、0 DEFECT、0 OBSERVE。
- spill_sweep：35 boxes、127 candidates、0 SPILL（127 OBSERVE）。
- p8.py compare --total 150：CLEAN，150/150 noted 两边，keydiff [137,138,139,140]（E 组翻译键，预期）。
- freeze.py diff --strict-cjk：added CJK 共 12 = 7×U+3000（德语家具分隔）+ 節/目/範/囲/齢 各1（P8 简析引用日语词 節目/範囲/成年年齢），无其他新增汉字/假名，与 KIT 一致；Latin added 411 strings。
- pdftotext：print 与 web 逐字节一致，各 52,529 B（>0）；两 PDF 均 8 页。
- pdffonts print/web：仅 Noto Serif/Sans CJK JP 面 + Newsreader + UnifrakturMaguntia，无 SC 面 ✔。
- ja-core-checks（scratch 副本）：kinsoku 行首 0、8 条金句 PHRASE=1 各一（逐字摘自本期、页码引用 1/2/3/4/5/6/7/2 逐条对上）、TO-FILL=7、VOL.11=10 / VOL.10=0。
- 题号 1–150 连续无缺重；目录（2–8面）与各版栏目/级别徽章、跨版引用逐项对上；页脚/页码行德语家具一致。

## 事实/日期核验（新查，不信 KIT 自述）

- date -d Asia/Tokyo：2026-12-31 周四，2027-01-02 周六、03 周日、04 周一、05 周二、06 周三、07 周四、08 周五、09 周六、10 周日、11 周一、16 周六、17 周日、23 周六、24 周日——与全报星期标注一致。
- 大発会：JPX 官方发布（2026-11-27）东京 1月4日 8:40–9:00、一般人不可入场、直播 ✔（新查 jpx.co.jp）。
- 春高バレー第79回：1月4–10日东京体育馆、男女各52共104队、8日无赛、9日准决赛、10日决赛 ✔（新查）。
- 其余事实（花園第106回51队/决赛1月7日14时/桐蔭3连霸挑4连霸/前回36–15、高校サッカー第105回48校/决赛1月11日14:05、成人日1月第2周一=1月11日、对象 2006-04-02–2007-04-01、成年年龄2022-04-01降至18岁而酒烟仍20岁、10自治体 7/2/1 与名称 8/2/0 合计均为10且三处标注样本非全国、七草名单、十日戎 9宵/10本/11残り福、共通テスト1月16–17日9:30开始・情報2日目17–18时・追试1月23–24日、ふるさと納税1月10日必着）与 trend-ja 来源及 core round3 核验一致，未见编造民调/引语/账号。
- 图片 4 张 CC0（Tokyo Tower Syced / osechi Ocdp / 清水寺 HAGAT hOMSZE / 麦克风 Kelly Sikkema），图注与图相符、未冒充当周实拍，出处齐（assets/CREDITS.md）；8 版逐版看图无溢出/重叠/压页脚，P6 图表条长与 7/2/1 成比例。

## TO-FILL 与承诺

- TO-FILL 共 7 处，与 KIT 清单一致且与 core 逐字节相同（diff 验证）：P1 大発会股价（1/4后）、P3 二十歳のつどい现场（1/10–11后）、P3 紅白结果（12/31后）、P4 春高男女冠军（1/10后）、P4 花園冠军（1/7后）、P4 大学ラグビー冠军（1/10后）、P4 箱根综合冠军（1/3后）。按设计待填、未编造结果；填前不得 FINAL。
- W53 承诺（ja+通用）逐条：仕事始め1月4日为 P1 头条+P2 特稿+P7 A2 栏 ✔；读者来信无真实来信——P7 编辑示例+德语披露、顺延 VOL.12，未编造 ✔；P8 最佳写作点评同样披露顺延，主题『私の今年の漢字』保留 ✔；VOL.12 预告含成人日・鏡開き1月11日、高校サッカー决赛1月11日、共通テスト1月16–17日、读者来信+第8版作文优秀作 ✔。

结论：NOT FINAL（德语层 3 处问题 + 7 处 TO-FILL 按设计待填；其余全量零问题）。修复 3 处并填 TO-FILL 后，须整轮全量重校（SOP §8）再定稿。
