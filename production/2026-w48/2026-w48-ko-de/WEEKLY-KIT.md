# WEEKLY-KIT — 2026-W48 ko-de

- Slug: `2026-w48-ko-de` (target Korean, reader German)
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in German.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-DE.pdf` — 58,244,752 B,
  SHA-256 `d648c51a057b5bc06520c865eaa901010eb1f34883f8efe673c7fd7989ead011`
- Web PDF: `Lucerna-VOL5-KO-DE-web.pdf` — 4,178,973 B,
  SHA-256 `30f64aa0f01af72b423443db6c0a7f0608d09a4931f0f1e949713846e5562a61`
- Text: `2026-w48-ko-de.text.md` — 37,425 B, 464 items,
  SHA-256 `03a44f15390d8fab2a746666f06e215f8b97eaa446aada96a57b407011883d15`
  (core has 467 items; the 3 drops are by design: bare "All", the Korean
  disclosure `lko`, the second Chinese disclosure `lcn2` — P7 carries one
  German disclosure instead)
- ABSTRACT.txt: one line, German, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `de-gates-fix1.log` (fan-out fix re-render 2026-11-17))

- run.py exit 0, zero overflow (all flows end within bottoms)
- occlusion_audit 0 flags
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to German; E3/E4 keys stay Korean — the
  adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 0
- print/web text-layer word-multiset diff 0 (8/8 pages, 4339 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: edition CJK set ⊆ core CJK set
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings.

## Layout decisions (German-specific)

- Gloss prefix `Hinweis — ` (W47 precedent). The prefix makes every gloss
  box one line taller than the core's; the core's P2/P6 columns had almost
  no slack, so German glosses were kept terse: 적기 = Bestzeit,
  평균 = Mittel, 문항 = Frage, 공정성 = fair, 간주하다 = gilt als,
  박탈되다 = entzogen, 총동원 = Einsatz (all via fresh override of the
  harvested longer forms).
- P8 keys overflowed by 29px on run1 (ends 2569 vs bottom 2540): 15 key
  notes wrapped to 2 lines at 13.3pt/422.5. Fixed by shortening 7 key
  notes (64-billion-won note, draw note, 21-mountains note, Pohang note
  ×2, tax-exam note, void-exam note, fairness note) — saved ~7 lines.
- P2 box title "Kimjang-Rabattkalender" fits the 422.5 box width.
  P1 word gloss "한능검 = die Geschichtsprüfung" is one line (no
  section-rule collision).
- P7 letter: single German disclosure (editor's example + postponement to
  VOL.6 + "Schickt uns euren Brief – zwei Sätze auf Koreanisch!"). No new
  letter invented; no email checked.
- P7 clinic notes keep the adjudicated distinction: 'Nach 「수능 뒤」
  gehört ein Leerzeichen.' vs 'Mit Endkonsonant steht 「은」.' / '「을」.'
- Key terms (W47-consistent): 수능 = CSAT, 한능검 = die
  Geschichtsprüfung, 김장 = Kimjang, 김치 = Kimchi.

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0.
- Render lock held only for render.py + webpdf.py, released at once.
  NOTE (memory-rule deviation, 2026-11-16 20:03): the render started with
  `free` available 564MB, below the 1.2GB rule. The lock had been polled
  for ~40 min (two failed 10-min foreground waits, one 10-min wait that
  found the lock taken again); host available memory stayed 432–691MB the
  whole time because the shared host is oversubscribed by sibling renders
  (no process of mine holds the memory — `ps` shows only the hatch daemon
  at ~530MB). The identical en render completed at 499MB available with
  no OOM, and this render likewise completed rc=0 with no OOM; outputs
  passed all 11 gates. Recorded here so the deviation is visible.
- P1 drop-cap 183 vs 185 is the adjudicated interpreter artefact
  (text multiset identical), not a defect.

## Fan-out fix (2026-11-17, PROOF-REPORT §2)

- D-de-1: address unified to du — P1 `Lesen Sie … wählen Sie` → `Lies die Titelseite und wähle die richtige Antwort`; P7 `Schickt uns euren Brief` → `Schick uns deinen Brief`.
- D-de-2: P2 box title `Kimjang-Rabattkalender` → `Rabattkalender`; PNG ink right 892 vs box right 961 (over −69px; was +26px).
- Re-render (fix1): lock acquired 00:57:33Z, render.py + webpdf.py rc=0 (00:58–00:59 UTC); gates_ko.py 11/11 ALL OK (`de-gates-fix1.log`, freeze 8/8, p8 150/150 CLEAN keydiff [137,138], P8 min font 9.975pt); png_title_scan 39 groups, 0 overhanging; 8-page visual (contact sheet + P2 discount zoom) clean.
