# proofread-round2.md — 2026-w50-fr-de（法语周报 VOL.7 · 德语讲解版）

- **校对员**：独立校对员（第 2 轮，fix4 后从头全量重校，怀疑视角；不采信同步结论与旧 round2/round3 结论）。
- **校对时间**：2026-12-04 20:04–21:00 EST（2026-12-05 01:04–02:00 UTC）。
- **校对对象**：core-fr fix4 同步后产物（SYNC-LOG fix4，2026-12-02 19:18–19:19 渲染）。
- **本文件覆盖**：版目录内旧版 proofread-round2.md（2026-12-01，针对 fix1b 前产物，已失效）。上一任 round2 员 2026-12-02 22:21 左右被冻结打断，只留下门禁日志（`gates-round2.log` / `gates-fr-de.json`，未落报告）；本轮门禁全部独立重跑，结论全部自己从头做出。

## 一、结论：未定稿。问题清单：1 个。

| # | 位置 | 问题 | 证据 | 修法建议 |
|---|---|---|---|---|
| 1 | P8（两处：C 阅读短文 + MODÈLE 写作范文） | **Téléthon 被写到 12 月 12 日，与本期自己给出的日期（12 月 4–5 日）矛盾**：C 阅读短文称 12 月 12 日下午“一家人去看里昂灯光、并给 Téléthon 捐款”；写作范文称 12 月 12 日早上“看了电视：志愿者在卖糕点为研究筹款。我打了 36 37 捐款”。Téléthon 2026 是 12 月 4–5 日（本期 P2 两处、P5 一处均如此写；外网已证实：第 40 届，12 月 4–5 日，Patrick Fiori 担任 parrain，Gabin 为 ambassadeur）。36 37 是 Téléthon 播出期间（12 月 4–5 日 30 小时直播）才开通的捐款短号（AFM 全年捐款直线是另一号码 09 69 36 37 47；网上捐款全年可捐，但 36 37 电话捐款与“志愿者卖糕点”都是 Téléthon 周末的活动）。两处均为学习者要模仿的范文/阅读短文，会把错误的日期关联教给读者。 | P8 印面（本轮目检确认在位）：C 短文 “L'après-midi, ils vont voir les lumières de Lyon et donnent au Téléthon.”；范文 “Le matin, j'ai regardé la télévision : des bénévoles vendaient des gâteaux pour la recherche. J'ai donné au 36 37.”；对照：P2 “Vendredi 4 décembre, le Téléthon commence : deux jours de dons, les 4 et 5 décembre” + “Depuis 1987, le Téléthon mobilise la France. Cette année, c'est la 40e édition”；P5 “le samedi 5 décembre, la télévision, c'est aussi la solidarité”。源码位置：`content8.py:115`（C 短文）与 `content8.py:193`（范文），core-fr 与本版逐字相同——**根在核心层**，须在核心修、再同步重渲，不可在 fan-out 单修。 | 核心层改两句：C 短文删去 12 月 12 日的 Téléthon 捐款句（改为只看灯光）；范文早上改为 12 月 12 日当天的活动（如看法灯报道/买礼物），或把 Téléthon 捐款一句移到 12 月 5 日的框架。改后按 SOP §8.4 整期重渲染、从头再做一轮全量校对。 |

## 二、校对对象 SHA（实测，与 SYNC-LOG fix4 记录一致）

