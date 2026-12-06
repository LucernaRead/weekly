# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：法语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：荷兰语（nl）。读者语：法语
（Français）。本版为 nl 核心（`production/2026-w50/core-nl/`，已定稿）的扩散版：荷兰语
正文一字不动（freeze baseline + diff 见 §7），讲解层（题目讲解、词汇注释、语法点、
范文点评、读者园地说明等一切面向读者的解释文字）按读者母语法语原生重写，非机翻、
非核心中文讲解层搬运。构建者自查本，不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif CJK）。刊名 De Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 nl 核心构建代码。刊头副标为「TEXTE EN NÉERLANDAIS　EXPLICATIONS EN FRANÇAIS」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 71 / B2 31。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：Compléter les
  phrases 65 / Choix unique 44 / Associer les mots 8 / Vrai ou faux 7 / Faire des phrases 8 /
  Texte à trous 13 / Traduction 4 / Écriture 1（与核心一致）。范文 100 词（核心实测，
  扩散未动）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 P8 页 395 spans，最小 10.125 pt、中位
  10.350 pt，0 spans < 9.75 pt；SOP §1.1 下限 9.75 pt，通过；低于 11.25 pt 目标，
  按 §1.1 步骤 4 放行并记录；与核心同值 10.125 pt）。
- 输出：print PDF `De-Lucerna-VOL7-nl-fr.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `De-Lucerna-VOL7-nl-fr-web.pdf`（`tools/webpdf.py`，文字层 48,013 字节
  （`pdftotext -raw`），与 print PDF 文字层逐字节一致）；文本导出
  `2026-w50-nl-fr.text.md`（export50.py，50,600 字节）；`ABSTRACT.txt`
  （法语读者版摘要，见 §9）。

## 2. 逐版内容（与核心一致，荷兰语正文）

- P1 头版（A2）：「Maandag hoor je de top 10!」Top 2000 前十周一 12-07 17:00–18:00
  NPO Radio 2 公布；投票截止周一 16:00（每人最少 5 首、最多 35 首）；第 28 届；
  完整榜单周一 12-14；12-25 起全程电视直播（NPO 3 首次）。本周词 «de top 10»。
  数字框、议程、目录、快讯、闪电测验。练习 1–10。
- P2 生活（A2）：「Van Sinterklaas naar Kerstmis: de kerstmarkten zijn open」。
  Sinterklaas 周日 12-06 离境；将临期第三主日周日 12-13；最繁忙圣诞市场周末
  周六 12-12–周日 12-13。练习 11–28。
- P3 文化（A2→B1）：「Licht in de donkerste maand」。Gouda 烛光节周五 12-11，
  第 71 届，仪式 19:00–20:00、亮灯约 19:50；Dickens 节 Deventer 周六 12-12–
  周日 12-13，第 34 届；荷兰 Top 40 第 48 周；DICKENS LEZEN（《圣诞颂歌》1843）。
  练习 29–46。
- P4 体育（B1）：「Een Europese week en speelronde 16」。荷甲第 14 轮全部赛果 +
  积分榜（PSV 32、Twente 30、Ajax 29、AZ 27、Heerenveen 27、Feyenoord 26）；
  欧冠第 5 轮、欧联第 5 轮；第 15 轮预告 + 第 16 轮赛程 12-12–13（Twente–Sparta
  推迟至 2027 年 2 月初）；欧战第 6 轮预告 12-08–10。练习 47–64。
- P5 青年（B1）：「Stemmen, zingen, overleven」。3voor12 年度歌曲节周五 12-04；
  3voor12 Award 2026 授予 Elmer — MAN, OH MAN!；Top 2000 投票；Expeditie Robinson
  第 7 集周日 12-13 20:00（四集后三人出局）。练习 65–82。
- P6 深读（B2）：「Kan het Belastingplan door de Eerste Kamer?」一院 12-07–08
  辩论税收计划、12-15 表决；二院 11-12 以 76–74 通过；一院只能接受或否决；
  VVD 一院党团 11-17 宣布支持；中小企业包无金额（见 2027 春季备忘录）。
  OEFENDATA 图表（100 名年轻人，标注为练习数据）。练习 83–100。
- P7 精讲（A2→B2）：A2 圣诞词汇；B1 完成时；B2 被动态；PAS OP 诊所（4 条）；
  HET WOORD «kaarslicht»；读者园地（编辑部示例信 + 披露，无真实来信，承诺顺延
  VOL.8）；下期预告（VOL.8）。练习 101–112。
- P8 测评＋答案（38 题）：A 完形 8、B 常识 8、C 阅读 4、D 造句 4、E 翻译 4、
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句法语简析；范文
  «Mijn week met de Top 2000 en Gouda bij Kaarslicht» 100 词。

**讲解层（本版特有）**：全部解释文字用法语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
简析与范文点评、读者园地披露。荷兰语正文、标题、引文、金句一字不动。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致）

核心 KIT §2 P7：8 条完整句，逐字取自本期正文（round-1 修正后）。本版未动。

## 4. 趋势 / 事实来源（与核心一致）

- 趋势池：`goals/lucernaread-social-media-operations/hidden_files/w50/trends/nl.md`
  （2026-11-30 调研；全部事实当日 browser.search 核实，无编造民调/引语/赛果）。
- 红线：不碰国际政治；荷兰国内政治可以（P6 税收计划）。
- 日期 / 星期全部用 `date`（Europe/Amsterdam）核实（核心 KIT §4 末列）。
- W49 承诺兑现：前十（P1）、欧战 12-08–10（P4）、读者来信 + 最佳 P8 作文
  （P7，示例 + 披露 + 承诺 VOL.8）、圣诞市场继续（P2/P3）。

## 5. 图片（只用明确 PD/CC0，逐张核许可；与核心一致）

核心 KIT §5：7 张真实照片 + 1 张程序绘图表，共 8 版；全部复用 W43–W49 已核实
PD/CC0 图集（`assets/CREDITS.md` 见核心目录）；每图配荷兰语图说 + 小字出处
（目标语原文，冻结正文）。本版未换图、未动图说。

## 6. TO-FILL（待补填清单，与核心一致，原样保留）

核心 KIT §4 TO-FILL 10 项（建版时 2026-11-30 尚不存在的结果，全部留明确槽位，
正文只写赛程/预告 + 披露句，绝不编造赛果）：Top 2000 前十实榜；荷甲第 15 轮赛果；
Thialf 世界杯赛果；F1 阿布扎比站结果；3voor12 年度歌曲得主；牛津年度词得主；
佛兰德年度词得主；Single Top 100 排名；Twente–Sparta 已修正为推迟（非 12-13）；
Robinson 集数锚定四集（措辞已修正）。填数轮统一更新，见核心 KIT §4 流程。

## 7. 构建命令与门禁输出（2026-12-01）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ De-Lucerna-VOL7-nl-fr-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-nl-fr --core-svg production/2026-w50/2026-w50-nl-fr/svg --out <scratch>/freeze-fr
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-nl/svg --edition-svg production/2026-w50/2026-w50-nl-fr/svg
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-nl/svg/p8-toets.svg --edition-p8 production/2026-w50/2026-w50-nl-fr/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-nl-fr/svg
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-nl-fr
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-nl-fr
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31（`build-fr-fix1.log`，修复后重跑）。
- **P1 修复（构建者自修，boxtitle 门禁检出）**：`content12.py:86` 法语行
  «Voir pages 2–6 pour toutes les dates et heures.» 19pt 超出 DEZE WEEK 奶油框
  右缘 +1.5px（核心中文行余量 −22.0px，属回归），boxtitle 报 1 DEFECT。修为
  «Voir pages 2–6 pour les dates et heures.»（删 toutes，义不变），重跑 run.py +
  boxtitle + freeze baseline + occlusion + spill + p8 全部复绿（见下）。es 版同位置
  同类缺陷 +24.5px，同法修（删 todas）；it 版同位置行未超，en 版未超。
- `render.py` + `webpdf.py`：print PDF 11,378,670 字节；web PDF 1,630,990 字节，
  文字层 48,923 字节。渲染锁 `render-one.sh`（noclobber 原子取锁、释放前验 token）：
  14:01:39 开始等锁，14:09:45 取锁成功（取锁时可用内存 899 MB ≥ 500 MB，
  磁盘 51G 可用），14:14:20 完成释放，rc=0（释放已验本人 marker，en 轮的 `$1`
  bug 已修，见 en 版 KIT §7）。
- **P8 fix1 重渲染（2026-12-05，见 `FIX1-LOG.md`）**：只改 `content8.py:73` 一处拼写
  （`ceremonie` → `cérémonie`，第 139 条法语简析）；`claim_and_render_fix1b.sh`
  5 秒紧轮询取锁，13:31:41Z 取锁（可用内存 1,863 MB ≥ 500 MB 门），`render.py`
  rc=0（13:32:17Z）+ `webpdf.py` rc=0（13:32:40Z），13:32:40Z 释放。print PDF
  11,378,672 字节（SHA `284eea70…`）、web PDF 1,630,996 字节（SHA `0d96da9f…`）、
  文字层 48,925 字节（SHA `e8f7e9a1…`）；`.text.md` 重导出逐字节相同
  （`bef43738…`，50,558 字节）。门禁复跑全绿（`*-fix1b.log`，见 FIX1-LOG.md §6）：
  freeze baseline 8/8、freeze diff rc=0、p8 CLEAN、occlusion 0、boxtitle 0 DEFECT、
  spill 0 SPILL。观察：keydiff 新增 45（核心在 round1 后改了 Q45 答案键，本版未
  同步；compare 仍 CLEAN，是否跟进由协调员定，见 FIX1-LOG.md §7）。
- `freeze.py baseline`：**8/8 OK**（重跑构建与 shipped SVG sha256 全等；shipped core
  SVG 前后哈希不变，`freeze-baseline-fr-fix1.log`）。2026-12-05 fix1b 复跑亦 8/8 OK，
  p8 哈希 `5a1aa581…`（`freeze-baseline-fix1b.log`）。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 445 条（读者语讲解＋
  答案注释，预期内）；新增 CJK 字符 16 个，全部为 U+3000 全角空格分隔符（每版 2 个，
  与 de-en 前例同类）；荷兰语正文冻结（diff 移除串均为核心中文讲解层）。
- `p8.py compare`：**CLEAN**（core 150 noted、edition 150 noted；missing=[]、
  extra_count=0、keydiff=[137, 138]——E 翻译题 137/138 的答案键按读者语重定向，
  属翻译题正当重定向，工具列为 informational，非失败）。2026-12-05 fix1b 复跑
  仍 CLEAN，keydiff=[45, 137, 138]：新增 45 系核心在 round1 后改了 Q45 答案键
  （核心现印 6，本版印 5），本版未同步，见 FIX1-LOG.md §7。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- `boxtitle_check.py`：19 titles、258 body lines、**0 DEFECT**、0 OBSERVE（修复后）。
- `spill_sweep.py`：27 boxes、51 candidates、**0 SPILL**、51 OBSERVE。
- print/web PDF `pdftotext` 字节一致（48,925 字节），文字层 SHA 相同
  （e8f7e9a1b9c3be24fb1c5ea0a47ae4d49ff26a8b4fc68516c16b75a08a4d8fd7）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测，见 §1；≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`export50.py fr`（SVG 导出）50,558 字节；练习覆盖 150/150
  （ex lines 142 + match items 8）；gloss 6、golden 8。2026-12-05 fix1b 重导出逐字节
  相同（SHA `bef43738…`）。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：上一任 nl-fanout-A 已建好 4 版源码（scaffold50.py + transform50.py，
  `tables_fr50.py` 等），本轮接续员未重做已核实工作：复跑 run.py 四版全绿
  （TOTAL 150、0 溢出），复用 8 SVG，只续做门禁 + 渲染 + 导出 + KIT；
  另修 P1 法语行一处（见 §7）。
- 渲染：fr 14:09:45–14:14:20，串行取锁，rc=0。
- 8 卡目检：P1–P8 接触片（`qc-fr-sheet1.png`、`qc-fr-sheet2.png`）逐版看过：
  刊头、栏目条、议程框、目录、练习区、图片、页脚均齐全，无溢出、无重叠、无压页脚、
  无缺图；P1 修复行已收入框内；与 occlusion 0 flags + boxtitle 0 DEFECT +
  spill 0 SPILL 一致。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。
- **P8 fix1（2026-12-05，见 `FIX1-LOG.md`）**：修 round1 唯一问题（P8 第 139 条
  `ceremonie` → `cérémonie`，`content8.py:73` 一处）；重渲染 print/web PDF +
  重导出 `.text.md`（逐字节复现）；门禁复跑全绿（freeze baseline 8/8、freeze diff
  rc=0、p8 CLEAN、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、文字层逐字节一致）；
  五层核实 `place de cérémonie` 各 1 处、`place de ceremonie` 0 命中。未做 round 2
  全量校对（下一波的活）；未 commit、未 push。

## 9. 最终文件（2026-12-05 17:45 同步重渲染后实测值；旧值见 §7）

- `De-Lucerna-VOL7-nl-fr.pdf`（print）：11,378,732 字节，SHA-256 d51814f8454da389ec0b323e92f68e2fecf7c247edc3019d800ec5ec6b7a5902
- `De-Lucerna-VOL7-nl-fr-web.pdf`（web）：1,631,062 字节，SHA-256 020a6b0cccc0e8735e5b8b0da106791adbdc51cdf3a1d0664175b33659167a26
- `2026-w50-nl-fr.text.md`：50,600 字节，SHA-256 0929a1cfeba94c7da98e836e0267cad58f2c901d0eeaf768a75b05923bc8b59f
- `ABSTRACT.txt`：一行，法语读者版摘要，无 ASCII 双引号，SHA-256 cd8a3b9b8401b94e3a27048aae1cc68c3bd49ddbe3c2714b1c55b50f870378a2。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,080,959；p2-leven.png 863,013；
  p3-cultuur.png 960,773；p4-sport.png 1,031,314；p5-jongeren.png 942,004；
  p6-verdieping.png 785,919；p7-taal.png 1,122,995；p8-toets.png 1,210,201。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: ed2869e046274ee5184fc98312be59b36501b943d3c947f1712b814d3f20a535
- p2-leven.svg: dd4680581406b26b9bd50e05ca76688d86f066c8c0fe948a8f96158fafb72061
- p3-cultuur.svg: e4ca29af56ecb9ee0e8adf4de03d36b07805b30c1c748b8ec8ec53b4678f3653
- p4-sport.svg: ae53205587a7fda54fa4c96c6651cc2d45f4c37d0bd33b7a12a93e7b8c325aac
- p5-jongeren.svg: 28355b607f009dc43af70788c97bcfa6836701e2f665f6b0bafdf56afb03951b
- p6-verdieping.svg: b21a88977ddc91d63d99a80776389d8e258b65983f89a54a162791188d844118
- p7-taal.svg: 932a0c5b06d49eee8ab26a3d915b93c09faa18160d572c28673c652d360a6a12
- p8-toets.svg: 6f3203cdbc8bec38475c921c4f0bb224a74e8240e9cda9d5732c6a147f3f3027
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-nl-fr/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fanout-A/`
  （`render-fr.log`、`freeze-baseline-fr-fix1.log`、`freeze-diff-fr-fix1.log`、
  `p8-compare-fr-fix1.log`、`occlusion-fr-fix1.log`、`boxtitle-fr-fix1.log`、
  `spill-fr-fix1.log`、`qc-fr-sheet1.png`、`qc-fr-sheet2.png`）。P8 fix1 门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fr-fix1/`
  （`*-fix1b.log`：freeze-baseline/diff、p8-compare、occlusion、boxtitle、spill、
  export、render、webpdf、claim_and_render；另有上一任 01:29–01:56Z 的 `*-fix1.log`）。
  本次同步日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-sync-a/`
  （`SYNC-LOG.md`、`sync-all.log`、`*-sync-fr.log`、`print-sync-fr.txt`、
  `textdiff-sync-fr.txt`）。

