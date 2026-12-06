# 2026-w50-es-zh-tw 校对报告 · 第 3 轮

- **版**：`production/2026-w50/2026-w50-es-zh-tw/`（西班牙语目标 × 繁體中文读者）
- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对员**：独立校对员（第 3 轮，与构建者、第 1/2 轮校对员无关；不信任前轮任何结论，逐项重做）
- **校对日期**：2026-12-01
- **依据**：仓库 `SOP.md` 全文（本地 commit 1462daca 为准；git fetch 已失败）；核心 `production/2026-w50/core-es/` 及其已发 PDF；构建者 KIT（`WEEKLY-KIT.md`）仅作参考，全部结论自行核验
- **校对范围**：8 页 SVG + 8 张渲染卡 + print/web 双 PDF + `.text.md` + `ABSTRACT.txt`；150 题逐题独立重推；全部日期星期 `date -d` 核实；事实逐项外部核实；繁體中文讲解层逐项核查；全部门禁只读重跑

## 结论：未定稿（D3 + BREVES 溢出 + 新增 T1/T2，待填数轮修）

| # | 问题 | 位置 | 级别 | 状态 |
|---|---|---|---|---|
| D3 | P3 正文导演归属错：`el wéstern «Trinidad», de Paz Vega` | P3 正文 | 核心级（已知） | 待填数轮修 |
| B1 | P1 BREVES 框溢出：LA RAE 简讯末行基线超出奶油框底 +10.40px | P1 BREVES 框 | 核心级（已知） | 待填数轮修 |
| T1 | `.text.md` 顺序错：P4 赛程表副标题 `16輪十場比賽（賽程，賽果待填）` 脱离表头，落在正文与赛程表之间 | `.text.md` L751/L764 | 新增 | 待修 |
| T2 | `.text.md` 顺序错：P6 图表标题后半句 `la mayoría absoluta es 176` 脱离表头，落在 TO-FILL 框之后 | `.text.md` L1224/L1230 | 新增 | 待修 |

除上述 4 项外，本轮零问题。T1/T2 仅影响 `.text.md`（网站正文导出）；SVG、print/web PDF、渲染卡 8 页全部正确。修法见 §二。

---

## 一、文件身份核对（与 brief 逐项一致）

| 文件 | 实测 |
|---|---|
| print PDF `La-Lucerna-VOL7-es-zh-tw.pdf` | SHA-256 `16dc774306db828984560e86225ca147c2388dfab10a211e9669e7d6f3cb701e`，3,951,262 B |
| web PDF `La-Lucerna-VOL7-es-zh-tw-web.pdf` | SHA-256 `6290e757d94b3bc76744d7257d344bb4a1825593eac8fa58183d7007e09a4016`，879,084 B |
| `2026-w50-es-zh-tw.text.md` | SHA-256 `e248384860176a3eccf80381eba182737c17398603215fd036007eb6d4c14bba`，45,779 B，2,134 行，首行 `# 2026-w50-es-zh-tw` |
| `ABSTRACT.txt` | 一行繁體中文，无 ASCII 双引号，内容与本期相符（见 §九） |
| SVG + PNG 卡 | 8 页齐全（`p1-portada.png` … `p8-ejercicios.png`） |

---

## 二、问题清单（含修法）

### D3（已知，核心级）——《Trinidad》导演归属错

- **位置**：P3 正文第 2 栏，SVG 节点 x=538.5, y=586.32, fs 24：`wéstern «Trinidad», de Paz Vega. El`（卡片 `p3-cultura.png` 目检在位）。
- **证据**：cineconn.es 记 `Dirección: Laura Alvea, José F. Ortuño`，`Reparto: … Paz Vega …`，2026 年 12 月 4 日上映；cinerama.es 称“dirigido por José Ortuño y Laura Alvea”，Paz Vega 饰演母亲 Claudia；superdeporte.es 称剧本出自“Laura Alvea 与 José F. Ortuño 的创作组合”，Paz Vega 饰 Claudia。Paz Vega 是演员，不是导演。
- **修法**：改为 `el wéstern «Trinidad», de Laura Alvea y José F. Ortuño`（填数轮修，与 P3 正文、Q42 题干“«Trinidad» llega el…”无关，Q42 答案 B 週五 4 日正确）。

### B1（已知，核心级）——P1 BREVES 框溢出

