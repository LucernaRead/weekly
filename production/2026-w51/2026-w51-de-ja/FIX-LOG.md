# FIX-LOG — 2026-w51-de-ja

## F1 (not applicable) — P4 gloss box

- The de-fr F1 class (P4 `Note —` gloss wrapping to 7 lines and overflowing
  the P4-main flow) does NOT occur in this edition. The Japanese P4 gloss
  (`der Tabellenführer: 1位のチーム · die Verlängerung: 90分の後の30分間の延長 ·
  das Podium: 1位、2位、3位 · der Massenstart: 全員同時にスタートすること ·
  der Zwischenstand: 現時点での順位。`) wraps to 6 lines; the box ends
  cleanly and P4-main ends at 1062, identical to the core and de-it. No
  shortening was needed; the map keeps the full gloss. Checked on the
  build (`run.py`: 0 overflows, P4-main 1062) and visually on the P4 card
  (gloss box ends cleanly above the results table).

## F2 (blocking) — P2 RECHNEN rule cut through `Jahr.` (found on the first build)

- **Symptom:** the first build's P2 col-3 box4 ended at 1493.6 (identical to
  de-it/de-fr), so `dy = sy3 + sh + 26` put the full-width RECHNEN rule at
  y=1507.6, through the P2 feature flow's col-0 last line `Jahr.`
  (baseline y=1518.1, ink to ~1525). Same defect class as de-en, de-es and
  de-fr this week. Verified directly in my own built SVG (not assumed
  from de-it).
- **Root cause:** the RECHNEN section's `dy` was computed from the col-3
  boxes only; the shorter Japanese UND SIE box pulled box4 to 1493.6.
- **Fix:** `content12.py` line 227 — `dy = max(sy3 + sh + 26, 1545)` (rule at
  1533, ~8 clear below the `Jahr.` ink bottom). A higher floor (1566) was
  already known from de-en to overflow the P2 exercises flow, so the floor
  stays at the minimum that clears. Applied to the edition sources and the
  scratch build copy.
- **Re-verification:** rebuilt (`run.py` rc=0, TOTAL 150, zero overflows;
  P2-ex ends 2270/2560, fits); `verify.py` rc=0; occlusion 0 flags
  (selftest OK); P2 card re-rendered and the fix region checked visually
  at 2× — the rule sits clearly below `Jahr.` with clean white space
  (crop `crop-p2-rechnen-rule.png` in the scratch dir). All other gates
  re-run on the fix build (see WEEKLY-KIT.md §8).

## D2 — trailing-space run advance ported from core-ko (brief requirement)

- **What:** core-de's `svglib.py` lacks the 2026-12-07 D2 fix that core-ko
  carries (CairoSVG strips the trailing whitespace of a `<text>` element,
  so a run ending with a space under-measures its advance and the next run
  starts too far left, eating the space). Ported verbatim from
  `core-ko/svglib.py` (~line 399) into this edition's `svglib.py` (and the
  scratch build copy); the only `svglib.py` diff vs core-de is this block,
  and the edition `svglib.py` is byte-identical to de-it's.
- **Verification:** generalized eaten-space scan over all 5,350 intended
  spaces in the SVG text runs (Latin–Latin and Latin–CJK boundaries):
  print 0 EATEN, web 0 EATEN, align ratio 1.0000 on both PDFs
  (`own_checks.py`, `own_checks.log` / `own_checks2.log`). No line
  reflowed: all `run.py` flow ends are identical to the core except the
  explanation-driven ones (P2-ex 2270 vs core 2326, P3/P5 col-3 boxes
  shorter); P8-keys still ends 2312; freeze baseline 8/8.

## K1 + K2 — kinsoku ー-start lines (found by my own sweep, fixed in-map)

- **Symptom:** my own kinsoku sweep (corrected set: small kana, ー, 》/〉,
  closing punctuation — the `CANNOT_START` set includes 》 U+300B and
  〉 U+3009, which the old sweep lacked) found 2 violations on 1529
  visual lines; the core scores 0 on the same sweep. Both are lines
  starting with the long-vowel mark ー, which the renderer's old
  NO_START set does not prevent:
  - K1 — P2 gloss: `1メートルあたり` wrapped as `1メ` / `ートルあたり…`.
  - K2 — P5 etvous: `トップアーティスト` wrapped as `トップア` /
    `ーティストは…`.
- **Fix (simulation-first, in-map only; renderer untouched):** candidate
  rewordings were simulated with the renderer's own `wrap()` at the exact
  size/width before editing; only simulation-cleared fixes were applied:
  - K1: `1メートルあたり` → `メートルあたり` (5 lines, same box height).
  - K2: `2026年のあなたのトップアーティストは誰ですか?` →
    `2026年、あなたが一番聴いたアーティストは誰ですか?` (5 lines, same
    box height).
  Map updated (note-map 71 rules, map 172 rules; the map's stale
  fullwidth `？`/`！`/`～` in new sides were also normalized to the ASCII
  forms the sources already carry, so the map is re-appliable without
  reintroducing fullwidth). Rebuilt; kinsoku sweep 0 violations on 1529
  lines; all gates re-run green (see WEEKLY-KIT.md §8).
- The sweep itself had a grouping bug on its first run (nearest-column
  bucketing split runs extending past the column midpoint, producing 13
  false violations); fixed to column-span bucketing before adjudicating.
  The 2 remaining violations were verified as real in the raw SVG
  elements before fixing.

