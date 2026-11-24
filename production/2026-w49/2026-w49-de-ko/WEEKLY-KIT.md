# WEEKLY-KIT — 2026-W49 · German fan-out, Korean reader edition

**Edition:** `2026-w49-de-ko` (German target text, Korean explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-24 03:07–03:08 UTC (lock acquired 03:07:10 after ~10 min
polling behind other lines; run.py / render.py / webpdf.py all rc=0;
lock released correctly, owner.txt removed, lock dir kept).
First render; gates passed on the first run.

**Fix round 2026-11-24 (independent proofreader F-0 / F-ko-1):** the P6 chart
caption opening `(` was hidden — the German run ends `…). (` and the Korean
run (wide first glyph 그) was placed ~9.5px too early, covering it. Root cause:
`Page.text()` placed each run at the PIL-measured (kerned) width of the
previous run, while CairoSVG lays glyphs out by raw advance. Fix, once in the
shared caption builder (`svglib.py`): run width as the sum of per-character
advances (unkerned) for placement, plus a 1.5px ink-clearance gap between
runs. No string changed. Re-rendered 08:58–09:05 UTC (lock acquired
immediately at 08:58:39, no contention; run.py rc=0 TOTAL 150; render.py rc=0;
webpdf.py rc=0). New hashes in §6; all gates re-run green (`gates-ko.log`
in `scratch-de-fix/`, FAILURES: none). The `(` is now visible in the rendered
P6 caption (1.2px clearance, zoom-verified); caption ends 1578.4px.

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

Core copied whole, then rewritten by a translation map (`map-ko.json`, 423 keys:
reuse 293 from W48 de-ko via v5 difflib line-alignment mining, fresh-filled 132
from `fresh-ko.json`, still-missing 66 no-CJK frozen/structural keys).
Trims: `trim-ko.json`, 4 entries, 5 replacements (value-keyed; trim wins over
reuse/fresh). Explanations written natively in Korean, never translated from
Simplified Chinese. German text frozen: body, stems, answers, golden sentences,
model text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-ko (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　독일어 주간 VOL.6　독일어 텍스트　한국어 설명`,
page line `{n} / {total}쪽`, gloss prefix `주 — `.
E-section instr positional: Q137–139 forward `한국어로 번역하세요`,
Q140 reverse `독일어로 번역하세요` (W48 ko pattern). P8 keys flow W48 geometry:
join ` · `, size 13.25, lh 1.18, gap 4, separator 16. P1 quiz gap 6→3
(f.ex only). P5 image height 313→280. Edition-line spacing 7.0.
svglib CJK variant: default (ko uses the default variant, unlike ja JP and
zh-tw TC). P1 subtitle: `독일어 텍스트 · 한국어 설명 — 한국어 독자를 위한
에디션`. MUSTER label `MUSTER　모범 글(100단어)`.
Topband middle: `WÖCHENTLICH AUF DEUTSCH　주간　독일인이 읽는 독일어`
(no trim needed — verify reported no overlap). P1 kicker:
`독일어 주간　VOL.6　성 니콜라우스의 날과 대림절 제2주일` (text_w 947.1,
fits; no trim needed).

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7.3). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-ko-2.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1292/1540, P2 col3 box1 527.18, box2 880.36,
box3 1197.48, box4 1550.66 (rule 1554), P2-ex 2463/2560, P3-main 996/1560,
P3 col3 facts 527.18, vocab 979.36, undsie 1325.48, col3 1521.07,
P3-ex 1798/2560, P4-main 1076/1080 (4px margin), P4 col3 1154.49,
P4-ex 2533/2560, P5-main 1069/1080, P5 col3 facts 527.18, vocab 979.36,
undsie 1325.48, image 1728.93, P5-ex 2543/2560, P6-main 1030/1080,
P6 col3 numbers 717.71, col3 1113.75, P6-ex 2404/2560, P7-A2 1274/1480,
P7-B1 1310/1480, P7-B2 1367/1480, P7 col3 1536.5, P8-battery 1520/1555,
P8-keys 2442/2560.
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(freeze re-run by the fix builder in gates-ko.log, `scratch-de-fix/`); the core build reproduces 8/8 too.

## §6 Gates (all green, `gates-ko.log` in `scratch-de-fix/`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-ko.pdf`: 19,036,217 bytes,
  SHA-256 `9a279c4adfd9587edd6efc6374bc89b6fefe5de97323ab8cd17e1a4489477415`
  (was 19,036,241 B `e165abc0c32d…` before the 2026-11-24 F-0 fix re-render)
- Web `Die-Lucerna-VOL6-de-ko-web.pdf`: 2,273,029 bytes (<7MB),
  SHA-256 `e2a52e99babee6ae3447c5374ebd830bb4d6ada855bdf1d6cf06e9b4199001ea`
  (was 2,273,050 B `611f3af652cd…`)
- Text layers print/web: 55,174 bytes each, byte-identical, 8,095 words each.
- Text `2026-w49-de-ko.text.md`: 53,960 bytes, 1,197 lines,
  SHA-256 `d67fd3cc4557be22f1b8d43feb3262d42896b0b4a87d059b489ff14bf9c8b44b`,
  entries 597, exercises 150, header slug `2026-w49-de-ko` correct.
  (unchanged — no string changed in this fix; only `svglib.py` placement.)
- Fix verification (`verify_fix.py ko`, RC=0): P1 masthead 388.8–1561.2px;
  P6 caption line 88.0–1578.4px; `(` visible with 1.2px clearance;
  P6 chart heading 88.0–1049.1px (limit 1351.5); P7 col3 flow ends 1536.5
  (unchanged; max span bottom 1528.6px); P8 keys 2563.2px, 33px clear of the
  2596 footer rule; web PDF <7MB; text layers byte-identical.
- `verify.py` (in gates-ko.log, `scratch-de-fix/`): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　모범 글(100단어)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (in gates-ko.log, `scratch-de-fix/`): rc=0, gloss fails 0,
  orphan line-starts 0, same-baseline collisions 0.
- `tools/p8.py` (in gates-ko.log, `scratch-de-fix/`): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (in gates-ko.log, `scratch-de-fix/`): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/freeze.py diff` (in gates-ko.log, `scratch-de-fix/`): added CJK characters 0;
  added Latin strings 160 (the Korean explanations, expected).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero CJK in `<text>` (0 hits); no other-language
  fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 kicker fits, teaser
  `이번 주는 성 니콜라우스의 날　더비의 밤` starts 1376.0, 38.5px clear of
  the German headline (ends 1337.5); P2 `DAS PERFEKT` bridge 1 line; P4 gloss
  4 lines, Und Sie box ends inside its box clear of the fixture table;
  P5 1903-calendar caption + credit clear of the exercises; P7 col3 ends
  1536.5, 11.5px clear of the 1548 Sätze divider; P8 keys end above the
  footer rule.

## §7 Defects fixed (build rounds, 2026-11-24)

All from Korean text running longer than the Chinese it replaced.
Round history: run-ko-1: P1-headline +120, P2 box4 1579.66, P5 image 1792.46
(P4 col3 1154.49, P7 col3 1536.5 and P8-keys 2442 already fit); run-ko-2
(4 trims): zero overflow, verify RC=0; render 03:07 → gates RC=0 first try.
The cleanest first round of the CJK set — no P4/P5/P6-main overflows, no
P8-keys trim, no P7 trim, no topband/teaser/kicker trim.

1. **P1 headline +120px**: numbers-box items 1 and 2 were 3 lines each
   (orphans `다)` and `선두)`). Trim: item 1 →
   `(성 니콜라우스의 날과 대림절 제2주일)` (drops `은 같은 날이다`),
   item 2 → `(승점 24점의 도르트문트가 선두)` (drops `10라운드 후`) —
   both 3 lines → 2, saves 55.4px — + P1 quiz gap 6→3 (saves 15px) →
   ex 6 fits naturally, ends 1815/1828. (Item 3 was already 2 lines.)
2. **P2 box4 1579.66**: Und Sie gloss 3 lines made box4 end 1579.66 (same
   class as en/es/fr/it/pt/nl/ru/ja round 1, but only 1 line over here).
   Trim: P2 Und Sie gloss →
   `대림절 달력이 있어요? 첫 작은 문 뒤에는 무엇이 있었어요? 독일어로 두
   문장 써 주세요.` (3 lines → 2, saves 29px; drops `번` and `보내`).
   Box3 ends 1197.48, box4 1550.66 — core-identical.
3. **P5 col3 image 1792.46** (past the 1744 exercises hline by 48.46px):
   vocab `der Top-Künstler — 가장 많이 들은 아티스트` was 2 lines at the
   21.5pt serif draw size `[30, 2]` (orphan `트` — same class as ja §7.6).
   Trim → `der Top-Künstler — 최다 청취 아티스트` (1 line `[29]`; the
   gloss keeps the full `가장 많이 들은 아티스트`). Together with image
   height 313→280: vocab ends 979.36, Und Sie 1325.48 (already 3 lines,
   no trim needed), image 1728.93 (core 1732.93).
4. **Boxtitle**: `IN DIESER AUSGABE　이번 호 내용` 24→22,
   `DER WERKZEUGKASTEN　도구 상자` 23→21.
   (All other boxtitles fit unpatched, including `MUSTER　모범 글(100단어)`.)
5. **No trim needed**: P4-main 1076, P5-main 1069, P6-main 1030 (all glosses
   fit as built); P4 Und Sie box 1154.49 (Korean text already 3 lines);
   P7 Leserbriefe note kept at full 5 lines (col3 1536.5, 11.5px clear);
   P8-keys 2442/2560 (fits as built); P1 teaser/kicker/topband all fit
   as built (teaser 38.5px clear, kicker text_w 947.1).
6. **P6 chart caption `(` hidden (F-0 / F-ko-1, independent proofreader,
   2026-11-24)**: the caption's opening `(` was swallowed — the German run
   ends `…). (` and the Korean run (wide first glyph 그) was placed ~9.5px
   too early, covering it. Root cause (measured, not guessed): `Page.text()`
   placed each run at the PIL-measured kerned width of the previous run,
   while CairoSVG lays glyphs out by raw advance. Fix, once in the shared
   caption builder (`svglib.py`): unkerned run placement (sum of
   per-character advances) + 1.5px ink-clearance gap. No string changed.
   Re-rendered 2026-11-24; the `(` is now visible in the rendered P6
   caption (1.2px clearance, zoom-verified) and the caption ends 1578.4px.
   All gates re-run green (`gates-ko.log`, `scratch-de-fix/`).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P8-keys flow ends 2442/2560 (118px under — no 1px accounting overrun).
- P3 col-3 ends 1521.07 (no flag, no overlap).
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.
- P7 col-3 clearance is 11.5px (ends 1536.5 vs the 1548 divider).
- P4 col-3 clearance is 1.5px (box ends 1154.49 vs the 1156 table band):
  the same value as pt/nl/ru/ja, gates-clean (occlusion 0 flags).
- The P5 vocab says `최다 청취 아티스트` while the P5 gloss says
  `가장 많이 들은 아티스트` — the vocab is the short form; the gloss keeps
  the full form.
- Cosmetic only: the P6 bar-chart caption renders with a tight-looking
  space before `(그날까지…` at card resolution; the space is in the source
  string and the SVG — not a defect.
- The `MUSTER　모범 글(87단어)` map entry is untouched (an alternate 87-word
  label in the map, not drawn in this edition).

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (422 bytes, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-ko-1.log`, FAILURES: none); visual card check 8/8.
