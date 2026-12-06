# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 日语读者版（2026-W50）· 同步后重校（第 2 轮）

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-ja/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-ja.pdf`、web PDF `La-Lucerna-VOL7-es-ja-web.pdf`、8 页 SVG `svg/`、文本导出 `2026-w50-es-ja.text.md`、`ABSTRACT.txt`、`WEEKLY-KIT.md`（§9/§10）
- **校对员**：独立校对员（同步后重校，与同步员、构建者无关；本轮只认渲染成品与源码现状；SYNC-LOG、KIT、前轮报告仅作问题清单参考，全部结论逐项重做）
- **校对日期**：2026-12-05（UTC）
- **依据**：SOP 全文（本地版）；核心 fix2（`core-es/FIX2-LOG.md`，2026-12-05 04:18 UTC）+ fix4（`core-es/FIX4-LOG.md`，2026-12-05 11:25 UTC）；核心 round6 定稿产物（print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`，本轮实测核心三产物 SHA 逐一一致）；sync-B `SYNC-LOG.md`；proofread-round3.md（2026-12-01，**未定稿**：D1/D2/D3）
- **结论：未定稿。本轮完整全量校对发现 2 个缺陷（D1、D2），均为同步前既有、与同步改动无关，但为真实可见溢出，按 KIT §10「一整轮零问题方可定稿」仍阻塞定稿。** 同步本身干净：6 项改动全部在位、7 处旧串 0 残留、D3 已修清（N1 缺陷亦已清零）；三产物 SHA 与 KIT §9 逐一一致；除 boxtitle 2 DEFECT 外其余门禁全绿；38 题抽查重推全部正确。D1/D2 须由 ja fan-out 修一轮（缩短相关注/标题）、重渲染后按 SOP 再做完整一轮全量校对，方可定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-b-round2/`（门禁脚本 `run_gates_round2.py`、门禁日志 `gates-round2.log`、JSON `gates-{nat}.json`、栏头扫查 `sweep-round2.log`、题表 `questions-full.txt`、卡面 QC 图 `qc/`、D1/D2 放大裁图 `qc/ja-p5-d1-crop.png`、`qc/ja-p7-d2-crop.png`）
- **文件名说明**：本版原有的同步前第 2 轮报告（2026-11-30）已原样改名为 `proofread-round2-pre-sync.md`（SHA `8aa98b9c…`，改名前后逐字节核对一致），本文件为同步后重校的新第 2 轮报告。

---

## 一、三产物 SHA 与 KIT §9 核对（本轮实测，与 SYNC-LOG §5 一致）

| 产物 | 字节 | SHA-256 | 与 KIT §9 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-es-ja.pdf` | 7,268,057 | `292dff02663f3d0c78c910a97d2c246f1f90dd12cc73770226e5fbe74a10b44a` | 一致 |
| web PDF `La-Lucerna-VOL7-es-ja-web.pdf` | 866,225 | `15cd6cd628f7fedc496c0e1d3a50eab50b0c89817bf0bcb8c05b4f65d00660f1` | 一致 |
| `.text.md`（1,929 行） | 49,352 | `b3e1c964a34b770e009369e8376c9811757fd7954b2771b7f88a116cd7ef2581` | 一致 |

SVG 哈希（8 页，与 KIT §9 逐一一致）：P1 `e2d68f5a9219a372`、P2 `254919d1c29805fb`、P3 `b4b416d12efd74c8`、P4 `599eaa9cb924fa63`、P5 `34b46b7d73c3da21`、P6 `d8097c0a2340c5a8`、P7 `0cfb2e2b2193dbb0`、P8 `5ae8a5b2c6bafdf3`。与改前快照比对，变化仅 P1/P2/P3/P8（BREVES / N1 / D3·D4·图注 / Q41，预期内）；其余 4 页逐字节未变。

## 二、缺陷清单（2 个，均阻塞定稿）

