# FIX-LOG — 2026-w51-ru-fr (fan-out from core-ru)

All fixes are render-path size changes only. No Russian source text was changed;
no French explanation text was changed. Applied 2026-12-07 (UTC) in both the
edition dir and the scratch build copy, then rebuilt (TOTAL 150, 0 warnings).

## FIX1 — P1 box title «НЕДЕЛЯ В ЦИФРАХ　EN CHIFFRES» overflows box

- Tool: `boxtitle_check.py` on the v1 SVGs: P1 [TITLE] `EN CHIFFRES` over
  **+7.4 px (right)**; core −18.0.
- Cause: the French addition made the title too wide for the 422.5 px box
  (ink 410.7 px at 23 pt, drawn at x+18 → right edge 428.7 > 422.5).
- Fix: `content12.py` — `f.box(..., tsize=22)` (was default 23). Ink at 22 pt
  is 393.1 px → right edge 411.1, clears the box by ~11.4 px.
- Re-verified: boxtitle v2 run 0 DEFECT.

## FIX2 — P5 title «ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО» overflows cream box

- Tool: `boxtitle_check.py` on the v1 SVGs: P5 [TITLE] `КТО` over
  **+40.3 px (right)**.
- Pre-existing core defect, NOT a fan-out regression: running the tool on
  core-ru directly also flags the same line (+40.3 px), and the core's rendered
  P5 card was visually confirmed — the final «КТО» hangs ~40 px past the cream
  box's right edge onto white paper. The ru-es edition has the identical defect.
  The tool's `core=-78.0` reading is a fallback mis-pairing (the core title is
  split into runs, so the title-head match fails).
- Cause: title ink 439.4 px at 24 pt in a 422.5 px box, drawn at x+22.
- Fix: `content56.py` — title size 24 → **21 pt**. Ink at 21 pt is 384.6 px →
  right edge 406.6, clears the box by ~15.9 px. (22 pt would still be ~2.4 px
  over.) Text unchanged.
- Re-verified: boxtitle v2 run 0 DEFECT.
- **REVERTED 2026-12-07 — see «REVERT FIX2» below (coordinator ruling:
  observe-do-not-fix, matching core + ru-es/ru-de).**

## FIX3 — P6 box title «ЗА И ПРОТИВ　POUR ET CONTRE» overflows box

- Tool: `boxtitle_check.py` on the v1 SVGs: P6 [TITLE] `POUR ET CONTRE` over
  **+19.4 px (right)**; core −22.0.
- Cause: the French addition made the title too wide (ink 419.2 px at 24 pt,
  drawn at bx+22 → right edge 441.2 > box 422.5).
- Fix: `content56.py` — title size 24 → **22 pt**. Ink at 22 pt is 383.5 px →
  right edge 405.5, clears the box by ~17 px. (23 pt would still be ~0.8 px
  over.) Text unchanged.
- Re-verified: boxtitle v2 run 0 DEFECT.

## D2 junction check — no fix needed (adjudicated 2026-12-07)

- `junction_check.py` measured 126 Latin↔Cyrillic junctions on the edition
  SVGs (PIL ink boxes); 4 read under 4 px:
  - P3 y=369.9 `XVIII ` | `века` −0.40 px
  - P3 y=622.8 `— XXVI ` | `зимний` 0.00 px
  - P6 y=403.9 `IX–XIII ` | `веков` 3.00 px
  - P7 y=1546.9 `GTA VI ` | `и` 3.80 px
- All 4 are frozen core Russian body text, byte-identical in position to the
  core-ru SVGs (verified element-by-element: same x/y/font/size). Crops of the
  CORE's rendered cards at all 4 junctions were viewed: all show clear, normal
  word spaces («XVIII века», «XXVI зимний», «IX–XIII веков», «GTA VI и»).
- Conclusion: the sub-4 px PIL readings are integer-getbbox rounding noise;
  the D2 fix already in this svglib (unkerned run measurement) is working.
  No D2/D3 port needed, no source-text change. All French-explanation junctions
  measure ≥4 px. (The junction script exits rc=1 on its <2 px PIL threshold —
  the threshold, not the render, is what fails.)