- **位置**：P1 右下 BREVES 奶油框。框 rect x=1439.5, y=1874, w=422.5, h=416 → 框底 2290.0；LA RAE 简讯末行 `Muñoz Machado? (Página 3)` 基线 y=2300.4，fs 20 → **超出框底 +10.40px**。
- **证据**：`tools/spill_sweep.py` 唯一 [SPILL]（29 框、111 候选、1 SPILL、110 OBSERVE，见 §四）；卡片 `p1-portada.png` 目检确认该行落在奶油框之外（白底上）。
- **修法**：缩短 LA RAE 简讯（或放大 BREVES 框），使末行基线回到框内（填数轮修）。

### T1（新增）——`.text.md`：P4 赛程表副标题脱离表头

- **位置**：已发 `.text.md` L751 `LOS DIEZ PARTIDOS　第`（表头后半截），L764 `16輪十場比賽（賽程，賽果待填）`。L764 紧接 L762–763 正文末句 `…de la Supercopa: Real Madrid, Barcelona, Atlético y Real Sociedad.`，下一行 L765 即 `Elche – Sevilla (abre la jornada 16)`（第一场赛程）。
- **正确位置**：应与表头同行，即 `LA JORNADA 16　LOS DIEZ PARTIDOS　第16輪十場比賽（賽程，賽果待填）`。SVG 节点顺序如此；P4 卡片 `p4-deporte.png` 表头为单行完整标题；用旧版 fanout 导出器（`scratch-es-fanout-C/extract_text2_fanout.py`）从当前 SVG 重导，该副标题即回到表头行。
- **证据**：本轮重导比对（`reexport.log`、`reexport.text.md`）：去空白后全文仅两处换位（见 §八），其一即本项；token 级 diff 唯一对应 `delete` 操作即此行。KIT §11 已披露“兩行在本頁內換位（P4「第16輪十場比賽（賽程，賽果待填）」……），文字本身不變”，但该换位未列入本轮已知项，且顺序是网站正文内容的一部分——读者在网站正文里会看到一句无所依附的 `16輪十場比賽（賽程，賽果待填）` 夹在正文与赛程表之间，而表头缺了副标题。
- **修法**：用 fanout 导出器从当前 SVG 重新导出 `.text.md`（或将 L764 移回 L751 行末），随后重验 SHA 与全部门禁。SVG/PDF/卡片无需改动。

### T2（新增）——`.text.md`：P6 图表标题后半句脱离表头

- **位置**：已发 `.text.md` L1224 `EL CONGRESO: 350 ESCAÑOS`（表头前半截），L1230 `la mayoría absoluta es 176`。L1230 紧接 L1225–1229 的 TO-FILL 结果框（`…¿Mayoría absoluta (176)? [TO-FILL]`），下一行 L1232 即图表标签 `EL CONGRESO / escaños`。
- **正确位置**：应与表头同行，即 `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`。SVG 节点顺序如此；P6 卡片 `p6-afondo.png` 图表标题为单行完整标题；fanout 导出器重导即回到表头行（重导本 L1131）。
- **证据**：同 T1；token 级 diff 第二处 `delete/insert` 操作即本项；KIT §11 同条披露（“P6「la mayoría absoluta es 176」”换位）。
- **修法**：同 T1（随 `.text.md` 重导一并修复）。

---

