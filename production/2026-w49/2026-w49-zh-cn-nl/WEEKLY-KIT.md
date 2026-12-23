# WEEKLY-KIT — Lucerna 简体中文周报 VOL.6 (W49), zh-cn × nl

## Identity and spec

- **Issue week:** Monday 2026-11-30 to Sunday 2026-12-06. VOL.6.
- **Pairing:** zh-cn × nl — Simplified Chinese body text with a Dutch
  explanation layer, the edition for Dutch-speaking readers. P1 badge
  (Latin-only, W47 precedent): “CHINESE TEKST　UITLEG IN HET NEDERLANDS”.
- **Masthead:** bare `Lucerna` (no article). Every page footer reads
  “Lucerna　简体中文周报 VOL.6　LUCERNA — WEEKBLAD IN VEREENVOUDIGD CHINEES”; page line “Pagina {n} van 8”. Gloss prefix “Notities｜”.
  P8 separator “— Pagina {pg} —”.
- **Format:** 8 pages, 1950×2700 px, 4 columns, same geometry as the core.
  150 exercises, unified numbering 1–150, P8 keys generated from the
  registry. Core text frozen (see below); only the explanation layer was
  rewritten, natively in Dutch.
- **Status:** builder self-check complete (see gates below). Builder
  handoff, NOT a finalisation claim — independent proofreading is still
  owed by the parent line. No Discord, no chat dumps, no repo push.

## Contents

Identical to the core edition (`production/2026-w49/core-zh-cn/
WEEKLY-KIT.md` — contents table, trend sources, fact sources, F-MAIL
handling, image authorisations). This KIT records only what differs:
the Dutch explanation layer, the transform, and the gates.

## Frozen-core proof

- Built by copying the finished W49 core build dir and applying exact-
  string replacements (`scratch-zh-cn-fanout/map-nl.json`: W48 mined
  reuse + 177 fresh Dutch translations; every map key asserted
  found by the AST-span applier; verify 0 unreplaced).
- `tools/freeze.py diff --strict-cjk` core vs this edition: **TOTAL added
  CJK characters: 0** (see gates). The only removed CJK is the intentional
  P1 badge (Chinese half → Latin) and the page line
  “第{n}版／共{total}版” → “Pagina {n} van {total}” (W47 precedent); no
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
- **“Sport” is Dutch, not leaked English:** the section header
  “体育　Sport” is a covered map entry whose Dutch rendering is
  identically “Sport” where the languages coincide. Residual scan (all
  mapped English values against the final SVGs and .text.md) finds 0
  English remnants; token-level scan finds 0 English tokens from map
  old values (see gates).
- **“Level A2/B1/B2” kept:** the English level names are retained as in
  the shipped W47/W48 editions.
- **F-MAIL:** core's editor's-example letter + deferral disclosure kept;
  the Chinese part is verbatim, only the English “Editor's note: …” tail
  was translated into Dutch. No new letter invented, no mailbox checked.

## Build history

- #1: apply map-nl (453 map entries),
  render under the shared lock (`render-nl.log`); run.py RC=0 TOTAL 150,
  0 FLOW OVERFLOW, 0 HEAD TOO WIDE; render.py RC=0; webpdf.py RC=0;
  text.md exported; gates.py RC=0 (see Gates).