## Freeze-diff adjudication — 2026-12-07 (v2 SVGs)

- `freeze.py diff` core vs edition: added CJK 51 (all U+3000 ideographic
  spaces), added Latin 380 (all French explanation layer).
- Adjudicator (`scratch/adjudicate_w51.py`, adapted from the ru-es one):
  **bad_removed=0** — no Russian body text was removed.
- **bad_added=9, a4_only=4 — all adjudicated NOT blocking.** Every one is a
  fragment of the P8 Morozko image caption, verbatim from `content8.py`:
  «Морозко»: иллюстрация Ивана Билибина, 1932 год. Зимняя сказка — к
  декабрю. / Иллюстрация: Иван Билибин — общественное достояние
  (Wikimedia Commons). The image is drawn by the same conditional code with
  the same asset (`morozko.jpg`) because the French answer notes end higher
  (keys end y=2203 vs core y=2346), leaving room; the core skips it for lack
  of room. Same situation as the W50 ru-fr edition (recorded in its KIT).
- `p8.py compare --total 150`: CLEAN (150/150, missing=[] keydiff=[]).

## P8 last-baseline measurement (acceptance measure, not the flow cursor)

- Flow cursor for P8 keys is y=2203.08 — NOT the acceptance measure.
- Last printed key baseline on the P8 SVG: **y=2547.28** (ex. 120,
  «120. B — 10 janvier», the last line of its answer column). No non-footer
  text sits below it. Guide is 2560 → **PASS, 12.7 px of headroom**.
- Morozko image ends y=2544.68; its caption's last baseline is 2524.53.
- (Re-verify against the rendered P8 card after the render completes.)

## REVERT FIX2 — P5 title «ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО» back to 24 pt (2026-12-07, coordinator ruling)

- The 24 → 21 pt shrink (FIX2 above) is REVERTED: `content56.py:51` title
  size 21 → **24 pt**, matching core-ru exactly (code identical to the core
  modulo the comment). Title text unchanged (it never changed).
- Ruling: the +40.3 px overflow past the cream box edge is a PRE-EXISTING
  CORE defect (present in the FINAL core at 24 pt and in siblings ru-es,
  ru-de), adjudicated TWICE as observe-do-not-fix (ru-es independent
  proofreader: "verified, inherited, observe-do-not-fix is correct"; ru-de
  builder: "Russian text frozen, so neither was changed"; W50 precedent:
  fixing it would alter frozen Russian target geometry). The unilateral
  shrink broke family consistency and deviated from the core's frozen
  geometry.
- Rebuilt + all gates re-run 2026-12-07 ~19:06–19:12 UTC (scratch
  `scratch-fix-ru-fr-p5title-dec07`): run.py TOTAL 150, 0 warnings;
  gates.py 17/17; freeze baseline 8/8; freeze diff adjudicated (see below);
  p8 extract 150/150 core + edition, compare CLEAN; occlusion 0 flags;
  spill 0; print vs web text byte-identical (plain + layout).
- boxtitle: P5 [TITLE] DEFECT +40.3 px is BACK — the CORRECT outcome under
  observe-do-not-fix (visually confirmed on the new P5 card: the final
  «КТО» hangs ~40 px past the cream box edge, exactly as on the core's P5
  card). The tool's `core=-78.0` reading is the known fallback mis-pairing
  (the core title is split into runs, so the title-head match fails); the
  defect is inherited, not new. P1 [BODY] observe +16.7 px inherited from
  core, unchanged. FIX1 (P1) and FIX3 (P6) untouched and still in force.
- Only p5-molodezh.svg changed (7/8 SVGs byte-identical); the P5 title
  element is now byte-identical to the core's (24 pt, x=1475.6, y=738.5).
- New product SHAs: print 19,709,079 B
  `519213fd021914f2547b370a4f464e67a7c5cca6e4d37978865ee5ae5febe84e`; web
  2,789,256 B
  `746859162cb33267484ccfb21f2cf47d2aff0e4784128ad8d8bf2e876675f9fa`.
  .text.md (65,251 B, `1e1fc80c…`) + ABSTRACT.txt (442 B, `56c503ad…`)
  unchanged.
