# Lucerna 简体中文周报 × 葡萄牙语 — VOL.7 / 2026-W50 WEEKLY-KIT

刊期：2026年12月7日（星期一）– 2026年12月13日（星期日）。VOL.7。
目标语：简体中文。讲解层：葡萄牙语（fan-out 版；核心为 core-zh-cn）。
构建：2026-w50-zh-cn-pt（`production/2026-w50/2026-w50-zh-cn-pt/`）。

## ✅ 出厂结论：FIX5 同步后 round4 定稿（2026-12-05 19:08 UTC，0 问题）

本 KIT 由 B 组 KIT 收尾员独立重跑全部标准门禁后写就（2026-12-01），FIX1 修复员
同日修源码、整期重渲染、从头重跑全部门禁（日志见 §7，修复记录见 FIX1-LOG.md）；
其后又经 FIX4（§11）、FIX5（§12）两次核心同步与 round2/round3/round4 三轮版专属
校对。**round4（2026-12-05 19:08 UTC，针对 fix5 同步后新三产物从头全量校对）
0 问题，定稿**（`proofread-round4.md` §9）。三产物 SHA 与盘上实测一致：
print `4655a54c…`（20,463,814 B）、web `7e6822b7…`（2,607,359 B）、
`.text.md` `3d745312…`（51,483 B），见 §3/§12。
【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：顶部原结论“FIX1 后门禁全绿，待 round1
全量校对后定稿”为 2026-12-01 旧态，已按 `proofread-round4.md`（文件 mtime
2026-12-05 19:08 UTC）与本次 `sha256sum` 实测订正。】

## 1. 规格

- 8 页，1950×2700 px/页，4 栏；视觉规范按 SOP §1.1（新闻纸 `#fbfaf6`、书衣绿 `#37402f`、橄榄绿 `#46581f`）。
- 刊头：简体中文无冠词，只用 Lucerna 本名（SOP §1：Le 只是法语的；中/日/韩/俄等无冠词语言不加冠词）。
- 家具字符串取自 `tools/tables.json`；VOL 号 7（`production/volumes.json` 已含 `"2026-W50": 7`，未手改台账）。
- 构建代码：`run.py`（入口）、`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`svglib.py`、`render.py`、`render_pdf.py`（与核心同构，只译讲解层，核心层不动）。
- Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`，永不去 /tmp。本次收尾未取渲染锁、未渲染。

## 2. 逐版内容

内容与核心 `core-zh-cn` 相同（目标语层逐字一致，见 freeze diff §3：新增 CJK 字符 0），
讲解层译成葡萄牙语。核心各版主题见核心 KIT §2：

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

- print PDF `Lucerna-VOL7-zh-cn-pt.pdf`：**20,463,814 字节**，8 页，2026-12-05 18:22 UTC；
  SHA-256 `4655a54c19d9a9c92c58c6505bd246a6ccab3f2031939d0eb54f558a1d62036a`
  （`sha256sum` + `stat`；FIX5 同步后新值；旧值 20,463,818 字节 /
  `dc440f02ffe2ae8fcbeb0a938b7be7cc6d9006812dc18a246525a3e1c1ab54fd`，round3 定稿版）。
- web PDF `Lucerna-VOL7-zh-cn-pt-web.pdf`：**2,607,359 字节**（< 7 MB），8 页，2026-12-05 18:23 UTC；
  SHA-256 `7e6822b75828d4e94388e69bac08a6c8e613b2693747e496b1f6321f17f168fd`
  （旧值 2,607,358 字节 / `c26ab17310e4ad10c7f3e09e2413c189dca2e9ca28fb612e920aaaa297c0e423`）。
- 文字层：`pdftotext -layout` print/web 输出均为 **104,862 字节、逐字节相同**，
  SHA-256 `f60d35ddca43df5fd8c4cb31b058da8bfe46dcc2afd783691d1730751a65e234`；
  逐页 token 比对 posdiff 0 / msdiff 0（P1–P8 全绿）。print/web 文字层逐字节一致 ✓。
  （旧值：FIX1 时 `pdftotext`（无 -layout）49,393 字节 /
  `bfbbe4c35a45597249a00a98181fc4fe3a9ad728d829c102229035ae37425aef`；
  fix4 日志记 `-layout` 104,467 字节，其间 round2 修复改了多处版面文字。）
