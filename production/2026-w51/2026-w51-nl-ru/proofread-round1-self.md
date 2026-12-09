# Self-proofread round 1 — 2026-w51-nl-ru (fan-out, target nl, reader ru)

- Agent: `fanout-nl-ru-dec08` (builder; self-round, NOT independent)
- Date: 2026-12-09 (UTC)
- Sources: final render (round 4, run 5 SVGs) — all 8 cards read in full; `check_ru.py` on final build; real (non-`--selftest`) occlusion audit; full gate suite.
- Verdict: **CLEAN** — no open findings. This is **not** FINAL certification; the independent round follows (dispatched separately by the coordinator).

## Page-by-page visual read (final cards)

- **P1 — Voorpagina.** Masthead VOL.8, week 14–20 december 2026; headline `BUMA HAALT 17 DECEMBER NIET!` + Russian gloss `В четверг совета не будет`; bridge 3 lines; agenda box MA 14–VR 18; `IN DEZE EDITIE` contents; `HET WOORD VAN DE WEEK «het minderheidskabinet»`; Binnenhof photo (1934) + caption; `WAT IS DE RAAD VAN STATE?`; `IN HET KORT`; BLIKSEMQUIZ Q7–10. Footer `Страница 1 из 8`. No overflow, no overlap, no truncation.
- **P2 — Leven.** Westertoren photo + caption; `DRIE DINGEN VOOR KERST`; `ZO ONTHOUD JE HET　ПОМНИ` box fits (F7); gloss box `Прим. — …` 5 lines, fits; `EN JIJ?` box + Russian translation fits; kerstmarkt row: head `KERSTVAKANTIE IN VIER WOORDEN　Четыре слова` with clear gap to the right question `Wat hoort bij de kerstvakantie?　Какие слова подходят?` (F6); 4 word boxes VAKANTIE/TREIN/LIJN/LICHT; exercises A–D Q11–28, all present. Inherited: facts-box last line `lijnnummers IC, ICD en S.` sits +7.77 px below the `WIST JE DAT?` box on plain white paper, overlaps nothing (spill_sweep SPILL, core-inherited, non-blocking).
- **P3 — Cultuur.** Light Festival boat photo + caption; `TOP 2000 IN CIJFERS` box; gloss box 4 lines; `DICKENS IN DECEMBER`; exercises Q29–46. B word list `lijst · lichtkunstwerken · tijdslot · afsheid · stembus` wholly in col 1 (F8 fixed the orphan). A bridge `Прочитай стр. 3 и выбери ответ.` 1 line. No overflow/overlap.
- **P4 — Sport.** 1912 elftal photo + caption; `SPEELRONDE 16: NOG ONBEKEND` box title extends +40.5 px into blank margin (boxtitle OBSERVE, core-inherited, non-blocking); gloss box 5 lines; exercises Q47–64; B list `speelronde · stand · hekkensluiter · blessuretijd · winterstop` wholly in col 1. No overflow/overlap.
- **P5 — Jongeren.** Island photo + caption; `JONGEREN IN CIJFERS` box; `ZO DOE JE MEE` box (4 items with Russian glosses); `EN JIJ?` box; gloss box 4 lines; exercises Q65–82; B list `dj's · line-up · streamen · reünie · doneren · overleven` 2 lines in col 1. No overflow/overlap.
- **P6 — Verdieping.** Chart `DE GRAFIEK　График` bars 41/29/18/12 with correct widths [164, 116, 72, 48]; tram photo + caption; `DE FATBIKE IN DRIE KENMERKEN` box; gloss box 4 lines (F2); exercises Q83–100. C word list `minimumleeftijd · identificatieplicht · helmplicht · leverancier` wholly at top of col 3 (F9 fixed the orphan); D section Q97–100 in col 4. No overflow/overlap.
- **P7 — Taal.** A2 Decemberwoorden + B1 zullen + infinitief + B2 als-zinnen; `PAS OP! ОСТОРОЖНО!` clinic (3 items, notes 1 line); `HET WOORD СЛОВО НЕДЕЛИ`; `BRIEVEN VAN LEZERS` with Joris example letter + disclosure `Пример, не настоящее письмо. Присылайте тексты для VOL.9!` (2 lines, F5); book photo + caption; `ZINNEN VAN DE WEEK` — all 8 Dutch quotes verbatim with Russian translations tight below each quote and `(Pagina N)` refs; `VOLGENDE WEEK` box 3 lines, clear of the quotes. Exercises Q101–112. No overflow/overlap; P7 col3 ends 1800.5, well clear of the golden-sentences zone.
- **P8 — Toets.** Sections A–H, Q113–150 all present; photo (pen/notebook) placed, ends 1253.785, above the ANTWOORDEN rule at 1264; answers section 150 entries, all key notes 1 line (F3); Q137 note `Стр. 1`, Q138 `См. статью на стр. 4`, Q139 `zaterdag`, Q140 `aannemen / verwerpen / wijzigen`, Q150 `✓ См. образец текста в части H (98 слов)`; H bridge `Свободная тема; образец — ниже.` 1 line (F4). Last content baseline y_svg 2535.64 ≤ 2560; footer gap 88.36 px; answer font min 10.125 pt = 13.50 px. Footer `Страница 8 из 8`.

## Full 150-key token-aware check (check_ru.py, final build)

- Parsed entries 150, registry 150, alignment OK.
- Gloss occurrence: 35/35, fails 0.
- P7 quotes: 8/8 Dutch verbatim on cited page and P7, Russian translations on P7, fails 0.
- P6 chart bars: [164.0, 116.0, 72.0, 48.0] as expected.
- Key-in-article: PASS 137, MISS 0, COMPUTED 2 (Q46 `1981`, Q85 `70`), ADJUDICATED 10 (evidence verified), EXEMPT [150], UNCERTAIN 0.
- Cross-page grounded: [32, 33, 45, 77].
- Registry compare (run 5 vs core-copy): PASS — page/level/type diffs empty; keydiff `[137, 138, 150]` as expected.
- **CHECKS: PASS**

## Geometry gates (final)

- freeze baseline 8/8 SVGs byte-identical; freeze diff --strict-cjk rc=0, added CJK 0.
- p8 extract 150/150; p8 compare CLEAN, keydiff [137, 138].
- occlusion audit (real, non-`--selftest`): 0 flags, selftest OK.
- boxtitle: 0 DEFECT, 1 OBSERVE (P4 inherited).
- spill_sweep: 1 SPILL (P2 inherited +7.77 px, verified on white paper), 136 OBSERVE.
- eaten-space scan: print 0 / web 0, sets identical.
- Fullwidth U+FF00–U+FFEF scan: 0 in SVGs and .text.md; U+FF1A count 0.
- `.text.md`: 34/34 section heads present; Answers 150 entries, `--validate` OK.
- Web-vs-print pdftotext: 1764 non-empty lines byte-identical; whitespace-stripped md5 identical; one blank-line difference only.

## Fixes made in this round

- F6 (P2 TEXTX), F7 (P2 boxtitle DEFECT), F8 (P3/P6 word-list orphans), F9 (P6 C-list split) — see FIX-LOG.md. All re-gated green and re-viewed on final cards.

## Open items

- None from this round. Inherited core items (P2 SPILL, P4 boxtitle OBSERVE, 5 TO-FILL → VOL.9) are documented in WEEKLY-KIT.md §7/§8 and are non-blocking.
- Independent proofread round follows (not this agent's task).
