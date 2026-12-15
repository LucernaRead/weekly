# NOT FINAL — W52 zh-tw-ja 独立校对 round 2（VOL.9，2026-12-21–27）

独立重校（新派、怀疑视角，只读不改版）：8 cards 目检、日语讲解逐句对繁中核心、150 题 P8 note-set 逐题、ABSTRACT、KIT 实测抽验、全门自跑。上一轮 10 项逐项复核已修：ABSTRACT 香港=クリスマスとその後の日曜（25+27，非 Boxing Day，正文/ABSTRACT 无ボクシング）；text.md 首行 `# Lucerna — 繁体字中国語週刊 VOL.9`；480萬人次=延べ480万回（P1 gloss+答案9）；クリスマスのごちそう；P7 金句 gloss 限定词齐（クリスマス連休/平安夜/冬至・香港，页码 1/2/2/3/1/4/5/6）；冬季平均下限（P2 雨量平年並み～多め+寒波、P6 平年並み～暖かい、答案90 正常～暖かい）；P5 期末范围收回（クリスマス連休と冬休み、清華12月28日帰省为个例）；冬節圓命名分开（湯圓を丸め、紅白を冬節圓と呼ぶ）；Santa 面会イベント无記念撮影；合計約28,000人+HBL 女子予選第2段階・同じく新竹。

## 问题清单（1 类 2 数，均为 KIT 记录过期，版面本身无问题）

1. **KIT JP 节点数过期**：WEEKLY-KIT.md Spec 记「JP sans 819」；实测 8 SVG font-family 计数 Noto Sans CJK JP = 838（TC serif 1369、TC sans 145 与 KIT 一致）。应改 838。
2. **KIT freeze added CJK 过期**：KIT Measurements 记「added CJK 4,227」；自跑 `freeze.py diff --strict-cjk` 实测 TOTAL added CJK = 4,422（added Latin 149 与 KIT 一致，rc 失败为日语讲解层本身、已裁定）。应改 4,422。

两数均为修复轮加长日语 gloss 后未同步的记录数；改 KIT 不影响四 SHA、无需重渲。改后须再一轮确认（或协调员裁定记录修正不触发整轮）。

## 已核无误

- 四 SHA 复算与派单/KIT 一致：text 6b73c435…ff77 54,598B；print a3c6928b…00cc 1,360,123B；web q85 4353acd6…306f 1,111,628B；ABSTRACT 19ab11a4…0b92 480B。双 PDF 8 页 1462.5×2025pt，pdftotext -layout print/web 逐字节一致 95,123B。
- 日语逐句对繁中：无误译/添事实/缩短丢限定。家族要点：香港假期 25 聖誕+27 聖誕後周日；連假=数日続く休み/3日間の連休；NT$/HK$（HK$1,280）无円；合計約28,000（フル9,000/ハーフ19,000）；HBL 男子ベスト8 TO-FILL、女子最終日非决赛、无冠军断言；答案66 大巨蛋初の日本人ソロ歌手；加開=増発、台鉄=台湾鉄路（台鉄）/高鉄=台湾高速鉄道（高鉄）；自由座=座席指定なし；福袋+商品カード并存；故宮博物院；沙丘台港片名俱全；树 22m超；P7 B1 予約・試験語彙双词俱在。
- 繁中冻结：TO-FILL 19 逐页与核心 parity（P2×2 2026-12-21、P3×1 2026-12-27、P4×13〔8×2026-12-20+5×2026-12-27〕、P5×3 2026-12-26）；text.md 首行完整；assets 与 core-zh-tw 逐文件 sha256 相同；TC 节点数与 KIT 一致、SIMP_ONLY_HITS []。
- 150 题逐题：编号 1–150 连续，键与题面/原文/图表逐题对（算术 500+500、10-3、45天、1,280-180、111-82、82+74、111+139、1,800×2、4日、7日、3日均对），配对 a–d 对，P8 note-set 与核心等集。级数 A2 44/B1 74/B2 32、页分布与 MCQ 键 A27/B29/C23 与 KIT 一致。
- ABSTRACT 日语单行、无 ASCII 双引号、480B，事实只取本期（冬至湯圓、台港 25–27 连休、耶誕城27日終了、平安夜満月、臺北マラソン、HBL、WTT、期末、双蛋、列車予約、A2～B2 150問）。
- 机械门自跑：checks.py PASS（金句8条各2x、图表值 exact）；occlusion_audit 0 flags（阳性对照 fired）；boxtitle 49 titles 0 DEFECT/0 OBSERVE/0 marginal；spill_sweep 0 SPILL（179 OBSERVE）；p8 compare CLEAN（core/edition 各150 noted，missing[] extra0 keydiff[]）。
- pdffonts 双层：print NotoSerif/SansCJKtc+NotoSansCJKjp，web LucernaNoto*TC+LucernaNotoSansCJKJP，无 SC 面；页最小字号 print=web=[12.0,11.62,11.62,11.62,11.62,12.75,11.62,9.75]pt 与 KIT 一致。
- 8 cards 逐版目检：无溢出/重叠/压页脚/豆腐/CJK↔Latin 吃空格，图注与图相符、出处在。
- 日期星期 date -d Asia/Taipei：12/20 Sun、21 Mon、22 Tue、24 Thu、25 Fri、26 Sat、27 Sun、31 Thu、1/1 Fri、1/3 Sun，与版面一致。

结论：NOT FINAL，仅 KIT 两实测数过期（JP 819→838、freeze added CJK 4,227→4,422）；版面/日语/答案/ABSTRACT 零问题。
