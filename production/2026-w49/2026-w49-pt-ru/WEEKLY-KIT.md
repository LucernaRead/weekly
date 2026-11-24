# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader RU · 2026-W49

Edition: `2026-w49-pt-ru` (target pt, reader native ru).
Issue week: Mon 2026-11-30 – Sun 2026-12-06. VOL.6.
Core: `production/2026-w49/core-pt/` (edition `2026-w49-pt-zh-cn`).
Source core fingerprint (verified before fan-out; weekday-fix re-render
2026-11-24, core KIT §11):
print `A-Lucerna-VOL6.pdf` 14,467,555 bytes, sha256
`e84cf4f3aa07ee05d6011beace5de486c2469959cce44a9331a9be930b4b1341`;
web `2026-w49-pt-zh-cn.web.pdf` 1,411,873 bytes, sha256
`fda25aa3b989572442ed6242b66e2c09f0dbfd5b0117afc1cafdc503bda6ccf1`;
text layers print/web 43,585 bytes each, byte-identical.
Target-language text, numbers, facts and answer keys are FROZEN from
the core — only the explanation layer is rewritten in Russian, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_ru.py + furniture.py + make_gates.py + textmd49.py +
check_final49.py, W48 PT fan-out machinery adapted for W49).

NOTE (2026-11-23, third continuation agent): this KIT was a verbatim
copy of the core KIT until this rewrite — it still carried the core
header (`2026-w49-pt-zh-cn`), core hashes and core §9/§10. It has now
been replaced in full by this fan-out KIT; every hash and byte count
below is measured from the rendered ru files.

Core `2026-w49-pt-zh-cn.text.md` did not exist at fan-out start; it was
generated during this fan-out from the core build sources with
`make_textmd_pt_w49.py` (W48 exporter adapted: VOL.6, 30 Nov–6 Dec 2026,
new handlers for `A SEMANA DAS FINAIS!`, `A SEMANA DO DINHEIRO, DIA A
DIA`, `PALAVRAS DO SAMBA`, `O CAMINHO ATÉ O ESTUDO`,
`A DESIGUALDADE EM NÚMEROS`): 36,304 bytes, sha256
`fc82438334546e1140a89f983d703901103db37e2355ced1f9fd098b68b00592`
(weekday-fix re-export 2026-11-24, core KIT §11; pre-fix
`88ffafe706b0f27af587eadf1e94d7ce6fcaadf9f5d7f45a8703ebdb0c90229a`),
150 exercises, 8 page markers, 8 quotes, respostas appendix, model text
90 words. SHA + bytes recorded in the core KIT §8.

## Deliverables

- Print PDF: `A-Lucerna-VOL6.pdf`, 12,945,133 bytes, 8 pages,
  sha256 `f43d2ed7f3332f9b39670367229fe4dff3d8db9407c5d70778dd935c8916a112`.
- Web PDF: `2026-w49-pt-ru.web.pdf`, 1,231,971 bytes, 8 pages,
  53,772 text bytes, sha256
  `4ebf4581baaa3c9db4e4d5fd986967a5087d1637b65c74232e2990107e82e111`.
