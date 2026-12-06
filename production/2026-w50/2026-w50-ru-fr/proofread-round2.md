# proofread-round2 — 2026-w50-ru-fr（独立校对，round 2，fix2 后全量重校）

- 版：`2026-w50-ru-fr`（目标俄语 × 读者法语），刊期 2026-12-07–2026-12-13，VOL.7，8 页，150 题（A2 46 / B1 79 / B2 25）。
- 校对员：独立校对（round 2；不复用 round1 结论，全部量测与核对均为本轮独立重做）。校对时间：2026-12-05 ~22:25–23:10 UTC。
- 校对对象：fix2 后新三产物（2026-12-05 ~22:06–22:09 UTC 渲染）。本轮只读盘上产物，未重渲染，未改任何产品文件，未 commit / push / lint --write，未碰推循环 / 渲染锁 / ledger / run-log。门禁脚本重生成 `.text.md` 一次（`ru_textmd.py`，check §1），跑后三产物 SHA 逐字节不变（§1 开工前与收工后两次实测一致）。
- 结论先行：**定稿（零问题）**。round1 的 3 项 BLOCKING 缺陷全部修复并独立验证归零；本轮全量重校未发现新的内容、事实、拼写或版式问题。§3 diff 的 bad_removed=11 经本轮独立再裁决为假阳性，NOT blocking（§4）。TO-FILL 8 处按设计留空，不算问题，列于 §7（12-07 填值流程另行走，填后须对填值重验，见 §8 OBS-6）。

## §1 三产物实测 SHA / 大小与任务书比对

| 产物 | 实测大小 | 实测 SHA-256 | 任务书 | 比对 |
|---|---|---|---|---|
| print PDF `Lucerna-VOL7-ru-fr.pdf` | 20,553,602 B | `f04165d9767039ac43fc36135f2a420b28915dc73aef88756ee9c3b5eeef63cb` | 20,553,602 B / `f04165d9…ef63cb` | ✓ 一致 |
| web PDF `Lucerna-VOL7-ru-fr-web.pdf` | 2,841,753 B | `b0bbefa45a0fea59f1fda24754c3c6ff103f893acfabff468ae1413aff482cdd` | 2,841,753 B / `b0bbefa4…f482cdd` | ✓ 一致 |
| `.text.md` `2026-w50-ru-fr.text.md` | 63,266 B | `a05e3b52e7069886ffcfbba3d74887de6201c0c1e2dd423485c68033ef882bed` | 63,266 B / `a05e3b52…f882bed` | ✓ 一致 |

三产物 SHA 与大小逐项与任务书相符，动手前核对通过。收工后复测三 SHA 不变（并行有 P7 Patch A agent 在给三版打补丁，本轮开工前与收工后 SHA 一致，未受影响）。另核：`ABSTRACT.txt` 287 B，SHA `b379170076784fcfda51a265ee83bed63930dfc2441e121f6cba033ef884fdaa`（与 KIT 记录一致）；print/web 均为 8 页。fix1 的 `content8.py:116` B 式标题原地未动（本轮 grep 核实），P8 标题间隙本轮裁图复验仍清晰（§6 P8）。

## §2 门禁结果（独立复跑，逐项数字）

### gates.py（版内自检，本轮独立复跑）
**17/17 PASS**，与 fix2 称一致：
- P1 VOL.7 + week dates；P1 subtitle topics；footer+page line 8/8；无 VOL.6/5/4 残留；TO-FILL count == 8；P1 masthead lines fit 1820（113.1 / 62.4）；P1 top-strip gap 137.3px（≥40px）；**same-baseline ink collisions = 0**；page-frame ink crossings = 0（min margins L/R/T/B = 47.0 / 18.2 / 35.0 / 32.0）；P6 chart-label coverage 0.0%（32/28/22/18%）；gloss items 21（P2 5 / P3 5 / P4 3 / P5 5 / P6 3）；gloss headwords 0 missing；P7 quotes 2x + page tag + note（0 quotes，见 §8 OBS-1：该项检查实际为空过，本轮已用 AST 手工核验 8/8，见 §5）；readers corner disclosure 4/4 True；images + credits 4/4；P7 quotes clear of preview box（max baseline 2372.67 < 2404）；P1 headline 48 字符（≤56）。

