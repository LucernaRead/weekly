NOT FINAL — 1 blocking defect (stale print/web PDFs and cards do not match the current SVG/source); all other checks in this round pass. Re-render required, then a fresh full proofread round.

# Proofread round 2 (independent) — 2026-w52-ru-fr (VOL.9, target ru, reader fr)

Independent proofreader, sceptical pass. Read in full: SOP
(`/home/hatch/workspace/weekly-direct/SOP.md`), generic brief
(`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`),
this edition's WEEKLY-KIT.md / SYNC-LOG.md / proofread-round1.md
(builder self-check, treated as untrusted), the full
`2026-w52-ru-fr.text.md` (P1–P8, all 150 exercises, answer key, model
essay) against core-ru, and the W51 ru-fr KIT. No source was modified;
no insert/commit/push; `/home/hatch/workspace/weekly-direct` untouched.
Scratch work was done outside the edition dir and cleaned up.

## Blocking defect

### 1. Print PDF, web PDF and cards are stale: byline differs from current SVG/source on pages 1, 2, 3, 5, 6 — equivalence claim does not hold

The builder kept the predecessor's PDFs (and cards) on a
character-multiset argument. I re-ran that comparison independently,
per page: SVG `<text>` nodes (current `svg/*.svg`) vs `pdftotext`
output of `Lucerna-VOL9-ru-fr.pdf`, character multiset ignoring
whitespace.

- Pages 4, 7, 8: exact match (3,855 / 3,349 / 7,280 non-space chars).
- Pages 1, 2, 3, 5, 6: PDF has 13 more non-space characters per page
  (e.g. p1: SVG 3,257 vs PDF 3,270). The difference is exactly one
  byline string per page:
  - PDF and cards print: «De la rédaction de Lucerna　Niveau de lecture : A2»
    (p3: «…Niveau de lecture : A2 → B1»; p5 B1; p6 B2).
  - Current SVG and source print: «Rédaction de Lucerna　Niveau : A2»
    (content12.py:158, content34.py:16, content56.py:16 and :137;
    p2 same short form in SVG).
  - Page 4 matches because both versions read «Rédaction sportive de
    Lucerna　Niveau : B1» — which also means the shipped PDF is
    internally inconsistent (long byline on 5 pages, short on p4),
    while the current source is consistent.
- Timestamps corroborate staleness (UTC, 2026-12-14): cards
  16:00:58–16:01:23, print PDF 16:04:00, web PDF 16:05:29, sources
  rebuilt 16:06:26, text.md 16:11:12, current SVGs 16:56–16:58.
  I verified visually: PDF page 1 and card p1 both show the long
  byline; the current p1 SVG contains the short byline. The 8 cards
  are therefore also stale on the same 5 pages, so the KIT's
  "8 cards viewed" does not cover the current SVG layout, and the
  KIT/SYNC-LOG claim "predecessor PDFs are content-current …
  char-multiset proof they match current SVG text (masthead glyphs
  excepted)" is incorrect — the difference is body furniture, not
  masthead glyphs.
- Apart from this byline, PDF text and current SVG text agree
  character-for-character on every page (multiset), and print vs web
  `pdftotext` output is byte-identical (64,746 B each; `-layout`
  also identical, 125,844 B). So the defect is precisely scoped,
  but equivalence as claimed is false.

Required fix: re-render print PDF, web PDF and the 8 cards from the
current SVG/source (deciding first which byline wording is intended
— both are acceptable French; the current source's short form is at
least consistent across pages), update WEEKLY-KIT.md / SYNC-LOG.md
(SHA, sizes, render-diff measurements, remove the equivalence
claim), then run a fresh full independent proofread round. The
current four SHA below describe the stale PDFs and will change.

## Four SHA recomputed (match dispatch and KIT exactly)

Edition:
- text `2026-w52-ru-fr.text.md` 69,674 B
  `c7433b618c7ee01c7fca08e9f16b35cddf1c33bd14be2f84e243496dfe564f3a`
- print `Lucerna-VOL9-ru-fr.pdf` 779,126 B
  `f3a26b2142b734b1dc197dc1f187a1a753a77344ad7361d34cf8a1ee4484117e`
- web `Lucerna-VOL9-ru-fr.web.pdf` 599,532 B
  `167b7edda4a160e73369d6d8f46caf323d0125f64764732ac2b652fdd6ecb04f`
- `ABSTRACT.txt` 598 B
  `ffe95888893cc162b825affd64aac5e343232dcf3d0252dd1f58165e33ad5317`

Core-ru (read-only, verified): text 74,591 B
`f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`;
print 596,250 B
`4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`;
web 569,015 B
`15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`;
ABSTRACT 700 B
`72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`.
All match the dispatch values.

## Mechanical gates re-run by me

- Scratch rebuild (sources copied out, `run.py` never run in the
  edition dir): rc=0, TOTAL 150 (A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38), no FLOW OVERFLOW / HEAD TOO WIDE;
  rebuilt 8 SVGs byte-identical to the edition's `svg/` (sha256/cmp).
  So source = current SVG; only the rendered PDFs/cards lag.
- `occlusion_audit.py svg`: selftest OK, 0 flags.
- `boxtitle_check.py .`: 80 titles, 807 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. text.md headings 95 (excluding the title
  line) = core 95; heading-by-heading diff vs core is only the added
  French furniture suffixes.
- `p8.py compare --total 150`: core 150 noted, edition 150 noted,
  CLEAN, missing=[] extra_count=0 keydiff=[].
- `freeze.py diff`: added CJK only U+3000 ×51 (furniture separator);
  removed strings audited — explanation-layer fragments only.
