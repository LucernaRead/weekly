# SYNC-LOG — W52 zh-tw-en fan-out (2026-12-14)

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/`,
  FINAL (independent proofread round 4, verdict FINAL, 0 issues).
  Core four SHA re-verified at start, all matching the dispatch:
  text `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
  49,446 B; print
  `392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e`
  1,137,577 B; web
  `cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114`
  905,689 B; ABSTRACT
  `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04` 465 B.
- The core is already the zh-tw-en form (Traditional Chinese body,
  English explanation layer, badge `繁體中文正文　英文講解　Traditional
  Chinese text, English notes`, footer `Lucerna　繁體中文週報 VOL.9
  繁體中文正文　英文講解`), so no translation map and no text change of
  any kind was applied. Sources (`content12/34/56/7/8.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `checks.py`, `dump_reg.py`,
  `export_zhtw_textmd.py`), `assets/` and `ABSTRACT.txt` copied verbatim
  into `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-en/`;
  SVG, cards, print PDF, web PDF and text.md regenerated in the edition
  directory (independent rebuild, not copied outputs).
- Sync proof: 8/8 edition SVGs byte-identical to core SVGs;
  `freeze.py diff --strict-cjk` +0/−0 strings, added CJK 0, added
  Latin 0; text.md byte-identical to core; `p8.py compare` CLEAN
  (missing [] extra 0 keydiff []); TO-FILL 19 markers in the same
  positions (P2 ×2, P3 ×1, P4 ×13, P5 ×3).
- Edition four SHA: text
  `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
  49,446 B; print `Lucerna-VOL9.pdf`
  `be33d28e12d47b6ecefbe72cc997b0cfe8cccf9fce1fbb2d2ba7599d65230c47`
  1,137,577 B; web `Lucerna-VOL9-web.pdf`
  `03badc526574955792428558045c1f80a71956f6676beb33c9445f88a0b1a243`
  905,685 B; ABSTRACT
  `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04` 465 B.
  PDF byte differences vs core are rebuild metadata only.
- No git operation, no insert/commit/push, `index.json` untouched,
  core untouched. Logs in
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-en/`.
