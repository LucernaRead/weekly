# 校对报告 · 第三轮（同步后全量）— 2026-w50-fr-it

- **版次**：2026-w50，刊期 2026-12-07–2026-12-13，VOL 7
- **版**：法语版 · 意大利读者版（`2026-w50-fr-it`）
- **轮次**：第三轮独立校对（Q117 同步后全新一轮，SOP §8）
- **校对时间**：2026-12-02（UTC）
- **范围**：print PDF 为主、web PDF 复核；150 题答案逐题重推；全部事实断言逐项当日来源核实；Q117 同步五层验证；意大利语讲解层审计；全部机械门禁独立重跑；8 页逐张目检
- **结论：定稿**（零问题；仅 3 项非阻塞观察，见 §8）
- **工作日志**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-it-round3-q117/WORK-LOG.md`（全部命令、日志、渲染图均在该目录）

> 本文件覆盖 2026-12-02 07:14 的同步前 round3 旧版。Q117 同步（`SYNC-LOG.md`，2026-12-02 10:22–10:40 UTC，`content8.py:101` 一行改动）后，本轮为全新全量校对，非增量复核。

## 1. 产物 SHA 核对（与任务简报一致）

| 产物 | 大小 | 页数 | SHA-256 |
|---|---|---|---|
| print `La-Lucerna-VOL7-fr-it.pdf` | 11,026,424 B | 8 | `ee6bfc9013e12abe5db098805e98bb370fd1d57734b0b2f822c0fff13a74f89b` |
| web `La-Lucerna-VOL7-fr-it-web.pdf` | 1,127,715 B | 8 | `237d26b64a7de02a349bee10df0bcce805ba529d12d01d1219ff11f7a5410ad6` |
| `.text.md` | 50,126 B | — | `09856c402a4af1830c673f20980fa13a22bd3ff601a2a7c09445d3761cb2c52a` |

SVG 8 页 SHA 与 KIT §四逐一相符（p1 `e7f5df05…`、p2 `f5ba0cd2…`、p3 `bf8c86d1…`、p4 `dd54c00c…`、p5 `6bbf1450…`、p6 `11a19dc2…`、p7 `813ed0ed…`、p8 `fc581f5d…`）。

## 2. Q117 同步五层验证（全部通过）

| 层 | `jeudi 26` | `mercredi 26` | 说明 |
|---|---|---|---|
| `content8.py` 源码 | 2 | 0 | Q117 C + Q119 C |
| `svg/p8-exercices.svg` | 2 | 0 | 同上 |
| `.text.md` | 4 | 0 | 另 + P1 ×2（头版日期行） |
| print 文字层 | 4 | 0 | 同上 |
| web 文字层 | 4 | 0 | 同上 |

- Q117 题干已为：`117. La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26`；答案键 **B**（`117. B (Finale domenica 29)`）未变。
- Q119 未动：`119. C (La CMP fallisce giovedì 26)`；`mercredi 18` 在 `.text.md` 与 print 层各 1 处（Q119 A，2026-11-18 确为星期三），正确。
- 核心版亦复核：`core-fr/FIX3-LOG.md` 在位；核心 `.text.md` Q117 为 `C. jeudi 26`，`mercredi 26` 计数 0。
- 日期星期全部以 `TZ='Europe/Paris' date -d` 复核：2026-11-26 星期四、2026-11-18 星期三、2026-11-29 星期日、2026-12-12 星期六、2026-12-07 星期一、2026-12-01 星期二、2026-12-05 星期六、2026-12-06 星期日、2026-11-22 星期日、2027-01-03 星期日、2026-12-19 星期六、2027-01-04 星期一、2026-12-18 星期五、2027-02-06 星期六、2026-11-09 星期一、2026-12-17 星期四、2026-12-04 星期五、2026-12-11 星期五、2026-12-13 星期日、2027-04-18 星期日、2026-11-21 星期六、2026-11-28 星期六、2026-12-02 星期三、2026-12-03 星期四、2026-11-27 星期五、2026-11-30 星期一、2026-12-08 星期二、2026-12-09 星期三、2026-12-10 星期四。文中所涉日期星期全部一致。

## 3. 全文重读与 150 题答案重推

- 150/150 题答案齐全；分页面题数 P1–P8 为 10/15/18/18/17/18/12/42；难度 A2 52 / B1 75 / B2 23。
- 附录答案解析 150/150 齐全，无缺失；附录与 print P8 交叉核对全部在位（布局抽取的 23 处表观不匹配均为分栏顺序伪影，逐项在纯文本层验过在位）。
- **答案逐题独立重推，全部与答案键一致**，含：Q5 201、Q10 B（4–6 déc.）、Q21 C（+3 200%）、Q26–30 V/F/V/F/V、Q31–34 27/19/9/12、Q38–43 Lyon / 8 / 2 h 12 / gratuite / 2 / 38 ans、Q44–48 A/B/A/B/A、Q56–61 29 / Lens / Le Mans / Paris FC / 14e / Katowice、Q62–66 B/B/B/A/C、Q79–84 B/B/B/B/B/C、Q97–104 a gagné / s'illumine / choisir / seront / plus âgée / vote / échouait / met、Q105–108 改错、Q109–116 完形、Q117–124 B/A/C/B/A/B/A/B、Q125–129 A/B/A/A/A、Q130–139 按键、Q140–144 a/b/c/d/e、Q145–149、Q150 开放题。
- P7 金句 8/8 与 P1–P6 正文逐字相符；P1 目录页码与实际页码一致；VOL.8 指向 16 处（`.text.md` 与 print 层一致），均为前瞻性预告，无已写结果。
- 读者面文本内部标记：TO-FILL / TODO / FIXME / SOP / cover / lint / proofread 在 `.text.md` 与 print 层均为 0（TO-FILL 仅见于源码注释 `expl.py:7`、`content12.py:5`，不印刷；8 页 SVG grep TO-FILL 均为 0）。
- `ABSTRACT.txt`：一行意大利语，无 ASCII 双引号，含品牌/目标语/150 题/A2–B2/7–13 dicembre 2026；320 字节。
- 拼写扫查：无重复词、无 ASCII 双空格（命中均为误报：U+3000 分隔符、版式重复标题）；算术复核：1 501,94 − 1 477,93 = 24,01 ✓；J12 进球 1+7+4+3+5+2+2+5+4 = 33 ✓；« natalophobie » 3 600/110 ≈ 32,7×（+3 200%）✓、~12 300/~350 ≈ 35,1×（+3 400%）✓；范文 97 词（80–100 区间）✓。

## 4. 事实断言逐项核实（2026-12-02 当日来源，全部通过）

| 断言 | 核实结果 | 来源（2026-12-02） |
|---|---|---|
| 橄榄球决赛：法国 40–34 南非，Twickenham，11 月 29 日星期日，首夺 Nations Championship；Attissogbe 终场哨后制胜达阵（84 分钟），法国一度只剩 13 人，双方各 4 个达阵，Ramos 4 罚 + 4 转换；周一登顶世界第一；下场法国–威尔士 2027-02-06 17h40 法兰西体育场 | ✓ | AFP / Reuters / Boursorama / Orange / Sportradar；Six Nations 官方赛程（rugbypass、stade-toulousain.fr） |
| Ligue 1 J12 全部 9 场比分与积分（PSG 29、Paris FC 23、Marseille 21、Brest 21）；J14 12 月 11–13 日赛程逐场一致；J13 12 月 4–6 日 | ✓ | LFP 赛程/积分（多源交叉） |
| Miss France 2027：12 月 12 日星期六，Futuroscope Arena，31 位候选人，TF1 21h10，Jean-Pierre Foucault 主持（第 32 届），主题 « Les Miss et la mode »，Hinaupoko Devèze 加冕继任者；Mandy Goudal（Poitou-Charentes）38 岁、史上最年长、两孩之母；Marie Villez（Picardie）文化常识奖 16,5/20 | ✓ | Wikipedia Miss France 2027、coulisses-tv.fr |
| Téléthon 2026：12 月 4–5 日，第 40 届，代言人 Patrick Fiori，大使 Gabin，捐款 36 37，自 1987 年起 | ✓ | France Télévisions / AFM-Téléthon |
| 里昂灯光节 2026：12 月 5–8 日，27 件作品、14 国、约 20 个点位、19–23 时（周日 18–22 时）、免费；2025 年「超过 200 万」人次 | ✓ | 官方手册（2025 年 2 000 000 人次、23 件作品）+ Wikipedia |
| Smic：12 月 1 日 +1,6%，净 1 501,94 €（原 1 477,93 €，+24,01 €），时薪毛 12,31→12,51 €，décret n° 2026-1082（2026-11-25），11 月 9 日社会会议后宣布；2026 年第三次上调，全年 +5,3% | ✓ 精确到分 | Service-public.gouv.fr / LégiSocial |
| 3% 平台/AI 税：参议院 11 月 26 日星期四通过，修正案 I-3054 rect. bis（Cédric Vial + 8 人），政府持反对意见；整体预算庄严表决 12 月 9 日；CMP 12 月中旬 | ✓ | ppc.land / maccus.fr |
| 预算/CMP：CMP 11 月 26 日星期四失败（7 名众议员 + 7 名参议员，约 1 小时 15 分）；参议院 11 月 18 日通过社保预算 201–124、15 票弃权；国民议会 10 月 23 日否决收入部分 115–1；50 天期限 11 月 26 日午夜到期（宪法第 47-1 条）；12 月 7 日起新读；养老金改革暂停条款由参议院恢复 | ✓ | retraiteenfrance.fr、franceactus.info、Public Sénat（多源） |
| Star Academy S14：10 月 10 日开播，Vianney 代言人、Mosimann 校长、Nikos Aliagas 主持，主题曲 « Dans un autre monde »（Céline Dion）；Ydriss（19 岁）11 月 28 日星期六淘汰，学员 4–2 投票选 Brieuc；Cameron 凭 « Couleur menthe à l'eau »（Eddy Mitchell）击败 Félix 获豁免，开启 12 月 5 日黄金档；Soprano + Angèle 为 12 月 5 日音乐黄金档（21h10）嘉宾；剩 10 名学员 | ✓ | Wikipedia S14、mradio.fr、serie-news.com |
| 女手欧锦赛 2026：E 组卡托维兹（Spodek），法国–波兰 12 月 5 日星期六 18h、法国–法罗群岛 12 月 7 日星期一 20h30、乌克兰–法国 12 月 9 日星期三 20h30；主轮 11/13/15/16 日，半决赛 18 日，决赛 20 日；热身法国–德国 11 月 28 日 34–34（Neu-Ulm），11 月 26 日 32–27 负 | ✓ | FFHandball、equipe-france.fr、handball-world.news |
| 12 月 9 日星期三影讯：« Changer l'eau des fleurs »（Jeunet，Leïla Bekhti 饰守墓人，改编 Valérie Perrin，2 h 12）、« Mariage au goût d'orange »（Honoré，Adèle Exarchopoulos、Vincent Lacoste、Paul Kircher，七兄妹，1978 年 3 月南特婚礼）、« Wildwood »（Laika，Travis Knight）、« Le Chat chapeauté »（法语配音 Ahmed Sylla）、« Everybody Digs Bill Evans »（Grant Gee）；« Astérix : Le Royaume de Nubie » 12 月 2 日上映 | ✓ | cine-sport.fr、sortiraparis.com、artistikrezo.com、tende.fr 等多源（片长 2 h 12 多源一致；注：elle.ch 一处误作 12 月 16 日，与多数来源及发行信息不符） |

- « natalophobie » 谷歌趋势研究本身无外部独立来源可验；其内部算术已复核无误（见 §3），属引用研究口径，非本版事实错误。
- 仅一项软数据作观察（非缺陷，见 §8 第 2 条）：「圣诞礼物平均预算约 471,60 欧元」。

## 5. 意大利语讲解层审计

- 通读 `expl.py` 全文（363 行，310 键）：讲解全部为意大利语。法语仅出现在：被释义的法语词头、按设计的冻结法语题干 `stem_e1`–`stem_e5`、「Punto di grammatica」行中的法语语法形态、按设计的法语版式标题（刊头/栏名）。讲解位置无法语句子，无中文或英文残留。
- FIX1 各项在位：D1 `box_senat` = `Il testo va alla commissione mista.`；D2 `n_fill5f` = `Andare al Futuroscope`；L1 `n_gp3` = `quattro infiniti: choisir`。Q58 Lille 版在位（`n_micro4c` = `Le Mans vince contro il Lille`；P8 答案 `58. Le Mans (Le Mans vince contro il Lille)`）。`head_chiffres` 为纯法语 `LES CHIFFRES DU SPORT`（按设计）。另两处 `torna all'Assemblea`（P2 `date_7` 日程、P6 `g6` 词表）语境正确，未动。`n_gp3` 注：#99 不在 PRINT_NOTES，P8 仅印 `99. choisir`（按设计）。P8 与核心版相同的 3 处注（#17 `(tu → vas)`、#104 `(mettre → met)`、#146 `(21 h 10)`）为法语动词形态/时间教学内容，非未译残留。
- round2 遗留的两项核心层观察（非本版缺陷，见 §8 第 3 条）。

