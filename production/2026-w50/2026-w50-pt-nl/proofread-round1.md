# PROOFREAD — ROUND 1 — 2026-w50-pt-nl

**未定稿 — 9 个问题（6 major + 3 minor）**

**版次：** 2026-W50，刊期 2026-12-07–2026-12-13 · VOL.7 · 目标语葡萄牙语，读者荷兰语
**校对员：** 独立首轮（proof1）· **日期：** 2026-12-01
**校对对象（SHA-256 与任务书核实一致）：**
- print PDF `A-Lucerna-VOL7.pdf` · 13,538,113 B · 8 pp · sha256 `3c5425bb1d815e99e6aa6ccb34535b5653989fc14c72798b09d9753f2277c740`
- web PDF `2026-w50-pt-nl.web.pdf` · 1,050,678 B · 8 pp · sha256 `a58ec73000de13d6e4c6de5cb1e611b81202900c2bda0d67c7e10974d3ddc6aa`
- `.text.md` `2026-w50-pt-nl.text.md` · 38,570 B · 685 行 · sha256 `82a7d8ccf483967c3a8250323a05f983634b82dcfb3c0ee66b4fff806e21a691`
- 8 SVG（`svg/`）+ 8 PNG 卡（`cards/`）+ `WEEKLY-KIT.md` + `ABSTRACT.txt`
- 对照基线：`core-pt` 同期产物（其 round2 结论为零问题；本轮凡与 core 逐字相同的葡萄牙语正文/题干/答案键，复核链见 §3）

**方法：** 8 SVG 逐节点提文本并与 core-pt 逐行 diff；`.text.md` 全文精读 + 与 print/SVG 双向子序列比对，并与 core-pt `.text.md` 逐项对照（区分 nl 专属丢失与共享导出器行为）；150 题逐题读过题干与 P8 键；日期星期 `date -d`（America/Sao_Paulo）逐项核验；算术重算；机械门禁独立复跑；8 卡逐张目检。本轮只读核验，未改任何版文件。

---

## 1. 问题清单

### M1（major）— `.text.md` 丢失 P1 整个「A SEMANA EM DOIS TEMPOS」框

print P1 右下中栏有此框（SVG `p1-capa.svg` y=1899–2174，卡片目检确认在版）：

> **A SEMANA EM DOIS TEMPOS**
> Sábado, 28: a final da Libertadores, Palmeiras × Estudiantes, às 17h, em Montevidéu — o Palmeiras é o tetracampeão.
> Domingo, 6: a final da Copa, Grêmio × Palmeiras, às 16h, no Mané Garrincha — e a segunda fase da Fuvest, no mesmo dia.

`.text.md` 全文无此框（无 "DOIS TEMPOS"、无 "17h"、无第二项）。core-pt `.text.md` 第 145–149 行有此框全文——是 nl 导出器专属丢失，不是共享行为。丢失的是正文内容（含 Libertadores 决赛 17h 开球时间这一事实），不是家具。

### M2（major）— `.text.md` 丢失 P6「O QUE OS NÚMEROS DIZEM」框的 4 行

print P6 下部右框（卡片目检确认在版）：

> **O QUE OS NÚMEROS DIZEM**
> Dizem — o mínimo previsto para 2027.
> Dizem — o aumento de R$ 120, ou 7,4%.
> Não dizem — qual será o valor oficial.
> Não dizem — o que o decreto vai decidir.

`.text.md` 只有合并行 "O que os números dizem: Fonte: projeto de Orçamento de 2027 — o valor oficial sai por decreto, em dezembro."，4 行 Dizem/Não dizem 全丢。core-pt `.text.md` 第 713–720 行有此框全文——nl 专属丢失。

### M3（major）— `.text.md` 丢失全部练习说明行

core-pt `.text.md` 保留的说明行，在 nl `.text.md` 里对应的荷兰语版全部缺失（全文 grep 为 0）：

