# Self-proofread round 1 — 2026-w51-nl-de (NOT FINAL)

Builder self-proofread, 2026-12-08/09. Full read of `2026-w51-nl-de.text.md`
(1355 lines, build 6) + visual check of all 8 cards (build 6 PNGs) + all
gates. This is a self-proofread, NOT a FINAL certification — an independent
proofread round follows.

## Verdict: CLEAN (all issues found were fixed; none remain open)

## Gates (build 6, all green)

- `run.py`: TOTAL 150, zero `!!` (no FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE). Flows: P1-headline 1408, P6-main 1544, P7 col3
  1858.5, P8-ex 940.3, P8-keys 2458 (all = core or inside bottoms).
- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- `freeze.py diff` (de-reader, not --strict-cjk): added CJK 5 × U+3000
  only (ideographic-space separators in furniture, same convention as
  core); added Latin strings 446; word-level ⊆ check over all added
  strings: 0 unknown words (every word from map NEWs / core / edition
  sources / tables.py furniture).
- `p8.py extract`: 150/150. `p8.py compare`: CLEAN, keydiff=[137, 138]
  (Q150 prints ✓ in both).
- `occlusion_audit.py` (real run, not --selftest): 0 flags, 0 NEW vs core.
- `boxtitle_check.py`: 0 DEFECT, 1 OBSERVE (P4 inherited, +40.5 px).
- `spill_sweep.py`: 1 SPILL (P2 inherited, +7.77 px), 74 OBSERVE.
- Three-way key check: (a) registry keys vs core 147/150, diff
  [137, 138, 150]; (b) p8 extract parsed 150/150, registry vs printed
  keys 149/150, mismatch only Q150 (registry `(Offene Aufgabe,
  Mustertext unten)` vs printed `✓` — by design); (c) key-in-article
  (first word, body only) 44 checked, missing only Q59 `scoorde`
  (conjugation item; see FIX-LOG.md).
- `pdftotext` print vs web PDF: byte-identical, 54,478 bytes each.
- Full non-ASCII scan of all 8 SVGs: `：` count 0, fullwidth parens 0 on
  every page (coordinator follow-up verified). Remaining non-ASCII:
  German/Dutch letters, typographic chars, U+3000 separators, and the
  inherited core logo `三色蛾` + `｜` (also present in core SVGs).
- P8 measurements: key font 13.5 pt, last key baseline y=2537.3;
  exercises 13.8 pt; footer text y=2624.

## Full read of text.md (build 6)

- German reads correctly throughout; Dutch core untouched (spot-checked
  against core). Answers section read in full (Q1–150 all present, keys
  match registry).
- Spot-checked facts: Q85 `41 + 29 = 70`; Q87 `41+29+18+12` = 100;
  Q46 `2000 minus 19 ist 1981`; Q23 `Etwa 35 % der NS-Reinigungskräfte
  streiken` matches article `ongeveer 35 procent staakt`; Q79 `ga …
  delen` correct (1st person `ik ga` vs Q76–78 `gaat …`); Q137 note
  `Siehe Seite 1`; Q138 note `Originalsatz von Seite 4`; Q149
  `24 Stunden live, jeden Tag`; section E bodies Q139/Q140 are
  German→Dutch translation exercises (correct per design).
- All weekday claims verified with `date -d` (Europe/Amsterdam):
  14 Dec 2026 Mon, 15 Dec Tue, 17 Dec Thu, 19 Dec Sat, 13 Dec Sun,
  20 Dec Sun, 18 Dec Fri, 7 Dec Mon, 12 Dec Sat, 4 Dec Fri,
  3 Jan 2027 Sun, 1 Dec Tue, 2 Dec Wed, 24 Dec Thu, 30 Nov Mon,
  6 Dec Sun, 11 Dec Fri, 16 Dec Wed, 4 Jan 2027 Mon. All match the text.

## Visual check of all 8 cards (build 6 PNGs)

All clean: no overflow, overlap, truncation, orphan, wrong image, or
footer intrusion.

- P1: masthead, band, numbers box in middle column, agenda box
  (`DEZE WEEK / Termine der Woche / Agenda van de week Diese Woche /
  Alle Termine stehen auch auf Seite 2–6.`), `IN DEZE EDITIE Inhalt`,
  Binnenhof photo, `BLIKSEMQUIZ Blitzquiz` Q7–10, footer `Seite 1 von 8`.
