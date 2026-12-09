# Proofread Round 5 — INDEPENDENT — 2026-w51-nl-es (target=nl, reader=es, VOL.8)

**Verdict: FINAL — 0 issues.**

Fresh, full, independent round R5, run from scratch on the post-FIX4 files.
Nothing was fixed, committed, pushed, or re-rendered in this round; no
re-render was needed, so the shared render lock was not touched at all.
No other edition was touched. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-es-r5-dec08/`

## 0. Files verified (SHA-256, byte size)

| File | SHA-256 | Size | vs expected post-FIX4 |
|---|---|---|---|
| `2026-w51-nl-es.text.md` | `1c3f38ae98083c341bf3804048d8bb26e7df2908e915bb5d68feb62c18f83af1` | 56,131 B | match |
| `Lucerna-VOL8.pdf` (print) | `52ec9e0cc236e20b15b0543d12d422c1a21704552dddb85080f34c7e8c41ed39` | 20,274,266 B | match |
| `Lucerna-VOL8.web.pdf` | `6515f8d1126e9309fbe0f56d9ad32c51daab1c1dc35d29a76f023ca091d8813e` | 434,256 B | match |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B | match, unchanged |

## 1. FIX4 verification — the two fixes are present and correct everywhere

Article support (P4, `content34.py:121`, unchanged by FIX4):
"Feyenoord verloor verrassend met 1–0 bij hekkensluiter Willem II."
Home-first score: Willem II 1, Feyenoord 0 — Feyenoord lost 1–0 away.
Verified in the P4 SVG (text nodes joined across line wraps) and on the
P4 card, which reads "Feyenoord verloor verrassend met 1–0 bij
hekkensluiter Willem II."

- Q48 (`content34.py:161`): key `"B"`, note
  `"El Feyenoord perdió 1–0 fuera contra el Willem II"`. Stem unchanged:
  "Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1" —
  option B is 1–0, so key B is the article-supported answer.
- Q124 (`content8.py:39`): key `"B"`, same 1–0 note, same stem.
- `text.md` diff vs the pre-FIX4 text (FIX4 scratch `text-before-fix4.md`):
  exactly two lines changed — 3923 (Q48) and 4085 (Q124), A→B and
  0–1→1–0. Nothing else differs.
- P8 SVG: `"perdió 1–0"` ×2 (Q48, Q124), `"perdió 0–1"` ×1 (Q62 only).
  P8 answer lines read `48. B — El Feyenoord perdió 1–0 fuera contra
  el Willem II` and `124. B — El Feyenoord perdió 1–0 fuera contra
  el Willem II`.
- Both PDF text layers: `"perdió 1–0"` ×2, `"perdió 0–1"` ×1 each.
- Registry (fresh dumps from scratch copies of the edition and core
  sources, real dirs untouched): Q48 key B, Q124 key B; registry-vs-core
  diffs exactly {48, 124, 137, 138, 150} (see §3).
- Edition SVGs on disk are byte-identical to the FIX4 build
  (P4 `037399e5…`, P8 `825d4e2c…`); the registry-dump runs wrote only
  into my scratch copies, never into the edition dir.

Untouched items, verified unchanged:
- Q47 stays B: `"El PSV ganó 2–1 fuera contra el AZ"` (article:
  "PSV won pas in de slotfase bij AZ: 1–2" — AZ 1, PSV 2, home-first,
  so PSV won 2–1). P8 answer `47. B` confirmed on the card.
- Q62 untouched: key `"Niet waar"`, note `"Falso: el Feyenoord perdió
  0–1, no ganó"`. The stem "Feyenoord won met 1–0 van Willem II" is
  false either way, so "Niet waar" stands; the 0–1 in the note is the
  subject-first reading (Feyenoord 0, Willem II 1) and is true as
  written. P8 answer `62. Niet waar` confirmed on the card.
