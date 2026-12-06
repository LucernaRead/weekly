# SYNC-LOG — 2026-w50-fr-de（法语周报 VOL.7 · 德语讲解版）fix5 同步（T1/T2）

- 日期：2026-12-05（UTC）；执行：fr-sync-A2 渲染员。同步依据：核心版 `core-fr` fix5 定稿（round6 零问题，见 `core-fr/FIX5-LOG.md`），两项——T1（`content8.py:115` C 阅读短文下午句：`donnent au Téléthon` → `achètent des lumignons au marché de Noël`）、T2（`content8.py:193` H 写作范文晨句：`des bénévoles vendaient des gâteaux pour la recherche. J'ai donné au 36 37.` → `on présentait les candidates de Miss France et les équipes du derby`）；`content8.py` T1/T2 两句与核心版逐字相同。`expl.py` 未动。范文改后 96 词；Q125–129 键不变（125 A / 126 B / 127 A / 128 A / 129 A）。
- 流程：取锁 07:42:56 起、第 202 次尝试 07:46 左右取到（token `fr-sync-A2-fr-de-2026-12-05T07:42:56Z-pid-76149`；中途锁主依次为 zh-cn-render6c6-en、zh-cn-fr-fix1），渲染前可用内存 892MB；`build.sh fr-de` 07:46:27–07:47:35（run/render/webpdf/export 均 rc=0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150），锁于渲染完成后验 token 释放（07:47:51），门禁在锁外跑（`run_gates_sync_E.py fr-de` rc=0）。**未改源码、未 commit/push、未跑 `lint --write` / `insert.py`、未发 Discord。**工作目录 `hidden_files/w50/scratch-fr-sync-A2/`（`build-fr-de.log`、`gates-fr-de.log`、`gates-fr-de.json`、`sha-after-fr-de.txt`、`svg-after-fr-de.txt`）。

## 一、同步前后 SHA

| 产物 | 同步前（fix4 态） | 同步后（fix5，07:46–07:47） |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-de.pdf`（8 页） | 11031780 字节，`cc8baee5825fbd1dc90c7aa50cc5ea7617a5df413c54d06634357a1bc06f0e4e` | **11031731 字节，`ae06ccac4f31b7a950cb4edd6fbcd49e9ae960357d56bb78bf19ac8ac6ae0faa`** |
| 网页版 `La-Lucerna-VOL7-fr-de-web.pdf`（8 页） | 1133054 字节，`1ee06434d0b9961f5271fc4bddbbbbaee6a61c3b80b761879651aaa61237b0a8` | **1132998 字节，`1d39d627c0c65b3dae74d0599b60bfec9f066463fd905a035f3ad62bb3ada283`** |
| `.text.md` `2026-w50-fr-de.text.md` | 50416 字节，`b119d39000f031316ed786397586101e7fa493bef5b6d9260776ac83e9954678` | **50429 字节，`8ce5e3f05a197e3644c94bee2c6c6224c58dfaec321b9da676b6627067272abd`** |

- SVG 哈希：仅 P8 一张变（`a160b18e…` → `7600839cadee294160e675843f3947ff34d582332eac5f28db85ea817376fe24`）；P1–P7 与同步前逐字节相同（p1 `2ada5665…`、p2 `198e80e1…`、p3 `ef0bd022…`、p4 `e9cda4c8…`、p5 `0c5503be…`、p6 `cce62ce1…`、p7 `8de1d819…`）。

## 二、五层核验（源码 + SVG `<text>` 节点拼接 + print/web PDF 文字层 `-raw` 去空白归一化 + `.text.md`）

- T1 新句「achètent des lumignons au marché de Noël」：源码 1、SVG 拼接 1、print-raw 归一化 1、web-raw 归一化 1、`.text.md` 1。T2 新句「on présentait les candidates de Miss France et les équipes du derby」：五层各 1。旧串 `donnent au Téléthon` / `J'ai donné au 36 37` / `vendaient des gâteaux`：五层全 0。`.text.md` 与 fix4 态 diff 恰为 2 行（L1007、L1059）。
- `jeudi 26`：五层各 4 处（fix4 态不变）。`mercredi 26` / `rétablie par le Sénat` / `refusée par les députés` / `471,60`：五层全 0（fix4 态不变）。F7/F8 新句：源码 1、`.text.md` 1（其余层同 fix4）。
- 附录 ANTWORTEN 节人工重验：150/150、missing=[]（gates 附录 distinct 报 `distinct=1`、missing 除 109 外全部是脚本 bug——答案分属多段落，`^(\d{1,3})\.\s` 的 `or` 短路只取首段行首号；本轮未改脚本，留待修脚本；脚本结论作废）。
- 答案串：`117. B (Finale Sonntag, den 29.)` SVG 拼接 1、print/web raw 归一化 1、`.text.md` 1（gates 直计数 0 系跨 `<text>` 节点/跨栏断行）；`119. C (Der Ausschuss scheitert Donnerstag, den 26.)` 同样五层各 1。`126. B`：SVG 拼接 1、print/web raw 归一化 1、`.text.md` 1。
- D1/D2/L1 在位：`Der Text geht an den Vermittlungsausschuss.`（SVG 拼接 1、print/web raw 归一化 1、`.text.md` 1）、`Zum Futuroscope gehen`（同上）、`vier Infinitive: choisir`（源码 1、`.text.md` 0——注记未进附录，同 fix4 态）。

