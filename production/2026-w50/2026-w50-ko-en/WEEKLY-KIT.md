# WEEKLY-KIT — 2026-W50 Korean English edition (VOL.7)

- slug：`2026-w50-ko-en`（fan-out 版；读者语英语）
- 刊期：2026-12-07（周一）至 2026-12-13（周日）；VOL.7
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：完成句子 48、单选 52、词汇配对 16、完形单选 13、造句 8、句型转换 4、判断 4、翻译 4、写作 1
- 状态：**fan-out 自查完成（构建与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push、不跑 lint --write；不提交任何东西）。**建完 ≠ 定稿**——各版 round1 独立校对另派。**2026-12-02 fix4b 同步完成**：core-ko fix4 + fix1 m1 已同步渲染，全量机械门禁 15/15 通过（见 `SYNC-LOG.md` 与 §5 末“SYNC fix4b”块）；仍待第 2 轮全量校对（含 P6 Note 行 3 行后的版式目检），未入仓、未发布。
- 核心版：`production/2026-w50/core-ko/`（round4 定稿，零问题；本版只改讲解层，韩语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹（实测）：印版 `Lucerna-VOL7.pdf` 68917679 字节，SHA-256 `fe3024fb411b9457e8427f6d620ddd5fafb3112473b31925a0834b1400d54da5`；网版 `Lucerna-VOL7-web.pdf` 3989708 字节，SHA-256 `4222d610ed91272f06fd4e192982f6f9b5dac17ecf8a3a2a4d728496016aaaea`；文本导出 `2026-w50-ko-zh-cn.text.md` 37879 字节，SHA-256 `48609dc1caa6c74a4cfa0401f12d118b9673d2503b0f8bd015e265b0e8d6c289`，515 项、1049 行

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- 讲解层全部英语；韩语正文 Noto Serif CJK KR；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "latin"`（W49 ko-en 先例；讲解层 Newsreader，韩语正文 Noto Serif CJK KR）
- 报头：`Lucerna　KOREAN WEEKLY VOL.7　Korean text　English explanations`；页码行：`Page {n} of {total}`；译注前缀：`Note — `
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

## §3 成品指纹（实测，2026-12-02 fix4b 同步渲染后；旧 04:16 渲染指纹见 SYNC-LOG §四，已作废）

- 印版 `Lucerna-VOL7-ko-en.pdf`：67486489 字节，SHA-256 `8624f3d81481474baff556e9f860a042bf6f135e28719bdfd8a51053dbbf43eb`
- 网版 `Lucerna-VOL7-ko-en-web.pdf`：3710015 字节（< 7 MB），SHA-256 `1e620921283c02d02396a4c18c6585db61019c0807d8db2a860c24ba206d7733`
- 文本导出 `2026-w50-ko-en.text.md`：41475 字节，SHA-256 `6fe8ab773a4ed4bb20fc5ca376a7e83ae26856bfe38849ef87789e0fd7cbfc77`；546 项、1129 行（含 Answers 附录 150/150，按页分组），标题 `# VOL.7 · Korean text · English explanations`
- 文字层：pdftotext 印版 50439 字节，网版 50439 字节，逐字节一致（print==web；另 -layout 102784 / 102784、-raw 49415 / 49415，三模式全一致）
- P8 答案最小字号：min=9.975pt（门槛 9.75pt；P8 全 775 spans 最小 9.975pt，答案区 329 spans 最小 9.975pt、中位 9.975pt）

## §4 构建与复现

