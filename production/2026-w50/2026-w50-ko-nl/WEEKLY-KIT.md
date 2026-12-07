# WEEKLY-KIT — Lucerna KOREAANS WEEKBLAD VOL.7 · 韩语扩散版（W50，读者语：荷兰语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：韩语（ko）。读者语：荷兰语
（Dutch）。本版为 ko 核心（`production/2026-w50/core-ko/`）的扩散版：韩语正文一字不动
（freeze diff + freeze baseline 见 §7），讲解层（题目讲解、词汇注释、语法点、范文点评、
读者园地说明等一切面向读者的解释文字）按读者母语荷兰语原生重写。构建者自查本；
round1、round2 均已做过：round2（2026-12-05 17:40–19:35 UTC）未定稿（L2/L4 两项轻
缺陷）；fix1（2026-12-05 18:04–19:01 UTC）已修 L2/L4 并于 18:53 重渲染，门禁 21/21
通过（见 §9 与 `scratch-ko-nl-fix1/FIX1-LOG.md`）；round3（2026-12-05 19:13 UTC，针对 fix1 后新三产物全量重校）FINAL，0 blocking、0 minor，已定稿（见 `proofread-round3.md`）。
【补记 2026-12-05 19:15 UTC：round3 落地时扫员正在改 KIT，两行滞后，现按 proofread-round3.md 订正。】
【补记 2026-12-05 20:36 UTC：原图瘦身重渲染已落地（print 8,905,978 B、web 3,170,651 B，新 SHA 见 §1/§9，旧值留括号内）；round3 定稿结论仅针对瘦身前产品，瘦身后产品须重校，当前状态为“瘦身重渲染后待重校”，不得视为已定稿。】
【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：原句“最终定稿由独立校对员复核
（round1 另派）”已过期，按 `proofread-round1.md` / `proofread-round2.md` 与
FIX1-LOG.md 订正。】本 KIT 为构建记录（§1 规格、§7 构建命令
与门禁输出、§8 自校记录、§9 最终文件）；逐版内容、趋势来源与图片授权（§§2–6）不在本次
构建任务范围内，未写入。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f）。刊名 Lucerna（韩语无冠词，不加冠词，SOP §1）。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。页脚行（`bslib4.py:67`）：
  「Lucerna　KOREAANS WEEKBLAD VOL.7　Teksten in het Koreaans　Uitleg in het Nederlands」。
  字体（P1 SVG 实测）：Newsreader（拉丁讲解层）×613、Noto Serif CJK KR（韩语正文）×417、
  Noto Sans CJK KR ×100、UnifrakturMaguntia（刊头）×1。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`、
  `textmd.py`、`registry.json`。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 51 / B1 72 / B2 27。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：
  invullen 48 / meerkeuze 52 / combineren 16 / gatentekst 13 / zinnen bouwen 8 /
  omzetten 4 / juist of onjuist 4 / vertaling 4 / schrijven 1。范文 156 字（核心实测，
  扩散未动）。P1 主头条（韩语）：「12월 11일 금요일 — 네 가지 소식이 한 번에」。
- P8 答案最小字号：9.75 pt（PyMuPDF 实测，P8 全页最小 span 与答案区 y>900 最小 span
  同为 9.75 pt；恰为 SOP §1.1 下限 9.75 pt，低于 11.25 pt 目标，按 §1.1 步骤 4 放行并
  记录；核心同值待核——ko-ja 同值为 9.975 pt，本版低 0.225 pt）。
- 输出：print PDF `Lucerna-VOL7-ko-nl.pdf`（CairoSVG 全量渲染，8 页，8,905,978 字节——
  瘦身前 67,482,995 字节；SHA-256
  `f24b8da97b562c4b0f913c0a97b7af1818b640a3d07deb6920b371a79a1222b2`，瘦身前
  `cb4f5b3aa81d3e5ba12a5032ee76f86e077216cbacfe1c32346a8e6346b8eae0`）；web PDF
  `Lucerna-VOL7-ko-nl-web.pdf`（`tools/webpdf.py`，文字层 `-raw` 51,567 字节，与 print PDF
  文字层逐字节一致，3,170,651 字节 < 7MB，瘦身前 3,714,294 字节；SHA-256
  `4f41c890fcced8f80683b1136948d1ef8b1b3684f1ebf9366a849ec9abe470b2`，瘦身前
  `1a20572c916ae09cfb040f0591f61368489691fa545764b9314c23b4ba8ff52c`）；文本导出
  `2026-w50-ko-nl.text.md`（源码导出，42,231 字节，含 Answers 附录 150/150；SHA-256
  `83906d12ec2eb4dc4a88a1f8880da59f01cd49747cca4b16a8a7d9066e009300`，瘦身前后未变）；`ABSTRACT.txt`
  （荷兰语读者版摘要，532 字节，SHA-256
  `4e43fda569c2c077986cd328b55fa85971ea353e6b3c531e24a6f4adf791253a`，见 §9）。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：本行原记 fanout-C 旧尺寸（print
  67,481,794 B、web 3,710,933 B、文字层 52,372 B、文本 41,826 B），自 sync-B 起过期；
  已按本次 `sha256sum` + `stat` + `pdftotext -raw` 盘上实测改为 fix1 重渲染后现值，
  与 §9 一致。】

## 7. 构建命令与门禁输出（2026-12-05，ko-fanout-C）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ko-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Lucerna-VOL7-ko-nl-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w50-ko-nl 2026-w50-ko-nl.text.md "# VOL.7 · Korean text · Dutch explanations"
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-C/append_answers_c.py . nl 2026-w50-ko-nl.text.md
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/2026-w50-ko-nl --core-svg production/2026-w50/2026-w50-ko-nl/svg --out <scratch>/nl/freeze-nl-C --json <scratch>/nl/freeze-baseline-nl-C.json
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-ko/svg --edition-svg production/2026-w50/2026-w50-ko-nl/svg --json <scratch>/nl/diff-nl-C.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-ko-nl/svg/p8-siheom.svg --total 150 --json <scratch>/nl/p8-extract-nl-C.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-ko/svg/p8-siheom.svg --edition-p8 production/2026-w50/2026-w50-ko-nl/svg/p8-siheom.svg --total 150 --json <scratch>/nl/p8-nl-C.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-ko-nl/svg --json <scratch>/nl/occl-nl-C.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-ko-nl --json-dir <scratch>/nl/boxtitle-nl-C/
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-ko-nl --json-dir <scratch>/nl/spill-nl-C/
```