## 三、门禁（全绿）

- freeze：baseline 8/8；freeze-diff 对核心新增 CJK 32 个全 U+3000、新增拉丁字符串 487 条，与 fix4 同值。
- p8：extract 121/150；compare **CLEAN**（missing=[]、extra_count=0、keydiff=[150]）。
- occlusion：**0 flags**（自检 OK）。boxtitle：37 titles、294 body lines、**0 DEFECT**。spill：33 boxes、113 candidates、**0 SPILL**（113 OBSERVE 均为邻栏标题/图注/下一节标题等非溢出项）。
- print/web 文字层：`pdftotext` 默认提取逐字节一致（各 50770 字节；`-layout` 各 104213 字节亦一致）。P8 最小字号：print/web 均为 **11.25pt**。TO-FILL 0、VOL.8 16 处。
- sweep：1 flag（`p1-une.svg`、`Le Lucerna`、1979.7、262.0）是伪报：P1 刊头为 `text-anchor="middle"`、x=975，sweep 未计 text-anchor，真实跨度在版心内；其余 0 flags。

## 四、8 卡目检（2026-12-05 本轮逐版看 `cards/*.png` 8 张）

- P1 刊头/头条/议程表/照片在位；P2 F8「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」在位；P3 金句/电影在位；P4 Q58 题干「Lille a perdu contre ___ , le promu.」与辩论框「sa victoire contre Lille」在位；P5 指示行「Ergänze den Dialog (Star Academy).」在位；P6 D1「Der Text geht an den Vermittlungsausschuss.」与 F7「annulée par le Sénat, défendue par les députés」在位；P7「vier Infinitive」与 Littré 图注在位；P8 C 节印有 T1 新句、H 节范文（MODÈLE）印有 T2 新句，答案区 `117. B (Finale Sonntag, den 29.)` / `119. C (Der Ausschuss scheitert Donnerstag, den 26.)` 在位，Q125–129 键在位。8/8 齐全、无溢出、无空白页、无压页脚，零问题。

## 五、结论

- fix5 同步完成：两处改动均已进版面、进两版 PDF 文字层、进 `.text.md`；门禁全绿；8 卡目检零问题。**修完不等于定稿，须另派 round4 全量校对**（一整轮零问题方可定稿）。

