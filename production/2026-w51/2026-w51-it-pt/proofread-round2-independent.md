# Proofread — Round 2 (independent, from scratch) — 2026-w51-it-pt

Scope: full SOP §8 independent proofread of final build 2. Nothing taken from
the builder or round 1 on trust: all SHAs re-measured, all gates re-run by me
in my own scratch dir
`hidden_files/w51/scratch-proof-it-pt-r2-dec08` (logs `r2-*`), all 150 keys
read against stems, all 8 cards viewed, facts re-checked against sources
fetched 2026-12-08.

## Verified SHAs (measured from disk, match KIT exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-pt.pdf` (print, slim) | 337,039 | `1d2c3c7bd1cd4d36ec6c6d370c128dcd40cb083f9e2d36f961397ffbb11367c0` |
| `Lucerna-VOL8-it-pt.web.pdf` (web) | 964,523 | `40bed3ca4a2f79da7c40c8b97ef2e2133d7f52229885c250f0bc490c0eb76841` |
| `2026-w51-it-pt.text.md` | 50,396 | `ef3f8eeb806d03d3e4ab0dfe9d57c39330f3cac45a3c9ce28d48c83ab9911ca3` |
| `ABSTRACT.txt` | 267 | `5deb8bb71ee693106b00c183a0af93002b4beabc339abf3aad67f69fda1a5264` |

Fat print PDF in builder scratch: 10,983,075 B (matches KIT claim).
All 8 SVG hashes match KIT §5 first-16 exactly (re-measured, full sha256).
All 8 card PNG hashes match KIT §5 first-8 exactly (p1 `8d83c12c…`,
p2 `5f72fc1a…`, p3 `de26c997…`, p4 `ecffc93a…`, p5 `b200fff2…`,
p6 `cc00326f…`, p7 `e5d8a111…`, p8 `44b92d29…`).

## Gates re-run by me (all PASS, identical to builder's numbers)

- `run.py` (scratch copy): TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE;
  by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38};
  by level A2 46 / B1 71 / B2 33; by type Completa a frase 62,
  Escolha múltipla 61, Associa as palavras 12, Forma frases 7,
  Verdadeiro ou falso 3, Encontra o erro 4, Escrita 1; model words 87.
  Re-run SVGs byte-identical to shipped SVGs 8/8 (sha256 compared per file).
- `head_check.py` on my run log: PASS, 0 defects.
- Freeze baseline (`freeze.py baseline`, core-it): 8/8 OK, core SVGs unchanged.
- Freeze diff (`freeze.py diff`): rc=0; added CJK 35 (all U+3000 furniture
  separators), added Latin 347. Adjudicated by reading every added/removed
  string (`r2-freeze-adjudication.txt`, 297 added / 270 removed lines):
  all added strings are Portuguese explanations/furniture, all removed
  strings are the Italian explanation counterparts; no target-language
  string added or removed on any page.
- Registry three-way check (builder's `reg-core.json` vs `reg-ed.json`):
  n/page/level/key identical for all 150 except ex. 150's parenthetical
  (translated, never printed as a key); type labels differ only by the
  rename map (Completa→Completa a frase, Scegli→Escolha múltipla,
  Abbina→Associa as palavras, Riordina→Forma frases,
  Trova l'errore→Encontra o erro, Vero o falso→Verdadeiro ou falso,
  Scrittura→Escrita). Notes changed 112/150, unchanged 38 — matches KIT.
- `p8.py extract`: 150/150 noted. `p8.py compare` vs core: CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired;
  core 0 flags; NEW vs core 0).
