# FIX1 LOG — 2026-w50-en-ru

**Edition:** `2026-w50-en-ru` (target English, reader Russian) · VOL.7 · week 7–13 December 2026
**Basis:** `proofread-round1.md` (2026-12-01 16:52, independent round 1): 5 hard defects
+ 4 minor Russian-layer polish items. All 9 addressed in this round.
**Repo commit:** 1462daca (local; no fetch — tunnel down)
**Fix agent:** continuation (fix1) — 2026-12-01 17:01–19:49 UTC
**Status:** FIX COMPLETE, **NOT FINALIZED** — a fresh full proofread round is still
required before delivery (SOP §8: the P1 masthead and the P8 answers zone both changed).

## Handoff note (what the previous fix1 agent had already done)

The continuation brief said the previous fix1 agent had applied edits but "not
rendered, no FIX1-LOG". On inspection its scratch
(`hidden_files/w50/scratch-en-ru-fix1/`) showed the edits applied at 17:01
(`apply_fix1.py` + `apply_fix1b.py`), a full render at 17:18–17:19
(`build/render/webpdf-fix1.log`), gates at 17:20–17:21 and QC at 17:23 — i.e. it
HAD rendered; only the FIX1-LOG and KIT update were missing. Nothing was
re-done: the source edits were verified item by item (below), then the edition
was re-rendered from the same sources under the render lock at 19:44–19:45 and
all gates were re-run, to give this log first-hand evidence. The re-render
reproduces the 17:18 content (print PDF same 17,131,182 B; P1 gaps identical:
126 px / 16 px). The previous agent's logs are preserved under
`scratch-en-ru-fix1/logs/prev-17xx/` and `gates/prev-17xx/`.

## Fixes applied (explanation layer only; core English untouched)

Edits were made in the edition build sources (`content12/34/56/7/8.py`) and the
fan-out translation maps (`scratch-en-fanout-B/map_ru.json`,
`map_ru_notes.json`) were kept in sync by whole-literal replacement.

| # | Round-1 item | Source change | Verified in fresh artifacts |
|---|---|---|---|
| 1 | P1 top line "английскомWEEK" (blocking) | `content12.py`: top-line tagline shortened — dropped the "Один выпуск в неделю" segment: `WEEKLY IN ENGLISH　Настоящая жизнь — на английском`. The junction is between the tagline element and the fixed-x date block, not a separator character, so shortening the tagline is the fix. | Print text layer: no `английскомWEEK` token. Pixel measure on fresh P1 card, band y=78–100: gap between `английском` (ends x=1263) and `WEEK` (starts x=1389) = **126 px** (was 2 px). Crop viewed: clear separation. |
| 2 | P1 sub-kicker "АНГЛИЙСКИЙТЕКСТ" (blocking) | `content12.py`: `АНГЛИЙСКИЙ ТЕКСТ　ПОЯСНЕНИЯ…` → `АНГЛИЙСКИЙ　ТЕКСТ　ПОЯСНЕНИЯ…` — the ASCII space between the two words replaced by U+3000, matching the other separators in the same line. Measured cause: in 16pt Noto Sans the ASCII space renders ~4 px while the U+3000 separators in this line measure 19 px; round 1's note that "U+3000 renders ~0 width" does not match the pixels in this font (the other U+3000 in the same line is 19 px). | Print text layer: no `АНГЛИЙСКИЙТЕКСТ` token. Pixel measure, band y=358–385: gap between `АНГЛИЙСКИЙ` and `ТЕКСТ` = **16 px** (was 4 px; the neighbouring U+3000 gap is 19 px). Bar was ≥ 8 px. Crop viewed: clear separation. |
| 3 | P8 answer 38 note "Диаграмма b" (in print) | `content34.py` registry: `Диаграмма b` → `Чарт b`. | Print P8: `38. b (Чарт b)`; no `Диаграмма` anywhere in P8 text layer. `.text.md` line 1109: `b (Чарт b)`. |
| 4 | P8 answer 148 note "stamps = письма" (in print) | `content8.py` registry: `stamps = письма` → `stamps = марки`. | Print P8: `148. stamps (stamps = марки)`; no `stamps = письма`. `.text.md` line 1329. (The remaining `письма` hit in P8 is the legitimate `см. блок письма (Оценка по содержанию)` reference, unchanged.) |
| 5 | Appendix Q31 "Мойин выиграла" (`.text.md` only) | `content34.py` registry: `Мойин выиграла Bake Off 24 ноября` → `Мойин выиграл Bake Off 24 ноября`. | `.text.md` line 1095: `Мойин выиграл`; 0 occurrences of `выиграла` in the file. Print P8 shows bare `31. C` as before (no `Мойин` in P8 text layer) — print was already clean. |
| 6 | P2 gloss "список времени поездов" (minor) | `content12.py`: `a timetable = список времени поездов;` → `a timetable = расписание поездов;` | `.text.md` line 213: `a timetable = расписание поездов; …` |
| 7 | Answer notes left English words untranslated (minor) | `content34.py`: `Stream a` → `Стрим a`, `Showstopper c` → `Шоустоппер c`; `content56.py`: `Treble b` → `Требл b`, `Checkout d` → `Чекаут d`, `Glitterball a` → `Глиттербол a`. | Print P8: `77. a (Глиттербол a)` now prints with its parenthetical (pre-fix it printed bare `77. a`). p8 extract noted set 74/150 → **76/150**. |
| 8 | Q106 note awkward (minor) | `content7.py`: `whether = if (для того, чего мы не знаем)` → `whether = if (не знаем, будет ли…)` | `.text.md` line 1245. |
| 9 | Q74 note format (minor) | `content56.py`: `защищать` → `защищать c` (letter inside parentheses, matching Q24–27 etc.). | Print P8: `74. c (защищать c)`. |

