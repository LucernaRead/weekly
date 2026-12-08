# Self-proofread round 1 — 2026-w51-ru-ja

Builder self-proofread (SOP §8), 2026-12-07 UTC. Full read of
`2026-w51-ru-ja.text.md` (879 lines) + visual check of all 8 rendered
cards (`cards/*.png`, 1950×2700). Russian target text verified against
the core copy this edition was built from; Japanese explanation layer
read in full.

## What was checked

- **All 150 exercises, keys vs articles:** every key (1–150) checked
  against its article text and against the Answers appendix (P8 keys
  also verified mechanically: `p8.py extract` 150/150, `compare`
  CLEAN). All 150 agree. Ex. 71 key `трилогия` unchanged. Model
  essay 86 words (counted by hand from the text.md, matches core).
- **Weekday/date pairings** re-checked with `date -d` (Asia/Tokyo +
  Europe/Moscow): 14 Dec 2026 = Monday, 17 Dec = Thursday,
  18 Dec = Friday, 19 Dec = Saturday, 20 Dec = Sunday,
  30 Dec = Wednesday, 11 Jan 2027 = Monday, 10–13 Dec = Thu/Fri/Sat/Sun.
  All weekday words in the text match (`В четверг, 17 декабря`,
  `среда, 30 декабря`, `понедельник, 11 января 2027 года`,
  `Чт 10.12 / Пт 11.12 / Сб 12.12 / Вс 13.12 / Вт 15.12 / Ср 16.12 /
  Чт 17.12`, Masha week Thu–Sun 17–20 Dec). No weekday error.
- **TO-FILL ×10** carried over verbatim, none filled: Grand Prix Final
  results (P1), First Channel Cup scores ×3 + closing para (P4), KHL
  derby result (P4), «Ёлки 13» box office (P5), Moscow weather 14–20 Dec
  (P1), «Щелкунчик» Navka show reviews/box office (P3). No invented
  temperatures, scores, or results anywhere.
- **F-MAIL:** no real letters; the editor's two example letters +
  Japanese disclosure (`本物の手紙は届きませんでした。ここは編集部の例です。
  約束はVOL.9に持ち越します。`) printed as in the core. No reader
  letter invented.
- **Japanese explanation layer:** all notes, glosses, bridges, types,
  instructions, furniture, clinic notes, quote notes, P8 key notes read
  in Japanese. No Russian left in the explanation layer except Russian
  headwords (by design). No internal labels, language codes, process
  language, or boilerplate on reader-facing pages. Pairing badge visible
  on the P1 masthead (`本文はロシア語　解説は日本語 — 日本の読者のための
  ロシア語週刊`). Abstract = practice framing.
- **Cards (visual, all 8):** no overflow, no overlap, footer clearance
  on every page; P2 word cards after fix 2 (see FIX-LOG.md); P6 main
  flow vs fixed calendar; P8 Morozko image + Russian caption drawn;
  P5 exercises end well above the footer (last ink row 2561).

## Gates (all green, final render)

- run.py TOTAL 150 (A2 41 / B1 84 / B2 25), rc=0, 0 overflow.
- freeze 8/8 SVGs byte-identical; freeze diff adjudicated PASS
  (bad 0/0, a4_only 2 — both P6 palladium re-wrap fragments, see
  Known error below).
- p8 extract 150/150 + compare CLEAN. Occlusion audit 0 flags.
- gates.py 17/17 PASS. check_core.py GOLDEN 8, BAD 0, gloss fails 0,
  same-baseline collisions 0.
- boxtitle 2 flags, both inherited core geometry (see Observations).
- spill 0 SPILL (205 OBSERVE, all false positives).
- Print vs web extracted text byte-identical (59,857 B each).
- P8 last key baseline 2557.45 on the rendered card (key 82,
  `82. «Чебурашка 3» выходит 1 января. — 主語＋動詞＋時`), inside the
  2560 guide; lowest key ink row 2560, footer ink from 2609, 49px clear.
- D2/D3 junctions measured on the rendered print PDF + card crops
  (§5 below): 0 real defects.

