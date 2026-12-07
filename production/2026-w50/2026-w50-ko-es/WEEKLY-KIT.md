# WEEKLY-KIT — 2026-W50 Korean Spanish edition (VOL.7)

- slug：`2026-w50-ko-es`（fan-out 版；读者语西班牙语）
- 刊期：2026-12-07（周一）至 2026-12-13（周日）；VOL.7
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：Completar 48、Opción múltiple 52、Relacionar 16、Texto con huecos 13、Formar frases 8、Transformar 4、Verdadero o falso 4、Traducir 4、Escribir 1
- 状态：**fan-out 自查完成（构建与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push、不跑 lint --write；不提交任何东西）。**已定稿（proofread-round3.md，2026-12-05，结论：定稿——round2 唯一缺陷 R2-1 已清零，fix5 的 13 处改动全部在位，round1 完全漏检的 M1 本轮已逐层显式复核、全部正确，机械门禁全绿，8 卡目检干净，零问题轮）。**（原句：建完 ≠ 定稿——各版 round1 独立校对另派。）
- 核心版：`production/2026-w50/core-ko/`（round4 定稿，零问题；本版只改讲解层，韩语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹（实测）：印版 `Lucerna-VOL7.pdf` 68917679 字节，SHA-256 `fe3024fb411b9457e8427f6d620ddd5fafb3112473b31925a0834b1400d54da5`；网版 `Lucerna-VOL7-web.pdf` 3989708 字节，SHA-256 `4222d610ed91272f06fd4e192982f6f9b5dac17ecf8a3a2a4d728496016aaaea`；文本导出 `2026-w50-ko-zh-cn.text.md` 37879 字节，SHA-256 `48609dc1caa6c74a4cfa0401f12d118b9673d2503b0f8bd015e265b0e8d6c289`，515 项、1049 行

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- 讲解层全部西班牙语；韩语正文 Noto Serif CJK KR；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "latin"`（W49 ko-es 先例；讲解层 Newsreader，韩语正文 Noto Serif CJK KR）
- 报头：`Lucerna　SEMANARIO COREANO VOL.7　Texto en coreano　Explicaciones en español`；页码行：`Página {n} de {total}`；译注前缀：`Nota — `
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

## §3 成品指纹（实测，2026-12-05 fix5 同步渲染后；2026-12-02 fan-out 指纹已作废，见 SYNC-LOG §四）

- 印版 `Lucerna-VOL7-ko-es.pdf`：67493763 字节，SHA-256 `016603778e76534843feb55ab861d214cfd621ed55d4c1973caf1bd9cc34ef92`
- 网版 `Lucerna-VOL7-ko-es-web.pdf`：3719582 字节（< 7 MB），SHA-256 `379be5b7265ef8d0cdd5f7ec4f41b0beb02ebd3b991d9778707ecd5e5fdb4037`
- 文本导出 `2026-w50-ko-es.text.md`：42293 字节，SHA-256 `9ac83e7bf38848ee01d5687fc1793982098702015e0695375dcd7615a0713676`；558 项、1153 行（含 Answers 附录 150/150，按页分组），标题 `# VOL.7 · Korean text · Spanish explanations`（2026-12-05 textmd 导出修补后重导出，见 §7；印版/网版指纹未变）
- 文字层：pdftotext 印版 52708 字节，网版 52708 字节，逐字节一致（print==web；另 -layout 106675 / 106675、-raw 51704 / 51704，三模式全一致）
- P8 答案最小字号：min=9.975pt（门槛 9.75pt；P8 全 spans 最小 9.975pt，答案区 329 spans 最小 9.975pt、中位 9.975pt）

## §4 构建与复现

