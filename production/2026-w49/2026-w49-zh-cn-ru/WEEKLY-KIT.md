# WEEKLY-KIT — Lucerna 简体中文周报 VOL.6 (W49), zh-cn × ru

## Identity and spec

- **Issue week:** Monday 2026-11-30 to Sunday 2026-12-06. VOL.6.
- **Pairing:** zh-cn × ru — Simplified Chinese body text with a Russian
  explanation layer, the edition for Russian-speaking readers. P1 badge
  (Latin-only, W47 precedent): “КИТАЙСКИЙ　ТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ”.
- **Masthead:** bare `Lucerna` (no article). Every page footer reads
  “Lucerna　简体中文周报 VOL.6　LUCERNA — ЕЖЕНЕДЕЛЬНИК НА УПРОЩЁННОМ КИТАЙСКОМ”; page line “Страница {n} из 8”. Gloss prefix “Примечания｜”.
  P8 separator “— Страница {pg} —”.
- **Format:** 8 pages, 1950×2700 px, 4 columns, same geometry as the core.
  150 exercises, unified numbering 1–150, P8 keys generated from the
  registry. Core text frozen (see below); only the explanation layer was
  rewritten, natively in Russian.
- **Status:** builder self-check complete (see gates below). Builder
  handoff, NOT a finalisation claim — independent proofreading is still
  owed by the parent line. No Discord, no chat dumps, no repo push.

## Contents

Identical to the core edition (`production/2026-w49/core-zh-cn/
WEEKLY-KIT.md` — contents table, trend sources, fact sources, F-MAIL
handling, image authorisations). This KIT records only what differs:
the Russian explanation layer, the transform, and the gates.

## Frozen-core proof

- Built by copying the finished W49 core build dir and applying exact-
  string replacements (`scratch-zh-cn-fanout/map-ru.json`: W48 mined
  reuse + 177 fresh Russian translations; every map key asserted
  found by the AST-span applier; verify 0 unreplaced).
- `tools/freeze.py diff --strict-cjk` core vs this edition: **TOTAL added
  CJK characters: 0** (see gates). The only removed CJK is the intentional
  P1 badge (Chinese half → Latin) and the page line
  “第{n}版／共{total}版” → “Страница {n} из {total}” (W47 precedent); no
  other CJK character differs.
- Freeze repro of this edition (clean copy, re-run `run.py`, direct
  sha256): **8/8 SVGs byte-identical** (see gates).
- Pure-Chinese check on the text export: CJK multiset of this edition's
  `.text.md` vs the core's differs only by the 10 badge characters
  （简体中文正文英语讲解）, 0 added (see gates).
- Photo credits kept in English (W45 precedent). Pinyin kept; English
  glosses translated. Team names stay Latin (BLG/GEN).
- P8 keys: `p8.py compare` CLEAN, keydiff [] — keys, types, levels, pages
  0 mismatches vs the core registry (see gates).

## Adjudications (for the independent proofreader)

- **Badge is Latin-only:** see Identity above (W47 precedent).
- **“Sport” is Russian, not leaked English:** the section header
  “体育　Sport” is a covered map entry whose Russian rendering is
  identically “Sport” where the languages coincide. Residual scan (all
  mapped English values against the final SVGs and .text.md) finds 0
  English remnants; token-level scan finds 0 English tokens from map
  old values (see gates).
- **“Level A2/B1/B2” kept:** the English level names are retained as in
  the shipped W47/W48 editions.
- **F-MAIL:** core's editor's-example letter + deferral disclosure kept;
  the Chinese part is verbatim, only the English “Editor's note: …” tail
  was translated into Russian. No new letter invented, no mailbox checked.

## Build history

- #1: apply map-ru (460 map entries),
  render under the shared lock (`render-ru.log`); run.py RC=0 TOTAL 150,
  0 FLOW OVERFLOW, 0 HEAD TOO WIDE; render.py RC=0; webpdf.py RC=0;
  text.md exported; gates.py RC=0 (see Gates).
