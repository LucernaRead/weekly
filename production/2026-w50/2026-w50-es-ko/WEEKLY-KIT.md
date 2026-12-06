# WEEKLY-KIT — La Lucerna · VOL.7 · 西班牙语 × 韩语读者版（W50，C 组）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：西班牙语（es）。
读者语：韩语（ko）。扩散版：西班牙语核心（`production/2026-w50/core-es/`，round2
零问题定稿）＋讲解层韩语原生重写。构建者自查本，不是最终定稿——最终定稿由独立
校对员复核。

## 1. 规格与扩散方法

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1。刊名 La Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，本构建未动）。
- 扩散方法：复制核心构建代码（`content12/34/56/7/8.py`、`bslib4.py`、`svglib.py`、
  `run.py`、`render.py`），用字面映射把核心讲解层（简体中文）逐条译成韩语
  （`map-ko.json`＋`extra-ko.json`，`apply_map.py` 按字符串 token 精确替换，
  并验 (a) 非映射字面与核心逐字节一致、(b) 无未映射 CJK 字面残留）。
  目标语正文（西班牙语）一字不动，见 §7 freeze 裁定。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 47 / B1 75 /
  B2 28。按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。
  按题型（韩语名）：문장 완성 47、객관식 51、단어 짝짓기 12、옳고 그름 판단 9、
  문장 만들기 7、문장 바꾸기 6、빈칸 채우기 13、번역 4、쓰기 1。范文 99 词。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测，SOP §1.1 下限 9.75 pt；低于
  11.25 pt 目标，按 §1.1 步骤 4 放行并记录；与核心同值）。
- 输出：print PDF `La-Lucerna-VOL7-es-ko.pdf`（CairoSVG 全量渲染，8 页，
  3,937,074 字节）；web PDF `La-Lucerna-VOL7-es-ko-web.pdf`（`tools/webpdf.py`，
  673,377 字节，文字层与 print 版逐字节一致，见 §7）；文本导出
  `2026-w50-es-ko.text.md`（SVG 导出，49,580 字节）；
  `ABSTRACT.txt`（韩语读者版摘要，一行，无 ASCII 双引号，见 §9）。

## 2. 逐版内容（与核心一致，讲解层为韩语）

内容、事实、日期、题量与核心 KIT §2 逐版相同（核心
`production/2026-w50/core-es/WEEKLY-KIT.md`），此处只记扩散层：

- P1 头版：栏名/讲解/词注/说明为韩语（헤드라인、바로 연습、이번 주 핵심 5가지、
  공식 개표 주간、결과는 아직、讲解｜… 공식 개표 · 해외 투표 · 당선 공표 ·
  절대과반수）；西班牙语正文、标题、TO-FILL 框与核心逐字一致。
- P2–P6：各版讲解、题型名、练习说明、图表注释为韩语；西班牙语文章、赛程表、
  结果表、图表数字与核心一致；TO-FILL 22 处原样保留（见 §6）。
- P7 精讲：三级语言点讲解、易错诊所点评、本周生词释义、读者园地编辑部说明、
  金句译注、下期预告说明为韩语；金句 8 条为本期正文原句（西班牙语），
  金句核查 8/8（正文 1 次＋P7 1 次）。
- P8 测评＋答案（38 题，A–H 与核心同结构）：题型名、答案分隔符为韩语
  （— 제 N 면 —）；答案 1–150 全数印刷，每题一句韩语简析；范文题标 ✓，
  范文 99 词。

## 3. 本周金句（与核心相同，见核心 KIT §3；韩语译注见 P7）

1. «El escrutinio general es del 4 al 7 de diciembre.»（P1）
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）
3. «El martes 8 es festivo en toda España.»（P2）
4. «El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»（P2）
5. «La tercera vela se enciende el domingo 13 de diciembre.»（P3）
6. «La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»（P4）
7. «GTA VI salió el 19 de noviembre de 2026.»（P5）
8. «Leer un resultado es leer también su fecha.»（P6）

