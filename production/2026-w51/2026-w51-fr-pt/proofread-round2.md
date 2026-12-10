**Verdict: FINAL — 0 issues.**

# Proofread round 2 — 2026-w51-fr-pt (independent, fresh full round)

Round-2 proofreader (different person from the builder). Fresh full round from scratch per SOP §8 and the house rule in `weekly-git/AGENTS.md` (one full independent proofreading round with zero findings + geometry-overlap audit with zero flags). Build r1. Nothing in the edition dir was changed except this file; no commit/push/index.json change.

Note: a previous round-2 attempt ended early after producing only gate scratch files (freeze-diff.json, p8-compare.json, print.txt, web.txt, 2026-12-10 08:35–08:37 UTC) and wrote no report. I consulted those files but re-ran every gate myself and did my own full read; all results below are my own re-execution.

## 1. SHAs re-verified (recomputed by me, all match the brief)

| File | SHA-256 | Bytes |
|---|---|---|
| `2026-w51-fr-pt.text.md` | `344b5376484c43065ebf95d957c6690814dcd5270cf8c9c3cc1a4db2622d08a0` | 51,885 |
| `La-Lucerna-VOL8-fr-pt.pdf` (print) | `4b36a9234096de65b4525420f935351d7405329c9efc2f2d650c70c5ed8a9ada` | 14,718,231 |
| `La-Lucerna-VOL8-fr-pt-web.pdf` (slim) | `395fced3a2d201e0e13bb807dbfe6d6049490d0476e903af23c5b2ac535f6028` | 383,962 |
| `ABSTRACT.txt` | `f44b4fd0a67eaffb370e6b0cbc4a0cf9350f5a943dd6b0e6abfc117f68ace59d` | 332 |

## 2. Three gates re-run independently — all green

