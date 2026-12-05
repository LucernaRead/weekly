# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 韩语（ko）讲解版

- 目标语：法语（fr）；读者母语：韩语（ko）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用（与核心版逐字相同）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为韩语（ko）。
- 讲解层：`expl.py` 共 310 键（与核心版 310 键 1:1），全部本期原生韩语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用；`note_wrap` 为 `half`，译注前缀 `gloss_prefix` 为 `해설 — `。P1 徽章 `프랑스어 텍스트　한국어 해설 — 한국어 독자를 위한 판`；页脚 `Le Lucerna　프랑스어 주간지 VOL.7　텍스트는 프랑스어　해설은 한국어`，页码行 `제 {n} 면 / 총 8 면`。`tools/tables.py furniture ko` 无 ko 家具列（仅 `_note, de, es, fr, it, nl, pt` 有列），本版家具字符串由构建代码自带，与 W49 ko 版一致。

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §七）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-ko/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`svglib.py` 与核心版字节相同，无标题字号补丁——本轮 `run.py` 零 `HEAD TOO WIDE`；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 的 CJK 字形变体为 SC（`Noto Serif/Sans CJK SC`），与核心版及 W49 ko 版相同、沿用未改；web PDF 字体子集亦为 SC（`LucernaNotoSerifCJKSC` / `LucernaNotoSansCJKSC`）。构建器：`hidden_files/w50/scratch-fr-fanout-C/make_expl.py`（从冻结核心 `core-fr/expl.py` 生成三版 `expl.py`，310 键全覆盖断言；`stem_e*` 等冻结键逐字节保留法语原文）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-ko
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-ko.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-ko-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w50/scratch-fr-ko-fanout/export_ko_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复；`W50_BUILD_DIR` 取本版目录；头 `Le Lucerna　프랑스어 주간지 VOL.7` / `2026년 12월 7일–13일 주　150문제　A2–B2　텍스트는 프랑스어　해설은 한국어`，与 W49 ko 版头式一致）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录，`--core-svg` 本版 svg）：**8/8** SVG 字节一致（p1 `673e641d5f0fabfa9bb366483ddfe1192f48129600480319f3a11f196f0e8b82`、p2 `7cd4c2b718fb11fbd866ecfc77dc7345c1469e6e675891bb8cb1f1e392bf7a16`、p3 `028600ebf3484bc5d8fa9b6937b843eac5c4420982fe9853186c9cdabe39a083`、p4 `32e860ff56e42de6ec21324bab1b9eb6b3a80b7adbdf9d392e81063bcf18eb37`、p5 `81926183506f2322c1ff3566d5b5ae4f80908128a34683395b37458ca724cf33`、p6 `89484c44f97baf33014c4c19e1ab7e307772388ece96f342ee2a20d3fc6f75ab`、p7 `a79dda72bbb753118623ec8c0781b2d8b29939c90a9decc69745460ecd0322d9`、p8 `937f5462f780423e3f143e1a3044255ff0fb0c7aa4c176eb2294c20267d4728c`）；`freeze.py diff` 对核心版：新增 CJK 字符 2866（讲解层；较 round1 的 2871 少 5 字，因 Q58 韩语注记由 17 字短为 12 字；本次 fix4 同步为纯拉丁词改动，CJK 数不变）；新增拉丁串 266（讲解层；Q63 轮的 277 是核心已 fix5、本版未同步时的差值，本轮 fix5 同步后回到 fix4 值 266）；`audit_freeze_diff.py`（v2，冻结字面逐条核对 + 数字 token 核对）：**PASS**（冻结字面零缺失，新增数字 token 0 个）。
- 印刷版 PDF：8 页，**13391621 字节**，SHA-256 `5f30ad9cecbb9ad846b71c555d49fedc5e724c31d8e4f557ee1e8e3c712d63f3`。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1438300 字节**（< 7 MB），SHA-256 `59ae5a636b3963ae335a062fe1e6db2c0763c45d5a644fe979609a62bed7b462`；`pdftotext` 印刷版/网页版文字层逐字节一致（`-layout` 各 106063 字节、无 layout 各 51542 字节，文字层完整；逐页 8/8 一致）；`post_gates.py` print_web_text 8/8 posdiff=0 msdiff=0。网页版较 Q63 值 −75 B 系 fontTools 每次生成随机 6 字符子集前缀所致，文字层逐字节一致，非内容变化。
- `.text.md`：`2026-w50-fr-ko.text.md`，**51174 字节**，SHA-256 `736abc8805fc6318caad76a24486c9487acef210c9282da042ec3f4017167ae8`（547 条目、150 题）。
- `ABSTRACT.txt`：一行韩语，无 ASCII 双引号：블뢰스, 남아공에 40-34 승리로 첫 우승, 합의 없는 예산, 리옹 빛 축제, 미스 프랑스와 제40회 텔레통: 읽으면서 프랑스어를 배우는 한국어 독자를 위한 Le Lucerna 프랑스어 주간지 — 150문제, A2–B2, 2026년 12월 7일–13일.
- P8 最小字号：**{'print': 11.25, 'web': 11.25}**（PyMuPDF 实测，≥ 9.75pt 下限；SOP §1.1 目标 11.25pt，达标）。P8 级别徽章计数与核心版一致（A2 16 · B1 15 · B2 7）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- 奶油盒标题扫描：BOXTITLE 48 titles, 567 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal。
- 奶油盒溢出扫查：`tools/spill_sweep.py`：33 boxes, 153 candidates, **0 SPILL**, 153 OBSERVE（候选数 152→153 系 F8 句变长新增 1 条）。
- 版式审计：`post_gates.py` style_audit PASS（paper=True，gold=[]，nearblack=[]，stroked_rects=0）。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题（8 版联版目视；P6 参议院引言框已见修正后文句，P8 答案区 72 题注记已见修正后文句，P7 利特雷图注在位）**。本次 fix4 同步另加 8 卡全目视：P2 F8 新句（340 euros，Cofidis / CSA）与 P6 F7 新句（annulée par le Sénat, défendue par les députés）完整无溢出，P8 Q117「C. jeudi 26」在位；其余各版干净。本次 fix5 同步另加 8 卡全目视（2026-12-05 07:26 新卡）：P8 C 阅读短文 T1 新句与 H 范文 T2 新句完整无溢出，Q125–129 键 A/B/A/A/A 在位；其余各版干净。

