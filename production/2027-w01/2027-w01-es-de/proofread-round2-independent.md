FINAL

# Proofread round 2 (independent) — 2027-w01 es-de (VOL.11)

Independent full proofread, zero findings. No files changed except this
report; nothing published, no git.

## Scope read in full

- `brief-proofreader.md`, SOP (`weekly-direct/SOP.md`) in full.
- Edition `WEEKLY-KIT.md`, builder `proofread-round1.md`, `SYNC-LOG.md`,
  `trend-es.md`, es entry of `w53-promises.md`, `ABSTRACT.txt`.
- Full text export `2027-w01-es-de.text.md` P1–P8 including all 150 answer
  notes; all 8 rendered cards viewed full-page.
- Core `core-es` FINAL text SHA re-verified:
  `be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976`.

## Four SHA re-computed (sha256sum) — all match dispatch/KIT

- text `2027-w01-es-de.text.md` (52,068 B):
  `c56c5e3c6b5b544930036200da30f105a95fd62b4c8ca8d8dd2e349c5295400b`
- print `La-Lucerna-VOL11-es-de.pdf` (540,837 B):
  `ed74dff4ee952779714cd8e2a003a4423a28afe96afd253357a1724b54b4b992`
- web `La-Lucerna-VOL11-es-de-web.pdf` (305,682 B):
  `089781c8aa3c52547649d4180dae65e8ffd2a08955c0cf1a94c7b9e122622d7d`
- ABSTRACT.txt (357 B):
  `80cfa391e9875dc984802175cd13568652cd586027530ea7acdf0bab0f013273`

## Text / explanation layer

- Spanish core unchanged in substance (freeze diff below; golden sentences
  verbatim, e.g. P1 lead sentence 2×, „La semana de Reyes empieza con una
  carta." 3× incl. P8 prompt). No spelling/accent/agreement/conjugation,
  punctuation, repeated-word or truncated-sentence defect found in the
  visible text.
- German explanation layer fully German, no residual other-language
  explanation; text export 0 CJK ideographs, 0 U+FFFD. Every HINWEIS gloss
  word (P1 cabalgata/carroza/paje/víspera/caramelos; P2 roscón/haba/
  figurita/corona/tique; P3 bando/paje/belén/escalera/balcón; P4 octavos/
  partido único/sorteo/en abierto/jornada; P5 carta/tique/plazo/vale/
  cuesta de enero; P6 décimo/reintegro/exento/gravamen/precio anterior)
  occurs in its page body; German glosses correct (incl. articles/umlauts).
- Furniture correct: masthead/badge line, footers „Seite N von 8",
  contents page numbers/levels vs. pages, cross-references (Página 4/6,
  Antworten S. 8), word of the week `carroza` P1+P7.
- ABSTRACT: one line, German, no ASCII double quotes; names VOL.11,
  4–10 Jan 2027, cabalgata 5 Jan, roscón/El Niño 6 Jan, rebajas 7 Jan,
  Alcoy, Copa del Rey, 150 exercises A2–B2, German explanations — all true
  to this issue.
- Promises (W53 es): cabalgata 5 Jan headline, Reyes/El Niño 6 Jan,
  rebajas 7 Jan all covered frontally; reader letters: no real letters,
  P7 editorial example Marta disclosed in Spanish and German, promise
  carried to VOL.12; P8 model text labelled as such (83 words, in the
  80–100 range), no invented submissions. Next-week preview VOL.12 present.

## Answers 1–150 re-verified

- Numbering continuous 1–150 in exercises and in the answer block
  (machine-checked sequence); page grouping P1 1–10 … P8 113–150 matches.
- Every key re-checked against prompt/body/charts: dates, matching sets
  (25–28, 52–55, 141–144), grammar forms (ir a, future, pretérito perfecto,
  gerund, aunque/para que subjunctive, comparatives), true/false 79–82,
  sentence building 133–136, dialogue 145–149 — all correct; German notes
  explain the key.
- Arithmetic re-done: El Niño 55×100,000 décimos × 20 € = 1,100 M€, 70 % =
  770 M€ prizes; first prize 200,000 − 40,000 exempt = 160,000, 20 % =
  32,000 tax, net 168,000; second net 68,000; third 25,000 untaxed;
  coat example previous price 64 € (lowest of 30 days), „antes 100" false.
  Charts P6 bars/labels agree with the text.
- Translation items per coordinator adjudication (W53 precedent, legal):
  137/138 Spanish prompt, German key („Jeder König grüßt von seinem
  Festwagen." / „Die Dreikönigswoche beginnt mit einem Brief."); 139/140
  German prompt, Spanish key unchanged. P8 keydiff [137, 138] expected.

## Facts / dates

- Weekdays re-verified with `date -d` (Europe/Madrid): Mon 2027-01-04 …
  Sun 2027-01-10, Mon 01-11, Thu 01-14 — every weekday/date pairing in the
  issue (cabalgata Tue 5, Reyes/El Niño Wed 6 12:00, rebajas Thu 7, Copa
  5–7, Liga J19 8–11, school return 7/8/11) is correct.
- Facts checked against `trend-es.md` sources (not KIT alone): Madrid route
  San Juan de la Cruz → Castellana/Recoletos → Cibeles 18:00–~21:00,
  Latina 17:00, accessibility; roscón haba/figurita and December price
  snapshots labelled as snapshots; El Niño 20 €/200 €, 55 series, 37,922
  prizes/series, three reintegros, claim rules; rebajas no official date
  since 2012, art. 25, precio anterior 30 days, custom web 6th afternoon /
  shops 7th labelled custom; Alcoy documented 1866, continuous since 1885,
  Bando Real 4 Jan, ladders to balconies; Copa octavos fixtures/times and
  Liga J19 fixtures as listed. No invented polls, quotes or accounts;
  practice chart labelled „Ejemplo de práctica".

## Visual (8 cards, full page)

No overflow, overlap, footer intrusion or cut German line on any page;
P1 badge line clear of LA NOTICIA/CINCO CLAVES; P2 tight gloss box fits;
P4 PARA SEGUIR inside page; P8 answers complete, clear of footer rule.
Images match captions/credits: Velázquez 1619 PD (P1), Alcoy panorama
Zarateman CC0 (P3), editorial microphone line drawing labelled not a photo
(P5), medieval book of hours PD (P7), swan quill PD (P8).

## Mechanical gates re-run by me (all rc=0)

- `p8.py compare` core vs edition: CLEAN, 150/150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138].
- `occlusion_audit.py` edition with `--core`: selftest OK, 0 flags,
  NEW vs core 0.
- `boxtitle_check.py`: 48 titles, 302 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- `freeze.py diff` core vs edition: added CJK total 13, all U+3000;
  added Latin strings 443 (p1 33, p2 46, p3 41, p4 37, p5 49, p6 30,
  p7 42, p8 165) — explanation-layer replacement only.
- pdftotext print vs web: 53,066 B each, `cmp` identical; both PDFs
  8 pages, 1462.5 × 2025 pt; web PDF has a real text layer (pdffonts:
  Lucerna* subsets, embedded).

## TO-FILL (adjudicated, does not block FINAL)

11 places, identical in text export and KIT list (P1 1 cabalgata
attendance/weather; P3 1 Alcoy atmosphere/attendance; P4 6 Copa/Liga
results; P6 3 El Niño winning numbers, rebajas confirmed dates/sales).
Per coordinator ruling these post-date fills do not block FINAL; they are
to be filled in the same slots after the events with build/render/gates
re-run.

Verdict: FINAL — one full independent round, zero findings (TO-FILL 11
and translation items 137–140 as adjudicated above).
