NOT final

# proofread-round1 — 2026-w50-ru-fr（独立校对，round 1）

- 版：`2026-w50-ru-fr`（目标俄语 × 读者法语），刊期 2026-12-07–2026-12-13，VOL.7，8 页，150 题（A2 46 / B1 79 / B2 25）。
- 校对员：独立校对（本版此前无校对报告）。校对时间：2026-12-05 ~19:00–20:30 UTC。
- 校对对象：fix1 后新三产物（2026-12-05 ~18:42–18:45 UTC 渲染）。本轮只读盘上产物，未重渲染，未改任何产品文件，未 commit / push / lint --write，未碰推循环 / stash / 他人锁。门禁脚本重生成 `.text.md` 一次，跑后 SHA 逐字节不变（已备份比对）。
- 结论先行：**NOT final —— 3 项 blocking 缺陷**（§4 第 2、3、4 项）。fix1 的 P8 标题重叠已修好并独立验证；§3 diff 判词器 11 项为假阳性，不 blocking。

## §1 三产物实测 SHA / 大小与任务书比对

| 产物 | 实测大小 | 实测 SHA-256 | 任务书 | 比对 |
|---|---|---|---|---|
| print PDF `Lucerna-VOL7-ru-fr.pdf` | 20,553,627 B | `51f2f38204ffa1a076cc7778b8d075aa78dccdf015d773e472cfd4d1861898b1` | 20,553,627 B / `51f2f3…1898b1` | ✓ 一致 |
| web PDF `Lucerna-VOL7-ru-fr-web.pdf` | 2,841,741 B | `1d77d6e73a38af518efaa71fe59ed5cef8a80071ccd4dc302b2272089328cb3a` | 2,841,741 B / `1d77d6…28cb3a` | ✓ 一致 |
| `.text.md` `2026-w50-ru-fr.text.md` | 63,276 B | `b2f915e04783b3d3fdad21c095cced31d69bac5ec1d8c432951a58b5b78d1e79` | 63,276 B / `b2f915…5b78d1e79` | ✓ 一致 |

三产物 SHA 与大小逐项与任务书相符，动手前核对通过，未停报。另核：`ABSTRACT.txt` 287 B（法语单行摘要，与 KIT 记录一致）；print/web 均为 8 页。

## §2 门禁结果（独立复跑，逐项数字）

### gates.py（版内自检，本轮独立复跑）
**17/17 PASS**，与 fix1 称一致：
- P1 VOL.7 + week dates；P1 subtitle topics；footer+page line 8/8；无 VOL.6/5/4 残留；TO-FILL count == 8；P1 masthead lines fit 1820（113.1 / 62.4）；P1 top-strip gap 137.3px（≥40px）；**same-baseline ink collisions = 0**；page-frame ink crossings = 0（min margins L/R/T/B = 47.0 / 18.2 / 35.0 / 32.0）；P6 chart-label coverage 0.0%（32/28/22/18%）；gloss items 21（P2 5 / P3 5 / P4 3 / P5 5 / P6 3）；gloss headwords 0 missing；P7 quotes 2x + page tag + note（见 §6 OBS-1：该项检查实际为空过）；readers corner disclosure 4/4 True；images + credits 4/4；P7 quotes clear of preview box（max baseline 2372.67 < 2404）；P1 headline 48 字符（≤56）。