## 4. 趋势 / 事实来源

与核心 KIT §4 相同（趋势池 `hidden_files/w50/trends/es.md`、大选约束、日期核实、
待核实三项、红线）。扩散版不新增事实、不改写任何事实；讲解层只解释核心已有内容。

## 5. 图片

与核心 KIT §5 相同（P1 编辑部线描投票箱、P3 1853 年 Teatro Real 照片 PD、
P7 祈祷书、P8 天鹅钢笔、顶栏三色蛾；CC-BY-SA 的 Congreso 照片与 Ponzano 狮子
仍排除）。图片文件随构建代码复制，未改动。

## 6. TO-FILL（待补填清单）

与核心 KIT §6 逐字相同：**「[TO-FILL]」字样共 22 处**（SVG、`text.md`、
PDF 文字层三处一致），数值槽位 17 个、标题/表头标记 5 个（P1 结果框 7 处、
P6 结果表 12 处、P4 赛果 3 处）。本版未预写任何一处；填数轮由协调员统一更新
核心＋全部版本＋重校。填数一致性要求（胜者须与 P6 正文一致，PP / Feijóo）
同样适用，见核心 KIT §6。

## 7. 构建命令与门禁输出（2026-11-30，构建＋接续核查两轮）

构建（上一任，15:42–15:45 渲染）：

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 需渲染锁，见 render_lock.sh
```

接续核查（本轮，未重渲染——产物与门禁日志逐项复核属实，见 §8）：

```sh
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg \
    --edition-svg production/2026-w50/2026-w50-es-ko/svg
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-es-ko/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 <重建核心 baseline>/svg/p8-ejercicios.svg \
    --edition-p8 production/2026-w50/2026-w50-es-ko/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-es-ko/svg
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 99 词；ALL DONE。
- `render.py`：print PDF 3,936,088 字节；web PDF 671,979 字节，文字层 49,836 字节；
  435 distinct chars，字体 Newsreader / Noto Sans CJK KR / Noto Serif CJK KR /
  UnifrakturMaguntia。
- `freeze.py diff`（vs 核心已发 SVG）：P1–P7 移除串均为中文讲解层（P1 44 移除中
  29 含 CJK，其余为重排断开的标点/数字碎片；P2–P7 同类，西班牙语正文句零移除），
  新增串为韩语讲解＋西班牙语引词（讲解中引用的西语词，如 el escrutinio general）；
  P8 移除/新增的西班牙语句为答案重编号所致（核心已发 P8 只印本版 38 题、编号
  1–38；本版印全卷 150 题、编号 1–150，句子本身相同）。**vs 重建核心 baseline
  （`freeze.py baseline` 从当前核心代码重跑，见下）P1–P7 同上；P8 差异仅为
  讲解语言。**
- `freeze.py baseline`（核心代码重跑，本轮复跑）：7/8 SVGs byte-identical；
  P8 DIFF——**不是本版问题**：核心已发 `svg/p8-ejercicios.svg`（13:56）只印
  本版 38 题（编号 1–38），而核心 PDF（13:23/13:24，文字层含 150 题答案、
  8 个 — PÁGINA — 分隔符）与核心 KIT §9 记录的 P8 哈希（e8c7d98f…，即重建值）
  均为全卷 150 题。系 13:56 有人单跑 `content8.py` 覆盖了核心 P8 SVG（单跑时
  REG 只有 P8 的 38 题）；核心 PDF 不受影响。本版未动核心任何文件，见 §8。
- `p8.py extract`：**150/150**（编号 1–150 连续无缺重）。
- `p8.py compare`：vs 核心已发 P8 SVG 为 **PARSE_FAIL（核心侧）**——核心已发
  P8 只有 38 条，工具要求 150 条，无法解析（见上条）；vs **重建核心 baseline
  P8：CLEAN**（missing=[]、extra_count=0、uncertain=[]；keydiff=[137, 138]，
  属翻译题答案本身为译句、按读者语重定向，工具说明 keydiff 仅作提示，不判失败）。