- Text: `2026-w49-pt-ru.text.md`, 38,939 bytes, 538 lines,
  sha256 `216011834af7a4d9ff8f16e6967ccdcee395d1c56869b42602dc326ccb9b4578`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: Russian one-liner, no ASCII double quotes, 1,102 bytes,
  sha256 `86e2728ac9edae3d6dddd254d75e70d886f1ccdc20df74037ae89981314f7696`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py` (re-run 2026-11-23, `run-ru-final.log`): exit 0, TOTAL 150,
  by level A2 48 / B1 71 / B2 31, by page 10/18/18/18/18/18/12/38,
  model words 90. One warning, adjudicated below, not a defect:
  `!! FLOW OVERFLOW [P8-keys] col 3 y=2558 need 15 bottom 2560`.
- `gates.py` (re-run 2026-11-23, `gates-ru-final.log`): **17/17 PASS**,
  FAILURES: none (P7-quote gate: all 8 quotes count 2×; gloss headwords
  survive in render: 0 missing; P1 masthead fits 1820:
  {330: 262.9, 372: 92.0}; same-baseline collisions 0; P1 top-strip
  PIL gap 545.7px; page-frame ink crossings 0).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (36 titles, 515 body lines
  — matches the W48 shipped pt-ru count of 36/543 in shape).
- `occlusion_audit.py` (re-run 2026-11-23, `occl-ru-final.log`):
  selftest OK (6 planted classes fired, clean controls silent);
  **0 flags**. First run had 5 flags — see Fixes below.
- `p8.py extract --total 150` (re-run): noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline` (re-run 2026-11-23, `freeze-ru-final`):
  **8/8 SVGs byte-identical**; core integrity OK (shipped core SVGs
  unchanged). SVG SHA-256 (first 16 hex): p1 `85c343524232d846`,
  p2 `636f0fe7f8e55953`, p3 `519b66dbc1dbf7ee`, p4 `f1eb43244bcc72b1`,
  p5 `3ac07733b8d71114`, p6 `d71fc24fa8be7cfc`, p7 `ad9efe5f71dce71f`,
  p8 `ce2e06996c1e86ed`.
- `freeze.py diff` core vs edition: added CJK characters 8 (one U+3000
  furniture separator per page); added Latin strings 139 (PT words
  quoted in Russian explanations).
- PT-freeze source-level check (string-literal multiset diff core vs
  edition build sources, via `ast`): every non-CJK literal in the core
  is byte-identical in the edition except 5 expected cases — the P1
  y=372 tagline, replaced whole-line by the RU badge372 furniture by
  design, plus 4 P4 comparison literals whose fullwidth `：` becomes
  ASCII `:` in ru.
- `text.md` (textmd49.py from the core text.md): 50 lines changed of 538,
  remaining CJK 0, question numbers 1–150 all present, 0 PT-only lines
  changed except header/masthead. textmd_extra (3 entries, in
  furniture.py): band line, day-box pre-text, `150. ✓ … H 区（90 词）`
  → `Смотри образец текста в разделе H (90 слов)`.
- `check_final49.py` (2026-11-23): pages print=8 web=8, words
  print=8067 web=8067, **multiset-diff 0**; P8 answer-region min size
  **9.75pt** (634 spans, 1,327 words) — exactly the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 53,772 bytes each, **byte-identical**
  (diff 0 lines).
- Residual-language scan of the edition SVGs: CJK characters are only
  U+3000 furniture separators (121 total); zero ideographs (moth logo
  `<title>` excluded — asset metadata, not text content).
- Render: `locked_render_ru.sh` (predecessor session); render.py
  completed 2026-11-23 ~18:43 UTC (render-ru.log ends with the print-PDF
  line, 12,945,129 bytes), webpdf.py completed ~18:44 UTC
  (webpdf-ru.log: `WROTE 2026-w49-pt-ru.web.pdf: 1231980 bytes, 53772
  text bytes`); lock released after render (owner.txt is now held by
  another fan-out session, not this edition). Session pid / memory at
  grab were not preserved in a log — not claimed here.
  Re-rendered after the weekday fix (2026-11-24, see fix record below):
  lock claimed 02:59:29Z at attempt 5 of foreground 2 min polling (pid
  2207, 2,954 MB available, ≥1.5 GB gate); render.py rc 0 (print PDF
  12,945,133 bytes), webpdf.py rc 0; lock released immediately after
  webpdf (rm owner.txt only). The hashes above are from this latest
  render.
- Visual inspection of all 8 cards (2026-11-23 ~19:00 UTC, third
  continuation agent): no overflow, no collision, no missing image;
  P1 top strip clean; P2 day-box glosses fit on 2 lines with the
  Atenção line clear (fixes verified visually); P4 table + TO-FILL
  rows clean; P6 chart bars + timeline clean; P7 quotes + readers'
  corner disclosure complete; P8 all sections A–H present, RESPOSTAS
  1–150 legible, image + caption present.

## Fixes (fan-out build, 2026-11-23)