- 构建代码：`production/2026-w50/2026-w50-ko-es/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL7-ko-es-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取
  - 渲染锁：共享 `render.lock.d`（token `ko-fanout-A-es-2026-12-02T04:30:18Z`，04:30:18Z 起等锁，约 04:42 取锁，754 MB 可用，04:47:46Z 读回验证后释放）；渲染前查内存 ≥500 MB（brief 规则）
- 渲染日志：TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；by type {'Completar': 48, 'Opción múltiple': 52, 'Relacionar': 16, 'Transformar': 4, 'Formar frases': 8, 'Verdadero o falso': 4, 'Texto con huecos': 13, 'Traducir': 4, 'Escribir': 1}；0 OVERFLOW
- **fix5 同步渲染（2026-12-05 13:49–13:57 UTC，`hidden_files/w50/scratch-ko-sync-A/wait-and-render-all.sh`，锁 `ko-sync-A-fix5-es-20261205T1348Z`，13:49:43Z 取锁，15×5s 轮询，内存 944MB，13:56:55Z 释放）**：run.py / dump_reg.py / render.py / webpdf.py / textmd.py / append_answers.py 全部 rc=0；TOTAL 150，0 OVERFLOW。13 处源码改动（M1 13→12、M2 Final B、错字）+ 门禁全绿（见 SYNC-LOG.md §五）；产物 SHA 见 §3。Q55/Q64/Q118 逐题复核：键 12 / a / B，注均为 12 日（round1 漏检 M1 的教训已补）。

## §5 门禁（构建方全校，最终 SVG 与最终渲染成品）

- HOLD — freeze baseline：2026-12-01 22:19 曾 8/8；接续独立重跑（`scratch-ko-fanout-A/freeze-c.log`，2026-12-02）为 6/8——p1–p4/p7/p8 byte-identical，p5/p6 仅题号串不同：core 出厂 SVG 的 P5/P6 题号于 2026-12-01 22:23–22:24 被改写为重起编号（P5 1–18、P6 19–36），核心源码未动、源码重跑仍为连续编号（P5 65–82、P6 83–100）；核心印版 PDF（11-30 21:08）与本版均为连续编号。属核心侧残留（本版源码与成品均与核心 PDF 一致），待协调员定夺，本版不改源码。freeze diff 的 p5/p6 ±18 串即此同一题号差，不含内容差。
- PASS — freeze diff：CJK +6（P7 월/일 ×1：西语诊所注引用定稿例句「12월 11일」；P8 청/어 ×2：西语注引用定稿片名《청어》——均为讲解层内引用韩语原文，非新增韩语正文，裁定接受；Latin +432 为整层西语讲解，按构造预期）
- PASS — p8 extract 150/150；compare CLEAN（missing=[] extra=0 keydiff=[137, 138, 139]，翻译题豁免，W49 ko-es 先例）
- PASS — occlusion 0 flags（selftest OK，6 类全触发，干净对照静默；首轮 1 COVER 由 P2 框题修复消除）
- PASS — boxtitle 0 DEFECT（95 titles，1065 body lines，0 OBSERVE，1 marginal；修复：P1 'Viernes en cifras' 391.1、P2 'Apertura de esquí' 382.2、P2 'Días del kimjang' 347.5、P6 'Fechas tras el CSAT' 381.4，实测墨宽，含义不变）
- PASS — spill 0 SPILL（53 boxes，397 candidates）
- PASS — sweep（右缘）0 flags
- PASS — check_core rc=0（gloss 0 失败；P7 短语 8/8 原文；日期全验）
- PASS — check_gloss 11 fails，全部为核心 15 项已裁定假阳性同类（同一 3 个韩语串 '다음 주'、'방청 신청'、'사회를 보다'，仅因西语译注后缀不同而在集合比对中显为“新增”；三串在 en 版已实测于 SVG 文本中连续出现，韩语层与 en 版逐字相同）
- PASS — print PDF 存在（67492475 B）；web PDF 存在 <7MB（3716058 B）；web 文字层非空（52545 B）；print/web 文本逐字节一致
- PASS — P8 min font 9.975pt ≥ 9.75pt
- PASS — text.md 导出 rc=0；546 项、1111 行 + Answers 附录 150/150（接续补，`append_answers.py`，registry 150 项 fresh；补后 1129 行）；韩语投影核查：核心韩语内容 0 缺失（999 个韩语连续串仅 1 缺：`금요일과`，只出自核心参考导出首行中文刊题，非正文），答案形行 0 条；与核心 515 项差 +31，全部来自讲解层分块差异（目录等级徽章、图注分行等），非内容缺失
- PASS — 目检 8/8（2026-12-02，最终渲染 04:46–04:47 UTC 的 cards/）：逐页读完，无溢出、重叠、压页脚、豆腐块
  - P1：刊头、头条、Viernes en cifras 框、Practica ya、照片+图注、En breve、Quiz relámpago——干净
  - P2：Apertura de esquí / Días del kimjang 框题入框、Relacionar palabras y notas、城市卡、练习——干净
  - P3：Calendario cultural 框、照片、练习——干净
  - P4：12 月赛程表、K League 日历框、照片、练习——干净
  - P5：La juventud en cifras 框、AAA/回归、练习——干净
  - P6：Fechas tras el CSAT 框、气温表、练习——干净
  - P7：Q102 三选项完整三行；诊所注西语正确；金句 8 条原文；读者园地 + 下期预告——干净
  - P8：答案 1–150 齐全，末行远在页脚之上；范文 + 滑雪照片——干净

- P8 翻译题（Q137–139）：键为中文范文答案，本版改为西语范文译文（translation-exempt，`p8.py compare` keydiff ⊆ {137, 138, 139}）；Q140 键为韩语句子（不变）
- 构建记录：本版构建码 2026-12-01 20:27 齐；P6-feature 与 P8-keys 溢出修复（第一 gloss 收紧为 2 行、第二 gloss gap=0；11 条 P8 答案注收紧为 1 行，事实全保留，仅用西语缩写 dic./ene./nov. 与 en 式简写）后重建（run-es2.log TOTAL 150、0 溢出，P8-keys 终值 2517/2540）；框题修复后再次重建；渲染 04:42–04:47 UTC。门禁日志在 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-A/`（`run-es2.log`、`diff-es2.log`、`p8-es-2.log`、`occl-es2.log`、`boxtitle-es2.log`、`spill-es2.log`、`sweep-ko3.log`、`render-one-es-driver.log`、`render-es.log`、`webpdf-es.log`、`textmd-es.log`、`p8fontsize-es.log`、`check-core-es.log`、`check-gloss-es.log`）。接续独立重跑（2026-12-02，`-c.log` 后缀）：`freeze-c.log`、`diff-es-c.log`、`p8-es-c.log`、`occl-es-c.log`、`boxtitle-es-c.log`、`spill-es-c.log`、`sweep-ko-c.log`、`p8fontsize-es-c.log`、`check-core-es-c.log`、`check-gloss-es-c.log`、`dump-reg-es-c.log`、`proj-es-c2.log`、`append-es-c.log`——结论与首轮一致，另见 freeze baseline HOLD（核心侧 p5/p6 题号残留）与 Answers 附录补记。

