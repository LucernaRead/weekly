# NOT FINAL — W52 zh-tw-de 独立校对 round 2（2026-12-14）

独立校对员（新派、怀疑视角），只读，未改任何文件（除本报告）。
已读 SOP 全文（/home/hatch/workspace/weekly-direct/SOP.md）、
brief-proofreader.md、本版 WEEKLY-KIT.md / proofread-round1.md /
SYNC-LOG.md；P1–P8 全文逐行（text.md 与核心逐行 diff + SVG 拉丁层
全抽）、8 张卡逐版目检、150 题与答案键逐题对题面/原文/图表复核、
机械门自跑。

## 问题（7 组，均为德语讲解层；繁中冻结层无问题）

1. **P7 本週金句页码残留英文缩写 (p.) ×8** — text.md 行
   5251/5255/5259/5263/5275/5279/5283/5287：
   `Die Ferien folgen auf die tangyuan. (p. 1)` 等。讲解层已译德语，
   页码缩写仍为英文 p.；德语应为 (S. 1)（同周 ko-de 版即用 (S. 8)）。
   违反 brief「讲解全读者母语、无残留他语讲解」。
   应为：(S. 1)/(S. 2)/(S. 2)/(S. 3)/(S. 1)/(S. 4)/(S. 5)/(S. 6)。

2. **P3/P4/P5 事实框标签 -Datei ×5 误译** — 行 2149
   `Sonnenwende-Datei`、2185 `Lichter-Datei`、2253 `Bühnen-Datei`、
   3078 `Marathon-Datei`、3935 `Prüfungs-Datei`。原框为「冬至小檔」
   等事实小档，核心英文 Solstice file；德语 Datei 指数字文件，
   印刷报纸事实框应为 Fakten / Faktenbox（如本版 P2 已用
   `Fakten der Woche`，P4 用 `Ergebnisse`，同类框译法亦不一致）。
   应为：Sonnenwende-Fakten、Lichter-Fakten、Bühnen-Fakten、
   Marathon-Fakten、Prüfungs-Fakten（或统一 Faktenbox 式）。

3. **P2 你呢？gloss 丢「抽到」** — 行 1350：
   `Welches Geschenk fürchtest du?` 繁中为「交換禮物你最怕抽到
   什麼？」，核心英文 What gift do you dread drawing? 德语只剩
   「你怕哪件礼物」，抽签义丢失。
   应为：`Welches Geschenk fürchtest du zu ziehen?`

4. **P3 圣诞树高缺 hoch（P8 注 32/127 同）** — 行 1567
   `mit einem Baum über 22 Meter.`、行 6296/6576
   `HK-Baum: über 22 Meter.` 繁中「逾22公尺高的戶外聖誕樹」；
   德语 über 22 Meter 无 hoch 不成高度义。
   应为：`mit einem Baum von über 22 Metern Höhe` /
   `HK-Baum: über 22 Meter hoch.`

5. **P4 HBL gloss「八強」误译** — 行 2534–2536：
   `Letzte acht Jungen: [TO-FILL 2026-12-20]. Mädchenverlauf:
   [TO-FILL 2026-12-27].` 繁中「男子組八強名單」「女子組進度」；
   Letzte acht Jungen 字面为「最后八个男孩」（个人），八强是
   八支球队；Mädchenverlauf 亦非德语复合词常式。
   应为：`Die letzten acht Jungenteams: … Verlauf bei den
   Mädchen: …`（TO-FILL 原样保留）。

6. **P7 台港用語 gloss「公眾假期」只译 Feiertag（P8 注 109 同）**
   — 行 4985 `Vier Kontrastwörter: Feiertag, Familienessen, …`、
   行 6530 `109. C — Hongkong sagt Feiertag.` 本栏教学点正是
   香港說公眾假期 vs 台灣說國定假日，核心英文 public holiday；
   只写 Feiertag 把对比词义抹掉，注 109 亦无法对应题干
   「香港怎麼說國定假日？」的答案 C 公眾假期。
   应为：`öffentlicher Feiertag` / `Hongkong sagt öffentlicher
   Feiertag.`

7. **P6/P8「加開班次」德语搭配错误 + P8 注 66 缩写丢义** —
   行 4206 `Der Schnellzug fährt 82 Züge mehr vom 24. bis 28. Dez.`、
   行 6616/6618 `HSR fährt 82 Züge mehr.` / `TRA fährt 139 Züge
   mehr.`；繁中「高鐵加開82班次」，德语应为 setzt … zusätzliche
   Züge ein / fährt 82 zusätzliche Züge。行 6392
   `66. B — Yonezu: erster JP-Soloact im Dome.`；繁中「第一位在
   大巨蛋開個人演唱會的日本個人歌手」，JP 为代码缩写且丢「歌手」。
   应为：`erster japanischer Soloact im Dome`（首次义保留）。

