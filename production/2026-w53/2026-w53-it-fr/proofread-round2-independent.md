FINAL

# Independent proofread round 2 — 2026-w53-it-fr (VOL.10)

Date: 2026-12-21. Independent proofreader, full round, zero findings.
Scope: SOP + proofreader brief read in full; KIT (incl. §8 retained
items) and builder round-1 read as leads only, verified sceptically.
All visible text read page by page (text.md, 1,868 lines); all 150
exercises checked against question, article and chart; all 8 cards
inspected visually; mechanical gates re-run by the proofreader.
No source changed, no git, nothing published.

## Four SHA — recomputed, all match the dispatch exactly
- text `2026-w53-it-fr.text.md` 51,647 B
  `500cf209a964c029f027bc34f750e15f28d6bb66a9adaece2f30a8703c0202ce`
- print `Lucerna-VOL10-it-fr.pdf` 456,187 B
  `8a747a732c6340d66a4d4036ec331d06b8d3ea6d18691bd2a48896c6fda5323c`
- web `Lucerna-VOL10-it-fr.web.pdf` 378,471 B
  `af0c2976ce78fea640f1a22add75b7835606de2b9eff206f5df1d7ab23935737`
- `ABSTRACT.txt` 341 B
  `594b5a3368a2829c75c290fe62b66120ba82daf15e6f5e454698fff6d6f95f86`
  (one line, French, practice framing, no ASCII double quote; topics,
  A2–B2 and 150 exercices all match the issue.)

## Mechanical gates (self-run, tools/venv python)
- freeze baseline (core-it): 8/8 SVGs byte-identical, core SVGs
  unchanged by the run.
- freeze diff core→edition: added CJK is only U+3000 ×45
  (8/5/5/6/5/5/7/4 by page); added Latin 441 strings, read in full —
  all French explanation layer (quoted Italian terms inside French
  sentences excepted); removed strings read in full — explanation /
  furniture / instruction / answer-note strings only, no article,
  headline, exercise-body or key text removed. Italian core frozen.
- p8 extract: 150/150 noted. p8 compare vs core: CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- occlusion_audit (with --core): selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 29 boxes, 98 candidates, 0 SPILL, 98 OBSERVE
  (head/band/neighbour texts, adjudicated non-spill).
- checks.py: PASS (8 golden FRASI verbatim, counts [1,1,2,2,1,1,1,1];
  footer ×8; badge ×1; page lines 1–8 ×1; TO-FILL == 11;
  2026-w53 / W53 / TODO / standalone "cover" all 0).
- pdftotext print vs web: plain byte-identical (52,840 B),
  -layout byte-identical (113,793 B). Both PDFs 8 pages,
  1462.5×2025 pt. pdffonts: all fonts subset-embedded with unicode
  maps (Newsreader/UnifrakturMaguntia + CJK faces for the U+3000
  separators only; no CJK text printed). P8 min font 9.75 pt both PDFs.
- Dates/weekdays re-verified with `date -d` (Europe/Rome):
  28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun,
  4 Mon, 5 Tue, 6 Wed, 7 Thu Jan 2027; 16 Tue, 20 Sat Feb 2027;
  4 Oct 2027 Mon — all as printed.

## Content checks
- Explanation layer fully French and native: masthead badge
  (TEXTES EN ITALIEN　EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES
  LECTEURS FRANCOPHONES), furniture/footer (HEBDOMADAIRE ITALIEN
  VOL.10　TEXTE EN ITALIEN　EXPLICATIONS EN FRANÇAIS, Page n sur 8),
  band heads, bridge notes, gloss prefixes (Note —), all 7 captions
  + photo credits, exercise instructions and type labels, E TU?
  instructions, P7 frasi descriptions and reader-letters disclosure,
  P8 answer notes and — PAGE n — separators (PAGINA count 0).
  Residue scan (Nota —, Pagina n, Scrivi due, Completa, Abbina,
  Riordina, Correggi, Foto:, dominio pubblico, autore sconosciuto,
  SPIEGAZIONI, SETTIMANALE, TESTI IN, …): zero hits.
- KIT §8 retained items adjudicated TRUE and not explanation residue,
  verified against the reference editions on disk: Italian section
  headings/bylines with French bilingual heads, gloss word lists in
  Italian, and verb-form answer-note examples in Italian
  (e.g. «mangiare: noi mangiamo le lenticchie», «dirigere al futuro:
  dirigerà») appear identically in W53 it-en and W52 it-fr
  (chart labels/caption, COMPLETA LA CRONACA, al-futuro notes all
  confirmed there). Exercise bodies/options remain Italian core text.
- 150 exercises: numbering continuous 1–150, levels/pages as KIT §3
  (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38); every
  answer re-derived from question/article/chart, including the three
  matching sets (25–28, 52–55, 141–144), comparatives 56–59,
  congiuntivo 93–96/105–108, periodo ipotetico 109–112, and chart
  arithmetic (57,78 − 33,27 = 24,51; 582 + 679 = 1 261, correctly
  noted as a sum of two different means). Model text recount: 88 words.
  Gloss-list words all occur in their articles (ripresa via riprende,
  as in the core). P7 FRASI quotes verbatim from this issue, page
  refs correct. Contents page (P1) page/level refs correct.
- TO-FILL: exactly 11, same sentences as core-it (11 there too),
  printed unfilled; no cast, crowd, rating, box-office, result,
  score, vote or presidential-message content pre-written anywhere.
  Tuffo printed as «atteso». Reader-letters promise: editors' example
  with French disclosure, rolled to VOL.11, as in the core.
- No internal semantics on the page: no week code, TODO, SOP/proofread
  language, repository reference or standalone "cover".
- Images: 7 placed, captions match subjects (Politeama old photo
  labelled as such, Asti spumante, Capecchi/Fenice 1950, Bormio
  stands, Mina Sanremo 1960, Manzoni/Hayez, Vermeer letter), credits
  and PD/CC0 licences as in assets/CREDITS.md. P6 chart single-scale,
  bars proportional to 57,78 / 33,27 / 582 / 1.388, sources labelled.

## Visual inspection (8 cards, page by page)
No overflow, overlap, footer intrusion or clipped text on any page.
Specifically: P1 top line (OGNI SETTIMANA IN ITALIANO　CHAQUE
SEMAINE) clear of the date line; P4 matching-set right column
(a–d) fits its column; P7 Manzoni image present with French caption,
ERRORI TIPICI　ERREURS title inside the page; P8 — PAGE n —
separators French, answers end well above the footer. Builder
round-1 fixes 1–6 all confirmed in the rendered cards.

## Findings
None. Zero problems, zero ambiguities. This round is a full
zero-finding independent proofread (TO-FILL markers stand as printed
in the core, to be filled after the events, per KIT §7).
