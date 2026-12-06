# W50 zh-cn-fr 独立校对第 4 轮报告（版专属）—— FINAL

- 校对员：独立校对（版专属第 4 轮；**未参与 fix1-m01 修复**，与构建者、修复方、前轮分开；持怀疑视角，独立验证）
- 刊期：2026年12月7日（星期一）– 2026年12月13日（星期日），VOL.7
- 校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-fr/`（8 SVG、8 PNG 卡、print PDF、web PDF、`.text.md`、ABSTRACT.txt、WEEKLY-KIT.md、SYNC-LOG.md、版内 FIX1-LOG.md）
- 校对依据：SOP 全文；第 3 轮报告 `proofread-round3.md`（版专属，未定稿，唯一缺陷 M-01）；`scratch-zh-cn-fr-fix1/FIX1-LOG.md`（round3 M-01 修复日志，fix1-m01）
- 校对方式：只读盘上新三产物，不改任何产品文件、不渲染、不取渲染锁、不 commit、不 push、不跑 lint --write、不发 Discord、未动其他周。机械门禁独立重跑（见 §2）；print/web PDF 文字层全文 + 逐页比对；`.text.md` 全文核对（与 fix5 版逐行 diff + 与 PDF 文字层抽点关键键）；8 张 PNG 卡逐版目检（含 P2 词语卡带独立新裁图复核）；P8 extract/compare 独立重跑；150 题键抽查重推。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-cn-fr-round4/`（`run-gates-round4.sh`、`round4-gates.log`、`gates-fr.json`、`print.txt`/`web.txt`、`print-p*.txt`/`web-p*.txt`、`freeze-baseline-fr/`、`freeze-diff*.json`、`p8.json`、`occlusion.json`、`boxtitle.log`、`spill-sweep.log`、`spill-fr/`、`sweep-one.log`、`p8-fontsize.log`、`qc/p2-wordstrip-round4*.png`）
- **结论：FINAL。零 blocking 缺陷，零 minor 缺陷，零新问题；round3 唯一缺陷 M-01 已确认修复（五层验证全过，见 §5）。** 按 SOP §8.4，一整轮全量校对零问题即定稿。
- 校对时间：2026-12-05 18:40–18:45 UTC。

## §0 三产物 SHA 核对（先验后校，通过）

