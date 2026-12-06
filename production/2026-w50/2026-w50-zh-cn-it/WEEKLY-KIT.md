# Lucerna 简体中文周报 × 意大利语 — VOL.7 / 2026-W50 WEEKLY-KIT

刊期：2026年12月7日（星期一）– 2026年12月13日（星期日）。VOL.7。
目标语：简体中文。讲解层：意大利语（fan-out 版；核心为 core-zh-cn）。
构建：2026-w50-zh-cn-it（`production/2026-w50/2026-w50-zh-cn-it/`）。

## ✅ 出厂结论：fix5 同步后 round4 全量校对零问题，2026-12-05 19:27 UTC 定稿

> 补记 2026-12-05：改前结论为「sync-C fix1 后门禁全绿，待 round3 全量校对后定稿」；
> 依据：核心 fix5 同步（16:34–16:41）+ round4 全量校对定稿（`proofread-round4.md`，
> 文件落盘 19:26:54 UTC）。

本 KIT 由 B 组 KIT 收尾员独立重跑全部标准门禁后写就（2026-12-01），FIX1 修复员
同日修源码、整期重渲染、从头重跑全部门禁（日志见 §7，修复记录见 FIX1-LOG.md）。
**全部硬门禁通过**（P8 答案区重叠、p8 提取失败、P1/P7 线穿字均已修复并复验）。
2026-12-05 round2 发现核心 FIX1/FIX2/FIX3 漏同步的 7 个问题 + 5 条意大利语观察项，
sync-C fix1 已按核心现行文本逐项修复 6 项（round2 问题 6「第42届」→「第43届」
按协调员裁定不改，维持 42 届）、整期重渲染、从头重跑全部门禁（日志见 §12，
修复记录见 FIX1-LOG.md §9），**全部硬门禁通过**（freeze diff vs 核心新增 CJK 回 0，
p8 compare keydiff [54, 112] 清零，P5 框题右溢修掉）。
**修完不等于定稿**：2026-12-05 核心 fix5 同步后（改动见 §13），另派 round4 全量校对
（SOP §8，一整轮零问题才算定稿）——**round4 于 2026-12-05 19:27 UTC 定稿，零问题**
（`proofread-round4.md` §0：150 题逐题重推 150/150、机械门禁全绿、8 卡目检干净、
fix4 遗留三项复核清零；TO-FILL ×5 与 1 条非阻塞观察不构成问题），方可交付、入仓。

> 补记 2026-12-05：改前此句为「仍须另派 round3 全量校对（SOP §8，一整轮零问题才算定稿），方可交付、入仓」；依据同上（round4 已做完并定稿）。

## 1. 规格

- 8 页，1950×2700 px/页，4 栏；视觉规范按 SOP §1.1（新闻纸 `#fbfaf6`、书衣绿 `#37402f`、橄榄绿 `#46581f`）。
- 刊头：简体中文无冠词，只用 Lucerna 本名（SOP §1：Le 只是法语的；中/日/韩/俄等无冠词语言不加冠词）。
- 家具字符串取自 `tools/tables.json`；VOL 号 7（`production/volumes.json` 已含 `"2026-W50": 7`，未手改台账）。
- 构建代码：`run.py`（入口）、`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`svglib.py`、`render.py`、`render_pdf.py`（与核心同构，只译讲解层，核心层不动）。
- Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`，永不去 /tmp。本次收尾未取渲染锁、未渲染。

## 2. 逐版内容

内容与核心 `core-zh-cn` 相同（目标语层逐字一致，见 freeze diff §3：新增 CJK 字符 0），
讲解层译成意大利语。核心各版主题见核心 KIT §2：