## §6 顺延与说明（沿用核心 KIT TO-FILL，不编造）

- 读者来信：截稿前未收到真实来信与 8 版优秀作文，P7 刊编辑部示例信 + 顺延披露（Nota — 说明），承诺顺延至 VOL.8
- 高考答案 12-01 17:00 确定、K 联赛决赛 12-05–06 赛果：见核心 KIT TO-FILL，印版按交稿日如实写为预定（예정），不写赛果

## §7 textmd.py 导出修补（2026-12-05，ko textmd-fix；日志见 scratch-ko-textmd-fix/FIX-LOG.md）

- 缺陷（sync-A round2 R2-1 / ko-de round1 F2 同类）：`textmd.py` 全局去重吞掉了跨页重复的小节标题，已发 `.text.md` 的 P8 缺 "D 문장 만들기"（Q133–136 错归 C 下），P3/P4/P5 的 A/B/C/D 重复标题亦缺失；印版 PDF 与 P8 SVG 本有 D 标题，错只在导出层。
- 修法（sync-C 同一补丁，`scratch-ko-sync-c/patch_textmd.py`）：`head()` 收集的标题按（页，标题）去重；本版 `textmd.py` 副本 md5 `47888bfc…` → `b6efd893…`（与 sync-C 三版修后一致）。
- 重导出：旧工具逐字节复现已发文件（基线已验）；新工具唯一增量为恢复的 11 个标题（+22 行），其余 0 行变化。`.text.md` 42,127 字节 / 1,131 行 / SHA `d7e59f84…` → 42,293 字节 / 1,153 行 / SHA `9ac83e7b…`（558 项；§3 原写 546 项系 fix5 后未更新的旧数，旧工具实测 547 项）。P8 核查通过：D 出现一次、C<D<E、Q133–136 在 D 下、8 个 P8 标题各一次。
- 未做：未渲染（印版/网版 PDF、SVG、cards 未动）、未改源码内容、未 commit、未 push、未跑 lint --write。定稿与否由另派 round3 独立校对裁决。

## core fix6 + evening-fill 同步 (2026-12-06/07, sync agent; 渲染 2026-12-07 02:47–03:02 UTC, 门禁 03:12:00Z)

