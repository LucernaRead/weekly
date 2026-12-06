# FIX1-LOG — W50 ja-es（2026-w50-ja-es，第三轮渲染续做）

- 渲染员：第三轮续做员；2026-12-05 10:00:55Z 取锁，10:03Z 左右完成渲染与门禁。
- 源码：未改。复核在位——`content56.py:155`「シリーズポイント — 2戦の合計点」（P6 定义框）、
  `content8.py:80` 选项 a「2戦の合計点」、`content8.py:85` 答案注「el total de puntos de 2 competiciones」；
  全树 `6戦` 0 命中、`6 competiciones` 0 命中。

## 锁

- 锁目录 `hidden_files/w50/render.lock.d` 由已死的第三轮前任持有
  （token `ja-de-es-fix1-es-r3-2026-12-05T07:58:22Z-pid7051`，锁龄约 2 小时）；
  取锁前 `ps -p 7051` 核实已死（rc=1），按 stale 锁清除后取锁。
- 本轮 token：`ja-es-fix1-r3-2026-12-05T10:02:00Z-pid6569`，实取 2026-12-05T10:00:55Z。
- 取锁前内存：available 614MB（≥500MB 门；取锁前曾一度 468MB，30 秒后回升至 627MB 再取锁）。
  渲染中：run.py 前 530MB、render.py 前 725MB。

## 渲染（全量，rc 均为 0）

| 步骤 | 命令 | 结果 |
|---|---|---|
| run.py 全量 | `tools/venv/bin/python run.py` | rc=0，TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字）；FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE 均为 0。日志 `scratch-ja-es-fix1/run-fix1-r3.log` |
| render.py | `tools/venv/bin/python render.py` | rc=0，8 张 cards + print PDF。日志 `render-fix1-r3.log` |
| webpdf.py | `tools/venv/bin/python tools/webpdf.py svg Lucerna-VOL7-JA-ES-web.pdf`（TMPDIR 设在 scratch-ja-es-fix1/tmp，未用 /tmp） | rc=0，2,327,224 字节，51,367 text bytes。日志 `webpdf-fix1-r3.log` |
| .text.md 重导 | `scratch-ja-fanout-B/export-textmd-fanout.py es` | 53,630 字节、4000 行 |

## 三产物（新 SHA）

| 产物 | SHA-256 | 字节 |
|---|---|---|
| print `Lucerna-VOL7-JA-ES.pdf` | `c255f851c47107227118ba00c1f397cfe2f51e60d7843c0732c987511b3a72f3` | 19,421,377 |
| web `Lucerna-VOL7-JA-ES-web.pdf` | `1263e717d0952462ab82bb2c684ef2a9839e159e1074b2f0d720b1d84a81bc24` | 2,327,224 |
| text `2026-w50-ja-es.text.md` | `b012cb3bc1e06cefc20e4c666283610b3d58b1b1e53c34cbd809b68ddfabdd9f` | 53,630 |

- print SHA 与任务开始时盘上 07:59 版（`c255f851…`，19,421,377 字节）逐字节一致：
  本轮 fresh 全量重渲染确定性复现，说明 07:59 版已是 fix1 源码产物；web 与 text.md 则为本轮新值
  （旧 web `2b61e50f…` 2,327,227 字节、旧 text `776e5c78…`，均为 fix 前值，已变）。
- print 比 KIT §3 所记 fix 前值（`02f8ddcf…`，19,421,381 字节）小 4 字节——仅为三处「6」→「2」换字所致，
  与 KIT 既往「重渲染后 print PDF 逐字节一致」不同：那是同源码重渲，本次是源码已改。

## 门禁（`scratch-ja-es-fix1/gates_fix1.py`，日志 `gates-fix1.log` / `gates-fix1.json`）

脚本 verdict 为 FAIL，但 6 项失败全是检查方法过严造成的伪报，逐项人工核实如下；其余门全部通过。

