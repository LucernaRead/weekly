# FIX1-LOG — 2026-w50-fr-en（法语周报 VOL.7 · 英语讲解版）

- 日期：2026-12-01（UTC 05:12–05:30 左右）；执行：fix1 接续（第二任）。
- 前任状态：被中断，只留了 `hidden_files/w50/scratch-fr-en-fix1/` 里的 `expl.py.pre-fix1`
  备份与 `lock-token.txt`（token `fr-en-fix1-33888-1796093557`），无 FIX 日志；版 PDF
  仍为 11-30 23:37 旧版（print 11027593 字节 / web 1128855 字节）。

## 一、接手时源码核查

`diff expl.py.pre-fix1 expl.py` 仅差 3 行，且 3 行均已改对（前任改了源码，未渲染、未写日志）。
逐项核对依据（核心版 `core-fr/expl.py` 的对应法语注记本身有错，英文版不可照抄）：

| # | 键 | 改前（expl.py.pre-fix1） | 改后（当前 expl.py） | 核对依据 |
|---|---|---|---|---|
| D1 | `box_senat`（expl.py:134） | `The bill goes back to the Assembly.` | `The bill goes to the joint committee.` | 所注法语句为 P6 `content56.py:165` « Le texte part en commission mixte. »（文本去混合委员会），核心法语注 "Le texte repart à l'Assemblée." 方向错。P6 NOTE 盒另有 `g6` "une nouvelle lecture: the bill goes back to the Assembly" 是另一条、语境正确，未动。 |
| D2 | `n_fill5f`（expl.py:298） | `Go to the cinema` | `Go to Futuroscope` | 所注题为 P5 `content56.py:47` "Pour voir la soirée, on peut ___ au Futuroscope."（动词 aller），核心 "Aller au cinéma" 错；电影是周三 9 日另一回事。 |
| L1 | `n_gp3`（expl.py:317） | `four tenses: choisir` | `four infinitives: choisir` | 所注题为 P7 `content7.py:77` "Une semaine en quatre temps : gagner, voter, s'illuminer et ___."，四项皆不定式；核心 "quatre temps" 错。P7 正文 "*Grammar point: four infinitives — gagner, voter, s'illuminer, choisir.*" 本就正确，佐证改向。 |

- Q58 未动：proofread-round1.md 已证 "Marseille a perdu contre Le Mans, le promu" 正确
  （P4 辩论框 "après sa victoire à Marseille" 佐证）；P8 答案 "58. Le Mans win at
  Marseille" 原样保留。
- 除 `expl.py` 三行外无其他源码改动（`content*.py`、`bslib4.py`、`svglib.py`、
  `run.py`、`render.py` 均未动；未跑 `insert.py`、未 `commit`、未 `push`、未 `lint --write`、
  未手改 `index.json`）。

## 二、重渲染

- 渲染锁：`render.lock.d/owner.txt`，noclobber 原子创建，token
  `fr-en-fix1b-11867-1796101980`，读回验证一致；渲染前 `free` available 599MB
  （≥500MB 门槛）、`df` 可用 53G；渲染中无他人锁冲突。
- `run.py`：exit 0，零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE；TOTAL 150
  （按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `render.py`：8 张 cards + 印刷 PDF；`tools/webpdf.py`：网页 PDF。
- SVG 变化确认：仅 P6/P8 哈希变（`p6-politique.svg`
  `68d4cfb2d404580143f897aa7bc4ebd809ff24eabeaca1fc77cd63c012e9207d`、
  `p8-exercices.svg`
  `d7b23e18b602381adf70aa7498e348d80fb122f73f83bf61d8f69c289997b721`），其余 6 页与
  定稿哈希逐字节相同；SVG 内旧字符串 0 残留（`goes back to the Assembly` 仅剩
  `g6` 那一条合法出现；`Go to the cinema` / `four tenses` 0 处）。
- `.text.md`：由源稿导出器（`hidden_files/w50/scratch-fr/export_fr_w50.py`，
  `W50_BUILD_DIR` 指本版目录）重跑，547 条目 / 150 题不变；与旧版 diff 仅 2 行
  （765 行 box_senat、1081 行 72. aller），与 PDF 注记一致。
  新：49562 字节，SHA-256
  `b22fda9702b9bd3ed6a7632e30d5fea6617803de1226dcab73f9e181bb3d686d`。

## 三、重渲染后 PDF

| 版 | 字节 | SHA-256 |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-en.pdf`（8 页） | 11027591 | `5842c5875ef62058ffecd7dcd9eea25e38621a6b6558f62e7979d9e0b0328c84` |
| 网页版 `La-Lucerna-VOL7-fr-en-web.pdf`（8 页，< 7 MB） | 1128852 | `675f435d9f0e88cd294495bde7797566ff045212c8932e620ff521235fe9152e` |

## 四、门禁结果（全部绿）

| 门禁 | 结果 | 证据 |
|---|---|---|
| `tools/freeze.py baseline --build` 本版目录 | **8/8** SVG 字节一致 | `scratch-fr-en-fix1/freeze-baseline.log` |
| `tools/p8.py extract --total 150` | 印出注记集 **121/150**（parse: joined） | `scratch-fr-en-fix1/p8-extract.log` / `.json` |
| `tools/p8.py compare`（对核心版 P8） | **CLEAN**，missing=[] extra_count=0 keydiff=[150] | `scratch-fr-en-fix1/p8-compare.log` / `.json` |
| `tools/occlusion_audit.py` svg/ | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默） | `scratch-fr-en-fix1/occlusion.log` / `.json` |
| print/web 文字层一致 | `pdftotext` 各 **49760 字节**，逐字节一致 | `scratch-fr-en-fix1/print.txt`、`web.txt` |
| P8 字号（PyMuPDF 实测） | print/web 均为 **min 11.25pt**（≥ 9.75pt 下限；达 SOP §1.1 目标 11.25pt） | `scratch-fr-en-fix1/p8-font.log` |
| `sweep_text_overflow.py`（right>1890 或 y>2690） | **0 flags** | `scratch-fr-en-fix1/sweep.log`（脚本 `sweep_fr_en_fix1.py`，由 proof1 版改 BASE 而来） |
| P6/P8 卡面目视 | 零问题：P6 奶油盒 « Le texte part en commission mixte. » — The bill goes to the joint committee. 在位无溢出；P8 答案区 "71. aller (Go to Futuroscope)"、"99. choisir (four infinitives…)" 在位；Q58 "58. Le Mans win at Marseille" 原样在位 | `cards/p6-politique.png`、`cards/p8-exercices.png` |

## 五、文件

- 本日志：`production/2026-w50/2026-w50-fr-en/FIX1-LOG.md`
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P6/P8 新哈希、pdftotext
  49760、`.text.md` 新 SHA/大小）与 §五 fix1 记录。
- 工作日志与门禁输出：`hidden_files/w50/scratch-fr-en-fix1/`（`work-log.md`、
  `freeze-baseline.log`、`p8-extract.log`、`.json`、`p8-compare.log`、`.json`、
  `occlusion.log`、`.json`、`print.txt`、`web.txt`、`p8-font.log`、`sweep.log`、
  `export.log`、`2026-w50-fr-en.text.md.new`）。
- 渲染锁已释放（释放前验 `owner.txt` 确为本任务 token
  `fr-en-fix1b-11867-1796101980`）。
