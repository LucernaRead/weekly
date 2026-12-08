# Independent proofread — round 4 — 2026-w51-en-fr

Independent round-4 proofread of the build-5 edition (P7 orphan fix),
done 2026-12-07. I did not build or fix this edition. All checks below
were re-run / re-measured by me in
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-fr-r4-dec07/`
(gate logs: `run-r4.log`, `freeze-baseline-r4.log`, `freeze-diff-r4.log`,
`p8-extract-r4.log`, `p8-compare-r4.log`, `occlusion-r4b.log`,
`boxtitle-r4.log`, `spill-r4.log`, `print.txt` / `web.txt`).

## 1. SHAs / sizes — all four match the claim

| file | sha256 (on disk) | size | claim |
|---|---|---|---|
| `The-Lucerna-VOL8-en-fr.pdf` | `c776b7e5c0a401dc19e6489420ae78ada8da004962d027d3fb12d17c00ce10ab` | 16,617,508 B | match |
| `The-Lucerna-VOL8-en-fr.web.pdf` | `3f23f47bc1aa4ee71df4e9e93ada7898ac31ee244c95c61d009949d653f3a2de` | 1,844,031 B | match |
| `2026-w51-en-fr.text.md` | `96dc9fefba25651f35a6d4769929a45cfe0b677a5e4989114952feec498bdc30` | 52,734 B | match |
| `ABSTRACT.txt` | `b0cf8e1852a5754e4f97c2bb47775cfe897e1bc98d51188c9e653a369cc38e1d` | 493 B | match |
| `svg/p7-lang.svg` | `0a320a0ee061d8a48afeda9d6dd82b87335223dd92d1d2d1c689f8d9a06301fd` | — | match |

## 2. P7 fix — verified in the SVG, the PDF text layer, and by eye

Measured myself from `svg/p7-lang.svg` (247 text nodes):

| item | measured |
|---|---|
| 8th quote, line 1 | x=538.5, y=2457.72 — “The race is open — and the songs are |
| 8th quote, line 2 | x=538.5, y=2488.74 — already playing.” |
| 8th attribution | x=538.5, y=2540.76 — “—— From page 3 of this issue.”, directly under its quote, same column, 19.24 inside the 2560 guide |
| THE DRILLS (drills column top) | x=989.0, y=228.00 — first element in the column, nothing above it |

- All 8 quotes + all 8 attributions one-to-one in the middle column
  (x=538.5); attribution ys 1608.08, 1741.32, 1874.56, 2007.80,
  2141.05, 2274.29, 2407.52, 2540.76, each directly under its quote.
- Zero golden-block text in the drills column: no “—— From page”
  string at x>900 anywhere on P7.
- Quotes read normally at line-height 1.32 (`content7.py` golden loop:
  quote 1.32, attribution 1.30 — the prescribed values, no 1.22
  tightening). Quote-to-attribution gap ~52 px, no clipping, no
  overlap — confirmed on the full-res crop of the P7 card bottom.
- Drills column top visually clean on the card (THE DRILLS, bridge,
  drills 100–102, no stray line).
- P7-main flow end 1871 (= core) in my re-run of `run.py`.
- Rebuild from the shipped sources reproduces all 8 shipped SVGs
  byte-identically, so sources and shipped SVGs agree.

## 3. All 8 cards viewed — clean

`cards/p1-front.png` … `p8-test.png` viewed in full (plus full-res
crops of the P7 golden block, P7 drills top, P8 answers bottom).
No overflow, overlap, clipped text, orphan, or wrong image on any
page.

- P1: clean; TO-FILL T1/T2 boxed; pairing badge visible in the
  masthead (“HEBDOMADAIRE ANGLAIS · VOL.8”, “TEXTES EN ANGLAIS
  EXPLICATIONS EN FRANÇAIS — L’ÉDITION POUR LES LECTEURS
  FRANCOPHONES”); footer badge on every page.
- P2: clean; “two films” box, E1 dates visible.
- P3: clean; “open two days apart” twice; TO-FILL T3 boxed.
- P4: clean; E2 sentence and E3 daylight/red-ball box both visible;
  TO-FILL T4/T5 boxed.
- P5: clean; “more than double the 750,000” visible.
- P6: clean; TO-FILL T6 boxed.
- P7: the fix — see §2; Readers’ Corner, example letter +
  disclosure, NEXT WEEK VOL.9 all clean.
- P8: answers zone ends cleanly above the footer rule; Q150 French
  label in full; MODEL box clean.

TO-FILL ×6 (T1–T6) are the deliberate core design (events after press
time), verbatim and boxed — not a defect, as adjudicated in rounds 1–3.

## 4. P8 last baseline — measured on the rendered print PDF

PyMuPDF span origins on page 8 of the print PDF (page rect
1462.5 × 2025 pt = 0.75× the 1950 × 2700 SVG canvas):

- Last answers-zone baseline: pdf-y 1919.09 → **2558.78 SVG units**,
  1.22 inside the 2560 guide. (Footer “Page 8 sur 8” etc. sits at
  pdf-y 1968.00 = 2624 SVG units, below the content guide, as designed.)
- Same value on the web PDF; P7 last attribution pdf-y 1905.57 →
  2540.76 SVG units, matching the SVG measurement in §2.

## 5. E1–E4 — verified verbatim against core-en build 7

Checked against `core-en/content34.py` / `content56.py` and the
`core-en/2026-w51-en.text.md`, and confirmed present in this
edition’s text.md and on the rendered cards:

- E1 “two days”: “Two of the biggest films of the year open two days
  apart. Avengers: Doomsday opens in cinemas on Wednesday, December
  16. … Dune: Part Three opens on Friday, December 18.” — present
  (text.md:335, P3 card). “Two films, two days” ×2.
- E2 full sentence: “Josh Tongue comes in for Gus Atkinson. Mark Wood
  is already out of the rest of the series with a knee injury.” —
  present verbatim (text.md:451, P4 card).
- E3 daylight/red ball: “The third Test is played in daylight, with a
  red ball — and the first session, in the Adelaide heat, is the
  hardest time to bat.” — present verbatim (text.md:469, P4 card).
- E4 “more than double”: “That is more than double the 750,000 it
  reported at the end of June.” — present verbatim (text.md:563,
  P5 card).
- Old wording 0× in text.md: “three days”, “trois jours”,
  “comes in, and Mark Wood is out”, “under lights”,
  “evening session is the hardest”, “That is double the 750”.

## 6. Weekday/date pairings — all verified with `date -d`

Dec 1 Tue, Dec 4 Fri, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 10 Thu,
Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 15 Tue,
Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun,
Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Jan 1 Fri, Jan 3 Sun, Jan 4 Mon,
Jan 5 Tue, Jan 6 Wed — every pairing used in the edition matches.

## 7. Gates — all re-run by me, all green

| gate | result |
|---|---|
| run.py (scratch copy of the edition sources) | rc=0, TOTAL 150, MODEL 99 words, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; rebuilt SVGs byte-identical to shipped (8/8) |
| freeze.py baseline (core-en rebuild) | rc=0, 8/8 SVGs byte-identical; shipped core SVGs unchanged |
| freeze.py diff (core-en vs fr) | rc=0, added CJK 9 (all U+3000: 2,1,1,1,1,1,1,1 per page), added Latin 261 — byte-identical output to the round-3 cascade run |
| p8.py extract | 150/150, noted set 74/150 (same as core) |
| p8.py compare | CLEAN, missing=[], extra_count=0, keydiff=[150] (translated label) |
| occlusion_audit.py | selftest OK (all 6 planted classes fired), 0 flags |
| boxtitle_check.py | 22 titles, 193 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| spill_sweep.py | 36 boxes, 155 candidates, 0 SPILL, 155 OBSERVE (all OBSERVE, same adjacent-column pattern as core) |
| print vs web pdftotext | byte-identical, raw 47,111 B and -layout 101,758 B |
| web PDF text layer | real text layer, 47,111 text bytes; 8 pages, 1462.5 × 2025 pts; web PDF 1,844,031 B (< 7 MB) |

## 8. Checklist

- 150 exercises: run.py TOTAL 150; p8 extract 150/150; answers in
  text.md cover numbers 1–150 with none missing. The 112–119
  “duplicates” in a naive line-start count are the P8 cloze Options
  listing (text.md:939) versus the Answers listing (text.md:1267) —
  expected, not duplicate answers.
- Answers distinct in text.md: 150 distinct answer numbers, each with
  its own key + short French note.
- ABSTRACT.txt: single line, French — “Le Lucerna — Hebdomadaire
  anglais VOL.8 (14–20 décembre 2026) : … 150 exercices d’anglais
  A2–B2 avec explications en français … réponses page 8.”
- Excerpt / frontmatter title: no edition `.md` file exists yet in
  this directory — frontmatter (title with no masthead name, excerpt
  pattern) is an **insert-time check**, to be verified when
  `insert.py` builds the edition file. The text.md H1 (“# The Lucerna
  · VOL.8 — 14–20 December 2026”) is the manuscript-export header,
  not the insert title.
- No internal labels on reader-facing pages: 0 matches for
  `2026-w51`, `en-fr`, `W51`, `proofread`, `SOP` in the print PDF
  text layer. (VOL.8 / “HEBDOMADAIRE ANGLAIS” in the masthead and
  footer are the printed furniture, not internal labels.)
- Pairing badge visible: P1 masthead + every-page footer
  (“TEXTE EN ANGLAIS / EXPLICATIONS EN FRANÇAIS”).
- Explanations fully in French: section instructions, glosses,
  “Note :” lines and answer notes are French. The one “Note” line
  containing English (P4 “les phrases courtes, c’est de l’anglais
  vivant — ‘The score is 1–0.’ ‘Who scored?’”) quotes English
  example sentences inside a French explanation — legitimate, same
  as the core. The P8 MODEL box is English by design (model answer
  in the target language).

## Issues

None.

**Verdict: FINAL — 0 issues.**
