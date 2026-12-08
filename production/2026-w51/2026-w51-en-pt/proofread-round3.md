# Proofread round 3 — 2026-w51-en-pt (builder self-pass, 2026-12-07)

Full round on the rendered product after the P7 spacing fix (golden
line-height 1.42 → 1.22, attribution 1.40 → 1.30; no text changed).
The E1–E4 cascade was already applied by the earlier fix agent and
re-verified here as still in place. Method: the exported text.md read
end to end (1343 lines, all 150 exercises + answers), all 8 rendered
cards viewed (P1–P8 PNG, 1950×2700), all mechanical gates re-run on
the final artifacts.

## Checks performed

- **P7 fix verified:** all 8 golden-sentence attributions sit in the
  middle column (x=538.5) directly under their quotes, one-to-one;
  the 8th quote "The race is open — and the songs are already
  playing." (y=2460.54/2489.21) has its attribution "—— From page 3
  of this issue." at y=2538.88 in the same column, clear of the
  footer; the drills column top is clean (THE DRILLS at y=228).
  The 1.22 quotes still read normally on the card — no crowding.
  Only p7-lang.svg changed vs the cascade build; the other seven
  SVGs are byte-identical.
- **Text read-through (text.md, P1–P8 + Answers 1–150):** all
  articles, boxes, glosses, bridges, instructions and answers read
  in full. Weekday/date pairs checked against the 2026 calendar
  (Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 13 Sun,
  Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 21 Mon,
  Dec 25 Fri, Nov 19 Thu, Dec 1 Tue, Dec 4 Fri) — all consistent.
  Numbers cross-checked: 1,059,000 + 477,000 = 1,536,000;
  1,536,000 is more than double 750,000; £2,166 − £1,723 = £443
  (26%); 64 of 65 economists; 81% vs 86%; 32.5m units, $3.79bn
  day-one, $4.7bn first week. All 150 answers checked against
  their stems (Q49 C = 2–0 match score, 3–0 aggregate, as the
  article states; Q112 Monday; Q115 "break" plural; Q116 "start"
  plural; Q145 Wednesday, the Avengers opening day). Portuguese
  explanation layer is consistent European Portuguese (tu-forms,
  "3.ª pessoa", "sex./sáb./dom."); no English string left
  untranslated in the explanation layer; no Portuguese string in
  target content (articles, stems, keys, captions, model text,
  example letter, TO-FILL boxes).
- **Cascade items still in place (rendered output):** "open two
  days apart" + "Two films, two days" (P3, 4× "two days" in both
  PDF text layers); "Josh Tongue comes in for Gus Atkinson. Mark
  Wood is already out of the rest of the series with a knee
  injury." and "played in daylight, with a red ball" (P4, read in
  full on the P4 card; split across pdftotext column blocks in raw
  order, as in the cascade build); "more than double the 750,000"
  (P5). Old wordings 0× in both PDF text layers ("three days",
  "under lights", "That is double the"). ABSTRACT "dois êxitos de
  bilheteira em dois dias" unchanged.
- **Keys:** registry vs core 149/150 (only Q150's translated writing
  label differs, pre-existing). P8 compare vs core: EXTRA_ONLY,
  missing=[], extra=[38, 41] (Portuguese notes "êxito b" /
  "bordão c"), keydiff=[150] — identical to the cascade baseline
  adjudication. Self-compare CLEAN. Key-in-article 150/150 (from
  the cascade three-way check; no key-bearing text changed since).
- **TO-FILL:** all 6 boxes present verbatim (T1–T6) in the printed
  text layer, unfilled.
- **Cards viewed (8/8):** masthead/kicker, gloss boxes, exercise
  furniture, Readers' Corner, P8 battery + writing + MODEL +
  ANSWERS flow. No overflow, overlap, clip, or footer intrusion on
  any page. P8 last key baseline y=2558.78 (SVG text nodes, NOT
  flow cursor), inside the 2560 line by 1.2; descender ink to
  ~y=2561, 33 clear rows to the footer rule at y=2596; "102. films"
  present in the Página 7 key list.
- **Gates (final artifacts):** run.py rc=0, TOTAL 150, zero
  FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; P7-main flow
  end 1977 → 1871 (= core); p8 extract noted set 76/150 (same set
  as the cascade build; p8-test.svg byte-identical); occlusion
  0 flags (selftest OK); boxtitle 0 DEFECT (22 titles, 195 body
  lines); spill 0 SPILL (36 boxes, 155 candidates); print/web text
  layers byte-identical (46,685 bytes raw; 99,960 bytes -layout).
  Web PDF carries a real text layer (46,685 text bytes).
- **Reader-facing sweep:** no internal labels, language codes, week
  numbers, "cover", or process language on any reader page; title
  contains no masthead name; ABSTRACT.txt is Portuguese practice
  framing, one line, no quotes.

## Findings

None. 0 issues found; nothing fixed (no fix was needed beyond the
P7 spacing change itself, which is a rendering change only — no
text content was altered anywhere in this round).

**Verdict: FINAL — 0 issues.**
