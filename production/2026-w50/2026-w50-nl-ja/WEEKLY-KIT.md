# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：日语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：荷兰语（nl）。读者语：日语
（日本語）。本版为 nl 核心（`production/2026-w50/core-nl/`，已定稿，build 12）的扩散版：
荷兰语正文一字不动（freeze baseline + diff 见 §7），讲解层（题目讲解、词汇注释、语法点、
范文点评、读者园地说明等一切面向读者的解释文字）按读者母语日语原生重写，非机翻、
非核心中文讲解层搬运。构建者自查本，不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif CJK）。刊名 De Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 nl 核心构建代码。页脚为「オランダ語　解説は日本語」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 71 / B2 31。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：文を完成させる
  65 / 選択問題 44 / 対応付け 8 / 正誤問題 7 / 文を作る 8 / 空所補充 13 / 翻訳 4 / 作文 1
  （与核心一致）。范文 100 词（核心实测，扩散未动）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 P8 页 870 spans，最小 10.125 pt、中位
  10.125 pt，0 spans < 9.75 pt；SOP §1.1 下限 9.75 pt，通过；低于 11.25 pt 目标，
  按 §1.1 步骤 4 放行并记录；与核心同值 10.125 pt）。
- 输出：print PDF `De-Lucerna-VOL7-nl-ja.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `De-Lucerna-VOL7-nl-ja-web.pdf`（`tools/webpdf.py`，文字层 50,174 字节，
  与 print PDF 文字层逐字节一致）；文本导出 `2026-w50-nl-ja.text.md`（exportB.py，
  51,146 字节，含 P8 全部答案）；`ABSTRACT.txt`（日语读者版摘要，见 §9）。

## 2. 逐版内容（与核心一致，荷兰语正文）

- P1 头版（A2）：「Maandag hoor je de top 10!」Top 2000 前十周一 12-07 17:00–18:00
  NPO Radio 2 公布；投票截止周一 16:00（每人最少 5 首、最多 35 首）；第 28 届；
  完整榜单周一 12-14；12-25 起全程电视直播（NPO 3 首次）。本周词 «de top 10»。
  数字框、议程（MA 7 前十 17:00；DI 8 一院税法；WO 9 PSV–Atlético 21:00；
  VR 11 Gouda 烛光 19:50；ZA 12 Dickens 节 Deventer）、目录、快讯、闪电测验。
  练习 1–10。
- P2 生活（A2）：「Van Sinterklaas naar Kerstmis: de kerstmarkten zijn open」。
  Sinterklaas 周日 12-06 离境；将临期第三主日周日 12-13；最繁忙圣诞市场周末
  周六 12-12–周日 12-13（Haarlem、Dordrecht、Leiden、Groningen、Utrecht、Zeist；
  Valkenburg 洞穴市场、阿姆斯特丹灯光节、冬季 Efteling 已开）。练习 11–28。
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
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句日语简析；范文
  «Mijn week met de Top 2000 en Gouda bij Kaarslicht» 100 词。

**讲解层（本版特有）**：全部解释文字用日语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
简析与范文点评、读者园地披露。荷兰语正文、标题、引文、金句一字不动。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致）

核心 KIT §2 P7：8 条完整句，逐字取自本期正文（round-1 修正后）。本版未动。
其中第 5 条为 core-nl fix1 修正后句：「PSV won met 4–0 van Go Ahead Eagles
en staat bovenaan met 32 punten」（日语简析：PSVはホームでゴー・アヘッド・
イーグルスに4–0で勝ち、32ポイントで首位。4ページ）。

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
源码中 TO-FILL 注释保留 1 处（content34.py:127，与核心一致）。

## 7. 构建命令与门禁输出（2026-12-02；nl-fanout-B，gates-ja-B2.log / gates-ja-B2-post.log）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ De-Lucerna-VOL7-nl-ja-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/core-nl --core-svg production/2026-w50/core-nl/svg --out <scratch>/freeze-core-B2
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-nl-ja --core-svg production/2026-w50/2026-w50-nl-ja/svg --out <scratch>/freeze-ja-B2
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-nl/svg --edition-svg production/2026-w50/2026-w50-nl-ja/svg --json <scratch>/freeze-diff-ja-B2.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/core-nl/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-nl-ja/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-nl/svg/p8-toets.svg --edition-p8 production/2026-w50/2026-w50-nl-ja/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-nl-ja/svg
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-nl-ja
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-nl-ja
```

