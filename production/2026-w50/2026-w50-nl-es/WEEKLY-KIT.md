# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：西班牙语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：荷兰语（nl）。读者语：西班牙语
（Español）。本版为 nl 核心（`production/2026-w50/core-nl/`，已定稿）的扩散版：荷兰语
正文一字不动（freeze baseline + diff 见 §7），讲解层（题目讲解、词汇注释、语法点、
范文点评、读者园地说明等一切面向读者的解释文字）按读者母语西班牙语原生重写，非机翻、
非核心中文讲解层搬运。构建者自查本，不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif CJK）。刊名 De Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 nl 核心构建代码。刊头刊别为「SEMANARIO NEERLANDÉS　VOL.7　TOP 2000　GOUDA」；
  刊头下标语荷兰语「ELKE WEEK IN HET NEDERLANDS」配西班牙语「CADA SEMANA」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 48 / B1 71 / B2 31。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：Completar
  frases 65 / Opción única 44 / Relacionar palabras 8 / Verdadero o falso 7 /
  Formar frases 8 / Texto con huecos 13 / Traducción 4 / Escritura 1（与核心一致）。
  范文 100 词（核心实测，扩散未动）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 P8 页 397 spans，最小 10.125 pt、中位
  10.350 pt，0 spans < 9.75 pt；SOP §1.1 下限 9.75 pt，通过；低于 11.25 pt 目标，
  按 §1.1 步骤 4 放行并记录；与核心同值 10.125 pt）。