- Marquês: **0 occurrences** in text.md, all 8 SVGs, and both PDF text
  layers. "José Marques" 1× in text.md:1615, `content34.py:126`, the P4
  SVG, and both PDF text layers — the darts sentence, correct as
  written (the player is José Marques).

## 2. Gates (all re-run from scratch, repo tools only)

- `tools/freeze.py baseline` (core-nl rebuild): **8/8 SVGs
  byte-identical**; shipped core SVGs unchanged by the run.
  (`freeze-baseline.log`)
- `tools/freeze.py diff` + adjudication: **ADJUDICATION PASS** —
  added CJK = 16 × U+3000 only (2/page); added Latin strings 448
  (p4 +40/−65); all per-page digit-run diffs map-owned; the two F7
  note-repetition drops confirmed (`hebben meegezongen` core 2 →
  edition 1; `identificatieplicht` core 5 → edition 4).
  (`freeze-diff.log`, `freeze-diff-r5.json`, `adjudicate-r5.log`)
- `tools/p8.py extract`: noted set **150/150**.
  `tools/p8.py compare` vs core: **CLEAN**, missing=[], extra_count=0,
  **keydiff=[48, 124, 137, 138]** — the deliberate [48, 124] plus
  inherited [137, 138]. (`p8-extract.log`, `p8-compare.log`)
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); real run **0 flags**. (`occlusion.log`)
- `tools/boxtitle_check.py`: 21 titles, 238 body lines, **0 DEFECT,
  1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` over=+40.5px, identical
  to core (inherited). Log byte-identical to FIX4. (`boxtitle.log`)
- `tools/spill_sweep.py`: 26 boxes, 75 candidates, **1 SPILL,
  74 OBSERVE** — the SPILL is the known inherited core item (P2
  `WIST JE DAT?`, line `lijnnummers IC, ICD en S.` +7.77px below the box
  bottom). Log byte-identical to FIX4; exit code 1 is that tool's SPILL
  signal, not a new defect. On the P2 card the line sits at the box
  edge, fully readable, no overlap with the box below. (`spill.log`)
- `pdftotext` print vs web: **byte-identical, plain (54,388 bytes) and
  `-layout`** (`cmp` clean on both). (`print.txt`, `web.txt`,
  `print-layout.txt`, `web-layout.txt`)
- `tools/style_check.py` (print PDF + svg dir): rc=0. P8 min font
  **10.12pt ≥ 9.75pt** (P1–P7 min 11.62pt); paper `#fbfaf6` present;
  VOL.4/VOL.5 counts 0; **CJK chars in visible text: 0**; badges 144
  (A2 44 / B1 71 / B2 29), **no mismatches**; badge non-ASCII hits none.
  Fills outside the palette are chart/photo colours only.
  (`style-r5.log`)