- `keycheck_fanout.py`（REG vs P8 印刷键）：印刷答案 149＋#62 键在第二行续行
  （keycheck 正则未接续行，报 MISSING；`p8.py` 计为 150/150，目检 P8 卡
  62. 行确有「— empezar → ha empezado」）；金句核查 8/8。两条 UNPARSED 外
  的韩语续行（간/음표를 쓰지 않아요 等）为答案折行，已核对无误。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- print/web PDF 文字层（PyMuPDF）：均为 47,994 字节，逐字节一致；均为 8 页。
- P8 答案最小字号：PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`extract_text2_fanout.py` 从当前 SVG 导出，48,775 字节、1,896 行；
  本轮从当前 SVG 重导比对，逐字节一致；TO-FILL 22 处。
- 渲染锁：本轮未补渲染，未取锁。上一任渲染（15:42–15:45）后已按合规脚本释放；
  合规 `render_lock.sh`（noclobber 原子创建、写完读回、存在即 10 秒轮询最多
  20 分钟、stale 仅 mtime 超 30 分钟且无 render.py 进程、放锁前验 owner）在
  `scratch-es-fanout-C/`，隔离测试 T1–T6 全过。如需补渲染，须用该脚本取锁，
  串行逐版、渲染前 `free -m` ≥500MB。

### C-1 同步重渲染（2026-12-01 11:21–11:22 UTC，见 §12）

- 改动：核心 fix1 两处（国王杯 1/16 决赛 15–17 日窗口）同步进本版源码；
  fix1 两行原样在位（`content12.py:94` M1、`content34.py:40` m1 CW-8，
  见 §12）；其余一字不动；Q75 `jugar` 完好。
- 构建：与 zh-tw 同一把锁（11:18:29Z 取得，见 SYNC-LOG）；`run.py` 全量重跑
  TOTAL 150，0 条 FLOW OVERFLOW / HEAD TOO WIDE；`render.py`（print
  3,936,769 字节；web 672,815 字节，文字层 49,874 字节）；`.text.md`
  从当前 SVG 重导，49,427 字节、2,652 行。
- 门禁（`run_gates_syncC1.py ko --baseline`，日志 `gates-ko.log` /
  `gates-ko.json`，见 §12）：`freeze.py baseline` **8/8** byte-identical
  （核心代码重跑与已发核心 SVG 逐字节相同；核心文件未被改动）；
  `freeze.py diff` rc=0（新增 CJK 3,404 字、新增拉丁串 96 条；与 Q75 轮
  唯一差分为 P3 的 fix1 m1 断行重排，见 §12）；`p8.py extract` 150/150；
  `p8.py compare` 对核心 P8 **CLEAN**（missing=[]、extra=[]、
  keydiff=[137, 138]，翻译题注释按读者语重定向，预期差异）；
  `occlusion_audit.py` 自检 OK，**0 flags**；栏头出框扫查
  （`sweep_text_overflow_syncC1.py`）**0 flags**；print/web PDF 文字层逐页
  相同（`pdftotext` 各 49,874 字节，逐字节一致）；P8 答案最小字号 10.125 pt
  （≥ SOP §1.1 下限 9.75 pt）；TO-FILL 22 处四处一致（SVG / `.text.md` /
  print / web）；C-1 旧串「el 16 y el 17」四处 0 命中，新串「del 15 al 17」
  P4 整串在位、P1 跨行折行在位（「del 15 al」＋次行「17.」）；Q75 `jugar`
  SVG 4 处、`jugando` 全版 0 命中。

## 8. 自校记录（构建者自查＋接续核查，SOP §8）

