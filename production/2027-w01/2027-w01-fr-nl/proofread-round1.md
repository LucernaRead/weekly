# Proofread round 1 (builder self-check, NOT FINAL) — 2027-w01-fr-nl

Scope: full visible text (text.md diff vs core-fr line by line), all 8 cards viewed, Dutch explanation layer read in full, dates re-verified with TZ='Europe/Paris' date -d, mechanical gates rerun/read from scratch logs.

Findings during build, all fixed before final render: two HEAD TOO WIDE (RUGBY, GEBRUIKSAANWIJZING → RUGBY, HANDLEIDING; DE VERGELIJKING IN DE POLITIEK → VERGELIJKING & POLITIEK); two boxtitle BODY DEFECT overflows in word lists (la reprise / un monde ouvert lines shortened). Final build zero warnings.

Final self-check: zero findings requiring a change.
- Dutch layer: glosses, word lists, instructions, answer notes, furniture, footer/page lines all Dutch, native phrasing; no leftover French instruction strings (Complétez/Associez/Réécrivez/Lisez/Note —/Page … sur: 0 hits; "Vrai ou faux ?" ×5 is the French exercise stem, core layer). Zero CJK ideographs; added CJK in freeze diff = U+3000 separators only.
- Core layer: French articles, stems, options, model text unchanged (diff shows only explanation/furniture lines); gloss headwords all occur in body (core-verified, headwords unchanged).
- Answers: keys identical to core (p8 compare CLEAN, sets 121=121, keydiff only ex. 150 translated note); translated notes checked against stems (dates, prices, comparatives).
- Dates/weekdays: 4 Jan Monday, 6 Jan Wednesday, 10 Jan Sunday, 9 Feb Tuesday, 11/25 Apr Sundays — all match print (French and Dutch lines).
- Geometry: occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL; 8 cards viewed, no overflow/overlap/footer intrusion, images + credits present P1–P4.
- PDFs: print/web pdftotext byte-identical (48 976 B); print q80 / web q90 JPEG, text layer identical; P8 min font 11.25 pt.
- TO-FILL: 9 markers, same as core, by design; no answer depends on them.

Retained, not defects: "om 21 h" in answer notes (unambiguous bilingual time); matching-option definitions in French (core exercise layer); P7 white space is core layout.

Verdict: self-check zero findings; NOT FINAL — independent proofread still required.
