# WEEKLY-KIT — 2027-w01-en-it (VOL.11)

Fan-out edition (target=en, reader=it). 8 pages, 150 exercises, A2–B2.
Issue week Monday, January 4 – Sunday, January 10, 2027. English body
text, stems, numbers, facts and keys frozen from core-en; only the
explanation layer is Italian (tu form throughout). No insert, commit,
push or index.json change.

## Spec

- Masthead: The Lucerna; strip "Una volta a settimana　La vita vera, in
  inglese"; week line "SETTIMANA DAL 4 AL 10 GENNAIO 2027"; kicker
  "SETTIMANALE INGLESE　VOL.11　IL PRIMO LUNEDÌ"; badge "TESTI IN
  INGLESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI";
  footer "The Lucerna　SETTIMANALE INGLESE VOL.11　TESTI IN INGLESE
  SPIEGAZIONI IN ITALIANO", "Pagina {n} di 8"; gloss prefix "Nota —"
  (bridge notes "Nota:").
- Exercises: 150; by page 10/17/18/18/18/18/12/39; levels A2 60 /
  B1 68 / B2 22; types (Italian labels): Completa la frase 33, Scelta
  multipla 45, Riscrivi 16, Abbina le parole 20, Lettura del grafico 6,
  Completa la frase d'oro 8, Correggi l'errore 4, Testo a completamento
  8, Parafrasi 4, Dialogo 5, Scrittura 1. Model text 92 words.
- P8 answers: 76 with short notes; minimum font 11.25pt (PyMuPDF,
  print PDF); last text bbox y=1922.3pt of 2025pt, clear of footer.
- ABSTRACT.txt: Italian, single line, no ASCII double quotes, 458 B.

## Contents