- **Fix 1 — P2 band-title collision (gates 16/17).** First gates run
  failed `same-baseline ink collisions = 0` with 2 collisions at p2
  y=1594: the left Russian gloss `Денежная неделя, день за днём` was
  too long and overlapped the right band line `Da Cyber Monday à
  final da Copa (От киберпонедельника до финала Кубка Бразилии)` at
  x≈1019–1130. Fix: left gloss shortened to `Денежная неделя` (the PT
  title already says DIA A DIA, no meaning lost). Changed in
  new_tables_ru.py + tables_ru.py + edition content12.py; gates
  re-run → 17/17 PASS.
- **Fix 2 — P1 ex.6 overflow + P2 Monday gloss overflow (occlusion
  5 flags).** First occlusion run: 5 flags. P1 ×4 — the numbers-box
  Russian gloss made the flow 28px taller than en (7–0 item 3 lines
  in ru vs 2 in en, +27px, plus numbers tsize 20 vs 19, +1px), ex.6
  hit the `_fit` clamp (flow bottom 1828) and its last line
  `dezembro.` pressed onto the fixed `A SEMANA EM DOIS TEMPOS` band
  title (TEXTX ×2 + LINEX ×2). P2 ×1 — Monday gloss
  `Понедельник: киберпонедельник, 13-я зарплата` ran to 3 lines and
  its last line `зарплата` pressed the Atenção line by 5.1px (same
  class as the en KIT §9 issue). Fixes (all in tables + edition
  content12.py): 7–0 gloss → `(вторник: Бразилия 7–0 Сингапур)`
  (redundant date dropped, PT already says terça 17), 2 lines, box
  saves 27px; Monday gloss → `Пн: киберпонедельник, 13-я зарплата`
  (`Пн:` is the standard abbreviation — any fuller wording is 3
  lines), 2 lines; Sunday gloss `Воскресенье: финал Кубка Бразилии и
  Fuvest` was also 3 lines (its last line `Fuvest` at x=1610 just
  missed the Atenção ink, so it was not flagged) and was shortened
  together to `Воскресенье: финал Кубка и Fuvest`, 2 lines. Re-ran
  run.py + gates.py (17/17) + occlusion → **0 flags**.
- **P8-keys overflow warning — adjudicated NOT a defect (no fix).**
  Every run.py run reports `!! FLOW OVERFLOW [P8-keys] col 3 y=2558
  need 15 bottom 2560` (2px short of the 2560 bottom). Visual check
  of the rendered P8 card (full-res crops of the keys area and the
  bottom strip, `qc-ru/p8-keys.png` + `qc-ru/p8-bottom.png`): key 150
  `✓ Смотри образец текста в разделе H (90 слов)` is fully rendered
  with a clear gap above the footer line; all 150 keys are present
  and legible; nothing is clipped and nothing touches the footer.
  The warning is a `_fit` clamp measurement artifact, not a visible
  defect. No source change was made for it; re-rendering the same
  sources would reproduce the same warning and the same clean page.
  (Contrast: en KIT records run.py as 0 FLOW OVERFLOW — the ru
  warning is edition-specific and stays on the record.)

## Translation mapping

- `tables_ru.py`: SEG 324 (base W48 275 + 49 new), OVR 271 (base 155 +
  116 new); sources `new_tables_ru.py` + `gen_tables49.py` in scratch.
  Simulation residual 3/247 literals, all FURN-handled lines
  (model_bridge, page_line, model_note). Composed output reviewed in
  full. Note: composed `译注｜` → `Примечание｜` is a simulation
  artifact — the real gloss prefix comes from FURN ru
  `Пояснение — ` (transform step 0).
