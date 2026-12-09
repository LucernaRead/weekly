# proofread-round2-independent — 2026-w51-nl-es (target=nl, native=es, VOL.8)

Independent proofread round (R2) on the FINAL render (build 5,
RENDER-CHAIN-OK 2026-12-09T01:05:04Z). All gates re-run from scratch by
the independent proofreader; builder logs were not trusted. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-es-r2-dec08/`

## 0. SHA verification (recomputed with sha256sum — all 4 match)

| File | SHA-256 | Size | Expected |
|---|---|---|---|
| `2026-w51-nl-es.text.md` | `1eaa14f287a06508f915398df20020518b77855bb32cd14ea1be0f8d87ccdc6b` | 56,137 B | match |
| `Lucerna-VOL8.pdf` (print) | `6046c529a2d6267129d3bff6e2ae78fad3f540718b0789e4970d3a1dda1ee246` | 20,274,387 B | match |
| `Lucerna-VOL8.web.pdf` | `3b40ba8c8d873ecfbfa2b9344bfe831d2644731c15898af372b0491b925581b8` | 1,560,963 B | match |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B | match |

Print PDF: 8 pages, 1462.5 × 2025 pts.

## 1. Gates re-run (independent)

- `freeze.py baseline` (core rebuild): **8/8 SVGs byte-identical**; shipped
  core SVGs unchanged by the run (re-hashed before/after).
- `freeze.py diff` (core vs edition): added CJK = 16 × U+3000 only
  (2 per page); added Latin strings 446 (translation, expected).
  Adjudication script re-run by me on my own freeze-diff.json:
  **ADJUDICATION PASS** — (a) edition non-U+3000 CJK = {} ; (b) 8 digit
  runs differ, each owned by a map-old/map-new literal (the '12'
  core-excess 34 is Chinese month digits `12月` vanishing into Spanish
  month names); (c) pure-content literals 396, exactly 2 mismatches,
  both explained (see §3). My own per-page digit-run multiset check
  agrees: added vs removed runs identical on every page except p5
  (+1 `1`, from Spanish `tu número 1` — the Dutch article's `nummer 1`)
  and p8 (+1 `10`, from Spanish note `top 10` — the Chinese note had no
  digit). No Dutch content number changed.
- `p8.py extract`: noted set **150/150**. `p8.py compare` vs core:
  **CLEAN**, missing=[], extra_count=0, **keydiff=[137, 138]** only.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags**.
- `boxtitle_check.py`: 21 titles, 238 body lines, **0 DEFECT,
  1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` over=+40.5px, core=40.5
  (inherited, see §4 item 6).
- `spill_sweep.py`: 26 boxes, 75 candidates, **1 SPILL, 74 OBSERVE** —
  the SPILL is P2 `WIST JE DAT?`, line `lijnnummers IC, ICD en S.`
  +7.77px below box bottom. Re-ran on core-nl: identical SPILL (same
  box, same line, same +7.77px). Inherited, see §4 item 6.
- `pdftotext -raw` print vs web: **byte-identical, 53,302 bytes each**.
- P8 measurements from `svg/p8-toets.svg` (my own parse): true last-line
  baseline (max y of all text nodes) **2624.0**; answers-block last line
  **2551.3**; answers-block minimum font **13.5px = 10.12pt ≥ 9.75pt** —
  all identical to core.
- TO-FILL literal count: edition 0, core 0 (identical).
- Q137 (2-line key): confirmed in SVG — `137. Buma no cumple el plazo
  del 17 de diciembre. — Compara con` (y=1995.68) + `el artículo de la
  página 1` (y=2011.34); P8-keys within bounds (last answer baseline
  2551.3 < 2560).

## 2. Full 150-key token-aware key-in-article check (my own script)

The builder's three-way (c) covered only 44 keys (first word of
Completar-frases keys). I ran a full 150-key check of my own
(`scratch-proof-nl-es-r2-dec08/keycheck_r2.py`, results in
`keycheck-r2.json`): every registry key's FULL token sequence searched
in the P1–P7 `.text.md` (P8 excluded so the Answers block cannot make
the search vacuous), plus a stem-only probe (a key found only inside
its own exercise stem would be flagged STEM_ONLY), plus printed-keys
(via my own `p8.py extract`) vs registry.

- **76 keys OK** (full token sequence found in P1–P7, outside own stem).
- **0 STEM_ONLY**.
- **53 letter keys** (45 Opción única + 8 Relacionar): option letters,
  not article-grounded by design.
- **7 Verdadero/Falso keys** (`Waar` / `Niet waar`): answer words, not
  article-grounded by design.
- **2 translation-redirected keys** (Q137, Q138): Spanish sentences.
  Dutch source stems verified against the articles — Q137 stem
  `Buma haalt de deadline van 17 december niet.` is the P1 lead sentence
  minus `donderdag`; Q138 stem `PSV staat bovenaan met 35 punten.`
  matches P4 (`De stand na 15 ronden: PSV 35 punten`, Q117 stem
  `PSV staat bovenaan met ___ punten.`).