## Render (full, under lock)

- Lock: `hidden_files/w50/render.lock.d`, token `en-ru-fix1 2500
  2026-12-01T19:43:13Z` (take_lock.sh, acquired attempt 11; memory available
  1535 MB ≥ 500 MB). Driver `scratch-en-ru-fix1/driver_fix1.sh`, log
  `logs/driver-fix1r.log` (+ `build/render/webpdf/dump-reg-fix1.log`).
- `run.py` 19:44:13–19:44:30: TOTAL exercises 150; 0 FLOW OVERFLOW / HEAD TOO
  WIDE / BOX TITLE TOO WIDE. Flow ends identical to the fan-out build
  (P1-headline 1773/1828 … P8-keys 2474/2560).
- `render.py` 19:44:30–19:45:08: 8 cards + print PDF.
- `webpdf.py` 19:45:08–19:45:26: 8 pages, 52030 text bytes. Lock released
  19:45:26 (owner verified before removal).
- `.text.md` re-exported 19:48:17 (`export_text_fanout.py ru`): 59,403 B,
  150 exercises, registry keydiff vs core [150] — byte-identical to the 17:19
  export (sha256 unchanged).

## Products (this render)

- Print PDF: `The-Lucerna-VOL7-en-ru.pdf`, 17,131,182 B, 8 pages, sha256
  `6c6ff18c9b44fa7184e1e0ec9103537f7b945d6797cc1ede94d999d08cc1b536`
  (pre-fix: 17,131,196 B, `33d84300…`).
- Web PDF: `The-Lucerna-VOL7-en-ru.web.pdf`, 1,836,935 B, 8 pages, sha256
  `76ef9e80300e3752209ae4c18919c0048f1c2e3dba0d8c1bfefa81198d2534bd`
  (pre-fix: 1,836,947 B, `4afe0871…`).
- Text: `2026-w50-en-ru.text.md`, 59,403 B, sha256
  `4ef001e6073518ff8416f23a09c88382a0306d1379f0b1fe0ff330c110acef55`
  (pre-fix: 59,441 B, `b5a1499c…`).
- Cards: `cards/` P1–P8 PNG 1950×2700, 9,602,087 B total (8 files).

## Mechanical gates (all re-run on the fresh artifacts, logs in `scratch-en-ru-fix1/logs/`)

