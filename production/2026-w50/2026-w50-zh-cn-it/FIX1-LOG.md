# FIX1 修复记录 — 2026-W50 zh-cn × it（2026-12-01）

修复员：W50 zh-cn B 组 fix1。针对 B 组 KIT 收尾（2026-12-01）门禁失败项。
核心 zh-cn 未动；只修本版源码。

## 1. 根因（P8 答案区 E 节塌行，三版同源）

- P8 答案区（`af = Flow(..., 1384, 2560, tag="P8-keys")`）共 4 栏、容量 4704 px。
  核心英文注释简短，答案多为 1 行（仅 5 题 2 行），总需 4632 px，余 72 px，末行 y=2535.1。
- 本版意大利语注释译得偏长，11 题答案折成 2 行，总需 4725 px，**超容 21 px**。
- `bslib4.py Flow._fit` 在最后一栏放不下时不报错，而是 `self.y = self.bottom`（2560）
  静默钳制；随后每个 `para(split=False)` 都在同一基线 2560+13.3=2573.3 px（1930.0 pt；
  fitz 段顶 1922.6 pt）起笔——148/149/150 及开放题注四行叠成一团。
  pt 超容 82 px（146 起塌）、nl 超容 52 px（148 起塌），机理相同。
- 模拟复现（`scratch-zh-cn-b-fix1/probe_keys2.py`，AST 取注释 + 本版 `wrap()`）：
  修前 it 需 4725 px、首钳 answer-148；修后需 4632 px，与核心逐字相同，余 72 px，无钳制。

## 2. 源码改动（只缩短译注，不改题面、不改数字、不改字号/行距）

每条改后注均经 `wrap(..., 13.3, 422.5)` 验证为 1 行；其余 5 题 2 行答案（38/85/95/102/103）
与核心相同，保留。

| 位置 | 题 | 旧注 → 新注 |
|---|---|---|
| content12.py ×2（#4、#10） | — | `I biglietti d'ammissione alla magistrale aprono intorno al 9 dic.` → `I biglietti per la magistrale aprono intorno al 9 dic.` |
| content34.py #32、content8.py #125 | — | `Il premio per la letteratura è andato alla canadese Anne Carson.` → `Il premio letterario va alla canadese Anne Carson.` |
| content56.py #83 | — | `La maggior parte della Cina resta 2–5℃ sopra la norma, 30 nov.–9 dic.` → `Gran parte della Cina, 2–5℃ sopra la norma, 30 nov.–9 dic.` |
| content56.py #84 | — | `Dopo il 5 dic. la temperatura scende di 4–8℃, localmente di 10–12℃.` → `Dopo il 5 dic. scende di 4–8℃, localmente di 10–12℃.` |
| content8.py #140 | — | `Dopo la Grande Neve, il tempo prima si scalda, poi si raffredda.` → `Dopo la Grande Neve, prima si scalda, poi si raffredda.` |

## 3. it 独有两处

- **P1「冰雕。」线穿字**：本周词段意语释文 `raccogliere il ghiaccio dal fiume` 使段落折成
  3 行，末行 `冰雕。` 基线 y=1846.2 穿过固定分隔线 y=1844（`p.hline(MX, RIGHT, 1844, ...)`）。
  修法：content12.py 释文改为 `la raccolta del ghiaccio`，段落回 2 行，末行基线 1816.1，
  与分隔线留 28 px。卡面目检已确认（`qc-crops/p1-wordweek-it.png`）。
- **P7 下期预告溢出**：句式注 `wcn` 意语 2 行（核心 1 行，框高 +29 px）+ 读者园地注
  `lcn` 意语 9 行（核心 8 行，框高 +29 px）→ col3 末端 +58 px → 预告框底 2637.1，
  越过页脚线 2596，预告文基线 2603.1 被线穿过。
  修法：content7.py `wcn` → `Struttura: 先…再… — prima X, poi Y.`（1 行）；
  `lcn` 意语尾句 → `Nota della redazione: il VOL.6 aveva promesso lettere vere nel VOL.7; entro il 30 nov. nessuna. Rimandato, non cancellato — al VOL.8.`（8 行，与核心等行）。
  修后 `P7 teaser ends 2579.14`，与核心逐值相同，预告框底距页脚线 17 px。卡面目检已确认
  （`qc-crops/p7-bottom-it.png`）。