## 三、门禁复跑（只读，全部重跑）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/freeze.py diff`（vs 核心 SVG） | 通过，rc=0：新增 CJK 1,015 字、新增拉丁串 6 条；逐页 removed/added 串已核查，均为讲解层 CJK、版式（页眉 `LUCERNA SPANISH WEEKLY` → `西班牙語週報`）、节点重切分（`estreno`、`alumbrado`、`mogging/maxxing`、`pista de hielo`、`belén`→`馬槽` 讲解层）、P8 分隔符 `— PÁGINA N —` → `— 第N版 —`、Q75 注释；无西班牙语正文句被删，西班牙语冻结成立 | `freeze-diff.log`、`.json` |
| `tools/freeze.py baseline`（核心重建） | 通过：**8/8 SVGs byte-identical**；核心重建前后哈希不变（未动核心任何文件） | `freeze-baseline.log` |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8-extract.log`、`.json` |
| `tools/p8.py compare`（vs 核心 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题答案按读者语重定向为繁體中文，预期内） | `p8-compare.log`、`.json` |
| `tools/occlusion_audit.py` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion.log`、`.json` |
| `tools/boxtitle_check.py` | **31 标题、346 正文行、0 DEFECT、1 OBSERVE**：P2 标题 `EL PUENTE, COMUNIDAD A COMUNIDAD` 右超 +102.5px，继承自核心（与 round2 同） | `boxtitle.log` |
| `tools/spill_sweep.py`（以其 SPILL 计数为准） | **29 框、111 候选、1 SPILL、110 OBSERVE**。唯一 SPILL 即已知 B1（P1 BREVES +10.40px）；110 条 OBSERVE 已逐条阅看，均为结构噪声（框标题在框外上下、邻栏正文、图注），无新增缺陷 | `spill.log` |
| print/web PDF 文字层 | 通过：PyMuPDF 逐页提取，8 页各 1462.5×2025 pt，**逐页逐字节相同**，合计各 45,436 B；`pdftotext` 各 46,704 B，`cmp` 逐字节相同 | `pdf-check.log`、`print.txt`、`web.txt` |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全页最小 span，841 个 span），≥ SOP §1.1 下限 9.75 pt | PyMuPDF 实测 |
| TO-FILL 残留 | **22 处**，SVG / `.text.md` / print / web 四处一致；分布 P1 7、P4 3、P6 12 | `grep -o` 逐 SVG、逐 PDF 页计数 |
| `.text.md` 重导比对 | **不一致**：fanout 导出器重导 1,892 行 vs 已发 2,134 行；去空白后全文仅两处换位（T1、T2），其余差异仅为折行与节点间空格（见 §八） | `reexport.log`、`reexport.text.md` |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zh-tw-round3/`（`verify1.py`、`known-items.json`、`freeze-diff.log`、`.json`、`freeze-baseline.log`、`p8-extract.log`、`.json`、`p8-compare.log`、`.json`、`occlusion.log`、`.json`、`boxtitle.log`、`spill.log`、`pdf-check.log`、`print.txt`、`web.txt`、`rederive150.py`、`rederive-150.json`、`reexport.log`、`reexport.text.md`、`page1.txt`–`page8.txt`、`pageN-nodes.json`）。

**注（`tools/gates.py`）**：该脚本硬编码 W47/nl，不适用于 W50 es-zh-tw，未直接运行；本轮改用等价门禁组合逐项复跑，覆盖其全部检查项。

---

## 四、已知项核实（存在即确认，不另论证）

| 项 | 核实结果 |
|---|---|
| D3（P3 `de Paz Vega`） | 在位：P3 SVG 节点 x=538.5, y=586.32, fs 24：`wéstern «Trinidad», de Paz Vega. El`；卡片目检在位；`Paz Vega` 全版 1 次，`Trinidad` 3 次 |
| BREVES 溢出 | 在位：见 §二 B1（框底 2290.0 vs 基线 2300.4，+10.40px；卡片目检确认） |
| C-1（`del 15 al 17`） | 已同步：P4 整串在位，P1 因栏宽折行为 `del 15 al` + 次行 `17.`；旧串 `el 16 y el 17` 全版 0 命中（SVG / `.text.md` / 双 PDF 文字层） |
| Q75 `jugar` | 正确：P8 印 `75. jugar — dejar de + 不定式`；`jugando` 全版 SVG + `.text.md` + 双 PDF 文字层 0 命中；P5 题干桥接句在位：`用動名詞（-ando / -iendo）補全句子，注意 dejar de 後接不定式。` |
| `.text.md` 标题行 | 已修回本版 slug：首行 `# 2026-w50-es-zh-tw` |
| TO-FILL 22 处 | 原样：SVG / `.text.md` / print / web 四处一致，P1 7、P4 3、P6 12 |

---

## 五、150 题逐题独立重推（150/150 正确）

方法：答案先由 P1–P7 正文事实独立推导（`rederive150.py`，预期答案按正文写出，不抄 P8），再与 `p8.py extract` 的印刷键逐项比对。**149 道有键题 0 缺失、0 不符；Q150 为范文题。** 范文全文 `len(split()) == 99` 词，与“範文（99 詞）”标注一致。

分组小结（印刷键全文见 `p8-extract.json`；P8 答案简析逐题交叉验证无误）：