| 产物 | 大小 | SHA-256（实测） | 与任务书 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-fr.pdf` | 20,461,686 B | `61ce85643b46a4d8afd0832a68e07d206a791f13b50ca0f9717a472a9f31a512` | 一致 |
| web PDF `Lucerna-VOL7-zh-cn-fr-web.pdf` | 2,604,500 B | `a57cb2c7ddc73fe07380f07ce32c3e0a6180ae2086e18a33f119b91801694dfc` | 一致 |
| `.text.md` `2026-w50-zh-cn-fr.text.md` | 52,655 B / 3,977 行（`wc -l`） | `3cf2874d898d54dd2e8fb8a3e3f10b9c8b335f661ffa02d1b1f1f74d4e9da30a` | 一致 |

- 三产物 SHA、大小、行数与任务书逐项一致后才开始校对；任一不符即停报的条件未触发。
- print/web PDF 各 8 页，1462.5×2025 pt；web PDF 2,604,500 B（< 7 MB），带文字层。
- 与 fix5 版（round3 产物）相比：print −3 B、web −6 B、`.text.md` +8 B；`.text.md` 逐行 diff 仅 706 行一串变化（见 §5），其余 3,976 行逐字节相同。

## §1 门禁脚本说明

- 版内无 `gates.py`。本次所跑为 W50 版专属门禁脚本 `scratch-zh-cn-render-6c/gates.py`（与 round2/round3/fix1-m01 同一脚本）；它与 `tools/gates.py` 不同——后者是 W47 nl 版旧脚本（docstring 即注明 W47），不适用于本版。按任务书“按版内实际门禁脚本跑并如实记录”，采用 R6C 版。
- `sweep_one.py` 同样不在 `tools/` 下，取自 `scratch-zh-cn-render-6c/sweep_one.py`（与 fix1/fix1-m01 同一来源）。
- 其余工具均取自 `tools/`（`freeze.py`、`p8.py`、`occlusion_audit.py`、`boxtitle_check.py`、`spill_sweep.py`），用 `tools/venv/bin/python` 运行。

## §2 机械门禁（全部独立重跑，通过）

| 门禁 | 结果 |
|---|---|
| gates.py（R6C，36 项） | **36 PASS，0 FAIL，FAILURES: none，RC=0**（`gates-fr.json`：36 个 `"pass": true`，0 个 false；日志 `round4-gates.log`） |
| freeze baseline（核心重建 8/8 SVG） | 8/8 byte-identical（`freeze-baseline-fr.json`：ok=8，全 match）；核心 shipped SVG 未被改动 |
| freeze diff fix5→new `--strict-cjk` | RC=0；**仅 P2 +1/−1 串**（`Hot pot après la Grande Neige` → `Fondue chinoise après la Grande Neige`），其余 7 页 +0/−0；新增 CJK 0，新增 Latin 串 1（即该串本身）；P2 CJK 总数 1060→1060 不变 |
| freeze diff vs 核心 | RC=0；新增 CJK 0 |
| freeze repro（gates 内） | run.py RC=0，TOTAL 150；direct sha256 **8/8 match**，diffs=[] |
| p8 extract | **150/150**（`noted set = 150 of 150`） |
| p8 compare（core vs 本版，total 150） | **CLEAN**，missing=[]、extra_count=0、uncertain=[]、keydiff=[] |
| occlusion_audit（自检 6/6 类别触发，干净对照静默） | **0 flags** |
| sweep_one.py | RC=0，**0 flags**（right>1890 or y>2690） |
| boxtitle_check | 53 titles / 521 body lines / **0 DEFECT** / 0 OBSERVE / 0 marginal |
| spill_sweep | 33 boxes / 94 candidates / **0 SPILL** / 94 OBSERVE（2 处 [observe] 为既存 P7 `再` / `… — d'abord X, puis Y.` 句式框，与前轮一致） |
| P8 字号（PyMuPDF 实测，答案区 y>990pt） | 318 段，最小 **9.98pt**（≥9.75pt 底线）；0 处 < 9.75pt |
| P8 级别徽章 vs 核心 | A2 13 / B1 23 / B2 2，与核心一致 |
| §1.1 调色板 / VOL | 纸色 #fbfaf6（8 页）；无离调色板填充、无金色；无描边页框；VOL.7 ×11（=核心），VOL.5 ×0 |
| print/web 文字层（PyMuPDF 位置排序，逐页） | 8/8 页，posdiff=0、msdiff=0（P1:363/363、P2:368/368、P3:315/315、P4:335/335、P5:323/323、P6:328/328、P7:552/552、P8:2104/2104） |
| pdftotext 全文 | print=50,631 B、web=50,631 B，逐字节一致；`-layout` 各 109,517 B，SHA 相同（`bb09c662…e630`） |
| 残留英文 | 0 remnants；token 扫描 bad=[]（leftover 6 个为法语词：Fondue、avril、chinoise、disent、gens、manière） |
| `.text.md` vs 核心 | 逐页行数 ed={1:113, 2:116, 3:103, 4:110, 5:103, 6:108, 7:97, 8:300} = core；总行 2118 = core；8 页眉顺序正确；CJK added 0；CJK removed == badge+pageline（预期集）；非空 52,655 B |
| registry 150 键 vs 核心 | n_ed=150、n_core=150、mismatches=[]；无空 notes（独立复核：n/page/level/type/key 逐项 0 差异；级别 A2 54 / B1 72 / B2 24 = 核心） |
| 附录 distinct-150 | p8 compare CLEAN 已覆盖（missing=[]、extra_count=0）；核心 SVG 重导出逐字节一致（50,274 B） |
| ABSTRACT.txt | 306 B，单行法文摘要，无 ASCII 双引号（独立实测：`wc -c`=306，`grep '"'`=0） |

- 注：fix1-m01 日志里“appendix distinct-150 / ABSTRACT.txt”两行出自其渲染脚本 wrapper（非 gates.py 本身）；本轮 gates-fr.json 无此二键，registry 与 ABSTRACT 已由本轮独立实测覆盖，结果同上。

## §3 逐页核对（print/web 文字层 + `.text.md` + 卡面）

print/web `pdftotext -layout` 逐页比对（`cmp`）：

