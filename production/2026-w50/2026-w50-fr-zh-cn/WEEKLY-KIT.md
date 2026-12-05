# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 简体中文（zh-cn）讲解版

- 目标语：法语（fr）；读者母语：简体中文（zh-cn）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》96 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为简体中文（zh-cn）。
- 讲解层：`expl.py` 共 310 键，全部本期原生简体中文写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用；`note_wrap` 为 `half`，译注前缀 `gloss_prefix` 为 `译注｜`。家具字符串取自 `tools/tables.py furniture zh-cn --target fr --week 2026-W50`；徽章 `法语正文　简体中文讲解 — 给简体中文读者的版本`。

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §七）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-zh-cn/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`run.py`、`svglib.py` 与核心版字节相同）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：仅 `expl.py`（讲解层）与 `render.py`（BASE 路径与印刷 PDF 名）两处。标题字号补丁（`HEAD TOO WIDE` 实测后按最大适配字号修）：
无字号补丁。`expl.py` 4 处栏头去 gloss（attempt-5，栏头出框实测后修）：head_zoom 去「里昂数字」、head_chiffres 去「体育数字」、head_sortir 去「本周去哪儿」、head_3dates 去「理解问题的三个日期」，法语标题原文一律不动；其余栏头 gloss 保留（实测不溢出）。
构建器：`hidden_files/w50/scratch-fr-fanout-C/make_expl.py`（从冻结核心 `core-fr/expl.py` 生成三版 `expl.py`，310 键全覆盖断言；简繁各自原生写就，绝不互译；`stem_e*` 等冻结键逐字节保留法语原文）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-zh-cn
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-zh-cn.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-zh-cn-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（p1 `d575736207300191241523447797f299d930508714f36ae8edf6539f735951cb`、p2 `98afe135622f0096b3c7426805da16ad8c9f21d3c936881a401f2c3ed479bc65`、p3 `ff04f1ef2405ccf074d93295b0aa5d180922abc9e1b19d986ecf418519397440`、p4 `4685c84dc455e22f4ad837e53ceac4bb83c4529fb3f8526667944d878567e8f5`、p5 `90c8aae5bfac2ee87ee59c6a106732d84d1dc0ce7798d1ce3a9e13e2063d2255`、p6 `0b0bc5fce608418283e019fa9441cf419f9dc32ec843536dfa064a6db1677bba`、p7 `35ae48678a7a8b82adae9f37ed0a78952d6eef18d0e2736493ede5543583db55`、p8 `3c7977deeb074df7c285216b05d37bc1ac0ee0824728aeb8f24f13e57ed236f3`）；`freeze.py diff` 对核心版：新增 CJK 字符 2628（讲解层）；`audit_freeze_diff.py`（v2，冻结字面逐条核对 + 数字 token 核对）：**PASS**（326 条冻结字面零缺失，新增数字 token 0 个）。
- 印刷版 PDF：8 页，**12487194 字节**，SHA-256 `ef81c22c3938ab972757c3eae9eed6a91833784469a8521db36f73173724998f`。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1500651 字节**（< 7 MB），SHA-256 `d39747aad27de0d61ba8252cb578533522316e5e6e3d15bee8e3ce6c3ed71a70`；`pdftotext` 印刷版/网页版文字层逐字节一致（各 50008 字节，文字层完整；`-layout` 各 105429 字节亦逐字节一致）。
- `.text.md`：`2026-w50-fr-zh-cn.text.md`，**49779 字节**，SHA-256 `edb1ed39ae53f4eac16a84038ae824f3143ee9d73f8600f5d5679a5e71090703`（547 条目、150 题、Answers 附录 150/150 逐号核对齐全）。
- `ABSTRACT.txt`：一行简体中文，无 ASCII 双引号：Le Lucerna 法语周报：法国队40-34首夺橄榄球冠军、预算未达成协议、里昂灯光节、法国小姐与第40届Téléthon慈善募捐——给中文读者以阅读学法语的150道练习题，A2–B2，2026年12月7日至12月13日。
- P8 最小字号：**{'print': 11.25, 'web': 11.25}**（PyMuPDF 实测，≥ 9.75pt 下限；SOP §1.1 目标 11.25pt；898 spans）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- 奶油盒标题扫描：BOXTITLE 40 titles, 384 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题（8 版联版目视 + P3/P6 栏头全幅裁图复核；P6 recap 数字框三行留法语原文）**。fix1 后重目视 8 卡：零问题，P6 box_senat 新译注与 P8 Q72/Q126 新注记在卡面确认，孤字标点 0 处。

