# SYNC-LOG — it-sync-B · 2026-w50-it-ja

同步：core-it round6 裁定（2026-12-02 16:26 UTC，见 hidden_files/w50/
ledger.md）：**Gubbio 点灯 18.20 正确、UEFA 排名 6ª 正确**；fix7
改错方向（17.30 / 7ª）。本版为 build 11 态（18.20 正确、7ª 错），
同步只改一处。执行：it-sync-B，2026-12-02 19:19–19:22 UTC。

## 改动（仅一处）

| 位置 | 改动 |
|---|---|
| `content56.py:184` | `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` → `… è 6ª con 9,214 punti.` |

- 改动前核验：`content56.py` 内 `7ª` 仅此 1 处；`content12.py`
  `18.20` ×3、`17.30` ×0（grep 全版 `content*.py`：`7ª` 仅此 1 处，
  讲解层无 `7ª` 对应译文——该句为意大利语核心句，无读者语译文——
  故无第二处可改）。
- 改动后核验（`apply_sync_B.py` 断言 + 独立重核）：9 个构建 `.py`
  中仅 `content56.py` 变化；改后 `content56.py` 内 `6ª` ×2（排名句 +
  原有的 `La 6ª giornata di Champions…`）、`7ª` ×0；全部 `.py` 内
  `7ª` ×0；`content12.py` 仍 `18.20` ×3、`17.30` ×0。
- `18.20` 三处一字未动。

## 渲染记录

- 取锁：`wait-lock-B.sh ja`，18:44:51Z 起轮询，约 19:19:40Z 取到
  （`it-sync-B-ja 2026-12-02T18:44:51Z pid=14648`，noclobber 原子建锁、
  读回校验；队列前为 fr-zh-tw-fix-q63、fr-sync-C-fr-de 等）；渲染前
  可用内存 1383MB（≥500MB）。
- `render_one_B.sh ja`：`run.py` rc=0、TOTAL 150、零 OVERFLOW；
  `render.py` rc=0（print-only）；`webpdf.py` rc=0；
  `export_it_c.py ja` rc=0。渲染 19:19:49–19:21Z。
- 锁释放：`release-lock-B.sh ja`，验 owner 仍为本人 token 后删锁，
  锁目录留空。
- 产物核验（渲染后）：p6 SVG 含 `è 6ª con 9,214` ×1、全部 SVG 内
  `7ª` ×0；p2 SVG `18.20` ×3（出现次数口径；SVG 行很长，`grep -c`
  按行计数会误报 1——`render_one_B.sh` 首版即因此误报，已改
  `grep -o | wc -l`，见下文注）、`17.30` ×0；`.text.md` 内 `6ª` ×1、
  `7ª` ×0、`18.20` ×3、`17.30` ×0。
- SVG 哈希（与同步前快照比对）：仅 p6 变化
  `a8568299…` → `64f41d81…`；其余 7 张逐字节相同。

## 门禁（渲染后全部独立重跑）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build-13 SVG vs 本版） | rc=0；新增 CJK 3325 字、新增 Latin 串 249；核心修正串恰为预期：added `18.20` ×3 + `6ª` 排名句 ×1，removed `17.30` ×3 + `7ª` 排名句 ×1，added 内 `17.30`/`7ª` 均为 0（注：核心 SVG 仍为 fix7 build 13，Latin 249 = build-11 时 245 + 4 条核心修正串；待 fix8 重渲染核心 build 14 后再对一次即回 245 口径） |
| 冻结裁决 `adjudicate_it_c.py` | **PASS**（Layer A 0 未解释；Layer B 0 未解释） |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build-11 同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，239 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，84 candidates，84 OBSERVE） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页相同；pdftotext 各 **47,518 B，逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | distinct 150，missing=[]、extra=[] |

## 目检（改动页）

- P6 卡片逐张看过：UEFA 框 `L'Italia insegue il quinto posto` /
  `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` /
  `La 6ª giornata di Champions…` 三行均在框内，无溢出/重叠；
  classifica 图表、练习区、页脚 `6 ページ（全 8 ページ）` 正常。
  其余 7 页 SVG 与同步前逐字节相同，无需重看。

## 最终文件（2026-12-02 19:21–19:22 UTC 实测）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-ja.pdf`（print） | 19,131,429（build-11：19,131,428，+1 B 为 PDF 元数据） | `ce8e533bc968298d20041feebcc102fbd6bc8a2f15f813da4b3660afc7c3f5d5` |
| `La-Lucerna-VOL7-it-ja-web.pdf`（web） | 1,483,169（与 build-11 同） | `d2cbbbd9b38ef669e5e15bf72b3df6adf9e85ea90cbca0c6776f9b045053a278` |
| `2026-w50-it-ja.text.md` | 46,642（与 build-11 同），1329 行 | `741f440bbfde812031d0a111d50086ed4a00fc486b6d345ec0c3ae4b90288ab4` |
| `cards/` | 7,505,485 B（build-11：7,505,242 B） | — |

