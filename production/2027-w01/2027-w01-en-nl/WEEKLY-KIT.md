# WEEKLY-KIT — 2027-w01-en-nl (VOL.11)

## Spec

- Target: en (English). Explanation layer: Dutch (all opmerkingen,
  glosses, exercise instructions, captions, furniture, answer notes).
- Issue week: Monday, January 4 – Sunday, January 10, 2027. VOL.11.
  Press day Monday, December 28, 2026 (stated on P6, core).
- 8 pages, A2→B2 ramp. 150 exercises, continuous 1–150
  (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39;
  A2 60 / B1 68 / B2 22). Answers registry-generated on P8,
  76 with short Dutch notes (p8.py measured).
- Headline (core, unchanged): "The First Monday". Word of week: term.
- Model writing text: 92 words (core, unchanged).

## Core (read-only, FINAL)

- `/home/hatch/workspace/weekly-git/production/2027-w01/core-en/`
- Core text 51,796 B sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
- Core print 733,808 B sha256 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7
- Core web 340,613 B sha256 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46
- Core ABSTRACT 425 B sha256 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
- All four re-hashed 2026-12-28 by builder, match core KIT.
  Q115 key wears (note: wears = derde persoon), consistent with
  P7 Q110 crowd staat met wears.
- Trend/fact sources: core KIT + `hidden_files/w01/trend-en.md`
  (searched 2026-12-28; weekdays `date -d` Europe/London,
  re-verified by builder). No new facts added in fan-out.

## Contents (core unchanged; Dutch explanation layer)

- P1 Front — "The First Monday"; searches chart (practice data,
  Dutch label); darts final TO-FILL T1; lightning quiz.
- P2 Life (A2) — "Back to School, Tree Down"; Twelfth Night /
  Epiphany; "And you?" in Dutch, three sentences for VOL.12.
- P3 Culture (A2→B1) — Sydney Festival; five-sentence reviews.
- P4 Sport (B1) — Premier League + FA Cup; Boxing Day scores;
  darts TO-FILL T1, FA Cup results TO-FILL T2.
- P5 Youth (B1) — World Junior hockey (medal results TO-FILL T3),
  United Cup final.
- P6 Deep (B2) — Pink Test / Jane McGrath Day; Melbourne state at
  press, result TO-FILL T5; Honours 2027 box TO-FILL T4.
- P7 Language — term/tie/service, will, two tenses, passive,
  if+would; 8 golden sentences verbatim (Dutch page attributions);
  Readers' Corner + example-letter disclosure in Dutch, no real
  letters, rolled to VOL.12; VOL.12 preview.
- P8 Test — cloze/MCQ/reading/sentences/paraphrase/matching/
  dialogue/writing (model 92 words) + registry answers with
  Dutch notes.

## Images (core set, licence-checked in core KIT)

- assets/scg.jpg PD (unknown author); edinburgh.jpg PD (George
  Washington Wilson); sydney.jpg CC0 (Dinkum); allypally.jpg CC0
  (Robert-brook); skytower.jpg CC0 (August Dominus); johnson.jpg
  PD (Sir Joshua Reynolds); lucerna-moth.svg brand asset.
- Captions translated to Dutch; credit lines retained.

## TO-FILL (carried over from core; no answer depends on these)

- T1 Darts final winner/score — final Sun Jan 3. Boxes P1 + P4.
- T2 FA Cup third-round results Jan 8–11 — box P4.
- T3 World Junior hockey medal results — Tue Jan 5. Box P5.
- T4 New Year Honours 2027 names + total — box P6.
- T5 Melbourne Test result — ends by Wed Dec 30. Box P6.
- 6 markers total in text export (T1 ×2), same as core.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; Dutch layer applied via scratch
`map.json` (173 [old, new, count] literal entries) + `apply_map.py`
(count-asserted, two-phase; .py sources never edited with
write/edit tools). Then:

```
dump_reg.py       # run build + registry 150 (TOTAL 150, MODEL 92)
export text       # scratch export_text_fanout.py -> 2027-w01-en-nl.text.md
# render only under tools/render.lock.d + available >= 500MB:
render.py         # cards/*.png (8) + print PDF raw
tools/webpdf.py svg/ <web-raw>
tools/flate_to_jpeg.py --quality 80 on both PDFs (raws in scratch)
```

Render record (builder, 2026-12-28): queued for the render lock
behind other editions (others' locks never touched), claimed lock
atomically 2026-12-28T17:50:03Z, available 1623MB, owner.txt
`fanout-en-nl-w01`; render/webpdf/flate-print/flate-web all rc 0;
own lock released after render.

## Measurements & gates

- run build: TOTAL 150, MODEL 92 words, zero FLOW OVERFLOW /
  HEAD TOO WIDE warnings (dump_reg.log).
- dump_reg: 150; by page 10/17/18/18/18/18/12/39;
  A2 60 / B1 68 / B2 22.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added Latin strings 355 (Dutch explanation +
  re-wrapped core lines); added CJK 21, all U+3000 furniture
  separator, no CJK text.
- p8.py extract: noted set 76 of 150; p8.py compare vs core:
  CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[150]
  (writing note translated). First compare was SHORT missing=[48]
  because the note "32 bekerwedstr." wrapped across the P8 answer
  column break; shortened to "32 duels" (4 places, explanation
  layer only), rebuilt, compare CLEAN 76=76.
- occlusion_audit.py svg/: selftest OK (all classes fired),
  0 flags.
- boxtitle_check: 30 titles, 261 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (212 OBSERVE).
- pdftotext print vs web: byte-identical, 49,429 bytes each (>0);
  flate_to_jpeg q80 text byte-identical to raws on both PDFs.
- pdfinfo: 8 pages both, 1462.5×2025 pt. pdffonts web: all
  embedded (Newsreader, UnifrakturMaguntia, Noto Serif/Sans CJK SC
  subsets for the U+3000 separator), emb=yes throughout.
- P8 answers last baseline y=2558.78 (SVG units, footer excluded);
  minimum P8 font size 15 SVG units = 11.25 pt.
- 8 cards inspected visually: clean (see proofread-round1.md).

## Proofread record

Builder self-check round 1 complete (proofread-round1.md): full
Dutch layer vs core, all answers, 8 cards, dates, TO-FILL;
zero defects after the Q48 note shortening above.
**Not self-certified FINAL** — independent proofread still required.
Round-2 independent proofread (proofread-round2-independent.md)
found 4 problems + 1 ambiguity; all fixed 2026-12-28, see
FIX-LOG.md. A fresh independent proofread round is required.

## Final files (SHA-256 / bytes)

- 2027-w01-en-nl.text.md — 60,317 B — sha256 a6db5e8eed876be41039bfc7ae3fa7361d434e7678fb457840877895ff239c75
- The-Lucerna-VOL11-en-nl.pdf (print) — 737,969 B — sha256 4ff3c4a9444708984a9b392c01776441ffd2baecaa949ac08c9e2ee427607c2e
- The-Lucerna-VOL11-en-nl.web.pdf (web) — 344,779 B — sha256 45c2b489f9f8a95d437995d20b992f9fcf6a8d73947814ce2e84de521e7eceb1
- ABSTRACT.txt — 528 B — sha256 600aba536b1dba2214d0095586d6a322cc41edd2e7d36a17643f6891dd34a925
  (Dutch, single line, no ASCII double quotes)

## Not done

- No insert, commit, push, index.json (coordinator's job).
- TO-FILL T1–T5 not filled (results unknown at press).
- Independent proofread not done (by design).
- Scratch not cleaned (coordinator's job).
