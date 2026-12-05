# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：德语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：荷兰语（nl）。读者语：德语
（Deutsch）。本版为 nl 核心（`production/2026-w50/core-nl/`，已定稿，build 12）的扩散版：
荷兰语正文一字不动（freeze baseline + diff 见 §7），讲解层（题目讲解、词汇注释、语法点、
范文点评、读者园地说明等一切面向读者的解释文字）按读者母语德语原生重写，非机翻、
非核心中文讲解层搬运。构建者自查本，不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif CJK）。刊名 De Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 nl 核心构建代码。刊头副标为「TEXT AUF NIEDERLÄNDISCH　ERKLÄRUNGEN AUF DEUTSCH」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 71 / B2 31。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：Sätze
  vervollständigen 65 / Mehrfachauswahl 44 / zuordnen 8 / Richtig oder falsch 7 /
  Sätze bilden 8 / Lückentext 13 / übersetzen 4 / Schreiben 1（与核心一致）。范文 100 词
  （核心实测，扩散未动）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 P8 页 397 spans，最小 10.125 pt、中位
  10.350 pt，0 spans < 9.75 pt；SOP §1.1 下限 9.75 pt，通过；低于 11.25 pt 目标，
  按 §1.1 步骤 4 放行并记录；与核心同值 10.125 pt）。
- 输出：print PDF `De-Lucerna-VOL7-nl-de.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `De-Lucerna-VOL7-nl-de-web.pdf`（`tools/webpdf.py`，文字层 47,962 字节
  （pdftotext `-raw` 实测；12-02 旧值 48,907 为旧版 pdftotext 的分行/字距提取差异，
  内容逐字相同，见 §10），与 print PDF 文字层逐字节一致）；文本导出
  `2026-w50-nl-de.text.md`（exportB.py，50,635 字节，含 Answers 附录）；
  `ABSTRACT.txt`（德语读者版摘要，见 §9）。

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
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句德语简析；范文
  «Mijn week met de Top 2000 en Gouda bij Kaarslicht» 100 词。

**讲解层（本版特有）**：全部解释文字用德语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
简析与范文点评、读者园地披露。荷兰语正文、标题、引文、金句一字不动。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致）

核心 KIT §2 P7：8 条完整句，逐字取自本期正文（round-1 修正后）。本版未动。
其中第 5 条为 core-nl fix1 修正后句：「PSV won met 4–0 van Go Ahead Eagles
en staat bovenaan met 32 punten」（德语简析：Der PSV hat zu Hause mit 4–0
gegen Go Ahead Eagles gewonnen und führt mit 32 Punkten. Seite 4）。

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

## 7. 构建命令与门禁输出（2026-12-02；接续员独立重跑，gates-de-B2.log）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ De-Lucerna-VOL7-nl-de-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/core-nl --core-svg production/2026-w50/core-nl/svg --out <scratch>/freeze-core-B2
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-nl-de --core-svg production/2026-w50/2026-w50-nl-de/svg --out <scratch>/freeze-de-B2
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-nl/svg --edition-svg production/2026-w50/2026-w50-nl-de/svg --json <scratch>/freeze-diff-de-B2.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/core-nl/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-nl-de/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-nl/svg/p8-toets.svg --edition-p8 production/2026-w50/2026-w50-nl-de/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-nl-de/svg
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-nl-de
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-nl-de
```

- 核心核验（建版前）：core-nl build 12 三产物 SHA 与简报逐字一致（print
  `b8298817…`、web `21c49f2c…`、.text.md `2926c69d…`）；fix1 三句在核心源码与核心
  SVG 均在位（content34.py:116 PSV 4–0、content34.py:21 Top 40 第 48 周官方榜、
  content56.py:17 3voor12 现在时；核心 SVG 2026-12-02 04:22–04:23 重建，已含 fix1，
  前任 LOG.md「核心 SVG 仍为 fix1 前旧版」一说已过期、不成立）。
- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31；P7 col3 ends 1898.5（读者园地板底
  在金句分隔线 1937 之前 38.5 px）；P8-ex flow 正常。
- `render.py` + `webpdf.py`（上一任 2026-12-02 04:47–04:50，锁
  nl-fanout-B-2026-12-02T04:39:02Z，取锁时可用内存 1,209 MB ≥ 500 MB，磁盘
  47G 可用，rc=0）：print PDF 11,378,594 字节；web PDF 1,630,945 字节，文字层
  48,907 字节。本轮接续员未重渲染（产物与门禁均已独立重跑验证，见下）。