- 核心核验（建版前）：core-nl build 12 三产物 SHA 与简报逐字一致（print
  `b8298817…`、web `21c49f2c…`、.text.md `2926c69d…`）；fix1 三句在核心源码与核心
  SVG 均在位（content34.py:116 PSV 4–0、content34.py:21 Top 40 第 48 周官方榜、
  content56.py:17 3voor12 现在时）。
- 源码重建：本版源码由上一任用 apply_ja.py 从 fix1 后核心重跑（299 替换、残留汉字
  0、TO-FILL 1）；fix1 三句全在位（本轮 grep 复核：`0–4 bij Go Ahead` /
  `was het 3voor12` / `speelden live` / `客场` / `アウェー` 全版 0 残留；金句
  gloss 与 P8 答案均为主场写法「ホーム」）。verify_apply.py 裁定：ja 3 处残留汉字
  为误报——tr_ja.json（11-30）过期，内含错误的「アウェー」译法，apply_ja.py
  （12-02 04:19 重生成）所载「ホーム」与当前核心中文「主场」一致；日语本身含汉字，
  零汉字检查不适用于日语版。
- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31；P7 col3 ends 1898.5（读者园地板底
  在金句分隔线 1937 之前 38.5 px）；P8-keys flow 止于 y=2521（底边 2560）。
- `render.py` + `webpdf.py`（2026-12-02 15:38:35–15:40:52，锁
  nl-ja-render2-2026-12-02T1036Z-pid6267；此前 13:07–13:52 三轮等锁均超时未取到，
  本轮 15:36:32 锁空时原子取得，取锁时可用内存 1659 MB ≥ 500 MB，磁盘 43G 可用，
  rc=0；锁已按规程释放，验过 owner.txt 仍是本 token）：print PDF 16,500,868 字节；
  web PDF 2,019,427 字节，文字层 50,174 字节。
- `freeze.py baseline`（本版）：**8/8 OK**（重跑本版构建与 shipped 本版 SVG 全等）。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 100 条（读者语讲解＋
  答案注释，预期内；`--strict-latin` 只适用于同 slug 前后对比，绝不用于此）；
  新增 CJK 字符 3190 个（日语读者讲解层假名/汉字，de-ja 前例同类裁定：读者语讲解层，
  非冻结荷兰语正文新增）；
  荷兰语正文冻结（fix1 三句在 added/removed 整串中均未出现——核心 SVG 已含 fix1；
  唯一 fix1 相关差分为 P8 138 题答案注释由中文译为日语，预期内）。
- `p8.py extract`：核心 150/150、本版 150/150；`compare`：**CLEAN**（missing=[]、
  extra_count=0、keydiff=[137, 138]——E 翻译题 137/138 的答案键按读者语重定向，
  属翻译题正当重定向，工具列为 informational，非失败；与 nl-de/nl-pt/nl-ru 同值）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- `boxtitle_check.py`：25 titles、364 body lines、**0 DEFECT**、0 OBSERVE。
- `spill_sweep.py`：27 boxes、69 candidates、**0 SPILL**、69 OBSERVE。
- print/web PDF `pdftotext` 逐字节一致（50,174 字节，SHA
  bf41031ec9781c8cb640bb4747cbbf68d1e69c1ce4f3742bf93ebba3d5bb212c）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测，见 §1；≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`exportB.py ja`（导出前记录 SVG 哈希、导出后逐个复核全等，未覆写）；
  51,146 字节，41,045 字符，461 行；练习覆盖 150/150（ex lines 142 + match items 8）；
  gloss 5、golden 8；P8 全部答案在场（113–150，范文 100 词）。
- 注：门禁 B 相脚本写 gates-ja-B2-post.log 时一度报 Disk quota exceeded（15:41Z
  瞬时配额峰值，df 当时 107G/150G；约 20 秒后写盘恢复，属 11-18 前例同类瞬时峰值；
  门禁 B 相输出已逐字存入本任 scratch 目录 gates-ja-B2-post.log，脚本 RC=0）。

