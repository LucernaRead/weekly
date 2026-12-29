FINAL — zero findings. Independent proofread round 2, 2027-w01-en-it (VOL.11, January 4–10, 2027).

## Scope done in full

- Read SOP (`weekly-direct/SOP.md`) in full, proofreader brief, WEEKLY-KIT.md,
  proofread-round1.md (builder self-check + resume addendum), trend-en.md,
  w53-promises.md (en + general).
- Read all visible text P1–P8 in the exported .text.md against the 8 rendered
  cards: English body/stems/keys frozen from core-en; Italian explanation layer
  (masthead strip/week line/kicker/badge, footer, "Pagina {n} di 8", Nota —
  glosses and bridge notes, captions, type labels, instructions, answer notes,
  golden-sentence attributions, Readers' Corner promise + disclosure, CHECK
  YOURSELF, answers header/separators) read in full, tu form throughout, no
  English explanation residue outside the kept-English scope (furniture
  headings, band subtitles, bylines, contents, P7 teaching paragraphs, example
  letter, model text, writing prompt, TO-FILL boxes, chart labels, match
  definitions, credit lines). Italian spelling/accents/agreement checked
  (e.g. LUNEDÌ, Com'è, l'edizione, vincine due); gloss headwords (term, bank
  holiday, decorations, Epiphany, festival, kite, wassail, tie, third round,
  fixture, hat-trick, semi-final, medal, foundation, nurse, treatment,
  support) all occur in their articles.
- All 150 answers rechecked against stems/articles/chart: numbering continuous
  1–150, by page 10/17/18/18/18/18/12/39, levels A2 60 / B1 68 / B2 22;
  matching keys (24–27, 38–41, 56–59, 74–77, 141–144) verified against the
  printed definition order; contents page numbers, cross-references (honours
  p.6, FA Cup p.4, United Cup p.5, Sydney Festival p.3, Twelfth Night p.2,
  league p.4, darts p.1, Pink Test p.6, snooker p.4), level badges and VOL.11
  all correct. Golden sentences each occur exactly twice in the export;
  attributions Da pagina 1/2/3/4/5/6/1/2 as printed on P7. Model text 92
  words (80–100 prompt). Q150 Italian key/note accepted per coordinator
  ruling (W53 en-it precedent).
- Facts/dates cross-checked against trend-en.md sources and promises list;
  weekdays verified with `date -d` (Europe/Rome): Dec 25 Fri, Dec 26 Sat,
  Dec 27 Sun, Dec 28 Mon, Dec 30 Wed, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue,
  Jan 6 Wed, Jan 7 Thu, Jan 8 Fri, Jan 10 Sun, Jan 11 Mon, Jan 17 Sun,
  Jan 25 Mon — all as printed. Arithmetic: 346−228=118 runs; 5+4+1=10 league
  matches; 32 FA Cup ties; 18 United Cup countries; 31 days each challenge;
  1,157 people on the 2026 honours list. Promises: New Year Honours 2027 box
  P6 (T4), W53 results reported (Wham! third Christmas Number One, Canada
  7-3, Tribeca LOYAL line honours, Boxing Day scores p.4), Readers' Corner
  editor's example + Italian disclosure with promise rolled to VOL.12, no
  invented letter. TO-FILL markers exactly 6 as designed (T1 ×2 P1+P4, T2 P4,
  T3 P5, T4 P6, T5 P6); per coordinator ruling they do not block FINAL and no
  answer depends on them.
- All 8 cards viewed: no overflow, overlap or footer intrusion; images and
  Italian captions agree (SCG 1930s crowd, Edinburgh Castle over the
  Grassmarket, Sydney Harbour sky with bridge at edge, Alexandra Palace,
  Sky Tower Auckland above trees, Samuel Johnson by Reynolds c.1772) with
  public-domain/CC0 credits as printed.

## Mechanical gates rerun independently

- occlusion_audit.py svg/: selftest OK, 0 flags.
- boxtitle_check.py (edition dir): 30 titles, 243 body lines, 0 DEFECT.
- p8.py compare vs core-en: CLEAN, noted 76/150 = core 76, missing=[],
  extra=0, keydiff=[150] only (adjudicated Italian Q150).
- freeze.py diff vs core-en: added CJK 8, all U+3000; added Latin 324 strings
  (Italian layer; KIT's 326 is the pre-P1-gloss-fix count, scratch
  freeze-diff.log p1 +29 vs final +27 — documentation note only, edition
  unaffected); removed strings explanation-layer/furniture only (plus the
  P4 caption wrap fragment "10.").
- pdftotext print vs web: byte-identical, 49,228 B each. pdfinfo: 8 pages
  both, 1462.5×2025pt; pdffonts embedded.

## Four SHA recomputed — all match dispatch and KIT

- 2027-w01-en-it.text.md — 60,904 B — 85a7768cad8570ec822288a1b27d044403b6f2c702c04c90fa00fbf3e6c3c7cc
- The-Lucerna-VOL11-en-it.pdf (print) — 738,809 B — fb32cfa9d0cb1926c952a384260317fe9e699a85c300cc5743e6ec356b416063
- The-Lucerna-VOL11-en-it.web.pdf (web) — 345,628 B — e7e7319b85dfeb48212a6f4c4dfcca649877816a71eaa65653f45a13d100abd1
- ABSTRACT.txt — 458 B — 702b13ed5bb2d943f27beb13d0d13a87f9d0dac33061cab1a2581b0279cc3632
- Core-en text SHA also recomputed: d0be91a1877c145b50a1af28c7b248ebcaee46c74a5a05c2741fe4ed0318b2d5, as dispatched.

ABSTRACT.txt: Italian, single line, no ASCII double quotes, facts and
150/A2–B2/answers-p.8 as printed. No files changed except this report; no
publish, no git.