- .text.md: the v1 export (288 blocks) REMAINS the accurate one. A fresh
  re-export from the reverted build is 287 blocks and differs from v1 ONLY
  by the missing `### ЗА И ПРОТИВ · POUR ET CONTRE` header (P6 title at
  22 pt is below ru_textmd.py's 24 pt `###` floor; the header is on the
  page). The P5 title at 24 pt is back above the floor and present in the
  fresh export. No re-export done; text content otherwise byte-identical.
- Freeze-diff note: vs the CURRENT core, bad_removed=5 / bad_added=1 /
  a4_only=1 on P6 — all fragments of the core's newer palladium sentence
  («О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября»), a separate core fix + cascade that has not
  landed in this edition yet (the edition still carries the older «Работа
  вышла 2 декабря…»). NOT a regression from this revert (P5 diff identical
  to the pre-revert run: +36/−124; total added CJK 51 unchanged; added
  Latin 381 vs 380 before — the +1 is on P6, from the core palladium
  re-wrap, not from the P5 title). The remaining
  bad_added=9 + a4_only=4 on P8 are the Morozko caption fragments,
  adjudicated before. bad_removed caused by the revert itself: 0.

## CASCADE FIX — ru palladium date correction + P7 gloss fix (2026-12-08)

- Round-1 independent proofread (2026-12-07, `proofread-round1-independent.md`)
  verdict: NOT FINAL — 1 issue (P7 gloss lone-«?» orphan); palladium date
  noted separately as a known cascade pending, not counted in the verdict.
  This fix lands both items. No third issue: round-1's only issue IS the
  P7 gloss fix below.
- **FIX-A — P6 palladium date (`content56.py:130`).**
  - OLD: «Работа вышла 2 декабря в журнале Nature Communications.»
  - NEW: «О работе сообщили 2 декабря: она вышла в журнале Nature
    Communications 11 сентября.»
  - Verbatim source: core-ru `content56.py:130` and published sibling
    ru-nl `content56.py:130` agree byte-for-byte; the edition line is now
    byte-identical to both (`cmp` verified). Facts: paper published
    11 Sept 2026 (DOI 10.1038/s41467-026-77431-1); 2 Dec is the Skoltech
    news day.
- **FIX-B — P7 gloss orphan (`content7.py:70`, errs clinic item 2).**
  - OLD gloss: ««На каток» — où aller ? «На катке» — où ?» — the trailing
    «?» wrapped alone onto its own line (SVG `p7-yazyk.svg` y=627.04,
    lone-«?» element; card crop `p7-katok2.png` in round-1 scratch).
  - NEW gloss: ««На каток» — où aller ? «На катке» — où être ?» — the
    W50 ru-fr wording (`2026-w50/2026-w50-ru-fr/content7.py:70`,
    byte-identical line). Only the French explanation layer changed;
    Russian body text untouched.
  - Re-verified on the new card: line 1 «…— où aller ? «На катке» — où»,
    line 2 «être ?» — two tokens, no orphan
    (`scratch-fix-ru-fr-cascade/p7-katok2.png`).
