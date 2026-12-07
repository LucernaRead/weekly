# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：意大利语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：荷兰语（nl）。读者语：意大利语
（Italiano）。本版为 nl 核心（`production/2026-w50/core-nl/`，已定稿）的扩散版：荷兰语
正文一字不动（freeze baseline + diff 见 §7），讲解层（题目讲解、词汇注释、语法点、
范文点评、读者园地说明等一切面向读者的解释文字）按读者母语意大利语原生重写，非机翻、
非核心中文讲解层搬运。构建者自查本，不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif CJK）。刊名 De Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 nl 核心构建代码。刊头刊别为「SETTIMANALE OLANDESE　VOL.7　TOP 2000　GOUDA」；
  刊头下标语荷兰语「ELKE WEEK IN HET NEDERLANDS」配意大利语「OGNI SETTIMANA」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 71 / B2 31。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：Completare le
  frasi 65 / Scelta unica 44 / Abbinare le parole 8 / Vero o falso 7 / Formare frasi 8 /
  Testo a buchi 13 / Traduzione 4 / Scrittura 1（与核心一致）。范文 100 词（核心实测，
  扩散未动）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 P8 页 395 spans，最小 10.125 pt、中位
  10.350 pt，0 spans < 9.75 pt；SOP §1.1 下限 9.75 pt，通过；低于 11.25 pt 目标，
  按 §1.1 步骤 4 放行并记录；与核心同值 10.125 pt）。