## 五、修正记录

- attempt-5（接续员，2026-12-01）：接手核查发现 4 处栏头出框——`boxtitle_check.py` 4 DEFECT（P3 head_zoom +85.2px、P4 head_chiffres +24.7px、P5 head_sortir +90.0px、P6 head_3dates +197.2px）、`occlusion_audit.py` 2 EDGE、sweep 3 flags。按 ja 版已落实做法去 4 处中文 gloss（法语标题原文不动，`make_expl.py` 生成器同步改动），重跑后 boxtitle 0 DEFECT、occlusion 0、sweep 0。
- fix1（2026-12-01，见 `FIX1-LOG.md`）：按 round1 报告修 B1（box_senat→"法案送交混合委员会。"）、B2（n_fill5f→"去 Futuroscope 看法国小姐晚会"）、B3（n_gp3→"四个不定式：choisir"）、O-1（n_read2→"下午出门去看灯光"）；O-2 五处孤字标点随重渲染处理（g4/bridge_prevu/sortir_note/chart_note/courrier_disclosure 最小缩短，重渲染后 0 处）。B4 三处 12 月 12 日场景文本定性为冻结核心正文（core-fr/content8.py:115、:193；content7.py:113），fix1 未动，报协调员做核心级裁决。Q58 未动。重渲染后全部门禁重跑全绿（freeze 8/8、p8 CLEAN、occlusion 0、boxtitle 0 DEFECT、sweep 0、print/web 文字层一致、P8 11.25pt、8 卡目检零问题）。
- 本版 `.text.md`、`ABSTRACT.txt`、PDF 均为本轮新建；`expl.py` 310 键由 `make_expl.py` 从冻结核心生成（简繁各自原生写就，绝不互译），`n_gp8` 简析已补入。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- P8 简析逐条核对无漏译（pt-zh 教训对照）：`n_` 键 128/128 与核心版 1:1 齐全，`writing_note` 已写；P8 E 节 `stem_e1`–`stem_e5` 为冻结法语原文。
- recap 数字框冻结裁定：P6 日程 recap 三行数字框是冻结正文，一律留法语原文，绝不翻译（`audit_freeze_diff.py` v2：新增数字 token 0 个）。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：法语核心版 SVG 内无字面 `TO-FILL` 字符串（grep 0 处；该数字为西班牙语核心版口径）；填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见 §七 10 项清单。
- probe-cjk「冠」假报：zh 版探针把「冠军」的「冠」误报为单字形独有字（zh-cn 报 traditional-only、zh-tw 报 simplified-only，同一字反向误报，证实为探针字表错误；「冠」简繁同形）。ja 版探针 CLEAN。
- 栏头出框扫查口径：C 组 sweep（`gates_svg.sh` 内本组版）0 flags；`scratch-es-fanout-B/sweep_text_overflow.py` 内写 es 版清单，不覆盖 fr 版，故以 C 组 sweep 为准。

## 七、待填清单（TO-FILL，建版时尚不存在，绝不编造）

**VOL.7 已填（W49 承诺兑现，见 §二）：**混合委员会结果（11 月 26 日失败）、法甲第 12 轮赛果（11 月 27–29 日）。法国小姐 2027 已兑现为预告（结果属 VOL.8）。