### D1 — P5「TIKTOK EN CIFRAS」框末行 `日）` 出框 +12.4px（同步前既有，逐 px 与改前相同）

- 位置：P5 中栏「TIKTOK EN CIFRAS」框（box `[538.5, 307.0, 422.5, 482.2]`），末条 `14 — de noviembre, primera plantilla de «GTA 6 Car Wash»` 的日语注末尾 `…は11月14日）`，`日）` 超出框右缘 12.4px（boxtitle_check：`P5 [BODY] DEFECT over=+12.4px (right) core=-18.0`）。
- 与改前一致性：与 round3 boxtitle 日志（`scratch-es-ja-proof3/boxtitle-proof3.log` 第 4 行）逐值相同（+12.4px、`日）`、core −18.0px）；本轮实测数值逐字节一致，改动 0。
- 目检确认：原卡全分辨率裁图 `qc/ja-p5-d1-crop.png` 可见 `日）` 明确落在米色框外、白色纸面上（框的右缘切在 `日` 之前）。
- 修法建议（供 fan-out 修复，非本轮执行）：缩短该条日语注（如去 `は` 或改写日期句式），使末行收进框内；或按 §1.1 字体下限微调该框字号；重渲染后重跑 `boxtitle_check.py` 至 0 DEFECT。

### D2 — P7「ERRORES TÍPICOS」标题末字 `い` 出框 +8.7px（同步前既有，逐 px 与改前相同）

- 位置：P7 右栏「ERRORES TÍPICOS」框标题（box `[1439.5, 441.4, 422.5, 622.6]`），标题 `ERRORES TÍPICOS　よくある間違い` 末字 `い` 超出框右缘 8.7px（boxtitle_check：`P7 [TITLE] DEFECT over=+8.7px (right) core=-22.0`）。
- 与改前一致性：与 round3 boxtitle 日志（第 5 行）逐值相同（+8.7px、`よくある間違い`、core −22.0px）；本轮实测数值逐字节一致，改动 0。
- 目检确认：原卡全分辨率裁图 `qc/ja-p7-d2-crop.png` 可见末字 `い` 落在米色框外、白色纸面上。
- 修法建议（供 fan-out 修复，非本轮执行）：缩短日语标题（如 `よくある間違い` → `よくある誤り`，或去全角空格），使标题收进框内；重渲染后重跑 `boxtitle_check.py` 至 0 DEFECT。

### 已清缺陷（不复发）

- **round3 D3（Trinidad 导演错）**：已由同步 D3 修清——源码与四层均含 `de Laura Alvea y José F. Ortuño`、旧串 `de Paz Vega` 0 命中；P3 卡面目检新导演名完整。
- **round3 N1 缺陷（P2 框题 `EL PUENTE, COMUNIDAD A COMUNIDAD` 出框 +102.5px）**：已由同步 N1 修清——框题改为 `EL PUENTE`、gloss `地域ごとの休み一覧` 原样保留；本轮 `boxtitle_check.py` P2 0 DEFECT、0 OBSERVE（round3 的 1 OBSERVE 即此项，现已清零）；P2 卡面目检框题完整进框。

## 三、同步改动逐项核对（源码 + SVG + `.text.md` + print/web 文字层，四层）

