# Self-proofread round 1 (builder) — W51 zh-tw-en (VOL.8)

- Date: 2026-12-07. Proofreader: the fan-out builder (self-check; independent
  proofread is a separate dispatch).
- Scope: build-3 SVGs + SVG text layer (full read of all 8 pages' visible
  text, all 150 printed keys against their stems). The rendered cards/PDFs
  were not available for this round at first (render blocked by a stale
  render lock); the render, visual 8-card check, font minima and
  print-vs-web text comparison were completed afterwards by the completion
  agent — see "Render + visual check" below (build 4).
- Sources: core-zh-tw build-5 FINAL (round 3: 0 issues), SOP-2026-w51.md,
  W50 2026-w50-zh-tw-en as the structural reference.

## Gates re-run on build 3 (all pass)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE. By level A2 44 /
  B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 /
  完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1 — identical to the core.
- checks.py: PASS — 8 P7 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots
  P4 [188.0, 483.88, 1075.62, 1371.5], P6 [188.0, 385.25, 582.5, 977.0,
  1371.5].
- freeze.py baseline: 8/8 SVGs byte-identical on re-run.
- freeze.py diff --strict-cjk vs core: rc=1, ADJUDICATED PASS — the only
  added CJK is 英/語 (18 chars total: P1 badge + every page footer naming
  the reader language 「英語講解」, the W50-adjudicated allowance); all
  other added strings are the translated explanation layer.
- p8.py extract: 150/150. p8.py compare vs core: CLEAN (missing [] extra 0
  keydiff []).
- occlusion_audit.py: selftest OK, 0 flags.
- boxtitle_check.py: 49 titles, 785 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 0 SPILL, 160 OBSERVE (core build 5: 152 OBSERVE,
  adjudicated non-spill; the +8 are the same proximity class — English
  grey paras / captions sitting in the 18px gaps between boxes, no text
  crossing any box boundary).

## Defects found and fixed (2 fix rounds, before this proofread)

### Fix 1 — English glosses overflowed P3/P4 (build 1)
- P3-main FLOW OVERFLOW at y=2219 (match_set needed 362, 21px over
  bottom); P4-main spilled the 「馬拉松詞卡」 title/para past the 1020
  chart boundary. Cause: English glosses wrap to 1–4 more lines than the
  Chinese core. Fix: shortened the 4 P3 glosses and 3 P4 glosses + the P4
  byline to near-core line counts (all facts kept). Build 2: zero
  warnings; P3-main ends 2357 (exactly the core's end), P4-main ends 756
  (core 826).

### Fix 2 — 3 SPILLs + 1 TEXTX (build 2 gates)
- P2 「你呢？」 grey para wrapped to 3 lines, last line 14.8px below its
  250px box (also flagged ABOVE vs the weather box below — same spill).
  Shortened to 2 lines: "Is a warm winter good or bad? Is your LINE
  linked to a phone? Write to us!"
- P4 「你呢？」 grey para, same 14.8px spill. Shortened to 2 lines: "On
  marathon day, will you cheer or run? Which game do you most want to
  watch?"
- P4 chart caption line 1 ran 1546.9px wide and overlapped the 「本週賽程」
  box title (TEXTX 85.5×7.8px). Shortened with en-dashes; now ends at
  1398.2px, 63px clear of the box.
- Build 3: occlusion 0 flags, spill 0 SPILL, boxtitle 0/0, run 0 warnings.

## Text-level proofread (this round, build-3 SVGs)

- All 150 printed keys read against their stems and the article text:
  ALL 150 CORRECT. Numbering continuous 1–150. Keys verified: 114. A
  (249 not 231), 134. 20, 71. 周杰倫 (kept per task instruction — the
  round-3 ambiguity note is not a defect). Model essay 140 chars, inside
  the 120–180 band; "Open question — model answer printed above
  (140 characters)" is exact.
- English explanation layer read end-to-end (18 Notes boxes, all grey
  prompts, P7 columns, P8 key notes): no typos, no wrong facts, no
  Chinese residue except intentional inline terms (film titles 《沙丘》/
  《復聯5》, names 周杰倫/張杰/劉德華, vocab words on P7, team/place
  names 洋基工程/綠川/柳川/工展會, the quote 「變得超窮的啦！」) — the
  W50 pattern. No English anywhere in target content: article paras,
  titles, stems, options, captions, box items are byte-identical to the
  core (verified by SVG multiset diff: every removed string is an old
  Chinese explanation string; every added string is an English
  explanation string or a wrap fragment of an inline Chinese term).
- TO-FILL intact: P2 weather box still prints 「本週天氣　Weather（待補）」
  with the verified-facts paragraph and "Daily temperatures Dec 14-20:
  TO-FILL after the CWA weekly forecast." No Dec 14–20 temperature is
  stated anywhere.
- Readers' corner: editor's example letter + deferral disclosure carried
  over (letter itself stays in Chinese, as in W50); the note is English:
  "An editor's example letter, not a real one. The promise rolls to
  VOL.9." No reader letter invented.
- Reader-facing rules: badge 「繁體中文正文　英語講解」 + footer
  「繁體中文週報 VOL.8　繁體中文正文　英語講解」 on all pages; masthead
  unchanged; 8 pages; no internal labels/codes/process language; no
  "cover"; no week-number references (only VOL.8 + 第N版／共8版).
- P7 quotes: all 8 verbatim from this issue's articles (checks.py 2×
  each); glosses translated, quotes untouched.

