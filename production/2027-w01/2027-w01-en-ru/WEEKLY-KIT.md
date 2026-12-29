# WEEKLY-KIT — 2027-w01-en-ru (VOL.11)

## Spec

- Target: en (English). Explanation layer: Russian (all notes, glosses,
  exercise instructions, captions, furniture, answer notes; masthead
  badge ТЕКСТЫ ПО-АНГЛИЙСКИ　ПОЯСНЕНИЯ ПО-РУССКИ).
- Issue week: Monday, January 4 – Sunday, January 10, 2027. VOL.11.
  Press day Monday, December 28, 2026 (stated on P6, core).
  Weekdays re-verified with `date -d` (Europe/London).
- 8 pages, A2→B2 ramp. 150 exercises, continuous 1–150
  (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39;
  A2 60 / B1 68 / B2 22). Answers registry-generated on P8,
  76 with short Russian notes (header count; p8.py noted set 77,
  see gates). Q115 key wears (post-fix core).
- Headline (core, unchanged): "The First Monday". Word of week: term.
- Model writing text: 92 words (core, unchanged).

## Core (read-only)

- `/home/hatch/workspace/weekly-git/production/2027-w01/core-en/`
  (Q115 fix round applied; further independent round still required
  per core KIT — fan-out built on the frozen text below).
- Core text 51,796 B sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
- Core print 733,808 B sha256 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7
- Core web 340,613 B sha256 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46
- Core ABSTRACT 425 B sha256 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
- Trend/fact sources: core KIT + `hidden_files/w01/trend-en.md`.
  No new facts added in fan-out.

## Contents (core unchanged; Russian explanation layer)

- P1 Front — "The First Monday"; searches chart (practice data,
  Russian label); darts final TO-FILL T1; lightning quiz.
- P2 Life (A2) — "Back to School, Tree Down"; Twelfth Night /
  Epiphany; "And you?" in Russian, three sentences for VOL.12.
- P3 Culture (A2→B1) — Sydney Festival; five-sentence reviews.
- P4 Sport (B1) — Premier League + FA Cup; Boxing Day scores;
  darts TO-FILL T1, FA Cup results TO-FILL T2.
- P5 Youth (B1) — World Junior hockey (medal results TO-FILL T3),
  United Cup final.
- P6 Deep (B2) — Pink Test / Jane McGrath Day; Melbourne state at
  press, result TO-FILL T5; Honours 2027 box TO-FILL T4.
- P7 Language — term/tie/service, will, two tenses, passive,
  if+would; 8 golden sentences verbatim (Russian page attributions,
  each exactly 2× in text export); Readers' Corner + example-letter
  disclosure in Russian, no real letters, rolled to VOL.12;
  VOL.12 preview.
- P8 Test — cloze/MCQ/reading/sentences/paraphrase/matching/
  dialogue/writing (model 92 words) + registry answers with
  Russian notes. Answer keys identical to core except Q150
  (open-question key in Russian, per reader-language convention).

## Images (core set, licence-checked in core KIT)

- assets/scg.jpg PD (unknown author); edinburgh.jpg PD (George
  Washington Wilson); sydney.jpg CC0 (Dinkum); allypally.jpg CC0
  (Robert-brook); skytower.jpg CC0 (August Dominus); johnson.jpg
  PD (Sir Joshua Reynolds); lucerna-moth.svg brand asset.
- Captions translated to Russian; credit lines retained.

## TO-FILL (carried over from core; no answer depends on these)

- T1 Darts final winner/score — final Sun Jan 3. Boxes P1 + P4.
- T2 FA Cup third-round results Jan 8–11 — box P4.
- T3 World Junior hockey medal results — Tue Jan 5. Box P5.
- T4 New Year Honours 2027 names + total — box P6.
- T5 Melbourne Test result — ends by Wed Dec 30. Box P6.
- 6 markers total in text export and print PDF text (T1 ×2),
  same as core.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; Russian layer applied via scratch
`map.json` (172 [old, new, count] literal entries; old-string
inventory from the en-de fan-out map, entry 155 updated to the
post-Q115 core note) + `apply_map.py` (count-asserted, two-phase;
.py sources never edited with write/edit tools). svglib.py patched
by scratch `patch_svglib.py` (count-asserted): _D5_READER="ru",
serif Cyrillic routed to Noto Serif (Medium-measured) with the
es-ru seam fixes, plus a Latin↔Cyrillic junction pad added after
card QC found glued caption seams ("Palaceв", "краю.Sydney").
Then, in a scratch copy (never in the edition dir):