- **P1 Q1–10**：Q1 7（正式計票 4–7 日）、Q2 23（新國會 12 月 23 日成立）、Q3 16（宣布當選 8–16 日）、Q4 22（El Gordo 週二 22 日）、Q5 350、Q6 176、Q7 C（4–7 日）、Q8 B（宣布當選自 8 日起）、Q9 A（23 日）、Q10 B（週二 22 日）。均与 P1 正文逐字对应。
- **P2 Q11–28**：填空 Q11 7、Q12 8、Q13 3、Q14 31、Q15 diciembre、Q16 he votado、Q17 has viajado、Q18 hemos visto、Q19 ha encendido、Q20 han comprado；单选 Q21 B、Q22 A、Q23 C（四天）、Q24 B（11 月 21 日）；配对 Q25–28 c/a/b/d（puente=連假、festivo=假日、Inmaculada=聖母節、trasladar=調假）。九区名单数过：週一放假 9 區＋梅利利亞，週一上班 8 區＋休達，合计 19 个自治区/自治市，无遗漏、无重复。
- **P3 Q29–46**：判断 Q29 Verdadero、Q30 Falso（El Gordo 22 日非 13 日）、Q31 Verdadero、Q32 Falso（词典 10 月 30 日发布非 12 月 3 日）、Q33 Verdadero；填空 Q34 vela、Q35 belén、Q36 décimo、Q37 sillón、Q38 estreno；单选 Q39 B（Teatro Real）、Q40 B（99.990 條）、Q41 C（三分之二）、Q42 B（週五 4 日）；造句 Q43–45 与改写 Q46 逐题正确（Q46 间接问句不用问号）。
- **P4 Q47–64**：单选 Q47 A（11–14 日）、Q48 B（18:30）、Q49 C（21:00）、Q50 B（8–9 日）、Q51 A（1–3 日）；配对 Q52–55 b/d/a/c；比较级 Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor；现在完成式改写 Q60–64 全为已完成事实（巴萨 12 分、皇马 5 胜、国王杯第二轮 12-01 已开始、11-23 抽签 Sestao–Villarreal、皇马 J5 第一），与 P4 正文（15 分第一、巴萨第四 12 分）一致。赛程表 10 场逐场核对（日期、时间、球场备注均与正文一致）。
- **P5 Q65–82**：单选 Q65 A（103,8M）、Q66 C（11 月 19 日）、Q67 B（Rosalía 唱 «Candy»）、Q68 C（Bad Bunny 与 RaiNao）、Q69 B（考试季）；填空 Q70 emisora、Q71 canción、Q72 plantilla、Q73 exámenes、Q74 puente；Q75 jugar（`dejar de` + 不定式）；动名词 Q76 estudiando、Q77 cantando、Q78 viajando；判断 Q79 Verdadero、Q80 Falso（«Candy» 是 Rosalía 的）、Q81 Verdadero、Q82 Falso（洗車影片风潮非赛车游戏）。
- **P6 Q83–100**：读图 Q83 B（176）、Q84 A（350）、Q85 C（须 pactar）、Q86 B（4 天）、Q87 C（24 天）、Q88 B（只发官方数据有来源）；理解 Q89 B（29 日 20 点关门后开始）、Q90 A（省按省分）、Q91 C（3%）；参与/天气 Q92 B（provisional）、Q93 B（68,2%）、Q94 A（比 2023 高约 15 点）、Q95 C（estable, con nieblas）、Q96 B（8–16 日）；填空 Q97 escrutinio、Q98 escaños、Q99 mayoría、Q100 pacto。29 日→23 日 = 24 天已验算。
- **P7 Q101–112**：填空 Q101 he votado、Q102 has viajado、Q103 hemos visto、Q104 B（visto）、Q105 belén、Q106 villancico、Q107 alumbrado、Q108 B（摊位）、Q109 human、Q110 mogging、Q111 arancel、Q112 B（12 月 1 日）。
- **P8 Q113–150**：大测验 Q113–136 与翻译 Q137–138、配对 Q141–144、对话 Q145–149 逐题与正文事实一致；Q137/138 繁體中文译文正确（`週二是聖母始胎無玷瞻禮。` / `週一我們在馬德里連假。`）；Q150 范文 99 词。

---

## 六、日期星期核实（`TZ='Europe/Madrid' date -d`，22 个日期全符）

2026-11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-13 周日、12-22 周二、12-23 周三、11-19 周四、12-01 周二、12-14 周一、12-31 周四、11-14 周六、12-10 周四、11-21 周六、10-30 周五、11-18 周三、11-03 周二、10-25 周日、2025-12-17 周三——均与报纸的星期表述一致。另验：2026 年将临期始于 11 月 29 日周日（与“第三支蜡烛 12 月 13 日周日”一致）；12 月 6 日周日（宪法日逢周日，九区移至周一 7 日）。