## Observations (not defects)

1. P8 key list ends at y=2544 (bottom 2560) — 16px margin, tighter than
   the core's 2272. It fits; any future note change must re-check this.
2. P5-main ends at y=2259 (core 1763) — fits with 301px margin.
3. P7-b1 column ends at y=1517 (bottom 1560) — 43px margin.
4. Spill OBSERVE count 160 vs core 152 — same non-spill class, see gates.

## Render + visual check (completion agent, 2026-12-07, build 4)

- Build state re-verified on arrival: 8 SVGs present, KIT /
  proofread-round1 / text.md (SHA `859989b5…` at the time) / ABSTRACT.txt
  in place. Gates re-run on build 3 before rendering: run.py TOTAL 150,
  checks.py PASS, freeze baseline 8/8, p8 extract 150/150 + compare
  CLEAN, occlusion selftest OK + 0 flags — all green, no re-translation.
- Lock: the stale holder pid 71857 was gone, but at 14:30:29Z
  fix-zh-cn-r2-dec07 claimed the lock, so the removal path no longer
  applied. This edition's driver queued on the mkdir protocol and
  acquired the lock at 14:40:52Z (pid 15429, 2068 MB available); build-3
  render chain OK (print 12,082,146 B, web 2,191,216 B), lock released
  14:45:25Z.

## Visual 8-card check (build-3 cards) — 1 genuine defect found

- P1, P3, P4, P5, P6, P7, P8: clean — no overflow, overlap, cut-off
  text or occlusion. Previously fixed spots verified: P3/P4 glosses fit,
  P2/P4 grey paras 2 lines inside their boxes, P4 chart caption clear
  of the 「本週賽程」 box, P8 key list ends inside the page, P7 columns
  and quotes clean.
- P3 col-2-top "出。" and P6 col-2-top "達到冷氣團標準。…" are natural
  mid-sentence column continuations (the sentence completes across the
  break, in reading order) — not defects. P5's heavy reflow vs the core
  (lucky-bag article moved columns) reads in order, no defect.
