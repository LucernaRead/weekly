# W50 pt-it — FIX1-LOG（.text.md 导出修复）

- 版次：2026-w50-pt-it（葡萄牙语目标 × 意大利语读者），VOL.7，刊期 2026-12-07–2026-12-13
- 日期：2026-12-01；接续员 fix1
- 范围：**只修 .text.md 导出层**。print PDF（`A-Lucerna-VOL7.pdf`，11-30 15:24 版）与 web PDF 均未动、未重渲染、未取渲染锁。PDF SHA 与 KIT §3 一致（见 §5）。
- 依据：round1 校对报告 `proofread-round1.md`（3 项问题，全部在 .text.md 导出层，印品正确）；本地 SOP（commit 1462daca；git fetch 失败，以本地 SOP 为准）。
- 方法：修导出器本身 + 修验证脚本的两个缺陷 → 用修好的导出器从源码（`content*.py`）重生成 `.text.md` → 全文对照 print 文字层验证。**绝无手工贴补 `.text.md` 文本。**

## 1. 三项修复核验（全部通过）

| # | round1 问题 | 修复后核验 |
|---|---|---|
| D1 | `.text.md` P1 缺整框「A SEMANA EM DOIS TEMPOS」 | PASS。框头在第 65 行；两行正文齐全：`Sábado, 28: a final da Libertadores, Palmeiras × Estudiantes, às 17h, em Montevidéu — o Palmeiras é o tetracampeão.` / `Domingo, 6: a final da Copa, Grêmio × Palmeiras, às 16h, no Mané Garrincha — e a segunda fase da Fuvest, no mesmo dia.` |
| D2 | `.text.md` P6「O QUE OS NÚMEROS DIZEM」缺 4 行正文 | PASS。4 行齐全：`Dizem — o mínimo previsto para 2027.` / `Dizem — o aumento de R$ 120, ou 7,4%.` / `Não dizem — qual será o valor oficial.` / `Não dizem — o que o decreto vai decidir.` |
| D3 | `.text.md` 第 139 题「Os jogadores do Palmeiras」连续重复两次 | PASS。现为 `139. O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___ (Os jogadores do Palmeiras venceram o Estudiantes.)`，与 print P8 题干（空 + key）一致，无重复。 |

另：计数 `O TETRA` 1 行、`a taça` 11 行、`a vela` 14 行；5 条图注 + 出处；P7 金句页码 1/1/2/3/4/5/6/3——全部 PASS。

## 2. 根因（共享导出器同族问题）

导出器是 scratch 里的 `gen_textmd.py`（AST 遍历 `content*.py` 生成 `.text.md`，W49 格式）。D1–D3 的根因在上一轮共享导出器 fix1 已修（`.orig` 备份即含这些修复，本轮复现确认）：

- D1：`f.head` 的文章流标题（`A SEMANA EM DOIS TEMPOS`）在旧版里被当作练习小节头只记不发；修为按 `head3` 发出。
- D2：`O QUE OS NÚMEROS DIZEM` 的 4 行经 `for` 循环逐行到达（`end_iteration`），旧版直接丢弃；修为先收集、随 `Fonte:` 行一起发出。
- D3：旧版把 key 内联进填空（`___` 被 key 替换），第 139 题主语与 key 主语重叠造成重复；修为一律保留 `___ + (key)` 的 core 格式。

本轮重跑该版导出器（`repro.text.md`，与 scratch 内已有的 `2026-w50-pt-it.text.md.rerun-current` 逐字节一致）证实 D1–D3 已修，但验证仍 FAIL，剩三处新根因（本轮所修）：

1. **Fuvest 计划框编号行与题干编号冲突**（导出器，`flow_box` 的 `O PLANO DA FUVEST` 分支）：框内 5 条清单在源码里自带编号（`1. Confira o seu local de prova antes do domingo` 等，`content56.py:23-27`），旧版按 `para` 原样发出，行首 `N. ` 被题干计数误认为练习题，导致题干数 155 ≠ 150。修法：该分支改按 `bullet` 发出（与其他框一致），编号保留在行内（`- 1. Confira o seu local …`），内容一字未改。
2. **验证脚本附录正则漏首键**（`verify_fix1.py`）：附录行格式为 `**Página 1** — 1. quarta · 2. 52 · …`，首键跟在 `— ` 后，而正则只认行首或 `· `，于是每页首键（1、11、29、47、65、83、101、113）都被漏数，误报缺 8 键。附录内容本身一直是齐全的（round1 报告已核实 1–150 齐全；本轮用锚定解析独立复核：8 页、150 键、无重无缺）。修法：正则改为 `(?:^|· |— )(\d+)\.`。另：朴素解析 `(\d+)\.` 会多出 5 个假命中，均为 P8 附录行里以句号结尾的 key 值（`1 a 0.`、`… 6.`、`de 2026.`、`R$ 1.741.`、`1.741.`），锚定解析可正确排除。
3. **验证脚本 E 节排除表（EXCL）不全**（`verify_fix1.py`）：E 节是 print 正文与 `.text.md` 正文的词多重集对照；上一轮只排除了家具词的意大利语形式，漏了葡萄牙语形式与若干标注词，造成 E1/E2 各 18/21 个假残留。逐词 grep 裁定见 §4，全部为家具/样板/标注/设计性重复，无一处是真实丢内容。

