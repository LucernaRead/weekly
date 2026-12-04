# 独立校对报告 — 2026-W50 pt-ko（第 3 轮，SOP §8.4；round2）

- 版次：`2026-w50-pt-ko`（pt × ko），核心 `core-pt` VOL.7，刊期 2026-12-07–2026-12-13
- 校对时间：2026-11-30 21:12–22:10 UTC
- 校对对象：fix1 重渲染成品 —— print PDF `A-Lucerna-VOL7.pdf` 15,900,957 B，SHA-256 `2d0b034d7feecbde7e3e9cc2931c4ac5c98d324ec0bd87c6e062f85b51f06d39`；web PDF `2026-w50-pt-ko.web.pdf` 1,348,313 B，SHA-256 `ca6ddc0086c19fe262fb731b41814e3ba7e0eb7f34e848855fba2d88c9b9544e`；均为 8 页，2026-11-30 21:09–21:10 UTC；`.text.md` 1047 行、42,016 B，SHA-256 `2f4f0bef2acaab38f93e40ebc94c1e0089271f18ded92ad3b746c8f3be276b86`（与 FIX1-LOG 一致）
- 结论：**未定稿 — 中等 2 项、轻微 1 项。修好后重渲染/重导出 + 从头再做一轮全量校对才能定稿。**（SOP §8.4：一整轮零问题才算定稿。）

## fix1 修复验证（全部在渲染成品上确认）

| 项 | 修复内容 | 验证结果 |
|---|---|---|
| M1 | P5「OS JOVENS EM NÚMEROS」数字框两句恢复葡文原句 | ✓ 通过。P5 卡片目检 + SVG 文本：`A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.` / `A Unesp tem 65.706 candidatos para 5.850 vagas.` / `A CCXP26 foi de quinta, 3, a domingo, 6.` 三句全为葡文；P5 全文无韩文残留。freeze removed 清单 P5 无此两句（见下文冻结复核）。练习 67/68 的 P8 简析仍为韩文。 |
| m1 | P2「PARA NÃO ERRAR」副标题 `실수하지 않는 법` | ✓ 通过。P2 卡片目检：副标题单行完整在米色框内，未压框边（KIT 实测 403.9pt / 框限 404.5pt）。 |
| m2 | `parcela` 两处 `월급의 일부` | ✓ 通过。P2 gloss `parcela: 월급의 일부`；P8 答案 25 `25. a — parcela = 월급의 일부 (a)`。 |
| m3 | `.text.md` 含 Answers 附录与图片说明 | ✓ 通过。1047 行；`## Answers` 附录 150 条，与渲染 P8 答案键逐条一致（仅 ex.46/150 因 SVG 换行提取所致，见下文）；`Foto:`/`Pintura:` 4 处 + P7 无前缀 credit 行 `Domínio público / Wikimedia Commons`（第 845 行）= 5/5；微标签全在：P2 日期标签 SEG 7 / TER 8 / SEX 18 / DOM 13、P4 `Sáb 28.11`/`Sáb 05.12`、P6 `31 AGO.`/`4,93%`、P7 引用页码 `(Página 3)`。 |
| n1 | P7 B2 桥接句 `크라제(à의 축약)` | ✓ 通过。P7 卡片目检 + SVG：`그리고 크라제(à의 축약)는 시간을 표시해요: «às 21h30»`。 |

## 新发现的问题

### R2-M1（中等）P8 简析 8 处漏译：ex.20/36/40/41/43/74/76/95 的简析仍是葡文原文

渲染 P8 上这 8 条答案的简析与核心版逐字相同、完全没有韩文（与 pt-zh-cn/zh-tw 的同源漏键是同一批题号）：

- 20. `cai — cair no presente (ele): cai`
- 36. `acender — acender = fazer a luz começar`
- 40. `acendeu — acender no passado (ela): acendeu`
- 41. `abriu — abrir no passado (ele): abriu`
- 43. `acendeu — acender no passado (ela): acendeu`
- 74. `chamada — chamada = a lista dos aprovados`
- 76. `começará — começar no futuro: começará`
- 95. `acompanha — acompanhar no presente: acompanha`

