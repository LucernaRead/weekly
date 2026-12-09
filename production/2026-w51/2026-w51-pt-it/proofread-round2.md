# Independent proofread round 2 — 2026-w51-pt-it (Portuguese target × Italian reader, VOL.8)

Proofreader: independent round-2 (not the builder). Issue week 2026-12-14 – 2026-12-20.
Fan-out of core-pt (round-3 FINAL). Method: SOP §8 full round from scratch —
SHA check, full 1,333-line text read, all 150 answers re-verified, all gates
re-run with the shared tools, all 8 cards viewed.

## SHA verification (all four match the coordinator's values)

- print PDF `Lucerna-VOL8.pdf` (9,426,714 B):
  `c2f6643cdae4002c8a6faf380165b71eb004d5f6cb10bb508a05cbd7109710f9` ✓
- web PDF `Lucerna-VOL8.web.pdf` (934,257 B):
  `7d81f36b58cbf514925a47ac4c54cad2e7fd326f292f6c8bf9d21c71418f4a80` ✓
- text `2026-w51-pt-it.text.md` (51,036 B):
  `0baf13968d6d608a8ffe4c1250298adc323f4eaa84e0e9c57f4e05f91850818c` ✓
- `ABSTRACT.txt` (332 B):
  `b7cc01931b22880da7c29920037baeef818683f4472ea09fbb7a2d8738bd3dac` ✓

## Gates re-run (independent, shared tools, scratch `scratch-proof-pt-it-r2-dec08`)

- `freeze.py baseline` (core rebuilt from `core-pt` sources, compared to shipped
  core SVGs): **8/8 byte-identical**, including p8 `aba91276bff825bb…` — the
  restored core baseline is confirmed against a fresh rebuild. The stale-p8
  anomaly from the KIT is resolved: shipped core now matches the KIT §4
  baseline on all 8 pages.
- `freeze.py diff` (core vs edition): added CJK characters **1** (one U+3000
  furniture separator on P1); added Latin strings **397** — Italian
  explanation layer / P8 Italian notes / re-wrap fragments only. No added
  CJK text.
- `p8.py extract`: noted set **150 of 150**. `p8.py compare` vs restored core:
  **CLEAN** (missing=[], extra_count=0, uncertain=[], keydiff=[]).
- `occlusion_audit.py` (real run, not --selftest): selftest OK (all six planted
  classes fired, clean controls silent); edition **0 flags**, core 0 flags,
  NEW vs core 0.
- `boxtitle_check.py`: 20 titles, 226 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 31 boxes, **0 SPILL, 68 OBSERVE** — all 68 are
  below-threshold near-box texts (SIDE/BELOW/ABOVE adjacent-column content);
  checked against the 8 viewed cards, none is a spill.
- Text layer: `pdftotext` print vs web **byte-identical, 48,324 bytes**
  (plain and `-layout`); both PDFs 8 pages.
- P8 min answer font (PyMuPDF, re-measured): **10.125 pt** (≥ 9.75 pt floor,
  same as core).
- P8 true last baseline (SVG text max y, footer excluded): **2547.5 px**
  (answer 79, col 1); footer hline 2596 — **48.5 px clean gap**. P1 true last
  baseline **2517.9 px**; no ink crosses the footer line.
- Registry keys vs core: **150/150 identical, 0 diffs**.

## F1 fix re-verified (P8 match-set instruction overflow)

- P8 SVG contains `Abbina parola e definizione` exactly **1×**; the old string
  `Abbina la parola alla definizione` is **absent** (grep 0).
- On the P8 card the F-section header `141–144. Abbina parola e definizione`
  fits on one line with no overlap into column 3; the occlusion audit after
  the rebuild is 0 flags. The other P8 match-set instruction (P2 section D,
  same string) also fits on one line. Fix confirmed.

## Strict token-aware key-in-article (all 150 keys, article body only)

Script: `scratch-proof-pt-it-r2-dec08/key_in_article_r2.py` (case/punct/
thousands-insensitive, no skips — numeric keys checked too; body = text.md
before the `RESPOSTAS` answers heading at line 1031).

- Edition misses: **10 / 150** — Q18 `recebemos`, Q40 `anunciaram`,
  Q76/77 `sairá`, Q78 `sairão`, Q79 `começará` (conjugated verb forms),
  Q138 `«Duna» vai estrear na quinta.`, Q139 `A covid subiu em dez estados.`,
  Q140 `O verão começará na segunda, 21.` (composed rewrite sentences),
  Q150 `Texto modelo abaixo` (writing placeholder).
- Same check run against core-pt: **11 misses** — all 10 edition misses are
  also missed in core (core additionally misses Q137, which the edition finds
  via the P1 lead sentence). **Zero edition-only misses.** All 10 are
  by-design classes already accepted in core (FINAL); no fan-out defect.