## Known error (NOT counted in this verdict — already fixed upstream, cascade patches it)

- **P6 palladium journal date (core error, pre-known).** This edition's
  P6 article still reads `Работа вышла 2 декабря в журнале Nature
  Communications.` The paper was actually published 11 September 2026;
  2 December was only the Skoltech news-release day (Nature
  Communications, “Published: 11 September 2026”). The core source
  (`core-ru/content56.py:130`) was already corrected at 18:37:49Z on
  2026-12-07 to `О работе сообщили 2 декабря: она вышла в журнале
  Nature Communications 11 сентября.`, and `core-ru/svg/p6-razbor.svg`
  was re-rendered 18:39:52Z — after this edition's core copy was taken.
  The coordinator decided (run-log 2026-12-07 18:51 UTC) that
  in-progress builds are NOT stopped and the patch comes at cascade
  time, so this edition keeps the pre-fix wording. The freeze-diff
  adjudication accounts for it explicitly (PALLADIUM pool in
  `adjudicate_w51.py`); the independent proofreader / cascade agent
  should apply the one-sentence patch and re-verify P6 only. Per the
  ru-de precedent (“FINAL 0 issues, known error excluded”), this
  pre-known, pre-decided item is listed here, not counted as a new
  finding.

## Observations (not defects)

1. **boxtitle 2 flags, inherited core geometry.** P1 `[BODY] 2026 `
   +16.7px OBSERVE and P5 `[TITLE] КТО` +40.3px DEFECT — the tool
   reports the identical values on `core-ru` itself (rect and runs
   byte-identical; the КТО flag is a matcher artifact on the duplicate
   `КТО` run). Real defects: 0. Not fixed, per the core-inheritance
   rule (ru-es and ru-it adjudicated the same way).
2. **Orphan line-starts: 15** (check_core.py) — all `」`-initial wraps
   on P7 clinic notes + P8 key notes. Same class as W50 ru-ja, which
   shipped with 14 and was never flagged. Observed, not fixed.
3. **P5-ex / P8-keys flow cursors vs ink.** P5-ex flow cursor y=2594
   vs bottom 2580 is bookkeeping overshoot: last ink baseline 2557.22
   (ex. 82 `→ ___`), last ink row 2561, footer ink from 2609. P8-keys
   flow cursor 2175 is NOT the last baseline; the real last key
   baseline is 2557.45 (see Gates).
4. **P6-main packing.** P6 main flow ends col 1/2 y=1153 (core: col 2/2
   y=387) — the 3-line Japanese P6 gloss vs 4-line Russian gloss
   repacks the column break. Still inside bottom 1180; fixed calendar
   at dy=1300 unaffected. No visual defect on the card.
5. **D2/D3 junctions (§5 of the build):** 31 cross-script letter
   junctions on the rendered print PDF; 28 have gaps ≥2.33pt (3.11px).
   Of the 3 at 0.00pt char-bbox gap: `И`→`（` (P7 title) has 20px ink
   gap; `h`→`の` (P8 key 131, VDNKh) has 3px core-ink gap — both clean.
   `は`→`V` (P7 disclosure, `約束はVOL.9に`) has 0px ink gap at every
   threshold — but it is NOT a lost space (no space in the source),
   NOT in the D2/D3 class (both fixes apply only to runs ending with a
   space), and the shipped W50 ru-ja has the identical junction
   (`約束はVOL.8に`, also 0px) — standard Japanese typesetting, glyphs
   legible and non-overlapping. Observed, not a defect; no svglib port
   (svglib.py stays byte-identical to the core). Cross-script spaces:
   5,259, min width 2.26pt, 0 collapsed — no lost spaces. P8 `＝`:
   19 spaces before `＝`, widths 2.32–2.44pt, none collapsed — the
   zh-tw-ja lesson does not reproduce here.

## Fixes made during this build

See `FIX-LOG.md` in this directory (2 fixes: P1 bridge gloss lone `。`;
P2 word-card spill). Both re-rendered and re-gated.

**Verdict: FINAL — 0 issues.**
