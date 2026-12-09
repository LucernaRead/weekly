# WEEKLY-KIT — 2026-w51-ko-es (Korean target, Spanish readers)

## § Spec

- Edition: `2026-w51-ko-es`; target ko (Korean), native es (Spanish readers).
- Issue: VOL.8, 2026-12-14 (Mon) – 2026-12-20 (Sun), 8 pages.
- Levels A2–B2; TOTAL 150 exercises (A2 50 / B1 73 / B2 27);
  by page 10/18/18/18/18/18/12/38.
- By type: Completar 48, Opción múltiple 52, Relacionar 16, Transformar 4,
  Formar frases 8, Verdadero o falso 4, Texto con huecos 13, Traducir 4,
  Escribir 1.
- Core: `core-ko`, FINAL per independent proofread round 3 (2026-12-07,
  0 issues). Core layer byte-identical; only the explanation layer is
  translated into Spanish.
- Build: `run.py` (TOTAL 150, 0 `FLOW OVERFLOW` / `HEAD TOO WIDE` /
  `NOSPACE` warnings); `render.py` (8 cards + print PDF);
  `tools/webpdf.py svg Lucerna-VOL8-ko-es.web.pdf`;
  `textmd.py . 2026-w51-ko-es 2026-w51-ko-es.text.md
  "VOL.8 · Korean text · Spanish explanations"` (555 items, 8 pages).

## § Contents

- `WEEKLY-KIT.md` (this file), `ABSTRACT.txt` (Spanish),
  `2026-w51-ko-es.text.md` (555 items), `proofread-round1-self.md`,
  `FIX-LOG.md` (F1, 6 fixes).
- Build sources: `content12.py`, `content34.py`, `content56.py`,
  `content7.py`, `content8.py`, `bslib4.py`, `svglib.py`, `render.py`,
  `run.py`, `textmd.py`, `check_core.py`, `check_gloss.py`.
- Render outputs (not for the repo): `svg/` (8 pages), `cards/` (8 PNGs),
  `Lucerna-VOL8-ko-es.pdf` (print), `Lucerna-VOL8-ko-es.web.pdf`.

## § TO-FILL

- Relegation playoff result (Dec 9/12): placeholder Korean text on P4,
  no result stated anywhere (inherited from core; same TO-FILL as core).
- Reader letters / best P8 writing: none arrived at close (F-MAIL rule:
  only letters the user sends directly count). P7 prints the editor's
  example (하은, rink + flu mask) + disclosure in Korean and Spanish;
  the promise is carried to VOL.9 (inherited from core).

## § Translation scope

- Translated (Spanish): all explanation-layer strings — gloss lines
  (`Nota — …`), box titles, section instructions' type labels, exercise
  instructions, P7 clinic/structure/letters notes, P8 key notes, footer,
  date-strip Spanish lines, quiz instruction.
- NOT translated (kept byte-identical): all Korean core text — headlines,
  articles, exercise stems and options, P7 phrases, P8 key answers,
  photo captions' Korean text, dates in Korean.
- Deliberately kept in Korean (W50 ko-es precedent): the `glossline()`
  task instructions (`빈칸에 알맞은 말을 넣으세요.` etc.) — the reader
  reads the Korean instruction as part of the exercise.
- P8 Q137–139 keys are Spanish translations of the Chinese model
  translations (translation items); Q140 key stays Korean. Q150 marker
  is the Spanish open-exercise note.
- Number formats: month numbers become month words in Spanish dates
  (`12月6日` → `6 de diciembre`); `25억` → `2.500 millones`
  (Q56, Q63); `1,216억` → `121.600 millones` (Q90); `10点` (10 PM)
  → `22:00` (Q30); P8 flu-rate notes make the per-1,000 denominator
  explicit (`48.2 por cada 1,000`, 7 notes) — the rate values are
  unchanged and the Korean prose keeps `1,000명당`.
- One added Korean character vs core: `중` (P7 clinic note quotes the
  Korean particle it corrects: `«중» se escribe separado.`).
  No Chinese characters remain in the edition (0 Han chars in SVG text).

## § Build / repro commands

