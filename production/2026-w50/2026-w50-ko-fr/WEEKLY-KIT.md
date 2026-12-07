# WEEKLY-KIT — 2026-W50 Korean French edition (VOL.7)

- slug：`2026-w50-ko-fr`（fan-out 版；读者语法语）
- 刊期：2026-12-07（周一）至 2026-12-13（周日）；VOL.7
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：完成句子 48、单选 52、词汇配对 16、完形单选 13、造句 8、句型转换 4、判断 4、翻译 4、写作 1
- 状态：**fan-out 自查完成（构建与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push、不跑 lint --write；不提交任何东西）。**已定稿（proofread-round5.md，2026-12-05，结论：定稿（FINAL）——无问题；仅 4 项观察，均无需修改）。**（原句：建完 ≠ 定稿——各版 round1 独立校对另派；重校由协调员另派。）**同步 fix4+fix1 已完成（2026-12-02 13:21–13:27 UTC，见 §5 同步门禁与 `hidden_files/w50/scratch-ko-fr-sync-fix4/SYNC-LOG.md`）。**
- 核心版：`production/2026-w50/core-ko/`（round4 定稿，零问题；本版只改讲解层，韩语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹（实测）：印版 `Lucerna-VOL7.pdf` 68917679 字节，SHA-256 `fe3024fb411b9457e8427f6d620ddd5fafb3112473b31925a0834b1400d54da5`；网版 `Lucerna-VOL7-web.pdf` 3989708 字节，SHA-256 `4222d610ed91272f06fd4e192982f6f9b5dac17ecf8a3a2a4d728496016aaaea`；文本导出 `2026-w50-ko-zh-cn.text.md` 37879 字节，SHA-256 `48609dc1caa6c74a4cfa0401f12d118b9673d2503b0f8bd015e265b0e8d6c289`，515 项、1049 行

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- 讲解层全部法语；韩语正文 Noto Serif CJK KR；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "latin"`（W49 ko-fr 先例；讲解层 Newsreader，韩语正文 Noto Serif CJK KR）
- 报头：`Lucerna　HEBDOMADAIRE CORÉEN VOL.7　Texte coréen　Explications en français`；页码行：`Page {n} sur {total}`；译注前缀：`Note — `
- 图片沿用核心的 6 张公版图，署名不变（见核心 KIT §Images 与 `assets/CREDITS.md`）

## §2 每版内容

（与核心版一致，见核心 KIT §Per-page contents；讲解层译文见本版各页，韩语正文、数字、事实未动。）

| 页 | 栏目 | 等级 | 题数 |
|---|---|---|---|
| P1 | 표지 | A2 | 10 |
| P2 | 생활 | A2 | 18 |
| P3 | 문화 | A2→B1 | 18 |
| P4 | 스포츠 | B1 | 18 |
| P5 | 청년 | B1 | 18 |
| P6 | 깊이 읽기 | B2 | 18 |
| P7 | 말 공부 | A2→B2 | 12 |
| P8 | 시험과 답 | 混合 | 38 |

## §3 成品指纹（实测，2026-12-05 fix5 同步渲染后；2026-12-02 同步指纹已作废，见 SYNC-LOG §四）

- 印版 `Lucerna-VOL7-ko-fr.pdf`：8915604 字节，SHA-256 `5254a9a4970070f354ae2e4c02dca6313936415f1617da0abb329b5e61d1dae6`
- 网版 `Lucerna-VOL7-ko-fr-web.pdf`：3174750 字节（< 7 MB），SHA-256 `63c542ab8dda850499662cd87179e3188867ffd031ca5ff26efd4b84da7782cc`
- 文本导出 `2026-w50-ko-fr.text.md`：42311 字节，SHA-256 `42aa37e3ed9b5ee567b045d183b8f494f0dbc3eb7b625fd63abf3f09cf476631`；558 项、1153 行（含 Answers 附录 150/150，按页分组），标题 `# VOL.7 · Korean text · French explanations`（2026-12-05 textmd 导出修补后重导出，见 §7；印版/网版指纹未变）
- 文字层：pdftotext 印版 52656 字节，网版 52656 字节，逐字节一致（print==web；另 -layout 106371 / 106371、-raw 51649 / 51649，三模式全一致）
- P8 答案最小字号：min=9.975pt（门槛 9.75pt；P8 全 776 spans 最小 9.975pt、中位 10.350pt；<9.75pt 的 span 0 个；本轮答案区 330 spans 最小 9.975pt、中位 9.975pt）

