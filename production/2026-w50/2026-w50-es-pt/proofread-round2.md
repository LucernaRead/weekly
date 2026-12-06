# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 葡萄牙语读者版（2026-W50）· 同步后重校（第 2 轮）

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-pt/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-pt.pdf`、web PDF `La-Lucerna-VOL7-es-pt-web.pdf`、8 页 SVG `svg/`、文本导出 `2026-w50-es-pt.text.md`、`ABSTRACT.txt`、`WEEKLY-KIT.md`（§9/§10）
- **校对员**：独立校对员（同步后重校，与同步员、构建者无关；本轮只认渲染成品与源码现状；SYNC-LOG、KIT、前轮报告仅作问题清单参考，全部结论逐项重做）
- **校对日期**：2026-12-05（UTC）
- **依据**：SOP 全文（本地版）；核心 fix2（`core-es/FIX2-LOG.md`，2026-12-05 04:18 UTC）+ fix4（`core-es/FIX4-LOG.md`，2026-12-05 11:25 UTC）；核心 round6 定稿产物（print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`，本轮实测核心三产物 SHA 逐一一致）；sync-B `SYNC-LOG.md`；本版 FIX2-LOG.md（本版自己的 fix2，非核心同步）、proofread-round4.md（0 问题定稿）
- **结论：定稿（填数前）。本轮完整全量校对发现 0 个缺陷。** 核心 fix2+fix4 的 6 项同步改动逐项在位、旧串 0 残留；三产物 SHA 与 KIT §9 逐一一致；全部机械门禁独立复跑全绿；38 题抽查重推全部正确；8 版逐版目检无缺陷。22 处 TO-FILL 仍为待填数占位（填数轮处理），不阻塞本轮定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-b-round2/`（门禁脚本 `run_gates_round2.py`、门禁日志 `gates-round2.log`、JSON `gates-{nat}.json`、栏头扫查 `sweep-round2.log`、题表 `questions-full.txt`、卡面 QC 图 `qc/`）
- **文件名说明**：本版原有的同步前第 2 轮报告（2026-12-01）已原样改名为 `proofread-round2-pre-sync.md`（SHA `a2d82a43…`，改名前后逐字节核对一致），本文件为同步后重校的新第 2 轮报告。

---

## 一、三产物 SHA 与 KIT §9 核对（本轮实测，与 SYNC-LOG §5 一致）

| 产物 | 字节 | SHA-256 | 与 KIT §9 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-es-pt.pdf` | 2,095,686 | `4b7425e6ce79f4921cdb9882a2aebe1212667b98fa715ae6796a389b04870fb9` | 一致 |
| web PDF `La-Lucerna-VOL7-es-pt-web.pdf` | 400,826 | `9fd3e45705e312320a4839e9b7abaf6b796d8966295f26733d126b00a52c33b1` | 一致 |
| `.text.md`（1,947 行） | 47,595 | `fb19b328bff91b1688ca408feec19c7cfde52b94cf5fd091436cbd38a3edc5ad` | 一致 |

SVG 哈希（8 页，与 KIT §9 逐一一致）：P1 `42092ee3c330fbf9`、P2 `e5a92e8c0179c820`、P3 `3fa049146f2966ad`、P4 `3d577a2b62078b69`、P5 `57d9bd4eeebabcdd`、P6 `f2ec04ffc7412adc`、P7 `2c1c24e88517c0bf`、P8 `4ab88af8e1686362`。与改前快照比对，变化仅 P1/P2/P3/P8（BREVES / N1 / D3·D4·图注 / Q41，预期内）；其余 4 页逐字节未变。

## 二、同步改动逐项核对（源码 + SVG + `.text.md` + print/web 文字层，四层）

核心 fix2+fix4 共 6 项，逐项核验如下（旧串 7 处在源码与四层中均为 0 命中；新串 6 处在源码与四层中各 1 处）：