### check_edition_ru_A.sh（本轮独立复跑，2026-12-05 ~19:0x UTC）
复现 fix1 的全部数字（§1–§10）：
- §1 text.md：63,276 B，284 blocks，8 页，answers 1–150 齐全；`Фото:` 0=0，`Картина:` 0=0，`Appariement` 5=5，`Страница N` refs 8=8。
- §2 freeze baseline：**8/8 SVGs byte-identical**，core SVG 未被改动。
- §3 freeze diff：removed=671 added=337，**bad_removed=11 bad_added=0 → FAIL**（见 §4-1 裁决：假阳性）。
- §4 p8 compare：**CLEAN 150/150**，missing=[] extra_count=0 uncertain=[] keydiff=[]。
- §5 occlusion audit：selftest OK（6 类 planted 全部触发，clean 对照静默）；**1 flag [LINEX] P1** → FAIL（见 §4-2）。
- §6 boxtitle：66 titles / 742 body lines，**1 DEFECT + 1 OBSERVE** → FAIL（见 §4-3；OBSERVE 为 core 继承，见 §6）。
- §7 文字层：print=58006 B，web=58006 B，逐字节相同；TO-FILL 8。本轮另做逐页比对：8/8 页 print/web 文本层逐字节相同（P1 6376 B … P8 13546 B，md5 逐页核对，见 §5）。
- §8 P8 min font：**9.75pt**（max 34.5pt，spans=997）；8 页 max text y 均为 1971.4pt。
- §9 edge scan：8 页，**0 TOUCH，0 NEAR**（min ≥44.6pt）。
- §10 hashes：与 §1 三产物 SHA 一致。
- 注意：脚本末尾印 `CHECK rc=0` 不可信（FAIL 标志在 `| tee` 子 shell 里丢失，与 fix1 记录一致；实有 3 个 FAIL 段）。

### spill_sweep.py（本轮独立复跑）
**1 SPILL，198 OBSERVE，rc=1**，与 fix1 一致（见 §4-4）。

### .text.md 与 PDF 内容一致性（本轮独立核对，非仅计数）
- text.md 150 条 key 行（编号 1–150 连续），与版内 P8 SVG 印出的 150 条 key 逐条比对（复用 `tools/p8.py` 的 wrap-aware 抽取 + `detect_note`）：**150/150 一致，0 不符**。
- 正文段落：P1–P6 各页 text.md 正文段落与 print PDF 文本层逐段核对，除“· 连接的 gloss 行 / 图表标签拆 run / Appariement 题号段”等拼接格式差异外无实质缺失；P7 8 条 quotes 逐条核对见 §5；P8 key 已如上 150/150。
- P7 quotes：本轮用 AST 解析 `content7.py` 的 8 条 quotes 独立验证：俄语原文在源页 + P7 均出现、法语译注 + 页码标签在 P7 均出现，**8/8**（gates.py 该项检查因正则未命中而空过，见 §6 OBS-1）。

## §3 fix1 核实结果

fix1 改动：`content8.py:116` 改为 B 式，其他源码行未动（`content8.py:117` 右注记未动）。本轮核实：

- 源码核实：盘上 `content8.py:116` 确为 `p.text(MX, 1302, "ОТВЕТЫ — CORRIGÉ — CLASSÉ PAR PAGE ; TROUVEZ LE NUMÉRO D'EXERCICE", 25, "sans", True, OLIVE)`；分号前有法语空格（`;` 前为空格）；俄语从句 `по страницам: найдите номер задания` 与 U+3000 分隔符已删；117 行右注记原文未动。
- 墨水实测（本轮用 gates.py 同款 svglib/PIL 量法直接量 SVG，不取 fix1 的数字）：P8 标题墨水右缘 1115.1，右注记墨水左缘 1282.6，**实测墨水间隙 167.5px**；gates `same-baseline ink collisions = 0`。与 fix1 的“~167px ink gap”吻合；fix1 文中“右注记起于 1145.8 / 间隙 171.1px”是 advance 宽度估算，与实际渲染的首 run 位置（x=1282.6）不符，属记录数字小差，结论（间隙宽、无重叠）正确，见 §6 OBS-4。
- 独立目检 P8 卡（本轮自制全分辨率裁图 y=1240–1380）：标题与右注记间隙清晰、无重叠、无接触（见 §5 P8）。
- FIX1-LOG.md 与 WORK-LOG.md 核对：记录的渲染时间（~18:42–18:45 UTC）、锁等待（attempt 440，~36.7 分钟，holders 链）、内存 1525MB、run.py（150 题，0 溢出）、gates 17/17、门禁三 FAIL + 1 SPILL、三产物 SHA/字节数，均与盘上产物及本轮复跑一致，无出入。
- 结论：**fix1 缺陷已修复，验证通过**。P8 Morozko 图有绘制（keys 止于 y=2216.58，图止于 2558.18，距 2580 底线 21.8px；edge scan 仍 0/0），与 FIX1-LOG 记录一致，属同码不同果的版式后果，非内容变更。