- P8 答案区最小字号：print PDF 第 8 页答案区 317 个文字段，**最小 9.98 pt**（中位数 9.98 pt），
  **0 处低于 9.75 pt 底线**（SOP §1.1：目标 ≥11.25 pt，底线 9.75 pt）✓。
  （旧值 316 个文字段；最小字号未变。）
- `.text.md` `2026-w50-zh-cn-pt.text.md`：**51,483 字节**，3,966 行（wc -l）；
  SHA-256 `3d7453123457b34c8f394b163fc105415f8ab9d7bb7b3349c8428e113573ac93`；
  （旧值 51,483 字节 / `d0afd91e185dc5c3ab6c17d1720d2fc99225ce257aed85a23bea41c828f34e3a`，
  fix4 日志记 3,961 行，实测同步前文件即 3,966 行，系计数口径差；本次与同步前 diff 仅 1 行 :2192。）
  8 个版面节齐全（`## 第 1 版` … `## 第 8 版 · 测验与答案`），题号 1–150 齐全，
  答案附录（P8 答案 1–150 行）齐全，`Respostas na página 8` 指引 ×5；
  TO-FILL 5 处（与 SVG、PDF 文本一致）。FIX1 重导后与核心导出惯例一致：
  页脚家具行齐全，VOL.7 ×11（修前 ×3，缺 8 行页脚行，属旧导出器差异；
  本次用核心通行导出器重导后恢复，见 FIX1-LOG.md §3）。
- `ABSTRACT.txt`：**340 字节**，单行，无 ASCII 双引号；
  SHA-256 `09f56cca6c7ccd3be9fd620e68f1ade4d029afc43845873e940dc6d9a990d27a`。
  全文（葡萄牙语）：“Lucerna Simplified Chinese weekly VOL.7 para falantes de português, A2–B2, 150 exercícios: a Neve Grande e o festival da colheita do gelo em Harbin, a gripe H1N1, o Rei Macaco volta ao cinema a 5 de dezembro, a CBA com o Liaoning, o CET de 12 de dezembro e a previsão do tempo — 150 exercícios com os temas da semana como material.”
