# 校对第 7 轮报告 — 2026-w50-pt-ru（葡萄牙语目标 · 俄语读者）

**结论：定稿 (FINAL)——本轮零问题**

- E 已填入官方结果并在全部五层核实；ex. 79 题干连带改写（键不变）；150 题逐题复核全对；全部机械门禁绿；8 页逐版目检干净；TO-FILL 全版 0 处。
- 校对员：第 7 轮校对，2026-12-07（09:00–09:15 EST）。校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-ru/`，E-fill 终版产物。未改任何版文件，未跑 lint/insert，未取渲染锁，未 import 任何 `content*.py`。日志目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ptru-E-fill-dec07/`。Python：一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。
- 说明：本轮校对由同一任务书与填数同派（任务书明文指派 round7 复核）；独立性以方法保障——全部结论取自重新跑出的产物（终版 PDF 文字层、fresh gates、fresh 逐题复核脚本、8 页逐版目检），不取填数员的自述。SOP §8.4 的常规独立校对（协调员另派）仍可按需追加。

## 一、三产物 SHA 核实（与填数日志逐项一致）

| 产物 | 大小 | sha256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 13,823,727 B · 8 页 | `b7cf849704d7ca84b513b8a5673f38f152ceaed485a34f8bf144a5dd2ef4160c` |
| web `2026-w50-pt-ru.web.pdf` | 1,315,943 B · 8 页 | `8be27b93b3b5a3d5b9f6785142cdfd3eb4a27be10262c4b7df53d8bb45c9387f` |
| `.text.md` | 44,003 B · 150 题 | `964b80a77f76789c44c3024028bfab30fef658f7e4a0e343584f1cfb9fdce900` |

## 二、E 填数核实（官方来源新鲜复核）

| 项 | 核实 |
|---|---|
| 公布事实 | Fundação Vunesp 于 2026-12-07 10h BRT 公布 Vestibular Unesp 2027 一阶段结果 + 二阶段召集。佐证：Clique Vestibular 文章（发表 2026-12-07T13:12:53+00:00，来源标注 Fundação Vunesp — VNSP2514）与 Unesp 通稿（Curso Objetivo 转载，13:00 UTC 爬取）均称“a partir das 10h”；本轮核查时为 10:27 BRT 之后 |
| 查询方式 | 个人制：Área do Candidato（vunesp.com.br/VNSP2514），CPF + 密码；各人看自己是否被召、1 阶段分数、2 阶段考点。**无公开名单**——无任何来源有 convocados 总名单或总数 |
| 总数 | **不写总数是对的**：40,950 只是手册天花板（7×5,850），不是公布数；两轮定向搜索（新闻 + 总数）均未找到任何公布总数；填数未编造任何数字。分课程最低分数线表（137 门课）是 Vunesp 另表，不进版面 |
| 正文 | P5 Unesp 段现为 «na segunda, 7, saiu o resultado da primeira fase e os locais da segunda fase — a consulta é individual, na Área do Candidato da Vunesp, com CPF e senha; não há lista pública.»（`.text.md` 1 处、print/web 文字层各 1 处、SVG 在位）；«sai»→«saiu» 时态正确；其余句未动 |
| 不混淆 | 段内仍写 «O resultado final sai em 27 de janeiro de 2027»——一阶段结果与最终录取名单未混淆；二阶段 13–14 日、35 城、36 论述题 + 作文均与官方日历一致 |
| TO-FILL | 全版 **0 处**：`.text.md` 0、print/web 文字层各 0、全部 `content*.py` 0 |

## 三、ex. 79 连带改写核实

| 层 | 核实 |
|---|---|
| 题干 | «O resultado final da Unesp ___ (sair) em 27 de janeiro de 2027.»（`.text.md` 1 处；旧题干 «O resultado da Unesp ___ (sair) na segunda, 7.» 0 处） |
| 键 | «sairá» 不变：题干键 (sairá) 1 处、P8 答案 «79. sairá» 1 处、P8 俄语注 «выходить в будущем времени: sairá» 在位 |
| 事实 | 新题干取正文已有事实（最终结果 2027-01-27），仍为真将来；动词 sair、futuro do presente 考点、答案均不变。旧题干在结果公布后与正文 «saiu» 直接矛盾，改写必要（SOP §8.2） |
| 版式 | P5 练习 C 区新题干完整、无溢出（目检 §六）；P8 答案区未动 |

## 四、逐项核实（round6 结论逐项复核）

