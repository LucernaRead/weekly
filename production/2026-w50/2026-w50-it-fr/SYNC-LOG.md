# SYNC-LOG — it-sync-B · 2026-w50-it-fr

同步：core-it fix8 build 14 已落地（2026-12-05 01:53–01:54 UTC；最终裁定
01:50 UTC：**UEFA 排名 6ª 正确、Gubbio 点灯 18.20 正确**；01:30 的 7ª
裁定已撤销）。本版同步只涉及排名句一处，Gubbio 三处一字未动。
执行：it-sync-B（接续员），渲染 2026-12-05 04:09–04:12 UTC。

## 改动（仅一处；源码由前任员纠回，本轮核验在位、未再改源码）

| 位置 | 改动 |
|---|---|
| `content56.py:183`（P6 UEFA 排名盒） | `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` → `… è 6ª con 9,214 punti.` |

- 接续前核验：`content56.py:183` 已是 `6ª`（前任员 01:49 纠回，
  mtime 01:49:19Z）；全版 `content*.py` 内 `è 7ª con 9,214` ×0；
  `:184` 原有句 `La 6ª giornata di Champions…` 一字未动；
  `content12.py` `18.20` ×3、`17.30` ×0。讲解层无法语译文引用该
  排名句（意大利语核心句），故无第二处可改。
- 同步前盘上状态：SVG 仍为 7ª（presync6-svg-fr.txt 01:49 快照，
  本轮渲染前复核哈希逐字节一致）；**无 PDF**（本版 12-02 fan-out
  后从未渲染过，`cards/` 为空）；`.text.md` 仍印 7ª。

## 渲染记录

- 取锁：`wait-lock-B6.sh fr`（锁目录为任务指定的
  `weekly-git/tools/render.lock.d`，noclobber 原子建锁、读回校验），
  04:09:49Z 一次取到（`it-sync-B-fr 2026-12-05T04:09:49Z
  pid=15687`，取锁时锁空闲）；渲染前可用内存 1879MB（≥500MB），
  磁盘 57G 空闲。
- `render_one_6.sh fr`：`run.py` rc=0、TOTAL 150、零 OVERFLOW；
  `render.py` rc=0（print + web 双出，web 经 `tools/webpdf.py`）；
  `export_it_A.py fr` rc=0。渲染 04:09:58–04:12:16Z。
  渲染后核验：p6 SVG 含 `è 6ª con 9,214` ×1、全部 SVG 内 7ª ×0；
  p2 SVG `18.20` ×3、`17.30` ×0；`.text.md` 内 `6ª` ×1、`7ª` ×0、
  `18.20` ×3、`17.30` ×0（grep 与 Python 去 base64 交叉核验一致）；
  print PDF 文字层含 `è 6ª con 9,214` ×1。
- 锁释放：锁目录验 token 一致后删 `owner.txt`（注：旧
  `release-lock-B.sh` 指向另一锁目录
  `hidden_files/w50/render.lock.d`——本轮未用它；释放的是任务指定
  的 `tools/render.lock.d` 内的本人 token，见
  `wait-lock-fr6.log`）。锁目录留空，未动他人锁。
- 锁观察（与本次渲染无关，仅记）：另有一套锁目录
  `hidden_files/w50/render.lock.d` 仍在被 fr-sync-D 等员使用，
  04:10:32Z 时 fr-sync-D 在其上取锁并开始渲染 fr-nl 版——两套锁
  目录并存期间存在并发渲染可能；本轮渲染未受影响（内存始终
  ≥1289MB，产物 SHA 与渲染日志逐字一致）。

## 产物（2026-12-05 04:11–04:12 渲染，8 页）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print `La-Lucerna-VOL7-it-fr.pdf` | 12,073,023 B | `bb91588e032ed8454380ff02feda57a6ca761642810b3a30828d26d02b61eff8` |
| web `La-Lucerna-VOL7-it-fr-web.pdf` | 1,073,642 B | `e4e0e3f56dbbb5cdcd777fe28ef0900f90cdb48754bc7dc559789f23c03f0d69` |
| `2026-w50-it-fr.text.md` | 45,017 B，1323 行 | `a7e504b6b1b00e5b63ba0675efae78bcbb2e90fdba57723857bd4df58e028155` |
| cards P1–P8 PNG | 合计 6,950,046 B | — |

- 同步前无旧产物可比（本版首次渲染）；p6 SVG
  `e9d6801b91f17f5081216bd090122ff77cd0b8039a5092d21075c56744a27d51`。

