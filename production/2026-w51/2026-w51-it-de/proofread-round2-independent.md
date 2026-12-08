# Proofread round 2 — INDEPENDENT — 2026-w51-it-de (Italian × German, VOL.8)

- Date: 2026-12-07 ~21:15–22:30 UTC. Proofreader: fresh independent subagent (did NOT build this edition, did NOT do round 1).
- Method: verified all four claimed SHAs first; re-ran **every** gate myself from `tools/venv/bin/python` into my own scratch dir; read all 382 added / all removed freeze-diff strings; re-derived all 150 keys from my own registry dumps (safe stub/runpy method); rendered the slim print PDF and the core print PDF at full size and compared all 7 images side by side at 100% plus at A4 scale; viewed all 8 cards at full size; re-checked every headline fact against fresh web sources of my own; verified every date with `date -d` (Europe/Rome).
- Scratch logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-it-de-r2-dec07/` (`run-r2.log`, `checks-r2.log`, `freeze-baseline-r2.log`, `freeze-diff-r2.log`, `freeze-diff-r2.json`, `freeze-added.txt`, `freeze-removed.txt`, `p8-extract-r2.log/.json`, `p8-compare-r2.log/.json`, `occlusion-r2.log/.json`, `spill-r2.log`, `boxtitle-r2.log`, `d2-edition-r2.log`, `d2-core-r2.log`, `registry-core-r2.json`, `registry-edition-r2.json`, `print-r2.txt`, `web-r2.txt`, `render-slim/`, `render-core/`, `cmp-*.png`, `cmp-a4-p2-mercatino.png`).
- No commit, no push, no edition file modified except this report. `run.py` ran ONLY in the scratch copy; edition SVGs + all four files re-hashed after all work: byte-identical to the claimed SHAs.

## §0 SHA verification — all four match the claim

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-de.pdf` (print) | 335,063 | `d5d2c2578d5cf0102c083d0df88cac3baeecf453ec8e61b03c9355ea0509ef3a` |
| `Lucerna-VOL8-it-de.web.pdf` (web) | 962,529 | `0ad9631d7f546a1a3a3faa001d8bdc080b0f6238c1e4800924a0805a090452d0` |
| `2026-w51-it-de.text.md` | 51,071 | `58e5ffa916fcd06cad07c630bb2a7e0eb2bc068a9b7138e9c0b1fdf554685f63` |
| `ABSTRACT.txt` | 247 | `c1e516c237daaca96f36cf07806ed8895b796b9ced216960b69e16a576bbf6a1` |

## §1 HEADLINE A — print PDF slimming: CORRECT (not a defect)

The slim print PDF (10,981,099 B fat render → 335,063 B, 3.1%) is a correct product:

- **All 7 images present, placement byte-identical to the core.** `pdfimages -list` on the slim print PDF vs the core print PDF: same 7 images on the same pages (P1 dune, P2 mercatino, P3 mina1960, P4 stadio, P5 concerto, P7 manzoni, P8 lettera; P6 has no photo in either), and PyMuPDF image bboxes match to the point on all 7 (e.g. P1 (66,1341,721,1710)pt in both). Embedded sizes match the render log's downscale targets exactly (554×312, 268×205, 165×251, 268×148, 315×210, 165×218, 269×327; all JPEG q80). No image missing, none moved, none swapped.
- **Text layer complete and byte-identical to the web PDF.** `pdftotext` plain 47,838 B and `-layout` 105,397 B, `cmp` clean in both modes. Both PDFs 8 pages, 1462.5×2025 pt.
- **Image quality at 100% (96 DPI renders, 1950×2700, slim vs core side by side):** 6 of 7 images visually indistinguishable from the core (dune mean|diff| 0.91, concerto 2.88, manzoni 2.54, lettera 2.28, mina 5.67, stadio 6.71 on a 0–255 scale); captions and all surrounding vector text razor-sharp in both. **No JPEG blockiness anywhere, no missing detail.**
- **The one visible difference: P2 mercatino is softer than the core at design scale** (mean|diff| 10.80 — the most aggressive downscale, 1200×919 → 268×205 source displayed across 422 design px; fine architectural detail — windows, statue, crowd — is blurrier). This is the inherent, expected result of the approved A4×150 downscale, not a build error: at A4 print size (61 DPI renders, the actual print size) the same crop is only marginally softer (mean|diff| 6.07), reads as the same watercolour, with no blockiness. That matches the user's approved standard for this slimming (A4 × 150 PPI q80, "A4 下肉眼无差别"). Recorded here as an observation, not a defect: at the intended print size the difference is marginal, and the print PDF is a print product.
- Assets behind the slimming are the core's own files: all 9 files under `assets/` md5-identical to the core (7 images + CREDITS.md + moth SVG).

