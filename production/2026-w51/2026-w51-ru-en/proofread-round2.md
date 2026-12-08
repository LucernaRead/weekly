# Independent proofread round 2 — 2026-w51-ru-en

Proofreader: independent (round 2), 2026-12-08. Method: fresh check from
scratch — rebuilt the edition AND the live core in a scratch copy
(`hidden_files/w51/scratch-proof-r2-ru-en/build/` + `core-live/`),
re-ran every gate myself with `tools/venv/bin/python`, read the full
878-line `2026-w51-ru-en.text.md` end to end, compared the target layer
against the live core element by element, and visually inspected all 8
rendered cards (verified byte-identical to a fresh render I ran myself
under the render lock, in the scratch copy only). The builder's fix-2
self-check (`proofread-fix2-builder-selfcheck.md`) and FIX-LOG were used
only as pointers, never as evidence. Round-1 independent
(`proofread-round1-independent.md`) is INVALIDATED by the fix, as
expected — this round re-verifies everything from scratch.

Reference: core-ru (`production/2026-w51/core-ru/`, regenerated live
from current sources in this round); W50 ru-en for pair precedent.

## 1. The fix itself — palladium sentence (Fix 2)

- `content56.py:130` carries the NEW sentence verbatim:
  `О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.` — byte-identical to `core-ru/
  content56.py:130` and to the sentence in the live core text export.
- Present verbatim in `2026-w51-ru-en.text.md:469` (the P6 first
  paragraph, last sentence).
- Present in the rendered P6 SVG as three lines, reconstructed
  per-baseline from the runs: y=723.06 `О работе сообщили 2 декабря:
  она`, y=759.54 `вышла в журнале Nature`, y=796.02 `Communications 11
  сентября.` — 36.48 px line pitch, same as the surrounding text.
- Present in BOTH PDF text layers (fragment greps, PyMuPDF):
  `О работе сообщили 2 декабря` ×1, `вышла в журнале Nature` ×1,
  `Communications 11 сентября` ×1, in print and web alike.
- OLD wording `Работа вышла 2 декабря` is 0× in every reader-facing
  file: all 8 SVGs, all content `.py`, `.text.md`, `ABSTRACT.txt`, and
  both PDF text layers. Its only remaining mentions are the historical
  notes in `FIX-LOG.md`, `proofread-fix2-builder-selfcheck.md`, and
  `proofread-round1-independent.md` — fix documentation, not content.
- Nothing else changed: before→after freeze diff (round-1 scratch
  build SVGs vs my fresh build) is P1–P5, P7, P8 +0/−0; P6 only
  +11/−2 — removed `Nature Communications.`, `Работа`; added `О`,
  `работе`, `сообщили`, `: `, `она`, `Nature`, `Communications 11 `,
  `сентября`, `.`, ` ` ×2. Every changed fragment belongs to the one
  sentence. Only `svg/p6-razbor.svg` differs from the round-1 build
  (`7a8b8658…` → `3c08309a…`); the other 7 SVGs are byte-identical.

## 2. Verified SHAs (measured on disk by me — authority is disk, not KIT)

- Print PDF `Lucerna-VOL8-ru-en.pdf` — 678,365 B, sha256
  `55572017616b88cc528d75cbb02192d3067e99e1d6feb94708db1ca9e97f942c`
  (slim; fat rebuild in scratch is 19,705,162 B, the claimed size,
  and its layout text is byte-identical to the slim PDF's).
- Web PDF `Lucerna-VOL8-ru-en.web.pdf` — 2,785,282 B, sha256
  `e93048b664a87565d862b3f5c57b4e34977e2bc969c5c37a9deb01208b1e76d6`.
- Text `2026-w51-ru-en.text.md` — 65,389 B, sha256
  `a17edfd8777973315492ed15769c35279f6017df9c49b3f6eb58bf08f8b5dec9`
  (re-exported from my scratch build sources: byte-identical).
- `ABSTRACT.txt` — 372 B, sha256
  `c954e6ef4590b10b2433925998a798001a3bb5beef980ba7d8596a12c35bee45`.
- All four match the KIT's recorded values (the KIT was updated by
  the fix agent; disk agrees).

