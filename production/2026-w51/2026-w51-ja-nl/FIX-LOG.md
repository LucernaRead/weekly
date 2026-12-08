# FIX-LOG — 2026-w51-ja-nl

Fan-out build log: every defect found and fix applied during the build
of this edition (2026-12-07). Core `core-ja` was not modified.

## 1. P8 answers overflow — found in build 1, fixed, rebuilt clean

- **Found:** first `run_build.py` run: `run.py` TOTAL 150 but **6 FLOW
  OVERFLOW warnings on `[P8-keys] col 3`** (y=2551 once, y=2569 ×5;
  flow ended y=2569, bottom 2540). Root cause: `bslib4.py:159` clamps
  the flow y to the bottom on overflow, so keys 145–150 were all drawn
  at the same baseline y=2553.3 — a 6-way pile-up (confirmed in the
  built P8 SVG). Same defect class as W50 ja-nl round 1 (identical
  first-round overflow, y=2569 vs bottom 2540).
- **Math:** each 1-line key costs 29.23 units; 2-line key 44.66;
  separator 30.73. Total cost 5015.7 vs capacity 4×1212 = 4848 →
  excess ~168 units ≈ 11 lines. 25 keys wrapped to 2 lines.
- **Fix:** shortened 14 Dutch P8 notes (15 answer lines; Q63 string
  occurs twice, Q63+Q125). `f.ex()` does not render the note in the
  exercise — the note is only registered and shown in the P8 answers
  list — so shortening notes affects ONLY the P8 answers list, never
  exercise layout. Keys (answers) untouched. Fixes:
  - Q21 `Eindejaarscorrectie: 30.000–60.000 yen minder belasting per persoon` → `Eindejaarscorrectie: minder belasting per persoon`
  - Q22 `Steunbedrag: maximaal zo'n 25.000 yen per persoon per jaar` → `Steunbedrag: tot 25.000 yen per persoon per jaar`
  - Q23 `Het aantal loten van 1 miljoen yen is 1,5 keer zo groot als vorig jaar` → `Loten van 1 miljoen yen: 1,5 keer zoveel als vorig jaar`
  - Q30 `De kanji van het jaar wordt bekendgemaakt in de Kiyomizu-dera in Kyoto` → `Kanji van het jaar: bekendmaking in de Kiyomizu-dera`
  - Q59 `Het gemengde teamtoernooi is nieuw op de Spelen van Los Angeles 2028` → `Gemengd teamtoernooi nieuw op de Spelen van LA 2028`
  - Q60 `Topwedstrijd van speeldag 20: Kobe tegen Yokohama F. Marinos` → `Topwedstrijd speeldag 20: Kobe–Yokohama F. Marinos`
  - Q63+Q125 `China wint het gemengde teamtoernooi voor de 4e keer op rij` → `China wint het gemengde teamtoernooi: 4e keer op rij`
  - Q95 `De toespraak van gouverneur Ueda in Nagoya was op 30 november` → `Toespraak van gouverneur Ueda in Nagoya: 30 november`
  - Q98 `De renteverhoging is nog niet besloten; het plan is alleen doorgegeven` → `Renteverhoging nog niet besloten; plan alleen doorgegeven`
  - Q104 `De meteoren komen uit de richting van de Tweelingen` → `De meteoren komen uit de richting Tweelingen` (scoped so the identical P7 quote translation at `content7.py:123` is untouched — verified intact)
  - Q106 `Het modewoord voor «in woorden uitdrukken» is gengoka` → `Modewoord voor «in woorden uitdrukken»: gengoka`
  - Q110 `De rente die de centrale bank vaststelt heet de beleidsrente` → `De rente van de centrale bank heet de beleidsrente`
  - Q120 `De Japanse kunstschaatskampioenschappen openen op 24 december (do)` → `Kunstschaatskampioenschappen openen 24 dec. (do)`
  - Q128 `De hoofdrol in de live-actionfilm van Mashle is voor Maeda Mackenyu` → `Hoofdrol live-actionfilm Mashle: Maeda Mackenyu`
  - All 15 resulting full answer lines verified 1-line via the flow's own
    `wrap()` (margins +13.8 to +54.6). Notes deliberately NOT touched:
    Q40/41/42/133/135/136 pattern hints, Q137–140 E-section model
    translations. The 14 pairs were appended to `translations.py` (marked
    section) so `verify_fanout.py` still passes.