## 10. SYNC — core-nl build 13 同步（2026-12-05，见 SYNC-LOG.md）

- 同步内容：Q36 唯一改动（题干 "Rond 19:50 uur ___ wij samen (aftellen)."
  → "Rond 19:50 uur tellen wij samen ___ (aftellen)."，键 "tellen af" → "af"，
  gloss 不变）+ F1/F2/F3 三项（本版此前仍为 build 11 旧写法，本轮一并同步至
  build 12/13：F1 PSV 主场 4–0 "PSV won met 4–0 van Go Ahead Eagles" ×4 处，
  法语译文 "à l'extérieur" → "à domicile"；F2 Top 40 第 48 周官方榜
  Babydoll #1、Flower In A Hurricane #7（+10）、Last Christmas 与 Mariah Carey
  不在榜 ×5 处，Q45 键 5 → 6、法语简析改为 "L'écart entre la 7e et la 1re
  place est de 6 places"；F3 3voor12 现在时 ×1 处）。Q124 干扰项 21/26 保留，
  键 B 不动。round 2 的 10 处问题至此全部关闭。
- 版内层修复保留：P8 第 139 条法语简析 `cérémonie`（fix1，`content8.py:73`）
  未动；五层核实 "place de cérémonie" 各 1 处、"place de ceremonie" 0 处。