| 位置 | print 里的荷兰语说明行（SVG/卡片均在版） |
|---|---|
| P1 quiz | Lees de voorpagina en kies het juiste antwoord · Antwoorden op pagina 8 |
| P2–P7 每页练习头 | Antwoorden op pagina 8（×6）· Vragen kunnen niveaus mengen; zoek op nummer（×6） |
| P2–P5 | Lees de tekst op pagina N en kies het juiste antwoord（×5） |
| P2 | Vul in met het werkwoord in de tegenwoordige tijd. · Gebruik de getallen van pagina 1 en 2. |
| P3 | Gebruik de woorden uit het kader. · Vul in met het werkwoord in de verleden tijd (pretérito perfeito). · Zet de woorden in de juiste volgorde. |
| P4 | Vul in met de juiste vorm van de vergrotende trap. · Vul in met het werkwoord in de verleden tijd (pretérito perfeito). |
| P5 | Gebruik de woorden uit het kader. · Vul in met het werkwoord in de toekomende tijd (futuro do presente). |
| P6 | Kijk naar de twee kaders hierboven en kies het juiste antwoord. · Vul in met de juiste vorm van het werkwoord. · Gebruik de woorden uit het kader: mínimo · previsão · decreto · reajuste |

core-pt `.text.md` 对应位置保留葡萄牙语原版说明行（"Leia o texto da página 2…"、"Complete com o verbo no presente."、"As respostas estão na página 8" 等）——nl 专属丢失。读者在网站正文里读练习时拿不到任何做题说明。

### M4（major）— `.text.md` 丢失全部练习小节标题、栏目标题与 kicker

core-pt `.text.md` 保留、nl `.text.md` 缺失（荷兰语版与冻结葡萄牙语版均无）：

- **P2–P7 练习小节标题（全部）：** A COMPREENSÃO · B O PRESENTE · C COMPLETE COM OS NÚMEROS · D AS PALAVRAS（P2）；A COMPREENSÃO · B AS PALAVRAS DO TEXTO · C O PRETÉRITO PERFEITO · D CONSTRUA AS FRASES（P3）；A COMPREENSÃO · B AS PALAVRAS · C COMPARATIVOS · D O PRETÉRITO PERFEITO（P4）；A COMPREENSÃO · B AS PALAVRAS DO TEXTO · C O FUTURO DO PRESENTE · D VERDADEIRO OU FALSO（P5）；A LER OS GRÁFICOS · B COMPREENSÃO · C OS TEMPOS DO TEXTO · D AS PALAVRAS DA PROVA（P6）；A2/B1/B2 三栏标题（P7 正文小节标题本身在，但练习部分无小节切分）。
- **P8 栏目标题：** print 是冻结葡萄牙语大写标题（A COMPLETE AS FRASES · B PERGUNTAS GERAIS · C LEIA E RESPONDA · D CONSTRUA AS FRASES · E REESCREVA · F AS PALAVRAS DA SEMANA · G NA BILHETERIA · H ESCREVA VOCÊ），core-pt `.text.md` 原样保留；nl `.text.md` 改写为荷兰语意译标题（A · Zinnen aanvullen · B · Algemene vragen · C · Lees en beantwoord · D · Zinnen vormen · E · Herschrijf · F · De woorden van de week · G · Bij het loket · H · Schrijf zelf）——这些荷兰语标题在 print 里不存在，`.text.md` 与 print 不一致。
- **Kicker/标签行：** "TODA SEMANA EM PORTUGUÊS"（P1 眉题，core `.text.md` 第 11 行有）；"AGORA VOCÊ" + 荷兰语 "Jouw beurt"（P1 练习框标题）；"Het minimumloon van 2027, in cijfers"（P6 眉题；core 有 "NÍVEL B2 · O mínimo de 2027, em números"）；"Três níveis, três ferramentas" / "Drie niveaus, drie instrumenten"（P7 眉题）；"De grote toets van de week + alle antwoorden"（P8 副标题；core 有 "A grande prova da semana + todas as respostas"）；"De zinnen van de week"（P7 "FRASES DA SEMANA" 的荷兰语副题，`.text.md` 只留了括号部分）。

### M5（major）— P1「IN HET KORT」标题溢出框右缘

