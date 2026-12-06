# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：英语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：荷兰语（nl）。读者语：英语
（English）。本版为 nl 核心（`production/2026-w50/core-nl/`，已定稿）的扩散版：荷兰语
正文一字不动（freeze baseline + diff 见 §7），讲解层（题目讲解、词汇注释、语法点、
范文点评、读者园地说明等一切面向读者的解释文字）按读者母语英语原生重写，非机翻、
非核心中文讲解层搬运。构建者自查本，不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif CJK）。刊名 De Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 nl 核心构建代码。刊头副标为「TEXT IN DUTCH　EXPLANATIONS IN ENGLISH」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 71 / B2 31。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：complete 65 /
  choice 44 / matching 8 / true or false 7 / make sentences 8 / cloze choice 13 /
  translate 4 / writing 1（与核心一致）。范文 100 词（核心实测，扩散未动）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 P8 页 389 spans，最小 10.125 pt、中位
  10.350 pt，0 spans < 9.75 pt；SOP §1.1 下限 9.75 pt，通过；低于 11.25 pt 目标，
  按 §1.1 步骤 4 放行并记录；与核心同值 10.125 pt）。
- 输出：print PDF `De-Lucerna-VOL7-nl-en.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `De-Lucerna-VOL7-nl-en-web.pdf`（`tools/webpdf.py`，文字层 46,720 字节，
  与 print PDF 文字层字节一致）；文本导出 `2026-w50-nl-en.text.md`（export50.py，
  48,101 字节）；`ABSTRACT.txt`（英语读者版摘要，见 §9）。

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
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句英语简析；范文
  «Mijn week met de Top 2000 en Gouda bij Kaarslicht» 100 词。

**讲解层（本版特有）**：全部解释文字用英语原生重写，包括 P1 桥接 gloss、每版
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ De-Lucerna-VOL7-nl-en-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-nl-en --core-svg production/2026-w50/2026-w50-nl-en/svg --out <scratch>/freeze-en
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-nl/svg --edition-svg production/2026-w50/2026-w50-nl-en/svg
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-nl/svg/p8-toets.svg --edition-p8 production/2026-w50/2026-w50-nl-en/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-nl-en/svg
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-nl-en
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-nl-en
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31（`build-en-rerun.log`）。
- `render.py` + `webpdf.py`：print PDF 11,373,865 字节；web PDF 1,626,175 字节，
  文字层 47,631 字节。渲染锁 `render-one.sh`（noclobber 原子取锁、释放前验 token）：
  13:36:56 开始等锁（de-core-fix3 → fr-pt-fix1 → fr-ko-fanout-r6 → en-fanout-B-ja →
  de-core-fix4 依次持锁），13:56:25 取锁成功（取锁时可用内存 1,514 MB ≥ 500 MB，
  磁盘 51G 可用），14:00:46 完成释放，rc=0。释放脚本有 bug：`release()` 内用 `$1`
  取版名，函数内 `$1` 为空、set -u 下报错未释放；已当场核验 owner.txt 仍是本人
  marker 后手动释放，并修脚本为顶层 `LANG="$1"`（`render-one.sh`，`bash -n` 通过）。
- `freeze.py baseline`：**8/8 OK**（重跑构建与 shipped SVG sha256 全等；shipped core
  SVG 前后哈希不变，`freeze-baseline-en.log`）。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 441 条（读者语讲解＋
  答案注释，预期内）；新增 CJK 字符 16 个，全部为 U+3000 全角空格分隔符（每版 2 个，
  与 de-en 前例同类）；荷兰语正文冻结（diff 移除串均为核心中文讲解层）。
- `p8.py compare`：**CLEAN**（core 150 noted、edition 150 noted；missing=[]、
  extra_count=0、keydiff=[137, 138]——E 翻译题 137/138 的答案键按读者语重定向，
  属翻译题正当重定向，工具列为 informational，非失败）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- `boxtitle_check.py`：19 titles、258 body lines、**0 DEFECT**、0 OBSERVE。
- `spill_sweep.py`：27 boxes、49 candidates、**0 SPILL**、49 OBSERVE。
- print/web PDF `pdftotext` 字节一致（47,631 字节），文字层 SHA 相同
  （82cd494cc9ea14978b869303a13c49e66b866da5493e6c6a34ec4180530339ef）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测，见 §1；≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`export50.py en`（SVG 导出）48,036 字节；练习覆盖 150/150
  （ex lines 142 + match items 8）；gloss 6、golden 8。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：上一任 nl-fanout-A 已建好 4 版源码（scaffold50.py + transform50.py，
  `tables_en50.py` 等），本轮接续员未重做已核实工作：复跑 run.py 四版全绿
  （TOTAL 150、0 溢出），复用 8 SVG，只续做门禁 + 渲染 + 导出 + KIT。
- 渲染：en 13:56:25–14:00:46，串行取锁，rc=0；上一任 en 正在等锁时被取消
  （take-lock-en.log 0 字节），本轮重起等待后取锁成功。
- 8 卡目检：P1–P8 接触片（`qc-en-sheet1.png`、`qc-en-sheet2.png`）逐版看过：
  刊头、栏目条、议程框、目录、练习区、图片、页脚均齐全，无溢出、无重叠、无压页脚、
  无缺图；与 occlusion 0 flags + boxtitle 0 DEFECT + spill 0 SPILL 一致。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。

## 9. 最终文件（2026-12-05 15:45 同步重渲染后实测值；旧值见 §7）

- `De-Lucerna-VOL7-nl-en.pdf`（print）：11,373,923 字节，SHA-256 f7ac3e1fac76b6e94394c77d4ece5faff7e9b18f87581370a6450bf759cfa159
- `De-Lucerna-VOL7-nl-en-web.pdf`（web）：1,626,227 字节，SHA-256 c47a230600bf1d922e72b0c9b8a447881248c6a19db113c424947298d4b4d541
- `2026-w50-nl-en.text.md`：48,101 字节，SHA-256 e290c19814b8667a4be794d7a1e2198eae23ef2d01cc7755ec73c9441c5efcdc
- `ABSTRACT.txt`：一行，英语读者版摘要，无 ASCII 双引号，SHA-256 bbac5728a509ab776fb1362e6916da32a5de15bd206eb8492c447d65ea6c6b09。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,080,876；p2-leven.png 856,143；
  p3-cultuur.png 943,443；p4-sport.png 1,024,992；p5-jongeren.png 938,056；
  p6-verdieping.png 769,847；p7-taal.png 1,109,720；p8-toets.png 1,214,656。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: 967749d4c34218fd4f5cf26b53ebfbc8e7bc880961a8cc408bb539db81d5b2bb
- p2-leven.svg: e46eb071331a3b7d3bc29a715dc4fb61b1b8c8129df2b34d11997f6e7be84342
- p3-cultuur.svg: e65cdf071aeb159b7789312c174cec6510b58121e653542a1494c4f55b5fbb93
- p4-sport.svg: eb5cb6e3d0eb7abada7272a827f05fb0e5450481b4579187b7d8135652f21bb8
- p5-jongeren.svg: bcfa0d7d9f7d0cb06c011d4ba53083dedb074d7b99d312a7d32aa660baaaa557
- p6-verdieping.svg: db23c7da922587c6e852510835f9455ee893ea7fca129702a663ed1e320a04a8
- p7-taal.svg: 05a3876a06afe10281ba48dfb6e3031af23eafb6c73bd478488a3ea008bce58d
- p8-toets.svg: 39ca0cab75b44d4eb5fa91ecc6dc6ef678901d83dd15d5130ebefddf4b1620e4
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-nl-en/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fanout-A/`
  （`render-en.log`、`freeze-baseline-en.log`、`freeze-diff-en.json`、
  `p8-compare-en.json`、`occlusion-en.json`、`boxtitle-en.log`、`spill-en.log`、
  `qc-en-sheet1.png`、`qc-en-sheet2.png`）。同步日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-sync-a/`
  （`SYNC-LOG.md`、`sync-all.log`、`*-sync-en.log`、`print-sync-en.txt`、
  `textdiff-sync-en.txt`）。

## 10. SYNC — core-nl build 13 同步（2026-12-05，见 SYNC-LOG.md）

- 同步内容：Q36 唯一改动（题干 "Rond 19:50 uur ___ wij samen (aftellen)."
  → "Rond 19:50 uur tellen wij samen ___ (aftellen)."，键 "tellen af" → "af"，
  gloss 不变）+ F1/F2/F3 三项（本版此前仍为 build 11 旧写法，本轮一并同步至
  build 12/13：F1 PSV 主场 4–0 "PSV won met 4–0 van Go Ahead Eagles" ×4 处；
  F2 Top 40 第 48 周官方榜 Babydoll #1、Flower In A Hurricane #7（+10）、
  Last Christmas 与 Mariah Carey 不在榜 ×5 处，Q45 键 5 → 6；F3 3voor12 现在时
  ×1 处）。Q124 干扰项 21/26 保留，键 B 不动。
- `.text.md` diff vs 同步前：仅 11 行（138、168、175、181、187、223、235、359、
  364、402、441），无其他改动。
- 重渲染：渲染锁 `nl-sync-a-en-20261205T153219Z-pid74707`（5 秒紧轮询 115 轮，
  15:41:52Z 取锁，可用内存 1,825 MB ≥ 500 MB），`render.py` rc=0 + `webpdf.py`
  rc=0，15:44:44Z 释放（两处锁均验 token 后释放）。print/web 文字层
  `pdftotext -raw` 各 46,720 字节、逐字节一致（SHA
  2963f6611035cd57c56bdfdef33ae196b40c004361c3ecb53a631aa32c371f7e；`-layout`
  各 107,580 字节、一致）。P8 最小字号 10.125 pt（389 spans，0 < 9.75 pt）。
- 门禁全绿：freeze baseline 8/8、freeze diff +441 拉丁串/+16 CJK（全 U+3000，
  与 §7 同值）、p8 CLEAN 150/150 keydiff=[137, 138]（翻译键重定向）、
  occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL（50 candidates）。
- 五层核实：新 Q36 题干在源码/SVG/print/web/`.text.md` 各 1 处，旧题干 0 处；
  P8 答案 36 印 "36. af —"；Q45 键现印 "45. 6 —"。
- 仍未定稿：同步改动后须另一名校对员做全量重校（另派），方可定稿。