## 五、修正记录

- sync-fix5（2026-12-05，fr-sync-E2 续做员）：随 core-fr fix5 同步 T1 + T2（Téléthon 日期错位修正）。源码接手时已是同步后状态（`content8.py:115` T1「achètent des lumignons au marché de Noël」、`:193` T2「on présentait les candidates de Miss France et les équipes du derby」，前任 Sync-C 04:53 改完；本轮一行未改，只核验 + 完整渲染——前任渲染未开始）。构建：`run.py` rc=0（TOTAL 150）；`render.py` rc=0；`webpdf.py` rc=0；`.text.md` diff 恰 2 行（L1007 T1、L1059 T2）。三产物：print 13,391,621 B（`5f30ad9c…2d63f3`）、web 1,438,300 B（`59ae5a63…d7b462`）、`.text.md` 51,174 B（`736abc88…7167ae8`）；仅 p8 SVG 变化（`6f389dbe…` → `937f5462…`），其余 7 页逐字节一致。全部门禁全绿：freeze baseline 8/8、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0（153 候选）、sweep 0、probe_cjk 3 hits「三」「色」「蛾」为已知假报（飞蛾品牌字）、print/web 文字层逐页 8/8 一致（layout 各 106,063 B、无 layout 各 51,542 B）、P8 最小字号 11.25pt、TO-FILL 0；freeze diff 对核心版 CJK 2,866 不变、拉丁串 266（Q63 轮的 277 系核心已 fix5、本版未同步时的差值，本轮同步后回落）；Q125–129 键 A/B/A/A/A 不变；五层核验旧串全 0、新串在位（`verify_fix5.py` 原始整串计数的 8 项 FAIL 均为行末断行/节点拼接伪影，空白归一化后全过，见 SYNC-LOG §九/五）；8 卡全目视零问题。详见 `SYNC-LOG.md` §九；门禁输出存档于 `hidden_files/w50/scratch-fr-sync-E-C/`。同步 ≠ 定稿：定稿须另派 round5 全量重校（brief 须注明盘上缺 `proofread-round3.md`）。
- sync-fix4（2026-12-02，fr-sync-D）：随 core-fr fix4 同步 F7 + F8，并复核 Q117，详见 §十三。源码接手时已是同步后状态（本轮一行未改，只核验 + 重渲染）；三产物：print 13,391,685 B（`19db7248…15aa81`）、web 1,438,364 B（`92b692ff…9275c`）、`.text.md` 51,161 B（`a8ce70c8…513d4`）。全部门禁全绿，8 卡全目视零问题。同步 ≠ 定稿：定稿须另派 round5 全量重校。
- fix（2026-12-01，round1–round5 接续核验、round6 渲染定版）：`expl.py` 三处讲解层修正——`box_senat`「법안은 혼합위원회로 넘어갑니다。」（P6 参议院引言框）、`n_fill5f`「퓌튀스코프에 가기」（P8 Q72 注记）、`n_gp3`「네 개의 부정사: choisir」（P7 练习 99 注记，PRINT_NOTES 121 题之外、任何一页不印出，源码已改对、无可见版面变化）。旧文句「국회로 돌아갑니다」/「수요일에 영화관에 가기」/「네 가지 시제」全卷 `*.py` 0 残留；`expl.py` 310 键。Q58 同步（2026-12-01，核心 round4 fix2 → 本版 sync，见 §十）：三处改为 Lille 写法——`content34.py:161` 辩论框 `sa victoire contre Lille`、`content34.py:193` 题干 `Lille a perdu contre ___ , le promu.`、`expl.py:256` `n_micro4c` 注记 `르망이 릴을 2-1로 이겼다`；答案键仍为 Le Mans；词库不变；赛果表 `Le Mans – Lille 2-1`、`Auxerre – Marseille 0-2` 各 1 处未动。旧串 `victoire à Marseille` / `Marseille a perdu contre ___` / `르망이 마르세유 원정에서 3-2로 승리` 全卷 0 残留。Q117 同步（2026-12-02，核心 fix3 → 本版 sync，见 §十一）：`content8.py:101` Q117 干扰项 C `mercredi 26` → `jeudi 26`（11 月 26 日确为周四）；答案键 B 不动；Q119 未动；旧串 `mercredi 26` 全卷 `*.py` 0 残留。
- round6（2026-12-01，本轮）：接手时三处修正已在位（未改源码），SVG 仍为 05:57 旧版。取锁 5 轮超时后第 6 轮取到（13:41:49Z，TRY=91，前任 de-core-fix3 → fr-pt-fix1 轮换）。渲染前复核：可用内存 1060MB（≥500MB 门）、磁盘可用 51G。先跑 `freeze.py baseline` 对旧 SVG：**6/8**，仅 P6/P8 不同——恰为三处修正的落点页，证明修正范围无扩散；随后 `run.py` 全量重生成（P6/P8 新 SHA 与 baseline 产物逐字节一致），`render.py`、`webpdf.py`、`export_ko_w50.py` 全量重做，全部门禁重跑全绿（详见 §四；门禁输出存档于 `hidden_files/w50/scratch-fr-ko-fanout/`，`ko-*.log`）。
- P8 答案区 72 题注记在行尾断行：`퓌` 落行末、`튀스코프에 가기)` 起下行——韩语音节块间断行，属正常断行，非缺陷。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- P8 简析逐条核对无漏译（pt-zh 教训对照）：`n_` 键 128/128 与核心版 1:1 齐全（无缺失、无多余），`writing_note` 已写；P8 E 节 `stem_e1`–`stem_e5` 为冻结法语原文。
- recap 数字框冻结裁定：P6 日程 recap 三行数字框是冻结正文，一律留法语原文，绝不翻译（`audit_freeze_diff.py` v2：新增数字 token 0 个）。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：法语核心版 SVG 内无字面 `TO-FILL` 字符串（grep 0 处；该数字为西班牙语核心版口径）；填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`load_texts` 核对），填数轮 12-04–07 统一更新，见 §七 10 项清单。
- probe-cjk「三色蛾」假报：探针报 CJK 3 字 `三` `色` `蛾`——为刊头飞蛾品牌字（三色蛾），核心版 P1 SVG 同样含 1 处，非韩语讲解层漏入汉字；裁定假报，与 C 组 ko 裁定一致。
- CJK 字形变体：本版 `svglib.py` 用 SC 变体，与核心版及 W49 ko 版相同（见 §三）；KR 变体切换属另议，不在本轮改动。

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

