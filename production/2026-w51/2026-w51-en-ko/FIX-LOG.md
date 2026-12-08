# FIX-LOG — 2026-w51-en-ko cascade (core-en build 7 remainder)

Fix agent, 2026-12-07. Source: coordinator brief (REMAINDER list — the
edition builder had already applied the build-5 core wording to the lede
and to content34.py:106; this round only completes the remaining items).
Core-en is FINAL (build 7, round-4 independent proofread, 0 issues).
Nothing committed or pushed. Core directory untouched. weekly-direct
untouched.

## Diff vs core-en build 7 (before editing)

Compared content34.py, content7.py, content56.py, ABSTRACT.txt line by
line against core-en. Every other difference is the intended Korean
localisation (glosses, bridges, exercise labels/instructions, notes);
the ONLY stale core copy was the seven items below. Verified before
editing:

- content34.py:17 — OLD: "Two films, three days — and one very busy
  cinema." (core: "two days").
- content34.py:106 — OLD (build-5 wording, no "already"): "Mark Wood
  is out of the rest of the series with a knee injury." (core build 7:
  "Mark Wood is already out …"). The brief said to check for "already"
  first: it was absent, so E2 applied.
- content34.py:117 — OLD: "The third Test is played under lights — and
  the evening session is the hardest time to bat."
- content7.py:52 — OLD golden sentence (P3): "Two films, three days —
  and one very busy cinema."
- content7.py:69 — OLD Q102 stem: "“Two ___, three days — and one very
  busy cinema.”" Key "films" — unchanged.
- content56.py:17 — OLD: "That is double the 750,000 it reported at
  the end of June."
- ABSTRACT.txt — OLD (Korean): "두 편의 블록버스터 사흘 간격 개봉"
  (core E1: "two blockbusters open in two days").
- Lede (content12.py:37) — already NEW, byte-identical to core build 7
  ("…Guilty on 114 charges — and the verdict is 958 pages long."):
  verified, NOT touched.
- svglib.py — edition copy already carries the D2 + D2b patches
  (lines 306–328); core-en's svglib.py does NOT. NOT overwritten,
  NOT touched (verified still present after all edits).

## The seven fixes (content34.py / content7.py / content56.py / ABSTRACT.txt only)

Each replacement asserted exactly 1 occurrence in its file before
writing (venv-Python replacements only). Nothing else touched.

1. E1 — content34.py:17 (P3 closing sentence):
   "Two films, three days — and one very busy cinema."
   → "Two films, two days — and one very busy cinema."
2. E1 — content7.py:52 (P7 golden sentence, P3):
   "Two films, three days — and one very busy cinema."
   → "Two films, two days — and one very busy cinema."
3. E1 — content7.py:69 (Q102 stem):
   "“Two ___, three days — and one very busy cinema.”"
   → "“Two ___, two days — and one very busy cinema.”"
4. E1 — ABSTRACT.txt (Korean):
   "사흘 간격" → "이틀 간격" ("두 편의 블록버스터 이틀 간격 개봉").
5. E2 — content34.py:106 (P4 "one change" paragraph):
   "Mark Wood is out of the rest of the series with a knee injury."
   → "Mark Wood is already out of the rest of the series with a knee
   injury."
6. E3 — content34.py:117 (P4 WHY ADELAIDE? box):
   "The third Test is played under lights — and the evening session
   is the hardest time to bat."
   → "The third Test is played in daylight, with a red ball — and the
   first session, in the Adelaide heat, is the hardest time to bat."
7. E4 — content56.py:17 (P5 ban paragraph):
   "That is double the 750,000 it reported at the end of June."
   → "That is more than double the 750,000 it reported at the end of
   June."

Old-copy grep after editing: "three days", "under lights",
"That is double the", "Mark Wood is out of the rest", "사흘" — 0×
across content34/7/56.py + ABSTRACT.txt + text.md + print/web raw
and -layout text layers. (Remaining mentions live only in this
FIX-LOG.md, as the historical record of the fix itself.)

## Key / note dependency check

- Registry re-dumped from the edited sources (dump_reg.py, scratch
  copy): 150 entries; by page 10/17/18/18/18/18/12/39; by level
  A2 58 / B1 68 / B2 24; types unchanged. Registry diff vs build-4
  registry: 0 entries differ. Q102 unchanged —
  {"n": 102, "page": 7, "level": "A2", "type": "금문장 빈칸 채우기",
  "key": "films", "note": "films = 영화관에서"}.
  No key or note contains "three", "under lights", "double" or "Wood".
  P5 MCQ keys are letters (D = the 1,536,000 option); the E4 key uses
  the number, not the word "double". P4 Q53 stem "Pat Cummins ___ to
  the side after injury." (key "returns") shares the paragraph with
  the Wood clause but its clause was not touched. No key changes.