- 构建代码：`production/2026-w50/2026-w50-ko-en/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL7-ko-en-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取
  - 渲染锁：共享 `render.lock.d`（token `ko-fanout-A-en-2026-12-02T04:09:13Z`，04:09:13Z 取锁，994 MB 可用，04:16:04Z 读回验证后释放）；渲染前查内存 ≥500 MB（brief 规则）
- 渲染日志：TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；by type {'fill-in': 48, 'multiple choice': 52, 'matching': 16, 'transformation': 4, 'sentence building': 8, 'true/false': 4, 'cloze': 13, 'translation': 4, 'writing': 1}；0 OVERFLOW
- **fix4b 同步渲染（2026-12-02 16:24–16:28 UTC，`wait-and-render3.sh`，锁 `ko-en-sync-fix4b-2026-12-02T1540Z`，取锁时可用内存 2145MB）**：run.py / dump_reg.py / render.py / webpdf.py / textmd.py / append_answers.py 全部 rc=0；TOTAL 150，0 OVERFLOW（P6-feature 终版 y=1092 < 1180）；产物 SHA 见 §3。中间 15:52 渲染（P6 仍带溢出）已被取代、作废；16:16 轮 dump_reg rc=120（磁盘配额瞬时满）后重试成功。详见 `SYNC-LOG.md` §四。

## §5 门禁（构建方全校，最终 SVG 与最终渲染成品）

- HOLD — freeze baseline：2026-12-01 22:19 曾 8/8；接续独立重跑（`scratch-ko-fanout-A/freeze-c.log`，2026-12-02）为 6/8——p1–p4/p7/p8 byte-identical，p5/p6 仅题号串不同：core 出厂 SVG 的 P5/P6 题号于 2026-12-01 22:23–22:24 被改写为重起编号（P5 1–18、P6 19–36），核心源码未动、源码重跑仍为连续编号（P5 65–82、P6 83–100）；核心印版 PDF（11-30 21:08）与本版均为连续编号。属核心侧残留（本版源码与成品均与核心 PDF 一致），待协调员定夺，本版不改源码。freeze diff 的 p5/p6 ±18 串即此同一题号差，不含内容差。
- PASS — freeze diff：CJK +6（P7 월/일 ×1：英语诊所注引用定稿例句「12월 11일」；P8 청/어 ×2：英语注引用定稿片名《청어》——均为讲解层内引用韩语原文，非新增韩语正文，裁定接受；Latin +432 为整层英语讲解，按构造预期）
- PASS — p8 extract 150/150；compare CLEAN（missing=[] extra=0 keydiff=[137, 138, 139]，翻译题豁免，W49 ko-en 先例）
- PASS — occlusion 0 flags（selftest OK，6 类全触发，干净对照静默）
- PASS — boxtitle 0 DEFECT（95 titles，1062 body lines，0 OBSERVE，0 marginal；修复：P1 'Friday numbers'、P2 'Ski resort calendar'、P2 'Best kimjang days'，实测墨宽 380.7/394.3/364.0，含义不变）
- PASS — spill 0 SPILL（53 boxes，398 candidates）
- PASS — sweep（右缘）0 flags（三处 match instr 一律 'Match words to notes'，右缘 1830.0）
- PASS — check_core rc=0（gloss 0 失败；P7 短语 8/8 原文；日期全验）
- PASS — check_gloss 11 fails，全部为核心 15 项已裁定假阳性同类：同一 3 个韩语串（'다음 주'、'방청 신청'、'사회를 보다'）仅因英文译注后缀不同而在集合比对中显为“新增”；三串均已实测在 en SVG 文本中连续出现（P3/P7、P5、P5），属 instruction-line / 词典形-屈折形 / 换行切分类假阳性
- PASS — print PDF 存在（67486489 B，fix4b 同步后实测）；web PDF 存在 <7MB（3710015 B）；web 文字层非空（50439 B）；print/web 文本逐字节一致（三模式，见 §3）
- PASS — P8 min font 9.975pt ≥ 9.75pt
- PASS — text.md 导出 rc=0；546 项、1111 行 + Answers 附录 150/150（接续补，`append_answers.py`，registry 150 项 fresh；补后 1129 行）；韩语投影核查：核心韩语内容 0 缺失（999 个韩语连续串仅 1 缺：`금요일과`，只出自核心参考导出首行中文刊题，非正文），答案形行 0 条；与核心 515 项差 +31，全部来自讲解层分块差异（目录等级徽章、图注分行等），非内容缺失
- PASS — 目检 8/8（2026-12-02，最终渲染 04:14–04:16 UTC 的 cards/）：逐页读完，无溢出、重叠、压页脚、豆腐块
  - P1：刊头、头条、Friday numbers 框、Practice now、照片+图注、News in brief、Lightning quiz——干净
  - P2：Ski resort calendar / Best kimjang days 框题入框、Match words to notes、城市卡、练习——干净
  - P3：Culture calendar 框、照片、练习——干净
  - P4：最终轮赛程表、K League calendar 框、照片、练习——干净
  - P5：Youth numbers 框、AAA/回归、练习——干净
  - P6：Dates after the CSAT 框、气温表、练习——干净
  - P7：Q102 三选项「A. 12월 11일부터 열려요 · B. 12월 11일까지 열려요 · C. 12월 9일에 열려요」完整三行；诊所注「을/은」正确；金句 8 条原文；读者园地 + 下期预告——干净
  - P8：答案 1–150 齐全，末行远在页脚之上；范文 + 滑雪照片——干净

- P8 翻译题（Q137–139）：键为中文范文答案，本版改为英语范文译文（translation-exempt，`p8.py compare` keydiff ⊆ {137, 138, 139}）；Q140 键为韩语句子（不变）
- 构建记录：本版构建码 2026-11-30 23:57 齐；2026-12-02 01:51–01:53 框题与 instr 修复后全量重建（run-en3.log TOTAL 150、0 溢出）；渲染 04:09–04:16 UTC。门禁日志在 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-A/`（`freeze-en.log`、`diff-en3.log`、`p8-en.log`、`occl-en2.log`、`boxtitle-en2.log`、`spill-en2.log`、`sweep-ko2.log`、`render-one-en-driver.log`、`render-en.log`、`webpdf-en.log`、`textmd-en.log`、`p8fontsize-en.log`、`check-core-en.log`、`check-gloss-en.log`）。接续独立重跑（2026-12-02，`-c.log` 后缀）：`freeze-c.log`、`diff-en-c.log`、`p8-en-c.log`、`occl-en-c.log`、`boxtitle-en-c.log`、`spill-en-c.log`、`sweep-ko-c.log`、`p8fontsize-en-c.log`、`check-core-en-c.log`、`check-gloss-en-c.log`、`dump-reg-en-c.log`、`proj-en-c2.log`、`append-en-c.log`——结论与首轮一致，另见 freeze baseline HOLD（核心侧 p5/p6 题号残留）与 Answers 附录补记。

