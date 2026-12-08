# Proofread round 3 — 2026-w51-ja-fr (cascade self-proofread, 2026-12-07)

Self-proofread by the cascade fix agent after the watermark-only
re-fan-out from the FIXED core-ja (round-7 FINAL). The only change in
this round is the Kiyomizu photo asset crop (watermark removed); no
text, layout, or key changed. This round verified the fix in the
rendered output and re-read all 8 cards.

## The fix, verified in the rendered output

- **Watermark GONE.** P3 card (`cards/p3-bunka.png`), photo region at
  2× and bottom strip at 3×: no "REDMI NOTE 13 PRO", no
  "2026.06.18 06:49", no watermark remnant anywhere. Temple
  composition intact (roof, pillars, gate interior, lantern all
  present; crop only removed the bottom 52 px of the source asset).
  `pdftotext` of the new print PDF: "REDMI" 0×.
- **Placed asset is the fixed one.** Edition
  `assets/kiyomizu-red-house.jpg`: 960×668, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  (was 960×720, `651cb3de…`). Placement in `svg/p3-bunka.svg`
  unchanged: x=1439.5 y=200 w=422.5 h=290.
- **Only p3-bunka.svg changed.** Fresh `run.py` rebuild in scratch
  vs the shipped SVGs: 7/8 byte-identical; only `p3-bunka.svg`
  differs, and its non-image text is byte-identical to the old file
  (embedded JPEG bytes only).
- **Caption still correct.** P1 caption reads 「映画館の外観。」
  on the card; `映画館の外観` 1× and `客席` 0× in the new print
  PDF text and in `svg/p1-hyoushi.svg`. Caption was NOT touched.

## Cards read visually (all 8)

- **P1:** masthead, VIVANT lead, Geminids mini-feature, trend list,
  cinema facade photo + 「映画館の外観。」 caption, quiz Q7–Q10.
  No overflow, no overlap.
- **P2:** year-end money/lottery, 12月のことば, exercises Q11–Q28.
  Clean.
- **P3:** kanji + Kōhaku, Kiyomizu photo (watermark-free, see above),
  culture calendar, exercises Q29–Q46. The 2 TO-FILL slots on this
  page (winning kanji, Kōhaku song list) still boxed and unfilled.
- **P4:** ekiden + J1, table-tennis, exercises Q47–Q64. Clean.
- **P5:** M-1 final, microphone photo + correct caption, exercises
  Q65–Q82. Clean.
- **P6:** BOJ deep read, 『VIVANT』 whole mid-line in the middle
  column (the core Fix-1 region), chart bars correct (VIVANT 58 >
  鬼滅 55.2), clear gap before the 「グラフを読もう」 heading,
  exercises Q83–Q100. Clean.
- **P7:** language focus (A2/B1/B2), error clinic item 3 with the
  shortened 「Mets les adjectifs en い à la forme en て.」,
  golden phrases with (p. N) citations, next-issue preview. Teaser
  ends 2553.94, inside the guide. Clean.
- **P8:** test Q113–Q150 + all 150 answers; last content baseline
  y=2531.98 (true SVG `<text y>`, footer at y=2624 excluded),
  inside the 2560 guide; Tokyo Tower photo + correct caption;
  Q150 model text (166 signs) present. Clean.

## Keys spot-checked

- Q31 (Kōhaku groups): key A, 42 groups — matches the P3 article
  (20 + 21 + 1 special). Q113 (kanji announced Dec 14): key A.
  Q149: key A (De rien). P8 E-section keys 137–140 are the French
  translation-exercise prompts, keydiff=[137,138,139,140] as
  designed (same as W50 ja-fr).
- `p8.py extract`: 150/150 noted; `p8.py compare` vs core: CLEAN.
  Single-choice key distribution 64 keys, A24/B23/C17 — no reshuffle.

## Gates (re-run on the final artifacts, all green)

- `run.py`: TOTAL 150 (10/18/18/18/18/18/12/38), A2 48 / B1 75 /
  B2 27, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
  P8-keys ends y=2457; P7 teaser ends 2553.94.
- `freeze.py baseline`: 8/8 SVGs byte-identical (fresh re-run
  reproduces the shipped SVGs).
- `freeze.py diff` (core-ja r7 vs this edition): added CJK 25,
  added Latin 416 — identical to the pre-cascade diff; the cascade
  changed no text.
- Print/web text: 8/8 pages, posdiff=0, msdiff=0; `pdftotext`
  byte-identical, 52,813 B each.
- P8 answer-zone min font 9.98 pt (≥ 9.75 gate); P8 level chips
  vs core A2 9 / B1 24 / B2 2, identical.
- §1.1 SVG audit: off-palette {}, no gold, 0 stroked rects,
  VOL.8=10 (core 10), paper fills ×8, footer '·' 0.
- `spill_sweep.py`: 0 SPILL. `occlusion_audit.py`: 0 flags,
  0 new vs core. `boxtitle_check.py`: 0 DEFECT.
- `ja-fr-checks.py`: 8 golden phrases PHRASE 1 each, kinsoku [],
  P6 chart rects verified. `ja-fr-bandscan.py`: P1 top strip
  collisions ok ok; chart labels 『VIVANT』 ink end 221.08 <
  bar 338, 『鬼滅の刃』無限城編 ink end 308.0 < bar 338.
- Render (2026-12-07 22:27–22:30 UTC): lock claimed attempt 60
  (5 s tight poll; contention: fix-it-fr-r2, then cascade-ja-es),
  1,493 MB available (≥500 MB gate); `run_build.py --steps render`
  rc=0 (print PDF passthrough 9,594,857 B → font dedup 804,707 B);
  `webpdf.py` rc=0; lock released cleanly 22:30:05Z.
- New artifacts: print `Lucerna-VOL8-ja-fr.pdf` 804,707 bytes,
  SHA-256
  `50ad17bca5d9f3984986c2d35ccee6ada5bede563ddfe8accd5fcd5cab13f208`;
  web `Lucerna-VOL8-ja-fr.web.pdf` 2,371,518 bytes, SHA-256
  `a50250bc9fa7eb6f9b67e65b0766cd5a224a6457bfab9e58d3fe5e4bd629b01b`.
  Old: print 806,135 B
  `76863134502090f381111bdd7f8d0ea1c7dbee864f2bb6adcfd7326eb244a3ca`;
  web 2,383,984 B
  `b740737797432ff6a404d4ff827a6e3bd391f86eb1e925aed13d59bb427c980c`.

## Issues found

None.

**Verdict: FINAL — 0 issues.**