### SVG SHA-256（同步后实测）

p1 `5d8b4c436eeba0ffb6b7101f4ffe9de9d6f8a4650e99e313072320b87a186a2a`、
p2 `5cd72709e16977eda59146d92e37a5b91546b27c225f0a3d38794af20eee1fea`、
p3 `ae07cd886a33f052d4653674c696a8e0b368eae7e8a3c891a8e46ff505195cd6`、
p4 `8ead6f65d9f39fc6c65d646d151a02badf531b46a88b998531fe5ad0fb2a6539`、
p5 `37d340d28b954f7454a1705d70e4d61855fd3db99896c21bd665113867d0db76`、
p6 `64f41d817dd43abc629eff44497be76820cf7a39b9656018f33f7aff8eab87df`、
p7 `98cf5de265b16b667a794f862fd00a2b20698dba2fc1693cf5d97866f6ad6f68`、
p8 `4186014d971eb262272693fd77a2ce6b1920ae5eb766604169e3ab62ad0bb9a6`。

## 注

1. `render_one_B.sh` 首版 verify 用 `grep -c` 计行数，在长行 SVG 上
   把 p2 的 `18.20` ×3 误报为 1、误触 VERIFY FAIL（渲染本身已成功，
   产物无误）。已改 `grep -o | wc -l` 计出现次数，重核通过；脚本已修，
   后四版直接用修后版。
2. KIT「核心指纹」仍记 build 11 值：核心成品待 fix8 重渲染 build 14，
   届时由 fix8 / 协调员刷新；本版意大利语正文现与 fix8 核心源码
   （`6ª` / `18.20`）逐字一致。
3. 同步完不等于定稿：本版 round2 全量校由协调员另派（SOP §8.4）。
   本轮未跑 insert.py，未 commit，未 push，未跑 lint --write，未发
   Discord。KIT 已同步更新（交付物 SHA/尺寸 + 本节）。

## 日志

`hidden_files/w50/scratch-it-sync-B/`：`snapshot_presync.py` +
`presync-ja.json`、`apply_sync_B.py`、`wait-lock-B.sh` +
`mytoken-ja.txt`、`render_one_B.sh` + `render-ja.log`、
`run_gates_itB.py` + `gates-ja.json`、`freeze-baseline-ja.log`、
`freeze-diff-ja.json/.log`、`p8-extract-ja.json/.log`、
`p8-compare-ja.json/.log`、`occlusion-ja.json/.log`、
`boxtitle-ja.log`、`spill-ja.log`、`sweep-ja.log`、
`adjudicate-ja.log`、`run_pdf_gates_itB.py` + `pdf-gates-ja.json`、
`postsync-svg-ja.txt`、`sweep_it_B.py`。

## 同步 fix9+fix10（it-sync-B，2026-12-05 10:12–10:21 UTC）

核心：fix9 build 15（P2 `il presepe`、P4 `il pareggio`/`la rimonta`/
`il girone`、P6 `la copertura` 五词补入正文）+ fix10 build 16
（Q18 题干加 `(andare)`，键 `andiamo` 不变）；核心已于 2026-12-05
10:09 UTC round8 零问题定稿（build 16）。执行：it-sync-B。

## 改动（六处，意大利语冻结正文/题干照搬核心，讲解层未动）