# SYNC-LOG — 2026-w50-fr-de（法语周报 VOL.7 · 德语讲解版）fix4 同步（F7/F8；Q117 复核）

- 日期：2026-12-02（UTC）；执行：fr-sync-C 接续员。上一任 fr-sync-C 员 18:50 同步源码、19:18–19:19 全量重渲染 + 全部门禁（`sync-fr-de.log`、`build-fr-de.log`、`gates-fr-de.json`，rc=0），19:26 被取消于改动区目检收尾。本日志为接续收尾：**未重渲染**（源码最后改动 18:50，早于构建 19:18–19:19；构建后源码未动，见 mtime 核对）、**未改核心、未 commit/push、未跑 `lint --write` / `insert.py`、未发 Discord、未直接 import 任何 `content*.py`**。接续员独立复核：源码五层核验（复用上一任 19:24–19:25 `verify-norm-fr-de.json`，并以 `pdftotext` 直验 + 改动区全分辨率裁图 + 8 页整页卡目检独立确认）、门禁 JSON 复读、KIT/SYNC-LOG 更新。工作目录 `hidden_files/w50/scratch-fr-sync-C/`（复用上一任目录）。
- 同步依据：核心版 `core-fr` fix4 定稿（round5 零问题）：F7 P6 养老金暂停句主语写反、F8 P2 礼物均价错、Q117 P4 赛果表星期错。Q117 已于 07:56–10:40 同步在位（见下方 Q117 记录），本次 fix4 未动 `content8.py`，仅复核。

## 一、同步前后 SHA

| 产物 | 同步前（Q117 同步态） | 同步后（fix4，19:18–19:19） |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-de.pdf`（8 页） | 11031707 字节，`7d56b3b9dcddea024731ab35b5069493dc328924223326ef177e45436553352e` | **11031780 字节，`cc8baee5825fbd1dc90c7aa50cc5ea7617a5df413c54d06634357a1bc06f0e4e`** |
| 网页版 `La-Lucerna-VOL7-fr-de-web.pdf`（8 页） | 1132982 字节，`15814afc3da47df4f268359beb2ddbde7638a94e678e1456c793cd7bd4793640` | **1133054 字节，`1ee06434d0b9961f5271fc4bddbbbbaee6a61c3b80b761879651aaa61237b0a8`** |
| `.text.md` `2026-w50-fr-de.text.md` | 50375 字节，`89c6661bcc6a27de7d84ded696d05deab1ed1f2fd2a72c64e381af7ab5d6b3bd` | **50416 字节，`b119d39000f031316ed786397586101e7fa493bef5b6d9260776ac83e9954678`** |
| SVG `p2-vie.svg` | `2173d86acf538029d037b7f235a8078eb8ba1c2462b537aef62b53d0fcb4d86a` | **`198e80e117c7b2e7600463809c2cbc6f33eca7e533e85411ea7914fa53b59e3b`** |
| SVG `p6-politique.svg` | `e0fda7b7540bceba0c958187a31e3ecf9e568b9c30e595680ea48fe4f83e6682` | **`cce62ce1deeae9ca7eefa1a91df86acbab92758e5387bd12649c2f1e448163e2`** |
| SVG 其余 6 页 | p1/p3/p4/p5/p7/p8 与同步前逐字节相同（`svg-before-fr-de.txt` vs `svg-after-fr-de.txt` 逐项比对，仅 P2/P6 变） | — |

- 渲染前可用内存 672MB（> 500MB 门槛，无需等待）；渲染锁 token `fr-sync-C-fr-de`（`take-lock.sh` noclobber 原子取锁，`release-lock.sh` 校验 owner 后释放；锁已释放，`render.lock.d/` 为空）。

## 二、改动清单（仅 F7/F8 两处；Q117 未动）

| # | 位置 | 改前 | 改后 |
|---|---|---|---|
| F7 | P6 `content56.py:103` | `…la suspension de la réforme des retraites de 2023, rétablie par le Sénat, refusée par les députés.` | `…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` |
| F8 | P2 `content12.py:171` | `…Et le budget moyen des cadeaux, c'est environ 471,60 euros.` | `…Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` |
| Q117 | P8 `content8.py:101`（本次未动） | `C. mercredi 26` → `C. jeudi 26`（07:56 已同步） | 答案键仍为 B；Q119（`C. jeudi 26`）本就正确，未动 |

