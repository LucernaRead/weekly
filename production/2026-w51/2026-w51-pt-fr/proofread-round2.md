# Proofread round 2 (independent) — W51 pt-fr fan-out, 2026-12-08

Independent proofread (SOP §8, full round) of edition `2026-w51-pt-fr`
(target pt, reader fr). Builder self-pass was round 1 (CLEAN, text level).
This round re-ran every mechanical gate from scratch and read the full
text export + all 8 rendered cards. Nothing below is taken from the
builder's logs on trust.

## 0. SHA verification (all four match the dispatch)

| file | bytes | sha256 | dispatch | result |
|---|---|---|---|---|
| `2026-w51-pt-fr.text.md` | 51,684 | `a5635b11…3797` | `a5635b11…3797` | MATCH |
| `Lucerna-VOL8.pdf` (print) | 9,429,135 | `38f05942…82f0` | `38f05942…82f0` | MATCH |
| `Lucerna-VOL8.web.pdf` | 936,691 | `333171da…0947` | `333171da…0947` | MATCH |
| `ABSTRACT.txt` | 488 | `26d03af1…66e5d4` | `26d03af1…66e5d4` | MATCH |

## 1. Issues found

### Issue 1 — text.md:1333, Q150: raw Portuguese registry key exposed, no ✓ (EXPORT LAYER; PDF itself is correct)

- **Location:** `2026-w51-pt-fr.text.md:1333`
  (Answers section, last line):
  `150. [B1] Écriture — Texto modelo abaixo (Texte modèle ci-dessous (100 mots))`