- P2: `LEVEN Leben`, Westertoren photo, `WIST JE DAT?` box,
  `ZO ONTHOUD JE HET Merksatz`, `HINWEIS` gloss, `EN JIJ? Und du?`,
  4-word band, Q11–28. The P2 SPILL line `lijnnummers IC, ICD en S.`
  hangs 7.77 px below its box but overlaps nothing (whitespace before
  the EN JIJ box) — adjudication stands.
- P3: `CULTUUR Kultur`, boat photo, `TOP 2000 IN CIJFERS`,
  `HINWEIS de lijst Liste · ... · de stembus Wahlurne.` (ends with "."),
  Q29–46.
- P4: `SPORT Sport`, 1912 team photo, `SPEELRONDE 16: NOG ONBEKEND`
  title runs to the box edge (inherited +40.5 px, does not cross the page
  edge or overlap content), `HINWEIS de speelronde Spieltag · ... ·
  de winterstop Winterpause.` (ends with "."), Q47–64.
- P5: `JONGEREN Jugend`, `ZO DOE JE MEE` box with spaced ASCII parens
  (`Request (Wünsch dir einen Song für Serious Request)`),
  `HINWEIS de dj Radiomoderator · ... · doneren Spende.` (ends "."),
  `JONGEREN IN CIJFERS`, `EN JIJ? Und du?`, island photo, Q65–82.
- P6: `VERDIEPING Vertiefung`, `DE GRAFIEK Das Diagramm` title fits
  inside the box, chart bars, `OEFENDATA` + German `Übungsdaten:
  erfundene Zahlen, nur zum Üben — keine echte Umfrage.`, cyclists
  photo, `DE FATBIKE IN DRIE KENMERKEN` with spaced parens
  (`Dikke banden (Breite Reifen)`), P6 gloss box WITHOUT `HINWEIS`
  prefix (deliberate deviation, 4 lines, ends "."), Q83–100.
- P7: `TAAL Sprache`, A2/B1/B2 columns, `PAS OP! Fehlerklinik` with
  three 1-line corrections, `HET WOORD Wort der Woche`
  (`fatbike = Fatbike: E-Bike, breite Reifen, ab 14.`),
  `BRIEVEN VAN LEZERS` (disclosure + muster invite), books photo,
  `ZINNEN VAN DE WEEK Die Sätze der Woche (wörtlich aus den Artikeln
  dieser Ausgabe)` 8 sentences + German + (Pagina N),
  `VOLGENDE WEEK Vorschau auf die nächste Ausgabe (VOL.9)`. BRIEVEN box
  bottom 1858.5, well clear of the golden-sentences rule at 1937 —
  no overlap.
- P8: `TOETS EN ANTWOORDEN Übungen und Antworten`, Q113–150 (A–H),
  model essay (Q150, 98 words), notebook/pen photo placed (col 3, ends
  before the ANTWOORDEN rule), `ANTWOORDEN Alle Antworten mit kurzen
  Hinweisen (Seiten 1–8)` with all 150 keys in 4 columns, separators
  `— PAGINA n —`, Q105 key line `105. d. zullen – wij + zullen:
  zullen horen` (ASCII colon), Q150 `150. ✓ Mustertext in Abschnitt H
  auf dieser Seite (98 Wörter)`, footer `Seite 8 von 8`. Q139/Q140 wrap
  to 2 lines (expected, long Dutch keys).

## Issues found and fixed (all in FIX-LOG.md)

1. Build 1 layout overflows (P1 headline, P6 gloss, P7 col3 overlap,
   P8 photo/keys) — fixed in build 2 (Fix 1).
2. P8 keys overflow (serif + `_ph` undercount) — fixed in build 3 with
   17 key-note shortenings (Fix 2).
3. Boxtitle defects + P6 chart-title EDGE flag — fixed in build 4 with
   5 title shortenings (Fix 3).
4. Fullwidth punctuation in the German layer (7 fullwidth parens +
   1 fullwidth colon U+FF1A in the Q105 note) — fixed in builds 5–6
   (Fix 4); `：` count is 0 in the edition sources, text.md, and all
   8 SVGs.

## Open / for the coordinator

- P6 gloss box has no `HINWEIS` prefix (deliberate deviation, Fix 1) —
  needs coordinator acknowledgement.
- Inherited P2 SPILL (+7.77 px) and P4 boxtitle OBSERVE (+40.5 px)
  and the 5 TO-FILL items — already adjudicated non-blocking; reproduced
  faithfully, not fixed.
- Registry keydiff [137, 138, 150] (translation keys) and Q59
  key-in-article miss (`scoorde`) — same as nl-ja.