### check_edition_ru_A_round2.sh（本轮独立复跑，2026-12-05 ~22:30–22:45 UTC；为 round2 复制的 fix2 版脚本，仅改 SCRATCH 路径指向本轮工作目录）
- §1 text.md：63,266 B，284 blocks，8 页，answers 1–150 齐全；`Фото:` 0=0，`Картина:` 0=0，`Appariement` 5=5，`Страница N` refs 8=8。重导出后 SHA 不变（`a05e3b52…`）。
- §2 freeze baseline：**8/8 SVGs byte-identical**，core SVG 未被改动。
- §3 freeze diff：removed=671 added=336，**bad_removed=11 bad_added=0 → 1 个 distinct FAIL**（见 §4 独立再裁决：假阳性）。
- §4 p8 compare：**CLEAN 150/150**，missing=[] extra_count=0 uncertain=[] keydiff=[]。
- §5 occlusion audit：selftest OK（6 类 planted 全部触发，clean 对照静默）；**0 flags**。
- §6 boxtitle：66 titles / 742 body lines，**0 DEFECT + 1 OBSERVE**（OBSERVE 为 core 继承 `2026 ` +16.7px，见 §8 OBS-3）。
- §7 文字层：print=57993 B，web=57993 B，逐字节相同（plain + layout）；TO-FILL 8。本轮另做逐页比对：8/8 页 print/web 文本层逐字节相同（P1 6505 / P2 6677 / P3 6003 / P4 6673 / P5 5600 / P6 6145 / P7 6618 / P8 13772 B，md5 逐页核对）。
- §8 P8 min font：**9.75pt**（max 34.5pt，spans=997）；8 页 max text y 均为 1971.4pt。
- §9 edge scan：8 页，**0 TOUCH，0 NEAR**（min ≥44.6pt；逐页 min_dist top/bottom/left/right 均 ≥53.6pt）。
- §10 hashes：与 §1 三产物 SHA 一致。
- 注意：脚本末尾印 `CHECK rc=0` 不可信（FAIL 标志在 `| tee` 子 shell 里丢失，与 fix1/fix2 记录一致；本轮实有 FAIL 行 2 条 = 1 个 distinct FAIL，即 §3 diff adjudication，日志里因 tee 回显出现两次）。

### spill_sweep.py（本轮独立复跑）
**0 SPILL，198 OBSERVE，rc=0**（fix1 时为 1 SPILL）。

## §3 fix2 核实结果（三项 BLOCKING 逐项独立验证，均归零）

fix2 改动（`content12.py`）：L68 标题 27pt→24pt；L109 横线 y=1856→1880，下行整体 +12px（iy 1874→1886、P1-snow 流 1874→1886、КОРОТКО 框 1874→1886、标题 1914→1926、brefs 1944→1956、quiz qy 2312→2324）；L209 ярмарка gloss 缩短为 `maisons, gourmandises, souvenirs`。本轮源码 grep 核实三行均在位；fix1 改动（`content8.py:116`）不动。

### 3-1 P1 LINEX（横线擦 gloss）—— 已修，验证通过（三重验证）
1. **SVG 横线 y=1880**：P1 SVG 中 `<line x1="88" y1="1880" x2="1862.0" y2="1880" stroke-width="1.2"/>`，线框 [1879.4, 1880.6]。
2. **低于 gloss 墨水底缘**：本轮用 occlusion_audit 同款 ink_box 法直接量 SVG——gloss 行 2 `d'une même ville.` 基线 1869.95，墨水 (1439.5, 1855.95, 1592.5, 1870.2)，墨水底缘 1870.2 → 横线上缘 1879.4 之上有 **9.2px 净空**（fix2 称 9.8px 是按中心线 y=1880 算，与本轮 9.2px 按线框上缘算一致，只是基准不同）；行 1 基线 1844.30 墨水底 1849.3。下方图片顶 y=1886 → 横线下缘 1880.6 之下有 5.4px 净空。
3. **裁图目检**：本轮自制全分辨率裁图（x=1400–1950，y=1780–2000，3x）：横线清晰地位于 `d'une même ville.` 之下、КОРОТКО 框之上，两端均有可见间隙，不擦任何字母。
- 另：occlusion audit 本轮复跑 **0 flags**（§2 §5），gates same-baseline collisions 0。