- 渲染时修复（gates run #1 仅 boxtitle 1 DEFECT，余 31 门全过）：
- P1 日历日期行「11月30日—12月6日　30 нояб. — 6 дек.」单行超框 5.3px（text_w 411.0px > 400.5px 预算）：俄文日期段改为数字式「30.11 — 6.12」（362.0px），中文冻结段不动。改于 map-ru.json（p.text:arg2 条目）+ content12.py:75，各 1 处、exact-count 已验。重渲后 gates run #2 32/32 全过，boxtitle 0 DEFECT（84 titles, 865 body lines）。
预渲染修复（见 fix-ru.txt）：P8 答案注 7 条缩短 + P7 B2 头「Прогноз и факты」+ P5 标题「Три даты」+ P7 rail −108.6px（三处缩短）+ P1 日历行「辽宁 против 广东」→「辽宁对广东」。

## Gates (final files)

- `run.py`: RC=0, TOTAL 150 (A2 56 / B1 69 / B2 25; per page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- `gates.py` (ru):
- occlusion rc=0: PASS — rc=0
- occlusion selftest OK: PASS — planted classes fired: 6/6
- occlusion 0 flags: PASS — svg: 0 flags
- p8 extract rc=0: PASS — rc=0
- p8 150/150: PASS — noted=150 keys=150
- p8 compare CLEAN: PASS — status: CLEAN keydiff=[]
- p8 keydiff empty: PASS — keydiff=[]
- text.md export rc=0: PASS — rc=0
- freeze repro run rc=0 TOTAL 150: PASS — rc=0
- freeze repro direct sha256 8/8: PASS — match=8/8 diffs=[]
- freeze diff rc=0: PASS — rc=0
- freeze diff added CJK 0: PASS — added CJK: 0
- print/web text 8/8: PASS — pages 8/8 posdiff=0 msdiff=0 P1:350/350:pos0:ms0 P2:333/333:pos0:ms0 P3:272/272:pos0:ms0 P4:290/290:pos0:ms0 P5:265/265:pos0:ms0 P6:303/303:pos0:ms0 P7:468/468:pos0:ms0 P8:1605/1605:pos0:ms0
- pdftotext equal non-empty: PASS — print=55279B web=55279B
- P8 answer-zone min font >=9.75pt: PASS — min=9.98pt median=9.98pt spans=858
- P8 chips = core: PASS — core={'A2': 11, 'B1': 24, 'B2': 3} edition={'A2': 11, 'B1': 24, 'B2': 3}
- s11 paper #fbfaf6: PASS — paper fills=8
- s11 no off-palette / no gold: PASS — off={} gold=False
- s11 no stroked rects: PASS — stroked_rects=0
- s11 VOL.6 == core, VOL.5 == core: PASS — VOL.6=11(core 11) VOL.5=2(core 2, intentional P7 disclosure)
- boxtitle 0 DEFECT: PASS — BOXTITLE 2026-w49-zh-cn-ru: 84 titles, 865 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal
- residual: no mapped English value remains: PASS — 0 remnants
- residual: no English token from map old values: PASS — leftover tokens=0 bad=[]
- text.md title: PASS — # 2026-w49-zh-cn-ru
- text.md per-page counts == core: PASS — ed={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300} core={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300}
- text.md total lines: PASS — ed=2122 core=2122
- text.md CJK added 0: PASS — added={}
- text.md CJK removed == badge only: PASS — removed={'中': 1, '文': 2, '简': 1, '体': 1, '正': 1, '英': 1, '语': 1, '讲': 1, '解': 1} expect={'简': 1, '体': 1, '中': 1, '文': 2, '正': 1, '英': 1, '语': 1, '讲': 1, '解': 1}
- registry 150 keys/types/levels/pages == core: PASS — n_ed=150 n_core=150 mismatches=[]
- registry no empty notes: PASS — empty notes at []
- core re-export byte-identical: PASS — re-export 51977B shipped 51977B
- Raw output: `hidden_files/w49/scratch-zh-cn-fanout/gates-ru.json`.
  Freeze-gate note: the repro `run.py` writes SVGs into the edition dir
  (absolute OUT paths), so a tool-level freeze reading of the repro dir
  would show 0/8; the authoritative check is the direct sha256
  before/after the repro run: **8/8 identical** (W48 precedent).
- Residual scan: mapped English values 0 remnants in SVGs + .text.md;
  token-level scan 0 English tokens from map old values.

## Artifacts (final)

- Print PDF `Lucerna-VOL6-zh-cn-ru.pdf`: 29376701 B, SHA-256
  `d74b9ca040ac0f384f4059e639bc232a5cd6bba1bf2474fcb43d204ac7883f0e`
- Web PDF `Lucerna-VOL6-zh-cn-ru-web.pdf`: 2976722 B, SHA-256
  `3678594b194ff47bd1f889cf26712645acc51d948b7f1ef95b7dad605746d715`
  (8 pages, real text layer; built with the render lock held)
- `2026-w49-zh-cn-ru.text.md`: 63553 B, SHA-256
  `70aa83bb0b94cedb8732398369e024e94bce5a09eb84e7295e02d22e9bdcee0f` (2122 lines)
- `ABSTRACT.txt`: 426 B, SHA-256
  `433ae6d85d9cb70b44a1949f045f6f3ae7375b5e4abd1fa56e1b50f440a19a80`
- 8 SVGs in `svg/` (SHA-256 first 8: p1 acd82baf / p2 0f719d0e /
  p3 7ae2abdc / p4 d9fe5e3a / p5 aa63f061 /
  p6 02a04d26 / p7 003cc98a / p8 320ab15d); 8 cards in `cards/`
- Source core fingerprint: print PDF `Lucerna-VOL6.pdf` 29,246,294 B,
  SHA-256 `d9013d7625b302c0d2c246b7d0492be9c657b5de633882608cdf36359b562420`; web PDF `Lucerna-VOL6-web.pdf`
  2847775 B, SHA-256 `0a4c0cf28aacfe5aa348677170e2542da73cbdeeda0c4ee9fe33af15c875d85c`; text export
  `2026-w49-zh-cn-en.text.md` 51,977 B, SHA-256 `202856d52b6687ed960c9b905e2f93f78e60a4c15e48e22484e7d06f1b84e5fb`.
- With core diff (`diff -rq`, excluding `__pycache__`):
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: 2026-w49-zh-cn-en.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru: 2026-w49-zh-cn-ru.text.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/ABSTRACT.txt and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/ABSTRACT.txt differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru: Lucerna-VOL6-zh-cn-ru-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru: Lucerna-VOL6-zh-cn-ru.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: WEEKLY-KIT.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/bslib4.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/bslib4.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p1-touiban.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/cards/p1-touiban.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p2-shenghuo.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/cards/p2-shenghuo.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p3-wenhua.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/cards/p3-wenhua.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p4-tiyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/cards/p4-tiyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p5-qingnian.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/cards/p5-qingnian.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p6-shendu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/cards/p6-shendu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p7-ciyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/cards/p7-ciyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p8-ceyan.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/cards/p8-ceyan.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content12.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/content12.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content34.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/content34.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content56.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/content56.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content7.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/content7.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content8.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/content8.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/render.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/render.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p1-touiban.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svg/p1-touiban.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p2-shenghuo.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svg/p2-shenghuo.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p3-wenhua.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svg/p3-wenhua.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p4-tiyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svg/p4-tiyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p5-qingnian.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svg/p5-qingnian.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p6-shendu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svg/p6-shendu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p7-ciyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svg/p7-ciyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p8-ceyan.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svg/p8-ceyan.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svglib.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ru/svglib.py differ

## Reproduction

- Transform: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/apply_edition.py ru`
  (map-ru.json: W48 reuse + fresh-ru.json, 177 fresh values).
- Build: `bash hidden_files/w49/scratch-zh-cn-fanout/render_one.sh ru`
  (render lock + ≥500 MB available memory; run.py → render.py →
  webpdf.py → export_ed.py → gates.py).
- Export: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/export_ed.py
  production/2026-w49/2026-w49-zh-cn-ru 2026-w49-zh-cn-ru`
- Gates: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/gates.py ru`
  (writes `hidden_files/w49/scratch-zh-cn-fanout/gates-ru.json`).
- Furniture: footer “Lucerna　简体中文周报 VOL.6　LUCERNA — ЕЖЕНЕДЕЛЬНИК НА УПРОЩЁННОМ КИТАЙСКОМ”, page line
  “Страница {n} из {total}”, gloss prefix “Примечания｜”. svglib.py：沿用 W48 zh-cn-ru 版（2026-11-12 fix-xru：去掉旧 `_D5_READER == "ru"` 分支，拉丁/西里尔共用现行路由；W49 核心 svglib 与 W48 字节一致）。

## Visual self-check

8 张 cards 逐页目视通过（2026-11-24 01:00 UTC 前后，builder 自查）：
- P1：刊头/徽章/头条/导读齐；本周日历右上日期行「11月30日—12月6日 30.11 — 6.12」一行收进框内，距右缘有空隙（全分辨率裁图已验）；「数字看本周」「即学即练」「本周目录」诸框齐整；页脚「Страница 1 из 8」干净。
- P2：流感主文、12月1日世界艾滋病日框、「本周生活小日历」、底部四词卡 + 练习区齐整，无溢出/重叠/豆腐块；页脚干净。
- P3：真假美猴王主文、电影小日历、TO-FILL 补填框、「说说你自己」框、练习区齐整；页脚干净。
- P4：CBA 主文 + 赛程表、体育小日历、看比赛中文框、练习区齐整；页脚干净。
- P5：三日期框标题「这一周的三个日子　Три даты」一行收进框内；考试小日历、考研 347 万报名框齐整；页脚干净。
- P6：深读主文、气温距平图（双条形 + 偏高/偏低标注）渲染正确、读新闻三问框齐整；页脚干净。
- P7：三栏 A2/B1/B2（B2 头「Прогноз и факты」一行）、错误诊所、本周句式、读者园地、毛笔图、金句框齐整；下期预告深色框（VOL.7）收在页脚上方、有明显空隙；页脚「Страница 7 из 8」干净。
- P8：测验 113–150 + 答案键 1–150 四栏收在页脚上方（末键 #150 上方留空），写作样例 + 配图齐整；页脚「Страница 8 из 8」干净。
- 全文抽查（.text.md 徽章/页脚、P7、B1 英文日期句、P8 键）：俄语讲解母语正确；TO-FILL ×5 在核心位置。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Simplified Chinese weekly VOL.6 для русскоязычных учеников, A2–B2, 150 упражнений: волна холода и грипп зимой, Царь Обезьян возвращается 5 декабря, дерби CBA Ляонин против Гуандуна, CET и вступительный экзамен — 150 упражнений на материале тем недели.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w49/2026-w49-zh-cn-ru/`
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47/W48 文件零改动；渲染锁已释放

## 更正 F-CORE-3（2026-12-23）

- P4 正文「2026到2027赛季CBA常规赛，10月16日开打，到2027年6月6日结束」删「常规赛」→「2026到2027赛季CBA，10月16日开打，到2027年6月6日结束」（2027-06-06 为整个赛季末日，常规赛只到 2027-04-07）；Q54 题干「CBA常规赛10月16日开打」→「CBA赛季10月16日开打」，P8 答案 gloss 去掉 regular 限定。答案键「6」不变。content34.py 与 .text.md 同步改。
- 重渲染（scratch 副本构建，渲染锁独占）+ 门禁：TOTAL 150、零 FLOW OVERFLOW / HEAD TOO WIDE；occlusion_audit 0 flags（阳性对照先过）；p8 extract 150/150；web PDF 文字层与 print 版 pdftotext 逐字节一致；P4/P8 渲染图目视无溢出；瘦身网页 PDF 1626967 字节（<5MB，图片 JPEG q80 同尺寸重压）。