**VOL.8 待填：**

1. **Téléthon 筹款总额**：12 月 4–5 日募捐，周日（12 月 6 日）晚上公布总额。P1、P2、P4、P6、P7 均写作 « Le total sera dans le VOL.8. »；VOL.8 填数。
2. **法甲第 13 轮赛果**：12 月 4–6 日（Toulouse–PSG；Lille–Auxerre、Lens–Le Havre、Monaco–Angers、Paris FC–Le Mans、Strasbourg–Lorient；Troyes–Lyon、Rennes–Brest、Marseille–Nice 20 h 45）。P4 正文写作赛程预告；VOL.8 填数。
3. **法甲第 14 轮赛果**：12 月 11–13 日（Auxerre–Toulouse；PSG–Paris FC 德比、Nice–Lens；Lyon–Marseille Olympico）。P4 正文写作赛程预告；VOL.8 填数。
4. **法国小姐 2027 结果**：12 月 12 日周六晚 Futuroscope 揭晓。P1、P3、P5 均写作预告；VOL.8 填数。
5. **参议院 12 月 9 日投票与预算后续**：12 月 9 日周三国家预算整体庄严投票；混合委员会 12 月中旬；12 月 17 日周四午夜总期限（宪法第 47 条）。P6 全文写作日程/前瞻；VOL.8 填数。
6. **Fête des Lumières 总结**：12 月 5–8 日举办，8 日烛光上山；部分作品延至 2027 年 1 月 3 日。P3 写作预告；VOL.8 写总结。
7. **女手欧锦赛决赛**：12 月 20 日周日卡托维兹。P4 写作赛程预告；VOL.8 填数（决赛在 VOL.8 刊期内）。
8. **星学院 12 月 5 日黄金档结果与 12 月 11 日周五黄金档**：12 月 5 日周六音乐剧主题黄金档（嘉宾 Soprano、Angèle）与 12 月 11 日周五破例黄金档均在冻稿后。P5 写作预告；VOL.8 填数。
9. **读者来信（F-MAIL 规则）**：投稿只认用户直接发来的；用户未直接发来投稿即无来信，**不查邮箱、不核实邮箱状态**。本期 P7 读者园地为标注明确的编辑部示例（见 §二.4）；入仓前不核查邮箱。
10. **2027 总统大选新民调**：如 VOL.8 冻稿前出新民调，须以确切来源更新，不得编造新数；本期只用 W49 已核实的 Ifop 11 月 18 日 / Elabe 11 月 14 日数据（见 §三）。

## 八、图片授权

- P1 `rugby-xv-1920.jpg`：1920 年法国橄榄球队合影，公共领域。
- P2 `bruegel-hiver.jpg`：勃鲁盖尔《雪中猎人》（1565），公共领域。
- P3 `melies-lune.jpg`：梅里爱《月球旅行记》（1902），公共领域。
- P5 `cheret-athenee.jpg`：夏雷雅典娜喜剧院海报，公共领域。
- P7 `littre-gravure.jpg`：利特雷版画肖像（Duvivier & Trichon），公共领域。
- P8 `atget-paris.jpg`：阿特热巴黎街景，公共领域。
- 规则：实际排入版面的 6 图为 P1/P2/P3/P5/P7/P8 各一图，P4/P6 无图；6 图 credits 详见 `assets/CREDITS.md`（含作者、来源、验证日期 2026-11-30）。被拒：利特雷 1863 年词典第 941 页扫描件——CC BY-SA 4.0，非公版，未用。`assets/lucerna-moth.svg` 为刊头飞蛾矢量源，构建代码未直接引用（飞蛾由 `svglib.py` 内联绘制）。以上与核心版 KIT §四相同，本版图片与核心版同一批，未更换。

## 九、核验补记（2026-12-01，法语 C 组接续员；本 KIT 不宣布定稿，定稿待独立校对）

