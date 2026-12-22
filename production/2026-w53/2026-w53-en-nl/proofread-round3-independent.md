NOT FINAL

# Proofread round 3 (independent, full re-proof after fix2) — 2026-w53-en-nl, VOL.10

Date: 2026-12-22. Independent proofreader, sceptical full round on the
rendered artefacts (8 cards, print/web PDF, .text.md, ABSTRACT.txt).
No file edited except this report; no publish/insert/commit/push.
One problem found (item 1 below); everything else zero. Not FINAL (SOP §8.4).

## Four SHA (recomputed at start and at end, identical both times)

- text 2026-w53-en-nl.text.md — 62,744 B —
  77a02a103b6298af534edb8eb40faa49853162b0e0db8c7b0a5e52ce5033eebf
- print The-Lucerna-VOL10-en-nl.pdf — 809,967 B —
  320061da377a6512544f30854452b0d3e696a2ba7e24bd1f118f63f6d9196828
- web The-Lucerna-VOL10-en-nl.web.pdf — 360,016 B —
  a065fa8a77d3b7a7f79f04df793b99a259f09f75dd793811e608f785cd6ac264
- ABSTRACT.txt — 497 B —
  1602c2f84a5dfd10d11fa13990792f1068e92be280d9eddd58b58778f3f394b3

All four match the dispatch/KIT fix2 values.

## The 4 fix2 groups, verified item by item

1. Flow tags: zero residual in .text.md — `^P\d+-[a-z0-9-]+$` 0,
   `P\d+-col\d*` 0 (P3-col3…P7-col3 gone, no other flow-tag form).