## 4. 渲染（串行取锁，全量）

- 锁 `render.lock.d`：2026-12-01T08:37:40Z 取锁（noclobber，token `zh-cn-b-fix1-it-19257`），
  内存门可用 1185 MB；渲染完 08:40:57Z 校验 owner 后释放。
- `run.py` → `render.py` → `render_pdf.py` → `webpdf.py`，rc 全 0，无 FLOW OVERFLOW /
  HEAD TOO WIDE。`P8 keys flow ends col/y: 3 2535.1`（= 核心值）；`P8 saved, exercises total: 150`。
- `.text.md` 用核心通行导出器（SVG `<text>` 文档顺序，
  `scratch-zh-cn-b-fix1/export-textmd-ed.py`）重导：51,565 字节、3,955 行；
  页脚家具行随之恢复，VOL.7 计数 11（修前 ×3）与核心一致（观察项 3 已顺手修复）。

## 5. 产物（新 SHA）

- print PDF `Lucerna-VOL7-zh-cn-it.pdf`：20,458,085 字节，8 页；
  SHA-256 `1c1df1eda41ad5cd2bc083d0110cf57e2e37215474091b7919091385d1f98258`
- web PDF `Lucerna-VOL7-zh-cn-it-web.pdf`：2,600,500 字节（< 7 MB），8 页；
  SHA-256 `38a62de2219b19fa7a6d42d4f052737758da189d8fd9ee15d7d88a37e5280d3a`
- `.text.md`：51,565 字节，3,955 行；
  SHA-256 `2e79db9c89c02090b8d40a64821a26499b5fb159979e631cecb254a7ebc8d953`
- ABSTRACT.txt 未变（338 字节，SHA `2a52d4bea468c162addd0254ec9646891687f645aed7b7e18d050372af2249a9`）。
- SVG 哈希（freeze baseline 实测，16 位）：p1 `ca115395b1db74d4`、p2 `bba7757a1f2ab686`、
  p3 `01c46e77b25f23da`、p4 `6d4dd96c5bd1d5b3`、p5 `a82b913d279ff1e0`、p6 `83a5e7b4e443d7ee`、
  p7 `08ffe7fb19628f35`、p8 `58c4572b86a7c887`（p2–p6 与修前相同：所改注释只印在 P8 答案区）。

## 6. 门禁重跑（2026-12-01，日志 `scratch-zh-cn-b-fix1/logs-fix1/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline 8/8 | ✅ rc=0；edition SVG 跑后哈希不变 |
| freeze diff vs core `--strict-cjk` | ✅ rc=0；新增 CJK 0；新增 Latin 562（修前 569） |
| p8 extract 150/150 | ✅ rc=0，`noted set = 150 of 150 (parse: lines)` |
| p8 compare vs core | ✅ rc=0，`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]` |
| occlusion audit | ✅ rc=0，**0 flags**（自检 6 类全触发；修前 13 flags） |
| boxtitle 栏头扫查 | ✅ rc=0；53 titles、518 body lines、0 DEFECT、1 OBSERVE（P5 标题右溢 +72.1 px，核心同题 +99.1 px，继承自核心） |
| 栏外溢出扫查 sweep | ✅ rc=0；0 flags |
| print/web 文字层逐字节一致 | ✅ pdftotext 各 49,499 字节、SHA `894917ba770abe3354ce41faa8e230be6c78686d50da8abc1ab3de5636414d25`；逐页 token posdiff 0 / msdiff 0 |
| P8 最小字号 | ✅ 最小 9.98 pt，0 处 < 9.75 pt；P8 答案区 316 个文字段 |
| P8 PDF 文字段重叠 | 剩 1 对，均为 `℃` 度数符号与前段框 2.6 pt 重叠——fitz 段框伪报（真墨盒审计 0 标记），与 B 组收尾裁定一致，非缺陷 |
| SVG 文本 vs print PDF | 6 条缺失，均为刊头字距/多词标题在 PDF 文本提取中的正常拆分（B 组收尾已裁定为伪报），与修前相同 |
| .text.md | ✅ 3,955 行；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4；TO-FILL 5/5/5（SVG/PDF/.text.md 一致） |
| ABSTRACT.txt | ✅ 338 字节，单行，无 ASCII 双引号 |