## 门禁（渲染后全部独立重跑，全绿；日志在 `hidden_files/w50/scratch-it-sync-B/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build-14 SVG vs 本版） | rc=0；核心修正串全 0（added 18.20 / 7ª / 6ª、removed 17.30 / 7ª 均为 0——核心已是 build 14 的 6ª/18.20 态，与本版一致）；新增 CJK 44 字（全为 U+3000 家具分隔符）、新增 Latin 串 367 |
| 冻结裁决 `adjudicate_it_A.py` | **PASS** |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[45, 134, 150]（信息性，与 it-en 同步前同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，207 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，61 candidates，61 OBSERVE） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页相同；pdftotext 各 **45,735 B，逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 150 题（export 登记表；答案附录 1–150） |

## 目检（8 卡中 P2/P6 逐张看过，本轮）

- P6：UEFA 框 `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`
  清晰在框内，无溢出/重叠；`La 6ª giornata di Champions…` 下一行
  正常；整页干净。
- P2：三处 `18.20` 均在位——正文 `alle 18.20, si accende
  l'albero…`、LO SAPEVI? 侧栏 `7 dicembre, ore 18.20: Gubbio
  accende…`、页底通栏标题 `Lunedì 7 dicembre, ore 18.20`；版面干净。
- 其余 6 卡未逐张目检（本次为同步重渲染，内容除排名句外与
  12-02 fan-out 构建一致；门禁全绿），留待 round2 全量校对。

## 说明

- 本版此前无 WEEKLY-KIT.md（12-02 fan-out 后未写 KIT、未渲染）；
  KIT 由本轮新建（交付物 / 门禁 / 同步记录均以本次实测为准）。
- 未动：核心版 `core-it`（只读核对）、其他 it 版、其他周；未跑
  `lint --write` / `insert.py`，未 commit，未 push，未发 Discord，
  未运行 `dump_reg.py`。

---

## 复核重渲染（it-sync-A，2026-12-05 04:29–04:32 UTC）

- 原因：A 组派单与 B 轮重叠；按 A 组任务复核重渲染 + 独立重跑
  全部门禁，确认 B 轮产物。**本轮未改源码**（`content56.py:183`
  仍为 6ª，`content12.py` 18.20×3）。
- 取锁：`it-sync-A-2026-12-05T04:29:20Z pid=39717`，23 次 5 秒
  轮询后约 04:31:10 取到（锁目录为 A 组任务指定的
  `hidden_files/w50/render.lock.d`；其间锁主为 en-sync-C-zh-cn；
  未删/未改他人 owner.txt）。渲染前内存 1399MB 可用；释放前验
  owner 一致，04:32:50 释放。
- 渲染：04:31:12–04:32:29；`run.py` rc=0、TOTAL 150（A2 47 /
  B1 70 / B2 33，model words 91）；`render.py` rc=0；
  `export_it_A.py` rc=0；无 FLOW OVERFLOW / TOO WIDE 警告。
- 核验：源码/SVG/print/web/`.text.md` 五层一致——`6ª con 9,214`
  各 1 处（`.text.md` 行 711）、`7ª` 全 0、`18.20` 各 3 处、
  `17.30` 全 0。print PDF 文字层实测 `è 6ª con 9,214` 1 处、
  `è 7ª con 9,214` 0 处、`18.20` 3 处。
- 门禁（全部独立重跑，全绿；核心快照为 fix8 build 14 态
  6ª + 18.20，与本版一致）：freeze baseline **8/8**；
  freeze diff rc=0（新增 CJK 44、Latin 367，与 B 轮相同）；
  p8 extract **150/150**、p8 compare **CLEAN**（missing=[]、
  extra=[]、keydiff=[45, 134, 150]，与 B 轮相同）；occlusion
  **0 flags**；boxtitle **0 DEFECT**（24 titles，207 body lines）；
  spill **0 SPILL**（29 boxes，61 candidates，61 OBSERVE）；
  print/web 文字层各 **45,735 B** 逐字节相同；P8 最小字号
  **9.75pt**；`.text.md` 答案 distinct 150。
- 新产物（现盘为准）：print `La-Lucerna-VOL7-it-fr.pdf`
  12,073,023 B，
  sha256 `bb91588e032ed8454380ff02feda57a6ca761642810b3a30828d26d02b61eff8`
  （与 B 轮**逐字节相同**，确定性重建）；web 1,073,636 B，
  `1ef0f355bd2a6d7376a96397fdac418296d5a13c3c36b243c6c518cf1ad6514d`
  （与 B 轮的 1,073,642 B 差 6 B，webpdf 输出非确定性字节差；
  文字层与 B 轮逐字节相同 45,735 B，门禁全绿）；text.md
  45,017 B，1323 行，
  `a7e504b6b1b00e5b63ba0675efae78bcbb2e90fdba57723857bd4df58e028155`
  （与 B 轮**逐字节相同**）；cards 合计 6,950,046 B（与 B 轮同）。