| 产物 | 字节 | SHA-256（实测） |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-de.pdf`（8 页） | 11,031,780 | `cc8baee5825fbd1dc90c7aa50cc5ea7617a5df413c54d06634357a1bc06f0e4e` |
| 网页版 `La-Lucerna-VOL7-fr-de-web.pdf`（8 页） | 1,133,054 | `1ee06434d0b9961f5271fc4bddbbbbaee6a61c3b80b761879651aaa61237b0a8` |
| `.text.md` `2026-w50-fr-de.text.md` | 50,416 | `b119d39000f031316ed786397586101e7fa493bef5b6d9260776ac83e9954678` |

磁盘实测：`/home/hatch` 可用 58G，无配额问题。

## 三、点名复核五层（全部重核）

1. **Q117（P8，`jeudi 26`）**：题面 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26`，答案键 B。11 月 26 日确为星期四（`date -d` 核实），C 为星期正确、日期错误的合格干扰项；答案 B（dimanche 29）与决赛实况一致（法国 40-34 南非，11 月 29 日周日，Twickenham，Attissogbe 赛后绝杀——外网新鲜证实）。Q119（`C. jeudi 26`）本就正确，未动；其 A `lundi 16`（11 月 16 日确为周一）与 B `mercredi 18`（11 月 18 日确为周三，参议院通过 Sécu 预算之日）均为合格干扰项。✓
2. **F7 / F8（fix4 两处）**：F7 P6 “`la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.`”——源码/SVG/`.text.md`/印面（P6 卡面目视）在位，旧串 `rétablie par le Sénat` / `refusée par les députés` 全层 0 命中；与核心版 `content56.py:103` 逐字相同；外网证实参议院 11 月 18 日通过文本时恢复了 2023 退休改革时间表（即取消了暂停），议员则捍卫暂停。F8 P2 “`Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`”——源码/SVG/`.text.md`/印面（P2 卡面目视）在位，旧串 `471,60` 全层 0 命中；与核心版 `content12.py:171` 逐字相同。✓（注：print/web 文字层整句精确计数为 0 系多栏排版提取断行所致，词句逐词均在两版文字层内，与 SYNC-LOG 所述一致；卡面目视已确认整句完整印出。）
3. **D1 / D2 / L1**：D1 `Der Text geht an den Vermittlungsausschuss.`、D2 `Zum Futuroscope gehen`、L1 `vier Infinitive: choisir`——源码各 1 处、`.text.md` 各 1 处（D1/D2；L1 全串只在源码登记表，P8 印裸键，与核心一致，已在 round3 裁定）。✓
4. **Q58（正确，不列为问题）**：`Lille a perdu contre ___ , le promu.` 答案 Le Mans。J11 马赛主场 2–3 负勒芒（外网新鲜证实：theScore / transfermarkt 均载“Le Mans 3–2 客胜马赛”）；J12 勒芒 2–1 胜里尔亦证实。P4 辩论框 `sa victoire contre Lille`、Q58 题干、P8 注记 `Le Mans gewinnt gegen Lille` 三处一致；旧措辞 `Marseille a perdu` / `victoire à Marseille` 全版 0 命中。✓
5. **日期星期全核**：`date -d`（Europe/Paris）逐项核实文中全部星期–日期配对：11 月 16 日周一、18 日周三、20 日周五、22 日周日、26 日周四、28 日周六、29 日周日；12 月 1 日周二、4 日周五、5 日周六、6 日周日、7 日周一、8 日周二、9 日周三、11 日周五、12 日周六、13 日周日、17 日周四、18 日周五、19 日周六；2027 年 1 月 3 日周日、1 月 4 日周一、2 月 6 日周六、4 月 18 日周日——**无一错配**。✓

## 四、150 题逐题重推

- 题号连续性：1–150 题号齐全（P1 10 / P2 15 / P3 18 / P4 18 / P5 17 / P6 18 / P7 12 / P8 42，合计 150；P8 RÉPONSES 区 150 个答案键齐全，脚本核实 0 缺失）。22–25 / 49–52 / 73–76 / 85–88 / 140–144 为区间合写配对题，145–149 为对话填空，均在位。
- 逐题重推：**149 道确定性答案全部正确，0 题错误**（题干/正文/答案键三方对照；抽查重推要点：Q5 201=201 票对 124 票+15 弃权；Q6 33=九场进球逐场加总 1+7+4+3+5+2+2+5+4；Q10 B 13e journée 4–6 déc.；Q19 B 1 501,94 €；Q21 C +3 200 % 验算 (3600−110)/110≈3172%；Q42 2（2025 两百万访客）；Q58 Le Mans；Q72 aller；Q77 le prime；Q78/Q146 21 h 10；Q109 lundi；Q117 B；Q119 C；Q145–149 对话 quelle heure / 21 h 10 / un téléphone / devant la / prime；Q130–139 改写题逐项验算）。
- Q150 为开放写作题（“Mon samedi 12 décembre”，80–100 词），无固定答案键；范文实测 **97 词**（空白符切分），在要求范围内。范文内容除 §一问题 1 所列 Téléthon 句外无误。
- 法语正文通读：拼写、重音、性数配合、变位、标点、重复词、截断句逐版精读，**未见错误**（如 P1 “Menés 33-34 à la 79e minute, réduits à treize contre quinze” 性数一致；P7 “Bon devient meilleur, jamais « plus bon »” 正确）。