- Note: the KIT prose says "9 misses" but its own class list sums to 10
  (6 + 3 + 1); the measured count is 10. KIT prose slip only, not an edition
  defect. (Core measured 11 here vs KIT's "12" — normalisation difference,
  same conclusion.)

## Full text read (1,333 lines) — findings

- Answers 1–150 continuous, no gaps or duplicates; every answer re-checked
  against its stem and the article: all correct, including Q56–59
  comparatives (82>75, 5<6, 4>2, 21<82), Q123 quina (prize goes to the
  quina when nobody hits six), Q125 Multishow Wed 9, Q128 Thomas Nast
  desenhista, Q141–144 match mapping, Q145–149 (all A, each verified).
- Dates/weekdays verified with `date -d` (America/Sao_Paulo): issue week
  Mon 14 – Sun 20 Dec 2026; Sun 6 / Mon 7 Dec (final, Fuvest days 1–2);
  Thu 3 Dec (InfoGripe bulletin); Wed 9 Dec (Multishow); Mon 21 Dec (summer
  starts, 17h50); Fri 25 Dec (Christmas); Sat 26 Dec (Encontro de Natal);
  Fri 1 Jan 2027 (Mega draw, 11h); Sun 24 Jan 2027 (Supercopa);
  Tue 26 / Wed 27 Jan 2027 (Fuvest 1st call / Unesp final); Mon 18 Jan 2027
  (Enem scores). All match the printed weekdays.
- Chart arithmetic: 50.4% + 49.6% = 100.0%; ten states listed + DF; 8,193
  SRAG deaths figure used consistently.
- P7 quotes: all 8 verified verbatim from this issue's articles with the
  correct source page (P1 ×2, P2, P3, P4, P5, P6, P7).
- Q150 model text: **100 words** by the builder's stated rule
  (`content8.py:109`, standalone em-dash token excluded; 101 whitespace
  tokens minus the one "—" token). The printed "100 parole" is correct;
  the model text in text.md is byte-identical to `MODELO` in `content8.py`.
- Italian explanation layer: glosses, instructions, prompts, captions,
  answer notes and furniture all read as correct Italian; Portuguese target
  content is byte-identical to core (freeze diff). Deliberate keeps verified:
  P7 quote glosses and `(Página N)` in Portuguese; P4 press-time note in
  Portuguese; Q150 stem in Portuguese; P3 Multishow TO-FILL in Portuguese.
- Abstract: `ABSTRACT.txt` in place — Italian, single line, no ASCII double
  quotes, names VOL.8, the real topics (Dunesday, 13th instalment, Mega da
  Virada, Palmeiras penta, Fuvest, covid), 150 exercises, A2–B2, dates
  14–20 dicembre 2026. Facts taken only from this issue.
- TO-FILL appears **once** (P3 Prêmio Multishow 2026 winners, ceremony
  9 December, after press time) — carried verbatim from core, not a defect.
  VOL.7 appears once, in the core-inherited readers'-corner disclosure
  sentence. No TODO / FIXME / W50 / VOL.6 / W49 (the five grep hits for
  "TODO" were the Portuguese words "todos"/"todo mundo").
- Q39/Q111/Q112: not applicable to this edition (pt target) — no check
  required, none performed.

## 8 cards viewed (overflow / overlap / truncation / orphan / wrong image / footer)

- P1 capa: clean; masthead `A Lucerna`, VOL.8, 14–20 DICEMBRE 2026; quiz
  ends above the footer; Washoe Theater photo + Italian caption.
- P2 vida: clean; match-set D header fits on one line.
- P3 cultura: clean; Roberto Carlos photo + Italian caption; TO-FILL
  printed as the core placeholder.
- P4 esporte: clean; date strip and press-time note correct.
- P5 jovens: clean; library photo + Italian caption.
- P6 aprofundamento: clean; chart bars match 50.4/49.6.
- P7 língua: clean; three level columns in place, error clinic in the right
  rail, quotes with correct page attributions, VOL.9 next-week bar.
- P8 avaliação: clean; F1 fix confirmed visually (see above); answers
  1–150 all present, last line `150. ✓ Testo modello sotto (100 parole)`;
  Copacabana photo + Italian caption; footer clean.

## Observations (non-blocking, recorded for the core record — not defects in this edition)

1. Q98: the P6 word-bank key is the singular lemma `internação`, but the
   stem reads "As ___ por covid-19 estão crescendo" (plural slot). Core-pt
   carries the identical key/stem (verified in `core-registry.json`), and the
   section convention is lemma insertion from the word box; core is FINAL,
   so this is logged here for core, not held against this fan-out.
2. P1 gloss box lists `bolão` / `quina` (week vocabulary); `quina` also
   appears in P8 Q123. Identical box in core — inherited, not a defect.

**Verdict: FINAL — 0 issues.**