## §4 构建与复现

- 构建代码：`production/2026-w50/2026-w50-ko-fr/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL7-ko-fr-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取；Answers 附录用 `append_answers.py`（registry.json 150 项）追加
  - 渲染锁：共享 `render.lock.d`（token `ko-fanout-A-fr-2026-12-02T04:51:08Z`，04:51:08Z 取锁，1165 MB 可用，04:59:27Z 读回验证后释放）；渲染前查内存 ≥500 MB（brief 规则）
  - 同步渲染（fix4+fix1，2026-12-02）：锁 token `ko-fr-sync-fix4-2026-12-02T1307Z`，13:06:55Z 启动、等锁 174×5s、13:21:31Z 取锁，内存 838 MB，13:25:26Z 读回验证后释放；`run.py`/`render.py`/`webpdf.py`/`textmd.py` 全 rc=0，TOTAL 150。源码核验：ko-fr `content12.py:178/:186` 与 core-ko 逐字一致、无需改源码；`content7.py:55` 干扰项两版一致未动。旧产物 SHA 与本 KIT 同步前 §3 一致、已作废（见 `hidden_files/w50/scratch-ko-fr-sync-fix4/SYNC-LOG.md` §2）。
  - **fix5 同步渲染（2026-12-05 13:57–14:01 UTC，`hidden_files/w50/scratch-ko-sync-A/wait-and-render-all.sh`，锁 `ko-sync-A-fix5-fr-20261205T1356Z`，13:56:56Z 取锁，1×5s 轮询，内存 1269MB，14:01:02Z 释放）**：run.py / dump_reg.py / render.py / webpdf.py / textmd.py / append_answers.py 全部 rc=0；TOTAL 150，0 OVERFLOW。13 处源码改动（M1 13→12、M2 Final B、错字）+ 门禁全绿（见 SYNC-LOG.md §五）；产物 SHA 见 §3。注：印版 8.9 MB（非 67 MB）是原图已瘦身（2026-12-04，12.7 MB → 274 KB）的结果，非缺图。
- 渲染日志：TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；by type {'Compléter': 48, 'Choix multiple': 52, 'Apparier': 16, 'Transformer': 4, 'Faire des phrases': 8, 'Vrai ou faux': 4, 'Texte à trous': 13, 'Traduire': 4, 'Écrire': 1}；0 OVERFLOW

## §5 门禁（构建方全校，最终 SVG 与最终渲染成品）

（以下为 fan-out 初建门禁；同步 fix4+fix1 后的重测见 §5-sync，§5 中引旧尺寸的行（印版 67491304 B、网版 3714883 B、文字层 52460 B、.text.md 1129 行）为同步前状态，已作废。）

- PASS — freeze baseline：round1 独立校对（2026-12-02，`proofread-round1.md`）实测 **8/8**（p1 `d7c3ebae7692a8e4`、p2 `830ca6161c8882fb`、p3 `b127f11d00e3920c`、p4 `3aa7183d59499cad`、p5 `445df5a4b2cf11a4`、p6 `05781b04ec44fe3c`、p7 `99fa7dfb81ec5923`、p8 `8ff9957e4ca0e7eb`）。原 HOLD 一条已过时，作废：核心 SVG 8 个文件 mtime 均为 2026-12-02 10:02–10:04（整期重渲染），P5/P6 已恢复连续编号（P5 65–82、P6 83–100），freeze diff 的 P5/P6 题号串差亦为 0。原 HOLD 所记 2026-12-01 22:19 的 8/8 与 2026-12-02 `-c` 日志的 6/8 均为该重渲染之前的旧状态。
- PASS — freeze diff：CJK +6（P7 월/일 ×1：法语诊所注引用定稿例句「12월 11일」；P8 청/어 ×2：法语注引用定稿片名《청어》——均为讲解层内引用韩语原文，非新增韩语正文，裁定接受；Latin +430 为整层法语讲解，按构造预期）
- PASS — p8 extract 150/150；compare CLEAN（missing=[] extra=0 keydiff=[137, 138, 139]，翻译题豁免，W49 ko-fr 先例）
- PASS — occlusion 0 flags（selftest OK，6 类全触发，干净对照静默）
- PASS — boxtitle 0 DEFECT（95 titles，1065 body lines，0 OBSERVE，0 marginal；修复：P1 'Vendredi chiffres' 396.5、P2 'Ouverture ski' 337.0、P2 'Jours du kimjang' 353.3、P5 'Jeunesse en chiffres' 391.9、P6 'Dates après le CSAT' 386.1，实测墨宽，含义不变）
- PASS — spill 0 SPILL（53 boxes，401 candidates）
- PASS — sweep（右缘）0 flags
- PASS — check_core rc=0（gloss 0 失败；P7 短语 8/8 原文；日期全验）
- PASS — check_gloss 11 fails，全部为核心 15 项已裁定假阳性同类：同一 3 个韩语串（'다음 주'、'방청 신청'、'사회를 보다'）仅因法语译注后缀不同而在集合比对中显为“新增”；三串在 en 版已实测于 SVG 文本中连续出现，韩语层与 en 版逐字相同
- PASS — print PDF 存在（67491304 B）；web PDF 存在 <7MB（3714883 B）；web 文字层非空（52460 B）；print/web 文本逐字节一致
- PASS — P8 min font 9.975pt ≥ 9.75pt
- PASS — text.md 导出 rc=0；546 项、1129 行（含 Answers 附录 150/150，`append_answers.py`，registry 150 项 fresh）；韩语投影核查：核心韩语内容 0 缺失（999 个韩语连续串仅 1 缺：`금요일과`，只出自核心参考导出首行中文刊题，非正文），答案形行 0 条；与核心 515 项差 +31，全部来自讲解层分块差异（目录等级徽章、图注分行等），非内容缺失

## §5-sync 同步门禁（fix4+fix1，2026-12-02 13:25–13:27 UTC；日志 `hidden_files/w50/scratch-ko-fr-sync-fix4/`，`gates-sync.log`）

- PASS — head_check findings []；freeze baseline **8/8** byte-identical
- PASS — freeze diff（前缀 SVG → 新 SVG）：P1 0 变；P2 CJK 1216→1199、新增仅 `와` ×1（fix4 句合并），Latin +1 家具 `Réponses page 8`；P3–P6 各 Latin +1（同家具）；P7 0 变；P8 Latin +5（fix1 三注 Q89/Q115/Q84）。无其他变化
- PASS — p8 extract **150/150**（keys 150、noted 150）；compare 自比对与前缀-vs-新均 CLEAN（missing=[] extra=[] keydiff=[]；fix1 只改注不改键）
- PASS — occlusion **0 flags**（selftest OK）；boxtitle **0 DEFECT**；spill **0 SPILL**
- PASS — check_core rc=0（gloss fails 0）；check_gloss 11 fails，与同步前重跑的 GLOSS-MISS 列表逐项相同（已裁定 3 串 + 同类 instruction 短语），无新增
- PASS — 印/网文字层三模一致：default 52432 B、-layout 106032 B、-raw 51416 B，cmp 全过
- PASS — P8 min font 9.975pt ≥ 9.75pt（见 §3）
- PASS — 五层验证 `verify_sync_v3.py`（源码/SVG/印版/网版/.text.md）：fix4 两处 + fix1 四项旧串全层 0、新串全层 present；初版 `verify_sync.py` 原始子串匹配的 FAIL 系渲染分行 artifact（SVG 词级 `<text>` 元素、部分词间空格只存于 x 坐标；pdftotext 默认模式框行交错进段落），v3 以 `<text>` 拼接 + 去空格（SVG 层）/ `-raw`（印/网层）裁定，见 `SYNC-LOG.md` §5
- 注 — .text.md 41,970 → 39,601 B（1,129 → 1,111 行）：韩语投影核查同方法重跑——核心 1,015 串仅 1 缺 `금요일과`（与同步前同一已知缺项，非正文），546 项不变，内容无缺失；旧文件无备份，2,369 B 的确切构成无法还原、不编造（见 SYNC-LOG.md §7）。**更正（2026-12-02 round4-fix）：同步时“附录 150/150”之说不成立，附录实际缺失 0/150（round4 R4-1）；已由 round4-fix 恢复，文件现为 41,911 B / 1,129 行、附录 150/150，SHA 见 §3。**
- PASS — 目检 8/8（2026-12-02，接续员读最终渲染 04:57–04:59 UTC 的 cards/）：逐页读完，无溢出、重叠、压页脚、豆腐块
  - P1：刊头、头条、Vendredi chiffres 框、Entraînez-vous、照片+图注、En bref、Quiz éclair——干净
  - P2：Ouverture ski / Jours du kimjang 框题入框、Calendrier de la saison du kimjang、城市卡、练习——干净
  - P3：Calendrier culturel 框、照片、练习——干净
  - P4：12 月赛程表、K League 日历框、照片、练习——干净
  - P5：Jeunesse en chiffres 框、AAA/回归、练习——干净
  - P6：Dates après le CSAT 框、气温表、练习——干净
  - P7：Q102 三选项「A. 12월 11일부터 열려요 · B. 12월 11일까지 열려요 · C. 12월 9일에 열려요」完整三行；诊所注「을/은」正确；金句 8 条原文；读者园地 + 下期预告——干净
  - P8：答案 1–150 齐全，末行远在页脚之上；范文 + 滑雪照片——干净

- P8 翻译题（Q137–139）：键为中文范文答案，本版改为法语范文译文（translation-exempt，`p8.py compare` keydiff ⊆ {137, 138, 139}）；Q140 键为韩语句子（不变）
- 构建记录：本版构建码 2026-12-01 20:27 齐；P6-feature 与 P8-keys 溢出修复（第一 gloss 收紧为 2 行、第二 gloss gap=0；8 条 P8 答案注收紧为 1 行，事实全保留）后重建（run-fr2.log TOTAL 150、0 溢出，P8-keys 终值 2502/2540）；框题修复后再次重建（run-fr3.log TOTAL 150、0 溢出）；渲染 04:51–04:59 UTC（上一任接续员，锁读回验证后释放；接续员核验 SHA 与 driver 日志一致，未重渲染）。门禁日志在 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-A/`（`run-fr3.log`、`diff-fr2.log`、`p8-fr-2.log`、`occl-fr2.log`、`boxtitle-es2.log` 内含 fr 段、`spill-fr.log`、`sweep-ko3.log`、`render-one-fr-driver.log`、`render-fr.log`、`webpdf-fr.log`、`check-core-fr.log`、`check-gloss-fr.log`）。接续独立重跑（2026-12-02，`-c.log` 后缀）：`freeze-c.log`、`diff-fr-c.log`、`p8-fr-c.log`、`occl-fr-c.log`、`boxtitle-fr-c.log`、`spill-fr-c.log`、`sweep-ko-c.log`、`p8fontsize-fr-c.log`、`check-core-fr-c.log`、`check-gloss-fr-c.log`、`dump-reg-fr3-c.log`、`textmd-fr-c.log`、`append-fr-c.log`、`proj-fr-c.log`——原 freeze baseline HOLD 已由 round1 实测 8/8 作废（见上）。