## 7. 目检（卡面，`qc-crops/`）

- P8 答案区末行（`p8-answers-it.png`）：141–150 逐行分明，行距 21.5 pt；
  探针实测 146 y=1796.3、147 y=1817.8、148 y=1839.3、149 y=1860.9、150 y=1882.4 pt，
  与核心逐值相同；150 开放题注同行可读，末行距页脚线有清晰间隙。
- P1 本周词（`p1-wordweek-it.png`）：2 行，`冰雕。` 在行 2，分隔线在其下干净通过。
- P7 预告（`p7-bottom-it.png`）：预告文收在深绿框内，与页脚线留 17 px 间隙。

## 8. 未做 / 待办

- 未 commit、未 push、未跑 insert.py、未跑 lint --write、未手改 index.json、未发 Discord。
- 本修复**不等于定稿**：仍须另派 round1 全量校对（SOP §8，一整轮零问题才算定稿）。
- 机制遗留（未改共享库，仅记于此）：`Flow._fit` 在末栏放不下时静默钳制 y=bottom，
  是塌行叠字的直接成因；本次修的是超容的内容根因。后续若再出现 FLOW OVERFLOW，
  按 SOP §7 必须处理或看图裁定，不得忽略。

## 9. sync-C fix1（2026-12-05）：核心 FIX/FIX2/FIX3 漏同步项 + round1 观察项

修复员：W50 zh-cn sync-C fix1。针对 proofread-round2.md（2026-12-05）发现的
7 个必须修正问题（§1 问题 1–7）+ round1 遗留的 5 条意大利语观察项。
根因：本版只同步了核心 FIX4（人名），核心 FIX1（2026-12-01）、FIX2、FIX3 的改动
从未同步进本版；修法全部按核心现行文本逐项照搬，无自发明文案。
**任务书指定 6 项**：round2 问题 6（「第42届」→「第43届」）**一律不改**——
协调员已裁定 42 届是对的（hlj.gov.cn 2026-11-10 官方稿；43 届是 11-30 截稿后
才出现的说法）。本轮实际修复 round2 问题 1–5、7（6 项）+ 观察项 观1–观5。

**源码改动时间说明**：本轮 11 处源码改动已于 2026-12-05 10:44 UTC 落地
（round2 报告 10:43 UTC 之后、渲染之前）；本修复员接手时逐项核实：
改前旧串在 `content*.py` 中 0 命中、改后新串逐项在位（见下表），
并在渲染脚本内、取锁后、渲染前再次逐项重验（`it new-strings OK / old-strings gone OK`）。
本次工作为核实 + 整期重渲染 + 全部机械门禁重跑 + 日志/KIT 更新。

### 源码改动（11 处）

