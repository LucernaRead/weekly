# SYNC-LOG — W52 zh-tw-ja (VOL.9)

- Source core: `production/2026-w52/core-zh-tw/` FINAL round 4.
  Core four SHA re-verified 2026-12-14 before building (text
  `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
  49,446 B; print
  `392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e`
  1,137,577 B; web
  `cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114`
  905,689 B; ABSTRACT
  `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04`
  465 B). All match dispatch. Core not modified.
- Fan-out: explanation layer rewritten natively in Japanese only
  (260-entry literal map, count-verified two-phase apply, in
  `scratch-fanout-zh-tw-ja/map.json` + `apply_map.py`); Traditional
  Chinese target text frozen. TC-face SVG text-node diff vs core:
  additions only furniture run splits; removals only the English
  badge/page line and the word-of-the-week explanation paragraph.
- Dual CJK font layering (Method C markers, W51 zh-tw-ja mechanism
  adapted to the W52 core incl. D2 boundary pads): core Traditional
  Chinese on Noto Serif/Sans CJK TC, Japanese explanation on
  Noto Serif/Sans CJK JP. No SC face, no single-face default.
- TO-FILL: 19 markers carried over unchanged (P2 x2
  `[TO-FILL 2026-12-21]`; P3 x1 `[TO-FILL 2026-12-27]`; P4 x13,
  8x `[TO-FILL 2026-12-20]` + 5x `[TO-FILL 2026-12-27]`; P5 x3
  `[TO-FILL 2026-12-26]`), per-page parity with core verified in SVG.
- Not inserted, not committed, not pushed. Insert is the
  coordinator's step.
- Fix round: independent round 1 NOT FINAL 10 findings fixed in
  Japanese layer + ABSTRACT only (incl. Hong Kong Dec 25 + Dec 27
  Sunday after Christmas; no Boxing Day), text.md re-exported with
  full Japanese title, clean re-render, TO-FILL 19 unchanged.