- 上一任进度核查（本轮复核，全部属实）：三版渲染 15:42–15:45 完成；ko 版
  内容映射、运行、渲染、门禁日志齐全；复用：ko 版 SVG/PDF/卡片/文本导出/
  ABSTRACT、freeze/occlusion/keycheck 日志、`map-ko.json`、`render_lock.sh`
  合规版；重做：无内容重做——本轮只做复核性重跑（freeze diff、p8 extract/
  compare、occlusion、print/web 文字层、P8 字号、文本导出重导比对），
  均未改动版面文件；新增：本 KIT、freeze-base2 重建核心 baseline 及
  p8-vs-baseline 比对（为核实核心已发 P8  stale 问题所做，见 §7）。
- 全文通读：`2026-w50-es-ko.text.md` 全 1,896 行逐版读过；150 题答案逐题重推
  （注册表 vs 印刷键，`p8.py` 150/150）；金句 8/8；TO-FILL 22 处三处一致。
- 8 版卡片目检（P1/P6/P7/P8 逐张看过；P2–P5 由 occlusion 0 flags＋freeze
  裁定＋金句核查覆盖）：P1 顶栏/目录/词栏、P6 结果表与图表、P7 金句与来信、
  P8 答案区均实际看过，无溢出、重叠、压页脚；韩语讲解层无简体中文残留
  （ko 版 SVG 仅剩 3 个汉字，均在 P1 三色蛾 SVG `<title>` 元数据内，与核心
  同文、不可见）；TO-FILL 框完整。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心文件；
  未预写 TO-FILL；`production/volumes.json` 未动。
- 定稿与否待独立校对复核，本构建不宣布定稿。

## 9. 最终文件（2026-12-05 fix2+fix4 同步重渲染后实测值，见新 §13；C-1 值见 §12、FIX1 值见 §11 保留为历史）