## S1 — P8 key note #4 left German (found in self-proofread, fixed in-map)

- **Symptom:** note #4 read `42 Stimmen` — a count + German unit word
  left untranslated in the Japanese reader layer. The W50 rule translates
  every such count (`24 Punkte` → `24点`, `7 Tage` → `7日間`,
  `18 Folgen` → `18話`, `neun Deutsche` → `9人のドイツ人`); `Stimmen`
  never occurred in W50, so no map rule existed — a coverage gap, not a
  decision.
- **Fix:** `42 Stimmen` → `42票` (note-map + map rule added; applied to
  edition and build `content12.py`). Notes translated 79 → 80. Rebuilt;
  freeze re-diff shows only P8 differing (the note + keys-flow re-wrap
  fragments), adjudicated; p8 compare still CLEAN; kinsoku 0; all gates
  re-run green.

## Slim — web PDF re-encoded with flate_to_jpeg q80

- The shipped web PDF was built with `tools/webpdf.py` (1,512,169 B) and
  then slimmed with `tools/flate_to_jpeg.py --quality 80`: all 5 Flate
  images re-encoded in place at identical pixel dimensions
  (783,126→55,442 B; 210,888→22,181 B; 182,709→15,152 B; 183,618→22,793 B;
  37,269→10,835 B), output 665,888 B (44.0% of input), 0 skipped.
  Text, fonts, vector art, geometry and image dimensions untouched.
  (The web PDF stays larger than de-it's 348,926 B because it embeds the
  Noto CJK font subsets; the slim only re-encodes images.)
- Re-verified after slimming: `pdftotext` print vs web byte-identical
  (47,723 bytes default; 103,600 bytes layout), 8 pages, 1462.5 × 2025 pts;
  DCTDecode filters counted: 5 in the slimmed web PDF; span-overlap scan
  adjudicated (see below); eaten-space scan 0 EATEN on the slimmed web
  PDF; key token check 150/150.

## Span-overlap — 62 pairs adjudicated (not a defect)

- The whole-document span-overlap scan reports 62 overlapping pairs on
  print AND web (identical sets). All are sub-2.5pt PyMuPDF span-bbox
  overshoots at mixed-script run boundaries: the preceding span's bbox
  extends ~1–2.5pt past the x where the renderer placed the next run
  (SVG runs abut exactly, e.g. P1 `der Adventskranz: 4` ends x=729.1 and
  the CJK run starts x=729.1). Visually verified clean at 3 sites (3×
  crops in the scratch dir: P1 gloss `4`/`本`, P8 keys max-overlap
  2.46pt `85. B (262`/`ユーロ多い`, P5 etvous `ですか?`/`ビットコイン`).
  Same class as the core's own 2 pairs (both at `→` run boundaries).
  The 0-pair expectation does not hold for mixed-script editions because
  every Latin↔CJK run boundary carries this bbox overshoot; the occlusion
  audit (SVG geometry, the real gate) is 0 flags. The count went 61 → 62
  after the S1 fix because the `42票` reflow added one boundary pair of
  the same class.

## Render lock — O_EXCL claim into a pre-existing empty dir

- Both renders found `tools/render.lock.d/` existing but ownerless (no
  `owner.txt`, left by the ~02:21 UTC restart drain; no render process
  running). The lock was claimed by atomically creating `owner.txt`
  with O_EXCL instead of removing the directory (the parent's NEVER rule:
  release by deleting ONLY `owner.txt`; the directory is never removed).
  Held 2026-12-09 03:11:26Z–03:12:31Z and 03:23:30Z–03:24:22Z; released
  both times by deleting ONLY `owner.txt`. The directory is left in place
  (still ownerless after release) — the next claimer faces the same empty
  dir and must use the same O_EXCL claim.

## R1 (no product impact) — core leftovers removed from the edition dir

- The initial `cp -r` from core-de left stale core copies in the edition
  dir (core print/web PDFs, core `proofread-round1..5.md`, core
  `FIX-LOG.md`/`WEEKLY-KIT.md`/`ABSTRACT.txt` (replaced by this edition's
  own), `gates/`, `__pycache__/`). The two core PDFs were deleted before
  the edge scan (which was BLOCKED by the core print PDF until then);
  the rest were deleted at the end. Verified: `ls` shows no
  `Die-Lucerna-VOL8-de*.pdf`, no `proofread-round*.md` from core, no
  `gates/`, no `__pycache__/`. The core itself was never touched: core
  SHAs re-verified at the end (print `cc4747e5…`, web `1a850756…`,
  ABSTRACT `3becb811…`, identical to the KIT).

## Q150 — checked per edition (not assumed from the PDF)

- Printed P8 key (verified on the rendered P8 card at 2×, crop
  `crop-p8-keys-tail.png`): `150. offene Aufgabe (自由に評価)` — key
  `offene Aufgabe`, translated note `自由に評価`. The de-family print
  path (`content8.py` keys flow) prints no ✓ for the writing exercise —
  the `150. ✓ {note}` branch belongs to the ko/nl `append_answers.py`
  exporter, whose fullwidth-`（` trap does not apply here (this edition's
  exporter appends `n. [level] type — key (note)`); the exporter branch
  for the ja reader layer was verified (no appendix dropped).
- text.md Answers line 150: `150. [B1] Schreiben — offene Aufgabe
  (自由に評価)` — German type label kept (W50 de-ja precedent), frozen
  key, translated note, exactly matching the printed P8 key. No
  raw-key/✓ mismatch.