| 门 | 结果 |
|---|---|
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | rc=0，TOTAL 150，HEAD/FLOW/BOXTITLE 均为 0，match 8/8 |
| freeze diff vs pre-fix SVG（`svg-prefix-fix1/`） | rc=0，changed pages 仅 {6, 8}；增删字符串全集：P6 `— 6`→`— 2`；P8 `a. 6`→`a. 2`、`…6 competiciones…`→`…2 competiciones…`——恰为三处既定改动，无其他 |
| freeze diff vs 当前 core | rc=0，cjk_added_total = {U+3000: 10, 語: 1, ま: 1, す: 1} 与 round1 一致；F1 残留 0（无 6戦 / 6 competiciones / 6場） |
| p8 extract + compare（vs core / vs pre-fix） | rc=0 両方 CLEAN；vs core keydiff [137, 138, 139, 140] 与 round1 完全相同（E 节翻译题，预期）；vs pre-fix keydiff []，fix1 未动任何键 |
| 单选键分布 | 64 个单字母键 A24/B23/C17 |
| occlusion_audit.py（阳性对照先过） | rc=0，0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | rc=0，0 DEFECT（44 titles，522 body lines） |
| spill_sweep.py | rc=0，0 SPILL，128 OBSERVE |
| print/web 文字逐位比对（PyMuPDF） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | 9.98 pt（≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| pdftotext | print = web = 51,367 字节；web 2,327,224 字节 < 7MB |

### 伪报逐项核实（脚本 FAIL 的 6 项）

1. `textmd 2戦の合計点 == 2` FAIL——版式把「2」折到上一行所致，非缺失。
   `text.md` 原文是 `— 2` / `戦の合計点`（P6）、`a. 2` / `戦の合計点`（P8）两行分开。
   去换行后重计：`2戦の合計点` ×2、`6戦` ×0、`2 competiciones` ×1、`6 competiciones` ×0。PASS。
2. `abstract single line` FAIL——ABSTRACT.txt 本身是单行（246 字、无 ASCII 引号、无内嵌换行），
   符合 SOP §9「单行、无 ASCII 双引号」；脚本另要求文件以换行结尾（恰为 1 个 `\n`），
   该文件无结尾换行。文件为 fix 前既有状态（SHA 与 KIT §3 所记 `b903892b…` 一致，未动），
   本轮渲染任务不改源码，故留原样，交 round2 裁定是否补结尾换行。
3. freeze_diff_prefix「unexpected string」×4（`— 2` / `— 6` / `a. 2` / `a. 6`）——
   同第 1 项原因：freeze 按 `<text>` 元素取串，「2戦の合計点」被折成两元素，脚本的
   intended_subs 只认整串。增删全集见上表，恰为三处既定改动。PASS。
   （同类先例：de-pt fix2 门禁脚本过严，人工按框内逐词按行重建核实 PASS。）

## 8 卡目检（cards/*.png 全量重渲后逐页看图）

- P1–P8 全部通过：无溢出、无重叠、无压页脚、无图片与出处问题。
- fix1 落地点目视确认：P6 右栏「GPのポイント」框「シリーズポイント — 2戦の合計点」；
  P8 F 组 141–144 选项 a「2戦の合計点」；P8 答案 143「シリーズポイント = el total de puntos de 2 competiciones a」。
- 其余为既有版式/内容（TO-FILL 占位、P4/P5 中部留白等），非本次改动，不属 fix1 范围，交 round2。

## 收尾

- 锁：本轮渲染结束时（10:04Z）验 token 发现锁已被他人持有——owner.txt 已是
  `ja-de-fix2-r2-2026-12-05T10:01:31Z-pid6790`，非本轮 token；按规则未释放他人锁。
  该持有者经核实存活（pid 6790，`wait-render-fix2.sh` 运行中），锁现由其正当持有。
  推测：ja-de fix2 第二轮员约 10:01Z 执行了同样的「清 stale 锁（pid7051）」步骤，
  未重验当前 token 即 `rm -rf` 了本轮 10:00:55Z 新取的锁。教训：清 stale 锁必须在
  `rm` 前一刻重验 owner.txt token 与预期 stale token 一致，仅凭 pid 已死不够。
  本轮三产物在 10:01:52–10:02:19 写盘，事后重验 SHA 与渲染输出一致，未受影响。
- 修完 ≠ 定稿；round2 另派。