### 3-2 P1 boxtitle（`LES MÉDIAS` 超框）—— 已修，验证通过
- 源码 `content12.py:68` 确为 24pt；SVG 中标题 runs 实测 size=24.0（bold）。
- 本轮 ink_box 量测：标题墨水右缘 **1823.95**，奶油框右缘 1862.0 → **框内净空 38.05px**（与 fix2 的 1823.95 / 38.05px 逐数一致；core 同标题为 −22.0px 净空，现优于 core）。
- 裁图目检：本轮自制全分辨率裁图（x=1400–1950，y=560–700，3x）：`О ЧЁМ ПИШУТ　LES MÉDIAS` 全词在奶油框内，末字母 `S` 距框右缘明显留白。
- boxtitle 门本轮复跑 **0 DEFECT**（§2 §6）。

### 3-3 P2 spill（`souvenirs` 掉出 ярмарка 词框，fr 独有）—— 已修，验证通过
- 源码 `content12.py:209` 确为 `maisons, gourmandises, souvenirs`（32 字符）；`petites` 在全版 text.md 中出现 0 次。
- 本轮 ink_box 量测：gloss 为**一行**，基线 1752.06，墨水 (560.5, 1738.06, 857.75, 1757.06)，墨水底缘 1757.06 → 词框底 1768.0 之上有 **10.94px 净空**（fix2 称 10.9px 一致）。
- 裁图目检：本轮自制全分辨率裁图（x=500–1010，y=1580–1860，3x）：`maisons, gourmandises, souvenirs` 整行在奶油框内，下方 `Запомните:` 行无接触。
- spill_sweep 本轮复跑 **0 SPILL**（§2）。

## §4 §3 diff bad_removed=11 —— 独立再裁决：假阳性，NOT blocking

本轮不复用 round1 结论，独立重做裁决：

- **逐项定位**：从本轮 `diff-2026-w50-ru-fr.json` 的 removed_strings 中独立筛出 11 项，全部在 P8，全部形如 `NNN. <小写字母> — `：`141. b — `、`142. a — `、`143. d — `、`144. c — `、`25. b — `、`28. a — `、`41. a — «`、`75. b — `、`76. d — `、`77. a — `、`78. c — `——与 round1 §4-1 的 11 项逐字相同。
- **逐项验证**：11 项在 core P8 SVG 里全部是**独立 `<text>` 元素**（core_standalone=True）；在本版 P8 SVG 里全部是**同一 key 行的首段**，即同一行保持为一个元素：`141. b — derby b`、`142. a — première a`、`143. d — séance d`、`144. c — agent c`、`25. b — parc Gorki b`、`28. a — Saint-Pétersbourg a`、`41. a — «Soirées» a`、`75. b — stream b`、`76. d — mème d`、`77. a — bande-son a`、`78. c — agent c`。内容一字未少，只是 wrap-split 位置不同。
- **根因**：判词器 `adjudicate_diff_A.py:27` 的 `KEY_PREFIX = ^\d+\.\s[A-Z]\s—` 只认大写选项字母，小写 a/b/c/d 无法被 strip，`ok_removed` 判 False，遂计 bad_removed。11 项全是 P8 Appariement（匹配）题 key 行的 wrap-split 头。
- **决定性反证**：`p8.py compare` 本轮复跑 **CLEAN 150/150**（missing=[] keydiff=[]），即 150 条 key 与核心逐字节相同；本轮 text.md 附录 1–150 齐全且与题面 key 逐条一致（§5）；bad_added=0，无新增正文。
- **裁决：假阳性，NOT blocking**。属判词器缺陷（`KEY_PREFIX` 应为 `[A-Za-z]`），工具修在共享 `adjudicate_diff_A.py`，不在本版修。建议：修判词器后重跑 §3 应为 0 bad。

## §5 全版事实核查（独立复核，不复用 round1 结论）

本轮通读 `.text.md` 全文 872 行（P1–P8 正文 + 练习 1–150 + 附录答案 1–150），并做以下独立核查：

