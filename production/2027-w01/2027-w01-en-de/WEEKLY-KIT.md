# WEEKLY-KIT — 2027-w01-en-de (VOL.11)

## Spec

- Target: en (English). Explanation layer: German (all Hinweise,
  glosses, exercise instructions, captions, furniture, answer notes).
- Issue week: Monday, January 4 – Sunday, January 10, 2027. VOL.11.
  Press day Monday, December 28, 2026 (stated on P6, core).
- 8 pages, A2→B2 ramp. 150 exercises, continuous 1–150
  (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39;
  A2 60 / B1 68 / B2 22). Answers registry-generated on P8,
  76 with short German notes (p8.py measured).
- Headline (core, unchanged): "The First Monday". Word of week: term.
- Model writing text: 92 words (core, unchanged).

## Core (read-only, FINAL)

- `/home/hatch/workspace/weekly-git/production/2027-w01/core-en/`
  FINAL per proofread-round3-independent.md (zero findings).
- Core text 51,796 B sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
- Core print 733,808 B sha256 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7
- Core web 340,613 B sha256 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46
- Core ABSTRACT 425 B sha256 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
- All four re-hashed 2026-12-28 by continuation agent, match.
- Trend/fact sources: core KIT + `hidden_files/w01/trend-en.md`
  (searched 2026-12-28; weekdays `date -d` Europe/London,
  re-verified by continuation agent). No new facts added in fan-out.

## Contents (core unchanged; German explanation layer)

- P1 Front — "The First Monday"; searches chart (practice data,
  German label); darts final TO-FILL T1; lightning quiz.
- P2 Life (A2) — "Back to School, Tree Down"; Twelfth Night /
  Epiphany; "And you?" in German, three sentences for VOL.12.
- P3 Culture (A2→B1) — Sydney Festival; five-sentence reviews.
- P4 Sport (B1) — Premier League + FA Cup; Boxing Day scores;
  darts TO-FILL T1, FA Cup results TO-FILL T2.
- P5 Youth (B1) — World Junior hockey (medal results TO-FILL T3),
  United Cup final.
- P6 Deep (B2) — Pink Test / Jane McGrath Day; Melbourne state at
  press, result TO-FILL T5; Honours 2027 box TO-FILL T4.
- P7 Language — term/tie/service, will, two tenses, passive,
  if+would; 8 golden sentences verbatim (German page attributions);
  Readers' Corner + example-letter disclosure in German, no real
  letters, rolled to VOL.12; VOL.12 preview.
- P8 Test — cloze/MCQ/reading/sentences/paraphrase/matching/
  dialogue/writing (model 92 words) + registry answers with
  German notes.

## Images (core set, licence-checked in core KIT)

- assets/scg.jpg PD (unknown author); edinburgh.jpg PD (George
  Washington Wilson); sydney.jpg CC0 (Dinkum); allypally.jpg CC0
  (Robert-brook); skytower.jpg CC0 (August Dominus); johnson.jpg
  PD (Sir Joshua Reynolds); lucerna-moth.svg brand asset.
- Captions translated to German; credit lines retained.

## TO-FILL (carried over from core; no answer depends on these)

- T1 Darts final winner/score — final Sun Jan 3. Boxes P1 + P4.
- T2 FA Cup third-round results Jan 8–11 — box P4.
- T3 World Junior hockey medal results — Tue Jan 5. Box P5.
- T4 New Year Honours 2027 names + total — box P6.
- T5 Melbourne Test result — ends by Wed Dec 30. Box P6.
- 6 markers total in text export (T1 ×2), same as core.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; German layer applied via scratch
`map.json` (172 [old, new, count] literal entries) + `apply_map.py`
(count-asserted, two-phase; .py sources never edited with
write/edit tools). Then:

```
run.py            # TOTAL 150, MODEL 92, zero overflow warnings
dump_reg.py       # registry 150
export text       # scratch export_text_fanout.py -> 2027-w01-en-de.text.md
# render only under tools/render.lock.d + available >= 500MB:
render.py         # cards/*.png (8) + print PDF raw
tools/webpdf.py svg/ <web-raw>
tools/flate_to_jpeg.py --quality 80 on both PDFs (raws in scratch)
```

Render record (continuation agent, 2026-12-28): first builder was
killed by a restart after build/gates/text/ABSTRACT. Continuation
queued for the render lock (two driver timeouts behind other
editions; one stale fr-de lock, pid dead >30 min, cleared by
another agent — never touched here), claimed lock atomically
2026-12-28T14:31:38Z, available 1428MB, owner.txt
`fanout-en-de-w01`; render/webpdf/flate-print/flate-web all rc 0;
own lock released after render.

## Measurements & gates

