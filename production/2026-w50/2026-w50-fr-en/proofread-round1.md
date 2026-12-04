# 校对报告 — 第 1 轮（独立校对）· W50 fr-en

- **版本**：2026-w50-fr-en（法语目标语 × 英语读者母语），VOL.7，刊期 2026-12-07–2026-12-13
- **校对员**：独立校对员（第 1 轮，怀疑视角）
- **校对日期**：2026-11-30（UTC 12-01 02:00 前后）
- **校对对象**：`production/2026-w50/2026-w50-fr-en/`（SVG + 印刷 PDF + 网页 PDF + `.text.md` + `ABSTRACT.txt` + `WEEKLY-KIT.md`）
- **对照核心**：`production/2026-w50/core-fr/`（印刷 PDF SHA-256 `83d3d476480d1351795f309dc870f12e79e943f934f7071f231d18975b6ce760`，与任务简报一致；核心 round3 已定稿）
- **SOP**：`SOP.md` 本地版 commit `1462daca`（git fetch 隧道断，以本地版为准），已通读全文再动手

## 结论：未定稿

本轮全量校对发现 **2 项印刷可见的实质错误**（均在英语讲解层，P6 一处、P8 一处），另有 **1 项未印出的源文件潜错**与 **1 项观察**（见下）。按 SOP §8「一整轮全量校对零问题才算定稿」，本版**未定稿**，不得交付。修复后须改构建源码、整期重渲染、**从头再做一轮全量校对**（SOP §8.4）。

---

## 一、问题清单

### 阻塞问题（2 项，印刷可见，必须修复）

**D1 — P6「LES PHRASES DES JOURNAUX」：法语句子的英语译注译错（严重：教错程序步骤）**

- 印出文字（P6 卡面与印刷 PDF 文字层均已确认）：
  > « Le texte part en commission mixte. » — The bill goes back to the Assembly.
- 错误：「partir en commission mixte」是“提交（前往）混合委员会”，而 “goes back to the Assembly”（回到国民议会）是另一个程序步骤（新读 / navette 的下一站）。两者方向相反。
- 证据：同一版 NOTE 框对「une nouvelle lecture」的译注 “the bill goes back to the Assembly” 是正确的——说明两个不同步骤的译注被混淆了；P6 正文亦写明 “Si la commission mixte paritaire de décembre échouait, l'Assemblée reprendrait le texte”（只有 CMP 失败后议会才重新接手），进一步证实引句的译注错误。
- 根源：核心版 `core-fr/expl.py` 第 133 行 `box_senat` 本身就是 “Le texte repart à l'Assemblée.”（核心版中文版的同一注记亦错）；fan-out 翻译忠实转写了核心的错误值。**这是核心版遗留错误在本版的如实呈现，不是翻译新增的错**——但印在本版上就是本版的错。
- 修复建议（只改本版 `expl.py` 的 `box_senat`，不改核心法语正文）：改为 `The bill goes to the joint committee.`
- 另须知会核心线：核心版中文版 `box_senat` 同样有错，需核心另行修正；本版修复不依赖核心修正。

**D2 — P8 答案 Q72 注记与题干不符（中度：答案注记教错内容）**

- 印出文字（P8 答案区已确认）：
  > 72. aller (Go to the cinema)
- 题干（P5）：「Pour voir la soirée, on peut ___ au Futuroscope.」——说的是去 Futuroscope 看 Miss France 晚会，不是去电影院。“Go to the cinema” 与本题句子无关。
- 根源：核心版 `core-fr/expl.py` 第 284 行 `n_fill5f` 本身就是 “Aller au cinéma”；fan-out 忠实转写。同样是核心版遗留错误。
- 修复建议（只改本版 `expl.py` 的 `n_fill5f`）：改为 `Go to Futuroscope`（或 `aller = to go`）。

### 潜错（1 项，未印出，不阻塞本次印刷，但须随 D1/D2 一并修掉）

**L1 — `expl.py` 的 `n_gp3`（未印出）**

- 值：`four tenses: choisir`。Q99 的语法点是四个**不定式**（gagner, voter, s'illuminer, choisir），不是四个“时态”。核心版 `gp3`（“four infinitives”）与法语原文 “quatre verbes à l'infinitif” 都是对的，只有 `n_gp3`（核心版为 “quatre temps”）是错的。
- 未印出：`p8.py extract` 的印出注记集 121/150 中不含 Q99，`print.txt` 全文检索 “four tenses” 为 0 处，`.text.md` 中亦无——读者不可见。
- 修复建议：改为 `four infinitives: choisir`，与 `gp3` 一致，免得日后注记设计一变就把错误印出来。