- **1 writing note** (Q150): `(ejercicio abierto, texto modelo abajo)`,
  not a content key.
- **11 keys MISSING from P1–P7 text — each adjudicated below, none a
  defect:**
  - Q39 `heeft geschreven`, Q40 `heeft gewerkt`, Q41 `heeft gestaan`,
    Q42 `hebben meegezongen`: perfect-tense conjugation exercises;
    stems supply the infinitives (`schrijven`, `werken`, `staan`,
    `zingen`) and the learner forms the perfect tense. Same design
    class as Q59; keys identical to core (registry diff (a) shows
    diffs only at 137/138/150).
  - Q46 `1981`: arithmetic (`2000 − 19 = ___`), computed not quoted.
  - Q59 `scoorde`: CORE_DESIGN confirmed — stem gives infinitive
    `scoren` (`Tolu Arokodare ___ (scoren) twee keer tegen FC Utrecht.`).
  - Q133–Q136 (`Buma haalt de deadline niet.` / `Wij gaan zaterdag naar
    de kerstmarkt.` / `Ik kijk zondag naar Robinson.` /
    `Lisa luistert maandag naar de top 10.`): sentence-formation
    exercises; keys are learner-constructed from the given word prompts,
    not article quotes. All component words are in the articles.
  - Q140 `De Eerste Kamer kan het Belastingplan alleen aannemen of
    verwerpen, niet wijzigen.`: translation exercise (Spanish stem →
    Dutch); the full sentence is the translation, not a verbatim quote.
    Components verified: P1/P6 `Alleen aannemen of verwerpen — niet
    wijzigen` + `De Eerste Kamer stemt…`.
- Registry vs core (a): **147/150 match, diffs exactly {137, 138, 150}**.
- Printed vs registry (b): **149/150 match**; mismatch only Q150
  (printed `✓ Ver el texto modelo en la sección H (98 palabras)` vs
  registry `(ejercicio abierto, texto modelo abajo)`) — expected, the
  printed note replaces the registry label.
- Model essay word count re-counted by hand: **98 words** (standalone
  em-dashes not counted), within the 80–100 brief and matching the
  Q150 note `(98 palabras)`.

## 3. Freeze-diff adjudication verified independently

- F7 note-repetition drops confirmed from my own freeze-diff.json:
  `hebben meegezongen` — core P8 note repeated the key word
  (`42. hebben meegezongen — zingen hebben meegezongen` split across
  nodes); edition note is `42. hebben meegezongen — Pretérito perfecto
  de zingen`. Key present once in both. Core count 2 → edition 1.
  `identificatieplicht` — core P8 note `94. identificatieplicht —
  identificatieplicht = …` repeated the key word; edition note is
  `94. identificatieplicht — obligación de identificarse`. Key present
  once in both. Core count 5 → edition 4. Both explained, no content
  lost.
- The 8 numeric-run differences: re-verified with my own per-page
  digit-run multiset (see §1) — all owned by translated literals, no
  Dutch content number changed.

## 4. Coordinator adjudication items — verified one by one

1. **Furniture labels — CONFIRMED, not overturned.** Dutch labels kept
   (`LEVEN`, `DE WEEK IN CIJFERS`, `NU JIJ`, `OEFENINGEN`, …), Chinese
   gloss translated to Spanish (`LA VIDA`, `CIFRAS`, `TE TOCA`,
   `EJERCICIOS DE LA PÁGINA N`, …). Full non-ASCII character scan of
   all 8 edition SVGs: no CJK ideographs remain; only U+3000
   separators (125×, +16 vs core) and legitimate Dutch/Spanish
   diacritics and Latin punctuation. (One exception: a single U+FF1A
   fullwidth colon — see Issue 1 in §6. It is a punctuation leftover,
   not a furniture label.)
2. **Footer in W50 form — CONFIRMED, not overturned.** Edition footer
   nodes at y=2624: `De Lucerna　VOL.8　Texto en neerlandés
   Explicaciones en español　LUCERNA DUTCH WEEKLY` + `Página N de 8`
   on all 8 pages. Verified against the W50 nl-es web PDF text layer:
   `De Lucerna VOL.7 Texto en neerlandés Explicaciones en español
   LUCERNA DUTCH WEEKLY` — identical form, only the VOL number differs.
3. **P8 separator `— PÁGINA {pg} —` — CONFIRMED, not overturned.**
   All 8 separators present in the SVG and the PDF text layer
   (`— PÁGINA 1 —` … `— PÁGINA 8 —`).
4. **keydiff=[137,138] — CONFIRMED, not overturned.** `p8.py compare`
   re-run: CLEAN, keydiff exactly [137, 138]; any other keydiff would
   be a defect and there is none.
5. **Q59 CORE_DESIGN — CONFIRMED, not overturned.** Key `scoorde`
   absent from the articles; stem gives infinitive `scoren`; the
   article contains `scoren` only via the stem. Same class as
   zh-cn-es Q112; keys identical to core.