## §4 五项遗留逐项裁决

### 4-1 §3 diff adjudication bad_removed=11 —— 假阳性，NOT blocking
- 现象：`bad_removed=11`：`141. b — `、`142. a — `、`143. d — `、`144. c — `、`25. b — `、`28. a — `、`41. a — «`、`75. b — `、`76. d — `、`77. a — `、`78. c — `。
- 证据（本轮独立验证）：11 项全部是 P8 Appariement（匹配）题 key 行的 wrap-split 头。core 里该行被拆成两个元素，如 `"141. b — "` + `"derby"`；本版同一行保持为一个元素 `"141. b — derby b"`。判词器 `adjudicate_diff_A.py:27` 的 `KEY_PREFIX = ^\d+\.\s[A-Z]\s—` 只认大写选项字母，小写 a/b/c/d 无法被 strip，`ok_removed` 判 False，遂计 bad_removed。11 项中 10 项在 core 里确为独立元素（`41. a — «` 在 core 里亦为独立元素）；`41.` 在 core 里另有 `"141. "` 式数字独立元素，属同类拆分。
- 决定性反证：`p8.py compare` CLEAN 150/150（missing=[] keydiff=[]），即 150 条 key 与核心逐字节相同；本轮 text.md vs P8 亦 150/150 一致。无任何正文内容丢失或改变。
- 裁决：**假阳性，NOT blocking**。属判词器缺陷（`KEY_PREFIX` 应为 `[A-Za-z]`），工具修在共享 `adjudicate_diff_A.py`，不在本版修。建议：修判词器后重跑 §3 应为 0 bad。

### 4-2 §5 occlusion LINEX 1（P1 `d'une même ville.`）—— 真缺陷，BLOCKING（轻微）
- 现象：横线框 [87.4, 1855.4, 1862.6, 1856.6]（y=1856、宽 1.2px 的通栏横线）擦过 P1 右栏 gloss 行 `d'une même ville.`。
- 证据（本轮独立量测）：该 gloss 行基线 y=1869.95（19pt Newsreader），墨水上缘 1855.95；横线下缘 1856.6 → **墨水重叠 0.65px**。上一 gloss 行基线 1844.30，P1-headline 流止于 y=1849（框底 1838），横线夹在两行 gloss 之间、贴住下行升部顶端。本轮自制全分辨率裁图（x=1400–1950，y=1780–2000，3x）目检：横线肉眼可见地擦过 `d'une même ville.` 的 `d` 与 `ville` 两个 `l` 的升部顶端——线与字母相接，无间隙。
- 裁决：**真缺陷，BLOCKING**。理由：(a) 读者可见——放大/近看时横线与字母相接，属版式缺陷，虽不损可读性（无字母被遮住、文字完整可读），但零间隙的线字相接在成品质检中即为缺陷；(b) 仓库准入规则要求 geometry-overlap audit 零 flag，本项 flag 为 1；(c) 与 ru-en（`from the same city.`）、ru-es（`la misma ciudad.`）同一线框、同一几何，属系统性 fan-out 缺陷，core-ru 同 audit 为 0 flag——修法须动 `content12.py` 的 P1 headline 流（抬流或降线），属 fix2/协调员范围，不在本轮修。
- 严重度：轻微（0.65px ≈ A4 上 0.07mm，印刷几不可辨；屏幕近看可见；可读性无损）。blocking 的依据是“可见接触 + audit 非零”，不是可读性受损。