Same as core-en (frozen): P1 "The First Monday"; P2 "Back to School,
Tree Down"; P3 "Sydney Festival: Summer Is a Stage"; P4 "League Nights,
Then the Cup"; P5 "Gold on Tuesday, Tennis on Sunday"; P6 "Pink: How a
Colour Raises Money"; P7 term/tie/service, will, two tenses, passive,
if+would, 8 golden sentences, drills, error clinic, Readers' Corner
(editor's example + Italian disclosure, promise rolled to VOL.12),
VOL.12 preview; P8 cloze/MCQ/reading/sentences/paraphrase/matching/
dialogue/writing + registry answers.

## TO-FILL (verbatim from core; no answer depends on these)

- T1 Darts final winner/score — final Sun Jan 3. Boxes P1 + P4.
- T2 FA Cup third-round results Jan 8–11 — box P4.
- T3 World Junior hockey medal results — Tue Jan 5, Edmonton. Box P5.
- T4 New Year Honours 2027 names + total — box P6.
- T5 Melbourne Test result — ends by Wed Dec 30. Box P6.
(6 printed markers: T1 twice, T2–T5 once each.)

## Core identity

- Core FINAL (independent round 3, zero findings). Core four SHA
  recomputed, all match dispatch/KIT: text
  22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
  (51,796 B); print
  6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7
  (733,808 B); web
  6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46
  (340,613 B); ABSTRACT
  55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
  (425 B).
- Translation via map.json (173 entries, 344 replacements,
  count-verified two-phase apply; quoted-literal replacements only).

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
`run.py` → svg/ (TOTAL 150, MODEL 92, zero FLOW OVERFLOW / HEAD TOO
WIDE / BOX TITLE TOO WIDE). Render under `tools/render.lock.d` +
memory gate (available ≥500MB): `render.py` → cards/*.png (8) + print
PDF raw (3,811,609 B); `tools/webpdf.py svg/ <web-raw>` (960,921 B);
`tools/flate_to_jpeg.py --quality 80` on both (raws in
scratch-fanout-en-it). Text export: scratch export_text_fanout.py.
.py sources edited only via exec Python scripts.

## Measurements & gates

- freeze.py baseline: 8/8 SVGs byte-identical; core integrity intact.
- freeze.py diff: added Latin strings 326 (Italian layer), added CJK
  8, all U+3000; removed strings explanation-layer only.
- p8.py compare vs core: CLEAN, noted 76/150 = core 76, missing=[],
  extra=0, keydiff=[150] (adjudicated Italian Q150 key, W53 en-it
  precedent; all other printed keys identical).
- occlusion_audit.py svg/: 0 flags (positive control fired).
- boxtitle_check.py: 30 titles, 243 body lines, 0 DEFECT.
- spill_sweep.py: 46 boxes, 0 SPILL.
- pdftotext print/web: byte-identical, 49,236 B (after Q115 fix).
- Render diff raw vs q80 (72dpi, mean abs): print worst 0.000105,
  web worst 0.000346 (≤0.0005).
- pdfinfo: 8 pages both, 1462.5×2025pt; pdffonts embedded both.
- All 8 cards visually checked after final render (resume agent):
  Italian notes/glosses/captions, no overflow/overlap/footer
  intrusion; images SCG 1930s, Edinburgh Castle, Sydney Harbour,
  Alexandra Palace, Sky Tower Auckland, Samuel Johnson.
- Dates/weekdays verified with date -d (see proofread-round1.md);
  golden sentences each exactly 2× in text export.

## Render-lock record

First builder was killed by a restart while waiting for the lock
(cards on disk were stale core copies; no PDFs). Resume agent:
5s poll 30min (lock held by fr-de-52466, pid dead), then 1s poll
30min, then 0.2s poll; claimed 2026-12-28T14:17:17Z after 2,251
waits, available 1,435MB ≥500MB; own lock released after
render+webpdf+q80. Disclosure: at 13:31:58Z the resume agent removed
the lock believing it was the stale fr-de lock (owner >30min, pid
52466 dead, verified 13:30:59Z); in the intervening minute the lock
had turned over to es-ja-61416 (claimed 13:31:37Z), so es-ja's fresh
lock was removed in error and ko-de claimed next while es-ja was
rendering. No other lock was touched thereafter.

## Proofread record

Builder self-proofread round 1 (proofread-round1.md): zero issues
remaining, 2 defects found and fixed during build (Q48 note length,
P1 word-of-week gloss wrap). Resume addendum in same file: fresh
cards re-viewed, PDFs verified. Not self-certified FINAL; independent
proofreading still required.

## Final files (SHA-256 / bytes)

- 2027-w01-en-it.text.md — 60,920 B — sha256 9b14dafc3454d14a4bc0ff8c200a13c82adfced71e8e8d4cafd48ec9795f72aa
- The-Lucerna-VOL11-en-it.pdf (print) — 738,815 B — sha256 6d0a41354d0826d97e5087d000a2f46dc359f9c74ce6fd8789a630d0879d1508
- The-Lucerna-VOL11-en-it.web.pdf (web) — 345,634 B — sha256 e968a784725f0ff01a7e885007806abb220f3b25e082f6f9a040ff73d9a05927
- ABSTRACT.txt — 458 B — sha256 702b13ed5bb2d943f27beb13d0d13a87f9d0dac33061cab1a2581b0279cc3632

## Q115 core-sync fix (2026-12-28)

P8 Q115 key wear (wear = plurale) -> wears (wears = terza persona),
syncing core-en Q115 fix (new core text 22b450cb... above); consistent
with P7 Q110. Only content8.py cloze_defs entry changed; SVG diff
p8 only, text diff Q115 only. Gates: TOTAL 150, occlusion 0 flags,
p8 compare CLEAN noted 76=core keydiff=[150] adjudicated,
pdftotext print=web 49,236 B identical, P8 card visually checked.
See FIX-LOG.md.

## Not done

- No insert, commit, push, index.json (coordinator's job).
- TO-FILL T1–T5 not filled (results unknown at press).
- Independent proofread not done (by design).
- Scratch not cleaned (coordinator's job).