6. **Inherited P2 SPILL + P4 boxtitle OBSERVE — CONFIRMED as
   inherited, NOT overturned.** P2 spill re-verified on core-nl
   (identical box/line/+7.77px) and on a 2× crop of the P2 card
   (`crop-p2-spill-2x.png` in my scratch): the line `lijnnummers IC,
   ICD en S.` hangs below the cream box into blank paper — it overlaps
   NO content (clear gap to the `EN JIJ?` box below) and is fully
   legible. P4 boxtitle: viewed on the P4 card — `SPEELRONDE 16: NOG
   ONBEKEND` reaches the box's right edge but stays inside the box;
   no overlap. Both are byte-identical in the round-3 FINAL core and
   are non-blocking inherited core items, as adjudicated.
7. **Q137 kept on 2 lines — CONFIRMED, not overturned.** Two SVG
   nodes (y=1995.68 / 2011.34); P8-keys within limit (last answer
   baseline 2551.3 < 2560).

## 5. Full text read (4,180 lines) + fact/date checks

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
  zo 3 jan 2027; ma 4 jan 2027; zo 28 feb 2027; ma 30 nov; di 8 dec —
  all as printed. `Jeroen Kramer na 21 jaar` (P7) is consistent with
  `ruim twintig jaar` (P3).
- D2 junctions re-checked on the cards: P1 kicker/masthead/moth (moth
  centred on the rule, no collision), P1 box title `DE WEEK IN CIJFERS
  CIFRAS`, P2 box title `ZO ONTHOUD JE HET　RECUERDA`, P7 `HET WOORD
  PALABRA DE LA SEMANA`, P8 title band `TOETS EN ANTWOORDEN　PRUEBA Y
  RESPUESTAS`, P8 photo + caption (caption ends above the answers
  rule, no collision). U+3000 separators render as wide spaces
  throughout. No junction defect.
- 8 cards read in full: P1–P8 clean — no overflow, overlap, truncation,
  orphan line, wrong image, or footer intrusion beyond the two
  inherited items in §4.6 and Issue 1 below. Photo credits present on
  all 8 pages and match the KIT §4 list.
- `IN DEZE EDITIE` page refs correct (P2–P8, levels match KIT §1).
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes, real
  topics (Buma 17 Dec, Top 2000, Eredivisie MD17, Serious Request),
  150 exercises A2–B2, VOL.8. Correct.

## 6. Issues

### Issue 1 — One leftover Chinese punctuation mark: fullwidth colon U+FF1A in the P8 Q105 answer note

- **Location:** `svg/p8-toets.svg`, Q105 answer note, text node
  `x=1142.7 y=2222.46`: `：` (U+FF1A, rendered in `Noto Serif CJK SC`),
  between `105. zullen — wij + zullen` and `zullen horen`. Also present
  in the print and web PDFs' text layer (`105. zullen — wij + zullen：
  zullen horen`) and visible on the P8 card.
- **Evidence:**
  - Full non-ASCII scan of all 8 edition SVGs: this is the ONLY
    character outside the legitimate Dutch/Spanish/Latin set. The core
    has 44 U+FF1A; the map translated 43 of them (map.json: 43 old
    literals contain `：`, 0 new literals do); exactly this one
    standalone node survived.
  - The source literal is the Q105 registry note itself
    (`content7.py:37`: `b.ex("B1", "Completar frases", "zullen",
    "wij + zullen：zullen horen", …)`; identical in the core registry),
    so the map never covered it — a punctuation-only node the
    translation pass missed.
  - 2× crop (`crop-p8-q105-2x.png` in my scratch) shows the colon with
    visibly wider spacing than the normal ASCII colons in the
    neighbouring notes Q104/Q106/Q107 (`singular: zal stemmen`,
    `en singular: zal beginnen`).
  - Precedent: the W50 nl-es FINAL web PDF contains **0** fullwidth
    colons (verified by pdftotext count); the W51 edition contains 1.
  - Why the gates missed it: `freeze.py`'s CJK check only scans
    `[\u4e00-\u9fff\u3000]` — fullwidth punctuation (U+FF00–U+FFEF) is
    outside that range, so the 1 leftover passed the freeze gate
    silently. **Gate blind spot — recommend the coordinator extend the
    freeze CJK scan to U+FF00–U+FFEF (or all non-Latin punctuation) so
    the next fan-out cannot repeat this.**
- **Fix:** replace the `：` (U+FF1A) in the Q105 note with an ASCII `:`
  (U+003A, Newsreader, as in the neighbouring notes), re-render P8,
  re-run the gates. The surrounding nodes are absolutely positioned,
  so no reflow is expected; verify the P8 card and the PDF text layer
  (count of `：` must be 0) after the fix.
- **Severity:** small but real — a Chinese punctuation mark left in the
  Spanish explanation layer, visible in print. The edition's own
  translation rule replaced 43/44; this is the 44th.

No other issues found. All 7 coordinator adjudication items stand as
confirmed; the P2 spill and P4 boxtitle remain non-blocking inherited
core items (visually verified: no content overlap).

**Verdict: NOT FINAL — 1 issue.**
