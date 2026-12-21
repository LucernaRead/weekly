# Proofread round 1 (builder self-proofread) — 2026-w53-ko-nl

Builder self-proofread only; **not FINAL**. A fresh full independent
proofreading round is still required before any publication.

## Scope checked

- Core: core-ko round-4 independent FINAL; four SHA recomputed before
  work, all matched core KIT (text 40,171 B / print 790,098 B /
  web 1,538,824 B / ABSTRACT 348 B).
- Dutch explanation layer read in full against the Korean core:
  glosses, type/instruction labels, band and box-title glosses,
  furniture, And-you prompts, P7 clinic/pattern/letter disclosures,
  8 quote translations, Q137–140, all 150 answer notes, ABSTRACT.
  Dutch conventions applied: de/het in glosses and prose, verb-final
  subordinate clauses, prepositions (op donderdagavond, vanaf,
  tot en met), Dutch time (7.31 uur, 20.50 uur), decimal comma
  (48,6 / 20,1), thousands dot (10.700 / 28.000 / 210.000).
- Korean layer frozen: freeze.py diff added CJK = 5 chars, all Korean
  particles quoted inside Dutch P7 notes (날·에·기·번·전); no Han
  ideographs anywhere in the edition (text.md Han count 0).
- Answers: p8.py compare CLEAN, note-set 150/150 equal to core,
  keydiff=[137, 138, 139] (Dutch translation keys only). Spot-recomputed
  chart/figure notes: 210.000−115.000=95.000, three places 430.000,
  minimum wage 10.700 (+380), week-50 flu 48,6/1.580/20,1.
- Dates/weekdays with `date -d` Asia/Seoul (see KIT); Dutch layer
  agrees (31 december donderdag, 1 januari vrijdag, 7 februari
  Koreaans nieuwjaar, 4 februari begin van de lente).
- TO-FILL: 14 markers, same order and dates as core, none pre-written;
  Dutch layer introduces no result/time/figure beyond the core.
- Gloss words all occur in their article body (check_core /
  check_gloss gloss fails 0; P7 phrases 8/8 verbatim).
- 8 cards viewed in full, incl. Korean glyph check (KR faces only,
  pdffonts print+web Newsreader + Noto Serif/Sans CJK KR +
  UnifrakturMaguntia, no SC face, no tofu).

## Findings and fixes (all fixed, whole issue rebuilt + re-rendered)

1. **P5 feature overflow**: Dutch glosses at 3 lines each pushed
   P5-feature to y=1703 (bottom 1560, exercises from 1620) — overlap
   with the exercise head. Shortened 9 glosses to 2 lines
   (P2 신정/전망, P3 시상식/영신, P5 공연/다이어리/띠, P6 최저임금/
   연말정산; terse gloss style, articles dropped where space forced).
   Final flows: P2-feature 1497/1540, P3 1409/1560, P5 1550/1560,
   P6 1168/1180, zero warnings.
2. **Box titles clipped at box edge** (measured >386.5 units at
   23pt bold): P1 `De cijfers van de week` → `Cijfers`;
   P2 `Tijden van de zonsopgang` → `Zonsopgang`,
   `Tijden rond middernacht` → `Middernacht`. Re-viewed on cards;
   boxtitle_check 0 DEFECT / 0 OBSERVE / 0 marginal.
3. **P1 badge vs moth**: badge line at y=402 was crossed by the moth
   wings on the y=420 rule. Moved to y=390; re-viewed crop, badge
   fully clear, tagline and rule untouched.

## Mechanical gates (final build, all green)

run.py TOTAL 150 zero warnings; freeze baseline 8/8 byte-identical,
diff rc=0; p8 extract 150/150, compare CLEAN keydiff=[137,138,139];
occlusion 0 flags (selftest fired); boxtitle 0 DEFECT; spill 0 SPILL
(393 OBSERVE adjudicated); style rc=0 (P8 min 9.98pt); edge 0 TOUCH
0 NEAR; check_core/check_gloss 0 fails; pdftotext print=web
52,576 B byte-identical, raw vs slimmed identical, raster max
print 0.000081 / web 0.000289 (≤0.0005); P8 last answer baseline
1896.64 pt.

## Retained as-is (with reason)

- Terse shortened glosses (e.g. `입춘 lente`, `확정 vast`,
  `영신 nieuwjaar verwelkomen`): space-forced 2-line gloss style,
  meaning unambiguous in article context; fuller forms overflow.
- `Seoel` in Dutch layer vs `Seoul Samsung` in answer note Q54:
  Seoel is the Dutch exonym for the city; Seoul Samsung is the team
  name as printed in the core.
- P7 quote page refs `(1면)` etc. and P1 `톱 뉴스` label tight under
  the green band: inherited core geometry, unchanged.

## Conclusion

Builder self-proofread round 1 complete, findings above fixed and
re-verified on the final render. **Not FINAL** — independent
proofreading still required. Not published (no insert/commit/push,
index.json untouched).