## §2 HEADLINE B — the 21:09 SVG rewrite: VERIFIED, no change

Re-ran `run.py` in my scratch copy only: rc=0, TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE, and **all 8 regenerated SVGs are sha256-identical to the shipped edition SVGs** (diff of the hash lists clean). The build is deterministic; the ~21:09 re-execution of `run.py` in the edition dir rewrote byte-identical SVGs, exactly as the builder claimed. No artifact changed, no gate result affected. (I never imported edition content modules and never ran `run.py` in the edition dir myself — stub/runpy dump method in scratch copies only.)

## §3 Build reproduction — run.py

- TOTAL 150 — A2 46 / B1 71 / B2 33; by page 10/18/18/18/18/18/12/38; by type Vervollständige den Satz 62 / Mehrfachauswahl 61 / Wörter zuordnen 12 / Sätze bilden 7 / Richtig oder falsch 3 / Finde den Fehler 4 / Schreiben 1. Model text 87 words.
- **0 FLOW OVERFLOW / 0 HEAD TOO WIDE** (grep 0 in `run-r2.log`). Flow ends all inside bottoms: P1-quiz 2521/2540, P5-ex 2547/2580, P8-keys 2516/2552.

## §4 checks.py — PASS

Re-ran the builder's `checks.py` (read-only, against the shipped SVGs): all 9 golden phrases at expected counts (incl. "il calendario è stretto" ×2 — see §9), top strip ×1, footer "ITALIENISCHE WOCHENZEITUNG" ×8, TO-FILL 8, forbidden strings 0 ("2026-w51", "W51", "cover", "TODO", "VOL.7", "SOP", "KIT"), "Seite N von 8" ×1 each, CJK-non-U+3000 0. **CHECKS PASS.**

## §5 Freeze — baseline 8/8, diff adjudicated string by string

- `freeze.py baseline` (core): **8/8 SVGs byte-identical**, core integrity confirmed (shipped core SVGs unchanged by the run).
- `freeze.py diff` vs core: P1 +28/−12, P2 +40/−28, P3 +38/−27, P4 +34/−22, P5 +35/−24, P6 +34/−23, P7 +55/−39, P8 +163/−155. Added CJK total 45, **all U+3000** (layout separator in German-appended strings). Added Latin total 382.
- Adjudication (I read every added and every removed string in `freeze-added.txt` / `freeze-removed.txt`, all 616 lines): **every added string is German explanation-layer text** (heads, bridges, glosses, exercise instructions, P8 notes, furniture, page/footer lines) or an Italian word cited inside a German note; **every removed string is the corresponding Italian explanation-layer string**. No article text, key, body, caption, or model text changed. The model-text fragments differ only by line-wrap points ("Mustertext: Mercoledì 16 dicembre vado al cinema con / mio fratello…" vs core "Testo modello: Mercoledì 16 dicembre vado al cinema / con mio fratello…") — the words are identical; the wrap moved because the label changed width. Model text independently counted from text.md: **87 words**.

## §6 P8 keys — all 150 re-derived (three-way check)