## 3. Gates (all re-run fresh by me)

- `run.py` (edition scratch copy): rc=0, zero FLOW OVERFLOW / HEAD
  TOO WIDE, TOTAL 150 (A2 41 / B1 84 / B2 25), by page
  10/18/18/18/18/18/12/38. Rebuilt SVGs 8/8 sha256-identical to the
  shipped edition SVGs (p6 is the new `3c08309a…`).
- `run.py` (live core, regenerated from current sources): rc=0,
  TOTAL 150, same counts. (Core P8 keys end y=2346.41 and Morozko is
  skipped in the core — the core's own layout; the edition's shorter
  English notes leave room, so the edition prints Morozko. Not a
  discrepancy.)
- `freeze.py baseline` (edition self-reproduction): 8/8
  byte-identical, shipped SVGs unchanged by the run.
- `freeze.py diff` vs LIVE core, adjudicated with the adjudication
  script repointed at my fresh diff: **bad_removed=0, bad_added=0**
  (removed total 664, added total 342; added Latin strings 382, all
  English explanation layer; added CJK 50 chars, all U+3000
  separators — back to the KIT's numbers; the +1 palladium fragment
  round 1 flagged is gone).
- `p8.py extract`: 150/150 noted. `p8.py compare` vs live core P8:
  **CLEAN, missing=[], extra_count=0, keydiff=[]**.
- `occlusion_audit.py`: selftest OK, **0 flags** (incl. the
  fine-line-through-text LINEX class).
- `checks.py`: PASS — 8 golden quotes ×2, top strip ×1, footer ×8,
  TO-FILL 10, no forbidden strings (`2026-w51`/`W51`/`cover`/`TODO`
  all 0 in SVG text), `Page N of 8` ×1 each.
- Three-way key check: PASS — registry vs core 149/150 (only #150,
  the translated writing label); registry vs printed keys 149/149;
  key-in-article 150 checked, 0 missing; ex. 71 key `трилогия`
  unchanged.
- `check_core.py` on the scratch build: golden BAD 0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- `dump_cjk.py`: 75 hit lines, all U+3000 separators only.
- `pdftotext -layout` print vs web: **byte-identical** (112,783 B);
  plain also byte-identical (58,945 B). Both PDFs 8 pages.
- Fresh render under the render lock (acquired with owner.txt,
  released after; ≥500 MB available confirmed): 8/8 cards
  byte-identical to the shipped `cards/`; fat print PDF 19,705,162 B
  with layout text byte-identical to the shipped slim PDF.

## 4. D2 / D3 placement checks

- D2 — Cyrillic↔Latin junctions (`junction_check.py` on the shipped
  SVGs + cards): **137 space-intended junctions checked, min rendered
  gap 4 px, 0 below 1 px, 0 unmeasured — PASS** (histogram identical
  to round 1 plus the one new junction from the fixed sentence).
- D3 — end-anchored grey notes (`NOTE_RIGHT = RIGHT − 10`, RIGHT =
  1885): all 6 lines (P1 quiz note + 5× `Answers on page 8…`)
  measured on the rendered cards: rendered ink right edge 1849–1850,
  **35–36 px inside RIGHT** — PASS, none crosses the column edge.

## 5. boxtitle_check + spill_sweep

- `boxtitle_check.py`: 71 titles, 705 body lines, 1 DEFECT + 1
  OBSERVE — both inherited from the core, unchanged from round 1.
