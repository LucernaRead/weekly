# FIX-LOG — 2026-w51-ru-en (fix round 1, 2026-12-07)

## F1 — ex. 15 note untranslated (found in self-proofread round 1)

- Finding: the registry note for ex. 15 was `11 дней`, carried over
  unchanged from the core, while every sibling quantity note was
  translated (`34 площадки` → `34 venues`, `16 медалей` → `16 medals`,
  `44,66 секунды` → `44.66 seconds`). Caught by the independent
  registry-note scan (all notes must carry an English gloss: `X = ...`,
  `X → Y`, or a translated value); the freeze-diff adjudication could
  not catch it because the string is identical in core and edition.
- Fix: `content12.py:235` — `e.ex("B1", "Multiple choice", "B",
  "11 дней", ...)` → `"11 days"`. Scoped to the `e.ex` line only; the
  article's `11 дней` (line 164) is target text and is untouched.
  Map record: `map.json` scoped entry `["11 дней", "11 days",
  "content12.py", 1]` (13 scoped entries total).
- Re-verification after the fix (all green):
  - run.py rc=0, TOTAL 150 (A2 41 / B1 84 / B2 25); flow ends identical
    to the pre-fix build (P5-ex still col 2/3 y=2594 — no reflow; only
    p8-test.svg changed, all other SVGs byte-identical).
  - freeze.py baseline 8/8 byte-identical.
  - freeze.py diff adjudicated: bad_removed=0, bad_added=0 (added Latin
    381 → 382 — the single new string is `11 days`).
  - p8.py compare vs core: CLEAN, 150/150, keydiff=[].
  - checks.py PASS (golden quotes 2×, footer ×8, TO-FILL 10,
    page lines 8/8).
  - Three-way key check PASS (registry vs core 149/150 — only #150
    translated label; registry vs printed 149/149; key-in-article 150).
  - Re-rendered under the lock (render.py rc=0, webpdf.py rc=0);
    pdftotext print vs web byte-identical (58,895 B).
  - occlusion_audit.py: selftest OK, 0 flags.
  - Junction-spacing check: 136 space-intended junctions, min rendered
    gap 4 px, 0 below 1 px — PASS.
  - P8 last baseline y=2547.3 (`120. B — 10 January`), 48.7 px above
    the footer hline at 2596 — unchanged by the fix.
  - `.text.md` re-exported: 65,341 B, sha256
    `d00cf02e19abb21231d471815c4a8946048c48febd1203b2cdf94a9de3e4db94`;
    `11 days` appears at ex. 15 and in the Page 2 answers.
- No other defects found in round 1.

# FIX-LOG — 2026-w51-ru-en (fix round 2, 2026-12-08)

## F2 — ru palladium date correction (cascade fix from core-ru)

- Finding: the P6 feature article (first paragraph, last sentence)
  carried the old wording `Работа вышла 2 декабря в журнале Nature
  Communications.` — wrong: the paper was published 11 September 2026
  (DOI 10.1038/s41467-026-77431-1); 2 December is the Skoltech news
  day. The core (`core-ru/content56.py:130`) and the published sibling
  `2026-w51-ru-nl` already carry the new wording; this edition's
  round-1 independent FINAL predates the fix, so a fresh independent
  proofread (round 2) is still required after this fix.
- Fix: `content56.py:130` — the trailing sentence of the P6 first
  paragraph changed verbatim to `О работе сообщили 2 декабря: она
  вышла в журнале Nature Communications 11 сентября.` (verified
  byte-identical to core-ru and ru-nl line 130 before rebuilding).
  `content56.py` sha256 `75ae3f1e…` → `805426f453cfe9f2aed35fc074d53f9e8d76ff67fbe32507de01b78e68ba57fb`.
  The sentence occurs exactly once in the edition; no other content
  touched.