- `content56.py` / `content12.py` 改后与核心版 `core-fr` 对应行逐字相同（`grep` 核对：`content56.py:103`、`content12.py:171` 全文一致）。`expl.py` 未动：讲解层无任何注记引用旧句（`mercredi 26` / `rétablie par le Sénat` / `refusée par les députés` / `471,60` 在全部 `*.py` 中 0 命中）。

## 三、核验结果（五层：源码 + SVG + print/web PDF 文字层 + `.text.md`）

核验脚本：`hidden_files/w50/scratch-fr-sync-C/verify_norm.py`（空白归一化计数 + 修正版出框扫查），输出 `verify-norm-fr-de.json`（19:25）；接续员另以 `pdftotext` 直验 P2/P6 词句在位。

| 串 | 源码 | SVG | print 文字层 | web 文字层 | .text.md |
|---|---|---|---|---|---|
| `mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `rétablie par le Sénat`（旧） | 0 | 0 | 0 | 0 | 0 |
| `refusée par les députés`（旧） | 0 | 0 | 0 | 0 | 0 |
| `471,60`（旧） | 0 | 0 | 0 | 0 | 0 |
| `annulée par le Sénat, défendue par les députés`（F7 新） | 1 | 1 | 0* | 0* | 1 |
| `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`（F8 新） | 1 | 1 | 0* | 0* | 1 |
| `jeudi 26` | 4 | 4 | 4 | 4 | 4 |
| `58. Le Mans`（Q58 已裁定，正确） | 0† | 1 | 1 | 1 | 1 |
| `117. B (Finale Sonntag, den 29.)`（Q117 答案） | 0† | 0* | 0* | 0* | 1 |
| `119. C (Der Ausschuss scheitert Donnerstag, den 26.)`（Q119 答案） | 0† | 0* | 0* | 0* | 1 |

- \* print/web 文字层精确整句计数为 0 是**多栏排版提取断行**所致，非缺失：`pdftotext` 直验 P6 印有「`suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.`」（栏间另一栏文字插在句中两行之间）、P2 印有「`cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」（同理被 `LA SEMAINE EN CHIFFRES` 栏隔断）；词句逐词均在两版文字层内。与 Q117 收尾记录的同一现象一致（题干首与选项分属不同提取行）。
- † `58. Le Mans` 与 Q117/Q119 答案串的源码层为 0，是因为答案注记只以读者语译文登记在 `expl.py`（P8 印面为法语题干 + 读者语答案简析），与 Q117 收尾记录一致，非缺失；SVG/print/web 的 `58. Le Mans` 各 1 处在位。
- D1/D2/L1 三处注记仍在位（未随 fix4 改动）：D1 `Der Text geht an den Vermittlungsausschuss.`、D2 `Zum Futuroscope gehen`、L1 `vier Infinitive: choisir`——源码各 1 处（L1 全串只在源码登记表，P8 印裸键，见 Q117 记录）；Q58 注记与赛果表未动（Q58 正确：J11 2026-11-22 马赛 2–3 勒芒，已裁定）。
- `.text.md` 与 Q117 同步版 diff 恰为 F7/F8 两行（`build-fr-de.log` diff 段），无其他差异；print 文字层 `-layout` 各 103670 → 103967 字节；默认提取各 50755 字节逐字节一致。

