# FIX1-LOG — 2026-w50-fr-de（proof1 m1 + D1/D2/L1 三处注记）

- **修复人**：接续员（2026-12-01 08:08–08:20 UTC）；前任只改了 `expl.py` 源码、未渲染，本轮接手核验源码 → 全量重渲染 → 门禁 → 写日志。
- **校对依据**：`proofread-round1.md`（2026-11-30，第 1 轮独立校对，结论：未定稿——1 项小问题 m1；其余全量校对零问题）。

## 一、四处源码修复（`expl.py`，与 `expl.py.pre-fix1` 的 diff 恰好 4 行）

| # | 键（行） | 旧值 | 新值 | 依据 |
|---|---|---|---|---|
| m1 | `agenda_note`（:24） | `14. Spieltag: Ergebnisse im VOL.8.` | `13. Spieltag: Ergebnisse im VOL.8.` | 见 §二 |
| D1 | `box_senat`（:134） | `Der Text geht zurück an die Versammlung.` | `Der Text geht an den Vermittlungsausschuss.` | 法语引文 `« Le texte part en commission mixte. »`（content56.py:165）；核心 `Le texte part en commission mixte paritaire.` |
| D2 | `n_fill5f`（:298） | `Ins Kino gehen` | `Zum Futuroscope gehen` | 题面 `Pour voir la soirée, on peut ___ au Futuroscope.`（content56.py:46-47）；核心 `Aller au Futuroscope` |
| L1 | `n_gp3`（:317） | `vier Zeiten: choisir` | `vier Infinitive: choisir` | gagner/voter/s'illuminer/choisir 为四个不定式（content7.py:77）；核心 `quatre infinitifs : choisir` |

四项新值均与核心版（core-fr）逐项一致。`content*.py` / `bslib4.py` / `svglib.py` / `render.py` / `run.py` 未改动。

## 二、m1 定为 13 的依据（非 14）

1. **核心原文**：core-fr `expl.py` 的 `agenda_note` 为 `13e journée : résultats dans le VOL.8.`——德版 14 是翻译中数字被改动，proof1 m1 定性为“核心 13e 被译成 14，数字在翻译中变了”。
2. **同批 fan-out 一致**：fr-en 为 `Matchday 13`、fr-es 为 `Jornada 13`，只有德版是 14；本版内同一数字其余译法全部忠实（`teaser_note`「die Ergebnisse des 13. Spieltags」、P8 注记 `n_q4`「13. Spieltag: 4.–6. Dez.」、P4 `n_micro4e`「14. Spieltag: 11.–13. Dez.」——14 轮本身另有正确位置）。
3. **派单 brief 写反了**：brief 原写 agenda_note “13→14”，与 proof1 主结论相反。proof1 同时说明：若协调员认定核心的 13 本身是错的、14 才是 intended，须在 KIT 写明理由并同步核心与英/西版——**无此认定记录**，故按 proof1 主结论改回 13，绝不改回 14。
4. 孤立看 “14. Spieltag: Ergebnisse im VOL.8.” 并不假（J14 赛果确实也在 VOL.8），但它不是核心注记的翻译；讲解层数字不得在翻译中无声改动。

## 三、绝不动的三处（已核验未动）

- **Q58**：`content34.py:192-193` 仍为 `Marseille a perdu contre ___ , le promu.`；`.text.md` L1077 仍为 `58. Le Mans (Le Mans gewinnt in Marseille)`。正确（J11 Marseille 2–3 Le Mans，proof1 已外网证实），未动。
- **`expl.py:48` `g6`**：`une nouvelle lecture: der Text geht zurück an die Versammlung`——“nouvelle lecture”（新读）语境下文本回国民议会是正确的，未动。
- **`expl.py:119` `date_7`**：`Montag, 7. Dezember — die Sécu zurück in der Versammlung`——12 月 7 日新读回议会是正确的，未动。
- 旧值全清：SVG + `.text.md` 中 `14. Spieltag: Ergebnisse` / `Der Text geht zurück an die Versammlung`（除 g6 正确语境外）/ `Ins Kino gehen` / `vier Zeiten` 均为 0 处。

## 四、重渲染（渲染锁 token `fr-de-fix1-1796112507-6661`，08:08 取锁，内存 available 749MB，磁盘 53G 可用）

```bash
cd production/2026-w50/2026-w50-fr-de
~/workspace/weekly-git/tools/venv/bin/python run.py        # rc=0，TOTAL 150（10/15/18/18/17/18/12/42；A2 52/B1 75/B2 23），零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE
~/workspace/weekly-git/tools/venv/bin/python render.py      # rc=0，cards 8 张 + print PDF
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-de-web.pdf  # rc=0
```