### 4-3 §6 boxtitle DEFECT 1（P1 `LES MÉDIAS` 超框 +6.8px）—— 真缺陷，BLOCKING
- 现象：P1 右栏双语标题 `О ЧЁМ ПИШУТ　LES MÉDIAS`（27pt bold）超出奶油框右缘。
- 证据（本轮独立量测）：标题 runs 墨水右缘 1868.8，奶油框右缘 1862.0（rect x=1439.5 w=422.5）→ **溢出 +6.8px**，与 boxtitle 报告一致；相对 core（−22.0px）为回归。本轮自制全分辨率裁图（x=1400–1950，y=560–700，3x）目检：`LES MÉDIAS` 的末字母 `S` 明显跨在奶油框右缘上，一半在框内奶油底、一半在框外白底，肉眼可认。
- 裁决：**真缺陷，BLOCKING**。理由：标题字母骑在框缘上是读者可见的溢出（框缘从字母中间穿过）；boxtitle 门为 1 DEFECT，非零；修法须缩短标题 / 换窄体 / 加宽框，属内容/版式决定，fix1 范围外，留 fix2/协调员。来源 `content12.py:68`。

### 4-4 fr 独有 spill_sweep 1 SPILL（P2 `souvenirs` +8.76px）—— 真缺陷，BLOCKING
- 现象：P2 ярмарка词框（538.5, 1618.0, 422.5, 150.0，底 1768.0），法语 gloss `petites maisons, gourmandises et souvenirs` 折到第三行，`souvenirs` 位于框底之下。
- 证据（本轮独立量测 + 目检）：`souvenirs` 基线 y=1776.76，墨水底缘 1776.76 → **框底下 +8.76px**；spill_sweep 复跑 1 SPILL / 198 OBSERVE，rc=1。下方 `Запомните:` 行基线 y=1800.0，其墨水上缘约 1786，与 `souvenirs` 墨水底缘之间约 9px 空隙——**与下方行无重叠**，fix1 此点记录属实。但本轮自制全分辨率裁图（x=500–1010，y=1580–1860，3x）目检：`souvenirs` 整词落在奶油框底缘之外、白底之上，与框内两行 gloss 明显分离，读者一眼可认“词掉出框外”。en/es 同位置均为 0 SPILL（其 gloss 较短、两行即止），fr 独有，原因是法语 gloss 更长、词框定高 150px。
- 裁决：**真缺陷，BLOCKING**。理由：整词溢出框外是读者可见的版式缺陷（spill_sweep 本身即以 SPILL 计、rc=1）；与下方行无重叠只说明未造成二次遮挡，不改变“溢出框外”这一缺陷本身。修法须缩短 gloss 或加高词框，属内容/版式决定，留 fix2/协调员。

### 4-5 FIX1-LOG.md 与 WORK-LOG 核对 —— 一致，无出入
- FIX1-LOG.md（版目录内）与 WORK-LOG.md（`hidden_files/w50/scratch-ru-fanout-a-fix1/WORK-LOG.md`）逐项核对：ru-fr 修法、锁等待、渲染时间、run.py、gates、门禁三 FAIL + 1 SPILL、三产物 SHA/字节数、Morozko 图注记，均与盘上产物及本轮复跑一致。WORK-LOG 另记 ru-en/ru-es 同类三 FAIL（en boxtitle +22.8px / es +9.8px；en/es 均为 0 SPILL）——与本版 fr（+6.8px / 1 SPILL）构成家族对照，无矛盾。
- 唯一记录小差：FIX1-LOG/WEEKLY-KIT 称 P8 右注记“起于 1145.8、间隙 171.1px”，实测首 run x=1282.6、墨水间隙 167.5px（见 §3、§6 OBS-4）。结论正确，数字系 advance 估算所致，不影响定稿判断。

