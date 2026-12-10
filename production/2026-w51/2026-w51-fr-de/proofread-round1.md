# Proofread round 1 — 2026-w51-fr-de (builder self-check, full round)

- Edition: fr-de (French core + German explanations), VOL.8, week 14–20 December 2026.
- Product checked: build r4 (final) — print PDF `La-Lucerna-VOL8-fr-de.pdf`, slimmed web PDF, `2026-w51-fr-de.text.md` (550 entries, 150 exercises), 8 rendered cards.
- Method: full `.text.md` read cover to cover (all 8 pages, all 150 exercises + all 150 answers re-checked against stems/articles); all 8 cards viewed; weekday/date cross-check vs trend file (14 Mon – 20 Sun Dec 2026); German explanation layer checked word by word against the French text it glosses; mechanical gates re-run on the final SVGs (see KIT §4).
- Note on card versions: P1–P4, P6–P8 cards viewed are from the r3 render; the r4 rebuild changed only the P5 `bridge_match5` string (one line, P5 only) — all other pages' flow ends are byte-identical between r3 and r4 build logs, so those cards represent the final build. P5 was re-viewed from the r4 render.

## Round 1 findings (3 items, all fixed, full re-render + re-gate after each fix)

1. **P7-outils HEAD TOO WIDE (build r1)**: `BOÎTE À OUTILS　WERKZEUGKASTEN` too wide at 27 pt. Fix: `head_outils` → `WERKZEUGKASTEN` (W50 fr-de convention). Rebuilt: 0 warnings.
2. **P8 Atget image missing (build r1)**: P8 keys flow ended y=2194, so the Atget slot test (`kf.y + 10 + 300 + 80 <= 2560`) failed and the P8 photo was not placed. Fix: shortened 25 German P8 notes + the writing key (same meanings, tighter wording; e.g. `n_comp1` → `Prämie: 152,45–442,11 €`, `n_micro4d` → `Les Bleues in Katowice`, `n_chart3` → `Abstimmung: 9. Dez.`). Rebuilt r2: keys end y=2116, Atget placed at y=2126. No answer key changed — only note wording.
3. **P6 chart_note overflow (found by occlusion_audit, build r2)**: 2 flags (LINEX + TEXTX) — the German `chart_note` single line ran past the chart box into the MICRO-DRILLS heading. Fix: `chart_note` → `Die Abstimmung vom 9. Dezember und die Entscheidung vom 17. Dezember folgen.` Rebuilt r3: audit 0 flags.
4. **P5 bridge_match5 widow (found on visual card check, build r3)**: `Ordne jedes Fernsehwort seiner Definition zu.` wrapped, leaving orphan `zu.` alone at the top of column 3. Fix: `bridge_match5` → `Ordne die TV-Wörter den Definitionen zu.` (one line). Rebuilt r4: widow gone, P5 card re-viewed clean. `.text.md` re-exported; item 150 re-verified intact.

## Final full round (r4, after fix 4) — 0 issues

- French core text: spelling/accents/agreement/conjugation/punctuation checked against the core (frozen; fan-out changes nothing in the core layer). Golden sentences 8/8 verbatim with core counts (checks.py PASS). Weekdays/dates verified: 15 Tue (prime), 17 Thu (budget deadline), 18 Fri (handball semis), 19 Sat (holidays), 20 Sun (final) — all match the trend-file calendar.
- German explanation layer: every gloss/bridge/note/head checked against the French text it explains; no English or French explanations left (SVG grep: 0 `NOTE`/`Page `/`LEVEL`/French furniture; badge/footer German on all 8 pages). German spelling/grammar checked (Umlaut forms, Komparativ/Superlativ/Konjunktiv labels, date formats `14. Dezember`).
- All 150 answers re-checked: keys match stems/articles (incl. Q53 `moins vite` per core round-2 fix; Q63 A public; cloze 109–116 agreement: 114 `aimé` no agreement — COD after verb; 115 `jouent` plural). Numbering 1–150 continuous, no gaps/dups; P8 printed notes 121/150 (design value, p8.py extract). Item 150 intact in `.text.md`: `150. Offene Frage — Punkte im Schreibkasten, Modelltext gegenüber (Bewertet nach den verlangten Punkten)`.
- Cross-references: sommaire page numbers, `page N` pointers, P7 lesson page refs, VOL.9 teaser — all match the core.
- Cards viewed (8/8): no overflow, no overlap, no footer intrusion, images + credits present on all 7 photo pages (P1 Palais Bourbon, P2 Bouisset, P3 Fourvière, P4 Colombes, P5 Lumière, P7 Vaugelas, P8 Atget). P2 feature-flow whitespace below the flu paragraph is the core layout (feature ends y=1207/1540), not a defect.
- Known core-carried traits (not defects): P6-ex 5 px margin (2555/2560, core design — do not add lines); P2-ex 2540/2560 tight; TO-FILL 9 items carried verbatim from the core (fill round owns them).

## Verdict: FINAL-candidate — 0 issues in the final full round
