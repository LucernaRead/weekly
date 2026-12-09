# Self-proofread — 2026-w51-de-ja (round 1, builder)

- Edition: `2026-w51-de-ja` (German target, Japanese reader; fan-out of core-de)
- Date: 2026-12-09. Self-proofread is NOT FINAL; an independent round follows.
- Method: full text.md read (lines 1–1501) + all 8 cards viewed at half
  scale + 2× crops (P2 RECHNEN rule, P8 keys tail, P1 gloss boundary,
  P5 etvous `?`, P8 keys max-overlap site) + own kinsoku sweep over the
  rendered SVGs (corrected set incl. small kana, ー, 》/〉, closing
  punctuation).

## Fixes made during this round

- **K1** — P2 gloss kinsoku: the gloss wrapped `1メートルあたり` as
  `1メ` / `ートルあたり…`, a line starting with ー (the renderer's old
  NO_START set does not include ー). Fixed in-map after simulating with
  the renderer's own `wrap()`: `1メートルあたり` → `メートルあたり`
  (simulation cleared, 5 lines, same height). Map updated
  (note-map 71 rules, map 172 rules). Rebuilt, all gates re-run.
- **K2** — P5 etvous kinsoku: `トップアーティスト` wrapped as `トップア` /
  `ーティストは…`, a line starting with ー. Fixed in-map (simulation
  cleared, 5 lines, same height): `2026年のあなたのトップアーティストは
  誰ですか?` → `2026年、あなたが一番聴いたアーティストは誰ですか?`.
  Map updated. Rebuilt, all gates re-run.
- **S1** — P8 key note #4 left German: `42 Stimmen`. The W50 rule
  translates every count + German unit word (`24 Punkte` → `24点`,
  `7 Tage` → `7日間`); `Stimmen` never occurred in W50, so no map rule
  existed — a coverage gap, not a decision. Fixed in-map:
  `42 Stimmen` → `42票`. Notes translated 79 → 80. Rebuilt, all gates
  re-run (freeze re-diff: only P8 differs, adjudicated).

## Checks done in this round

- text.md read in full: 150 exercises, 150 Answers, all heads present
  (62/62 head/box/band/title literals, only the 2 expected P8 band
  literals changed from core); darts names verified (Schindler,
  Vandenbogaerde, Pietreczko vs Klose, Littler; no `Marquês` anywhere);
  Q150 printed key `offene Aufgabe` + note `自由に評価` agrees with
  text.md Answers line 150.
- All 8 cards viewed: masthead/subtitle/tagline, gloss boxes, UND SIE
  boxes, charts (P5 bars, P6 bars), results table, Fehlerklinik,
  Leserbriefe + defer sentence, MUSTER, ANTWORTEN keys flow — no
  overlap, no truncation, no missing block.
- F2 region (P2 RECHNEN rule) verified at 2×: rule sits clearly below
  `Jahr.` with clean white space.
- P8 keys tail verified at 2×: last keys baseline 2551.96 SVG units,
  footer rule 2596, no truncation.
- Span-overlap scan: 62 pairs on print AND web (identical sets) — all
  sub-2.5pt PyMuPDF span-bbox overshoots at Latin↔CJK run boundaries,
  visually verified clean at 3 sites; same class as the core's own
  2 pairs; occlusion audit (SVG geometry) is 0 flags. Not a defect.

## Inherited cosmetics (from core-de, not repaired — core layout)

- **N1** — P3 word-bank split across two lines in its box (core round-1
  note, cosmetic; contained, no overflow).
- **N2** — P1 KURZ & GUT last line `Mittwoch, 2. Dezember. (Seite 5)`
  +10.40px below its box (spill scan: 1 SPILL / 86 OBSERVE, 87
  candidates; core's own scan: 1 SPILL / 74 OBSERVE, 75 candidates,
  identical coordinates). Visible bottom-right on the P1 card; core
  layout, not repaired.
- **N3** — P2 section headers sit at column bottoms (same class as
  de-fr; cosmetic, no text is cut).

## Verdict

CLEAN — 0 new issues. The three fixes above (K1, K2, S1) were found by
this round and fixed in-map with all gates re-run green. Inherited
cosmetics N1–N3 only.