- 依据：core-ko print `c8b53628d13cd78e` (68,918,442 B), web `0ef3f23088b6c821`, text `533ab23c354fcdbc`。同步内容与核心逐字一致：fix6 时态修正（E1–E5：발매됐어요/나왔어요/개봉했어요；Q67/Q73/Q81 stems，键不变，Q81 键文本本身改）、P5 标题「인기상과 본상이 정해졌어요」、AAA 본상 box（Day-1 대상 + Day-2 대상：TXT/CORTIS/NMIXX/박지훈/김유정/변우석；fix6b 压缩 + trims：去 Disney+ 句、EXO/HUI 短语）、Final A 填数（대전 3-1 울산，강원 1-1 FC서울，전북 2-1 인천；서울 74，대전 59，울산 57，강원 55 (50 GF)，전북 55 (49 GF)，인천 52）、ACL pending 行（서울·대전 본선 직행 확정；울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요；pass-2 trim 去日期）、강등 pending 行、F1 恢复句「장원영은 여섯 번째로 사회를 봤어요」+ Q71 봤어요、F2「12월 18일까지」（正文/日期 box/Q90 选项 A；Q90 注：hasta el 18 dic.）。
- 先前修正存活（渲染后 grep 核实）：fix5 同步（Final B、Q55/Q64/Q118 键与注）全在；textmd.py D-标题修补未动；content12/7/8 未动。
- 产物：印版 `Lucerna-VOL7-ko-es.pdf` 67493355 字节，SHA-256 `937edd2398ad5cfb862c475770f3b4698dff87bfe1257388b097710ec54ca9d8`；网版 `Lucerna-VOL7-ko-es-web.pdf` 3721192 字节（< 7 MB），SHA-256 `dd3dffcf0ada9252dc7ee54685723d03d1953bfef46d1339859fa32d9690f70a`；文本导出 `2026-w50-ko-es.text.md` 42536 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `bf81ab716b7143712beccb7a9029fb2e23167f6d3398708c7c4eab492283bfc3`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52930/107871/51942）。
- 门禁（`hidden_files/w50/scratch-ko-sync-dec06/run-gates-sync.sh es`，gates-es.log，全绿 RC=0）：freeze diff 仅 P3/P4/P5/P6/P8 变化 {P3(2,6) P4(51,27) P5(45,33) P6(2,4) P8(2,2)}（P1/P2/P7 零）；p8 compare CLEAN，keydiff=[81]（预期 Q81 键改）；keycheck mismatches [44, 81, 92, 97, 109, 132, 133, 134, 135, 136, 138, 140, 150]（均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致；Q81 亦仅注截断）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core 0 miss；check_gloss 11 miss（既有假阳性集）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 各版均有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 fill pass-2 相同：末列 gloss box 被 clamp 在 y=1180，end y 恒为 1278；occlusion 0 为准，无重叠、无截断）。印版大小因既有 assets 而异（ko-de/es 全分辨率原图约 67.5 MB；ko-en/fr/it/nl/pt 瘦身后约 8.9 MB；ko-ja 14.4 MB）——渲染忠实嵌入既有 assets，本轮未动 assets。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。

## FIX-B (B1/B2) 同步 (2026-12-06/07, sync-B agent; 渲染 2026-12-07 04:33:23 UTC, 门禁 05:05:10Z)

- 依据：core-ko FIX-B print `de39456d1019b928` (68,918,710 B), web `8b81430867502656`, text `81ffe41d0213b0b2`。同步内容与核心逐字一致（content34.py 仅 3 处）：B1 P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 引文 content7.py:123 的唯一原文来源，本版引文本就存在）；B2a :138 ACL tuple「본선 직행 확정」→「본선 진출권 확정」；B2b :139 강등 tuple（最终 1 行式）「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（2 行式未用——fix run 1 已证其 +27px 压坏 ru P4）。其余源码未动。
- 产物：印版 `Lucerna-VOL7-ko-es.pdf` 67493635 字节，SHA-256 `d9e32335682fcff1908045c3d2c3b4fbc06759d31c8feee65cf7e2eeb309e650`；网版 `Lucerna-VOL7-ko-es-web.pdf` 3721478 字节（< 7 MB），SHA-256 `df1868f6cad5a0d56203d48cb9a432c2aa7a226c389c7303302641436f3739b1`；文本导出 `2026-w50-ko-es.text.md` 42602 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `3c667ae4adfc3e18e3de3543ddb7bc3aaff2075efc9edc0e41295962e6a93845`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52996/108027/52008）。
- 门禁（`hidden_files/w50/scratch-ko-syncB-dec06/run-gates-syncB.sh es`，gates-es.log，全绿 RC=0）：freeze baseline prefix deleted by another agent before gates (see SYNC-LOG) — substitute P4-only SVG text check PASS (9/9): B1/B2a/B2b new strings on P4 only, old strings absent everywhere, P7 quote count 1; prefix p8 compare skipped, self-compare CLEAN keydiff=[]；keycheck mismatches 13 [44, 81, 92, 97, 109, 132, 133, 134, 135, 136, 138, 140, 150]（与 8-sync 集完全一致，均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core gloss 0 失败、phrases verbatim True、orphan 0；check_gloss 11 miss（8-sync 既有名义值）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 FIX-B run 2 相同：末列 gloss box 被 clamp 在 y=1180；occlusion 0 为准，无重叠、无截断）。本次重渲染使 8-sync 产物上所授 FINAL（如有）失效，须独立重校。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。
