# Self-proofread round 1 — 2026-w51-nl-zh-tw

Self proofread (NOT an independent round, NOT a FINAL certification).
Builder: resume builder `fanout-nl-zh-tw-dec08` (resumed after the
original builder was killed by a runtime restart drain at
2026-12-09 ~02:21:53 UTC). Date: 2026-12-09. Final render: fix1,
2026-12-09 02:38–02:41 UTC (print 21,796,886 B, web slimmed 937,033 B).

## What was read

- Full read of `2026-w51-nl-zh-tw.text.md` (1020 lines, all 8 pages +
  Answers appendix, 150 entries) against the frozen core text and the
  registry: Dutch articles, headlines, exercise stems and keys match
  the core except the one in-map fix F2 (see below); Traditional
  Chinese explanation layer throughout, zero Simplified leakage
  (mechanical check: 0 map old-side strings remain in `.text.md` or
  any SVG).
- All 8 cards viewed at full size (`cards/*.png`, 1950×2700), plus
  the P4 card re-viewed after the fix1 re-render.
- Registry (150 entries) vs freshly dumped core registry; content
  checks (`check_nl.py`); all gates (see WEEKLY-KIT.md).

## Findings

### F2 — FIXED during this round: P4 darts name misspelled

- `content34.py:126` (P4): "Michael van Gerwen tegen José Marquês"
  → "José Marques". Verified independently against the PDC official
  field list / schedule (pdc.tv: "(6) Michael van Gerwen v Jose
  Marques", Fri 18 Dec, evening session) and corroborating outlets
  (Flashscore, livescore, sportsmole, dartscorner, dartano.app: all
  "Jose Marques" / "José Marques"); only one aggregator (brifing.si)
  uses the circumflex form. The match, date and session in the
  edition are correct; only the surname spelling was wrong. Fixed
  in-map (map.json rule 255), core untouched, full rebuild + re-gate
  (only P4 SVG changed; run log identical; P4 card re-viewed — line
  breaks identical, no reflow). Full detail in FIX-LOG.md.
- Note for R2: core-nl still carries "José Marquês" (core untouched);
  R2 may confirm the fix against the PDC field list.

### Checked and clean

- **Q105 colon**: `content7.py:37` reads `wij + zullen: zullen horen`
  (ASCII colon + space); P8 answers print it merged as
  `105. zullen — wij + zullen: zullen horen`. Zero fullwidth colons
  inside any Dutch fragment; the 15 fullwidth colons in `.text.md`
  are legitimate Traditional Chinese punctuation inside Chinese prose.
- **Weekdays**: every dated claim checked with `date -d`
  (Europe/Amsterdam): Mon 7 Dec, Sun 13 Dec, Mon 14 Dec, Tue 15 Dec,
  Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec, Sun 20 Dec,
  Thu 24 Dec 2026; Sun 3 Jan, Sun 28 Feb, Mon 4 Jan 2027; Wed 2 Dec,
  Fri 4 Dec, Sun 6 Dec 2026 — all match. P8-C "vierde zondag van de
  advent" on Sun 20 Dec is correct (Advent Sundays 29 Nov, 6, 13,
  20 Dec).
- **P7 golden sentences**: 8/8 verbatim from this issue, each with
  its Chinese translation and correct page attribution, in-column and
  tight to the quote (checked on the P7 card).
- **P7 attribution**: "BRIEVEN VAN LEZERS" letter is the editor's
  example from Joris, labelled as such with disclosure + VOL.9
  promise; no invented reader letter.
- **P6 chart**: bars [164, 116, 72, 48] for 41/29/18/12, labels
  present; "OEFENDATA — verzonnen cijfers" disclaimer present in
  Dutch and Chinese.
- **Answers appendix**: 150 entries, by page; Q150 prints
  "150. ✓ 範文見本版 H 區（98 詞）"; Q137/Q138 Chinese keys in
  Traditional; key-in-article check PASS (137 strict, 0 MISS,
  2 COMPUTED, 10 ADJUDICATED with mechanical evidence, 1 EXEMPT,
  0 UNCERTAIN).
- **P8 layout**: photo placed (ends y 1167.97), ANTWOORDEN rule at
  1264, last content baseline y_svg 2551.30 ('115. A —'), footer
  2624.00, gap 72.70 px; answer font min 10.125 pt = 13.50 px.
- **Cards P1–P8**: no overflow, overlap, truncation, orphan or wrong
  image; footer intrudes nowhere; photos match captions (Binnenhof
  1934, Westertoren, Amsterdam canal boat, 1912 Oranje team, Robinson
  island, Amsterdam cyclists, bookshop, fountain pen).
- **No internal labels** in the printed pages (no week numbers,
  language codes, or workflow language in the content).

### Inherited observations (core-identical, NOT fixed)

- P2 facts-box last line "lijnnummers IC, ICD en S." spills +7.77 px
  below its box bottom — identical coordinates in core-nl; lands on
  plain white paper, overlaps nothing (P2 card viewed).
- P4 box title "SPEELRONDE 16: NOG ONBEKEND" overflows its box
  +40.5 px to the right — same value in core-nl; extends into blank
  margin, overlaps nothing (P4 card viewed).
- Both are frozen core geometry; non-blocking per dispatch.

## Conclusion

**CLEAN** — one real finding (F2, the darts name) found and fixed
in-map during this round, with a full rebuild and full re-gate on the
final render. The only remaining observations are the two inherited
core items above. This is a self proofread, not an independent
proofreading round and not a FINAL certification; the independent
proofreader is dispatched separately by the coordinator.
