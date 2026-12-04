# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：葡萄牙语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：荷兰语（nl）。读者语：葡萄牙语
（Português）。本版为 nl 核心（`production/2026-w50/core-nl/`，已定稿，build 12）的扩散版：
荷兰语正文一字不动（freeze baseline + diff 见 §7），讲解层（题目讲解、词汇注释、语法点、
范文点评、读者园地说明等一切面向读者的解释文字）按读者母语葡萄牙语原生重写，非机翻、
非核心中文讲解层搬运。构建者自查本，不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif CJK）。刊名 De Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 nl 核心构建代码。页脚为「TEXTOS EM NEERLANDÊS　EXPLICAÇÕES EM PORTUGUÊS」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 71 / B2 31。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：Completar
  frases 65 / Múltipla escolha 44 / Relaciona as palavras 8 / Verdadeiro ou falso 7 /
  Formar frases 8 / Cloze 13 / Traduzir 4 / Escrever 1（与核心一致）。范文 100 词
  （核心实测，扩散未动）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 P8 页 392 spans，最小 10.125 pt、中位
  10.350 pt，0 spans < 9.75 pt；SOP §1.1 下限 9.75 pt，通过；低于 11.25 pt 目标，
  按 §1.1 步骤 4 放行并记录；与核心同值 10.125 pt）。
- 输出：print PDF `De-Lucerna-VOL7-nl-pt.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `De-Lucerna-VOL7-nl-pt-web.pdf`（`tools/webpdf.py`，文字层 48,513 字节，
  与 print PDF 文字层逐字节一致）；文本导出 `2026-w50-nl-pt.text.md`（exportB.py，
  49,882 字节，含 Answers 附录）；`ABSTRACT.txt`（葡萄牙语读者版摘要，见 §9）。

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
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句葡萄牙语简析；范文
  «Mijn week met de Top 2000 en Gouda bij Kaarslicht» 100 词。

**讲解层（本版特有）**：全部解释文字用葡萄牙语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
简析与范文点评、读者园地披露。荷兰语正文、标题、引文、金句一字不动。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致）

核心 KIT §2 P7：8 条完整句，逐字取自本期正文（round-1 修正后）。本版未动。
其中第 5 条为 core-nl fix1 修正后句：「PSV won met 4–0 van Go Ahead Eagles
en staat bovenaan met 32 punten」（葡萄牙语简析：O PSV venceu 4–0 em casa
contra o Go Ahead Eagles e lidera com 32 pontos. Página 4）。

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

## 7. 构建命令与门禁输出（2026-12-02；nl-fanout-B，gates-pt-B2.log）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ De-Lucerna-VOL7-nl-pt-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/core-nl --core-svg production/2026-w50/core-nl/svg --out <scratch>/freeze-core-B2
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-nl-pt --core-svg production/2026-w50/2026-w50-nl-pt/svg --out <scratch>/freeze-pt-B2
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-nl/svg --edition-svg production/2026-w50/2026-w50-nl-pt/svg --json <scratch>/freeze-diff-pt-B2.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/core-nl/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-nl-pt/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-nl/svg/p8-toets.svg --edition-p8 production/2026-w50/2026-w50-nl-pt/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-nl-pt/svg
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-nl-pt
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-nl-pt
```

- 核心核验（建版前）：core-nl build 12 三产物 SHA 与简报逐字一致（print
  `b8298817…`、web `21c49f2c…`、.text.md `2926c69d…`）；fix1 三句在核心源码与核心
  SVG 均在位（content34.py:116 PSV 4–0、content34.py:21 Top 40 第 48 周官方榜、
  content56.py:17 3voor12 现在时）。
- 源码重建：本版源码由上一任用 apply_pt.py 从 fix1 后核心重跑（299 替换、残留汉字
  0、TO-FILL 1）；fix1 三句 5 版全在位（本轮 grep 复核：`0–4 bij Go Ahead` /
  `was het 3voor12` / `speelden live` 全版 0 残留）。
- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31；P7 col3 ends 1869.5（读者园地板底
  在金句分隔线 1937 之前 67.5 px）；P8-keys flow 止于 y=2400（底边 2560）。
- `render.py` + `webpdf.py`（2026-12-02 10:21:10–10:21:59，锁
  nl-fanout-B-2026-12-02T10:05:45Z，等锁约 15.5 分钟后原子取得，取锁时可用内存
  995 MB ≥ 500 MB，磁盘 45G 可用，rc=0；锁已按规程释放，验过 owner.txt 仍是
  本 token）：print PDF 11,385,738 字节；web PDF 1,638,097 字节，文字层 48,513 字节。
- `freeze.py baseline`（本版）：**8/8 OK**（重跑本版构建与 shipped 本版 SVG 全等）。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 456 条（读者语讲解＋
  答案注释，预期内；其中 342 条为非家具名的翻译新增，core-vs-edition 差分下属
  预期，工具说明：`--strict-latin` 只适用于同 slug 前后对比，绝不用于此）；
  新增 CJK 字符 8 个，全部为 U+3000 全角空格分隔符（与 nl-de 前例同类）；
  荷兰语正文冻结（fix1 三句在 added/removed 整串中均未出现——核心 SVG 已含 fix1；
  唯一 fix1 相关差分为 P8 124 题答案注释由中文译为葡萄牙语，预期内）。
