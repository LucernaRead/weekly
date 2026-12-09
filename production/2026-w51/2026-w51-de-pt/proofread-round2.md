# Proofread round 2 — 2026-w51-de-pt (independent)

**Verdict: FINAL — 0 issues.**

Date: 2026-12-09 ~19:45–20:00 UTC. Proofreader: independent round-2
proofreader (not the builder). This round re-verified everything from the
rendered products; the builder's round-1 report and gate logs were treated
as reference only, not evidence.

## 0. Files verified (SHA-256, measured by me)

- `2026-w51-de-pt.text.md` — `2509b1d2…` 49,688 B ✓
- `Die-Lucerna-VOL8-de-pt.pdf` (print) — `1a9dd4ec…` 7,435,645 B, 8 pages ✓
- `Die-Lucerna-VOL8-de-pt.web.pdf` — `993afd83…` 354,274 B, 8 pages ✓
- `ABSTRACT.txt` — `5f5f7fef…` 399 B ✓
- All four match the coordinator's stated values.

## 1. Full text read

Read the full exported text (`2026-w51-de-pt.text.md`, 1,503 lines) end to
end: masthead/furniture, all article paragraphs, boxes, glosses, all 150
exercises, MUSTER, all 150 answers. German spelling, accents, agreement,
conjugation, punctuation, repeated words, truncated sentences: no errors
found. No residual English anywhere (grep scan of the extracted print text
for English words: zero hits; verify.py forbidden-terms list all empty).

Numbering continuity: P1 1–10, P2 11–28, P3 29–46, P4 47–64, P5 65–82,
P6 83–100, P7 101–112, P8 113–150 — continuous, no gaps or duplicates,
matches verify.py's per-page counts (10/28/46/64/82/100/112/150).

## 2. All 150 answers re-verified (against article text, not the registry)

- P1 cloze/quiz 1–10: dates, scores, teams all agree with the P1 article.
- P2 11–28: dates (13./21./24./20./7. Dezember), arithmetic
  2×25=50, 2×33=66, 2×17=34, 2×22=44, 10+50%=15; matching 25–28
  letters re-derived from the printed a–d order (b/d/c/a) — correct.
- P3 29–46: R/F (7,50 false, 4,60 true; Preisdeckel drei not fünf),
  cloze words, MC, sentence building 43–46 (verb 2nd position, separable
  `an` at the end) — all correct.
- P4 47–64: points (Dortmund 27), scores, matching 52–55 (b/d/c/a
  re-derived), Komparativ 56–59 — see §5 for 57/58.
- P5 65–82: Wrapped 2.12, Bitcoin low 40.800, Bad Bunny, neun Deutsche,
  Schindler 18.12; sollen-rewrites 76–79; R/F 80–82 — all correct.
- P6 83–100: 131/393/262/dreimal/31.12./3.539; Bundesrat 18.12;
  AfD 39 von 83; zweiter Wahlgang 15.12; Übergangszeit 2047; grammar
  93–96 (`wird`, `ob`, `bleibt`, `beginnt` — 96 singular subject takes
  `beginnt`); debate words 97–100 incl. ex. 98 Kurzzeitpflege — correct.
- P7 101–112: `leuchtet`, `an`, `Kerzen`, Komposita, Passiv
  (`wird … beschlossen/erhöht`, ex. 111 passive) — all correct.
- P8 113–150: Lückentext 113–120 (3rd-person singular forms, `denkt …
  nach`), Wissensfragen 121–128, Leseverstehen 129–132, Sätze bauen
  133–136, Umschreiben 137–140 (139 passive with `vom Bundesrat`),
  matching 141–144 (b/d/a/c re-derived), dialogue 145–149 (1st/2nd
  person agreement), 150 open task — all correct.
- Arithmetic re-added: 12. Spieltag goals 1+4+4+2+2+3+3+1+7 = 27 in
  9 games ✓; Bitcoin 58.900 → 40.800 = −30.7% ≈ 31% ✓;
  393−131=262, 393=3×131 ✓; Advent 29.11 → 24.12 = 26 days ✓.
- MUSTER: verify-counted 100 words; every date inside it correct
  (8.12 Tue, 11.12 Fri, 19.12 Sat, 20.12 Sun, 2.12 Wed, 18.12 Fri).

## 3. Dates / weekdays re-checked with `date -d` (Europe/Berlin)

14.12 Mon, 15.12 Tue, 16.12 Wed, 17.12 Thu, 18.12 Fri, 19.12 Sat,
20.12 Sun, 8.12 Tue, 11.12 Fri, 13.12 Sun, 21.12 Mon, 24.12 Thu,
2.12 Wed, 7.12 Mon, 1.12 Tue, 29.11 Sun, 6.12 Sun, 5.12 Sat, 9.12 Wed,
4.12 Fri — every weekday claimed in the edition matches.

