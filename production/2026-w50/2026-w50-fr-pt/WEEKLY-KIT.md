# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 葡萄牙语（pt）讲解版

- 目标语：法语（fr）；读者母语：葡萄牙语（pt）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为葡萄牙语（pt）。
- 讲解层：`expl.py` 全部本期原生葡萄牙语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用。家具字符串取自 `tools/tables.py furniture pt --target fr --week 2026-W50`。
- 构建方：fr-fanout-B 接续（2026-12-01，前任 23:59 断线后接手；pt/nl/ru 的 SVG 已出、PDF 已渲，槽位修复后 SVG 过期，本轮重跑 SVG→重渲染→重跑全部门禁）。**本 KIT 不宣布定稿；定稿须另派独立校对一整轮全量零问题。**

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §六）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-pt/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content*.py`、`bslib4.py`、`run.py` 与核心版相同，标题字号补丁除外，见 §五）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-pt
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-pt.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-pt-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。FIX1 重导后与 round1 版仅 4 行不同（F1/F2/F4/F5 四处修复；F3 注记不在导出范围内）。

## 四、门禁输出（实测，全绿；本轮在当前成品上重跑）

- `run.py` exit 0；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。P8 keys 流止于 col 3 y=2116.0（底边 2560），Atget 图已放。唯一警告 `HEAD TOO WIDE [P6-ex]`（FIX1 F5 栏头改长所致），已裁定非缺陷：栏头右缘 528.1px，距右侧 B1-83 芯片（x=538.5）留 10.4px，卡面目检完整无重叠。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。注：旧 SVG 上曾报 7 处 EDGE（均为槽位栏头出右页边），§五修复后复测归零。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**（keydiff 仅写作题 #150，core 法语键 vs 本版葡语键，讲解层译文，预期差异）。
- 冻结：`tools/freeze.py baseline`（core-fr 重跑）**8/8** SVG 逐字节一致；`freeze.py diff` 对核心版：新增拉丁串 472（均为葡萄牙语讲解层）、移除 445（法语讲解层/家具串），新增 CJK 41 个，全为 U+3000（全角空格分隔符）；F1/F2/F4/F5 新文句均在新增串中，F3 注记按 P8 长度规则不印出（见 §七）。本版与核心仅 `expl.py` 不同，冻结法语正文无从被移除。Q58 同步后重跑：新增拉丁串仍 472、新增 CJK 41（Q58 三处均为法语/葡语拉丁串替换，不增 CJK）。Q117 同步后重跑：新增拉丁串仍 472、新增 CJK 41（Q117 为法语拉丁串内替换，不增量）；freeze diff pre-sync → post-sync 仅 p8 +1/−1 串（新增 `C. jeudi 26`、移除 `C. mercredi 26`）。fix4 同步后重跑：新增拉丁串仍 472、新增 CJK 41；freeze diff pre-sync → post-sync 仅 p2/p6 变化（p2 新增 3 串、移除 1 串；p6 新增 1 串、移除 1 串，均为 F7/F8 句，见 §十一）。
- 印刷版 PDF：8 页，**11,030,673 字节**，SHA-256 `c56dbae273eac3204dd5f7e19bd77c93910d7cfd17e3b74cdfdeead483f161a4`（fix4 同步后，2026-12-02 19:06–19:08 UTC 重渲染；旧 F6 指纹 `64e88711…` 11,030,614 B 作废，+59 B）。**F6 重渲染后逐字节相同（见 §十）**。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1,131,945 字节**（< 7 MB），SHA-256 `3f14db1b956676cbc511153d4fc2c70861067459034354dcf89d59852f1af743`（fix4 重建；旧 F6 指纹 `2fc7b236…` 1,131,885 B 作废，+60 B）；`pdftotext` 印刷版/网页版文字层逐字节一致（`-layout` 各 106,691 字节；无 layout 各 50,771 字节，旧 50,728 B，+43 B 与 F7/F8 两句改动一致）。
- 8 SVG SHA：p1 `93aba1aa00f209b4d79740003249eb6c14044d770b9433d11776958d4d50a580`、p2 `6526d5e05ac8b14b67e9d2d8c93a2c5e462719705f4296cec90a2a3a058446d5`、p3 `f953bd42bcaf85842028eb1ec03ef6e0f36fda3f42a452a6f8507923312c175f`、p4 `91e197e29c0fc83ce69f3172cdfda4e7a91b87a8ba98e4587eb1e7b4d8c5cb29`、p5 `3e521911da3d375833fa53afe67bed9a7406991cccb77b76c1a7d515fb480bdc`、p6 `e98b5e16823a46797326dc1eb213ce2ff6ba6ca2d956788554581d73b55891e0`、p7 `b3f89eb547063674a2e0606f31b05be8cbc5c40360316b64ddb0c84085890d2c`、p8 `64c7dd4fed89d804a0ab41a0ad1e6d4b475e81f8c39518e0a4e9354e59a8ea32`（fix4 同步后仅 p2/p6 变化，恰为 F8/F7 所在页；其余 6 页与 F6 后逐字节相同）。
- `.text.md`：`2026-w50-fr-pt.text.md`，**50,477 字节**，SHA-256 `9f48531f943b383c0d40245146af84e7596bb30470c520de24886cb08b10545c`（547 条目、150 题、Answers 附录 150/150 逐号核对齐全；图片说明 48 行；fix4 同步重导 diff 恰 2 行 L211 F8、L683 F7）。
- `ABSTRACT.txt`：一行葡萄牙语，无 ASCII 双引号：Os Bleus campeões 40-34, o orçamento sem acordo, a Festa das Luzes de Lyon, a Miss França e o 40.º Téléthon: um semanário francês para leitores de língua portuguesa que aprendem francês a ler — 150 exercícios, A2–B2, 7–13 de dezembro de 2026.
- P8 最小字号：**11.25pt**（PyMuPDF 实测，print PDF 第 8 页 506 spans；达 SOP §1.1 目标值）。
- 栏头/溢出扫查：`boxtitle_check` 40 titles、278 body lines，**0 DEFECT、0 OBSERVE**；`spill_sweep` 33 boxes、112 candidates，**0 SPILL**（112 OBSERVE，均非溢出）。
- P8 简析逐条核对：与核心附录逐题比对，简析无漏译；与核心完全相同的注记仅 3 条，均为语言中立内容——#17 `(tu → vas)`、#104 `(mettre → met)`（法语动词变位，键本身留法语）、#146 `(21 h 10)`（时间值）。
- 门禁输出存档：`hidden_files/w50/scratch-fr-fanout-B/` 下 `freeze-pt.{json,log}`、`p8-compare-pt.json`、`p8-extract-pt.json`、`occlusion-pt.{json,log}`、`sweep-fr.log`、`pt-run3.log`、`pt-render2.log`、`render_all2.out`。FIX1 门禁输出存档：`hidden_files/w50/scratch-fr-pt-fix1/` 下 `gates-fix1.log`、`freeze-diff.json`、`p8-compare.json`、`occlusion.json`、`boxtitle/`、`spill/`、`render-fix1.log`、`acquire4.log`。

## 五、修正记录（冻结裁决）

- 栏头字号补丁（前任，HEAD TOO WIDE 实测后修）：`lire` 22pt、`outils` 24pt；短译注保留、长法语栏头留法语单语。
- 固定槽位栏头（`p.text` 画在固定框内，`run.py` 不报警，occlusion 只报出页边）：12 槽位中 9 处超框，按 W49 模式修（法语 + 单字译注 / 法语单语），以 unkerned 实测为准，全部 ≤400.5（`head_3dates` 框题限 404.5）：`mots_fetes` →「LES MOTS DE LA FÊTE　FESTA」、 `zoom` →「ZOOM　LES CHIFFRES DE LYON」、 `dates3` →「DATES À RETENIR　DATAS」、 `chiffres` →「LES CHIFFRES DU SPORT」（法语单语）、`mots_tennis` →「LES MOTS DU FOOT　FUTEBOL」、 `sortir` →「OÙ SORTIR CETTE SEMAINE」（法语单语）、`mots_photo` →「MOTS DE LA TÉLÉ　TV」、 `cine` →「LE CINÉMA DU MERCREDI　CINEMA」（399/400.5，贴边但框内）、`3dates` →「TROIS DATES POUR COMPRENDRE」（396/404.5，贴边但框内）。修复后 SVG 重跑、PDF 重渲染、门禁重跑（旧 PDF SHA 作废）。
- P8 答案字号 15pt（= 11.25pt，SOP §1.1 目标值），未降档。
- Recap 数字框冻结：P2 数字框三行一律留目标语原文，绝不翻译（freeze 差分核实：无数字 figure 串被移除）。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见核心版 KIT §九 10 项清单：1. Téléthon 筹款总额；2. 法甲第 13 轮赛果；3. 法甲第 14 轮赛果；4. 法国小姐 2027 结果；5. 参议院 12 月 9 日投票与预算后续；6. Fête des Lumières 总结；7. 女手欧锦赛决赛；8. 星学院 12 月 5 日 / 11 日黄金档结果；9. 读者来信（只认用户直接发来的投稿，本期 P7 为标注明确的编辑部示例）；10. 2027 总统大选新民调（只用 W49 已核实的 Ifop 11 月 18 日 / Elabe 11 月 14 日数据）。

## 七、FIX1（2026-12-01，源码已修、已重渲染、门禁全绿；未定稿）

- 依据 `proofread-round1.md` 5 项，详见本目录 `FIX1-LOG.md`。F1 `box_senat` → `O texto vai para a comissão mista.`；F2 `n_fill5f` → `Ir ao Futuroscope`；F3 `n_gp3` → `quatro infinitivos: choisir`；F4 badge 尾句 → `A EDIÇÃO PARA OS LEITORES PORTUGUESES`（实测右缘 1440.2 → 1396.3，低于侧栏左缘 1439.5），并同步 `tools/tables.json` 仅 `columns.pt.badge_template` 一条；F5 `head_lire` → `LIRE LE CALENDRIER　CALENDÁRIO`。g6 与 date_7 的同句未动；Q58 未动。
- **重渲染已完成（2026-12-01 13:37–13:39 UTC，第 4 轮接续员）**：渲染锁 5 秒紧轮询 32 次后取到（前任 de-core-fix3），内存 1206MB、磁盘 52G 可用；`run.py` → `render.py` → `webpdf.py` 全 rc=0，`.text.md` 重导（diff 恰 4 行）。§四指纹已刷新为新成品（print `56162409…`、web `dc48ac6d…`、.text.md `497766a1…`）；全部门禁重跑全绿（freeze baseline 8/8、freeze diff rc=0、p8 CLEAN、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致、P8 最小字号 11.25pt），详见 `FIX1-LOG.md` §五、§七。P1 卡面目检：badge 末字 S 完整，右缘 1396.3px、余量 43.2px；P6 卡面目检：F1 新句与 F5 栏头完整无重叠。锁已于 13:41:49 验 token 后释放。**定稿须另派 round2 全量校对。**

## 八、Q58 SYNC（2026-12-02，第 8 轮同步渲染；未定稿）

- 依据：Q58 canonical 为 Lille（14:22 裁决为准）。三处源码改动：`content34.py:161` P4 LE DÉBAT 框「après sa victoire à Marseille」→「après sa victoire contre Lille」；`content34.py:193` Q58 题干「Marseille a perdu contre ___ , le promu.」→「Lille a perdu contre ___ , le promu.」；`expl.py:283` P8 答案 58 注记「Le Mans vence em Marselha」→「Le Mans vence o Lille」。答案键不动，58 仍为 Le Mans。与改前备份 diff 恰好 3 行，旧措辞 5 项 0 残留；D1/D2/L1 与 F4/F5 未动。
- 同步过程：前 7 轮均 20 分钟取锁超时；第 8 轮改用 noclobber 原子建 `owner.txt` 后一次取锁成功（token `fr-pt-sync-2026-12-02T07:05:25Z`，等待 0 秒），内存 1101MB。`run.py` → `render.py` → `webpdf.py` 全 rc=0，`.text.md` 重导 diff 恰 3 行。锁于 07:07 验 token 后释放（仅删 `owner.txt`）。
- 新成品指纹（§四已刷新）：print `fba0f408482d7b3dd7729e584633ed51888a8a6f200aa2b6907ab8a831056317` 11,030,614 B、web `2c4cdfc7c2fbc5222dd5be11302ba6a66fc4c2385d65d1a5573dd5a98708b88a` 1,131,880 B、`.text.md` `107453527ab3895d9ed9f0a7b5158869d2a4287d73f997a88a8efeb46cab0b3f` 50,439 B；SVG 仅 p4/p8 变化。
- 门禁全绿：freeze baseline 8/8、freeze diff rc=0、p8 CLEAN（121/150）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致（各 50,731 字节）、P8 最小字号 11.25pt。四层核验 `verify_sync.py` rc=0：三处新措辞在源码 / 对应页 SVG / print / web / `.text.md` 各恰好 1 处，旧措辞全层 0 处。详见工作目录 `hidden_files/w50/scratch-fr-pt-sync/SYNC-LOG.md` §四。
- **同步完不等于定稿，须另派 round2 全量校对（SOP §8.4）。**

## 九、Q117 SYNC（2026-12-02，核心 fix3 同步渲染；未定稿）

- 依据：核心 fix3（`core-fr/FIX3-LOG.md`，2026-12-02 07:51 UTC）。一处源码改动：`content8.py:101` P8 B 节 Q117（`n_mcq_b1`）干扰项 C `mercredi 26` → `jeudi 26`（11 月 26 日实为星期四）。与 pre-sync 快照 diff 恰好 1 行（101c101）；改后 `content8.py` SHA `9c32961cfd77370888b6ec17244b4a372b50eadcd7d3ace3c9a5770c714086c4`，与 fr-de 同步后一致。答案键不动，117 仍为 B（`dimanche 29`）；Q119（:103，`C. jeudi 26`）本已正确，未动。
- 同步过程：续派第 2 轮，45 分钟 cap 取锁（第 1 轮 20 分钟 cap 超时停手）。锁主换手 `ja-fr-fix1` → `fr-zh-cn-sync-q117` → `it-ru-render` → `it-nl-fix1-render`，10:51:54 attempt 120 取到锁（token `fr-pt-sync-q117 2026-12-02T10:41:53Z pid-43718`，等待约 10 分钟）。内存 1,074MB。`run.py` → `render.py` → `webpdf.py` 全 rc=0，`.text.md` 重导 diff 恰 1 行 L989。锁于门禁完成后验 token 释放（仅删 `owner.txt`）。
- 新成品指纹（§四已刷新）：print `64e887116dec76bf75f2295308c4f7b224c4e9af48472924427c7a07ffab57af` 11,030,614 B、web `b8b37518030c09c9caa3d2d172d9d42fa8f8352e8d8a33ca6cac9390af25b9ad` 1,131,892 B、`.text.md` `f60d1c7db18b4a80fa2a99dd17da55e4d89b61bc99f4aa5c7df6e848f4317df4` 50,436 B；SVG 仅 p8 变化。
- 门禁全绿：freeze baseline 8/8、freeze diff 对核心 rc=0（新增拉丁串 472、CJK 41，与 Q58 后相同）、freeze diff pre→post 仅 p8 +1/−1 串、p8 CLEAN（121/150，keydiff=[150] 为 #150 写作题预期差异）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、栏头扫查 0 flags、print/web 文字层逐字节一致（`-layout` 各 106,471 B；无 layout 各 50,728 B）、P8 最小字号 11.25pt。五层验证：`mercredi 26` 源码/SVG/print/web/`.text.md` 各层 0 处，`jeudi 26` 各层在位（源码 2、SVG 2、print 4、web 4、`.text.md` 4）。详见本目录 `SYNC-LOG.md` §五。
- **同步完不等于定稿，须另派 round3 全量校对（SOP §8.4）。**

## 十、FIX F6（2026-12-02，round3 唯一问题；源码已修、已重渲染、门禁全绿；未定稿）

- 依据：round3 发现的唯一问题 F6（Q63 注记张冠李戴）。Q63（P5，`content56.py:27`）题干「Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs」，键 B；正文（`content56.py:19`）「Ydriss, 19 ans, a été éliminé — les élèves ont voté, quatre voix contre deux, en faveur de Brieuc.」——正确注记确为「学生投票淘汰」之意。原注记 `n_photo2` 登记的 Jeunet 属 Q123（`content34.py:22`「« Changer l'eau des fleurs », de Jean-Pierre Jeunet」，其 `n_mcq_b7` 注记已正确）。
- 两处源码改动（仅此两处）：`core-fr/expl.py:275` `n_photo2`「C'est Jeunet」→「Les élèves ont voté」；`2026-w50-fr-pt/expl.py:288` `n_photo2`「É Jeunet」→「Os alunos votaram」。**`n_vf5`（core :246 / fr-pt :259）与 `n_mcq_b7`（core :327 / fr-pt :340）的「C'est Jeunet」/「É Jeunet」均未动**（属 Q123，正确）；其余任何 fr 版未动。
- 关键核实——Q63 注记不印出：`content8.py:14` `PRINT_NOTES` 含 62、64，跳过 63；`bslib4.py` `f.ex()` 只在题页印题干，注记只进登记表、只在 P8 按 `PRINT_NOTES` 印出。故新注记在源码层正确、在登记表层一致，但**不在任何印出层出现**：重渲染后 8 张 SVG SHA 与 §四逐字节相同，print PDF SHA 与 Q117 版逐字节相同（`64e88711…`，11,030,614 B），`.text.md` diff 0 行、SHA 不变（`f60d1c7d…`，50,436 B）。此为 FIX1 F3（`n_gp3`）同类情形，非渲染失败。P5/P8 残留的 5 处 Jeunet 均属 Q123/日程正当引用（P5 日程「cinéma (Jeunet, Honoré)」与 P5 日记「Jean-Pierre Jeunet, Leïla…」；P8 题干「un film de Jeunet」+「30. Vrai (É Jeunet)」+ Q123 键注「(É Jeunet)」）。
- 重渲染：渲染锁 13:34:21–13:45:04 UTC（token `fr-pt-fix-f6-2296-20261202T133035Z`；前任 `ko-fr-sync-fix4` → `fr-zh-tw-sync-q117-r2`，5 秒轮询约 12 分钟后取到；其间未满足 stale 条件，未强行取锁）。渲染前内存 available 1643MB、磁盘 44G 可用。`run.py` rc=0（150 题，A2 52 / B1 75 / B2 23；唯一警告 `HEAD TOO WIDE [P6-ex]`，为 FIX1 F5 已裁定非缺陷）→ `render.py` rc=0 → `webpdf.py` rc=0（1,131,885 B，50,728 text bytes）。`.text.md` 重导 diff 0 行。锁于门禁完成后验 token 释放（仅删 `owner.txt`）。
- 新成品指纹（§四已刷新）：print `64e887116dec76bf75f2295308c4f7b224c4e9af48472924427c7a07ffab57af` 11,030,614 B（与 Q117 版逐字节相同）；web `2fc7b236681599139b03fb2c7e80f688db449e89a62db53db93db2045c9402de` 1,131,885 B（旧 `b8b37518…` 1,131,892 B 作废，仅字体裁切差异，文字层相同）；`.text.md` `f60d1c7db18b4a80fa2a99dd17da55e4d89b61bc99f4aa5c7df6e848f4317df4` 50,436 B（不变）；SVG 8 张 SHA 全部不变。
- 门禁全绿（2026-12-02 13:43–13:44 UTC，日志 `hidden_files/w50/scratch-fr-pt-fix-f6/gates-fix6.log`）：freeze baseline 8/8（core-fr 重跑逐字节一致，core 完整性复核通过）、freeze diff rc=0（新增拉丁串 472、新增 CJK 41 全为 U+3000，与 FIX1/Q58/Q117 后相同）、p8 compare CLEAN（noted 121/121，missing=[]、extra=0，keydiff=[150] 为 #150 写作题预期差异）、occlusion 自检 OK + **0 flags**、boxtitle 40 titles / 278 body lines **0 DEFECT、0 OBSERVE**、spill 33 boxes / 112 candidates **0 SPILL**（112 OBSERVE，均非溢出）、print/web 文字层逐字节一致（各 50,728 字节）、P8 最小字号 **11.25pt**（506 spans，达 SOP §1.1 目标值）。
- **修复 ≠ 定稿：重校由协调员另派 round4 全量校对（SOP §8.4）。**

## 十一、FIX4 SYNC（2026-12-02，核心 fix4 同步渲染；未定稿）

- 依据：核心 fix4（`core-fr/FIX4-LOG.md`，2026-12-02 16:13 UTC）；fr-pt round4 F7（重大）+ F8（中等），详见本目录 `SYNC-LOG.md`（fix4 章节）。两处源码改动：`content56.py:103` P6 养老金暂停句 `rétablie par le Sénat, refusée par les députés` → `annulée par le Sénat, défendue par les députés`；`content12.py:171` P2 圣诞礼物预算 `environ 471,60 euros` → `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`。与 pre-sync 快照 diff 恰好 2 行；`content12.py` 改后 SHA 与 core-fr 完全一致，`content56.py` 仅差 137 行既有 fanout 栏头字号差异（见 §五）。葡语讲解层无两句对应译文，`expl.py` 未动；Q63（F6）`n_photo2`「Os alunos votaram」复核仍在位，未动。答案键不动；Q79–84、Q92 未动。
- 同步过程：渲染锁 5 秒紧轮询 347 次后取到（token `fr-pt-sync-fix4 2026-12-02T18:37:16Z pid-9030`，等待约 29 分钟；锁主换手 core-fr-fix4-render2 → fr-zh-tw-fix-q63 → fr-ru-sync-q117 → zh-cn-render6c-es-a/b → en-fix6 → it-sync-A；无一满足 stale 条件，未强行取锁）。其间 18:54 写盘报一次瞬时 `Disk quota exceeded`，2 分钟后重测恢复，未硬锤、未删他人文件。渲染前内存 available 948MB、磁盘 43G 可用。`run.py` → `render.py` → `webpdf.py` 全 rc=0，`.text.md` 重导 diff 恰 2 行（L211 F8、L683 F7）。锁于门禁完成后验 token 释放（仅删 `owner.txt`）。
- 新成品指纹（§四已刷新）：print `c56dbae273eac3204dd5f7e19bd77c93910d7cfd17e3b74cdfdeead483f161a4` 11,030,673 B（+59 B）、web `3f14db1b956676cbc511153d4fc2c70861067459034354dcf89d59852f1af743` 1,131,945 B（+60 B）、`.text.md` `9f48531f943b383c0d40245146af84e7596bb30470c520de24886cb08b10545c` 50,477 B（+41 B）；SVG 仅 p2/p6 变化。
- 门禁全绿：freeze baseline 8/8、freeze diff 对核心 rc=0（新增拉丁串 472、CJK 41，与 F6 后相同）、freeze diff pre→post 仅 p2/p6、p8 CLEAN（121/150，keydiff=[150] 为 #150 写作题预期差异）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL（候选 112→114，F8 句变长新增 2 条 OBSERVE）、栏头扫查 0 flags、print/web 文字层逐字节一致（`-layout` 各 106,691 B；无 layout 各 50,771 B）、P8 最小字号 11.25pt。五层验证：旧串三项源码/SVG/print/web/`.text.md` 各层 0 处，新串各层在位（F7 整句在 SVG/print/web 中行末换行拆分，`défendue` 与 `par les députés` 各 1 处相邻，已逐项核对）。P2/P6 卡面目检：两句完整，无溢出/重叠。详见本目录 `SYNC-LOG.md` fix4 章节。
- **同步完不等于定稿，须另派 round5 全量校对（SOP §8.4）。**