## 九、核验补记（2026-12-01，fr-ko fanout round6 接续员；本 KIT 不宣布定稿，定稿待独立校对）

- 本版由 fr-ko fanout round6 接续完成（前 5 轮均锁超时停手；第 6 轮 13:41:49Z 取锁，渲染、门禁、KIT/ABSTRACT 一次做完）。
- 机械门禁全部独立重跑（`tools/freeze.py`、`tools/p8.py`、`tools/occlusion_audit.py`、`boxtitle_check.py`、`tools/spill_sweep.py`、sweep、`audit_freeze_diff.py`、print/web 文字层、P8 字号、8 卡目视），输出存档于 `hidden_files/w50/scratch-fr-ko-fanout/`（`ko-*.log`、`post-gates-ko.json`）。
- 渲染锁已验 owner 后释放（见工作记录 `acquire-round6.log`）。
- 定稿须另派独立校对一整轮全量校对零问题；本 KIT 只交付可校对的成品，不宣布定稿。

## 十、Q58 同步记录（2026-12-01，fr-ko sync 员；修完不等于定稿，round2 由协调员另派）

- 依据：core-fr fix2（17:00）已把 Q58 改为 Lille 写法并经 round4 重新定稿（print 7cee2fef…）；fr-en/fr-de/fr-es 三版同步已完成并定稿交付；本版 round1 P0（14:15，Q58 簇）即由此次核心改动解决——只做同步，未重议 Q58（14:22 裁决为准：同版自相矛盾成立，改回 Lille；02:47 旧裁决已被取代）。
- 改动（源码仅 3 行，别无他改；改前已备份 `expl.py` 与 `content34.py` 到工作目录）：`content34.py:161` 辩论框 `sa victoire à Marseille` → `sa victoire contre Lille`；`:193` 题干 `Marseille a perdu contre ___ , le promu.` → `Lille a perdu contre ___ , le promu.`；`expl.py:256` `n_micro4c` 注记 `르망이 마르세유 원정에서 3-2로 승리` → `르망이 릴을 2-1로 이겼다`。答案键仍为 Le Mans，词库不变；D1/D2/L1 三处修正已在位，未动；同步后 `content*.py` 与核心版逐字节相同（`svglib.py` 亦同；仅 `expl.py` 为韩语讲解层）。
- 渲染：锁 `render.lock.d/owner.txt` = `2026-12-01T22:20:47Z-6449-fr-ko-sync`（第 63 次尝试取到，等 630 秒；前任 fr-ja-sync 22:09:43Z–22:20:47Z）；渲染前可用内存 738MB（≥500MB 门）、磁盘可用 48G。`run.py` RC=0，零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE，TOTAL 150；`render.py` RC=0；`webpdf.py` RC=0（51484 text bytes）；`.text.md` 重导（`export_ko_w50.py`，W50_BUILD_DIR=本版目录），与同步前 diff 恰为 3 行（L513 辩论框、L557 Q58 题干、L1077 答案 58 注记）。
- 同步后产物：印刷 PDF `La-Lucerna-VOL7-fr-ko.pdf` **13,391,644 字节**，SHA-256 `a39fa7f8e238943146bd7fe16e05cefffcae6b9aba18dd21d02bd550a559579e`；网页 PDF `La-Lucerna-VOL7-fr-ko-web.pdf` **1,438,337 字节**（< 7 MB），SHA-256 `36beaede3e81ddf8af41e2bebf6c187efd08697bf1ff669e9efff12e26867b7b`；`.text.md` **51,123 字节**，SHA-256 `721e67fc19ab8c732ad72eefdccc2ea8ed1b92acaca159391bc2776392e7b848`。SVG 变化仅 p4 `32e860ff…`、p8 `9be6f5a6…`，其余 6 页逐字节未变。
- 门禁（`run_gates_sync.py`，RC=0，全绿；日志 `gates-sync.log`、JSON `gates-sync.json`）：freeze baseline **8/8**（核心 SVG 未被改动）；freeze diff 新增 CJK 2866；p8 extract 121/150，compare **CLEAN**，missing=[]，extra=0，keydiff=[150]；occlusion **0 flags**（自检 6 类全触发）；print/web 文字层逐字节一致（pdftotext 各 51484 字节）；P8 最小字号 **11.25pt**；TO-FILL 0/0/0/0，VOL.8 16 处；boxtitle 48 标题 / 567 行，**0 DEFECT / 0 OBSERVE / 0 marginal**；spill 33 框 / 152 候选，**0 SPILL**；栏头出框扫查 **0 flags**；P4/P8 卡面目视零问题（P4 辩论框「sa victoire contre Lille」+ Q58「Lille a perdu contre ___ , le promu.」+ 赛果表「Le Mans – Lille 2-1」「Auxerre – Marseille 0-2」已印出；P8 答案 58 注记「르망이 릴을 2-1로 이겼다」已印出）。
- 注：SVG 内韩语字符串按音节块拆 tspan，`run_gates_sync.py` 的整串计数在 SVG 层为 0（`르망이 릴을 2-1로 이겼다`、`법안은 혼합위원회로 넘어갑니다.` 等），属计数口径问题；源码/print/web/.text.md 四层均为 1，内容已印出。D1/D2/L1 旧串五层全 0。
- 未做：未 commit / push / insert.py / lint --write / 手改 index.json / 发 Discord；未改核心；未 import 任何 content*.py。
- 工作记录：`hidden_files/w50/scratch-fr-ko-sync/`（`sha-before.txt`、`sha-after.txt`、`svg-sha-before.txt`、`svg-sha-after.txt`、`content34.py`、`expl.py` 备份、`take-lock.sh`、`take-lock.log`、`lock-token.txt`、`run.log`、`render.log`、`webpdf.log`、`export.log`、`2026-w50-fr-ko.text.md.new`、`run_gates_sync.py`、`gates-sync.log`、`gates-sync.json`、`freeze-diff-ko.json`、`freeze-baseline-ko.json`、`p8-extract-ko.json`、`p8-compare-ko.json`、`occlusion-ko.json`、`sweep-ko-sync.log`、`freeze-baseline/`）。