- `tools/pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** (min distances
  ≥ 35.3 pt). (`edge-r5.log`)
- D2 eaten-space scan (fresh run on current SVGs): **0 leading-space
  word runs** (2078 runs scanned) — PASS. 14 trailing-space runs, all
  structural (word-order fragments with `/` separators, sentence
  fragments whose continuation is absolutely positioned, the `150. `
  key run). (`d2-r5.log`)
- Full 150-key check (fresh registry dumps + fresh p8 extract + fresh
  `.text.md`): **76 ok + 60 letter-key + 11 MISSING (identical set to
  R3 — full-entry JSON identical) + 2 translation-redirected + 1
  writing-note = 150**; printed-vs-registry **149/150** (mismatch only
  Q150, the expected printed note); registry-vs-core diffs exactly
  {48, 124, 137, 138, 150}. (`keycheck-r5.log`, `keycheck-r5.json`)
- Three-way check (fresh inputs): **THREE_WAY PASS** — (a) registry vs
  core 145/150, diffs exactly {48, 124, 137, 138, 150}; (b) printed keys
  150/150, mismatch only at 150 (Q150 note, expected); (c)
  key-in-article 43/44, missing only Q59 `scoorde` — CORE_DESIGN.
  (`threeway-r5.log`)
- `verify_map.py`: 8 literal pairs differ from core+map expectation —
  the fix itself (2× key `B` vs `A`, 2× note `1–0` vs `0–1`) + the 4
  pre-existing documented pairs (Marques/Marquês darts sentence,
  2 F7 `S + V + tiempo` items, FIX2 Q105 spaced colon). The 4 non-fix
  pairs were located in the edition sources at `content34.py:126`,
  `content56.py:236`, `content8.py:64`, `content7.py:37` — none at the
  FIX4-touched lines (`content34.py:161`, `content8.py:39`), so they
  are pre-existing relative to FIX4, not caused by it. The script's
  assert exits 1 by design when any pair differs; the pairs themselves
  are accounted for above. (`verify-map-r5.log`)
- Full non-ASCII scan of all 8 SVGs: visible U+FF1A = **0**;
  CJK/fullwidth (excluding U+3000) = **0**; U+3000 separator = 125
  total. Raw-file-only chars are the 3 ideographs `三色蛾` in the P1
  moth's non-rendered `<title>`, inherited byte-identical from the
  core. (`nonascii-r5.log`)
- Edition self-checks (`checks.py`): **PASS** — kicker, masthead,
  footer 8/8, `Página N de 8` all pages, P8 separators 1–8, 10 golden
  Spanish sentences verbatim, forbidden-label scan OK, TO-FILL
  edition 0, core 0. (`checks-r5.log`)
- ABSTRACT.txt (228 B): reader-native Spanish, names Buma / Top 2000 /
  Eredivisie jornada 17 / Serious Request, VOL.8, 150 exercises A2–B2.
  SHA unchanged from FIX4.

## 3. Cards viewed — all 8, by eye

P1–P8 all clean: no overflow, overlap, truncation, or footer intrusion.
Spot checks on the cards:
- P1: masthead "De Lucerna", VOL.8, week 14–20 December 2026, Buma
  headline, quiz Q7–10.
- P4: article "Feyenoord verloor verrassend met 1–0 bij hekkensluiter
  Willem II"; "José Marques" in the darts paragraph; Q48 stem
  (A. 0–1 · B. 1–0 · C. 1–1), Q47 stem (A. 1–0 · B. 1–2 · C. 2–1),
  Q62 stem ("Feyenoord won met 1–0 van Willem II. Waar of niet
  waar?") — all as expected; `SPEELRONDE 16: NOG ONBEKEND` title
  overhangs its box slightly on the right (the inherited boxtitle
  OBSERVE), readable, matches core.
- P8: answers `47. B`, `48. B — El Feyenoord perdió 1–0 fuera contra
  el Willem II`, `49. B`, `62. Niet waar — Falso: el Feyenoord perdió
  0–1, no ganó`, `123. B`, `124. B — El Feyenoord perdió 1–0 fuera
  contra el Willem II`, `125. B` — all legible, no overlap or
  truncation. Q124 stem on P8 top: "Feyenoord verloor bij Willem II
  met... A. 0–1 · B. 1–0 · C. 1–1".

## 4. Web PDF slim — verified

`pdfimages -list Lucerna-VOL8.web.pdf`: **8/8 images JPEG (DCTDecode),
0 FlateDecode**. 434,256 B, 8 pages, 1462.5 × 2025 pts. Text layer
byte-identical to print (plain and layout, §2).

## 5. Inherited adjudications — re-verified present-and-unchanged

P2 SPILL (+7.77px), P4 boxtitle OBSERVE (+40.5px), keydiff=[137,138],
Q105 spaced colon, Q59 `scoorde` CORE_DESIGN, the 11 adjudicated
MISSING keys (full-entry identical to R3), Q150 printed-note mismatch,
Marques/Marquês pair, 2 F7 exceptions: all re-verified, none changed
by FIX4, none "fixed" in this round.

## 6. Issues

None. 0 issues found in this round.