| 页 | print/web 文字层 | 字节 | 卡面目检 |
|---|---|---|---|
| P1 头版 | IDENTICAL | 13,540 B | 干净。刊头、头条「大雪到了，采冰开始了」、数字框、日历 7 条、目录、快讯、闪电问答 7–10 齐全；FIX1 修复仍在位：日历框截稿段 4 行全在框内，末行「Toutes les heures sont à l'heure de Pékin.」下方留白 |
| P2 生活 | IDENTICAL | 11,432 B | 干净。M-01 已修（见 §5）；正文数据与 P1 一致；Notes 栏法语完整；练习 A 11–14 / B 15–20 / C 21–24 / D 25–28 齐全；Q13「0到4岁」跨行断开（已知接受项，可读，与 round3 一致） |
| P3 文化 | IDENTICAL | 10,758 B | 干净。「化学奖给了亨利·卡根和硖合宪三」在位；木刻图 + 图注 + 署名；TO-FILL 框诚实（待截稿前补填，不得预写） |
| P4 体育 | IDENTICAL | 10,083 B | 干净。赛程 6 行 + TO-FILL 行齐全；「到2027年4月7日结束」；Notes「赛程 — le calendrier」 |
| P5 青年 | IDENTICAL | 9,610 B | 干净。fix5 在位：D 79–82 组 a.「最后一周，全力以赴」清晰在位；页顶正文「冲刺最后一周」完好；照片 + 图注 + 署名 |
| P6 深读 | IDENTICAL | 10,515 B | 干净。图表三柱方向正确（全国大部偏高2~5℃右、南方偏高超8℃右最长、华北/黄淮/江汉偏低1~2℃左）；脚注双语完整；「℃」行首一处（已知接受项） |
| P7 词语 | IDENTICAL | 12,094 B | 干净。8 条金句 + 法语译文 + 页码标注齐全；末行「先看预报，再加衣服」与预告框有白边；预告框「冬至快到了」全文在框内；页脚清晰 |
| P8 测验与答案 | IDENTICAL | 31,485 B | 干净。A 113–120 / B 121–130 / C 131–140 / D 141–146 / E 147–149 / F 150 齐全；答案 1–150 全在；抽查键与答案区一致：81. a、54. 7、112. 数字、149. A、77. 22、145. B；写作范文 144 字标注在位；答案区距页脚线有空隙 |

- `.text.md` 与 PDF 内容一致性：`.text.md` 与 fix5 版仅 706 行一串之差（§5）；gates 逐页行数与核心一致（2118 行）；抽点关键键与 print 文字层一致：`.text.md:3789`「81. a —」= print-p8「81. a — 冲刺 = un sprint final, a」；`.text.md:3732`「54. 7 —」= print-p8「54. 7 — La saison régulière se termine le 7 avril 2027.」；`.text.md:3966`「149. A — Vérifie d'abord les chiffres, puis ce que disent les gens.」= print-p8 同串；P2 新串 `.text.md:706` = print/web 文字层各 1 次。
- TO-FILL：5 处（P1 截稿时间行 1、P3 首周末票房框 2、P4 赛程表 12月4–6日赛果行 2），均为预期占位，与 KIT §2 一致，不计问题。

## §4 发现的问题

**0 项。无 blocking、无 minor、无新问题。**

- round3 §6 的 5 项观察（第 42/43 届冰雪节口径、晋江「收藏 188 万、评分 9.6」验证缺口、「30 小时热度破万」无直接来源、崇礼 177 vs 178 公里口径差、已知接受的折行）沿用为观察项，不列问题；本轮未发现其状态变化。
- 说明一项易误读之处（非问题）：`Hot pot` 一串仍出现在 `WEEKLY-KIT.md` §3/§10 与 `proofread-round3.md` §1 中——那是修复记录与旧报告对旧串的历史引用，不是产品内容。产品文件（`content*.py`、`.text.md`、8 张 SVG、两 PDF 文字层）中 `Hot pot`/`Hotpot`（大小写不敏感）均为 0 命中。

## §5 M-01 修复验证（round3 唯一缺陷，逐项五层验证）

round3 M-01：P2 词语卡「涮」例句含英文残留 `Hot pot après la Grande Neige`。fix1-m01 改法：只改 `content12.py:224` 一串 → `Fondue chinoise après la Grande Neige`。