| Gate | Result |
|---|---|
| `gates_post.py ru` | **9/9 ALL PASS** (`logs/gates-post-fix1r.log`): run_log_clean HEAD=0 FLOW=0 BOXTITLE=0 total150; p8_extract noted=76/150; p8_compare verdict=EXTRA_ONLY keydiff=[150]; freeze_repro 8/8; print/web text 8/8 posdiff=0 msdiff=0 (P1 829/829, P2 932/932, P3 1053/1053, P4 873/873, P5 969/969, P6 1085/1085, P7 945/945, P8 1771/1771); pdftotext print=52030B web=52030B identical; P8 answer-zone min=11.25pt median=11.25pt spans=327; P8 chips core=edition {A2: 6, B1: 12, B2: 4}; §1.1 off-palette={} gold=False stroked_rects=0 VOL.7=11 (core 11) paper_fills=8 footer_dot=0 |
| `freeze.py baseline` (core self-reproduction) | **8/8 SVGs byte-identical**; shipped core SVGs unchanged (`logs/freeze-baseline-fix1r.log`, `gates/freeze-baseline/`) |
| `freeze.py diff` core-en → en-ru | p1 +130/−19, p2 +157/−28, p3 +110/−23, p4 +111/−24, p5 +102/−24, p6 +108/−23, p7 +284/−46, p8 +375/−75. Total added CJK 9 (all U+3000), added Latin strings 155 — all Russian explanation layer; no English article text removed or changed (`logs/freeze-diff-fix1r.log`, `gates/freeze-diff-ru.json`) |
| `p8.py compare` (via gates_post) | **EXTRA_ONLY**, keydiff=[150] (legitimate: Q150 open writing question, key re-aimed at reader language) |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired, clean controls silent); edition **0 flags**, core 0 flags, NEW vs core 0 (`logs/occlusion-fix1r.log`, `gates/occlusion-ru.json`) |
| `boxtitle_check.py` | 20 titles, 351 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal (`logs/boxtitle-fix1r.log`, `gates/boxtitle/2026-w50-en-ru.json`) |
| `spill_sweep.py` en-ru | **1 SPILL** — P1 `Palace. (p. 5)` +10.4 px below IN BRIEF box (box bottom 2290.0, text y=2300.4); 181 OBSERVE (`logs/spill-fix1r.log`, `gates/spill/2026-w50-en-ru.json`) |
| `spill_sweep.py` core-en | **1 SPILL, identical** — same text, same +10.4 px, same box (`logs/spill-core-fix1r.log`, `gates/spill-core/core-en.json`). Core-inherited; per task instruction it stays on the fill-in round checklist and is NOT fixed here (frozen core English). |
| QC cards + P1 pixel measure | `qc_cards.py ru` re-ran on the fresh cards (`logs/qc-fix1r.log`, `gates/qc-ru/`). Fresh P1 crop measured with `scratch-en-ru-fix1/measure_p1.py` (`logs/p1-measure-fix1r.log`): top-line junction gap **126 px**, sub-kicker junction gap **16 px** (neighbouring U+3000 gap 19 px); both ≥ 8 px bar. Fresh P1 top crop viewed: both junctions read as separate words. |

## Notes / caveats

- **Web PDF byte SHA is not stable across runs.** Re-running `webpdf.py` on the
  same SVGs produced 1,836,925 B (17:18), 1,836,935 B (19:45, shipped) and
  1,836,934 B (retest) — the difference is inside a Flate-compressed font
  subset stream (object 10, `/Length 6091` vs `6092`), not in content: all
  three runs report 52030 text bytes and the print/web text layers are
  position-identical. The SHA recorded above is for the shipped file; do not
  treat a different web-PDF SHA from a later re-run as a content change.
- P8 noted set moved 74/150 → 76/150 because Q74 and Q77 now print with
  their parenthetical notes (items 7, 9 above); keys unchanged, compare
  verdict unchanged.
- No commit, no push, no `lint --write`, no `insert.py` in this round (per
  task). KIT updated with the new product SHAs and gate results; the
  pre-fix SHAs are kept above for the record.
- The P1 IN BRIEF spill (+10.4 px) is unchanged from round 1 and from the
  core; it is not a fix1 item.

## What remains

- Fresh full proofread round (round 2) on these artifacts — required by SOP §8
  before delivery. P1 header and P8 answers zone both changed, so the round
  must re-check P1 at pixel level and re-derive the P8 notes.
- TO-FILL T1–T4 still open (press-time fills, unchanged by this round).
