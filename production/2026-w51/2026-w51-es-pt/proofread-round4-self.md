# Self-proofread — build 9 — 2026-w51-es-pt (fix verification, round 4)

- Edition: **2026-w51-es-pt** (Spanish target text, Portuguese explanations), build 9.
- Proofreader: the fix agent (self-proofread of own build-9 fixes; the
  independent round-3 file `proofread-round3-independent.md` was NOT
  overwritten).
- Date: 2026-12-08.
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-pt`
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-pt-r3-dec08`
- Scope: verify the three round-3 issues are fixed as printed, and that
  nothing else changed vs build 8 (round-2 fixes intact, D5 intact,
  all gates re-run on the shipped build-9 artifacts). Build 8 had a
  full independent read of all 1,383 text lines in round 3; this round
  re-verifies the changed lines plus every gate, not a second full read.

## 1. Verified hashes (build 9)

| Artifact | SHA-256 | Size |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-pt.pdf` | `8d5bd422bde648cd6069386c688190366254658b57d80a349dd65879d21c28cf` | 256,889 B, 8 pages, 1462.5×2025 pt |
| Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` | `a9999e6498215cf4fe81d27bffb459e6fc8333ce739188d3584e26441ebf6850` | 276,119 B |
| Text export `2026-w51-es-pt.text.md` | `b66d35e931dbed0bb5d6bee2cb5a59650437d0f679ac251fcea69d49e5c59715` | 53,432 B, 1,383 lines |
| `ABSTRACT.txt` | `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f` | 294 B (unchanged) |

SVG sha256: p1 `3b845b1214f1c902`, p2 `d3ff71be986416a6`, p3 `812ca874910dcb16`,
p4 `9e6c205ef33410ca`, p5 `86e49211fd9cd0b8`, p6 `51a5219d754f3a0e`,
p7 `0bb604718f53d45a2b87c13f6d69c2fab962ffbc3ebb4c70b55249402bb3aaaa`,
p8 `60a3a2fd031b227b0857d9f9d610cf79cd74640e97c65009fbc4c6cf984a83aa`.
p1–p7 byte-identical to build 8; only p8 changed, in exactly the 3 fixed
lines (verified by diff of the build-8 vs build-9 p8 SVG).

## 2. Round-3 issues — all three FIXED as printed

| Issue | Source | SVG (P8) | text.md | Print text layer |
|---|---|---|---|---|
| Q14 square: Plaza de España | `content12.py:264` | y=1791.56, 1 line: `14. 7 — A Navideña da Plaza de España abre até 7 de janeiro` | :1111 | line 2386 |
| Q45 analysis: predicativo | `content34.py:106` | y=1564.78 / 1580.44, 2 lines: `… — sujeito + verbo + predicativo + tempo` | :1173 | lines 2334–2335 |
| Q135 analysis: tempo + verbo + sujeito | `content8.py:65` | y=2085.58, 1 line: `135. El sábado es la gala de los Forqué. — tempo + verbo + sujeito` | :1353 | line 2451 |

Each new string occurs 1× in the SVG, text.md, print and web text layers.
Each old string occurs 0× in all four: `A Navideña da Plaza Mayor` 0×,
`objeto` 0× (whole-edition sweep of sources, SVGs, text.md, both PDF text
layers). The article (:211), stem (:291) and Q24 key/note (:319, :1131)
were already correct and are unchanged; the Plaza Mayor market
(27 Nov–31 Dec, 104 casetas) is untouched and still appears correctly
(article, stems, Q21 note `A Plaza Mayor tem 104 barracas`).

Note on Q135 wording: the first candidate `tempo + verbo +
sujeito/predicativo` wrapped to 2 lines, pushed the P8-keys flow into
FLOW OVERFLOW and the last baseline to 2573.5 — rejected. The shipped
`tempo + verbo + sujeito` is the same character count as the original
note, stays 1 line at the same baseline, and is the proofreader's own
analysis (el sábado = time expression, la gala = subject). Q45's
replacement keeps its 2 lines at the same baselines.

## 3. Gates re-run on the shipped build-9 artifacts

- **run.py**: rc=0, TOTAL 150; 0 FLOW OVERFLOW / HEAD TOO WIDE;
  by page 10/18/18/18/18/18/12/38; by level A2 48 / B1 74 / B2 28;
  MODELO 99 words. P8-keys flow cursor y=2562 (same as build 8).