- **`tools/p8.py compare`** (core `p8-exercices.svg` vs edition `p8-exercices.svg`, total 150): **CLEAN** — 121/121 noted both sides, `missing=[]`, `extra_count=0`, `keydiff=[150]` (only the translated writing label, by design).
- **`tools/freeze.py diff`** (core-svg vs edition-svg): TOTAL added CJK characters **22, all U+3000** (fullwidth-space separators in bilingual headings); TOTAL added Latin strings **479** (the Portuguese explanation layer) — exactly the builder's totals.
- **`tools/occlusion_audit.py`**: selftest OK (planted classes BOXTITLE/COVER/EDGE/FOOTER/LINEX/TEXTX all fired, clean controls silent); real audit **0 flags**.
- **`tools/checks.py`** (edition's own, with the word-boundary fix): **PASS** — PAGELINE 1 each for pages 2–8, no forbidden strings. I confirmed the fix is genuine: the donor's naive substring check would false-positive on Portuguese `TODOS` (contains `TODO`); the edition's `checks.py:40–42` uses word-boundary matching. The single `TODO` grep hit in `.text.md` is line 201 `TODOS OS DIAS` (legitimate Portuguese word), not a leftover marker.
- **Three-way key check** (builder's, re-verified against my own p8/freeze runs): registry vs core 149/150 (#150 translated label only); printed P8 keys 150/150 parsed, 149/150 exact; key-in-article 28 checked, 0 missing; ex. 71 key `Dune` unchanged.
- **Print vs web text layers**: `pdftotext` byte-identical, **52,148 B** each. Web PDF: 7 images, **7/7 jpeg, 0 Flate** (`pdfimages -list`); 8 pages, 1462.5 × 2025 pts both PDFs. **P8 minimum font: 15.0 SVG units = 11.25 pt** (measured from the P8 SVG font sizes).

## 3. Full text read (1,103 lines, end to end)

- **Core integrity**: both `.text.md` files are 1,103 lines; `diff` shows **193 removed + 193 added lines — all 1:1 substitutions**, every one an explanation-layer or furniture line (Portuguese glosses, headings, instructions, notes). All French article-body lines are verbatim vs core-fr; no French article sentence, number, or punctuation was changed.
- **Portuguese layer read in full**: glosses are faithful and complete; every glossed word appears in the article it annotates; no fact outside the core is introduced. `prémio de humor político` is a faithful translation of the core's `prix de l'humour politique` (fr-en "political humour prize", fr-nl "prijs voor politieke humor").
- **Answers 1–150 re-checked against stems and articles** — all consistent. Numbering 1–150 continuous; A2 51 / B1 76 / B2 23. Spot-checks: Q11–14 weekdays (mardi/jeudi/vendredi/samedi, all match `date -d`); Q20 (B — a préavis is not a strike); Q27/Q29 (Faux — fête starts 5 Dec, montée aux flambeaux is 8 Dec); Q44/45/57/58 (0-2, 4-3); Q63 (A — eliminated by the public's vote under the new two-saves rule); Q64 (B — 9 pupils left); Q66 (C — vendredi 11 décembre); Q93 (ont adopté, 194–119); Q109 (mardi 15 décembre); Q112 (goûté); Q114 (aimé — avoir + past participle, no agreement); Q119 (C — jeudi 26 novembre); Q122 (jouent — plural agreement drill); Q125–129 (reading passage; Q129 "regardent la finale" is the intended inference, same class as fr-ko Q129, cleared); Q130–139 (reformulations all correct); Q140–149 (matching + dialogue all correct); Q150 open writing question, translated label only (keydiff=[150]).
- **Model essay « Mon Noël »: 91 words** (within 80–100).
- **ABSTRACT.txt**: one line of Portuguese, 332 B, real themes of this issue (budget deadline 17 Dec, Fête des Lumières, Ligue 1, handball final, Miss France 2027), 150 exercises, A2–B2, 14–20 Dec 2026. No ASCII double quotes.

## 4. All 8 cards viewed at full resolution

No overflow, overlap, truncation, missing image, or garbled text on any page. Footers `Página 1–8 de 8` throughout. Masthead, badge (`TEXTOS EM FRANCÊS　EXPLICAÇÕES EM PORTUGUÊS`), footer (`SEMANÁRIO FRANCÊS VOL.8`) all correct.

- **P5 `cine_note`**: written date-last from the first draft; the Portuguese note reads `« Avengers : Doomsday » e « Dune : troisième partie », a partir de quarta-feira, 16 de dezembro, no cinema.` — **no orphaned `».`** (the fr-ko defect class, preempted). Confirmed visually on the P5 card.
- **P8**: answers block fits; item 150 intact (`150. Pergunta aberta — os pontos estão no quadro de escrita; o modelo está no quadro ao lado`); model essay present; no truncation.
- **P7**: `BOÎTE À OUTILS` French-only heading (deliberate width fix, 443.4 px vs 422.5 px column — same as fr-nl); body in Portuguese. Readers'-letters column carries the editor's example + disclosure (F-MAIL rule, same as fr-ja/fr-ko).
- **P3**: `DATES À RETENIR` order (5, 7, 8, 16, 12) is **core-frozen** — byte-identical in core-fr `.text.md`. Not an edition defect.
- **P6**: `LE CALENDRIER` carries the post-freeze fill note (`A votação do Senado de 9 de dezembro e a decisão de 17 de dezembro serão preenchidas.`) — the standing formulation, same as fr-nl/fr-ko; Dec 9 Senate vote result and Dec 17 decision are schedule/deadline items, results pending.

## 5. Dates and weekdays — all verified with `date -d` (Europe/Paris)

Dec 5 Sat (Téléthon counter night Sat 5–Sun 6), Dec 7 Mon (vitraux), Dec 8 Tue (montée aux flambeaux), Dec 9 Wed (Senate vote), Dec 11 Fri (Star Academy prime), Dec 12 Sat (Miss France, Groland), Dec 14 Mon, Dec 15 Tue (prime de Noël), Dec 16 Wed (cinema + PSG Doha), Dec 17 Thu (budget deadline), Dec 18 Fri (handball semis), Dec 19 Sat (vacances + Milizac), Dec 20 Sun (handball final), Dec 25 Fri ("le 25 décembre tombe un vendredi"), Nov 26 Thu (CMP failure), Nov 29 Sun (Senate revenue vote 194–119), Dec 2 Wed (Conseil des ministres), Jan 4 2027 Mon (school return), Jan 15 2027 Fri (grand oral report), Apr 18 2027 Sun (presidential first round), Mar 6 2027 Sat (Star Academy tour start, Douai). All match the edition.

## 6. Facts verified externally in this round

- **Prime de Noël 2026**: paid from **Tuesday 15 December 2026**, amounts **152,45 €** (single person, no children) to **442,11 €** (couple, 4 children) — exactly the edition's "de 152,45 à 442,11 euros selon les situations" (multiple sources: selectra.info, jechange.fr, dualfinances.fr, dimensionsfrance.com; grid per service-public.gouv.fr/MSA, Nov 2026). Note: the 2026 decree had not yet been published when those articles were written — the amounts are the announced official grid, unchanged since 2009; the edition reports the announced amounts, which is correct.
- **Carried from prior rounds on the same core** (verified in fr-ja round 3, fr-ko rounds 2–3, fr-nl round 2): Téléthon 83,819,032 €, 40e édition, Patrick Fiori, counter stopped night of Sat 5–Sun 6 Dec at 1h47 after 30h live, donations open until Fri 11 Dec via 3637; Cofidis 62% / 581 € (1,009 people, Oct 6–8, 2026); Ligue 1 J13 all 9 scores, 21 goals, PSG 32 pts; Miss France 2027 (Sat 12 Dec 21h10, Arena Futuroscope, 31 candidates, Foucault 32e année, Mandy Goudal 38 ans, Marie Villez 16,5/20); Star Academy 5 Dec prime (Brieuc out, Félix & Kylian saved, songs confirmed), tour from Mar 6, 2027 Douai, Noémie + Isabella qualified Dec 5, next prime Fri Dec 11 21h10; Senate revenue vote Nov 29, 194–119; Minute News Dec 7 average Le Pen 32.5 / Mélenchon 17.9 / Lisnard 13.1, first round Apr 18, 2027; Intercontinental Cup final Wed 16 Dec 17h00 Paris, Stade Ahmad-ben-Ali; handball France–Pologne 30-17; Coupe de France R32 PSG at Milizac Sat 19 Dec 21h; flu bulletin Dec 2 (IdF + Hauts-de-France epidemic, A(H1N1)pdm09); school holidays Dec 19–Jan 4 all zones; airport strike notice Dec 17–20 (CGT+FO, ADP); Grand Oral postponement (7 Dec → 15 Jan 2027); Notre-Dame vitraux (7 Dec, Claire Tabouret); Groland last show 12 Dec; Météo-France 15.0 °C warmest year.

## 7. Non-blocking observations (all core-original, carried — not edition defects)

- Ifop sample size: paper says 1,694 inscrits (core-identical, corroborated by one source); one secondary source says 1,820.
- ONF "ce climat deviendra « normal » en 2055": Météo-France frames 15 °C as a hot year at the 2050 horizon and ordinary only at 2100 (+4 °C); the "2055" precision is core-original, not precisely re-verified. Directionally consistent, not a clear error.
- P3 old vitraux "à la Cité de l'architecture" (Pierrefonds confirmed; Cité not independently confirmed) — core-original.
- P2 flu "environ un tiers" (direction confirmed; exact figure not precisely re-verified) — core-original.
- 2025 Fête des Lumières "plus de deux millions" attendance: consistent, not precisely re-verified — core-original.
- P6 `LES PHRASES DES JOURNAUX`: first gloss ends with a period, the other two don't — core-original punctuation, faithfully translated.
- P8 section headers A/B/E (`TEXTE À TROUS`, `CHOIX MULTIPLE`, `REFORMULATION`) are hardcoded French in `content8.py` — the same in every edition including fr-en; the reader-language words appear beside them where `expl.py` supplies them.
- Print PDF embeds Noto CJK SC faces only because the 22 U+3000 fullwidth-space separators need them; no CJK text in the edition (Latin reader, no font issue).
- Post-freeze fill items (NOT edition defects): J14 results, Miss France winner, Dec 9 Senate vote result + Dec 17 decision, handball semi-finals/final, PSG Doha final, Coupe de France R32 results, Fête des Lumières 2026 attendance. All postdate the Dec 9–10 freeze, are word-identical in core-fr, and carry the core's own fill disclosure. They are open items for the coordinator's fill round — a fill would be a correction commit, not a re-proofread trigger for the rest.

## 8. Unresolved items

None. 0 issues, no fix round needed. The edition is ready to publish.
