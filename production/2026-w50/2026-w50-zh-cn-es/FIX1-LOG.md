# FIX1 修复记录 — 2026-W50 zh-cn × es（2026-12-05）

修复员：W50 zh-cn-es fix1。针对 proofread-round3.md（2026-12-05 11:35，本版首个本版范围全量校对）
的 11 项缺陷（R-01–R-11）+ 1 项轻微（M-01）。
根因：本版源码与印品只同步了核心 FIX4 的人名（`content34.py` 2026-12-05 10:15），
核心 FIX（2026-12-01）与 FIX3（2026-12-01 20:13）的其余改动从未同步进本版；
另有两处版自身版式缺陷（P5 框题右溢、P1 截稿框溢出）。
修法全部按核心现行文本逐项照搬，西班牙语注释按核心英文注译成西语（与 nl/it 同款做法），无自发明文案。

## 1. 源码改动（13 处，2026-12-05 11:36 UTC 落地；R-11 第二刀 13:03 UTC，见 §4）

| # | 来源 | 位置 | 改前 → 改后 |
|---|---|---|---|
| 1 | R-01 | content34.py:26 P3 正文 | 「亨利·卡甘和菅井贤藏」→「亨利·卡根和硖合宪三」（接手时已在源码，10:15 同步；本轮核实后随整期重渲染） |
| 2 | R-02 | content34.py:131 P4 正文 | 「到2027年6月6日结束」→「到2027年4月7日结束」 |
| 3 | R-02 | content34.py:222–223 Q54 + P8 答案 54 | 题干「到2027年6月___日结束」→「到2027年4月___日结束」；键 6→7；注 `La temporada regular termina el 6 jun. de 2027.` → `La temporada regular termina el 7 abr. de 2027.` |
| 4 | R-03 | content34.py:147 赛程 12月8日 + content12.py:79 P1 日历 | 「山东–浙江」→「山东–广厦」；「山东对浙江」→「山东对广厦」 |
| 5 | R-04 | content34.py:148 赛程 12月9日 | 「北京–福建」→「北控–福建」；行末补「浙江–宁波」（当日 7 场） |
| 6 | R-05 | content34.py:150 赛程 12月11日 | 「第11轮 — 12月11日星期五 20:00」→「第12轮 — 12月11日星期五 20:00」 |
| 7 | R-06 | content34.py:138 P4 Notes 栏 | `lúncì 轮次 — una jornada` → `sàichéng 赛程 — el calendario` |
| 8 | R-07 | content7.py:57 Q112 + P8 答案 112 | 键「数据」→「数字」；注 `shùjù — números medidos, no afirmaciones.` → `shùzì — los números; mira primero los números, luego las afirmaciones.` |
| 9 | R-08 | content8.py:94 Q149 + P8 答案 149 | 选项 `(A. 预报 · B. 评论)` → `(A. 数字 · B. 评论)`，键仍 A；注 `Un pronóstico, todavía no es un hecho.` → `Mira primero los números, luego lo que dicen.` |
| 10 | R-09 | content7.py:135 下期预告 | 「下期是VOL.8：冬至到了，考研初试考完了，冰雪大世界开园了吗？……」→「下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！」（按核心 FIX 照搬） |
| 11 | R-10 | content56.py:28 P5 框题 | 「12月12日，一天怎么过　Un día, tres cosas」→「12月12日，一天怎么过　Un día」（照核心 FIX2 修法缩短读者语半句，中文标题一字不动） |
| 12 | R-11 | content12.py:90 P1 截稿框 | 见 §4（两刀才修掉） |
| 13 | M-01 | content12.py:224 P2 词语卡「涮」例句 | `Hot pot después de la Nieve Mayor` → `Caldo caliente después de la Nieve Mayor`（全西语） |

未动：第42届哈尔滨国际冰雪节维持「第42届」（hlj.gov.cn 2026-11-10 官方稿；「第43届」0 次）。
源码核验（渲染前逐项重验）：15 条旧串在 `content*.py` 中 0 命中、15 条新串逐项在位；
Q112 键 `数字`、Q54 键 `7` 已确认。

## 2. 渲染（串行取锁，全量；两轮）

- 锁：goals 侧 `render.lock.d` 单锁（不查/取 tools 锁，见 run-log 3660 裁定）；5 秒轮询。
  第一轮取锁 2026-12-05T12:59:57Z（token `zh-cn-es-fix1-20261205T1227Z-pid41946`，
  等锁约 32 分钟：其间 it-ru、it-ja、ja-fanout-C-ko、ru-fanout-B、it-ru、zh-cn-ko 依次持有，
  未动他人锁；第一轮脚本曾在 11:41:56–12:22:07 等锁 40 分钟超时后重起），
  取锁时可用内存 981 MB；渲染完 13:01:37Z 验 token 后释放（只删 owner.txt，目录保留）。
  第二轮（R-11 第二刀后）取锁 13:12:14Z（token `...-pid71754`），可用内存 879 MB，
  渲染完 13:15:20Z 验 token 后释放。