- **freeze.py baseline** (core self-reproduction): rc=0, 8/8 SVGs
  byte-identical; core integrity intact.
- **freeze.py diff** (core vs edition SVG): rc=0. Added CJK chars 6,
  all U+3000 full-width spaces (p2/p3/p4/p6/p7/p8 one each; p1/p5 zero).
  Added Latin strings 451 (p1 39, p2 49, p3 33, p4 37, p5 49, p6 17,
  p7 52, p8 175) — identical to build 8. The `--strict-cjk` run exits 1
  solely on those same 6 adjudicated U+3000 separators.
- **p8.py extract**: noted set 150/150. **p8.py compare** vs
  freeze-baseline core P8: CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] (adjudicated: the two ES→PT
  translation exercises; keys are Portuguese sentences by design).
- **occlusion_audit.py**: selftest OK (all 6 planted classes fired),
  0 flags.
- **boxtitle_check.py**: 31 titles, 286 body lines, 0 DEFECT,
  1 OBSERVE, 0 marginal — the OBSERVE is the known P2 title overhang
  (+215 px right vs core +112 px), crop-verified in round 3, inherited
  layout pattern, not a defect.
- **spill_sweep.py**: 30 boxes, 78 candidates, 0 SPILL, 78 OBSERVE.
- **style_check.py** (final slimmed print PDF + edition SVGs): rc=0;
  min fonts P1 11.62 / P2 12.75 / P3 11.62 / P4 12.75 / P5 11.62 /
  P6 12.75 / P7 11.62 / P8 10.12 pt (identical to core); paper #fbfaf6
  present; VOL.4/5 count 0; CJK chars in visible text 0; badges 138
  (A2 42 / B1 71 / B2 25), mismatches none; badge non-ASCII none;
  fills outside palette 11 colours, same list as core.
- **keycheck_es_pt.py**: REG total 150, printed answers 150,
  KEY DIFFS 0, quotes census 8/8 (each golden sentence once in P1–P6
  body and once on P7).
- **three_way_check.py**: (a) registry vs core 147/150, diff
  [137, 138, 150] — all by design; (b) registry vs printed PDF keys
  150/150; (c) key-in-article (Completar frases first word) 32
  checked, 0 missing.
- **pdftotext print vs web**: byte-identical, 50,449 B raw; `-layout`
  also byte-identical, 114,651 B.
- **Slimming**: print 1,559,027 → jpeg_passthrough (3 swapped,
  0 skipped) 300,200 B → font_dedup (3 CJK families merged) 256,889 B
  (< 1 MB); text layer byte-identical before/after slimming. Web
  412,793 → flate_to_jpeg (3 swapped, 0 skipped) 276,119 B; no
  font_dedup on web.
- No edition-local `checks.py` exists for es-pt (confirmed in the
  edition dir and in `tools/`); no checks.py PASS is claimed. The
  tools above are the ones actually run.

## 4. Regression checks

- Round-2 P7 golden translations still present, 1× each in the print
  text layer: San Ildefonso (`…um a um em direto…`), Jornada 17
  (`…fim de semana de 19-20 de dezembro…`), Benidorm Fest
  (`…candidatas do Benidorm Fest 2027…`).
- D5: P1 BREVES rect height 434 (bottom 2308), quiz rule 2312,
  4 px clear; last brief line `bajo la lluvia.` baseline y=2300.4.
  Unchanged (p1 SVG byte-identical to build 8).
- P8 last baseline y=2555.36 (SVG), 40.64 px clear of the footer rule
  at 2596; re-measured from the final print PDF spans: lowest
  non-footer word yMax → SVG y=2558.94 (descenders), footer words at
  SVG y=2628.5.
- Text export: 0 Chinese ideographs; 98 U+3000 furniture separators;
  TO-FILL count 19 in text.md (unchanged from build 8).
- Rendered P8 card viewed: crops of Q14, Q45, Q135 and the P8 bottom
  (`qc/p8-q14.png`, `qc/p8-q45.png`, `qc/p8-q135.png`,
  `qc/p8-bottom.png`) — all three fixes present as printed, lines as
  designed, no overflow, overlap, or footer intrusion; the keys end
  well above the footer rule.

## 5. Verdict

**Verdict: FINAL — build 9.** All three round-3 issues are fixed in the
edition sources, in the SVG, in the text export, and as printed in both
PDFs; all gates re-run green on the shipped artifacts; no regressions.
