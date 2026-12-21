FINAL

# Independent proofread round 2 — 2026-w53-ru-en (VOL.10)

Whole-round independent proofread: zero findings. Russian target text is
frozen from core-ru; the explanation layer is English. No source files were
changed by this proofread; no git or publishing action was taken.

## Four SHA — all match the builder's claim and the KIT

- text `2026-w53-ru-en.text.md`: 70,057 B,
  sha256 `8cf0455b122cf82a430f6a3a92b30166a8a410773fba2b081bfc4811946ba35e` ✓
- print `Lucerna-VOL10-ru-en.pdf`: 570,760 B, 8 pages,
  sha256 `0d007bcc95a6e7c04be47b765f6003f77cafe7885e0aa765ea098d0ebc01865d` ✓
- web `Lucerna-VOL10-ru-en.web.pdf`: 596,394 B, 8 pages,
  sha256 `77f81b75c41a6411ad8c75967e8bf37c419e08a3470b24fb6db75676a6a6abac` ✓
- `ABSTRACT.txt`: 513 B,
  sha256 `ee4d5c0374ab3175c51276f1aa1870cccb5693126e9c166c8ca957cbf6816d07` ✓

## Freeze / fan-out gates (re-run independently)

- `freeze.py baseline` (edition self-reproduction, scratch output):
  8/8 SVGs byte-identical; shipped SVGs unchanged by the run.
- `freeze.py diff` core-ru vs edition: added CJK is only U+3000
  ideographic-space separators, 47 chars total (p1 11, p2 6, p3 4, p4 6,
  p5 4, p6 6, p7 6, p8 4) — adjudicated acceptable: they are the SOP §1.1
  full-width separators in the bilingual band/box titles, masthead badge
  and furniture, not CJK reader text. Added Latin (450 strings) is the
  English explanation layer; removed strings are the Russian explanation
  layer and re-wrapped lines.
- Russian core layer frozen: all 150 exercise stems byte-identical to
  core (extracted from both text.md files, 150/150, no differences);
  printed answer keys identical to core for #1–#149, #150 differing only
  in the translated writing label. Specifically re-checked after the
  builder's round-1 mistranslation incident: key #1 is `одиннадцать`
  (note: "eleven times midnight"); match lefts P2 #26 `31 декабря`,
  #28 `2 января`, P5 #76 `30 декабря`, P8 #141 `полночь — 00:00,
  середина ночи` — all restored Russian, verified in source, text.md
  and on the cards.
- `p8.py compare` vs core: CLEAN, core 150 noted, edition 150 noted,
  missing=[] extra_count=0 uncertain=[] keydiff=[] (150/150 note-set
  equality).
- `occlusion_audit.py svg`: selftest OK (all six planted classes fired,
  clean controls silent), 0 flags.
- `boxtitle_check.py`: 81 titles, 846 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. `spill_sweep.py`: 37 boxes, 0 SPILL (187 OBSERVE).
- `check_core.py`: golden 8 (×2, the eighth on P7 only, as core),
  golden BAD 0, gloss fails 0, orphan line-starts []; the one
  same-baseline measurement note (p1 y=1712 'полночь' vs '»', as in core)
  was viewed on the card and is clean.
- pdftotext print vs web: byte-identical, 64,154 B each (cmp clean);
  both PDFs 8 pages with a real text layer.

## Content checks

- All 150 exercises re-verified one by one against stems, articles,
  tables and chart: numbering continuous 1–150 (10/18/18/18/18/18/12/38
  by page), level badges present, keys correct, including the chart
  arithmetic (28,935 − 27,093 = 1,842 ₽ ≈ 6.8%; largest bar is the 2027
  minimum wage), the calendar counts (3 working days, 4 holiday days in
  28 Dec–3 Jan), match sets #25–28, #39–42, #57–60, #75–78, #141–144,
  and the #150 model text (89 words, as labelled).
- Weekdays verified with `date -d`, Europe/Moscow: 2026-12-28 Mon,
  12-29 Tue, 12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-04 Mon, 01-07 Thu, 01-09 Sat, 01-10 Sun, 01-11 Mon, 01-14 Thu —
  every printed weekday label (masthead, P1 banner/brief box, P2–P8
  stems, P6 calendar strip, P7 preview) agrees.
- Explanation layer is English throughout: gloss notes (`Note — …`),
  exercise instructions and type names, bylines, captions and credits,
  word-list definitions, error-clinic explanations, golden-phrase
  glosses, answers head and notes, footer (`Russian text English
  explanations`, `Page N of 8` ×8). No residual Russian explanation
  strings (`Пояснение`, `Прочитайте…`, `Вставьте…` etc. — grep zero in
  sources and SVGs). Russian that remains is the frozen core layer:
  articles, stems, keys, match lefts/rights, side-box bodies, contents,
  example letters. Gloss headwords occur in their articles
  (check_core gloss fails 0, spot-checked per page).
- Masthead badge `TEXT IN RUSSIAN　ENGLISH EXPLANATIONS` visible on P1,
  clear of the date line (card viewed).
- ABSTRACT.txt: English, single line, no ASCII double quotes; names the
  real topics (eleven midnights, four 1 January films incl.
  Cheburashka 3, Pesnya goda, 2027-metre promise run, letters to Ded
  Moroz, the train, new figures), A2–B2, 150 exercises.
- Reader letters: the two labelled editorial examples
  (`пример от редакции`) are retained with the English disclosure
  "No real letters yet: editorial examples. The promise: VOL.11.";
  no real letters invented. W52 promises carried as in core (New Year,
  Cheburashka 3, Pesnya goda, Christmas/Old New Year preview only,
  reader-letter promise renewed to VOL.11).
- TO-FILL: exactly 10, byte-identical to core's 10 markers, printed as
  in core, none filled or pre-written (text.md and extracted print text
  both count 10).
- No international politics introduced; content is domestic life,
  culture and sport as in core. No internal production semantics in the
  reader text beyond the core-printed TO-FILL markers and VOL. numbering
  (no SOP/proofread/lint/cover language).
- Images as core with credits retained and captions in English:
  P1 St Basil's in snow and P2 Bolotnaya rink pavilion (Retired
  electrician, CC0, Wikimedia Commons), P7/P8 Morozko (Ivan Bilibin
  1932, public domain, Wikimedia Commons); captions match the pictures.
- 8 cards viewed page by page (p1–p8): no overflow, overlap, footer
  intrusion or clipped text; bilingual titles fit; P8 answers complete
  and legible above the footer.

## Verdict

FINAL — one whole independent proofread round with zero findings
(SOP §8). Ready for insert by the coordinator; this proofreader made no
source changes, no commit and no publication.