- 本版由 fr-fanout-C attempt-5 接续完成（上一任 2026-11-30 23:59 后失联，无回告；磁盘实测为准，能复用的复用）。
- 机械门禁全部独立重跑（`tools/freeze.py`、`tools/p8.py`、`tools/occlusion_audit.py`、`boxtitle_check.py`、sweep、`audit_freeze_diff.py`、print/web 文字层、P8 字号），输出存档于 `hidden_files/w50/scratch-fr-fanout-C/`（`zh-cn-*.log`、`post-gates-zh-cn.json`）。
- 定稿须另派独立校对一整轮全量校对零问题；本 KIT 只交付可校对的成品，不宣布定稿。

## 十、fix1 补记（2026-12-01；本 KIT 不宣布定稿，定稿待 round2 独立校对）

- 按 round1 报告修复并全量重渲染，详见 `FIX1-LOG.md`。B1/B2/B3/O-1/O-2 已修；B4 定性为冻结核心正文未动，待协调员核心级裁决；Q58 未动。
- fix1 后产物：print PDF SHA-256 `f3e8db025df957be2fc29c9c3ecd943ca0cf273a5a91f38d6dcecef4005b0f2d`（12,487,019 字节）、web PDF SHA-256 `1d19e87de83063dcc59a4a5a7bcf34b645da36193ce7f956b9ca609b5656a40c`（1,500,486 字节）、.text.md SHA-256 `efa347abe2e8dd6d760c743f7abe6c1e3360f9550e38f78fdb860d83ea903d1f`（49,741 字节）。
- 门禁输出存档于 `hidden_files/w50/scratch-fr-zh-cn-fix1/`（`gates-fix1.log` 及各分日志）。

## 十一、sync 补记（2026-12-01，core-fr fix2 同步；本 KIT 不宣布定稿，定稿待 round2 独立校对）

- 按 core-fr fix2（Q58 canonical 为 Lille，14:22 裁决）全量重渲染，详见 `hidden_files/w50/scratch-fr-zh-cn-sync/SYNC-LOG.md`。Q58 三处 Lille 在位（`content34.py:161` 辩论框、`content34.py:193` 题干、`expl.py:256` `n_micro4c` 注记「勒芒击败了里尔」）；旧 Marseille 写法（`victoire à Marseille` / `Marseille a perdu` / `gagne à Marseille`）源码、`.text.md`、SVG 三层 0 残留；D1/D2/L1 仍在位（`expl.py:135` box_senat「法案送交混合委员会。」、`:270` n_fill5f「去 Futuroscope 看法国小姐晚会」、`:289` n_gp3「四个不定式：choisir」）。
- 同步后产物：print PDF SHA-256 `86982ed8e326364945bf6181d588497e40dcb1b2cd03815f065b45095b57af6b`（12,487,184 字节）、web PDF SHA-256 `68ab94628c7538cbe5aeb634f9fc02e618fbe939a8bc5bce58c62218866e319f`（1,500,640 字节）、`.text.md` SHA-256 `b138c6f67256155791a85fbebdac8451677e8cf50ce4db5fc5b03908d72ab70f`（49,728 字节）。§四已更新为本次数值；fix1 旧指纹保留于 §十历史记录。
- 门禁独立重跑全绿（`run_gates_closeout.sh`，日志 `*-closeout.log/json`）：freeze 8/8、p8 CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、sweep 0、audit freeze v2 PASS、print/web 文字层逐字节一致（各 43124 字符）、P8 最小 11.25pt。
- 遗留：round3 暂缓——Q117C 与 B4 待填数轮核心修复后由协调员另派；定稿待 round2 独立校对；本次不 commit、不 push，入仓由协调员按 bundle 流程另行安排。

## 十二、Q117 同步补记（2026-12-02，core-fr fix3 同步；本 KIT 不宣布定稿，定稿待 round2 独立校对）

