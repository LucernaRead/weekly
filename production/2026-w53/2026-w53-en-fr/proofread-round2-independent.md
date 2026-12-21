FINAL

# Proofread round 2 (independent) — 2026-w53-en-fr

Independent proofreader, 2026-12-21. Full round, zero problems found.
Read in full: SOP (weekly-direct/SOP.md), brief-proofreader.md, en-fr
WEEKLY-KIT.md, core-en WEEKLY-KIT.md (frozen baseline), builder
proofread-round1.md + SYNC-LOG.md, and the full text export P1–P8
(2026-w53-en-fr.text.md, 2,605 lines) end to end. All 8 cards viewed.
No source file changed, no git, no publish. Gate outputs in
hidden_files/w53/scratch-proof-en-fr-ind/.

## Four SHA — recomputed, all match dispatch/KIT exactly
- text 64,945 B sha256 9f0710912041589f10e62802d6a9feb1a3f0b085a3c0291b323ff8557f684ef2 ✓
- print 814,105 B sha256 2e52fe6a1ec713f13beb61042febc856d1ad0f9090bb2626007f8de09c5c0e22 ✓
- web 364,140 B sha256 7516cf2d6e636fc946ff3a05ad1111db161a8f14b8e13e90851bdaa8e004ccd6 ✓
- ABSTRACT.txt 436 B sha256 7630ff33a65db32513bdb1536e0dc2a20a2cb104774182800e0ab4a4a244aa4b ✓

## Fan-out gates (self-run, shared tools)
- freeze.py diff core-en vs en-fr: added Latin strings 336, removed
  strings audited page by page — every removed string is English
  explanation layer (furniture, glosses, captions, instructions,
  answer notes, P7 note boxes, Readers' Corner disclosure); no
  article text, headline, stem, option or key removed. English body
  frozen verbatim. Added CJK characters: 16, all U+3000
  (ideographic space furniture separator), per page 2/1/1/1/1/1/1/8.
- p8.py compare vs core: CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (printed keys identical).
  p8.py extract noted set identical to core KIT set.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 29 titles, 241 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal. spill_sweep.py: 45 boxes, 0 SPILL, 203 OBSERVE.
- pdftotext print vs web byte-identical, 51,882 B each; both PDFs
  8 pages, 1462.5 x 2025 pts.

## Content checks
- All 150 answers rechecked one by one against stems, articles and
  the P6 chart (incl. 1,157 / nearly nine in ten / £5m / £1m / 60 h /
  31 days / 107th / 18 countries / 628 nm): every key correct.
  Numbering 1–150 continuous, no gaps/dupes; levels A2 60 / B1 68 /
  B2 22; types match KIT counts (Choix multiple 45, Compléter la
  phrase 33, Associer les mots 20, Réécrire 16, phrase en or 8,
  Texte à trous 8, Lecture de graphique 6, Corriger l'erreur 4,
  Paraphrase 4, Dialogue 5, Rédaction 1); contents page refs and
  level badges agree with the pages.
- All 150 registry answer notes swept: French throughout; retained
  classes only arrow notes (read → will read), match notes
  (resolution c), English-term = French-gloss notes, and the Q150
  English key with French note — per KIT translation scope. Q128
  fix verified in text, SVG freeze diff and P8 print: "128. B (la
  finale de fléchettes est le dim. 3 janv.)"; no English explanation
  residue anywhere in the notes.
- Explanation layer fully French: furniture, masthead strip/week
  line/kicker, pairing badge visible on P1 ("TEXTES EN ANGLAIS
  EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES LECTEURS
  FRANCOPHONES"), footers French on all 8 pages ("HEBDOMADAIRE
  ANGLAIS VOL.10 TEXTE EN ANGLAIS EXPLICATIONS EN FRANÇAIS",
  "Page n sur 8"), glosses, captions (incl. « Ally Pally » and
  « This year, I will ___ every day. »), instructions, AND YOU /
  YOUR TURN / CHECK YOURSELF, Readers' Corner promise + disclosure,
  golden-sentence attributions. French read in full: spelling,
  accents, agreement, conjugation, punctuation clean ("dis-le le
  1er janvier" is imperative + article, not a duplicate; "matches"
  is an accepted French plural). Kept-English classes match KIT
  scope (band titles, section heads, bylines, contents, P7 teaching
  paragraphs, example letter, model text, writing prompt, chart
  labels, match right-hand definitions, credit lines).
- Abstract: French, single line, no ASCII double quote, names
  VOL.10, dates, real topics, 150 exercices A2–B2, explications en
  français, search phrase present.
- Weekdays verified with date -d Europe/London: Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed,
  Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue
  — all match print (incl. Torchlight 6:30 entertainment / 7:30
  procession, Q13/Q29 unaffected).
- Gloss headwords article-level: every headword in every Note box
  occurs in its own article/section body (P1 countdown/fireworks/
  vantage point — "ticketed vantage point" present; P2 resolution/
  challenge/bank holiday; P3 Hogmanay/bells/first footing/ceilidh;
  P4 fixture/transfer window/quarter-final; P5 quarter-final/
  comeback/tie/vineyard; P6 honour/citation/medal/service; P7
  countdown/New Year's Eve, resolution, will, past simple/present
  perfect, passive, second conditional, service).
- Golden sentences: all 8 occur exactly twice in the text export
  (article + P7 list), attributions point at the right pages.
- TO-FILL: 8 boxes (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8)
  byte-identical to core lines, printed as in core, nothing
  pre-written or invented; no answer depends on a TO-FILL result;
  press-time line (Monday, December 21, 2026) kept on P6.
- No internal semantics on the printed pages (no SOP/proofread/
  slug/registry wording in PDF text; TO-FILL markers are the
  sanctioned core furniture). Adjacent duplicate words: none real.
- All 8 cards visually inspected: masthead/kicker/badge fit, no
  overflow, overlap or footer intrusion; images and French captions
  agree (Sky Tower Auckland, English Bay postcard, Edinburgh Castle,
  Alexandra Palace, Sydney sky with bridge at edge, Samuel Johnson);
  credit lines verbatim; P8 keys end clear above the footer rule.

## Verdict
FINAL — one full independent round, zero problems. Problems: 0.