- **P2 DEFECT (found only by looking at the card; every SVG gate was
  green):** a stray 「了。」 floats after the headline, reading
  "12月還穿短袖，冬天去哪了　了。". It is the final fragment of the
  last column-1 paragraph ("…春水堂11月都已經漲過了。"): the paragraph's
  last line ends at y=2554.5, 5.5px short of CONTENT_BOTTOM 2560, so
  `Flow.para` wrapped the 2-char fragment to the next flow column, where
  it landed at (538.5, 232.0) — on the headline's visual line. The core
  has the same fragment correctly at (88.0, 2460.48), the last line of
  column 1. The column-1 flow runs ~130px lower than the core because
  the English Notes boxes are taller. Occlusion/spill/boxtitle/freeze
  are all blind to this: the fragment is inside the page, overlaps
  nothing, spills no box, and adds no CJK.

### Fix 3 (build 3 → build 4; `fix3_shorten.py`, explanation layer only)

- Shortened the two P2 column-1 English Notes glosses by 3 lines total
  (warm-winter 8→6, LINE 7→6; all facts kept, target text untouched),
  shifting the last paragraph up 78.3px: last line now ends y=2476,
  「了。」 wraps to (88.0, 2512.68) inside column 1, as in the core.
  Only p2-life.svg changed; the other 7 SVGs are byte-identical to
  build 3. `.text.md` re-exported from the build-4 SVGs (diff vs build 3
  shows only the two gloss strings): 54,809 B, SHA
  `7452fff99a31a5479762e73301cac377c25e0b874c6dd628cf3cd47b87cabfd6`.
- Gates re-run on build 4, all green: run.py TOTAL 150 zero warnings,
  checks.py PASS, freeze baseline 8/8, freeze diff rc=1 ADJUDICATED
  PASS (added CJK still only 英/語 9+9), p8 extract 150/150 + compare
  CLEAN, occlusion 0 flags, boxtitle 49 titles / 782 body lines /
  0 DEFECT / 0 OBSERVE, spill 0 SPILL / 155 OBSERVE (same non-spill
  class as the core's 152).

## Render (build 4) + PDF gates

- Lock re-acquired by the polling driver at 15:32:37Z (pid 28392,
  1575 MB available) after queueing behind fix-zh-cn, fix-ko, core-nl,
  fanout-zh-tw-it, fix-pt, fanout-zh-tw-ko, en-zh-cn, fanout-zh-tw-de,
  fix-zh-tw-es and fanout-zh-tw-it; RENDER-CHAIN-OK, lock released
  15:39:18Z.
- Print `Lucerna-VOL8-zh-tw-en.pdf`: 12,082,075 B, SHA-256
  `aa0bd0f236cdfadd982c53f1dd981ed578dece622f8d22440c21331b313aa1ab`,
  8 pages, 1462.5×2025 pt.
- Web `Lucerna-VOL8-zh-tw-en-web.pdf`: 2,191,145 B, SHA-256
  `eca3aec24037b03aace887a952c54ffe9e28a363543e39052e5617dc64f3a697`,
  8 pages, 1462.5×2025 pt.
- Font minima (PyMuPDF, both PDFs): per-page [12.0, 11.62, 11.62, 11.62,
  11.62, 12.75, 11.62, 9.75] pt — identical to the core; 0 spans below
  the 9.75 pt W50 floor; P8 min 9.75 / max 34.5 pt.
- pdftotext print vs web: IDENTICAL, 114,109 bytes each.
- P2 card re-rendered from build 4 and visually re-checked: headline
  clean ("12月還穿短袖，冬天去哪了", nothing after it), the last
  paragraph ends complete ("…都已經漲過了。") at the column foot, both
  shortened Notes boxes fit inside their boxes with all facts, the
  「填一填」 section still starts in column 3 (D6 check unchanged),
  weather box （待補） and 2-line 「你呢？」 para intact. All other
  pages' cards are unchanged from the build-3 check (only p2-life.svg
  changed).

## Blocker — RESOLVED

- RENDER DONE (build 4, above). No remaining blocker in this edition.

## Verdict

**Verdict: READY FOR INDEPENDENT PROOFREAD** — text proofread 0 defects,
visual 8-card check complete (1 defect found and fixed in Fix 3, P2
re-verified clean), all build-4 gates green, print + web PDFs rendered
and verified (8 pages, font minima = core, print/web text identical).