- P5 [TITLE] +40.3 px (right), `КТО`: the tool labels this DEFECT
  with `regression vs core (core −78.0 px)`. **That core comparison
  is wrong, verified independently by me:** I extracted every text
  element inside the box (1439.5, 696.5, 422.5, 442.0) from the
  edition SVG and the LIVE core SVG — all 46 elements are identical
  (same box geometry, same 24 pt bold title
  `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` at the same coordinates, last `КТО`
  at x=1853.3, y=738.5). The ink right edge is therefore the same in
  both, so the +40.3 px overflow is **inherited from the core, same
  shape** — observe, do not fix. On the rendered P5 card the title
  visibly runs past the cream box edge onto white paper, but it is
  not clipped and overlaps nothing (≈48 px clear of the page edge).
- P1 [BODY] +16.7 px, `2026 `: inherited from the core (same +16.7
  in the core). Observe only.
- `spill_sweep.py`: 35 boxes, 198 candidates, **0 SPILL**,
  198 OBSERVE.

## 6. P8 true baseline

- Last non-footer baseline in `p8-test.svg`: **y=2547.277**
  (`120. B — 10 January`, 13 pt), confirmed on the slim print PDF
  span origins (**2547.28**). Footer hline 2596; **48.7 px
  clearance**. Lowest dark pixel on the P8 card below y=2400 is row
  2549. Unchanged by the fix.
- P5-ex: last exercise body baseline y=2557.225 (ex. 82); lowest ink
  row on the P5 card is 2561 (1 px past the 2560 guide — normal 20 pt
  descender extent; the P5-ex flow's own bottom is 2580 by
  construction; no overflow warning, no occlusion flag). Observe only.

## 7. Full fresh read of the text export (878 lines)

- Target layer vs live core: the only article-length line differing
  is the palladium paragraph (the fix); every other differing line
  is explanation layer. No untranslated quantity notes (ex. 15 is
  `11 days`; all 150 notes scanned: fully English, `Russian = English
  gloss`, `Russian verb → form`, or match-set `«Russian» letter`).
- Exercise numbering 1–150 continuous (130 individually numbered +
  5 matching ranges of 4: 25–28, 39–42, 57–60, 75–78, 141–144).
  Answers in the P8 key agree with the stems throughout (spot-verified
  across all sections; p8 compare is CLEAN).
- Weekdays verified with `date -d`: 14 Dec 2026 Monday, 15 Dec
  Tuesday, 17 Dec Thursday, 18 Dec Friday, 19 Dec Saturday, 20 Dec
  Sunday, 30 Dec Wednesday, 11 Jan 2027 Monday — all weekday claims
  agree (ex. 113 `Monday 14 December`; P6 calendar 14 пн–20 вс with
  19–20 highlighted as weekend; P8 model text Thu 17 / Fri 18 /
  Sat 19 / Sun 20 Dec).
- Model text (P8 §H): exactly **86 words** by count; ex. 150
  key/note `(Open task; model text below)` / `See the model text in
  section H of this page (86 words)` correct.
- P6 chart bars 34/27/21/18 sum to 100; ex. 86 (27%) and ex. 87
  (18%) agree with the chart; ex. 83 (2 days off) and ex. 84
  (5 working days) agree with the calendar. Chart disclaimer is
  Russian kept + English appended, labelled practice data.
- P7 phrases box: 8 quotes verbatim from their articles, page tags
  1, 1, 2, 3, 4, 4, 5, 6 — verified against the article text on each
  page (also covered by checks.py golden quotes ×2).
- Ex. 125 (`Trusova is the only Russian woman in the GP final`):
  sourced in the core's own independent proofread round 4
  (Sport-Express / Vedomosti / MK / TASS: Trusova the only Russian
  qualifier; final 10–13 Dec, Chongqing). Settled core fact.
- TO-FILL ×10, verbatim, none filled (9 with colon + 1 bare
  `[TO-FILL]` tournament-results slot in the First Channel Cup
  table) — same count in core and edition text exports.
- ABSTRACT.txt: English, one line, practice framing (`…150
  exercises for English-speaking learners of Russian`), VOL.8,
  17 December, levels A2–B2 — correct, no ASCII double quotes.

## 8. Visual inspection — all 8 cards

Viewed each rendered card in full (shipped `cards/`, verified
byte-identical to my fresh render):