### 观察（1 项，不阻塞，记入此处供协调员裁定）

**O1 — 6 个 NOTE 词头未在正文原样出现（核心版冻结内容，本版未新增）**

- 词头：P2 `une revalorisation`、`un coup de pouce`、`la collecte`；P4 `un quintuplé`、`un corner`（NOTE 框）；P5 `nommé`。这 6 个词只出现在各自的 NOTE/词表/练习题内，正文用的是近义说法（如 “le Smic a augmenté” 而非 “revalorisation”；“les cinq buts” 而非 “quintuplé”；“éliminé / ont voté” 而非 “nommé”）。
- 核查：已用 SVG 文本节点逐个定位确认；6 个词的法语词头与核心版 `expl.py`（g2/g4/g5 及 NOTE 框）逐字相同，核心 round3 在此状态下定稿（零问题）。英语译注本身全部译得准确。
- 定性：属主题词汇教学（注释词紧扣文章主题而非逐字复现），且为冻结核心内容，fan-out 无权改法语词头；本轮不作阻塞项。如协调员按 SOP §8.1 字面严格执行，须由核心线另行定夺，本版不等待。

---

## 二、逐项核实通过的内容

### 1. 150 题逐题独立重推

- 149 题答案逐题重推正确（Q150 为开放写作题，有范文与评分点，无唯一答案）；编号 1–150 连续、无缺号、无重号（`bslib4.REG` 核验：150 条，缺号 []，重号 []）。
- 分布：按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23（REG 核验，与 KIT 一致）。
- 五组配对题逐一核对 SVG 内释义字母顺序与答案键：P2 D 22–25（a=don, b=lumignon, c=se rétracter, d=pluie verglaçante）、P4 49–52（a=corner, b=derby, c=coup franc, d=gardien）、P5 73–76（a=prime, b=plateau, c=séance, d=bonne affaire）、P6 85–88（a=sénateur, b=rejeter, c=vote, d=commission）、P8 F 140–144（a=sénateur, b=vainqueur, c=tirage, d=vin chaud, e=don）——字母-释义-答案键三者全部对应，无脱节。
- 重点抽查：Q75 类题干/答案注不定式一致性（Q99 四个不定式与 gp3 “four infinitives” 一致，唯 `n_gp3` 潜错见 L1）；Q58 “Marseille a perdu contre Le Mans, le promu” 有 P4 辩论框 “après sa victoire à Marseille” 佐证；Q94 “le texte va en nouvelle lecture” 可接受；Q133 “Selon moi” 为唯一合乎 “___ moi” 句型的选项；Q136 逆向比较推导正确；Q137 “depuis + 现在时”正确；Q139 “pas encore” 转换正确；Q114 “aimé”（宾语后置无配合）正确；Q120 条件式正确。

### 2. P8 注记 Q17 / Q104（任务指定核查）

- Q17「Tu vas prendre le train. (tu → vas)」：注记是法语动词形态教学内容——`aller` 现在时第二人称单数 `vas`，与题干动词 `prendre` 的 futur proche 结构 `aller + infinitif` 直接相关，保留法语正确。
- Q104「104. met (mettre → met)」：注记是法语动词形态教学内容——`mettre` 现在时第三人称单数 `met`，与题干 “Chaque 8 décembre, on ___ (mettre)” 直接相关，保留法语正确。
- 两处均已在 P8 答案区印出（SVG 文本节点核实；“→”为独立节点，与词干分行不影响阅读）。

### 3. 日期与星期（`date -d`，Europe/Paris 逐个核验）

- 刊期 7–13 Dec 2026：周一 7 日、周二 8 日、周三 9 日、周四 10 日、周五 11 日、周六 12 日、周日 13 日——与版面全部星期标注一致。
- 其余星期标注：11 月 29 日周日、11 月 26 日周四、12 月 1 日周二、12 月 5 日周六、12 月 6 日周日、11 月 28 日周六、11 月 18 日周三、11 月 22 日周日、11 月 20 日周五、12 月 17 日周四、12 月 19 日周六、2027 年 1 月 4 日周一、12 月 18 日周五、2027 年 2 月 6 日周六、2027 年 4 月 18 日周日（总统首轮，周日无误）、11 月 30 日周一——与版面所标星期全部一致，无错。

