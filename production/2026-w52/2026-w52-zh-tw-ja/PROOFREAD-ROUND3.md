# FINAL — W52 zh-tw-ja 独立校对 round 3（VOL.9，2026-12-21–27）

独立整轮重校（新派、怀疑视角，只读不改版；不只核 round2 两数）：8 cards 逐张目检、日语讲解逐句对繁中核心、150 题与 P8 答案注、ABSTRACT、KIT 实测全数复测、机械门自跑。零问题。

## 四 SHA 复算（与派单/KIT 一致）

- text `6b73c43503a466823407fbbc3373f79162db7ee1aba80b4ad90415824660ff77` 54,598 B
- print `a3c6928b9d6350a484fbe355f3a0cb7666dccd2ac7bace18acc980f0039000cc` 1,360,123 B
- web q85 `4353acd68dfa49e50c125beab511d709a76a13410cad036d46c99d898515306f` 1,111,628 B
- ABSTRACT `19ab11a41c3ab660979f9fbccd08a4c64d1a5b33def2a57cf31a98c1eaf10b92` 480 B

注：核心 text 实测 `be28c8dc…04bfd` 49,446 B，与版 KIT、核心 KIT、SYNC-LOG 一致；派单所写 `c9f3e04d…` 与磁盘核心不符，属派单记录差异，非版面问题。

## 已核无误

- 8 cards 逐张：徽章/页脚均不在图上（P2/P3/P4/P5/P7/P8 图注在图下、出处在），无框边贴边、无徽章行压图、无溢出/重叠/压页脚/豆腐；VOL.9（刊头/页脚）与 VOL.10（下期预告）均未断行；图注与图相符。
- 繁中冻结：TC-face 节点差分 vs 核心，新增仅家具 run 拆分，移除仅英文徽章/页码行与本周一词英文讲解段；SIMP_ONLY_HITS []，简繁不互译。字形层节点 TC serif 1369 / TC sans 145 / JP sans 838，与 KIT 一致（round2 更正数 838 已落地）；pdffonts print NotoSerif/SansCJKtc+NotoSansCJKjp、web LucernaNoto*TC+LucernaNotoSansCJKJP，无 SC 面。
- freeze diff --strict-cjk rc=1 为日语讲解层本身（已裁定）：added CJK 4,422、added Latin 149，与 KIT 一致（round2 更正数 4,422 已落地）。
- 日语讲解原生、无残留他语讲解、无缩短丢限定：香港假期 12月25日聖誕+27日聖誕後周日（正文/ABSTRACT クリスマスとその後の日曜，无ボクシング）；冬至湯圓/冬節圓命名分开；連假=数日続く休み/3日間の連休；NT$/HK$1,280，无円；故宮博物院；八強=ベスト8（TO-FILL，无冠军断言），HBL 女子予選第2段階・新竹・最終日非決賽；答案66 大巨蛋初の日本人ソロ歌手；加開=増発，台鉄=台湾鉄路（台鉄）、高鉄=台湾高速鉄道（高鉄）；自由座=座席指定なし（无自由席，答案111 同）；聖誕大餐=クリスマスのごちそう；沙丘台港片名俱全（『沙丘：第三部』/『沙丘瀚戰：第三章』）；福袋与商品カード并存；半馬/全馬 フル9,000人・ハーフ19,000人・合計約28,000人；Santa 面会イベント无記念撮影、WinterFest 范围（12月23～27日、平安夜延長至午前1時30分）无误；人次=延べ480万回（12月4日までに，P1 gloss+答案9）；树 22m超；冬季平均下限保留（平年並み～暖かい/多め+寒波）；P7 金句 gloss 限定齐（クリスマス連休/平安夜/冬至・香港，页码 1/2/2/3/1/4/5/6）；And-you あなたは？人称一致。
- TO-FILL 19 处逐页与核心 parity（P2×2、P3×1、P4×13、P5×3）；150 题编号连续，A2 44/B1 74/B2 32、页分布 10/18/18/18/18/18/12/38、MCQ 键 A27/B29/C23 与 KIT 一致（scratch 副本 registry 复算）；p8 compare CLEAN（core/edition 各 150 noted，missing []、extra 0、keydiff []，note-set 等集）。
- 页数 8、1462.5×2025 pt；pdftotext -layout print/web 逐字节一致 95,123 B；页最小字号 print=web=[12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt，与 KIT 一致。
- text.md 首行 `# Lucerna — 繁体字中国語週刊 VOL.9` 完整（刊名/VOL.9/主题）；box 标题齐（boxtitle 49 titles，0 DEFECT/0 OBSERVE/0 marginal）；ABSTRACT 单行日语、无 ASCII 双引号、480 B，事实只取本期。
- 读者角披露完整：編輯範例+未收到真實來信與投稿（最佳作品未收到）+約束はVOL.10へ持ち越し+下期新主题（12月31日跨年夜等）俱在。
- 机械门自跑：checks.py PASS（金句 8 条各 2x、图表值 exact）；occlusion_audit 0 flags（阳性对照 fired）；spill_sweep 0 SPILL（179 OBSERVE）；assets 与核心逐文件 sha256 相同；日期星期 date -d Asia/Taipei 复核（12/20 Sun、21 Mon、22 Tue、24 Thu、25 Fri、26 Sat、27 Sun、31 Thu、1/1 Fri、1/3 Sun）与版面一致。
- KIT 实测数全对（含 round2 两更正数 838 / 4,422）。

结论：FINAL，整轮零问题。
