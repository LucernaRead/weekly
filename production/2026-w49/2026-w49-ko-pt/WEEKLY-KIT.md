# WEEKLY-KIT — 2026-W49 Korean Portuguese edition (VOL.6)

- slug：`2026-w49-ko-pt`（fan-out 版；读者语葡萄牙语）
- 刊期：2026-11-30（周一）至 2026-12-06（周日）；VOL.6
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：完成句子 48、单选 52、词汇配对 16、完形单选 13、造句 8、句型转换 4、判断 4、翻译 4、写作 1
- 状态：**fan-out 自查定稿（渲染与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push；不提交任何东西）
- 核心版：`production/2026-w49/core-ko/`（已定稿，四轮独立校对通过；本版只改讲解层，韩语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹（实测）：印版 `Lucerna-VOL6.pdf` 75123566 字节，SHA-256 `ad721fa7001ef54429898b95f9f67e210d1c134661e618f3ab0b5d614300b47e`；网版 `Lucerna-VOL6-web.pdf` 3934779 字节，SHA-256 `d9df8e2b69bf8c2541e9e7e3124af8b03834e4d63ff823d364e36313218e817e`；文本导出 `2026-w49-ko-zh-cn.text.md` 36840 字节，SHA-256 `4e19ba707d9b6b2a945a67b89549dd254d36cb2c8458ec6610309c7f832b195f`

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- 讲解层全部葡萄牙语；韩语正文 Noto Serif CJK KR；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "latin"`（W48 ko-pt 先例；讲解层 Newsreader/相应读者语字体，韩语正文 Noto Serif CJK KR）
- 报头：`Lucerna　SEMANÁRIO COREANO VOL.6　Texto em coreano　Explicações em português`；页码行：`Página {n} de {total}`；译注前缀：`Nota — `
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

- 印版 `Lucerna-VOL6-ko-pt.pdf`：73693882 字节，SHA-256 `7d32128ae8cd09d652f31c1640760903990384181e01517172d0e65ce0c71109`
- 网版 `Lucerna-VOL6-ko-pt-web.pdf`：3653856 字节（< 7 MB），SHA-256 `f7cfa6c995d23f24a19fd6de639fc0501119de0e3eb1d3d74ddbdcaf0a01c79c`
- 文本导出 `2026-w49-ko-pt.text.md`：37421 字节，SHA-256 `7a92b07ac17958f89952d29c722539f0dcf6d0e3b5d0c0d9613d73d9abe6789f`；468 条，标题 `VOL.6 · Korean text · Portuguese explanations`
- 文字层：pdftotext 印版 53896 字节，网版 53896 字节（print/web 词多重集一致，见 §5）
- P8 答案最小字号：min=9.98pt（门槛 9.75pt）

## §4 构建与复现

- 构建代码：`production/2026-w49/2026-w49-ko-pt/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL6-ko-pt-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取
  - 翻译映射：`scratch-ko-fanout/map-pt.json`（W48 复用 85 条 + 本周新译 137 条；韩语正文、题干、答案、金句、范文与核心逐字一致，只重写讲解层）
  - 渲染锁：共享 `render.lock.d`（见渲染日志 `scratch-ko-fanout/render-pt.log`）；渲染前查内存 ≥1500MB（brief 规则）；锁获取 + 渲染 + 释放同一前台会话，释放时只删自己的 owner.txt
- 渲染日志：TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；by type {'Completar': 48, 'Escolha múltipla': 52, 'Ligar': 16, 'Transformar': 4, 'Formar frases': 8, 'Verdadeiro ou falso': 4, 'Texto com lacunas': 13, 'Traduzir': 4, 'Escrever': 1}

## §5 门禁（构建方全校）