- 渲染锁 `render_nl.sh`（tools 侧 `tools/render.lock.d` noclobber 原子取锁、读回验 token、
  释放前验 token；取锁前先读 goals 侧 `hidden_files/w50/render.lock.d`，活 agent 持有
  时等其释放；1 秒紧轮询，20 分钟 cap）：04:34:10Z 启动，923 秒后 04:50:02Z 取锁
  （取锁时可用内存 1,266 MB ≥ 500 MB 门），04:52:31Z 释放，rc=0。等锁期间双锁先后被
  it-en-fix1b、it-sync-B-nl、de-zh-cn-fix3b、core-fr-telethon-fix、fr-q63-fix-ja/ko、
  en-sync-B-ru、it-sync-A、en-sync-C-zh-tw 持有；04:49:39Z w50 侧锁空出后下一轮即取到
  tools 锁。先前 5 次 nl 渲染尝试（12-02 三次、12-05 01:12/01:33 两次）均 20 分钟
  cap 超时未取到锁，本次为首次成功渲染。
- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 51 / B1 72 / B2 27（`run-nl.log`）。Flow 末端：P1 headline
  1706/1828、P1 quiz 2491/2540；P2 ex 2309/2580；P3 ex 2113/2580；P4 ex 2053/2580；
  P5 ex 2284/2580；P6 ex 2224/2580；P7 col3 1831.7；P8 ex 531/1252、P8 keys 2191/2540。
  范文 156 字。
- `render.py`：print PDF 67,481,794 字节；8 张 cards（1950×2700）。
- `webpdf.py`：web PDF 3,710,933 字节，文字层 52,372 字节；549 去重字符；字体按当期用字
  裁切（Newsreader Regular/Bold/Italic、Noto Sans CJK KR Regular/Bold、Noto Serif CJK KR
  Regular/Bold、UnifrakturMaguntia）。
