FINAL

# Proofread round 2 (independent) — 2026-w53-en-it (VOL.10, target en, reader it)

Independent full round, sceptical pass on the rendered product. Read in full:
SOP.md (weekly-direct), brief-proofreader.md, edition WEEKLY-KIT.md,
core-en WEEKLY-KIT.md, builder proofread-round1.md, ABSTRACT.txt, and the
full text export (2,605 lines) line by line. No source edited, no git, no
publish. Scratch: hidden_files/w53/scratch-proof-en-it-ind/ (gate logs,
freeze-diff.json, print/web text; qc/ unused — no re-render needed).

## Four SHA (recomputed at start and at end — identical both times, match dispatch/KIT)

- text 2026-w53-en-it.text.md — 64,159 B —
  53638ecdde61cb8ec94ead9bafee835c1f75f893471fc7b8a7cd7f475d1af658
- print The-Lucerna-VOL10-en-it.pdf — 810,696 B —
  343a95a6ef22c6b27b070d7d583eb98bf9785a40e297029b4fac42d4be7eecf2
- web The-Lucerna-VOL10-en-it.web.pdf — 360,747 B —
  5ad33740463c2576af5111cf1e222d0bb1110dc5cc0fb67d3667ad6976aec2e4
- ABSTRACT.txt — 437 B —
  7b230cde2ceafb5ab7ebb0da750b2e9f346b3568b71988c4c940ff3fbbeb6e85

## Hard gates (self-run)

- freeze.py diff core-en vs edition: added Latin strings 332, added CJK
  characters 15, all U+3000 (furniture separator). Removed strings adjudicated
  class by class (per page: P1 25, P2 44, P3 28, P4 27, P5 27, P6 23,
  P7 59, P8 94): every removed string is English explanation-layer original —
  masthead strip/week line/kicker/badge/footer/page line, exercise
  instructions and type labels (Fill in/Rewrite/Match the words/Correct it),
  gloss/bridge notes (Note: …), captions, phrase-panel sublines, searches
  practice-data lines, AND YOU / YOUR TURN / CHECK YOURSELF text, Readers'
  Corner promise + example-letter disclosure, golden-sentence attributions,
  P8 header/Options/Levels/page separators and answer notes (incl. key-line
  fragments rewrapped by longer Italian notes). No article text, headline,
  stem or key removed; English body and question wording frozen.
- p8.py compare vs core: CLEAN — core 73 noted, edition 73 noted,
  missing=[], extra_count=0, uncertain=[], keydiff=[] (printed keys identical;
  note-set equality holds). p8.py extract: 73/150 noted, as printed in the
  Italian P8 header.
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 29 titles, 238 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 45 boxes, 202 candidates, 0 SPILL, 202 OBSERVE (adjacent
  column/box neighbours only; visually confirmed on the cards).
- style_check.py: 8 pages; min font P1–P5/P7 11.62pt, P6 12.75pt, P8 11.25pt
  (answers ≥ 11.25pt target met); paper #fbfaf6 present; badges 121
  (A2 42 / B1 57 / B2 22), badge fill mismatches none, badge non-ASCII none;
  CJK in visible text 0; VOL.4/VOL.5 counts 0. Fills outside the §1.1 palette
  (#34483A, #4D72B4, #4F765D, #7898CD, #84A283, #D7B257, #EDD17F, #F1E8D4,
  #cac8ba) are the search-bar/chart/moth colours, byte-identical set in the
  core SVGs — not an edition-introduced deviation.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR (min ink distance ≥ 53.6pt
  bottom, ≥ 54.0pt top, ≥ 61.6pt sides).
- pdftotext print vs web: byte-identical (cmp clean), 51,494 B each.
  pdfinfo: both 8 pages, 1462.5 x 2025 pts.
- pdffonts print and web: every font emb=yes, sub=yes, uni=yes
  (Newsreader, UnifrakturMaguntia, Noto Serif/Sans CJK SC subsets carrying
  U+3000/TO-FILL brackets; web = Lucerna* renamed subsets).

## Q139 special check (builder note verified independently)

- Core source content8.py line 88 key: "In Britain, days grow longer after
  Dec 21." — edition content8.py line 88 is byte-identical on the key (only
  the note differs: "dillo con parole tue").
- scratch-core-en/registry.json Q139 key is the stale
  "The days grow longer after December 21." — it disagrees with the core
  source and is not what either edition prints.
- Edition registry (scratch-fanout-en-it) Q139 key matches the core source;
  p8 keydiff=[] confirms the printed P8 key. Builder's note is correct;
  Q139 is right as printed.

## Content (full, no sampling)

