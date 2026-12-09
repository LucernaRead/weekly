# Self-proofread round 1 — 2026-w51-nl-it (RESUME-2 builder)

Date: 2026-12-09 (UTC). Scope: full read of `2026-w51-nl-it.text.md`
(1355 lines) + all 8 rendered cards viewed + all 150 registry keys checked
against stems/articles (three-way check) + weekdays verified with `date -d`.

This is a SELF check, NOT independent proofread — it does not certify FINAL.

## Method

- Read the whole `.text.md` in order (P1–P8 + Answers appendix).
- Verified every key against its stem and the article prose: fill-ins,
  multiple choice, matching letters, perfect/past forms, chart arithmetic,
  sentence-building, translations, dialogue, model text word count.
- Verified every weekday/date pair in the text with `date -d`
  (Europe/Amsterdam): 1 Dec Tue, 2 Dec Wed, 4 Dec Fri, 6 Dec Sun,
  7 Dec Mon, 8 Dec Tue, 11 Dec Fri, 12 Dec Sat, 13 Dec Sun, 14 Dec Mon,
  15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun,
  24 Dec Thu, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 30 Nov Mon — all match.
- Checked the P4 darts paragraph against the PDC official 2026/27
  round-one schedule (pdc.tv, 2026-12-01) and accent-preserving outlets
  (dartano.app, morningdutch.com, pubdartsmanager.com).
- Viewed all 8 final cards (post-FIX-5 render, 02:33–02:34 UTC).

## Finding 1 (FIXED): "José Marquês" → "José Marques" (P4, content34.py:126)

- The edition printed `Michael van Gerwen tegen José Marquês`.
- PDC's official schedule lists `(6) Michael van Gerwen v Jose Marques`,
  Friday 18 December, evening session — the same tie, date and session
  as the article. Accent-preserving outlets (dartano.app, morningdutch.com,
  pubdartsmanager.com) all write "José Marques". "Marques" is the
  Portuguese surname; "Marquês" is the common noun "marquis".
- The other two ties in the same paragraph check out exactly against the
  PDC schedule (Van Barneveld–Hayter Wed 16 Dec evening;
  Van Duijvenbode–Van Staden Thu 17 Dec afternoon), as do the tournament
  dates (11 Dec – 3 Jan), Littler–Kist opener, and 18 Dutch players.
- Fix: FIX-5 (`scratch/fix5.py`, 1 occurrence, core untouched).
  Re-ran run.py (run7.log identical to run6.log — zero reflow,
  P4-feature still ends 1511), re-exported text.md, re-rendered,
  re-ran all gates on the final render (see FIX-LOG RESUME-2).
  This is the edition's only deliberate divergence from core article text;
  R2 may still confirm against the PDC field list.

## Finding 2 (checked, NOT changed): P5 "Qual è la tua numero 1 del 2026"

- Strictly, "numero" is masculine ("il tuo numero 1"), but "la tua
  numero 1" is the standard elliptical form for "la tua [canzone]
  numero 1" in Italian music usage. Left as is.

## Key-by-key verification (all 150 checked)

- Q1–6 P1 fill-ins: 17 / 15 / meerderheid / 20 / 23 / 15 — match article.
- Q7–10 P1 quiz: B / B / A / B — match article.
- Q11–15 P2 A: B / B / A / A / B — match article.
- Q16–20 P2 B: kerstvakantie / lijnnummer / dienstregeling / staking /
  ijsbaan — match article.
- Q21–24 P2 C: 45 / 9,5 / 35 / 3 — match article (45 m wheel,
  9,5% raise, ~35% cleaners, holiday to 3 Jan).
- Q25–28 P2 D matching: b / a / d / c — definitions in order
  a=nummer van een treinlijn, b=tijd scholen dicht,
  c=werknemers stoppen, d=schema vertrektijden. Correct.
- Q29–33 P3 A: B / B / B / B / B — match article.
- Q34–38 P3 B: lijst / lichtkunstwerken / tijdslot / afscheid / stembus.
- Q39–42 perfect: heeft geschreven / heeft gewerkt / heeft gestaan /
  hebben meegezongen — correct forms of schrijven/werken/staan/zingen.
- Q43–46: 28 / 19 / 34 / 1981 (2000−19) — match article.
- Q47–51 P4 A: B / A / B / A / B — match article (PSV 1–2, Feyenoord 0–1,
  Ajax 4–0, GVVV–Feyenoord 16 Dec, darts final 3 Jan).
- Q52–56 P4 B: speelronde / stand / hekkensluiter / blessuretijd /
  winterstop — match gloss.
- Q57–60 P4 C: won / maakte / scoorde / reed — correct past forms.
- Q61–64 P4 D: Waar / Niet waar / Waar / Waar — PSV 35 pts; Feyenoord
  LOST 0–1 (did not win); ADO–Excelsior cancelled; darts to 3 Jan.
- Q65–69 P5 A: B / C / B / B / A — 18 Dec, Arnhem, Lil Kleine,
  ep. 8 on 20 Dec, Winter Vol Liefde 4 Jan 2027.