- **俄语正文冻结性**：47 段 core 长散文逐段核对，仅 1 段“缺失”——P7 俄语 disclosure 句（`Настоящих писем…`），系按设计由同位法语 disclosure 替换（`Aucune vraie lettre… reportée au VOL.8.`，text.md:615），俄语读者信本身逐字未变（text.md:613，gates disclosure 4/4 True）。其余 46/46 段逐字在版。法语讲解层逐项对照正文：gloss 词全部真实出现在正文里（21 个 gloss 项，gates 0 missing）。
- **日期星期**（`date -d` 实测）：2026-12-06 周日 ✓（德比 6 日周日 17:00）、12-07 周一 ✓（刊期首日）、12-10 周四 ✓（`ЧЕТВЕРГ, 10 ДЕКАБРЯ`、三 премьеры）、12-11 周五 ✓、12-12 周六 ✓（День Конституции、рабочий день）、12-13 周日 ✓（唯一 выходной）、11-30 周一 ✓（`Пн 30.11.`）、11-28 周六 / 11-29 周日 ✓（16-й тур表）、12-04 周五 / 12-05 周六 ✓（17-й тур表）、12-17 周四 ✓（`«Зима в Простоквашино»` 17 日）。P6 日历条 7 пн / 8 вт / 9 ср / 10 чт / 11 пт / 12 сб（浅绿工作日）/ 13 вс（黄、唯一 выходной）与星期完全一致。
- **数字算术**：«Зенит» 34 分 = 11 胜 1 平 4 负（33+1=34），16 场 ✓；«Спартак» 30 分、15 场（对 «Факел» 一场待补，TO-FILL）✓；16-й тур 8 场（7 个比分 + 1 个 TO-FILL）✓；17-й тур 8 场 ✓；P6 图表 32+28+22+18=100 ✓；练习计数 150（按页 10/18/18/18/18/18/12/38）✓；分级 A2 46 / B1 79 / B2 25 ✓；范文 89 词（本轮实数 89，80–100 范围内）✓；ex 83 本周 1 个 выходной、ex 84 6 个 рабочих日 ✓（7–11 日 + 12 日周六工作日）；ex 23 ГУМ-каток до 23:30 ✓（正文 9:00–23:30）；«Ёлки» 首部 2010 年 → 16 年 ✓。
- **练习与答案一致性**：150 题题面 key 与附录答案逐条对过，无不符；P8 150/150（§2 §4）；题号 1–150 连续；Appariement 五组（25–28 / 39–42 / 57–60 / 75–78 / 141–144）左右配对与 key 一致；ex 55 `17:00`、ex 64 `начнётся`（将来时，KIT M4：12-07 填值时改过去时，见 §7/§8）；ex 120 德比用过去时 `было`（6 日已赛，刊期 7 日起）✓；P8 C 组 Маша：周四 10 日电影 / 周五 11 日 каток / 周六 12 日工作 / 周日 13 日 ярмарка，与正文日期星期一致 ✓。
- **P7 8 条引文 AST 手工核验**（gates.py 该项为空过，见 §8 OBS-1）：从 `content7.py` 的 `quotes = [...]` 用 AST 抽取 8 条，逐条核对——俄语原文在其标注源页出现（逐字或按词序；Q2/Q4 逐字命中，Q1/Q3/Q5–Q8 按词序命中）、法语译注 + 页码标签在 P7 出现，**8/8**：Q1 «Зенит» P1、Q2 10 декабря P1、Q3 Коломенское P2、Q4 «Ёлки 13» P3、Q5 Глушенков P4、Q6 PS5/Xbox P5、Q7 GigaChat 4 P6、Q8 12 декабря P2。另 4 条 ОШИБКИ 例句的俄语纠错（`с Днём` / `на каток` / `по двум серебрам` / `10 декабря`）格位正确。
- **图片与出处**：4 张图 + credit 4/4（P1 红场、P2 冰场、P4 1912 队照、P7 Pushkin），P8 Morozko 另有 credit（Bilibin 1932）；P3/P5 无图（与 KIT 一致）。
- **页脚**：8/8 页页脚均为 `Lucerna HEBDOMADAIRE RUSSE VOL.7 TEXTE EN RUSSE EXPLICATIONS EN FRANÇAIS` + `Page n sur 8`；无 VOL.6/5/4 残留。

