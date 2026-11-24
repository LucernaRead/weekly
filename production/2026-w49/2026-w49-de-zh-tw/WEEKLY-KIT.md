# WEEKLY-KIT — 2026-W49 · German fan-out, Traditional Chinese reader edition

**Edition:** `2026-w49-de-zh-tw` (German target text, Traditional Chinese explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-24 03:15–03:18 UTC (lock acquired 03:15:52 immediately,
no wait; run.py / render.py / webpdf.py all rc=0; lock released correctly,
owner.txt removed, lock dir kept). First render; gates passed on the first run.

**Fix round 2026-11-24 (independent proofreader F-0 / F-zh-tw-1):** the P6
chart caption opening `(` was hidden — the German run ends `…). (` and the
Traditional Chinese run (wide first glyph 截) was placed ~9.5px too early,
covering it. Root cause: `Page.text()` placed each run at the PIL-measured
(kerned) width of the previous run, while CairoSVG lays glyphs out by raw
advance. Fix, once in the shared caption builder (`svglib.py`, TC-face
routing kept): run width as the sum of per-character advances (unkerned) for
placement, plus a 1.5px ink-clearance gap between runs. No string changed.
Re-rendered 09:20–09:36 UTC (lock acquired ~09:31 after polling behind
zh-tw-fix2 (zh-tw-fr) and nl-fix2-ru; run.py rc=0 TOTAL 150; render.py rc=0;
webpdf.py rc=0). New hashes in §6; all gates re-run green (`gates-zh-tw.log`
in `scratch-de-fix/`, FAILURES: none). The `(` is now visible in the rendered
P6 caption (1.3px clearance, zoom-verified); caption ends 1593.0px.

## §1 Contents

| Page | Section | Level | Ex. |
|---|---|---|---|
| P1 | Nikolaus und zweiter Advent — ein Sonntag, zwei Feste (lead, 45 chars) | A2 | 10 |
| P2 | Das erste Türchen: Adventskalender, Barbaratag und kalte Tage | A2 | 18 |
| P3 | Wer war der Nikolaus? Vom Bischof zum Schoko-Nikolaus | A2→B1 | 18 |
| P4 | Bundesliga MD12: Ruhr derby; DFB-Pokal R16; Handball-EM der Frauen | B1 | 18 |
| P5 | Spotify Wrapped; Wichteln; 1903 Advent calendar | B1 | 18 |
| P6 | 2027 federal budget €560.92bn; electricity-tax row; Hanukkah | B2 | 18 |
| P7 | Sprache: Komparativ, weil-Sätze, Sätze der Woche, Fehlerklinik | A2/B1/B2 | 12 |
| P8 | Schluss test + Schreiben (MUSTER 100 words) + all answers | mixed | 38 |

Levels A2 69 / B1 67 / B2 14. Types: as core (see core KIT §1).
TO-FILL 6 slots carried over as-is (filled in the 29 Nov fill round).

## §2 Source core fingerprint (verified before any work, re-verified 2026-11-23)

- Print `Die-Lucerna-VOL6-de.pdf`: 18,637,935 bytes,
  SHA-256 `aee92a712c6a4db081bef09e6b46b7a8e09aee63eb3047dcb9c728b5f5eb3009`
- Web `Die-Lucerna-VOL6-de-web.pdf`: 2,371,962 bytes,
  SHA-256 `47258943c58b8bbafa1d1d3dda81dcaa4bbf826dac3c98f5e259df88d0d06bcd`
- Text `2026-w49-de-zh-cn.text.md`: 51,040 bytes,
  SHA-256 `47fb3b4737ce0191a39abf3afb9475208f80cf4f7288eabd4dfd9f810ab46c11`
- Text layers print/web both 51,771 bytes, byte-identical.
- Core KIT: three proofread rounds done (D1–D5, defects 1–7 + 2 follow-ons,
  N1 Handball-EM row). P8 min font 10.125pt (core).

## §3 Method (W49 de fan-out pipeline, `scratch-de-fanout/`)

Core copied whole, then rewritten by a translation map (`map-zh-tw.json`,
413 keys: reuse 265 from W48 de-zh-tw via v5 difflib line-alignment mining,
fresh-filled 143 from `fresh-zh-tw.json`). No trim file was needed
(`trim-zh-tw.json` does not exist — see §7). Explanations written natively
in Traditional Chinese, never converted from the Simplified core and never
translated from Simplified Chinese. German text frozen: body, stems,
answers, golden sentences, model text byte-identical to the core
(see §6 freeze diff).
Furniture from W48 de-zh-tw (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　德文週刊 VOL.6　德文文本　繁體中文解說`,
page line `第 {n} 頁／共 {total} 頁`, gloss prefix `註 — `.
E-section instr positional: Q137–139 forward `譯成繁體中文`,
Q140 reverse `譯成德文` (W48 zh-tw pattern). P8 keys flow W48 geometry:
join ` · `, size 13.25, lh 1.18, gap 4, separator 16. P1 quiz gap 6→3
(f.ex only). P5 image height kept at 313 (no crop needed — see §7).
Edition-line spacing 7.0. svglib CJK variant TC. P1 subtitle:
`德文文本・繁體中文解說 — 繁體中文讀者版`. MUSTER label
`MUSTER　範文（100 詞）`. Topband middle:
`WÖCHENTLICH AUF DEUTSCH　每週一刊　德國人讀的德文` (no trim needed —
verify reported no overlap). P1 kicker:
`德文週刊　VOL.6　聖尼古拉日與第二主日` (text_w 798.1, fits; no trim needed).

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). **No image change at all in this
edition** — the P5 Advent-calendar image is kept at the full 313 height
(the only de edition where no crop was needed; see §7). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-zh-tw-2.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1292/1540, P2 col3 box1 527.18, box2 880.36,
box3 1197.48, box4 1550.66 (rule 1554), P2-ex 2463/2560, P3-main 996/1560,
P3 col3 facts 527.18, vocab 979.36, undsie 1296.48, col3 1492.07,
P3-ex 1798/2560, P4-main 1076/1080 (4px margin), P4 col3 1125.49,
P4-ex 2533/2560, P5-main 1069/1080, P5 col3 facts 527.18, vocab 979.36,
undsie 1296.48, image 1732.93 (core value, 313 tall), P5-ex 2543/2560,
P6-main 1030/1080, P6 col3 numbers 717.71, col3 1086.06, P6-ex 2404/2560,
P7-A2 1274/1480, P7-B1 1310/1480, P7-B2 1367/1480, P7 col3 1508.5,
P8-battery 1409/1555, P8-keys 2301/2560.
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(freeze re-run by the fix builder in gates-zh-tw.log, `scratch-de-fix/`); the core build reproduces 8/8 too.

## §6 Gates (all green, `gates-zh-tw.log` in `scratch-de-fix/`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-zh-tw.pdf`: 18,697,761 bytes,
  SHA-256 `79de677c1e404f87fb32aa9877077e096adea0812d12a6578ca9bd9edf8b0e21`
  (was 18,697,812 B `68633a623e1d…` before the 2026-11-24 F-0 fix re-render)
- Web `Die-Lucerna-VOL6-de-zh-tw-web.pdf`: 2,461,216 bytes (<7MB),
  SHA-256 `9fddf812efbec829c55a25ef985a0355d1651186d810b14e275c0ba3dec7dff6`
  (was 2,461,257 B `ca87167fe047…`)
- Text layers print/web: 51,861 bytes each, byte-identical, 7,278 words each.
- Text `2026-w49-de-zh-tw.text.md`: 50,698 bytes, 1,197 lines,
  SHA-256 `63dae9cd6971e99f186bcc4a59c5f0c36bc641bbed3e9e1e663742ff0db0dd8b`,
  entries 597, exercises 150, header slug `2026-w49-de-zh-tw` correct.
  (unchanged — no string changed in this fix; only `svglib.py` placement.)
- Fix verification (`verify_fix.py zh-tw`, RC=0): P1 masthead 559.3–1390.8px;
  P6 caption line 88.0–1593.0px; `(` visible with 1.3px clearance;
  P6 chart heading 88.0–897.7px (limit 1351.5); P7 col3 flow ends 1508.5
  (unchanged; max span bottom 1500.6px); P8 keys 2563.2px, 33px clear of the
  2596 footer rule; web PDF <7MB; text layers byte-identical.
- `verify.py` (in gates-zh-tw.log, `scratch-de-fix/`): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　範文（100 詞）`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (in gates-zh-tw.log, `scratch-de-fix/`): rc=0, gloss fails 0,
  orphan line-starts 0, same-baseline collisions 0.
- `tools/p8.py` (in gates-zh-tw.log, `scratch-de-fix/`): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (in gates-zh-tw.log, `scratch-de-fix/`): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/freeze.py diff` (in gates-zh-tw.log, `scratch-de-fix/`): added CJK characters 0;
  added Latin strings 132 (the Traditional Chinese explanations, expected).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero simplified-only chars in `<text>` (0 hits —
  the edition is Traditional throughout; no Simplified leakage from the
  core); no other-language fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 kicker fits, teaser
  `本週聖尼古拉日　德比之夜` starts 1508.0, 170.5px clear of the German
  headline (ends 1337.5); P2 `DAS PERFEKT` bridge 1 line; P4 gloss 4 lines,
  Und Sie box ends inside its box clear of the fixture table; P5
  1903-calendar caption + credit clear of the exercises; P7 col3 ends
  1508.5, 39.5px clear of the 1548 Sätze divider; P8 keys end above the
  footer rule.

## §7 Defects fixed (build rounds, 2026-11-24)

Round history: run-zh-tw-1: P1-headline 1833/1828 (+5, no OVERFLOW flag —
the last quiz element ended 5px past the bottom); everything else fit as
built (P2 box4 1550.66, P4 col3 1125.49, P5 image 1732.93, P7 col3 1508.5,
P8-keys 2301). run-zh-tw-2 (quiz-gap constant only): P1-headline 1815;
render 03:15 → gates RC=0 first try. The cleanest edition of the whole
de fan-out — zero trim entries.

1. **P1 headline +5px**: all three numbers-box items were already 2 lines
   each, so the 5px overrun was purely the quiz gap (6, the default — zh-tw
   was not in `P1_QUIZ_GAP`). Fix: add `"zh-tw": 3` to `P1_QUIZ_GAP` in
   `apply_edition.py` (saves 15px: 3px × 5 inter-exercise gaps) →
   P1-headline 1815/1828. No text trim was needed anywhere in this edition.
2. **No trim needed**: P2 box4 1550.66 (Und Sie gloss already 2 lines),
   P4-main 1076 / P5-main 1069 / P6-main 1030 (all glosses fit as built),
   P4 Und Sie box 1125.49 (Chinese text already 3 lines — 29px shorter
   than the pt/nl/ru/ja/ko boxes), P5 image 1732.93 at full 313 height
   (vocab and Und Sie already 1 and 3 lines — no crop needed, the only
   edition that kept the full image), P7 Leserbriefe note kept at full
   5 lines (col3 1508.5, 39.5px clear), P8-keys 2301/2560 (fits as built),
   P1 teaser/kicker/topband all fit as built (teaser 170.5px clear, kicker
   text_w 798.1).
3. **Boxtitle**: `DER WERKZEUGKASTEN　工具箱` 23→22.
   (All other boxtitles fit unpatched, including `MUSTER　範文（100 詞）`.)
4. **P6 chart caption `(` hidden (F-0 / F-zh-tw-1, independent proofreader,
   2026-11-24)**: the caption's opening `(` was swallowed — the German run
   ends `…). (` and the Traditional Chinese run (wide first glyph 截) was
   placed ~9.5px too early, covering it. Root cause (measured, not guessed):
   `Page.text()` placed each run at the PIL-measured kerned width of the
   previous run, while CairoSVG lays glyphs out by raw advance. Fix, once in
   the shared caption builder (`svglib.py`, TC-face routing kept): unkerned
   run placement (sum of per-character advances) + 1.5px ink-clearance gap.
   No string changed. Re-rendered 2026-11-24; the `(` is now visible in the
   rendered P6 caption (1.3px clearance, zoom-verified) and the caption ends
   1593.0px. All gates re-run green (`gates-zh-tw.log`, `scratch-de-fix/`).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P8-keys flow ends 2301/2560 (259px under — no 1px accounting overrun).
- P8-battery ends 1409/1555 (the shortest battery of the set — the Chinese
  E-section instructions are compact).
- P3 col-3 ends 1492.07 (roomiest of the set; no flag, no overlap).
- P5 image 313 tall (full height, NOT cropped — the only de edition that
  kept the full 1903 calendar illustration).
- P7 col-3 clearance is 39.5px (ends 1508.5 vs the 1548 divider).
- P4 col-3 clearance is 30.5px (box ends 1125.49 vs the 1156 table band —
  roomier than the 1.5px of pt/nl/ru/ja/ko, gates-clean).
- The teaser says `德比` (not `打吡`) and the kicker says `聖尼古拉日`
  — these are the fresh translation's choices; Traditional throughout,
  no Simplified leakage (residual scan 0 hits).
- Cosmetic only: the P6 bar-chart caption renders with a tight-looking
  space before `(截至當日…` at card resolution; the space is in the source
  string and the SVG — not a defect.
- The `MUSTER　範文（87 詞）` map entry is untouched (an alternate 87-word
  label in the map, not drawn in this edition).

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (358 bytes, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-zh-tw-1.log`, FAILURES: none); visual card check 8/8.