- Stub-vs-core registry keydiff (page/level/key): [150] only — the
  translated writing-task label, legitimate (same as build 4).

## Rebuild (build 5)

- run.py run in a scratch copy only
  (hidden_files/w51/scratch-cascade-en-ko-dec07/build5/), never in the
  edition dir; edition SVG hashes verified unchanged after that run
  (8/8 OK vs svg-sha256-before.txt).
- `run.py`: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
  TOTAL 150; MODEL 99 words. Flow lines diff-identical to build 4.
  P8-battery 1269/1555; P8-keys 2552/2560 (inside the 2560 guide).
- SVG hashes vs build 4: ONLY p3-culture.svg, p4-sport.svg,
  p5-youth.svg, p7-lang.svg changed; p1/p2/p6/p8 byte-identical.
  The four changed SVGs were copied from the scratch run into the
  edition svg/ dir (edition SVG == scratch SVG 8/8 after copy).
- Text-node diff (new SVGs vs build 4): p3 +1/−1 (closing sentence);
  p4 +8/−7 (Wood paragraph + WHY ADELAIDE? box re-wraps); p5 +2/−2
  ("more than double" re-wrap); p7 +3/−3 (golden sentence + Q102
  stem re-wrap). Exactly the intended lines, nothing else.
- Text export re-generated: 2026-w51-en-ko.text.md, 52,597 bytes
  (was 52,548; +49), stub-vs-real registry match True. Diff vs
  build-4 text.md shows exactly the six changed lines (3 article
  sentences + golden sentence + Q102 stem + the closing sentence;
  the lede "open two days apart" was already new).
- Render lock: first driver queued on the 120 s poll, missed one
  handover (ru-ko → zh-tw-de → ja-en holders churning); switched to
  the foreground 5 s tight poll per the W47 lesson (2-minute polling
  repeatedly missing under contention — AGENTS.md 2026-11-17);
  claimed the free lock 19:50:46Z at tight-poll attempt 8;
  render.py + webpdf.py rc=0; lock released cleanly 19:53:44Z.
  No other holder's lock touched; no stale-lock removal needed.
  (Old 120 s driver pid 4978 killed precisely before restart;
  new driver pid 8794.)
- Cards: 8 PNGs re-rendered; only p3/p4/p5/p7 sizes changed vs
  build 4 (p3 1,251,988 → 1,251,459; p4 1,101,191 → 1,104,535;
  p5 1,224,140 → 1,225,271; p7 1,105,908 → 1,104,592); p1/p2/p6/p8
  byte-identical in size.

## Gates (all re-run on build 5)

- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity
  intact (shipped SVGs unchanged by the run).
- `p8.py extract`: noted set 82/150 (identical to build 4 — p8-test.svg
  byte-identical, so the set cannot change). NOTE on the brief's gate
  line ("extract 150/150 + compare CLEAN"): 150/150 is not what this
  tool measures — the noted set is the exercises that carry a PRINTED
  note (core-en itself prints 74/150); en-ko prints 82/150 by design.