## 十一、Q117 同步记录（2026-12-02，fr-ko Q117 续作员；修完不等于定稿，重校由协调员另派）

- 依据：core-fr fix3（2026-12-02 07:51）已把 Q117 干扰项 C `mercredi 26` 改为 `jeudi 26`（11 月 26 日确为周四，`TZ=Europe/Paris date -d 2026-11-26` → Thursday；11-18 → Wednesday；11-29 → Sunday）——只做同步，未重议 Q117。源码改动由上一任同步员 10:26 落盘、协调员 13:01 已核验：`content8.py:101` 一行，改后与核心版 `content8.py` 逐字节相同（SHA `9c32961cfd77370888b6ec17244b4a372b50eadcd7d3ace3c9a5770c714086c4`）；答案键 B 不动；Q119 未动；源码 `mercredi 26` 残留 0 处。本任续作员未重复改源码，从渲染起接手。
- 同步前核查（13:05 UTC）：三产物 SHA 与 KIT §四（Q58 同步态）逐字节一致——print `a39fa7f8…`（13,391,644 B，12-01 22:23）、web `36beaede3…`（1,438,337 B，12-01 22:24）、`.text.md` `721e67fc…`（51,123 B，12-01 22:25）；SVG 8 页 SHA 与 KIT §四一致（p8 `9be6f5a6…`）。
- 渲染：上一任 10:57:09Z 取锁后被中断，其锁已由协调员核实 stale（pid-26636 已死、无渲染进程、锁龄约 2 小时）并清除；本任 `take-lock.sh` 13:06:32Z 启动，到场锁主 `it-fix6 2026-12-02T13:06:08Z pid-10932`（活锁，未动），第 57 次尝试取到（13:11:19Z，等 285 秒）。渲染前可用内存 1148MB（≥500MB 门）、磁盘可用 45G。`run.py` RC=0，零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE，TOTAL 150；`render.py` RC=0，8 张 cards + 印刷 PDF；`webpdf.py` RC=0（51481 text bytes）；`.text.md` 重导（`export_ko_w50.py`，W50_BUILD_DIR=本版目录），与同步前 diff 恰为 1 行（L989 Q117 题干）。
- 同步后产物：印刷 PDF `La-Lucerna-VOL7-fr-ko.pdf` **13,391,644 字节**，SHA-256 `ea8678b8bde7f455ad87015868058981d2a0fa454f0fe55915603e7231f62b37`；网页 PDF `La-Lucerna-VOL7-fr-ko-web.pdf` **1,438,334 字节**（< 7 MB），SHA-256 `658bb3704635b35acc31f8c63aa194e7bea8160dca013b80c410cf515697a1fb`；`.text.md` **51,120 字节**（相对同步前 −3 字节），SHA-256 `de2e7f84146ad7906cf3517eb722bd78bffc76f232c65fd9944635af232831ec`。SVG 变化仅 p8 `6f389dbe…`，其余 7 页逐字节未变。
- 五层验证（`verify_q117.py`，日志 `verify-q117.log`）：`mercredi 26` / `C. mercredi 26` 源码/SVG/print/web/`.text.md` 五层全 0；`jeudi 26` 五层各 4（Q117C + Q119C + P1 + P6）；`C. jeudi 26` 五层各 2（Q117 + Q119）；`mercredi 18`（Q119 A）五层各 1；`dimanche 29`（Q117 B 题干）五层各 1；答案键 `117. B` print/web/`.text.md` 各 1。Q117/Q119 整题干在 SVG 与 print/web 文字层按行折断（`A. dimanche 22` / `B. dimanche 29 C. jeudi 26` 分两行；与同步前 `svg-before` 同式折断，非本次引入），故整串计数在 SVG/print/web 层为 0，`.text.md` L989 / L993 整行在位——属折行口径，非内容缺失；各分量计数五层全对。
- 门禁（`run_gates_q117.py`，RC=0，全绿；日志 `gates-q117.log`、JSON `gates-q117.json`）：freeze baseline **8/8**（核心 SVG 未被改动）；freeze diff 对核心版新增 CJK 2866、新增拉丁串 266（与 Q58 同步态相同）；freeze diff 同步前→后仅 p8 +1/−1 串、CJK 0；p8 extract 121/150，compare **CLEAN**，missing=[]，extra=0，keydiff=[150]；occlusion **0 flags**（自检 6 类全触发）；print/web 文字层逐页一致（PyMuPDF 8/8，`pdftotext` 各 51481 字节，`-layout` 各 105919 字节，均 equal）；P8 最小字号 **11.25pt**；TO-FILL 0/0/0/0，VOL.8 16 处；boxtitle 48 标题 / 567 行，**0 DEFECT / 0 OBSERVE / 0 marginal**；spill 33 框 / 152 候选，**0 SPILL**；栏头出框扫查 **0 flags**；P8 卡面目视零问题（Q117「B. dimanche 29 C. jeudi 26」+ Q119「B. mercredi 18 C. jeudi 26」已印出；答案区 `117. B (럭비 결승은 29일 일요일)`、`119. C (혼합위원회는 11월 26일 목요일 결렬)` 已印出）。
- Q58 仍在位：`victoire contre Lille` / `Lille a perdu contre ___` / `르망이 릴을 2-1로 이겼다` 源码/print/web/`.text.md` 各 1；旧串 `victoire à Marseille` 等五层全 0。D1/D2/L1 仍在位（`법안은 혼합위원회로 넘어갑니다.`、`퓌튀스코프에 가기`、`네 개의 부정사`；韩语串 SVG 层计 0 系 tspan 拆分口径，见 §十注）；旧串五层全 0。`proofread-round2.md:82` 的 `mercredi 26` 系历史校对记录引述，非产品层，不动。
- 未做：未 commit / push / insert.py / lint --write / 手改 index.json / 发 Discord；未改核心；未 import 任何 content*.py；未重复改源码。
- 工作记录：`hidden_files/w50/scratch-fr-ko-sync-q117/`（`WORKLOG.md`、`SYNC-LOG.md`、`sha-before.txt`、`sha-after.txt`、`svg-sha-before.txt`、`svg-sha-after.txt`、`svg-before/`、`take-lock.sh`、`take-lock.log`、`lock-token.txt`、`run-q117.log`、`render-q117.log`、`webpdf-q117.log`、`export-q117.log`、`2026-w50-fr-ko.text.md.new`、`run_gates_q117.py`、`gates-q117.log`、`gates-q117.json`、`freeze-diff-q117.json`、`freeze-diff-pre-post.json`、`freeze-baseline-q117.json`、`p8-extract-q117.json`、`p8-compare-q117.json`、`occlusion-q117.json`、`verify_q117.py`、`verify-q117.log`、`sweep_fr_ko_sync_q117.py`、`sweep-q117.log`、`freeze-baseline/`）。

