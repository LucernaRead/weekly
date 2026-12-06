# Lucerna 简体中文周报 × 荷兰语 — VOL.7 / 2026-W50 WEEKLY-KIT

刊期：2026年12月7日（星期一）– 2026年12月13日（星期日）。VOL.7。
目标语：简体中文。讲解层：荷兰语（fan-out 版；核心为 core-zh-cn）。
构建：2026-w50-zh-cn-nl（`production/2026-w50/2026-w50-zh-cn-nl/`）。

## ✅ 出厂结论：已定稿（proofread-round4.md，2026-12-05，结论：定稿——本轮为 fix5 后的完整重校，零问题）

本 KIT 由 B 组 KIT 收尾员独立重跑全部标准门禁后写就（2026-12-01），FIX1 修复员
同日修源码、整期重渲染、从头重跑全部门禁（日志见 §7，修复记录见 FIX1-LOG.md）。
**全部硬门禁通过**（P8 答案区重叠、p8 提取失败均已修复并复验）。
2026-12-05 round2 发现核心 FIX/FIX2/FIX3 漏同步的 11 个问题 + 4 条荷兰语观察项，
sync-C fix1 已按核心现行文本逐项修复、整期重渲染、从头重跑全部门禁（日志见 §12，
修复记录见 FIX1-LOG.md §8），**全部硬门禁通过**（freeze diff vs 核心新增 CJK 回 0，
p8 compare keydiff [54, 112] 清零，P5 框题右溢修掉）。
（2026-12-05 补记：上句所指的 round4 全量校对已由 proofread-round4.md 完成，零问题，本版已定稿；原句：**修完不等于定稿**：仍须另派 round3 全量校对（SOP §8，一整轮零问题才算定稿），
方可交付、入仓。）

## 1. 规格

- 8 页，1950×2700 px/页，4 栏；视觉规范按 SOP §1.1（新闻纸 `#fbfaf6`、书衣绿 `#37402f`、橄榄绿 `#46581f`）。
- 刊头：简体中文无冠词，只用 Lucerna 本名（SOP §1：Le 只是法语的；中/日/韩/俄等无冠词语言不加冠词）。
- 家具字符串取自 `tools/tables.json`；VOL 号 7（`production/volumes.json` 已含 `"2026-W50": 7`，未手改台账）。
- 构建代码：`run.py`（入口）、`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`svglib.py`、`render.py`、`render_pdf.py`（与核心同构，只译讲解层，核心层不动）。
- Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`，永不去 /tmp。本次收尾未取渲染锁、未渲染。

## 2. 逐版内容

内容与核心 `core-zh-cn` 相同（目标语层逐字一致，见 freeze diff §3：新增 CJK 字符 0），
讲解层译成荷兰语。核心各版主题见核心 KIT §2：

- P1 头版 — 「大雪到了，采冰开始了」（A2，Q1–10）：大雪交节、哈尔滨采冰节、冰雪大世界、CBA 焦点战预告。
- P2 生活 — 「流感换了主角，冬天怎么过？」（A2→B1，Q11–28）：流感第 47 周监测（H1N1 65.0%）、疫苗。
- P3 文化 — 「大圣上映了」+「12月10日，诺贝尔奖颁奖了」（A2→B1，Q29–46）。
- P4 体育 — 「CBA一周三赛：辽宁连打两个客场」（B1，Q47–64）。
- P5 青年 — 「12月12日：一天三件事」（B1，Q65–82）：四六级、电影《偷偷藏不住》、双十二。
- P6 时事深读 — 「先暖后冷，怎么同时成立？」（B2，Q83–100）：未来十天预报、气温距平图。
- P7 语言专栏 — 词语聚焦 + 读者园地 + 下期预告（A2→B2，Q101–112）。
- P8 综合评估 + 全部答案（Q113–150）：A 判断对错 Q113–120；B 大测验 Q121–130；C 完成句子 Q131–140；D 读一读答一答 Q141–146；E 情景说话 Q147–149；F 写一写 Q150（范文 144 字）。

题数 TOTAL **150**（.text.md 题号行 1–150 齐全，无缺失；见 §3）。

## 3. 实测量化（每数必有来源命令，见 §6；fix5 重渲染 2026-12-05 20:54–20:55 UTC 后更新，旧值括号内注明已取代；门禁全记录见 `scratch-zh-cn-sync-b/SYNC-LOG.md`）

