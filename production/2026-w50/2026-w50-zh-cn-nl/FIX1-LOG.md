# FIX1 修复记录 — 2026-W50 zh-cn × nl（2026-12-01）

修复员：W50 zh-cn B 组 fix1。针对 B 组 KIT 收尾（2026-12-01）门禁失败项。
核心 zh-cn 未动；只修本版源码。

## 1. 根因（P8 答案区 E 节塌行，三版同源）

- P8 答案区（`af = Flow(..., 1384, 2560, tag="P8-keys")`）共 4 栏、容量 4704 px。
  核心英文注释简短，答案多为 1 行（仅 5 题 2 行），总需 4632 px，余 72 px，末行 y=2535.1。
- 本版荷兰语注释译得偏长，13 题答案折成 2 行，总需 4756 px，**超容 52 px**。
- `bslib4.py Flow._fit` 在最后一栏放不下时不报错，而是 `self.y = self.bottom`（2560）
  静默钳制；随后每个 `para(split=False)` 都在同一基线 2560+13.3=2573.3 px（1930.0 pt；
  fitz 段顶 1922.6 pt）起笔——148/149/150 及开放题注四行叠成一团。
  it 超容 21 px（148 起塌）、pt 超容 82 px（146 起塌），机理相同。
- 模拟复现（`scratch-zh-cn-b-fix1/probe_keys2.py`，AST 取注释 + 本版 `wrap()`）：
  修前 nl 需 4756 px、首钳 answer-148；修后需 4632 px，与核心逐字相同，余 72 px，无钳制。
  注：#18/#123 初版缩短后仍 2 行（`18. 14 —` / `123. C —` 前缀更长），又把共用注
  `De groep 5–14 jaar …` 再缩为 `Groep 5–14 jaar …` 后方 1 行。

## 2. 源码改动（只缩短译注，不改题面、不改数字、不改字号/行距）

每条改后注均经 `wrap(..., 13.3, 422.5)` 验证为 1 行；其余 5 题 2 行答案（38/85/95/102/103）
与核心相同，保留。

| 位置 | 题 | 旧注 → 新注 |
|---|---|---|
| content12.py ×2（#4、#10） | — | `Toelatingskaarten voor de masteropleiding openen rond 9 dec.` → `Toelatingskaarten master openen rond 9 dec.` |
| content12.py ×2（#13、#18）、content8.py #123 | — | `De leeftijdsgroep 5–14 jaar heeft het hoogste positiviteitspercentage.` → `Groep 5–14 jaar heeft het hoogste positiviteitspercentage.` |
| content56.py #83 | — | `Het grootste deel van China zit 2–5℃ boven normaal, 30 nov.–9 dec.` → `Grootste deel van China: 2–5℃ boven normaal, 30/11–9/12.` |
| content56.py #84 | — | `Na 5 dec. daalt de temperatuur met 4–8℃, plaatselijk 10–12℃.` → `Na 5 dec. daalt het met 4–8℃, plaatselijk 10–12℃.` |
| content56.py #86、content8.py #129 | — | `Een gemiddelde en een extreem verschijnsel zijn twee verschillende dingen.` → `Gemiddelde en extreem: twee verschillende dingen.` |

## 3. 渲染（串行取锁，全量）

- 锁 `render.lock.d`：2026-12-01T08:43:25Z 取锁（noclobber，token `zh-cn-b-fix1-nl-29057`），
  内存门可用 1201 MB；渲染完 08:45:21Z 校验 owner 后释放。
- `run.py` → `render.py` → `render_pdf.py` → `webpdf.py`，rc 全 0，无 FLOW OVERFLOW /
  HEAD TOO WIDE。`P8 keys flow ends col/y: 3 2535.1`（= 核心值）；`P8 saved, exercises total: 150`。
- `.text.md` 用核心通行导出器（SVG `<text>` 文档顺序，
  `scratch-zh-cn-b-fix1/export-textmd-ed.py`）重导：50,997 字节、3,965 行；
  页脚家具行随之恢复，VOL.7 计数 11（修前 ×3）与核心一致（观察项已顺手修复）。

## 4. 产物（新 SHA）

- print PDF `Lucerna-VOL7-zh-cn-nl.pdf`：20,459,948 字节，8 页；
  SHA-256 `d11e2499289aebb6b1a8515e68a20b48c6705c030b7ae3d56a6e60ae765becf7`
- web PDF `Lucerna-VOL7-zh-cn-nl-web.pdf`：2,602,735 字节（< 7 MB），8 页；
  SHA-256 `2d6e6a48203cff6016367cb4f2409952c544eea195289971b1feef6b7b9c6f3d`
- `.text.md`：50,997 字节，3,965 行；
  SHA-256 `8de7b535019465bc82d9977e55f70efd96b3a503314d92c83321237f7a63fb3e`