## 十二、n_photo2 注记修复记录（2026-12-02，fr-ko n_photo2 注记修复员；修完不等于定稿，定稿由协调员复核后裁定）

- 依据：fr-ko round4 已证实（`proofread-round4.md:25,124`，协调员复核在位）：`expl.py:261` 键 `n_photo2` 现值「죄네 감독의 영화 « Changer l'eau des fleurs »」（Jeunet 电影注记，与 `n_vf5`/`n_mcq_b7` 逐字重复），但该键归属 Q63（Ydriss 如何被淘汰，键 B「par les élèves」）；核心正确注记是「Les élèves ont voté」。core-fr `expl.py:275` 已由 fr-pt fix 员改为「Les élèves ont voté」（正确，协调员 13:30 实测），本任未再改核心。
- 改前核对：Q63 题干（`content56.py` P5 即学即练第 2 题、`.text.md:595`）「Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs」，答案键 B，注记键 `n_photo2`；正文 P5（`.text.md:581`）「Ydriss, 19 ans, a été éliminé — les élèves ont voté, quatre voix contre deux, en faveur de Brieuc.」——「학생들이 투표했다」正确。P8 SVG 只印裸键 `63. B`（Q63 不在 P8 印刷注记集 121/150 内），读者面零影响；P8 内「Changer l'eau des fleurs」仅 Q123 题干与注记。
- 改动（源码仅 1 行，别无他改；未重渲染）：`expl.py:261` `n_photo2` 由「죄네 감독의 영화 « Changer l'eau des fleurs »」改为「학생들이 투표했다」。`n_vf5`（`expl.py:232`，`content34.py:35` 阅读判断）、`n_mcq_b7`（`expl.py:313`，`content8.py:107` Q123「« Changer l'eau des fleurs », c'est... A. un film de Jeunet」）未动——两处 Jeunet 注记正确，属 Q123。
- 改后验证（三产物 SHA 与 round4 核实值逐字节一致，字节数亦同，未重渲染）：印刷 PDF `La-Lucerna-VOL7-fr-ko.pdf` **13,391,644 字节**，SHA-256 `ea8678b8bde7f455ad87015868058981d2a0fa454f0fe55915603e7231f62b37`；网页 PDF `La-Lucerna-VOL7-fr-ko-web.pdf` **1,438,334 字节**，SHA-256 `658bb3704635b35acc31f8c63aa194e7bea8160dca013b80c410cf515697a1fb`；`.text.md` **51,120 字节**，SHA-256 `de2e7f84146ad7906cf3517eb722bd78bffc76f232c65fd9944635af232831ec`。改前重算亦为同一组值（基线即 round4 值）。
- 残留检查：错置值「죄네 감독의 영화」在 `expl.py` 内只剩 2 处——`n_vf5`（:232）与 `n_mcq_b7`（:313），均为 Q123 相关键，正确；新值「학생들이 투표했다」在 `expl.py` 内恰 1 处（:261）。
- 未做：未重渲染、未 commit / push / insert.py / lint --write / 手改 index.json / 发 Discord；未改核心；未 import 任何 content*.py；未写 /tmp。
- 工作记录：`hidden_files/w50/scratch-fr-ko-fix-nphoto2/`（`FIX-LOG.md`）。
- fix-q63-rerender（2026-12-05，fr-ko Q63 fix 员）：Q63 源码已由前任修复员改对（`expl.py:261` `n_photo2`「학생들이 투표했다」，2026-12-02；见本节上条），本轮进场核实已是改后状态，**本轮源码 0 行改动**（旧值「죄네 감독의 영화」只剩 :232 n_vf5 与 :313 n_mcq_b7，两处正确 Jeunet 注记未动；核心 `core-fr/expl.py:275`「Les élèves ont voté」正确，未动）。接前任未重渲染之缺，全量重渲染 + 全部门禁重跑：`run.py` rc=0（TOTAL 150）、`render.py` rc=0、`webpdf.py` rc=0、`.text.md` diff 0 行；SVG 8/8 渲染前后逐字节一致。三产物：print 13,391,685 B（`19db7248…15aa81`，不变）、web 1,438,375 B（`01576e31…efb6a9`，+11 B 为 fontTools 随机子集前缀，文字层一致）、`.text.md` 51,161 B（`a8ce70c8…513d4`，不变）。全部门禁全绿：freeze baseline 8/8、freeze pre→post 0 变化、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0（153 候选）、sweep 0、print/web 文字层逐页 8/8 一致（layout 各 105,961 B、无 layout 各 51,527 B）、P8 最小字号 11.25pt、TO-FILL 0；freeze diff 对核心版 CJK 2,866 不变、拉丁串 277（较 fix4 的 266 +11，全在 P8，系核心 fix5 改写核心 P8 短文所致，本版 P8 未变，fix5 fanout 同步由协调员另派）；probe_cjk 3 hits「三」「色」「蛾」为已知假报（飞蛾品牌字，KIT §四已裁定）。8 卡全目视零问题（P5 Q63 题干完整、P8 `63. B` 裸键在位）。详见 `FIX-LOG.md`；门禁输出存档于 `hidden_files/w50/scratch-fr-q63-fix/`。修复 ≠ 定稿：定稿须另派 round 全量重校。

