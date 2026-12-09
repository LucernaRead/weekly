# proofread-round3-independent — 2026-w51-nl-es (target=nl, native=es, VOL.8)

Independent proofread round (R3) on the FIX2 build (RENDER-CHAIN-OK
2026-12-09T01:43:09Z). All gates re-run from scratch by the independent
proofreader; builder/fix-agent logs were not trusted. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-es-r3-dec08/`
(kinsoku sweep: not applicable — es-reader edition, no Japanese text).

## 0. SHA verification (recomputed with sha256sum — all 4 match exactly)

| File | SHA-256 | Size | Expected |
|---|---|---|---|
| `2026-w51-nl-es.text.md` | `45c21d70a79eb519770c111cb7d71601754e688316aa23d7c1d570f8d1c2a2f7` | 56,132 B | match |
| `Lucerna-VOL8.pdf` (print) | `0043adaca87ae340a1716ce8b7e97144fff48f75c33c2b42c0bb3e1fabbed6d0` | 20,274,306 B | match |
| `Lucerna-VOL8.web.pdf` | `2c410ed212c764c3cb5c44ed65c53a4f45b914143be55d5066d069db793c79c8` | 1,560,877 B | match |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B | match |

Print PDF: 8 pages, 1462.5 × 2025 pts. Web PDF: 8 pages, same size.
SHAs re-checked at the end of this round: unchanged by my work.

## 1. THE FIX (R2 Issue 1) — verified fixed, nothing else changed

- U+FF1A count is **0** in `text.md`, in **all 8 SVGs' visible text**,
  and in **both PDFs' text layers** (print and web).
- Q105 note reads `105. zullen — wij + zullen: zullen horen` (text.md
  line 4045, single line; SVG node x=989.0 y=2222.46; both PDF text
  layers line 1455). `content7.py:37` now holds the ASCII `:`.
- SVG SHAs vs build 5 (KIT values): **P1–P7 byte-identical**; only
  `p8-toets.svg` changed (`d7e083f7…` → `5d94340e…`, matching FIX2-LOG).
- `.text.md` is 4,176 lines (was 4,180 in build 5); the only difference
  is the Q105 note merging from a 3-line split into one line.
- 2× crop of the shipped P8 card (`crop-p8-q105-2x-r3.png` in my
  scratch): the colon in Q105 is now narrow, visually identical in
  spacing to the ASCII colons in Q106/Q107. Single line, no overlap.
- Full non-ASCII scan of all 8 SVGs' visible `<text>`: CJK/fullwidth
  (excluding U+3000) = **0 on all 8 pages**; U+3000 separator = 125
  total (19/18/14/14/15/15/14/16 per page, the documented separator,
  unchanged from R2). The only raw-file CJK chars are the 3 ideographs
  `三色蛾` in the P1 moth's non-rendered `<title>` element, inherited
  byte-identical from the core — not visible text, not a defect.
- W50 nl-es web PDF re-checked as precedent: 0 fullwidth colons.

## 2. Gates re-run (independent, from scratch)

- `run.py`: **TOTAL 150** (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38), model words 98, **zero overflow
  warnings**; all flows within their bottoms. Rebuilt SVGs are
  **byte-identical** to the shipped ones (all 8 hashes unchanged).
- `freeze.py baseline` (core rebuild): **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged by the run.
- `freeze.py diff` (core vs edition): added CJK = **16 × U+3000 only**
  (2 per page); added Latin strings 447 (was 446 in R2; +1 is the Q105
  note merging from 3 nodes into 1). My own adjudication re-run
  (`adjudicate_r3.py` on my own `freeze-diff-r3.json`):
  **ADJUDICATION PASS** — (a) edition non-U+3000 CJK = {}; (b) 8
  distinct digit runs differ, each owned by a map old/new literal
  (p1 removed `1/11/12/17/20` = Chinese month digits `12月` etc.
  vanishing into Spanish month names; p5 added `1` from Spanish
  `tu número 1`; p7 removed `12`×6 + `2000`×1; p8 added `10`×1 from
  the Spanish `top 10` notes, removed `1`×9/`11`×2/`12`×27/`2`×1 —
  the `12` core-excess is 1+6+27 = 34, as in R2); (c) the two F7
  note-repetition drops confirmed from my own visible-text counts
  (`hebben meegezongen` core 2 → edition 1;
  `identificatieplicht` core 5 → edition 4 — key present once in
  both, notes shortened to Spanish).
- `p8.py extract`: noted set **150/150**. `p8.py compare` vs core:
  **CLEAN**, missing=[], extra_count=0, **keydiff=[137, 138]** only.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); real run **0 flags**.
- `boxtitle_check.py`: 21 titles, 238 body lines, **0 DEFECT,
  1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` over=+40.5px,
  core=40.5 (inherited, see §4 item 6).