- `p8.py extract`：核心 150/150、本版 150/150；`compare`：**CLEAN**（missing=[]、
  extra_count=0、keydiff=[137, 138]——E 翻译题 137/138 的答案键按读者语重定向，
  属翻译题正当重定向，工具列为 informational，非失败；与 nl-de 同值）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- `boxtitle_check.py`：25 titles、251 body lines、**0 DEFECT**、0 OBSERVE。
- `spill_sweep.py`：27 boxes、52 candidates、**0 SPILL**、52 OBSERVE。
- print/web PDF `pdftotext` 逐字节一致（48,513 字节，SHA
  aa129a052103b9ba0768ea6ddcc3157b79e23e4db87aa18cd69791ed50d2e0bc）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测，见 §1；≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`exportB.py pt`（导出前记录 SVG 哈希、导出后逐个复核全等，未覆写）；
  49,882 字节；练习覆盖 150/150（ex lines 142 + match items 8）；gloss 5、golden 8；
  含 Answers 附录（P8 A–H，113–150 全在场，范文 100 词）。

## 8. 自校记录（构建者自查，SOP §8）

- **P7/P8 版式修正（上一任，源码注释在位）**：葡萄牙语译文长于中文，P7 col3 栏
  （PAS OP + HET WOORD + 读者园地）溢出金句区（2132.5），已缩短 dt_zh/例文/gloss/
  4 条诊所注释，P7 col3 ends 1869.5；P8 答案流溢出 2560 底边，`content8.py`
  P8-keys lh 1.16 → 1.05（nl-de 2026-12-02 前例），13.5pt 字号不变，P8 最小字号
  仍 10.125pt。门禁复核：occlusion 0、p8 CLEAN、P8 字号通过。
- 8 卡目检：P1–P8 接触片（`qc-pt-sheet1.png`、`qc-pt-sheet2.png`）逐版看过：
  刊头、栏目条、议程框、目录、练习区、图片、页脚均齐全，无溢出、无重叠、无压页脚、
  无缺图；与 occlusion 0 flags + boxtitle 0 DEFECT + spill 0 SPILL 一致。
  另裁 P7/P8 底部全分辨率图（`qc-pt-p7-taal-bottom.png`、
  `qc-pt-p8-toets-bottom.png`）逐行看过：P7 金句 8 条全在场（含 fix1 的 PSV 4–0
  句及葡萄牙语简析），VOLGENDE WEEK 框完整；P8 答案 150 条止于留白，页脚干净。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动。

## 9. 最终文件（2026-12-02 10:21 渲染后实测值）

- `De-Lucerna-VOL7-nl-pt.pdf`（print）：11,385,738 字节，SHA-256 fc8d1914fa3b584682b603b083cfbcca19f81532c3f918aa3f954bb17b40bf93
- `De-Lucerna-VOL7-nl-pt-web.pdf`（web）：1,638,097 字节，SHA-256 c004bf5d66974372fba56e930379fa7e8ee42303f85d2689c13b66cb45903b46
- `2026-w50-nl-pt.text.md`：49,882 字节，SHA-256 579bb5d370db806fc00494c31ffff73e63623e95b92a1c6fd6d8a03ecd583be6
- `ABSTRACT.txt`：一行，葡萄牙语读者版摘要，无 ASCII 双引号。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,088,590；p2-leven.png 858,163；
  p3-cultuur.png 957,093；p4-sport.png 1,038,365；p5-jongeren.png 942,378；
  p6-verdieping.png 785,766；p7-taal.png 1,115,653；p8-toets.png 1,203,514。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: ff1a11a240e139a7a1d568406e182d00930fd804f5cc24c2e17d956fdbab7291
- p2-leven.svg: 87c7f1db77a5ea814dd276842d36865b74fb36781c59d2039fc20ff52a3b668f
- p3-cultuur.svg: dbb43fe656595c1ecb19b0968a6dadb9d54ea4830de6c231d0054344db4c805c
- p4-sport.svg: 196437ac2d1fd302a1cfb77ccffdb744102be8f5ba22031c0488871c3108c089
- p5-jongeren.svg: e0609d101174dff506db3f5a9dcf19a4b80483efa5b8f0160a97db29d9a299e6
- p6-verdieping.svg: 0e1329bb3b62f85761534647e7d1a2c1f9c2f8f2a82ff7d577e34bae3c34acea
- p7-taal.svg: d79fdaca32cd283b8a03ca70dd8a90890a811e801b9eccd458e9416ff0047452
- p8-toets.svg: e535b710950eecb3e50a4794658e22f4b7d67daaee6348ce38320764a0150fe1
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-nl-pt/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fanout-B/`
  （`render-pt.log`、`gates-pt-B2.log`、`gates-pt-B2-post.log`、
  `freeze-diff-pt-B2.json`、`p8-compare-pt-B2.json`、`occlusion-pt-B2.json`、
  `qc-pt-sheet1.png`、`qc-pt-sheet2.png`、`qc-pt-p7-taal-bottom.png`、
  `qc-pt-p8-toets-bottom.png`）。