---

## 七、事实逐项外部核实（browser.search，本轮实测）

- **大选 29-N 真实**：2026 年 11 月 29 日周日提前大选举行；PP 获胜（各家临时席位数 132/133/135 不一，与核心 KIT “ provisional 数字矛盾、故不印席位数”一致）；Sánchez 致电 Feijóo 祝贺；PP+Vox 184 席，高出 176 绝对多数 8 席。
- **正式计票 4–7 日**：LO 12/2022 将 escrutinio general 从投票后第 3 日改为第 5 日（以便 CERA 海外票抵达）；JEC 日程定为 4–7 日； reclamaciones 4–8 日，各 junta 最迟 9 日裁决。人口普查 38,728,356 人（境内 35,958,711 + 海外 2,769,645），算术正确：35,958,711 + 2,769,645 = 38,728,356。
- **18:00 投票率 68.2% 与“比 2023 高约 15 点”**：2023 年 7 月 23 日 18:00 为 53.13%（多家来源一致）；29N 18:00 各家快讯 68.13%–68.16%（上报桌数 96.68%→98.44% 滚动更新），差值 15.0–15.03 点。报纸写 68,2% / “unos 15 puntos”在舍入范围内成立，不构成问题。
- **GTA VI**：2026 年 11 月 19 日周四发售（两次延期：2025 → 2026 年 5 月 26 日 → 11 月 19 日）；Cocoteo FM 主持为 Bad Bunny（El Martillo）与 RaiNao（La Gata）；Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada» 均已证实；#gta6 当周 103.8M / #huelga 96.6M / #mercadona 85.3M 与 GTA 6 Car Wash 模板（11 月 14 日首现）源自趋势池（ignix.social、jumponthetrend.app），数值与趋势池逐字一致（未从 TikTok 原始源重拉）。
- **RAE 院长投票 12 月 3 日**：秘密投票，Muñoz Machado 连任第三任须三分之二多数；若未获通过，下周（12 月 10 日周四）启动新程序。
- **DLE 第 24 版 10 月 30 日**：99,990 词条、约 209,000 义项、2 卷、3,606 页；新词含 `turistificación`、`basuraleza`、`influencer`——RAE 官网发布稿逐字列出三词。
- **Grijelmo 12 月 13 日**：2026 年 6 月 11 日当选 sillón “o” 院士，入院仪式定于 2026 年 12 月 13 日。
- **年度代表字**：Cambridge «human» 2026 年 11 月 18 日（cambridgeenglish.org 官网标注 18/11/2026；美联社 2026-11-18T16:24Z；thewordfinder 写 17 日为孤例，不采）；Collins «mogging» 11 月 3 日；Dictionary.com «maxxing» 10 月 25 日（Dictionary.com 官网文章日期 2026 年 10 月 25 日；IXL 新闻稿落款 10 月 26 日为通稿日期，文章日期为准）；牛津 12 月 1 日公布，候选 doomerism / microdrama / post-literate / slopaganda；FundéuRAE 2025 «arancel» 于 2025 年 12 月 17 日公布（fundeu.es）。
- **欧冠 J6 逐场**：周二 12 月 8 日 Villarreal–Sabah 18:45、Barcelona–Man City 21:00；周三 12 月 9 日 Betis–Como 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00。J5 后积分：皇马 15 分唯一全胜第一；巴萨 12 分第四。J6 后仅剩 2 轮联赛阶段（J7、J8），与“solo quedarán dos fechas”一致。
- **西甲 J16 10 场逐场**：周五 Elche–Sevilla 21:00；周六 Levante–Alavés 14:00、Villarreal–Rayo 16:15、Málaga–Barcelona 18:30、Betis–Racing 21:00；周日 Atlético–Valencia 14:00、Deportivo–Athletic 16:15、Real Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00；周一 Espanyol–Celta 21:00（EFE 赛程）。
- **国王杯**：第二轮 28 场单场淘汰 12 月 1–3 日；Sestao River–Villarreal 已抽出（12 月 2 日周三 21:00），Q63 前提成立；十六强 12 月 15–17 日，4 支超级杯球队（皇马、巴萨、马竞、皇家社会）加入；皇家社会为卫冕冠军。
- **马德里圣诞**：灯饰 11 月 21 日周六点亮（市政府官网）；>1,400 万 LED、>250 处；Sol 圣诞树约 37 米；Cibeles 冷杉 22.2 米；Plaza Mayor 市集 11 月 27 日–12 月 31 日，104 摊位；Belén del Príncipe（王宫）12 月 4 日–1 月 10 日；Belén Comunidad de Madrid（Sol 邮政大楼）11 月 26 日–1 月 6 日；“Cibeles sobre hielo”溜冰场 12 月 13 日–2027 年 1 月 6 日（P7“la pista abre el 13 de diciembre”成立）。Belén“500 多人物、近 130 平方米”引自趋势池，未另行独立证实（见 §十）。
- **圣诞消费**：Sensormatic Solutions《Navidad 2026》报告——家庭礼物预算平均 482.90 欧元（+4.5%），31% 将使用 AI 工具（五国最高）。与趋势池数字一致。
- **电影**：12 月 4 日——《Dune》+《Dune: Parte Dos》重映、Ray Gunn（Brad Bird）、《Noche de paz 2》、Trinidad（导演 José Ortuño、Laura Alvea——再次证实 D3）；12 月 11 日——Jasmine & Jambo（Silvia Cortés）、En nombre de otro（Oriol Paulo，Netflix 12 月 11 日）。
- **El Gordo 算术**：2,870M 欧元 = 发行总额 4,100M 的 70%（205 系列 × 100,000 号码 × 200 欧元 = 4,100M ✓）；头奖每注 400,000 欧元，扣 20%（40,000 以上部分：400,000−72,000）净得 328,000 ✓；100,000 号码、1,807 个奖项 ✓；Teatro Real 1853 年 Charles Clifford 照片（Wikimedia Commons 公共领域文件）。
- **交叉引用**：P1→P2/P3/P4/P6、P2→P7 读者来信、P1 BREVES→P3/P4 均指向正确页码；P7 金句页码与文章位置一致。
- **金句 8/8**：每句 P7 引文在空白归一化正文中恰好出现 2 次（文章内一次、P7 一次），逐字一致，页码标注正确（P1×2、P2×2、P3、P4、P5、P6）。

