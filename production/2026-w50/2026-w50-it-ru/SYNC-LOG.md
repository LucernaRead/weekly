# SYNC-LOG — it-sync-C7a · 2026-w50-it-ru

7ª 复核同步：协调员裁定（2026-12-05 01:30 UTC）**7ª 正确，6ª 错误**，
原 2026-12-02 16:26「6ª 正确」裁定撤销。报纸原句「Nel ranking
stagionale l'Italia è 7ª con 9,214 punti」——「ranking stagionale」指
赛季系数表；2026 年 11 月 26 日周四欧联/欧协联之后的赛季表为英格兰
10,708、葡萄牙 9,900、比利时 9,725、德国 9,571、土耳其 9,500、西班牙
9,281、**意大利 9,214 第 7**（六个独立来源一致）。「第 6」的表（意大利
9,214、西班牙 9,125）是五年系数欧冠附加名额表，是另一张表，不能作为
「第 6」的依据。执行：it-sync-C7a，2026-12-05 01:36–01:41 UTC。

## 改动（仅一处，源码级；产物未动）

| 位置 | 改动 |
|---|---|
| `content56.py:183` | `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` → `… è 7ª con 9,214 punti.` |

- 本版源码曾于 2026-12-02 18:37 UTC 被改 7ª→6ª，**未重渲染**——产物
  （2026-12-02 10:47 渲染）一直印 7ª。本轮改回 7ª 后源码与产物重新
  一致；`freeze baseline 8/8`（下）逐字节证实，**故未重渲染**。
  本轮改回 7ª 之前，源码与核心源码的差异正是 KIT「Adjudicate FAIL
  说明」所记的唯一一项；改回后该行与核心源码逐行比对一致，差异消除。
- 改后核验：`content56.py` 内 `è 7ª con 9,214` ×1；全版 `content*.py`
  内 `è 6ª con 9,214` ×0、`7ª` ×1（仅排名句）；`La 6ª giornata di
  Champions…`（原有欧冠比赛日句）一字未动；`content12.py` `18.20` ×3、
  `17.30` ×0。讲解层无 `7ª` 对应译文——该句为意大利语核心句，无读者语
  译文——故无第二处可改。
- `18.20` 三处一字未动。

## 门禁（全部独立重跑，本轮）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（改回 7ª 的源码重跑与现产物逐字节相同；build-copy 已删，省盘） |
| freeze diff（core build-13 SVG vs 本版） | rc=0；新增 CJK 36 字（全为 U+3000 家具分隔符）、新增 Latin 串 202；核心修正串恰为预期：removed `17.30` ×3、added `18.20` ×3；added `6ª` 排名句 ×0、added `7ª` ×0、removed `7ª` ×0（7ª 排名句核心与本版相同，不进差分） |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build-11 同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（32 titles，302 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，117 candidates，117 OBSERVE） |
| sweep_it_C7a（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页相同；pdftotext 各 **51,471 B，逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 150 题（export 登记表；答案附录 1–150） |
| 冻结裁决 `adjudicate_it_B.py` | **仍 FAIL（非本轮引入，见下节）** |

## Adjudicate FAIL 残留（本轮重跑，均为与排名句无关的既有项）

- `content56.py:183`（KIT 原记的唯一差异）已消除；剩余差异：
  `content12.py:269` 与 `content34.py:211`（`instr="Abbina"` vs 核心
  `instr="Abbina le parole"`）、`content56.py:69`（注解
  `Il vincitore è scelto dalla commissione, без телеголосования` vs 核心
  `…dalla commissione musicale, senza televoto`）、`content7.py:35`
  （俄语桥接注 `Примечание: после…` vs 核心 `Nota — dopo…`）、
  `content8.py:53`（俄语题注 `Вторник 8.12: Анна…` vs 核心意大利语句）。
  以上均为 fan-out 时读者语注解/指令的既有写法（本版 `content*.py`
  除 `content56.py` 外 mtime 均为 2026-12-02 07:38，fan-out 后未动），
  改动它们超出本次 7ª 同步范围，本轮未动。
- 另 `patch_ru` 在核心 `svglib.py` 正向校验处断言失败
  （`ru _run_w site not found`）：工具锚点与核心 `svglib.py` 现状漂移，
  属工具问题，非内容缺陷，请协调员/工具维护方另查。
