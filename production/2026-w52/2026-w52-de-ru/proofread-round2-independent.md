# FINAL — Independent proofread round 2 — 2026-w52-de-ru

Verdict: **FINAL** (one full independent round, zero findings).
German target, Russian reader explanations, Die Lucerna VOL.9,
week 21–27 December 2026. Read in full before checking: SOP.md,
weekly-git AGENTS.md, brief-proofreader.md, core-de WEEKLY-KIT.md,
this edition's WEEKLY-KIT.md + proofread-round1.md + SYNC-LOG.md.
Read-only except this report; run.py was not run in the edition dir.

## Four SHA recomputed (all match dispatch and edition KIT)

- text `2026-w52-de-ru.text.md` — 48,360 B —
  `42450126c315f6fa2ead4739ef6e18ae1fe62666efd1d0fc7e3127ed6c82f3f1`
- print `Die-Lucerna-VOL9-de-ru.pdf` — 880,114 B —
  `965eff3a9ae6543e5bc325a7b2c5cf8f8963b970b047ac5fde6c1c60a0d96f45`
- web `Die-Lucerna-VOL9-de-ru.web.pdf` — 544,073 B —
  `7c94aef2a054fff912a39c6a5776c3674e2cf3109bdfdcdb0525b9943082e8a2`
- ABSTRACT.txt — 758 B —
  `4d560742455b08495fdfd2279c72094baba5402d4348e3387d5c8b6936cf32ef`
- Core frozen text recomputed: 44,627 B
  `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3`.

## Scope checked in full

- All 8 rendered cards viewed page by page, plus enlarged crops of the
  serif-Cyrillic boxes (P2/P3/P5): no overflow, overlap, footer
  intrusion or tofu; images/credits as core. P1 Adventskranz shows
  four flames, three violet + one rose candle, matching the frozen
  caption. Cyrillic inter-word spacing is narrow in the serif boxes
  but enlarged crops show a positive gap at every word boundary
  (e.g. «рождественский базар», «рождественская песня»,
  «предложения по-немецки») — no ink overlap.
- Full text diff core → edition read line by line: every change is
  explanation-layer/furniture translation into native Russian; German
  articles, heads, box titles/items, captions, chart/table rows,
  exercise prompts/options, MUSTER, teaser and the P8 keys/notes
  (de-family convention, incl. `— SEITE n —`) are frozen verbatim.
  No German explanation remnants (HINWEIS / Antworten auf Seite /
  Mehr dazu / Auswahl: / Ergänzen Sie / Wählen Sie all count 0).
  Box titles all present in text.md (28 titles, checked by name).
- 150 exercises: registry vs core page/level/key/note identical
  150/150, numbering continuous 1–150, by page 10/18/18/18/18/18/12/38,
  levels A2 69 / B1 68 / B2 13, type labels translated 1:1
  (55/52/13/12/8/5/4/1 as core). Arithmetic rechecked: 2×25=50,
  2×33=66, 5+5=10 (Glühwein + Pfand kept separate), 5 leave days =
  11 free, 36,5+33,8+29,7=100, 14,60−13,90=0,70, 66,80−63=3,80,
  30−26=4 points.
- TO-FILL: 10 markers, same wording and same order as core
  (6,7,8,3,2,4,5,9,1,10 in reading order), in text.md and pdftotext;
  TO-FILL 10 marker verbatim inside the Russian defer line.
  Deutschland singt printed as Wednesday 23 December, expected
  40.000 (erwartet), actual figure left to TO-FILL 6.
- Dates/weekdays re-verified with `date -d` (Europe/Berlin):
  21 Dec Mon, 23 Wed, 24 Thu, 27 Sun, 29 Tue, 31 Thu,
  1 Jan Fri, 8 Jan Fri — all as printed.

## Defect-class checks (dispatch list)

- Euro scope: phrase gloss «Глинтвейн: в среднем 4,60 евро» is the
  core average price; Pfand is not merged into it (P2/P3 keep
  5 Euro + 5 Euro Pfand separate). Clinic note keeps ein Euro /
  fünf Euro / die Euros (colloquial) verbatim and correct.
- Deadlines inclusive: frozen German «bis zum 31. Dezember» /
  «bis zum 8. Januar» mirrored without weakening («Перерыв до
  8 января»); defer «к сроку сдачи номера не поступило» keeps the
  press-time bound; «Кто не востребует, потеряет деньги» keeps the
  conditional forfeiture.
- First vs order: erstmals glossed «впервые» (women at all four
  hills, P4); no ordinal shifted in the Russian layer.
- Tense: future kept future («они появятся в VOL.10», «Вы ещё
  пойдёте на рождественский базар?»); no present-for-future.
- Sternsinger chalk: frozen German 20*C+M+B+27 with 20/27 = new
  year 2027 and stars = Stern von Bethlehem; Russian layer and
  ABSTRACT repeat the inscription verbatim, no contrary gloss.
- Adventskranz: four candles, three violet + one rose, all lit in
  the printed P1 crop, matching caption; Russian layer does not
  redescribe the candles.
- Russian number format: decimal comma (4,60 / 14,60 / 13,90),
  «с. N», «стр. 1–8», «89 человек», «В 14 часов», «команда на 1-м
  месте»; no German thousands dot imported into Russian strings.
- Proper/team names: no Russian re-spelling in the explanation
  layer (Union Berlin etc. stay in frozen German; ABSTRACT uses
  standard Russian Бундеслига / Турне четырёх трамплинов).
- Furniture: Russian masthead line, tagline, footer («Немецкий
  текст / Пояснения на русском») and «Страница N из 8» on 8/8 pages;
  level badges A2/B1/B2 and de-family `LEVEL` band as in all de-*
  editions. Gloss prefix «Прим. — », instr/type labels all Russian.
- ABSTRACT: Russian, one line, no ASCII double quotes; topics,
  23 December, 14 часов, 4,60 евро, chalk inscription, A2–B2 and
  150 exercises all match the issue; no new facts.
- KIT is this edition's own (not copied from a sibling) and the
  builder self-proof (proofread-round1.md) is present; SYNC-LOG
  records the fan-out scope. No insert/commit/push by this round.

## Mechanical gates re-run independently

- occlusion_audit.py (selftest OK, 6 planted classes fired):
  **0 flags**.
- boxtitle_check.py: 28 titles, 393 body lines, **0 DEFECT /
  0 OBSERVE**.
- spill_sweep.py: 32 boxes, **0 SPILL** (94 OBSERVE, non-spill).
- p8.py compare core vs edition: **CLEAN**, noted 150/150 both,
  missing=[], extra_count=0, uncertain=[], **keydiff=[]**.
- freeze.py diff core → edition: rc=0; added CJK = 5 chars, all
  U+3000 furniture separators; 121 added Latin strings adjudicated
  as run-split fragments of frozen German headwords/keys at Cyrillic
  boundaries or Russian explanation/furniture; removed strings all
  German explanations/furniture. No article/exercise/key text removed.
- pdftotext print vs web: **byte-identical, 49,372 bytes each**
  (cmp clean, 10 TO-FILL markers); both PDFs 8 pages,
  1462.5×2025 pts; web fonts embedded/subset/ToUnicode
  (Newsreader, UnifrakturMaguntia, Noto Sans Latin+Cyrillic,
  Noto Serif/Sans CJK SC subsets); q80 web/print as recorded in KIT.

## Findings

Zero defects. Retained as-is by settled convention: P8 keys/notes
and `— SEITE n —` separators in German (W52 de-family); narrow but
positive serif-Cyrillic word spacing (measured on enlarged crops,
no overlap). This edition is FINAL for insert.