- `.text.md` diff vs 同步前：仅 11 行（138、168、175、181、187、223、235、359、
  364、402、441），无其他改动。
- 重渲染：渲染锁 `nl-sync-a-fr-20261205T173549Z-pid24811`（5 秒紧轮询 79 轮，
  17:42:20Z 取锁，可用内存 698 MB ≥ 500 MB），`render.py` rc=0 + `webpdf.py`
  rc=0，17:44:41Z 释放（两处锁均验 token 后释放）。print/web 文字层
  `pdftotext -raw` 各 48,013 字节、逐字节一致（SHA
  7cc79a1ccb69078f95ffb946f3bc1afc5f8f554ce53626542a9bd13a7ff18733；`-layout`
  各 108,645 字节、一致）。P8 最小字号 10.125 pt（395 spans，0 < 9.75 pt）。
- 门禁全绿：freeze baseline 8/8、freeze diff +445 拉丁串/+16 CJK（全 U+3000，
  回到 fix1 前的 445——Q45 同步后核心侧差异消除）、p8 CLEAN 150/150
  keydiff=[137, 138]（翻译键重定向；此前 [45, 137, 138] 中的 45 已消除）、
  occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL（51 candidates）。
- 五层核实：新 Q36 题干在源码/SVG/print/web/`.text.md` 各 1 处，旧题干 0 处；
  P8 答案 36 印 "36. af —"；Q45 键现印 "45. 6 —"。
- 仍未定稿：同步改动后须做 round 3 全量重校（另派），方可定稿。