---

## 八、繁體中文讲解层核查（简繁独立原生，绝不互译残留）

- **简体字探查**：对全部 8 个 SVG + `.text.md` 做简体字探查（探查字含 学 国 读 让 头 发 电 话 车 马 门 问 见 贝 财 购 实 义 与 从 众 会 广 厂 历 卫 双 发 刘 齐 边 达 过 这 进 远 运 连 还 为 东 长 乐 当 对 导 尽，及 西班牙语/简体/学习/练习 等简体专有词）：**0 命中**。
- **Q137/138**：繁體中文译文正确（见 §五）。
- **讲解层重写**：两处西班牙语词在讲解层被译为释义，属正当读者语重写（round2 C1 已核实）：P3 ¿Y TÚ? 句「你在家擺馬槽嗎？」（核心为「你在家摆 belén 吗？」）、P8 Q33 答案简析「12 月 8 日是傳統擺馬槽的日子」；句义完整，卡片目检在位。P3/P8 的 `belén` 计数因此比核心少（P3 7→6、P8 5→4），不是脱词。
- **页眉**：8 页页眉译为「西班牙語週報」，而 zh-cn 姊妹版保留英文页眉——round2 O1，协调员已裁定按现状接受，非问题。
- **KIT §2 表述**：P8 章节标题仍为西班牙语，仅类型标签/讲解/答案简析为繁體中文——round2 O2，措辞不精确，非内容问题。

---

## 九、8 页逐卡目检（`cards/*.png` 逐页看过）