## §6 顺延与说明（沿用核心 KIT TO-FILL，不编造）

- 读者来信：截稿前未收到真实来信与 8 版优秀作文，P7 刊编辑部示例信 + 顺延披露（Note — 说明），承诺顺延至 VOL.8
- 高考答案 12-01 17:00 确定、K 联赛决赛 12-05–06 赛果：见核心 KIT TO-FILL，印版按交稿日如实写为预定（예정），不写赛果

## §7 textmd.py 导出修补（2026-12-05，ko textmd-fix；日志见 scratch-ko-textmd-fix/FIX-LOG.md）

- 缺陷（sync-A round2 R2-1 / ko-de round1 F2 同类）：`textmd.py` 全局去重吞掉了跨页重复的小节标题，已发 `.text.md` 的 P8 缺 "D 문장 만들기"（Q133–136 错归 C 下），P3/P4/P5 的 A/B/C/D 重复标题亦缺失；印版 PDF 与 P8 SVG 本有 D 标题，错只在导出层。
- 修法（sync-C 同一补丁，`scratch-ko-sync-c/patch_textmd.py`）：`head()` 收集的标题按（页，标题）去重；本版 `textmd.py` 副本 md5 `47888bfc…` → `b6efd893…`（与 sync-C 三版修后一致）。
- 重导出：旧工具逐字节复现已发文件（基线已验）；新工具唯一增量为恢复的 11 个标题（+22 行），其余 0 行变化。`.text.md` 42,145 字节 / 1,131 行 / SHA `c880ec0e…` → 42,311 字节 / 1,153 行 / SHA `42aa37e3…`（558 项；§3 原写 546 项系 fix5 后未更新的旧数，旧工具实测 547 项）。P8 核查通过：D 出现一次、C<D<E、Q133–136 在 D 下、8 个 P8 标题各一次。
- 未做：未渲染（印版/网版 PDF、SVG、cards 未动）、未改源码内容、未 commit、未 push、未跑 lint --write。定稿与否由另派 round3 独立校对裁决。