## 3. 验证结论

`verify_fix1.py` 对装入版目录后的新 `.text.md`（对照 `print-fix1.txt`，即 `pdftotext -layout` 自 print PDF 提取、已验 md5 一致）**14/14 ALL PASS，rc=0**：

```
PASS D1 box head present / D1 box rows present (2) / D2 four doms rows present
PASS D3 no duplicated subject / D3 ex139 blank+key form
PASS O TETRA 1 line / a taça 11 lines / a vela 14 lines
PASS appendix keys 1..150 exactly (n=150) / exercise stems 1..150 exactly (n=150)
PASS 5 captions with credit / P7 quotes pages 1/1/2/3/4/5/6/3
PASS E1 no print body content missing from .text.md — {}
PASS E2 no .text.md body content absent from print — {}
RESULT: ALL PASS
```

完整日志：`scratch-pt-it-fix1/verify-fix1-final.log`。

防呆对照（证明验证门本身仍能抓错，非放水）：

- 修好的验证脚本跑**旧版** `.text.md`（11-30 15:52）：D1/D2/D3 全 FAIL、题干 155、E1/E2 大量残留——门仍有效。
- **旧版**验证脚本跑**新版** `.text.md`：D1–D3 与题干 PASS，但附录仍 FAIL（正则漏首键）、E1/E2 仍 FAIL（EXCL 不全）——证明本轮对验证脚本的两处修都是必要的，不是为过关而改分母。

## 4. E1/E2 逐词裁定（grep 核实，见 verify_fix1.py 的 EXCL 注释）

### E1——仅 print 有（全部为家具/样板，.text.md 按设计不重复）

| 词 | 来源（print 内 grep） |
|---|---|
| `notícia` | P1 栏目标签 `A NOTÍCIA In copertina`（导出器按设计丢弃该标签行；意语 `In copertina` 早已排除） |
| `exercícios` ×5、`esercizi` ×5 | 每页练习块头 `EXERCÍCIOS ESERCIZI DI PAGINA N`（P2–P6）+ P8 带头 `Esercizi e risposte`；.text.md 每页只发一次 `### Exercícios da página N`（E 节已剔除该行） |
| `risposte` ×12 | `Risposte a pagina 8 …` 指引条（P1 quiz 条 + P2–P6 各 1 条，`-layout` 版式有重复列）+ P8 带头 `Esercizi e risposte`；指向答案的样板条，答案本身由附录 C + `p8.py` 核验 |
| `quiz`、`lampo` | 框头 `QUIZ RELÂMPAGO Quiz lampo` 的意语 gloss；.text.md 只发葡语头 `Quiz relâmpago`（按设计） |
| `prima` ×1 | P1 quiz 条 `Leggi la prima pagina e scegli la risposta corretta`（其余 `prima` 两边均有对应） |
| `unica` ×1 | P8 §H 桥接句 `(senza risposta unica)`；P8 的 `f.bridge` 按设计丢弃，同一信息由第 150 题注册注 `(esercizio aperto — testo modello sotto)` 承载（见 E2 `aperto`） |
| `52`、`55` | P4 §B 范围标 `52–55.`（与已排除的 `25-28`、`141-144` 同类；其余 `52`/`55` 两边均有对应） |
| `vida`、`esporte`、`jovens`、`aprofundamento`、`língua`、`avaliação` | 各页双语带头（`VIDA Vita quotidiana`、`ESPORTE Sport`、`JOVENS Giovani`、`APROFUNDAMENTO In profondità`、`LÍNGUA Lingua`、`AVALIAÇÃO E RESPOSTAS Esercizi e risposte`）的葡语部分；.text.md 以 `## Página N — …` 发一次（E 节已剔除该行） |
| `dei`、`soldi` | P6 框头 gloss `La settimana dei soldi`（其余 `dei`/`soldi` 两边均有对应，如 P7 引文 `I soldi di dicembre` 与 gloss `l'aumento generale dei prezzi`） |

### E2——仅 .text.md 有（全部为 .text.md 侧标注/页眉/设计性重复）