### SYNC fix4b（2026-12-02，详见本版 `SYNC-LOG.md`；门禁日志 `hidden_files/w50/scratch-ko-en-sync-fix4b/gates-sync.log`，18:40–18:43 UTC 全量重跑，`ALL GATES SYNC DONE 2026-12-02T18:43:54Z`）

- 同步内容：core-ko fix4 两项（P2 正文滑雪开业日期重写 `content12.py:178`：엘리시안강촌 11월 28日已开业、웰리힐리 12월 5日→4日；P2 日历框 `content12.py:186`：`11월 28일 — 엘리시안강촌 개장`）+ fix1 m1（P6 Note `확률 = chance → probability`，`content56.py:148`）+ 纯版式补偿（`content56.py:150` w 374→400，文字未动；P6-feature 终版 y=1092 < 1180，0 溢出）。全版 `.text.md` 只变 3 行；150 题题干/答案键/题号未动。
- PASS — freeze baseline 8/8（本版源码自重建 vs shipped SVG；p6 新哈希 `e4cd756b…`）；§5 旧 HOLD（核心侧 p5/p6 题号残留）不适用于本次自重建对照。
- PASS — freeze diff 仅 P2 + P6（P2 CJK 新增 `와` ×1；P6 仅 probability gloss 行重排）；其余 6 页零差分。
- PASS — p8 extract 150/150；compare CLEAN（missing []、extra []、keydiff []）；self-compare CLEAN。
- PASS — keycheck：registry 150、P8 150 键、编号 1–150 连续；11 处 note 差异裁定为 P8 折行截断的检查器拼行局限（键全对）+ 150 题开放题占位串 vs `✓` 的既有表示差异，接受（详见 SYNC-LOG §七）。
- PASS — occlusion 0 flags；boxtitle 0 DEFECT（95 titles、1062 body lines）；spill 0 SPILL（53 boxes、397 candidates）。
- PASS — check_core rc=0（gloss 0 失败、P7 短语 8/8 原文、orphan 0）；check_gloss 11 fails 为 §5 已裁定假阳性同集，接受。
- PASS — f5（1246 visual lines、190 MC options、split 0）；f8 PASS（51 call-site strings、0 missing）；P8 min font 9.975pt；sweep 0 flags。
- PASS — pdftotext 三模式 print==web（default 50439、-layout 102784、-raw 49415，`cmp` 全 RC=0）。
- 产物 SHA/尺寸以 §3 为准（印版 67486489 B `8624f3d8…`、网版 3710015 B `1e620921…`、text.md 41475 B `6fe8ab77…`）。

## §6 顺延与说明（沿用核心 KIT TO-FILL，不编造）

- 读者来信：截稿前未收到真实来信与 8 版优秀作文，P7 刊编辑部示例信 + 顺延披露（Note — 说明），承诺顺延至 VOL.8
- 高考答案 12-01 17:00 确定、K 联赛决赛 12-05–06 赛果：见核心 KIT TO-FILL，印版按交稿日如实写为预定（예정），不写赛果