核查方法：渲染 P8 的 150 条答案与核心 P8 逐条比对，全版仅此 8 条与核心完全相同（其余 140 条均已译成韩文；ex.46 为整句韩文翻译，属预期 keydiff）。另用葡文残留词扫描（presente/passado/futuro/significa/lista 等）复核：除这 8 条外，19/77/93/94/96 等同类动词简析均为韩文（`começar, 현재형 (ele): começa` 等），109/112 的 «quando» 是被引用的目标语词本身，不算漏译。

根源（已定位）：`tables_ko.py` 的动词简析表是逐动词手工条目（第 106–148 行），覆盖了 começar/comparar/decidir/empatar/estrear/fazer/fechar/marcar/prever/receber/sair/terminar/vencer 等，**唯独缺失这 7 个字符串**（grep 计数均为 0）：`cair no presente (ele): cai`、`acender no passado (ela): acendeu`、`abrir no passado (ele): abriu`、`começar no futuro: começará`、`acompanhar no presente: acompanha`、`chamada = a lista dos aprovados`、`acender = fazer a luz começar`。缺条目 → transform 不替换 → 原样流入 P8。`tables_zh_cn.py` 同样 7 个全缺，解释了 pt-zh-cn/zh-tw 的同源漏键。

为什么机械门禁全都放过：`p8.py compare` 只比对答案键（keydiff=[46]，CLEAN）；`freeze.py diff` + `adjudicate_freeze.py` 只检查“被删的核心串是否为解说层”——这 8 条在两版完全相同，既不在 removed 也不在 added，冻结差分根本看不见；`gates.py` 不检查简析语言。本轮是我人工逐条比对 KO/CORE 两版 P8 答案才检出。**建议修复时补表后，另加一道“P8 简析韩文覆盖率”硬检查（逐条答案含韩文字符），否则同类缺条目仍会静默漏网。**

影响：韩文读者读到这 8 条简析时完全看不懂（占 P8 简析的 8/150，集中在 P2 现在时、P3 过去时、P5 未来时、P6 现在时四组动词填空的关键语法点上）。答案键本身全部正确，只是讲解层缺失。

### R2-M2（中等）`.text.md` 配对题 6 处释义错配：ex.52/53/54/55/141/142

`.text.md` 正文里的配对题行把“正确的键字母”配上了“错误的释义文字”：

| 题 | `.text.md` 所写 | 渲染版（PDF/SVG，正确） |
|---|---|---|
| 52. o rebaixamento | — b. os jogos de uma semana do campeonato | b = a queda para a Série B |
| 53. a rodada | — a. a queda para a Série B | a = os jogos de uma semana do campeonato |
| 54. o piloto | — d. o troféu do campeão | d = quem dirige o carro de Fórmula 1 |
| 55. a taça | — c. quem dirige o carro de Fórmula 1 | c = o troféu do campeão |
| 141. a taça | — b. o salário extra de dezembro | b = o troféu do campeão |
| 142. o 13º salário | — a. o troféu do campeão | a = o salário extra de dezembro |
| 143/144 | 正确（恰好对上） | — |

即：字母是对的（与 P8 答案键 b/a/d/c、b/a/c/d 一致），字母后的释义文字却是按列表顺序错位的。P2 的 25–28 因释义顺序与单词顺序恰好一致而未受影响。

根源（已定位）：导出器 `export_text50.py` 的 `match_set`（fix1 版 `scratch-pt-ko-fix1/export_text50_ko.py` 第 139–143 行）写的是 `f"{n}. {lefts[i]} — {k}. {rights[i]}"`——键字母 `k` 取自 registry（正确），释义却取 `rights[i]`（列表第 i 项），而不是键 `k` 指向的那一项。释义被打乱的配对题必然错配。

影响：PDF/SVG 渲染正确，P8 答案附录也正确；但网站直接把 `.text.md` 当作版面正文渲染，网站读者看到的配对题是错的。**同款 bug 也存在于 core-pt 与 pt-de 的 `.text.md`（逐行核对过，52–55 完全相同的 4 行错配）**，属共享导出器缺陷——修导出器后须全量重导受影响的版（本版 + 兄弟版），不只修本版一行。

