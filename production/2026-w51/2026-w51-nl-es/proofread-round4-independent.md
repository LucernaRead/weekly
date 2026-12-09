# proofread-round4-independent — 2026-w51-nl-es (target=nl, native=es, VOL.8)

Independent proofread round (R4) on the FIX3 build (Marquês → Marques
in-map fix + web PDF q80 slim; RENDER-CHAIN-OK 2026-12-09T02:45:21Z).
All gates re-run from scratch by the independent proofreader; builder /
fix-agent logs were not trusted. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-es-r4-dec08/`
(kinsoku sweep: not applicable — es-reader edition, no Japanese text).

## 0. SHA verification (recomputed with sha256sum — all 4 match exactly)

| File | SHA-256 | Size | Expected |
|---|---|---|---|
| `2026-w51-nl-es.text.md` | `5c0958d20d3c5c4b11417b7e36327b36db3e11880c5a1c4b193180193cbbcdc7` | 56,131 B | match |
| `Lucerna-VOL8.pdf` (print) | `b6d998e15dc4b0d16f500efc745ef52c28969ee9a15fc331b418e7f84dd413e3` | 20,274,256 B | match |
| `Lucerna-VOL8.web.pdf` | `c2950e94f5925cb3144f726f9ce6efbc4e63353150ffb3c861a4e3ecb174b809` | 434,246 B | match |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B | match |

Print PDF: 8 pages, 1462.5 × 2025 pts. Web PDF: 8 pages, same size.
SHAs re-checked at the end of this round: unchanged by my work.

## 1. THE FIX (Marquês → Marques) — verified fixed, nothing else changed

- `content34.py:126` now reads `... Michael van Gerwen tegen José
  Marques (vrijdag 18 december, avondsessie).` (one word, in-map).
- `Marquês` count is **0** in `text.md`, `content34.py`, all 8 SVGs,
  and both PDF text layers (print and web).
- `José Marques` appears exactly **1×** in each of: `text.md`,
  `content34.py`, `svg/p4-sport.svg`, the print text layer (line 588),
  and the web text layer.
- Print text layer diff vs R3 (`print-raw.txt`): exactly **one line**
  changed (line 588, the Marques line). `.text.md` diff vs R3
  (`text-before-fix3.md`): exactly **one line** changed (line 1615).
- SVG SHAs vs R3-FINAL: **P1–P3, P5–P8 byte-identical**; only
  `p4-sport.svg` changed (`8cc7dac8…` → `037399e5…`). Token-level diff
  of the P4 SVG: exactly one text node changed, same node position
  (`x=989.0 y=661.76`), no reflow.
- 2× crop of the shipped P4 card (`crop-p4-marques-2x-r4.png` in my
  scratch): `tegen José Marques (vrijdag 18 december, avondsessie).`
  clean, no overlap, line breaks unchanged.

## 2. Core untouched — the FIX3 `dump_reg.py` re-save note verified

- Core-nl four SHAs (recomputed by me, full values): text
  `aca27485d4ba2f5f6c7c9a3f719fb9c117944285b504d6d316c996e901de1bec`,
  print `d6ae187025557be021eef2a042a2498ac1f2160ca4b8a0f3033dcb733823cf43`,
  web `85b62728126e8d6a0b2bbd7ed3cc46d578187153656b28d1af96403859f331fc`,
  ABSTRACT `ecbe357b6c47e5b7ee698996ee55c1c76cc3201b7153a24b1d756a67a791c296`
  — all match the truncated values in the task.
- Core SVG hashes match the R3 freeze-baseline values **exactly**
  (p1 `27735b43…` through p8 `bf19aa8e…`, full hashes in
  `sha-textdiff-r4.log` / final re-check): the fix agent's re-save
  changed **content in no core file** — only mtimes moved (all core
  SVGs dated 2026-12-09 02:42 UTC, the dump run). No core content
  change. The agent's honest note is confirmed accurate.
- Core still carries `Marquês` 1× in `content34.py` and 1× in core
  text.md, and `José Marques` 0× — correct for an in-map fix.
- I ran no registry dump in the core dir: both dumps ran on scratch
  copies (`regbuild-es/`, `regbuild-core/` in my scratch).

## 3. FIX2 fix (Q105 spaced colon) — verified it survives

- `content7.py:37` holds the ASCII `:` (`wij + zullen: zullen horen`).
- `text.md:4045`: `105. zullen — wij + zullen: zullen horen` (single
  line). P8 SVG node x=989.0 y=2222.46, single line, same text. Both
  PDF text layers carry it (print line 1455 equivalent; verified via
  the byte-identical print/web layers).
- Fullwidth colon U+FF1A count is **0** in `text.md`, all 8 SVGs'
  visible text, and both PDF text layers.
- 2× crop of the shipped P8 card (`crop-p8-q105-2x-r4.png`): the colon
  in Q105 is narrow, visually identical in spacing to the ASCII colons
  in Q106/Q107. Single line, no overlap.
- Full non-ASCII scan of all 8 SVGs' visible `<text>`: CJK/fullwidth
  (excluding U+3000) = **0 on all 8 pages**; U+3000 separator = 125
  total (19/18/14/14/15/15/14/16 per page, unchanged from R3). The
  only raw-file CJK chars are the 3 ideographs `三色蛾` in the P1
  moth's non-rendered `<title>` element, inherited byte-identical from
  the core — not visible text, not a defect. The single remaining
  visible `ê` is the legitimate Dutch word `enquête` (P6).

## 4. Web PDF slim — verified

- `pdfimages -list` on the shipped web PDF: **8 images, all `jpeg`
  (DCTDecode)**, 0 FlateDecode. PyMuPDF image inventory confirms
  `Counter({'jpeg': 8})`.
- Slimmed web PDF text layer is **byte-identical to the print text
  layer** (53,300 bytes each); `pdftotext -raw` print vs web
  byte-identical. Web PDF: 8 pages, 434,246 B.

## 5. Gates re-run (independent, from scratch)

- `run.py`: **TOTAL 150** (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38), model words 98, **zero overflow
  warnings**; all flows within their bottoms. Rebuilt SVGs are
  **byte-identical** to the shipped ones (all 8 hashes unchanged).
  Run while holding no lock (see §9).
- `freeze.py baseline` (core rebuild): **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged by the run (hashes re-checked before
  and after by the tool).
- `freeze.py diff` (core vs edition): added CJK = **16 × U+3000 only**
  (2 per page); added Latin strings 448 (was 447 in R3; +1 is the fix
  itself). My own adjudication re-run (`adjudicate_r4.py` on my own
  `freeze-diff-r4.json`): **ADJUDICATION PASS** — (a) edition
  non-U+3000 CJK = {}; (b) 8 distinct digit runs differ, each owned by
  a map old/new literal (p1 `1/11/12/17/20`, p5 `1`, p7 `12`×6 +
  `2000`×1, p8 `10`×1/`1`×9/`11`×2/`12`×27/`2`×1); (c) the two F7
  note-repetition drops confirmed from my own visible-text counts
  (`hebben meegezongen` core 2 → edition 1;
  `identificatieplicht` core 5 → edition 4).
- `p8.py extract`: noted set **150/150**. `p8.py compare` vs core:
  **CLEAN**, missing=[], extra_count=0, **keydiff=[137, 138]** only.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); real run **0 flags**.
- `boxtitle_check.py`: 21 titles, 238 body lines, **0 DEFECT,
  1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` over=+40.5px,
  core=40.5 (inherited, see §8 item 6).