| 页 | 目检结果 |
|---|---|
| P1 `p1-portada.png` | 除已知 B1（LA RAE 末行落在奶油框外，见 §二）外干净：头条、五大看点、TO-FILL 框、AHORA TÚ、QUIZ RELÁMPAGO、页脚均无重叠/溢出；“正式計票週 結果待填”栏位正常 |
| P2 `p2-vida.png` | 干净。O3 在位：`（週一上班：其餘地區）`的右括号单独成行（round2 已记，非阻塞）；中部留白带（O4，继承自核心）；P2 标题右超 +102.5px（boxtitle OBSERVE，继承自核心） |
| P3 `p3-cultura.png` | 除已知 D3（`de Paz Vega` 一行在位）外干净：Teatro Real 照片+图注正常；中部留白带（O4） |
| P4 `p4-deporte.png` | 干净：10 场赛程表完整，TO-FILL 注记在位；C-1 `del 15 al 17` 在位；Q63 题干在位 |
| P5 `p5-juventud.png` | 干净。中部留白带最大（O4，继承自核心）；Q75 桥接句在位；TIKTOK EN CIFRAS 框数字完整 |
| P6 `p6-afondo.png` | 干净：350/176 柱状图与 1 天/4 天/24 天时间线渲染正确；TO-FILL 结果框在位；“EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176”表头完整 |
| P7 `p7-lengua.png` | 干净：金句 8 条+页码在位；读者来信明确标注为编辑部示例、承诺顺延 VOL.8；常见错误诊所 4 条在位；中世纪祈祷书图片+图注正常；下期预告 VOL.8 在位 |
| P8 `p8-ejercicios.png` | 干净：Q113–150 题干与 RESPUESTAS 参考答案区完整，无重叠；Q137/138 繁體中文在位；范文 99 词标注在位；羽毛笔图片+图注正常 |

round2 非阻塞观察结转（均非问题）：O1 页眉繁體化（已裁定接受）、O2 KIT §2 措辞、O3 P2 孤括号、O4 各页中部留白带（P5 最明显，继承自核心）。

---

## 十、`.text.md` 重导比对与 ABSTRACT.txt

### 重导比对（本轮新查）

- 用 round2 同款 fanout 导出器（`scratch-es-fanout-C/extract_text2_fanout.py`，用法 `<edition-dir> <slug> <out-path>`；仅 import 版内 `svglib`，未 import `content*.py`）从当前 SVG 重导：1,892 行，SHA-256 `a88495a8e95f0c6f381e7da7671b773847ce3f47dcf9552b9ab9aaf98e4c2cf3`；已发文件 2,134 行，SHA-256 `e2483848…`。**不一致。**
- 逐 token diff（`difflib`，空白切分）：47 处非等价操作中 45 处为两导出器的空格/折行风格差异（已发文件在节点间多插空格，如 `（ 12 月`、`第 8版`）；**仅 2 处为真实换位**，即 T1、T2。
- 严格验证：去空白后全文，将两处换位短语全部剔除后两文件**完全相等**；两短语在两文件中各出现次数相同（T1 短语各 1 次；T2 短语各 2 次，P1 一处位置相同，P6 一处换位）。两文件均为合法 UTF-8，U+FFFD 0 个。内容无增减、无错字，唯顺序有两处错。
- 成因：已发文件由 sync-C 轮用 `scratch-es/extract_text2_w50.py` 重导（KIT §11：1,892 → 2,134 行；该脚本第 174 行写死核心 slug，标题行曾错写为 `# 2026-w50-es-es`，后手修回本版 slug）。KIT §11 已披露两处换位（“文字本身不變”），但未列入本轮已知项；本轮独立核实确为顺序缺陷，列为新增问题 T1/T2。
- round2 的已发文件（45,665 B，1,892 行）与 fanout 重导逐字节一致——换位是 sync-C 重导引入的回归，不是旧有特征。

### ABSTRACT.txt

一行繁體中文，无 ASCII 双引号，内容与本期相符：`La Lucerna 西班牙語週報：11 月 29 日大選官方結果、十二月連假、聖誕彩券 El Gordo、歐冠與 GTA VI，150 道 A2–B2 練習題，附全部答案。`

### 未独立复核项（非问题，仅记录）

- Belén“500 多人物、近 130 平方米”引自趋势池，未另行独立证实。
- #gta6 等 TikTok 浏览量引自趋势池（ignix.social 等），未从 TikTok 原始源重拉。
- P6 AEMET 十二月预报为预报摘要表述，未逐句对照 AEMET 公报。
- 29N 18:00 投票率各家快讯在 68.13%–68.16% 间滚动，报纸写 68,2% 属舍入范围（见 §七）。

---

## 十一、未做事项

未改任何版文件、未重渲染、未跑 insert.py、未跑 `lint --write`、未 commit、未 push、未发 Discord、未取渲染锁、未动核心文件、未手改 index.json、未预写 TO-FILL、未 import `content*.py`、未碰其他周、未碰其他版。只在 `production/2026-w50/2026-w50-es-zh-tw/`（写本报告）与 `hidden_files/w50/scratch-es-zh-tw-round3/` 内工作。