- P1 头版 — 「大雪到了，采冰开始了」（A2，Q1–10）：大雪交节、哈尔滨采冰节、冰雪大世界、CBA 焦点战预告。
- P2 生活 — 「流感换了主角，冬天怎么过？」（A2→B1，Q11–28）：流感第 47 周监测（H1N1 65.0%）、疫苗。
- P3 文化 — 「大圣上映了」+「12月10日，诺贝尔奖颁奖了」（A2→B1，Q29–46）。
- P4 体育 — 「CBA一周三赛：辽宁连打两个客场」（B1，Q47–64）。
- P5 青年 — 「12月12日：一天三件事」（B1，Q65–82）：四六级、电影《偷偷藏不住》、双十二。
- P6 时事深读 — 「先暖后冷，怎么同时成立？」（B2，Q83–100）：未来十天预报、气温距平图。
- P7 语言专栏 — 词语聚焦 + 读者园地 + 下期预告（A2→B2，Q101–112）。
- P8 综合评估 + 全部答案（Q113–150）：A 判断对错 Q113–120；B 大测验 Q121–130；C 完成句子 Q131–140；D 读一读答一答 Q141–146；E 情景说话 Q147–149；F 写一写 Q150（范文 144 字）。

题数 TOTAL **150**（.text.md 题号行 1–150 齐全，无缺失；见 §3）。

## 3. 实测量化（每数必有来源命令，见 §6）

- print PDF `Lucerna-VOL7-zh-cn-it.pdf`：**20,457,865 字节**，8 页，2026-12-05 16:38 UTC；
  SHA-256 `24a1568ac4f637af6b25f9891b8e18509a1ddc79a2f68d858f8d56fa6eed3a1b`
  （`sha256sum` + `stat`，`scratch-zh-cn-sync-b/it/products-sha.txt`；fix5 同步重渲染后新值；
  改前 sync-C fix1 值：20,457,869 字节 / `77318b0b…3256c` / 11:20 UTC）。
- web PDF `Lucerna-VOL7-zh-cn-it-web.pdf`：**2,600,080 字节**（< 7 MB），8 页，2026-12-05 16:41 UTC；
  SHA-256 `6f3dacfb69fb0f56bd4e3d7bd541d6fa758305a1b61e3806987c009dc92b5b72`
  （改前 sync-C fix1 值：2,600,086 字节 / `9cddb0b2…4f017` / 11:21 UTC）。
- 文字层：`pdftotext` print/web 输出均为 **106,651 字节、逐字节相同**，
  SHA-256 `e7aecee60ced5257760b447df8fc66c915b776993d038cd75714cb0c75ce2197`
  （改前 sync-C fix1 值：106,651 字节 / SHA `2139c4f1…02ae6b`，字节数同、SHA 不同，正是一字替换所致）；
  逐页 token 比对 posdiff 0 / msdiff 0（P1–P8 全绿）。print/web 文字层逐字节一致 ✓。
- `.text.md` `2026-w50-zh-cn-it.text.md`：**51,619 字节**，3,958 行；
  SHA-256 `b47245ea62c3cb965432d6098efb03b18f05c2f130fc321e5c0002d4f7ddba18`
  （改前 sync-C fix1 值：51,619 字节 / 3,958 行 / SHA `4ca9a2d7…3a9d`，同字节数不同 SHA，
  正是一字替换所致；`wc -l` 口径 3,957 行，导出器 `split('\n')` 口径 3,958 行，同一文件）；
  8 个版面节齐全（`## 第 1 版` … `## 第 8 版 · 测验与答案`），题号 1–150 齐全，
  答案附录（P8 答案 1–150 行）齐全，`Risposte a pagina 8` 指引 ×5；
  TO-FILL 5 处（与 SVG、PDF 文本一致）。sync-C fix1 重导后行数 +3
  （12月9日赛程行加长后的 SVG 文本节点重排）；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4 均与核心一致。