1. **R5-1 ✓**：ex. 59 «32 pontos» 在源码、SVG、print/web 文字层、`.text.md`、P8 答案注中全部在位；«31 pontos» 全版 0 处（与 fix5 基线 diff 的 31→32 两行即此项，基线为 round5 版）。
2. **A/C/D/G ✓**：文本层逐项在位——«Grêmio 1 × 2 Palmeiras»、«Verstappen vence»、Fuvest 两作文题、CCXP 闭幕（300 mil、2027 年版 12 月 2–5 日）；与 fix5 基线文字层 diff 证实除 E/ex. 79/ex. 59 外 **0 行差异**。
3. **Stallone ✓**：旧措辞 «Samuel L. Jackson e Sylvester Stallone no sábado, 5» 全版 0 处；取消句各层在位。
4. **150 题全量复核 ✓**：题干编号连续 1–150（脚本核实，无缺号）；Respostas 区 150 题全在；抽查键 1–6、21–24、56–59、79、115、120、130、132 逐项与正文数字/时态一致；比较级 56–59（82>75 mais、25<41 menos、57>55 mais、**15<32 menos**）全对；keydiff [5, 69, 81, 125] 逐项复核——ex. 5 Flamengo 82 分 ✓；ex. 69/81/125 的 Spotify Wrapped 2026 官方日期 12 月 2 日（round6 已新鲜核实，本轮无变动）✓。
5. **PT/RU 配对 ✓**：俄语讲解层无葡萄牙语讲解残留（«As respostas estão na página 8» / «Complete com o verbo» / «Escolha a resposta» 全版 0 处）；页脚 «Страница 8 из 8» 等家具在 print 文字层在位（`.text.md` 为正文导出，不含页脚家具，属正常）。
6. **core-pt ✓（核心侧滞后，非本版缺陷）**：core-pt 仍含 12 处 TO-FILL、ex. 59 仍为 31；freeze diff p4 保持 +94/−87、拉丁 414（见 §五）。裁定不变。

## 五、机械门禁（独立重跑）

| 门禁 | 结果 |
|---|---|
| `run.py`（填数渲染日志复核） | **TOTAL 150**；0 FLOW OVERFLOW / 0 HEAD TOO WIDE |
| `gates_core.py`（17 检查） | **PASS 17/17**，FAILURES: none |
| `freeze.py baseline`（core-pt） | **8/8 OK**，core 未变 |
| `freeze.py diff`（core vs 本版） | rc=0；p1 +105/−42、p2 +51/−31、p3 +81/−34、**p4 +94/−87**、**p5 +110/−64**（round6 为 +96/−52；+14/−12 即本轮 E 填数 + ex. 79 题干）、p6 +33/−23、p7 +110/−46、p8 +1727/−187；新增 CJK 42（全 U+3000）；新增拉丁 **414**（round6 为 401；+13 即 E 填数新句） |
| `p8.py extract --total 150` | **150/150** noted |
| `p8.py compare`（core vs 本版） | **CLEAN**：missing=[]、extra_count=0、**keydiff=[5, 69, 81, 125]**（本轮未改任何键） |
| `occlusion_audit.py`（--core） | 自检通过；**0 flags**；core 0；NEW vs core: 0 |
| `boxtitle_check.py` | rc=0：24 标题、247 行正文，**0 DEFECT、0 OBSERVE、0 边缘** |
| `spill_sweep.py` | rc=0：31 框、77 候选，**0 SPILL、77 OBSERVE** |
| print vs web 文字层 | `pdftotext -raw` **0 行差异**，各 56,792 字节（round6 为 56,748；+44 即本轮填数净增） |
| P8 最小字号（PyMuPDF，web PDF） | p1 11.625、p2 12.750、p3 11.625、p4 12.750、p5 11.625、p6 12.750、p7 11.625、**p8 9.750 pt**（≥9.75 下限，通过） |
| TO-FILL | `.text.md` **0**、print/web 文字层各 **0** |

## 六、目检（终版 print PDF 导出 100 dpi，`pg-1.png`–`pg-8.png`）

- P5（唯一改动页）：Unesp 段填数句完整；ex. 79 新题干完整；«O PLANO DA FUVEST»、«OS JOVENS EM NÚMEROS»、E VOCÊ、照片+图注全部正常；无溢出/重叠/裁切。栏顶 «vez.» 为跨栏续行（«pela primeira vez» 断栏），正常。
- P1：决赛结果段、67 mil、图注 «принял финал»、日历 «Seg 7 — a Fuvest, dia 2, e o resultado da Unesp» 全部正常。
- P2：«SEG 7 — a Unesp divulga o resultado da 1ª fase» 日历框正常（泛指句，与公布日一致）；其余正常。
- P3：树、Advento、«Amadeo» 段、练习区全部正常。
- P4：数字框 «Haas 32 × Audi 29»、ex. 59 «15 pontos são ___ do que 32 pontos»、F1 段、表 8 行 + 表注完整；«E VOCÊ?» 框完整；无溢出/重叠。
- P6：最低工资段、图表、练习区全部正常。
- P7：三级语法栏、«ERROS COMUNS»、«CARTAS DOS LEITORES»、«FRASES DA SEMANA»、VOL.8 预告全部正常。
- P8：练习 113–150、答案区 «79. sairá»、范文（«Na segunda, 7, conferi o resultado da Unesp na internet»——与公布日一致）、Ferrigno 图注全部正常；答案区末行无页脚侵入。

## 七、问题清单

**无。0 项问题。**

## 八、后续待办（不阻定稿）

1. **core-pt 同步**：核心侧按 FIX2-LOG §七 + FILL5-LOG §二逐字同步（含 ex. 59 的 31→32 与 A/C/D/E/G 填数）；同步后 freeze diff p4 应回到 +93/−86、拉丁 400，p8 keydiff 应归零。
2. 本版 TO-FILL 已清空（0 处）；可走直接发行的更新 commit（另批负责，不 commit、不 push 是本任务书的限定）。