| # | 项 | 核验结果 |
|---|---|---|
| 1 | D3（`content34.py:25`）：`de Paz Vega` → `de Laura Alvea y José F. Ortuño` | ✓ 新串两半（`de Laura Alvea y` / `José F. Ortuño`）四层各 1 处；旧串 `de Paz Vega` 四层 0 命中。P3 卡面目检：新导演名完整在位 |
| 2 | BREVES（`content12.py:148`）：LA RAE 简讯 → `El jueves 10, nuevo director. (Página 3)` | ✓ 四层各 1 处；旧串 `¿renueva Muñoz Machado? (Página 3)` 0 命中。PyMuPDF 实测该行 span 下缘 1708.9pt ＜ 框底 1717.5pt，单行在框内；P1 卡面目检单行完整 |
| 3 | N1（`content12.py:186`）：框题 → `EL PUENTE`，gloss `Quem folga onde` 原样保留 | ✓ gloss 四层各 1 处；旧串 `COMUNIDAD A COMUNIDAD` 0 命中。P2 卡面目检：框题完整进框（改前 +102.5px 缺陷已清零，见 §三） |
| 4 | D4-1（`content34.py:23`）：P3 RAE 段重写（12-01 撤选、12-03 首轮无人过半、12-10 两人第二轮） | ✓ 与核心 `content34.py:23` 逐字节相同（`diff` 无差异）；新串 `no se presenta a la reelección`、`segunda votación entre Inés` 四层各 1 处；旧串 `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、`dos tercios` 0 命中。日期/星期已用 `date`（Europe/Madrid）重验：12-01 周二、12-03 周四、12-10 周四，全部正确 |
| 5 | D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决；注释译为 `Em 10 de dezembro, a segunda volta decide o novo diretor entre Fernández-Ordóñez e Cebrián` | ✓ 源码键为 B；P8 印 `41. B` 四层各 1 处；注释在 print/web 文字层各 1 处、P8 SVG 文本提取 1 处（见 §七 O2 关于 `.text.md` 换行交错的说明）；题干 `la dirección se decide entre` 四层各 1 处。P3 卡面目检：Q41 三选项完整印出；P8 卡面目检：答案行两行完整在位、无溢出 |
| 6 | P3 图注（`content34.py:34`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)` | ✓ PyMuPDF 实测图注首行右缘 1346.4pt ≤ 栏右缘 1396.5pt；P3 卡面目检图注完整在栏内 |

未动项复核：Q31（`La RAE vota a su director el jueves 3`，Verdadero）、Q45 组句、Q42（《Trinidad》上映日，键 B = viernes 4，12-04 为周五已验）、Q75（`75. jugar`，`jugando` 四层 + 源码均为 0 命中）均未动且正确。

## 三、机械门禁复跑结果（本轮独立复跑，非轻信 SYNC-LOG 输出）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（对照 fix4 核心 SVG） | rc=0；新增拉丁串 446 条均为读者语译文（预期口径，与同步门禁一致）；CJK 增量 7 字符（含全角空格，预期） |
| `p8.py extract` | 150/150 |
| `p8.py compare`（对照 fix4 核心 P8） | **CLEAN**，missing=[]、extra=[]、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异；见 §五） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | rc=0；31 titles、268 body lines、**0 DEFECT、0 OBSERVE、0 marginal**（改前 N1 +102.5px 缺陷已清零） |
| `spill_sweep.py` | rc=0；**0 SPILL** |
| 栏头出框扫查（`sweep_text_overflow`，right>1890 或 y>2690） | **0 flags** |
| print/web 文字层逐页比对 | 逐页相同（8/8 页）；`pdftotext` 均为 48,658 字节、`cmp` 相等 |
| P8 答案区最小字号 | 10.125pt（keys 区与整页最小同值，≥ SOP §1.1 下限 9.75pt） |
| TO-FILL | SVG=22、`.text.md`=22、print 文字层=22、web 文字层=22（预期 22 处） |

## 四、8 版逐版目检（`cards/*.png`，整版逐张看过）

- **P1**：干净。BREVES LA RAE 新行单行在框内；QUIZ 四题完整；TO-FILL 占位（EL RESULTADO 框）为预期填数占位。
- **P2**：干净。N1 框题 `EL PUENTE　Quem folga onde` 完整进框；Q11–28 无截断。
- **P3**：干净。Teatro Real 1853 年照片 + 署名正确；D3 新导演名、RAE 新段、Q41 题干均完整；图注在栏内。
- **P4**：干净。J16 赛程表对齐；Q47–64 无截断。
- **P5**：干净。TIKTOK EN CIFRAS 框完整；Q75 题干及桥接提示可见。
- **P6**：干净。350 席条形图（176/174）、1/4/24 天条形图对齐；时间线框正确。
- **P7**：干净。ERRORES TÍPICOS 框标题完整；8 句金句与所标页码无误；读者来信完整。
- **P8**：干净。150 题答案全部印出；`41. B` 两行完整在位；`75. jugar — deixar de + infinitivo` 在位；作文范文 99 词；白天鹅羽毛笔图片 + 署名正确。

## 五、P8 键抽查重推（38 题，逐题重推，非机械比对）

抽查覆盖全部 8 页与 A2/B1/B2 三级，含全部同步相关题。重推方法：读题干 + 西班牙语正文（`.text.md` / 源码段落）独立推导，再与 P8 提取键比对。**38/38 正确，0 问题。**