- `p8.py extract --total 150`: **150/150** noted (set 1..150 exactly).
- `p8.py compare` vs core: **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**.
- Registry diff (my own stub dumps, `registry-core-r2.json` vs `registry-edition-r2.json`): 150/150; **n/page/level/key identical except the single intended Q150 key translation** ("(tema aperto, testo modello sotto)" → "(offene Aufgabe, Mustertext unten)", same as the W50 it-de precedent); type labels all the intended German translations with identical counts (62/61/12/7/3/4/1); **identical notes: 29/150, exactly the intended Italian exceptions** (conjugation meta-notes, "Soggetto + verbo" formula labels, arithmetic "36 − 33 = 3", "33 + 33 = 66").
- Registry vs printed P8 keys: **149/149 match**; Q150 prints "✓" in both core and edition (registry key is the German open-task label, printed line is the check mark — the core's own convention).
- "Einsetzen" short exercise label: counts per file 10/19/18/9/0, identical to W50 it-de — the established pattern.

## §7 P8 last baseline — TRUE baseline measured (corrects the KIT figure)

The KIT §2 figure 2551.02px is the **line-bbox bottom** (y1 = 1913.27pt), which overstates the baseline by descender depth. Measured properly two independent ways, which agree exactly:

- PDF span origin (baseline y) on the shipped print PDF: deepest key line is **112 at y = 1910.68pt = 2547.58px**.
- SVG `<text y>` on the shipped P8 SVG: deepest key line is **112 at y = 2547.58px**.

**True last key baseline: 2547.58px — inside the 2560 guide with 12.4px margin.** (Core true baseline is 2536.40px; the edition sits 11.2px deeper because the German notes are longer.) P8 spans 375, min font 9.75pt (= core minimum, ≥9.75 required), max 34.50pt; max text y 2628.51px is the footer text, expected. This is a measurement correction to the KIT number, not a defect: both figures are inside the guide.

## §8 Geometry gates

- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean controls silent), **0 flags** (edition), 0 flags (core), **0 NEW vs core**.
- `spill_sweep.py`: 29 boxes, 71 candidates, **0 SPILL, 71 OBSERVE** — all ABOVE/BELOW/SIDE neighbours, benign (largest magnitudes are near-edge candidates inside their boxes; the visual check in §12 confirms no actual overflow on any page).
- `boxtitle_check.py`: 24 titles, 211 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.

## §9 D2 — all 8 sub-1pt pairs verified against the core, byte-identical

Re-ran `d2_scan_v2.py` on the edition print PDF and on the core print PDF:

- Space chars examined 6384 (core 6403), **min inter-ink gap across a space: 2.15pt in both**.
- DIFFERENT-FONT gap<1pt: **8 in the edition, byte-identical to the core's 8** — same pages, same gaps, same contexts, all "→" arrow glyphs (CJK fallback font) abutting Newsreader ink in unchanged Italian content: P1 "A2→B1" ×2, "A2→B2" ×2; P3 "ampione→___" 0.84, "resenze→" −0.18; P8 "rcoledì→___" 0.78, "ale / ?→___" −0.03. Inherited from the core, not fan-out defects; the true-ink occlusion audit is clean. The arrows render correctly on the cards (P3 band "A2 → B1", P7 "se + congiuntivo imperfetto → condizionale presente", P8 keys 109/110).
- DIFFERENT-FONT gap 1–2pt (marginal): 6 in the edition vs 4 in the core. The 2 new ones are German-text arrows ("junktiv→Kondit" ×2, 1.02/1.12pt, from "se + Konjunktiv → Konditional" in P8 keys) plus the P7 "erfetto→" (2.0) and the P8 legend "· ✓ =" (1.48pt) — all positive gaps, same phenomenon, visually verified on the cards. The core's 2 "iuntivo→condiz" marginals became the German "junktiv→Kondit" ones. Not defects.
- SAME-FONT gap<1pt: 29016 (core 27869) — kerning/quotes, e.g. UnifrakturMaguntia "La Lucerna", Newsreader "IL GIORNALE…" — adjudicated as kerning, same as the core.

## §10 PDFs and text export

- Both PDFs 8 pages, 1462.5×2025 pt. `pdftotext` print vs web **byte-identical** in plain mode (47,838 B) and `-layout` mode (105,397 B).
- U+3000 does not survive into either PDF text layer (0 in both) — CairoSVG renders the 45 SVG separators as wide spaces; identical in print and web, visually correct on the cards (the gap between the Italian and German halves of band titles/heads/footers).
- text.md: Answers section lines 1071–1371, **150 entries, 1–150 sequential, no gaps, no dupes**. Token-level diff vs the print PDF text is fully explained by the export format (md-only: "EXERCISE" markers ×138, full type labels, header lines; pdf-only: short labels "Einsetzen" ×56, footer/page-line words ×8, "SEITE" ×8, "Korrigiere" ×4, exercise numbers appearing in both body and keys). **No article sentence is present in one and missing from the other.**
- ABSTRACT.txt: German, **single line**, practice framing ("150 Übungen zu den Themen dieser Woche mit Lösungen"), no ASCII double quotes, real topics of the issue (Dunesday, teures Weihnachten, Sanremo 2027, Serie A, Alex Fontanas X-Factor-Sieg, Haushaltsgesetz), VOL.8, A2–B2, 150 Übungen. OK.
- No forbidden strings in the PDF text ("2026-w51"/"W51"/"SOP"/"KIT"/"TODO": 0). The text.md export preamble (line 3, "Edition `2026-w51-it-de` — …") is the standard fan-out export header, identical in format to it-en; the reader-facing SVG pages carry no codes.

