# Self-proofread — build 5 (fix5) — 2026-w51-es-ru

- Edition: 2026-w51-es-ru (Spanish target, Russian reader-native), build 5
- Proofreader: fix agent (built build 5), session 88f63c49
- Date: 2026-12-08
- Scope: verify the four round-2 fixes (F2, F3, F4, F5) on the shipped
  build-5 artifacts; F1 is adjudicated systemic, not an edition defect,
  and was deliberately not touched (see WEEKLY-KIT.md §5 item 8).
- Scratch/logs:
  `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-ru-r2-dec08/`

## 1. F4/F5 — corrected notes, verified in source, registry, text, SVG, card

- Q45 (content34.py:106): "Подлежащее + глагол-связка + именная часть +
  время". Q135 (content8.py:65): "Время + глагол-связка + подлежащее".
  Both are correct Russian analyses: "será"/"es" are copulas (no direct
  object); "Capital Europea de la Cultura" is the predicative
  (именная часть сказуемого); "El sábado" is a time adverbial and
  "la gala" the subject.
- Registry (`registry.json` lines 360, 1080) carries the corrected notes.
- `2026-w51-es-ru.text.md` lines 1173 and 1353 carry the corrected notes,
  at the same lines the round-2 proofreader cited. Neighbour notes
  checked intact: 44 "Подлежащее + глагол + время", 133 "Время — в
  начале", 134 "Сначала время", 136 "Вопросительное слово — в начале".
- "дополнение": 0 hits in the registry, 0 in the text.md, 0 in the
  edition `.py` files, 0 in `translations.py`/`map.json`.
- Rendered P8 card viewed (crops `p8-note45.png`, `p8-note135.png`):
  both entries still 2 lines, notes complete, no overlap with the next
  entry. P8 bottom viewed (`p8-bottom.png`): answers end with 150.
  "✓ См. образец в разделе H на этой странице (99 слов)" above the
  footer; footer clean.
- Only `content34.py` and `content8.py` were edited (mtimes 10:38:35Z);
  no other source file touched. The text.md byte delta vs build 4
  (+21 bytes) equals exactly the two note deltas (+18 for note 45, +3
  for note 135), so no other text changed. TO-FILL still 19 occurrences,
  verbatim. ABSTRACT.txt unchanged (SHA `5d1eac78…c93d5`).

## 2. F2 — corrected checker, genuinely passing

`three_way_check.py` (build scratch) now tests the Russian type
"Дополнить предложения" and prints actual counts. Re-run on build 5
(`three_way5.log`): (a) 147/150, diff only [137, 138, 150] (known,
legitimate); (b) printed keys 150/150, registry vs printed 150/150;
(c) Дополнить предложения 47 items, 32 alpha first word, 0 missing;
all types 133 alpha, 0 missing. These match the independent
proofreader's corrected re-run exactly. The note-strip fix (35 notes
contain " — ") was not touched; (b) 150/150 confirms it still works.

## 3. F3 — KIT freeze total corrected

KIT §3 now says 137, and the build-5 freeze-diff re-run measures 137
(p1 10, p2 10, p3 5, p4 7, p5 11, p6 1, p7 25, p8 68; added CJK 13).
Per-page numbers match the proofreader's build-4 re-run except p8
strings +1003 (was +997) — the extra 6 are the re-split runs of the
two corrected notes; the added-Latin count on p8 is unchanged at 68.

## 4. Gates re-run on the shipped build-5 artifacts

- run.py: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; P8-keys 2550/2560.
- freeze baseline: 8/8 byte-identical, core integrity confirmed.
- freeze diff: 137 added Latin strings (see §3).
- p8 extract: 150/150 edition and core. p8 compare: CLEAN, missing=[],
  extra=0, keydiff=[137, 138]. (First invocation missed `--total 150`
  and errored rc=2 — my CLI mistake, not a product issue; re-run with
  `--total 150` gives rc=0, CLEAN.)
- occlusion_audit.py: selftest OK; edition 0 flags, core 0 flags, NEW 0.
- boxtitle_check.py: 0 DEFECT, 2 OBSERVE (inherited in class from core).
- spill_sweep.py: 0 SPILL (136 OBSERVE).
- style_check.py: rc=0; badges 138, no mismatches; CJK 0; P8 min font
  10.12 pt.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- P8 last baseline re-measured from PDF span origins: 1904.8 pt = SVG y
  2539.7, footer hline 2596 → 56.3 px clear (identical to build 4).
- PDF text identity: plain (57,576 B) and `-layout` (120,570 B)
  byte-identical across print, web, print-fat, web-fat.
- Slimming: print 1,779,974 → 521,147 (jpeg_passthrough) → 390,048 B
  (font_dedup; 12 CJK subsets → 4 fonts); web 566,201 → 429,527 B
  (flate_to_jpeg). Print under 1 MB. P7 full-width parens
  "（ejemplo, escrito por la redacción）" visually verified rendering
  after font_dedup (crop `p7-parens.png`).
- No edition-local checks.py exists for es-ru and none in tools/ or
  builder scratch (confirmed again); no checks.py PASS is claimed.
- Only the p8 SVG changed build 4→5 (`c55108e2…`); p1–p7 byte-identical.
- KIT §9 SHAs/sizes cross-checked against `build5-sha.txt`: all match.

## 5. F1 — not fixed, by adjudication

The `.text.md` export header is unchanged from build 4 (same
production-process sentences and "## Page PN" headings). This is the
shared `export_text_fanout.py` template, byte-identical in every es/it
sibling; rewriting this edition's header would diverge it from the
template. Recorded as a systemic template observation (KIT §5 item 8,
FIX-LOG.md "Not fixed"), not counted as a defect, not blocking.

## 6. What was NOT done

- No git commands, no commit, no push, no `lint --write`, no Discord.
- No other edition, week, or the core touched. The core SVGs were
  re-hashed by the freeze baseline and are unchanged.

**Verdict: FINAL — zero findings.**