## 四、门禁结果（上一任 19:13–19:19 全量重跑，接续员复读 `gates-fr-de.json`，全绿）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；`run.py` / `render.py` / `webpdf.py` 均 rc=0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` 警告。

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline --build` 本版目录 | **8/8** SVG 字节一致（重建写进 scratch 副本，shipped SVG 经 guard 复核 8/8 未动） |
| `tools/freeze.py diff`（core-fr vs 本版） | rc=0；新增 CJK 32 个，全为 U+3000 分隔符（讲解层分隔） |
| `tools/p8.py extract --total 150` | 印出注记集 **121/150**（parse: joined） |
| `tools/p8.py compare`（对核心版 P8） | **CLEAN**，missing=[] extra_count=0 keydiff=[150] |
| `tools/occlusion_audit.py` svg/ | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默） |
| `tools/boxtitle_check.py` 本版目录 | 37 titles, 294 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `tools/spill_sweep.py` 本版目录 | 33 boxes, 112 candidates, **0 SPILL**, 112 OBSERVE |
| 栏头出框扫查（修正版 sweep，含 text-anchor middle/end） | **0 flags**（right>1890 或 y>2690） |
| print/web 文字层一致 | 逐字节一致（`-layout` 各 103670 → 103967 字节；默认提取各 50755 字节） |
| P8 最小字号（PyMuPDF 实测） | print/web 均为 **min 11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标） |

## 五、8 版卡面目视（接续员独立重看，零问题）

- 印刷版 PDF 渲染 8 张整页卡（`hidden_files/w50/scratch-fr-sync-C/qc-pages/fr-de-*.png`，72dpi；2×2 拼板 `sheet-fr-de-AB.png` / `sheet-fr-de-CD.png`）：8/8 齐全，刊头/图片/答案区在位，无溢出、无空白页、无压页脚。
- 改动区全分辨率裁图：P6 F7 四版同图（SHA `0c332c2f9a70d248557c4af5a7b167bd0f9eca44dedfc08a9abfc4a8ae84274b`，`fr-fr-de-p6-f7.png`）——「`annulée par le Sénat, défendue par les députés.`」完整印出，无截断；P2 F8（`fr-en-p2-f8.png`，与本版同句同渲染）——「`340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」完整印出。
- P8 答案区：Q117 `C. jeudi 26`、Q119、答案 `117. B (Finale Sonntag, den 29.)` / `119. C (Der Ausschuss scheitert Donnerstag, den 26.)` 在位（拼板目视 + `.text.md` 核对）。

## 六、文件与未做事项

- 本日志：`production/2026-w50/2026-w50-fr-de/SYNC-LOG.md`（本节为 fix4 新增；下方 Q117 收尾记录原文保留）。
- KIT 已同步更新：`WEEKLY-KIT.md` §四（新 PDF SHA/大小、P2/P6 新哈希、pdftotext 字节数、`.text.md` 新 SHA/大小）与 §五（fix4 同步记录）。
- 门禁与核验日志：`hidden_files/w50/scratch-fr-sync-C/`（`sync-fr-de.log`、`build-fr-de.log`、`run_gates_sync_C.py`、`gates-fr-de.json`、`freeze-baseline-fr-de.json`、`freeze-diff-fr-de.json`、`occlusion-fr-de.json`、`p8-compare-fr-de.json`、`p8-extract-fr-de.json`、`verify_norm.py`、`verify-norm-fr-de.json`、`sha-before-fr-de.txt`、`sha-after-fr-de.txt`、`svg-before-fr-de.txt`、`svg-after-fr-de.txt`、`qc-pages/`、`fr-fr-de-p6-f7.png`、`fr-en-p2-f8.png`、`chain.log`）。
- 未动：核心版 `core-fr`（只读核对）、fr-pt / fr-ru（已同步定稿，不碰）、fr-zh-tw（另一员收尾）、`proofread-round*.md`（历史记录）、其他周。
- 未做：`lint --write`、git add/commit/push、Discord 投递、定稿裁定——定稿由另派的各版 round2/round3 校对员裁定。