## 6. 机械门禁（全部独立重跑，全部通过）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline --build production/2026-w50/2026-w50-fr-it`（本版独立重建，非核心版构建） | **8/8 SVG 逐字节一致**；已发 SVG 未被该次运行改动（重哈希确认） |
| `freeze.py diff` vs 核心版 SVG | 新增 CJK **28**（全为 U+3000，分页面 4/6/4/4/5/2/2/1），新增 Latin **483**——与 KIT 一致（round2 遗留的 485/483 数字项已解决，现 KIT 为 483） |
| `p8.py extract` | 标注集 **121/150**（解析：已合并） |
| `p8.py compare` vs 核心版 | **CLEAN**；noted=121，missing=[]，extra_count=0，keydiff=[150]（开放题，预期内） |
| `occlusion_audit.py` | 自检通过（6 类植入全部触发）；本版与核心版均为 **0 告警**，无新增 |
| `boxtitle_check.py` | 37 标题、282 正文行，**0 DEFECT、0 OBSERVE、0 边缘** |
| `spill_sweep.py` | 33 框、111 候选，**0 SPILL**，111 OBSERVE |
| 标题溢出扫查（`sweep_text_overflow_fr_it.py`） | **0 告警**（right>1890 或 y>2690） |
| print/web 文字层一致性 | `pdftotext` 纯文本抽取各 50,410 B、逐字节一致；逐页 `-layout` 抽取 8/8 页一致 |
| P8 最小字号（PyMuPDF） | print 与 web 均为 **11.25pt**（各 495 个跨度），≥ 9.75pt 下限，达 11.25pt 目标 |
| 页脚侵入检查（PyMuPDF） | 全页无 y=2000pt 以下跨度 |