| # | 项 | 核验结果 |
|---|---|---|
| 1 | D3（`content34.py:25`）：`de Paz Vega` → `de Laura Alvea y José F. Ortuño` | ✓ 新串两半四层各 1 处；旧串 `de Paz Vega` 四层 0 命中。P3 卡面目检：新导演名完整在位 |
| 2 | BREVES（`content12.py:148`）：LA RAE 简讯 → `El jueves 10, nuevo director. (Página 3)` | ✓ 四层各 1 处；旧串 `¿renueva Muñoz Machado? (Página 3)` 0 命中。PyMuPDF 实测该行 span 下缘 1708.9pt ＜ 框底 1717.5pt，单行在框内；P1 卡面目检单行完整 |
| 3 | N1（`content12.py:186`）：框题 → `EL PUENTE`，gloss `地域ごとの休み一覧` 原样保留 | ✓ gloss 四层各 1 处；旧串 `COMUNIDAD A COMUNIDAD` 0 命中。P2 卡面目检：框题完整进框（见 §二「已清缺陷」） |
| 4 | D4-1（`content34.py:23`）：P3 RAE 段重写（12-01 撤选、12-03 首轮无人过半、12-10 两人第二轮） | ✓ 与核心 `content34.py:23` 逐字节相同（`diff` 无差异）；新串 `no se presenta a la reelección`、`segunda votación entre Inés` 四层各 1 处；旧串 `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、`dos tercios` 0 命中。日期/星期已用 `date`（Europe/Madrid）重验：12-01 周二、12-03 周四、12-10 周四，全部正确 |
| 5 | D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决；注释二度缩短为 `12月10日の決選投票で新院長が決まる`（1 行） | ✓ 源码键为 B；P8 印 `41. B` 四层各 1 处；注释在 print/web 文字层各 1 处、`.text.md` 单行连续（ja 版注短，未出现 pt/nl/ru 的换行拆散）；题干 `la dirección se decide entre` 四层各 1 处。P3 卡面目检：Q41 三选项完整印出；P8 卡面目检：答案行 1 行完整在位、P8 答案区 0 溢出（重渲染后 0 FLOW OVERFLOW，与 SYNC-LOG 一致） |
| 6 | P3 图注（`content34.py:34`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)` | ✓ PyMuPDF 实测图注首行右缘 1346.4pt ≤ 栏右缘 1396.5pt；P3 卡面目检图注完整在栏内 |

未动项复核：Q31（Verdadero）、Q45 组句、Q42（键 B = viernes 4）、Q75（`75. jugar`，`jugando` 四层 + 源码均为 0 命中）均未动且正确。

## 四、机械门禁复跑结果（本轮独立复跑，非轻信 SYNC-LOG 输出）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（对照 fix4 核心 SVG） | rc=0；新增拉丁串 90 条均为读者语译文（预期口径）；CJK 增量 3,241 字符（预期：全日语译文层） |
| `p8.py extract` | 150/150 |
| `p8.py compare`（对照 fix4 核心 P8） | **CLEAN**，missing=[]、extra=[]、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异；见 §六） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | **rc=1；32 titles、375 body lines、2 DEFECT（D1 +12.4px、D2 +8.7px）、0 OBSERVE、0 marginal** |
| `spill_sweep.py` | rc=0；**0 SPILL** |
| 栏头出框扫查（`sweep_text_overflow`，right>1890 或 y>2690） | **0 flags** |
| print/web 文字层逐页比对 | 逐页相同（8/8 页）；`pdftotext` 均为 50,589 字节、`cmp` 相等 |
| P8 答案区最小字号 | 10.125pt（keys 区与整页最小同值，≥ SOP §1.1 下限 9.75pt） |
| TO-FILL | SVG=22、`.text.md`=22、print 文字层=22、web 文字层=22（预期 22 处） |

## 五、8 版逐版目检（`cards/*.png`，整版逐张看过）

- **P1**：干净。BREVES LA RAE 新行单行在框内；QUIZ 四题完整；TO-FILL 占位为预期填数占位。
- **P2**：干净。N1 框题 `EL PUENTE　地域ごとの休み一覧` 完整进框（D3 关联缺陷已清）；Q11–28 无截断。
- **P3**：干净。Teatro Real 1853 年照片 + 署名正确；D3 新导演名、RAE 新段、Q41 题干均完整；图注在栏内。
- **P4**：干净。J16 赛程表对齐；Q47–64 无截断。
- **P5**：**D1**。其余干净：TIKTOK EN CIFRAS 框除末行 `日）` 出框外完整；Q75 题干及桥接提示可见。
- **P6**：干净。350 席条形图（176/174）、1/4/24 天条形图对齐；时间线框正确。
- **P7**：**D2**。其余干净：ERRORES TÍPICOS 框除标题末字 `い` 出框外完整；8 句金句与所标页码无误；读者来信完整。
- **P8**：干净。150 题答案全部印出；`41. B` 1 行完整在位（`12月10日の決選投票で新院長が決まる`）；`75. jugar — dejar de + 不定詞` 在位；作文范文 99 词；白天鹅羽毛笔图片 + 署名正确。