- PASS — check_core rc=0 (rc=0)
- PASS — gloss fails 0 (gloss fails: 0)
- PASS — phrases all verbatim (verbatim: True)
- PASS — orphan issues 0 (orphan issues: 0)
- PASS — check_gloss rc=0 (rc=0)
- PASS — check_gloss fails == core (10 adjudicated false positives) (ed=10 core=10 identical=True)
- PASS — p8 extract rc=0 (rc=0)
- PASS — p8 150/150 (noted=150)
- PASS — p8 compare CLEAN (status: CLEAN keydiff=[137, 138, 139])
- PASS — keydiff only 137-139 (keydiff=[137, 138, 139])
- PASS — occlusion rc=0 (rc=0)
- PASS — occlusion 0 flags (svg: 0 flags)
- PASS — boxtitle 0 DEFECT (0 DEFECT)
- PASS — freeze rc=0 (rc=0)
- PASS — freeze direct sha256 8/8 (core integrity: shipped core SVGs unchanged by the run (8 files re-hashed))
- PASS — frozen Korean text (Hangul words per page == core) (p7: ed-only=[('월',1),('일',1)] ADJUDICATED (clinic note quotes corrected 「12월 5일」);)
- PASS — print PDF exists (73693882 B)
- PASS — web PDF exists <7MB (3653856 B)
- PASS — web text layer non-empty (53896 B)
- PASS — print/web text multiset equal (print 7253 words, web 7253 words)
- PASS — P8 min font >=9.75pt (min=9.98pt)
- PASS — 150 keys identical to core (diffs=['137', '138', '139'] translation-exempt=['137', '138', '139'] bad=[] n_ed=150)
- PASS — text.md export rc=0 (rc=0 )
- PASS — text.md exists (37421 B)
- PASS — text.md item count == core 468 (items=468 (core 468))
- PASS — text.md title (# VOL.6 · Korean text · Portuguese explanations)
- PASS — paper #fbfaf6 ()
- PASS — no gold #f7f1e2 ()
- PASS — VOL.6 in footer, no VOL.5 ()
- PASS — residual scan: zero CJK in <text> (0 hits)
- PASS — residual scan: no other-language fresh value (0 hits)
- PASS — render log TOTAL 150 (TOTAL=150)
- PASS — render log by level A2 51 / B1 72 / B2 27 (by level={'A2': 51, 'B1': 72, 'B2': 27})

- P8 E 翻译题（Q137–139）：键为中文范文答案，本版改为葡萄牙语范文译文（translation-exempt，`p8.py compare` keydiff ⊆ {137, 138, 139}）；Q140 键为韩语句子（不变），题干改为葡萄牙语句子
- 译注 override：W48 复用的 `全部`（`All`/`Alle`/… 单词）会被 `textmd.is_prose` 滤掉，导致 `.text.md` 少 1 条（W48 ko-en 即 464 vs 核心 467）；本版改用 `Todos os níveis`（见 `build_map.py` OVERRIDES），`.text.md` 468 条与核心一致
- 目检：ko-pt visual check (2026-11-24, render 02:06 UTC, print PDF 7d32128a).
All 8 pages opened and read; no overflow, overlap, footer intrusion or tofu.
- P1 표지: masthead, lead headline + Portuguese subline, Em números box, Pratica já, photo + caption, Em resumo, Quiz relâmpago — clean.
- P2 생활: Calendário do kimjang city cards, Descontos kimjang box (title fits), Lista de compras box, E tu? box, exercises — clean.
- P3 문화: box title '12월 문화 달력 Calendário cultural' fits inside the cream box; photo, exercises — clean.
- P4 스포츠: fixture table (38.ª jornada), K리그 달력 box, photo, exercises — clean.
- P5 청년: box title shortened to '12월 청년 숫자 Jovens em números', fits; exercises — clean.
- P6 깊이 읽기: box title '수능 뒤의 날짜 Datas após o CSAT' fits; chart table, right-rail boxes, exercises — clean.
- P7 말 공부: quote #1 gloss now 'O melhor dia para o kimjang em Seul é 30 de novembro.'; O canto dos leitores box compact and complete (disclosure + VOL.7 promise inside the box); teaser 'Na próxima semana (VOL.7)' fully inside the page above the footer; error clinic 'Deixa um espaço: 「12월 5일」.' — clean. B1 108 option C ends just above the photo, no overlap.
- P8 시험과 답: keys wrap correctly (key 49 two lines incl. Estádio da Copa do Mundo de Daejeon; key 89 HanNeungGeom; key 92 2027 sentence wraps to 2 lines; key 95 ondas de frio; key 97 warm-winter 2nd clause); keys end well above the footer; model essay + photo — clean.

## §6 顺延与说明（沿用核心 KIT TO-FILL，不编造）

- 读者来信：截稿前未收到真实来信与 8 版优秀作文，P7 刊编辑部示例信 + 顺延披露（Nota —说明），承诺顺延至 VOL.7
- 高考答案 12-01 17:00 确定、K 联赛决赛 12-05–06 赛果：见核心 KIT TO-FILL，印版按交稿日如实写为预定（예정），不写赛果
