# WEEKLY-KIT — 2027-w01-en-pt (VOL.11)

## Spec
- Target: en (English). Explanation layer: Portuguese (PT-PT, native;
  all notes, glosses, exercise instructions, captions, furniture,
  answer notes).
- Issue week: Monday, January 4 – Sunday, January 10, 2027. VOL.11.
  Press day Monday, December 28, 2026 (stated on P6, core).
- 8 pages, A2→B2 ramp. 150 exercises, continuous 1–150
  (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39;
  A2 60 / B1 68 / B2 22). Answers registry-generated on P8,
  76 with short Portuguese notes (p8.py measured).
- Headline (core, unchanged): "The First Monday". Word of week: term.
- Model writing text: 92 words (core, unchanged).

## Core (read-only, FINAL)
- /home/hatch/workspace/weekly-git/production/2027-w01/core-en/
- Core text 51,796 B sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
- Core print 733,808 B sha256 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7
- Core web 340,613 B sha256 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46
- Core ABSTRACT 425 B sha256 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
- All four re-hashed 2026-12-28 by builder, match. Q115 key wears
  (note: wears = terceira pessoa), consistent with P7 Q110.
- Trend/fact sources: core KIT + hidden_files/w01/trend-en.md
  (weekdays date -d verified: 2027-01-04 Monday, 2027-01-10 Sunday).
  No new facts added in fan-out. Reference edition: 2027-w01-en-de.

## Contents (core unchanged; Portuguese explanation layer)
- P1 Front — "The First Monday"; searches chart (practice data,
  Portuguese label); darts final TO-FILL T1; lightning quiz.
- P2 Life (A2) — "Back to School, Tree Down"; Twelfth Night /
  Epiphany; "And you?" in Portuguese, three sentences for VOL.12.
- P3 Culture (A2→B1) — Sydney Festival; five-sentence reviews.
- P4 Sport (B1) — Premier League + FA Cup; Boxing Day scores;
  darts TO-FILL T1, FA Cup results TO-FILL T2.
- P5 Youth (B1) — World Junior hockey (medal results TO-FILL T3),
  United Cup final.
- P6 Deep (B2) — Pink Test / Jane McGrath Day; Melbourne state at
  press, result TO-FILL T5; Honours 2027 box TO-FILL T4.
- P7 Language — term/tie/service, will, two tenses, passive,
  if+would; 8 golden sentences verbatim (Portuguese page
  attributions); Readers' Corner + example-letter disclosure in
  Portuguese, no real letters, rolled to VOL.12; VOL.12 preview.
- P8 Test — cloze/MCQ/reading/sentences/paraphrase/matching/
  dialogue/writing (model 92 words) + registry answers with
  Portuguese notes.

## Images (core set, licence-checked in core KIT)
- assets/scg.jpg PD (unknown author); edinburgh.jpg PD (George
  Washington Wilson); sydney.jpg CC0 (Dinkum); allypally.jpg CC0
  (Robert-brook); skytower.jpg CC0 (August Dominus); johnson.jpg
  PD (Sir Joshua Reynolds); lucerna-moth.svg brand asset.
- Captions translated to Portuguese; credit lines retained.

## TO-FILL (carried over from core; no answer depends on these)
- T1 Darts final winner/score — final Sun Jan 3. Boxes P1 + P4.
- T2 FA Cup third-round results Jan 8–11 — box P4.
- T3 World Junior hockey medal results — Tue Jan 5. Box P5.
- T4 New Year Honours 2027 names + total — box P6.
- T5 Melbourne Test result — ends by Wed Dec 30. Box P6.
- 6 markers total in text export and print text (T1 x2), same as core.

## Build reproduction
Python: /home/hatch/workspace/weekly-git/tools/venv/bin/python.
Core copied to edition dir; Portuguese layer applied via scratch
map.json (172 [old, new, count] literal entries, en-de map order,
Q115 old string updated to wears) + apply_map.py (count-asserted,
two-phase; .py sources never edited with write/edit tools). Then:
run.py (TOTAL 150, MODEL 92, zero overflow warnings);
dump_reg.py (registry 150); export text (scratch
export_text_fanout.py -> 2027-w01-en-pt.text.md);
render only under tools/render.lock.d + available >= 500MB:
render.py (cards/*.png 8 + print PDF raw);
tools/webpdf.py svg/ <web-raw>;
tools/flate_to_jpeg.py --quality 80 on both PDFs (raws in scratch).
Render record 2026-12-28: lock claimed after 254 polls,
owner fanout-en-pt-w01, avail 2004MB; render/webpdf/flate-print/
flate-web all rc 0; own lock released after render.
One fix during build: Q48 note shortened "32 jogos da taça" ->
"32 jogos" (all 4 occurrences) after p8.py SHORT missing=[48]
(note wrapped off the answer line); rebuilt, all gates re-run.

## Measurements & gates
- run.py: TOTAL 150, MODEL 92 words, zero FLOW OVERFLOW /
  HEAD TOO WIDE warnings (run.log).
- dump_reg: 150; by page 10/17/18/18/18/18/12/39;
  A2 60 / B1 68 / B2 22.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added Latin strings 329 (Portuguese explanation +
  re-wrapped core lines); added CJK 11, all U+3000 furniture
  separator, no CJK text.
- p8.py compare vs core: CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[150] (writing note translated); 76=76 noted.
- occlusion_audit.py svg/: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 30 titles, 247 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (205 OBSERVE).
- pdftotext print vs web: byte-identical, 49,490 bytes each (>0);
  flate_to_jpeg q80 text byte-identical to raws on both PDFs.
- pdfinfo: 8 pages both, 1462.5x2025 pt. pdffonts web: all
  embedded (Newsreader, UnifrakturMaguntia, Noto Serif/Sans CJK SC
  subsets for the U+3000 separator), emb=yes throughout.
- P8 answers last baseline y=2558.78 (SVG units, footer excluded);
  minimum P8 font size 15 SVG units = 11.25 pt.
- 8 cards inspected visually (2 contact sheets): clean.

## Proofread record
Builder self-check round 1 complete (proofread-round1.md): full
Portuguese layer vs core, all answers, 8 cards, dates, TO-FILL;
zero defects after the Q48 note fix above.
Independent round 2 (proofread-round2-independent.md): 2 problems,
both fixed 2026-12-28 (FIX-LOG.md); fresh independent round still
required before FINAL.

## Final files (SHA-256 / bytes)
- 2027-w01-en-pt.text.md — 61,723 B — sha256 c612e2a6c1d5113a3c4c328ce90dd55ad34b8f896345c5308750424dc69d76d5
- The-Lucerna-VOL11-en-pt.pdf (print) — 744,663 B — sha256 3b43d2c03270119e61a0301c440a35715146131faa9529cdc8d9d2c917c8a022
- The-Lucerna-VOL11-en-pt.web.pdf (web) — 351,446 B — sha256 116d10966b24b82d2ef7b5cc897fb7d427cae334a0d685a0810a2de818cad1de
- ABSTRACT.txt — 536 B — sha256 cf479ef2c39be119c23a3b46c79f24b822ca986b1c090903b414817616431ce1
  (Portuguese, single line, no ASCII double quotes)

## Not done
- No insert, commit, push, index.json (coordinator's job).
- TO-FILL T1–T5 not filled (results unknown at press).
- Independent proofread not done (by design).
- Scratch not cleaned (coordinator's job).