- `freeze.py baseline`：**8/8** SVG 逐字节相同（重跑构建复现；`freeze-baseline-nl-C.log`；
  哈希与 12-02 旧跑逐字节一致）。`freeze.py diff`（核心 SVG vs 本版 SVG，
  `diff-nl-C.json`）：新增 CJK 字符 10 个，全为韩文（월/일/시/수/정/어/청），无汉字、
  无假名——均为荷兰语讲解层引用的韩语词（词汇注释、语法点，如 성적표、퀴즈、포근하다、
  넣었어요、이겼어요），逐项核实；新增拉丁串 416 条为荷兰语讲解层（抽查：Antwoorden op
  pagina 8、Bliksemquiz、Hoofdnieuws、KOREAANS WEEKBLAD VOL.7）；删减串 663 条为核心
  中文讲解层，按构造预期。韩语正文冻结（freeze baseline 8/8 为更强核查）。
- `p8.py extract`：150/150。`p8.py compare`：**CLEAN**（missing=[]、extra_count=0、
  keydiff=[137, 138, 139]——E 翻译题三题的键由中文译文变为荷兰语译文，按构造预期，
  与核心逐题对照一致）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**（`occl-nl-C.json`）。
- `boxtitle_check.py`：**0 DEFECT、0 OBSERVE**（95 titles、1,065 body lines，
  `boxtitle-nl-C.log`）。注：工具实际用法为 `<edition-dir> --json-dir DIR`（KIT 旧文
  的 `--json` 写法已失效，见 scratch 修正记录）。
- `spill_sweep.py`：**0 SPILL**（53 boxes、397 candidates、397 OBSERVE，
  `spill-nl-C.log`）。
- print/web PDF 文字层：`pdftotext` 各 52,372 字节，`cmp` 逐字节一致
  （`print-nl-C.txt` / `web-nl-C.txt`）。
- P8 答案最小字号 **9.75 pt**（PyMuPDF 实测，P8 全页最小 span 与答案区 y>900 最小
  span 同为 9.75 pt；恰为 SOP §1.1 下限，见 §1）。
- 文本导出：`textmd.py` 546 项，8 页；`append_answers_c.py` 附录 Answers 150/150
  （8 页分组，Pagina 标签；写作题 150 为 ✓ 模范文注记）。注册表核实（`regcheck.py`，
  因任务禁令未跑 `dump_reg.py`）：run.py STATS 与盘上 `registry.json` 聚合逐项一致
  （级别/版/题型）；p8 extract 键 1–149 与注册表键逐项一致；extract 150 为 ✓；
  附录 distinct 150（`regcheck-nl-C.log`，REGCHECK-OK）。
- 8 卡目检：P1–P8 逐卡读完（见 §8），无溢出、重叠、压页脚、断行、豆腐块。
- 泄漏扫描：`TO-FILL` 在 8 个 SVG 与 `.text.md` 中均为 0 处。

## 8. 自校记录（构建者自查，SOP §8）

- 接手时状态（2026-12-05 04:34 核实，审计 01:30–02:45 UTC 定性 NEEDS-RENDER）：源码齐
  （content12/34/56/7/8、run.py、render.py、textmd.py、registry.json）；8 SVG 在盘
  （12-02 21:37–21:39）；无 PDF、无 `.text.md`、无 KIT；`ABSTRACT.txt` 在盘（单行、
  无 ASCII 双引号，见 §9）。另：scratch 已有 12-02 与 12-05 01:10–01:15 的旧门禁
  日志（freeze baseline 8/8、p8 CLEAN、occlusion 0、boxtitle 0、spill 0），本轮全部
  门禁在渲染后重跑并引用本轮日志，旧跑只作佐证。
- 8 卡目检（2026-12-05 04:53 逐卡读完）：P1 头版栏位、数字框、快问与 Bliksemquiz
  完整，照片图注+出处在位；P2 김장 달력四框与练习 A–D 完整；P3 文化页照片、달력与
  练习完整；P4 体育页照片、四框赛程与练习完整；P5 AAA 页与练习完整；P6 概率表
  50/40/10 与 40/40/20 完整，首栏断句「대설 안전안내문자는 11월 23일부터」跨栏续接，
  与核心一致；P7 三栏语法 + 易错诊所 + 金句 8 条 + 下期预告完整，김치 사진在位；
  P8 测评 A–H 与答案区 150 条完整，范文 156 字在位，滑雪照片在位。无溢出、重叠、
  压页脚、断行、豆腐块。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；未跑 `dump_reg.py`（任务禁令，注册表以 regcheck 核实代替）。