- 按 core-fr fix3（Q117 干扰项 C `mercredi 26` → `jeudi 26`，11 月 26 日确为周四）全量重渲染，详见 `SYNC-LOG.md`。答案键仍为 B（`dimanche 29`）；Q119（`mercredi 18` / `jeudi 26`）本已正确，未动。
- 同步前核对：**KIT §四与在盘旧产物逐项一致**（print `86982ed8…af6b` / 12,487,184 B、web `68ab9462…e319f` / 1,500,640 B、`.text.md` `b138c6f6…70f` / 49,728 B、8 SVG 与 §四 freeze 列表逐字节一致）——无 fr-nl 版 Q58 同步员漏更新 KIT §四的问题；§四已按本次同步更新为新值（见上）。
- 同步后产物：print PDF SHA-256 `26baf4c73e2221c9212611096d2ec24cc987839e5b6414d69104ba713ed0ea80`（12,487,184 字节）、web PDF SHA-256 `debcb40543dd0c6d34262d647013ba4de0a2306152a5856e761326936c4db6f7`（1,500,650 字节）、`.text.md` SHA-256 `75cc9369e271414948180f5782af70fcf305e20fd4c996e07078188ac3e898eb`（49,725 字节，−3 字节，恰为一处换词；diff 恰 1 行 L989）。SVG 仅 p8 变化（`7a99aad1…` → `515a5b76…`），p1–p7 逐字节未变。
- 五层验证：`mercredi 26` 源码/SVG/print/web/`.text.md` 全 0；`jeudi 26` 各层 4 处；`C. jeudi 26` 各层 2 处；答案键 `117. B (决赛在 29 日星期日)`、`119. C (混合委员会在 26 日星期四失败)` 在 print/web/`.text.md` 在位。D1/D2/L1 仍在位（`expl.py:135` box_senat「法案送交混合委员会。」、`:270` n_fill5f「去 Futuroscope 看法国小姐晚会」、`:289` n_gp3「四个不定式：choisir」；n_gp3 按 PRINT_NOTES 未印入 P8，P7 语法点行印「四个不定式 — gagner, voter, s'illuminer, choisir.」，为设计非缺失）。
- 门禁独立重跑全绿（`run_gates_q117.py`，日志 `gates-q117.log/json`）：freeze 8/8、p8 CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL（127 OBSERVE）、栏头出框扫查 0 flags、print/web 文字层逐字节一致（pdftotext 各 49,956 字节，`-layout` 各 105,377 字节）、P8 最小 11.25pt、P8 卡面目检 Q117/Q119 完整无溢出。
- 唯一残留「mercredi 26」在 `proofread-round2.md`（历史校对记录引述修前提干，非产品层，不动）。
- 本次不 commit、不 push，入仓由协调员按 bundle 流程另行安排。

## 十三、fix4 同步补记（2026-12-05，core-fr fix4 同步；本 KIT 不宣布定稿，定稿待 round2 独立校对）