| 位置 | 改动 |
|---|---|
| `content12.py:170` | P2 末句后加 `In molte piazze c'è anche il presepe, con le statuine e le luci.` |
| `content12.py:244` | Q18 题干 `"Noi ___ al mercatino di Bolzano."` → `"Noi ___ (andare) al mercatino di Bolzano."`（键 `andiamo` 不变；本版键行另注 `andare: noi → andiamo`） |
| `content34.py:124` | P4 `Sassuolo–Napoli 0–0` 后加 `— due pareggi senza gol.` |
| `content34.py:126` | P4 `poi Napoli–Milan alle 20.45.` 后加 `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.` |
| `content34.py:127` | P4 `I risultati saranno inseriti prima della stampa (TO-FILL).` 后加 `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` |
| `content56.py:126` | P6 `3,4 miliardi in più.` 后加 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` |

- 改动前核验：六处锚点与核心 fix 前文本逐字节一致；五句新句 +
  新题干在本版源码中均为 0 命中；Q18 键 `andiamo` 在位；`6ª`
  排名句在位。改动后核验（`apply_sync_fix9fix10.py` 断言）：
  六处各 ×1，旧裸题干 ×0，键与 `6ª` 完好。

## 渲染记录

- 取锁：`hidden_files/w50/render.lock.d`，`it-sync-B-fix9fix10
  2026-12-05T10:12:43Z pid=15243`，10:12:43Z 起轮询，10:15:19Z
  第 32 轮取到（前 holder `ja-es-fix2-2026-12-05T10:11:30Z-pid13602`
  自行释放）；取锁时可用内存 798MB（≥500MB）。
- 四版在同一持有内串行渲染：pt 10:15:25–10:16Z、ru、nl、本版
  10:19–10:21:00Z；锁 10:21 后验 owner 一致释放。
- `render_one_B3.sh ja`：`run.py` rc=0、TOTAL 150、零 OVERFLOW；
  `render.py` rc=0（print-only）；`webpdf.py` rc=0；
  `export_it_c.py` rc=0。
- 产物核验（`verify_fix9fix10.py`，SVG 按 ET 文本计）：六句在
  SVG（p2/p4/p6）/`.text.md`/print PDF 文字层中各 ×1；`7ª` ×0；
  旧裸题干 ×0；p6 SVG `è 6ª con 9,214` ×1；p2 `18.20` ×3。

## 门禁（渲染后全部独立重跑，核心 SVG 为 build 16）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build 16 SVG vs 本版） | rc=0；新增 CJK 3397 字（日语讲解层）、新增 Latin 串 248（讲解层）；核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0 |
| 冻结裁决 `adjudicate_it_c.py` | **FAIL（Layer A 仅，见下；既有项，非本轮引入）** |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build 11 同） |
| occlusion_audit | **3 COVER flags（P4，既有项，见下）** |
| boxtitle_check | **0 DEFECT**（24 titles，248 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，87 candidates） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | PyMuPDF 逐页相同；pdftotext 各 **48,002 B，逐字节相同**；`pdftotext -layout` 两版亦逐字节相同（105,092 B） |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 1331 行，distinct 150，missing=[]、extra=[] |

- **Occlusion 3 COVER flags（P4），本轮前已存在，非本轮引入**：
  `'リア語で'` 69%、`'2'` 77%、`'文書いてください。'` 65% 被后层
  矩形 `[88.0, 1156.0, 1862.0, 1214.0]` 遮盖。目检确认：P4 E TU?
  说明的日语第 2 行
  （`12月13日日曜日はどの試合を見る？イタリア語で2文書いてください。`）
  被赛程表奶油色行带横切，只剩字形碎片。
  证据（先于本轮）：`scratch-it-ja-fix1/occlusion-ja.log`
  （ja-fix1，2026-12-05 01:52）已有**完全相同的 3 个 flags**
  （同字符串、同矩形、同百分比）；12-02 同步时为 0 flags。
  fix1 把该 E TU? 说明译成日语两行后引入；本轮几何未变
  （flags 逐字相同 = 文本位置与矩形均未变）。本轮六处补入在
  P4 上渲染干净，无新增遮盖。
- **Adjudicate FAIL（Layer A 仅；Layer B 0/0），本轮前已存在，
  非本轮引入**：未解释 REMOVED 3 条（核心 P8 意大利语题干
  `content8.py:24/26/28`：`'Gli emendamenti alla manovra sono circa
  6.558'`、`'Il mercatino del Duomo apre il 1º dicembre'`、
  `"La finale di Sanremo Giovani è l'11 dicembre"`）；未解释
  ADDED 4 条（本版日语译文：`'12月13日日曜日はどの試合を見る？
  イタリア語で2文書いてください。'`（P7 E TU? 说明）、
  `'girone = 組。日曜日の夜に決まった。1ページを見なさい。'`
  （`content7.py:97`）、`'サンレモ・ジョヴァーニの決勝は12月11日だ。'`、
  `'ドゥオーモの市場は12月1日に開く。'`（`content8.py:24/26`））。
  证据（先于本轮）：`scratch-it-ja-fix1/adjudicate-ja.log`
  已有**完全相同的 3 removed + 4 added**；12-02 同步时 adjudicate
  PASS（Layer A 0/0）。ja-fix1（2026-12-05 01:52，
  `content7.py`/`content8.py` mtime）把 3 条 P8 题干 + 1 条 P7
  词注译成日语后引入；核心 `content8.py` mtime 为
  2026-11-30T12:19（12-02 同步前未变），FIX8-LOG 无 content8/P8
  题干改动。本轮零新增 Layer A 差异（fix9/fix10 串在核心与本版
  完全相同，互相抵消）。

