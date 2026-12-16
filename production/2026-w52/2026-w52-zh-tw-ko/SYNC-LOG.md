# SYNC-LOG — W52 zh-tw-ko (VOL.9)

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
- Fan-out: explanation layer rewritten natively in Korean only
  (260-entry literal map, count-verified two-phase apply, in
  `scratch-fanout-zh-tw-ko/map.json` + `apply_map.py`); Traditional
  Chinese target text frozen. TC-face SVG text-node diff vs core:
  additions only furniture run splits; removals only the English
  badge/page line, gloss bars and the word-of-the-week explanation
  paragraph (now Korean reader layer).
- Dual CJK font layering (Method C markers, W52 zh-tw-ja mechanism
  adapted JP->KR): core Traditional Chinese on Noto Serif/Sans CJK TC,
  Korean explanation on Noto Serif/Sans CJK KR. No SC face, no
  single-face default. Added CJK vs core: 4,216 chars (takeover recount), all Hangul
  syllables; the only Han on the KR face is the quoted term
  連假 in the word-of-the-week box.
- P7 B1 head covers both senses: 訂票考試的話 / 예매·시험 어휘
  (booking + exams), not travel only.
- TO-FILL: 19 markers carried over unchanged (P2 x2
  `[TO-FILL 2026-12-21]`; P3 x1 `[TO-FILL 2026-12-27]`; P4 x13,
  8x `[TO-FILL 2026-12-20]` + 5x `[TO-FILL 2026-12-27]`; P5 x3
  `[TO-FILL 2026-12-26]`), per-page parity with core verified in SVG
  and text.md.
- Not inserted, not committed, not pushed. Insert is the
  coordinator's step.

- Takeover 2026-12-15: Korean-layer fixes + fresh render; final PDFs `Lucerna-VOL9-zh-tw-ko.pdf` / `-web.pdf` (web q85, see KIT). Stale core-copy `Lucerna-VOL9.pdf`/`-web.pdf` left in place, disregard.
