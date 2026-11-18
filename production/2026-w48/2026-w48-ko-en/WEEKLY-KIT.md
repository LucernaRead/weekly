# WEEKLY-KIT — 2026-W48 ko-en

- Slug: `2026-w48-ko-en` (target Korean, reader English)
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in English.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-EN.pdf` — 58,238,894 B,
  SHA-256 `c37eb95f4472df88634831216c13af670ef65c726e6ddd7ccc64f586f4eb7293`
- Web PDF: `Lucerna-VOL5-KO-EN-web.pdf` — 4,173,045 B,
  SHA-256 `8964df23f4d29728de973c549d88f790c27f38f8eda21c43fa95707aa56b7670`
- Text: `2026-w48-ko-en.text.md` — 37,157 B, 464 items,
  SHA-256 `34d65d0871dc30efb09041c2100892e0910fc6707d59f55a2ffd7a1023d8666f`
  (core has 467 items; the 3 drops are by design: bare "All", the Korean
  disclosure `lko`, the second Chinese disclosure `lcn2` — P7 carries one
  English disclosure instead)
- ABSTRACT.txt: one line, English, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `en-gates3.log`)

- run.py exit 0, zero overflow (all flows end within bottoms)
- occlusion_audit 0 flags (after 2 fixes below)
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to English; E3/E4 keys stay Korean — the
  adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 0
- print/web text-layer word-multiset diff 0 (8/8 pages, 4513 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: edition CJK set ⊆ core CJK set
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings.

## Layout decisions (English-specific)

- Gloss prefix `Note — ` (W47 precedent). The prefix makes every gloss box
  one line taller than the core's; the core's P2/P6 columns had almost no
  slack, so English glosses were kept terse (no articles where the meaning
  survives): 적기 = best time, 평균 = average, 문항 = item,
  정기 접수 = sign-up, 계절 = season, 영향 = effect, 흔들리다 = shaken
  (fresh override of harvested "to be shaken"), 간주하다 = deemed,
  박탈되다 = barred, 총동원 = all-out.
- P2 box title: "Kimjang discount calendar" overflowed the box width
  (468.4 > 422.5) and collided with the next column's gloss (occlusion
  TEXTX). Shortened to "Kimjang sale calendar" (413.9, fits).
- P1 word-of-the-week gloss: the parenthetical full name wrapped to a
  second line that crossed the section rule at y=1844 (occlusion LINEX).
  Shortened to "한능검 = the Korean History exam" (one line).
- P6 공정성 gloss: 3 lines did not fit the 153px left in column 1, so the
  box jumped a column and the feature overflowed by 128px. Reordered to
  "공정성 = fairness · 총동원 = all-out · 간주하다 = deemed · 박탈되다 = barred"
  (2 lines; all four glosses stay accurate, order differs from the article).
- P7 letter: single English disclosure (editor's example + postponement to
  VOL.6 + "Send us yours — two sentences in Korean!"). No new letter
  invented; no email checked.
- P7 clinic notes keep the adjudicated distinction: '「수능 뒤」 needs a
  space.' vs 'With a final consonant, use 「은」.' / '「을」.'
- Key terms (W47-consistent): 수능 = CSAT, 한능검 = the History exam,
  김장 = kimjang, 김치 = kimchi.

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0.
- Render lock held only for render.py + webpdf.py, released at once.
  NOTE (process slip, 2026-11-16 19:19): the re-render started with
  `free` available 499MB, below the 1.2GB rule — the render still
  completed rc=0 with no OOM, and the outputs passed all gates, but the
  check must be honoured strictly next time (abort if < 1.2GB).
- Incident (fixed): `apply48ko.py` overwrote content8.py's structural
  edits, leaving its OUT pointing at `core-ko/svg` — four en runs wrote
  the English P8 into the core directory, clobbering the core's
  `p8-siheom.svg`. Fixed the applier (OUT pair restored + a
  "core-ko must not appear in any fan-out file" guard), re-applied,
  and restored the core P8 by re-running core `run.py` from unchanged
  core sources (rc=0, 0 overflows). Core print/web PDF SHAs verified
  unchanged afterwards (464749fd… / 23e808c3…).
- P1 drop-cap 183 vs 185 is the adjudicated interpreter artefact
  (text multiset identical), not a defect.