- **Should be:** `150. ✓ Texte modèle ci-dessous (100 mots)`
- **What is wrong:** the fan-out text exporter prints every answer as
  `{n}. [{level}] {type} — {key} ({note})` with no open-question branch,
  so the raw Portuguese registry key `Texto modelo abaixo` ("model text
  below") leaks to French readers, and the `✓` marker that the PDF
  prints is missing. Same defect class as pt-ja round-2 (coordinator
  flag, verified same in this edition). The core's own text.md:1984 has
  the `✓` branch (`150. ✓ Texto modelo abaixo (100 palavras)`), and the
  PDF renderer (`content8.py:139-140`, `if e_["type"] == "Écriture"`)
  prints `150. ✓ Texte modèle ci-dessous (100 mots)` — verified present
  in both the print and the web PDF, and visible on the P8 card.
  The PDF is correct; only the `.text.md` export is wrong.
- **Scope check (per coordinator flag):** scanned all 150 Answers lines
  for the same raw-key exposure. Only Q150's key is a meta-label rather
  than an answer. The other multi-word keys (Q44–46, Q133–136
  construction sentences; Q137–140 rewritten sentences) are legitimate
  answer content, printed identically in the PDF. Automated comparison
  of all 150 text.md Answers lines against the rendered PDF P8 answers:
  Q150 is the only real divergence (the 7 other diffs in the raw
  comparison are my joiner appending the `— Page N —` separators, and
  the `✓` spacing is a PyMuPDF extraction artifact, not a real
  difference).
- **Root cause (as flagged by coordinator):** `export_text_fanout.py`
  has no open-question branch.
- **Fix suggestion:** add the `✓` branch to the exporter (mirror
  `content8.py:139-140`: open question prints `{n}. ✓ {note}` with no
  key), re-export, re-verify the `.text.md` SHA. Do not touch the PDF
  or the SVG for this.

## 2. Reference incident during this round (NOT an edition defect)

- At ~23:30 UTC, when I first ran `p8.py compare` and `freeze.py diff`,
  the reference file `core-pt/svg/p8-avaliacao.svg` on disk was STALE:
  sha256 `2e39c005…`, mtime 2026-12-08 23:22:05 UTC, containing only the
  38 P8-assessment answers numbered 1–38 (single `— Página 8 —`
  separator), while the core KIT §4 pins sha256 `aba91276…` and the core
  print/web PDFs' P8 both contain all 150 answers globally numbered.
  Core p1–p7 SVGs matched their KIT pins exactly, so only p8 was stale.
  Consequence at the time: `p8.py compare` → PARSE_FAIL rc=2, and the
  freeze P8 numbers were polluted (added 227 / removed 108, incl. the
  phantom `29–32.` vs `141–144.` numbering gap).
- The file was restored to the pinned version during this round
  (mtime 2026-12-08 23:36:36 UTC, sha256 now `aba91276…`, 150 answers,
  all 8 page separators). I re-ran both gates after the restore — see
  §3. I did not touch the core myself (ban), and I do not know who
  restored it; coordinator may want to confirm the restore source.
  This incident is recorded here because it explains the first
  PARSE_FAIL; it is not counted as an edition issue.

## 3. Gates re-run (independent, this round)

Scratch (all logs/scripts):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-fr-r2-dec08/`

- **`freeze.py diff`** (core-pt/svg vs edition svg; re-run after the
  §2 restore): **PASS in substance.** Added CJK = 1 × U+3000 only
  (P1, a bare full-width-space furniture separator in the French
  masthead strip — the French top strip has 3 segments vs the core's 2);
  added Latin strings 410, all French explanation layer. I audited the
  full added/removed string lists (P1–P8, `freeze-audit-r2.txt` +
  `freeze-p8-r2b.txt`): every removed string is a Portuguese
  instruction / gloss / furniture / P8 answer note, or a re-wrapped
  caption fragment — 0 article strings removed. P8 exercise area
  differs from the core only in the 15 expected French strings
  (type labels `Construisez`/`Réécrivez`/`Associez les mots`,
  open-question bridge, Copacabana caption).
- **`p8.py extract`** (edition P8 SVG, total 150): **150/150 noted.**
- **`p8.py compare`** (core vs edition P8 SVG; re-run after the §2
  restore): **CLEAN** — missing=[] extra_count=0 uncertain=[]
  keydiff=[] (first run PARSE_FAIL, see §2). Cross-check independent
  of the SVG: edition P8 keys vs the core **print PDF** P8 answers,
  key-by-key: **150/150 identical** (`p8-pdf-keycompare-r2.txt`).
- **`occlusion_audit.py`** (selftest first: OK, all 6 planted classes
  fired, clean controls silent): **0 flags** on the edition SVGs.
- **`boxtitle_check.py`**: **0 DEFECT, 0 OBSERVE, 0 marginal**
  (20 titles, 228 body lines).
- **`spill_sweep.py`**: **0 SPILL, 69 OBSERVE** (same below-threshold
  class as the core's; none is a spill).
- **Print vs web `pdftotext`**: plain diff **0** (48,934 bytes each),
  `-layout` diff **0** (106,811 bytes each). Text layer present.
- **P8 true last content baseline** (my own measure, PDF span origins,
  footer spans excluded): **1912.94 pt = 2550.59 SVG px**, last line
  `118. A — 4e bougie (violette) le dim. 20.` — **29.41 px clear** of
  the 2580 px footer band. (Raw max span origin 2624.00 px is the
  footer furniture itself.) P8 min font **10.125 pt**, whole-doc min
  **10.125 pt** — above the SOP §1.1 floor of 9.75 pt.
- **Q150 ✓ condition** (the pt-es/pt-en latent-bug class): verified
  independently at three levels — source `content8.py:111` type is
  `"Écriture"` and `:139` tests `== "Écriture"` (matches core
  `:140`); print PDF P8 contains `150. ✓Texte modèle ci-dessous
  (100 mots)`; web PDF likewise; P8 card shows it. **✓ in place.**
  The only Q150 defect is the text.md export (Issue 1).
- **Key-in-article** (my own token-aware run, body-only, all 150
  keys): **7 misses, identical in core and edition, 0 edition-only
  misses** — Q16 `compara`, Q18 `recebemos`, Q40 `anunciaram`,
  Q76/77 `sairá`, Q78 `sairão`, Q79 `começará`: conjugated verb
  forms whose infinitives ARE in the body (core design). Q24 `34`
  resolves (body has `34%`). Multi-word construction/rewrite keys
  (Q44–46, Q133–140) are assembled from body words, as designed.
- **F1-analog (furniture labels)**: all **34 `head()` + 7 `band()`**
  calls byte-identical to core-pt; Portuguese section/exercise heads
  fully retained (incl. P7 B2 `B2　O FUTURO DO SUBJUNTIVO`). No
  F1-type defect. No `EXPLICAÇÕES EM PORTUGUÊS` / `SEMANÁRIO
  PORTUGUÊS` left in any edition SVG; the single `RESPOSTAS` hit in
  p8 is the P8 band title `AVALIAÇÃO E RESPOSTAS` (core head,
  retained by design); `Página` hits are core-article cross-refs
  (`(Página 2)`, FRASES attributions), not furniture.
- **D2 (CJK↔Latin boundaries)**: all U+3000s are standalone furniture
  separator text elements (ED P1 13 vs core 12 — the one extra is the
  French masthead strip's third segment); PDF text shows proper gaps
  at every boundary, no eaten space. **PASS.**
- **Dates/weekdays** (`date -d`, all claims in the issue): 14/12 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 25 Fri,
  26 Sat, 31 Thu, 1 Jan 2027 Fri, 21 Nov Sat, 6 Dec Sun, 9 Dec Wed,
  3 Dec Thu, 19 Nov Thu, 13 Dec Sun, 7 Dec Mon, 24 Jan 2027 Sun —
  **all match the text**.
- **Model text Q150**: **100 words** by strict count (em dash not a
  word), byte-identical to the core's model text.
- **Facts/figures cross-check** (read against the text): 82 / 75 pts,
  2 × 1, 21 goals, 50.4% + 49.6% = 100%, 8,193 deaths, 65,706 /
  5,850, 8,147 vagas, R$ 691, 363k queue, Anitta 10 / João Gomes 6 /
  Jão & Marina Sena 5 / 19 categories, Sandy & Junior 6 + 6 dates,
  20 years after the duo ended (2007→2027), 8 years after the 2019
  tour — **all internally consistent**; `8.147 vagas` ×1 and `8.747`
  ×0 in both PDFs.
- **TO-FILL**: exactly **×1** (P3 Prêmio Multishow 2026 winners,
  ceremony 9 Dec, after press time), carried verbatim from the core;
  no winners invented. TODO/FIXME hits in text.md are all the
  Portuguese word `todo/todos` (`todo mundo`) — false positives.
  VOL.7 ×1 is the legitimate P7 readers'-corner disclosure.
- **ABSTRACT.txt**: French, single line, no ASCII double quotes,
  names real topics + 150 exercices + A2–B2. **OK.**
- **Visual — all 8 cards viewed**: P1 masthead/headline/Washoe photo
  + French caption/quiz; P2 article/boxes/E VOCÊ?/gloss note; P3
  Roberto Carlos photo + French caption/Advent box/TO-FILL placeholder;
  P4 Fix-1 gloss box (5 lines, fits)/table/closing note in PT; P5
  `8.147 vagas` in the article/library photo + French caption; P6
  chart (50.4/49.6 bars)/timeline/gloss note; P7 three level columns
  with French translations tight to the quotes/error clinic/readers'
  corner + disclosure/Thomas Nast photo + French caption/VOL.9
  preview; P8 assessment A–H/RÉPONSES 1–150/Q150 ✓/Copacabana photo
  + French caption. **No overflow, overlap, truncation, orphan,
  wrong image, or footer intrusion on any page.**
- **Not re-run:** `run.py` (would rewrite the shipped SVGs; the
  rendered artifacts were verified directly instead). No git
  operations, no publish, no edits to the edition or the core — only
  this report was written into the edition directory.

## 4. Non-defects noted (carried from the core, by design)

- P4 closing note `Nota: esta edição fechou em 7 de dezembro…`
  stays in Portuguese (press-time note; pt-de did the same).
- P8 page separators translated (`— Page {pg} —`); E VOCÊ? prompts
  fully translated including the question; match instruction shortened
  to `Associez les mots` — deliberate W51 deviations, per KIT.
- Q56–59 comparatives compare goals to points (number-only practice,
  as in the core).
- P7 A2 column repeats the `em`-with-date point (deliberate
  recapitulation, noted in core round 3).

## Verdict

**Verdict: NOT FINAL — 1 issue.**

(1 edition issue: text.md:1333 Q150 export defect. The §2 core-SVG
staleness was a transient reference problem, resolved by restore
during this round, and is not counted as an edition issue.)