## 4. Facts re-checked (independent sources)

- **Schindler–Vandenbogaerde**: confirmed — PDC World Darts
  Championship, Friday 18 December 2026, afternoon session, Schindler
  seeded (12), at Alexandra Palace (dartsnews / Paddy Power / live-darts
  schedules agree). WM starts Friday 11 December ✓; Pietreczko–Klose
  Saturday 19.12 ✓ (19.12 is a Saturday).
- **Leipzig–Dortmund Saturday 18:30**: confirmed — MD14, Sat 19 Dec
  2026, 18:30 MEZ (bundesliga.com / matchscan). Bayern–Bremen Fri 18 Dec
  20:30 ✓. Hoffenheim–Bayern Sun 13 Dec 17:30 (13. Spieltag preview in
  the P4 table) ✓.
- **Ex. 51 Zweiter im Sprint**: article and key agree (Nawrath Zweiter
  im Sprint, Hettich-Walz Dritte in der Verfolgung) ✓.
- **Ex. 98 Kurzzeitpflege**: article phrase "Verhinderungs- und
  Kurzzeitpflege" ✓.
- **MD14 timing (P1)**: "Am Freitag, dem 18. Dezember, beginnt der
  14. Spieltag … Bayern gegen Bremen (20.30 Uhr)" ✓ real schedule.

## 5. P4 Komparativ 57/58 — checked in full, no change needed

Items (frozen core-de content, keys byte-identical to core — p8 compare
returned `keydiff=[]`, see §8):

- 57. "Leipzig gegen Dortmund beginnt ___ (spät) als Dortmund gegen
  Augsburg." Key: `später (18.30 > 15.30)`.
- 58. "Hamburg gegen Schalke beginnt ___ (früh) als Hoffenheim gegen
  Bayern." Key: `früher (Hamburg–Schalke vor Topspiel)`.

Verified against the real 2026/27 schedule (bundesliga.com,
matchscan.co, thestatsapi.com): Leipzig–Dortmund Sat 19 Dec 18:30 MEZ;
Dortmund–Augsburg Sat 12 Dec 15:30 MEZ → 19 Dec 18:30 is later, so
`später` is correct. Hamburg–Schalke Fri 11 Dec 20:30 MEZ;
Hoffenheim–Bayern Sun 13 Dec 17:30 MEZ (the fixture printed in the P4
table as the 13. Spieltag preview) → 11 Dec is earlier, so `früher` is
correct. The compared fixtures are MD13 games (12–13 Dec), not printed
in the P4 results table (which covers MD12 + DFB-Pokal + the one
Hoffenheim–Bayern preview) — that is core-de's design, unchanged by
this fan-out, and both keys are factually correct. No change made, none
proposed. (Note: the 58 key note "vor Topspiel" is shorthand — the
comparison in the item is vs Hoffenheim–Bayern, and that comparison is
correct as shown above.)

## 6. Portuguese explanation layer (checked item-by-item)

- Every gloss headword actually occurs in the German text it glosses
  (P1 Adventskranz/Hauptrunde/Bundesrat/Mehrheit/Winterpause;
  P2 Fahrplanwechsel/Zwischenhalt/je laufendem Meter/vorläufig/
  Geldbörse; P3 Preisdeckel/Brennpunkt/Pfand/Wintersonnenwende/frisch;
  P4 Tabellenführer/Verlängerung/Podium/Massenstart/Zwischenstand;
  P5 abstürzen/Verschlüsselung/Gerücht/Zwangsliquidation + JUGENDWÖRTER;
  P6 Entlastungsbetrag/verfallen; P7 Werkzeugkasten items are core-de
  phrases, confirmed present in core-de P7 SVG).
- European Portuguese throughout: `tu` forms (`Lê`, `Vais`, `Bebes`,
  `Tens`, `Escreve`), `andebol`, `comboio`, `Saxónia-Anhalt`,
  `Até ao fecho da edição`. No Brazilian forms, no residual English.
- All 8 "Sätze der Woche" quotes verified verbatim against the article
  texts on pages 1, 2, 3, 4, 5, 6 (two); their Portuguese glosses add
  no facts beyond the quoted sentence.
- Clinic notes are correct Portuguese grammar explanations (verb-second
  rule, steigen/sinken, Euro plural, weil verb-final). No explanation
  introduces a fact outside the core paper.
