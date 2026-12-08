# FIX-LOG — 2026-w51-ru-ja

Three fixes. All re-rendered and re-gated; all gates green after fix 3.
No other file was changed after the final render.

## Fix 1 — P1 bridge gloss lone `。` (before first render)

- Found by: `check_core.py` on the first `run.py` output (scratch
  build copy) — a lone `。` on its own line in the P1 bridge gloss
  (`чемпионат — 優勝を決める大会。 соревнование — 競うこと。` wrapped
  so the final `。` landed alone).
- Fix: reworded the second gloss clause `競うこと。` → `力比べ。`
  (same meaning, shorter — the gloss now wraps cleanly on two lines).
  Changed in `content12.py` and in the translation map
  (`apply_map.py` BRIDGES) so the map stays the source of truth.
- Re-ran `run.py` (run2): lone `。` gone; bridge wraps cleanly.
  Only P1/P2 SVGs could change; verified by freeze baseline.

## Fix 2 — P2 word-card spill: `カード` 8.76px below the box (after first render)

- Found by: `spill_sweep.py` on the rendered edition — 1 SPILL. The
  `открытка` word-card example `マネージュナヤ広場でもらえる無料の
  ポストカード` wrapped to 2 lines (434.7px > 378.5px inner width);
  the second line (`カード`) ended 8.76px below the card box bottom
  (box y 1618–1768).
- Fix: shortened the example to `マネージュナヤ広場の無料ポストカード`
  (340.3px, 1 line). Changed in `content12.py`, in the translation map
  (`apply_map.py`), and in the adjudicator's `FURN_JA`
  (`adjudicate_w51.py`), so all three stay consistent.
- Re-ran `run.py` (run3, rc=0, TOTAL 150, 0 overflows) and re-rendered.
  Only `p2-zhizn.svg` changed (verified by hash). Spill re-run after
  the fix: 0 SPILL (205 OBSERVE, all false positives).

## Fix 3 — P6 palladium journal date (cascade, 2026-12-08 06:29–06:32 UTC)

- Found by: the coordinator (2026-12-08 04:44 UTC) — this edition's
  `content56.py:130` still carried the OLD wording even though round 1
  said FINAL; the FINAL predates the core fix. Verified verbatim
  against BOTH `core-ru/content56.py:130` and the published sibling
  `2026-w51-ru-nl/content56.py:130` before rebuilding — the two agree
  exactly on the NEW wording.
- Fix (one sentence only, `content56.py:130`):
  - OLD: `Работа вышла 2 декабря в журнале Nature Communications.`
  - NEW: `О работе сообщили 2 декабря: она вышла в журнале Nature
    Communications 11 сентября.`
  - Facts: the paper was published 11 Sep 2026 (DOI
    10.1038/s41467-026-77431-1); 2 Dec was the Skoltech news day.
- Rebuild: `run.py` in a scratch build copy only (rc=0, TOTAL 150,
  0 FLOW OVERFLOW / 0 HEAD TOO WIDE; P6-main now ends col 2/2 y=358,
  inside bottom 1180); ONLY `p6-razbor.svg` changed (hash
  `a84eaadc56283036`, was `95a6becfc22f696f`) — copied in alone.
  `render.py` in the edition dir under the render lock (print lock
  06:29:27Z, webpdf lock 06:29:58Z, both released cleanly; memory
  1001 MB ≥ 500 MB gate) + `tools/webpdf.py`.
- New build SHAs/sizes:
  - Print PDF `Lucerna-VOL8-ru-ja.pdf`: 25,029,896 B, sha256
    `eb588dfe986dc688a490d3cf3b89460f0412292c4b4c07f07f2acd3335ee9091`
    (was 25,029,868 B,
    `bb14bdfc4c0d615bade0a359d748bcf117d9aeeeb891c9c3f66426356a7edbaa`).
  - Web PDF `Lucerna-VOL8-ru-ja-web.pdf`: 3,069,379 B, sha256
    `bebd368bcee623f8da3fee9e92822c18de0117fdffc5fd0863d74e53e623405e`
    (was 3,069,337 B,
    `1c539b3ec2f26ca6119b331eb73b2eda940bd61fa8cf927be0171c3bfe453b25`);
    59,907 text bytes (was 59,857).
  - Text export `2026-w51-ru-ja.text.md`: 65,102 B, sha256
    `a8fa890d1ba02cb780df41664625068eeb3b7e36b6e900a36057ed08f505c1ca`
    (was 65,054 B,
    `bae213e6a311a020b75702a271b4a073522560359ede175777e4b9f203f8201b`).
  - ABSTRACT.txt unchanged (543 B,
    `e2262f3ccc740b29571c7df65e677af81f5c29bf250af1de1bdebd141114ea63`).
