# FIX-LOG — 2026-w51-ja-fr (fan-out build, 2026-12-07)

Build log for the French-reader fan-out of the W51 Japanese core.
Source: `production/2026-w51/core-ja/` (round-4 FINAL, 0 issues).
Reference for layout/translation patterns only:
`production/2026-w50/2026-w50-ja-fr/`. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ja-fr-dec07/`.

## Build sequence

1. **Fan-out mechanism.** Whole core-ja tree copied (excluding `svg/`,
   `cards/`, `__pycache__/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`, PDFs,
   `.text.md`, `proofread-round*.md`, core `FIX-LOG.md`); AST
   position-precise replacement of explanation-layer literals only;
   frozen roles (`level`/`body`/`lefts`/`rights`/`keys`/`title`/
   `byline`/`caption`/`box-item`) never touched. Furniture from W50
   ja-fr, VOL.7→VOL.8.
2. **Translation inventory.** 1436 literals in the core; 474 unique Han
   literals in translatable roles. Reuse from W50: 75 identical strings
   (W50 French values); leave 71 (Japanese target content/furniture);
   fresh 328, of which 155 need French translation. `translations.json`:
   239 entries.
3. **Multi-role fix.** First apply missed 255 role-literals (a string
   can appear under several AST roles). Fixed by entering literals in
   every reachable category (`造句`/`单选`/`翻译`/`写作` in both `typ`
   and `instr`; 4 golden-phrase sentences in both `var` and `key`;
   3 「你呢？…」 strings in `common`) and tolerating the already-
   replaced `写作` literal in the content8 check. Final apply:
   replaced=466, missing-role-literals=255, problems=0;
   `verify_fanout_ja.py fr` problems=0.
4. **First build (stale, superseded).** Render lock claimed 20:33 UTC;
   `run_build.py --steps run,render` rc=0; print PDF slimmed
   14,905,628 → 9,596,563 (passthrough) → 806,593 B (font dedup).
   BUT `run.py` showed 4× FLOW OVERFLOW in `[P8-keys]` col 3 (end
   y=2569 vs bottom 2540). Outputs discarded, never reported.
5. **P8-keys overflow fix.** Faithful flow simulator reproduced the
   real end-y exactly (advance per para =
   `size + nlines*size*lh + gap`; whole paras jump columns unsplit).
   Round 1: 3 shortenings saved 3 lines but end-y stayed 2569
   (break-point shift). Round 2: 14 more shortenings; total answer
   lines 169→158; sim end-y 2457; real `run.py` in a scratch copy
   confirms TOTAL 150, 0 warnings, P8-keys ends y=2457. Shortened
   notes: Q21, Q22, Q23, Q59, Q60, Q81, Q87, Q98, Q110, Q112, Q114,
   Q115, Q116, Q118, Q119, Q120, Q137 (French answer notes only;
   Japanese content and layout code untouched).
6. **P7 teaser fix.** Teaser ended 2580.46 (past the 2560 guide);
   cause was exactly one extra wrapped line in error-clinic item 3.
   Shortened 「Relie les adjectifs en い avec la forme en て.」 →
   「Mets les adjectifs en い à la forme en て.」 Teaser now ends
   2553.94 (identical to the core).
7. **ABSTRACT.txt** written (302 B, French single line, practice
   framing, no ASCII double quotes).
8. **Second build (final artifacts).** Render lock claimed 21:30:56 UTC
   (tight 1 s claim loop; heavy contention that night — five other
   holders in the hour before); `run_build.py` rc=0, TOTAL 150, 0
   warnings; print PDF 806,135 B; lock released; SVGs + cards + print
   PDF copied into the edition dir. Web PDF via `tools/webpdf.py`
   (2,383,984 B, 52,813 text bytes) under a second lock claim; `.text.md`
   exported (54,952 B, 3864 lines).
9. **Core r4 caption sync.** At 21:22 UTC — after this edition's last
   apply — the core's round-4 fix changed the P1 cinema caption
   客席→外観 and `assets/CREDITS.md` "Cinema auditorium" → "Cinema
   facade (exterior)" (the photo is the facade, not the seats). The
   freeze diff caught it (added CJK 客/席). Fixed: surgical
   replacement in `content12.py:122` + verbatim copy of the core's
   current `assets/CREDITS.md`; re-verify problems=0; full re-render
   (the 21:30 build above is the post-sync build; the pre-sync build's
   outputs were discarded). Freeze diff added CJK dropped 27 → 25.
10. **Gates.** All re-run on the final artifacts — see WEEKLY-KIT.md
    §8 (13 gates in `gates_post_ja.py` ALL PASS; freeze baseline 8/8;
    freeze diff adjudicated; p8 extract 150/150, compare CLEAN
    keydiff=[137,138,139,140] as designed; checks + bandscan adapted
    and identical to the core; P8 last baseline y=2531.98; D2 minimum
    ink gap -1.32 px, identical to the core).
11. **Self-proofread round 1.** All 8 cards read visually; all 150
    keys checked; all headline facts re-checked against fresh live
    sources; all 18 weekday-carrying dates re-verified with `date -d`;
    French layer read in the cards. **Verdict: FINAL — 0 issues**
    (`proofread-round1.md`).

## What was NOT done

- Nothing committed or pushed. Nothing under `production/2026-w50/`,
  `issues/`, `covers/`, or `index.json` touched. No content changed
  besides the French explanation layer (plus the core-r4 caption /
  CREDITS sync, §9 above).
- No TO-FILL slot filled; all 5 stay boxed and unfilled.
- No Japanese target content changed (frozen roles byte-identical to
  the core, verified).

## Status

All gates green on the final artifacts; self-proofread round 1 FINAL
with 0 issues. The edition is ready for the coordinator's next step
(insert + commit + push is the coordinator's job, not this build).

---

## Cascade — Kiyomizu watermark re-fan-out (2026-12-07)

Fix agent: cascade agent, independent of the round-2 proofreader.
Trigger: round-2 proofread (`proofread-round2.md`, Verdict: NOT FINAL —
1 issue: the P3 Kiyomizu photo carries the phone watermark) + the
core-ja round-7 FINAL, which fixed it by cropping the asset.

## Re-fan-out method

Re-ran the original fan-out script (`apply_fanout_ja.py`, copied to
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-ja-fr-dec07/`,
repointed to write into a staging dir there — NEVER into the live
edition dir) against the FIXED core-ja r5 sources with the same
`translations.json`. Result: replaced=466, missing-role-literals=255,
problems=0 — identical to the original apply. Diff of the fresh
staging build vs the live edition: **only
`assets/kiyomizu-red-house.jpg` differs** — the P8-keys shortenings,
the P7 teaser shortening, and the caption sync were all already folded
into `translations.json` / the fixed core, so nothing was lost and no
hand-editing of SVGs or content files was needed. `verify_fanout_ja.py
fr` problems=0.