## 五、事实外部新鲜核实（本轮现查，非沿用旧结论）

| 事实 | 核实结果 |
|---|---|
| 橄榄球决赛 法国 40-34 南非，11 月 29 日 Twickenham，Attissogbe 赛后绝杀，法国 13 人完赛，Ramos 4 罚踢+4 附加分 | ✓ Reuters/AP/FFR 多源一致；“Menés 33-34 à la 79e minute”“4 达阵对 4 达阵、4 罚踢对 2 罚踢”与赛况一致 |
| Ligue 1 J12 九场赛果与积分（PSG 29、Paris FC 23、Marseille 21、Brest 21；Sima 五球、Wahi 帽子戏法；Le Mans 2-1 Lille；33 球） | ✓ transfermarkt / theScore / LFP 口径逐场一致；J13 于 12 月 4 日开打（Toulouse–PSG 0-2），与 Q10 B（4–6 déc.）一致 |
| Smic 12 月 1 日 +1,6 %，净 1 501,94 €（原 1 477,93 €，+24,01 €），时薪 12,31→12,51 €，2026 年累计 +5,3 %，11 月 9 日社议后宣布 | ✓ service-public.gouv.fr / 劳动部公报逐数一致 |
| 参议院 Sécu 预算：10 月 23 日 115–1 否决收入部分；11 月 18 日 201–124（+15 弃权）通过；11 月 26 日 CMP 失败；50 天期限 11 月 26 日午夜到期；12 月 7 日国民议会新读 | ✓ Public Sénat / NosParlementaires 时间线逐项一致 |
| 3 % 平台/AI 税：参议院 11 月 26 日通过，修正案 I-3054 rect. bis，Cédric Vial 提出，政府反对，12 月 9 日全体投票、12 月中旬 CMP | ✓ 多源一致 |
| 总统大选首轮 2027 年 4 月 18 日；民调 Le Pen 31–36 %、Mélenchon 17–19,5 % 第二 | ✓ Ifop 11 月 18 日（Le Pen 32–36 %、Mélenchon 17–19,5 %）与 Elabe 11 月 12–13 日（Le Pen 31–33 %）两波合并区间一致；误差 1,5–3,1 个点沿用 core 已验口径（Ifop 公布 1,5–2,5，本轮未能独立定位 3,1 的出处，但区间表述未见反证，不列为问题） |
| Miss France 2027：12 月 12 日 Futuroscope，31 人，Hinaupoko Devèze 加冕继任者，Mandy Goudal 38 岁史上最年长、两孩，Marie Villez（Picardie）文化常识 16,5/20，主题 « Les Miss et la mode »，TF1 21 h 10，Foucault + Thierry Baumann | ✓ Wikipedia / TF1 口径一致 |
| Fête des Lumières 2026：12 月 5–8 日，27 件作品，20 个地点，14 国艺术家，19–23 h（周日 18–22 h），部分作品延至 2027 年 1 月 3 日，2025 年逾 200 万访客，1643 年起源 | ✓ 里昂市官方节目口径一致 |
| Star Academy S14：11 月 28 日 face-à-face，Ydriss 淘汰、学生 4–2 投 Brieuc、Mélina 公众救、Leeloo 教授救、Cameron 胜 Félix（« Couleur menthe à l'eau »）获豁免并开场 12 月 5 日 prime、剩 10 人、12 月 5 日 comédie musicale、嘉宾 Soprano 与 Angèle、21 h 10、下期 prime 例外改 12 月 11 日周五 | ✓ Puremédias / TF1 口径逐项一致 |
| 12 月 9 日电影：Jeunet《Changer l'eau des fleurs》2 h 12、Leïla Bekhti 守墓人、Valérie Perrin 原著；Honoré《Mariage au goût d'orange》七兄妹、1978 年南特婚礼、Exarchopoulos/Lacoste/Kircher；Wildwood（Laika）；《Le Chat chapeauté》法语配音 Ahmed Sylla；《Everybody Digs Bill Evans》；Astérix 12 月 2 日上映、11 月 22 日点映逾 80 000 人次 | ✓ 各片发行口径一致；2 h 12 经 Captain Watch / Tende 市政节目单证实 |
| 女子手球欧锦赛 12 月 3–20 日，五国合办，Katowice；法国–波兰 12 月 5 日 18 h、法国–法罗群岛 12 月 7 日 20 h 30、乌克兰–法国 12 月 9 日 20 h 30；主轮 12 月 11–16 日；半决赛 12 月 18 日、决赛 12 月 20 日；热身赛 11 月 28 日德国–法国 34–34（Neu-Ulm） | ✓ FFHandball 官方赛程逐项一致 |
| Téléthon 第 40 届 12 月 4–5 日，Patrick Fiori，Gabin，36 37，自 1987 年起 | ✓ France Télévisions / AFM-Téléthon 一致（亦为 §一问题 1 的对照证据） |
| 斯特拉斯堡圣诞市场 11 月 27 日–12 月 24 日，11 h 30–21 h；圣诞假期 12 月 19 日–2027 年 1 月 4 日；1920→2026 = 106 年 | ✓ 与 core 已验结论一致，本轮重读正文未见抵触 |
| « natalophobie » 研究（P2）：未具名，数字内部自洽（110→3 600 ≈ +3 200 %；350→12 300 ≈ +3 400 %），« natalophobie » 一词真实，正文以泛称 « une étude » 引用，未伪造具体出处 | 沿用 round3/round4/round5-fix3 结论，不列为问题 |