- `La-Lucerna-VOL7-es-ko.pdf`（print）：3,937,074 字节，SHA-256 a702587b52314a29f59e551a0cd04ef37d797d6a8f49904ddae3dfefd3fbfd55
- `La-Lucerna-VOL7-es-ko-web.pdf`（web）：673,377 字节，SHA-256 26d187c4ae0aba6127230e0ebd6cc24ee2228a5eca8c54ad67ed9c7c267711ba
- `2026-w50-es-ko.text.md`：49,582 字节，2,655 行，SHA-256 bdac141d26667bd046896ccd11a001c5c5e569419f23fb513ffcca026da545d0（2026-12-05 round4 D-new 手工并回后实测值，见 FIX-LOG.md；print/web/SVG 未动）
- `ABSTRACT.txt`：一行，韩语读者版摘要，无 ASCII 双引号。
- 8 张 `cards/*.png`（1950×2700）与 8 张 `svg/*.svg`（SVG 哈希 12 位前缀：
  P1 278ec07a1f02、P2 37ba8ca5c7c2、P3 b5c61867feff、P4 6554e2f7643f、
  P5 08ad0a2b0538、P6 ce6222b6871a、P7 08fa7de15e88、P8 f7d20f0e2cf0；
  仅 P1、P2、P3、P8 四页变——即本次同步四处，其余 4 页与改前逐字节相同）。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-es-ko/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fanout-C/`
  （run-2026-w50-es-ko-2.log、render-2026-w50-es-ko.log、freeze-2026-w50-es-ko.log、
  freeze2-2026-w50-es-ko.log/.json、p8-2026-w50-es-ko.log、p8c2-2026-w50-es-ko.log/.json、
  p8e2-2026-w50-es-ko.log/.json、occlusion-2026-w50-es-ko.json、
  occlusion2-2026-w50-es-ko.log/.json、keycheck-ko.log、reg-ko.json、
  freeze-base2.log、freeze-base2/build-copy/svg/、render_lock.sh）。

## 10. Q75 同步收尾（2026-12-01，核心 fix3 对齐，C 组）

- 改动（只改 Q75 相关）：`content56.py` 登记源 Q75 答案键 `jugando`→`jugar`、
  注释 `jugar → jugando`→`dejar de + 부정사`（注随讲解层语言译成韩语）；
  题头桥接句（L89）补 dejar de 提示：
  「동명사(-ando / -iendo)로 문장을 완성하세요. 단, dejar de 뒤에는 부정사가 옵니다.」。
  其余内容与 22 处 TO-FILL 不动；核心文件未动。
- 改后核验（五处一致）：P8 SVG、print 文字层、web 文字层、`.text.md` 均印
  `75. jugar — dejar de + 부정사`；`jugando` 全版 SVG / `.text.md` / 双 PDF
  文字层 0 命中；P5 SVG 桥接句全文在位；TO-FILL 精确计数 22 处，四处一致
  （SVG / `.text.md` / print / web）；其余 6 页 SVG 与改前逐字节相同。
- 重渲染：2026-12-01 02:08:08–02:10:46 UTC（合规锁 `es-sync-C`，单锁串行三版），
  `ALL 3 RENDERED OK 2026-12-01T02:13:35Z`；run.py 全量重跑 TOTAL 150，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE；P5/P8 卡片随之重生成
  （p5-juventud.png 694,538 字节，p8-ejercicios.png 1,385,797 字节）。
- 登记表：REG 由 run.py 全量重跑在进程内重建（版内无独立 registry.json 文件）；
  `scratch-es-fanout-C/reg-ko.json` 为 fanout 旧快照（仍印 `jugando`），未动，
  在 C 组红线范围外。
- 门禁复跑（2026-12-01 02:16–02:17 UTC，`run_gates_syncC.py`）：
  `freeze.py diff` rc=0（新增 CJK 3,407 字为韩语讲解层，新增拉丁串 93 条为
  读者语讲解＋答案注释，预期内；西班牙语正文冻结）；
  `p8.py extract` 150/150；`p8.py compare` 对 fix3 核心 P8 **CLEAN**
  （missing=[]、extra=[]、keydiff=[137, 138]，翻译题注释按读者语重定向，预期差异）；
  `occlusion_audit.py` 自检 OK，**0 flags**；栏头出框扫查
  （`sweep_text_overflow_syncC.py`）1 flag：P1 句末句号「.」
  （x=1892.7，y=1300，右缘 1897.4），P1 SVG 与改前逐字节相同，系改前已存，
  不属本次同步改动；print/web PDF `pdftotext` 49,885 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；
  `.text.md` 48,825 字节、1,898 行。
- 门禁日志在 `hidden_files/w50/scratch-es-sync-C/`（`gates-syncC.log`、
  `gates-ko.json`、`freeze-diff-ko.json`、`p8-extract-ko.json`、
  `p8-compare-ko.json`、`occlusion-ko.json`、`sweep-sync-C.log`、
  `SYNC-LOG.md`）；渲染日志 `render-all-sync-C.log`、`run-sync-C-ko.log`、
  `render-sync-C-ko.log`。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心文件；
  未做校对结论（round1 漏查 Q75 的重校由协调员另派）。

## 11. FIX1（2026-12-01，proofread-round2 M1 + m1 修复；详见版目录 `FIX1-LOG.md`）

- 改动（只改本版源码两处，核心未动）：
  M1 `content12.py:94`——P1 第 4 栏韩语说明行缩短为
  `다섯 가지 핵심: 숫자 조작 없이, 결과는 이번 호에.`（含义不变）；
  m1 `content34.py:40`——P3 图注 caption wrap 宽 CW → CW-8，图注文字一字未动、仍 3 行。
- 核心 P3 同款图注核查（只核查，未动核心）：核心 es 成品 P3 同一行、同一 bbox，
  右缘 1400.2pt = 1866.9px，**同样超框 4.9px**；列入填数轮核心修复清单。
- 重渲染：2026-12-01 08:15–08:17 UTC（合规锁 `es-ko-fix1-6922`，取锁前 fr-de-fix1 持有、
  其 PDF 出后释放；渲染前 available 793MB、磁盘 53G；渲染后立即放锁）；
  run.py 全量 TOTAL 150、0 溢出警告；render.py + webpdf.py 显式再跑；`.text.md` 重导。
- 修复实测：M1 句号右缘 **1845.0px**（改前 1897.5px），余量 17px；像素墨迹最右 1842px；
  m1 图注 L1 **1795.2px**、L2 **1845.7px**，全部收进 1862；旧文 `지어내` 全版 0 残留。
- 门禁（重渲染后）：freeze baseline **8/8** byte-identical；freeze diff rc=0（新增 CJK 3,404、
  拉丁串 98，P3 西语重排碎片即本次断行，裁定留 round3）；p8 extract **150/150**；
  p8 compare vs fix3 核心 P8 **CLEAN**（keydiff=[137, 138]，预期）；occlusion **0 flags**；
  栏头扫查 **0 flags**（含韩文音节区宽度实测）；print/web 文字层 `pdftotext` 各 49,876 字节、
  逐字节一致；P8 答案最小字号 **10.125 pt**；TO-FILL 22 处四处一致；8 卡全看过，
  P1 第 4 栏与 P3 图注已收进框内。
- 产物见 §9（已更新为 FIX1 值）。修完不等于定稿：须另派 round3 全量校对。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心文件；未预写 TO-FILL。

## 12. C-1 同步（2026-12-01，es-en round2 核心级 C-1，C 组）

- 依据：es 核心 fix1（`content12.py:145` P1、`content34.py:132` P4 两处
  `"el 16 y el 17"` → `"del 15 al 17"`；四源一致 15–17 日窗口；核心 proof4
  0 问题重新定稿，print SHA `a1e525d0…`）。
- 改动（只改两处源码）：`content12.py:145`：
  `Los dieciseisavos, el 16 y el 17.` → `Los dieciseisavos, del 15 al 17.`；
  `content34.py:132`：
  `Los dieciseisavos son el 16 y el 17 de diciembre` →
  `Los dieciseisavos son del 15 al 17 de diciembre`。其余一字不动；
  Q75 `jugar` 四处完好，`jugando` 保持 0 命中；TO-FILL 22 处原样保留。
- fix1 两行原样在位（改后核验）：M1 `content12.py:94` —— P1 SVG 内
  `다섯 가지 핵심: 숫자 조작 없이, 결과는 이번 호에.` 全句在位（D5 渲染按词
  拆为多个 `<text>` 元素，y=1300 同行）；旧文 `지어내` 全版 SVG 0 残留；
  m1 `content34.py:40` CW-8 在位，P3 图注
  `El Teatro Real en 1853, fotografiado por Charles Clifford…` 全文在位。
  栏头扫查 0 flags（含 M1 右缘），见下。
- 改后核验（四层一致）：旧串「el 16 y el 17」在 SVG / `.text.md` / print
  文字层 / web 文字层均为 0 命中；新串「del 15 al 17」P4 整串在位，
  P1 因栏宽折行分为「del 15 al」＋次行「17.」两行（SVG 逐元素核实），
  四层均在位；`jugar` SVG 4 处、`jugando` 全版 0 命中。
- 重渲染：2026-12-01 11:21–11:22 UTC（与 zh-tw 同一把合规锁，
  11:18:29Z 取得）；`run.py` 全量重跑 TOTAL 150，0 条 FLOW OVERFLOW /
  HEAD TOO WIDE；`render.py` 含 webpdf.py；`.text.md` 从当前 SVG 重导。
- `.text.md` 导出器说明：本次重导用 `scratch-es/extract_text2_w50.py`
  （本轮规定脚本，与 zh-cn、zh-tw 同）；Q75 轮旧版由旧版 fanout 导出器生成。
  与 Q75 轮文件逐字元比对（空白折叠后，相似度 0.9988）：除标题行、
  fix1 M1 句、两处 C-1 句外无内容增减——标题行由 `# 2026-w50-es-ko`
  变为 `# 2026-w50-es-es`（该脚本第 174 行写死核心 slug，三版皆同）；
  另有两行在本页内换位（P2「지역별휴일안내」、P6「la mayoría absoluta es 176」），
  文字本身不变；其余差异仅为折行位置不同（1,898 → 2,652 行）。
  未手改 `.text.md`。