- SVG 8 张与 B 轮 postsync 逐字节相同。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
- A 轮日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-fr.log`、
  `render-fr.log`、`freeze-baseline-fr.json/.log`、
  `freeze-diff-fr.json`、`p8-extract-fr.json`、`p8-compare-fr.json`、
  `occlusion-fr.json`、`boxtitle-fr/`、`spill-fr/`、
  `gates-fr.json/.log`、`presync-svg-fr.txt`、`postsync-svg-fr.txt`、
  `core-svg-snap-fr/`）。

## fix9+fix10 同步（it-sync-A，2026-12-05 10:33–10:34 UTC）

- 任务：core-it fix9（build 15：P2 `il presepe`、P4 `il pareggio`/
  `la rimonta`/`il girone`、P6 `la copertura` 五词补入正文）+
  fix10（build 16：Q18 题干加 `(andare)`，`content12.py:243`，
  键 `andiamo` 不变）同步进本版。核心 2026-12-05 10:09 UTC
  round8 零问题定稿（build 16）。
- 源码改动（6 处，与核心逐字一致；讲解层未动）：`content12.py:170`
  presepe 句、`content12.py:243` 题干 `(andare)`、`content34.py:123`
  pareggi 句、`content34.py:125` rimonta 句、`content34.py:126`
  girone 句、`content56.py:125` copertura 句。改后逐行与核心核对，
  5 句正文 + 题干均与核心 build 16 逐字节相同，键 `andiamo` 不变。
- 渲染：10:33:24–10:34:06 UTC（锁 `hidden_files/w50/render.lock.d`，
  token `it-sync-A-2026-12-05T10:25:51Z pid=28123`，四版同一持有内
  串行）。run.py rc=0（TOTAL 150）、render.py rc=0、export rc=0。
  核验（空白归一化后计数）：6 串在 SVG 与 text.md 各 ×1，旧裸题干
  ×0；p8 SVG 与同步前逐字节相同（`aeb6c5f9…`）。SVG 仅 p2/p4/p6 变，
  p1/p3/p5/p7/p8 字节不变。
- 门禁（全部独立重跑，全绿；核心快照为 build 16）：freeze
  baseline **8/8**；freeze diff rc=0（新增 CJK 44、Latin 367）；
  p8 extract **150/150**、p8 compare **CLEAN**（missing=[]、
  extra=[]、keydiff=[45, 134, 150]）；occlusion **0 flags**；
  boxtitle **0 DEFECT**（24 titles，207 body lines）；spill
  **0 SPILL**（29 boxes，62 candidates，62 OBSERVE）；print/web
  文字层各 **46,115 B** 逐字节相同；P8 最小字号 **9.75pt**；
  `.text.md` 答案 distinct 150。头条溢出扫查 0 flags。
- 目检（8 卡全看过，本轮）：p2 presepe 句 + Q18 `(andare)` 在位；
  p4 三句在位；p6 copertura 句在位；p1/p3/p5/p7/p8 无变化、无
  溢出、无遮挡。P8 答案 18 仍为 `andiamo`。
- 新产物：print `La-Lucerna-VOL7-it-fr.pdf` 12,073,239 B，
  sha256 `abd921267ef6f7bca69dcb23341762d8f96c3ad5ae25ede59d669a719790eceb`；
  web 1,073,857 B，
  `0ca32e45e489fdb0a23d8afba3ef02b1fed4cf497b808502a404167d1a0564ab`；
  text.md 45,378 B，1323 行，
  `abb4f783012bdafe13c7b1fa69e2f8f56679fae3d950f2809b65541ca9492c5c`；
  cards 合计 7,003,422 B。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
  日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-fix910-all.log`、
  `render-fix910-fr.log`、`freeze-baseline-fix910-fr.json/.log`、
  `freeze-diff-fr.json`、`p8-extract-fr.json`、`p8-compare-fr.json`、
  `occlusion-fr.json`、`boxtitle-fr/`、`spill-fr/`、`gates-fix910-fr.json/.log`、
  `postsync-fix910-svg-fr.txt`、`core-svg-snap-fr/`、
  `sweep-fix910.log`、`normgrep.py`）。

## fix1（round1 R1-1/R1-2/R1-3，2026-12-05 10:52–10:53 UTC；补记）

- 任务：round1 两处答案键法语化 + 引导语措辞润色。源码改动（5 处）：
  `content34.py:105` Q45 键改回 `Santa Lucia è domenica 13 dicembre.`、
  `content8.py:62` Q134 键改回 `Il sorteggio è a Belfast.`、
  `content12.py:269` / `content34.py:211` / `content8.py:86` 引导语
  `Associe mots et définitions` → `Associe les mots à leur définition`。
  Q5/Q32 合法法语注释不动。
- 渲染：10:52:27 取 goals 侧锁（`it-fr-fix1 2026-12-05T10:51:57Z
  pid=54855`），run.py rc=0 TOTAL 150、render.py rc=0、export rc=0；
  10:53:54 token 复核后释放。