- **Rebuild (scratch `scratch-fix-ru-fr-cascade`, 2026-12-08).**
  - `run.py` in the scratch copy only: TOTAL 150 (A2 41 / B1 84 / B2 25),
    0 warnings / 0 FLOW OVERFLOW / 0 HEAD TOO WIDE. Only `p6-razbor.svg`
    + `p7-yazyk.svg` changed (6/8 byte-identical); the two changed SVGs
    were copied into the edition dir.
  - Render under the render lock in the edition dir (claimed
    2026-12-08T06:36:31Z after 67×5 s tight polls, ~5.5 min queue behind
    ru-ko + ru-en cascade renders; released 06:37:21Z; available memory
    1,229 MB):
    `render.py` rc=0, `webpdf.py` rc=0. Only p6/p7 cards changed (6/8
    byte-identical by SHA-256).
  - Print PDF slimmed: fat CairoSVG render 19,709,122 B →
    `jpeg_passthrough.py` 728,666 B → `font_dedup.py` **682,326 B**
    (< 1 MB). Slim text layer byte-identical to the fat original
    (plain + layout, `pdftotext`); fat original kept at
    `scratch-fix-ru-fr-cascade/Lucerna-VOL8-ru-fr-FAT.pdf`.
  - `.text.md` re-exported in scratch (287 blocks — drops the
    `### ЗА И ПРОТИВ · POUR ET CONTRE` header below ru_textmd.py's 24 pt
    floor, the known artifact); the shipped file was instead patched with
    ONLY the two fixed lines (65,305 B, header retained). Fresh-export
    diff vs patched file: only the two header lines.
  - New SHAs: print 682,326 B
    `3a7783dd3adf788a04c5488182f5a64d1261ec0afde51861d5fc3ec921e57456`;
    web 2,789,235 B
    `930cf45329b5bf9dafd40c8677668f62ccdd024caeaa910d29156d52156c8208`;
    `.text.md` 65,305 B
    `9992df6b1295c858933598b29833e22c2a7849d15ef8b2b7ec47c60b93a0e5d1`;
    ABSTRACT.txt unchanged (442 B, `56c503ad…`).
- **Gates re-run after the fix (all green).**
  - `gates.py` (edition-local): 17/17 PASS.
  - `occlusion_audit.py`: 0 flags (selftest OK).
  - `boxtitle_check.py`: 2 DEFECT, same values as before — P5 TITLE `КТО`
    +40.3 px and P1 BODY `2026 ` +16.7 px, both core-inherited,
    observe-do-not-fix (run with core=None, so both read DEFECT; the
    round-1 proofreader verified both against core-ru directly).
  - `spill_sweep.py`: 0 SPILL (35 boxes, 200 candidates).
  - `p8.py extract`: 150/150 core + edition; `compare --total 150`: CLEAN.
  - `freeze.py baseline`: 8/8 byte-identical, core integrity intact.
  - `freeze.py diff` + adjudication: added CJK 51 (all U+3000), added
    Latin 381; **bad_removed=0** — the P6 palladium drift is gone (P6
    section has no flags). bad_added=10: 9 P8 Morozko-caption fragments
    (adjudicated before, not blocking) + 1 new ('7', 'être ?') — the
    expected fragment of the gloss fix itself (the adjudicator's map
    still carries the old gloss wording, so it cannot match it; the
    string is verbatim from `content7.py:70`, byte-identical to W50).
    a4_only=4: the same Morozko fragments as before.
  - D2 junction scan (`junction_check.py`): same 4 known sub-4 px
    junctions as before (`XVIII века`, `XXVI зимний`, `IX–XIII веков`,
    `GTA VI и`) — all frozen core Russian body text, integer-getbbox
    rounding noise, previously adjudicated; the P6 junction moved
    y=403.9 → y=440.4 with the palladium re-wrap (same text, same
    3.00 px reading).
  - P8 last baseline (true measure, SVG `<text y>`, footer excluded):
    **y=2547.28** (ex. 120 «120. B — 10 janvier»), guide 2560 —
    unchanged, 12.7 px headroom.
  - Print vs web text: byte-identical (plain + layout). TO-FILL ×10 in
    the print text layer.
  - Both fixes verified verbatim in the rebuilt `.text.md` + both PDF
    text layers (layout mode): palladium sentence complete across
    lines 524–527; gloss «…où être ?» present; old wordings absent
    (0 occurrences in both layers).
  - P6 card crop (`p6-palladium2.png`) viewed: new sentence renders
    cleanly, no overflow.
- WEEKLY-KIT.md §3 updated to the new SHAs/sizes; §6 P6 contents line
  corrected (announced 2 Dec, published 11 Sept); gates table + status
  updated. Builder self-check written as
  `proofread-round2-builder-selfcheck.md` (NOT independent, NOT FINAL).
  A fresh independent proofread (round 2) still to be dispatched by the
  coordinator. No commit, no push.