| 题 | 重推结论 |
|---|---|
| Q1、Q7（escrutinio general 4–7 de diciembre） | 键 7 / C。P6 正文「4–7 de diciembre」在位 ✓ |
| Q5（Congreso 350 diputados）、Q83（mayoría absoluta 176）、Q90（escaños 按省分配，D'Hondt） | 键 350 / B / A ✓ |
| Q11（Madrid lunes 7 festivo）、Q16（he votado）、Q21（lunes 7 九个自治区 + Melilla）、Q25（match_set：el puente→c） | 键 7 / he votado / B / c ✓ |
| Q29（tercera vela domingo 13，Verdadero；12-13 为周日已验）、Q31（RAE jueves 3，Verdadero；12-03 确有投票）、Q34（vela）、Q39（El Gordo 在 Teatro Real，B） | 键 Verdadero / Verdadero / vela / B ✓ |
| **Q41（新题，键 B）** | 题干三选项中 A 含已撤选的 Muñoz Machado（错）、C 含 12-13 就座的 Grijelmo（错）、B 为 P3 新段末句原话（Fernández-Ordóñez y Cebrián）✓ |
| **Q42（«Trinidad» viernes 4，B）** | 12-04 为周五（已验），上映日正确 ✓ |
| Q43、Q45（组句） | 词序正确，键与 P8 一致 ✓ |
| Q47（jornada 16：11–14，A）、Q52（match_set：la jornada→b）、Q57（muchísimos）、Q60/Q64（ha sumado / ha terminado） | 键 A / b / muchísimos / 正确变形 ✓ |
| Q70（emisora）、**Q75（jugar；dejar de + 不定式）**、Q79（#gta6 nº 1，Verdadero）、Q97（escrutinio） | 键 emisora / jugar / Verdadero / escrutinio ✓ |
| Q104（ver 的过去分词 visto，B）、Q110（Collins 选 mogging，11 月 3 日）、Q115（Copa 第二轮 12 月 1 日开始，A）、Q120（GTA VI 11 月 19 日发售，A）、Q125（El Gordo martes 22，B）、Q130（Diego lunes 7 hace puente，B） | 全部正确 ✓ |
| **Q137/Q138（翻译题，keydiff 预期对）** | pt 键 `Terça-feira é a festa da Imaculada.` / `Na segunda-feira fazemos ponte em Madrid.`，译文正确 ✓（其余三版各语译文亦在本轮核对，见 WORK-LOG；四版 Q139/Q140 键与核心一致） |
| Q140（Cada escaño tiene que contar.）、Q141（match_set：el escrutinio→b）、Q145（un décimo，A）、Q149（cierra，A） | 全部正确 ✓ |

另：150 题完整比对（`p8.py compare`）已在 §三通过；抽查 38 题未发现任何与提取键不符之处。

## 六、TO-FILL 与填数状态

22 处 TO-FILL 在 SVG / `.text.md` / print / web 四处均为 22，位置与改前一致（P1 EL RESULTADO 框、P4 赛程结果、P6 EL RESULTADO 框等），均为待填数占位。计票未稳（正式计票 12-04–07 进行中，见核心 FIX4-LOG §1），本轮不填数；填数后按 SOP §8 须再做完整一轮全量校对。

## 七、观察项（非缺陷，不阻塞定稿）

- **O1 — `registry.json` 为同步前旧版（Q41 仍为键 C + 旧注）。** 该文件 mtime 为 2026-12-01（fan-out 建版时由 `dump_reg.py` 生成），同步重渲染未更新它（重生成须重跑全部 content 文件，属禁跑操作）。它不在 KIT §9 最终文件清单内、不随版入仓（已入仓版只含 .md/.pdf/.text.md；核心 core-es 与 A 组四版均无此文件），亦不影响任何读者面产物（P8 印 B 已四层核实）。仅作记录：勿以它为准查 Q41；建议协调员决定是否在下次全量重渲染时重生成或删除。
- **O2 — Q41 注释在 `.text.md` 导出中被换行拆散。** 新注较长，在 P8 答案栏占 2 行；`.text.md` 导出按栏交错输出，前半在 `41. B` 行、后半落在 Q114 行之后（pt/nl/ru 三版同此导出形态；ja 版注短，单行完整）。print/web 文字层中注释为连续 1 处、P8 卡面两行完整在位，故为导出顺序形态，非内容错误。

## 八、结论

**定稿（填数前）。本轮发现 0 个缺陷。** 同步干净：6 项改动全部在位、7 处旧串 0 残留、N1 gloss 原样保留且框题已进框；三产物 SHA 与 KIT §9 一致；门禁全绿；抽查 38 键全对；8 版目检干净。后续：填数轮填 22 处后按 SOP §8 再做完整一轮全量校对。
