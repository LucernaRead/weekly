# WEEKLY-KIT — 2027-w01-en-fr (VOL.11)

## Spec

- Target: en (English). Explanation layer: French (all notes,
  glosses, exercise instructions, captions, furniture, answer notes).
- Issue week: Monday, January 4 – Sunday, January 10, 2027. VOL.11.
  Press day Monday, December 28, 2026 (stated on P6, core).
- 8 pages, A2→B2 ramp. 150 exercises, continuous 1–150
  (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39;
  A2 60 / B1 68 / B2 22). Answers registry-generated on P8,
  76 with short French notes (p8.py measured).
- Headline (core, unchanged): "The First Monday". Word of week: term.
- Model writing text: 92 words (core, unchanged).

## Core (read-only, FINAL)

- `/home/hatch/workspace/weekly-git/production/2027-w01/core-en/`
  FINAL per proofread-round3-independent.md (zero findings).
- Core text 51,796 B sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
- Core print 733,808 B sha256 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7
- Core web 340,613 B sha256 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46
- Core ABSTRACT 425 B sha256 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
- All four re-hashed 2026-12-28 after core Q115 fix sync, match
  core KIT / core FIX-LOG round 2.
- Trend/fact sources: core KIT + `hidden_files/w01/trend-en.md`
  (searched 2026-12-28; weekdays `date -d` Europe/London,
  re-verified by continuation agent). No new facts added in fan-out.

## Contents (core unchanged; French explanation layer)

- P1 Front — "The First Monday"; searches chart (practice data,
  French label); darts final TO-FILL T1; lightning quiz.
- P2 Life (A2) — "Back to School, Tree Down"; Twelfth Night /
  Epiphany; "And you?" in French, three sentences for VOL.12.
- P3 Culture (A2→B1) — Sydney Festival; five-sentence reviews.
- P4 Sport (B1) — Premier League + FA Cup; Boxing Day scores;
  darts TO-FILL T1, FA Cup results TO-FILL T2.
- P5 Youth (B1) — World Junior hockey (medal results TO-FILL T3),
  United Cup final.
- P6 Deep (B2) — Pink Test / Jane McGrath Day; Melbourne state at
  press, result TO-FILL T5; Honours 2027 box TO-FILL T4.
- P7 Language — term/tie/service, will, two tenses, passive,
  if+would; 8 golden sentences verbatim (French page attributions);
  Readers' Corner + example-letter disclosure in French, no real
  letters, rolled to VOL.12; VOL.12 preview.
- P8 Test — cloze/MCQ/reading/sentences/paraphrase/matching/
  dialogue/writing (model 92 words) + registry answers with
  French notes.

## Images (core set, licence-checked in core KIT)

- assets/scg.jpg PD (unknown author); edinburgh.jpg PD (George
  Washington Wilson); sydney.jpg CC0 (Dinkum); allypally.jpg CC0
  (Robert-brook); skytower.jpg CC0 (August Dominus); johnson.jpg
  PD (Sir Joshua Reynolds); lucerna-moth.svg brand asset.
- Captions translated to French; credit lines retained.

## TO-FILL (carried over from core; no answer depends on these)

- T1 Darts final winner/score — final Sun Jan 3. Boxes P1 + P4.
- T2 FA Cup third-round results Jan 8–11 — box P4.
- T3 World Junior hockey medal results — Tue Jan 5. Box P5.
- T4 New Year Honours 2027 names + total — box P6.
- T5 Melbourne Test result — ends by Wed Dec 30. Box P6.
- 6 markers total in text export (T1 ×2), same as core.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; French layer applied via scratch
`map.json` (171 [old, new, count] literal entries) + `apply_map.py`
(count-asserted, two-phase; .py sources never edited with
write/edit tools). Then:

```
run.py            # TOTAL 150, MODEL 92, zero overflow warnings
dump_reg.py       # registry 150
export text       # scratch export_text_fanout.py -> 2027-w01-en-fr.text.md
# render only under tools/render.lock.d + available >= 500MB:
render.py         # cards/*.png (8) + print PDF raw
tools/webpdf.py svg/ <web-raw>
tools/flate_to_jpeg.py --quality 80 on both PDFs (raws in scratch)
```

Render record (continuation agent, 2026-12-28): first builder left
build/gates/text/ABSTRACT done, no PDFs/cards. Continuation queued
for the render lock (one 20-min timeout at 5s polling, then 0.2s
tight polling; others' locks never touched), claimed lock atomically
2026-12-28T16:02:03Z, available 2812MB, owner.txt
`fanout-en-fr-w01`; render/webpdf/flate-print/flate-web all rc 0;
own lock released after render.

## Measurements & gates

- run.py: TOTAL 150, MODEL 92 words, zero FLOW OVERFLOW /
  HEAD TOO WIDE warnings (dump_reg.log).
- dump_reg: 150; by page 10/17/18/18/18/18/12/39;
  A2 60 / B1 68 / B2 22.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added Latin strings 330 (French explanation +
  re-wrapped core lines); added CJK 8, all U+3000 furniture
  separator, no CJK text.
- p8.py extract: noted set 76 of 150; p8.py compare vs core:
  CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[150]
  (writing note translated). Re-run by continuation: same.
- occlusion_audit.py svg/: selftest OK (all classes fired),
  0 flags. Re-run by continuation: 0 flags.
- boxtitle_check: 30 titles, 246 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (205 OBSERVE).
- pdftotext print vs web: byte-identical, 49,663 bytes each (>0)
  (after Q115 fix; was 49,649);
  flate_to_jpeg q80 text byte-identical to raws on both PDFs.
- pdfinfo: 8 pages both, 1462.5×2025 pt. pdffonts web: all
  embedded (Newsreader, UnifrakturMaguntia, Noto Serif/Sans CJK SC
  subsets for the U+3000 separator), emb=yes throughout.
- P8 answers last baseline y=2558.78 (SVG units, footer excluded);
  minimum P8 font size 15 SVG units = 11.25 pt.
- 8 cards inspected visually: clean (see proofread-round1.md).

## Proofread record

Q115 sync fix (2026-12-28, FIX-LOG.md): core-en fix round 2
corrected P8 cloze Q115 key wear -> wears; this edition synced
only that key + French note (wears = troisième personne),
rebuilt/re-rendered, all gates re-run green. Builder self-check
only — not FINAL.

Builder self-check round 1 complete (proofread-round1.md): full
French layer vs core, all answers, 8 cards, dates, TO-FILL;
zero defects, no source changes by continuation agent.
**Not self-certified FINAL** — independent proofread still required.

## Final files (SHA-256 / bytes)

- 2027-w01-en-fr.text.md — 61,624 B — sha256 31acdddded3b9876ab70399863ec15752df843fb6acb82931a67e023bfe02fe1
- The-Lucerna-VOL11-en-fr.pdf (print) — 741,513 B — sha256 a2d32194a502e6d9f3f6a6640b62225a4f51af9ad208f35421919511e489b50c
- The-Lucerna-VOL11-en-fr.web.pdf (web) — 348,322 B — sha256 50aabdd2a5e15c0dc9a69fb0eaf95b301e2b78235afc059601e26f8e080a5fc7
- ABSTRACT.txt — 535 B — sha256 35604ed29203f986eecac502683417ba7689207e8c96d50e3a9dfc9454e6b932
  (French, single line, no ASCII double quotes)

## Not done

- No insert, commit, push, index.json (coordinator's job).
- TO-FILL T1–T5 not filled (results unknown at press).
- Independent proofread not done (by design).
- Scratch not cleaned (coordinator's job).
