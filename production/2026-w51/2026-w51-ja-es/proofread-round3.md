# Proofread round 3 — 2026-w51-ja-es (cascade self-proofread, 2026-12-07)

Cascade fix agent self-proofread after re-fan-out from the FIXED core-ja
(r5 render; core round-7 independent proofread FINAL, 0 issues).
Scope: the two cascade fixes + a full visual read of all 8 re-rendered cards.

## The two cascade fixes — verified in the rendered output

### 1. P1 caption: `映画館の客席` → `映画館の外観。` — FIXED

- `content12.py:122` now reads
  「映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）」.
- P1 card read visually: the caption under the Opéra cinema facade photo
  reads 「映画館の外観。」; the photo is plainly the building exterior
  (arched windows, balconies, ornate pink facade) — caption now matches
  the image. Credit line unchanged
  (「写真：Renhour48 — CC0（Wikimedia Commons）」).
- `客席` occurs 0 times in all 8 SVGs, in both PDFs' text layers, in
  `2026-w51-ja-es.text.md`, and in all `.py` sources (the only remaining
  `客席` hits in the edition dir are the historical record in
  `proofread-round2.md`, which describes the old caption).
- `映画館の外観` occurs 1× in `svg/p1-hyoushi.svg` and 1× in each PDF's
  text layer. P1 SVG text diff vs the old build is exactly this one
  string (all other P1 text elements byte-identical).

### 2. Kiyomizu watermark — GONE

- Placed asset `assets/kiyomizu-red-house.jpg` is the cropped version:
  960×668, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  (was 960×720, `651cb3de…`).
- P3 SVG embeds exactly that asset (embedded JPEG SHA matches the asset);
  placement unchanged (x=1439.5 y=200 w=422.5 h=290); P3 text identical
  to the old build.
- P3 photo viewed at 2× on the rendered card, plus a 2× bottom strip:
  no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no watermark remnant
  in any corner. Temple composition intact (roof, pillars, gate
  interior all present); the crop cuts only the bottom 52 px of
  foreground.
- P3 card caption unchanged and correct:
  「清水寺の朝の風景。今年の漢字の発表は、12月14日です。」

## Full visual read — all 8 cards

- **P1:** masthead, headline, lead, gloss box (1-line
  `la recaudación en taquilla` — the round-3 occlusion fix holds),
  numbers box, quiz Q7–Q10, footer
  `Lucerna　SEMANARIO JAPONÉS VOL.8　Texto en japonés　Explicaciones en español`,
  `Página 1 de 8`. No overflow, no overlap.
- **P2:** feature, Nota glosses, numbers/words boxes, exercises Q11–Q28
  (A–D). No defects.
- **P3:** feature, Kiyomizu photo (see above), culture calendar, Q29–Q46.
  The "CUTIE / STREET" break falls between the two words of the group
  name (normal line breaking, already adjudicated). TO-FILL boxes for
  the kanji result and Kōhaku song list are boxed and unfilled, by design.
- **P4:** ekiden + J1 feature, table-tennis result box, Q47–Q64.
  TO-FILL for the ekiden winners boxed and unfilled, by design.
- **P5:** M-1 feature, microphone photo with correct caption
  「マイク。M-1の決勝は、12月20日です。」, Q65–Q82. TO-FILL for the
  M-1 winner boxed and unfilled, by design.
- **P6:** BOJ feature — 『VIVANT』 whole mid-line (the core round-2 fix
  holds); chart bars correct (VIVANT 58 > 鬼滅 55.2); clear gap between
  the feature end and the 「グラフを読もう」 heading; Q83–Q100.
  TO-FILL for the BOJ decision boxed and unfilled, by design.
- **P7:** A2/B1/B2 language columns, frame title
  「今週のフレーム　Estructura」 fits (the round-4 boxtitle fix holds),
  error clinic, reader letter, 8 golden phrases with Spanish
  translations (all page cites present: págs. 1/2/3/4/5/7), Q101–Q112.
- **P8:** test Q113–Q150, Tokyo Tower photo with correct caption, all
  150 answer keys with Spanish notes (spot-checked keys 1–150 against
  the stems; E-section translation keys 137–140 in Spanish as expected).
  Last key (150) sits clear of the footer; no crowding at the bottom.

## Gates (re-run after the cascade render, `gates/gates-ja-es.json`)

- run.py: TOTAL 150, 0 HEAD TOO WIDE / 0 FLOW OVERFLOW /
  0 BOX TITLE TOO WIDE. Levels A2 48 / B1 75 / B2 27.
- p8 extract 150/150; compare CLEAN, keydiff=[137, 138, 139, 140]
  (E-section translation keys, same as W50 precedent, expected).
- Freeze repro 8/8. Freeze diff vs core byte-identical to the original
  build (CJK added 21 chars — U+3000 ×8 + 13 Japanese headwords quoted
  in Spanish notes; Latin added 424 strings; no residual Chinese).
- Print/web text: PyMuPDF position-sorted token diff 0, pdftotext
  byte-identical (52,801 B each). Both PDFs 8 pages.
- P8 answer-zone min font 9.98 pt (≥ 9.75). **P8 true last baseline
  y = 2530.3** (SVG `<text y>` 2530.348 = PDF span-origin 2530.3;
  guide 2560, 29.7 px margin). Footer at y=2624 excluded.
- P8 level chips match core (A2 9 / B1 24 / B2 2). §1.1 SVG audit:
  VOL.8 ×10, paper fills 8, off-palette none. Spill 0 SPILL.
  Occlusion 0 flags (core 0, NEW 0). Boxtitle 0 DEFECT
  (41 titles, 479 body lines).
- ja-core-checks: 8 golden phrases ×1, KINSOKU [], P6 chart rects
  `[('1540','1276')]`; bandscan: collisions ok ok, chart labels
  『VIVANT』 ink end 221.08 < bar 338,
  『鬼滅の刃』無限城編 ink end 308.0 < bar 338.

## Build artifacts (cascade)

- Print PDF: `Lucerna-VOL8-JA-ES.pdf`, 803,507 B (< 1 MB),
  SHA-256 `0951b269e2d2d5d74dff15ffc5bd8a1c9299f5575d0aff701b025e6a9d161d69`.
- Web PDF: `Lucerna-VOL8-JA-ES-web.pdf`, 2,368,996 B,
  SHA-256 `cbfdba6a8a62f36224a4ff7093951d4e789ba891750bef8e845f411ea52e7a09`.
- `.text.md`: 54,940 B (same size as before — the caption fix is
  character-count neutral), SHA-256
  `ded60d50a7363d3da98e07f2f2f579975bac1ff9af76478f46901b765e622f28`.
  ABSTRACT.txt unchanged
  (`209cd40fc181dd5ecb7b6f8ef403d2d3bcf992c1193f543a64f578b30c699d71`).
- Only 2 SVGs changed vs the original build: p1 (caption text only)
  and p3 (embedded image bytes only); the other 6 are byte-identical.
- Render lock claimed 22:24:05Z, released 22:27:13Z, 1,194 MB
  available (≥500 MB gate). No extra slimming needed (803,507 B < 1 MB).

## Notes (not defects)

- The 5 TO-FILL boxes (kanji result, Kōhaku songs, ekiden winners,
  M-1 winner, BOJ decision) remain boxed and unfilled — they depend on
  events on/after Dec 14 and are filled by the fill round, per KIT §6.
- Round-2's NOT FINAL caption issue is the only item this cascade
  changed; nothing else in the edition moved.

**Verdict: FINAL — 0 issues.**