## 通过项（全量核过）

- **四 SHA 复算与派单/KIT 一致**：本版 text 50,591 B
  `de5f3dfab14d7e217f5e7489a0e2582fff390cc70b645cc6a76faf007d4a9646`；
  print 1,144,996 B
  `a5133a32c6bdec999453da8702be2f47917225582a5ce83002fdc2e3e96dd5cf`；
  web 913,132 B
  `2eb6d2637197df0fda7f68b1ccc612200c783e5f05173b4bb48e65ba9f42ae15`；
  ABSTRACT 536 B
  `dfbb8f2e5651e775e25d1c3cddd310b534dc844113b7699728db6514ba123216`。
  核心四 SHA 亦复算一致：text 49,446 B `be28c8dc…04bfd`、print
  1,137,577 B `392ed9bb…a972e`、web 905,689 B `cbd34458…59114`、
  ABSTRACT 465 B `b866c129…9c04`。
- **繁中冻结逐字节**：text.md 与核心逐行 diff，全部差异均为德语
  讲解/家具/徽章/页脚/P8 注；文章、标题、题干、选项、配对、键、
  事实框、范文、预告无一改动。CJK 多重集：新增仅德/語各 9
  （P1 徽章 + 8 页页脚），本版 CJK 字符集 − 核心 = 空集；
  freeze.py diff --strict-cjk rc=1 为已裁定项（added CJK 18 全为
  德/語，added Latin 459 为德语讲解层），无新增目标语文本，
  无简体混入。
- **150 题**：编号 1–150 连续无缺重（P1 1–10、P2 11–28、
  P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、
  P8 113–150），级别徽章与页序正确；逐题对题面/原文/图表复核
  无误（含 500+500=1.000、10−3=7、1.280−180=1.100、
  111−82=29、82+74=156、111+139=250、1.800×2=3.600、
  45 天、28.000 人、69:66、4:3 七局、132 字范文）。
  p8.py compare CLEAN：core/edition 均 150 noted，missing=[]、
  extra=0、keydiff=[]（答案键与核心逐题同）。
- **TO-FILL 19 处原样**：与核心同分布（2026-12-20 ×8、
  2026-12-21 ×2、2026-12-26 ×3、2026-12-27 ×6；P2 ×2、P3 ×1、
  P4 ×13、P5 ×3），字面 `[TO-FILL YYYY-MM-DD]` 逐字节保留。
- **讲解层其余部分**：截止语义正确（T-Cat-Frist 23. Dez. 17 Uhr、
  bis 22. Dez. senden、Christmasland endet am 27. Dez.、
  Besuche bis 4. Dez.、Santa bis 1:30 Uhr）；首次 vs 顺序正确
  （注 66 首次义在、注 142 Tangyuan, Lichter, dann Konzert 顺序
  对）；货币 NT$/HK$ 未误译；与易错诊所纠错一致（冬至 22. Dez.
  Taiwan-Zeit、台灣 Verfassungstag vs 香港 Weihnachten、
  Christmasland endet am 27. Dez.）；德语数字格式
  （28.000、4,8 Mio.、356.738、1.280）正确。图注出处
  Photo: … 为核心保留的授权行，非讲解残留。
- **日期星期** date -d（Asia/Taipei）核：2026-12-20 Sun、
  12-22 Tue、12-24 Thu、12-25 Fri、12-26 Sat、12-27 Sun、
  12-28 Mon、12-31 Thu、2027-01-01 Fri、01-03 Sun，与印刷
  及德语 gloss 一致。
- **几何门自跑**：occlusion_audit 0 flags（阳性对照 fired）；
  boxtitle_check 46 titles、608 body lines、0 DEFECT / 0 OBSERVE /
  0 marginal；spill_sweep 0 SPILL（159 OBSERVE）。8 卡逐版目检：
  无溢出、重叠、压页脚；CJK↔Latin 接合处均有间隙、无墨水重叠/
  负间隙；图片与图注相符、出处齐全。
- **PDF**：print/web 均 8 页、1462.5×2025 pt；pdftotext -layout
  两版逐字节一致（各 107,133 B）。pdffonts 仅 TC 面
  （NotoSerifCJKtc / NotoSansCJKtc、web LucernaNoto*TC）+
  Newsreader/DejaVu/UnifrakturMaguntia，无 SC/JP 面、无错字形。
- **ABSTRACT**：德语单行、536 B、无 ASCII 双引号，含刊名、
  目标语、VOL.9、A2 bis B2、150 Übungen 与本期真实主题，
  事实与正文一致。

## 结论

NOT FINAL：上列 7 组德语讲解层问题须修正后整期重渲染，并按
SOP §8.4 从头再做一轮全量独立校对，零问题方可 FINAL。
本轮只读，未 insert/commit/push。