- `freeze.py baseline`（核心）：**8/8 OK**（重跑构建与 shipped 核心 SVG sha256 全等；
  shipped 核心 SVG 前后哈希不变，`gates-de-B2.log`）。
- `freeze.py baseline`（本版）：**8/8 OK**（重跑本版构建与 shipped 本版 SVG 全等）。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 482 条（读者语讲解＋
  答案注释，预期内）；新增 CJK 字符 13 个，全部为 U+3000 全角空格分隔符（与 nl-en
  前例同类）；荷兰语正文冻结（移除串均为核心中文讲解层与家具语言名，如
  LUCERNA DUTCH WEEKLY → NIEDERLÄNDISCHE WOCHENZEITUNG、(Pagina N) → (Seite N)；
  fix1 三句荷兰语在 added/removed 中均未出现——核心 SVG 已含 fix1）。
- `p8.py extract`：核心 150/150、本版 150/150；`compare`：**CLEAN**（missing=[]、
  extra_count=0、keydiff=[137, 138]——E 翻译题 137/138 的答案键按读者语重定向，
  属翻译题正当重定向，工具列为 informational，非失败）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- `boxtitle_check.py`：25 titles、262 body lines、**0 DEFECT**、0 OBSERVE。
- `spill_sweep.py`：27 boxes、53 candidates、**0 SPILL**、53 OBSERVE。
- print/web PDF `pdftotext` 逐字节一致（48,907 字节，SHA
  7f7eabda784768219b8982353388913f8835c2eefc91b9b26f9ad7f3946e4f5f）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测，见 §1；≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`exportB.py de`（SVG 导出）50,635 字节；练习覆盖 150/150
  （ex lines 142 + match items 8）；gloss 5、golden 8；含 Answers 附录（§F/G/H，
  141–150 全在场，范文 100 词）。
- `verify_apply.py`（源码层独立核查，上一任脚本）：本版残留汉字字面量 0；
  TO-FILL 1；content8 无残留「翻译」；instr 德语 ×2 / 荷兰语 ×2；inventory
  旧中文串残留 0；唯一 SUSP 1 项为 §8 的 P8 lh 修正（有意为之，见下）。

## 8. 自校记录（构建者自查，SOP §8）

- **QC 修复核查（本轮接续员，2026-12-02）**：上一任在 04:54 留下 QC 裁图
  `qc/crop-de-*.png`（修前：P7 读者园地文字溢出压住金句区、P8 写作题与 141–144
  配对题重叠、P2 25–28 题边沿、P1 议程）与 `qc/fix-de-*.png`（修后验证）。
  接续员从**当前成片** `cards/*.png` 重新裁取同一区域（`qc-verify/v-p*.png`）
  逐张目检，确认四处修复均已进产物：
  - P7 读者园地：BRIEVEN VAN LEZERS 框内四段完整（Sanne 示例信、荷兰语披露、
    德语披露、投稿邀请），框底在金句分隔线之前，无重叠；金句 8 条含 fix1 的
    PSV 4–0 句及德语简析，干净。
  - P8 写作区：「141–144. Wort und Bedeutung」与「150. Schreiben
    «Mijn week met de Top 2000 en Gouda bij Kaarslicht»」并列干净、无重叠；
    print 文字层「Gouda bij Kaarslicht」23 处、「goud bij Kaarslicht」0 处。
  - P2 边沿：「25–28. Wort und Bedeutung」及 25–28 词条完整在框内。
  - P1 议程：「ZA 12 Dickens Festijn Deventer」+「Termine stehen in den
    Artikeln, S. 2–6」干净。
  修前裁图里「goud bij Kaarslicht」一处为修前旧版笔误，核心原文一直是 Gouda，
  当前源码与产物均为 Gouda。
- **P8 行距修正（上一任，源码注释在位）**：德语答案注释长于核心中文注释，
  lh=1.16 时 P8 答案流溢出 2560 底边（6 条，末列止于 y=2590）；
  `content8.py` P8-keys 分隔行与答案行 lh 1.16 → 1.05（W49 nl-de 2026-11-23
  前例），13.5pt 字号不变，P8 最小字号仍 10.125pt。门禁复核：occlusion 0、
  p8 CLEAN、P8 字号通过。`verify_apply.py` 所报唯一 SUSP 即此行（无汉字行
  的版式参数改动），已裁定接受。