- Gates re-run (all in
  `hidden_files/w51/scratch-fix-ru-ja-palladium/`, tools venv):
  - Slim print PDF (gate artifact only): JPEG passthrough (A4 × 150
    PPI, q80) 25,029,896 → 6,049,441 B, then font dedup → 856,845 B
    (< 1 MB); pdftotext byte-identical to the print PDF. The
    deliverable print PDF stays the full CairoSVG render per SOP
    (same as the published ru-nl sibling).
  - pdftotext print vs web: byte-identical (59,907 B each raw;
    107,989 B each with `-layout`). New sentence present in both
    text layers (1 hit each); old sentence absent (0 hits).
  - `.text.md` re-export: diff vs pre-fix export is exactly line 469,
    the palladium sentence only.
  - freeze baseline: 8/8 SVGs byte-identical (reproduction from the
    edition sources).
  - freeze diff core vs edition + `adjudicate_w51.py`: PASS —
    bad_removed=0, bad_added=0, a4_only=0 (the two pre-fix palladium
    re-wrap fragments are gone); P6 now +38/−90, same shape as the
    pre-change diff.
  - gates.py: 17/17 PASS, rc=0, FAILURES: none.
  - check_core.py: GOLDEN 8, BAD 0, gloss fails 0, same-baseline
    collisions 0; orphan `」`-initial line-starts 15 (unchanged class).
  - p8.py extract: 150/150 noted; compare vs core CLEAN (missing=[]
    extra=0 uncertain=[] keydiff=[]).
  - occlusion_audit.py: selftest OK, 0 flags.
  - D2/D3: same 3 zero-gap junctions as pre-fix (`は`→`V`, `И`→`（`,
    `h`→`の` — all previously adjudicated clean); cross-script spaces
    5,264 (was 5,259; +5 is exactly the five extra spaces in the new
    sentence), min width 2.26pt, 0 collapsed; 19 spaces before `＝`.
  - boxtitle_check.py: unchanged — P1 `[BODY] 2026 ` +16.7px OBSERVE,
    P5 `[TITLE] КТО` +40.3px DEFECT (inherited core geometry, tool
    artifact — see round-1 independent §4).
  - spill_sweep.py: 0 SPILL, 203 OBSERVE (was 205; two fewer adjacency
    candidates from the P6 re-wrap; all false positives).
  - P8 true last baseline (SVG `<text y>`, NOT the flow cursor):
    y=2557.448 (key 82) — unchanged, P8 untouched. Lowest key ink row
    and footer clearance unchanged.
  - P6 card viewed in full: new sentence renders cleanly in column 1
    (`О работе сообщили 2 декабря: она вышла в журнале Nature
    Communications 11 сентября.`), article repacks into column 2, no
    overflow/overlap; calendar, chart, exercises 83–100 intact.
- Nothing-else-changed verification: sorted-multiset diff of the raw
  PDF text (old vs new) shows ONLY the sentence swap (2 lines removed,
  3 lines added — the re-wrap) plus +2 blank lines; freeze diff
  adjudication a4_only=0; all other SVG hashes byte-identical; other
  card PNGs re-rendered from byte-identical SVGs.
- Round-1 FINAL predates this fix and is INVALIDATED by it: a FRESH
  full independent proofread (round 2) is required before FINAL.
  Builder self-check:
  `proofread-fix-palladium-builder-selfcheck.md` (NOT FINAL, NOT
  independent).

## Not fixed (deliberate, with reason)

- **P6 palladium journal date — FIXED by Fix 3 above (2026-12-08).**
  The bullet below is kept as the pre-fix record only.
- **P6 palladium journal date (pre-fix record).** The core source was
  corrected at 18:37:49Z on 2026-12-07 (after this edition's core copy
  was taken); the coordinator decided in-progress builds are NOT
  stopped and the patch comes at cascade time. This edition kept the
  pre-fix sentence (`Работа вышла 2 декабря в журнале Nature
  Communications.`) through round 1; see `proofread-round1.md` (Known
  error) and `WEEKLY-KIT.md` (Gates).
- **boxtitle P1 `2026 ` +16.7px / P5 `КТО` +40.3px.** Identical on
  `core-ru` itself (inherited core geometry; the КТО flag is a tool
  artifact on the duplicate `КТО` run). Observed, not fixed.
- **P7 `は`→`V` 0px ink gap** (`約束はVOL.9に`). No space in the source;
  not in the D2/D3 class (both fixes apply only to runs ending with a
  space); the shipped W50 ru-ja has the identical junction. No svglib
  port; `svglib.py` stays byte-identical to the core.
- **Orphan `」`-initial line-starts (15).** Same class as W50 ru-ja
  (shipped with 14). Observed, not fixed.