All paths absolute; Python is
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-es-dec08/`

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-es
# build SVGs (long; run detached, ~4 min)
python run.py
# gates (round 2, build2 SVGs; scripts in scratch dir)
python dump_reg.py
python /home/hatch/workspace/weekly-git/tools/freeze.py baseline \
  --build . --core-svg ./svg --out <scratch>/freeze-baseline2
python /home/hatch/workspace/weekly-git/tools/freeze.py diff \
  --core-svg /home/hatch/workspace/weekly-git/production/2026-w51/core-ko/svg \
  --edition-svg ./svg --json <scratch>/freeze-diff2.json
python /home/hatch/workspace/weekly-git/tools/p8.py extract \
  --p8 ./svg/p8-siheom.svg --total 150 --json <scratch>/p8-extract2.json
python /home/hatch/workspace/weekly-git/tools/p8.py compare \
  --core-p8 /home/hatch/workspace/weekly-git/production/2026-w51/core-ko/svg/p8-siheom.svg \
  --edition-p8 ./svg/p8-siheom.svg --total 150 --json <scratch>/p8-compare2.json
python /home/hatch/workspace/weekly-git/tools/occlusion_audit.py \
  --selftest --json <scratch>/occlusion2.json ./svg
python /home/hatch/workspace/weekly-git/tools/boxtitle_check.py . --json-dir <scratch>/boxtitle2
python /home/hatch/workspace/weekly-git/tools/spill_sweep.py . --json-dir <scratch>/spill2
python check_core.py
python check_gloss.py
python <scratch>/three_way_check.py
python <scratch>/d2_check.py
python <scratch>/adjudicate_freeze_diff2.py
# render (shared render lock: tools/render.lock.d; free -m >= 500 MB
# available; claim, render, release immediately)
python render.py
python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-ko-es.web.pdf
python textmd.py . 2026-w51-ko-es 2026-w51-ko-es.text.md \
  "VOL.8 · Korean text · Spanish explanations"
```

## § Measurements

- Print PDF `Lucerna-VOL8-ko-es.pdf`: 53,612,751 B,
  sha256 `4e7f5a8a733c99eeeeaa34c3c14ca001a2a4640abef27a7b2ce0192769debda9`.
- Web PDF `Lucerna-VOL8-ko-es.web.pdf`: 2,269,366 B,
  sha256 `1816c5a9b534226325c7aa6330777be167ad7958291108c38ea9b44034a51502`.
  `pdftotext` print vs web byte-identical (53,296 B each).
- Text `2026-w51-ko-es.text.md`: 40,650 B, 555 items, 8 pages,
  sha256 `bb7073590fd22f03ac17bfc9fee9d92dee3ec8348320ab3475a89baed76a29d9`.
- `ABSTRACT.txt`: 390 B,
  sha256 `816b83df49b7cff682baa1cee0a8a27305145605a28b65115ffbf0d25ab2f4a4`.
- Core SHAs (verified, unchanged): print
  `2ad68b31ffb3bfb6a144a0d2c4a3c00de798e6b8a6bcef8054d4879ae33b8108`
  (55,071,970 B); web
  `d9a8c8c41c9b936cccdf3d4fe3d02044f3ff240b31c6ddf6296c2bdcdf350e12`
  (2,587,465 B); text
  `25270e7aaa0ee6e0747683708e95055cb245985fb2b5427f06470f95fb4f32bc`
  (39,859 B, 555 items); ABSTRACT
  `d49197cf824d75839722d3456cd048278e5e1ab13c7897375dd176658159b633`
  (348 B).