- **Verified:** re-ran `run.py` in scratch copy: rc=0, TOTAL 150, 0 `!!`
  lines, `flow[P8-keys] ended col 3/3 y=2488 (bottom 2540)` — 52 units
  headroom. Rebuilt (build 2): P8 last baseline y of key 150 = **2472.3**
  (guide 2560), no pile-up (zoom-verified on the card). All 8 build-copy
  SVGs byte-identical to the scratch re-run.

## 2. Render-lock theft during build 1

- **What:** while my `run_build.py` was still running, the lock moved to
  it-fr-w51 (claimed 20:45:36Z) — the ja-de `wait-restore-ja-en.sh`
  (PID 33818, holder since 20:39:36Z) removed the lock dir in its
  cleanup after my script had claimed it.
- **Response:** killed my own wrapper precisely (`kill 33699`, the `bash
  build.sh` PID — NOT `process.kill`, which would have killed the whole
  tree) to stop my release step from deleting it-fr's lock. The orphaned
  `run_build.py` (PID 39428) survived and finished at 20:51:26Z (slim
  print PDF 801,109 bytes, pre-fix, superseded). Wrapper session exited
  143 (SIGTERM, expected).
- **Prevention:** `build2.sh` uses a **guarded release** — it removes the
  lock only if `owner.txt` still names its own tag, so a mid-build lock
  theft can never make it delete another holder's lock. Build 2 claimed
  the lock 21:05:54Z (tag `ja-nl-w51-r2 52499`) and released it 21:08:10Z
  cleanly.

## 3. `measure_p8.py` correction

- **First version** measured max y over the whole answers zone, which
  catches the footer (y=2624) — wrong. Rewrote it: last baseline =
  baseline y of the LAST NUMBERED KEY (`150.`), identified by `^\d+\.`
  at exactly a COLX x (88 / 538.5 / 989 / 1439.5); also checks all 150
  key starts present and no two key starts share a column+baseline
  (pile-up check). Corrected numbers: fixed build 2472.3; pre-fix
  2553.3 with pile-up {(2553.3, 1439.5): 6}; core 2381.3.

## 4. D2 cross-script junction calibration

- **First version** measured ALL script-change junctions and flagged 742
  zero/negative gaps (min −7.50px) — but the FINAL core measures
  identically (867, min −7.50px at the same junction `か。日本語で|2`
  p3 y=1262.5), because Japanese digits abut CJK with no space by
  design and PIL-vs-renderer metric disagreement.
- **Refined** to SPACED junctions only (a space sits between the
  scripts — the task's wording) with exact float font sizes (Pillow
  accepts float sizes; int-rounding alone cost ~0.4px/run). Calibrated
  results: edition 243 spaced junctions, min −1.00px, 22 sub-zero;
  core 220 spaced junctions, min −1.40px, 40 sub-zero. The edition is
  better than the FINAL core on every D2 number; sub-zero readings are
  identical frozen-Japanese junctions inside the ~1.4px noise floor.
  The gate is therefore read as core-parity, not an absolute 0.
- One junction eyeballed in the card inspection: `高校駅伝と|J1` at p4
  band y=168, gap exactly 0.00px — targeted computation proves the
  identical construction in the core (x-difference exactly 108.0 = 6
  full-width advances at 18pt in both); the `と` ink reaches the em-box
  edge and `J` ink starts at its origin, touching at a single line, no
  overlap. Zoom crop confirms clean rendering.

## 5. `verify_fanout.py` literal-exact refinement

- The OLD-SURVIVES check was raw-substring and false-alarmed on the P7
  quote `De meteoren komen uit de richting van de Tweelingen.` (it
  legitimately contains the Q104 old note as a substring with a trailing
  period). Changed to literal-exact; container leftovers are still
  caught by the marker-char check. Re-run: VERIFY OK, 0 problems.
  (Frozen literals 685 distinct / 1325 total — the −1 vs 686/1326 is
  explained: the Mashle pair's Chinese old string is itself a core
  literal, now correctly classified as replaced rather than frozen.)

## 6. One missed P8 note found by the leftover scan, fixed

- `scan_leftover.py` caught one Chinese explanation string the
  translation table had missed: P8 note `肌肉魔法使真人电影主演是前田真剑佑`
  (a variant of the P5 note, extra `真人电影`) →
  `De hoofdrol in de live-actionfilm van Mashle is voor Maeda Mackenyu`
  (later shortened to `Hoofdrol live-actionfilm Mashle: Maeda Mackenyu`
  by the P8 fix, §1). Applied as a single pair with a count assertion;
  verify clean afterwards. The pair was added to `translations.py`.

## 7. Simplified-only character scan