print P1 右下 "EM POUCAS PALAVRAS" 框：冻结标题后并列追加荷兰语副题 "IN HET KORT"，合计宽度超出米色框。`tools/boxtitle_check.py`：`P1 [BODY] DEFECT over=+13.1px (right)`，core 对应项为 -22.0px（框内有余量）——nl 回归。PyMuPDF 在 print PDF 上独立量测："IN HET KORT" span 右缘 x=1407.9 pt，框 rect 右缘 x=1396.5 pt（即页面右边距），**超出 11.4 pt**；卡片目检可见标题字伸出米色框、贴到页右缘。修法：缩短副题或移至下一行，不得只压字号。

### M6（major）— P7「Veelgemaakte fouten」标题溢出框右缘

同类缺陷，P7 右上 "ERROS COMUNS" 框：`boxtitle_check.py`：`P7 [BODY] DEFECT over=+22.1px (right)`，core -22.0px。PyMuPDF 独立量测："Veelgemaakte fouten" span 右缘 x=1414.7 pt，框 rect 右缘 x=1396.5 pt，**超出 18.2 pt**；卡片目检可见 "fouten" 伸出米色框外。修法同 M5。

### m1（minor）— `.text.md` 自加了 print 里没有的 "Kernwoorden｜" 标签

`.text.md` 第 35 行："*Kernwoorden｜título — de prijs…*"。print P1 词汇表无此标签（SVG 全文 grep "Kernwoorden" 为 0），core-pt `.text.md` 词汇表行也无标签。属 `.text.md` 单方面加词，不影响阅读但与 print 不一致。

### m2（minor）— P8 答案简析 78/79/94 把 "sair/sairá" 译作 "vertrekken"

- 78. sairá — vertrekken in de toekomende tijd · 79. sairá — vertrekken in de toekomende tijd · 94. sai — vertrekken in de tegenwoordige tijd
- 三句里的 "sair" 都是"公布/出台"义（"A primeira chamada ___ (sair)…"、"O resultado da Unesp ___ (sair)…"、"O valor oficial ___ (sair) por decreto"），荷兰语应为 "verschijnen/uitkomen"；"vertrekken" 是"离开/出发"，会误导学习者。答案值本身无误。

### m3（minor）— `.text.md` 第 139 题复写主语，读作笔误

`.text.md` 第 635 行："139. O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras Os jogadores do Palmeiras venceram o Estudiantes."
core-pt `.text.md` 为 "139. … → Os jogadores do Palmeiras ___ (Os jogadores do Palmeiras venceram o Estudiantes.)"（保留填空线 + 括号答案）。nl 导出器把 E 组（137–140）答案直接内联、不留空不加括号，139 题因此主语重复两遍。137/138/140 内联后读着尚通，唯 139 题复写明显。print 本身无此问题（P8 题干为 "→ Os jogadores do Palmeiras ___"）。

---

## 2. 已核验通过的部分

### 2.1 葡萄牙语核心层冻结无改动
8 SVG 与 core-pt 逐行 diff：全部差异均为讲解层荷兰语化（眉题/副题、词汇表、说明、图注、练习动词、P8 答案简析、页眉页脚），葡萄牙语正文、标题、题干、表格数字、TO-FILL 标记逐字相同。`tools/freeze.py diff` 复跑结果与 KIT 一致：445 新增拉丁串（荷兰语讲解）、42 新增 CJK 全为 U+3000 分隔符；唯一被替换的长串是 P1 图注（荷兰语重写）。P5「OS JOVENS EM NÚMEROS」数字框三行保持葡萄牙语原文（已裁决）。

### 2.2 150 题逐题复核
- 编号 1–150 连续无缺重（`p8.py extract --total 150` = 150/150；`.text.md` 题干↔答案键脚本交叉核对 150/150 一致，0 实 mismatch）。
- `p8.py compare`（core vs nl）：**CLEAN**，missing=[] extra=0 keydiff=[]——P8 印刷键 150 个答案值与 core 逐字相同。
- 题干与 P8 键在 `.text.md` 全文 + SVG diff 中逐题读过；答案正确性链：core round2 已逐题验算（本版题干/键值与 core 相同）+ 本轮对可独立重算项重算：R$ 1.621 × 1,0493 × 1,023 = R$ 1.740,04（→R$ 1.741）；R$ 120 / R$ 1.621 = 7,40%；范文 85 词（86 含破折号、84 再去 "×"，均在 80–100 内）；P1 头条 34 字（≤56）。
- 词汇配对（25–28、52–55、70–75、97–100、141–144）映射全对；P7「本周金句」8 句均为本期原文逐字引用、页码全对；P7「易错诊所」4 条全对。