## 7. 目检（print PDF 110 dpi 渲染，8 页逐张）

- **P1**：刊头、头条、日程、目录、1920 年球队照片 + 图注、Q1–10 齐全。
- **P2**：Smic 文章、Bruegel 图、日列表、Q11–25；文章第 2 栏中部断句流向第 3 栏（« Et les marchés de Noël ? À / Strasbourg, … »）为正常分栏流转。
- **P3**：灯光节文章、Méliès 图、Q26–43；词表、ZOOM 框、DATES À RETENIR 框完整。
- **P4**：`LES CHIFFRES DU SPORT` 纯法语栏头在位；Q58 题干 `Lille a perdu contre ___, le promu.` 在位；J12 赛果、辩论框、词表完整。
- **P5**：Star Academy 文章、Chéret 海报、Q62–78；Q72 题干 `… au Futuroscope` 在位。第 4 栏辩论框下方大片空白为框高本身，非缺陷。
- **P6**：引用框新译 D1 `Il testo va alla commissione mista.` 在位；日历框（9 行）完整；LES MOTS 85–88 词表完整。
- **P7**：三级语法、`quattro infiniti` 标题、Q97–108、读者来信、VOL.8 预告在位。
- **P8**：Q109–150 题干、范文、Atget 照片、全部答案在位；Q117 整题在同一栏内；Q119 `A. lundi 16 B. mercredi 18 C. jeudi 26` 在位。
- **无溢出、无遮挡、无压页脚、无穿字线、无空白页。**