2. Golden sentences: 8 attributions, all full Dutch form
   "—— Van pagina N van dit nummer." with N = 1,2,3,4,5,6,1,3 in
   order; orphan fragments ("—— Van pagina" alone / "van dit
   nummer." alone) 0. Each of the 8 sentences occurs exactly twice
   in the export (article + P7 list) and matches the P7 card.
3. Cloze/dialogue fragments: standalone `. [` 0; cloze stem
   (112–119) and dialogue stem (145–149) complete in export and on
   the P8 card with printed numbers; "Niveaus: 145–149 [A2]"
   present in export, PDF text and on the card.
4. Q150: Dutch note identical in source (content8.py:124), .text.md
   (body + answer 150) and PDF: "geen eenduidig antwoord — zie het
   schrijfblok; voorbeeldtekst in het blok (beoordeeld op
   inhoudspunten)"; on the P8 card it sits complete above the
   footer rule (zoom crop checked). "open question" 0 in export.

## .text.md internal-semantics rescan (whole file, all 0)

Standalone serif/sans/middle/end/key/note/type 0; hex colours
`#[0-9a-fA-F]{6}` 0; font names (Unifraktur/Newsreader/Noto Serif/
Noto Sans) 0; build-log/registry fragments 0 ("saved," /
"exercises so far" / "TOTAL exercises" / "MODEL words" / FLOW
OVERFLOW / TOO WIDE); flow tags 0; wrap-literal duplicate lines
none beyond legitimate repeated furniture/labels; SOP (word
boundary) / proofread / lint / scratch / registry / content*.py /
2026-w53 0. Header is the clean reader-facing form ("# The Lucerna
— Engels weekblad VOL.10 (28 december 2026 tot en met 3 januari
2027)" + "Teksten in het Engels, uitleg in het Nederlands. Niveaus
A2–B2. 150 oefeningen."), answers heading "## Antwoorden (pagina
8)". Cloze/dialogue stems, golden attributions and TOC p.2–p.8
(with level badges) all present; legitimate standalone lines
(e.g. "page", "Verbeter de fout", "Grafieken lezen") read in
context and are reader text.

## Content (full, not sampled)

- .text.md read line by line P1–P8 plus the 150-answer appendix.
  English body is the frozen FINAL core text (freeze diff below);
  no spelling/punctuation/repeated-word/truncation defect found.
  Dutch explanation layer fully Dutch (masthead strip/week
  line/kicker/badge, Uitleg glosses, instructions, captions,
  answer notes, Readers' Corner promise + editor's-example
  disclosure, CHECK YOURSELF, EN JIJ?/YOUR TURN); no residual
  other-language explanation. Every glossed term occurs in the
  body (countdown, fireworks, vantage point, resolution,
  challenge, bank holiday, Hogmanay, the bells, first footing,
  ceilidh, fixture, transfer window, quarter-final, comeback, tie,
  vineyard, honour, citation, medal, service, will, past simple
  vs present perfect, passive, second conditional). Dutch
  spelling/agreement checked throughout; adjudicated forms in
  place: "geen eenduidig antwoord", matching label "Koppel de
  woorden" (all matching blocks and answer lines), "een belofte
  aan jezelf", "rounds = wedstrijdrondes", "page = een kant van
  het papier"; no deadline phrase occurs in this edition.
  Qualifiers retained (e.g. "bijna negen van de tien" for nearly
  nine in ten, "rond 5.46 uur" for about 5:46, "het eerste grote
  Engelse woordenboek").
- All 150 answers rechecked against stems, articles and chart;
  numbering 1–150 continuous, levels A2 60 / B1 68 / B2 22,
  matching/cloze stems frozen English, match letters verified
  against the printed definition order on P2/P3/P4/P5/P8.
  Arithmetic rechecked: 31 days, 60 hours, £5m total / £1m winner,
  1,157 honours with nearly nine in ten BEM/MBE/OBE (317+489+224
  = 1,030 of 1,157), 107th swim since 1920, 18 United Cup
  countries, 628 nautical miles, searches bars labelled practice
  data in Dutch. Model text within the 80–100-word brief. No
  answer depends on a TO-FILL result.
- Facts/dates freshly source-checked (not from KIT): Auckland Sky
  Tower lights 9 p.m./midnight fireworks, Sydney smoking ceremony
  7:30/family fireworks 9/midnight, Toronto free waterfront party
  10 p.m./10-minute fireworks/TTC free 7 p.m.–8 a.m.; Dry January
  (Alcohol Change UK, 31 days, heavy-drinking warning) and
  Veganuary (31 days, 31 emails/recipes); London parade Jan 1
  1 p.m. Piccadilly→Westminster free; Vancouver Polar Bear Swim
  107th, costume contest 1:20, swim 2:30, since 1920; Scotland and
  NZ Jan 2 (Sat) holiday moved to Mon Jan 4; Hogmanay Dec 29
  entertainment 6:30 at the Meadows / procession 7:30, Night Afore
  Party Dec 30 with the Fratellis, Street Party Dec 31 8 p.m.,
  First Footin' Jan 1; Premier League Dec 29 ×3, Dec 30 ×7, Jan 1
  Leeds v Everton only, Jan 2 ×7, Jan 3 Chelsea v Newcastle +
  Man City v Tottenham, 60-hour rest; darts QF Jan 1, SF Jan 2,
  final Sun Jan 3 8 p.m., best of 13 sets, £5m/£1m, Littler
  defending; Melbourne Test Dec 28–30, Big Bash nightly incl.
  Adelaide NYE, Sydney–Hobart 628 nm; Canada World Juniors Latvia
  Dec 28 / Norway Dec 29 / Czechia Dec 31 at Rogers Place, four
  quarter-finals Sat Jan 2, SF Jan 4, medal games Jan 5; Rhythm
  and Vines last Gisborne edition Dec 28–31, John Summit/KI-KI/
  Netsky + Sir Dave Dobbyn, Gisborne sunrise about 5:46 a.m.
  Jan 1; United Cup 18 countries, Perth from Jan 1, Sydney Jan 2
  France v Great Britain with Raducanu comeback v Parry, Jan 3
  Australia v Great Britain + Canada v Italy; New Year Honours
  2026 list 1,157 published December 2025, chart labelled as
  such. Weekdays verified with `date -d` (Europe/London): Dec 21
  Mon, Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30
  Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon,
  Jan 5 Tue — all as printed. Timezone conversions (Auckland
  midnight = London 11 a.m., Sydney = 1 p.m., Toronto = 5 a.m.
  Jan 1) correct.
- TO-FILL: 8 markers, sequence T1/T2, T7, T2, T1, T6/T7, T3/T4,
  T5, T8, identical to core/KIT list, none filled in; press-time
  line (Monday, December 21, 2026) kept; reader-letter disclosure
  in Dutch, example letter with no name/city, promise rolled to
  VOL.11.
- ABSTRACT.txt: Dutch, single line, no ASCII double quote, names
  the real topics, VOL.10, A2–B2, 150 exercises with Dutch
  explanation and answers on page 8 — but see Problems item 1:
  the adjudicated Dutch abstract framework phrase is absent. Excerpt seed in KIT is
  verbatim the published en-family sibling frontmatter excerpt
  ("On Thursday, December 31, four cities count down to midnight.
  Auckland goes first: lights on the Sky Tower from 9 p.m., then
  fireworks at midnight, in summer."), exercises=150.

## Mechanical gates (self-run, scratch-proof-en-nl-r3/)

- occlusion_audit.py: selftest OK (all 6 planted classes fired),
  0 flags.
- boxtitle_check.py: 29 titles, 239 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- p8.py compare vs core: CLEAN, noted set 73/150 = core 73,
  missing=[], extra_count=0, uncertain=[], keydiff=[150] exactly
  (the adjudicated Dutch Q150; all other printed keys identical).
- freeze.py diff core vs edition: added Latin 339 strings, all
  Dutch explanation layer; removed strings all English originals
  of the same layer (longest removed per page are captions/
  instructions/answer notes — no article text, stem, headline or
  key removed); added CJK 16, all U+3000.
- pdftotext print vs web: byte-identical, 51,580 B each.
  pdfinfo: both 8 pages, 1462.5 x 2025 pts.

## Visual inspection (all 8 cards)

P1 masthead/kicker/badge fit; top strip zoom crop checked —
"WEEKLY IN ENGLISH / Elke week één nummer / Echt leven, in het
Engels" and the week line "WEEK VAN 28 DEC. 2026 TOT EN MET 3
JAN. 2027" sit clear of each other, no text–text collision; Sky
Tower above trees as captioned. P2 English Bay old postcard (its
own "Vancouver, B.C." lettering visible), phrase panels and
lexicon fit. P3 Edinburgh Castle above the Grassmarket. P4
Alexandra Palace. P5 Sydney summer sky with the bridge at the
edge, caption matches what is visible. P6 chart and honours text
fit inside the column. P7 Samuel Johnson portrait, Uitleg boxes,
golden sentences with Dutch attributions, Readers' Corner Dutch
text fit; "NEXT WEEK VOL.11" preview heading on one line. P8
cloze/dialogue numbers printed, Niveaus line in place, Q150
Dutch note complete above the footer rule. No overflow, overlap,
footer intrusion or caption/credit mismatch on any card. Image
credits printed verbatim (August Dominus CC0, Unknown author
public domain, George Washington Wilson public domain,
Robert-brook CC0, Dinkum CC0, Sir Joshua Reynolds public domain,
all via Wikimedia Commons).

## Problems

1. ABSTRACT.txt — adjudicated framework phrase missing.
   Location: ABSTRACT.txt (497 B, sha256
   1602c2f84a5dfd10d11fa13990792f1068e92be280d9eddd58b58778f3f394b3),
   closing clause.
   Original: "— 150 Engelse oefeningen voor leerlingen op niveau
   A2 tot B2, Engels leren met Nederlandse uitleg en antwoorden op
   pagina 8."
   Should be: the adjudicated Dutch abstract framework
   "oefeningen bij de onderwerpen" (exercises on the topics, topic
   as material), e.g. "150 oefeningen bij de onderwerpen van deze
   week" with levels/Dutch explanation/answers retained, as in
   the sibling Dutch-reader abstracts (it-nl/pt-nl verbatim that
   phrase; de-nl/es-nl/ja-nl "oefeningen bij de thema's van de
   week").
   Evidence: grep "oefeningen bij" on this ABSTRACT.txt = 0 hits;
   the dispatch's standing Dutch adjudications list "ABSTRACT
   oefeningen bij de onderwerpen" and require the framework with
   qualifiers retained. The current wording frames the 150 as
   exercises "voor leerlingen" plus "Engels leren met Nederlandse
   uitleg", not exercises on this week's topics. All other
   abstract requirements (Dutch, single line, no ASCII double
   quote, real topics, VOL.10, A2–B2, 150, answers page 8) are met,
   so this is a one-clause wording fix; it will change the
   ABSTRACT SHA (KIT sync) and needs a fresh full round after fix.

No other problems. The 4 fix2 groups are fully verified above;
all gates green; 150 answers, facts, dates, TO-FILL 8, excerpt
and visuals clean.