---
（以下为 Q117 同步收尾记录原文，保留不动。）

# SYNC-LOG — 2026-w50-fr-de 同步核心 fix3（Q117 干扰项 C 星期修正）

- **同步员**：fr-de Q117 同步员；任务时间：2026-12-02 05:02–05:13 EST（10:02–10:13 UTC）。
- **依据**：父线同步任务；核心 fix3（`core-fr/FIX3-LOG.md`，2026-12-02 07:51 落袋）；SOP 本地版 commit 1462daca。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-de-sync-q117/`（协调员预置 `build-q117.sh` / `gates-q117.sh` / `take-lock.sh` / `pre-sync/` 快照；本日志、`WORKLOG.md`、构建/门禁日志、核验日志、`2026-w50-fr-de.text.md.new` 导出件、`q117-crop.png`）。
- **本 KIT 不宣布定稿**：同步完不等于定稿，round3 定稿结论针对旧产物（fix1b），本次同步后须另派独立校对从头全量重校（SOP §8.4）。

## 一、同步前核心（已核验，与派单一致）

| 产物 | SHA-256 |
|---|---|
| 核心 print `core-fr/La-Lucerna-VOL7.pdf` | `493db9bb1008676a67eb3aea67e9e5e639c05045d524a297eccbfc3a9ed41de2` |
| 核心 web `core-fr/La-Lucerna-VOL7-web.pdf` | `2b1fd97551528751c5e75d2115a9995e1f81720e6fc0394f9227a187da1a891f` |
| 核心 `.text.md` `core-fr/2026-w50-fr-fr.text.md` | `5cfb66dd7bdea7e05854b3237b84ba1298091c51011658a66bd7ceacb49311a2` |

（以上引自 `core-fr/FIX3-LOG.md` §3；核心 fix3 只改 Q117 干扰项 C 一处。）

## 二、改动清单（恰好 1 行；其余未动）

| # | 文件 | 改前 | 改后 | 依据 |
|---|---|---|---|---|
| 1 | `content8.py:101`（P8 B 节 Q117，`n_mcq_b1`） | `... C. mercredi 26` | `... C. jeudi 26` | 核心 fix3 唯一改动；11 月 26 日实为星期四（`TZ='Europe/Paris' date -d 2026-11-26` → Thursday） |

- 答案键不动：117 仍为 B（`dimanche 29`，决赛确为 29 日）；题面、A/B 选项、其他任何题目均不动。C 改后仍为错误答案，仅星期正确。
- 未误改项：Q119（`content8.py:103`，`n_mcq_b3`）`C. jeudi 26` 本已正确，未动；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），未动。
- `content8.py` SHA：改前 `0cddc79fa25fbbcda00e28af3e77e68d803eb458970ad7b877131288b39ee049` → 改后 `9c32961cfd77370888b6ec17244b4a372b50eadcd7d3ace3c9a5770c714086c4`；与 `pre-sync/content8.py` diff 恰好 1 行（101c101）。
- 核心未动；未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`；未碰其他周、未手改 `index.json`。

## 三、同步前后 SHA