- Over edition `*.py`: only hit is `svglib.py:116`, a pre-existing
  developer comment also present in the core (not reader-facing) — left
  as is.

---

# CASCADE — re-fan-out from FIXED core-ja round-7 FINAL (2026-12-07)

Cascade fix agent, 2026-12-07 ~22:20–22:45 UTC. Trigger: core-ja rounds
4–7 fixed the two defects round 1 of this edition had found
(P1 caption, Kiyomizu watermark); the core is now round-7 FINAL, 0
issues. This edition was re-fan-out from the FIXED core; nothing was
committed or pushed.

## 8. Re-fan-out method (no hand-edited SVGs)

- **Source core verified first:** core-ja print SHA
  `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`
  (930,374 B), web SHA
  `989f5da1ba4330770be22adf1bda16bec5cf2b3ec9f6bb585fd98ff5c38bab99`
  (2,626,490 B) — both match the brief exactly.
- **How the edition was built:** the original fan-out copied core-ja
  sources into the edition dir, then applied `translations.py` pairs
  (exact literal replacement, longest-old-first) via
  `apply_translations.py`, then the P8 shortenings via `fix_p8.py`
  (scoped, count-asserted). The apply + fix scripts and the pair table
  were copied to
  `hidden_files/w51/scratch-cascade-ja-nl-dec07/` and repointed at a
  **stage copy** of the FIXED core — never run against the edition dir
  directly, and never pointed at the wrong dir.
- **Two-pass subtlety (found, not assumed):** `translations.py` as it
  stands contains BOTH the first-order pairs (Chinese → Dutch) AND the
  14 second-order P8 shortening pairs (Dutch long → Dutch short). A
  single-pass apply aborts: the 14 shortening OLDs do not exist in a
  fresh core copy. Re-fan-out therefore ran in two passes, mirroring
  the original build: pass 1 = all pairs except the 14 shortening OLDs
  (`apply_pass1.py`, aborts on any zero-match); pass 2 =
  `fix_p8_stage.py` (the original `fix_p8.py` repointed at the stage
  dir, with its count assertions and the Q104 `"ふたご座", …` scoping
  so the identical P7 quote translation is untouched). Both passes
  rc=0, all counts as asserted.
- **Diff proof:** the staged re-fan-out vs the shipped edition was
  byte-identical on all 11 `.py` files except `content12.py:122`
  (caption `客席` → `外観`), and on assets except `CREDITS.md` (one
  phrase) and `kiyomizu-red-house.jpg` (960×720 → 960×668, SHA
  `4c0b0ace…`). Only those three files were copied into the edition
  dir. This proves the core changed in exactly the two briefed ways
  vs the r3 base this edition was built from — no other core drift.
- **`verify_fanout.py` re-run on the updated edition: VERIFY OK,
  0 problems** (frozen literals 685 distinct / 1325 total; edition
  literals 906 distinct — identical counts to the original build).

## 9. Rebuild (cascade build 3)

- Scratch rebuild via `tools/run_build.py --steps run,render` (out:
  `hidden_files/w51/scratch-cascade-ja-nl-dec07/run-build/`), under
  the render lock with a guarded release (build script
  `build-cascade.sh`): lock claimed after an 820 s wait (contended:
  it-fr fix, then cascade-ja-fr), 22:34:41Z, 1,447 MB available at
  claim (≥500 MB gate);
  `run.py` TOTAL 150, 0 `!!` warnings, `flow[P8-keys] ended col 3/3
  y=2488 (bottom 2540)`; released cleanly 22:36:28Z, lock verified
  free afterwards. **Do not use `font_dedup` on the web PDF** — the
  slimming (JPEG passthrough + font dedup, A4 × 150 q80) applies to
  the print PDF only, via the wired `run_build.py` path; the web PDF
  was regenerated separately with `tools/webpdf.py` after the lock
  release (edition precedent), 22:39Z.
- **Only changed SVGs copied in:** `p1-hyoushi.svg` (caption text
  only — text-only diff shows exactly the one caption line) and
  `p3-bunka.svg` (embedded image bytes only — non-image diff empty;
  placement x=1439.5 y=200 w=422.5 h=290 unchanged; new base64 length
  253,236 vs old 254,800). The other 6 SVGs byte-identical. Cards:
  only p1 + p3 differ; the other 6 byte-identical. Print PDF slimmed
  by the wired path: raw 14,765,249 B → passthrough 9,588,646 B →
  dedup **799,276 B (<1 MB)**.
