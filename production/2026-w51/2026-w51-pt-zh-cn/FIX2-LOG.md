# FIX2-LOG — 2026-w51-pt-zh-cn (strip dates + Q98)

Fix agent for the FINAL edition 2026-w51-pt-zh-cn, per parent decision
2026-12-09 00:35 UTC (brief `brief-fix-pt-final8-strip-q98-dec08.md`).
Fix IN-MAP only; core-pt NOT touched. No git operations, no index.json edits.
Next round: R3.

## Pre-fix verification (SHAs on disk, matched the brief table exactly)

- text.md `5a7b0b2388f9db372388562199710c8ecdc1409f7c0b8c11c0ad70327cbd97c3`, 50,651 B
- print `Lucerna-VOL8.pdf` `f9c83297cadc381e99205abe94951afb12d013bca4517598ec9a5aa720d32ea0`, 11,069,947 B
- web `Lucerna-VOL8.web.pdf` `f95d841840837b3d920d9ad8beb9dfe79f6a3087cb649816b7d2befa67438c93`, 1,318,896 B
- ABSTRACT.txt `cb9a6558ba278d1860eb6fc63b338b7678c18f6f6a8c95631bf870ea532c6d83`, 224 B
- (Note: the text file on disk is `2026-w51-pt-zh-cn.text.md`, not `text.md`.)

## Fix 1 — Q98 key singular → plural

- **Defect**: P6 D stem "As ___ por covid-19 estão crescendo em dez estados."
  takes the plural, and the article itself says "as internações … estão
  crescendo" — but key 98 was singular "internação".
- **Fix** (in-map, `content56.py:234`): key `internação` → `internações`,
  note `internação = 住院治疗` → `internações = 住院治疗`
  (plural key + Simplified-Chinese gloss, following the pt-zh-tw precedent
  `internações = 住院治療`).
- **text.md:1229** regenerated to
  `98. [B2] 完成句子 — internações (internações = 住院治疗)`.
- **Unchanged by design**: word-bank box stays singular citation form
  (`content56.py:126` gloss, `:231` bridge `用框里的词：internação · …`,
  text.md:669/:773). The P6 page SVG is byte-identical (stem + word bank
  unchanged); only P8 (answers) changed.