### 4. 数字与事实（逐项验算）

- Smic：1 501,94 − 1 477,93 = 24,01 €/月 ✓；时薪 12,31 → 12,51 €；年内第三次上调、+5,3 % 与正文一致。
- 法甲第 12 轮：9 场比分逐场加总 1+7+4+3+5+2+2+5+4 = 33 球 ✓；积分 PSG 29 / Paris FC 23 / Marseille 21 / Brest 21 与正文一致。
- 橄榄球 40–34：四次达阵各方（20 分）+ 转化 + 罚踢（4 对 2）可凑成 40–34，正文 “le pied a fait la différence” 一致，无算术矛盾。
- 搜索量：3 600 vs 110/月 ≈ 32.7 倍 ≈ “+3 200 %” ✓；350 → 12 300 ≈ 35 倍 ≈ “+3 400 %” ✓。
- Téléthon 40e édition（2026 − 1987 + 1）✓；1920 年法国队合影 “106 ans”（2026 − 1920）✓；范文 97 词（80–100 词要求内，逐词数过）✓。
- 民调未点名机构（仅 “Deux instituts”），无编造机构数据；P6 “Il est prévu que…” 等 prévu/décidé 区分全文一致。

### 5. 讲解层（英语）逐项对照

- `expl.py` 310 键，键集合与核心版完全相同（无增删）；法语词头与核心版一致；5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用。
- 6 组 NOTE、3 组词表（节日/足球/电视）、全部桥接句、栏目标题、P8 注记的英语译注逐条核对：除 D1/D2 外全部准确（包括 “une nouvelle lecture: the bill goes back to the Assembly”、“un préavis: a warning before a strike”、“le 49.3: an article of the Constitution” 等）。
- P7 金句 8 句逐句比对：全部逐字出自本期 P1–P6 正文，页码标注（page 1/2/3/4/5/6）逐条核对无误；B1 “LE FUTUR DE PRÉVISION” 例句 “Le derby PSG – Paris FC se jouera samedi 12 décembre” 为语法构造句，非金句引用，表述无误。
- 跨版引用：P1 目录页码与各版一致；“La suite, page 6”、“Suite en pages 3 et 4”、“(page 7)” 等全部对版；P2 “Les meilleurs textes paraîtront dans le VOL.8 (page 7)” 对版。

### 6. 几何与版面（8 版逐版看图）

- 8 张卡面（`cards/*.png`）逐版目检：刊头、图片、答案区在位，无溢出、无重叠、无压页脚、无细线穿字、无栏头出框。P5 右栏下部留白为正常版式空白，非缺陷。
- 图片 6 张（1920 法国队、勃鲁盖尔、梅里爱、夏雷、利特雷、阿特热）均有图说与公版出处，与核心版一致。

### 7. 其他核实

- `.text.md`：Answers 附录 150/150（程序核数，题号 1–150 无缺号）；与印刷版文字一致；未收录未印出的源字符串（“four tenses”“strike warning” 均不在 `.text.md` 中）。
- `ABSTRACT.txt`：一行英语，无 ASCII 双引号，事实与本期一致（橄榄球 40–34、灯光节、预算、法国小姐预告、150 题、A2–B2、7–13 December 2026）。
- TO-FILL：SVG 内 0 处；VOL.8 指向 16 处，与核心版一致（填数轮 12-04–07 统一处理）。
- W49 承诺兑现：与核心版 KIT §二一致（CMP 11 月 26 日失败、法甲第 12 轮赛果、法国小姐预告、Téléthon 总额与第 13/14 轮赛果归属 VOL.8）。

---

## 三、机械门禁结果（独立重跑，工具为 `tools/venv/bin/python`）