- 本轮任务门禁（freeze / p8 / occlusion / boxtitle / print-web / P8
  字号 / spill / sweep）全部为绿；adjudicate 残留如实记录，不掩盖。

## 目检（8 卡逐张看过，本轮）

- P1：版面干净，无溢出/重叠；`IL GIRONE (TO-FILL)` 为核心原有占位。
- P2：Gubbio 三处 `18.20` 在位（正文、侧栏 LO SAPEVI?、页底通栏标题
  `Lunedì 7 dicembre, ore 18.20`），无溢出。
- P3/P4：干净，无溢出；TO-FILL 均为核心原有占位。
- P5：Sanremo 六进一、Mina 图正常，无溢出。
- P6：UEFA 框 `L'Italia insegue il quinto posto` /
  `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` /
  `La 6ª giornata di Champions…` 三行均在框内，无溢出/重叠；
  classifica 图表、练习区、页脚 `Страница 6 из 8` 正常。
- P7：三级语言点、ERRORI TIPICI、LA PAROLA、读者来信、下期预告均
  正常，无溢出。
- P8：150 题题面 + 全部答案与简析完整，无溢出、页脚正常。

## 最终文件（产物未动，2026-12-02 10:47 渲染件；本轮 01:41 UTC 实测）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-ru.pdf`（print） | 12,240,028 | `017919e310560552ea2802ef8bf81ae90b2bf179d61ae6055c74349fa99c7594` |
| `La-Lucerna-VOL7-it-ru-web.pdf`（web） | 1,216,670 | `556b19d23dfab339a803906c351b15e9c850cac2077953759734fc99fa383ed9` |
| `2026-w50-it-ru.text.md` | 50,089，1323 行 | `d7bcfbc8314499587f8c4e8b418a55d2046c2ebf9552d2d367bd2b11087ffbc6` |
| `cards/` | （见 KIT“交付物”） | — |

### SVG SHA-256（本轮实测，gates-ru.json）

p1 `b4b734b5c9e4c91e247846058f8c777cd5171e4e4a5c9527b20a5b01dd8b9bd1`、
p2 `eaae54cc56ec67ce87d7b86fd16ea5b70915bd86fbcd28f8e78c6cf2c35bc3f5`、
p3 `687b8dc6fe6cd51f655eb6a9a04e3a8c152ccf73e1d8d578689b3e5068aff025`、
p4 `6c8080900214d2746160bb16d060ece09499e052da85296b721d901394033684`、
p5 `c8396763f1fe1259e76e5e1c8ed7b563f9bb1deb6adbc3ce5e77a72bc85e7975`、
p6 `cc0b233a71a6f1493efc150963faaadbec2a5c8d227d23f2def19e5c33edb6f4`、
p7 `9c20274b7fbdc0c842ecaa415e54d990caed5b686e1e6b5bff2ebefb978c76b4`、
p8 `2bbfe0d74b7efdef352ad0d439788b4640363bf13ebad39d778990087ae125d9`。

## 注

1. 同步完不等于定稿：本版 round1 全量校由协调员另派（SOP §8.4）。
   本轮未跑 insert.py，未 commit，未 push，未跑 lint --write，未发
   Discord。KIT 已同步更新（本节 + “Adjudicate FAIL 说明”后续裁定）。
2. KIT「Adjudicate FAIL 说明」一节原记的 10:38 核心源码单改与
   「6ª 事实上是对」的核查，已由 2026-12-05 01:30 协调员裁定推翻
   （所引第 6 名表是五年系数表，不是赛季表）；该节已补后续裁定。

## 日志

`hidden_files/w50/scratch-it-sync-C7a/`：`presync-svg-ru.txt`、
`driver-norender.sh` + `driver-norender-ru.log`、
`run_gates_C7a.py` + `gates-ru.json`、`freeze-baseline-ru.log`、
`freeze-diff-ru.json/.log`、`p8-extract-ru.json/.log`、
`p8-compare-ru.json/.log`、`occlusion-ru.json/.log`、
`boxtitle-ru.log`、`spill-ru.log`、`sweep-ru.log`、
`adjudicate-ru.log`、`run_pdf_gates_C7a.py` + `pdf-gates-ru.json`、
`gates/qc-ru/`（8 卡 + p1-top/p6-mid/p8-bottom 裁切）。