- print PDF `Lucerna-VOL7-zh-cn-nl.pdf`：**20,459,783 字节**，8 页，2026-12-05 20:54 UTC（fix5 重渲染）；
  SHA-256 `f5fa8dd6669c7b81b3e99f28429c3b280aa41b1fb2c7a9b0229a0e187e7eeb4e`
  （`sha256sum` + `stat`，`scratch-zh-cn-sync-b/nl/products-sha.txt`；旧值 20,459,786 B / `28db1295…` 已取代——fix5 前版本）。
- web PDF `Lucerna-VOL7-zh-cn-nl-web.pdf`：**2,602,317 字节**（< 7 MB），8 页，2026-12-05 20:55 UTC（fix5 重渲染）；
  SHA-256 `52e293219acd7f0d332b9c0c56f2bb3488d7c7f7debd59ba655d44a652c21bdd`
  （旧值 2,602,325 B / `347ffd8e…` 已取代）。
- 文字层：`pdftotext` print/web 输出均为 **103,918 字节、逐字节相同**，
  SHA-256 `6aa42fbf77c14238976295ee7d6fc19209e396a62c7c71b0f70c896fb0a5a647`（旧值 `c6c396fb…` 已取代）；
  逐页 token 比对 posdiff 0 / msdiff 0（P1–P8 全绿）。print/web 文字层逐字节一致 ✓。
- P8 答案区最小字号：print PDF 第 8 页答案区 317 个文字段，**最小 9.98 pt**（中位数 9.98 pt），
  **0 处低于 9.75 pt 底线**（SOP §1.1：目标 ≥11.25 pt，底线 9.75 pt）✓。
- `.text.md` `2026-w50-zh-cn-nl.text.md`：**51,056 字节**，3,969 行；
  SHA-256 `bc936d0abf46f6c2fdd1678b2d1639de4c099624f79d134a7aa7ad8958a94120`（旧值 `11809ae7…` 已取代）；
  8 个版面节齐全（`## 第 1 版` … `## 第 8 版 · 测验与答案`），题号 1–150 齐全，
  答案附录（P8 答案 1–150 行）齐全，`Antwoorden op pagina 8` 指引 ×5；
  TO-FILL 5 处（与 SVG、PDF 文本一致）。sync-C fix1 重导后行数 +4
  （12月9日赛程行加长后的 SVG 文本节点重排）；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4 均与核心一致。
- `ABSTRACT.txt`：**346 字节**，单行，无 ASCII 双引号；
  SHA-256 `c282d7af8ae499e1c1b6ca56af0c2df94cf250f79ed323a49998ed2a90b2fb0f`。
  全文（荷兰语）：“Lucerna Simplified Chinese weekly VOL.7 voor Nederlandstalige leerders, A2–B2, 150 oefeningen: Grote Sneeuw en het ijsoogstfestival in Harbin, de H1N1-griep, de Apenkoning keert op 5 december terug in de bioscoop, de CBA met Liaoning, het CET van 12 december en de weersvoorspelling — 150 oefeningen met de thema's van de week als materiaal.”
- SVG 哈希（sync-C fix1 后 freeze baseline 实测，12 位前缀；P8 全值见 §12）：
  p1 `eba7545fb68e`、p2 `0714a417d14c`、p3 `a703d6d3f145`、p4 `fcd1624751e6`、
  p5 `c6c8268ba00e`（fix5 唯一变化；旧 `938aa48c30e4` 已取代）、p6 `e625f0f75051`、p7 `2ad6f5ec5f30`、p8 `68c75c8a798e`。
  （p3、p6 与 FIX4 后相同，未变；其余 6 张为 sync-C fix1 修复后新值——此为彼时；fix5 后仅 p5 变化，其余 7 张一致，见 `scratch-zh-cn-sync-b/nl/new-svg-real-sha.txt`。）
- VOL 计数（SVG 源码，与核心逐页一致）：VOL.7 ×11、VOL.6 ×2（仅 P7 读者园地披露行）、VOL.8 ×4（仅 P7 顺延行 + 下期预告）。
- TO-FILL：SVG 5 处、PDF 文本 5 次、.text.md 5 处，按页 P1 ×1、P3 ×2、P4 ×2——与核心一致，见 §8。

## 4. 趋势 / 事实来源

本版未引入新事实：核心层与核心逐字一致（freeze diff 新增 CJK 0），讲解层只译不增。
全部事实来源见核心 KIT §4（流感第 47 周中国疾控中心周报、中央气象台 11月30日预报、
诺贝尔奖 nobelprize.org、四六级中国教育考试网、考研教育部 11月13日、CBA 赛程、采冰节等）。
TO-FILL 两项未填（见 §8），调研日后事实不得预写。

## 5. 图片授权

与核心共用同一套图片（本次实测 MD5 与核心逐一相同）：

