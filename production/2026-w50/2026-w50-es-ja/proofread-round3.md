# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 日语读者版（2026-W50）· FIX1 后重校（第 3 轮）

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-ja/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-ja.pdf`、web PDF `La-Lucerna-VOL7-es-ja-web.pdf`、8 页 SVG `svg/`、文本导出 `2026-w50-es-ja.text.md`、`ABSTRACT.txt`、`WEEKLY-KIT.md`（§9/§10/§11）
- **校对员**：独立校对员（FIX1 后重校，与修者、同步员、构建者无关；本轮只认渲染成品与源码现状；FIX1-LOG、KIT、前轮报告仅作问题清单参考，全部结论逐项重做）
- **校对日期**：2026-12-05（UTC）
- **依据**：SOP 全文（本地版）；核心 fix2（`core-es/FIX2-LOG.md`，2026-12-05 04:18 UTC）+ fix4（`core-es/FIX4-LOG.md`，2026-12-05 11:25 UTC）；核心 round6 定稿产物；sync-B `SYNC-LOG.md`；`FIX1-LOG.md`（2026-12-05 15:45–15:50 UTC）；proofread-round2.md（同步后重校，**未定稿**：D1/D2）
- **结论：定稿。本轮完整全量校对零问题。** round2 的 2 个缺陷（D1、D2）均已清零（`boxtitle_check.py` rc=0：0 DEFECT、0 OBSERVE、0 marginal；P5/P7 裁图目视确认末字收进框内、无新溢出/重叠）；FIX1 只改 2 行源码，西班牙语正文、日期、事实一字未动；三产物 SHA 与 KIT §9 逐一一致；同步 6 项改动全部在位、7 处旧串 0 残留；其余门禁全绿；38 题抽查重推全部正确。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ja-round3/`（门禁脚本 `run_gates_round3.py`、门禁日志 `gates-round3-phase1.log` / `gates-round3-phase2.log`、JSON `gates-round3-phase1.json` / `gates-round3-phase2.json`、`freeze-diff-round3.json`、`p8-extract-round3.json`、`p8-compare-round3.json`、`occlusion-round3.json`、栏头扫查 `spill-round3.log`、卡面 QC 图 `qc/`、D1/D2 放大裁图 `qc/ja-p5-d1-crop-round3.png`、`qc/ja-p7-d2-crop-round3.png`）
- **文件名说明**：本版原有的同步前第 3 轮报告（2026-12-01，未定稿：D1/D2/D3）已原样改名为 `proofread-round3-pre-sync.md`（SHA `fa2ca758…`，改名前后逐字节核对一致），本文件为 FIX1 后重校的新第 3 轮报告。

---

## 一、三产物 SHA 与 KIT §9 核对（本轮实测，与 FIX1-LOG §3 一致）