## 同步 fix9+fix10（it-sync-B，2026-12-05 10:12–10:21 UTC）

核心：fix9 build 15（P2 `il presepe`、P4 `il pareggio`/`la rimonta`/
`il girone`、P6 `la copertura` 五词补入正文）+ fix10 build 16
（Q18 题干加 `(andare)`，键 `andiamo` 不变）；核心已于 2026-12-05
10:09 UTC round8 零问题定稿（build 16）。执行：it-sync-B。

## 改动（六处，意大利语冻结正文/题干照搬核心，讲解层未动）

| 位置 | 改动 |
|---|---|
| `content12.py:170` | P2 末句后加 `In molte piazze c'è anche il presepe, con le statuine e le luci.` |
| `content12.py:243` | Q18 题干 `"Noi ___ al mercatino di Bolzano."` → `"Noi ___ (andare) al mercatino di Bolzano."`（键 `andiamo` 不变） |
| `content34.py:123` | P4 `Sassuolo–Napoli 0–0` 后加 `— due pareggi senza gol.` |
| `content34.py:125` | P4 `poi Napoli–Milan alle 20.45.` 后加 `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.` |
| `content34.py:126` | P4 `I risultati saranno inseriti prima della stampa (TO-FILL).` 后加 `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` |
| `content56.py:125` | P6 `3,4 miliardi in più.` 后加 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` |

- 改动前核验：六处锚点与核心 fix 前文本逐字节一致；五句新句 +
  新题干在本版源码中均为 0 命中；Q18 键 `andiamo` 在位。改动后核验
  （`apply_sync_fix9fix10.py` 断言）：六处各 ×1，旧裸题干 ×0。
- **6ª 一并落地**：本版源码此前为 `6ª`（01:49 纠回），但产物
  （2026-12-02 10:47 渲染）仍印 build 11 的 `7ª`——源码与产物脱节。
  本轮重渲染后产物现印 `6ª`，与核心 build 16 一致（见下文 P6 核验）。

## 渲染记录

- 取锁：`hidden_files/w50/render.lock.d`，`it-sync-B-fix9fix10
  2026-12-05T10:12:43Z pid=15243`，10:12:43Z 起轮询，10:15:19Z
  第 32 轮取到（前 holder `ja-es-fix2-2026-12-05T10:11:30Z-pid13602`
  自行释放）；取锁时可用内存 798MB（≥500MB）。
- 四版在同一持有内串行渲染：pt 10:15:25–10:16Z、本版 10:17–
  10:18:40Z、nl、ja 10:21:00Z 全部完成；锁 10:21 后验 owner 一致释放。
- `render_one_B3.sh ru`：`run.py` rc=0、TOTAL 150、零 OVERFLOW；
  `render.py` rc=0（print + web 双出）；`export_it_B.py` rc=0。
- 产物核验（`verify_fix9fix10.py`，SVG 按 ET 文本计）：六句在
  SVG（p2/p4/p6）/`.text.md`/print PDF 文字层中各 ×1；`7ª` ×0；
  旧裸题干 ×0；p6 SVG `è 6ª con 9,214` ×1；p2 `18.20` ×3。

## 门禁（渲染后全部独立重跑，核心 SVG 为 build 16）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build 16 SVG vs 本版） | rc=0；新增 CJK 36 字（全为 U+3000 家具分隔）、新增 Latin 串 199（讲解层）；核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0 |
| 冻结裁决 `adjudicate_it_B.py` | **FAIL（既有项，非本轮引入；见下）** |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build 11 同） |
| occlusion_audit | 自检 OK，**0 flags** |
| boxtitle_check | **0 DEFECT**（32 titles，302 body lines） |
| spill_sweep | **0 SPILL**（29 boxes，118 candidates） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | PyMuPDF 逐页相同；pdftotext 各 **51,850 B，逐字节相同**；`pdftotext -layout` 两版亦逐字节相同（106,274 B） |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同） |
| .text.md 答案 | 1323 行，distinct 150，missing=[]、extra=[] |

- **Adjudicate FAIL 仍为既有项**（与 12-02 同步后完全同一集合，
  本轮零新增；fix9/fix10 串不在任何差异中）：`content12.py:269`
  与 `content34.py:211`（`instr="Abbina"` vs 核心
  `instr="Abbina le parole"`）、`content56.py:69`（注解
  `Il vincitore è scelto dalla commissione, без телеголосования`
  vs 核心 `…commissione musicale, senza televoto`）、
  `content7.py:35`（俄语桥接注解）、`content8.py:53`（俄语图注）；
  另 `patch_ru` 在核心 `svglib.py` 正向校验处断言失败
  （`ru _run_w site not found`，工具与核心 svglib 现状漂移，
  非同步所致）。**此前 C7a 项 `content56.py:183`（7ª/6ª）已消除**——
  本版与核心源码现均为 6ª，逐行比对一致。

## 目检（8 卡逐张）

- P1：干净，无溢出。P2：presepe 句在位、Q18 题干
  `Noi ___ (andare) al mercatino di Bolzano.` 在位、Nota 词注盒完整、
  `18.20` 三处在位；无溢出/重叠。P3：干净，无改动。
  P4：三处补入均在位（pareggi / rimonta / girone）、Nota 盒完整、
  classifica + 赛程表 + 练习区完整、E TU? 盒完整；无溢出/重叠。
  P5：干净，无改动。P6：copertura 句在位、UEFA 框
  `è 6ª con 9,214 punti` 在位（**本轮前产物为 7ª，现已为 6ª**）、
  图表 + 练习区完整；无溢出。P7：干净，无改动。
  P8：干净，150 答案 + 范文 + Vermeer 图完整。

## 最终文件（2026-12-05 10:18 UTC 实测）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-ru.pdf`（print） | 12,240,254 | `0d1b86d5b6793c4a1923c0f7bab5581473d861eca523b659f1a9496160365759` |
| `La-Lucerna-VOL7-it-ru-web.pdf`（web） | 1,216,870 | `d9434525b1390ae40c41f1f8313c841ab836a0ed56fb8587c7c1471b37ba6b70` |
| `2026-w50-it-ru.text.md` | 50,450（1323 行） | `08eadf948a58a6a30c5354bb0b6a21f8406a1f76965de941452c3c7fb277e593` |
| `cards/` | 7,365,106 B | — |