| 文件 | 页 | 内容 | 授权 | MD5 |
|---|---|---|---|---|
| ice.jpg | P1 | 哈尔滨冰雪节的雪教堂 | CC BY 2.0 | 5bf4e00af63281cc485ec631329c4f52 |
| flu.jpg | P2 | CDC 流感鼻喷疫苗接种照片 | Public domain | 6cab7502d7a1137d02cc8ec0070593a5 |
| xiyou.jpg | P3 | 明代《西游记》插图（1592 年世德堂本） | Public domain | 4a90236ec59c4c81e10636587cf2df63 |
| ski.jpg | P4 | 雪山和雪道 | CC0 | 3586e6471d842060cdcc7785e08a11e4 |
| study.jpg | P5 | 备考的书桌 | Public domain | 3870f9de40bac9a79920700464f7d026 |
| brush.jpg | P7 | 毛笔 | CC0 | 96a839c357538f777bcd37b8b127417c |
| writing.jpg | P8 | 写一写的手 | CC0 | 4e1bddb37c4cd2e8d0864814e79980b9 |

`assets/lucerna-moth.svg` MD5 `c22d616d8391af2caab71187097a8094`，与核心相同。图说用简体中文（核心层），出处见核心 KIT §5。

## 6. 复现构建与复现门禁