- 本版 round1（2026-12-05，未定稿）与 round2（2026-12-05 17:40–19:35 UTC，未定稿，
  L2/L4 两项轻缺陷）均已做过；fix1（2026-12-05 18:04–19:01 UTC）修 L2/L4 并重渲染
  （§9），门禁 21/21 通过；round3（2026-12-05 19:13 UTC，针对 fix1 后新三产物全量重校）FINAL，0 blocking、0 minor，已定稿（见 `proofread-round3.md`）。
  【补记 2026-12-05 19:15 UTC：round3 落地时扫员正在改 KIT，两行滞后，现按 proofread-round3.md 订正。】
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：原句“本版 round1 独立校对另派”
  已过期，按 `proofread-round1.md` / `proofread-round2.md` 与 FIX1-LOG.md 订正。】

## 9. 最终文件（2026-12-05 20:36 UTC 实测值，瘦身重渲染；括号内为瘦身前 fix1 值）

- `Lucerna-VOL7-ko-nl.pdf`（print）：8,905,978 字节（瘦身前 67,482,995 字节），SHA-256 f24b8da97b562c4b0f913c0a97b7af1818b640a3d07deb6920b371a79a1222b2（瘦身前 cb4f5b3aa81d3e5ba12a5032ee76f86e077216cbacfe1c32346a8e6346b8eae0）
- `Lucerna-VOL7-ko-nl-web.pdf`（web）：3,170,651 字节（瘦身前 3,714,294 字节），SHA-256 4f41c890fcced8f80683b1136948d1ef8b1b3684f1ebf9366a849ec9abe470b2（瘦身前 1a20572c916ae09cfb040f0591f61368489691fa545764b9314c23b4ba8ff52c）
- `2026-w50-ko-nl.text.md`：42,231 字节，SHA-256 83906d12ec2eb4dc4a88a1f8880da59f01cd49747cca4b16a8a7d9066e009300（瘦身前后未变）
- `ABSTRACT.txt`：532 字节，单行，荷兰语读者版摘要，无 ASCII 双引号，SHA-256 4e43fda569c2c077986cd328b55fa85971ea353e6b3c531e24a6f4adf791253a
- 8 张 `cards/*.png`（1950×2700）：p1-pyoji.png 1,349,367（瘦身前 1,409,822）；p2-saenghwal.png 1,129,562（瘦身前 1,161,849）；
  p3-munhwa.png 1,135,953（瘦身前 1,168,656）；p4-seupocheu.png 958,781（瘦身前 988,005）；p5-cheongnyeon.png 989,541；
  p6-gipi.png 922,414；p7-mal.png 1,787,917（瘦身前 1,955,299）；p8-siheom.png 1,284,210（瘦身前 1,335,762）。p5/p6 未变（无图页）。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SHA-256，瘦身重渲染后）：
  - p1-pyoji.svg: 262b71e837bdacc4007ece07a5bf87e32462d3d32a19c45e8eafb72f97a98d1f（瘦身前 443cbe497b910c23920d8e99ddcc19784b279d89e1b89478056d16faf7513b8c）
  - p2-saenghwal.svg: d2e647e07c56dcc9186e5e0dbfb90db33e8c56a8f777fb7ac1a96d0c14d19095（瘦身前 764d4fe918269b71d58595dae31ad38df8c7825390ce2f73a5132756be5e5176）
  - p3-munhwa.svg: 02e594ef0801161599df86aa4e419692cc2f6090853ee77cf65a4e2ae15409c9（瘦身前 658db4e12865f8c0c616d9b755a79d7e96c35ed0c299ca7fb4e086f8e60cd632）
  - p4-seupocheu.svg: 1d1aa81694979a0b32a3994d9c2914241024157c5df096f77bc7c4b7e49b35e9（瘦身前 a502f029045403bee1e736dea34cfd182fc50f2af3372583038f7a33e3731845）
  - p5-cheongnyeon.svg: 72d389f777ae717cd08f91ddcd57c2b590c8660047d51d302f1887a391d2e9d3（未变）
  - p6-gipi.svg: 6641f4d3a464d17fb961875fb0226b9cbd527f0f277d306b4aff195259f7ce57（未变）
  - p7-mal.svg: a63a677eab325a7d077afa7f5b5a3da5104cce34f96818821c387aad8de424d1（瘦身前 a4328cb1577b8f7f92f53a53533b02f97d96c3ce0f9e3a5ae18ce201483f8043）
  - p8-siheom.svg: 9a3299aeecfd1397812262d15bb102aa802a3570c0d9afbf9cb84f4edab2a421（瘦身前 13e94b529ac9c134737ef89f549020cf76ff98618b96049e446170d72374e2d9）
