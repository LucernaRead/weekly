# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 英语（en）讲解版

- 目标语：法语（fr）；读者母语：英语（en）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为英语（en）。
- 讲解层：`expl.py` 共 310 键，全部本期原生英语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用；`note_wrap` 为 `half`，译注前缀 `gloss_prefix` 为 `NOTE　`。家具字符串取自 `tools/tables.py furniture en --target fr --week 2026-W50`；徽章 `TEXT IN FRENCH　EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS`。

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §六）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-en/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同，标题字号补丁除外，见下）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。标题字号补丁（`HEAD TOO WIDE` 实测后按最大适配字号修）：
content12.py：sommaire 24→23pt、head_budget3 23→21pt；content34.py：mots_fetes 23→21pt、chiffres 23→20pt、mots_tennis 23→22pt。
构建器：`hidden_files/w50/scratch-fr-fanout-A/translate_expl.py`（en/de/es）/`translate_it.py`（it，原生意大利语写就，非经英文转译；`translate_expl.py` 的 `write_edition` 复用，310 键全覆盖断言 + 5 条冻结键逐字节核对）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-en
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-en.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-en-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（Q117 同步后收尾员独立重跑，见 SYNC-LOG.md；仅 P8 因 Q117 同步而变哈希，其余 7 页与 Q58 同步态逐字节相同；fix4 同步（2026-12-02）后仅 P2/P6 再变哈希，其余 6 页与 Q117 态逐字节相同（见 SYNC-LOG.md）：p1 `c0802af0ff982e086a40ecccfe67e72713fb7865bd81d73f7a8dd072973fe87f`、p2 `eaa8d73ab10d874a4a84a8412e2b9e485bccbc8b02b2edb86705727e72434894`、p3 `747b9d9a791b8b0512f15384ccf2086a824a444f78d84d29014de9f80f2764f2`、p4 `fffdceaa4e00d0d4f75b3509420b9a2c7ebd83d6641bde6b5c2ffea26eaeb565`、p5 `00a039f55c99a8279d8d638d4aebc29892c01294bfb098785f69759c2631a4db`、p6 `761370d61c83269b4bf507cc20a3d4958f99981dc847e3cf69100ca993731c40`、p7 `a41843e86bfd0142944131d6ff42bef86c43435a9595e3baca0dead3fa48bff6`、p8 `fb78c5125921d8ae5bc8e42c17b4cd9aae20ec7fde2c3b0f62f93e8b429ba5f9`；与 fix1 定稿比，P4/P8 两页哈希已变）；`freeze.py diff` 对核心版：新增 CJK 字符 {'\u3000': 33}（拉丁版仅 U+3000 分隔符，即讲解层分隔）；`audit_freeze_diff.py`（v2，冻结字面逐条核对 + 数字 token 核对）：**PASS**（326 条冻结字面零缺失，新增数字 token 0 个）；removed 清单人工逐条审过，全部为讲解层/家具（P4 « Allez ! » 等法语感叹句在版内 1:1 保留、P8 法语答案干在版内保留，仅括号内注记译成读者语，见工作记录 `progress-attempt4.md`）。
- 印刷版 PDF：8 页，**11027665 字节**，SHA-256 `924c742ff164ad2eb8587c8a7f9e9d2ec595bdd8365f36e3e7d22b065997c7b9`（fix4 同步后重渲染，见 SYNC-LOG.md）。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1128927 字节**（< 7 MB），SHA-256 `859cbe9c818001e290d9f4166281c0a55fe5f3e235c0ed15c245412eef234ceb`；`pdftotext` 印刷版/网页版文字层逐字节一致（`-layout` 各 104472 字节；默认提取各 49797 字节，文字层完整）。
- `.text.md`：`2026-w50-fr-en.text.md`，**49590 字节**，SHA-256 `8c9e5069c14615b31943974ed415f31d20c109a991f2ec7805d4cfda0a1f7447`（547 条目、150 题、Answers 附录 150/150 逐号核对齐全；与 Q117 同步版 diff 恰为 F7/F8 两行，见 SYNC-LOG.md）。
- `ABSTRACT.txt`：一行英语，无 ASCII 双引号：France win a first world rugby title 40–34 over South Africa, Lyon lights up for the Fête des Lumières, the budget returns to the Assembly and Miss France 2027 is previewed: a French weekly for English-speaking readers learning French by reading — 150 exercises, A2–B2, 7–13 December 2026.
- P8 最小字号：**{'print': 11.25, 'web': 11.25}**（PyMuPDF 实测，≥ 9.75pt 下限；SOP §1.1 目标 11.25pt）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- 奶油盒标题扫描：BOXTITLE 37 titles, 286 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题**（2026-11-30 收尾员逐版看印刷卡面（cards/*.png 8 张拼板目视）：8/8 齐全，刊头/图片/答案区在位，无溢出、无空白页、无压页脚，零问题。）。fix4 同步后 2026-12-02 接续员重看印刷版 PDF 渲染的 8 张整页卡（`hidden_files/w50/scratch-fr-sync-C/qc-pages/` 拼板，P1–P8）：P2 F8「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」与 P6 F7「annulée par le Sénat, défendue par les députés」均已印出（另有改动区全分辨率裁图），8/8 齐全、无溢出、无空白页、无压页脚，零问题。

## 五、修正记录

- **fix4 同步（2026-12-02，核心版 fix4 定稿 round5 零问题后）**：三项——Q117（`content8.py:101` `C. mercredi 26` → `C. jeudi 26`，本轮前已同步在位，本次复核未动）、F7（`content56.py:103` P6 养老金暂停句主语写反：`rétablie par le Sénat, refusée par les députés` → `annulée par le Sénat, défendue par les députés`）、F8（`content12.py:171` P2 礼物均价：`environ 471,60 euros` → `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`）；`content56.py` / `content12.py` 改后与核心版逐字节相同。`expl.py` 未动（无注记引用旧句）。同步后核验：源码 + SVG + print/web PDF 文字层 + `.text.md` 五层——旧写法四串五层全 0；`jeudi 26` 五层各 4 处；F7/F8 新句在源码/SVG/`.text.md` 各 1 处，print/web 文字层因多栏排版精确整句计数为 0 但词句均在层内（`pdftotext` 直验 + 改动区全分辨率裁图在位）；`.text.md` 与 Q117 同步版 diff 恰为 F7/F8 两行；仅 P2/P6 两张 SVG 变哈希，其余 6 页逐字节相同；门禁全绿（freeze 8/8、p8 compare CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致、P8 最小字号 11.25pt、8 卡目检零问题）。详见 SYNC-LOG.md。修完不等于定稿，须另派 round2/round3 全量校对。
- **fix1（2026-12-01，接续前任中断）**：前任已在 `expl.py` 改对三处、未渲染未写日志；接续者核对无误后全量重渲染 + 全部门禁重跑（见 §四、FIX1-LOG.md）。三处均为核心版法语注记本身有错、英文版不可照抄：
  - D1 `box_senat`（P6 句 « Le texte part en commission mixte. »）：'The bill goes back to the Assembly.' → 'The bill goes to the joint committee.'（核心注 "Le texte repart à l'Assemblée." 方向错；P6 NOTE 盒另有 `g6` "une nouvelle lecture: the bill goes back to the Assembly" 是另一条、语境正确，未动）
  - D2 `n_fill5f`（P5 填空 "Pour voir la soirée, on peut ___ au Futuroscope."）：'Go to the cinema' → 'Go to Futuroscope'（核心 "Aller au cinéma" 错）
  - L1 `n_gp3`（P7 "Une semaine en quatre temps : gagner, voter, s'illuminer et ___."，四项皆不定式）：'four tenses: choisir' → 'four infinitives: choisir'（核心 "quatre temps" 错；P7 正文 "*Grammar point: four infinitives*" 本就正确，佐证改向）
  - Q58 同步（2026-12-01，核心版 round4/FIX2 定稿后；取代本节 fix1 时的“Q58 未动”）：按核心版新裁定（协调员 2026-12-01 14:22：Q58 须与本期印出的 J12 赛果表 `Le Mans – Lille 2-1` 一致）三处由 Marseille 改回 Lille——P4 辩论框 `sa victoire à Marseille` → `sa victoire contre Lille`、Q58 题干 `Marseille a perdu contre ___ , le promu.` → `Lille a perdu contre ___ , le promu.`、P8 答案注记（`n_micro4c`）`Le Mans win at Marseille` → `Le Mans beat Lille`；答案键仍为 Le Mans，词库、赛果表未动。同步后收尾核验：源码 + SVG + print/web PDF 文字层 + `.text.md` 四层三处全为 Lille，旧措辞（`Marseille a perdu` / `victoire à Marseille` / `win at Marseille` / `gagne à Marseille`）0 残留；`.text.md` 其余 `Marseille` 出现均为合法（积分榜、Lyon–Marseille 赛程、`Auxerre – Marseille 0-2`）。详见 SYNC-LOG.md。
  - 随带同步：`.text.md` 由源稿导出器重跑，仅 2 行随注记修正而变（765 行 box_senat、1081 行 72. aller），547 条目 / 150 题不变。
- **Q117 同步（2026-12-02，核心版 Q117 定稿后）**：P8 评估 Q117 干扰项 C 星期错误——`content8.py:101` 题干 `C. mercredi 26` → `C. jeudi 26`（11 月 26 日确为周四）；答案键仍为 B（`n_mcq_b1`，`dimanche 22`），Q119（`C. jeudi 26`）本就正确未动；`content8.py` 改后与核心版逐字节相同。同步后收尾核验：源码 + SVG + print/web PDF 文字层 + `.text.md` 五层新写法各 2 处（Q117 + Q119），旧写法 `mercredi 26` 五层全 0；`.text.md` 与 Q58 同步版 diff 恰为 Q117 一行（行 989），print 文字层 diff 恰为一行（行 809）；门禁全绿（freeze 8/8、p8 compare CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、P8 最小字号 11.25pt）。详见 SYNC-LOG.md（本版已改写为 Q117 收尾，Q58 记录摘要附于其 §五）。
- fr-fr 误建同语配对目录已整目录删除（attempt 4 接手时仅构建代码 + 8 张 SVG，无 PDF/KIT/ABSTRACT/定稿产物）；fr-it 版由本轮新建。
- 标题字号补丁 5 处（HEAD TOO WIDE 实测后按最大适配字号修，见 §三）。
- P8 注记核查（check_p8notes.py）：Q17「tu → vas」、Q104「mettre → met」两处注记与核心版逐字相同，裁定为法语动词形态教学内容（注记本身即所教法语形式），保留法语，非漏译；pt 课程 8 键（20/36/40/41/43/74/76/95）注记均已译成英语（36/74/76 两版均无注记）。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：法语核心版 SVG 内无字面 `TO-FILL` 字符串（grep 0 处；该数字为西班牙语核心版口径）；填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见核心版 KIT §九 10 项清单。
- 本版为恢复协调员 attempt 4（2026-11-30 23:00 UTC 接手）续做：fr-fr 误建同语配对目录已整目录删除（仅构建代码 + 8 张 SVG，无 PDF/KIT/ABSTRACT/定稿产物）；fr-it 版由本轮新建（`translate_it.py`）；en/de/es 复用 attempt 3 已渲染的 SVG（freeze baseline 8/8 复核通过），未盲目重做。