## 8. 自校记录（构建者自查，SOP §8）

- **P7 版式修正（上一任，源码注释在位）**：日语译文长于中文，P7 col3 栏
  （PAS OP + HET WOORD + 读者园地）溢出金句区（2074.0），已缩短 dt_zh/例文/gloss/
  诊所注释，P7 col3 ends 1898.5；P8 未改行距（lh 仍 1.16），P8-keys 止于 y=2521。
  门禁复核：occlusion 0、p8 CLEAN、P8 字号通过。
- 8 卡目检：P1–P8 接触片（`qc-ja-sheet1.png`、`qc-ja-sheet2.png`）逐版看过：
  刊头、栏目条、议程框、目录、练习区、图片、页脚均齐全，无溢出、无重叠、无压页脚、
  无缺图；与 occlusion 0 flags + boxtitle 0 DEFECT + spill 0 SPILL 一致。
  另裁 P7/P8 底部全分辨率图（`qc-ja-p7-taal-bottom.png`、
  `qc-ja-p8-toets-bottom.png`）逐行看过：P7 金句 8 条全在场（含 fix1 的 PSV 4–0
  句及日语简析），VOLGENDE WEEK 框完整；P8 答案 150 条止于留白，页脚干净。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动。

## 9. 最终文件（2026-12-02 15:43 渲染后实测值）

- `De-Lucerna-VOL7-nl-ja.pdf`（print）：16,500,868 字节，SHA-256 bf53f742b239bc2bf20229403e52bae80ffea3c1de9afe9f14687d1fd0292975
- `De-Lucerna-VOL7-nl-ja-web.pdf`（web）：2,019,427 字节，SHA-256 7cc250a67dd19b4e1fb363b11c2588cca3fecb8fc42581a74ea459958566369f
- `2026-w50-nl-ja.text.md`：51,146 字节，SHA-256 1babfac2d2780772525e6e1426ce6faf12091937fa330b90b802343a7bc5a726
- `ABSTRACT.txt`：一行，日语读者版摘要，无 ASCII 双引号。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,099,501；p2-leven.png 914,605；
  p3-cultuur.png 1,009,848；p4-sport.png 1,094,265；p5-jongeren.png 994,987；
  p6-verdieping.png 826,692；p7-taal.png 1,221,019；p8-toets.png 1,375,860。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: 2986329b9f2c8d9c9f7153a5e88572f93eff397a0382e6e495b2850bd2f14752
- p2-leven.svg: 7c381d3383705fb2d6db98fedd3272b20556d495c7ea90d565d094166c673652
- p3-cultuur.svg: c1d17c62153f280a1b88b8150acc12e6f9c8696982aeb121fcb9162dcce31090
- p4-sport.svg: fa30811f2d33ce162cb6f37dc1bad85b6def0391f8953489050c94fa286ff05a
- p5-jongeren.svg: c32b9f301f1c138ffc00487688abcb909ddc41fbcc542789b4390fdf7c104fa1
- p6-verdieping.svg: eaab774216cea0cf15c9fac10222410ef05b0bdfed1ac5ef8abb4b2c19f54d03
- p7-taal.svg: af395c76d4ec12e5d53afec663bec77d4eafd55f40304011a25cba847214c2ba
- p8-toets.svg: e0f16fad88ca8ac61155e10132b3e30066570a0caa6ce7bb7d25e0c632d74e3f
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-nl-ja/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fanout-B/`
  （`render-ja.log`、`gates-ja-B2.log`、`freeze-diff-ja-B2.json`、
  `p8-compare-ja-B2.json`、`occlusion-ja-B2.json`）与本任
  `scratch-nl-ja-render2/`（`render-ja.log`、`render-ja.log.render-py`、
  `render-ja.log.webpdf`、`gates-ja-B2-post.log`、`export-ja.log`、
  `svg-before-render.sha`、`svg-before-export.sha`、`svg-after-export.sha`、
  `qc-ja-sheet1.png`、`qc-ja-sheet2.png`、`qc-ja-p7-taal-bottom.png`、
  `qc-ja-p8-toets-bottom.png`）。