- `registry.json`：150 条（盘上文件，12-02 导出；与 run.py 注册表一致，见 §7 regcheck）。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-ko-nl/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-C/`
  （`render-nl.log`、`run-nl.log`、`webpdf-nl.log`、`lock-wait-nl.log`、
  `nl/gates-nl-C.log`、`nl/freeze-baseline-nl-C.log`、`nl/diff-nl-C.json`、
  `nl/p8-nl-C.json`、`nl/occl-nl-C.json`、`nl/boxtitle-nl-C.log`、`nl/spill-nl-C.log`、
  `nl/print-nl-C.txt`、`nl/web-nl-C.txt`、`nl/p8size-nl-C.log`、`nl/regcheck-nl-C.log`、
  `textmd-nl.log`、`append-nl.log`）。fix1（L2/L4 修复）渲染与门禁日志在
`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-nl-fix1/`
（`FIX1-LOG.md`、`render-ko-nl.log`、`run-ko-nl.log`、`gates-ko-nl.log`、
`gates-ko-nl.json`、`products-after-ko-nl.sha`、`svg-after-ko-nl.sha`）。

## 10. 原图瘦身（2026-12-05，ko-it/ko-pt 先例；瘦身重渲染后待重校）

- 原因：原图合计 12,691,329 B，入仓尺寸超约 5MB 门。方法：6 张原图按现版印版
  `pdfimages -list` 实际放置尺寸、A4×150 PPI、q80、LANCZOS 重编码（目标尺寸见
  `SLIM-LOG.md` §1，与 ko-it/ko-pt 逐项相同）；assets 合计 12,691,329 B → 244,835 B。
  母带未动（瘦身写新 inode，core-ko 与 ko-ru 仍指原 inode，SHA 已验一致）。
- 重渲染：2026-12-05 20:33:44Z 取共享渲染锁（等锁 461 次轮询，约 7 分 49 秒；其前
  ko-ja-slim、ko-pt-slim 依次持有），20:36:18Z 渲染完并释放锁，render_rc=0。
  `run.py` rc=0，0 条 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE，TOTAL 150；
  `registry.json` 瘦身前后 SHA 不变（`59bc29fec412332211ee06e3c28ec71ce99befb007a4738a17a141dc3317c13e`）；
  `.text.md` 重导出与在盘文件逐字节相同，未动在盘文件。
- 新三产物（§1/§9 已更新）：print 8,905,978 B，SHA-256
  `f24b8da97b562c4b0f913c0a97b7af1818b640a3d07deb6920b371a79a1222b2`；web 3,170,651 B，
  SHA-256 `4f41c890fcced8f80683b1136948d1ef8b1b3684f1ebf9366a849ec9abe470b2`；文本导出
  42,231 B，SHA-256 `83906d12ec2eb4dc4a88a1f8880da59f01cd49747cca4b16a8a7d9066e009300`（未变）。
  入仓尺寸估算 3,712,218 B（≤ 约 5,000,000 B，过门）。
- 门禁（瘦身后重跑，`scratch-ko-nl-slim/gates-slim.log` + `gates-slim-supplement.json`）：
  freeze baseline 8/8；freeze diff 新增 CJK 字符 10 个（与 fanout-C 一致）；p8 extract
  150/150，compare CLEAN（keydiff=[137, 138, 139]）；occlusion 0 flags；boxtitle
  0 DEFECT、0 OBSERVE（95 titles、1,113 body lines）；spill 0 SPILL（53 boxes、388 candidates）；
  check_core rc=0（phrases verbatim、orphan 0）；check_gloss rc=0（gloss fails 11，与
  fix1 前一致）；print/web 文字层 PyMuPDF 逐页一致 8/8（各 83,332 字节）；P8 最小字号
  9.75 pt（print/web 同值）；Answers 附录 150/150；无 TO-FILL/TODO/FIXME、无 VOL.6/W49 泄漏。
  注：`run-gates-slim.py` 门 9 撞 ko-pt 文件名抄写 bug（`Lucerna-VOL7-ko-pt.pdf` 不存在，
  exit 1，`gates-slim.json` 未写出），门 9–11 由内联补跑（同法、ko-nl 文件名）补齐；
  脚本本身未改。另：门 11 正则把每页组首题漏数（`— 1. ` 不合 `(^|· )`），原文 142 改按
  破折号感知重数得 150/150，附录无缺。
- 核验（`scratch-ko-nl-slim/verify-slim.log` + `verify-slim.json`）：文字层三模式
  print/web 均与瘦身前基线逐字节相同（default `775cae5aaf498b915a363b418a427101`、
  layout `44d2b91260897865c9ed97af7010dd6c`、raw `33aa4277746e5bd6fb3c20d179b8ab4c`，
  逐页 8/8）；`.text.md` SHA 与瘦身前相同；150dpi 渲染差 print p1 0.001506 / p2 0.000667 /
  p3 0.000415 / p4 0.000573 / p5 0.000000 / p6 0.000000 / p7 0.003216 / p8 0.000303，
  web p1 0.000935 / p2 0.000389 / p3 0.000223 / p4 0.000363 / p5 0 / p6 0 / p7 0.001763 /
  p8 0.000239——图外差全页均为 0.000000，超 0.0005 门的部分全在图内（纯降尺寸柔化，
  与 ko-en 先例同类）；P1/P7 全页 + P7 照片 100% 裁切目检：图文无可见差异、无伪影，
  按 A4 肉眼无差别标准通过。无图页 p5/p6 渲染差为 0。
- 状态：瘦身重渲染后待重校——round3 定稿结论仅针对瘦身前产品，须另派校对重校瘦身后
  三产物后方能定稿。未跑 `dump_reg.py`（本版 fanout-C 禁令）；未 commit、未 push、
  未跑 lint --write。日志见 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-nl-slim/`
 （`SLIM-LOG.md` 在版目录；`render-slim.sh`、`run-gates-slim.py`、`verify-slim.py`、
  `gates-slim.log`、`gates-slim-supplement.json`、`verify-slim.log`、`verify-slim.json`、
  `products-after.sha`、`svg-after.sha`、`before/`、`after/`）。