Copied into the edition dir: the fixed asset (960×668, SHA-256
`4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`)
and the rebuilt `svg/p3-bunka.svg` only. Rebuilt SVGs in a scratch
copy (`run.py`: TOTAL 150, 0 overflow, P8-keys ends y=2457, P7 teaser
2553.94): 7/8 SVGs byte-identical to the shipped ones; only
`p3-bunka.svg` differs, non-image text byte-identical (embedded JPEG
bytes only; placement x=1439.5 y=200 w=422.5 h=290 unchanged).

## Re-render (2026-12-07 22:27–22:30 UTC)

Render lock: contended (fix-it-fr-r2, then cascade-ja-es). 5 s tight
poll; claimed on attempt 60 at 22:27:14Z with 1,493 MB available
(≥500 MB gate). `run_build.py --steps render` rc=0 (build-copy in
scratch; print PDF passthrough 9,594,857 B → font dedup **804,707 B**,
<1 MB); `webpdf.py` rc=0; lock released cleanly 22:30:05Z. Cards +
print + web PDFs copied into the edition dir (all 8 cards verified
byte-identical to the build-copy).

- Print PDF: `Lucerna-VOL8-ja-fr.pdf`, 804,707 bytes, 8 pages,
  SHA-256
  `50ad17bca5d9f3984986c2d35ccee6ada5bede563ddfe8accd5fcd5cab13f208`
  (was 806,135 bytes,
  `76863134502090f381111bdd7f8d0ea1c7dbee864f2bb6adcfd7326eb244a3ca`).