## §5 逐页核对结果

逐页核对 print/web 文字层（8/8 页逐字节相同，见 §2）、.text.md 内容（§2）、P8 150/150（§2）、最小字号 9.75pt（§2 §8）、occlusion/spill/boxtitle（§4）、8 张卡面逐张目检（本轮直接读 `cards/*.png` 全图）：

| 页 | 目检 | 核对结果 |
|---|---|---|
| P1 Première page | 读全图 | 整体干净；masthead、红场雪景图 + credit、QUIZ ÉCLAIR 带、页脚 `Page 1 sur 8` 均正常。缺陷：§4-2 LINEX（横线擦 `d'une même ville.` 升部）、§4-3 boxtitle（`LES MÉDIAS` 末字母骑框缘）。另：3 处 `[TO-FILL: …вписать 7 декабря.]` 在正文内读者可见（与 core 相同，12-07 待填，见 §6 OBS-2）。 |
| P2 Vie quotidienne | 读全图 | 整体干净；Bolotnaya 冰场图 + credit、词框、练习 A–D 均正常。缺陷：§4-4 spill（`souvenirs` 掉出 ярмарка 词框）。其余三词框（каток / подарок / сеанс）gloss 均在框内。 |
| P3 Culture | 读全图 | 干净。`«Ёлки 13»`、Note 框、练习 A–D 均正常；中右栏下有大片留白（短文所致，与 core 同构，非缺陷）。无重叠/溢出。 |
| P4 Sport | 读全图 | 干净。1912 队照 + credit、16 轮结果表、17 轮赛程表、16 轮后积分榜、KHL 框、练习 A–D 均正常。4 处 `[TO-FILL …]` 读者可见（与 core 相同，12-07 待填，见 §6 OBS-2）。 |
| P5 Jeunesse | 读全图 | 干净。GTA VI / ИИ-агенты / 歌曲三框、练习 A–D 均正常；本页无图（与 KIT 一致）。无重叠/溢出。 |
| P6 En profondeur | 读全图 | 干净。日历条（12 日浅绿工作日、13 日黄色休息日）、练习数据图（32/28/22/18% 柱 + 标签）、练习 A–C 均正常。1 处 `[TO-FILL: итог фестиваля …]` 读者可见（与 core 相同，见 §6 OBS-2）。 |
| P7 Langue | 读全图 | 干净。band 副标题仍为俄语 `Три уровня, три темы` ✓；读者信为 REPLACEMENT 非 addition——单框结构与 core 相同，俄语信逐字未变（`«Здравствуйте! Я учу русский язык и читаю Lucerna. 10 декабря я пойду в кино!» — М. (пример от редакции)`），俄语 disclosure 被同位法语 disclosure 替换（`Aucune vraie lettre… reportée au VOL.8.`），未增第二封信 ✓；8 条 quotes 逐条验证 8/8（俄语原文在源页 + P7、法语译注 + 页码标签在 P7）；Pushkin 肖像 + credit；VOL.8 预告带 ✓。 |
| P8 Test et réponses | 读全图 | 干净。fix1 标题已修、间隙 167.5px（§3）；150 条 key 四栏齐全、页分隔 `— СТРАНИЦА n —` 正常；Morozko 图（Bilibin 1932）+ credit 在右下角，距底线 21.8px；edge 0/0。练习 82 key 行折两行（`complément` 落第二行），在栏内，无溢出。 |

- 8/8 页页脚均为 `Lucerna HEBDOMADAIRE RUSSE VOL.7 TEXTE EN RUSSE EXPLICATIONS EN FRANÇAIS` + `Page n sur 8`；无 VOL.6/5/4 残留。
- 4 张图片 + credit 4/4（P1 红场、P2 冰场、P4 1912 队照、P7 Pushkin），P8 Morozko 另有 credit；P3/P5 无图（与 KIT 一致）。

## §6 其他发现的问题（逐项分级）

