# Proofread — round 4 — 2026-w50-it-pt（独立校对，2026-12-05）

- 版：2026-w50-it-pt（意大利语目标语 × 葡萄牙语读者语）
- 校对人：W50 it-pt round3 + ko-it 校对 agent（本轮）
- 日期：2026-12-05（UTC 17:34–18:3x）
- 范围：三产物（print / web / .text.md）SHA 核对 + 瘦身验证 + 门禁独立重跑 + 8 张卡面目检 + round2 遗留裁决 + fix9/10 核查
- 方式：只读校对。未改源码、未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash。
- 编号说明：本轮任务书称 round3，但 `proofread-round3.md` 已存在（2026-12-05 10:40，瘦身前胖产物，定稿），按“同名写下一序号”规则，本轮为 **round4**。
- 前情：round3（10:40）已定稿（零问题，胖产物）；其后 slim #5 瘦身 + 重渲染（17:16–17:33）改动了 print/web 产品，text.md 逐字节未变，故本轮为瘦身后的新一轮独立校对，核心任务是证明瘦身只改了图片、没改内容。

## 结论：定稿 ✅

- 缺陷数：**0**（新发现缺陷 0；round2 遗留 R2-1/R2-2/R2-3 全部已修复并复核在位；fix9/10 六处插入全部在位）
- 观察项（非缺陷）：3 项（§7：Q150 键差为已知信息项；整题跨栏为既有版式；KIT 文档滞后 3 处）
- 携带 TO-FILL（非缺陷，预期占位）：7 处（§5）

---

## 1. 三产物 SHA（实测，与 slim #5 / KIT 一致）

| 产物 | SHA-256 | 大小 | 预期来源 | 一致 |
|---|---|---|---|---|
| print `La-Lucerna-VOL7-it-pt.pdf` | `c588b0d976d4df653ef7933d0e37a15980584ba74feaf0f399c19ef213b5b97e` | 963,821 B | slim #5 WORK-LOG §5 / KIT 交付物 | ✅ |
| web `La-Lucerna-VOL7-it-pt-web.pdf` | `40d60e65098af8053d19c9e7de77f5e551367cf74b69c24a50a74c38178c1135` | 925,685 B | slim #5 WORK-LOG §5 / KIT 交付物 | ✅ |
| text `2026-w50-it-pt.text.md` | `951e1820fdedb16bf8542d655ce52cfea53cbbd88a70a3970141925286bfd375` | 45,195 B / 1,323 行 | KIT 交付物（瘦身前逐字节未变） | ✅ |

- assets 总计 2,793,996 B（jpg 2,790,110 B；瘦身前 5,659,668 B，−50.7%）。
- 插仓 commit 实测：按 10:26 既定口径（production-allowed + web + text + md/index.json，index.json 按 5,000 B 估）= **3,986,802 B ≤ 5,000,000 B**，余量约 1.0 MB；slim 日志口径（index.json 按实测约 1,123 B）= 3,982,925 B。两种口径均过门。

## 2. 瘦身验证（瘦身只改图片，不改内容）

Runner：`scratch-it-pt-ko-it-round3-1/verify-round3-1.py`（RC=0），输出 `verify-r4-r3.json` / `verify-r4-r3.log`。

- 文字层：pdftotext `-layout` 整文件 md5 print = web = `845660686df01e83c4077255571a65dc`（与 slim 声称一致）；逐页 md5 8/8 print==web，且 8/8 等于瘦身前存档 `before/print-pages.md5`。
- 150 dpi 渲染差（vs slim `before/render-print`）：图外均值 p1–p6、p8 为 0.000000，p7 为 5.49e-07（可忽略）；图内均值 p1 0.0048、p2 0.0448（最高，mercatino 水彩画）、p3 0.0153、p4 0.0214、p5 0.0178、p7 0.0094、p8 0.0080；p6 精确 0.0（无图）。与 slim `verify-slim.json` 数值一致。
- SVG：8 张 SHA 全部与 KIT 瘦身清单一致（p1 `189afe9a…` … p8 `ad79077a…`）；仅 p6 与瘦身前逐字节相同（无图），其余 7 张因内嵌图重压而变——属预期。
- 内容抽查（print 文字层）：`è 6ª con 9,214` ×1；`7ª` 0；`18.20` ×3；`17.30` 0；R2-2 修复句 `seis finalistas, um lugar` 在位、旧串 `sei finalisti, un posto` 0；Q45 键 `Santa Lucia è domenica 13 dicembre` 在位；Q134 键 `Il sorteggio è a Belfast` 在位；SOP/KIT/VOL.6 泄露 0。