- Furniture fully translated: `SEMANÁRIO ALEMÃO`, `Página N de 8`,
  `Respostas na página 8`, `Opções:`, `Teste final`,
  `Texto modelo (100 palavras)`,
  `TODAS AS RESPOSTAS COM NOTAS CURTAS (PÁGINAS 1–8)`,
  `EXPLICAÇÕES EM PORTUGUÊS`, exercise instructions on every page.
- ABSTRACT.txt: Portuguese, single line, names only real topics of this
  issue (quarto Advento, final do Europeu de andebol, Bundesrat,
  Saxónia-Anhalt, Bitcoin, Spotify Wrapped, Mundial de Dardos,
  Dschungelcamp), 150 exercícios, A2–B2 ✓.

## 7. Layout — all 8 cards viewed at full size

- P1: masthead, subtitle, tagline, lead, gloss line, numbers box,
  exercises 1–6, Fragen der Woche, contents, word of the week, Advent
  photo + caption + credit, Kurz & Gut, Blitzquiz 7–10 — clean.
- P2: article, Nota gloss box, side boxes, RECHNEN rule clear below
  `Jahr.`, exercises 11–28 — clean.
- P3: article, gloss box, 1930 market photo + caption + credit,
  Festwörter, UND SIE, DER TIPP, exercises 29–46 — clean.
- P4: results table (11 rows + footnote) clean; matching options wrap
  correctly; Komparativ 57/58 area clean, no collision — clean.
- P5: Bitcoin bar chart (58.900 / 40.800 / 48.500, bars proportional),
  gloss, vocab, UND SIE, exercises 65–82 — clean.
- P6: Entlastungsbetrag comparison + bar chart (131 vs 393, 3× ratio
  visually correct), numbers box, exercises 83–100 — clean.
- P7: three lesson columns, toolbox, reader letters, 8 golden sentences,
  clinic (4 pairs), next-issue band — clean; no Portuguese line is
  struck through by any rule.
- P8: Lückentext, Wissensfragen, Leseverstehen, Sätze bauen/umschreiben,
  matching, dialogue, 1905 photo + credit, MUSTER, ANTWORTEN keys —
  clean; keys block re-checked at 2× crop (legible, ends clear of the
  footer, item 150 present).
- No overflow, no overlap, no clipped text, no footer intrusion on any
  page. Image credits match `assets/CREDITS.md` for all 5 photos
  (PHILIP János 2015 CC0; Wilhelm Ritter um 1930 PD; DVIDS 2010 PD;
  Carol M. Highsmith PD; unbekannter Fotograf 1905 PD).

## 8. Mechanical gates — re-run by me (not copied from builder logs)

All run from `/home/hatch/workspace/weekly-git/tools/` with
`tools/venv/bin/python`. Outputs in
`hidden_files/w51/scratch-proof-de-pt-r2-dec09/`.

- **p8.py compare** (core-de vs de-pt P8 SVG, total 150): core 150 noted,
  edition 150 noted, status **CLEAN**, missing=[] extra_count=0
  uncertain=[] **keydiff=[]** — printed keys byte-identical to core.
- **occlusion_audit.py** (de-pt svg/): selftest OK (all 6 planted
  classes fired, clean controls silent); **0 flags**.
- **freeze.py diff** (core-de vs de-pt SVG): added CJK = 6, all U+3000
  (×3 on P1, ×3 on P8 — ideographic spaces, no CJK text added);
  added Latin strings 253 — I listed all of them
  (`freeze-strings.txt`): every one is Portuguese explanation or
  furniture, or a German headword with a Portuguese gloss; removed
  strings are the German furniture/explanations they replace. No German
  article sentence was added or removed — the core layer is untouched.
  Re-ran after the verify.py re-render below: identical counts.
- **pdftotext print vs web**: 46,788 B each, **byte-identical**
  (also 103,950 B each with `-layout`, byte-identical).
- **web PDF images**: `pdfimages -list` → 5/5 `jpeg` (0 Flate),
  sizes match SLIM-LOG (54.1K / 21.7K / 14.8K / 22.3K / 10.6K).
- **verify.py** (edition dir): **rc=0**; registry freeze vs core
  150/150 OK; MUSTER 100 words; charts verified (2×25=50 … 393−131=262,
  131×3=393; Bitcoin −30.7%); forbidden-terms lists all empty.
  Note: verify.py re-renders the SVGs in place as part of its run —
  after my run I confirmed the re-render is content-identical (freeze
  diff re-run identical, SVG file sizes identical, no timestamps in
  SVGs) and removed the `__pycache__` directory the run created, so
  the edition dir is back to its pre-proofread state apart from this
  report. PDFs/cards were never rewritten (mtimes still 19:37).

## Issues found: none.
