# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 荷兰语读者版（2026-W50）· 同步后重校（第 2 轮）

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-nl/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-nl.pdf`、web PDF `La-Lucerna-VOL7-es-nl-web.pdf`、8 页 SVG `svg/`、文本导出 `2026-w50-es-nl.text.md`、`ABSTRACT.txt`、`WEEKLY-KIT.md`（§9/§10）
- **校对员**：独立校对员（同步后重校，与同步员、构建者无关；本轮只认渲染成品与源码现状；SYNC-LOG、KIT、前轮报告仅作问题清单参考，全部结论逐项重做）
- **校对日期**：2026-12-05（UTC）
- **依据**：SOP 全文（本地版）；核心 fix2（`core-es/FIX2-LOG.md`，2026-12-05 04:18 UTC）+ fix4（`core-es/FIX4-LOG.md`，2026-12-05 11:25 UTC）；核心 round6 定稿产物（print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`，本轮实测核心三产物 SHA 逐一一致）；sync-B `SYNC-LOG.md`；本版 FIX1-LOG.md（本版自己的 fix1，非核心同步）、proofread-round4.md（0 新问题定稿）
- **结论：定稿（填数前）。本轮完整全量校对发现 0 个缺陷。** 核心 fix2+fix4 的 6 项同步改动逐项在位、旧串 0 残留；三产物 SHA 与 KIT §9 逐一一致；全部机械门禁独立复跑全绿；38 题抽查重推全部正确；8 版逐版目检无缺陷。22 处 TO-FILL 仍为待填数占位（填数轮处理），不阻塞本轮定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-b-round2/`（门禁脚本 `run_gates_round2.py`、门禁日志 `gates-round2.log`、JSON `gates-{nat}.json`、栏头扫查 `sweep-round2.log`、题表 `questions-full.txt`、卡面 QC 图 `qc/`）
- **文件名说明**：本版原有的同步前第 2 轮报告（2026-12-01）已原样改名为 `proofread-round2-pre-sync.md`（SHA `e6a3f0bd…`，改名前后逐字节核对一致），本文件为同步后重校的新第 2 轮报告。

---

## 一、三产物 SHA 与 KIT §9 核对（本轮实测，与 SYNC-LOG §5 一致）

| 产物 | 字节 | SHA-256 | 与 KIT §9 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-es-nl.pdf` | 2,096,155 | `cfbe1ca33ed9ab851bc1c5866711c071a4178db81990073590f3d6f21f5ef9b4` | 一致 |
| web PDF `La-Lucerna-VOL7-es-nl-web.pdf` | 401,266 | `9caf44e8e4f82a686c65d8608f6ec2ae6df626e579ae608af9c344a160e8b442` | 一致 |
| `.text.md`（1,948 行） | 47,757 | `8d92969a3dc6581c1b44b968da995d7bd5c12251538a41057d6366c017d7b500` | 一致 |

SVG 哈希（8 页，与 KIT §9 逐一一致）：P1 `e066bab999de25f7`、P2 `27c81f43516cc2a2`、P3 `c1cd1b3536b11035`、P4 `ccf70680480a8fbe`、P5 `c06268118847fe9b`、P6 `e44c6c67ff30c62c`、P7 `355f1a40d99720c8`、P8 `48901a0d44bc3f25`。与改前快照比对，变化仅 P1/P2/P3/P8（BREVES / N1 / D3·D4·图注 / Q41，预期内）；其余 4 页逐字节未变。

## 二、同步改动逐项核对（源码 + SVG + `.text.md` + print/web 文字层，四层）