- `spill_sweep.py`: 26 boxes, 75 candidates, **1 SPILL, 74 OBSERVE** —
  the SPILL is P2 `WIST JE DAT?`, line `lijnnummers IC, ICD en S.`
  +7.77px below box bottom. Re-ran on core-nl: identical SPILL (same
  box, same line, same +7.77px). Inherited, see §4 item 6.
- `pdftotext -raw` print vs web: **byte-identical, 53,301 bytes each**
  (was 53,302 in build 5 — the 1-byte delta is the fix).
- `style_check.py` (print PDF + svg dir): rc=0. P8 min font
  **10.12pt ≥ 9.75pt** (P1–P7 min 11.62pt); paper `#fbfaf6` present;
  VOL.4/VOL.5 counts 0; **CJK chars in visible text: 0**; badges 144
  (A2 44 / B1 71 / B2 29), **no mismatches**, badge non-ASCII hits
  none. Fills outside the palette are chart/photo colours only.
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** — all pages clean
  (min distances ≥ 35.3 pt).
- P8 measurements from `svg/p8-toets.svg` (my own parse): true
  last-line baseline (max y of all text nodes) **2624.0** (footer);
  answers-block last line **2551.3**; answers-block minimum font
  **13.5px = 10.12pt** — all identical to core.
- TO-FILL literal count: edition 0, core 0 (identical). The 5
  VOL.9-deferred items (KIT §8) are all presented as previews /
  promises in the text, not as filled facts: Top 2000 top 10 (P3
  preview + VOL.9), full Top 2000 list (P3/P7 VOL.9), Belastingplan
  vote di 15 dec (P1/P6 preview, result to VOL.9), speelronde 16
  results (P4 `SPEELRONDE 16: NOG ONBEKEND` + VOL.9), letters/best
  P8 texts (P7 voorbeeldbrief + disclosure + VOL.9 promise).
- Render: **no re-render was performed in this round** (the render
  lock was held by another edition's fix agent for the whole round,
  and re-rendering in place would have overwritten the shipped files
  whose SHAs this round verifies). Render reproducibility is
  established instead by the byte-identical `run.py` rebuild plus
  the matching PDF text layers and cards. No lock was claimed, no
  lock dir touched.

## 3. Full 150-key token-aware key-in-article check (my own script)

My own implementation (`keycheck_r3.py`) on my own registry dumps
(`reg-es-r3.json` / `reg-core-r3.json`, produced by my own
`dump_reg.py` running the content modules in scratch copies — 150
entries each; my edition dump is byte-identical to the fix agent's
`reg-es-fix2.json`, an independent reproduction), my own p8 extract,
and the shipped `.text.md` (P1–P7 only, P8 excluded).

- **76 keys OK** (full token sequence found in P1–P7, outside own stem).
- **0 STEM_ONLY**.
- **60 letter keys** (45 Opción única + 8 Relacionar + 7 Verdadero/Falso):
  option letters, not article-grounded by design.
- **2 translation-redirected keys** (Q137, Q138): Spanish sentences.
  Dutch sources verified against the articles — Q137 stem
  `Buma haalt de deadline van 17 december niet.` is the P1 lead
  sentence (`Sybrand Buma haalt de deadline van donderdag 17 december
  niet.`) minus `Sybrand`/`donderdag`; Q138 stem `PSV staat bovenaan
  met 35 punten.` is grounded in P4 (`De stand na 15 ronden: PSV 35
  punten` + `Na 15 ronden staat PSV bovenaan`).
- **1 writing note** (Q150): `(ejercicio abierto, texto modelo abajo)`,
  not a content key.