- run.py: TOTAL 150, MODEL 92 words, zero FLOW OVERFLOW /
  HEAD TOO WIDE warnings (run.log).
- dump_reg: 150; by page 10/17/18/18/18/18/12/39;
  A2 60 / B1 68 / B2 22.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added Latin strings 359 (German explanation +
  re-wrapped core lines); added CJK 23, all U+3000 furniture
  separator, no CJK text.
- p8.py extract: noted set 76 of 150; p8.py compare vs core:
  CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[150]
  (writing note translated).
- occlusion_audit.py svg/: selftest OK (all classes fired),
  0 flags.
- boxtitle_check: 30 titles, 261 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (209 OBSERVE).
- pdftotext print vs web: byte-identical, 49,604 bytes each (>0);
  flate_to_jpeg q80 text byte-identical to raws on both PDFs.
- pdfinfo: 8 pages both, 1462.5×2025 pt. pdffonts web: all
  embedded (Newsreader, UnifrakturMaguntia, Noto Serif/Sans CJK SC
  subsets for the U+3000 separator), emb=yes throughout.
- P8 answers last baseline y=2558.78 (SVG units, footer excluded);
  minimum P8 font size 15 SVG units = 11.25 pt.
- 8 cards inspected visually: clean (see proofread-round1.md).

## Proofread record

Builder self-check round 1 complete (proofread-round1.md): full
German layer vs core, all answers, 8 cards, dates, TO-FILL;
zero defects, no source changes by continuation agent.
**Not self-certified FINAL** — independent proofread still required.

Fix after independent round 2 (2026-12-28, see FIX-LOG.md): German
gender/number, snooker tournament is singular neuter "das Masters" —
P4 caption now "Das Masters im Snooker öffnet hier am Sonntag,
10. Januar." and Q50 note "das Masters lädt sechzehn ein"
(content34.py only, explanation layer; core untouched). Scratch
re-run of run.py (only p4-sport.svg changed), registry + text export
regenerated, all gates re-run green (occlusion 0 flags; boxtitle
30/261 0/0/0; spill 46 boxes 0 SPILL; p8 CLEAN 76=76 keydiff=[150];
freeze baseline 8/8, diff added Latin 359 / CJK 23 all U+3000;
pdftotext print=web=raws 49,604 B byte-identical), re-rendered
under render lock (owner fix-en-de-masters-w01, avail 834MB,
2026-12-28T14:58:08Z, own lock released) with flate_to_jpeg q80 on
both PDFs, 8 cards re-inspected clean. TO-FILL 6 markers retained.
Fresh full independent round still required (SOP §8.4).

Core Q115 sync fix (2026-12-28, see FIX-LOG.md): P8 cloze Q115
"the crowd (115)__ pink" key wear -> wears, German note
"wear = Plural" -> "wears = dritte Person" (content8.py only;
consistent with P7 Q110 "crowd steht mit wears"). Core SHA above
updated to the fixed core-en (text 22b450cb...). Only p8-test.svg
changed; run.py TOTAL 150 / MODEL 92, zero overflow warnings;
registry 150 (10/17/18/18/18/18/12/39; A2 60/B1 68/B2 22);
occlusion 0 flags; boxtitle 30/261 0/0/0; spill 46 boxes 0 SPILL;
p8.py compare vs fixed core CLEAN 76=76 keydiff=[150];
re-rendered under render lock (owner fix-en-de-q115-w01, avail
1366MB, 2026-12-28T16:21:06Z, own lock released), flate_to_jpeg
q80 both PDFs; pdftotext print=web=raws 49,613 B byte-identical;
pdfinfo 8 pages both; P8 card inspected, Q115 reads wears.
TO-FILL 6 markers retained. Fresh independent round still required.

## Final files (SHA-256 / bytes)

- 2027-w01-en-de.text.md — 61,866 B — sha256 cabe5858923c1cb1921923e0c6dc1ea8f3d278c6c553a846ca3b27eb88d6ce1d
- The-Lucerna-VOL11-en-de.pdf (print) — 740,997 B — sha256 33eee3a8857199aa1f7c7095c82c70a62818c921d44a0d3141363d363436ccb3
- The-Lucerna-VOL11-en-de.web.pdf (web) — 347,776 B — sha256 6c3a93973365cb49d3e197c2bcdec11bf21873a59de75fbb1281e1285d766c15
- ABSTRACT.txt — 542 B — sha256 8a79e20c4e9db86e11709083547de354018587852adb2a5e3e9d5a2046a8a844
  (German, single line, no ASCII double quotes)

## Not done

- No insert, commit, push, index.json (coordinator's job).
- TO-FILL T1–T5 not filled (results unknown at press).
- Independent proofread not done (by design).
- Scratch not cleaned (coordinator's job).