| # | 项 | 核验结果 |
|---|---|---|
| 1 | D3（`content34.py:25`）：`de Paz Vega` → `de Laura Alvea y José F. Ortuño` | ✓ 新串两半四层各 1 处；旧串 `de Paz Vega` 四层 0 命中。P3 卡面目检：新导演名完整在位 |
| 2 | BREVES（`content12.py:148`）：LA RAE 简讯 → `El jueves 10, nuevo director. (Página 3)` | ✓ 四层各 1 处；旧串 `¿renueva Muñoz Machado? (Página 3)` 0 命中。PyMuPDF 实测该行 span 下缘 1708.9pt ＜ 框底 1717.5pt，单行在框内；P1 卡面目检单行完整 |
| 3 | N1（`content12.py:186`）：框题 → `EL PUENTE`，gloss 保义缩短 `Wie is er vrij en waar` → `Wie is vrij en waar`（去填充词 `er`，义不变） | ✓ 新 gloss 四层各 1 处；旧 gloss `Wie is er vrij en waar` 四层 0 命中；旧串 `COMUNIDAD A COMUNIDAD` 0 命中。P2 卡面目检：框题完整进框（改前 +102.5px 缺陷已清零，见 §三） |
| 4 | D4-1（`content34.py:23`）：P3 RAE 段重写（12-01 撤选、12-03 首轮无人过半、12-10 两人第二轮） | ✓ 与核心 `content34.py:23` 逐字节相同（`diff` 无差异）；新串 `no se presenta a la reelección`、`segunda votación entre Inés` 四层各 1 处；旧串 `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、`dos tercios` 0 命中。日期/星期已用 `date`（Europe/Madrid）重验：12-01 周二、12-03 周四、12-10 周四，全部正确 |
| 5 | D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决；注释译为 `Op 10 december beslist de tweede ronde tussen Fernández-Ordóñez en Cebrián over de nieuwe directeur` | ✓ 源码键为 B；P8 印 `41. B` 四层各 1 处；注释在 print/web 文字层各 1 处、P8 SVG 文本提取 1 处（见 §七 O2）；题干 `la dirección se decide entre` 四层各 1 处。P3 卡面目检：Q41 三选项完整印出；P8 卡面目检：答案行两行完整在位、无溢出 |
| 6 | P3 图注（`content34.py:34`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)` | ✓ PyMuPDF 实测图注首行右缘 1346.4pt ≤ 栏右缘 1396.5pt；P3 卡面目检图注完整在栏内 |

未动项复核：Q31（Verdadero）、Q45 组句、Q42（键 B = viernes 4）、Q75（`75. jugar`，`jugando` 四层 + 源码均为 0 命中）均未动且正确。第 3 轮缺陷 D1/D2（P1 两框题荷兰语译文出框，本版 fix1 已修）本轮重验：`boxtitle_check.py` 0 DEFECT，卡面目检两处标题均收进框内，无复发。

## 三、机械门禁复跑结果（本轮独立复跑，非轻信 SYNC-LOG 输出）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（对照 fix4 核心 SVG） | rc=0；新增拉丁串 448 条均为读者语译文（预期口径）；CJK 增量 8 字符（含全角空格，预期） |
| `p8.py extract` | 150/150 |
| `p8.py compare`（对照 fix4 核心 P8） | **CLEAN**，missing=[]、extra=[]、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异；见 §五） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | rc=0；28 titles、271 body lines、**0 DEFECT、0 OBSERVE、0 marginal**（改前 N1 +102.5px 缺陷已清零） |
| `spill_sweep.py` | rc=0；**0 SPILL** |
| 栏头出框扫查（`sweep_text_overflow`，right>1890 或 y>2690） | **0 flags** |
| print/web 文字层逐页比对 | 逐页相同（8/8 页）；`pdftotext` 均为 48,824 字节、`cmp` 相等 |
| P8 答案区最小字号 | 10.125pt（keys 区与整页最小同值，≥ SOP §1.1 下限 9.75pt） |
| TO-FILL | SVG=22、`.text.md`=22、print 文字层=22、web 文字层=22（预期 22 处） |

## 四、8 版逐版目检（`cards/*.png`，整版逐张看过）