| # | 来源 | 位置 | 改前 → 改后 |
|---|---|---|---|
| 1 | round2 问题 1 | content34.py:131 P4 正文 + content34.py:222–223 Q54 + P8 答案 54 | 正文「到2027年6月6日结束」→「到2027年4月7日结束」；Q54 题干「到2027年6月___日结束」→「到2027年4月___日结束」；键 6→7；注 `La stagione regolare finisce il 6 giu. 2027.` → `La stagione regolare finisce il 7 apr. 2027.` |
| 2 | round2 问题 2 | content7.py:57–58 Q112 + P8 答案 112 | 键「数据」→「数字」；注 `shùjù — numeri misurati, non affermazioni.` → `shùzì — i numeri; controlla prima i numeri, poi le affermazioni.` |
| 3 | round2 问题 3 | content8.py:94 Q149 + P8 答案 149 | 选项 `(A. 预报 · B. 评论)` → `(A. 数字 · B. 评论)`，键仍 A；注 `Una previsione è prevista, non ancora un fatto.` → `Controlla prima i numeri, poi quello che dicono.` |
| 4 | round2 问题 4 | content34.py:147–150 赛程表 + content34.py:138 Notes 栏 + content12.py:79 P1 日历 | 12月8日「山东–浙江」→「山东–广厦」；P1 日历「山东对浙江」→「山东对广厦」；12月9日「北京–福建」→「北控–福建」；12月9日行末补「浙江–宁波」；12月11日「第11轮」→「第12轮」；Notes 栏 `lúncì 轮次 — un turno` → `sàichéng 赛程 — il calendario` |
| 5 | round2 问题 5 | content7.py:135 下期预告 | 「下期是VOL.8：冬至到了，考研初试考完了，冰雪大世界开园了吗？……」→「下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！」（按核心 FIX1 照搬） |
| 6 | round2 问题 6 | content12.py:42 P1 正文 | **不改**：维持「第42届哈尔滨国际冰雪节」（协调员裁定，见上）。源码、SVG、PDF、.text.md 中「第43届」0 次，「第42届」各 1 次，已逐项核实 |
| 7 | round2 问题 7 | content56.py:28 P5 框题 | 「12月12日，一天怎么过　Un giorno, tre cose」→「12月12日，一天怎么过　Un giorno」（照核心 FIX2 修法缩短读者语半句，中文标题一字不动） |
| 观1 | round1 观1 | content56.py:23 P5 Note | 「correre l'uno verso l'altra, reciproco」→「correre l'uno verso l'altro」 |
| 观2 | round1 观2 | content7.py:17 P7 A2 栏 | 「降温 (jiàngwēn, della temperatura, scendere)」→「降温 (jiàngwēn, abbassamento della temperatura)」 |
| 观3 | round1 观3 | content7.py:27 P7 A2 例句 | 「Quando arriva l'inverno, chiedi prima, poi metti un cappotto.」→「Quando arriva l'inverno, controlla prima la previsione, poi metti un cappotto.」 |
| 观4 | round1 观4 | content8.py:33 P8 答案 121 | 「Le Grandi Nevi cadono il 7 dic.」→「La Grande Neve cade il 7 dic.」 |
| 观5 | round1 观5 | content8.py:58 P8 答案 133 | 「Sei Orecchie torna dopo cinquecento anni.」→「Sei Orecchie tornano dopo cinquecento anni.」 |

未动（round1 观6，风格观察、非缺陷）：Q149 题干「先看预报」措辞未改——
选项已改为「数字」后该观察失去对象；P2「接种」例句「chi va per primo?」
（round1 §7 风格观察）亦未动。

### 渲染（串行取锁，全量；与 nl 同一锁内第二位）

- 锁 `render.lock.d`：token `zh-cn-sync-c-fix1-20261205T1112Z-pid67250`，
  2026-12-05T11:14:21Z 取锁，nl、it 两版同一锁内串行渲染，11:21:49Z 校验 owner 后释放
  （只删 owner.txt，目录保留；随后 fr-round2 agent 取走锁）。
  取锁时可用内存 1675 MB（it 渲染前 1385 MB）。
- `run.py` → `render.py` → `render_pdf.py` → `webpdf.py`，rc 全 0，
  TOTAL 150（A2 54 / B1 72 / B2 24），FLOW OVERFLOW / HEAD TOO WIDE 0 条；
  `P8 keys flow ends col/y: 3 2550.5`（见下注）；范文 144 字。
- `.text.md` 用 fan-out 通行导出器重导：51,619 字节、3,958 行
  （修前 51,565 字节、3,955 行；+3 行来自 12月9日赛程行加长后的 SVG 文本节点重排）。
- SVG 字节差分（旧快照 vs 新渲染）：p1、p4、p5、p7、p8 变化；p2、p3、p6 字节一致
  （p3 已于 FIX4 修好，p2/p6 无改动；与改动清单逐项对应）。

**注：P8 keys flow 末行 2550.5（核心值 2535.1），差一行 15.4 px**——
Q112 新注（`shùzì — i numeri; controlla prima i numeri, poi le affermazioni.`）
比旧注长，答案 112 折成 2 行所致。流底 2560，未钳制（钳制值应为 2573.3）；
末行距页脚线 2596 仍有 45.5 px；遮挡审计 0 flags、P8 卡面目检 141–150 逐行可读，
不构成缺陷。修前 it 值为 2535.1（FIX1-LOG §4 / SYNC-LOG §2），特此记录。

### 产物（新 SHA，2026-12-05 11:21 UTC 实测）

- print PDF `Lucerna-VOL7-zh-cn-it.pdf`：20,457,869 字节，8 页；
  SHA-256 `77318b0b14f89a1b8152e0d38526d7c00edb23ac8843e892857e1bf6df33256c`