## core fix6 + evening-fill 同步 (2026-12-06/07, sync agent; 渲染 2026-12-07 02:47–03:02 UTC, 门禁 03:17:34Z)

- 依据：core-ko print `c8b53628d13cd78e` (68,918,442 B), web `0ef3f23088b6c821`, text `533ab23c354fcdbc`。同步内容与核心逐字一致：fix6 时态修正（E1–E5：발매됐어요/나왔어요/개봉했어요；Q67/Q73/Q81 stems，键不变，Q81 键文本本身改）、P5 标题「인기상과 본상이 정해졌어요」、AAA 본상 box（Day-1 대상 + Day-2 대상：TXT/CORTIS/NMIXX/박지훈/김유정/변우석；fix6b 压缩 + trims：去 Disney+ 句、EXO/HUI 短语）、Final A 填数（대전 3-1 울산，강원 1-1 FC서울，전북 2-1 인천；서울 74，대전 59，울산 57，강원 55 (50 GF)，전북 55 (49 GF)，인천 52）、ACL pending 行（서울·대전 본선 직행 확정；울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요；pass-2 trim 去日期）、강등 pending 行、F1 恢复句「장원영은 여섯 번째로 사회를 봤어요」+ Q71 봤어요、F2「12월 18일까지」（正文/日期 box/Q90 选项 A；Q90 注：uiterlijk 18 december）。
- 先前修正存活（渲染后 grep 核实）：fix5 同步（Final B、Q55/Q64/Q118 键与注）全在；textmd.py D-标题修补未动；content12/7/8 未动。
- 产物：印版 `Lucerna-VOL7-ko-nl.pdf` 8905611 字节，SHA-256 `baff9fdbe0827139ffd9fd8990260c53c8338e1bfe7c5b0ffc84025dca9babef`；网版 `Lucerna-VOL7-ko-nl-web.pdf` 3172293 字节（< 7 MB），SHA-256 `5279298ce25632b53b26417c2921f9ffbdd8e23281dee573be28919e24c59481`；文本导出 `2026-w50-ko-nl.text.md` 42474 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `fc57a3aba4f91054197bc85d62cfec45b73e500d3c7fde5a492ea80f338c5700`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52829/104527/51809）。
- 门禁（`hidden_files/w50/scratch-ko-sync-dec06/run-gates-sync.sh nl`，gates-nl.log，全绿 RC=0）：freeze diff 仅 P3/P4/P5/P6/P8 变化 {P3(2,6) P4(51,27) P5(45,33) P6(2,4) P8(4,4)}（P1/P2/P7 零）；p8 compare CLEAN，keydiff=[81]（预期 Q81 键改）；keycheck mismatches [81, 133, 134, 135, 138, 150]（均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致；Q81 亦仅注截断）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core 0 miss；check_gloss 11 miss（既有假阳性集）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.75pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 各版均有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 fill pass-2 相同：末列 gloss box 被 clamp 在 y=1180，end y 恒为 1278；occlusion 0 为准，无重叠、无截断）。印版大小因既有 assets 而异（ko-de/es 全分辨率原图约 67.5 MB；ko-en/fr/it/nl/pt 瘦身后约 8.9 MB；ko-ja 14.4 MB）——渲染忠实嵌入既有 assets，本轮未动 assets。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。