- `ABSTRACT.txt`：**338 字节**，单行，无 ASCII 双引号；
  SHA-256 `2a52d4bea468c162addd0254ec9646891687f645aed7b7e18d050372af2249a9`。
  全文（意大利语）：“Lucerna Simplified Chinese weekly VOL.7 per italofoni, A2–B2, 150 esercizi: la Grande Neve e la festa della raccolta del ghiaccio a Harbin, l'influenza H1N1, il Re Scimmia torna al cinema il 5 dicembre, la CBA con il Liaoning, il CET del 12 dicembre e la previsione del tempo — 150 esercizi con i temi della settimana come materiale.”
- SVG 哈希（fix5 同步后 freeze baseline 实测，12 位前缀）：
  p1 `0a616c7d6df4`、p2 `bba7757a1f2a`、p3 `10398d849cb2`、p4 `283a98599e19`、
  p5 `4516e10b24c8`、p6 `83a5e7b4e443`、p7 `f106fee85249`、p8 `90de9fa741b9`。
  （仅 p5 相对 sync-C fix1 变化，`afc7b267fbe0` → `4516e10b24c8`；其余 7 张字节一致。）
- P8 答案区最小字号：print PDF 第 8 页答案区 317 个文字段（修前 316，+1 为答案 112 折行所致），
  **最小 9.98 pt**（中位数 9.98 pt），**0 处低于 9.75 pt 底线**（SOP §1.1：目标 ≥11.25 pt，底线 9.75 pt）✓。
  （补记 2026-12-05：fix5 同步后复测，答案区仍 317 段、最小仍 9.98 pt，未变；依据 SYNC-LOG §7.5。）
  P8 keys flow 末行 2550.5（核心值 2535.1），见 FIX1-LOG.md §9 注：答案 112 新注较长折成 2 行，
  未钳制，末行距页脚线 45.5 px。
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