| 门禁 | 命令 | 结果 |
|---|---|---|
| 冻结基线 | `tools/freeze.py baseline --build production/2026-w50/2026-w50-fr-en --core-svg …/svg` | **8/8 SVG 字节一致**，哈希与 KIT 逐一相符（p1 `c0802af0…`、p2 `62774a57…`、p3 `747b9d9a…`、p4 `d9bb3c70…`、p5 `00a039f5…`、p6 `c6850ebc…`、p7 `a41843e8…`、p8 `93af3c2b…`） |
| 冻结差分 | `tools/freeze.py diff --core-svg core-fr/svg --edition-svg fr-en/svg` | exit 0；新增 CJK 仅 U+3000（33 处分隔符）；新增拉丁串 482 条（英语讲解层，预期）；removed 清单逐条审过，全部为讲解层/家具，**法语正文零删减** |
| P8 注记提取 | `tools/p8.py extract --p8 …/p8-exercices.svg --total 150` | 印出注记集 **121/150**（parse: joined），与 KIT 一致 |
| P8 核心比对 | `tools/p8.py compare --core-p8 core-fr/svg/p8-exercices.svg --edition-p8 …` | **CLEAN**，missing=[]，extra_count=0，keydiff=[150]（开放写作题，预期） |
| 几何遮挡审计 | `tools/occlusion_audit.py …/svg` | 自检 OK（6 类阳性对照全部触发，干净对照静默）；**0 flags** |
| 栏头出框扫查 | `sweep_text_overflow.py`（改编版，见注） | **0 flags**（right>1890 或 y>2690） |
| print/web 文字层 | `pdftotext -layout` 两版比对 | **逐字节一致**（各 104 329 字节） |
| P8 最小字号 | PyMuPDF 实测 | print 与 web 均为 **11.25pt**（≥9.75pt 下限，达 SOP §1.1 目标值） |
| 印刷 PDF | `sha256sum` / `pdfinfo` | 8 页，11 027 593 字节，SHA-256 `69c831e2c5b22023111b14fddfa7a6bf2f8ef0fa2b1e0ff4c9cfa96b62d93f06`，1462.5×2025 pt，与 KIT 一致 |
| 网页 PDF | `sha256sum` | 8 页，1 128 855 字节（<7 MB），SHA-256 `4b597feab88e6d648bd243e7d7cdcf9a7fc642ee75f6e7d14ac1ba2d472faf48`，与 KIT 一致 |
| `.text.md` | `sha256sum` | 49 559 字节，SHA-256 `822b123a79127e6b0c0f427b674fb6dfe83893bac394fd6f4e6f7b843dc14075`，与 KIT 一致 |
| run.py | 零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`（构建日志，KIT 引用；本轮 freeze 基线重跑亦无此类警告） | 通过 |

注：共享版 `sweep_text_overflow.py` 硬编码只扫 4 个西语版（`2026-w50-es-pt/nl/ru/ja`），不含 fr-en；本轮将其复制到本科对工作区，BASE 与版名改为 fr-en 后重跑，结果 0 flags。原脚本未改。

---

## 四、校对过程说明

- 只读核查：未改任何版文件，未跑 `insert.py`，未 commit、未 push、未发 Discord，未取锁，未重渲染交付物。
- 一处例外须如实记录：为独立核验题量与分级分布，我在本科对工作区以 `import bslib4 + content*.py` 方式读了登记表（REG：150 条，A2 52 / B1 75 / B2 23，题号无缺重）；该导入触发了构建代码的页面保存，把 `svg/*.svg` 按原内容重写了一遍（仅 mtime 变化）。事后逐个核对：8 个 SVG 的 SHA-256 与 KIT 所载逐一相符，印刷/网页 PDF 与 `.text.md` 的哈希亦与 KIT 一致，内容零改动。`freeze.py baseline`（在 scratch 副本内构建）亦已证明构建是字节级可复现的。
- 工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-en-proof1/`（`print.txt`、`web.txt`、`p8-extract.json`、`p8-compare.json`、`freeze-baseline.log`、`freeze-diff.log`、`freeze-diff.json`、`occlusion.log`、`occlusion.json`、`sweep.log`、`gloss_check.py`、`gloss_ctx.py`、`note_ctx.py`、`sweep_fr_en.py`）。

## 五、修复后复核要求

1. 只改本版 `expl.py` 三处：`box_senat` → `The bill goes to the joint committee.`；`n_fill5f` → `Go to Futuroscope`；`n_gp3` → `four infinitives: choisir`。不改核心法语正文与任何题面。
2. 整期重渲染后，第 2 轮校对须**从头全量重做**（SOP §8.4），重点复核 P6 引句译注与 P8 Q72 注记在渲染成品上的落点。
3. 另请协调员知会核心线：`core-fr/expl.py` 的 `box_senat`、`n_fill5f`、`n_gp3` 三处同样有错，核心中文版需另行修正（不在本版修复范围内）。