| 层 | 验证结果 |
|---|---|
| 源码 `content12.py` | line 224 新串在位：`("涮", "shuàn · cuire dans l'eau bouillante", "Fondue chinoise après la Grande Neige")`；旧串 `Hot pot` 全文件 0 命中 |
| SVG | p2 SVG 新串 1 次、旧串 0 次；SVG 字节差分（相对 fix5 备份）：**仅 p2 变化**（`5be32e70e183…` → `5bb99496d550…`），其余 7 张逐字节相同 |
| PDF 文字层（print + web） | 新串各 1 次、旧串各 0 次；print/web 全文 IDENTICAL（109,517 B），逐页 1–8 IDENTICAL |
| 盘上 `.text.md` | 新串 1 次（706 行）、旧串 0 次；与 fix5 版 diff 仅 706 行一串；52,655 B / 3,977 行，SHA 与任务书一致 |
| P2 卡面 | 本轮**独立新裁图**（`scratch-zh-cn-fr-round4/qc/p2-wordstrip-round4b.png`，取自盘上现行 `cards/p2-shenghuo.png`，非复用 fix1 裁图）：涮卡三行齐全——「涮」「shuàn · cuire dans l'eau bouillante」「Fondue chinoise après la Grande Neige」，新串单行在框内，无溢出、无压线；其余三卡（流感/毒株/接种）一字未变；「Retiens la phrase」行与练习栏正常。fix1 原裁图 `qc/fr-p2-wordstrip-fix1-m01.png` 复核一致 |

- 无扩散：freeze diff fix5→new 仅 P2 +1/−1 串、新增 CJK 0；freeze diff vs 核心 RC=0；gates 36/36；spill 0；p8 compare CLEAN；其余 7 页卡面与 round3 描述逐项一致（P1 FIX1 修复仍在位、P5 fix5 句仍在位、P3 诺贝尔译名仍在位）。
- FIX1-LOG 核对：`scratch-zh-cn-fr-fix1/FIX1-LOG.md` 所记修复内容（三产物新 SHA、只改 `content12.py:224`、持锁渲染流程、门禁 36/36、P2 裁图）与盘上产物逐项一致；KIT §10 所记三产物 SHA 与本轮 §0 实测一致。另：版内旧 `FIX1-LOG.md` 是 P1 SPILL 修复（2026-12-05 07:36），与本次 M-01 修复无关，未被覆盖，区分正确。
- 措辞说明：`Fondue chinoise` 为法语中式火锅的标准说法，与同卡 Notes 栏「cuire dans l'eau bouillante」语义一致；例句现为自然全法语句子。

## §6 round3 遗留确认

- 除 M-01 外，round3 报告无其他遗留问题（其 §8 结论：除 M-01 外全部通过）。本轮全量重校确认：150 题重推无错键（p8 compare CLEAN + 关键键抽查 6 项全对）；机械门禁 36/36；8 张卡逐页目检干净；TO-FILL 5 处为预期占位；round3 §6 观察项 5 项状态未变。
- round2 遗留：无（round2 定稿、问题数 0；本轮针对 fix5+fix1-m01 新产物独立重校，除已修 M-01 外无其他问题）。

## §7 结论

**FINAL。定稿。** 三产物 SHA 与任务书一致；M-01 五层验证全过、无扩散；机械门禁 36/36 PASS；print/web 文字层 8/8 页一致；`.text.md` 与 PDF 内容一致；P8 150/150、compare CLEAN、最小字号 9.98pt；occlusion 0 flags、spill 0 SPILL、boxtitle 0 DEFECT、sweep_one 0 flags；ABSTRACT、registry 150 条、8 张卡全部通过；发现问题 0 项。

---

- 独立性声明：本轮校对员未参与 fix1-m01 修复；未改任何产品文件；未渲染、未取渲染锁、未 commit、未 push、未跑 lint --write。
- 核对过的文件：三产物（print PDF、web PDF、`.text.md`，SHA/大小/行数实测）；`content12.py:224` 与全版 `Hot pot`/`Fondue chinoise` 分布；8 张 SVG（SHA 与 fix5 备份逐字节比对）；8 张 PNG 卡（逐版目检 + P2 词语卡独立新裁图）；`proofread-round3.md` 全文；`scratch-zh-cn-fr-fix1/FIX1-LOG.md` 全文；版内旧 `FIX1-LOG.md`（P1 SPILL，区分用）；`WEEKLY-KIT.md`（§3/§8/§9/§10）；`SYNC-LOG.md`（fix4/fix5 两节）；`ABSTRACT.txt`；`reg-fr.json` vs `reg-core.json`（独立复核）；门禁日志与 JSON（`round4-gates.log`、`gates-fr.json`、`freeze-baseline-fr.json`、`freeze-diff*.json`、`p8.json`、`p8-compare.log`、`occlusion.json`、`boxtitle.log`、`spill-sweep.log`、`sweep-one.log`、`p8-fontsize.log`、`print.txt`/`web.txt` 及逐页文本）。