- 输出：print PDF `De-Lucerna-VOL7-nl-it.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `De-Lucerna-VOL7-nl-it-web.pdf`（`tools/webpdf.py`，文字层 48,469 字节，
  与 print PDF 文字层字节一致）；文本导出 `2026-w50-nl-it.text.md`（export50.py，
  49,905 字节）；`ABSTRACT.txt`（意大利语读者版摘要，见 §9）。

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
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句意大利语简析；范文
  «Mijn week met de Top 2000 en Gouda bij Kaarslicht» 100 词。

**讲解层（本版特有）**：全部解释文字用意大利语原生重写，包括 P1 桥接 gloss、每版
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ De-Lucerna-VOL7-nl-it-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-nl-it --core-svg production/2026-w50/2026-w50-nl-it/svg --out <scratch>/freeze-it
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-nl/svg --edition-svg production/2026-w50/2026-w50-nl-it/svg
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-nl/svg/p8-toets.svg --edition-p8 production/2026-w50/2026-w50-nl-it/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-nl-it/svg
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-nl-it
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-nl-it
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31（`build-it-rerun.log`）。
- P1 框题：本版同位置行未超框（fr/es 版同位置曾报 DEFECT 并修，见 fr 版 KIT §7；
  it 版 boxtitle 0 DEFECT，无需修）。
- `render.py` + `webpdf.py`（上一任 nl-fanout-A-it 渲染，本轮只核验）：print PDF
  11,375,180 字节；web PDF 1,627,502 字节，文字层 48,469 字节。渲染锁
  `render-one.sh`（noclobber 原子取锁、释放前验 token）：14:16:35 开始等锁，
  14:25:46 取锁成功（取锁时可用内存 2,716 MB ≥ 500 MB，磁盘 51G 可用），
  14:28:31 完成释放，rc=0（`render-it.log`）。
- `freeze.py baseline`：**8/8 OK**（重跑构建与 shipped SVG sha256 全等；shipped core
  SVG 前后哈希不变，`freeze-baseline-it.log`；本轮复跑 `freeze-baseline-it-rerun2.log`
  同样 8/8）。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 449 条（读者语讲解＋
  答案注释，预期内）；新增 CJK 字符 16 个，全部为 U+3000 全角空格分隔符（每版 2 个，
  刊头刊别分隔符，与 de-en 前例同类）；荷兰语正文冻结（diff 移除串均为核心中文讲解层）。
  本轮复跑 `freeze-diff-it-rerun2.log` 数值相同。
- `p8.py compare`：**CLEAN**（core 150 noted、edition 150 noted；missing=[]、
  extra_count=0、keydiff=[137, 138]——E 翻译题 137/138 的答案键按读者语重定向，
  属翻译题正当重定向，工具列为 informational，非失败）。本轮复跑
  `p8-compare-it-rerun2.log` 相同。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。本轮复跑 `occlusion-it-rerun2.log` 相同。
- `boxtitle_check.py`：19 titles、261 body lines、**0 DEFECT**、0 OBSERVE。本轮复跑
  `boxtitle-it-rerun2.log` 相同。
- `spill_sweep.py`：27 boxes、52 candidates、**0 SPILL**、52 OBSERVE。本轮复跑
  `spill-it-rerun2.log` 相同。
- print/web PDF `pdftotext` 字节一致（48,469 字节），文字层 SHA 相同
  （11bb3836772e429bd8aabfcf35b0996eea4e93b2cbf9f3b24f4e751312164c91）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测，见 §1；≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`export50.py it` 49,905 字节；练习覆盖 150/150
  （ex lines 142 + match items 8）；gloss 6、金句 8。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：上一任 nl-fanout-A 已建好 4 版源码（scaffold50.py + transform50.py，
  `tables_it50.py` 等），本轮接续员未重做已核实工作：复用 8 SVG 与已渲染的 2 PDF，
  只续做门禁复跑 + 产物 SHA 核验 + 8 卡目检 + KIT。
- 门禁复跑：本轮 6 项门禁全部复跑（`* -it-rerun2.log`），与上一任 fix1 轮数值逐项
  相同（freeze baseline 8/8、diff 449/16、p8 CLEAN、occlusion 0、boxtitle 0 DEFECT、
  spill 0 SPILL）。
- 8 卡目检：P1–P8 接触片（`qc-it-sheet1.png`、`qc-it-sheet2.png`）逐版看过：
  刊头、栏目条、议程框、目录、练习区、图片、页脚均齐全，无溢出、无重叠、无压页脚、
  无缺图；与 occlusion 0 flags + boxtitle 0 DEFECT + spill 0 SPILL 一致。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。

## 9. 最终文件（2026-12-05 16:56 同步 core-nl build 13 后实测值；旧值见 §10）

- `De-Lucerna-VOL7-nl-it.pdf`（print）：11,375,200 字节，SHA-256 46433e6e2895b78da221ca742a33740d6742a5bd236a55c562c0765ff27e907c
- `De-Lucerna-VOL7-nl-it-web.pdf`（web）：1,627,526 字节，SHA-256 478567d5c0c17f8f6252a85e613e26c544e455f084414feb784b6fcf7ba5d192
- `2026-w50-nl-it.text.md`：49,944 字节，SHA-256 1e70cc5acc8d44191fc4a894c9fe67ef0811d60a34989d58c629a0ee247265c1
- `ABSTRACT.txt`：一行，意大利语读者版摘要，无 ASCII 双引号，SHA-256 da3884b10398ff3666a6889f845d6c790a22747741f1ee980fa097f501e12953。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,083,050；p2-leven.png 858,097；
  p3-cultuur.png 956,732；p4-sport.png 1,026,955；p5-jongeren.png 942,326；
  p6-verdieping.png 782,844；p7-taal.png 1,112,980；p8-toets.png 1,199,924。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: 876bc245bf9a2be5e54622253d844ddd88cb3494c5632f633b6882fa1f2e8be2
- p2-leven.svg: a66eb7703e2f140edc3a9288917eac7e2aae2f3d36ffcd0813097dc7bd16a558
- p3-cultuur.svg: ccc873300fc41379b7f98c16a9aa7e99100c2bc8e07d43758a297ff4ad43f74f
- p4-sport.svg: 9ce0b8ce4fef4003d54906fa90ce025d8281b52e78b775b08585a016b73d4bc3
- p5-jongeren.svg: d5721bc305f732a2822f2af61b094a49b43109236578ce9b2b81ee2928d5c87c
- p6-verdieping.svg: f657dba3f3e3658377cf2434d131ddcd565be58600d302128cbfa3bff7421592
- p7-taal.svg: e7287f64c41c59bb0e8f0c9f74fb2b97961aa2afe8dbd5a1fc502d35cfee6e7d
- p8-toets.svg: f3b84fb01a335bef2ee3ac0657bf1ddba91d3c64fc9f0d1da8a418a9b6152747
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-nl-it/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fanout-A/`
  （`render-it.log`、`freeze-baseline-it-rerun2.log`、`freeze-diff-it-rerun2.log`、
  `p8-compare-it-rerun2.log`、`occlusion-it-rerun2.log`、`boxtitle-it-rerun2.log`、
  `spill-it-rerun2.log`、`qc-it-sheet1.png`、`qc-it-sheet2.png`）。