- **11 keys MISSING from P1–P7 text — each verified below, all
  adjudicated, none a defect (same 11 as R2):**
  - Q39 `heeft geschreven`, Q40 `heeft gewerkt`, Q41 `heeft gestaan`,
    Q42 `hebben meegezongen`: perfect-tense conjugation exercises;
    stems supply the infinitives (`schrijven`, `werken`, `staan`,
    `zingen`) and the learner forms the perfect tense. Same design
    class as Q59; keys identical to core.
  - Q46 `1981`: arithmetic stem `2000 − 19 = ___`, computed not quoted.
  - Q59 `scoorde`: CORE_DESIGN — stem gives infinitive `scoren`
    (`Tolu Arokodare ___ (scoren) twee keer tegen FC Utrecht.`).
  - Q133–Q136 (`Buma haalt de deadline niet.` / `Wij gaan zaterdag naar
    de kerstmarkt.` / `Ik kijk zondag naar Robinson.` /
    `Lisa luistert maandag naar de top 10.`): sentence-formation
    exercises; keys are learner-constructed from the word prompts
    given in the stems, not article quotes. All component words are
    in the articles (kerstmarkt, Robinson, top 10, `Lisa … maandag …
    luistert`).
  - Q140 `De Eerste Kamer kan het Belastingplan alleen aannemen of
    verwerpen, niet wijzigen.`: translation exercise (Spanish stem →
    Dutch); the full sentence is the translation, not a verbatim
    quote. Components verified: P6 `De Eerste Kamer kan een
    wetsvoorstel alleen aannemen of verwerpen — niet wijzigen` +
    `De Eerste Kamer stemt over het Belastingplan`.
- Registry vs core (a): **147/150 match, diffs exactly {137, 138, 150}**.
- Printed vs registry (b): **149/150 match**; the only difference is
  Q150 (printed `✓ Ver el texto modelo en la sección H (98 palabras)`
  vs registry `(ejercicio abierto, texto modelo abajo)`) — expected,
  the printed note replaces the registry label.
- Model essay word count re-counted by hand from the source: the code
  counts **98** via `len(MODELO.split())`, which includes the 2
  standalone em-dash tokens; content words are 96. The Q150 note
  `(98 palabras)` matches the code's count, and both 96 and 98 are
  within the 80–100 brief; the core uses the identical formula.
  (Correction to R2's note: the em-dashes are counted by the code,
  not excluded — the number 98 itself stands.)

## 4. Coordinator adjudication items — verified one by one

1. **Furniture labels — CONFIRMED, not overturned.** Dutch labels kept
   (`LEVEN`, `DE WEEK IN CIJFERS`, `NU JIJ`, `OEFENINGEN`, …), Chinese
   gloss translated to Spanish (`LA VIDA`, `CIFRAS`, `TE TOCA`,
   `EJERCICIOS DE LA PÁGINA N`, …). Full non-ASCII scan of all 8
   edition SVGs: no CJK ideographs in visible text; only U+3000
   separators (125×) and legitimate Dutch/Spanish diacritics and
   Latin punctuation.
2. **Footer in W50 form — CONFIRMED, not overturned.** Edition footer
   nodes at y=2624: `De Lucerna　VOL.8　Texto en neerlandés
   Explicaciones en español　LUCERNA DUTCH WEEKLY` + `Página N de 8`
   on all 8 pages. Verified against the W50 nl-es web PDF text layer:
   `De Lucerna VOL.7 Texto en neerlandés Explicaciones en español
   LUCERNA DUTCH WEEKLY` — identical form, only the VOL number differs.
3. **P8 separator `— PÁGINA {pg} —` — CONFIRMED, not overturned.**
   All 8 separators present in the SVG and the PDF text layer
   (`— PÁGINA 1 —` … `— PÁGINA 8 —`). (W50 used Dutch `— PAGINA n —`;
   the Spanish form follows tables.py canonical + W51 zh-cn-es precedent.)
4. **keydiff=[137,138] — CONFIRMED, not overturned.** `p8.py compare`
   re-run: CLEAN, keydiff exactly [137, 138]; any other keydiff would
   be a defect and there is none.
5. **Q59 CORE_DESIGN — CONFIRMED, not overturned.** Key `scoorde`
   absent from the articles; stem gives infinitive `scoren`. Same
   class as zh-cn-es Q112; keys identical to core.