```
run.py            # TOTAL 150, MODEL 92, zero overflow warnings
dump_reg.py       # registry 150
export text       # scratch export_text_fanout.py -> 2027-w01-en-ru.text.md
# render only under tools/render.lock.d + available >= 500MB:
render.py         # cards/*.png (8) + print PDF raw
tools/webpdf.py svg/ <web-raw>
tools/flate_to_jpeg.py --quality 80 on both PDFs (raws in scratch)
```

Render record (2026-12-28): lock claimed atomically after polling
(avail 3860MB, owner fanout-en-ru-w01-<pid>), render/webpdf/flate
all rc 0, own lock released; re-rendered after the junction-pad fix
(avail 4448MB, own lock released). Others' locks never touched.

Builder fixes during self-check (explanation layer only):
(1) P1 searches-chart line shortened (boxtitle DEFECT +32.5px);
(2) answer note "32 кубковых матча" → "32 матча" (≤12 chars, so the
P8 note-print rule keeps Q48's note; p8 was SHORT missing=[48]);
(3) P2 phrase-panel sub "к новому учебному периоду" →
"к новому периоду" (panel overflow on card);
(4) svglib Latin↔Cyrillic junction pad (caption seams, above).
After fixes: full rebuild, all gates re-run green, 8 cards
re-inspected.

## Measurements & gates

- run.py: TOTAL 150, MODEL 92 words, zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE warnings (run.log).
- dump_reg: 150; by page 10/17/18/18/18/18/12/39;
  A2 60 / B1 68 / B2 22.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added CJK 12, all U+3000 furniture separator, no CJK
  text; added Latin strings 142 (re-wrapped core lines + Latin
  fragments inside Russian notes); removed strings are
  explanation/furniture/captions only.
- p8.py compare vs core: EXTRA_ONLY, missing=[] extra_count=1
  (Q103 note printed in both editions; core parser misses it at a
  wrap split, Russian layout parses it — adjudicated acceptance),
  uncertain=[] keydiff=[150] (writing key in Russian).
  Noted set 77 vs core 76 for that reason; printed header 76
  matches core.
- occlusion_audit.py svg/: selftest OK (all classes fired),
  0 flags.
- boxtitle_check: 30 titles, 257 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (209 OBSERVE).
- pdftotext print vs web: byte-identical, 54,771 bytes each (>0);
  flate_to_jpeg q80 text byte-identical to raws on both PDFs.
- pdfinfo: 8 pages both, 1462.5×2025 pt. pdffonts web: all
  embedded (Newsreader, UnifrakturMaguntia, Noto Sans, Noto Serif,
  Noto Serif/Sans CJK SC subsets for U+3000), emb=yes throughout.
- P8 answers last baseline y=2558.78 (SVG units, footer line 2596);
  minimum P8 answer font size 15 SVG units = 11.25 pt.
- Print PDF 1,008,886 B (over 1MB: Cyrillic font subsets per page;
  de-ru precedent 1,033,470 B). Web PDF 612,503 B.
- 8 cards inspected visually: clean after fixes (proofread-round1.md).

## Proofread record

Builder self-check round 1 complete (proofread-round1.md): full
Russian layer vs core, all 150 answer keys vs core, 8 cards, dates,
TO-FILL; 4 defects found and fixed, rebuilt/re-rendered, gates
re-run green. **Not self-certified FINAL** — independent proofread
still required.

## Final files (SHA-256 / bytes)

- 2027-w01-en-ru.text.md — 72,121 B — sha256 6ddc523e3cf4a6f410cbfd887e7299447ef707af42a5703ca4f0734f104363f1
- The-Lucerna-VOL11-en-ru.pdf (print) — 1,008,886 B — sha256 d3f5e2aebaf6d3f03e9b8c5194f7f2d0179974bab4bc93c09a91d15a0f69643c
- The-Lucerna-VOL11-en-ru.web.pdf (web) — 612,503 B — sha256 45ad2927a1362a886d46bd82bf30b2595952ef8ef9b498deea25fc5fcc6204e5
- ABSTRACT.txt — 754 B — sha256 18f1bba7297563ea747440194685f639df57699db730b80c2bb9e9ab689886b6
  (Russian, single line, no ASCII double quotes)

## Not done

- No insert, commit, push, index.json (coordinator's job).
- TO-FILL T1–T5 not filled (results unknown at press).
- Independent proofread not done (by design).
- Scratch not cleaned (coordinator's job).