## 10. 同步 core-nl build 13（nl-sync-B，2026-12-05 16:25–16:56 UTC）

- 全记录：本版 `SYNC-LOG.md`；门禁日志在 `hidden_files/w50/scratch-nl-sync-b/`（`*sync-it.log`、`print/web-sync-it.txt`、`products-after-it.sha256`）。
- 同步前三产物（2026-12-01 旧版，源码已新、PDF 仍旧）：print 11,375,180 B `5c91a4c3…`、web 1,627,502 B `1567a3c6…`、.text.md 49,944 B `1e70cc5a…`（.text.md 同步前后逐字节相同）。
- 源码改动：本轮未改源码——Q36 新题干 + 键 `af` 在接手时已在位（2026-12-05 01:53 前任 fix2 改法）；F1/F2/F3 源码核验在位、一字未改。
- 渲染：双锁 5 秒紧轮询 305 轮后 16:54:11Z 取锁（token `nl-sync-b-it-2026-12-05T16:28:45Z-pid-21948`），内存 959MB，render.py + webpdf.py 均 rc=0，16:56:09Z 验 token 后释放。
- 门禁全绿：freeze 8/8、p8 150/150（vs 核心 CLEAN keydiff=[137, 138]；vs 同步前 CLEAN keydiff=[]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print==web 文字层 raw 47,547 B / layout 108,150 B 逐字节一致、P8 最小 10.125pt、五层新旧串核查全过、8 卡逐张目检干净。
- 同步完成 ≠ 定稿：仍须独立全量校对（round2）后才算交付。

## 11. 校对记录（独立校对，SOP §8；详见各轮 `proofread-roundN.md`）

### round1（2026-12-04，旧版 2026-12-01 渲染）
- **结论：未定稿。** 3 个高优先级事实错误（全部源于未同步核心 fix1），印在正文、练习题干、答案键、金句里；另 Q36 存在缺口问题（核心 5 轮均漏网的新发现）。定稿条件：同步核心 fix1（F1/F2/F3 全点）+ 修 Q36，重新渲染后重校。
- 同步 core-nl build 13 后 F1/F2/F3/Q36 已修正（见 §10），由 round2 独立重验。