- Web PDF: `Lucerna-VOL8-ja-fr.web.pdf`, 2,371,518 bytes, 8 pages,
  SHA-256
  `a50250bc9fa7eb6f9b67e65b0766cd5a224a6457bfab9e58d3fe5e4bd629b01b`
  (was 2,383,984 bytes,
  `b740737797432ff6a404d4ff827a6e3bd391f86eb1e925aed13d59bb427c980c`),
  52,813 text bytes, print vs web text byte-identical.

## Verification (all on the new artifacts)

**The fix, in print:** P3 card photo region at 2× + bottom strip at
3×: no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no remnant;
temple composition intact. `pdftotext`: "REDMI" 0×.
**Caption still correct:** 「映画館の外観。」 on the P1 card;
`映画館の外観` 1×, `客席` 0× in the print PDF and
`svg/p1-hyoushi.svg` (caption untouched).

**Gates (all green, re-run after the cascade render):**
- `freeze.py baseline`: **8/8 SVGs byte-identical**.
- `freeze.py diff` (core-ja r7 vs this edition): added CJK 25,
  added Latin 416 — identical to the pre-cascade diff; the cascade
  changed no text.
- `p8.py extract`: **150 of 150 noted**; `p8.py compare`: **CLEAN**,
  keydiff=[137, 138, 139, 140] as designed.
- Single-choice key distribution: 64 keys, A24/B23/C17.
- Print/web text: 8/8 pages, posdiff=0, msdiff=0; `pdftotext`
  byte-identical, 52,813 B.
- P8 answer-zone min font 9.98 pt; P8 level chips vs core
  A2 9 / B1 24 / B2 2, identical.
- §1.1 SVG audit: off-palette {}, no gold, 0 stroked rects, VOL.8=10
  (core 10), paper fills ×8, footer '·' 0.
- `spill_sweep.py`: **0 SPILL**. `occlusion_audit.py`: **0 flags**,
  0 new vs core. `boxtitle_check.py`: **0 DEFECT**.
- `ja-fr-checks.py` / `ja-fr-bandscan.py`: identical to the core's
  measurements (8 golden phrases PHRASE 1 each; KINSOKU [];
  『VIVANT』 ink end 221.08 < bar 338, 『鬼滅の刃』無限城編 ink end
  308.0 < bar 338).
- P8 rule: last content baseline y=2531.98 (true SVG `<text y>`,
  footer at y=2624 excluded; PDF span origins confirm 1898.98 pt =
  2531.97 SVG px), inside the 2560 guide.
- All 8 cards read visually; no overflow, overlap, or clipped text.

**Self-proofread round 3** (`proofread-round3.md` in this dir).
**Verdict: FINAL — 0 issues.**

## What was NOT done

- Nothing committed or pushed. Nothing under `production/2026-w50/`,
  `issues/`, `covers/`, or `index.json` touched. No content changed
  besides the Kiyomizu asset crop (plus the KIT §6 dimensions, §7
  round-3 record, §8 gates + new measurements/SHAs, §11 fix 6).
- KIT updated: header core round-4 → round-7, §6 kiyomizu dimensions
  960×720 → 960×668 + watermark observation removed, §7 round-3
  record, §8 render bullet + core r7 SHAs, §11 fix 6.

## Status

The single watermark defect is fixed and verified in the printed
output; all gates are green; the self-proofread is FINAL with 0
issues. A fresh independent round follows this fix per SOP §8.