## 目检（8 卡逐张）

- P1：干净，无溢出。P2：presepe 句在位、Q18 题干
  `Noi ___ (andare) al mercatino di Bolzano.` 在位、Nota 词注盒完整、
  `18.20` 三处在位；无溢出/重叠。P3：干净，无改动（E TU? 日语
  两行译文在 P3 容纳完好）。
  P4：三处补入均在位（pareggi / rimonta / girone）、Nota 盒完整、
  classifica + 赛程表 + 练习区完整；**但 E TU? 日语第 2 行被赛程
  表行带横切（上文 occlusion 既有缺陷），其余无溢出/重叠。**
  P5：干净，无改动（E TU? 日语译文容纳完好）。
  P6：copertura 句在位、UEFA 框 `è 6ª con 9,214 punti` 在位、
  图表 + 练习区完整；无溢出。P7：干净，LA PAROLA 盒
  `girone = 組。日曜日の夜に決まった。1ページを見なさい。` 完整在位。
  P8：干净，150 答案（Q18 `andiamo – andare: noi → andiamo`）+
  范文 + Vermeer 图完整。

## 最终文件（2026-12-05 10:21 UTC 实测）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-ja.pdf`（print） | 19,132,946 | `ab29167ce811d27b5b8776a575da23e145ad6872982c06cebdb6627bc44c3928` |
| `La-Lucerna-VOL7-it-ja-web.pdf`（web） | 1,485,059 | `c3acd40096ccca5b7abe3b9ae0770fc5b14c4978bae1040ff1dae0548726a321` |
| `2026-w50-it-ja.text.md` | 47,105（1331 行） | `4ff2fa39ce9778f86efd116e1ef8f9da0cabf2fb743a84a1cb6fc900f1d92bfa` |
| `cards/` | 7,576,161 B | — |

- SVG 8 张：本轮仅 p2/p4/p6 变（`5cd72709…` → `f5600751…`、
  `8ead6f65…` → `6fefb989…`、`64f41d81…` → `f2f860f4…`）；
  p7/p8 与 12-02 KIT 所列不同（`c71ecbba…` / `49c3987f…`），
  是 ja-fix1（01:52）所致——fix1 自己的 `gates-ja.json` 已列
  这两个值，与本轮产物逐字节相同；p1/p3/p5 与 12-02 逐字节相同。

## 注

1. **本版现未达到入仓定稿条件**：occlusion 3 COVER（P4）与
   adjudicate FAIL（Layer A 3 removed / 4 added）均为 ja-fix1
   既有项，本轮未引入、未修。按 repo AGENTS.md，入仓须一轮
   独立全量校对零问题 + 几何重叠审计零 flags——本版两项均未过。
   两项的修法（P4 版式调整 / P8 题干翻译的 freeze 政策裁定）
   须协调员另派 fix，不属本次同步范围；本轮未擅改。
2. 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
   Discord；未跑 `node lint.mjs --write`，未手改 index.json。
   同步完 ≠ 定稿：round1 全量校由协调员另派（SOP §8.4）。

## 日志（本轮）

`hidden_files/w50/scratch-it-sync-B/sync-fix9fix10/`：
`apply_sync_fix9fix10.py` + `apply-sync910.log`、`wait-lock-sync910.sh` +
`mytoken-fix9fix10.txt`、`release-lock-sync910.sh`、`render_one_B3.sh` +
`verify_fix9fix10.py` + `render-ja-b3.log`、`run_gates_itB3.py` +
`run-gates-ja-b3.out` + `gates-ja.json`、`freeze-baseline-ja.log`、
`freeze-diff-ja.json/.log`、`p8-extract-ja.json/.log`、
`p8-compare-ja.json/.log`、`occlusion-ja.json/.log`、`boxtitle-ja/`、
`boxtitle-ja.log`、`spill-ja/`、`spill-ja.log`、`sweep-ja.log`、
`adjudicate-ja.log`、`run_pdf_gates_itB3.py` + `pdf-gates-ja.json`、
`layout-ja-print.txt`、`layout-ja-web.txt`、`postsync-svg-ja.txt`、
`ja-p4-crop-y1050-1300.png`、`ja-p4-crop-y850-1150.png`、
`adjudicate_it_c.py`（引自 `scratch-it-fanout-C/`）、`sweep_it_B.py`。
既有缺陷证据：`hidden_files/w50/scratch-it-ja-fix1/occlusion-ja.log`、
`hidden_files/w50/scratch-it-ja-fix1/adjudicate-ja.log`、
`hidden_files/w50/scratch-it-ja-fix1/gates-ja.json`。