- ABSTRACT.txt 未变（346 字节，SHA `c282d7af8ae499e1c1b6ca56af0c2df94cf250f79ed323a49998ed2a90b2fb0f`）。
- SVG 哈希（freeze baseline 实测，16 位）：p1 `da5ffe91b2107946`、p2 `492da283bc765658`、
  p3 `87f4678d7ef645af`、p4 `b3cb472c31768384`、p5 `3ec6d481ceaf375c`、p6 `e625f0f75051bffd`、
  p7 `7176edcba554652a`、p8 `e9447d8abc86a12b`（仅 p8 变：所改注释只印在 P8 答案区）。

## 5. 门禁重跑（2026-12-01，日志 `scratch-zh-cn-b-fix1/logs-fix1/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline 8/8 | ✅ rc=0；edition SVG 跑后哈希不变 |
| freeze diff vs core `--strict-cjk` | ✅ rc=0；新增 CJK 0；新增 Latin 571（修前 578） |
| p8 extract 150/150 | ✅ rc=0，`noted set = 150 of 150 (parse: lines)` |
| p8 compare vs core | ✅ rc=0，`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]` |
| occlusion audit | ✅ rc=0，**0 flags**（自检 6 类全触发；修前 7 flags） |
| boxtitle 栏头扫查 | ✅ rc=0；53 titles、518 body lines、0 DEFECT、1 OBSERVE（P5 标题右溢 +90.1 px，核心同题 +99.1 px，继承自核心） |
| 栏外溢出扫查 sweep | ✅ rc=0；0 flags |
| print/web 文字层逐字节一致 | ✅ pdftotext 各 48,914 字节、SHA `025cad4ad54a0da39250a29e0886e9d206bfd69da47023dada0905f5467490c4`；逐页 token posdiff 0 / msdiff 0 |
| P8 最小字号 | ✅ 最小 9.98 pt，0 处 < 9.75 pt；P8 答案区 317 个文字段 |
| P8 PDF 文字段重叠 | 剩 2 对，均为 `℃` 度数符号与前段框 2.8–3.6 pt 重叠——fitz 段框伪报（真墨盒审计 0 标记），与 B 组收尾裁定一致，非缺陷 |
| SVG 文本 vs print PDF | 6 条缺失，均为刊头字距/多词标题在 PDF 文本提取中的正常拆分（B 组收尾已裁定为伪报），与修前相同 |
| .text.md | ✅ 3,965 行；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4；TO-FILL 5/5/5（SVG/PDF/.text.md 一致） |
| ABSTRACT.txt | ✅ 346 字节，单行，无 ASCII 双引号 |

## 6. 目检（卡面，`qc-crops/`）

- P8 答案区末行（`p8-answers-nl.png`）：141–150 逐行分明，行距 21.5 pt；
  探针实测 146 y=1796.3、147 y=1817.8、148 y=1839.3、149 y=1860.9、150 y=1882.4 pt，
  与核心逐值相同；150 开放题注同行可读，末行距页脚线有清晰间隙。
- P7 预告（`p7-bottom-nl.png`）：`P7 teaser ends 2579.14`，与核心相同，无溢出。

## 7. 未做 / 待办

- 未 commit、未 push、未跑 insert.py、未跑 lint --write、未手改 index.json、未发 Discord。
- 本修复**不等于定稿**：仍须另派 round1 全量校对（SOP §8，一整轮零问题才算定稿）。
- 机制遗留（未改共享库，仅记于此）：`Flow._fit` 在末栏放不下时静默钳制 y=bottom，
  是塌行叠字的直接成因；本次修的是超容的内容根因。后续若再出现 FLOW OVERFLOW，
  按 SOP §7 必须处理或看图裁定，不得忽略。

## 8. sync-C fix1（2026-12-05）：核心 FIX/FIX2/FIX3 漏同步项 + round1 观察项

修复员：W50 zh-cn sync-C fix1。针对 proofread-round2.md（2026-12-05）发现的
11 个必须修正问题（§1 问题 1–11）+ round1 遗留的 4 条荷兰语观察项。
根因：本版只同步了核心 FIX4（人名），核心 FIX（2026-12-01 16:50）与
FIX3（2026-12-01 20:13）的改动从未同步进本版；修法全部按核心现行文本逐项照搬，
无自发明文案。

**源码改动时间说明**：本轮 15 处源码改动已于 2026-12-05 10:44 UTC 落地
（round2 报告 10:42 UTC 之后、渲染之前）；本修复员接手时逐项核实：
改前旧串在 `content*.py` 中 0 命中、改后新串逐项在位（见下表），
并在渲染脚本内、取锁后、渲染前再次逐项重验（`nl new-strings OK / old-strings gone OK`）。
本次工作为核实 + 整期重渲染 + 全部机械门禁重跑 + 日志/KIT 更新。