| 产物 | 同步前（fix1b，2026-12-02 01:12） | 同步后 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-de.pdf`（11,031,707 字节，8 页） | `fddd360500e13670b6680cd6f511d755ff7cb00698ddf686241b682ca72f1c55` | `7d56b3b9dcddea024731ab35b5069493dc328924223326ef177e45436553352e` |
| web PDF `La-Lucerna-VOL7-fr-de-web.pdf`（8 页，< 7 MB） | `0b3b9521719f3ca05a8ac9e776d757de5230c2c8a2c9d306fcac24f90068b344`（1,132,976 B） | `15814afc3da47df4f268359beb2ddbde7638a94e678e1456c793cd7bd4793640`（1,132,982 B） |
| `.text.md` `2026-w50-fr-de.text.md`（547 条目、150 题） | `d709cc835f88acc0862cc0422f81988449b8c55946971afae9c79d3525f721cd`（50,378 B） | `89c6661bcc6a27de7d84ded696d05deab1ed1f2fd2a72c64e381af7ab5d6b3bd`（50,375 B，−3 B，恰为 `mercredi` → `jeudi` 一处） |

- `.text.md` 与同步前 diff 恰好 1 行（L989 Q117）。
- SVG 变化（相对同步前）：仅 p8 `f4fb2597b36b5a2f` → `a160b18e76bc6c7c`；p1/p2/p3/p4/p5/p6/p7 逐字节未变。
- print PDF 字节数与同步前相同（11,031,707 B），SHA 已变；web PDF +6 B。

## 四、渲染（渲染锁 token `fr-de-sync-q117 2026-12-02T10:03:42Z pid-8372`）

- 取锁：前台 5 秒紧轮询，第 50 次尝试取到（10:07:50 UTC 前后；轮询中锁主依次为 `de-nl-fix1` → `de-ja-fix1-render`，均为活锁，未动他人锁；10:02 到场时锁主为 `de-nl-fix1`，其渲染进程在跑）。协调员 07:53 预置的取锁尝试（`take-lock.log`，锁主 `en-zh-tw-fix1` → `fr-en-sync-q117`）未取到即停，本轮以新 token 重取。
- 释放：全部构建、门禁、核验、KIT 更新完成后，读 `owner.txt` 校验为本人 token 后删除（见 §七）。
- 渲染前可用内存 1,483MB（≥500MB），磁盘可用 46G。
- 构建（`build-q117.log`，解释器 `tools/venv/bin/python`）：
  - `run.py` rc=0，TOTAL 150（分版 10/15/18/18/17/18/12/42；A2 52 / B1 75 / B2 23），零 `FLOW OVERFLOW` / `HEAD TOO WIDE`（日志中唯一 `NOSPACE` 命中为导出器 stub 件的 `!! P7 LITTRE NOSPACE`，系 stub 下 Flow.y 固定 1000 的已知伪报；实建 P7 B1 流终 y=885.69、Littré 槽 y0=901.69，正常）。
  - `render.py` rc=0，8 张卡 1950×2700 + print PDF。
  - `webpdf.py` rc=0，`WROTE La-Lucerna-VOL7-fr-de-web.pdf: 1132982 bytes, 50711 text bytes`。
  - `.text.md` 由导出器重导（`hidden_files/w50/scratch-fr/export_fr_w50.py`，`W50_BUILD_DIR`=本版目录）：rc=0，547 条目、150 题；与同步前 diff 恰好 1 行（L989）。

## 五、Q117 各层核验

`mercredi 26` 版内 0 命中；`jeudi 26` 在源码/SVG/print/web/`.text.md` 各层在位；答案键 B 不动；Q119 未误改：

| 措辞 | 源码 .py | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| `mercredi 26`（旧） | 0 | 0（p8） | 0 | 0 | 0 |
| `jeudi 26`（新） | 4（`content12.py` ×2「jeudi 26 novembre」+ `content8.py` Q117 C + Q119 C） | 2（p8：Q117 C + Q119 C） | 4 | 4 | 4（L41、L105、L989、L993） |
| `mercredi 18`（Q119 A，正确，须保留） | 1 | 1（p8） | 1 | 1 | 1 |
| `dimanche 29`（Q117 B，答案） | 1 | 1（p8） | 1 | 1 | 1 |

- 同步前后 print `-layout` 文字层对比：`mercredi 26` 1→0、`jeudi 26` 3→4，`dimanche 29` / `mercredi 18` 各 1 不变；两版文字层仅在 Q117 行（L820）不同。
- 答案键：`.text.md` 与 print 文字层（无 `-layout`）中 `117. B` 各 1 处；`content8.py:101` 答案键仍为 `"B"`。
- D1/D2/L1 三处注记仍在位（各层）：`expl.py` 各 1 处；SVG 归一化（去标签、合空白）各 1 处（p6 D1、p8 D2、p7 L1；字面 grep 为 0 系跨行断开，round3 已述）；`.text.md` 各 1 处；print/web 文字层（无 `-layout`）各 1 处。`-layout` 文本中 D1/D2 为 0，系分栏排版跨行断开所致（round3 同述），非缺失。另 m1=13（`13. Spieltag: Ergebnisse im VOL.8.`）在 `.text.md` 仍为 1 处。
- TO-FILL：`.text.md` 内 0 处；SVG p8 内 0 处。

## 六、门禁（全部绿灯，输出见本目录）

- `tools/freeze.py baseline`：**8/8 byte-identical**（`freeze-baseline-q117.log`；本版构建副本重跑：p1 `2ada5665c4fc820c`、p2 `2173d86acf538029`、p3 `ef0bd022110fceb4`、p4 `e9cda4c8e90ea2b5`、p5 `0c5503be5da5cc93`、p6 `e0fda7b7540bceba`、p7 `8de1d819a1853a97`、p8 `a160b18e76bc6c7c`；相对同步前仅 p8 变化；shipped SVG 未被改动）。
- `tools/freeze.py diff`（核心 vs 本版，`freeze-diff-q117.json`）：新增 CJK 字符 32 个（仅 U+3000 分隔符，与 fix1b 同）；新增拉丁字符串 487 条（德语讲解层，预期内，与 fix1b 同数）。
- `tools/freeze.py diff`（同步前 vs 同步后，`freeze-diff-pre-post.json`）：p1–p7 每页 +0 / −0；p8 +1 / −1（新增 `C. jeudi 26`、去掉 `C. mercredi 26`）；新增 CJK 0。
- `tools/p8.py extract --total 150`：印出注记 **121/150**（parse: joined；与核心同一集合）。
- `tools/p8.py compare`（核心 P8 vs 本版 P8，`p8-compare-q117.json`）：**CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放题，预期内）。
- `tools/occlusion_audit.py`（`occlusion-q117.json`）：自检 OK（6 类阳性对照全部触发，干净对照静默），**0 flags**。
- `tools/boxtitle_check.py`：**0 DEFECT**（37 titles、294 body lines、0 OBSERVE、0 marginal）。
- `tools/spill_sweep.py`：**0 SPILL**（33 boxes、112 candidates、112 OBSERVE，均为邻栏标题/图注/下一节标题等非溢出项）。
- 栏头出框扫查（`sweep_fr_de_sync_q117.py`，right>1890 或 y>2690）：**0 flags**。
- 印/网文字层：`pdftotext -layout` 两版各 **103,670 字节，逐字节一致**（`cmp` 通过；与同步前同字节数）。
- P8 答案最小字号：print/web 均为 **11.25pt**（各 502 spans，低于 11.25pt 者 0，低于 9.75pt 者 0，达 SOP §1.1 目标值）。
- P8 卡面目视（`q117-crop.png`）：Q117 题干 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26` 完整，无溢出、无重叠、无压页脚；Q118 亦完整。p1–p7 SVG 与同步前逐字节相同，卡面由同一 SVG 重渲，未重看（改动只在 p8）。

## 七、未动与锁释放

- 未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`、未改核心、未碰其他周、未手改 `index.json`、未发 Discord。
- 锁释放：2026-12-02T10:13:04Z；释放前读 `owner.txt` 校验为本人 token `fr-de-sync-q117 2026-12-02T10:03:42Z pid-8372` 后删除；释放后下一位 `ja-en-fix1`（自 10:02:35Z 起排队）立即取锁，锁目录现为其持有。
- 清理：`freeze-out-q117/`（本轮 freeze baseline 构建副本，约 25M，可复现）已于门禁通过后删除；`pre-sync/`（协调员同步前快照）保留。