FIX1 已按以下命令重渲染（取渲染锁、过 500 MB 内存门），日志见 FIX1-LOG.md §3：

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # 生成 svg/（8 页）
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 串行渲染 cards/（8 张 PNG）
/home/hatch/workspace/weekly-git/tools/venv/bin/python render_pdf.py  # 合并 Lucerna-VOL7-zh-cn-nl.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/webpdf.py production/2026-w50/2026-w50-zh-cn-nl/svg production/2026-w50/2026-w50-zh-cn-nl/Lucerna-VOL7-zh-cn-nl-web.pdf
```

FIX1 重跑门禁命令（全部只读；`V` = `tools/venv/bin/python`，`S` = `hidden_files/w50/scratch-zh-cn-b-fix1`；另补 `p8_span_probe.py` + sweep + verify，日志在 `$S/logs-fix1/`）：

```sh
V=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$V tools/freeze.py baseline --build production/2026-w50/2026-w50-zh-cn-nl --core-svg production/2026-w50/2026-w50-zh-cn-nl/svg --out $S/freeze-rerun-nl
$V tools/freeze.py diff --core-svg production/2026-w50/core-zh-cn/svg --edition-svg production/2026-w50/2026-w50-zh-cn-nl/svg --strict-cjk --json $S/logs-rerun/freeze-diff-nl.json
$V tools/p8.py extract --p8 production/2026-w50/2026-w50-zh-cn-nl/svg/p8-ceyan.svg --total 150 --json $S/logs-rerun/p8-nl.json
$V tools/p8.py compare --core-p8 production/2026-w50/core-zh-cn/svg/p8-ceyan.svg --edition-p8 production/2026-w50/2026-w50-zh-cn-nl/svg/p8-ceyan.svg --total 150
$V tools/occlusion_audit.py production/2026-w50/2026-w50-zh-cn-nl/svg
$V tools/boxtitle_check.py production/2026-w50/2026-w50-zh-cn-nl --json-dir $S/logs-rerun
$V $S/sweep_text_overflow_zhcn.py
$V $S/verify_edition.py nl $S/logs-rerun
$V $S/p8_span_probe.py
sha256sum production/2026-w50/2026-w50-zh-cn-nl/Lucerna-VOL7-zh-cn-nl*.pdf production/2026-w50/2026-w50-zh-cn-nl/*.text.md production/2026-w50/2026-w50-zh-cn-nl/ABSTRACT.txt
```

## 7. 门禁记录（FIX1 后重跑，2026-12-01；日志在 `hidden_files/w50/scratch-zh-cn-b-fix1/logs-fix1/`）

B 组收尾轮（`scratch-zh-cn-b-kit/logs-rerun/`）2 项硬门禁失败，FIX1 修源码、整期重渲染后
从头重跑，**全部通过**。修复详情见 FIX1-LOG.md。

| 门禁 | 结果 | 证据 |
|---|---|---|
| freeze baseline 8/8 | ✅ 通过（rc=0） | `freeze-baseline-nl.log`：8/8 SVG 字节一致；edition SVG 跑后哈希不变（`svg-before/after-nl.txt` diff 空） |
| freeze diff vs core-zh-cn `--strict-cjk` | ✅ 通过（rc=0） | `freeze-diff-nl.log`：新增 CJK 字符 **0**；新增 Latin 字符串 571（P8 202，讲解层翻译所致，预期内） |
| p8 extract 150/150 | ✅ 通过（rc=0） | `p8-extract-nl.log`：`noted set = 150 of 150 (parse: lines)`（修前 PARSE_FAIL） |
| p8 compare vs core | ✅ 通过（rc=0） | `p8-compare-nl.log`：`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]` |
| occlusion audit | ✅ 通过（rc=0） | `occlusion-nl.log`：自检 6 类全触发；**0 flags**（修前 7 flags，全在 P8） |
| boxtitle 栏头扫查 | ✅ 通过（rc=0） | `boxtitle-nl.log`：53 titles、518 body lines、**0 DEFECT**、1 OBSERVE：P5 标题右溢 +90.1 px，核心同题 +99.1 px——继承自核心，非本版引入 |
| 栏外溢出扫查 sweep | ✅ 通过（rc=0） | `sweep.log`：`2026-w50-zh-cn-nl: 0 flags (right>1890 or y>2690)` |
| print/web 文字层逐字节一致 | ✅ 通过 | `verify-nl.json`：pdftotext 各 48,914 字节、逐字节相同；逐页 token posdiff 0 / msdiff 0 |
| P8 最小字号实测 | ✅ 通过 | `verify-nl.json`：最小 **9.98 pt**，0 处 < 9.75 pt；P8 答案区 317 个文字段 |
| P8 PDF 文字段重叠 | ✅ 仅剩伪报 | `verify-nl.json`：2 对，均为 `℃` 度数符号与前段 2.8–3.6 pt 框重叠——fitz 段框伪报（真墨盒审计 0 标记），与收尾轮裁定一致 |
| .text.md 齐全 + 答案附录 | ✅ 通过 | `verify-nl.json`：3,965 行，题号 1–150 齐全，`## 第 8 版` 答案附录齐全；页脚家具行已恢复（VOL.7 ×11，与核心一致） |
| ABSTRACT.txt 在位 | ✅ 通过 | `verify-nl.json`：346 字节，单行，无 ASCII 双引号 |

### 已修复项：P8 答案区 E 节 148/149/150 三行压成一行（FIX1，见 FIX1-LOG.md §1–2）

- 根因：荷兰语答案注释偏长，13 题折 2 行，答案区总需 4756 px、超 4 栏容量 4704 px 52 px；
  `Flow._fit` 末栏静默钳制 y=2560，148/149/150 及开放题注四行叠在同一基线 2573.3 px。
- 修法：缩短 8 处译注（#4/#10、#13/#18/#123、#83、#84、#86/#129），各回 1 行；
  总需 4632 px，与核心相同（#18/#123 初版缩短后仍 2 行，又再缩一轮方回 1 行）。
- 复验：探针实测 146 y=1796.3、147 y=1817.8、148 y=1839.3、149 y=1860.9、150 y=1882.4 pt，
  与核心逐值相同；目检（`qc-crops/p8-answers-nl.png`）148/149/150 逐行可读。

### 未做的工作

- 本次收尾**未做全量人工校对**（目标语拼写、讲解层逐项对照、答案逐题复核均未做）——只做了机械门禁与标记目检。
  即使上述失败修复后，仍须按 SOP §8 做一整轮全量校对零问题才算定稿。
- 未 commit、未 push、未跑 insert.py、未跑 lint、未手改 index.json、未发 Discord。

## 8. TO-FILL 清单（2 项，5 处；与核心相同，填数前）

1. **CBA 12月4–6日赛果（含 12月6日辽宁–广东）**——调研日（11月30日）未发生，不得预写比分。
   - 出现处：P1 截稿时间行 ×1；P4 赛程表 TO-FILL 行 ×2。
2. **《西游记之真假美猴王》首周末票房与观众评价**——调研日未上映（12月5日上映），不得预写。
   - 出现处：P1 截稿时间行（同上）；P3 截稿前补填框 ×2。

## 9. 待办（FIX1 + sync-C fix1 已修完，待 round3 全量校对）

1. ✅ P8 答案区 E 节重排已修：148/149/150 及开放题注各占一行，行距 21.5 pt（核心值），
   146 行起点亦回落至核心值（1796.3 pt）；
   修后重跑 `p8.py extract/compare` 150/150 + CLEAN，`occlusion_audit.py` 0 flags。
2. 修复后已整期重渲染（取渲染锁）→ 从头重跑 §6 全部门禁（全绿）→ **再做一整轮全量人工校对（SOP §8）→ 方可定稿**。
3. ✅ .text.md 页脚家具行缺失已解决：FIX1 用核心通行导出器重导，VOL.7 ×11，与核心一致。

## 10. 红线合规

继承核心：无中国国内政治、无国际政治；12月13日国家公祭日不作选题（P1 日历只写「这一周的最后一天」）；
诺贝尔和平奖不写；神舟二十一号未采用。本版讲解层未引入新事实（freeze diff 新增 CJK 0）。

## 11. FIX4 同步（2026-12-05，核心 FIX4 人名同步）

- 改动：`content34.py:26`「相井健三」→「硖合宪三」、「亨利·卡甘」→「亨利·卡根」；其余源码未动。详见本版 `SYNC-LOG.md`。
- 同步后三产物：print PDF 20,459,331 B，SHA-256 `ade883f6bab51f3663ff30b704e73dc5b6e6ef349aa136c17232c81f6d507b63`；
  web PDF 2,601,212 B，SHA-256 `39a6e07b4316a0ea4c321aab370b25f9fb005b10ba99c6a67d0151b0f991483d`；
  `.text.md` 50,997 B / 3,965 行，SHA-256 `1c146a2c9fab791e72c18f3f2a5715377ce556ebeddaf43ae0df642406afe6ca`。
- 门禁（2026-12-05 10:26）：freeze baseline 8/8；freeze diff 旧版 vs 新版仅 p3 +1/−1 串（预期 strict-cjk FAIL，0 意外）；
  p8 extract 150/150、compare CLEAN（keydiff [54, 112] 既存）；occlusion 0 flags；spill 0 SPILL；
  print/web 文字层逐字节一致（各 103,724 B）；P8 最小字号 9.98 pt；8 卡目检通过，P3 修正句在位清晰。
  既存未动项：boxtitle P5 标题右溢 +90.1 px、freeze vs 核心新增 CJK 8 字——留待重校裁定。
- 同步完 ≠ 定稿：须另派一整轮全量校对零问题才算定稿。未 commit、未 push、未跑 lint --write。

## 12. sync-C fix1（2026-12-05，核心 FIX/FIX2/FIX3 漏同步修复）

- 根因：本版只同步了核心 FIX4（人名），核心 FIX 与 FIX3 的改动从未同步进本版。
  round2（2026-12-05）发现 11 个必须修正问题 + round1 遗留 4 条荷兰语观察项。
- 改动（15 处，详见本版 `FIX1-LOG.md` §8）：P7 下期预告「冬至到了」→「冬至快到了」；
  P4 正文 + Q54 常规赛结束日 6月6日→4月7日、键 6→7；Q112 键「数据」→「数字」；
  Q149 选项 A「预报」→「数字」（键仍 A，荷注重写）；P4 赛程 12月9日补「浙江–宁波」、
  「北京–福建」→「北控–福建」、12月11日「第11轮」→「第12轮」、
  Notes「轮次」→「赛程」；P4 赛程 12月8日 + P1 日历「山东–浙江」→「山东–广厦」；
  P5 框题荷兰语半句缩为「Eén dag」；观察项：P7「降温」译注、P7 例句、P2「接种」例句。
  源码改动 2026-12-05 10:44 UTC 落地，修复员逐项核实后整期重渲染。
- 同步后三产物：print PDF 20,459,786 B，SHA-256 `28db1295f6a0c93815ced499d79bf319e2bd607cd2ae63b183ea073d4870e25e`；
  web PDF 2,602,325 B，SHA-256 `347ffd8e9a15674eb13dbebd78499c976c6258638fc8a2b7086e23800692d73c`；
  `.text.md` 51,056 B / 3,969 行，SHA-256 `11809ae7f47eb10ed5185ae41dbafd1d730771573a6827287ceca91a928ddba6`。
- 门禁（2026-12-05 11:18，日志 `hidden_files/w50/scratch-zh-cn-sync-c-fix/nl/`）：
  freeze baseline 8/8；freeze diff vs 已修核心 rc=0（新增 CJK **0**，修前 8 字）；
  freeze diff 旧版 vs 新版 rc=1 预期（新增 CJK 14 字逐项对应修复，0 意外）；
  p8 extract 150/150、compare CLEAN（keydiff []，修前 [54, 112]）；occlusion 0 flags；
  boxtitle 0 DEFECT、0 OBSERVE（修前 P5 标题右溢 +90.1 px）；spill 0 SPILL；
  print/web 文字层逐字节一致（各 103,918 B）；P8 最小字号 9.98 pt；
  P4/P5 卡面目检通过（赛程行单行容纳、框题落框内）。
- 同步完 ≠ 定稿：须另派 round3 全量校对零问题才算定稿。未 commit、未 push、未跑 lint --write。
