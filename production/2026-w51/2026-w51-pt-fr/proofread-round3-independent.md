# Proofread round 3 (independent) — W51 pt-fr fan-out, 2026-12-08

Independent proofread (SOP §8, full round) of edition `2026-w51-pt-fr`
(target pt, reader fr). Round-2 fix (text.md Q150 export defect) re-verified
from scratch; nothing below is taken from the builder's or the fix agent's
logs on trust.

## 0. SHA verification (all four match the dispatch)

| file | bytes | sha256 | dispatch | result |
|---|---|---|---|---|
| `2026-w51-pt-fr.text.md` | 51,647 | `6f6c54c417357190097663faf631d65817262294705482ad62e4365db56a0471` | same | MATCH |
| `Lucerna-VOL8.pdf` (print) | 9,429,135 | `38f05942bf611fac223c0fccec1dbf526bb281432c197b0c0d619c3aac7c82f0` | same | MATCH |
| `Lucerna-VOL8.web.pdf` | 936,691 | `333171da1ab0171406b652a81226676fd37aa24992cd5cf5e45a25ea24d90947` | same | MATCH |
| `ABSTRACT.txt` | 488 | `26d03af1d97935e5d0dbeb64208c80ea5f2c93085d4957f521ea05b11266e5d4` | same | MATCH |

## 1. Issues found

### Issue 1 — Q98 answer key is singular where the stem requires plural (CONTENT; in text.md AND both PDFs; root cause in the core registry)

- **Locations:**
  - `2026-w51-pt-fr.text.md:1229` — `98. [B2] Complétez la phrase — internação (internação = l'hospitalisation)`
  - Print PDF P8, answers area — `98. internação — internação = l'hospitalisation` (visible on the P8 card)
  - Web PDF P8 — same line (print/web `pdftotext` byte-identical, see §3)
  - Registry: edition `content56.py:234` — `e.ex("B2", "Complétez la phrase", "internação", "internação = l'hospitalisation", "As ___ por covid-19 estão crescendo em dez estados.", …)`
  - Root: core-pt `content56.py:234` — same key `internação` for the same stem (core `content56.py:223` C-section confirms the article form: `As internações ___ (estar) crescendo em dez estados.`).
- **What is wrong:** the exercise stem is `As ___ por covid-19 estão crescendo em dez estados.` — plural article `As` + plural verb `estão`. The printed key `internação` (singular) yields the ungrammatical sentence `As internação por covid-19 estão crescendo`. The article itself (P6, first paragraph) says `as internações … estão crescendo`. The correct key is **`internações`**.
- **Scope check (same defect class, whole edition):** ran an agreement sweep over all fill-in stems in the edition registry (plural/singular article immediately before `___` vs key number): Q98 is the **only** mismatch. All other fill-ins agree (e.g. P5 B `Os ___ fecham às 13h.` → `portões`; P6 C `As internações ___ (estar)` → `estão`; P6 D Q97/Q99/Q100 singular stems with singular keys). All 150 keys were also read against their stems manually; no other key is wrong.
- **Why it was missed before:** core-pt proofread rounds 1–3 contain no mention of Q98/`internação` (checked by grep); the key matches the word-bank citation form (`internação · linhagem · adesão · reforço`), so a key-vs-bank check passes — only a key-vs-stem agreement check catches it.
- **Fix suggestion:** change the registry key in the **core** first (`core-pt/content56.py:234`, key `internação` → `internações`; adjust its note gloss to the plural form, `internações = ficar no hospital para tratamento`), then re-export this edition's text.md and re-render P8 (both PDFs). The word-bank box (`content56.py:231`, citation forms) stays as is — learners inflect from the bank; the key must be the inflected form. The P8 printed answer line then reads `98. internações — internações = l'hospitalisation` (edition note gloss likewise pluralised).

## 2. Round-2 fix re-verified (Q150) — FIXED, no longer an issue

- `2026-w51-pt-fr.text.md:1333` reads `150. ✓ Texte modèle ci-dessous (100 mots)`; `grep "Texto modelo abaixo"` in text.md: 0 hits. Only the Q150 line changed vs round 2 (diff of the fix log's claim re-checked: the Answers section is 150 lines, continuous 1–150).
- PDF layer (never re-rendered): `content8.py:139` tests `if e_["type"] == "Écriture"` and prints `{n}. ✓ {note}`; print PDF P8 and web PDF P8 both contain `150. ✓Texte modèle ci-dessous (100 mots)`; visible on the P8 card. ✓ in place at all three levels.
- Model text: 100 words by the source's own rule (`content8.py:109`: em dash excluded), byte-identical to the core `MODELO` source and to the core print PDF P8 model text; text.md model == PDF model.
- Full Answers cross-check (my own script, `scratch-proof-pt-fr-r3-dec08/answers_compare.py`): text.md Answers 1–150 vs print-PDF P8 answers — all 150 match; the only raw diffs are the footer text my joiner appends to Q150 and the `✓` extraction spacing (artifacts, not real differences). `p8.py compare` independently: CLEAN (see §3).
- Same-class sweep for the pt-family export defect (raw Portuguese registry key exposed in text.md Answers): only Q150's key was a meta-label; all other 149 lines print legitimate answer content identical to the PDF. No other occurrence.

## 3. Gates re-run (independent, this round)

Scratch (all logs/scripts/cards):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-fr-r3-dec08/`

