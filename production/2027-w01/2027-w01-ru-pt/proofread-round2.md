FINAL — 0 issues

# Independent proofread round 2 — 2027-w01-ru-pt (VOL.11)

Fresh independent round, skeptical pass. SOP (weekly-direct/SOP.md),
proofreader brief, WEEKLY-KIT.md, builder round1, trend-ru.md and the
ru promise line read in full before checking. No files changed except
this report; nothing published.

## Scope covered (full, no sampling)

- All visible text read page by page (text.md 922 lines + 8 cards
  viewed in full): Russian core spelling/agreement/punctuation,
  Portuguese explanation layer throughout (glosses, instructions,
  furniture, captions, answer notes, ABSTRACT) — no residual
  other-language explanation found; glossed Russian words occur in
  the body (check_core gloss fails 0); golden phrases 8, ×2 each
  (8th P7 only, as core), verbatim with Portuguese gloss + page.
- All 150 answers rechecked against stems/text/chart: numbering
  1–150 continuous, no gaps/dupes; answers 1–150 in order; by page
  10/18/18/18/18/18/12/38; model text recount 81 words (80–100
  required). Arithmetic: 28 935 − 27 093 = 1 842 (+6.8%); January
  15 workdays + 16 days off = 31; holidays 31 Dec–10 Jan = 11 days.
- Dates/weekdays re-verified with `date -d` Europe/Moscow: 4 Jan Mon,
  6 Jan Wed, 7 Jan Thu (Рождество), 8 Jan Fri, 9 Jan Sat, 10 Jan Sun,
  11 Jan Mon, 14 Jan Thu; 31 Dec 2026 Thu. All match print, incl.
  P6 calendar strip (пн–вс) and P8 reading/model weekdays.
- Facts cross-checked against trend-ru.md sources (not KIT alone):
  Vologda programme/closing 9 Jan 19:00, Moscow festival to 10 Jan,
  VDNKh night skating 6–7 Jan to 03:00 / 1000 ₽, Gorky Park
  1200/1500 ₽, four family films from 1 Jan + «Грузовички» 4 Jan,
  KHL fixtures 4/5/8/10 Jan, tickets from 350 ₽, МРОТ 28 935 ₽,
  прожиточный минимум 20 227 / 22 047 / 17 395 / 19 620 ₽, pensions
  +6.8% 1 Feb / +3.3% 1 Apr planned, utilities 1 July. No
  international politics. Promises kept: Рождество 7 Jan, Vologda
  closing 9 Jan, holidays to 10 Jan, return 11 Jan, Старый Новый год
  14 Jan preview (P7), skating + games/«Алиса» reader solicitations
  renewed (P2/P5), no real letters claimed (P7 disclosure present).
- 8 cards viewed: no overflow, overlap, footer intrusion or clipped
  text; photos match captions/credits (St Basil's CC0 P1, Bolotnaya
  rink CC0 P2, Bilibin «Morozko» 1932 public domain P7+P8); P6 chart
  bars/labels match the four printed figures; P8 Morozko image and
  caption fit above the footer.

## Mechanical gates re-run by me

- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 80 titles, 792 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 34 boxes, **0 SPILL**.
- p8.py compare vs core: **CLEAN**, missing=[] extra_count=0
  uncertain=[] keydiff=[], 150/150 noted both sides.
- freeze.py diff core-vs-edition: added CJK only U+3000 ×51 total
  (per adjudication, legal); added Latin 436 strings = Portuguese
  explanation layer.
- check_core.py: golden BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0.
- pdftotext print vs web: byte-identical, 61,809 B each; both PDFs
  8 pages, 1462.5×2025 pt. Web JPEG q90 applied per adjudication
  (q80 render diff 0.000533 over gate) — not a defect.
- TO-FILL exactly 6, matching KIT list (P2 transport; P3 box office;
  P4 scores ×3 + weather/ice ×1), by design per adjudication — does
  not block FINAL.

## SHA re-verification (all match assignment + KIT)

- Core ru text: `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e` ✓
- Text 67,045 B: `f831045e44a8b728d3ad630e281db882aece1e957ad5b3f64fa9198f440e74f0` ✓
- Print 571,806 B: `1ef6fe3a0d6b44d484dfcffc39d7e4d09fda7b8728098da7a440dc3040b344e6` ✓
- Web 636,936 B: `ef695c4e441d5f0f74c34fa00405d1962944a184bf9e603d73ede8cb060df515` ✓
- ABSTRACT 491 B: `71d92441139f842affada17212575ac64897a03eac5d206bb7315a59cb6f57c0` ✓
  (Portuguese, one line, no ASCII double quotes, 150 exercícios /
  A2–B2 / real topics named.)

Verdict: whole round zero issues — FINAL.