## §6 逐页核对结果

8 张卡面逐张目检（本轮直接读 `cards/*.png` 全图），4 处关键区域另做全分辨率裁图目检（§3）：

| 页 | 目检 | 核对结果 |
|---|---|---|
| P1 Première page | 读全图 + 2 裁图 | 整体干净；masthead、红场雪景图 + credit、QUIZ ÉCLAIR 带、页脚均正常。round1 三项缺陷全部归零：横线在 gloss 之下有间隙（§3-1）、`LES MÉDIAS` 在框内（§3-2）。3 处 `[TO-FILL]` 读者可见（与 core 相同，12-07 待填，§7）。 |
| P2 Vie quotidienne | 读全图 + 1 裁图 | 整体干净；Bolotnaya 冰场图 + credit、词框、练习 A–D 均正常。ярмарка gloss 一行在框内（§3-3）；其余三词框 gloss 均在框内。 |
| P3 Culture | 读全图 | 干净。`«Ёлки 13»`、Note 框、练习 A–D 均正常；中右栏下大片留白（短文所致，与 core 同构，§8 OBS-5）。无重叠/溢出。 |
| P4 Sport | 读全图 | 干净。1912 队照 + credit、16 轮结果表、17 轮赛程表、16 轮后积分榜、KHL 框、练习 A–D 均正常；4 处 `[TO-FILL]` 读者可见（§7）。表内比分与正文一致。 |
| P5 Jeunesse | 读全图 | 干净。GTA VI / ИИ-агенты / 歌曲三框、练习 A–D 均正常；本页无图（与 KIT 一致）。无重叠/溢出。ex 69 见 §8 OBS-4（core 冻结项）。 |
| P6 En profondeur | 读全图 | 干净。日历条（12 日浅绿工作日、13 日黄色休息日）、练习数据图（32/28/22/18% 柱 + 标签）、练习 A–C 均正常；1 处 `[TO-FILL]` 读者可见（§7）。 |
| P7 Langue | 读全图 | 干净。band 副标题仍为俄语 `Три уровня, три темы`；读者信为 REPLACEMENT 非 addition（单框结构与 core 相同，俄语信逐字未变，俄语 disclosure 被同位法语 disclosure 替换，未增第二封信）；8 条 quotes 逐条验证 8/8（§5）；Pushkin 肖像 + credit；VOL.8 预告带。 |
| P8 Test et réponses | 读全图 + 1 裁图 | 干净。fix1 标题仍为 B 式，与右注记间隙清晰（裁图复验）；150 条 key 四栏齐全、页分隔 `— СТРАНИЦА n —` 正常；Morozko 图（Bilibin 1932）+ credit 在右下角，距底线 21.8px；edge 0/0。练习 82 key 行折两行（`complément` 落第二行），在栏内，无溢出。 |

## §7 TO-FILL 8 处（按设计留空，不算问题）

逐字与 core 相同，12-07 生产日填，不可编造：

1. P1 正文 + P4 正文 + P4 16-й тур表行：`«Факел»–«Спартак»` 30.11 19:30 比分（3 处 marker，同一事项）。
2. P1 正文 + P4 表后 + P4 收尾段：17-й тур 4–6.12 全部 8 场结果 + 17 轮后积分榜重算（3 处 marker，同一事项；联动 KIT §TO-FILL 第 9 项：4 处将来时改过去时——P1 subtitle、ex 4、ex 55、ex 64，key 仅 ex 64 `начнётся` → `начался`）。
3. P1 天气框：莫斯科 7–13.12 天气预报（1 处 marker）。
4. P6 正文：`«Город неравнодушных»` 5–6.12 节日 итог（1 处 marker）。
- 分布：P1×3、P4×4、P6×1（print 文字层逐页计数一致）。另 KIT §TO-FILL 第 3、4、5、6 项（Гран-при决赛 / «Ёлки 13»+«Щелкунчик» / «Московские сезоны» 日期复核 / KHL 表全表复核）为 standing 指令，无 `[TO-FILL]` marker。

## §8 其他发现（逐项分级：本轮 0 blocking，6 条 observation）