## FIX-B (B1/B2) 同步 (2026-12-06/07, sync-B agent; 渲染 2026-12-07 04:52:14 UTC, 门禁 05:13:13Z)

- 依据：core-ko FIX-B print `de39456d1019b928` (68,918,710 B), web `8b81430867502656`, text `81ffe41d0213b0b2`。同步内容与核心逐字一致（content34.py 仅 3 处）：B1 P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 引文 content7.py:123 的唯一原文来源，本版引文本就存在）；B2a :138 ACL tuple「본선 직행 확정」→「본선 진출권 확정」；B2b :139 강등 tuple（最终 1 行式）「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（2 行式未用——fix run 1 已证其 +27px 压坏 ru P4）。其余源码未动。
- 产物：印版 `Lucerna-VOL7-ko-nl.pdf` 8905882 字节，SHA-256 `3262335fe67f3de327d7ae2b657206b60d1b745529bb3457f53b9ff533dbda6f`；网版 `Lucerna-VOL7-ko-nl-web.pdf` 3172557 字节（< 7 MB），SHA-256 `ce570b895fb7fd19f896400c219ed45bc2584a47dfe8bf168efff7ea89439943`；文本导出 `2026-w50-ko-nl.text.md` 42540 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `d08a898a571fa5c9323f3b5d1e4ffcc2b402ad753e391767e72656ba52192e75`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52895/104684/51875）。
- 门禁（`hidden_files/w50/scratch-ko-syncB-dec06/run-gates-syncB.sh nl`，gates-nl.log，全绿 RC=0）：freeze baseline prefix deleted by another agent before gates (see SYNC-LOG) — substitute P4-only SVG text check PASS (9/9): B1/B2a/B2b new strings on P4 only, old strings absent everywhere, P7 quote count 1; prefix p8 compare skipped, self-compare CLEAN keydiff=[]；keycheck mismatches 6 [81, 133, 134, 135, 138, 150]（与 8-sync 集完全一致，均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core gloss 0 失败、phrases verbatim True、orphan 0；check_gloss 11 miss（8-sync 既有名义值）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.75pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 FIX-B run 2 相同：末列 gloss box 被 clamp 在 y=1180；occlusion 0 为准，无重叠、无截断）。本次重渲染使 8-sync 产物上所授 FINAL（如有）失效，须独立重校。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。