- Print PDF: `Lucerna-VOL8-ja-nl.pdf`, 799,276 bytes, 8 pages,
  1462.5 × 2025 pts, SHA-256
  `f3a317c22aa6a0c83ad9228f51d06f597533af6a4dec8cf7386159350239e953`
  (was `12c64369…`, 800,976 bytes).
- Web PDF: `Lucerna-VOL8-ja-nl.web.pdf`, 2,364,453 bytes, 8 pages,
  SHA-256
  `60f867035e817bcdc8875bde04a350074e5fd0214fdaa44f297cc9a6ea581b48`
  (was `19c95c2c…`, 2,377,354 bytes), 52,044 text bytes.
- `.text.md` re-exported from the new SVGs (`export_textmd.py`):
  54,214 bytes, 3,848 lines, SHA-256
  `b5abe78eda70bcb8e1db41b8cb81af7a138c6020c6b6dc23bbabe1e95a5c1ea8`
  (was `6c8aad98…`; same byte size, one caption line changed).
  ABSTRACT.txt unchanged (SHA `3033dd21…`).
- `content12.py` SHA-256 now
  `577c141b46cd3844a41d34e97d407f30aca8a8a86bafdd83522cf1963540f698`
  (was `b32d77d3…`). `assets/CREDITS.md` SHA-256 now
  `8c36e46ad8bcc3e5bca6092a419c914d01a1fabe2bb6ce00971e3025bac47b2b`
  (was `6d806cb9…`). `assets/kiyomizu-red-house.jpg` now 960×668,
  189,926 B, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  (was 960×720, 191,098 B, `651cb3de…`).

## 10. Verification of the two fixes (all on the rebuilt artifacts)

- **Caption:** `映画館の外観` 1× / `客席` 0× in the print PDF text
  layer, the web PDF text layer, all 8 SVGs, and `.text.md`. P1 card
  read visually + photo/caption zone at 2×: ornate pink facade with
  arched windows and balconies (exterior, no seats); caption reads
  `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`;
  credit line unchanged.
- **Watermark:** embedded image bytes in rebuilt `svg/p3-bunka.svg`
  are byte-identical to the cropped asset file (SHA `4c0b0ace…`,
  960×668). P3 card read visually + photo region at 2× and bottom
  strip at 2×: no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no
  remnant; temple composition intact.
- **Gates (all green, re-run after the cascade rebuild):**
  `run.py` TOTAL 150, 0 warnings; freeze baseline **8/8 SVGs
  byte-identical** (new hashes p1 `31c3c239…`, p3 `e93d4300…`);
  freeze diff identical to the round-1 adjudication (added CJK 12,
  Latin 424); `p8.py extract` **150/150**, compare **CLEAN**
  (keydiff [137, 138, 139, 140], expected); occlusion audit **0
  flags** (selftest OK); boxtitle **0 DEFECT, 0 OBSERVE** (41 titles,
  494 lines); spill **0 SPILL** (35 boxes, 111 OBSERVE);
  `ja-core-checks.py` PASS (8 golden phrases PHRASE 1 each, KINSOKU
  []); `ja-core-bandscan.py` PASS (collisions ok ok; chart labels
  clear of bars); P8 last baseline y of key 150 = **2472.3** (guide
  2560, margin +87.7; no pile-up; zoom-verified keys 144–150 on
  separate lines); D2 spaced junctions **−1.00px**, 22 sub-zero of
  243 — byte-identical output to the pre-cascade run, better than the
  FINAL core (−1.40px, 40 of 220); `pdftotext` print vs web
  byte-identical (plain 52,044 B, layout 107,245 B).
- **Self-proofread round 2** (`proofread-round2.md` in this dir):
  all 8 cards read visually; the two fixes verified on the cards;
  exercises spot-checked; 5 TO-FILL slots confirmed boxed and
  unfilled; no internal labels in `.text.md`.
  **Verdict: FINAL — 0 issues.**
- **What was NOT done:** nothing committed or pushed. Nothing under
  `production/2026-w50/`, `issues/`, `covers/`, or `index.json`
  touched. No content changed besides the three files in §8 (plus the
  regenerated SVGs/cards/PDFs/`.text.md`). A stray `__pycache__`
  (created in the edition dir by the gate tools importing
  `svglib.py`) was removed; it is gitignored.
- KIT updated: §3 deliverables SHAs/sizes, §7 round-2 record, §8
  gates + cascade measurements/SHAs, §11 cascade record.

## Status

Both round-1 defects are fixed and verified in the printed output;
all gates are green; the self-proofread is FINAL with 0 issues. A
fresh INDEPENDENT proofread follows this fix per SOP §8.
