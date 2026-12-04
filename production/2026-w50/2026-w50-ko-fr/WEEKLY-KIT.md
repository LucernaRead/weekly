# WEEKLY-KIT — 2026-W50 Korean French edition (VOL.7)

- slug：`2026-w50-ko-fr`（fan-out 版；读者语法语）
- 刊期：2026-12-07（周一）至 2026-12-13（周日）；VOL.7
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：完成句子 48、单选 52、词汇配对 16、完形单选 13、造句 8、句型转换 4、判断 4、翻译 4、写作 1
- 状态：**fan-out 自查完成（构建与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push、不跑 lint --write；不提交任何东西）。**建完 ≠ 定稿**——各版 round1 独立校对另派。**同步 fix4+fix1 已完成（2026-12-02 13:21–13:27 UTC，见 §5 同步门禁与 `hidden_files/w50/scratch-ko-fr-sync-fix4/SYNC-LOG.md`），重校由协调员另派。**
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

## §3 成品指纹（实测）

- 印版 `Lucerna-VOL7-ko-fr.pdf`：67491427 字节，SHA-256 `4dfbe54d08f0769e2ed006f1102ad569e4f9898abd12320fc71dcd966edb25e9`
- 网版 `Lucerna-VOL7-ko-fr-web.pdf`：3715052 字节（< 7 MB），SHA-256 `13c49a7388177a1df85089db50602c7ffd9c55500459dd8de197fa08e55535f3`
- 文本导出 `2026-w50-ko-fr.text.md`：41911 字节，SHA-256 `ff9b7a1d8c9595d76eed60ea248d8b9000bfd58298c00ed8a646797ad3d8e6d0`；546 项、1129 行（含 Answers 附录 150/150，按页分组），标题 `# VOL.7 · Korean text · French explanations`（2026-12-02 round4-fix 恢复附录后实测；同步时 39,601 B / 1,111 行的“附录 150/150”之说不成立，见 SYNC-LOG §6/§7 更正）
- 文字层：pdftotext 印版 52432 字节，网版 52432 字节，逐字节一致（print==web）
- P8 答案最小字号：min=9.975pt（门槛 9.75pt；P8 全 776 spans 最小 9.975pt、中位 10.350pt；<9.75pt 的 span 0 个）

## §4 构建与复现

- 构建代码：`production/2026-w50/2026-w50-ko-fr/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL7-ko-fr-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取；Answers 附录用 `append_answers.py`（registry.json 150 项）追加
  - 渲染锁：共享 `render.lock.d`（token `ko-fanout-A-fr-2026-12-02T04:51:08Z`，04:51:08Z 取锁，1165 MB 可用，04:59:27Z 读回验证后释放）；渲染前查内存 ≥500 MB（brief 规则）
  - 同步渲染（fix4+fix1，2026-12-02）：锁 token `ko-fr-sync-fix4-2026-12-02T1307Z`，13:06:55Z 启动、等锁 174×5s、13:21:31Z 取锁，内存 838 MB，13:25:26Z 读回验证后释放；`run.py`/`render.py`/`webpdf.py`/`textmd.py` 全 rc=0，TOTAL 150。源码核验：ko-fr `content12.py:178/:186` 与 core-ko 逐字一致、无需改源码；`content7.py:55` 干扰项两版一致未动。旧产物 SHA 与本 KIT 同步前 §3 一致、已作废（见 SYNC-LOG.md §2）。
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