- `spill_sweep.py .`: 39 boxes, 173 candidates, 0 SPILL.
- `check_core.py .`: golden 8×2, BAD 0, gloss fails 0, orphan
  line-starts [], same-baseline collisions 0.
- PDFs: print 8 pages, web 8 pages, 1462.5×2025 pt; pdftotext
  print = web byte-identical (plain and `-layout`); fonts embedded
  (Newsreader / Noto Sans / Noto Serif / UnifrakturMaguntia / Noto
  Sans+Serif CJK SC subsets); 3 images (p1, p2, p7).
- Cyrillic↔Latin gaps (PDF bbox, same-line word junctions): 12
  junctions, 0 negative gaps, minimum +2.35 pt (normal space at
  answer size). No eaten spaces.
- Weekdays via `date -d` (Europe/Moscow): 20 Dec 2026 Sun, 21 Mon,
  22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 30 Wed,
  31 Thu; 1 Jan 2027 Fri, 7 Thu, 10 Sun, 11 Mon; 6 Feb 2027 Sat.
  All weekday/date pairings in the text agree, incl. Q113
  «lundi 21 décembre».
- ABSTRACT.txt: French, single line, no ASCII double quote, 598 B;
  topics, VOL.9, A2–B2 and 150 exercises all present and true to
  the issue.

## Content checks (full round)

- Russian frozen: line-level diff of edition text.md vs core text.md
  (395 removed / 416 added lines) — every changed Russian-dominant
  line is explanation layer (glosses, exercise-type labels,
  instructions, answer notes, furniture); article/headline/stem/
  option/key lines are byte-identical. TO-FILL 19 = core 19, same
  positions, markers verbatim in Russian, none in the diff.
  Team/proper names keep Russian form in the core layer («Локомотив»,
  «Спартак», «Динамо», ЦСКА, «Авангард», «Трактор», «Нефтехимик»,
  СКА); French transliteration only inside French notes (Lokomotiv —
  CSKA, Tcheliabinsk, Bolchoï, Vologda, Macha, Grigorovitch,
  Bilibine, Kline).
- 150 answers re-derived from stems/text/chart: all keys correct,
  incl. matching groups 25–28 (d b c a), 39–42 (b c a d), 57–60
  (b d c a), 75–78 (b d a c), 141–144 (b a d c); chart 357/458/610/811,
  610−357=253 (≈41 % of 610, text says «больше 40 процентов»);
  model essay 84 words (within 80–100). Numbering 1–150 continuous;
  answer key complete 1–150.
- French explanation layer read in full as French: instructions,
  glosses (each glossed Russian word occurs in the text), captions,
  badge/footer furniture («TEXTES EN RUSSE / EXPLICATIONS EN
  FRANÇAIS», «HEBDOMADAIRE RUSSE VOL.9», «Page N sur 8» on all
  8 pages), ABSTRACT. No residual Russian explanation; the only
  non-French explanation string is the photo credit line
  («Photo : Retired electrician — CC0 (Wikimedia Commons)», core
  convention, as in W51).
- Deadline/modality semantics preserved at first occurrence and in
  the key, same strings: «jusqu’au 10 janvier inclus» (Q146),
  «à partir de 9 h» (Q55), «le jour de repos a été déplacé» (Q111),
  «c’est un jour de repos déplacé» (P2 words box). No weakening to
  an exclusive or approximate deadline.
- French number format: space thousands throughout the French layer
  (1 200, 1 250, 5 000, 1 300 …), no comma thousands anywhere;
  decimal commas only where French/Russian both use them
  (1,6–2; 1,75–2; 1,8 %; 8,4 million).
- 8 cards viewed full-page: no overflow, overlap, footer invasion or
  caption/image mismatch (St Basil p1, Bolotnaïa rink p2, Morozko
  p7). Caveat: cards are stale on the byline (defect 1), so this
  visual pass must be repeated on re-rendered cards.
- KIT is this edition's own (not copied from W51): contents, SHA,
  TO-FILL list and conventions all match this edition, except the
  equivalence/render claims falsified by defect 1.

## Observations adjudicated (not defects)

- P7 golden-phrase note: «Главная ёлка будет стоять до 20 января —
  La décoration se termine le 22 décembre.» The French faithfully
  renders the core's own Russian note («Украшение закончат 22
  декабря»); the P7 notes are related-fact notes by core design
  (cf. «Onze jours de repos», «65 villes en deux mois»), and the
  «CITÉES MOT POUR MOT» claim covers the Russian quotations, which
  check_core verifies verbatim (golden 8×2, BAD 0). Scheduled
  present «se termine le 22 décembre» is idiomatic French for a
  dated deadline. Accept; no change required.
- «Kline» for Клин (Q2 note): traditional French exonym spelling,
  consistent with the edition's other French transliterations
  (Tcheliabinsk, Bolchoï, Bilibine). Accept.
- Web PDF flate q85: 599,532 B (well under 7 MB), text layer
  byte-identical to print, KIT records q80 measuring above the
  0.0005 render-diff guide and q85 worst page 0.000190. Accept the
  quality choice; it must simply be re-applied when re-rendering
  for defect 1, and the render-diff numbers re-measured on the new
  pair rather than carried over.

## Verdict

NOT FINAL. One blocking defect: print PDF, web PDF and cards do not
match the current SVG/source (byline on pages 1, 2, 3, 5, 6);
equivalence does not hold. Re-render all three from current source,
update KIT/SYNC-LOG, then a fresh full independent proofread round.
Everything else in this round — Russian freeze, 150 keys, TO-FILL 19,
French layer, numbers, modality, gaps, headings, gates, ABSTRACT —
passes with zero findings.