- Edition SVG sha256: p1 `a4d3b497cafa2fb6ba5cc7ab7d06dd1cba14e58d960c4b57a3687f418bb038f8`,
  p2 `068ad6f09ecc827ccd5a9260938fae9b4457f3728f8abbf2d1bf2b7e6d2a50db`,
  p3 `133639238d99469a22c6ee81ea1b1a5c51536a883d7f222156def33adce363ac`,
  p4 `e090f2e30b7107b62bdfd4cd921d0682d5a0d323cf56b3d0dc6f0323fd0ed167`,
  p5 `b367dcfa1f6ca0416fbe47063c0b4072b1e704566fd6f97c9b6750bd60d75971`,
  p6 `b848b7e6caac96f2eb7527b42344f8f33ee1f201f8a615b73353c8f91ade1837`,
  p7 `241ec27307abea47f52f5d934f3887eb5a2467ac62d319a8348c40fdbb7ff18a`,
  p8 `d965defaf9c124abc316b7212daab51a2e7b5a1f0b7bdde15206463c1b54ca4e`.
  (P7/P8 identical between build1 and build2 — F1 touched only P1/P2/P5/P6.)
- P8: min font 9.975pt (same as core); keys flow ends 2516/2540;
  true last key baseline 2530.35/2540 (Q38 line, footer at y=2624 excluded).
- Flow ends (build2): P1-headline 1761, P1-weekend 2094, P1-quiz 2491;
  P2-feature 1000 (bottom 1540), P2-ex 2342; P3-feature 1140, P3-ex 2234;
  P4-feature 957, P4-ex 2053; P5-feature 1203, P5-ex 2225; P6-feature 1105
  (bottom 1180); P7-a2 1086, P7-b1/b2 1145; P8-ex 531.
- Render lock: waited ~1 h 10 min for the shared lock (7 polling loops;
  one loop killed by a runtime restart at ~19:56 UTC); acquired
  21:05:34Z, rendered 21:05–21:12, released immediately after.

## § Proofread record

- Self-proofread round 1 (`proofread-round1-self.md`, 2026-12-08): full
  read-through of all 8 rendered cards + all gates. CLEAN after F1.
  NOT FINAL — independent proofread is separate.
- Gates round 2 (build2, all green):
  - freeze baseline 8/8 SVGs byte-identical; core SVGs unchanged.
  - freeze diff: added CJK only P7 +1 `중` (adjudicated quote);
    435 added Latin strings (Spanish translations); digit differences
    fully adjudicated — every value preserved (see
    `adjudicate_freeze_diff2.py` / `adjudicate2b.log`).
  - p8 extract 150/150; compare CLEAN, keydiff=[137, 138, 139]
    (translation items, expected).
  - occlusion 0 flags (selftest OK).
  - boxtitle 0 DEFECT, 0 OBSERVE, 0 marginal (109 titles).
  - spill 0 SPILL, 413 OBSERVE (56 boxes).
  - check_core: gloss 0 fails, P7 phrases 8/8 verbatim, orphan 0,
    dates verified.
  - check_gloss: 15 fails — all in the three false-positive classes
    already adjudicated for core (instruction lines ×8, wrap-split
    headwords ×7). Core's 16th item (`배출하다`, dictionary form)
    passes here only because the `Nota — ` gloss lines are no longer
    excluded from the prose pool — a check artifact, not a content
    difference.
  - three-way: REG keys vs core 146/150 (diffs 137/138/139 + 150
    open-exercise marker, all expected); P8 printed keys 150, 0
    mismatches; p8 extract vs REG 0 diffs; F5 compounds 24, 0 split.
  - D2 junctions: 1022 checked, 0 eaten spaces (core control: 1016, 0);
    P3 `보신각` x 265.4, P5 `김지웅의` x 227.7 — shifts +0.00 vs core.
- Gates round 1 (build1) found F1: boxtitle 3 DEFECT + 1 marginal,
  spill 2 SPILL — all fixed and re-gated green (see FIX-LOG.md).

## § Files

- `WEEKLY-KIT.md`, `ABSTRACT.txt`, `2026-w51-ko-es.text.md`,
  `proofread-round1-self.md`, `FIX-LOG.md`
- `content12.py`, `content34.py`, `content56.py`, `content7.py`,
  `content8.py`, `bslib4.py`, `svglib.py`, `render.py`, `run.py`,
  `textmd.py`, `check_core.py`, `check_gloss.py`
- `svg/` (8), `cards/` (8), `Lucerna-VOL8-ko-es.pdf`,
  `Lucerna-VOL8-ko-es.web.pdf` (render outputs, not for the repo)
