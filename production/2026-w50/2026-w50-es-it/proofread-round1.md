# 校对记录 Round 1 — 2026-w50-es-it（独立校对）

- 版：2026-w50-es-it（目标语西班牙语，读者语意大利语），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对（第 1 轮）；依据 SOP 全文（本地版 commit 1462daca；git fetch 隧道断，以本地版为准）
- 校对时间：2026-11-30（UTC 21:xx–22:xx 区间内完成；以本文件写入为准）
- 校对对象（只读核查，未改任何版文件；未跑 insert.py、未 commit、未 push、未发 Discord；未重渲染、未取锁）：
  `production/2026-w50/2026-w50-es-it/`（print PDF SHA 7ddea986ec84435d3862e50a2d3305ae980d187066e92d548d470071f3884c4b；
  web PDF SHA bc434fa98fd1b1a6b080b1f8b25462867003018b74af81ef2f81d032586ed730；
  `.text.md` SHA 1e4d6d6fee07b2af258107b615780eb8d1407e28db0121b4a161ef7733876c8e；
  三者均与 KIT §9 一致）
- 工作日志与门禁输出：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-it-proof1/`
  （注：该目录下既存 `sha.txt` 为此前轮次遗留，其 SHA 与当前文件不符，未采用；本轮日志另立文件）

## 结论：定稿

本轮全量校对（SOP §8）**零问题**。Q75 五处核查全部通过；150 题逐题独立重推无误；
日期星期全部用 `date -d`（Europe/Madrid）核验无误；8 版逐版看图无溢出/重叠/压页脚；
机械门禁全部独立重跑通过。可以交付（待填数轮填入 22 处 TO-FILL 后须另行校对填数结果，
填数本身不在本轮范围内）。

## 一、Q75 专项核查（五处 + 桥接句）

| 处 | 位置 | 结果 |
|---|---|---|
| 1. P8 卡片 | `cards/p8-ejercicios.png` 目检 | 「75. jugar — dejar de + infinitivo」清晰在位，`jugando` 0 命中 |
| 2. print 文字层 | `pdftotext La-Lucerna-VOL7-es-it.pdf` | 「75. jugar — dejar de + infinitivo」；全版 `jugar`×4、`jugando`×0 |
| 3. web 文字层 | `pdftotext La-Lucerna-VOL7-es-it-web.pdf` | 同上，逐字一致；`jugar`×4、`jugando`×0 |
| 4. `.text.md` | 第 1931 行 | 「75. jugar — dejar de + infinitivo」；全版 `jugar`×4、`jugando`×0 |
| 5. P8 SVG | `svg/p8-ejercicios.svg` 文本节点 | 精确节点 `'75. jugar — dejar de + infinitivo'`；全版 SVG `jugar`×1、`jugando`×0 |
| 5b. 登记表 | 见下 | 见下 |
| 桥接句 | P5 卡片 + P5 SVG + `.text.md` 第 1031 行 | 「Completa le frasi con il gerundio (-ando / -iendo). Attenzione: dopo dejar de si usa l'infinito.」在位；意大利语，传达「用动名词补全、注意 dejar de 后接不定式」 |

**登记表（registry.json）说明**：es-it 版目录内**没有** `registry.json` 文件（亦无 `dump_reg.py`），
而同批兄弟版 es-pt / es-nl / es-ru / es-ja 均有该文件（各 150 条，其 Q75 均为 `key='jugar'`）。
为核实登记表内容，本轮把版内构建源码复制到 scratch（`scratch-es-it-proof1/build-copy/`，
`OUT` 随 `__file__` 指向副本，未动版内任何文件）重跑登记表导出：150 条，Q75
`{'n': 75, 'page': 5, 'level': 'B1', 'type': 'Completare frasi', 'key': 'jugar', 'note': 'dejar de + infinitivo'}`，
与 P8 答案键一致。登记表**内容**已核实无误；缺文件本身记为观察项（见 §五），不影响本版内容，
KIT §9 最终文件清单亦不含 `registry.json`，故不构成定稿阻碍。
副本重建的 8 张 SVG 与版内 SVG 逐字节相同（sha256 全等），构建可复现。

题干/答案一致性：Q75 题干「La gente no deja de ___ a GTA VI. (jugar)」与答案 `jugar`（不定式）
一致；同组 Q76–78（estudiando / cantando / viajando）均为动名词，与桥接句的动名词规则一致，
Q75 是该组唯一例外且桥接句已明示例外原因。P5 正文「la gente no deja de jugar con él」亦为不定式，
三处一致。

## 二、全量精读（.text.md 1932 行逐行读完 + 8 张卡片逐版目检）

- 西班牙语正文：拼写、重音、性数配合、变位、标点均无问题；freeze 差分证实正文与核心冻结一致（§四）。
- 意大利语讲解层：逐项对照正文核查——
  - 各版 Nota 词表：P2（el puente / trasladar / laborable / la Inmaculada）、P3（la vela / la corona /
    el belén / el sillón / el estreno）、P4（la jornada / la fase liga / el pleno de victorias /
    la eliminatoria / el modesto）、P5（la emisora / la plantilla / el lavado de coches / repasar /
    el modo estudio）所注之词**全部真实出现在当版正文**里，释义正确。
  - P7 语法讲解：«he» + 过去分词、«puente» 阳性、日期格式 «el 7 de diciembre»、
    cuando + 将来虚拟式，四条纠错与意大利语说明均正确；「«cuando» + futuro: il congiuntivo」
    表述略简但意思正确。
  - P7 本周金句 8 条：逐字与 P1–P6 正文核对一致（P1×2、P2×2、P3×1、P4×1、P5×1、P6×1），
    意大利语译文准确，页码标注正确。
  - P8 每题一句意大利语简析：150 题全部读过，释义与答案一致（详见 §三）。
  - 读者园地 Marta 来信：示例信标注（ejemplo、编辑部撰写）与双语披露俱全，承诺顺延 VOL.8，
    与 P7 下期预告（VOL.8）一致。
- 事实与算术（独立重算）：
  - 选民 38,728,356 ＝ 35,958,711 ＋ 2,769,645 ✓；350 席 / 绝对多数 176 / 176＋174＝350 ✓；
    11-29→12-23 共 24 天 ✓；29 日 18:00 投票率 68.2% 与「约 15 点高于 2023 同时刻」表述一致 ✓；
    El Gordo €400,000 扣 20%（€40,000 以上部分）净 €328,000 ✓（20%×360,000＝72,000）；
    西甲第 16 轮赛程表实数 10 场 ✓；欧冠第 6 轮 5 支西班牙球队（Villarreal、Barcelona、Betis、
    Real Madrid、Atlético）✓；皇马 15 分全胜第一、巴萨 12 分第四，第 6 轮后剩 2 轮 ✓；
    DLE 99,990 词条 / 约 209,000 义项，正文与 Q40/Q128 一致 ✓；范文 99 词（源码 `MODELO` 实数 99，
    在 80–100 词要求内）✓。
  - 日期星期（`date -d`，Europe/Madrid）：12-03 周四、12-04 周五、12-05 周六、12-06 周日、
    12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-13 周日、12-14 周一、
    12-16 周三、12-22 周二、12-23 周三、11-29 周日、11-21 周六、11-19 周四、11-16 周一——
    文中所有「星期＋日期」组合（RAE 周四 3 日、Dune 周五 4 日、宪法日周日 6 日、桥假周一 7 日、
    Inmaculada 周二 8 日、欧冠周二 8 / 周三 9 日、J16 周五 11–周一 14、第三支蜡烛周日 13、
    El Gordo 周二 22）**全部正确**；无星期文字的日期（10-25、10-30、11-03、11-18、12-01、
    12-17）亦无矛盾。
  - P6 时间线与正文一致：29 NOV 投票、4–7 正式计票、4–8 申诉、9 日裁决、8–16 公布、23 日新议会成立、
    1 月国王磋商；正文胜者表述（Sánchez 致电 Feijóo 祝贺）与 KIT §6 填数一致性要求一致，
    P1/P6 结果框胜者槽位仍为 TO-FILL，待填数。
- 8 版目检（cards/*.png，1950×2700）：
  P1 头版、P2 生活、P3 文化（Teatro Real 1853 照片 + PD 署名在位）、P4 体育（10 场赛程表）、
  P5 青年（Q75 页）、P6 深读（350 席图 176/174、24 天图）、P7 精讲、P8 答案——
  均无溢出、重叠、压页脚、细线穿字、栏头出框；页脚「Pagina N di 8」8 版俱全；
  P8 答案区止于页脚线之上，无侵入。P7 左栏下半留白较大，系 A2 栏仅 4 题所致版式留白，
  与核心结构一致，非缺陷。
- TO-FILL：SVG 内 22 处（P1 7、P4 3、P6 12）、`.text.md` 22 处、print/web 文字层各 22 处，
  四处一致；KIT §7 旧记「文本导出 18 处」系 `grep -c` 行数之误（18 行含 22 处），§10 已订正，
  本轮实测确认 22 处无误。22 处均为填数槽位，原样保留，符合刊期前状态。

## 三、150 题逐题独立重推

- 登记表（scratch 重建，150 条）编号 1–150 连续无缺重；级别 A2 47 / B1 75 / B2 28；
  按版 P1 10、P2–P6 各 18、P7 12、P8 38，与 KIT 一致。
- 登记表答案键 vs P8 印刷答案键：149/150 逐字一致；唯一差异 Q150（写作题，登记表为占位句、
  P8 印「✓」指向范文），属预期表示差异。
- P8 印刷答案 vs 核心 P8（`p8.py compare`，§四）：CLEAN，keydiff 仅 [137, 138]（翻译题答案按读者语
  重定向为意大利语，预期差异）。
- 逐题复核要点（全部 150 题题干、选项、答案、简析均已核对）：
  - 填空/变位：Q1–6、Q11–20、Q34–38、Q56–64、Q70–78、Q94–100、Q101–111 全部重推正确，
    含 Q57 muchísimos、Q58 peor、Q59 mejor、Q60–64 现在完成时转换、Q104 visto（ver 不规则过去分词）。
  - 选择：Q7–10、Q21–24、Q39–42、Q47–51、Q65–69、Q83–93、Q113–128 选项与正文/事实一致，
    干扰项无第二正确答案（如 Q40 99,990 vs 209,000 词条/义项区分、Q42 «Trinidad» 周五 4 日、
    Q51/Q123 国王杯 1–3 日、Q91 3% 门槛）。
  - 配对：Q25–28、Q52–55、Q141–144 字母–释义全部正确（52→b、53→d、54→a、55→c；
    141→b、142→c、143→d、144→a）。
  - 判断：Q29–33、Q79–82 与正文一致（Q30/Q32 为 Falso，理由正确：El Gordo 22 日非 13 日；
    词典 10 月 30 日非 12 月 3 日；Q80 Falso：«Candy» 是 Rosalía 的，Judeline 唱 «Besito»）。
  - 造句/改写：Q43–46、Q133–136 语序与标点正确（Q46 间接疑问句保留 cuándo 重音、无问号）。
  - 翻译：Q127–128（西→意方向为 P8 A 组选择题，非翻译）、Q137–140：Q137「Martedì è
    l'Immacolata Concezione」、Q138「Lunedì facciamo il ponte a Madrid」、
    Q139「El escrutinio general es del 4 al 7 de diciembre」、
    Q140「Cada escaño tiene que contar」，四句翻译均正确。
  - 对话：Q145–149（décimo / cuesta / 22 / mercado / cierra）全部正确。
  - 阅读：Q129–132（Lucía 周日上午投票、Diego 周一桥假、标题 «Dos ciudades, un puente»）与 C 节
    短文一致。
- P8 复测说明：P8 综合测评复测 P1–P7 事实（如 Q40＝Q128、Q93＝Q127、Q83≈Q114、Q48≈Q124、
  Q125≈Q10），与核心版逐项同数，属「la gran prueba」复测设计，非重复出题缺陷。

## 四、机械门禁（独立重跑，全部通过）

| 门禁 | 命令 / 方法 | 结果 |
|---|---|---|
| freeze 差分 | `tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg --edition-svg production/2026-w50/2026-w50-es-it/svg` | rc=0；新增拉丁串 430（读者语讲解＋答案注释，预期内），新增 CJK 13 个全为 U+3000 表格分隔符；西班牙语正文冻结 |
| p8 extract（本版） | `tools/p8.py extract --p8 …/svg/p8-ejercicios.svg --total 150` | rc=0，150/150 |
| p8 extract（核心） | 同上，对 `core-es/svg/p8-ejercicios.svg` | rc=0，150/150（注：核心 P8 现为 fix3 重渲染完整版，非 KIT §7 所记旧陈旧版） |
| p8 compare | `tools/p8.py compare --core-p8 core-es/svg/p8-ejercicios.svg --edition-p8 …/svg/p8-ejercicios.svg --total 150` | rc=0，**CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，预期） |
| 几何遮挡审计 | `tools/occlusion_audit.py production/2026-w50/2026-w50-es-it/svg` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| 右缘溢出扫查 | `sweep_text_overflow.py`（B 组脚本，版列表改为仅 es-it 的副本） | **0 flags**（right>1890 或 y>2690） |
| print/web 文字层 | `pdftotext` 双 PDF ＋ PyMuPDF 逐页比对 | 各 48264 字节；逐页文字相同；PyMuPDF 各 96056 字节，逐页相同 |
| P8 最小字号 | PyMuPDF 取 P8 答案区 span | **10.125 pt**（≥ SOP §1.1 下限 9.75 pt，低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录） |
| 构建可复现 | 源码副本重跑登记表导出 | 8 张 SVG 与版内逐字节相同 |
| 残留中文扫查 | 全版 SVG / `.text.md` / 双 PDF 文字层 | 可见文本零中文；P1 SVG 仅有蛾标 `<title>Lucerna 三色蛾</title>`（非渲染元素，核心同款，PDF 文字层 0 汉字）；其余 CJK 均为 U+3000 分隔符 |

## 五、观察项（非问题，不阻碍定稿）

1. **版内无 `registry.json`**（见 §一 5b）：登记表内容已由源码重建核实为正确；缺文件不影响版面内容。
   兄弟版均有该文件，如需对齐可由后续同步轮补一份（非本轮校对改动范围）。
2. **核心 P8 的 Q137/138 答案键为中文**（「周二是圣母节。」「周一我们在马德里连休。」）：
   核心遗留状态；本版已正确重定向为意大利语，`p8 compare` CLEAN。非本版问题，记此备查。
3. **P8 复测与 P1–P7 事实重叠**（§三末）：核心同构设计，非缺陷。
4. **Q133 简析「Tempo, verbo dopo」**、Q46 简析「indirette.」、P7「«cuando» + futuro:
   il congiuntivo」等个别简析措辞极简，但意思正确、无歧义，非问题。

## 问题清单

- 阻碍级（Blocker）：0
- 须改级（Major）：0
- 建议级（Minor）：0
- 观察项：见 §五，共 4 项，均非问题。

## 门禁结果汇总

freeze rc=0 · p8 extract 150/150（本版与核心）· p8 compare CLEAN（keydiff=[137,138]）·
occlusion 0 flags（自检 OK）· 溢出扫查 0 flags · print/web 文字层逐页相同（48264 字节）·
P8 最小字号 10.125 pt · TO-FILL 22 处四处一致 · SVG 构建逐字节可复现。
