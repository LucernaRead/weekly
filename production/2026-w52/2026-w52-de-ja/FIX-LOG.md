# FIX-LOG — 2026-w52-de-ja (fix round after proofread-round2-independent NOT FINAL)

Date: 2026-12-14. Japanese explanation layer only; German core frozen
(core four SHA unchanged, TO-FILL 10 verbatim). Not inserted/committed/pushed.

## Fixes (3 findings + 1 coordinator-adjudicated ambiguity)
1. P6 exercise C instruction (content56.py): 原級 -> 原形
   「正しい形で補ってください。原形は括弧の中です。」(Grundform = verb base
   form; items 93/95/96 bracket werden/steigen/beginnen).
   P4 C KOMPARATIV keeps 原級 (positive degree, correct) — untouched.
2. P2 UND SIE (content12.py): クリスマスに実家へ帰りますか -> クリスマスに家へ帰りますか
   (core nach Hause = home, not specifically the parental home).
3. P3 FESTWÖRTER (content34.py): der Glühwein — 香辛料で温めたワイン ->
   香辛料入りの温かいワイン (core warmer Wein mit Gewürzen; spices are an
   ingredient, not the heating means).
4. P6 gloss geheim (content56.py, adjudicated): 投票内容が分からないこと ->
   誰がどう投票したか分からないこと (secret ballot scope; cannot read as
   result unknown, 44/83 is printed).

## Same-class sweep (content12/34/56/7/8.py, before -> after)
- 原級 2 -> 1 (remaining = P4 KOMPARATIV, correct); 原形 0 -> 1; 不定形 0;
  比較級 1 (P4 only); 最上級 0.
- 実家 1 -> 0; 家へ 1 (the fixed P2 line); 帰ります 1 (same line).
- 香辛料で温めた 1 -> 0; で温め 1 -> 0; 香辛料入りの温かい 0 -> 1.
  Other Glühwein mentions (15) are core German / price / exercise stems, no
  other Japanese modifier mistranslation.
- 投票内容が分からない 1 -> 0; 誰がどう投票したか分からない 0 -> 1;
  分からない 1 (the fixed gloss only); 秘密 0; geheim 2 (core article
  "Die Wahl war geheim" + the fixed gloss).
No other instances of these classes in the edition sources.

## Rebuild + gates (all re-run)
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings;
  dump_reg.py REG 150, text.md 1,905 lines / 45,548 B; verify.py rc=0
  (by page {1:10,2:18,3:18,4:18,5:18,6:18,7:12,8:38}, numbering continuous,
  SVGs byte-identical on re-run, style audit True, footer/pageline 8/8,
  P8 min font 9.75 pt). Registry vs core n/page/level/key/note diffs all [].
- freeze.py baseline 8/8 core SVGs byte-identical; freeze diff rc=0,
  added CJK 2,006 (Japanese layer), added Latin 73 run fragments at CJK
  boundaries, no new German core text.
- p8.py compare CLEAN, noted 150/150 both, missing=[] extra_count=0
  uncertain=[] keydiff=[]; P8 last bbox bottom 1971.7 pt, min font 9.75 pt.
- occlusion_audit 0 flags (selftest OK); boxtitle 31 titles / 300 body
  lines, 0 DEFECT / 0 OBSERVE / 0 marginal; spill 32 boxes, 0 SPILL /
  91 OBSERVE.
- Fonts JP only: SVG Newsreader 1666 / Noto Sans CJK JP 287 /
  Noto Serif CJK JP 70 / UnifrakturMaguntia 1; pdffonts print+web
  Noto Sans/Serif CJK jp/JP only, 0 SC/TC/KR. CJK-Latin junctions clean on
  cards; the two P7 SVG nodes starting with 、/。 are mid-line junction
  fragments, kinsoku visually clean.
- Render under render.lock.d (atomic mkdir + owner.txt
  `w52-fix-de-ja pid=1411509 2026-12-14T21:00:47.128112+00:00`, claimed
  after 15,358 tight polls at 0.001 s, MemAvailable 1,592 MB >= 500 MB;
  own lock only released). Cards + print + web re-rendered.
- Print 730,427 B: raw 6,875,789 -> flate q80 4,152,878 -> font_dedup
  730,427; render mean-abs-diff raw vs slim worst page 0.000087,
  mean 0.000044 (<=0.0005).
- Web 613,983 B: webpdf raw 1,223,961 -> flate q80 613,983; render diff
  worst page 0.000332, mean 0.000131 (<=0.0005; q85 pre-authorized for this
  edition, recorded in KIT, not used — q80 kept).
- pdftotext print vs web byte-identical 46,553 B; TO-FILL 10 in text.md,
  print and web. Both PDFs 8 pages, 1462.5x2025 pt.
- 8 cards viewed: fixes visible (P2 家へ, P3 香辛料入りの温かいワイン,
  P6 原形 + 誰がどう投票したか分からないこと, P4 原級 retained); no
  overflow/overlap/footer intrusion; JP glyph forms correct.

## New four SHA
- 2026-w52-de-ja.text.md — 45,548 B — 3485e3cc86288ab69baa9fc78245cbe636f45c72a1ed23edec4be762338e9e56
- Die-Lucerna-VOL9-de-ja.pdf — 730,427 B — 3df4e47a3a4d76562fa17d1f960745312acc9ce0e25a98f59db40b0699901ab8
- Die-Lucerna-VOL9-de-ja.web.pdf — 613,983 B — d7299db8ed7830231176fa5cafe6922f38392f299e6bfc2446a96a275541f30b
- ABSTRACT.txt — 391 B — c89720c37cce3106643add9573c9fdaef4e76678596a73d0f187996e9752985d (unchanged)

Awaiting a fresh full independent proofread round. Not FINAL (fixer self-check).