- **`freeze.py diff`** (core-pt/svg vs edition svg): **rc=0, PASS in substance.** Added CJK = 1 × U+3000 only (P1, a bare full-width-space furniture separator in the French masthead strip — the French top strip has 3 segments vs the core's 2); added Latin strings 410, all French explanation layer. Per-page added/removed counts: p1 +29/−27, p2 +30/−30, p3 +38/−38, p4 +30/−30, p5 +35/−34, p6 +22/−23, p7 +40/−40, p8 +187/−200. `--strict-cjk` not applicable to this edition (pt target, French reader layer; per the pt-zh-tw 2026-12-08 ruling).
- **Core inheritance:** core-pt `svg/p8-avaliacao.svg` on disk is sha256 `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985` — the KIT §4 pin, **not** the stale `2e39c005…` seen in round 2. No re-reading discrepancy.
- **`p8.py compare`** (core vs edition P8 SVG, total 150): **CLEAN** — core 150 noted, edition 150 noted, missing=[] extra_count=0 uncertain=[] keydiff=[].
- **`occlusion_audit.py`** (selftest first: OK, all 6 planted classes fired, clean controls silent): **0 flags** on the edition SVGs.
- **`boxtitle_check.py`**: **0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles, 228 body lines).
- **`spill_sweep.py`**: **0 SPILL, 69 OBSERVE** (same below-threshold class as the core's; none is a spill).
- **Print vs web `pdftotext`**: plain diff **0** (48,934 bytes each), `-layout` diff **0**. Text layer present.
- **P8 true last content baseline** (my own measure, PDF span origins, footer spans excluded): **1912.9 pt = 2550.5 SVG px**, last line `118. A — 4e bougie (violette) le dim. 20.` — **29.5 px clear** of the 2580 px footer band. (Raw max span origin 2624 px is the footer furniture itself.) P8 min font **10.125 pt**, whole-doc min **10.125 pt** — above the SOP §1.1 floor of 9.75 pt. KIT's 10.125 pt claim confirmed independently.
- **Key-in-article** (token-aware run, body-only, all 150 keys): **7 misses, identical in core and edition, 0 edition-only misses** — Q16 `compara`, Q18 `recebemos`, Q40 `anunciaram`, Q76/77 `sairá`, Q78 `sairão`, Q79 `começará`: conjugated verb forms whose infinitives ARE in the body (core design). Q24 `34` resolves (body has `34%`). Multi-word construction/rewrite keys (Q44–46, Q133–140) are assembled from body words, as designed.
- **F1-analog (furniture labels)**: all `head()` + `band()` calls in the five edition content files byte-identical to core-pt (diff empty on all five files); Portuguese section/exercise heads fully retained (incl. P7 B2 `B2　O FUTURO DO SUBJUNTIVO`). No `EXPLICAÇÕES EM PORTUGUÊS` / `SEMANÁRIO PORTUGUÊS` left in any edition SVG; the single `RESPOSTAS` hit in p8 is the P8 band title `AVALIAÇÃO E RESPOSTAS` (core head, retained by design); `Página` hits are core-article cross-refs (P7 FRASES attributions `(Página 1)` … `(Página 7)`), not furniture. No F1-type defect. (Note: the dispatch's "Chinese labels" phrasing does not apply to this edition — there are no Chinese furniture labels in a pt-fr edition; the applicable check is the Portuguese-heads-retained / French-gloss-only check above, which passes.)
- **D2 (CJK↔Latin boundaries)**: all U+3000s are standalone furniture separator text elements (ED P1 13 vs core 12 — the one extra is the French masthead strip's third segment); PDF text shows proper gaps at every boundary (e.g. footer `A Lucerna HEBDOMADAIRE PORTUGAIS VOL.8 TEXTES EN PORTUGAIS EXPLICATIONS EN FRANÇAIS` on all 8 pages). **PASS**, no eaten space.
- **Dates/weekdays** (`date -d`, America/Sao_Paulo, all claims in the issue): 14/12 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 25 Fri, 1 Jan 2027 Fri, 6 Dec Sun, 7 Dec Mon, 9 Dec Wed, 24 Jan 2027 Sun, 26 Jan 2027 Tue, 27 Jan 2027 Wed, 18 Jan 2027 Mon, 21 Nov Sat, 2 Dec Wed, 5 Dec Sat, 3 Dec Thu, 19 Nov Thu, 13 Dec Sun, 29 Nov Sun, 4 Dec Fri, 31 Dec Thu, 30 Nov Mon, 26 Dec Sat, 1 Dec Tue — **all match the text**.
- **Facts/figures cross-check** (read against the text): 82 / 75 pts, 2 × 1, 21 goals, 50.4% + 49.6% = 100%, 8,193 deaths, 65,706 / 5,850, 8,147 vagas, R$ 691, 363k queue, Anitta 10 / João Gomes 6 / Jão & Marina Sena 5 / 19 categories, Sandy & Junior 6 + 6 dates, 20 years after the duo ended (2007→2027), 8 years after the 2019 tour — **all internally consistent**.
- **TO-FILL**: exactly **×1** (P3 Prêmio Multishow 2026 winners, ceremony 9 Dec, after press time), carried verbatim from the core; no winners invented. TODO/FIXME hits in text.md are all the Portuguese word `todo/todos` (`todo mundo`) — false positives.
- **ABSTRACT.txt**: French, single line, no ASCII double quotes, names real topics + 150 exercices + A2–B2. **OK.**
- **Visual — all 8 cards viewed** (rendered from the print PDF at 110 dpi, `scratch-proof-pt-fr-r3-dec08/cards/p1.png` … `p8.png`): P1 masthead/headline/Washoe photo + French caption/quiz; P2 article/boxes/E VOCÊ?/gloss note; P3 Roberto Carlos photo + French caption/Advent box/TO-FILL placeholder; P4 Fix-1 gloss box (5 lines, fits)/timeline table/closing note in PT; P5 `8.147 vagas` in the article/library photo + French caption; P6 chart (50.4/49.6 bars)/timeline/gloss note; P7 three level columns with French translations tight to the quotes/error clinic/readers' corner + disclosure/Thomas Nast photo + French caption/VOL.9 preview; P8 assessment A–H/RÉPONSES 1–150/Q150 ✓/Copacabana photo + French caption. **No overflow, overlap, truncation, orphan, wrong image, or footer intrusion on any page.**
- **Not re-run:** `run.py` (would rewrite the shipped SVGs; the rendered artifacts were verified directly instead). No git operations, no publish, no edits to the edition or the core — only this report was written into the edition directory.

## 4. Non-defects noted (carried from the core, by design)

- P4 closing note `Nota: esta edição fechou em 7 de dezembro…` stays in Portuguese (press-time note; pt-de did the same).
- P8 page separators translated (`— Page {pg} —`); E VOCÊ? prompts fully translated including the question; match instruction shortened to `Associez les mots` — deliberate W51 deviations, per KIT.
- Q56–59 comparatives compare goals to points (number-only practice, as in the core).
- P7 A2 column repeats the `em`-with-date point (deliberate recapitulation, noted in core round 3).
- Q16 note glosses `você` as `(tu)` — standard French pedagogical rendering of Brazilian `você`; the answer form `compara` is correct. Not a defect.
- P5 exercise A has two stems starting `A reaplicação do Enem é...` (Q68 dates, Q69 eligibility) — distinct options, core design. Not a defect.

## Verdict

**Verdict: NOT FINAL — 1 issue.**

(1 edition issue: Q98 answer key `internação` must be `internações`. The round-2 Q150 defect is fixed and verified at text, PDF, and card level.)