- 按 core-fr fix4（F7 养老金改革主语写反：`rétablie par le Sénat, refusée par les députés` → `annulée par le Sénat, défendue par les députés`；F8 礼物均价 `471,60 €` → `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`）全量重渲染，详见 `SYNC-LOG.md` 前置 fix4 节。源码接手时已是 fix4 后状态（一批 11 版批量写入，`content12.py` 与 `content56.py` 与 core 逐字节相同），源码一行未改。B4 已裁决为已知接受项，本轮未动。
- 同步后产物：print PDF SHA-256 `361327b29f38db05a0c201f6d7368eeb8c81bb2509c6177870faf144b5c7b035`（12,487,254 字节）、web PDF SHA-256 `b6b0b1f6dc632398e74b3c0eebf105baa31cdd2ab4163316526f92527fd71f43`（1,500,712 字节）、`.text.md` SHA-256 `49d688a8ba7a7c9dedcd51377fcb24c9f4770721f470549e61306d1a6d332a22`（49,766 字节；diff 恰 2 行 L211/L683）。SVG 仅 p2/p6 变化（p2 `98afe135…`、p6 `0b0bc5fc…`），其余 6 页逐字节未变。§四已更新为本次数值。
- 五层验证：旧串 `mercredi 26` / `471,60` / `rétablie par le Sénat` / `refusée par les députés` 各层全 0；新串 F7/F8 在位（print/web 层拆行伪影见 SYNC-LOG §五注记）；Q117/Q119/Q58 未动；D1/D2/L1 仍在位。另注意：核心 `content8.py` 在 Q117 同步后又改了 :115/:193 两处（C 节阅读短文与范文各一句），不属 fix4 范围，本轮未动，留待父线另行裁决同步。
- 门禁全绿（`gates_edition.sh zh-cn`）：freeze 8/8、audit freeze v2 PASS、p8 CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL（128 OBSERVE）、栏头出框扫查 0 flags、print/web 文字层逐字节一致（pdftotext 各 50,001 字节，`-layout` 各 105,337 字节）、P8 最小 11.25pt、8 卡目检零问题（P2 F8、P6 F7 新句完整无溢出）。
- 本次不 commit、不 push，入仓由协调员按 bundle 流程另行安排。

## 十四、fix5 同步补记（2026-12-05，core-fr fix5 同步；round4 独立校对已定稿，见 proofread-round4.md）

- （2026-12-05 补记：原标题称“本 KIT 不宣布定稿，定稿待 round4 独立校对”——round4（proofread-round4.md，2026-12-05）已定稿（零问题），本版定稿。）

- 按 core-fr fix5（T1 阅读短文下午句 `donnent au Téléthon` → `achètent des lumignons au marché de Noël`；T2 写作范文晨句 `des bénévoles vendaient des gâteaux… J'ai donné au 36 37` → `on présentait les candidates de Miss France et les équipes du derby`）全量重渲染，详见 `SYNC-LOG.md` 前置 fix5 节。源码接手时已是 fix5 后状态（Sync-B 04:48:55 改完两行），源码一行未改。范文 96 词（改前 97 词），仍在 80–100 内；头行已同步改 96 词。
- 同步后产物：print PDF SHA-256 `ef81c22c3938ab972757c3eae9eed6a91833784469a8521db36f73173724998f`（12,487,194 字节）、web PDF SHA-256 `d39747aad27de0d61ba8252cb578533522316e5e6e3d15bee8e3ce6c3ed71a70`（1,500,651 字节）、`.text.md` SHA-256 `edb1ed39ae53f4eac16a84038ae824f3143ee9d73f8600f5d5679a5e71090703`（49,779 字节；diff 恰 2 行 L1007/L1059）。SVG 仅 p8 变化（`515a5b76…` → `3c7977de…`），p1–p7 逐字节未变。§四已更新为本次数值。
- 五层验证（`verify_fix5.py`，VERIFY-OK）：新串 T1/T2 源码/SVG/print/web/`.text.md` 各 1 处；旧串三处各层全 0；`36 37` print/web 各 2 处，均在正确日期句内；Q125–129 键 A/B/A/A/A 三层一致；F7/F8、Q117/Q119、Q58、D1/D2/L1 未动。
- 门禁全绿（`gates_edition.sh zh-cn`）：freeze 8/8、freeze-diff CJK 2628 / Latin 257（与 fix4 态同值）、pre/post 仅 p8 +12/−11、p8 CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL（128 OBSERVE）、栏头出框扫查 0 flags、print/web 文字层逐字节一致（pdftotext 各 50,008 字节，`-layout` 各 105,429 字节）、P8 最小 11.25pt、8 卡目检零问题（P8 新句卡面确认）。
- 本次不 commit、不 push，入仓由协调员按 bundle 流程另行安排。