- Fixes applied during nl build (2026-11-23):
- P8 answer notes shortened pre-render (6 notes: Sneeuw #8/#122, Zes Oren
  #30/#124, 3,47M #71/#127, El Niño #83/#88, #68, #119) to cure the
  predicted P8-keys flow overflow; simulator predicted end 2535.1,
  0 overflows. P7 B2 head shortened: "Voorspellingen en feiten" (486.5px)
  -> "Prognose en feiten" (419.1px < 422.5px).
- P5 box title shortened: "Drie data deze week" -> "Drie data".
- P7 teaser/footer pre-check: analytic rail model predicted the teaser at
  2662.4, 79.6px past core. Shortened the error-clinic note #4 ("...: let
  op de betekenis, niet alleen op de grammatica." dropped, -2 lines) and
  the 地-note ("markeert hoe een handeling gebeurt" -> "markeert hoe iets
  gebeurt", -1 line); rail -79.6px, teaser ends 2582.88, exactly core.
  (First attempt cut the 得-note example ": 下得大" — that is frozen
  Chinese; the CJK gate caught it and the cut was reverted before render.)
  Verified by a standalone run.py before the full render.
- CJK fix: P1 calendar line had translated the frozen Chinese 对 —
  "辽宁 tegen 广东" -> "辽宁对广东".

## Gates (final files)

- `run.py`: RC=0, TOTAL 150 (A2 56 / B1 69 / B2 25; per page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- `gates.py` (nl):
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
- print/web text 8/8: PASS — pages 8/8 posdiff=0 msdiff=0 P1:363/363:pos0:ms0 P2:360/360:pos0:ms0 P3:298/298:pos0:ms0 P4:310/310:pos0:ms0 P5:282/282:pos0:ms0 P6:331/331:pos0:ms0 P7:508/508:pos0:ms0 P8:1806/1806:pos0:ms0
- pdftotext equal non-empty: PASS — print=47198B web=47198B
- P8 answer-zone min font >=9.75pt: PASS — min=9.98pt median=9.98pt spans=337
- P8 chips = core: PASS — core={'A2': 11, 'B1': 24, 'B2': 3} edition={'A2': 11, 'B1': 24, 'B2': 3}
- s11 paper #fbfaf6: PASS — paper fills=8
- s11 no off-palette / no gold: PASS — off={} gold=False
- s11 no stroked rects: PASS — stroked_rects=0
- s11 VOL.6 == core, VOL.5 == core: PASS — VOL.6=11(core 11) VOL.5=2(core 2, intentional P7 disclosure)
- boxtitle 0 DEFECT: PASS — BOXTITLE 2026-w49-zh-cn-nl: 52 titles, 532 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal
- residual: no mapped English value remains: PASS — 0 remnants
- residual: no English token from map old values: PASS — leftover tokens=0 bad=[]
- text.md title: PASS — # 2026-w49-zh-cn-nl
- text.md per-page counts == core: PASS — ed={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300} core={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300}
- text.md total lines: PASS — ed=2122 core=2122
- text.md CJK added 0: PASS — added={}
- text.md CJK removed == badge only: PASS — removed={'中': 1, '文': 2, '简': 1, '体': 1, '正': 1, '英': 1, '语': 1, '讲': 1, '解': 1} expect={'简': 1, '体': 1, '中': 1, '文': 2, '正': 1, '英': 1, '语': 1, '讲': 1, '解': 1}
- registry 150 keys/types/levels/pages == core: PASS — n_ed=150 n_core=150 mismatches=[]
- registry no empty notes: PASS — empty notes at []
- core re-export byte-identical: PASS — re-export 51977B shipped 51977B
- Raw output: `hidden_files/w49/scratch-zh-cn-fanout/gates-nl.json`.
  Freeze-gate note: the repro `run.py` writes SVGs into the edition dir
  (absolute OUT paths), so a tool-level freeze reading of the repro dir
  would show 0/8; the authoritative check is the direct sha256
  before/after the repro run: **8/8 identical** (W48 precedent).
- Residual scan: mapped English values 0 remnants in SVGs + .text.md;
  token-level scan 0 English tokens from map old values.

## Artifacts (final)

- Print PDF `Lucerna-VOL6-zh-cn-nl.pdf`: 29236572 B, SHA-256
  `4e5c829b56e2a5b596c9d0c5a9d7b601efddffe9c0dee2ec65a0565a10a38d42`
- Web PDF `Lucerna-VOL6-zh-cn-nl-web.pdf`: 2840388 B, SHA-256
  `a794092f348ce39cf8e9702ec4b88b922042f04e41abf8c13e90b610d4d7e03d`
  (8 pages, real text layer; built with the render lock held)
- `2026-w49-zh-cn-nl.text.md`: 53437 B, SHA-256
  `aa19a7303c0399fdfc0595b8018bb7e84491c06a00f6aebf3540cf61824f156f` (2122 lines)
- `ABSTRACT.txt`: 308 B, SHA-256
  `06cb539d91836141d16cf816c42d66a947fac90264f613152cbeea0040bb7b2a`
- 8 SVGs in `svg/` (SHA-256 first 8: p1 1e1dc453 / p2 c5130f49 /
  p3 a2f11827 / p4 74119400 / p5 07b361e2 /
  p6 93cd4b27 / p7 ef5cf86e / p8 04bec349); 8 cards in `cards/`
- Source core fingerprint: print PDF `Lucerna-VOL6.pdf` 29,246,294 B,
  SHA-256 `d9013d7625b302c0d2c246b7d0492be9c657b5de633882608cdf36359b562420`; web PDF `Lucerna-VOL6-web.pdf`
  2847775 B, SHA-256 `0a4c0cf28aacfe5aa348677170e2542da73cbdeeda0c4ee9fe33af15c875d85c`; text export
  `2026-w49-zh-cn-en.text.md` 51,977 B, SHA-256 `202856d52b6687ed960c9b905e2f93f78e60a4c15e48e22484e7d06f1b84e5fb`.
- With core diff (`diff -rq`, excluding `__pycache__`):
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: 2026-w49-zh-cn-en.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl: 2026-w49-zh-cn-nl.text.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/ABSTRACT.txt and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/ABSTRACT.txt differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl: Lucerna-VOL6-zh-cn-nl-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl: Lucerna-VOL6-zh-cn-nl.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: WEEKLY-KIT.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/bslib4.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/bslib4.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p1-touiban.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/cards/p1-touiban.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p2-shenghuo.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/cards/p2-shenghuo.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p3-wenhua.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/cards/p3-wenhua.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p4-tiyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/cards/p4-tiyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p5-qingnian.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/cards/p5-qingnian.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p6-shendu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/cards/p6-shendu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p7-ciyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/cards/p7-ciyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p8-ceyan.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/cards/p8-ceyan.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content12.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/content12.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content34.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/content34.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content56.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/content56.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content7.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/content7.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content8.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/content8.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/render.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/render.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p1-touiban.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg/p1-touiban.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p2-shenghuo.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg/p2-shenghuo.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p3-wenhua.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg/p3-wenhua.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p4-tiyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg/p4-tiyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p5-qingnian.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg/p5-qingnian.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p6-shendu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg/p6-shendu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p7-ciyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg/p7-ciyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p8-ceyan.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-nl/svg/p8-ceyan.svg differ

## Reproduction

- Transform: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/apply_edition.py nl`
  (map-nl.json: W48 reuse + fresh-nl.json, 177 fresh values).
- Build: `bash hidden_files/w49/scratch-zh-cn-fanout/render_one.sh nl`
  (render lock + ≥500 MB available memory; run.py → render.py →
  webpdf.py → export_ed.py → gates.py).
- Export: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/export_ed.py
  production/2026-w49/2026-w49-zh-cn-nl 2026-w49-zh-cn-nl`
- Gates: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/gates.py nl`
  (writes `hidden_files/w49/scratch-zh-cn-fanout/gates-nl.json`).
- Furniture: footer “Lucerna　简体中文周报 VOL.6　LUCERNA — WEEKBLAD IN VEREENVOUDIGD CHINEES”, page line
  “Pagina {n} van {total}”, gloss prefix “Notities｜”. svglib.py：与核心一致（`_D5_READER = "latin"`，未改）。

## Visual self-check

Visual self-check (2026-11-23, all 8 cards read page by page):
- P1: masthead, badge CHINESE TEKST / UITLEG IN HET NEDERLANDS, headline,
  calendar (item 5 now reads "CBA: 辽宁对广东" — the CJK fix), numbers box,
  quiz, snow-trees image, footer — clean.
- P2: flu/heating article, red-leaves photo, boxes, exercises 11-28 — clean.
- P3: Monkey King article, Regal popcorn photo, cinema dates, TO-FILL box
  (film response, correct), exercises 29-46 — clean.
- P4: CBA article, ski photo, schedule with TO-FILL (results), exercises
  47-64 — clean.
- P5: CET/master article, study photo, "Drie data" box, exercises 65-82
  — clean.
- P6: deep-read article, temperature bar chart, exercises 83-100 — clean.
- P7: three language columns, error clinic, sentence pattern, letters box,
  brush photo, golden sentences, teaser box clear of the footer with
  visible space — clean. (First nl render attempt was killed by a runtime
  restart while polling for the lock; relaunched after the restart and
  passed first try.)
- P8: test flow 113-150, answers 1-150 in 4 columns, writing model, photo,
  footer — clean; keys flow ends 2535.1, 24.9px spare.

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Simplified Chinese weekly VOL.6 voor Nederlandstalige leerders, A2 tot B2, 150 oefeningen: koudegolf en griep in de winter, de Apenkoning keert op 5 december terug in de bioscoop, CBA-derby Liaoning tegen Guangdong, CET en mastertoelating — 150 oefeningen met de thema's van de week als materiaal.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w49/2026-w49-zh-cn-nl/`
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47/W48 文件零改动；渲染锁已释放

## 更正 F-CORE-3（2026-12-23）

- P4 正文「2026到2027赛季CBA常规赛，10月16日开打，到2027年6月6日结束」删「常规赛」→「2026到2027赛季CBA，10月16日开打，到2027年6月6日结束」（2027-06-06 为整个赛季末日，常规赛只到 2027-04-07）；Q54 题干「CBA常规赛10月16日开打」→「CBA赛季10月16日开打」，P8 答案 gloss 去掉 regular 限定。答案键「6」不变。content34.py 与 .text.md 同步改。
- 重渲染（scratch 副本构建，渲染锁独占）+ 门禁：TOTAL 150、零 FLOW OVERFLOW / HEAD TOO WIDE；occlusion_audit 0 flags（阳性对照先过）；p8 extract 150/150；web PDF 文字层与 print 版 pdftotext 逐字节一致；P4/P8 渲染图目视无溢出；瘦身网页 PDF 1490783 字节（<5MB，图片 JPEG q80 同尺寸重压）。