### 词框/列表跨栏断裂（单列项）

- **无任何带框词表或列表跨栏断裂**：P1 LES DATES、P2 DIRE LA DATE + D 22–25、P3 LES MOTS DE LA FÊTE / ZOOM / DATES À RETENIR、P4 LES MOTS DU FOOT / LES CHIFFRES / 49–52、P5 MOTS DE LA TÉLÉ / 73–76、P6 LE CALENDRIER / LES MOTS 85–88 / TRE DATE PER CAPIRE、P8 140–144 均完整落在单一栏/框内。
- 仅一处流式文本换栏（观察，非缺陷，见 §8 第 1 条）：P7 流式栏目 « LES PHRASES DE LA SEMAINE » 中金句 #5（« La plus âgée, Mandy Goudal… »）与 #7（« Si la commission mixte paritaire de décembre échouait… »）在 fr-it 版中句中跨栏断开，而核心版中各占一栏完整（已渲染核心版 P7 对照 `r3-core-p7-7.png`）。原因为意大利语语法点行更长；阅读顺序连续无歧义，与正文分栏流转同一机制。

## 8. 观察（非阻塞，不构成未定稿理由）

1. **P7 金句 #5、#7 句中跨栏**（见 §7）：阅读顺序连续无歧义，属版式流转，非错误；如后续改版可酌情收紧意大利语语法点行长，无需为此返工。
2. **「圣诞礼物平均预算约 471,60 欧元」**：该精确数字仅见于一家 2026 年低权威内容站（fr.accio.com）；其他 2026 年晴雨表口径不同（Ankorstore 478 € 全包；Cofidis/CSA 581 € 含 340 € 礼物；Havas 252 € 礼物）。文中已写 « environ »（约），不构成事实错误；建议后续版本引用时注明来源口径。
3. **round2 遗留的核心层观察（非本版缺陷）**：P3 词表 « une bougie — una piccola fiamma »（bougie = 蜡烛，非火焰；核心版措辞）；P6 Q87 配对释义 « un vote — décider ensemble »（宽松，但配对唯一确定，答案键正确）。两项均在核心版层面，如需改动应在核心版处理，不影响本版定稿。

## 9. 问题清单

**无。** 本轮未发现任何阻塞问题；§8 三项均为观察，不构成返工项。

---

*校对员：第三轮独立校对 · 2026-12-02 · 只读核查，未修改任何版文件，未提交、未推送、未运行 lint。*