- SVG 8 张：仅 p2/p4/p6 变（`eaae54cc…` → `9afe4407…`、
  `6c808090…` → `7be7f751…`、`cc0b233a…` → `0ac97ada…`），
  其余 5 张与同步前逐字节相同。

## 注

1. 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
   Discord；未跑 `node lint.mjs --write`，未手改 index.json。
   同步完 ≠ 定稿：round1 全量校由协调员另派（SOP §8.4）。
2. Adjudicate 仍 FAIL（上文既有项）与 12-02 同步后相同；定稿门
   须协调员另派修（改动读者语注解/指令超出本次同步范围）。

## 日志（本轮）

`hidden_files/w50/scratch-it-sync-B/sync-fix9fix10/`：
`apply_sync_fix9fix10.py` + `apply-sync910.log`、`wait-lock-sync910.sh` +
`mytoken-fix9fix10.txt`、`release-lock-sync910.sh`、`render_one_B3.sh` +
`verify_fix9fix10.py` + `render-ru-b3.log`、`run_gates_itB3.py` +
`run-gates-ru-b3.out` + `gates-ru.json`、`freeze-baseline-ru.log`、
`freeze-diff-ru.json/.log`、`p8-extract-ru.json/.log`、
`p8-compare-ru.json/.log`、`occlusion-ru.json/.log`、`boxtitle-ru/`、
`boxtitle-ru.log`、`spill-ru/`、`spill-ru.log`、`sweep-ru.log`、
`adjudicate-ru.log`、`run_pdf_gates_itB3.py` + `pdf-gates-ru.json`、
`layout-ru-print.txt`、`layout-ru-web.txt`、`postsync-svg-ru.txt`、
`adjudicate_it_B.py`、`map_it.py`、`apply_fanout_it.py`、`sweep_it_B.py`。