### R2-n1（轻微）P1 词汇 gloss `pênalti` 韩文释义不准确

P1 gloss：`pênalti: 11미터 지점에서 차는 공`——“공”（球）指的是球，而 pênalti 是罚点球（踢的动作）。建议改为 `11미터 지점에서 차는 킥` 或 `페널티킥`。其余全部韩文 gloss（P1 título/taça/jogo único、P2–P6 各组、P7 桥接句、P8 全部已译简析）逐条核对无误。

## 150 题独立重推（SOP §8：逐题从题干 + 正文重推，与 P8 键比对）

- 题干来源：渲染 SVG（P1–P7）+ P8 渲染；答案键来源：渲染 P8（与 `.text.md` 附录交叉核对一致，仅 ex.46/150 因 SVG 换行提取属预期差异）。
- 结果：**150/150 答案键全部正确**，无一错键。含：P1 填空 1–6（quarta/52/6/2/81/57）与快问 7–10；P2 11–28；P3 29–46（含 ex.46 韩文整句翻译，正确）；P4 47–64（配对 52–55 按渲染版释义列表核对：b/a/d/c 正确）；P5 65–82；P6 83–100；P7 101–112；P8 113–150。
- 编号 1–150 连续，无缺重；TO-FILL 12 处与核心一致（print/web 各 12 个）。
- 动词填空组专项（Q75 教训）：全部 7 组（P2 现在时 16–20、P3 过去时 40–43、P4 过去时 60–64、P5 未来时 76–79、P6 现在时 93–96、P7 过去时 105–107、P7 将来虚拟 109–111）题干不定式与 P8 简析不定式逐组一致（vencer/marcar/empatar/terminar/começar/fazer/sair/prever/acompanhar/decidir/chegar/ganhar/ter）。**但其中 8 条简析本身未译成韩文（即 R2-M1），不定式一致不等于讲解已译。**
- P7「FRASES DA SEMANA」8 条引用逐条核对：与所标页码正文逐字一致（P1 标题、P1 1–0、P2 第二期、P3 第三支蜡烛、P4 标题、P5 同日、P6 最低工资、P3 57 米）。

## 事实核查

- 解放者杯决赛：Palmeiras 1–0 Estudiantes、Sosa 52 分钟、Centenário、11 月 28 日、第四冠（1999/2020/2021/2026）——CONMEBOL / FIFA / Opta 一致（本轮重新检索复核）。
- 卡塔尔 GP：Antonelli 夺冠、Bortoleto 第 10 名、Antonelli 已提前锁定 2026 年度车手总冠军——FIA 官方一致（本轮重新检索复核）；「在墨西哥夺冠」「GP do Catar no domingo, 29」一致。
- 日期/星期（`date`，America/Sao_Paulo）：11 月 27 日周五、28 日周六、29 日周日、30 日周一；12 月 2 日周三、3 日周四、4 日周五、5 日周六、6 日周日、7 日周一、8 日周二、9 日周三、10 日周四、11 日周五、12 日周六、13 日周日、14 日周一、18 日周五、20 日周日、21 日周一、25 日周五——文中全部日-星期配对一致（含干扰项：练习 9 C「no domingo, 27」——12 月 27 日确为周日；练习 119 B「20」——12 月 20 日确为周日）。下期预告 VOL.8 的日期也一致：12 月 15 日周二、16 日周三、17 日周四、20 日周日、21 日周一、25 日周五、26 日周六。
- 算术：1.621 × 1,0493 × 1,023 = 1.740,04 → 1.741 ✓；120/1.621 = 7,40% → 7,4% ✓；范文 85 词（80–100 区间）✓；头条 34 字符（≤56）✓。
- P8 练习 148 票价 R$ 189–798：仅见于该对话题本身，选项 798（>189）为唯一合乎区间逻辑的答案，键 A 可由题面自洽推出；该事实属核心版内容，核心已过 round2。

## 机械门禁独立复跑（本轮实跑，非引用 KIT）