- 门禁复跑（2026-12-01，`run_gates_syncC1.py ko --baseline`）：
  `freeze.py baseline` **8/8** byte-identical（核心代码重跑与已发核心 SVG
  逐字节相同；核心文件未被改动）；`freeze.py diff` rc=0（新增 CJK 3,404 字、
  新增拉丁串 96 条；与 Q75 轮唯一差分为 P3 的 fix1 m1 断行重排，
  西班牙语正文冻结）；`p8.py extract` 150/150；`p8.py compare` 对核心 P8
  **CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，翻译题注释按读者语
  重定向，预期差异）；`occlusion_audit.py` 自检 OK，**0 flags**；
  栏头出框扫查（`sweep_text_overflow_syncC1.py`）**0 flags**；
  print/web PDF `pdftotext` 各 49,874 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；TO-FILL 精确计数
  22 处，四处一致（SVG / `.text.md` / print / web）。
- 门禁日志在 `hidden_files/w50/scratch-es-c1-sync-C/`（`gates-ko.log`、
  `gates-ko.json`、`freeze-diff-ko.json`、`freeze-baseline-core.log`、
  `p8-extract-ko.json`、`p8-compare-ko.json`、`occlusion-ko.json`、
  `hashes-ko.txt`、`run-ko.log`、`render-ko.log`、`textdiff-ko.log`、
  `SYNC-LOG.md`）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心文件；
  未做校对结论——修完 ≠ 定稿，round3 全量校对由协调员另派（round3 须覆盖
  fix1 的 M1/m1）。