### 源码改动（15 处）

| # | 来源 | 位置 | 改前 → 改后 |
|---|---|---|---|
| 1 | round2 问题 1 | content7.py:135 下期预告 | 「下期是VOL.8：冬至到了，考研初试考完了，冰雪大世界开园了吗？……」→「下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！」（按核心 FIX-LOG §3b 照搬，语序亦与核心一致） |
| 2 | round2 问题 2 | content34.py:131 P4 正文 | 「到2027年6月6日结束」→「到2027年4月7日结束」 |
| 3 | round2 问题 3 | content34.py:222–223 Q54 + P8 答案 54 | 题干「到2027年6月___日结束」→「到2027年4月___日结束」；键 6→7；注 `Het reguliere seizoen eindigt op 6 juni 2027.` → `Het reguliere seizoen eindigt op 7 april 2027.` |
| 4 | round2 问题 4 | content7.py:57–58 Q112 + P8 答案 112 | 键「数据」→「数字」；注 `shùjù — gemeten getallen, geen beweringen.` → `shùzì — gemeten getallen, geen beweringen.` |
| 5 | round2 问题 5 | content8.py:94 Q149 + P8 答案 149 | 选项 `(A. 预报 · B. 评论)` → `(A. 数字 · B. 评论)`，键仍 A；注 `Een voorspelling is voorspeld, nog geen feit.` → `Kijk eerst naar de cijfers, dan naar wat men zegt.`（round1 观3 同义重复注随此修复一并消失） |
| 6 | round2 问题 6 | content34.py:148 赛程 12月9日行 | 行末补「浙江–宁波」（12月9日第 11 轮共 7 场，原列 6 场） |
| 7 | round2 问题 7 | content34.py:148 赛程 12月9日 | 「北京–福建」→「北控–福建」 |
| 8 | round2 问题 8 | content34.py:150 赛程 12月11日 | 「第11轮 — 12月11日星期五 20:00」→「第12轮 — 12月11日星期五 20:00」 |
| 9 | round2 问题 9 | content34.py:138 P4 Notes 栏 | `lúncì 轮次 — een ronde` → `sàichéng 赛程 — het speelschema` |
| 10 | round2 问题 10 | content34.py:147 赛程 12月8日 + content12.py:79 P1 日历 | 「山东–浙江」→「山东–广厦」；「山东对浙江」→「山东对广厦」 |
| 11 | round2 问题 11 | content56.py:28 P5 框题 | 「12月12日，一天怎么过　Eén dag, drie dingen」→「12月12日，一天怎么过　Eén dag」（照核心 fix2 修法缩短读者语半句，中文标题一字不动） |
| 观1 | round1 观1 | content7.py:17 P7 A2 栏 | 「降温 (jiàngwēn, van de temperatuur, dalen)」→「降温 (jiàngwēn, daling van de temperatuur)」 |
| 观2 | round1 观2 | content7.py:27 P7 A2 例句 | 「Als de winter komt, vraag het eerst, trek dan een jas aan.」→「Als de winter komt, kijk eerst naar de voorspelling, trek dan een jas aan.」 |
| 观3 | round1 观3 | content8.py P8 答案 149 注 | 随问题 5 重写（见上），不再单列 |
| 观4 | round1 观4 | content12.py:223 P2 词语卡「接种」例句 | 「wie gaat er eerst?」→「wie laat zich het eerst vaccineren?」 |

### 渲染（串行取锁，全量）

- 锁 `render.lock.d`：token `zh-cn-sync-c-fix1-20261205T1112Z-pid67250`，
  2026-12-05T11:14:21Z 取锁（前持有者 de-pt-fix2-reland 正常释放后 noclobber 取到，
  等待约 2 分钟，未动他人锁）；取锁时可用内存 1675 MB；渲染完 11:21:49Z 校验 owner 后释放
  （只删 owner.txt，目录保留；随后 fr-round2  agent 取走锁）。
- `run.py` → `render.py` → `render_pdf.py` → `webpdf.py`，rc 全 0，
  TOTAL 150（A2 54 / B1 72 / B2 24），FLOW OVERFLOW / HEAD TOO WIDE 0 条；
  `P8 keys flow ends col/y: 3 2535.1`（= 核心值）；范文 144 字。
- `.text.md` 用 fan-out 通行导出器重导：51,056 字节、3,969 行
  （修前 50,997 字节、3,965 行；+4 行来自 12月9日赛程行加长后的 SVG 文本节点重排）。
- SVG 字节差分（旧快照 vs 新渲染）：p1、p2、p4、p5、p7、p8 变化；p3、p6 字节一致
  （p3 已于 FIX4 修好，p6 无改动；与改动清单逐项对应）。