- Spill sweep: 0 SPILL (29 boxes, 72 candidates, 72 OBSERVE — all
  observe entries are legitimate neighbours: box titles, captions,
  schedule rows; none is a spill).
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 209 body lines).
- D2 junction scan (builder's `d2_scan.py`, re-run): 109 U+3000 junctions,
  minimum separator advance 17.00 SVG units, 0 swallowed.
- Text layers (pdftotext, measured by me): print == web (plain 47,989 B
  and layout 101,753 B, byte-identical); slim print == fat print (plain
  and layout, byte-identical). Web PDF carries a real text layer.
- P8 last key baseline, measured by me from the rendered print PDF with
  PyMuPDF span origins (true baselines, not bbox bottoms): 1902.30 pt =
  2536.40 SVG units, last key `37. indiscrezioni`, inside the 2560 guide
  (margin 23.60 units). SVG measurement agrees exactly (2536.40).
  Min P8 key font 9.75 pt. All 150 key numbers present in the P8 text
  layer. (Note: a span-bbox-bottom measurement reads 1904.88 pt — that
  includes the 9.75 pt font's descender; the baseline is 1902.30 pt.
  Line-count artifact, not a defect: PDF has 149 key spans starting
  `N. ` at 9.75 pt vs 153 SVG key lines because keys 141–144 are each
  split across two SVG text elements and key 150 prints at 18 pt as
  `150. ✓ Modelo…`; all 150 numbers are present in both.)

## (1) The six shortened P8 notes — meaning unchanged

Verified each shortened note against the core Italian note (freeze diff,
rendered P8 card, and source files — counts 1×/2×/1×/1×/1×/1× in
content12.py / content56.py / content8.py):

- ex 2: `O confronto Dune–Avengers chama-se Dunesday` ← core
  `Lo scontro tra Dune e Avengers si chiama Dunesday` — same meaning.
- ex 65 + 80: `Alex Fontana ganhou o X Factor a 3 de dezembro` ← core
  `ha vinto X Factor giovedì 3 dicembre` — weekday dropped, date and
  fact identical.
- ex 121: `O Dunesday nos EUA é na sexta-feira, 18 de dezembro` ← core
  `Il Dunesday negli Stati Uniti è venerdì 18 dicembre` — same meaning
  (`EUA` = Estados Unidos).
- ex 130: `O Marco vai ao cinema ver Özpetek a 17 de dezembro` ← core
  `Marco giovedì 17 dicembre va al cinema a vedere Özpetek` — weekday
  dropped, date and fact identical.
- ex 137: `16 de dezembro de 2026 é quarta, não terça` ← core
  `Il 16 dicembre 2026 è mercoledì, non martedì` — same meaning
  (abbreviated weekday).
- ex 139: `A greve é sexta-feira, 18 de dezembro, não dia 19` ← core
  `Lo sciopero è venerdì 18 dicembre, non il 19` — same meaning.

No key, fact, or target text changed by the shortening. Keys 2, 65, 80,
121, 130, 137, 139 are unchanged vs core.

## (2) Portuguese explanations — correct Portuguese

Read every Portuguese string in the edition (furniture, instructions,
bridges, glosses, ex notes, P7 notes, FRASI glosses, P8 notes). European
Portuguese throughout, consistent: `Escreve… envia-as`, `Enviem as
vossas`, `Lê… escolhe`, `Põe as palavras na ordem certa`,
`O PROGRAMA DA 15.ª JORNADA`, `A CLASSIFICAÇÃO APÓS 14 JORNADAS`,
`Verdadeiro ou falso`, `É quarta-feira, não terça-feira`,
`São 36, não 33`, `É o 18, não o 19`, `Feminino, não masculino`,
`2,5 mil milhões`, `O défice previsto para 2027 é de 3,4% do PIB`,
`se + imperfeito do congiuntivo → presente do condizionale`.
Grammar terms kept Italian per the W50 it-pt precedent (congiuntivo,
condizionale, futuro semplice, passato prossimo, imperfetto) with
Portuguese frames — consistent. No Portuguese grammar, agreement, or
spelling error found. Portuguese date strings (35) all match the core
Italian facts; the zh-tw-fr cascade dates (Bocchi 13 Nov 2026, Leslie
4 Jan 2027, Hi-Life 9 Dec 2026) do not occur in this edition (only
`Bocchi` is the person Noemi Bocchi in target text, no date attached).

## All 150 keys re-verified vs stems (read in full)

Numbering 1–150 continuous; 150 stems. Match sets verified against the
printed option order: 25–28 (b/d/a/c), 52–55 (b/a/d/c), 141–144
(b/d/c/a) — all correct. Arithmetic: ex 85 (36−33=3), ex 86 (33+33=66).
Error exercises: 137 (16 Dec 2026 is Wednesday), 139 (strike Fri 18,
not 19), 140 (Lazio 36, not 33) — all correct. Grammar keys:
16 spendiamo, 40 è uscito, 59 meglio, 63 sono arrivati, 93 cambi,
96 decida, 100 scaglione, 101 andremo, 105 porti, 109 cambierebbero,
111 avessi, 112 resterei — all correct. Model text: 87 words per the
build count, byte-identical to core; key 150 prints the core ✓ form
(`150. ✓ Modelo no quadro H (87 palavras)`).

## Weekdays/dates (verified with `date -d`, Europe/Rome)

2026-12-03 Thu, 12-04 Fri, 12-05 Sat, 12-06 Sun, 12-07 Mon, 12-09 Wed,
12-10 Thu, 12-11 Fri, 12-12 Sat, 12-13 Sun, 12-14 Mon, 12-15 Tue,
12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-25 Fri,
2027-01-06 Wed, 2027-01-07 Thu, 2027-02-16 Tue, 2027-02-20 Sat.
All weekday claims agree: Dunesday Wed 16 Dec (Italy) / Fri 18 Dec (US);
Özpetek Thu 17 Dec; Roma–Juventus Sat 19 Dec; derby Sun 13 Dec;
Sanremo Tue 16–Sat 20 Feb 2027; Ballando final Sat 19 Dec; Sarà Sanremo
Fri 11 Dec; X Factor final Thu 3 Dec; Ballando semifinal Sat 5 Dec;
Abu Dhabi GP Sun 6 Dec; tregua until Thu 7 Jan 2027; Natale Fri 25 Dec;
20 Dec is the 4th Sunday of Advent (29 Nov / 6 / 13 / 20 Dec).
Internal consistency: Lazio 11 wins + 3 draws = 36 pts over 14 games
(P7 gloss `11 vitórias e 3 empates`); Roma 33 pts, 3 behind; chart
bars match the P4 table; ex 85/86 arithmetic matches the chart.

## Facts fresh-checked against 2026-12-08 sources

- Dunesday: Dune – Parte Tre + Avengers: Doomsday both open Fri 18 Dec
  2026 (US); Italy Wed 16 Dec 2026 — confirmed (thegeektwins,
  totallythebomb, 9to5marvel, redazionezero.news).
- Sanremo 2027: 16–20 Feb 2027, Teatro Ariston, 77th edition, Stefano
  De Martino host + artistic director, Sarà Sanremo Fri 11 Dec 2026
  Rai 1, 23 Big + Sanremo Giovani winner = 24, six Giovani finalists
  (Petit, Santamarea, Florinda, Nausica e l'Inganno, Primogenito, Lens)
  — confirmed (Wikipedia, holiday.it, eurovisionfun, songcontestradar).
- X Factor 2026: Alex Fontana won Thu 3 Dec, Unipol Forum Assago,
  Jake La Furia's team, 27, from Secondigliano, inedito «Vivian»,
  Warner contract, 20th edition, 7,500+ spectators; Mad-Dog 2nd,
  Patrizia 3rd, Giacomo Calò 4th — confirmed (Insider SM, NSS G-Club,
  GoNaples, KioskNews/ANSA).
- Antonelli: 3rd at Abu Dhabi GP Sun 6 Dec 2026; 2026 World Champion
  — confirmed (formula1.com, mercedesamgf1.com, crash.net).
- Remaining core facts (Serie A MD14 results/standings, Caro Natale
  figures, manovra numbers, Moretti box office) are unchanged
  target-language content from the round-3 FINAL core; no Portuguese
  explanation string restates any of them with a different value.

## Visual inspection — all 8 cards (1950×2700 PNGs, viewed)

- P1: masthead, kicker, Dunesday headline, dune image + caption, quiz
  strip, week diary, contents — clean.
- P2: tregua box, E TU? box, match set 25–28, Zajicek image + caption,
  exercises A–D — clean.
- P3: Sanremo article, TO-FILL box (by design), Mina image, ex 46 wrap
  — clean.
- P4: classifica table, MD15 schedule table, match set 52–55 — clean.
- P5: X Factor article, singer image, Verdadeiro ou falso — clean.
- P6: manovra article, classifica chart bars (lengths match points),
  congiuntivo — clean.
- P7: three language columns, ERRORI TIPICI box, Manzoni image, FRASI
  DELLA SETTIMANA (all 8 glosses + page numbers correct), LA PROSSIMA
  SETTIMANA — clean.
- P8: all 150 keys present, keys zone ends well above the footer with
  clear space, H model text + Vermeer image — clean.
- No overlaps, no orphans, no cut text, no fine-line-through-text on
  any card.

## Red-line, internal-label, VOL scans (print text layer)

- Ucraina / Russia / Putin / guerra: 0 matches.
- Internal codes on reader-facing pages (`2026-w51`, `W51`, `core-it`,
  `fanout`, `SOP`, `proofread`, `lint`): 0 in the print text layer.
  (The single match in `2026-w51-it-pt.text.md` is its own export-header
  line naming the edition file — metadata, not a printed page. Substring
  hits inside SVG base64 image blobs are not text.)
- TO-FILL: 8 markers — production markers by design (5 items, stay
  unfilled), matching KIT §TO-FILL.
- VOL: VOL.8 throughout; VOL.9 only in next-issue references (P2 E TU?,
  P7 letter box, P7 next-week bar) — correct.
- ABSTRACT.txt: single line, 267 B, Portuguese, no ASCII double quotes;
  names the real topics (Dunesday, Sanremo 2027, X Factor, Serie A,
  manovra), VOL.8, A2–B2, 150 exercises.
- `svglib.py` differs from core only in `_D5_READER = "latin"`
  (verified by diff).

## Cross-page references checked

P1→P3 (Sanremo, Moretti), P1→P4 (Roma–Juventus), P2→P4 (Lazio results),
P2→P6 (manovra, tredicesima), P3→P1 (Özpetek), P3→P5 (X Factor),
P5→P7 (letters via P2 E TU? VOL.9 p.7), P6→P2 (Natale numbers),
P7→P1/P2/P3/P4/P5/P6 (FRASI page numbers) — all point to the right pages.

## (9) checks.py — what I found

- No `checks.py` exists in `tools/` (top-level listing + `find`:
  the only `check*.py` hits are pip/numpy internals inside
  `tools/venv/`, not a gate).
- No `checks.py` in the edition dir or in the W51 it-pt builder scratch.
- `checks.py` files exist only as edition-local proof scripts in W45
  editions (e.g. `production/2026-w45/2026-w45-fr-de/checks.py`), and
  `tools/gates-zh-tw.py` invokes `checks.py` with `cwd=<edition-dir>` —
  i.e. it was an edition-local convention, not a shared tool.
- SOP §8's gate list does not include `checks.py`; the gates it does
  list (freeze, p8, occlusion, spill, boxtitle, head check, D2, text
  layers) were all re-run by me above and pass.
- Note for the coordinator (not an issue in this edition): the it-es
  sibling KIT's line "`checks.py`: PASS (run via `run_build.py` — see
  `build2.log`)" is not supported by its own `build2.log`
  (no `checks` line in
  `scratch-fanout-it-es-dec07/build2.log`); that KIT line appears to
  refer to nothing runnable. No gate is missing from THIS edition's
  verification — the missing-tool question is recorded here rather than
  passed over silently.

## Issues found during this round

None.

**Verdict: FINAL — 0 issues.**