## 13. fix2+fix4 同步（2026-12-05，核心 fix2/fix4 对齐，C 组）

- 同步源：核心 fix2（2026-12-05 04:18 UTC，FIX2-LOG.md）+ fix4（2026-12-05 11:25 UTC，
  FIX4-LOG.md）；核心 round6 定稿（print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）。
  本版此前未同步 fix2/fix4（改前源码 7 处旧串全在位；本版 FIX1-LOG 是本版自己的 fix1——P1 韩语说明行与 P3 图注 CW-8 修复，不是核心同步；其中 P3 图注 CW-8 与核心 fix2 第四项同款，本轮改前已在位、不重复改）。
- 改动（只改核心层 6 行，其余内容与 22 处 TO-FILL 不动；核心文件未动）：
  - D3（`content34.py:25`）：《Trinidad》导演归属错——`de Paz Vega` →
    `de Laura Alvea y José F. Ortuño`（fix2）。
  - BREVES（`content12.py:148`）：LA RAE 简讯——旧行
    `El jueves 3 vota a su director: ¿renueva Muñoz Machado? (Página 3)` →
    `El jueves 10, nuevo director. (Página 3)`（fix4 改写，fix2 缩短版已并入）。
  - N1（`content12.py:186`）：P2 框题——`EL PUENTE, COMUNIDAD A COMUNIDAD` →
    `EL PUENTE`（fix2）。读者语 gloss `지역별 휴일 안내` 原样保留（PIL 量算新框题 advance 323.2px，框内余 ~81.3px）。
  - D4-1（`content34.py:23`）：P3 RAE 段重写——12-01 撤选、12-03 首轮无人过半、
    12-10 两人第二轮（fix4；逐字照搬核心）。
  - D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决
    `El jueves 10, la dirección se decide entre...`；注释按读者语译为
    「12월 10일 결선 투표에서 새 원장이 결정된다」（注的语言随讲解层语言）。
  - Q41 韩语注缩短（ko 专有，见 SYNC-LOG §2）：直译注「12월 10일 결선 투표에서 Fernández-Ordóñez와 Cebrián 중 새 원장이 결정된다」全串 507.7px、P8 答案栏占 2 行，而改前 ko P8-keys 仅余 18.1px（末行 span 下缘 1906.4pt，底限 1920pt），+1 行（约 20.9px）即溢出（ja 前例：余 2.4px 时溢出 30px）；注缩短为「12월 10일 결선 투표에서 새 원장이 결정된다」（全串 298.5px，1 行，与改前同行数），人名在题干西语选项与 P3 段中均在位。
  - P3 图注（`content34.py:40`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)`
    （fix2 第四项；任务书未单列、按核心现行源码照搬；ko 本版 FIX1 已先行改过，本轮核验在位即可）
- 改后核验（源码 + SVG + `.text.md` + print/web 文字层）：7 处旧串 0 命中
  （`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、
  `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、
  `dos tercios`、`El jueves 3 vota a su director`）；6 处新串各 1 处
  （`de Laura Alvea y`、`José F. Ortuño` 两半各 1 处——人名跨栏断开，两半顺序在位；
  `El jueves 10, nuevo director. (Página 3)`、`no se presenta a la reelección`、
  `segunda votación entre Inés`、`la dirección se decide entre`）；Q41 印 `41. B`；
  Q75 仍印 `75. jugar`，`jugando` 0 命中；TO-FILL 22 处四处一致。
  P3 图注首行右缘 1346.4pt（≤ 栏右缘 1396.5pt）；BREVES LA RAE 行
  下缘 1708.9pt（＜ 框底 1717.5pt）。
- 重渲染：2026-12-05 14:42–14:50 UTC（合规锁 `es-sync-c-fix24-35387-20261205T144200Z`，
  见 `render-all-sync-c.log`），`run.py` / `render.py` 均 rc=0，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150。
- 门禁（`run_gates_sync_c.py`，日志 `hidden_files/w50/scratch-es-sync-c/`）：
  `freeze.py diff` rc=0（对照 fix4 核心 SVG；新增 CJK 3,405 字、新增拉丁串 94 条，均为韩语讲解层，预期内；西班牙语正文冻结）；
  `p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、
  keydiff=[137, 138]，翻译题注释按读者语重定向，预期差异）；
  `occlusion_audit.py` 自检 OK、**0 flags**；`boxtitle_check.py` **0 DEFECT，0 OBSERVE**（N1 框题缺陷已清零，改前 +102.5px → 本轮 0 DEFECT）；
  `spill_sweep.py` **0 SPILL**；栏头出框扫查（`sweep_text_overflow_sync_c.py`）**0 flags**；
  print/web 文字层 50040/50040 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；
  `.text.md` 49580 字节、2656 行。