- SVG 哈希（FIX5 同步后 freeze baseline 实测，12 位前缀；与 round3 定稿版比仅 p5 变，
  其余 7 张与 round3 报告 §1 一致；括号内为本 KIT 原记 FIX1 时值）：
  p1 `b37eab774079`（原 `4ee4606a6e9c`）、p2 `ad3e0b52f459`、p3 `0c718a979b71`（原 `de7eda9f0b84`）、
  p4 `27a5e051a452`（原 `481dd257356e`）、p5 `12f330970b62`（原 `73c6a56e64d4`，本次 fix5 所变）、
  p6 `cf4b767ebe0d`、p7 `74ca7c4accc5`（原 `b73aae9719c8`）、p8 `b8db2a50d28f`（原 `02240a3f2e39`）。
  （p1/p3/p4/p7/p8 的变化均为 round2 十项修复后重渲染落地，不属本次 fix5；p2/p6 自 FIX1 未变。）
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # 生成 svg/（8 页）
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 串行渲染 cards/（8 张 PNG）
/home/hatch/workspace/weekly-git/tools/venv/bin/python render_pdf.py  # 合并 Lucerna-VOL7-zh-cn-pt.pdf
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/webpdf.py production/2026-w50/2026-w50-zh-cn-pt/svg production/2026-w50/2026-w50-zh-cn-pt/Lucerna-VOL7-zh-cn-pt-web.pdf
```

FIX1 重跑门禁命令（全部只读；`V` = `tools/venv/bin/python`，`S` = `hidden_files/w50/scratch-zh-cn-b-fix1`；另补 `p8_span_probe.py` + sweep + verify，日志在 `$S/logs-fix1/`）：

```sh
V=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$V tools/freeze.py baseline --build production/2026-w50/2026-w50-zh-cn-pt --core-svg production/2026-w50/2026-w50-zh-cn-pt/svg --out $S/freeze-rerun-pt
$V tools/freeze.py diff --core-svg production/2026-w50/core-zh-cn/svg --edition-svg production/2026-w50/2026-w50-zh-cn-pt/svg --strict-cjk --json $S/logs-rerun/freeze-diff-pt.json
$V tools/p8.py extract --p8 production/2026-w50/2026-w50-zh-cn-pt/svg/p8-ceyan.svg --total 150 --json $S/logs-rerun/p8-pt.json
$V tools/p8.py compare --core-p8 production/2026-w50/core-zh-cn/svg/p8-ceyan.svg --edition-p8 production/2026-w50/2026-w50-zh-cn-pt/svg/p8-ceyan.svg --total 150
$V tools/occlusion_audit.py production/2026-w50/2026-w50-zh-cn-pt/svg
$V tools/boxtitle_check.py production/2026-w50/2026-w50-zh-cn-pt --json-dir $S/logs-rerun
$V $S/sweep_text_overflow_zhcn.py
$V $S/verify_edition.py pt $S/logs-rerun
$V $S/p8_span_probe.py
sha256sum production/2026-w50/2026-w50-zh-cn-pt/Lucerna-VOL7-zh-cn-pt*.pdf production/2026-w50/2026-w50-zh-cn-pt/*.text.md production/2026-w50/2026-w50-zh-cn-pt/ABSTRACT.txt
```

## 7. 门禁记录（FIX1 后重跑，2026-12-01；日志在 `hidden_files/w50/scratch-zh-cn-b-fix1/logs-fix1/`）

B 组收尾轮（`scratch-zh-cn-b-kit/logs-rerun/`）2 项硬门禁失败，FIX1 修源码、整期重渲染后
从头重跑，**全部通过**。修复详情见 FIX1-LOG.md。

| 门禁 | 结果 | 证据 |
|---|---|---|
| freeze baseline 8/8 | ✅ 通过（rc=0） | `freeze-baseline-pt.log`：8/8 SVG 字节一致；edition SVG 跑后哈希不变（`svg-before/after-pt.txt` diff 空） |
| freeze diff vs core-zh-cn `--strict-cjk` | ✅ 通过（rc=0） | `freeze-diff-pt.log`：新增 CJK 字符 **0**；新增 Latin 字符串 562（P8 205，讲解层翻译所致，预期内） |
| p8 extract 150/150 | ✅ 通过（rc=0） | `p8-extract-pt.log`：`noted set = 150 of 150 (parse: lines)`（修前 PARSE_FAIL） |
| p8 compare vs core | ✅ 通过（rc=0） | `p8-compare-pt.log`：`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]` |
| occlusion audit | ✅ 通过（rc=0） | `occlusion-pt.log`：自检 6 类全触发；**0 flags**（修前 25 flags，全在 P8） |
| boxtitle 栏头扫查 | ✅ 通过（rc=0） | `boxtitle-pt.log`：53 titles、520 body lines、**0 DEFECT**、1 OBSERVE：P5 标题右溢 +69.1 px，核心同题 +99.1 px——继承自核心，非本版引入 |
| 栏外溢出扫查 sweep | ✅ 通过（rc=0） | `sweep.log`：`2026-w50-zh-cn-pt: 0 flags (right>1890 or y>2690)` |
| print/web 文字层逐字节一致 | ✅ 通过 | `verify-pt.json`：pdftotext 各 49,393 字节、逐字节相同；逐页 token posdiff 0 / msdiff 0 |
| P8 最小字号实测 | ✅ 通过 | `verify-pt.json`：最小 **9.98 pt**，0 处 < 9.75 pt；P8 答案区 316 个文字段 |
| P8 PDF 文字段重叠 | ✅ 仅剩伪报 | `verify-pt.json`：3 对，均为 `℃` 度数符号与前段 2.1–2.5 pt 框重叠——fitz 段框伪报（真墨盒审计 0 标记），与收尾轮裁定一致 |
| .text.md 齐全 + 答案附录 | ✅ 通过 | `verify-pt.json`：3,961 行，题号 1–150 齐全，`## 第 8 版` 答案附录齐全；页脚家具行已恢复（VOL.7 ×11，与核心一致） |
| ABSTRACT.txt 在位 | ✅ 通过 | `verify-pt.json`：340 字节，单行，无 ASCII 双引号 |

### 已修复项：P8 答案区 146–150 五题 + 开放题注压成一行（FIX1，见 FIX1-LOG.md §1–2）

- 根因：葡语答案注释偏长，15 题折 2 行，答案区总需 4786 px、超 4 栏容量 4704 px 82 px；
  `Flow._fit` 末栏静默钳制 y=2560，146–150 及开放题注六行叠在同一基线 2573.3 px。
- 修法：缩短 10 处译注（#4/#10、#13/#18/#123、#47、#83、#84、#140、#145），各回 1 行；
  总需 4632 px，与核心相同。
- 复验：探针实测 146 y=1796.3、147 y=1817.8、148 y=1839.3、149 y=1860.9、150 y=1882.4 pt，
  与核心逐值相同；目检（`qc-crops/p8-answers-pt.png`）146–150 逐行可读。

### 未做的工作

- 本次收尾**未做全量人工校对**（目标语拼写、讲解层逐项对照、答案逐题复核均未做）——只做了机械门禁与标记目检。
  即使上述失败修复后，仍须按 SOP §8 做一整轮全量校对零问题才算定稿。
- 未 commit、未 push、未跑 insert.py、未跑 lint、未手改 index.json、未发 Discord。

## 8. TO-FILL 清单（2 项，5 处；与核心相同，填数前）

1. **CBA 12月4–6日赛果（含 12月6日辽宁–广东）**——调研日（11月30日）未发生，不得预写比分。
   - 出现处：P1 截稿时间行 ×1；P4 赛程表 TO-FILL 行 ×2。
2. **《西游记之真假美猴王》首周末票房与观众评价**——调研日未上映（12月5日上映），不得预写。
   - 出现处：P1 截稿时间行（同上）；P3 截稿前补填框 ×2。

## 9. 待办（FIX1 已修完；round4 已于 2026-12-05 19:08 UTC 定稿）

1. ✅ P8 答案区 E 节重排已修：146/147/148/149/150 及开放题注各占一行，行距 21.5 pt（核心值），
   整块答案流与核心同高（`P8 keys flow ends col/y: 3 2535.1`）；
   修后重跑 `p8.py extract/compare` 150/150 + CLEAN，`occlusion_audit.py` 0 flags。
2. 修复后已整期重渲染（取渲染锁）→ 从头重跑 §6 全部门禁（全绿）→ round4
   （2026-12-05 19:08 UTC）一整轮全量人工校对 0 问题，**已定稿**（见顶部出厂结论
   与 `proofread-round4.md` §9）。
   【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：本项原写“再做一整轮全量人工校对
   → 方可定稿”，已过期。】
3. ✅ .text.md 页脚家具行缺失已解决：FIX1 用核心通行导出器重导，VOL.7 ×11，与核心一致。
4. 观察项（未修，FIX1-LOG.md §7）：P7 下期预告框底 2608.1，贴住页脚线 2596（越线 12 px），
   预告文未被线穿、门禁全绿，修前已存在；请 round1 目检裁定是否要修。

## 10. 红线合规

继承核心：无中国国内政治、无国际政治；12月13日国家公祭日不作选题（P1 日历只写「这一周的最后一天」）；
诺贝尔和平奖不写；神舟二十一号未采用。本版讲解层未引入新事实（freeze diff 新增 CJK 0）。

## 11. FIX4 同步（2026-12-05，核心 FIX4 人名同步）

- 改动：`content34.py:26`「菅井贤藏」→「硖合宪三」（本版残留的 fix 前旧错译）、「亨利·卡甘」→「亨利·卡根」；其余源码未动。详见本版 `SYNC-LOG.md`。
- 同步后三产物：print PDF 20,463,390 B，SHA-256 `782f1152c10c2cb5e69c67c97c694eb392e880d124ceb652bcb9cd97ad7cf9f2`；
  web PDF 2,606,261 B，SHA-256 `17be475f67b738ba739705a6f8da33824dfae0a186e948fd0936059cb05736d9`；
  `.text.md` 51,467 B / 3,961 行，SHA-256 `7e71fdc95e33a40ed03100f82c84718e6541f1f6dd734d770407a55978d54795`。
- 门禁（2026-12-05 10:31）：freeze baseline 8/8；freeze diff 旧版 vs 新版 p3 +1/−1 串（预期 strict-cjk FAIL，0 意外），
  另 p4/p8 的 Q54 键变化（6→7，6 jun.→7 abr. de 2027）为既存源码修复随渲染落地，非本次改动，Q54 现与核心一致；
  p8 extract 150/150、compare CLEAN（keydiff [112] 既存）；occlusion 0 flags；spill 0 SPILL；
  print/web 文字层逐字节一致（各 104,467 B）；P8 最小字号 9.98 pt；8 卡目检通过，P3 修正句在位清晰。
  既存未动项：boxtitle P5 标题右溢 +69.1 px、freeze vs 核心新增 CJK 8 字、P7 预告框贴页脚线观察项——留待重校裁定。
- 同步完 ≠ 定稿：须另派一整轮全量校对零问题才算定稿。未 commit、未 push、未跑 lint --write。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：其后 round2/round3/round4 已做过，
  round4 于 2026-12-05 19:08 UTC 全量校对 0 问题定稿（见顶部出厂结论）；本句为 FIX4
  同步当时的状态记录。】

## 12. FIX5 同步（2026-12-05，核心 FIX5 P5 匹配题同步）

- 改动：`content56.py:106`「最后两周，全力以赴」→「最后一周，全力以赴」（P5 匹配题 Q81 选项 a）；
  其余源码未动；键行 :110、正文 :22 未动。详见本版 `SYNC-LOG.md` §7。
- 同步后三产物：print PDF 20,463,814 B，SHA-256 `4655a54c19d9a9c92c58c6505bd246a6ccab3f2031939d0eb54f558a1d62036a`；
  web PDF 2,607,359 B，SHA-256 `7e6822b75828d4e94388e69bac08a6c8e613b2693747e496b1f6321f17f168fd`；
  `.text.md` 51,483 B / 3,966 行，SHA-256 `3d7453123457b34c8f394b163fc105415f8ab9d7bb7b3349c8428e113573ac93`。
- 门禁（2026-12-05 18:25 UTC）：freeze baseline 8/8；freeze diff 旧版 vs 新版仅 p5 +1/−1 串
  （新增 CJK 1 字 {一}，即 fix5 本身，预期 rc=1）；freeze diff vs 已修核心新增 CJK 0；
  p8 extract 150/150、compare CLEAN（keydiff=[]，fix4 时 [112] 已由 round2 修复关闭）；
  occlusion 0 flags；boxtitle 0 DEFECT（P5 标题右溢已由 round2 修复关闭）；
  spill 0 SPILL；print/web 文字层逐字节一致（`pdftotext -layout` 各 104,862 B）；
  P8 最小字号 9.98 pt；head check 0 defects。8 卡目检本次未做，留待全量重校。
- 同步完 ≠ 定稿：须另派一整轮全量校对零问题才算定稿。未 commit、未 push、未跑 lint --write。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：round4 已于 2026-12-05 19:08 UTC
  全量校对 0 问题定稿（见顶部出厂结论）；本句为 FIX5 同步当时的状态记录。】