- Text export read line by line P1–P8; English body/stems frozen from the
  FINAL core (freeze diff above), no spelling/punctuation/truncation defects
  introduced; duplicate-adjacent-word scan clean (hits are key+note repeats
  in the registry appendix and the golden-sentence drill wording).
- Italian explanation layer read in full: glosses (Nota — / Nota:), captions,
  instructions, type names, answer notes, furniture, AND YOU/YOUR TURN/CHECK
  YOURSELF, Readers' Corner disclosure, golden attributions — all Italian,
  tu form throughout (tuo/tua/tue, Scrivi/Dillo/manda/Conta/Rileggi/prova,
  Usalo, imparale; no voi/Lei forms anywhere). Residual-English sweep:
  "Note:", "Answers on page", "Options:", "Levels:", "All answers",
  "Fill in", "Rewrite", "Match the words", "Correct it",
  "say it in your own words" — all 0 in the export. Kept-English classes are
  exactly the KIT-declared precedent set (furniture/section heads, bylines,
  contents, P7 teaching paragraphs, example letter, model, writing prompt,
  TO-FILL boxes, chart labels, match definitions, credit lines, arrow/match
  notes, Q150 key with Italian note).
- Gloss headwords occur in their article bodies (P1 countdown/fireworks/
  vantage point; P2 resolution/challenge/bank holiday; P3 Hogmanay/the
  bells/first footing/ceilidh; P4 fixture/transfer window/quarter-final;
  P5 quarter-final/comeback/tie/vineyard; P6 honour/citation/medal/service;
  P7 countdown/resolution/will/passive/second conditional/service).
- All 150 exercises checked one by one against stems/articles/chart:
  numbering continuous 1–150, levels A2 60 / B1 68 / B2 22, types as KIT
  (Scelta multipla 45, Completa la frase 33, Abbina le parole 20, Riscrivi
  16, Completa la frase d'oro 8, Testo a completamento 8, Lettura del
  grafico 6, Dialogo 5, Correggi l'errore 4, Parafrasi 4, Scrittura 1);
  MCQ key spread A12 B14 C10 D9; every key correct, incl. cloze 112–119,
  dialogue 145–149, paraphrase 137–140, matching sets, error clinic
  108–111. Model text 94 words (80–100 brief met).
- Arithmetic rechecked: Premier League 3+7+1+7+2 matches over Dec 29–Jan 3
  (three rounds in six days); 60-hour rest, £5m total / £1m winner, 31 days
  each, 107th swim, 18 countries, 628 nautical miles, 1,157 honours with
  nearly nine in ten BEM/MBE/OBE (chart labelled 2026 list, published
  December 2025) — all consistent between articles, chart, stems and keys.
  Italian number forms correct (1.157 in the Q82 note, 1° gennaio, 107°).
- Dates/weekdays verified with date -d (Europe/Rome): Dec 21 Mon, Dec 25
  Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu, Jan 1
  Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — every printed
  weekday/date pair agrees, incl. Torchlight 6:30 entertainment / 7:30
  procession and the P6 press line (Monday, December 21, 2026).
- TO-FILL: 8 boxes, same markers in the same order as the core
  (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8), box texts verbatim-equal to the
  core, no result pre-written, no answer depends on a TO-FILL result.
- Golden sentences: 8/8 occur exactly twice in the export (article + P7
  list), attributions in Italian with correct page numbers on the card
  (P1, P2, P3, P4, P5, P6, P1, P3).
- ABSTRACT.txt: Italian, single line, no ASCII double quote; names the
  paper, VOL.10, dates, real topics, 150 exercises A2–B2, Italian
  explanations, answers on page 8.
- No internal semantics on reader pages (no SOP/proofread/geometry/scratch/
  registry wording; TO-FILL markers and VOL numbers are the sanctioned
  reader-facing forms, as in the core).
- All 8 cards opened and inspected: masthead/kicker/badge fit on P1
  (pairing badge visible), Italian notes/captions incl. « … » quotes on
  P2/P4, no overflow, overlap or footer intrusion on any page, P8 answers
  end above the footer rule, contents/cross-references/page numbers correct.
  Captions match images: Sky Tower Auckland above trees (P1), English Bay
  old postcard with "Vancouver, B.C." lettering (P2), Edinburgh Castle above
  the Grassmarket (P3), Alexandra Palace «Ally Pally» (P4), Sydney summer
  sky with bridge at the edge (P5), Samuel Johnson portrait (P7); credit
  lines present and correct.

## Findings

Zero problems. No ambiguity items. Retained-by-design items are the
KIT-declared kept-English classes listed above (W52 en-it / W53 en-fr
precedent), not defects.
