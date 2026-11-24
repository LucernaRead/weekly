# WEEKLY-KIT — 2026-W49 Korean Japanese edition (VOL.6)

- slug：`2026-w49-ko-ja`（fan-out 版；读者语日语）
- 刊期：2026-11-30（周一）至 2026-12-06（周日）；VOL.6
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：完成句子 48、单选 52、词汇配对 16、完形单选 13、造句 8、句型转换 4、判断 4、翻译 4、写作 1
- 状态：**fan-out 自查定稿（渲染与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push；不提交任何东西）
- 核心版：`production/2026-w49/core-ko/`（已定稿，四轮独立校对通过；本版只改讲解层，韩语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹（实测）：印版 `Lucerna-VOL6.pdf` 75123566 字节，SHA-256 `ad721fa7001ef54429898b95f9f67e210d1c134661e618f3ab0b5d614300b47e`；网版 `Lucerna-VOL6-web.pdf` 3934779 字节，SHA-256 `d9df8e2b69bf8c2541e9e7e3124af8b03834e4d63ff823d364e36313218e817e`；文本导出 `2026-w49-ko-zh-cn.text.md` 36840 字节，SHA-256 `4e19ba707d9b6b2a945a67b89549dd254d36cb2c8458ec6610309c7f832b195f`

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- 讲解层全部日语；全版 CJK（韩语正文 + 日语讲解层）用 Noto Serif/Sans CJK JP（SOP §1.1 按字形选；JP 字体含 Hangul，韩语正文无 tofu）；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "cjk"`；CJK 变体 JP：`svglib.py` 用 `_jp_index` + 家族名 `"Noto Serif/Sans CJK JP"`（2026-11-24 修正：协调员 pdffonts 实测，原 KR 路由印版 TC=0/KR=31/SC=0——与 ko-zh-tw 同一根因，核心复制未按读者语重路由；修正后印版/网版均为 JP=31、KR=0、SC=0）
- 报头：`Lucerna　韓国語週刊 VOL.6　本文は韓国語　解説は日本語`；页码行：`{n} ページ（全 {total} ページ）`；译注前缀：`解説 — `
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

- 印版 `Lucerna-VOL6-ko-ja.pdf`：80221246 字节，SHA-256 `125530f9c4db9dee51816e88c078100937d6032fc732f9e005fa98af88f60df5`
- 网版 `Lucerna-VOL6-ko-ja-web.pdf`：4092115 字节（< 7 MB），SHA-256 `72f2fc9f6799d6e44d736eec4b8c883c4663416d36f9069978371cc67dff721d`
- 文本导出 `2026-w49-ko-ja.text.md`：37681 字节，SHA-256 `d6cc8d8d569df56743c05f0cd4f3c056c6a895d45034357ccd24558118b59d86`；468 条，标题 `VOL.6 · Korean text · Japanese explanations`
- 文字层：pdftotext 印版 54968 字节，网版 54968 字节（print/web 词多重集一致，见 §5）
- 字体（pdffonts 实测，修正后）：印版 JP=31、KR=0、SC=0；网版 JP=31、KR=0、SC=0；印版文字层简体独有字 0 个；Hangul 10067 字
- P8 答案最小字号：min=9.98pt（门槛 9.75pt）

## §4 构建与复现

- 构建代码：`production/2026-w49/2026-w49-ko-ja/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL6-ko-ja-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取
  - 翻译映射：`scratch-ko-fanout/map-ja.json`（W48 复用 84 条 + 本周新译 138 条；韩语正文、题干、答案、金句、范文与核心逐字一致，只重写讲解层）
  - 渲染锁：共享 `render.lock.d`（见渲染日志 `scratch-ko-fanout/render-ja.log`）；渲染前查内存 ≥1500MB（brief 规则）；锁获取 + 渲染 + 释放同一前台会话，释放时只删自己的 owner.txt