- `run.py` → `render.py` → `render_pdf.py` → `webpdf.py`，两轮 rc 全 0，
  TOTAL 150（A2 54 / B1 72 / B2 24），FLOW OVERFLOW / HEAD TOO WIDE 0 条；
  `P8 keys flow ends col/y: 3 2550.5`（核心值 2535.1，见下注）；范文 144 字。
- `.text.md` 用 fan-out 通行导出器重导：52,224 字节、3,973 行
  （修前旧 stub 57,046 字节；第一轮 52,236 字节，第二轮少 12 字节为截稿段少一行）。
- SVG 字节差分（12-02 旧快照 vs 新渲染）：p1、p2、p3、p4、p5、p7、p8 变化；p6 字节一致
  （p6 无改动；与改动清单逐项对应）。

**注：P8 keys flow 末行 2550.5（核心值 2535.1），差一行 15.4 px**——
Q112 新注（`shùzì — los números; mira primero los números, luego las afirmaciones.`）
比旧注长，答案 112 折成 2 行所致（与 it 版同款情形，同一数值）。
流底 2560，未钳制（钳制值应为 2573.3）；末行距页脚线 2596 仍有 45.5 px；
遮挡审计 0 flags、P8 卡面目检 141–150 逐行可读，不构成缺陷。特此记录。

## 3. 产物（新 SHA，第二轮 2026-12-05 13:14 UTC 实测）

- print PDF `Lucerna-VOL7-zh-cn-es.pdf`：20,464,386 字节，8 页；
  SHA-256 `b298cab57a807c80ef4ee8040b7b2c6d08e2b204ea2adac33938492844317d19`
- web PDF `Lucerna-VOL7-zh-cn-es-web.pdf`：2,606,745 字节（< 7 MB），8 页；
  SHA-256 `d8907fa1b2d67ab6ea1d5323a583874eae246652f56789a9d9c3bc7d78ed74be`
- `.text.md`：52,224 字节，3,973 行；
  SHA-256 `b6f29135107dd6a17fa945dc3823ef54638e85c146fbf44a175dcbd75b36c09d`
- ABSTRACT.txt 未变（306 字节，单行西班牙文摘要，无 ASCII 双引号）。
- SVG 哈希（freeze baseline 实测，12 位前缀）：
  p1 `ae19c31c4d2a`、p2 `f3b5560d8934`、p3 `3fc68a81f37f`、p4 `f8430ef02976`、
  p5 `639dce425d2d`、p6 `e34439d07c8c`（未变）、p7 `38b7c0c903e2`、p8 `43c2b9733b73`。
- 第一轮产物（仅 R-11 未修掉，已被第二轮取代，仅记备查）：
  print 20,464,396 B（SHA `112afa01…`）、web 2,606,750 B（SHA `4ebd6375…`）、
  `.text.md` 52,236 B（SHA `b974e46a…`）。

## 4. R-11 两刀才修掉（教训）

- 第一刀：截稿段末句 `Todas las horas son hora de Pekín.` → `Horas de Pekín.`，
  全段由 205 字减至 175 字（省 30 字），以为够了。
- 第一轮渲染后 sweep 仍报 1 SPILL：P1 框底 1358.0，末行 `Pekín.` 仍在 +6.30px，
  与修前数值逐字相同——省下的 30 字全被段中重排吸收，行数仍为 5 行。
- 核查：用本版 `svglib.wrap(..., "sans", False, 18.5, 378.5)` 实测——
  175 字版 5 行，末行确为 `Pekín.`；只删 `de edición`（164 字）即 4 行。
- 第二刀：`Cierre de edición: 30 de noviembre.` → `Cierre: 30 de noviembre.`，
  其余一字不动（信息全留：截稿日、CBA 赛果、电影反响、TO-FILL、7 日期限、北京时间）。
  第二轮 sweep：**0 SPILL**。教训：缩短译文须以本库 `wrap()` 实测行数为准，
  凭字数估算不可靠；修后必须以 sweep 0 SPILL 为准，不以“已缩短”为准。