- 8 卡目检：P1–P8 接触片（`qc-de-sheet1.png`、`qc-de-sheet2.png`）逐版看过：
  刊头、栏目条、议程框、目录、练习区、图片、页脚均齐全，无溢出、无重叠、无压页脚、
  无缺图；与 occlusion 0 flags + boxtitle 0 DEFECT + spill 0 SPILL 一致。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动。

## 9. 最终文件（2026-12-05 18:41–18:42Z 渲染后实测值；同步后重渲染，见 §10）

- `De-Lucerna-VOL7-nl-de.pdf`（print）：11,378,586 字节，SHA-256 d78e16eda17d40602134fae376223dbec6aedca8dfd90c83466d063f4f231d01
- `De-Lucerna-VOL7-nl-de-web.pdf`（web）：1,630,925 字节，SHA-256 120fbe815a7555611fc8b51ae26a10742d467a26d6190b72f4b20f7c3c6c288a
- `2026-w50-nl-de.text.md`：50,635 字节，SHA-256 d6bc3a2a316f031e5b8603d1b06402360975c8383185cd32c52c28aaad66df48
- `ABSTRACT.txt`：一行，德语读者版摘要，无 ASCII 双引号。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,085,345；p2-leven.png 878,423；
  p3-cultuur.png 967,085；p4-sport.png 1,054,091；p5-jongeren.png 971,757；
  p6-verdieping.png 797,978；p7-taal.png 1,159,959；p8-toets.png 1,246,970。
  （p4 卡片较 12-02 值 +3,178 字节而 p4 SVG 哈希未变，见 §10 观察。）
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: c8db0d69136abd4432baec23e683be397c63d4dd064d333e0da3b1dd4e99ac77
- p2-leven.svg: cb2c980cb6a2a0231f1891a53ba0290f2b691e394a43327b0a731ebc4175c6fe
- p3-cultuur.svg: 8508550e735d1f508dd6add15051ef9c104019f1bbb71bcf2e55e083e65df12c
- p4-sport.svg: 8d7ca5d3da2591ce59cf370c19085be688f9e8e37e774a9a4d9350e8231cb71f
- p5-jongeren.svg: 536fb62baae36b52b1ee885b6c98c35125ecd86c0fb6424fc00b95adb6f27720
- p6-verdieping.svg: ab93e3eea193384c32eedeee77ddd6f830600dba53a214b5f8e68026641a86aa
- p7-taal.svg: f1410875bf8480897c032eea52326b0cccd1430a7cb440466c7f54999b00e0e3
- p8-toets.svg: 8b1ba4aec630d841de4d0c43c9006f285f8b1b1ac8f2c93c558db690cd07e60d
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-nl-de/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fanout-B/`
  （`render-de.log`、`gates-de-B2.log`、`freeze-baseline-de.log`、
  `freeze-diff-de.json`、`p8-compare-de.json`、`occlusion-de.json`、
  `boxtitle-de.log`、`spill-de.log`、`qc-de-sheet1.png`、`qc-de-sheet2.png`、
  `qc/` 修前裁图、`qc-verify/` 修后复核裁图）。本次同步日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-sync-a/`
  （`SYNC-LOG.md`、`sync-all.log`、`*-sync-de.log`）。本次渲染日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-de-render/`
  （`WORK-LOG.md`、`lock-wait.log`、`render-de.log`、`webpdf-de.log`、
  `export-de.log`、`print-de.txt` / `web-de.txt` / `-layout`、`p8font-de.log`、
  `products-after-de.sha256`、`textdiff-de.txt`）。

## 10. SYNC — core-nl build 13 同步（2026-12-05；渲染已补完）

- 同步内容：仅 Q36 一处（题干 "Rond 19:50 uur ___ wij samen (aftellen)."
  → "Rond 19:50 uur tellen wij samen ___ (aftellen)."，键 "tellen af" → "af"，
  gloss "aftellen: tellen af (trennbares Verb)" 不变）。F1/F2/F3 三项本版已与
  build 12 一致，逐项核对在位、未动（PSV 主场 4–0、Flower #7、3voor12 现在时；
  Q45 键 6、Q124 键 B 不动）。
- 源码 + SVG 已同步：`content34.py:76-77` 已改；`run.py` rc=0（TOTAL 150、
  0 溢出）；SVG 仅 p3/p8 变化（p3-cultuur.svg
  `8508550e735d1f508dd6add15051ef9c104019f1bbb71bcf2e55e083e65df12c`、
  p8-toets.svg
  `8b1ba4aec630d841de4d0c43c9006f285f8b1b1ac8f2c93c558db690cd07e60d`），
  其余 6 张与 §9 同值。
- 门禁全绿（新 SVG 上跑）：freeze baseline 8/8、freeze diff +482 拉丁串/+13
  CJK（全 U+3000，与 §7 同值）、p8 CLEAN 150/150 keydiff=[137, 138]（翻译键
  重定向）、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL（53 candidates）。
- **渲染已补完（2026-12-05 18:40–18:42Z，另派渲染 agent）**：同步驱动等锁
  40 分钟预算耗尽（16:31:16Z 起等，480 轮，17:11:25Z 超时；其间锁主依次为
  ko-sync-b-ko-nl → zh-cn-sync-b-fix5-it → zh-cn-sync-a-de → zh-tw-sync-a →
  zh-cn-sync-a-en，未动他人锁），当时三产物仍为同步前产物；渲染 agent 另起
  90 分钟预算等锁 43.8 分钟（17:56:17–18:40:04Z，525 轮；锁主轮转
  ko-ru-fix1 → ru-fanout-B → nl-sync-b-ja → zh-tw-fanout-e-nl → ko-ru-fix1 →
  ko-pt-render → nl-sync-b-ko → zh-cn-sync-c → zh-cn-fr-fix1m01 →
  nl-sync-b-pt → zh-tw-fanout-d-it），取锁后内存 1,629 MB，`render.py` rc=0
  （18:41:11Z）+ `webpdf.py` rc=0（18:42:06Z）+ `exportB.py de` rc=0
  （18:42Z），两锁 18:42:13Z 释放。新三产物 SHA 见 §9。
  新产物门禁全绿：print/web 文字层 `-raw` 47,962 B 逐字节一致
  （SHA `8c553fa9…`）、`-layout` 109,079 B 逐字节一致；P8 最小字号 10.125 pt
  （397 spans，0 < 9.75 pt）；五层核实新 Q36 题干各 1 处、旧题干 0 处、
  P8 答案 36 印 "36. af —"；`.text.md` diff vs 同步前仅 1 行（168，Q36）。
- 文字层字节说明：新 `-raw` 文字层 47,962 B vs 12-02 旧值 48,907 B，差 945 字节
  为 pdftotext 提取口径差异（旧版把刊头字距文本逐字母分行 + 大量空行，新版
  合并成行）；去空白后字符总量同为 38,158、字符多重集逐字相同——内容上仅
  Q36 一处改动（P3 题干 +6 字母 `tellen`、P8 答案键 −6 字母，恰相抵）。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：原记 39,333 有误。round2 校对员
  用四种方法（pdftotext `-raw`/`-layout`、PyMuPDF `get_text`/`get_text(sort=True)`）
  独立重数，新旧两版去空白后字符量均为 38,158（`proofread-round2.md` §5 观察 1）；
  本次核验再实测：新 print 文字层 `-raw` 47,962 B、旧版 `scratch-nl-fanout-B/print-de.txt`
  48,907 B，去空白后字符量均为 38,158，字符多重集逐字相同。实质结论（仅 Q36 不同）不变。】
  旧文字层副本 `scratch-nl-fanout-B/print-de.txt`（SHA `7f7eabda…`）。
- 观察（非门禁失败）：p4 卡片字节 1,050,913 → 1,054,091（+3,178），而 p4 SVG
  哈希未变；p1/p2/p5/p6/p7 卡片逐字节不变。卡片为可复现中间件，print PDF 由
  SVG 直渲、文字层已验，不影响交付。
- 现状：三产物已是同步后新版（§9）。**已定稿**：round2（2026-12-05，独立校对员，
  针对同步后新三产物从头全量重校）结论 FINAL，零 blocking、零 minor，5 项观察均为
  非阻塞（见 `proofread-round2.md`）。
- 本版 round 1 的“定稿”结论针对同步前产物，已过期；Q36 改动后的重校即 round2，已完成。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：上两行原写“仍须全量重校方可定稿”，
  与 round2 定稿结论矛盾，已按 `proofread-round2.md` 订正。】