- web PDF `Lucerna-VOL7-zh-cn-it-web.pdf`：2,600,086 字节（< 7 MB），8 页；
  SHA-256 `9cddb0b25489a7bd8d0da2692b60949901b8afe9ab0c76b1ed4bcce6c9f4f017`
- `.text.md`：51,619 字节，3,958 行；
  SHA-256 `4ca9a2d7ff03535f00d00e678833fd8ca6911326dc6c0f7f244f1ffa704d3a9d`
- ABSTRACT.txt 未变（338 字节，SHA `2a52d4be…a9`）。
- SVG 哈希（freeze baseline 实测，12 位前缀）：
  p1 `0a616c7d6df4`、p2 `bba7757a1f2a`（未变）、p3 `10398d849cb2`（FIX4 值，未变）、
  p4 `283a98599e19`、p5 `afc7b267fbe0`、p6 `83a5e7b4e443`（未变）、
  p7 `f106fee85249`、p8 `90de9fa741b9`。

### 门禁重跑（2026-12-05，日志 `hidden_files/w50/scratch-zh-cn-sync-c-fix/it/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline 8/8 | ✅ rc=0；edition SVG 跑后哈希不变 |
| freeze diff 旧版 vs 新版 `--strict-cjk` | ⚠️ rc=1（预期：内容有意改动）。新增 CJK 14 字，逐项对应修复：p1 {广、厦}（山东对广厦）、p4 {赛、宁，、广、程、厦、控、波}（赛程/宁波/广厦/北控）、p7 {快}（冬至快到了）、p8 {数、字×2}（Q112 键 + Q149 选项）；新增 Latin 19 条（读者层译注改动）。0 意外 |
| freeze diff vs 已修核心 `--strict-cjk` | ✅ rc=0；新增 CJK **0**（修前 8 字，缺口已合上）；新增 Latin 562（= FIX1 值，读者层意大利语） |
| p8 extract 150/150 | ✅ rc=0，`noted set = 150 of 150` |
| p8 compare vs 核心 | ✅ rc=0，`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]`（修前 keydiff [54, 112] 已清零） |
| occlusion audit | ✅ rc=0，**0 flags**（自检 6 类全触发） |
| boxtitle 栏头扫查 | ✅ rc=0；53 titles、518 body lines、**0 DEFECT、0 OBSERVE**（修前 1 DEFECT：P5 标题右溢 +72.1 px，已修掉） |
| 栏外溢出扫查 sweep | ✅ rc=0；33 boxes、90 candidates、**0 SPILL**、90 OBSERVE |
| print/web 文字层逐字节一致 | ✅ pdftotext 各 106,651 字节、SHA `2139c4f19d279145f2e021c0bfbd68555df8e348a090425b21c3c9852c02ae6b`；`cmp` IDENTICAL |
| P8 最小字号 | ✅ 最小 9.98 pt，0 处 < 9.75 pt；P8 答案区 317 个文字段（修前 316，+1 为答案 112 折行所致） |
| .text.md 程序检查 | ✅ 3,958 行；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4；TO-FILL ×5；空白归一化后全部修复串在位、全部旧串 0 命中；答案附录键 1–150 齐全 |
| 旧串核查（print 文本） | ✅ 「冬至到了/6月6日/山东–浙江/山东对浙江/北京–福建/第11轮 — 12月11日」0 次；「第42届」×1、「第43届」0 次；新串「冬至快到了」×1、「4月7日」×1 |

### 目检（卡面）

- P4 卡：正文「到2027年4月7日结束」在位；赛程 6 行全部单行容纳，
  12月9日行一行放下，无溢出；Notes 栏「赛程 – il calendario」在位；Q54 题干「到2027年4月__日结束」在位。
- P5 卡：框题「12月12日，一天怎么过　Un giorno」完整落在奶油框内；Note 栏「correre l'uno verso l'altro」在位。
- P8 卡：答案 54（7）、112（数字，2 行）、133（tornano）、149（A，数字）全部在位，141–150 逐行可读，末行距页脚线有清晰间隙。

### 未做 / 待办

- 未 commit、未 push、未跑 insert.py、未跑 lint --write、未手改 index.json、未发 Discord。
- 本修复**不等于定稿**：仍须另派 round3 全量校对（SOP §8，一整轮零问题才算定稿）。
- 「第42届」维持不变（见 §9 首段裁定），round2 问题 6 未执行——如协调员改裁定，再同步。