### 2.3 荷兰语讲解层
逐项对照葡萄牙语正文：词汇表 6 页 ×5 词，词头均真实出现在正文；荷兰语译文准确（抽查要点见 §2.4）；无葡萄牙语讲解残留——全文 grep "As respostas estão na página 8"、"Complete com o verbo" 等为 0（命中项均为冻结的葡萄牙语题干/栏目标题，与 pt-de 等姊妹版惯例一致）；P7 读者来信明确标注非真实来信、无编造；P8 栏目副题与说明均为荷兰语。

### 2.4 事实与日期星期
`date -d`（America/Sao_Paulo）逐项核验：28/11 周六、29/11 周日、30/11 周一、2/12 周三、3/12 周四、5/12 周六、6/12 周日、7/12 周一、8/12 周二、9/12 周三、10/12 周四、11/12 周五、12/12 周六、13/12 周日、14/12 周一、15/12 周二、16/12 周三、18/12 周五、20/12 周日、21/12 周一、25/12 周五、26/12 周六、2027-01-03 周日、2027-01-06 周三、2027-01-26 周二、2027-01-27 周三、2027-02-11 周四——与正文、练习、P8 键及荷兰语译文中的星期全部一致；"Qui 10 — faltam 15 dias para o Natal"（10→25 日 = 15 天）✓；Fuvest/Unesp/13 首都/57 米圣诞树/Sosa 52'/R$ 1.741 等事实沿用 core round2 的外部核验结论（本版未改动）；无国际政治内容。

### 2.5 `.text.md` 未丢失的同类项（pt-zh-cn M6/M7 对照）
逐项对照 print 侧：配对词（P2 25–28、P4 52–55、P5 70–75、P6 97–100、P8 141–144）全在；5 张图注全在（P1 Garrincha、P3 Honthorst、P5 图书馆、P7 《卢济塔尼亚人之歌》、P8 Rua 25 de Março）；表格/时间线全在（P1 数字框、日历、目录；P2 资金周时间线；P3 降临主日；P4 足球周；P6 数字路径与数字表）；目录标签格 "Nesta edição" 在。M6/M7 类丢失在本版未复现——但 M1–M4 是同族的另一批丢失（见 §1）。

### 2.6 ABSTRACT.txt
单行荷兰语，事实与本期一致：Copa 决赛 Grêmio × Palmeiras、Palmeiras Libertadores 四冠、第 38 轮、Fuvest/Unesp 第二阶段、13º 第二期、Ibirapuera 圣诞树、预期最低工资 R$ 1.741、150 练习、A2–B2、答案第 8 页。无本期外事实。

### 2.7 TO-FILL
12 个标记（P1 ×2、P4 ×6、P5 ×4），与 KIT 一致；无一处预写比分/胜者/日期（与 core 逐字相同）；P4 注明"本期截稿 11 月 30 日，12 月 2/6 日比赛尚未进行"。

### 2.8 机械门禁（独立复跑，输出见 scratch）
| 门禁 | 结果 |
|---|---|
| `tools/freeze.py diff`（core vs nl） | 445 新增拉丁串 / 42 新增 CJK（全 U+3000），与 KIT 一致 |
| `tools/p8.py extract --total 150` | PASS — 150/150 |
| `tools/p8.py compare`（core vs nl） | CLEAN — missing=[] extra=0 keydiff=[] |
| `tools/occlusion_audit.py` | PASS — selftest OK，0 flags（core 0，NEW vs core 0） |
| `tools/boxtitle_check.py` | **2 DEFECT**（M5、M6）— 24 titles，228 body lines |
| `tools/spill_sweep.py` | PASS — 31 boxes，0 SPILL，76 OBSERVE |
| P8 最小字号（PyMuPDF，web PDF p.8） | **9.750 pt**（≥9.75，SOP §1.1 让步下限；KIT 值确认） |
| print vs web 文字层 | pdftotext 各 105,048 字节，diff 0 行；web PDF 1,050,678 B < 7 MB |
| 页脚 | `Pagina N van 8`，8/8 |