## §11 Dates — all verified with `date -d` (Europe/Rome)

2026-12-14 Monday, 15 Tuesday, 16 Wednesday, 17 Thursday, 18 Friday, 19 Saturday, 20 Sunday; 2026-12-11 Friday, 12-13 Sunday, 12-03 Thursday, 12-06 Sunday, 12-07 Monday, 12-05 Saturday, 12-12 Saturday, 12-04 Friday; 2027-02-16 Tuesday → 2027-02-20 Saturday; 2027-01-06 Wednesday, 2027-01-07 Thursday; 2026-12-25 Friday; 2026-12-21 Monday; 2026-12-24 Thursday; 2026-10-15 Thursday; 2026-10-28 Wednesday; 2026-12-10 Thursday; 2026-12-09 Wednesday; 2026-09-05 Saturday. Every weekday cited in the edition matches; Q137 ("Der 16. Dezember 2026 ist Mittwoch, nicht Dienstag") and Q139 ("Der Streik ist Freitag, 18. Dezember, nicht am 19.") are correct as written (the wrong options they correct are the planted errors).

## §12 Facts — re-checked against fresh sources (2026-12-07)

- **Serie A MD14** (italiansoccerseriea.com, tuttoatalanta.com, ilmionapoli.it, tuttomercatoweb.com): all 8 results exact — Bologna–Roma 1-0, Monza–Como 2-0, Frosinone–Inter 4-4, Napoli–Lecce 0-1, Genoa–Torino 2-2, Lazio–Atalanta 2-2 (Kessié pen 20', Krstović 27', Floriani Mussolini 35', Zaccagni 46'), Juventus–Udinese 4-0, Milan–Parma 1-0. Standings: Lazio 36 (14 games, 11W 3D 0L, 32–12), Roma/Inter/Milan 33, Como 29, Frosinone/Juventus 24, Bologna 22, Napoli/Atalanta 19. Roma's 13-match unbeaten run ended; Lazio the only unbeaten team. MD15 fixtures confirmed: Udinese–Frosinone Fri 11 Dec 20:45, Lazio–Roma Sun 13 Dec 12:30, Inter–Torino 15:00, Parma–Fiorentina 18:00, Napoli–Milan 20:45, Atalanta–Genoa Mon 14 Dec 18:30, Juventus–Monza 20:45. MD16: Roma–Juventus Sat 19 Dec 20:45, Lecce–Inter Fri 18 Dec 20:45, Atalanta–Napoli Sun 20 Dec 20:45. All match the edition, including the P4 schedule table and the P7 note "11 Siege und 3 Unentschieden" (11×3+3 = 36).
- **Dune / Avengers**: US Dec 18, 2026; Italy Dec 16; Germany Dec 17; international rollout from Dec 16; the "Dunesday" same-day clash is real (Villeneuve considered moving; Disney moved Avengers from May 1). Edition correct.
- **Sanremo 2027** (Rai Pubblicità, allmusicitalia.it): Feb 16–20, 2027, Teatro Ariston, 77th edition, Stefano De Martino conductor + artistic director, 24 artists (23 Big + Giovani winner), Big announced Fri Dec 11, 2026 at Sarà Sanremo (21:30, Rai 1), six Giovani finalists Florinda, Petit, Santamarea, Lens, Nausica e l'Inganno, Primogenito. Edition correct, including the six names.
- **X Factor** (ecampania.it, sisal.it, metrotoday.it): Alex Fontana won the final Thu Dec 3, 2026, Unipol Forum Assago, 20th edition, team Jake La Furia, inedito "Vivian", 27 years old, from Secondigliano, "dieci anni di prove", runner-up Mad-Dog, then Patrizia Napolano, then Giacomo Calò, >7,500 spectators, Warner Music contract. Edition correct.
- **Ballando con le Stelle** (fattitaliani.it, kisskiss.it, mistermovie.it): Anna Safroncik + Leonardo Lini won the first semifinal Sat Dec 5, 2026, 107 points (47 judges + 60 tesoretto — all three tesoretti to one couple for the first time ever), 100-point bonus, 604 points overall, leading; second semifinal Sat Dec 12, final Sat Dec 19. Edition correct.
- **Moretti box office** (Cinecittà News, ANSA via Corriere delle Alpi, CineGuru): "Succederà questa notte" debuted with 144,028 presenze / €1,061,425, weekend Dec 3–6, first by attendance under Cinetel's new criterion (from Dec 1, ranking by spectators, not revenue); "La notte delle fragole" 142,325 presenze / €1,062,022 (first by revenue). Edition correct, including the "Dal 1º dicembre Cinetel classifica i film per presenze" note.
- **Manovra 2027** (businessonline.it, alphabetcity.it, informazione.news, focuseurope.it): 6,558 amendments filed (deadline Nov 17, 18:00), ~700 segnalati, commission votes from Thu Dec 3, Fri Dec 4, resuming Wed Dec 9, government/rapporteur amendments due Dec 10, closure by Dec 16, Chamber floor Fri Dec 18, final approval by Dec 30–31 (else esercizio provvisorio), ~€26bn, Irpef 33% to €55,000, forfettario €100,000, health fund €146.3bn, deficit 3.4% of GDP 2027, Council of Ministers approval Oct 28. Edition correct; the commission-vote outcome is TO-FILL (5) because voting is in progress. The DPB-Oct-15 date is the EU deadline and is not contradicted by any source checked.
- **Christmas spending** (facile.it official release, Borsa Italiana/Radiocor): €17.8bn total (+8.4%), gifts €9.2bn / €216 per person (+6%), dinners €74 per person (+17%), panettone €5.49–13.99/kg, potatoes +10.4%, beef +5.7%, fish +3.3%, citrus +2.4%. Edition correct to the digit.
- **Antonelli F1** (formula1.com, f1grandprix.motorionline.com): 3rd at Abu Dhabi Sun Dec 6, 2026 (Verstappen won, Piastri 2nd), world champion — title secured at the Mexican GP, youngest champion, 10 wins / 18 podiums in 2026. The edition's "ha chiuso la stagione di Formula 1 con il terzo posto ad Abu Dhabi: è campione del mondo" is correct.
- **Özpetek film** (Vision Distribution / Cinecittà News): "Nella gioia e nel dolore" in cinemas Thu Dec 17, 2026, Vision Distribution, diva Adriana Parigi, cast Vanessa Scalera / Sabrina Ferilli / Luca Argentero. Edition correct.
- **Meloni / energy** (ANSA via Corriere delle Alpi, Il Messaggero): Sat Dec 5 at Atreju, announced a new ~€2.5bn intervention on electricity bills, ready "nelle prossime settimane". Edition correct.

