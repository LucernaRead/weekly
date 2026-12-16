# SYNC-LOG — W52 zh-tw-de (VOL.9)

- Source core: `production/2026-w52/core-zh-tw/` FINAL round 4.
  Core four SHA re-verified 2026-12-14 before building (text
  `be28c8dc…04bfd` 49,446 B; print `392ed9bb…a972e` 1,137,577 B;
  web `cbd34458…59114` 905,689 B; ABSTRACT `b866c129…9c04` 465 B).
- Fan-out: explanation layer rewritten in German only; Traditional
  Chinese target text frozen byte-for-byte. No Simplified text used;
  no Simplified↔Traditional conversion anywhere.
- Takeover note: a previous builder was interrupted by a runtime
  restart after translating the sources (map.json/apply_map.py in
  scratch), generating SVG + `.text.md` + ABSTRACT and running the
  SVG gates, but before rendering PDFs. On takeover the existing
  progress was verified (core SHA, TO-FILL 19 per-page parity, gate
  logs, full text diff vs core) and kept; two German gloss fixes were
  applied (see proofread-round1.md), then everything was rebuilt and
  re-gated fresh. Cards/PDFs were rendered fresh in this run (the
  cards present at takeover were core copies).
- TO-FILL: 19 markers carried over unchanged (P2 x2 `[TO-FILL
  2026-12-21]`; P3 x1 `[TO-FILL 2026-12-27]`; P4 x13, 8x
  `[TO-FILL 2026-12-20]` + 5x `[TO-FILL 2026-12-27]`; P5 x3
  `[TO-FILL 2026-12-26]`). Fill from official sources after the
  dates, per core KIT list.
- Not inserted, not committed, not pushed. Insert is the
  coordinator's step.
