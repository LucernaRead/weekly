# Self-proofread round 1 — 2026-w51-en-it

Date: 2026-12-07 (after final render 17:19–17:22Z, build 3).
Method: all 8 rendered cards (`cards/*.png`) viewed in full;
150 printed keys parsed from `svg/p8-test.svg` and compared with
the registry (150/150 exact); `.text.md` diff vs core reviewed
line by line (408 changed lines, all explanation-layer / registry
notes / furniture); TO-FILL markers counted in the SVGs; last
answer baseline measured from the P8 SVG.

## Per-page checks (all passed)

- P1: kicker "SETTIMANALE INGLESE · VOL.8 · CITY · SPOTY ·
  THE JUNGLE" centred, sub-kicker Italian; "THE BIG STORY Titolo";
  TO-FILL T1/T2 boxes present, unfilled; gloss "Nota: a verdict = …"
  correct; "Cosa cerca il mondo", snapshot notes Italian; word of
  the week "Verdict. A verdict ends the argument — or starts the
  appeal."; quiz instruction Italian; IN BRIEF 2+2+2 lines inside
  the box; footer "Pagina 1 di 8". No overflow.
- P2: gloss "Nota — to break up = chiudere per le vacanze; …";
  "AND YOU?" question in Italian; "Tre modi per dire la data";
  "Risposte a pagina 8. Trovale con il numero della domanda.";
  instr "Completa le frasi con il giorno della settimana.",
  "Riscrivi con will + verbo (promesse e cose che succederanno).",
  "Leggi l'articolo a pagina 2 e scegli la risposta giusta.",
  "Abbina le parole". No overflow. Footer "Pagina 2 di 8".
- P3: TO-FILL T3 present, unfilled; gloss "Nota — a blockbuster =
  un film grandissimo e popolarissimo; …"; "Nota: cinque frasi —
  chi, dove, cosa è successo, la sorpresa, la fine.";
  "Riscrivi al past simple (cose già successe).". No overflow.
  Footer "Pagina 3 di 8".
- P4: TO-FILL T4/T5 present, unfilled; gloss "Nota — the urn =
  la piccola coppa per cui si gioca l'Ashes; …"; "Nota: le frasi
  brevi sono inglese vivo — …"; "Riscrivi al past simple (partite
  già giocate).". No overflow. Footer "Pagina 4 di 8".
- P5: gloss "Nota — a ban = una regola che vieta qualcosa; …";
  "Nota: treble 20 = 60 punti; tre treble 20 = 180, la visita
  perfetta."; "Riscrivi al present continuous (cose che succedono
  ora)."; Q80 "Young people (go) online." — no "still" (core
  round-2 fix preserved); Q71 key "accounts" unchanged. No
  overflow. Footer "Pagina 5 di 8".
- P6: TO-FILL T6 present, unfilled; chart numbers as in core
  ("about 75%"); gloss "Nota — a breach = un'intrusione in un
  sistema informatico; …"; "Nota: un nome è un numero — finché
  qualcuno non te lo ruba."; "Nota: il tasso è un prezzo — il
  prezzo del denaro preso in prestito."; chart-reading bridge
  "Leggi il grafico di dicembre qui sopra e scegli la risposta
  giusta.". No overflow. Footer "Pagina 6 di 8".
- P7: all six gloss boxes Italian ("Nota — verdict = …",
  "Nota — breach = …", "Nota — present perfect = …",
  "Nota — past simple = …", "Nota — the passive = …",
  "Nota — second conditional = if + past simple, would + verbo.
  Si usa per le cose immaginate."); golden-sentences bridge
  "Frasi d'oro (le parole del giornale) — imparale, e anche tu
  potrai scrivere così."; drills bridge "Riempi gli spazi con:
  verdict / Christmas / films / Adelaide / phone / mortgage /
  would / were."; "Completa" / "Correggi" instr; golden-sentence
  attributions stay "— From page N of this issue."; Readers'
  Corner promise in Italian with VOL.7→VOL.8 / VOL.8→VOL.9
  rollover; example-letter disclosure in Italian, letter body
  stays English; NEXT WEEK VOL.9 in English. No overflow. Footer
  "Pagina 7 di 8".
- P8: "Opzioni:"; "Abbina le parole" for match sets; section
  heads stay English (A CLOZE, B MULTIPLE CHOICE, DIALOGUE,
  H WRITING [B1]); model text 99 words unchanged; ANSWERS
  "Tutte le risposte con brevi note (pagine 1–8)" with "— PAGINA
  N —" separators; Q150 "domanda aperta — vedi il riquadro di
  scrittura; testo modello nel riquadro (valutato sul
  contenuto)"; last answer baseline y=2558.8, footer hline 2596 —
  37.2 px clean gap, no intrusion. No overflow. Footer
  "Pagina 8 di 8".

## Cross-cutting checks (all passed)

- 150 printed keys vs registry: 150/150 exact (para-aware SVG
  parse). Registry keys vs core: 149/150 (only Q150, the
  translated open-question label — same as W50 en-it).
- Target content byte-identical to core: `.text.md` diff
  reviewed — no article paragraph, stem, key, caption, chart
  figure or model-text line changed.
- TO-FILL: T1–T6 each present exactly once in the SVGs, verbatim,
  unfilled. No winner/result/decision invented anywhere.
- F-MAIL: editor's example letter + disclosure in Italian framing;
  no reader letter invented.
- No English explanation-layer residue in the SVGs (grep for
  "Note: ", "Page N of 8", English type/instr names: none).
- P8 min font 15 SVG units = 11.25 pt.
- Occlusion audit: 0 flags; freeze baseline: 8/8; print vs web
  text: byte-identical (46,555 B).

## Findings

None. 0 defects; no fixes made in this round.

(Pre-render gate fixes, recorded in WEEKLY-KIT.md, not proofread
findings: 24 key notes shortened in build 2 for the P8-keys fit,
plus Q58 "punteggio b" and Q106 "would + verb" in build 3 after
p8 compare reported SHORT missing=[58, 106].)