- 输出：print PDF `De-Lucerna-VOL7-nl-es.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `De-Lucerna-VOL7-nl-es-web.pdf`（`tools/webpdf.py`，文字层 48,028 字节
  （`pdftotext -raw`），与 print PDF 文字层逐字节一致）；文本导出
  `2026-w50-nl-es.text.md`（export50.py，50,493 字节）；`ABSTRACT.txt`
  （西班牙语读者版摘要，见 §9）。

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
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句西班牙语简析；范文
  «Mijn week met de Top 2000 en Gouda bij Kaarslicht» 100 词。

**讲解层（本版特有）**：全部解释文字用西班牙语原生重写，包括 P1 桥接 gloss、每版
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-nl-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ De-Lucerna-VOL7-nl-es-web.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-nl-es --core-svg production/2026-w50/2026-w50-nl-es/svg --out <scratch>/freeze-es
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-nl/svg --edition-svg production/2026-w50/2026-w50-nl-es/svg
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-nl/svg/p8-toets.svg --edition-p8 production/2026-w50/2026-w50-nl-es/svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-nl-es/svg
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-nl-es
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-nl-es
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 48 / B1 71 / B2 31（`build-es-rerun2.log`）。本轮重跑
  run.py，8 张 SVG 与 fix1 已门禁的 SVG sha256 逐张相同，fix1 门禁结论继续有效。
- **P1 修复（构建者自修，boxtitle 门禁检出，fix1 轮）**：`content12.py:86` 西班牙语行
  «Ver las páginas 2–6 para todas las fechas y horas.» 19pt 超出 DEZE WEEK 奶油框
  右缘 +24.5px（核心中文行余量 −22.0px，属回归），boxtitle 报 1 DEFECT。修为
  «Ver las páginas 2–6 para las fechas y horas.»（删 todas，义不变），重跑 run.py +
  boxtitle + freeze baseline + occlusion + spill + p8 全部复绿（见下；fr 版同位置
  同类缺陷同法修，it/en 版同位置行未超）。
- `render.py` + `webpdf.py`：print PDF 11,378,166 字节；web PDF 1,630,495 字节，
  文字层 48,915 字节。渲染锁 `render-one.sh`（noclobber 原子取锁、释放前验 token）：
  第一轮等锁 16:38:20–16:58:20 满 20 分钟超时退出（rc=3，锁先后由 en-fanout-C-ko、
  zh-tw-fanout-A-cont、en-fanout-A-it、ja-fanout-A-en、zh-cn-core-fix、fr-core-fix2
  持有，均未动他人锁）；第二轮 16:58:32 重起等锁，17:14:13 取锁成功（取锁时可用
  内存 1,304 MB ≥ 500 MB，磁盘 50G 可用），17:14:54 完成释放，rc=0（释放已验本人
  marker，`render-es.log`）。
- `freeze.py baseline`：**8/8 OK**（重跑构建与 shipped SVG sha256 全等；shipped core
  SVG 前后哈希不变，`freeze-baseline-es-fix1.log`；本轮复跑
  `freeze-baseline-es-rerun2.log` 同样 8/8）。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 453 条（读者语讲解＋
  答案注释，预期内）；新增 CJK 字符 16 个，全部为 U+3000 全角空格分隔符（每版 2 个，
  刊头刊别分隔符，与 de-en 前例同类）；荷兰语正文冻结（diff 移除串均为核心中文讲解层）。
  本轮复跑 `freeze-diff-es-rerun2.log` 数值相同。
- `p8.py compare`：**CLEAN**（core 150 noted、edition 150 noted；missing=[]、
  extra_count=0、keydiff=[137, 138]——E 翻译题 137/138 的答案键按读者语重定向，
  属翻译题正当重定向，工具列为 informational，非失败）。本轮复跑
  `p8-compare-es-rerun2.log` 相同。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。本轮复跑 `occlusion-es-rerun2.log` 相同。
- `boxtitle_check.py`：19 titles、261 body lines、**0 DEFECT**、0 OBSERVE（修复后）。
  本轮复跑 `boxtitle-es-rerun2.log` 相同。
- `spill_sweep.py`：27 boxes、51 candidates、**0 SPILL**、51 OBSERVE。本轮复跑
  `spill-es-rerun2.log` 相同。
- print/web PDF `pdftotext` 字节一致（48,915 字节），文字层 SHA 相同
  （c25c35afbbacab68993d39caa2d8395e74087433562a6036ec2671755a7aab15）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测，见 §1；≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`export50.py es` 50,440 字节；练习覆盖 150/150
  （ex lines 142 + match items 8）；gloss 6、金句 8。本轮复跑导出与 13:43 版
  sha256 相同（`export-es-rerun2.log`）。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：上一任 nl-fanout-A 已建好 4 版源码（scaffold50.py + transform50.py，
  `tables_es50.py` 等），本轮接续员未重做已核实工作：复跑 run.py（TOTAL 150、0 溢出、
  SVG 与 fix1 逐张相同），只续做渲染 + 门禁复跑 + 导出复核 + 8 卡目检 + KIT。
- 渲染：es 17:14:13–17:14:54，串行取锁，rc=0；上一任 es 正在等锁时被取消
  （render-es.log 14:10 记录），本轮重起等待后取锁成功。
- 门禁复跑：本轮 6 项门禁全部复跑（`* -es-rerun2.log`），与 fix1 轮数值逐项相同
  （freeze baseline 8/8、diff 453/16、p8 CLEAN、occlusion 0、boxtitle 0 DEFECT、
  spill 0 SPILL）。
- 8 卡目检：P1–P8 接触片（`qc-es-sheet1.png`、`qc-es-sheet2.png`）逐版看过：
  刊头、栏目条、议程框、目录、练习区、图片、页脚均齐全，无溢出、无重叠、无压页脚、
  无缺图；P1 修复行已收入框内；与 occlusion 0 flags + boxtitle 0 DEFECT +
  spill 0 SPILL 一致。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。

## 9. 最终文件（2026-12-05 17:35 同步重渲染后实测值；旧值见 §7/§10）

- `De-Lucerna-VOL7-nl-es.pdf`（print）：11,378,193 字节，SHA-256 c960016b1af0fd821998a829f5b27825d8ebbc6fa3154daa0a1eb5d40402d360
- `De-Lucerna-VOL7-nl-es-web.pdf`（web）：1,630,533 字节，SHA-256 a2fcc89f3585dfa741b5e637a344466754167915b14c081b1b945e32d2508c8b
- `2026-w50-nl-es.text.md`：50,493 字节，SHA-256 3ba0f157f4f80268e1c90062d3b752aa71cabd51e15e56c429de9806168b617a
- `ABSTRACT.txt`：一行，西班牙语读者版摘要，无 ASCII 双引号，SHA-256 60c0e75f012601de0a4b5f5a6e6df23d7209ad31e9f0f07771bff558cdaff8e7。
- 8 张 `cards/*.png`（1950×2700，2026-12-05 17:34 重渲染）：p1-voorpagina.png 1,085,486；p2-leven.png 864,036；
  p3-cultuur.png 958,215；p4-sport.png 1,033,896；p5-jongeren.png 948,757；
  p6-verdieping.png 786,553；p7-taal.png 1,122,522；p8-toets.png 1,210,201。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: db37ad26ec64231636ab7b9761de1d6d390a9445c5836b756aa35d8d5fff6947
- p2-leven.svg: b28be4c116bbe2672cb1e44d1d7ced9843b6067c55b9057580f13da8ba71911d
- p3-cultuur.svg: f876907101052980d7edc6207aa2622bfda7e53e162c4f9214fcfee40710b0dc
- p4-sport.svg: b1201436ed289a8e0fe754ef112cc33d7d4a240a32ffcf4798d58c05e98a6579
- p5-jongeren.svg: 0d78ab924e7a4e296f3938381aa604d42ac05249fee86f018980ead789935f3f
- p6-verdieping.svg: c0cb6c4589fb4127aff1dbccb04e3a335bf3ae7b2a5337e6a02557d00d54446e
- p7-taal.svg: 40c4fba19df83c47f4cf5ed02654a86c72c17302452619f2cad7b9d509735b9f
- p8-toets.svg: 5a7462d1c3f5f3290e1a9da110f3ef08aee57ec92453ced6e55fe9958869eb92
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-nl-es/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-fanout-A/`
  （`render-es.log`、`freeze-baseline-es-rerun2.log`、`freeze-diff-es-rerun2.log`、
  `p8-compare-es-rerun2.log`、`occlusion-es-rerun2.log`、`boxtitle-es-rerun2.log`、
  `spill-es-rerun2.log`、`qc-es-sheet1.png`、`qc-es-sheet2.png`）。
  FIX2 重渲染日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-es-rerender/`
  （`FIX2-LOG.md`、`render-rerender.log`、`webpdf-rerender.log`、`* -rerender.log` 门禁、
  `print.txt`/`web.txt`、`p3-top40-before.png`/`p3-top40-after.png`）。
  本次同步日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-sync-a/`
  （`SYNC-LOG.md`、`sync-all.log`、`*-sync-es.log`、`print-sync-es.txt`、
  `textdiff-sync-es.txt`）。

## 10. FIX2 — B1 重渲染（2026-12-05，仅重渲染、源码未动）

- 起因：round 2（2026-12-05 11:29，未定稿）B1——P3 正文句
  "Flower In A Hurricane stijgt tien plaatsen naar nummer 7." 在 SVG 与 `.text.md`
  中有、两份 PDF 与卡片中无（fix1 重建 SVG 后未重渲染）。
- 做法：取渲染锁（13:32:42 取到，13:34:58 释放；等锁约 2 小时，锁在约 10 个代理间
  流转，两次 runtime 重启打断等待，均按规程重起、未动他人锁）→ `render.py` +
  `webpdf.py` 重生成 print + web + 8 张 cards；8 张 SVG + `.text.md` 渲染前后 SHA
  逐字节一致，源码未动。
- 核实：该句在 print/web 文字层第 327–328 行均在位；P3 卡片目检在位；print/web
  文字层逐字节一致（48,981 B）。门禁全绿：freeze baseline 8/8、diff +453/+16、
  p8 CLEAN 150/150、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、
  P8 最小字号 10.125 pt（与 round 2 数值相同）。
- 新三产物 SHA 见 §9。详见 `scratch-nl-es-rerender/FIX2-LOG.md`。
- 仍未定稿：须另一名校对员做 round 3 全量校对零问题方可定稿。

## 11. SYNC — core-nl build 13 同步（2026-12-05，见 SYNC-LOG.md）

- 同步内容：仅 Q36 一处（题干 "Rond 19:50 uur ___ wij samen (aftellen)."
  → "Rond 19:50 uur tellen wij samen ___ (aftellen)."，键 "tellen af" → "af"，
  gloss "aftellen: tellen af (verbo separable)" 不变）。F1/F2/F3 三项本版已与
  build 12 一致，逐项核对在位、未动（PSV 主场 4–0、Flower #7、3voor12 现在时；
  Q45 键 6、Q124 键 B 不动）。
- `.text.md` diff vs 同步前：仅 1 行（168，Q36），字节数不变（50,493，Q36
  题干 +7 字、键 −7 字相抵，与核心 build 13 同理）。
- 重渲染：渲染锁 `nl-sync-a-es-20261205T171310Z-pid24811`（5 秒紧轮询 241 轮，
  17:33:13Z 取锁，可用内存 1,301 MB ≥ 500 MB），`render.py` rc=0 + `webpdf.py`
  rc=0，17:34:26Z 释放（两处锁均验 token 后释放）。print/web 文字层
  `pdftotext -raw` 各 48,028 字节、逐字节一致（SHA
  d568ea25e50fd2102d3c29b0ebcb9458e71c384e09baf124f5afce5eb1b9a223；`-layout`
  各 108,774 字节、一致）。P8 最小字号 10.125 pt（397 spans，0 < 9.75 pt）。
- 门禁全绿：freeze baseline 8/8、freeze diff +453 拉丁串/+16 CJK（全 U+3000，
  与 §7 同值）、p8 CLEAN 150/150 keydiff=[137, 138]（翻译键重定向）、
  occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL（51 candidates）。
- 五层核实：新 Q36 题干在源码/SVG/print/web/`.text.md` 各 1 处，旧题干 0 处；
  P8 答案 36 印 "36. af —"；Q45 键现印 "45. 6 —"。
- 注意：round 3 的“定稿”结论针对同步前产物；本次同步改动 Q36 后，须另做一轮
  全量重校（另派），方可再次定稿。