## 3. 门禁独立重跑（全部 PASS）

Runner：`scratch-it-pt-ko-it-round3-1/run-gates-it-pt-r4.py pt` + `run-pdf-gates-it-pt-r4.py pt`（改编自 round3 runner，仅改 scratch 路径），日志 `gates-it-pt-r4.log` / `pdf-gates-it-pt-r4-pt.log`，结果 `gates-pt.json` / `pdf-gates-pt.json`。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（8/8 逐字节相同） |
| freeze_diff_core | PASS（rc=0；CJK +36，全为 U+3000；Latin +297；core-fix 串 `17.30`/`7ª`/`18.20`/`6ª` 两侧均为 0） |
| p8_extract | PASS（150/150） |
| p8_compare_core | PASS（CLEAN，missing=[]，extra=[]，keydiff=[150]，见 §7） |
| occlusion | PASS（selftest OK，6 类植入全部触发；flags=0） |
| boxtitle | PASS（24 标题，209 正文行，0 DEFECT） |
| spill | PASS（29 框，63 候选，63 OBSERVE，0 SPILL） |
| sweep | PASS（0 flags） |
| adjudicate | PASS |
| print/web 文字层（pdftotext） | PASS（各 45,970 B，逐字节相同） |
| print/web 文字层（PyMuPDF 逐页） | PASS（8/8 页相同） |
| p8_fontsize | PASS（P8 最小字号 9.75 pt，print/web 一致） |

注：`run-pdf-gates-it-pt-r4.py` 无参数时默认跑 ja/ko/ru/zh-cn/zh-tw，本轮第一次无参运行白跑了一遍他版（只读，无害），随后显式跑了 pt。

## 4. round2 遗留裁决（全部清零）

round2（2026-12-02，未定稿）三项：

| 项 | 内容 | 本轮复核 |
|---|---|---|
| R2-1 | P5 E TU? 句被过度翻译（意语问句被写成葡语） | ✅ 修复在位。print 文字层（栏内换行）：“E tu? Quale giovane cantante ti piace / di più? Escreve duas frases em / italiano.”；P5 卡面 E TU? 框同文 ✅ |
| R2-2 | P1 IN BREVE SANREMO 残留未译片段 `sei finalisti, un posto` | ✅ 修复在位。print 文字层 `seis finalistas, um lugar` ×1，旧串 0；P1 卡面 IN BREVE 栏同文 ✅ |
| R2-3 | P6 UEFA 排名 `7ª`→`6ª`（重大事实错） | ✅ 修复在位。print 文字层 `è 6ª con 9,214` ×1，`7ª` 0；P6 卡面 UEFA 框 “Nel ranking stagionale l'Italia è 6ª con 9,214 punti.” ✅（round3 已按 UEFA 官方 EPS 表核实：意大利 9,214 分第 6） |

## 5. fix9/10 六处插入核查（sync-B，2026-12-05 10:12–10:21）

text.md（与 round3 核实版逐字节相同）中六串全部在位；print 文字层中六串均在位（栏内换行导致朴素子串匹配会漏，需按栏读）：

| 插入 | print 文字层 |
|---|---|
| P2 presepe 句 “In molte piazze c'è anche il presepe, con le statuine e le luci.” | ✅（P2 栏内换行；P2 卡面同文） |
| Q18 词干 `(andare)`（键 `andiamo` 不变） | ✅ “Noi ___ (andare) al mercatino di Bolzano.”；P2 卡面 Q18 同文 |
| P4 “Sassuolo–Napoli 0–0 — due pareggi senza gol.” | ✅（P4 栏内换行；P4 卡面同文） |
| P4 “La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.” | ✅（P4 栏内换行；P4 卡面同文） |
| P4 “Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028” | ✅（P4 栏内换行；P4 卡面同文） |
| P6 copertura 句 “Ogni misura deve avere la sua copertura” | ✅；P6 卡面同文 |