- **Deliberate keydiff**: p8 compare reports `keydiff=[98]` — expected and
  accepted (same pattern as ko-fr R2's accepted keydiff). See gates below.

## Fix 2 — P4 strip dates (both independently verified via the web first)

- **Benfica 4 × 0 Nacional, "Dom 06.12" → "Sáb 05.12"** (played Sat 5 Dec
  2026, Primeira Liga matchday 13). Sources checked independently:
  Sky Sports live commentary dated 05.12.2026 (Nacional 0, Benfica 4);
  Sporting Life 05/12/26, kick-off 2026-12-05T15:30Z; sportmetrics.org
  "Kick-off Saturday 5 December 2026, 15:30 UTC · Finished, Nacional 0–4
  Benfica"; OneFootball match report published 2026-12-05, matchday 13.
- **Grêmio 1 × 0 Mirassol, "Dom 06.12" → "Qua 02.12"** (played Wed 2 Dec
  2026, Brasileirão round 38). Sources checked independently: Sportradar
  "Wednesday, 2 December 2026 … Matchday 38 … Winner: Grêmio 1-0";
  FIFA match centre "Regular Season · 02 Dec 2026, Grêmio 1 · 0 Mirassol";
  Flashscore 02.12.2026 19:30, 1-0; OneFootball (published 2026-12-03)
  "beat Mirassol 1-0 on Wednesday … 38th round".
- **Fix** (in-map, `content34.py` strip rows): the two rows now read
  `("Sáb 05.12", "Portugal", "Benfica 4 × 0 Nacional")` and
  `("Qua 02.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — o Grêmio se salva;
  Botafogo e Inter caem")`, listed separately next to the existing rows of
  the same date, strip kept in chronological order. P4 SVG + both PDFs
  re-rendered.
- **The other 5 strip rows were NOT changed** (Sáb 21.11 Palmeiras–Flamengo;
  Qua 02.12 Flamengo–Chapecoense; Sáb 05.12 Braga/Porto; Dom 06.12
  Palmeiras–Grêmio Copa final; Dom 24.01 Supercopa preview) — verified
  correct by pt-fr R4 per the brief. Article bodies were already correct
  (P4 body says only "jornada do fim de semana de 5 e 6 de dezembro";
  "No domingo, 6, o Palmeiras venceu o Grêmio" is the Copa final, correct);
  strip-only defect.
- **Note: both defects are wrong in core-pt and in all 11 pt editions.**
  The strip dates and the singular Q98 key come from core-pt; this fix
  corrects only this edition (pt-zh-cn), in-map, per the parent decision.
  The other 7 FINAL pt editions are being fixed by their own agents under
  the same brief; the remaining pt editions still carry both defects.

## Diff summary (exact lines changed)

- `content56.py:234`: 1 line — key + note singular → plural.
- `content34.py:154-158`: 5 strip rows → 5 rows, reordered chronologically
  (Grêmio row moved up beside the other Qua 02.12 row; Benfica date
  Dom 06.12 → Sáb 05.12; Grêmio date Dom 06.12 → Qua 02.12).
- `2026-w51-pt-zh-cn.text.md`: regenerated from the fixed registry via the
  Q150-branch export script (`scratch-fix-pt-zh-cn-q150-export-dec08/
  export_text_fanout.py`); vs the pre-fix file the only changes are the Q98
  line (:1229) and the P4 strip rows (same reorder as content34.py).
  50,651 B → 50,654 B (+2 Q98 plural `s` × 2, +1 `Sáb` á vs `Dom`).
- `svg/`: only `p4-esporte.svg` and `p8-avaliacao.svg` changed (sha256-checked
  against pre-fix snapshot; other 6 pages byte-identical). P6 SVG unchanged
  (stem/word-bank untouched).
- `Lucerna-VOL8.pdf` 11,069,947 B → 11,069,951 B (+4: P8 plural × 2,
  P4 `Sáb` × 2); `Lucerna-VOL8.web.pdf` 1,318,896 B → 1,318,884 B.
  ABSTRACT.txt unchanged.
- Q150 NOT regressed: text.md:1333 still `150. ✓ 范文见下（100 词）`,
  content8.py:139 still the `写作` ✓ branch; print P8 shows
  `150. ✓ 范文见下（100 词）`.

## Render

- `run.py` re-ran (no lock — SVG text generation only), exit 0, 150 exercises.
- Render lock: waiter protocol via `tools/render.lock.d/owner.txt`
  (noclobber claim, 5 s poll, stale only if holder pid dead AND age > 30 min,
  memory gate ≥ 500 MB; 1,347 MB available at claim). Waited 00:35:54–
  00:42:35Z behind fix-pt-ja, fix-pt-de, fix-pt-zh-tw, fix-pt-ko and
  fanout-nl-fr; claimed attempt 80 at 00:42:35Z; `render.py` exit 0
  (00:43:36Z); `webpdf.py svg/ Lucerna-VOL8.web.pdf` exit 0 (00:44:29Z);
  lock released (owner.txt still mine). No other agent's lock touched.

## Gates (all re-run after the fix)

- **p8.py compare** (core-pt P8 vs edition P8, total 150): `status: CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[98]` — the deliberate
  deviation, nothing else.
- **freeze.py diff** (core-pt svg/ vs edition svg/): exit 0. Diff vs the
  pre-fix freeze-diff.json is exactly the intended delta and nothing else:
  P4 "Dom 06.12" × 2 removed, "Qua 02.12" +1 and "Sáb 05.12" +1 added;
  P8 only the Q98 line singular → plural; no other page changed.
- **occlusion_audit.py** (real run, not --selftest): selftest OK
  (all 6 planted classes fired, clean controls silent);
  `svg: 0 flags`.
- **pdftotext print vs web**: 106,012 bytes each, **byte-identical**.
- **Rendered P4 strip confirmed** (print PDF text + visual check of the
  re-rendered P4 card crop): chronological order
  Sáb 21.11 / Qua 02.12 Flamengo–Chapecoense / **Qua 02.12 Grêmio 1 × 0
  Mirassol** / Sáb 05.12 Braga–Porto / **Sáb 05.12 Benfica 4 × 0 Nacional**
  / Dom 06.12 Palmeiras–Grêmio (Copa final) / Dom 24.01 Supercopa preview.
  Print P8 shows `98. internações — internações = 住院治疗`.
- Export cross-check: registry keydiff vs core `[98]` (printed by the
  export script); export output byte-identical to the hand edit except for
  the strip reorder (the only intended body change).

## New SHAs (2026-12-09 00:44 UTC, after fix)

- text.md `4098057606d58260052b59f69e2a35e9f69422ea48264d92dc0b15573910c16a`, 50,654 B
- print `Lucerna-VOL8.pdf` `55323e5ce1373a0741e1da951600632170023e24b3754a1f5ff93ed7903769c5`, 11,069,951 B
- web `Lucerna-VOL8.web.pdf` `bf8113f36c4878539aa9c2ba8b0811a17fe0f39c4d3972f1a32141b892605309`, 1,318,884 B
- ABSTRACT.txt `cb9a6558ba278d1860eb6fc63b338b7678c18f6f6a8c95631bf870ea532c6d83`, 224 B (unchanged)

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-zh-cn-final-dec08/`
(run-fix2.log, render-driver + render-fix2.log, p8-compare-fix2.*,
freeze-diff-fix2.*, occlusion-fix2.*, export-fix2.log, print.txt/web.txt,
text-handedit.md, svg-before.sha256, p4-strip.png).