| 产物 | 字节 | SHA-256 | 与 KIT §9 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-es-ja.pdf` | 7,267,446 | `12f39326b52373bafd90f9645761f1441c63d2028527cdf4b52f6d196363e0a1` | 一致 |
| web PDF `La-Lucerna-VOL7-es-ja-web.pdf` | 865,224 | `3e49fd25b72f9beb9773ff042ab3961ea4d16fff95da422467ba7d3d40a14aa6` | 一致 |
| `.text.md`（1,930 行） | 49,343 | `5789f56b7ed313af8b9ef3758cd96dca48d0d9d1ac778ea144daae3e89d28531` | 一致 |
| `ABSTRACT.txt` | 264 | `b90956640241cefc916a65b2d7624da8d6dab5e563f42b31aaee0e1a6f7ede24` | 一致 |

SVG 哈希（8 页，与 KIT §9 逐一一致）：P1 `e2d68f5a9219a372`、P2 `254919d1c29805fb`、P3 `b4b416d12efd74c8`、P4 `599eaa9cb924fa63`、P5 `cd4bffa6e1ec3925`、P6 `d8097c0a2340c5a8`、P7 `a247199571cb0e38`、P8 `5ae8a5b2c6bafdf3`。与 round2 快照比对，变化仅 P5、P7（FIX1 两处，预期内）；其余 6 页逐字节未变。

## 二、缺陷清单（0 个）

本轮完整全量校对未发现任何缺陷。

### 已清缺陷（逐项复核，均清零）

- **round2 D1（P5「TIKTOK EN CIFRAS」框末行 `日）` 出框 +12.4px）**：已清。`boxtitle_check.py` 本轮 rc=0，P5 0 DEFECT；原卡全分辨率裁图 `qc/ja-p5-d1-crop-round3.png` 可见末行 `Wash」の初テンプレートは11月14日）` 末字 `）` 明确收进米色框内，框右缘留白清晰；P5 整版目检无新溢出/重叠。
- **round2 D2（P7「ERRORES TÍPICOS」标题末字 `い` 出框 +8.7px）**：已清。`boxtitle_check.py` 本轮 rc=0，P7 0 DEFECT；原卡全分辨率裁图 `qc/ja-p7-d2-crop-round3.png` 可见标题 `ERRORES TÍPICOS　よくある誤り` 末字 `り` 明确收进米色框内，框右缘留白清晰；P7 整版目检无新溢出/重叠。

## 三、FIX1 修法逐项核对（源码 + SVG + `.text.md` + print/web 文字层）

| # | 项 | 核验结果 |
|---|---|---|
| 1 | D1（`content56.py:28`）：`「GTA 6 Car Wash」の最初のテンプレートは11月14日` → `「GTA 6 Car Wash」の初テンプレートは11月14日`（省 2 字） | ✓ 源码旧串 0、新串 1；`.text.md` diff vs FIX1 前仅 2 行（905 行本处、1322 行 D2 处）；西班牙语正文 `14 — de noviembre, primera plantilla de «GTA 6 Car Wash»` 同行在位、一字未动；日期 11 月 14 日未动；文字层 `.text.md`/print/web 各 1 处（SVG 为 0，见 §七注记核实） |
| 2 | D2（`content7.py:85`）：`ERRORES TÍPICOS　よくある間違い` → `ERRORES TÍPICOS　よくある誤り`（省 1 字） | ✓ 源码旧串 0、新串 1；`.text.md` 第 1322 行在位；print 文字层第 1851 行（`pdftotext` 行号，见 §七）在位；SVG 含 `よくある誤り` 片段（见 §七）；西班牙语标题 `ERRORES TÍPICOS` 未动 |
| 3 | 字节差分吻合 | ✓ print/web 文字层 50,589 → 50,580（−9 字节 = D1 省 2 字 6 字节 + D2 省 1 字 3 字节）；`.text.md` 49,352 → 49,343（同 −9 字节）；行数 1,929 → 1,930（FIX1-LOG 记 1,930 行；`wc -l` 1,929 系末行无换行符所致，无增删） |

## 四、同步改动逐项核对（源码 + SVG + `.text.md` + print/web 文字层，四层）

| # | 项 | 核验结果 |
|---|---|---|
| 1 | D3（`content34.py:25`）：`de Paz Vega` → `de Laura Alvea y José F. Ortuño` | ✓ 新串两半四层各 1 处；旧串 `de Paz Vega` 四层 0 命中。P3 卡面目检：新导演名完整在位 |
| 2 | BREVES（`content12.py:148`）：LA RAE 简讯 → `El jueves 10, nuevo director. (Página 3)` | ✓ 四层各 1 处；旧串 `¿renueva Muñoz Machado? (Página 3)` 0 命中。PyMuPDF 实测该行 span 下缘 1708.9pt ＜ 框底 1717.5pt，单行在框内；P1 卡面目检单行完整 |
| 3 | N1（`content12.py:186`）：框题 → `EL PUENTE`，gloss `地域ごとの休み一覧` 原样保留 | ✓ gloss 四层各 1 处；旧串 `COMUNIDAD A COMUNIDAD` 0 命中。P2 卡面目检：框题完整进框 |
| 4 | D4-1（`content34.py:23`）：P3 RAE 段重写（12-01 撤选、12-03 首轮无人过半、12-10 两人第二轮） | ✓ 新串 `no se presenta a la reelección`、`segunda votación entre Inés` 四层各 1 处；旧串 `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、`dos tercios` 0 命中。日期/星期 round2 已用 `date`（Europe/Madrid）重验：12-01 周二、12-03 周四、12-10 周四，全部正确；本轮 P3 卡面目检新段完整 |
| 5 | D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决；注释 `12月10日の決選投票で新院長が決まる`（1 行） | ✓ 源码键为 B；P8 印 `41. B` 四层各 1 处（`.text.md` 第 1713 行单行连续）；注释在 print/web 文字层各 1 处、`.text.md` 单行连续；题干 `la dirección se decide entre` 四层各 1 处。P3 卡面目检：Q41 三选项完整印出；P8 卡面目检：答案行 1 行完整在位 |
| 6 | P3 图注（`content34.py:34`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)` | ✓ PyMuPDF 实测图注首行右缘 1346.4pt ≤ 栏右缘 1396.5pt；P3 卡面目检图注完整在栏内 |

未动项复核：Q31（Verdadero）、Q45 组句、Q42（键 B = viernes 4）、Q75（`75. jugar`，`.text.md` 第 1704 行；`jugando` 四层 + 源码均为 0 命中）均未动且正确。

## 五、机械门禁复跑结果（本轮独立复跑，非轻信 FIX1-LOG 输出）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（对照 fix4 核心 SVG） | rc=0；新增拉丁串 90 条（与 round2 相同）；CJK 增量 3,238 字符（round2 为 3,241，−3 = D1 省 2 字 + D2 省 1 字，吻合） |
| `p8.py extract` | 150/150 |
| `p8.py compare`（对照 fix4 核心 P8） | **CLEAN**，missing=[]、extra=[]、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异；见 §六） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | **rc=0；32 titles、375 body lines、0 DEFECT、0 OBSERVE、0 marginal**（D1 +12.4px → 0、D2 +8.7px → 0，无新项） |
| `spill_sweep.py` | rc=0；**0 SPILL**、104 OBSERVE（与 round2/FIX1 同数，均为工具已知邻框候选噪音） |
| 栏头出框扫查（`sweep_text_overflow`，right>1890 或 y>2690） | **0 flags** |
| print/web 文字层逐页比对 | 逐页相同（8/8 页）；`pdftotext` 均为 50,580 字节、`cmp` 相等 |
| P8 答案区最小字号 | 10.125pt（keys 区与整页最小同值，≥ SOP §1.1 下限 9.75pt） |
| TO-FILL | SVG=22、`.text.md`=22、print 文字层=22、web 文字层=22（预期 22 处；位置与 round2 一致，P1/P4/P6 的 SVG 逐字节未变） |

## 六、8 版逐版目检（`cards/*.png`，整版逐张看过）

- **P1**：干净。BREVES LA RAE 新行单行在框内；QUIZ 四题完整；TO-FILL 占位为预期填数占位。
- **P2**：干净。N1 框题 `EL PUENTE　地域ごとの休み一覧` 完整进框；Q11–28 无截断；匹配题左右栏对齐。
- **P3**：干净。Teatro Real 1853 年照片 + 署名正确；D3 新导演名、RAE 新段、Q41 题干均完整；图注在栏内。
- **P4**：干净。J16 赛程表对齐；Q47–64 无截断。
- **P5**：干净。**D1 已清**（见 §二）；其余干净：TIKTOK EN CIFRAS 框四条完整；Q75 题干及桥接提示可见。
- **P6**：干净。350 席条形图（176/174）、1/4/24 天条形图对齐；时间线框正确；TO-FILL 占位为预期填数占位。
- **P7**：干净。**D2 已清**（见 §二）；其余干净：ERRORES TÍPICOS 框四组正误句完整；8 句金句与所标页码无误；读者来信完整。
- **P8**：干净。150 题答案全部印出；`41. B` 1 行完整在位；`75. jugar — dejar de + 不定詞` 在位；作文范文 99 词；白天鹅羽毛笔图片 + 署名正确。

## 七、FIX1-LOG §6 注记独立核实（D1/D2 新串四层计数 0 的成因）

- **D2 新串在 phase2 字面计数中显示 0，确为 checker 人工产物，非缺失**：本轮独立核实——print 文字层 `pdftotext` 第 1851 行 `ERRORES TÍPICOS よくある誤り`（FIX1-LOG 所记 1851 行无误；本轮脚本初值 1857 系 `splitlines()` 把 6 处分页符 `\x0c` 也计为换行，同一行，`grep -n` 复核为 1851）；`.text.md` 第 1322 行含全角空格 U+3000 原串；SVG P7 含 `よくある誤り` 片段（标题按 `ERRORES TÍPICOS` + 全角空格 + 日语部分拆 run，全串不连续，故字面计数为 0）。D2 新串四层均在位。
- **D1 新串 SVG 计数为 0，同理**：SVG P5 把末行拆成多个单字 run——y=742.56 行：`」の初テンプレートは`（x=609.9）+ `11`（x=818.0）+ `月`（x=843.2）+ `14`（x=864.2）+ `日）`（x=889.4）；`日）` 右缘约 931px ＜ 框右缘 961px，收进框内。`.text.md`/print/web 各 1 处。
- **Q41 注 SVG 计数为 0 亦同因**（round2 已有此模式）：注在 SVG 中按换行拆 run，`.text.md`/print/web 各 1 处。

## 八、P8 键抽查重推（38 题，逐题重推，非机械比对）

抽查覆盖全部 8 页与 A2/B1/B2 三级，含全部同步与 FIX1 相关题。重推方法：读题干 + 西班牙语正文独立推导，再与 P8 提取键比对。**38/38 正确，0 问题。**

抽查清单：Q1（7）、Q5（350）、Q7（C）、Q11（7）、Q16（he votado）、Q21（B）、Q25（c）、Q29（Verdadero）、Q31（Verdadero）、Q34（vela）、Q39（B）、Q41（B）、Q42（B）、Q43（La tercera vela se enciende el domingo 13.）、Q45（La RAE vota a su director el jueves 3.）、Q47（A）、Q52（b）、Q57（muchísimos）、Q60（El Barcelona ha sumado 12 puntos en la Champions.）、Q64（El Real Madrid ha terminado primero la jornada 5.）、Q70（emisora）、Q75（jugar）、Q79（Verdadero）、Q83（B）、Q90（A）、Q97（escrutinio）、Q104（B）、Q110（mogging）、Q115（A）、Q120（A）、Q125（B）、Q130（B）、Q137（火曜日は無原罪の御宿りの祝日です。）、Q138（月曜日、私たちはマドリードで連休にします。）、Q140（Cada escaño tiene que contar.）、Q141（b）、Q145（A）、Q149（A）。

- **Q41（新题，键 B）**：A 含已撤选的 Muñoz Machado（错）、C 含 12-13 就座的 Grijelmo（错）、B 为 P3 新段末句原话（`segunda votación entre Inés Fernández-Ordóñez y Juan Luis Cebrián`）✓
- **Q42（键 B）**：P3 正文 `el viernes 4 … llegan … el wéstern «Trinidad»` ✓
- **Q31（Verdadero）**：P3 新段 `El jueves 3, la Academia votó en secreto para elegir a su sucesor` ✓
- **Q137/Q138（翻译题，keydiff 预期对）**：ja 键 `火曜日は無原罪の御宿りの祝日です。` / `月曜日、私たちはマドリードで連休にします。`，译文正确 ✓
- **Q25/Q52/Q141（匹配题）**：左右栏逐项核对——Q25 `el puente` → c（días libres seguidos）、Q52 `la jornada` → b（una fecha del campeonato, con diez partidos）、Q141 `el escrutinio` → b（el recuento de los votos）✓
- 另：150 题完整比对（`p8.py compare`）已在 §五通过；抽查 38 题未发现任何与提取键不符之处。

## 九、TO-FILL 与填数状态

22 处 TO-FILL 在 SVG / `.text.md` / print / web 四处均为 22，位置与 round2 一致，均为待填数占位。计票未稳（正式计票 12-04–07 进行中，见核心 FIX4-LOG §1），本轮不填数；填数后按 SOP §8 须再做完整一轮全量校对（与本轮定稿结论无关，属后续轮次）。

## 十、观察项（非缺陷，不阻塞定稿）

- **O1 — `registry.json` 仍为同步前旧版（Q41 键 C + 旧注 `院長の再任には3分の2の票が必要`）。** 该文件 mtime 为 2026-12-01（fan-out 建版时由 `dump_reg.py` 生成），同步与 FIX1 重渲染均未更新它（重生成须重跑全部 content 文件，属禁跑操作）。它不在 KIT §9 最终文件清单内、不随版入仓（已入仓版只含 .md/.pdf/.text.md；核心 core-es 与 A 组四版均无此文件），亦不影响任何读者面产物（P8 印 B 已四层核实）。仅作记录：勿以它为准查 Q41；建议协调员决定是否在下次全量重渲染时重生成或删除。
- **O2 — Q41 注释在 ja 版 `.text.md` 中单行连续。** ja 注经二度缩短后占 1 行，`.text.md` 第 1713 行连续在位，无 pt/nl/ru 版的换行拆散形态。记录于此作四版对照。

## 十一、结论

**定稿。本轮完整全量校对零问题。** round2 D1/D2 均已清零（boxtitle 0 DEFECT、0 OBSERVE、0 marginal；P5/P7 裁图目视确认）；FIX1 只改 2 行源码，西班牙语正文、日期、事实一字未动，字节差分逐字节吻合；同步 6 项改动全部在位、7 处旧串 0 残留；其余门禁全绿；抽查 38 键全对。后续：填数轮填 22 处 TO-FILL 后按 SOP §8 再做完整一轮全量校对。