- `gates.py`：**17/17 PASS**（`gates-proof2.log`）。
- `p8.py compare`：**CLEAN**，150/150 noted，missing=[] extra=0，keydiff=[46]（ex.46 整句韩文翻译，预期）。
- `occlusion_audit.py`：**0 flags**（自检阳性对照全触发）。
- `freeze.py diff`（`--json`，本轮人工逐条审 removed 清单，不采信 adjudicate 结论）：P1–P7 removed 149 项全部是解说层/家具（栏目说明、题干指示、词汇 gloss 葡文原文、图片说明葡文原文、P7 语法桥接句葡文原文、页脚/刊别），**无一句核心葡文正文丢失**；P8 removed 177 项全部是 P8 葡文简析/家具，无题干丢失；新增 CJK 3430 字全为韩文，**可见正文汉字 0 个**（8 个 SVG 逐个验过，moth 标志 `<title>` 元数据除外）。**冻结本身无问题；但 R2-M1 的 8 条漏译简析在两版完全相同，既不在 removed 也不在 added，冻结差分看不见——这是本轮人工比对才检出的盲区。**
- `check_final50.py`：**PASS**——8/8 页；词数 print==web：860/832/751/871/904/825/718/1704；multiset 相同；TO-FILL 12/12；P8 最小字号 10.125 pt。
- 栏头出框扫查（复用 `scratch-es-fanout-B/sweep_text_overflow.py`，仅改版次列表）：**0 flags**（right>1890 或 y>2690，`sweep-proof2.log`）。

## 8 张卡逐版目检

- P1：无溢出/重叠；头条、照片 + 韩文说明 + 署名、填空 1–6、快问 7–10 均正常。
- P2：`PARA NÃO ERRAR　실수하지 않는 법` 单行入框；gloss `parcela: 월급의 일부` 正确；练习 11–28 正常。（gloss 内 `월급` 拆成 `월/금` 两行是既有韩文换行行为，fix1 已注明，非缺陷。）
- P3：画作 + 韩文说明 + 署名；练习 29–46 正常。
- P4：足球表 8 行全；配对 52–55 释义列表顺序正确；比较级与过去时正常。
- P5：`OS JOVENS EM NÚMEROS` 三句全葡文（M1 修复目检确认）；照片 + 韩文说明 + 署名；练习 65–82 正常。
- P6：柱状图与「O CAMINHO」标签全；练习 83–100 正常。
- P7：三栏语法 + 桥接句 `크라제(à의 축약)`；8 条引用 + 页码；读者来信（葡文示例 + 韩文标签/披露）；《Os Lusíadas》图 + 韩文说明；下期预告正常。
- P8：练习 113–150 + RESPOSTAS 150 条 + 范文 + 图片均正常，无溢出；**但答案区肉眼可见 R2-M1 的 8 条葡文简析夹在韩文简析之中**（20/36/40/41/43/74/76/95）。

## 沿用裁决（round1 已裁定，本轮复核无变化）

1. 5 处图片说明译成韩文（署名保留葡文原文）——可接受。
2. P7 读者来信：示例 + VOL.8 顺延披露（葡文原文 + 韩文披露）——可接受。
3. P2「VOCÊ SABIA?」三句保留葡文、P6 数字框保留葡文——可接受。
4. P7 语法本论三段保留葡文——可接受（W49 先例）。

## 复核日志（本目录 `scratch-pt-ko-proof2/`）

- `KO2-*.txt` / `CORE2-*.txt`：8 页 SVG 可见文本抽取（`<text>` 级）
- `KO-print.txt` / `KO-web.txt`：print/web PDF 全文（pdftotext）
- `EX-TEXTMD.txt` / `ANS-P8RENDER.txt` / `ANS-APPENDIX.txt`：150 题题干与两版答案键
- `gates-proof2.log`：gates.py 17/17 PASS
- `p8-compare-proof2.log`：p8 compare CLEAN，keydiff=[46]
- `occlusion-proof2.log`：0 flags
- `freeze-diff-proof2.log` / `freeze-diff-proof2.json`：freeze 差分（P1–P8 removed 逐条已审）
- `check-final-proof2.log`：check_final50.py PASS
- `sweep-proof2.log` / `sweep-pt-ko.py`：栏头出框扫查 0 flags
- `KOREAN-LINES.txt`：韩文行抽取