### 产物（新 SHA，2026-12-05 11:17 UTC 实测）

- print PDF `Lucerna-VOL7-zh-cn-nl.pdf`：20,459,786 字节，8 页；
  SHA-256 `28db1295f6a0c93815ced499d79bf319e2bd607cd2ae63b183ea073d4870e25e`
- web PDF `Lucerna-VOL7-zh-cn-nl-web.pdf`：2,602,325 字节（< 7 MB），8 页；
  SHA-256 `347ffd8e9a15674eb13dbebd78499c976c6258638fc8a2b7086e23800692d73c`
- `.text.md`：51,056 字节，3,969 行；
  SHA-256 `11809ae7f47eb10ed5185ae41dbafd1d730771573a6827287ceca91a928ddba6`
- ABSTRACT.txt 未变（346 字节，SHA `c282d7af…b0f`）。
- SVG 哈希（freeze baseline 实测，12 位前缀）：
  p1 `eba7545fb68e`、p2 `0714a417d14c`、p3 `a703d6d3f145`（FIX4 值，未变）、
  p4 `fcd1624751e6`、p5 `938aa48c30e4`、p6 `e625f0f75051`（未变）、
  p7 `2ad6f5ec5f30`、p8 `68c75c8a798e`。

### 门禁重跑（2026-12-05，日志 `hidden_files/w50/scratch-zh-cn-sync-c-fix/nl/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline 8/8 | ✅ rc=0；edition SVG 跑后哈希不变 |
| freeze diff 旧版 vs 新版 `--strict-cjk` | ⚠️ rc=1（预期：内容有意改动）。新增 CJK 14 字，逐项对应修复：p1 {广、厦}（山东对广厦）、p4 {赛、宁，、广、程、厦、控、波}（赛程/宁波/广厦/北控）、p7 {快}（冬至快到了）、p8 {数、字×2}（Q112 键 + Q149 选项）；新增 Latin 16 条（读者层译注改动）。0 意外 |
| freeze diff vs 已修核心 `--strict-cjk` | ✅ rc=0；新增 CJK **0**（修前 8 字，缺口已合上）；新增 Latin 571（= FIX1 值，读者层荷兰语） |
| p8 extract 150/150 | ✅ rc=0，`noted set = 150 of 150` |
| p8 compare vs 核心 | ✅ rc=0，`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]`（修前 keydiff [54, 112] 已清零） |
| occlusion audit | ✅ rc=0，**0 flags**（自检 6 类全触发） |
| boxtitle 栏头扫查 | ✅ rc=0；53 titles、519 body lines、**0 DEFECT、0 OBSERVE**（修前 1 DEFECT：P5 标题右溢 +90.1 px，已修掉） |
| 栏外溢出扫查 sweep | ✅ rc=0；33 boxes、90 candidates、**0 SPILL**、90 OBSERVE |
| print/web 文字层逐字节一致 | ✅ pdftotext 各 103,918 字节、SHA `c6c396fbdb6ff7aa4d4164ae197d740612af50979feb3e6287f44a161054840d`；`cmp` IDENTICAL |
| P8 最小字号 | ✅ 最小 9.98 pt，0 处 < 9.75 pt；P8 答案区 317 个文字段 |
| .text.md 程序检查 | ✅ 3,969 行；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4；TO-FILL ×5；空白归一化后全部修复串在位、全部旧串 0 命中；答案附录键 1–150 齐全 |
| 旧串核查（print 文本） | ✅ 「冬至到了/6月6日/山东–浙江/山东对浙江/北京–福建/第11轮 — 12月11日」0 次；新串「冬至快到了」×1、「4月7日」×1、「山东–广厦/北控–福建/浙江–宁波」各在位 |

### 目检（卡面）

- P4 卡：正文「到2027年4月7日结束」在位；赛程 6 行全部单行容纳，
  12月9日行「北控–福建，广州–新疆，青岛–南京，上海–山西，深圳–江苏，浙江–宁波；广东客场打四川」
  一行放下，无溢出；Notes 栏「赛程 — het speelschema」在位；Q54 题干「到2027年4月__日结束」在位。
- P5 卡：框题「12月12日，一天怎么过　Eén dag」完整落在奶油框内，尾部无出框。

### 未做 / 待办

- 未 commit、未 push、未跑 insert.py、未跑 lint --write、未手改 index.json、未发 Discord。
- 本修复**不等于定稿**：仍须另派 round3 全量校对（SOP §8，一整轮零问题才算定稿）。
- 第42届哈尔滨国际冰雪节：本版 P1 仍为「第42届」，未动（协调员已裁定 42 届是对的，
  hlj.gov.cn 2026-11-10 官方稿；round2 本版未提 43 届项，此处仅记备查）。
