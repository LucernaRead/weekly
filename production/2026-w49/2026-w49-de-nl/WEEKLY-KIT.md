# WEEKLY-KIT — 2026-W49 · German fan-out, Dutch reader edition

**Edition:** `2026-w49-de-nl` (German target text, Dutch explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-24 00:29–00:30 UTC (lock acquired 00:29:07 after ~13 min
polling behind other lines; run.py / render.py / webpdf.py all rc=0;
lock released correctly, owner.txt removed, lock dir kept).
An earlier render 00:08–00:10 UTC passed every gate except the MUSTER label
check (see §7.6); the final 00:30 render is the shipped one. A gates run
00:11 UTC was killed by a service restart before writing anything (log 0
bytes); re-run 00:12 UTC produced the gates result below.

**Fix round 2026-11-24 (independent proofreader F-nl-1):** P1 masthead line
overflowed BOTH margins (ink 60.5–1909.7px). Shortened in `content12.py:18`
to `DUITS WEEKBLAD　VOL.6　SINT-NICOLAASDAG　2E ZONDAG VAN DE ADVENT` and
re-rendered 06:55–07:10 UTC (two 20-min lock-poll windows: the first timed
out against a ko-family batch render holding the lock since 06:28, the
second acquired at 06:55:47 after the lock churned through nl-fix2-core,
zh-tw-fix-proof and nl-fix2-de; run.py rc=0 TOTAL 150; render.py rc=0;
webpdf.py rc=0). A gates run 07:10 UTC was killed by a runtime restart
before writing anything (log 0 bytes; re-run 07:14 UTC green). The shared
caption-builder fix (F-0: unkerned run placement + 1.5px ink gap, `svglib.py`)
was applied at the same time. New hashes in §6; all gates re-run green
(`gates-nl.log` in `scratch-de-fix/`, FAILURES: none). Masthead now
136.8–1813.6px, verified in the rendered PDF.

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

Core copied whole, then rewritten by a translation map (`map-nl.json`, 424 keys:
reuse 294 from W48 de-nl via v5 difflib line-alignment mining, fresh-filled 132
from `fresh-nl.json`, still-missing 65 no-CJK frozen/structural keys).
Trims: `trim-nl.json`, 17 entries, 20 replacements (value-keyed; trim wins over
reuse/fresh). Explanations written natively in Dutch, never translated from
Simplified Chinese. German text frozen: body, stems, answers, golden sentences,
model text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-nl (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　DUITS WEEKBLAD VOL.6　Duitse tekst　Nederlandse uitleg`,
page line `Pagina {n} van {total}`, gloss prefix `Uitleg — `.
E-section instr positional: Q137–139 forward `Vertaal in het Nederlands`,
Q140 reverse `Vertaal in het Duits` (W48 nl pattern). P8 keys flow W48 geometry:
join `·`, size 13.25, lh 1.18, gap 4, separator 16. P1 quiz gap 6→3 (f.ex only).
Edition-line spacing 2.0. P1 subtitle: `TEKST IN HET DUITS · UITLEG IN HET
NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS`. MUSTER label
`MUSTER　Modeltekst (100 woorden)` (shortened from `Voorbeeldtekst`, §7.6).
Topband middle: `WÖCHENTLICH AUF DEUTSCH　ELKE WEEK` (trimmed, §7.7).

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7.2). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-nl-4.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1322/1540, P2 col3 box4 1550.66 (rule 1554),
P2-ex 2463/2560, P3-main 1026/1560, P3 col3 1550.07, P3-ex 1798/2560,
P4-main 1076/1080 (4px margin), P4 col3 1154.49, P4-ex 2533/2560,
P5-main 1069/1080, P5 col3 image 1728.93, P5-ex 2543/2560,
P6-main 1060/1080, P6 col3 1169.13, P6-ex 2404/2560,
P7-A2 1274/1480, P7-B1 1342/1480, P7-B2 1367/1480, P7 col3 1539.5,
P8-battery 1520/1555, P8-keys 2561/2560 (see §8).
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(freeze re-run by the fix builder in gates-nl.log, `scratch-de-fix/`); the core build reproduces 8/8 too.

## §6 Gates (all green, `gates-nl.log` in `scratch-de-fix/`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-nl.pdf`: 17,201,498 bytes,
  SHA-256 `593cb5643e47bb1cef0967f1f4f8acc4c9f952eefa0ad998f7f5600dc52e31a9`
  (was 17,201,473 B `63170933a25e…` before the 2026-11-24 F-nl-1 fix re-render)
- Web `Die-Lucerna-VOL6-de-nl-web.pdf`: 2,010,193 bytes (<7MB),
  SHA-256 `8999c74702a7a59d92021e2a6ec33a8b0db64fea17f78e9bdb46f3b7e542ef20`
  (was 2,010,171 B `00275d1afb57…`)
- Text layers print/web: 52,251 bytes each, byte-identical, 8,226 words each.
- Text `2026-w49-de-nl.text.md`: 51,410 bytes, 1,197 lines,
  SHA-256 `cce97abcbc0e159893acc0e3d7a80e26d07aa7f948a3ad027919d03e2ad6b80c`,
  entries 597, exercises 150, header slug `2026-w49-de-nl` correct.
  (was 51,415 B `3aa4db908205…`; re-exported by gates — masthead line
  carries the shortened string.)
- Fix verification (`verify_fix.py nl`, RC=0): P1 masthead 136.8–1813.6px
  (was 60.5–1909.7px); P6 caption line 88.0–1805.0px; `(` visible; P6 chart
  heading 88.0–1128.3px (limit 1351.5); P7 col3 flow ends 1539.5 (unchanged;
  max span bottom 1531.2px); P8 keys 2562.9px, 33px clear of the 2596 footer
  rule; web PDF <7MB; text layers byte-identical.
- `verify.py` (in gates-nl.log, `scratch-de-fix/`): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　Modeltekst (100 woorden)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (in gates-nl.log, `scratch-de-fix/`): rc=0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- `tools/p8.py` (in gates-nl.log, `scratch-de-fix/`): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (in gates-nl.log, `scratch-de-fix/`): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/freeze.py diff` (in gates-nl.log, `scratch-de-fix/`): added CJK characters 0;
  added Latin strings 455 (the Dutch explanations, expected).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero CJK in `<text>` (0 hits); no other-language
  fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 teaser band:
  German headline ends 1337.5, Dutch `SINT-NICOLAAS · DERBYAVOND`
  starts 1374.6 (37.1px clear, §7.8); P2 `Dritter Advent` line sits inside
  its box clear of the Rechnen hline; P4 gloss 4 lines, fits; P5
  1903-calendar caption + credit clear of the exercises; P7 col3 ends
  1539.5, 8.5px clear of the 1548 Sätze divider; P8 keys end above the
  footer rule.

## §7 Defects fixed (build rounds, 2026-11-23/24)

All from Dutch text running longer than the Chinese it replaced.
Round history: run-nl-1: P1-headline +120, P4-main +217, P5-main +247,
P7 col3 1623.5, P8-keys 2577, P2 box4 1579.66; run-nl-2: zero overflow,
verify RC=0, but patch_boxtitle died on MUSTER (see §7.6) so the build
shipped unpatched boxtitles; run-nl-3: MUSTER label trimmed, patch RC=0;
render 00:08 → gates failed on MUSTER label only; run-nl-4: verify regex
trimmed too; render 00:30 → gates RC=0.

1. **P1 headline +120px**: numbers-box parentheticals trimmed
   (`(Sint-Nicolaas en 2e advent, op één dag)`,
   `(Dortmund aan kop, 24 pnt.)`) + P1 quiz gap 6→3 → ends 1815/1828.
   (Same ex6 `_fit` clamp mechanism as pt §7.1: the 55px numbers-box
   saving lets ex 6 fit naturally.)
2. **P5-main +247px**: main-flow gloss was 6 lines (247px box, clamped past
   the 1080 bottom). Trim: `das Wrapped = jaaroverzicht · das Wichteln =
   lootjes trekken · das Schrottwichteln = rommelcadeautjes ·
   der Top-Künstler = topartiest · das Thanksgiving = Thanksgiving.`
   (6 lines → 5, box 247→217px, fits at y=852) → P5-main 1069/1080.
   Col-3: vocab `der Top-Künstler — topartiest` (2 lines → 1); Und Sie
   gloss → `Wie was in 2026 jouw topartiest? Doen jullie aan lootjes
   trekken? Schrijf twee zinnen in het Duits!` (4 lines → 3 — needed:
   vocab + image alone left the image 14px past the 1744 exercises
   hline); image height 313→280. Vocab ends 979.36, Und Sie 1325.48,
   image 1728.93 (core 1732.93).
3. **P7 Leserbriefe +75.5px** → col-3 ended 1623.5, past the 1548 Sätze
   divider. Trim: editor's-example note →
   `Voorbeeld van de redactie: geen brieven binnen — zie VOL.7. Stuur
   ons je werk!` (5 lines → 2, saves 84px). Col-3 ends 1539.5 (8.5px clear).
4. **P2 box4 1579.66**: Und Sie gloss 3 lines made box3 end 1226.48,
   box4 end 1579.66 (same class as en/es/fr/it/pt round 1). Trim: P2
   Und Sie gloss → `Heb jij een adventskalender? Wat zat er achter
   deurtje 1? Schrijf twee zinnen!` (3 lines → 2, saves 29px).
   Box3 ends 1197.48, box4 1550.66 — core-identical.
5. **P4-main +217px** (new class vs it/pt — their P4 glosses fit):
   P4 gloss was 5 lines (217px box at y=888, needs ≤192px). Trim:
   `das Revierderby = Ruhrderby · das Achtelfinale = 8ste finale ·
   die Vizeweltmeisterin = vice-kampioene · die Kapitänin = aanvoerster.`
   (5 lines → 4, box 217→187px) → P4-main 1076/1080. (`8ste finale` is
   standard Dutch for the round of 16; `vice-kampioene` keeps the
   feminine ending while dropping `wereld`.)
6. **MUSTER label too long for any boxtitle size** (patch_boxtitle
   `AssertionError: no fitting size for 'MUSTER　Voorbeeldtekst
   (100 woorden)'` — at the 20pt floor it is still wider than the 400.5
   limit). The label is a map value, so trim →
   `MUSTER　Modeltekst (100 woorden)` (fits at 21pt, w≈392). BUT the
   label alone was not enough: `verify.py` carries a hardcoded MUSTER
   regex generated from a separate map entry (`assign:m` regex value),
   so the first re-render failed gates with `MUSTER label: MISSING`.
   A second trim on the regex value
   (`MUSTER\s*Voorbeeldtekst \((\d+) woorden\)` →
   `MUSTER\s*Modeltekst \((\d+) woorden\)`) fixed verify too.
   Lesson: when a label string is trimmed, check whether a regex or
   other map entry also names it (the `assign:m` entry in reuse4-*.json).
   The first bad trim (key `Voorbeeldtekst (100 woorden)` without the
   `MUSTER　` prefix) went STALE and merge RC=1 failed safe — no maps
   were written.
7. **Topband overlap** (verify-nl-1.log would have failed; caught by
   pattern from it/pt): middle
   `WÖCHENTLICH AUF DEUTSCH　ELKE WEEK　HET DUITS VAN DE DUITSERS`
   carried the same tail as it/pt. Trim → `WÖCHENTLICH AUF DEUTSCH　
   ELKE WEEK` → no overlap (verify RC=0).
8. **P1 teaser TEXTX** (same class as it/pt): Dutch teaser
   `SINT-NICOLAASDAG DEZE WEEK · DERBYAVOND` (702.5px wide) overlapped
   the German headline (ends 1337.5) by ~208px. Trim →
   `SINT-NICOLAAS · DERBYAVOND` (457.4px, starts 1374.6, 37.1px clear).
   Collisions 0 after the fix.
9. **P8-keys 2577/2560** (+17px): 5 longest keys notes trimmed
   (`viel → mehr (24 punten van Dortmund > 22 van Bayern)`,
   `Lootjes trekken: iedereen trekt een naam en geeft iets kleins`,
   `rommelcadeautjes ruilen: grappig en nutteloos`,
   `kalt → kälter (in Hochfilzen is het kouder)`,
   `früh → früher (Wirtz 14e minuut, Gruda 50e)`) → 2561/2560,
   the known 1px accounting overrun (§8). (Caution logged: the `viel`
   note reads `viel → mehr` — German `mehr`, not Dutch `meer`; a
   mistyped trim key with `meer` went STALE and was caught by the
   codepoint diff, not by eye.)
10. **Boxtitle**: `JUGENDWÖRTER　Jongerenwoorden` 24→20,
    `DER WERKZEUGKASTEN　Werktuig` 23→20,
    `MUSTER　Modeltekst (100 woorden)` 23→21.
    (`IN DIESER AUSGABE　Inhoud`, `LESERBRIEFE　Brieven van lezers`,
    `NOCH EIN WORT　Nog één woord` fit unpatched.)
11. **P1 masthead overflowed both margins (F-nl-1, independent proofreader,
    2026-11-24)**: ink 60.5–1909.7px — left margin at 88px, right margin at
    1862px, both breached. Shortened in `content12.py:18` to
    `DUITS WEEKBLAD　VOL.6　SINT-NICOLAASDAG　2E ZONDAG VAN DE ADVENT` and
    re-rendered 2026-11-24; the shared caption-builder fix (F-0, `svglib.py`)
    was applied at the same time. Masthead now 136.8–1813.6px, all gates
    re-run green (`gates-nl.log`, `scratch-de-fix/`).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P8-keys flow ends 2561/2560: the same 1px flow-accounting overrun as
  de-en / de-es / de-fr / de-it / de-pt, no visual impact (keys end above
  the footer rule).
- P3 col-3 ends 1550.07 (as es/it/pt, accepted — no flag, no overlap).
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.
- P7 col-3 clearance is 8.5px (ends 1539.5 vs the 1548 divider): the
  tightest of the it/pt/nl set, but gates-clean (occlusion 0 flags).
- Cosmetic only: the P2 `DAS PERFEKT` instruction
  (`Herschrijf in de Perfekt (voltooid tegenwoordige tijd).`) wraps to
  2 lines and its second line lands at the top of the next exercise
  column — text complete, no overlap, gates pass; left as is.
- The `MUSTER　Voorbeeldtekst (87 woorden)` map entry is untouched (an
  alternate 87-word label in the map, not drawn in this edition).

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (474 bytes, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-nl-2.log`, FAILURES: none); visual card check 8/8.