- `spill_sweep.py`: 26 boxes, 75 candidates, **1 SPILL, 74 OBSERVE** —
  the SPILL is P2 `WIST JE DAT?`, line `lijnnummers IC, ICD en S.`
  +7.77px below the box bottom. Re-ran on core-nl: identical SPILL
  (same box, same line, same +7.77px). Inherited, see §8 item 6.
  (Exit code 1 is that tool's SPILL signal, not a new defect.)
- `pdftotext -raw` print vs web: **byte-identical, 53,300 bytes each**
  (was 53,301 in R3 — the 1-byte delta is the fix).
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
  **13.5px = 10.12pt** — all identical to core. All 8 P8 separators
  `— PÁGINA N —` present.
- `verify_map.py`: exactly **4 literal pairs** differ from core+map
  expectation — the fix itself (`José Marques` vs `José Marquês`) +
  the 2 pre-existing documented F7 exceptions (`S + V + tiempo` /
  `S + V + tiempo + objeto`) + the FIX2 Q105 pair. Re-running against
  the prefix-copy with only the Marques change reverted
  (`verify_map_prefix.py`) shows exactly those **3 pre-existing
  pairs** — proving the 4th pair is the fix and nothing else changed.
- `checks.py` (edition self-checks): **PASS** — kicker, masthead,
  footer 8/8, `Página N de 8` all pages, P8 separators 1–8, 10 golden
  Spanish sentences verbatim, forbidden-label scan OK, TO-FILL
  edition 0, core 0.
- Three-way check: **THREE_WAY PASS** — (a) registry vs core 147/150,
  diffs exactly {137, 138, 150}; (b) printed keys 150/150, mismatch
  only at 150 (Q150 note, expected); (c) key-in-article 43/44, missing
  only Q59 `scoorde` — CORE_DESIGN.
- TO-FILL literal count: edition 0, core 0 (identical). The 5
  VOL.9-deferred items (KIT §8) are all presented as previews /
  promises in the text, not as filled facts: Top 2000 top 10 (P3
  preview + VOL.9), full Top 2000 list (P3/P7 VOL.9), Belastingplan
  vote di 15 dec (P1/P6 preview, result to VOL.9), speelronde 16
  results (P4 `SPEELRONDE 16: NOG ONBEKEND` + VOL.9), letters/best
  P8 texts (P7 voorbeeldbrief + disclosure + VOL.9 promise).

## 6. Full 150-key token-aware key-in-article check (my own script)

My own implementation (`keycheck_r4.py`, repointed from R3's script and
re-run fresh) on my own registry dumps (`reg-es-r4.json` /
`reg-core-r4.json`, produced by my own `dump_reg_r4.py` running the
content modules in scratch copies — 150 entries each), my own p8
extract, and the shipped `.text.md` (P1–P7 only, P8 excluded).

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
  adjudicated, none a defect (same 11 as R2/R3):**
  - Q39 `heeft geschreven`, Q40 `heeft gewerkt`, Q41 `heeft gestaan`,
    Q42 `hebben meegezongen`: perfect-tense conjugation exercises;
    stems supply the infinitives (`schrijven`, `werken`, `staan`,
    `zingen`, text.md lines 1337/1347/1357/1367) and the learner forms
    the perfect tense. Same design class as Q59; keys identical to core.
  - Q46 `1981`: arithmetic stem `2000 − 19 = ___` (line 1411),
    computed not quoted.
  - Q59 `scoorde`: CORE_DESIGN — stem gives infinitive `scoren`
    (`Tolu Arokodare ___ (scoren) twee keer tegen FC Utrecht.`,
    line 1843).
  - Q133–Q136 (`Buma haalt de deadline niet.` / `Wij gaan zaterdag naar
    de kerstmarkt.` / `Ik kijk zondag naar Robinson.` /
    `Lisa luistert maandag naar de top 10.`): sentence-formation
    exercises; keys are learner-constructed from the word prompts
    given in the stems, not article quotes. All component words are
    in the articles (kerstmarkt, Robinson, top 10, `Lisa … maandag …
    luistert` line 3513, Buma deadline line 3301).
  - Q140 `De Eerste Kamer kan het Belastingplan alleen aannemen of
    verwerpen, niet wijzigen.`: translation exercise (Spanish stem →
    Dutch); the full sentence is the translation, not a verbatim
    quote. Components verified: P6 `De Eerste Kamer kan een
    wetsvoorstel alleen aannemen of verwerpen — niet wijzigen`
    (line 3335) + `De Eerste Kamer stemt over het Belastingplan`
    (line 205).
- Registry vs core (a): **147/150 match, diffs exactly {137, 138, 150}**.
- Printed vs registry (b): **149/150 match**; the only difference is
  Q150 (printed `✓ Ver el texto modelo en la sección H (98 palabras)`
  vs registry `(ejercicio abierto, texto modelo abajo)`) — expected,
  the printed note replaces the registry label.
- Model essay word count re-counted: the code counts **98** via
  `len(MODELO.split())`, which includes the 2 standalone em-dash
  tokens; content words are 96. The Q150 note `(98 palabras)` matches
  the code's count, and both 96 and 98 are within the 80–100 brief;
  the core uses the identical formula.

## 7. Coordinator adjudication items — verified one by one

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
   on all 8 pages. Verified against the W50 nl-es web PDF text layer
   in R3 (identical form, only the VOL number differs); footer 8/8
   re-verified by `checks.py` this round.
3. **P8 separator `— PÁGINA {pg} —` — CONFIRMED, not overturned.**
   All 8 separators present in the SVG and the PDF text layer
   (`— PÁGINA 1 —` … `— PÁGINA 8 —`).
4. **keydiff=[137,138] — CONFIRMED, not overturned.** `p8.py compare`
   re-run: CLEAN, keydiff exactly [137, 138]; any other keydiff would
   be a defect and there is none.
5. **Q59 CORE_DESIGN — CONFIRMED, not overturned.** Key `scoorde`
   absent from the articles; stem gives infinitive `scoren`. Same
   class as zh-cn-es Q112; keys identical to core.
6. **Inherited P2 SPILL + P4 boxtitle OBSERVE — CONFIRMED as
   inherited, NOT overturned.** P2 spill re-verified on core-nl
   (identical box/line/+7.77px) and on my own 2× crop of the P2 card
   (`crop-p2-spill-2x-r4.png` in my scratch): the line `lijnnummers IC,
   ICD en S.` hangs below the cream box onto blank paper — it overlaps
   NO content (clear gap to the `EN JIJ?` box below) and is fully
   legible. P4 boxtitle: viewed on the P4 card and the 2× P4 crop —
   `SPEELRONDE 16: NOG ONBEKEND` reaches the box's right edge but
   stays inside the box; no overlap. Both are byte-identical in the
   round-4 FINAL core and are non-blocking inherited core items, as
   adjudicated.
7. **Q137 kept on 2 lines — CONFIRMED, not overturned.** Two SVG
   nodes (y=1995.68 / 2011.34, per R3); P8-keys within limit (last
   answer baseline 2551.3 < 2560).

## 8. Full text read (4,175 lines) + fact/date checks

- Read the whole `.text.md` P1–P8. Dutch spelling, Spanish
  explanations, and all 150 answers re-checked against stems/articles.
  Arithmetic re-verified: Q22 `9,5`, Q23 `35`, Q46 `2000−19=1981`,
  Q85 `41+29=70`, Q87 `41+29+18+12=100`, P4 standings `35−26=9`
  (six clubs, nine points). All MC keys verified against the articles
  (e.g. Q47 B 1–2, Q48 A 0–1, Q49 B 4–0, Q61 Waar 35 punten, Q81 Niet
  waar — `I Just Might`, not `Moët Dat Nou`).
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
  di 1 dec; vr 20 nov; ma 23 nov; di 10 nov; di 17 nov — all as
  printed. `Jeroen Kramer na 21 jaar` (P7) is consistent with `ruim
  twintig jaar` (P3).
- D2 junctions re-checked on the cards: P1 kicker/masthead/moth (moth
  centred on the rule, no collision), P1 box title `DE WEEK IN CIJFERS
  CIFRAS`, P2 box title `ZO ONTHOUD JE HET　RECUERDA`, P7 `HET WOORD
  PALABRA DE LA SEMANA`, P8 title band `TOETS EN ANTWOORDEN　PRUEBA Y
  RESPUESTAS`, P8 photo + caption (caption ends above the answers
  rule, no collision). U+3000 separators render as wide spaces
  throughout. No junction defect.
- 8 cards read in full: P1–P8 clean — no overflow, overlap, truncation,
  orphan line, wrong image, or footer intrusion beyond the two
  inherited items in §7.6. Photo credits present on all 8 pages and
  match the KIT §4 list.
- `IN DEZE EDITIE` page refs correct (P2–P8, levels match KIT §1).
- P1 agenda (MA 14–VR 18) matches the articles; P1 `IN HET KORT`
  items match P3/P4/P6.
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes, real
  topics (Buma 17 Dec, Top 2000, Eredivisie MD17, Serious Request),
  150 exercises A2–B2, VOL.8. Correct.

## 9. Render / lock

- **No re-render was performed in this round.** The render lock was
  held for most of the round by the nl-ru Marques fix agent
  (`fix-nl-ru-marques-dec08`, pid 10671, live); it released cleanly
  afterwards (owner.txt gone, lock directory left in place and empty).
  I never claimed the lock and never touched the lock directory.
  Re-rendering in place would have overwritten the shipped files whose
  SHAs this round verifies. Render reproducibility is established
  instead by the byte-identical `run.py` rebuild plus the matching PDF
  text layers and cards (same precedent as R3).

## 10. Issues

None. The FIX3 fix (Marquês → Marques) is verified fixed in text,
source, SVG, both PDF text layers, and on the P4 card, with exactly
one line changed in each layer and no other change anywhere; the core
is verified byte-unchanged (only mtimes moved by the fix agent's
registry dump, as honestly noted); the FIX2 Q105 fix survives; the
web PDF slim is verified (8/8 DCTDecode, text byte-identical to
print); no other issue was found in this full re-read. All 7
coordinator adjudication items stand as confirmed; the P2 spill and P4
boxtitle remain non-blocking inherited core items (visually verified:
no content overlap).

**Verdict: FINAL — 0 issues.**