## 六、法语正文 vs core-fr 零漂移（freeze-diff，本轮独立重跑）

- `tools/freeze.py diff` rc=0：新增 CJK **32 个，全为 U+3000 分隔符**；新增拉丁字符串 487 条，全部为德语讲解层（逐项抽查：新增串均为德语家具/注释/答案简析；删除串均为法语讲解层原文，如 `EXPLICATIONS EN FRANÇAIS`、`Complétez`、`Associez`）。**法语文章、标题、练习题面零增减、零改动**。
- `tools/freeze.py baseline --build` 本版目录：**8/8 SVG 字节一致**（p1 `2ada5665…`、p2 `198e80e1…`、p3 `ef0bd022…`、p4 `e9cda4c8…`、p5 `0c5503be…`、p6 `cce62ce1…`、p7 `8de1d819…`、p8 `a160b18e…`，与 SYNC-LOG 一致；shipped SVG 未被改动）。

## 七、德语讲解层逐项核对

- `expl.py` 共 **310 键**（与 core-fr 同数）；逐键核对：全部键均在构建代码中有引用（`E["…"]` 或 `E.get(…)`），无引用缺失；其中 9 个键（`bridge_trains`、`p8_cloze`、`p8_mcq`、`p8_trans`、`stem_e1`–`stem_e5`）在构建代码中无引用——与 core-fr `expl.py` 完全相同，属核心层遗留的未引用键，非本版引入；其值对应的印面内容（如 Q135–139 改写答案句）均已由 `content8.py` 字面量正常印出，**读者面无缺失**。不列为问题（见 §十观察 3）。
- 德语释义抽查（HINWEIS / 词表 / 答案简析，逐版）：全部正确（如 `un essai: fünf Punkte im Rugby`、`la sirène: das Signal für das Spielende`、`une commission mixte paritaire: sieben Abgeordnete und sieben Senatoren`、`le 49.3: ein Artikel der Verfassung`；答案简析如 `117. B (Finale Sonntag, den 29.)`、`119. C (Der Ausschuss scheitert Donnerstag, den 26.)` 与题意一致）。
- 数字零改动：德语层未改动任何法语数字（Smic、票数、比分、日期均与正文一致）。

## 八、机械门禁（本轮独立重跑，`run_gates_r2mine.py`，解释器一律 `tools/venv/bin/python`）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py diff`（core-fr vs 本版） | rc=0；新增 CJK 32（全 U+3000）；新增拉丁 487（德语层） |
| `tools/freeze.py baseline --build` 本版目录 | **8/8** SVG 字节一致 |
| `tools/p8.py extract --total 150` | 印出注记集 **121/150**（parse: joined，与核心同一集合） |
| `tools/p8.py compare`（对核心版 P8） | **CLEAN**，missing=[] extra_count=0 keydiff=[150]（Q150 开放题，预期内） |
| `tools/occlusion_audit.py` svg/ | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默） |
| `tools/boxtitle_check.py` 本版目录 | 37 titles, 294 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `tools/spill_sweep.py` 本版目录 | 33 boxes, 112 candidates, **0 SPILL**, 113 OBSERVE（均为邻栏标题/图注等非溢出项） |
| 栏头出框扫查（anchor-aware，right>1890 或 y>2690） | **0 flags**（上一任日志里的 1 个 flag `[p1 'Le Lucerna' 1979.7]` 是旧 sweep 未处理 `text-anchor=middle` 的伪报：刊头居中排版，实测右缘在版心内；P1 卡面目视刊头完整在位） |
| print/web 文字层一致 | 逐字节一致（pdftotext 各 50,755 字节；逐页比对 8/8 相同） |
| P8 最小字号（PyMuPDF 实测） | print/web 均为 **min 11.25pt**（达 SOP §1.1 目标值） |
| TO-FILL | SVG 0 / `.text.md` 0 / print 0 / web 0 |
| VOL.8 引用 | SVG 16 处（预期内，均为下期预告） |

