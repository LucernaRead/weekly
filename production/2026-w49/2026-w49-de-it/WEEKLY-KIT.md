# WEEKLY-KIT — 2026-W49 · German fan-out, Italian reader edition

**Edition:** `2026-w49-de-it` (German target text, Italian explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-23 22:13–22:15 UTC (lock acquired 22:13:38 after ~12 min
polling behind other lines; run.py / render.py / webpdf.py all rc=0;
lock released correctly, owner.txt removed, lock dir kept).
An earlier render 21:32 UTC passed every gate except the P2 LINEX occlusion
(see §7.4); the final 22:15 render is the shipped one.

**Fix round 2026-11-24 (independent proofreader F-it-1, F-it-2):** P1 masthead
line ran 9.6px past the right margin (92.2–1871.6px) and the P6 chart caption
45px past (ended 1907.0px). Masthead shortened in `content12.py:18` to
`SETTIMANALE TEDESCO　VOL.6　SAN NICOLA　2ª DOMENICA DI AVVENTO`; caption
parenthetical shortened in `content56.py:221` to
`(Finestrelle aperte a oggi.)`. Re-rendered 06:09–06:12 UTC (lock 06:09,
after the lock dir was found deleted and recreated — see `scratch-de-fix/`
REPORT.md; run.py rc=0 TOTAL 150; render.py rc=0; webpdf.py rc=0). The shared
caption-builder fix (F-0: unkerned run placement + 1.5px ink gap, `svglib.py`)
was applied at the same time. New hashes in §6; all gates re-run green
(`gates-it.log` in `scratch-de-fix/`, FAILURES: none). Masthead now
170.8–1779.6px, caption ends 1807.3px, both verified in the rendered PDF.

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

Core copied whole, then rewritten by a translation map (`map-it.json`, 424 keys:
reuse 294 from W48 de-it via v5 difflib line-alignment mining, fresh-filled 132
from `fresh-it.json`, still-missing 65 no-CJK frozen/structural keys).
Trims: `trim-it.json`, 10 entries, 13 replacements (value-keyed; trim wins over
reuse/fresh). Explanations written natively in Italian, never translated from
Simplified Chinese. German text frozen: body, stems, answers, golden sentences,
model text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-it (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　SETTIMANALE TEDESCO VOL.6　Testo tedesco　Spiegazioni in italiano`,
page line `Pagina {n} di {total}`, gloss prefix `Nota — `.
E-section instr positional: Q137–139 forward `Traduci in italiano`,
Q140 reverse `Traduci in tedesco` (W48 it pattern). P8 keys flow W48 geometry:
join `·`, size 13.25, lh 1.18, gap 4, separator 16. P1 quiz gap 6→3 (f.ex only).
Edition-line spacing 2.0. P1 subtitle: `TESTO IN TEDESCO · SPIEGAZIONI IN
ITALIANO — L'EDIZIONE PER I LETTORI ITALOFONI`. MUSTER label
`MUSTER　Testo modello (100 parole)`. Topband middle:
`WÖCHENTLICH AUF DEUTSCH　OGNI SETTIMANA` (trimmed, §7.1).

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7.2). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-it-6.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1322/1540, P2 col3 box4 1550.66 (rule 1554),
P2-ex 2463/2560, P3-main 1055/1560, P3 col3 1550.07, P3-ex 1798/2560,
P4-main 1076/1080 (4px margin), P4 col3 1154.49, P4-ex 2533/2560,
P5-main 1069/1080, P5 col3 image 1728.93, P5-ex 2543/2560,
P6-main 1060/1080, P6 col3 1169.13, P6-ex 2523/2560,
P7-A2 1274/1480, P7-B1 1342/1480, P7-B2 1367/1480, P7 col3 1538.0,
P8-battery 1520/1555, P8 image 1635.8, P8-keys 2561/2560 (see §8).
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(re-run by the fix builder in gates-it.log, `scratch-de-fix/`); the core build reproduces 8/8 too.

## §6 Gates (all green, `gates-it.log` in `scratch-de-fix/`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-it.pdf`: 17,203,104 bytes,
  SHA-256 `e661ff5e26f446dc89a32ce3d5f0d6cf1d4a1e93d560052a33d81e5681e8f164`
  (was 17,202,927 B `880de169a570…` before the 2026-11-24 F-it-1/F-it-2 fix re-render)
- Web `Die-Lucerna-VOL6-de-it-web.pdf`: 2,011,862 bytes (<7MB),
  SHA-256 `4f19dc991b1c16ef916133a10b673380584ab89e2cf8cd6b6ec06d40b4a15272`
  (was 2,011,697 B `08a9ea6444ef…`)
- Text layers print/web: 52,598 bytes each, byte-identical, 8,291 words each.
- Text `2026-w49-de-it.text.md`: 51,679 bytes, 1,197 lines,
  SHA-256 `0a9f197569d9dce100d63c047da549733aaecf6b018fd232d21b32ed2489d1b8`,
  entries 597, exercises 150, header slug `2026-w49-de-it` correct.
  (was 51,695 B `b3957dba62e1…`; re-exported by gates — masthead line and
  caption carry the shortened strings.)
- Fix verification (`verify_fix.py it`, RC=0): P1 masthead 170.8–1779.6px
  (was 92.2–1871.6px); P6 caption line 88.0–1807.3px (was 1907.0px);
  `(` visible; P6 chart heading 88.0–1159.9px (limit 1351.5); P7 col3 flow
  ends 1538.0 (unchanged; max span bottom 1529.7px); P8 keys 2562.9px, 33px
  clear of the 2596 footer rule; web PDF <7MB; text layers byte-identical.
- `verify.py` (in gates-it.log, `scratch-de-fix/`): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　Testo modello (100 parole)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (in gates-it.log, `scratch-de-fix/`): rc=0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- `tools/p8.py` (in gates-it.log, `scratch-de-fix/`): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (in gates-it.log, `scratch-de-fix/`): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/freeze.py diff` (in gates-it.log, `scratch-de-fix/`): added CJK characters 0;
  added Latin strings 455 (the Italian explanations, expected).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero CJK in `<text>` (0 hits); no other-language
  fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 teaser band:
  German headline ends 1337.5, Italian `SAN NICOLA · NOTTE DEL DERBY`
  starts 1353.2 (15.7px clear, §7.5); P2 `Dritter Advent` line sits inside
  its box clear of the Rechnen hline; P5 1903-calendar caption + credit
  clear of the exercises; P7 col3 ends 1538.0, 10px clear of the 1548
  Sätze divider; P8 keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-23)

All from Italian text running longer than the Chinese it replaced.
Round history: run-it-1: P1-headline +120, P5-main +247; run-it-2: P1 +15,
P5 still +247 (gloss trim had hit the col-3 vocab box, not the main-flow
gloss — the main-flow gloss wraps to 6 lines = a 247px box that does not fit
at y=852, so `_fit` clamps it to the 1080 bottom and it draws past it);
run-it-3: zero overflow; render 21:32 → gates failed on P2 LINEX only;
run-it-4: no-op (merge never ran — `/tmp/mapbak` had been wiped by an
environment restart, `cp` failed and the `&&` chain skipped merge; see §8);
run-it-5: P2 fixed; render 21:56 → gates failed on P1 TEXTX only;
run-it-6: teaser fixed; render 22:15 → gates RC=0.

1. **P1 headline +120px**: numbers-box parentheticals trimmed
   (`(San Nicola + 2º Avvento, un giorno)`, `(Dortmund primo con 24 punti)`,
   `(bilancio 2027: 560,92 mld)`) + P1 quiz gap 6→3 → ends 1815/1828.
2. **P5-main +247px**: main-flow gloss was 6 lines (247px box, clamped past
   the 1080 bottom). Trim: `das Wrapped = riepilogo · das Wichteln =
   scambio regali · das Schrottwichteln = scambio scherzoso ·
   der Top-Künstler = artista top · das Thanksgiving = Ringraziamento.`
   (6 lines → 5, box 247→217px, fits at y=852) → P5-main 1069/1080.
   Col-3 same round: vocab items → 1 line each (`das Wrapped — riepilogo`,
   `der Top-Künstler — artista top`); Und Sie gloss →
   `Chi è il tuo artista top del 2026? Fate uno scambio di regali a scuola
   o in ufficio? Scrivi due frasi in tedesco.`; image height 313→280.
   Vocab ends 979.36, Und Sie 1325.48, image 1728.93 (core 1732.93).
3. **P7 Leserbriefe +46px** → col-3 ended 1594.0, past the 1548 Sätze
   divider. Trim: editor's-example note →
   `Esempio della redazione, non una vera lettera: alla chiusura non era
   arrivato nulla — vedi VOL.7. Inviate i vostri lavori!`
   (5 lines → 3, saves 56px). Col-3 ends 1538.0 (10px clear).
4. **P2 box4 LINEX** (gates-it.log): Und Sie gloss 3 lines made box3 end
   1226.48, box4 end 1579.66 — its last line `Kerzen brennen.` was struck
   by the Rechnen rule at 1554. Same defect class as en/es/fr round 1.
   Trim: P2 Und Sie gloss → `Hai un calendario? Che c'era dietro la
   finestrella 1? Scrivi due frasi!` (3 lines → 2, saves 29px).
   Box3 ends 1197.48, box4 1550.66 — core-identical.
5. **P1 teaser TEXTX** (gates-it-2.log): Italian teaser
   `SAN NICOLA QUESTA SETTIMANA · NOTTE DEL DERBY` (44 chars, 792.6px
   wide, right-anchored) started at 1039.4 and overlapped the German
   headline (ends 1337.5) by ~298px. en/es/fr use short teasers
   (`NIKOLAUS DAY · DERBY NIGHT`, `DÍA DE SAN NICOLÁS · DERBI`,
   `SAINT-NICOLAS · DERBY`). Trim → `SAN NICOLA · NOTTE DEL DERBY`
   (478.8px, starts 1353.2, 15.7px clear). Collisions 1 → 0 with it.
6. **Boxtitle**: `IN DIESER AUSGABE　Sommario` 24→22,
   `JUGENDWÖRTER　Parole dei giovani` 24→21,
   `DER WERKZEUGKASTEN　Attrezzi` 23→21,
   `MUSTER　Testo modello (100 parole)` 23→21.
7. **P1 masthead + P6 caption overruns (F-it-1, F-it-2, independent
   proofreader, 2026-11-24)**: masthead line ended 1871.6px, 9.6px past the
   1862px right margin; P6 caption ended 1907.0px, 45px past — the Italian
   parenthetical was the longest of the Latin editions. Masthead shortened
   in `content12.py:18` to
   `SETTIMANALE TEDESCO　VOL.6　SAN NICOLA　2ª DOMENICA DI AVVENTO`;
   caption shortened in `content56.py:221` to
   `(Finestrelle aperte a oggi.)`. Re-rendered 2026-11-24; the shared
   caption-builder fix (F-0, `svglib.py`) was applied at the same time.
   Masthead now 170.8–1779.6px, caption ends 1807.3px, all gates re-run
   green (`gates-it.log`, `scratch-de-fix/`).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P8-keys flow ends 2561/2560: the same 1px flow-accounting overrun as
  de-en / de-es / de-fr, no visual impact (keys end above the footer rule).
- P3 col-3 ends 1550.07 (as es, accepted — no flag, no overlap).
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.
- P1 teaser gap is 15.7px (headline end 1337.5, Italian start 1353.2):
  tight but gates-clean (occlusion 0 flags, collisions 0).
- Environment restart ~21:20 UTC killed the first render attempt mid
  lock-poll (SIGTERM) and wiped `/tmp` (map backup lost); map backups now
  live in `scratch-de-fanout/.mapbak/`, not `/tmp`. A failed merge
  (merge-it-3.log was never written) produced one no-op rebuild round
  (run-it-4) before the cause was spotted — the `&&` chain had skipped
  merge after the `cp` failure. Always verify merge RC=0 *and* the log
  file exists before re-applying.

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (500 bytes, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-it-3.log`, FAILURES: none); visual card check 8/8.