## §13 TO-FILL — 8 markers, 5 items, all boxed and unfilled

Per-SVG count: P3:3, P4:4, P6:1 (total 8); text.md: 8. Items: (1) Sanremo 2027 23 Big + Giovani winner (P3); (2) Serie A MD14 Mon 7 Dec games (P4); (3) Champions League MD6 8–9 Dec (P4); (4) Serie A MD15 results 11–14 Dec (P4); (5) manovra commission votes 16 Dec (P6). Same as the core. None filled; no results invented.

## §14 "il calendario è stretto" ×2 — verified by location

Edition: ×2 — P6 article ("Poi il calendario è stretto: votazioni previste anche sabato 12…") and the P7 FRASI quote ("«il calendario è stretto»"). Core: ×3 — the same two plus the P7 FRASI explanation ("Pochi giorni, tanti voti: il calendario è stretto. (Pagina 6)"), which is legitimately German in the fan-out: "Wenige Tage, viele Abstimmungen: Der Kalender ist eng. (Pagina 6)" (visible on the P7 card). Claim confirmed; not a defect.

## §15 German layer — full re-read, no errors found

Read every added German string (freeze diff) in context and on the cards: heads, bridges, glosses, exercise instructions, P8 notes and legend, model-text label ("Mustertext:"), RISPOSTE lines. Correct German, consistent du-form address ("Lies", "Finde", "Schreib"), correct umlauts and ß, no typos found. Arithmetic consistent: 23 Big + Giovani winner = 24 Campioni (Q30/Q31); Lazio 11 wins + 3 draws = 36 (P7 FRASI); 36 − 33 = 3, 33 + 33 = 66 (Q85/Q86). Grammar notes correct: futuro semplice for programmes and certainties; congiuntivo after "è bello che / spero che / penso che"; "se + congiuntivo imperfetto → condizionale presente; nach «se» steht nie der Konditional" (P7 Hinweis, Q109–Q112). P6 Hinweis correctly frames the manovra votes as undecided at press time. P7 LETTERE DEI LETTORI correctly discloses the editorial-example status in German ("Beispiel der Redaktion: Es ist kein echter Brief rechtzeitig angekommen…").