- Reflow (contained in the P6-main flow): the longer sentence wraps to
  3 lines instead of 2; the article gains one line in column 1 and one
  line in column 2, ending at y=985.1 (was 948.6, bottom 1180); the
  gloss stays at its fixed column-3 position (y=238.5/297.95,
  byte-identical); flow end P6-main col 2/2 y=387, P6 chart ends 1794,
  P6-ex y=2248 — all identical to the pre-fix build. All other flow
  ends identical (see build.log). Only `svg/p6-razbor.svg` changed
  (`7a8b8658…` → `3c08309a…`); the other 7 SVGs are byte-identical.
- Re-verification after the fix (all green):
  - run.py rc=0, TOTAL 150 (A2 41 / B1 84 / B2 25); zero FLOW OVERFLOW /
    HEAD TOO WIDE; registry byte-identical to the original build.
  - freeze.py baseline 8/8 byte-identical.
  - freeze.py diff vs core adjudicated: bad_removed=0, bad_added=0
    (added Latin 382, added CJK 50 U+3000 — back to the KIT numbers;
    the +1 palladium fragment from round 1 is gone).
  - freeze.py diff before → after (pre-fix build-copy SVGs vs new
    SVGs): P1–P5, P7, P8 +0/−0; P6 only +11/−2 strings — removed
    `Nature Communications.`, `Работа`; added `О`, `работе`,
    `сообщили`, `: `, `она`, `Nature`, `Communications 11 `,
    `сентября`, `.`, ` ` ×2. Every change is a fragment of the one
    sentence.
  - p8.py extract 150/150; compare vs core CLEAN, 150/150, keydiff=[].
  - checks.py PASS (golden quotes 2×, footer ×8, TO-FILL 10,
    page lines 8/8).
  - Three-way key check PASS (registry vs core 149/150 — only #150
    translated label; registry vs printed 149/149; key-in-article 150).
  - Re-rendered under the render lock (render.py rc=0; lock held
    06:32:09Z, released after render + webpdf); print PDF slimmed:
    fat 19,705,162 B → jpeg_passthrough.py A4×150 q80 → 724,706 B →
    font_dedup.py → 678,365 B, sha256
    `55572017616b88cc528d75cbb02192d3067e99e1d6feb94708db1ca9e97f942c`;
    slim text layer byte-identical to the fat PDF's.
  - web PDF via tools/webpdf.py rc=0: 2,785,282 B, sha256
    `e93048b664a87565d862b3f5c57b4e34977e2bc969c5c37a9deb01208b1e76d6`,
    58,945 text bytes.
  - pdftotext print vs web byte-identical (112,783 B layout;
    58,945 B plain).
  - `.text.md` re-exported: 65,389 B, sha256
    `a17edfd8777973315492ed15769c35279f6017df9c49b3f6eb58bf08f8b5dec9`;
    diff vs pre-fix text.md is exactly one line (469, the palladium
    paragraph). ABSTRACT.txt unchanged (372 B, `c954e6ef…`).
  - NEW sentence verified verbatim in `.text.md:469` and in both PDF
    text layers (layout-wrapped across lines 521/522/524); OLD
    sentence absent from all edition content (only remaining mention
    is the historical note in `proofread-round1-independent.md:207`).
  - occlusion_audit.py: selftest OK, 0 flags.
  - Junction-spacing check: 137 space-intended junctions (was 136;
    +1 is the new sentence's junction), min rendered gap 4 px,
    0 below 1 px — PASS (histogram otherwise identical to round 1).
  - dump_cjk.py: 75 hit lines, all U+3000 separators only.
  - boxtitle_check.py: 71 titles, 705 body lines, 1 DEFECT + 1 OBSERVE
    — both inherited from the core, unchanged from round 1 (P5 title
    +40.3px, verified same-shape as core in round 1; P1 +16.7px).
  - spill_sweep.py: 35 boxes, 198 candidates, 0 SPILL, 198 OBSERVE.
  - P8 last baseline y=2547.277 (`120. B — 10 January`, 13pt) measured
    on the SVG `<text y>` AND on the slim print PDF span origins
    (2547.28), footer hline 2596, 48.7 px clearance — unchanged.
  - P6 card visually inspected: new sentence reads cleanly at the end
    of paragraph 1; reflow tidy, no overlap, no clipping.
- No other defects found in this fix round. Ready for independent
  proofread round 2.