| 词 | 来源（.text.md 内 grep） |
|---|---|
| `dal`、`al`、`dicembre`、`2026`、`150` | 周眉 `Settimana dal 7 al 13 dicembre 2026 · … · 150 esercizi`（cfg `weekline`；print 对应行为字母空距排版，已碎成单字） |
| `13` ×2 | 周眉 1 次 + P7 栏头重复 1 次（见下） |
| `semana`、`português`、`brasile` | P1 通栏 `TODA SEMANA EM PORTUGUÊS … Il portoghese che legge il Brasile`；print 里字母空距碎成 `SEM ANA`、`P ORT UGU ÊS`、`B ras i l e`（碎片 `sem`、`ana`、`ort`、`ugu`、`ês`、`ras` 早已排除） |
| `chiave` | 桥接标签 `Parole chiave｜…`（cfg `bridge_label`）；print 里 P1 桥接句无此标签、直接出正文 |
| `palavras` ×3、`texto` ×2、`do` ×3 | 词表前缀 `Palavras do texto: …` ×2（P3、P5）+ 范文标注 `(85 palavras)` ×1；词本身在 print 里随练习题出现 |
| `as`、`datas`、`pretérito`、`perfeito`、`futuro`、`subjuntivo`、`do`、`13`（各 1） | P7 三栏栏头按设计发两次（栏位处 `### A2 · O 13º e as datas` + 末页延期练习块前的分栏头 `A2　O 13º E AS DATAS`，B1/B2 同理）；print 里各只出现一次 |
| `aperto` | 第 150 题注册注 `(esercizio aperto — testo modello sotto)`；该注印在 P8 答案区，位于 E 节 print 截断点（`RESPOSTAS Soluzioni` 行）之后，故 print 侧不计入 |

## 5. 文件与校验

| 文件 | 校验 |
|---|---|
| 新 `.text.md`（已装入版目录） | `2026-w50-pt-it.text.md` · **40,951 B** · sha256 `723a66146fcda3331cc52ea604639a920b34b959587812c51d8f214823588693` · 797 行 · 397 blocks · 150 exercises |
| 旧 `.text.md`（11-30 15:52，已替换） | 38,552 B · sha256 `8771735531f0358186764571d087b1dfdd6e710f3238d90c64a5df2b12328b87`（副本存 scratch：`2026-w50-pt-it.text.md.orig`） |
| print PDF（未动） | `A-Lucerna-VOL7.pdf` · 13,534,763 B · sha256 `f1a129ad6877973704e218c9fd9f93120434c47011638a215b2c79ce4de08a9c` |
| web PDF（未动） | `2026-w50-pt-it.web.pdf` · 1,047,344 B · sha256 `674e6175a044796b8864fd7552ab2df03ca957326bf56907913bbe2022eea8a0` |
| 修复后的导出器 | `scratch-pt-it-fix1/gen_textmd.py`（修前备份 `gen_textmd.py.orig`；与 rerun 版的唯一差别是 Fuvest 计划框 5 行改 bullet，见 §2.1） |
| 修复后的验证脚本 | `scratch-pt-it-fix1/verify_fix1.py`（修前备份 `verify_fix1.py.orig`；改动：附录正则 + EXCL 补齐 + 注释） |
| 配置 | `scratch-pt-it-fix1/cfg_it.json`（未动；注：无 `answers_note`，故 `Risposte a pagina 8 …` 指引条按设计不进 `.text.md`） |
| print 文字层 | `scratch-pt-it-fix1/print-fix1.txt`（`pdftotext -layout` 自 print PDF 提取，本轮重提 md5 一致：`4a135fadee822379d4364a3b6cd4ff9f`） |

复现命令（Python 一律用 `tools/venv/bin/python`）：

```bash
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
SCR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-it-fix1
ED=/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-it
$PY $SCR/gen_textmd.py $ED 2026-w50-pt-it $SCR/cfg_it.json $SCR/2026-w50-pt-it.text.md.fix1
$PY $SCR/verify_fix1.py $ED/2026-w50-pt-it.text.md $SCR/print-fix1.txt   # ALL PASS
```

## 6. 未动项（填数轮处理，不列为本版问题）

- R3-n1、M9、core-pt `.text.md` 6 行错配——round1 已裁决，填数轮统一处理。
- 未重渲染、未取渲染锁、未动其他版、其他周；未跑 `lint --write`、未 `git add`、未 `git push`（fix1 只换版目录内 `.text.md` + 本 LOG + KIT，入仓由协调员走正常流程）。
- 本版仍待 round2（复核 `.text.md` 后定稿）——由协调员另派。

## 7. 变更记录（scratch 内文件）

- `gen_textmd.py`：新增（修前为 `gen_textmd.py.orig`）；`flow_box` 的 `O PLANO DA FUVEST` 分支改发 bullet。
- `verify_fix1.py`：已修（修前备份 `verify_fix1.py.orig`）；附录正则 + EXCL 补齐 + 注释。
- `2026-w50-pt-it.text.md.fix1`：本次重生成件（与已装入版目录的文件同 SHA）。
- `verify-fix1-final.log`：装入后最终验证日志（ALL PASS）。
- `repro.text.md`：修前复现件（与 `2026-w50-pt-it.text.md.rerun-current` 逐字节一致，证实上一轮重跑件即出自 `.orig` 导出器）。