## 十三、fix4 同步记录（2026-12-02，fr-sync-D；修完不等于定稿，定稿由协调员另派 round5）

- 依据：父线同步任务；核心 fix4（`core-fr/FIX4-LOG.md`，2026-12-02 16:13 UTC 落袋：F7 `content56.py:103`、F8 `content12.py:171`）；核心 fix3（Q117 `content8.py:101`）。
- 源码接手时已是同步后状态（`content12.py` / `content56.py` mtime 2026-12-02 18:50:24 UTC，为覆盖 11 个 fr 版的批量操作所写；本轮一行未改，只核验 + 重渲染）：F7 `content56.py:103`「annulée par le Sénat, défendue par les députés」与 F8 `content12.py:171`「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」所在文件与 core-fr **逐字节相同**（`content12.py 46ce5357…97221`、`content56.py 32439c8f…611e`）；Q117 `content8.py:101`「C. jeudi 26」与 core-fr 逐字节相同（SHA `9c32961c…086c4`）；`expl.py` 无 F7/F8 对应译文，未动。
- 构建：首轮被 EDQUOT 击穿（`run.py` rc=1，写 `svg/p1-une.svg` 失败；`render.py` rc=1；`webpdf.py` 所出为旧 SVG 版，已作废），等 4 分钟后整轮重跑 BUILD_RC=0：`run.py` rc=0（TOTAL 150）、`render.py` rc=0、`webpdf.py` rc=0、`.text.md` diff 0 行（与首轮已安装的新版一致）。三产物：print 13,391,685 B（`19db7248…15aa81`）、web 1,438,364 B（`92b692ff…9275c`）、`.text.md` 51,161 B（`a8ce70c8…513d4`）。
- 全部门禁全绿：freeze baseline 8/8、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 48 titles / 567 lines 0 DEFECT、spill 0（153 候选）、sweep 0、print/web 文字层逐字节一致（layout 各 105,961 B、无 layout 各 51,527 B）、P8 最小字号 11.25pt、TO-FILL 0；freeze pre→post 仅 p2/p6 变化（恰为 F7/F8）；五层核验旧串全 0、新串在位（源码层 F7 计 0 与 print/web 整串计 0 均为换行/脚本伪影，片段已逐项核对）；8 卡全目视零问题。详见 `SYNC-LOG.md`；门禁输出存档于 `hidden_files/w50/scratch-fr-sync-D/`。
- 未做：未 commit / push / insert.py / lint --write / 手改 index.json / 发 Discord；未改核心；未 import 任何 content*.py；未写 /tmp。