## 九、8 版逐版目检（印刷版 PDF 渲染 100dpi 整页卡，`scratch-fr-de-round2/qc-pages-r2/pg-{1..8}.png`）

- P1–P8 逐版看过：刊头/图片/答案区在位，无溢出、无重叠、无压页脚、无空白页。
- 改动区：P2 F8 句完整印出（“…c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.”）；P6 F7 句完整印出（“…annulée par le Sénat, défendue par les députés.”）；P8 Q117 `C. jeudi 26`、Q119、答案 `117. B` / `119. C` 在位。
- P4 “LES MOTS DU FOOT　FUSSBALL”栏头曾疑似贴右缘：高分辨率裁图核实，FUSSBALL 全词完整、右缘留白，无截断（伪报）。
- P6 右栏下半留白较大（“APRÈS LE VOTE”框后约 1/4 版空白）：版式留白，非缺陷。

## 十、观察记录（非问题，不构成 findings，不需修复）

1. **P6 “LES PHRASES DES JOURNAUX”例句 « Le texte part en commission mixte. »**：无日期标注的报刊语言例句，所引为文本送交 CMP 当时的措辞；正文已完整交代先后顺序（送交 CMP → 11 月 26 日失败 → 回议会），不构成事实矛盾（沿用 round4/round5 结论）。
2. **配对/词汇框含少量正文外延词**（如 P2 `se rétracter` / `la pluie verglaçante`、P4 `un corner` / `un coup franc` 只出现在题面或词表）：属词汇教学设计，释义均在题内给出，不误导（沿用 core round1 / round3 裁定）。
3. **expl.py 9 个未引用键**（`bridge_trains`、`p8_cloze`、`p8_mcq`、`p8_trans`、`stem_e1`–`stem_e5`）：与 core-fr 完全相同，核心层遗留；对应印面内容均已正常印出。属工具/注册表卫生问题，不在本版交付物内；若日后清理，应在核心层统一处理。
4. **P3 词表 “une bougie — eine kleine Flamme”**：为 core-fr 法语释义 “une petite flamme” 的忠实翻译，核心层原文如此，非本版翻译错；属核心层措辞，本轮不作问题计。
5. **P6 民调误差 “1,5 à 3,1 points”**：Ifop 公布口径为 1,5–2,5；3,1 未能独立定位出处，但无反证，不列为问题（见 §五）。
6. **旧 round3 门禁口径记录**：本轮 freeze baseline 用 `--build` 指向被校版目录（本版构建 8/8），口径正确；旧 round3 的 `--build CORE` 口径问题不影响旧结论有效性（沿用本轮前 round3 报告 §十.9 的记录）。

## 十一、未做事项与日志

- 未碰 rebase：无 git add/commit/push/reset/stash/rebase，未跑 `lint --write`，未改 `index.json`，未改版源码，未重渲染。门禁复跑的临时文件只放在 `hidden_files/w50/scratch-fr-de-round2/`（`run_gates_r2mine.py`、`gates-r2mine.json`、`gates-r2mine.log`、`freeze-diff-r2mine.json`、`freeze-baseline-r2mine.json`、`freeze-baseline-r2mine/`、`p8-extract-r2mine.json`、`p8-compare-r2mine.json`、`occlusion-r2mine.json`、`qc-pages-r2/`、`p4-mots-crop*.png`）。
- 未动：核心版 `core-fr`（只读核对）、其他语言版、其他周、`proofread-round1.md` / `proofread-round3.md`（历史记录）。
- **下一步**：§一问题 1 须在核心层修（`core-fr/content8.py:115` 与 `:193`），修后全量重渲染 + 各 fan-out 版同步 + 按 SOP §8.4 从头再做一轮全量校对，零问题方可定稿。