## core fix6 + evening-fill 同步 (2026-12-06/07, sync agent; 渲染 2026-12-07 02:47–03:02 UTC, 门禁 03:13:31Z)

- 依据：core-ko print `c8b53628d13cd78e` (68,918,442 B), web `0ef3f23088b6c821`, text `533ab23c354fcdbc`。同步内容与核心逐字一致：fix6 时态修正（E1–E5：발매됐어요/나왔어요/개봉했어요；Q67/Q73/Q81 stems，键不变，Q81 键文本本身改）、P5 标题「인기상과 본상이 정해졌어요」、AAA 본상 box（Day-1 대상 + Day-2 대상：TXT/CORTIS/NMIXX/박지훈/김유정/변우석；fix6b 压缩 + trims：去 Disney+ 句、EXO/HUI 短语）、Final A 填数（대전 3-1 울산，강원 1-1 FC서울，전북 2-1 인천；서울 74，대전 59，울산 57，강원 55 (50 GF)，전북 55 (49 GF)，인천 52）、ACL pending 行（서울·대전 본선 직행 확정；울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요；pass-2 trim 去日期）、강등 pending 行、F1 恢复句「장원영은 여섯 번째로 사회를 봤어요」+ Q71 봤어요、F2「12월 18일까지」（正文/日期 box/Q90 选项 A；Q90 注：au plus tard le 18 déc. (wraps 2 lines in P8 key)）。
- 先前修正存活（渲染后 grep 核实）：fix5 同步（Final B、Q55/Q64/Q118 键与注）全在；textmd.py D-标题修补未动；content12/7/8 未动。
- 产物：印版 `Lucerna-VOL7-ko-fr.pdf` 8915300 字节，SHA-256 `875eefd33e6ebd112e00eef9cfaeed1724ed563b1cac8acc51cca454d9edbec6`；网版 `Lucerna-VOL7-ko-fr-web.pdf` 3176556 字节（< 7 MB），SHA-256 `bb759ec3e15c402b660c1310da57ebf17d4a5dea5835c8bcc2546889011e9878`；文本导出 `2026-w50-ko-fr.text.md` 42554 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `744ff113d5142a910c0486597a7f914155a96d08503f3f2a3b0405dcecf26dd4`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52892/107471/51895）。
- 门禁（`hidden_files/w50/scratch-ko-sync-dec06/run-gates-sync.sh fr`，gates-fr.log，全绿 RC=0）：freeze diff 仅 P3/P4/P5/P6/P8 变化 {P3(2,6) P4(51,27) P5(45,33) P6(2,4) P8(3,2)}（P1/P2/P7 零）；p8 compare CLEAN，keydiff=[81]（预期 Q81 键改）；keycheck mismatches [44, 81, 89, 90, 92, 97, 109, 115, 133, 134, 135, 136, 138, 140, 150]（均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致；Q81 亦仅注截断）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core 0 miss；check_gloss 11 miss（既有假阳性集）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 各版均有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 fill pass-2 相同：末列 gloss box 被 clamp 在 y=1180，end y 恒为 1278；occlusion 0 为准，无重叠、无截断）。印版大小因既有 assets 而异（ko-de/es 全分辨率原图约 67.5 MB；ko-en/fr/it/nl/pt 瘦身后约 8.9 MB；ko-ja 14.4 MB）——渲染忠实嵌入既有 assets，本轮未动 assets。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。