- **P1**: masthead, headline, lead, TRY IT NOW, IN THE NEWS, THIS
  ISSUE, THE WORD, St Basil's photo with caption + CC0 credit,
  weather TO-FILL, IN BRIEF, QUICK QUIZ, footer. Clean.
- **P2**: feature, dates rail, OVER TO YOU, rink-pavilion photo
  (red building — matches its caption), WORDS OF THE WEEK,
  exercises A–D. Clean.
- **P3**: feature, gloss notes, short-list rails, exercises A–D.
  Clean.
- **P4**: feature, KORNEV / OVECHKIN rails, First Channel Cup +
  KHL tables with TO-FILL scores, closing para, exercises A–D.
  Clean.
- **P5**: feature, film rails, exercises A–D; ex. 82 legible just
  above the footer, no contact. The `«ПРОСТОКВАШИНО»: КТО ЕСТЬ
  КТО` title runs past its cream box (see §5, inherited).
  Otherwise clean.
- **P6**: the new sentence reads cleanly at the end of paragraph 1
  over 3 lines, no overflow, no overlap, no orphan; gloss box,
  calendar (19–20 highlighted), FOR & AGAINST, day-by-day strip,
  practice chart with bilingual disclaimer, exercises A–C all in
  place. Clean.
- **P7**: three language columns, Pushkin portrait (Kiprensky 1827)
  with caption + PD credit, ERROR CLINIC, WORD OF THE WEEK,
  readers' letters + disclosure, SENTENCES OF THE WEEK, NEXT ISSUE
  band. Clean.
- **P8**: test A–H, model text, ANSWER KEY by page (all 150),
  Morozko illustration (Bilibin) with caption, footer. The last key
  line sits clear of the footer. Clean.
- No watermark, no wrong image, no caption mismatch, no orphan
  line, no clipped text, no overlap on any page.

## 9. Reader-facing surface

- No internal labels/codes/week numbers in the text export or PDF
  text: `2026-w51` / `W51` / `cover` / `TODO` / `FIXME` /
  `proofread` all 0× (also 0× in the SVG text per checks.py).
- Title (first line of the text export): `VOL.8 · Russian text ·
  English explanations` — contains no masthead name.
- Explanations fully in English (reader native); target text fully
  in Russian. Pairing visibly badged: top strip `КАЖДУЮ НЕДЕЛЮ
  ПО-РУССКИ　TEXT IN RUSSIAN　EXPLANATIONS IN ENGLISH` + footer
  `Lucerna RUSSIAN WEEKLY VOL.8　Russian text　English
  explanations`, on all 8 pages.
- 8 pages; 150 exercises; VOL.8 throughout (masthead, footer,
  page lines `Page N of 8` ×1 each).

## Observations (not defects, not counted)

- O1 — P5 title overflow +40.3 px: inherited from core, identical
  shape (see §5). Visible on the card, not clipped, overlaps
  nothing. Observe only.
- O2 — P1 `В ЭТОМ НОМЕРЕ` line `Стр. 8 Тест и все ответы все`:
  the trailing `все` is the core issue-list tuple's level field,
  byte-identical target text inherited from the core (verified in
  `core-ru/2026-w51-ru-core.text.md:64`). Observe only.
- O3 — P5 ex. 82 descenders reach PNG row 2561, 1 px past the 2560
  guide (baseline 2557.225 inside the guide; flow bottom 2580).
  Normal descender extent. Observe only.
- O4 — P1 [BODY] +16.7 px observe (`2026 `): inherited from core.
  Observe only.

## Notes on method

- No commit, no push, no edition files modified (report file only);
  `git status` shows the edition dir as untracked, no tracked file
  touched. All builds/renders ran in scratch copies; the render lock
  was taken with owner.txt and released after use.
- `gates.py` is W47-nl hardcoded and not applicable to this edition;
  its constituent gates were run individually above, which is the
  same coverage round 1 used.

**Verdict: FINAL — 0 issues.**