- **OBS-1（observation）：gates.py 的 P7-quotes 检查仍为空过。** 其正则要求俄语引文在 `»` 后即结束，但本版 8 条引文在 `»` 后均有续文（如 `«Зенит» — первый после 16 туров`），故匹配到 0 条、循环不执行、`qok` 恒 True（本轮 gates 日志：`P7 quotes 2x + page tag + note on P7 :: 0 quotes; []`）。本轮已用 AST 解析独立验证 8/8（§5），内容本身无问题；建议修 gates.py 的正则（或改用 AST 抽取），否则该门对同类版面恒为空过。（与 round1 OBS-1 相同，未修。）
- **OBS-2（observation）：P1 `В ЭТОМ НОМЕРЕ` 行 `Стр. 8 Тест и все ответы все`**——末尾 `все` 重复。逐字与 core 相同（core text.md:64 同句），属 core 冻结措辞，非本版引入；改动它属于正文改动，超出 fan-out 范围。建议 core 侧裁定。
- **OBS-3（observation）：boxtitle P1 [BODY] `2026 ` +16.7px OBSERVE**，与 core 完全相同（core +16.7px），属继承项，工具计为 OBSERVE 非 DEFECT。不 blocking。
- **OBS-4（observation）：ex 69（P5）`Какая песня была №1 в чарте «Яндекс Музыки»?` 的 key B（«Зима в сердце»）无法从本页正文推导**——正文只列出三首歌在榜，未给排名。该题与 key 逐字与 core 相同（core text.md:432），属 core 冻结内容，core proofread round 4 已通过；fan-out 改动它属于正文改动。不 blocking，记 core 侧裁定。
- **OBS-5（observation）：P3、P5 中右栏下有大片留白**（短文所致，与 core 同构），属版面留白，非缺陷。（与 round1 OBS-5 相同。）
- **OBS-6（observation）：12-07 填值后须重验。** §7 的 8 处 TO-FILL 填值会改动正文与 key 64（`начнётся` → `начался`），填值流程走完后须对填值重校对（填值本身不在本轮定稿范围内）。
- **OBS-7（observation）：P3 Note 框 gloss `чудо — quelque chose de difficile à expliquer`** 为释义式 gloss（“难以解释的事”），非直译 `miracle`，学习者可理解，不算错。记一笔，不 blocking。

其他问题：0 项（除上述 7 条 observation 外，本轮未发现新的内容、事实、拼写或版式问题；俄语正文与 key 冻结自 core，法语讲解层与 P8 key 已由 §2 的 150/150 与逐页核对覆盖）。

## 定稿结论

**定稿（零问题）。**

- round1 的 3 项 BLOCKING 缺陷（§3-1 P1 LINEX、§3-2 P1 boxtitle、§3-3 P2 spill）全部修复并经本轮独立量测 + 裁图目检验证归零；fix1 的 P8 标题修复仍在位。
- 门禁全绿：gates 17/17、freeze baseline 8/8、p8 150/150、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层 8/8 逐页一致、P8 min font 9.75pt、edge 0/0。
- 唯一 FAIL（§3 diff bad_removed=11）经本轮独立再裁决为判词器假阳性，NOT blocking（§4）。
- 下一步：按 SOP §9 走入仓流程（insert.py）；12-07 填值流程（§7）走完后对填值重验。判词器 `KEY_PREFIX`（`[A-Z]`→`[A-Za-z]`）与 gates.py P7-quotes 正则（OBS-1）建议共享工具侧修，不 blocking 本版。

---
*本报告为独立校对 round 2（fix2 后全量重校）：gates.py、check_edition_ru_A_round2.sh（§1–§10）、spill_sweep.py、p8.py 均由本轮独立复跑；P1 横线、P1 boxtitle、P2 gloss 三处几何量测均由本轮直接读 SVG 独立量得（occlusion_audit 同款 ink_box 法，与 fix2 数字无关）；P7 8 条引文由本轮 AST 抽取独立验证；§3 diff 11 项由本轮独立再裁决；8 张卡面逐张目检，4 处关键区域另做全分辨率裁图目检；.text.md 全文 872 行通读。未改任何产品文件。工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ru-fr-round2-fix2/`（check 日志、gates 日志、diff/p8 JSON、量测与裁图脚本、4 张裁图）。*