- Conventions: Russian dates ("28 ноября", "6 декабря"), scores
  ("7–0"), R$ with decimal comma ("R$ 449,90"), "13-я зарплата",
  "киберпонедельник", "Бока" (Boca Juniors), "Гремио", "Финал Кубка
  Либертадорес / Финал Кубка Бразилии", standard abbreviation `Пн:`
  for Monday in the day box; polite neutral register; PT proper names
  kept in PT spelling inside Russian explanations.
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.6　FLAMENGO CAMPEÃO　A LIBERTADORES
  A FINAL DA COPA`; sub330_size 28; disc VOL.5 promised / VOL.7 carry;
  p8_keys_small True; numbers_tsize 20; model_bridge/note in Russian
  (`Смотри образец текста в разделе H (90 слов)`); gloss
  `Пояснение — `; badge372 RU edition line.

## Accepted findings (not defects)

- P8 minimum font 9.75pt in this edition (SOP floor 9.75pt); exactly
  at the floor, same class as the W46 baseline (10.125pt core → 9.75pt
  here because the Russian answer lines run longer; `p8_keys_small`
  is True). Above the floor is not required; at the floor passes.
- C-01 observation (P2/P3/P5/P6 middle-column systematic whitespace)
  is a core-layout observation, non-blocking, untouched.
- Independent proofread round 2 (SOP §8.4) still required before
  shipping; this KIT records the fan-out build only and does not declare
  the edition finalised.

## Reproduction

```
# transform (once, on a fresh copy of core-pt):
tools/venv/bin/python transform.py . ru
tools/venv/bin/python make_gates.py . ru
tools/venv/bin/python run.py
tools/venv/bin/python gates.py
tools/venv/bin/python tools/boxtitle_check.py .
tools/venv/bin/python tools/occlusion_audit.py --selftest
tools/venv/bin/python tools/occlusion_audit.py <edition>/svg
tools/venv/bin/python tools/p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 core-pt/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-ru-self
tools/venv/bin/python tools/freeze.py diff --core-svg core-pt/svg --edition-svg <edition>/svg
# text.md (from scratch-pt-fanout):
tools/venv/bin/python textmd49.py core-pt/2026-w49-pt-zh-cn.text.md <edition> ru
# render (lock + ≥500 MB available first):
tools/venv/bin/python render.py   # in the edition dir
tools/venv/bin/python tools/webpdf.py <edition>/svg <edition>/2026-w49-pt-ru.web.pdf
tools/venv/bin/python check_final49.py <edition>
```

## Weekday-fix round (2026-11-24; core KIT §11)

Focused re-proofread (`scratch-pt-proof/REPORT-recheck.md`) found 3
weekday errors in shared core-pt text (`content34.py` L83/L132/L161).
Fix in core, full pt re-fan-out. This edition's `content34.py` got the
identical 3 edits (byte-identical to what transform re-derivation
produces — OVR/SEG tables never touch these lines, verified by grep);
`.text.md` re-exported from the fixed core (diff vs pre-fix: exactly
the 3 lines); all gates re-run; both PDFs re-rendered.

Fixes: `a rodada 36 termina na quarta, 26` → `na quinta, 26`;
`(seg 23 a qua 26)` → `(seg 23 a qui 26)`; Q33 option C `no sábado, 20`
→ `no domingo, 20`. Answer key (B, Fri 25 Dec) unaffected. Neighbours
`no sábado, 21` / `na quarta, 2` verified correct, untouched.

Re-verification (this round, logs in `scratch-pt-fanout/`):
run.py TOTAL 150, 0 overflow (`run-ru-fix.log`); gates.py 17/17 PASS
(`gates-ru-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (36 titles, 516 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 8 (all U+3000), added Latin 139; SVG p3
`eb293e91…`, p4 `96a3f890…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 02:59–03:00 UTC (lock 2min#5, pid 2207, 2,954 MB):
print 12,945,133 B, sha256
`f43d2ed7f3332f9b39670367229fe4dff3d8db9407c5d70778dd935c8916a112`
(pre-fix 12,945,129 B `e4dce5aa…`); web 1,231,971 B, sha256
`4ebf4581baaa3c9db4e4d5fd986967a5087d1637b65c74232e2990107e82e111`
(pre-fix 1,231,980 B `06ec27b8…`); pdftotext 53,772/53,772 bytes,
diff 0; check_final49 pages 8/8, words 8067/8067, multiset-diff 0,
P8 min 9.75pt; text.md 38,939 B, sha256
`216011834af7a4d9ff8f16e6967ccdcee395d1c56869b42602dc326ccb9b4578`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).