FIX1 已按以下命令重渲染（取渲染锁、过 500 MB 内存门），日志见 FIX1-LOG.md §4：

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # 生成 svg/（8 页）
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 串行渲染 cards/（8 张 PNG）
/home/hatch/workspace/weekly-git/tools/venv/bin/python render_pdf.py  # 合并 Lucerna-VOL7-zh-cn-it.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/webpdf.py production/2026-w50/2026-w50-zh-cn-it/svg production/2026-w50/2026-w50-zh-cn-it/Lucerna-VOL7-zh-cn-it-web.pdf
```

FIX1 重跑门禁命令（全部只读；`V` = `tools/venv/bin/python`，`S` = `hidden_files/w50/scratch-zh-cn-b-fix1`；另补 `p8_span_probe.py` + sweep + verify，日志在 `$S/logs-fix1/`）：

```sh
V=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$V tools/freeze.py baseline --build production/2026-w50/2026-w50-zh-cn-it --core-svg production/2026-w50/2026-w50-zh-cn-it/svg --out $S/freeze-rerun-it
$V tools/freeze.py diff --core-svg production/2026-w50/core-zh-cn/svg --edition-svg production/2026-w50/2026-w50-zh-cn-it/svg --strict-cjk --json $S/logs-rerun/freeze-diff-it.json
$V tools/p8.py extract --p8 production/2026-w50/2026-w50-zh-cn-it/svg/p8-ceyan.svg --total 150 --json $S/logs-rerun/p8-it.json
$V tools/p8.py compare --core-p8 production/2026-w50/core-zh-cn/svg/p8-ceyan.svg --edition-p8 production/2026-w50/2026-w50-zh-cn-it/svg/p8-ceyan.svg --total 150
$V tools/occlusion_audit.py production/2026-w50/2026-w50-zh-cn-it/svg
$V tools/boxtitle_check.py production/2026-w50/2026-w50-zh-cn-it --json-dir $S/logs-rerun
$V $S/sweep_text_overflow_zhcn.py
$V $S/verify_edition.py it $S/logs-rerun
$V $S/p8_span_probe.py
sha256sum production/2026-w50/2026-w50-zh-cn-it/Lucerna-VOL7-zh-cn-it*.pdf production/2026-w50/2026-w50-zh-cn-it/*.text.md production/2026-w50/2026-w50-zh-cn-it/ABSTRACT.txt
```

## 7. 门禁记录（FIX1 后重跑，2026-12-01；日志在 `hidden_files/w50/scratch-zh-cn-b-fix1/logs-fix1/`）

B 组收尾轮（`scratch-zh-cn-b-kit/logs-rerun/`）2 项硬门禁失败，FIX1 修源码、整期重渲染后
从头重跑，**全部通过**。修复详情见 FIX1-LOG.md。

| 门禁 | 结果 | 证据 |
|---|---|---|
| freeze baseline 8/8 | ✅ 通过（rc=0） | `freeze-baseline-it.log`：8/8 SVG 字节一致；edition SVG 跑后哈希不变（`svg-before/after-it.txt` diff 空） |
| freeze diff vs core-zh-cn `--strict-cjk` | ✅ 通过（rc=0） | `freeze-diff-it.log`：新增 CJK 字符 **0**；新增 Latin 字符串 562（P8 201，讲解层翻译所致，预期内） |
| p8 extract 150/150 | ✅ 通过（rc=0） | `p8-extract-it.log`：`noted set = 150 of 150 (parse: lines)`（修前 PARSE_FAIL） |
| p8 compare vs core | ✅ 通过（rc=0） | `p8-compare-it.log`：`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]` |
| occlusion audit | ✅ 通过（rc=0） | `occlusion-it.log`：自检 6 类全触发；**0 flags**（修前 13 flags） |
| boxtitle 栏头扫查 | ✅ 通过（rc=0） | `boxtitle-it.log`：53 titles、518 body lines、**0 DEFECT**、1 OBSERVE：P5 标题右溢 +72.1 px，核心同题 +99.1 px——继承自核心，非本版引入 |
| 栏外溢出扫查 sweep | ✅ 通过（rc=0） | `sweep.log`：`2026-w50-zh-cn-it: 0 flags (right>1890 or y>2690)` |
| print/web 文字层逐字节一致 | ✅ 通过 | `verify-it.json`：pdftotext 各 49,499 字节、逐字节相同；逐页 token posdiff 0 / msdiff 0 |
| P8 最小字号实测 | ✅ 通过 | `verify-it.json`：最小 **9.98 pt**，0 处 < 9.75 pt；P8 答案区 316 个文字段 |
| P8 PDF 文字段重叠 | ✅ 仅剩伪报 | `verify-it.json`：1 对，均为 `℃` 度数符号与前段 2.6 pt 框重叠——fitz 段框伪报（真墨盒审计 0 标记），与收尾轮裁定一致 |
| .text.md 齐全 + 答案附录 | ✅ 通过 | `verify-it.json`：3,955 行，题号 1–150 齐全，`## 第 8 版` 答案附录齐全；页脚家具行已恢复（VOL.7 ×11，与核心一致） |
| ABSTRACT.txt 在位 | ✅ 通过 | `verify-it.json`：338 字节，单行，无 ASCII 双引号 |

### 已修复项 1：P8 答案区 E 节塌行（FIX1，见 FIX1-LOG.md §1–2）

- 根因：意语答案注释偏长，11 题折 2 行，答案区总需 4725 px、超 4 栏容量 4704 px 21 px；
  `Flow._fit` 末栏静默钳制 y=2560，148/149/150 及开放题注四行叠在同一基线 2573.3 px。
- 修法：缩短 6 处译注（#10、#32/#125、#83、#84、#140），各回 1 行；总需 4632 px，与核心相同。
- 复验：探针实测 146 y=1796.3、147 y=1817.8、148 y=1839.3、149 y=1860.9、150 y=1882.4 pt，
  与核心逐值相同；目检（`qc-crops/p8-answers-it.png`）148/149/150 逐行可读。

### 已修复项 2：it 独有两处线穿字（FIX1，见 FIX1-LOG.md §3）

- P1：本周词段意语释文缩短（`la raccolta del ghiaccio`），段落回 2 行，`冰雕。` 基线 1816.1，
  与 y=1844 分隔线留 28 px；目检（`qc-crops/p1-wordweek-it.png`）已确认。
- P7：句式注 `wcn` 回 1 行、读者园地注 `lcn` 回 8 行（= 核心行数），预告框底回落至 2579.1，
  与页脚线 2596 留 17 px 间隙；目检（`qc-crops/p7-bottom-it.png`）已确认。

### 未做的工作

- 本次收尾**未做全量人工校对**（目标语拼写、讲解层逐项对照、答案逐题复核均未做）——只做了机械门禁与标记目检。
  即使上述失败修复后，仍须按 SOP §8 做一整轮全量校对零问题才算定稿。
  （补记 2026-12-05：此为 2026-12-01 FIX1 轮当时的状态；该轮校对已由 round4 于
  2026-12-05 19:27 UTC 完成并定稿，见 §13。）
- 未 commit、未 push、未跑 insert.py、未跑 lint、未手改 index.json、未发 Discord。

## 8. TO-FILL 清单（2 项，5 处；与核心相同，填数前）

1. **CBA 12月4–6日赛果（含 12月6日辽宁–广东）**——调研日（11月30日）未发生，不得预写比分。
   - 出现处：P1 截稿时间行 ×1；P4 赛程表 TO-FILL 行 ×2。
2. **《西游记之真假美猴王》首周末票房与观众评价**——调研日未上映（12月5日上映），不得预写。
   - 出现处：P1 截稿时间行（同上）；P3 截稿前补填框 ×2。

## 9. 待办（FIX1 + sync-C fix1 + fix5 同步已修完，round4 全量校对已定稿）

> 补记 2026-12-05：改前标题为「待办（FIX1 + sync-C fix1 已修完，待 round3 全量校对）」；
> 依据：fix5 同步（§13）+ round4 定稿（2026-12-05 19:27 UTC，`proofread-round4.md`）。

1. ✅ P8 答案区 E 节重排已修：148/149/150 及开放题注各占一行，行距 21.5 pt（核心值）；
   探针实测与核心逐值相同，`p8.py extract/compare` 150/150 + CLEAN，`occlusion_audit.py` 0 flags。
2. ✅ it P1 分隔线与 `冰雕。` 行已分开（释文缩短，本周词段回 2 行）；LINEX 0。
3. ✅ it P7 下期预告栏已修：预告文收进深绿框内，框底 2579.1 px，与 y=2596 页脚线留 17 px（= 核心值）。
4. 修复后已整期重渲染（取渲染锁）→ 从头重跑 §6 全部门禁（全绿）→ **已做一整轮全量人工校对（SOP §8）→ 已定稿**。
   （补记 2026-12-05：改前此项为「再做一整轮全量人工校对（SOP §8）→ 方可定稿」；
   round4 于 2026-12-05 19:27 UTC 一整轮零问题定稿，见 §13。）
5. ✅ .text.md 页脚家具行缺失已解决：FIX1 用核心通行导出器重导，VOL.7 ×11，与核心一致。

## 10. 红线合规

继承核心：无中国国内政治、无国际政治；12月13日国家公祭日不作选题（P1 日历只写「这一周的最后一天」）；
诺贝尔和平奖不写；神舟二十一号未采用。本版讲解层未引入新事实（freeze diff 新增 CJK 0）。

## 11. FIX4 同步（2026-12-05，核心 FIX4 人名同步）

- 改动：`content34.py:26`「相井健三」→「硖合宪三」、「亨利·卡甘」→「亨利·卡根」；其余源码未动。详见本版 `SYNC-LOG.md`。
- 同步后三产物：print PDF 20,457,467 B，SHA-256 `0dd0a39f0aeaf996c888f16bd25b8a02d568e731321ed269ac828016637475ef`；
  web PDF 2,598,981 B，SHA-256 `0cc0d9673ffb7c492260fc1c870cbeb1edcd61565465d8041ace7c497da70257`；
  `.text.md` 51,565 B / 3,955 行，SHA-256 `f4cd743b2a4b3dc672d2557cdaff80d638adc9811c4b9c7f502a87206760a054`。
- 门禁（2026-12-05 10:24）：freeze baseline 8/8；freeze diff 旧版 vs 新版仅 p3 +1/−1 串（预期 strict-cjk FAIL，0 意外）；
  p8 extract 150/150、compare CLEAN（keydiff [54, 112] 既存）；occlusion 0 flags；spill 0 SPILL；
  print/web 文字层逐字节一致（各 106,244 B）；P8 最小字号 9.98 pt；8 卡目检通过，P3 修正句在位清晰。
  既存未动项：boxtitle P5 标题右溢 +72.1 px（= FIX1 值）、freeze vs 核心新增 CJK 8 字——留待重校裁定。
- 同步完 ≠ 定稿：须另派一整轮全量校对零问题才算定稿。未 commit、未 push、未跑 lint --write。

## 12. sync-C fix1（2026-12-05，核心 FIX1/FIX2/FIX3 漏同步修复）

- 根因：本版只同步了核心 FIX4（人名），核心 FIX1/FIX2/FIX3 的改动从未同步进本版。
  round2（2026-12-05）发现 7 个必须修正问题 + round1 遗留 5 条意大利语观察项；
  任务书指定修复 6 项——round2 问题 6（「第42届」→「第43届」）按协调员裁定**不改**，
  维持 42 届（hlj.gov.cn 2026-11-10 官方稿；43 届是 11-30 截稿后才出现的说法）。
- 改动（11 处，详见本版 `FIX1-LOG.md` §9）：P4 正文 + Q54 常规赛结束日 6月6日→4月7日、键 6→7；
  Q112 键「数据」→「数字」；Q149 选项 A「预报」→「数字」（键仍 A，意注重写）；
  P4 赛程 12月8日「山东–浙江」→「山东–广厦」（P1 日历同改）、12月9日「北京–福建」→「北控–福建」、
  补「浙江–宁波」、12月11日「第11轮」→「第12轮」、Notes「轮次」→「赛程」；
  P7 下期预告「冬至到了」→「冬至快到了」；P5 框题意语半句缩为「Un giorno」；
  观察项：P5「双向奔赴」性数、P7「降温」译注、P7 例句、P8 答案 121 单数、P8 答案 133 动词一致。
  源码改动 2026-12-05 10:44 UTC 落地，修复员逐项核实后整期重渲染（与 nl 同一锁内串行）。
- 同步后三产物：print PDF 20,457,869 B，SHA-256 `77318b0b14f89a1b8152e0d38526d7c00edb23ac8843e892857e1bf6df33256c`；
  web PDF 2,600,086 B，SHA-256 `9cddb0b25489a7bd8d0da2692b60949901b8afe9ab0c76b1ed4bcce6c9f4f017`；
  `.text.md` 51,619 B / 3,958 行，SHA-256 `4ca9a2d7ff03535f00d00e678833fd8ca6911326dc6c0f7f244f1ffa704d3a9d`。
- 门禁（2026-12-05 11:21，日志 `hidden_files/w50/scratch-zh-cn-sync-c-fix/it/`）：
  freeze baseline 8/8；freeze diff vs 已修核心 rc=0（新增 CJK **0**，修前 8 字）；
  freeze diff 旧版 vs 新版 rc=1 预期（新增 CJK 14 字逐项对应修复，0 意外）；
  p8 extract 150/150、compare CLEAN（keydiff []，修前 [54, 112]）；occlusion 0 flags；
  boxtitle 0 DEFECT、0 OBSERVE（修前 P5 标题右溢 +72.1 px）；spill 0 SPILL；
  print/web 文字层逐字节一致（各 106,651 B）；P8 最小字号 9.98 pt；
  P4/P5/P8 卡面目检通过（赛程行单行容纳、框题落框内、答案 112/133/149 在位）。
  注：P8 keys flow 末行 2550.5（核心值 2535.1），答案 112 新注较长折成 2 行所致，
  未钳制，末行距页脚线 45.5 px，不构成缺陷（见 FIX1-LOG.md §9 注）。
- 同步完 ≠ 定稿：须另派 round3 全量校对零问题才算定稿。未 commit、未 push、未跑 lint --write。

## 13. fix5 同步 + round4 定稿（2026-12-05）

- 改动：核心 fix5 唯一一处，`content56.py:106`「最后两周，全力以赴」→「最后一周，
  全力以赴」；源码其余一字未动，Q81 键仍为 a。详见本版 `SYNC-LOG.md` §7。
- 同步：2026-12-05 16:34–16:43 UTC，同步员 zh-cn-sync-B（fix5），锁 token
  `zh-cn-sync-b-fix5-it-20261205-pid15310`（16:34:48Z 取锁，16:43:03Z 完成）；
  渲染五步（`run.py` / `render.py` / `render_pdf.py` / `webpdf.py` / `.text.md` 导出）
  全部 rc=0（TOTAL 150；FLOW OVERFLOW / HEAD TOO WIDE 0 条）。
- 同步后三产物（现盘实测，见 §3）：print PDF 20,457,865 B，SHA-256
  `24a1568ac4f637af6b25f9891b8e18509a1ddc79a2f68d858f8d56fa6eed3a1b`；
  web PDF 2,600,080 B，SHA-256
  `6f3dacfb69fb0f56bd4e3d7bd541d6fa758305a1b61e3806987c009dc92b5b72`；
  `.text.md` 51,619 B / 3,958 行（导出器口径），SHA-256
  `b47245ea62c3cb965432d6098efb03b18f05c2f130fc321e5c0002d4f7ddba18`。
- 五层核实（新串「最后一周」/ 旧串「最后两周」）：源码 2/0、SVG 1/0（仅 p5）、
  print 文字层 2/0、web 文字层 2/0、`.text.md` 2/0；活树旧串 0 命中。
  SVG 仅 p5 变化（`afc7b267fbe0` → `4516e10b24c8`），其余 7 张字节一致。
- 门禁（2026-12-05 16:34–16:43，日志 `hidden_files/w50/scratch-zh-cn-sync-b/it/gates/`）：
  freeze baseline 8/8；freeze diff vs 已修核心 rc=0（新增 CJK 0）；
  freeze diff 旧版 vs 新版 rc=1（预期内一字替换，新增 CJK {一：1}，0 意外）；
  p8 extract 150/150、compare CLEAN（keydiff []）；occlusion 0 flags；
  boxtitle 0 DEFECT、0 OBSERVE；spill 0 SPILL；head_check 0 defects；
  print/web 文字层逐字节一致（各 106,651 B，SHA `e7aecee6…2197`）；
  P8 最小字号 9.98 pt；TO-FILL 5 处（既存有意占位）。
- `fail_ed=1` 解释：仅 freeze diff 旧版 vs 新版 `--strict-cjk` rc=1（预期内一字替换，
  逐字审计 0 意外），渲染成功、其余全绿，不是渲染失败；详见 SYNC-LOG §7.6。
- 既存遗留清零：fix4 轮三项遗留（boxtitle P5 +72.1 px、keydiff [54, 112]、
  freeze vs 核心 8 CJK）已由 sync-C fix1 清掉，fix5 轮复测仍为清零状态；
  独立核验（`SYNC-VERIFY-2026-12-05.md`）与 round4 均逐值复核确认。
- **定稿：round4 于 2026-12-05 19:27 UTC 一整轮全量校对零问题定稿**
  （SOP §8；`proofread-round4.md`：150 题逐题重推 150/150、门禁独立重跑全绿、
  8 卡目检干净、fix4 遗留三项复核清零；TO-FILL ×5 与 1 条非阻塞观察不构成问题）。
  未 commit、未 push、未跑 lint --write。