- **OBS-1（observation）：gates.py 的 P7-quotes 检查为空过。** 其正则 `\(«([^»]+)», "([^"]+)", "(Страница \d)"\)` 要求俄语引文在 `»` 后即结束，但本版 8 条引文在 `»` 后均有续文（如 `«Зенит» — первый после 16 туров`），故匹配到 0 条、循环不执行、`qok` 恒 True，检查实际未验任何东西。本轮已用 AST 解析独立验证 8/8（§2、§5 P7），内容本身无问题；建议修 gates.py 的正则（或改用 AST 抽取），否则该门对同类版面恒为空过。
- **OBS-2（observation）：8 处 `[TO-FILL: …вписать 7 декабря.]` 在读者面 PDF 内可见**（P1×3、P4×4、P6×1），与 core 逐字相同，属本周待填状态（KIT §TO-FILL：12-07 生产日填，不可编造；另有 4 处将来时改过去时的联动点，见 core KIT §9 M4）。非本版引入、非本轮 blocking 项；但版面按现状交付读者前须走 12-07 填值流程，填后须重校对（填值会改动正文与 key 64）。
- **OBS-3（observation）：boxtitle P1 [BODY] `2026 ` +16.7px OBSERVE**，与 core 完全相同（core +16.7px），属继承项，工具计为 OBSERVE 非 DEFECT。不 blocking。
- **OBS-4（observation）：FIX1-LOG/WEEKLY-KIT 的 P8 间隙数字小差。** “右注记起于 1145.8 / 间隙 171.1px”为 advance 估算；实测首 run x=1282.6、墨水间隙 167.5px（§3）。结论正确，仅记录数字须订正，不影响定稿判断。
- **OBS-5（observation）：P3、P5 中右栏下有大片留白**（短文所致，与 core 同构），属版面留白，非缺陷。

其他问题：0 项（除上述 5 条 observation 外，本轮未发现新的内容、事实、拼写或版式问题；俄语正文与 key 冻结自 core，法语讲解层与 P8 key 已由 §2 的 150/150 与逐页核对覆盖）。

## 定稿结论

**NOT final。**

- Blocking 缺陷 3 项：§4-2 P1 LINEX（横线擦 `d'une même ville.` 升部，0.65px）、§4-3 P1 boxtitle（`LES MÉDIAS` 超奶油框右缘 +6.8px）、§4-4 P2 spill（`souvenirs` 溢出 ярмарка 词框 +8.76px，fr 独有）。三项均为读者可见的版式缺陷，且 occlusion/boxtitle/spill 三门均为非零——按仓库准入规则（geometry-overlap audit 零 flag）不得定稿。
- 假阳性 1 项：§4-1 §3 diff bad_removed=11，判词器缺陷所致，不 blocking。
- fix1 本身验证通过：P8 标题重叠已修，墨水间隙 167.5px，gates 17/17 PASS。
- 下一步（fix2/协调员）：修 §4-2（`content12.py` P1 headline 流与横线）、§4-3（`content12.py:68` 标题或框宽）、§4-4（P2 ярмарка gloss 缩短或词框加高）；修后重渲染 + 重跑全部门禁 + 须新一轮独立校对（round 2）确认三项归零。另建议顺手修判词器 `KEY_PREFIX`（`[A-Z]`→`[A-Za-z]`）与 gates.py P7-quotes 正则（OBS-1），使 §3 与 P7 门恢复实效。12-07 填值流程（OBS-2）走完后亦须重校对。

---
*本报告为独立校对 round 1：gates.py、check_edition_ru_A.sh、spill_sweep.py、p8.py 均由本轮独立复跑；P8 标题、P1 LINEX、P1 boxtitle、P2 spill 四处几何量测均由本轮直接读 SVG 独立量得（svglib/PIL，与 fix1 数字无关）；8 张卡面逐张目检，4 处关键区域另做全分辨率裁图目检。未改任何产品文件。*