## FIX-B (B1/B2) 同步 (2026-12-06/07, sync-B agent; 渲染 2026-12-07 04:39:02 UTC, 门禁 05:07:09Z)

- 依据：core-ko FIX-B print `de39456d1019b928` (68,918,710 B), web `8b81430867502656`, text `81ffe41d0213b0b2`。同步内容与核心逐字一致（content34.py 仅 3 处）：B1 P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 引文 content7.py:123 的唯一原文来源，本版引文本就存在）；B2a :138 ACL tuple「본선 직행 확정」→「본선 진출권 확정」；B2b :139 강등 tuple（最终 1 行式）「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（2 行式未用——fix run 1 已证其 +27px 压坏 ru P4）。其余源码未动。
- 产物：印版 `Lucerna-VOL7-ko-fr.pdf` 8915580 字节，SHA-256 `bf6517639e67a6a318130bc76c900065e90b9330755869774151660ac155cbaa`；网版 `Lucerna-VOL7-ko-fr-web.pdf` 3176834 字节（< 7 MB），SHA-256 `a72fdc952418933589adf9d96d018dc950eb5c737086ae1e6f96ecd1af529795`；文本导出 `2026-w50-ko-fr.text.md` 42620 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `224781baea9cae73b7466274d9ee7df6fa137c50480474e9c6ff3cdfc31a039f`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52958/107625/51961）。
- 门禁（`hidden_files/w50/scratch-ko-syncB-dec06/run-gates-syncB.sh fr`，gates-fr.log，全绿 RC=0）：freeze baseline prefix deleted by another agent before gates (see SYNC-LOG) — substitute P4-only SVG text check PASS (9/9): B1/B2a/B2b new strings on P4 only, old strings absent everywhere, P7 quote count 1; prefix p8 compare skipped, self-compare CLEAN keydiff=[]；keycheck mismatches 15 [44, 81, 89, 90, 92, 97, 109, 115, 133, 134, 135, 136, 138, 140, 150]（与 8-sync 集完全一致，均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core gloss 0 失败、phrases verbatim True、orphan 0；check_gloss 11 miss（8-sync 既有名义值）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 FIX-B run 2 相同：末列 gloss box 被 clamp 在 y=1180；occlusion 0 为准，无重叠、无截断）。本次重渲染使 8-sync 产物上所授 FINAL（如有）失效，须独立重校。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。
## R6-1 FIX6 (P5 `l'école` 断词修复，2026-12-07，builder；round 7 重校待派)