- 新产物：print 12,073,250 B
  `d1c56f0ad2187c71bb343dfc1d8a8b7277cec01f52ef8406b5490b7a56b6842c`；
  web 1,073,882 B
  `6b501b3bc3b7d5511eec7e1f40ccef8468f82af829e5b87db34182ff1bca2d27`；
  text.md 45,401 B
  `560f837f9935fd79f3a365a1d75a8c33d57a85184d2deaba4e97b3da58e156da`。
- 门禁：p8 extract 150/150、p8 compare CLEAN keydiff=[150]；print/web
  文字层各 46,138 B 逐字节相同；但 occlusion **2 flags TEXTX**（新引导语
  过长，P4/P8 重叠 40.2px），未清零，留待 fix2。详见
  `hidden_files/w50/scratch-it-fr-fix1/WORK-LOG.md`。
- 定性更正：此前各节所写 `keydiff=[45, 134, 150]（信息性）` 有误——45/134
  是答案键语言错误（fix1 已修），非信息性差异；现 keydiff 只剩 [150]。

## fix2（round2 R2-1/R2-2/R2-3，2026-12-05 15:17–15:20 UTC）

- 任务：round2 两处文字重叠（P4 B 组引导语压 Q58 题干 40.2×8.0px；
  P8 F 组引导语压 H 组模型文首行 40.2×11.5px）+ KIT 文档滞后。
- 源码改动（2 处）：本版 `bslib4.py:239`（`match_set` instr 行）字号
  19.5→16.5（附注释；`ex()` instr 行不动）；映射表
  `hidden_files/w50/scratch-it-fanout-A/map_it_A.py:534` fr 区 instr 值
  更新为新措辞（dict 一键一值，即替换旧值）。措辞三处不动。
  选型依据：19.5 下无任何带冠词的正确法语措辞能塞进 254.5px 预算
  （实测最接近 `Associe les mots : définitions` 259.0px）；16.5 下新串
  249.2px，余量 5.2px；独行方案未取（改动大、P8 有 FLOW OVERFLOW 风险）。
- 渲染：15:17:15Z 取 goals 侧锁（`it-fr-fix2 2026-12-05T15:17:05Z
  pid=59799`，等约 2 分钟；锁主 it-sync-C 当时仍在跑 gates，未动其锁；
  tools 侧锁全程空闲）；渲染前可用内存 1525MB；run.py rc=0 TOTAL 150、
  render.py rc=0、export rc=0；无 FLOW OVERFLOW / TOO WIDE 警告；
  15:20:05Z token 复核后释放。
- 新产物：print 12,073,260 B
  `4e3c7db7f36ea700805706d422cc7f02b015ba95bd349664ad986d77ed7e3787`；
  web 1,073,888 B
  `f9ccfc402977b22996ae1ccd254126f39941cfe7aac6d48ec3f46c8a84a6e436`；
  text.md 45,401 B（与 fix1 逐字节相同）
  `560f837f9935fd79f3a365a1d75a8c33d57a85184d2deaba4e97b3da58e156da`；
  cards 合计 7,003,428 B。
- 门禁（全部独立重跑）：freeze baseline **8/8**；freeze diff rc=0（新增
  CJK 44 全 U+3000、Latin 365）；p8 extract **150/150**、p8 compare
  **CLEAN** keydiff=[150]；occlusion 自检 OK、**0 flags**（NEW vs core 0）；
  boxtitle **0 DEFECT**（24 titles，207 body lines）；spill **0 SPILL**
  （29 boxes，62 candidates，62 OBSERVE）；print/web 文字层各 **46,138 B**
  逐字节相同（逐页亦相同）；P8 最小字号 **9.75pt**；`.text.md` 答案
  distinct 150。adjudicate FAIL `['bslib4.py']` 仅此一项——有意的单数字
  版式偏离（match_set instr 16.5），内容文件已全绿。
- 目视确认：P4/P8 裁图（`scratch-it-fr-fix2/crop-p4-fix2.png`、
  `crop-p8-fix2.png`）亲眼确认两处重叠消失、两处文字均可读；SVG 实测
  间隙各 5.2px（偏薄，已登记）。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
  日志：`hidden_files/w50/scratch-it-fr-fix2/`（`render-fix2-fr.log`、
  `gates-fix2.json/.log`、`freeze-baseline-fix2.json/.log`、
  `freeze-diff-fix2.json`、`p8-extract-fix2.json`、`p8-compare-fix2.json`、
  `occlusion-fix2.json/.log`、`boxtitle-fix2/`、`spill-fix2/`、
  `postsync-fix2-svg-fr.txt`、`crop-p4-fix2.png`、`crop-p8-fix2.png`、
  `wait-and-render-fix2.sh`、`gates_fix2.py`）。详见本版 `FIX2-LOG.md`。