## 6. 150 题重推与日期

- text.md 答案区：附录标题为 `RISPOSTE　RESPOSTAS`（非 `## Answers`，故旧解析脚本报 0）；从该标题起解析，**150 个不同题号，missing []，extra []** ✅。
- p8_compare CLEAN（§3），仅 keydiff=[150]（Q150 为自由写作题，键为 `✓`，it-ja 同类先例，见 §7）。
- Q150 模范文本 91 词（text.md 标注 80–100 词；round3 已逐词数过 91，text.md 逐字节未变，沿用）。
- 日期/星期：text.md 逐字节未变，round3（2026-12-05）已用 `date -d`（Europe/Rome）全量核实，沿用；本轮抽查 P1 日历（7–13 日）与 P8 答案区日期键（Q45 13 日星期日、Q131 11 日星期五等）一致，无矛盾。
- TO-FILL：print 文字层计 7 处，均为预期占位（P1 IL GIRONE 框 ×2、P3 Torino Film Festival 优胜者、P4 15ª 轮次结果 ×2、P5 23 Big 填入、P6 框内 1 处），与 round3 一致；无 TODO/FIXME。

## 7. 卡面目检（8/8，无溢出、无错位、无劣化）

cards/（2026-12-05 17:17–17:18，1950×2700）逐张全尺寸目检：

- P1：头版干净；IN BREVE 三项在位（SCALA 18h、SANREMO `seis finalistas, um lugar`、MANOVRA 12-09）；球场老照片清晰；页脚 Página 1 de 8。
- P2：presepe 句 + Q18 `(andare)` 在位；18.20 三处一致；Zajicek mercatino 水彩画清晰，无压块（瘦身后图内渲染差最高的一页，目检无劣化）。
- P3：Verdi 肖像清晰；Q46 整题居第 4 栏顶（既有整题跨栏）；TO-FILL 在位；页脚无误。
- P4：三处 fix9 插入句全部可见；Nazionale 老队照清晰；classifica + 15ª 赛程表干净；Q58–59 整题跨栏。
- P5：E TU? 框为意语问句 + 葡语说明（R2-1 修复可见）；Mina 照片清晰；Q82 整题跨栏。
- P6：copertura 句 + UEFA 框 `6ª con 9,214` 在位；柱状图数值与 classifica 一致；无图，SVG 未变。
- P7：Manzoni 肖像清晰；ERRORI TIPICI 四项、FRASI 八句、LA PROSSIMA SETTIMANA 框完整；无溢出。
- P8：113–150 题 + RISPOSTE 1–150 全附录 + Q150 模范文本 + Vermeer 图清晰；Q45/Q134 键在附录中可见；页脚 Página 8 de 8。

瘦身图面结论：7 张有图页逐张目检，瘦身后图片在印刷尺寸下均清晰，无可见压块/糊化；p2 mercatino 为水彩画，本身笔触柔和，非压缩缺陷。

## 8. 观察项（非缺陷，不阻塞定稿）

1. **Q150 keydiff**：p8_compare keydiff=[150]，因 Q150 为自由写作题、键为 `✓`，属已知信息项（it-ja 同类先例；round3 同裁决）。
2. **整题跨栏**：Q46、Q58–59、Q82 等整题出现在相邻栏顶，为既有版式（非溢出、非错位；boxtitle/spill 门禁均 PASS）。
3. **KIT 文档滞后**（产品无问题，协调员入仓前刷新 KIT 即可，无需重渲染/重校对）：
   - KIT “附注”仍写“本版未定稿：……round2 待派”——round3（10:40）已定稿，本轮 round4 再次定稿，该行已过期两轮。
   - KIT “门禁结果”节仍引 fix1b 时期数值（文字层 45,580 B），与瘦身后实测 45,970 B 不符；“交付物”与“瘦身记录”节为最新值。
   - 先例：round3 在同一滞后状态下给出定稿；SOP 定稿标准为“独立整轮校对零发现 + 几何遮挡零旗标”，KIT 刷新不属于产品门禁。

## 9. 携带项

- 7 处 TO-FILL 按既定填入轮处理（填入后须再校对一轮；与 round3 携带项相同）。