- 问题：round6 R6-1——P5 右栏「겨울방학 계획」box 法语 gloss `l'école` 被从中间断开（`…selon l'écol` / `e: 756 écoles comptées.`），SVG、印版文字层、P5 卡片三处确认；自 F5 起存在。根因：wrap() 把 `:` 换到第 2 行行首，kinsoku（NO_START 含 `:`）把上一行末尾的 `e` 拖下去，拼成断词。
- 改法（content56.py 仅 2 处 :72/:78，韩语正文与练习未动）：gloss `Les vacances d'hiver varient selon l'école : 756 écoles comptées.` → `Les vacances d'hiver varient selon l'école.`（去 `: 756 écoles comptées` 从句；“寒假因校而异”含义保留；韩语 `756개교 집계예요.` 仍在正文与 .text.md:671）。wrap() 预验：新串 1 行整句，无断词。
- 渲染（2026-12-07 05:55–05:58 UTC，锁 token `ko-fr-fix6-20261207T055538Z-pid-2831`，等锁 213×5s，内存门 505MB，05:58:16Z 释放）：run.py / render.py / webpdf.py / dump_reg.py / textmd.py / append_answers.py 全 rc=0；TOTAL 150；registry.json 未变（`c3af4a75…0fa7`）；run.py 仅 1 条已知 `FLOW OVERFLOW [P4-feature]`（与 FIX-B 相同，occlusion 0 为准）。
- 产物：印版 `Lucerna-VOL7-ko-fr.pdf` 8915555 字节，SHA-256 `10ab6badcfff4d31d01342d526165a543a1aa02c320d0411b7c39077936bbe52`；网版 `Lucerna-VOL7-ko-fr-web.pdf` 3176803 字节（< 7 MB），SHA-256 `ec4ccf8d1c92967a113817f5f4b6031b9b59b2efe3f9c0743ca3907915fafdcc`；文本导出 `2026-w50-ko-fr.text.md` 42596 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `e73717170712062f2c9635229d273d125a5a2a92d4e750c9ff8c39acddb0d3de`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52934/107496/51937）。
- 门禁（`hidden_files/w50/scratch-ko-fr-fix6-dec06/run-gates-fix6.sh`，gates-fix6.log，全绿 RC=0，2026-12-07 06:02:07Z）：freeze baseline 8/8；freeze diff vs round6 基线仅 P5 一处（去断开的两行、增整句新 gloss，CJK 全页 0 变，其余 7 页 0 变）；p8 extract 150/150、compare CLEAN keydiff=[]；keycheck mismatches 15（与 round6 集逐项相同）；occlusion 0；boxtitle 0 DEFECT（102 titles，1203 body lines——比 round6 少 1 行，gloss 2 行→1 行所致）；spill 0；check_core gloss 0 失败；check_gloss 11 miss（round6 既有名义值）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 断词扫描（`scratch-ko-fr-fix6-dec06/scan_latin_break.py`，全版 SVG）：round6 基线检出 R6-1（`l'écol`+`e`）验证扫描有效；新版 CLEAN——无 mid-word Latin 断词（唯一候选 P8 `soir`+`b` 已裁决为假阳性：`soir` 是完整词，下一行是新题号 `25. b`）。P5 卡片目检：box 干净，gloss 单行完整（见 `scratch-ko-fr-fix6-dec06/p5-box-crop.png`）。
- 未 commit、未 push、未跑 lint --write；定稿与否由 round 7 独立重校裁决。