- 渲染日志：TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；by type {'穴埋め': 48, '選択問題': 52, '組み合わせ': 16, '書き換え': 4, '文を作る': 8, '正誤': 4, '空所補充': 13, '翻訳': 4, '作文': 1}
- 字体修正重渲染日志（2026-11-24）：`scratch-ko-fix/run-ko-ja-fix.log` / `render-ko-ja-fix.log` / `webpdf-ko-ja-fix.log` / `textmd-ko-ja-fix.log`（共享锁 `render.lock.d`，与 zh-tw 同一锁会话内顺序渲染）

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
- PASS — print PDF exists (80221246 B)
- PASS — web PDF exists <7MB (4092115 B)
- PASS — web text layer non-empty (54968 B)
- PASS — print/web text multiset equal (print 5916 words, web 5916 words)
- PASS — P8 min font >=9.75pt (min=9.98pt)
- PASS — 150 keys identical to core (diffs=['137', '138', '139'] translation-exempt=['137', '138', '139'] bad=[] n_ed=150)
- PASS — text.md export rc=0 (rc=0 )
- PASS — text.md exists (37681 B)
- PASS — text.md item count == core 468 (items=468 (core 468))
- PASS — text.md title (# VOL.6 · Korean text · Japanese explanations)
- PASS — paper #fbfaf6 ()
- PASS — no gold #f7f1e2 ()
- PASS — VOL.6 in footer, no VOL.5 ()
- PASS — residual scan: zero simplified-only chars in <text> (0 hits)
- PASS — residual scan: no other-language fresh value (0 hits)
- PASS — render log TOTAL 150 (TOTAL=150)
- PASS — render log by level A2 51 / B1 72 / B2 27 (by level={'A2': 51, 'B1': 72, 'B2': 27})

- P8 E 翻译题（Q137–139）：键为中文范文答案，本版改为日语范文译文（translation-exempt，`p8.py compare` keydiff ⊆ {137, 138, 139}）；Q140 键为韩语句子（不变），题干改为日语句子
- 译注 override：W48 复用的 `全部`（`All`/`Alle`/… 单词）会被 `textmd.is_prose` 滤掉，导致 `.text.md` 少 1 条（W48 ko-en 即 464 vs 核心 467）；本版改用 `すべて`（见 `build_map.py` OVERRIDES），`.text.md` 468 条与核心一致
- 字体修正（2026-11-24，协调员 pdffonts 实测后）：`svglib.py` 5 行 KR→JP（`_kr_index`→`_jp_index`，家族名 `CJK KR`→`CJK JP`；与核心 diff 仅此 5 行），重渲染印版+网版+`.text.md`；门禁重跑 34/34 PASS（`scratch-ko-fix/gates-ja-fix.log`，exit 0；frozen Korean text P7 adjudicated 월:1/일:1 同前——诊所注释引用修正后的「12월 5일」）；旧指纹：印版 80222158 B / `fbb30360b8641a6b10d676c6eaf685bbf52697383bb2d9fa58642e0c97441d0f`，网版 4092419 B / `66417f121cb6d206686a0e393499918bbf60ba81b8b40258dd155f8e6d8f3ed4`
- 目检（2026-11-24，修正后重渲染版）：P1/P7/P8 全页 + P7 まちがい病院 200dpi 放大——韩语正文无 tofu、无乱码、无溢出；讲解层日语字形（まちがい病院、今週のパターン、読者の広場）正常；P8 答案区留白正常，key 61 保留 파이널A（上位6チームがACL出場権を争う）。

## §6 顺延与说明（沿用核心 KIT TO-FILL，不编造）

- 读者来信：截稿前未收到真实来信与 8 版优秀作文，P7 刊编辑部示例信 + 顺延披露（解説 —说明），承诺顺延至 VOL.7
- 高考答案 12-01 17:00 确定、K 联赛决赛 12-05–06 赛果：见核心 KIT TO-FILL，印版按交稿日如实写为预定（예정），不写赛果