- Q70–75 P5 B: dj's / line-up / streamen / reünie / doneren / overleven.
- Q76–79 P5 C: winnen / kijken / maken / delen (gaan + infinitive).
- Q80–82 P5 D: Waar / Niet waar / Waar — Glazen Huis in Arnhem; the
  most-streamed song is «I Just Might» (Bruno Mars), not «Moët Dat Nou»;
  Robinson final 28 Feb 2027.
- Q83–87 P6 A chart: 41 / 29 / 70 / 12 / 100 — chart sums
  41+29+18+12=100. Correct.
- Q88–92 P6 B: B / B / B / B / A — 14 years, min. two of three traits,
  helmet duty 1 Sep 2027, Intersolve offline 2 Dec, Eerste Kamer 15 Dec.
- Q93–96 P6 C: minimumleeftijd / identificatieplicht / helmplicht /
  leverancier — match gloss (leverancier still taught here; FIX-1
  removed it only from the P6 gloss box, kept in §C + key).
- Q97–100 P6 D sentences: correct Dutch word order in all four.
- Q101–104 P7 A2: fatbike / lijnnummer / B (grapje) / C (slopaganda).
- Q105–108 P7 B1: zullen / zal / zal / C (toekomst). Q105 key format
  `wij + zullen: zullen horen` — ASCII colon with a space; fullwidth
  colon count 0 in text.md and in all SVGs (re-checked after FIX-5).
- Q109–112 P7 B2: geldt / weet / kies je / B (verb first after als-zin).
- Q113–120 P8 A: B / A / A / A / B / B / A / A — match P1–P6 articles.
- Q121–128 P8 B: B / B / B / A / B / B / B / B — match articles.
- Q129–132 P8 C (Lisa): B / B / C / B — Amsterdam, top 10 on 7 Dec,
  market on 19 Dec, Robinson Sunday evening. "Fourth Sunday of Advent"
  on 20 Dec 2026 is correct (Advent Sundays 29 Nov, 6/13/20 Dec).
- Q133–136 P8 D sentences: correct.
- Q137–140 P8 E translations: Italian keys Q137/Q138 as translated;
  Q139 `De kerstvakantie begint op zaterdag 19 december.` (zaterdag
  in mid position — the note warns about it); Q140 with all three verbs
  aannemen/verwerpen/wijzigen.
- Q141–144 P8 F matching: c / a / d / b — definitions in order
  a=nummer van een treinlijn, b=grapje, c=dikke elektrische fiets,
  d=bus die stemmen ophaalt. Correct.
- Q145–149 P8 G dialogue: B / A / B / B / B — Arnhem; Barend, Wijnand
  and Nellie; 18 Dec; Brandwonden Stichting; 24 hours/day.
- Q150 open question: registry label, printed as ✓; model text is
  98 words (within the 80–100 asked).

## Italian layer

- Comma decimals throughout translated strings only (9,5%; 34,7 milioni;
  17ª giornata). No Han characters in rendered text on any page
  (0 on P1–P8; P1's 3 Han chars are the moth logo's non-rendered
  `<title>`); fullwidth colon 0 in text.md and SVGs.
- Footer: `De Lucerna　SETTIMANALE OLANDESE VOL.8　TESTI IN OLANDESE ·
  SPIEGAZIONI IN ITALIANO` / `Pagina {n} di {8}` — correct on all cards.
- P7 golden sentences: 8/8 present, each with its Italian translation
  and page reference, in the right column order (P1, P1, P2, P2 / P3, P4,
  P5, P6). P7 letter: editor's example from Joris + disclosure, Italian
  translation present; no real reader letter invented.

## Cards viewed (8/8, final render)

- P1: clean. Masthead, headline band, 3 columns, Binnenhof photo +
  caption, quiz. The HET WOORD gloss sits tight against the rule above
  IN HET KORT but does not touch it (occlusion 0 flags).
- P2: clean. The known inherited spill (P2 `lijnnummers IC, ICD en S.`
  +7.77 px past its rail-box bottom) is visible only as the last line
  sitting at the box edge, in the gap before the next box — identical
  in the core. Header `QUATTRO PAROLE CHIAVE` → `Wat hoort bij…`
  has a measured 15.1 px gap (not touching).
- P3: clean. No overflow; word box wraps cleanly; photo + caption fine.
- P4: clean. "José Marques" reads correctly in the darts paragraph.
  `SPEELRONDE 16: NOG ONBEKEND` title overhangs its beige box to the
  right (+40.5 px) — inherited from the core, 0 DEFECT.
- P5: clean. Island photo correct (blue bay, palms); boxes aligned.
- P6: clean. Chart bars 41/29/18/12 correct; cyclists photo correct.
  `september 2027.` sits at the bottom edge of the fatbike-traits box
  (spill OBSERVE, no collision — nothing below it in the column).
- P7: clean. Three levels, PAS OP box, HET WOORD, letters, bookshop
  photo, 8 golden sentences, VOLGENDE WEEK band.
- P8: clean. All 150 keys in the Answers appendix, ordered per page;
  photo placed; Q150 ✓; keys end well above the footer
  (true last baseline 2555.16, footer hline 2596, gap 40.8 px).

## Conclusion

CLEAN — one real finding (FIX-5, fixed and re-gated) and one checked
non-issue. No overflow, no overlap, no truncation, no wrong image,
no missing key. Ready for independent round 2.