## 六、P8 键抽查重推（38 题，逐题重推，非机械比对）

抽查覆盖全部 8 页与 A2/B1/B2 三级，含全部同步相关题。重推方法：读题干 + 西班牙语正文独立推导，再与 P8 提取键比对（键除 Q137/Q138 外与 pt 版逐一相同，已交叉核对）。**38/38 正确，0 问题。**

抽查清单与结论（题干与推导见 pt 版报告 §五，本版逐题同法重推，键一致）：Q1、Q5、Q7、Q11、Q16、Q21、Q25、Q29、**Q31**、Q34、Q39、**Q41（新题，键 B）**、**Q42（键 B）**、Q43、Q45、Q47、Q52、Q57、Q60、Q64、Q70、**Q75（jugar）**、Q79、Q83、Q90、Q97、Q104、Q110、Q115、Q120、Q125、Q130、**Q137/Q138**、Q140、Q141、Q145、Q149。

- **Q137/Q138（翻译题，keydiff 预期对）**：ja 键 `火曜日は無原罪の御宿りの祝日です。` / `月曜日、私たちはマドリードで連休にします。`，译文正确 ✓
- **Q41**：A 含已撤选的 Muñoz Machado（错）、C 含 12-13 就座的 Grijelmo（错）、B 为 P3 新段末句原话 ✓
- 另：150 题完整比对（`p8.py compare`）已在 §四通过；抽查 38 题未发现任何与提取键不符之处。

## 七、TO-FILL 与填数状态

22 处 TO-FILL 在 SVG / `.text.md` / print / web 四处均为 22，位置与改前一致，均为待填数占位。计票未稳（正式计票 12-04–07 进行中，见核心 FIX4-LOG §1），本轮不填数；填数后按 SOP §8 须再做完整一轮全量校对。

## 八、观察项（非缺陷，不阻塞定稿——但本版因 D1/D2 已为未定稿）

- **O1 — `registry.json` 为同步前旧版（Q41 仍为键 C + 旧注）。** 该文件 mtime 为 2026-12-01（fan-out 建版时由 `dump_reg.py` 生成），同步重渲染未更新它（重生成须重跑全部 content 文件，属禁跑操作）。它不在 KIT §9 最终文件清单内、不随版入仓（已入仓版只含 .md/.pdf/.text.md；核心 core-es 与 A 组四版均无此文件），亦不影响任何读者面产物（P8 印 B 已四层核实）。仅作记录：勿以它为准查 Q41；建议协调员决定是否在下次全量重渲染时重生成或删除。
- **O2 — Q41 注释在 ja 版 `.text.md` 中单行连续。** ja 注经二度缩短后占 1 行，`.text.md` 中连续在位，无 pt/nl/ru 版的换行拆散形态。记录于此作四版对照。

## 九、结论

**未定稿。缺陷 2 个（D1、D2），均为同步前既有、逐 px 与改前相同、目检确认真实可见溢出。** 同步本身干净：6 项改动全部在位、7 处旧串 0 残留、round3 D3 与 N1 缺陷均已清零、门禁除 boxtitle 外全绿、抽查 38 键全对。后续：由 ja fan-out 修 D1（缩短 P5 TIKTOK 框末条日语注）与 D2（缩短 P7 标题日语部分），重渲染后按 SOP 再做完整一轮全量校对（须 0 DEFECT 方可定稿）；填数轮填 22 处后亦按 SOP §8 再做完整一轮全量校对。