6. **Inherited P2 SPILL + P4 boxtitle OBSERVE — CONFIRMED as
   inherited, NOT overturned.** P2 spill re-verified on core-nl
   (identical box/line/+7.77px) and on my own 2× crop of the P2 card
   (`crop-p2-spill-2x-r3.png` in my scratch): the line `lijnnummers IC,
   ICD en S.` hangs below the cream box onto blank paper — it overlaps
   NO content (clear gap to the `EN JIJ?` box below) and is fully
   legible. P4 boxtitle: viewed on the P4 card — `SPEELRONDE 16: NOG
   ONBEKEND` reaches the box's right edge but stays inside the box;
   no overlap. Both are byte-identical in the round-3 FINAL core and
   are non-blocking inherited core items, as adjudicated.
7. **Q137 kept on 2 lines — CONFIRMED, not overturned.** Two SVG
   nodes (y=1995.68 / 2011.34); P8-keys within limit (last answer
   baseline 2551.3 < 2560).

## 5. Full text read (4,176 lines) + fact/date checks

- Read the whole `.text.md` P1–P8. Dutch spelling, Spanish
  explanations, and all 150 answers re-checked against stems/articles.
  Arithmetic re-verified: Q22 `9,5`, Q23 `35`, Q46 `2000−19=1981`,
  Q85 `41+29=70`, Q87 `41+29+18+12=100`. All MC keys verified against
  the articles (e.g. Q47 B 1–2, Q48 A 0–1, Q49 B 4–0, Q61 Waar 35
  punten, Q81 Niet waar — `I Just Might`, not `Moët Dat Nou`).
- All 8 P7 golden sentences verified verbatim against their source
  articles (P1×2, P2×2, P3, P4, P5, P6) with correct Spanish
  translations and correct `(Pagina N)` attributions.
- P7 attribution in-column: the Joris letter is marked
  `(voorbeeldbrief van de redactie)` with the disclosure `Ter perse:
  nog geen echte brieven…` + Spanish `Carta de ejemplo, no es una
  carta real.` — no real-reader-letter claim.
- Dates/weekdays verified with `date -d` (Europe/Amsterdam): ma 14,
  di 15, wo 16, do 17, vr 18, za 19, zo 20 dec 2026; zo 13 dec; ma 7
  dec; vr 4 dec; zo 6 dec; wo 2 dec; vr 11 dec; za 12 dec; do 24 dec;
  zo 3 jan 2027; ma 4 jan 2027; zo 28 feb 2027; ma 30 nov; di 8 dec;
  di 1 dec; vr 20 nov; ma 23 nov; di 10 nov — all as printed.
  `Jeroen Kramer na 21 jaar` (P7) is consistent with `ruim twintig
  jaar` (P3).
- D2 junctions re-checked on the cards: P1 kicker/masthead/moth (moth
  centred on the rule, no collision), P1 box title `DE WEEK IN CIJFERS
  CIFRAS`, P2 box title `ZO ONTHOUD JE HET　RECUERDA`, P7 `HET WOORD
  PALABRA DE LA SEMANA`, P8 title band `TOETS EN ANTWOORDEN　PRUEBA Y
  RESPUESTAS`, P8 photo + caption (caption ends above the answers
  rule, no collision). U+3000 separators render as wide spaces
  throughout. No junction defect.
- 8 cards read in full: P1–P8 clean — no overflow, overlap, truncation,
  orphan line, wrong image, or footer intrusion beyond the two
  inherited items in §4.6. Photo credits present on all 8 pages and
  match the KIT §4 list.
- `IN DEZE EDITIE` page refs correct (P2–P8, levels match KIT §1).
- P1 agenda (MA 14–VR 18) matches the articles; P1 `IN HET KORT`
  items match P3/P4/P6.
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes, real
  topics (Buma 17 Dec, Top 2000, Eredivisie MD17, Serious Request),
  150 exercises A2–B2, VOL.8. Correct.

## 6. Issues

None. R2's single issue (U+FF1A in the Q105 note) is fixed and
verified fixed in text, SVG, both PDF text layers, and on the P8 card;
no other issue was found in this full re-read. All 7 coordinator
adjudication items stand as confirmed; the P2 spill and P4 boxtitle
remain non-blocking inherited core items (visually verified: no
content overlap).

**Verdict: FINAL — 0 issues.**
