# WEEKLY-KIT — 2026-W48 ko-nl

- Slug: `2026-w48-ko-nl` (target Korean, reader Dutch)
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in Dutch.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-NL.pdf` — 58,239,097 B,
  SHA-256 `9fddee73bc4e98005ab4decb5e40a09723057475c07b230bd5b809876f5e59a4`
- Web PDF: `Lucerna-VOL5-KO-NL-web.pdf` — 4,172,848 B,
  SHA-256 `0d681dbbf87dc887b9d4812dc897b4d000f7ebd0ee66ac225ca8f39f78876089`
- Text: `2026-w48-ko-nl.text.md` — 37,327 B, 464 items,
  SHA-256 `a2c756e16bc31ac89ba9012f583d28e57458bdc31fdf93830fa81e1720285c7d`
  (core has 467 items; the 3 drops are by design: bare "All", the Korean
  disclosure `lko`, the second Chinese disclosure `lcn2` — P7 carries one
  Dutch disclosure instead)
- ABSTRACT.txt: one line, Dutch, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `nl-gates-fix1.log` (fan-out fix re-render 2026-11-17))

- run.py exit 0, zero overflow (all flows end within bottoms)
- occlusion_audit 0 flags
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to Dutch; E3/E4 keys stay Korean — the
  adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 0
- print/web text-layer word-multiset diff 0 (8/8 pages, 4472 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: edition CJK set ⊆ core CJK set
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings.

## Layout decisions (Dutch-specific)

- Gloss prefix `Uitleg — ` (W47 precedent; longer than `Nota — `, so
  Dutch glosses have ~15px less room). Two glosses tersened to hold the
  core's line counts: the P2 적기 gloss was 3 lines (core: 2) —
  overridden as a single string to "적기 = ideaal · 평균 = gemiddelde ·
  머무르다 = blijven · 투입하다 = investeren" (2 lines; the item 적기
  stays "beste moment", used on P1 and in the P7 glossline where it
  fits); the P6 공정성 gloss was 3 lines (core: 2) — items 공정성
  "eerlijkheid"→"eerlijk", 간주하다 "beschouwd als"→"gezien", 박탈되다
  "afgenomen worden"→"kwijt", 총동원 "mobilisatie"→"inzet" give 2
  lines ("공정성 = eerlijk · 간주하다 = gezien · 박탈되다 = kwijt ·
  총동원 = inzet", 690.7px). "gezien" is the bare-participle terse
  gloss, parallel to es "visto" and fr "jugé"; "inzet" (deployment)
  parallels de "Einsatz"; "kwijt" (lost) is the terse form of
  "ontnomen" (deprived) — the wrap breaks at ~737px and
  "eerlijk+ontnomen+inzet" measured 741.1px, still 3 lines (only the
  word "inzet" spilled to line 3), while "eerlijk+kwijt+inzet" fits.
  "cassado"-style legal terms were not available in Dutch at this
  length. Note: 공정성 is glossed "eerlijk" (adjective) in the P6 box
  but "eerlijkheid" (noun) in the P8 F-section note
  ("공정성 = eerlijkheid bij examens c") — same root, adjective vs
  noun, parallel to de's fair/Fairness/Faire; NOT two different words
  (the pt trap: justiça vs equidade). The P8 note was left untouched
  on purpose.
- P2 box title "Kimjangkortingen" fits the 422.5 box width. P1 word
  gloss "한능검 = het examen geschiedenis" is one line (no
  section-rule collision).
- P8 keys end at 2516 (bottom 2540, 24px spare — tightest of the
  family so far, but no overflow) — no shortening needed.
- P7 letter: single Dutch disclosure (editor's example + postponement
  to VOL.6 + "Stuur ons jouw brief – twee zinnen in het Koreaans!").
  No new letter invented; no email checked.
- P7 clinic notes keep the adjudicated distinction: 'Na 「수능 뒤」
  hoort een spatie.' vs 'Met een eindmedeklinker gebruik je 「은」.' /
  '「을」.'
- Key terms (W47-consistent): 수능 = CSAT, 한능검 = het examen
  geschiedenis, 김장 = kimjang, 김치 = kimchi. D-5 kept as D-5,
  D-day → D-day.

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0.
- Render started with `free` available 491MB, below the 1.2GB rule
  (same standing deviation as ko-en/de/fr/es/it/pt — host available
  memory stays 415–886MB under the shared render wave; renders
  complete rc=0 with no OOM and pass all gates). Recorded here so the
  deviation is visible.
- The lock was free at the nl render; the release was a clean rmdir.
- P1 drop-cap 183 vs 185 is the adjudicated interpreter artefact
  (text multiset identical), not a defect.

## Fan-out fix (2026-11-17, PROOF-REPORT §2)

- D-nl-1: P5 prompt `na de CSAT` → `na het CSAT` (matches the other 5 `het CSAT` uses).
- Re-render (fix1): lock acquired 02:01:30Z (avail 902MB), render.py + webpdf.py rc=0; gates_ko.py 11/11 ALL OK (`nl-gates-fix1.log`, freeze 8/8, p8 150/150 CLEAN keydiff [137,138], P8 min font 9.975pt); png_title_scan 39 groups, 0 overhanging; 8-page visual (contact sheet) clean.