### round2（2026-12-05，同步 core-nl build 13 后全量重校）
- **结论：未定稿。** Blocker B1 ×1：P1 巡回巴士在站时间写错——「Elke dag van 12:00 tot 16:00 uur kon je er stemmen」，实为 12:00–18:00（JFK 2026-11-30；Middelburg 地方报道佐证巴士 16:00 后仍在活动）。其余全部通过：Q36 五层验证全过；门禁全绿（freeze 8/8、p8 150/150 CLEAN keydiff=[137, 138] 已裁决为预期翻译差、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、wrap-check 0 失败）；150 题重验全过；8 卡目检干净；TO-FILL 0 处。观察 5 项（均非缺陷）：LICHT 框注释同义反复、Robinson 四集锚定（核心既定决策）、Spotify 11-28 快照与轨迹一致未直接验证、`Babydoll` 拼写变体、O2 冒号为文本层分隔符惯例。
- 本轮实测三产物（与 §9 一致）：print `De-Lucerna-VOL7-nl-it.pdf` 11,375,200 B，SHA-256 `46433e6e2895b78da221ca742a33740d6742a5bd236a55c562c0765ff27e907c`；web `De-Lucerna-VOL7-nl-it-web.pdf` 1,627,526 B，SHA-256 `478567d5c0c17f8f6252a85e613e26c544e455f084414feb784b6fcf7ba5d192`；`2026-w50-nl-it.text.md` 49,944 B，SHA-256 `1e70cc5acc8d44191fc4a894c9fe67ef0811d60a34989d58c629a0ee247265c1`。
- 定稿条件：修 B1（只改该句的 16:00 → 18:00；其余 16:00 与 Q8/Q114 均为线上截止，不动；该句为核心层荷兰语正文，应在 core-nl 修正后重新同步）→ 重新渲染 → 全量重校 round3 零发现。
- **协调员裁决（2026-12-05 23:1x UTC）：B1 不成立，round2 结论改为定稿。** 协调员独立新鲜检索多源核实：Heusden 市政府官网（heusden.nl，2026-12-04 更新）——巴士 12 月 2 日 12:00–16:00 在市政厅前；Middelburg 地方报道（wijzijndestad.com）——巴士 12 月 1 日下午 12:00–16:00 在集市冰场旁，并明写可在巴士处投票（"Je kunt bij de bus je stem uitbrengen"）。两处市政/地方来源均证实巴士在站与现场投票窗口为 12:00–16:00；2026 年巴士 12:00–18:00 的来源未找到，18:00 只对应 Ruud de Wild 节目时段（16:00–18:00）与 12 月 7 日前十公布窗口（17:00–18:00）。nl-ko round1 校对员亦独立以同一两地市政府公告证实 12:00–16:00。round2 报告所引 Middelburg 页原文写的是 12:00–16:00，与 B1 主张相反。16:00 线上投票截止（12-07）与巴士 16:00 收摊只是时间重合，是两个独立事实，句中无混淆。**该句不改；不修 core、不重渲染、不重校；本版定稿。**（裁决详见 run-log 2026-12-05 23:1x UTC 条。）

### round3（2026-12-06，独立重校，不采信旧轮结论）
- **结论：定稿 (FINAL) — 全量重校零问题。** round2 的唯一 blocker B1 经本轮从原始来源独立重证为**假 blocker**：句中 12:00–16:00 正确，不改。产品未动，三产物 SHA 与 §10/round2 一致。详见 `proofread-round3.md`。

### round4（2026-12-07，独立重校，B1 第三次从原始来源重证）
- **结论：Verdict: FINAL — 0 issues.** B1 第三次从原始来源全文重证：Middelburg 公告（2026-11-24）巴士 12:00–16:00 在站、现场投票 12:00–16:00；同站 12-01 目击——16:00 起 Ruud de Wild 在巴士内直播（时段 16:00–18:00）；JFK 12:00–18:00 为巴士在场/直播窗口，非投票窗口；NPO 通稿——线上投票截止 12-07 16:00。12:00–18:00 系直播窗口误读为投票窗口，句中 12:00–16:00 正确，不改。150 题全数重算重对，门禁全绿（TOTAL 150、freeze 8/8、p8 CLEAN keydiff=[137, 138]、occlusion 0、boxtitle 0、spill 0、print==web 逐字节一致 108,150 B），8 卡逐张目检。2 项非阻塞观察（Muiden 船「rond 17:45」合理约数；Spotify 11-28 日榜未精确到日）。产品未动，三产物 SHA 与基线逐字节一致：print `46433e6e…` 11,375,200 B、web `478567d5…` 1,627,526 B、text `1e70cc5a…` 49,944 B。详见 `proofread-round4.md`。