## 5. 门禁重跑（2026-12-05 第二轮，日志 `hidden_files/w50/scratch-zh-cn-es-fix1/es/gates/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline 8/8 | ✅ rc=0；edition SVG 跑后哈希不变；core 完整性：核心 SVG 未被改动 |
| freeze diff 旧版 vs 新版 `--strict-cjk` | ⚠️ rc=1（预期：内容有意改动）。新增 CJK 19 字，逐项对应修复：p1 {广、厦}（山东对广厦）、p3 {合、三、根、硖、宪}（卡根/硖合宪三）、p4 {赛、宁、，、广、程、厦、控、波}（赛程/宁波/广厦/北控）、p7 {快}（冬至快到了）、p8 {数、字×2}（Q112 键 + Q149 选项）；新增 Latin 13 条（读者层西语译注改动）。0 意外 |
| freeze diff vs 已修核心 `--strict-cjk` | ✅ rc=0；新增 CJK **0**（修前 13 字，缺口已合上）；新增 Latin 568（读者层西班牙语） |
| p8 extract 150/150 | ✅ rc=0，`noted set = 150 of 150` |
| p8 compare vs 核心 | ✅ rc=0，`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]`（修前 keydiff [54, 112] 已清零） |
| occlusion audit | ✅ rc=0，**0 flags**（自检 6 类全触发） |
| boxtitle 栏头扫查 | ✅ rc=0；53 titles、526 body lines、**0 DEFECT、0 OBSERVE**（修前 1 DEFECT：P5 标题右溢 +55.1px，已修掉） |
| 栏外溢出扫查 sweep | ✅ rc=0；33 boxes、91 candidates、**0 SPILL**、91 OBSERVE（修前 1 SPILL：P1 截稿框 +6.30px，已修掉） |
| print/web 文字层逐字节一致 | ✅ pdftotext 各 106,656 字节、SHA `3a76d1046a366f1084c025685e7da866314362556b1197c99b44804b6cfc5296`；`cmp` IDENTICAL |
| P8 最小字号 | ✅ 最小 9.98 pt，0 处 < 9.75 pt；P8 答案区 316 个文字段 |
| .text.md 程序检查 | ✅ 3,973 行；VOL.7 ×11；TO-FILL ×5（SVG/PDF/.text.md 一致，既存有意占位）；答案附录键 1–150 齐全 |
| 旧串核查（print 文本） | ✅ 「冬至到了/6月6日/山东–浙江/山东对浙江/北京–福建/第11轮 — 12月11日/菅井贤藏/卡甘/Hot pot/第43届」0 次；新串「冬至快到了」×1、「4月7日」×1、「山东–广厦/北控–福建/浙江–宁波」各在位；「第42届」×1 |

## 6. 目检（卡面，`scratch-zh-cn-es-fix1/es/qc-*.png`）

- P1 日历框（`qc-p1-calbox.png`）：第 2 条「周二 12月8日 — CBA：山东对广厦」在位；
  截稿段「Cierre: 30 de noviembre. … Horas de Pekín.」4 行，完整落在奶油框内，
  末行与框底留有空隙，其下「本期目录」框无碰撞。
- P4 赛程（`qc-p4-sched.png`）：12月8日「山东–广厦」、12月9日「北控–福建，广州–新疆，
  青岛–南京，上海–山西，深圳–江苏，浙江–宁波；广东客场打四川」一行放下、无溢出、
  无折行，12月11日「第12轮 — 12月11日星期五 20:00：广东–新疆」在位。
- P5 框题（`qc-p5-boxtitle2.png`）：「12月12日，一天怎么过　Un día」完整落在奶油框内，尾部无出框。
- P8 答案区（`qc-p8-answers.png`）：141–150 逐行分明；54.「7 — La temporada regular
  termina el 7 abr. de 2027.」、149.「A — Mira primero los números, luego lo que dicen.」、
  150. 开放题注同行可读；112.「数字 — shùzì — los números; …」经 print 文本核实（P8 上部栏，
  另见 §5 旧串核查）。

## 7. 未做 / 待办

- 未 commit、未 push、未跑 insert.py、未跑 lint --write、未手改 index.json、未发 Discord、
  未碰推循环、未碰 stash。
- 本修复**不等于定稿**：仍须另派 round4 全量校对（SOP §8，一整轮零问题才算定稿）。
- TO-FILL 5 处（P1 截稿行、P3 首周末票房框、P4 赛程表 12月4–6日赛果行）仍为既存有意占位，
  截稿 12月7日；填完须重校相关页（round3 §11 第 2 条）。
- `.text.md` 盘上文件现为 SVG 格式新导出（52,224 B），取代了旧 stub 格式（57,046 B）；
  KIT §3/§7 已更新（见 WEEKLY-KIT.md）。