## §16 Visual — all 8 cards inspected at full size

P1–P8 all clean: no overlaps, orphans, or cut text; images and captions correct; footers "Seite N von 8" present; no footer intrusion.

- P1: masthead, band, headline, sidebar boxes, quiz strip clean; dune image + caption; "LA SETTIMANA GIORNO PER GIORNO / Woche Cosa succede, giorno per giorno" quirk as in the KIT.
- P2: LA TREGUA head bare Italian — no collision with the right-aligned date ("Dal 17–18 dicembre al 7 gennaio"); mercatino image + caption; "E TU? / UND DU?" box; exercises clean.
- P3: TO-FILL ×3 visible and boxed ("I 23 BIG (TO-FILL)"); Mina photo + caption; "A2 → B1" arrow renders fine.
- P4: TO-FILL ×4 visible; schedule table complete; classifica box; stadio image + caption.
- P5: X Factor article, Ballando semifinal, concerto photo + caption; "IL PIANO DELLA SETTIMANA", "I GIOVANI IN NUMERI".
- P6: manovra article, "LA STRADA DELLA MANOVRA" timeline, bar chart (Lazio 36, Roma/Inter/Milan 33, Como 29, Frosinone/Juventus 24), "I NUMERI DELLA MANOVRA", TO-FILL ×1; "PROPOSTA ≠ LEGGE" renders.
- P7: grammar columns, ERRORI TIPICI with German corrections, LA PAROLA, LETTERE DEI LETTORI, Manzoni portrait + caption, FRASI DELLA SETTIMANA with German explanations, LA PROSSIMA SETTIMANA (VOL.9) box ("Natale venerdì 25 dicembre" — Dec 25 is a Friday, verified).
- P8: test sections A–H, model text (Kasten H), Vermeer letter image + caption, RISPOSTE keys 1–150 complete in four columns, footer clear. Q150 line "150. ✓ Mustertext in Kasten H (87 Wörter)" sits well above the footer rule. Q80's note wraps to two lines ("…am Donnerstag, 3. / Dezember") with no collision — see observation 2 below. Q112 is the deepest key line at SVG y=2547.58px (see §7).

## §17 No international politics; no internal labels

- Politics grep over text.md (`ucrain|russia|guerra|putin|trump|gaza|israel|nato|geopolit`): only two hits, both false positives — the substring "nato" inside "confezionato" (panettone) and "campionato" (Serie A). The manovra is Italian domestic politics (target-country domestic, allowed). No international politics anywhere in the edition.
- Reader-facing pages (all 8 SVGs + both PDF text layers): 0 internal labels/codes/week numbers (checks.py + PDF-text grep).

## Observations (not defects)

1. **KIT §2 P8 baseline figure uses the bbox-bottom method.** The KIT quotes 2551.02px ("max key-line y1 = 1913.27pt"); the true baseline is 2547.58px (§7). Both are inside the 2560 guide; the KIT number should be corrected to 2547.58px in a future KIT touch-up, but it changes no verdict.
2. **Q80's P8 note wraps to 2 rendered lines** ("80. Vero — Alex Fontana gewann X Factor am Donnerstag, 3. / Dezember"). FIX-LOG's "fits on 1 line" check was for the note text alone at 13pt in 422.5px; the rendered line carries the "80. Vero — " prefix, so it wraps. The flow absorbs it (P8-keys ends y=2516 vs bottom 2552) and the card shows no collision. Not a defect.
3. **P2 mercatino is visibly softer than the core at 1950px design scale** (§1) — inherent to the approved A4×150 downscale; marginal at the intended A4 print size, no blockiness. Not a defect.

## Issues found

None.

**Verdict: FINAL — 0 issues.**