`.text.md` 由导出器重导（`hidden_files/w50/scratch-fr/export_fr_w50.py`，`W50_BUILD_DIR`=本版目录）：与修前版 diff **恰好 3 行**（L107 agenda_note、L765 box_senat、L1081 n_fill5f；`n_gp3` 不印出，P8 答案区 Q99 只印 `choisir`，与修前一致）。

## 五、新产物

- 印刷版 PDF：8 页，**11,031,761 字节**，SHA-256 `4f605b29db8b35c540253d88697adfaf78af71524f84400e3b3d2b6dcdd02b88`
- 网页版 PDF：8 页，**1,133,038 字节**（< 7 MB），SHA-256 `197de55982f619a5d5dc823b4bd7ef3922f35f684fc943b87dabca893b0a559b`
- `.text.md`：**50,399 字节**，SHA-256 `a0341a3ad3f4df2d90f07331c5fa6ad39e69204478d67c5d58213ca6a6240f8d`（547 条目、150 题）
- 旧版（已取代）：print `cbc954ba…9919`（11,031,758 B）、web `c35fd53a…47c8`（1,133,043 B）、`.text.md` `a75a17e0…2a81`（50,390 B）

## 六、门禁（全绿，输出见 `hidden_files/w50/scratch-fr-de-fix1/`）