- **P1**：干净。BREVES LA RAE 新行单行在框内；QUIZ 四题完整；TO-FILL 占位为预期填数占位。
- **P2**：干净。N1 框题 `EL PUENTE　Wie is vrij en waar` 完整进框；Q11–28 无截断。
- **P3**：干净。Teatro Real 1853 年照片 + 署名正确；D3 新导演名、RAE 新段、Q41 题干均完整；图注在栏内。
- **P4**：干净。J16 赛程表对齐；Q47–64 无截断。
- **P5**：干净。TIKTOK EN CIFRAS 框完整；Q75 题干及桥接提示可见。
- **P6**：干净。350 席条形图（176/174）、1/4/24 天条形图对齐；时间线框正确。
- **P7**：干净。ERRORES TÍPICOS 框标题完整；8 句金句与所标页码无误；读者来信完整。
- **P8**：干净。150 题答案全部印出；`41. B` 两行完整在位；`75. jugar — dejar de + infinitief` 在位；作文范文 99 词；白天鹅羽毛笔图片 + 署名正确。

## 五、P8 键抽查重推（38 题，逐题重推，非机械比对）

抽查覆盖全部 8 页与 A2/B1/B2 三级，含全部同步相关题。重推方法：读题干 + 西班牙语正文独立推导，再与 P8 提取键比对（键除 Q137/Q138 外与 pt 版逐一相同，已交叉核对）。**38/38 正确，0 问题。**

抽查清单与结论（题干与推导见 pt 版报告 §五，本版逐题同法重推，键一致）：Q1、Q5、Q7、Q11、Q16、Q21、Q25、Q29、**Q31**、Q34、Q39、**Q41（新题，键 B）**、**Q42（键 B）**、Q43、Q45、Q47、Q52、Q57、Q60、Q64、Q70、**Q75（jugar）**、Q79、Q83、Q90、Q97、Q104、Q110、Q115、Q120、Q125、Q130、**Q137/Q138**、Q140、Q141、Q145、Q149。

- **Q137/Q138（翻译题，keydiff 预期对）**：nl 键 `Dinsdag is het feest van de Onbevlekte Ontvangenis.` / `Op maandag hebben we een brugdag in Madrid.`，译文正确（“hacemos puente”→“een brugdag hebben”为地道荷兰语译法）✓
- **Q41**：A 含已撤选的 Muñoz Machado（错）、C 含 12-13 就座的 Grijelmo（错）、B 为 P3 新段末句原话 ✓
- 另：150 题完整比对（`p8.py compare`）已在 §三通过；抽查 38 题未发现任何与提取键不符之处。

## 六、TO-FILL 与填数状态

22 处 TO-FILL 在 SVG / `.text.md` / print / web 四处均为 22，位置与改前一致，均为待填数占位。计票未稳（正式计票 12-04–07 进行中，见核心 FIX4-LOG §1），本轮不填数；填数后按 SOP §8 须再做完整一轮全量校对。

## 七、观察项（非缺陷，不阻塞定稿）

- **O1 — `registry.json` 为同步前旧版（Q41 仍为键 C + 旧注）。** 该文件 mtime 为 2026-12-01（fan-out 建版时由 `dump_reg.py` 生成），同步重渲染未更新它（重生成须重跑全部 content 文件，属禁跑操作）。它不在 KIT §9 最终文件清单内、不随版入仓（已入仓版只含 .md/.pdf/.text.md；核心 core-es 与 A 组四版均无此文件），亦不影响任何读者面产物（P8 印 B 已四层核实）。仅作记录：勿以它为准查 Q41；建议协调员决定是否在下次全量重渲染时重生成或删除。
- **O2 — Q41 注释在 `.text.md` 导出中被换行拆散。** 新注较长，在 P8 答案栏占 2 行；`.text.md` 导出按栏交错输出，前半在 `41. B` 行、后半落在 Q114 行之后（pt/nl/ru 三版同此导出形态；ja 版注短，单行完整）。print/web 文字层中注释为连续 1 处、P8 卡面两行完整在位，故为导出顺序形态，非内容错误。

## 八、结论

**定稿（填数前）。本轮发现 0 个缺陷。** 同步干净：6 项改动全部在位、7 处旧串 0 残留、N1 gloss 保义缩短后框题已进框、旧 gloss 0 残留；三产物 SHA 与 KIT §9 一致；门禁全绿；抽查 38 键全对；8 版目检干净。后续：填数轮填 22 处后按 SOP §8 再做完整一轮全量校对。