## 十四、fix5 同步记录（2026-12-05，fr-sync-E2 续做员；修完不等于定稿，定稿由协调员另派 round5）

- 依据：父线续做任务；核心 fix5（`core-fr/FIX5-LOG.md`：T1 `content8.py:115` `donnent au Téléthon` → `achètent des lumignons au marché de Noël`；T2 `:193` `des bénévoles vendaient des gâteaux… J'ai donné au 36 37` → `on présentait les candidates de Miss France et les équipes du derby`；Q125–129 键 A/B/A/A/A 不变）。
- 源码接手时已是同步后状态（`content8.py` mtime 2026-12-05 04:53:39 UTC，前任 Sync-C 改完；本轮一行未改，只核验 + 完整渲染——前任渲染未开始）。
- 构建：锁 `hidden_files/w50/render.lock.d`，token `fr-sync-E2-ko-2026-12-05T07:10:22Z-pid27022`，attempt 891、等 910 秒取到（07:25:32Z，未超 20 分钟 cap）；内存门 938 MB。`run.py` rc=0（TOTAL 150）、`render.py` rc=0、`webpdf.py` rc=0、`.text.md` diff 恰 2 行（L1007 T1、L1059 T2）。三产物：print 13,391,621 B（`5f30ad9c…2d63f3`）、web 1,438,300 B（`59ae5a63…d7b462`）、`.text.md` 51,174 B（`736abc88…7167ae8`）；仅 p8 SVG 变化（`6f389dbe…` → `937f5462…`）。
- 全部门禁全绿：freeze baseline 8/8、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 48 titles / 567 lines 0 DEFECT、spill 0（153 候选）、sweep 0、probe_cjk 3 hits「三」「色」「蛾」为已知假报（飞蛾品牌字，§六已裁定）、print/web 文字层逐页 8/8 一致（layout 各 106,063 B、无 layout 各 51,542 B）、P8 最小字号 11.25pt、TO-FILL 0；freeze diff 对核心版 CJK 2,866 不变、拉丁串 266（Q63 轮 277 → 同步后回落）；五层核验旧串全 0、新串在位（`verify_fix5.py` 原始整串计数的 8 项 FAIL 均为行末断行/节点拼接伪影，空白归一化后全过）；8 卡全目视零问题（P8 T1/T2 新句完整无溢出，Q125–129 键 A/B/A/A/A 在位）。详见 `SYNC-LOG.md` §九；门禁输出存档于 `hidden_files/w50/scratch-fr-sync-E-C/`。
- 盘上缺 `proofread-round3.md`（仅 round1/2/4 在盘，本轮不补写，原因留待协调员核查）；下一轮 round5 的 brief 须注明该缺口。
- 未做：未 commit / push / insert.py / lint --write / 手改 index.json / 发 Discord；未改核心；未 import 任何 content*.py；未写 /tmp。