### 2.9 8 卡逐张目检
P1–P8 逐张看过：无溢出（除 M5/M6 两处标题）、无重叠、无压页脚、无截断句、无孤儿标题；5 图均在版且无裁切问题（Honthorst 人像完整、《卢济塔尼亚人之歌》1572 年版完整、Rua 25 de Março 完整、Garrincha 体育场完整、图书馆完整）；"VOL.7"、刊期、页眉页脚、级别徽章全对。P3 词汇框单行含 "Natal"（core round1 M1 修正确认在版）；P4 "OS NÚMEROS" 含 "Palmeiras, 74 pontos"（core round1 m7 修正确认在版）。

---

## 3. 已裁决项（本轮未再列为问题）

- P5「OS JOVENS EM NÚMEROS」数字框三行在所有版保持葡萄牙语原文——本版如此，符合裁决。
- R3-n1（复仇者 17→16 日）由填数轮统一修，不在本版修法范围——本版 P3/P7 仍写 17 日，未列为问题。
- core-pt `.text.md` 6 行错配属导出器问题，不列为本版问题——本轮 M1–M4/m3 是 nl `.text.md` 自身的丢失/错误（core `.text.md` 有对应内容），与该裁决无关。

## 4. 非阻塞备注（不计入问题数）

1. 与 core 共有的导出器行为（core `.text.md` 同样如此，不作本版问题）：P8 答案简析在 `.text.md` 里压缩为 "N. 答案 · …"（无逐条简析）；每道填空题前的 "Vul in"/"Complete" 小标签未入 `.text.md`；"Ligue a palavra à definição"/"Combineer de woorden" 指示行未入 `.text.md`；P8 头注 "Een korte toelichting per antwoord" 未入 `.text.md`。修导出器时宜与 M1–M4 一并处理。
2. `assets/CREDITS.md` 首行仍写 "VOL.6 (PT core, W49)"，是 W49 遗留文本；本期 5 图的授权与署名以 KIT §6 与各页图注为准，读者面无影响。
3. 填数轮（TO-FILL A–G）完成后按 SOP §8.4 须重渲染并从头再做一轮全量校对；本轮结论只针对当前 12 个 TO-FILL 标记版。

## 5. 修复指引（给构建者）

1. 修 `.text.md` 导出器（或补 `.text.md`）：补回 M1 两框、M2 四行、M3 全部说明行、M4 全部小节标题/kicker/标签；m1 去掉自加的 "Kernwoorden｜"；m3 把 137–140 恢复为空白 + 括号答案（与 core 格式一致）；m2 把 78/79/94 的 "vertrekken" 改为 "verschijnen"（或 "uitkomen"）。
2. 修 P1/P7 两个溢出标题（M5/M6）：缩短荷兰语副题或换行，不得只压字号；重渲染后复跑 `boxtitle_check.py` 至 0 DEFECT。
3. 修复后整期重渲染，按 SOP §8.4 从头再做一轮全量校对（round 2），零问题方可定稿。

## 6. 工作记录

- 方法与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-nl-proof1/`（`WORKLOG.md`、`freeze-nl-proof1.*`、`p8-*-proof1.*`、`occlusion-nl-proof1.*`、`boxtitle-proof1.log`、`spill-proof1.log`、`subseq2-report.txt`、`textmd-vs-print.txt`、`print.txt`、`web.txt`、`nl-*.svg.txt`、`pt-*.svg.txt`、裁图 `crop-p1-capa.png`/`crop-p7-lingua.png`）
- 未改动任何版文件；未 commit/push；未跑 insert.py / lint --write；未取渲染锁。
