# WEEKLY-KIT — 2026-W49 · German fan-out, English reader edition

**Edition:** `2026-w49-de-en` (German target text, English explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-23 17:03–17:04 UTC (lock acquired 17:03:37 after ~14 min
polling behind other lines; run.py / render.py / webpdf.py all rc=0;
lock released correctly, owner.txt removed, lock dir kept).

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

Levels A2 69 / B1 67 / B2 14. Types: 单选 52 / 完成句子 41 / 句型转换 11 /
判断对错 8 / 完形填空 8 / 造句 8 / 词汇配对 12 / 翻译 4 / 对话补全 5 / 写作 1.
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

Core copied whole, then rewritten by a translation map (`map-en.json`, 424 keys:
reuse 294 from W48 de-en via v5 difflib line-alignment mining, fresh-filled 132
from `fresh-en.json`, still-missing 65 no-CJK frozen/structural keys).
Trims: `trim-en.json`, 43 entries, 46 replacements (value-keyed; trim wins over
reuse/fresh). Explanations written natively in English, never translated from
Simplified Chinese. German text frozen: body, stems, answers, golden sentences,
model text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-en (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　GERMAN WEEKLY VOL.6　German text　English explanations`,
page line `Page {n} of {total}`, gloss prefix `Note — `.
E-section instr positional: Q137–139 forward `Translate into English`,
Q140 reverse `Translate into German` (W48 en pattern, trailing period on the
reverse only). P8 keys flow W48 geometry: join `·`, size 13.25, lh 1.18,
gap 4, separator 16. P1 quiz gap 6→3 (f.ex only). Edition-line spacing 1.5.
P1 subtitle: `TEXT IN GERMAN · EXPLANATIONS IN ENGLISH — THE EDITION FOR
ENGLISH-SPEAKING READERS`. MUSTER label `MUSTER　Model text (100 words)`.
Pageline regex `Page \d of 8`.

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-en-7.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1322/1540, P2-ex 2463/2560, P3-main 1026/1560,
P3 col3 1579.07, P3-ex 1920/2560, P4-main 1076/1080 (4px margin),
P4 col3 1154.49, P4-ex 2533/2560, P5-main 1069/1080, P5 col3 image 1728.93,
P5-ex 2543/2560, P6-main 1060/1080, P6 col3 1169.13, P6-ex 2404/2560,
P7-A2 1274/1480, P7-B1 1342/1480, P7-B2 1367/1480, P7 col3 1536.5,
P7 image 1507.25, P8-battery 1409/1555 (identical to core), P8 image 140,
P8-keys 2497/2560.
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(freeze-en-3.log); the core build reproduces 8/8 too (freeze-en-2.log).
Rebuild changed only P2/P5/P7 SVGs vs the pre-occlusion-fix build;
P1/P3/P4/P6/P8 byte-identical (hash comparison freeze-en-1.log vs -3.log).

## §6 Gates (all green, `gates-en.json` / `gates-en.log`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-en.pdf`: 17,203,363 bytes,
  SHA-256 `18e5552e7e8d43b52e3377624519ef06585c174bebbb94af167826706ef94910`
- Web `Die-Lucerna-VOL6-de-en-web.pdf`: 2,012,131 bytes (<7MB),
  SHA-256 `dd4c511b05448f4cc97f6ac7306141232c23ee2e56e801aaf44a3acad3d94778`
- Text layers print/web: 51,656 bytes each, byte-identical, 8,283 words each.
- Text `2026-w49-de-en.text.md`: 51,003 bytes, 1,197 lines,
  SHA-256 `0c75de19d83dce195a68da6ec23b704cfe2802336302c19efcc58cf1072efda7`,
  entries 597, exercises 150, header slug `2026-w49-de-en` correct.
- `verify.py` (verify-en-3.log): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　Model text (100 words)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (checkcore-en-3.log): rc=0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- `tools/p8.py` (p8-en-3.log, p8cmp-en-3.log): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (occlusion-en-2.log): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
  Core audit 0 flags too (occlusion-core-1.log).
- `tools/freeze.py diff` (freeze-diff-en.log): added CJK characters 0;
  added Latin strings 450 (the English explanations, expected);
  per page +45/−74 (p1) … +183/−1084 (p8, CJK 1495→24).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero CJK in `<text>` (0 hits); no other-language
  fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P2 `Dritter Advent`
  line sits inside its box clear of the Rechnen hline; P5 1903-calendar
  caption + credit clear of the exercises; P7 `St Nicholas.` clear of the
  Sätze divider; P8 keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-23)

Occlusion audit first found 7 flags (occlusion-en-1.log), all real, all from
English text running longer than the Chinese it replaced in hand-rolled col-3
boxes (the boxes' height formulas count wrapped lines, so the boxes are
correct — just taller — and push the content below them into fixed-position
sections). Fixed by shortening the English (trims, §3) + one image height:

1. **P2 box3 (Und Sie) +58px** → box4 crossed the Rechnen hline (1554):
   `Dritter Advent` ink crossed the rule; `Kerzen brennen.` overlapped
   `Die Daten der Woche`. Trim: Und Sie English → `Do you have an Advent
   calendar? What was behind door 1? Write two sentences!` (4 lines → 2,
   saves 58px). Box3 ends 1197.48, box4 1550.66 — both core-identical.
   Rejected alternative: moving the Rechnen block down 29px (dy 1566→1595)
   starved the P2-ex Flow columns and cascaded into a 551px overflow
   (ended 3111/2560, run-en-6.log); reverted, dy stays 1566, P2-ex ends
   2463/2560 as verified.
2. **P5 vocab +61px + Und Sie +58px** → image + caption pushed into the
   exercises (fixed ey=1756): caption overlapped `Levels mix freely…` by
   420px, credit overlapped `B1`/`Rewrite`/`78.`. Trims: `das Wichteln —
   Secret Santa gift exchange` → `Secret Santa`; `der Top-Künstler —
   most-listened-to artist` → `top artist` (each 2 lines → 1, saves 61px);
   Und Sie English → `Who was your top artist in 2026? Do you do a Secret
   Santa at school or at work? Write two sentences in German.` (4 → 3 lines,
   saves 29px); image height 313→280 (slice crop, saves 33px). Image ends
   1728.93 (core 1732.93; 15px clear of the 1744 exercises hline).
3. **P7 Leserbriefe +28px** → NOCH EIN WORT `St Nicholas.` ink crossed the
   Sätze divider (1548); col-3 ended 1564.5. Trim: editor's-example note →
   `Editor's example, not a real letter: nothing had arrived by press time —
   see VOL.7. Send us your work; the best will appear in VOL.7.`
   (5 lines → 4, saves 28px). Col-3 ends 1536.5 (11.5px clear).
4. **P1 headline +147px** (first build): numbers-box parentheticals trimmed
   (`(St Nicholas' Day + Second Advent, one day)`,
   `(Dortmund top with 24 points)`) + P1 quiz gap 6→3 → ends 1815/1828.
5. **P4 gloss 5 lines / P5 gloss 6 lines**: trimmed (`world runner-up`,
   `Secret Santa`, `junk gift swap`) → 4 / 5 lines → P4-main 1076/1080,
   P5-main 1069/1080.
6. **P8 battery +111px** (E-section parentheticals): E bodies →
   `(→ English)` / `(→ German.)` → battery 1409.445, core-identical.
7. **P8 keys 2784/2560**: W48 keys-flow geometry + 36 note trims → 2497/2560.
8. **P1 band collision** (170px): right text → `NIKOLAUS DAY · DERBY NIGHT`
   → collisions 0.
9. **Topband overlap** (94px): middle trimmed to
   `WÖCHENTLICH AUF DEUTSCH　ONE ISSUE A WEEK` → no overlap (verify).
10. **Boxtitle**: `IN DIESER AUSGABE　In this issue` 24→22,
    `DER WERKZEUGKASTEN　Toolbox` 23→21 (both OVER at CW−22=400.5).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P3 col-3 ends 1579.07 (Und Sie English 5 lines, +87px vs core): no
  occlusion flag, no overlap — left as is.
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (423 chars, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-en.log`, FAILURES: none); visual card check 8/8.