- `p8.py compare --total 150` (core vs edition): EXTRA_ONLY,
  missing=[], extra 8 ([3, 4, 13, 14, 19, 21, 38, 41] — legitimate
  Korean translations of core notes, keys identical), keydiff=[150]
  (translated writing-task label, legitimate). Identical to build 4;
  EXTRA_ONLY is the tool's adjudicated acceptance (DECISION.md), not
  a failure. No SHORT, no UNCERTAIN.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py`: 22 titles, 345 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 36 boxes, 184 candidates, 0 SPILL, 184 OBSERVE.
- D2 junctions re-measured on the new cards
  (measure_junctions5.py, same method as build 4): 34 junctions,
  0 at ≤1 px, min 7 px (distribution 7×7, 8×10, 9×4, 10×2, 11×8,
  15×2, 20×1) — all ≥2 px. P8 key-block junctions 7–8 px
  (y 2095, 2290, 2309.5, 2465.5, 2485, 2504.5, 2517, 2536.5).
  "WTT 홍콩": 0× in all sources, SVGs, text.md and both print/web
  text layers — the string does not exist in this edition at all,
  so the space check is vacuous here (brief line appears copied from
  another edition's cascade; P8 key 52 "win" / key 58 "b" junctions
  are covered by the 34-junction sweep above).
- P8 last baseline, measured on the rendered card (NOT the flow
  cursor): last key-block baseline y=2558.78 (SVG units = PNG px,
  card is 1950×2700, 1:1) — inside the 2560 line. The single ink row
  at 2561 is descender pixels of that line; rows 2609–2625 are the
  footer (baseline y=2624), as expected.
- pdftotext print vs web: byte-identical, 47,715 bytes (raw),
  101,905 bytes (-layout). "two days" 4× in both raw layers (lede,
  closing sentence, golden sentence, Q102 stem); each new wording
  1× in both raw layers (whitespace-collapsed): "already out of the
  rest of the series", "in daylight, with a red ball",
  "more than double the 750,000", "Two ___, two days".
- TO-FILL ×6 all present and unfilled (T1–T6), verified in the
  printed text layer.

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: 17,629,810 bytes,
  sha256 7932edee6af9364c2ff544918b890334fcd6665ab34c1e31d88fc20432dd2d49
- Web PDF: 1,996,798 bytes (< 7 MB),
  sha256 b672460accf6b7e03167dba3db244f3f0f5033b08af031d578aab4e678bb5cf0
- text.md: 52,597 bytes,
  sha256 d4beb164eb34dfc8b5411533e3d1a34d7b13e228ae437152ebf0de4d80307c7d
- ABSTRACT.txt: 388 bytes,
  sha256 ee640a67159b3c525597649c996382db6534ce94fa3902f23f99e3cdad1a1fcd
- P3 card viewed: closing "Two films, two days — and one very busy
  cinema." reads in full; lede "open two days apart" intact; TO-FILL
  T3 box intact; no overflow/overlap; footer clean.
- P4 card viewed: WHY ADELAIDE? box reads in full ("...played in
  daylight, with a red ball — and the first session, in the Adelaide
  heat, is the hardest time to bat."), fits inside the box; "one
  change" paragraph reads "...Mark Wood is already out of the rest
  of the series with a knee injury." in full; TO-FILL T4/T5 intact;
  no overflow/overlap; footer clean.
- P5 card viewed: "That is more than double the 750,000 it reported
  at the end of June." reads in full, fits in the column; no
  overflow/overlap; footer clean.
- P7 card viewed: golden sentence "Two films, two days — and one
  very busy cinema." and Q102 "“Two ___, two days — and one very
  busy cinema.”" both read in full, fit inside the column;
  no overflow/overlap; footer clean.
- P1 card viewed: lede intact ("Guilty on 114 charges — and the
  verdict is 958 pages long."); TO-FILL T1/T2 intact; no
  overflow/overlap; footer clean.
- P2 card viewed: no overflow/overlap; footer clean. ("eight hours
  of daylight" is the pre-existing P2 use, untouched.)
- P6 card viewed: TO-FILL T6 intact; no overflow/overlap; footer
  clean.
- P8 card viewed: key block unchanged ("102. films" in the 제 7 면
  key list; "52. win", "58. b (합계 점수 b)" legible with clear
  spaces); model text intact; no overflow/overlap; footer clean.
  P8 SVG is byte-identical to build 4, so the card is unchanged
  from the build-4 viewing except for the re-render.

## Status

All seven remainder items fixed and verified in the printed output.
All gates green (see the p8 note above — extract 82/150 noted and
EXTRA_ONLY compare are the edition's standing baseline, identical to
build 4, not regressions). WEEKLY-KIT.md refreshed to the build-5
SHAs/sizes. Ready for a fresh full proofread (SOP §8 rule 4 — a new
independent proofreader verifies from scratch). No commit, no push.

## Files

- Build-5 logs: hidden_files/w51/scratch-cascade-en-ko-dec07/
  (build5/ scratch copy with run5.log, dump_reg5.py, registry5.json,
  export_text_cascade.py, render-driver5.sh/.log, render5.log,
  webpdf5.log, freeze5.log, freeze5/ (baseline build-copy),
  p8-extract5.txt/json, p8-compare5.txt/json, occlusion5.txt/json,
  boxtitle5.txt, boxtitle5/, spill5.txt, spill5/, print5.txt,
  web5.txt, print5-layout.txt, web5-layout.txt, sha256-5.txt,
  svg-sha256-before.txt, svg-sha256-after.txt,
  svg-sha256-edition-after-copy.txt, junctions5.json,
  measure_junctions5.py, flow4.txt, flow5.txt)
