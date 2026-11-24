# WEEKLY-KIT — 2026-W49 · German fan-out, Japanese reader edition

**Edition:** `2026-w49-de-ja` (German target text, Japanese explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-24 02:45–02:47 UTC (lock acquired 02:45:39 after ~15 min
polling behind other lines; run.py / render.py / webpdf.py all rc=0;
lock released correctly, owner.txt removed, lock dir kept).
First render; gates passed on the first run.

**Fix round 2026-11-24 (independent proofreader F-0 / F-ja-1):** the P6 chart
caption opening `(` was hidden — the German run ends `…). (` and the Japanese
run (wide first glyph そ) was placed ~9.5px too early, covering it. Root cause:
`Page.text()` placed each run at the PIL-measured (kerned) width of the
previous run, while CairoSVG lays glyphs out by raw advance. Fix, once in the
shared caption builder (`svglib.py`, JP-face routing kept): run width as the
sum of per-character advances (unkerned) for placement, plus a 1.5px
ink-clearance gap between runs. No string changed. Re-rendered 08:20–08:43
UTC (lock acquired ~08:36 after polling behind a zh-tw-proof-r2 `sleep 1800`
holding the lock; run.py rc=0 TOTAL 150; render.py rc=0; webpdf.py rc=0).
New hashes in §6; all gates re-run green (`gates-ja.log` in `scratch-de-fix/`,
FAILURES: none). The `(` is now visible in the rendered P6 caption (1.3px
clearance, zoom-verified); caption ends 1690.5px.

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

Core copied whole, then rewritten by a translation map (`map-ja.json`, 422 keys:
reuse 290 from W48 de-ja via v5 difflib line-alignment mining, fresh-filled 134
from `fresh-ja.json`, still-missing 66 no-CJK frozen/structural keys).
Trims: `trim-ja.json`, 7 entries, 10 replacements (value-keyed; trim wins over
reuse/fresh). Explanations written natively in Japanese, never translated from
Simplified Chinese. German text frozen: body, stems, answers, golden sentences,
model text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-ja (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　ドイツ語週刊 VOL.6　ドイツ語テキスト　日本語解説`,
page line `{n} / {total} ページ`, gloss prefix `注 — `.
E-section instr positional: Q137–139 forward `日本語に訳しなさい`,
Q140 reverse `ドイツ語に訳しなさい` (W48 ja pattern). P8 keys flow W48 geometry:
join ` · `, size 13.25, lh 1.18, gap 4, separator 16. P1 quiz gap 6→3
(f.ex only). P5 image height 313→280. Edition-line spacing 7.0.
svglib CJK variant JP. P1 subtitle: `ドイツ語テキスト・日本語解説 —
日本語話者向けエディション`. MUSTER label `MUSTER　模範文 (100語)`.
Topband middle: `WÖCHENTLICH AUF DEUTSCH　週刊　ドイツ人が読むドイツ語`
(no trim needed — verify reported no overlap). P1 kicker:
`ドイツ語週刊　VOL.6　聖ニコラスの日と待降節第2主日` (text_w 926.6,
fits; no trim needed).

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7.6). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-ja-3.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1322/1540, P2 col3 box1 527.18, box2 880.36,
box3 1197.48, box4 1550.66 (rule 1554), P2-ex 2463/2560, P3-main 996/1560,
P3 col3 facts 527.18, vocab 979.36, undsie 1325.48, col3 1521.07,
P3-ex 1798/2560, P4-main 1076/1080 (4px margin), P4 col3 1154.49,
P4-ex 2533/2560, P5-main 1069/1080, P5 col3 facts 527.18, vocab 979.36,
undsie 1325.48, image 1728.93, P5-ex 2543/2560, P6-main 1030/1080,
P6 col3 numbers 717.71, col3 1141.44, P6-ex 2404/2560, P7-A2 1274/1480,
P7-B1 1310/1480, P7-B2 1367/1480, P7 col3 1480.5, P8-battery 1520/1555,
P8-keys 2497/2560.
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(freeze re-run by the fix builder in gates-ja.log, `scratch-de-fix/`); the core build reproduces 8/8 too.

## §6 Gates (all green, `gates-ja.log` in `scratch-de-fix/`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-ja.pdf`: 21,977,605 bytes,
  SHA-256 `70eeb2b55e8be4cc29eaf970f6b33adaaf487ce2fc551a21e0635c1f5636b58b`
  (was 21,977,786 B `faed75ca06e7…` before the 2026-11-24 F-0 fix re-render)
- Web `Die-Lucerna-VOL6-de-ja-web.pdf`: 2,444,642 bytes (<7MB),
  SHA-256 `ef173204643fe4ce1c756080c66c73e665dfb14c5ba5f2b79b611881c3084744`
  (was 2,444,822 B `ae7c1de961ea…`)
- Text layers print/web: 55,354 bytes each, byte-identical, 7,233 words each.
- Text `2026-w49-de-ja.text.md`: 54,022 bytes, 1,197 lines,
  SHA-256 `4ca5b8c6f1b1406cc2066267204976af1afa703f19ac4aa883d273cefc228e31`,
  entries 597, exercises 150, header slug `2026-w49-de-ja` correct.
  (unchanged — no string changed in this fix; only `svglib.py` placement.)
- Fix verification (`verify_fix.py ja`, RC=0): P1 masthead 415.2–1534.9px;
  P6 caption line 88.0–1690.5px; `(` visible with 1.3px clearance;
  P6 chart heading 88.0–1053.7px (limit 1351.5); P7 col3 flow ends 1480.5
  (unchanged; max span bottom 1472.6px); P8 keys 2563.2px, 33px clear of the
  2596 footer rule; web PDF <7MB; text layers byte-identical.
- `verify.py` (in gates-ja.log, `scratch-de-fix/`): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　模範文 (100語)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (in gates-ja.log, `scratch-de-fix/`): rc=0, gloss fails 0,
  orphan line-starts 0, same-baseline collisions 0.
- `tools/p8.py` (in gates-ja.log, `scratch-de-fix/`): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (in gates-ja.log, `scratch-de-fix/`): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/freeze.py diff` (in gates-ja.log, `scratch-de-fix/`): added CJK characters 0;
  added Latin strings 134 (the Japanese explanations, expected).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero simplified-only chars in `<text>` (0 hits);
  no other-language fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 kicker fits, teaser
  `今週は聖ニコラスの日　ダービーの夜` starts 1373.5, 36px clear of the
  German headline (ends 1337.5); P2 `DAS PERFEKT` bridge 1 line; P4 gloss
  4 lines, Und Sie box ends inside its box clear of the fixture table;
  P5 1903-calendar caption + credit clear of the exercises; P7 col3 ends
  1480.5, 67.5px clear of the 1548 Sätze divider; P8 keys end above the
  footer rule.

## §7 Defects fixed (build rounds, 2026-11-24)

All from Japanese text running longer than the Chinese it replaced.
Round history: run-ja-1: P1-headline +120, P5-main +247, P2 box4 1608.66,
P4 col3 1183.49, P5 image 1821.46, P7 col3 1564.5, P8-keys 2497 (fits);
run-ja-2 (7 trims): zero overflow, verify RC=0, but P5 image 1759.46
(still 15.46px past the 1744 hline — §7.6); run-ja-3 (vocab 1-line fix):
all flows fit; render 02:45 → gates RC=0 first try.

1. **P1 headline +120px**: numbers-box item 2 was 3 lines
   (`(ドルトムントが10節を終えて勝ち点24で首位)`). Trim →
   `(勝ち点24のドルトムントが首位)` (3 lines → 2, saves 27.7px) + P1
   quiz gap 6→3 (saves 15px) → ex 6 fits naturally, ends 1815/1828.
   (Items 1 and 3 were already 2 lines each.)
2. **P2 box4 1608.66**: Und Sie gloss 4 lines made box4 end 1608.66 (same
   class as en/es/fr/it/pt/nl/ru round 1). Trim: P2 Und Sie gloss →
   `アドベントカレンダーはある?小窓1は何だった?ドイツ語で2文書いて!`
   (4 lines → 2, saves 58px). Box3 ends 1197.48, box4 1550.66 —
   core-identical. (Japanese needs ~19 CJK chars/line at 20px sans, so a
   2-line gloss is at most ~38 chars.)
3. **P5-main +247px**: main-flow gloss was 6 lines (247px box, clamped past
   the 1080 bottom). Trim: `das Wrapped = 年間まとめ · das Wichteln =
   プレゼント交換 · das Schrottwichteln = おもしろ交換 ·
   der Top-Künstler = 最も聴いたアーティスト · das Thanksgiving = 感謝祭。`
   (6 lines → 5 — drops `(アメリカ)` and shortens `おもしろプレゼント交換`
   → `おもしろ交換`; the last line was the orphan `。」`) → P5-main 1069/1080.
4. **P4 col3 1183.49** (same COVER class as ru §7.13): the Und Sie box
   ended past the fixture table (bands from y=1156). Trim: Japanese Und
   Sie text 4 lines → 3:
   `シャルケとドルトムント、どちらを応援しますか。ダービーはどちらが
   勝ちますか。2文書いて送ってください。` (drops `ルール・` and
   `ドイツ語で` — the German lines above carry both) → box ends 1154.49,
   exactly the pt/nl/ru value.
5. **P7 Leserbriefe +16.5px** → col-3 ended 1564.5, past the 1548 Sätze
   divider. Trim: editor's-example note →
   `編集部による例:手紙は届かず、VOL.7参照。作文を送ってください!`
   (5 lines → 2, saves 87px). Col-3 ends 1480.5 (67.5px clear — the
   roomiest of the it/pt/nl/ru/ja set).
6. **P5 col3 image past the exercises hline — the vocab is drawn at
   21.5pt serif, not 20px sans** (new lesson vs ru): my wrap test at
   20px sans said `der Top-Künstler — トップアーティスト` is 1 line, but
   the col-3 vocab words are drawn with `p.para(..., 21.5, "serif", ...)`
   and the box height formula counts `wrap(t, "serif", False, 21.5,
   CW-44)` — at 21.5pt serif the word is 2 lines `[27, 1]` (orphan `ト`),
   so the vocab box stayed 30.53px too tall and the image ended 1759.46.
   Fix: `der Top-Künstler — 1位アーティスト` (1 line `[27]` at 21.5 serif;
   the narrow Latin digit `1` buys the needed width). Together with the
   Und Sie gloss 4→3 lines (`2026年、一番聴いたアーティストは誰ですか。
   学校や職場でプレゼント交換をしますか。ドイツ語で2文書いてください。`)
   and image height 313→280: vocab ends 979.36, Und Sie 1325.48, image
   1728.93 (core 1732.93). Lesson: always wrap-test vocab words at the
   draw size/font (21.5 serif), not the gloss size (20 sans).
7. **Boxtitle**: `IN DIESER AUSGABE　今号の内容` 24→22,
   `DER WERKZEUGKASTEN　道具箱` 23→22.
   (All other boxtitles fit unpatched, including `MUSTER　模範文 (100語)`.)
8. **No P8-keys trim needed**: P8-keys 2497/2560 fits as built (Japanese
   keys are shorter than the Latin-edition ones). No P8 head trim needed
   either (no HEAD TOO WIDE in run-ja-1).
9. **P6 chart caption `(` hidden (F-0 / F-ja-1, independent proofreader,
   2026-11-24)**: the caption's opening `(` was swallowed — the German run
   ends `…). (` and the Japanese run (wide first glyph そ) was placed ~9.5px
   too early, covering it. Root cause (measured, not guessed): `Page.text()`
   placed each run at the PIL-measured kerned width of the previous run,
   while CairoSVG lays glyphs out by raw advance. Fix, once in the shared
   caption builder (`svglib.py`, JP-face routing kept): unkerned run
   placement (sum of per-character advances) + 1.5px ink-clearance gap.
   No string changed. Re-rendered 2026-11-24; the `(` is now visible in the
   rendered P6 caption (1.3px clearance, zoom-verified) and the caption ends
   1690.5px. All gates re-run green (`gates-ja.log`, `scratch-de-fix/`).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P8-keys flow ends 2497/2560 (63px under — no 1px accounting overrun).
- P3 col-3 ends 1521.07 (roomiest of the set; no flag, no overlap).
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.
- P7 col-3 clearance is 67.5px (ends 1480.5 vs the 1548 divider).
- P4 col-3 clearance is 1.5px (box ends 1154.49 vs the 1156 table band):
  the same value as pt/nl/ru, gates-clean (occlusion 0 flags).
- The P5 vocab says `1位アーティスト` while the P5 gloss says
  `最も聴いたアーティスト` — the vocab is the short form (the Wrapped
  context: your #1 artist of the year); the gloss keeps the full form.
- Cosmetic only: the P6 gloss breaks `コールド・プログレッション`
  mid-word across two lines — normal Japanese character-level wrapping,
  not a defect. The P6 bar-chart caption renders with a tight-looking
  space before `(その日までに…` at card resolution; the space is in the
  source string and the SVG — not a defect.
- The `MUSTER　模範文 (87語)` map entry is untouched (an alternate 87-word
  label in the map, not drawn in this edition).

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (444 bytes, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-ja-1.log`, FAILURES: none); visual card check 8/8.