- `tools/freeze.py baseline`：**8/8** SVG 字节一致（p1 `2ada5665c4fc820c`、p2 `2173d86acf538029`、p3 `ef0bd022110fceb4`、p4 `94b479d12a8285d`、p5 `0522f9514ac4f9ef`、p6 `e0fda7b7540bceba`、p7 `8de1d819a1853a97`、p8 `a44b7617a9cadcb0`；p1/p6/p8 为新哈希，其余与修前一致）。
- `tools/freeze.py diff`（核心 vs 本版）：新增 CJK 字符 32 个（仅 U+3000 分隔符，与修前同）；与 proof1 的 freeze-diff 对比，差异只限四处修复及其换行重排（P6 框变长致正文换行、P8 答案行重排），无其他内容改动。
- `tools/p8.py extract --total 150`：印出注记 **121/150**（parse: joined）；`compare`（核心 P8 vs 本版 P8）：**CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放题，预期内）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `sweep_text_overflow.py`：**0 flags**（right>1890 或 y>2690）。
- `tools/boxtitle_check.py`：**0 DEFECT**（37 titles、294 body lines、0 OBSERVE、0 marginal）。
- print/web 文字层：`pdftotext` 逐字节一致，各 **50,742 字节**。
- P8 最小字号：print/web 均为 **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标）。
- 8 版卡面目视（cards/*.png）：**零问题**——P1 日程表小字已为「13. Spieltag: Ergebnisse im VOL.8.」；P6 框已为「« Le texte part en commission mixte. » — Der Text geht an den Vermittlungsausschuss.」；P7 语法注已为「vier Infinitive」；P8 答案 72 已为「aller (Zum Futuroscope gehen)」；其余各版刊头/图片/答案区在位，无溢出、无重叠、无压页脚、无空白页。

## 七、未定稿——须 round2 全量校对

按 SOP §8.4：修复后须**从头再做一轮全量校对**，一整轮零问题方可定稿。本轮只做了修复 + 重渲染 + 机械门禁 + 卡面目视，**不是** round2 全量校对。须另派 round2 独立校对员。

## 八、fix1b 重渲染（round2 F1，2026-12-02 01:07–01:20 UTC）

- **校对依据**：`proofread-round2.md`，F1——P5 对话练习指示行被截断（印刷版只印 `Ergänze den Dialog (wir schauen die Star`，结尾 `Academy).` 缺失；SVG 中该行为 y=2530.85 单行元素、其后即页脚、无续行）。
- **源码**：`expl.py:109` `bridge_dialogue5` 已缩短为 `Ergänze den Dialog (Star Academy).`；vs `expl.py.pre-fix1` diff 恰好 6 行（fix1 四项：agenda_note 13、box_senat、n_fill5f、n_gp3；+ 本项；+ `n_micro4c` Q58 同步 `Le Mans gewinnt gegen Lille`）。`content*.py` / `bslib4.py` / `svglib.py` / `render.py` / `run.py` 未动（本轮只渲染，不改源码）。
- **Q58**：canonical 为 Lille（14:22 裁决），本版 Q58 三处（题干、辩论框、P8 注记）已同步在位，不得重议；新产物中旧措辞 `in Marseille` / `à Marseille` 0 处。
- **取锁**：第三次排队才成——前两次各 20 分钟超时停手（22:31–22:52 fix1b 轮）；本次锁空闲，2026-12-02 01:07:36Z 以 noclobber 取锁，token `fr-de-fix1-2026-12-02T01:07:36Z`。渲染前内存 available 630MB（驱动内内存门一度读到 430MB，轮询后 929MB 才开渲）、磁盘 48G 可用。
- **重渲染**（驱动 `scratch-fr-de-fix1/render_r3.sh`，日志 `run-r3.log` / `render-r3.log` / `webpdf-r3.log` / `export-r3.log`）：
  - `run.py` rc=0，TOTAL 150（10/15/18/18/17/18/12/42；A2 52/B1 75/B2 23），零 FLOW OVERFLOW / HEAD TOO WIDE。
  - `render.py` rc=0，cards 8 张 + print PDF；`webpdf.py` rc=0。
  - `.text.md` 重导：与修前（round2 产物）diff **恰好 1 行**（L621 指示行；其余五项改动早已在 round2 产物中，SVG p5 是唯一滞后件）。
  - 导出器日志有一行 `!! P7 LITTRE NOSPACE: y0= 1016`——为导出器 stub 重跑的内部提示，非 `run.py` 警告（run.py 零警告）；P7 卡面已目视，Littré 框与图注均在位，无缺失。

## 九、fix1b 新产物

- 印刷版 PDF：8 页，**11,031,707 字节**，SHA-256 `fddd360500e13670b6680cd6f511d755ff7cb00698ddf686241b682ca72f1c55`
- 网页版 PDF：8 页，**1,132,976 字节**（< 7 MB），SHA-256 `0b3b9521719f3ca05a8ac9e776d757de5230c2c8a2c9d306fcac24f90068b344`
- `.text.md`：**50,378 字节**，SHA-256 `d709cc835f88acc0862cc0422f81988449b8c55946971afae9c79d3525f721cd`（547 条目、150 题）
- 旧版（已取代，round2 校对对象）：print `5d9354d3…`（11,031,762 B）、web `974591b6…`（1,133,046 B）、`.text.md` `c00ae30e…`（50,394 B）

## 十、fix1b 门禁（全绿，输出见 `hidden_files/w50/scratch-fr-de-fix1/`，r3 后缀）

- `tools/freeze.py baseline`（核心目录）：**8/8** SVG 字节一致（p1 `503b8f32`、p2 `8d4e3c90`、p3 `0f84d312`、p4 `065b9291`、p5 `2e5cee16`、p6 `eed7864d`、p7 `b9cf4450`、p8 `50982db4`；核心自 fix1 后经 fix1b/fix2 重渲染，哈希随之更新，本轮 8/8 自洽；核心完整性守卫通过）。
- `tools/freeze.py diff`（核心 vs 本版）：新增 CJK 字符 32 个（仅 U+3000）；新增拉丁字符串 487 条（与 fix1 同数）。与 fix1 的 freeze-diff 对比：差异只限两处——P5 指示行（截断行→完整行）与 P8 Q58（Marseille→Lille）；数字 token 集合与 fix1 完全一致，新增数字 token 0 个（v2 同口径复核；原 `audit_freeze_diff.py` 脚本未在 scratch 中找到，故以 freeze-diff JSON 直比复现其两项核对）。
- `tools/p8.py extract --total 150`：印出注记 **121/150**（parse: joined）；`compare`（核心 P8 vs 本版 P8）：**CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放题，预期内）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/spill_sweep.py`：**0 SPILL**（33 boxes、112 candidates、112 OBSERVE，均为邻栏标题/图注/下一节标题等非溢出项）。
- `tools/boxtitle_check.py`：**0 DEFECT**（37 titles、294 body lines、0 OBSERVE、0 marginal）。
- `sweep_text_overflow.py`：**0 flags**（right>1890 或 y>2690）。
- print/web 文字层：`pdftotext -layout` 逐字节一致，各 **103,670 字节**。
- P8 最小字号：print/web 均为 **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标）。
- 8 版卡面目视（cards/*.png）：**零问题**——P5 指示行 `Ergänze den Dialog (Star Academy).` 已完整印出（旧截断行消失）；P1「13. Spieltag: Ergebnisse im VOL.8.」、P6「Der Text geht an den Vermittlungsausschuss.」、P7「vier Infinitive」、P8 答案 58「58. Le Mans (Le Mans gewinnt gegen Lille)」与答案 72「72. aller (Zum Futuroscope gehen)」均在位；P6 HINWEIS 框内 `der Text geht zurück an die Versammlung` 为 g6「nouvelle lecture」正确语境，依 FIX1-LOG §三未动；P2/P3/P4 无变化，无溢出、无重叠、无压页脚、无空白页。
- 六项新值核验：新 `.text.md` + SVG 中 agenda_note 13、box_senat、n_micro4c Lille、n_fill5f、n_gp3、bridge_dialogue5 各 1 处，旧措辞 0 处。

## 十一、未定稿——须 round3 全量校对

修完不等于定稿。按 SOP §8.4：修复后须**从头再做一轮全量校对**，一整轮零问题方可定稿。本轮只做了重渲染 + 机械门禁 + 卡面目视，**不是** round3 全量校对。须另派 round3 独立校对员。
