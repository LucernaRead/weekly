# Self-proofread, round 1 — 2026-w51-ru-fr (2026-12-07)

Scope: full SOP §8 on the rendered product — all 8 cards read visually
(`cards/*.png`), the full `.text.md` read end to end, all 150 answers
checked against the article text, and every gate re-run on the final
artifacts. Russian target content is the FINAL core (round 3, 0 issues);
this round checks the French explanation layer and the rendered edition.

## What was checked

- **All 8 cards viewed.** No overflow, no overlap, no text cut off, no
  collision with boxes or images. Footer + `Page N sur 8` on all 8 pages.
  Masthead badge line (`TEXTES EN RUSSE　EXPLICATIONS EN FRANÇAIS —
  L'ÉDITION POUR LES LECTEURS FRANCOPHONES`) visible on P1.
- **Russian spelling / facts / dates.** Weekday–date pairings re-verified
  with `date -d` (Europe/Paris): 14 Dec Mon, 15 Tue, 16 Wed, 17 Thu,
  18 Fri, 19 Sat, 20 Sun; 10 Thu, 11 Fri, 12 Sat, 13 Sun; 30 Dec Wed;
  11 Jan 2027 Mon. All weekday labels in the text, the P4 Cup/KHL
  tables, the P6 calendar strip, the P8 test and the model essay agree.
  Kornev's three golds (21,31 / 44,66 / 49,96), Ovechkin's 21-match
  drought ending in Calgary (10:3, 1600th game), the 34 quest sites,
  the 11-day holidays (31 Dec–10 Jan) all match the article text.
- **French explanations, read in full** (every gloss, note, bridge, quote
  gloss, clinic note, type/instruction label, furniture line and P8
  answer note). Grammar and spelling checked; proper names follow the
  W50 precedents (Troussova, Valieva, Kornev, Ovechkine, Tcheliabinsk,
  Macha, VDNKh, Ded Moroz). No Russian instruction words remain in
  explanation positions. No internal labels, language codes, process
  language or week codes on any reader-facing page.
- **All 150 answers.** `p8.py compare --total 150` CLEAN (150/150,
  missing=[] keydiff=[]); registry three-way check 149/150 keys match
  the core, the only difference being #150 (the writing label,
  legitimately translated). Ex. 71 key is `трилогия`, unchanged.
  Every answer was also read against its exercise prompt in the
  `.text.md` — all 150 agree (including the matching sets 25–28,
  39–42, 57–60, 75–78, 141–144 and the sentence-building keys 43–46,
  79–82, 133–136).
- **Numbering.** Exercises 1–150 continuous, no gap or duplicate;
  sections A–H on P8; page counts 10/18/18/18/18/18/12/38.
- **TO-FILL: 10**, all carried verbatim from the core (see KIT §9 for
  the list). No invented temperatures, scores or results anywhere.
  P1 weather box still carries its TO-FILL.
- **F-MAIL (P7).** Both reader letters are the core's editorial examples,
  verbatim in Russian; only the disclosure is French
  («Aucune vraie lettre n'est arrivée…»). No reader letter invented.
- **D2 junctions on the rendered cards.** `XVIII века`, `XXVI зимний`,
  `IX–XIII веков`, `GTA VI и` all show clear, normal word spaces on
  the cards. All French-explanation junctions measure ≥4 px.
- **Fixed titles, visually confirmed on the cards.** P1 «НЕДЕЛЯ В
  ЦИФРАХ　EN CHIFFRES» fits its box; P5 ««ПРОСТОКВАШИНО»: КТО ЕСТЬ
  КТО» fits its cream box (it hung ~40 px past the edge in the core);
  P6 «ЗА И ПРОТИВ　POUR ET CONTRE» fits its box.
- **P8.** Last printed key baseline y=2547.28 (ex. 120, «120. B — 10
  janvier»), measured on the rendered print PDF; guide 2560 — 12.7 px
  of headroom. Morozko image + caption drawn below the keys, ending
  2544.68, clear of the footer. Min font on P8 is 9.75 pt.
- **ABSTRACT.txt** in French, practice framing, single line, no ASCII
  double quotes.

## Observations (non-blocking, no action taken)

- P7 Pushkin portrait is a band crop (top of the painting cut) — inherited
  from the core, same as the core KIT §10 round-1 observation; left as is.
- The P6 gloss for `геном` reads «toute l'information héréditaire» while
  the P8 answer note for ex. 94 reads «information héréditaire» — both
  correct French, the note is the short form; not a defect.
- The `.text.md` in this directory is the v1 export (288 blocks). A
  re-export after the boxtitle size fixes drops the two retitled headers
  («ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО», «ЗА И ПРОТИВ») below
  `ru_textmd.py`'s 24 pt `###` floor — the headers remain on the page,
  so the v1 export is the accurate one. See KIT §5.

## Issues found

None.

**Verdict: FINAL — 0 issues.**