- 新产物 SHA/尺寸见 §9（print `a702587b…`、web `26d187c4…`、
  text.md `536847af…`）。SVG 哈希变化仅 P1、P2、P3、P8（预期）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；
  freeze baseline 未重跑（属核心重渲染，超出同步范围；p8 compare 已对 fix4
  实测核心 P8 做对照，extract 150/150）。
- 后续：修完不等于定稿——本版待重校（协调员另派），一整轮零问题方可定稿。

## 14. round4 D-new `.text.md` 手工并回（2026-12-05，见版目录 `FIX-LOG.md`）

- 修复：P6 表头后半句 `la mayoría absoluta es 176` 并回表头行（新 L1510
  `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`，全角空格分隔，与 zh-cn
  L1134 同款）；删除脱位单独行。只改 `.text.md`，未重渲染、未动源码/SVG/双 PDF。
- 核验：`verify_fix.py` ALL PASS（并回行在位、碎片单独行消失、其余内容逐行不变、
  TO-FILL 22 处、print/web P6 文字层单行一致、PDF/SVG 未动）。
- 新 `.text.md` SHA/尺寸见 §9（`bdac141d…`、49,582 字节、2,655 行）。
- 警告：未修导出器，下次重导出会再次丢失本修复——重导出前须先修导出器（治本另派）。
- 修完不等于定稿：待另派第 5 轮全量校对。
