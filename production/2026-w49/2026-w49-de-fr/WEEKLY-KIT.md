# WEEKLY-KIT — 2026-W49 · German fan-out, French reader edition

**Edition:** `2026-w49-de-fr` (German target text, French explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Built in two halves by two builders: the first builder applied the map and ran
four build rounds (run-fr-1..4, 2026-11-23 18:20–19:12 UTC; a first render at
19:06 passed all gates) and was killed by the 19:15 UTC environment restart
while re-running the pipeline after the fourth apply; the resume builder
re-rendered from the final content (run.py re-run, SVGs byte-identical after
re-run per verify.py) and re-ran all gates green. Rendered 2026-11-23
20:43–20:45 UTC (lock acquired 20:43:27 after ~21 min polling behind other
lines; run.py / render.py / webpdf.py all rc=0; lock released correctly,
owner.txt removed, lock dir kept).

**Fix round 2026-11-24 (independent proofreader F-fr-1):** P6 chart caption
ran 32px past the right margin (ended 1894.4px); the French parenthetical was
shortened in `content56.py:221` to `(Petites portes ouvertes à ce jour.)`
and the edition re-rendered 05:29–05:40 UTC (lock 05:29:42; run.py rc=0 TOTAL
150; render.py rc=0; webpdf.py rc=0). The shared caption-builder fix (F-0:
PIL kerned measurement vs CairoSVG unkerned rendering, see `scratch-de-fix/`
REPORT.md) was applied to this edition's `svglib.py` at the same time. New
hashes in §6; all gates re-run green (`gates-fr.log` in `scratch-de-fix/`,
FAILURES: none). Caption now ends 1847.2px, verified in the rendered PDF.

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

Core copied whole, then rewritten by a translation map (`map-fr.json`, 424 keys:
reuse 294 from W48 de-fr via v5 difflib line-alignment mining, fresh-filled 128
from `fresh-fr.json`, still-missing 65 no-CJK frozen/structural keys — same
counts as en/es; the W48 de-fr map was mined the same way).
Trims: `trim-fr.json`, 39 entries (value-keyed; trim wins over reuse/fresh).
Explanations written natively in French, never translated from Simplified
Chinese. German text frozen: body, stems, answers, golden sentences, model
text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-fr (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　HEBDO ALLEMAND VOL.6　Texte allemand　Explications en français`,
page line `Page {n} sur {total}`, gloss prefix `Note — `.
E-section instr positional: Q137–139 forward `Traduisez en français`,
Q140 reverse `Traduisez en allemand` (W48 fr pattern; the reverse body
carries `(→ allemand.)` with the period). P8 keys flow W48 geometry: join
`·`, size 13.25, lh 1.18, gap 4, separator 16. P1 quiz gap 6→3 (f.ex only).
Edition-line spacing 0.5.
P1 subtitle: `TEXTE EN ALLEMAND · EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR
LES LECTEURS FRANCOPHONES`. MUSTER label `MUSTER　Texte modèle (100 mots)`.
Pageline regex `Page \d sur 8`.

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-fr-4.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1322/1540, P2-ex 2463/2560, P3-main 1055/1560,
P3 image ends 1567.20, P3 col3 1550.07, P3-ex 1798/2560, P4-main 1076/1080
(4px margin), P4 col3 1154.49, P4-ex 2533/2560, P5-main 1069/1080,
P5 col3 image 1728.93, P5-ex 2543/2560, P6-main 1060/1080, P6 col3 1169.13,
P6-ex 2523/2560, P7-A2 1274/1480, P7-B1 1342/1480, P7-B2 1367/1480,
P7 col3 1538.0 (10px clear of the 1548 Sätze divider — the ja-line P7-footer
defect class was checked explicitly for fr: col3 ends 1538.0, no occlusion
flag, card visually confirmed), P7 image 1507.25,
P8-battery 1409/1555 (identical to core), P8 image 140,
P8-keys 2561/2560 (see §8 note: 1px flow-accounting overrun, no visual impact).
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(re-run by the fix builder in gates-fr.log, `scratch-de-fix/`).

## §6 Gates (all green, `gates-fr.json` / `gates-fr.log` in `scratch-de-fix/`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-fr.pdf`: 17,207,000 bytes,
  SHA-256 `1d3fc6000d28440753eaf6b5add4439df8c744ebf87cd492aacbe09d5a4eafca`
  (was 17,206,994 B `bf92e07bc9ed…` before the 2026-11-24 F-fr-1 fix re-render)
- Web `Die-Lucerna-VOL6-de-fr-web.pdf`: 2,015,800 bytes (<7MB),
  SHA-256 `99df65dc128121319c7523fd0f7d482c4d8103d17a772bd469636f1f5e8f0871`
  (was 2,015,784 B `9436450842ed…`)
- Text layers print/web: 52,988 bytes each, byte-identical, 8,363 words each.
- Text `2026-w49-de-fr.text.md`: 52,084 bytes, 1,197 lines,
  SHA-256 `08022e9012006bb7040d0275386cc05cb6a41f8d5f2cc5f336bc7a1e76dbd7cd`,
  entries 597, exercises 150, header slug `2026-w49-de-fr` correct.
  (was 52,092 B `3ac6daca53db…`; re-exported by gates — caption line 801
  carries the shortened parenthetical.)
- Fix verification (`verify_fix.py fr`, RC=0): P1 masthead 130.0–1822.3px;
  P6 caption line 88.0–1847.2px (was 1894.4px); `(` visible; P6 chart heading
  88.0–1306.9px (limit 1351.5); P7 col3 ends 1529.7px (18.3px clear of the 1548
  divider); P8 keys 2562.9px, 33px clear of the 2596 footer rule; web PDF
  <7MB; text layers byte-identical.
- `verify.py` (gates-fr.log, `scratch-de-fix/`): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　Texte modèle (100 mots)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (checkcore-fr-2.log): rc=0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- `tools/p8.py` (p8-fr.json, p8cmp-fr.json): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (occlusion-fr-2.log): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/freeze.py diff` (freeze-diff-fr.json): added CJK characters 0;
  added Latin strings 459 (the French explanations, expected).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero CJK in `<text>` (0 hits); no other-language
  fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 word-of-week gloss
  clear of the 1844 divider; P2 `Dritter Advent` inside its box clear of the
  Rechnen hline; P3 Chanukkia image + caption clear of the exercises divider;
  P4 11-row fixture table complete incl. Handball-EM GER–SRB, note clear of
  the ÜBUNGEN divider; P5 1903-calendar caption + credit clear of the
  exercises; P6 debate box clear of the wide box, chart bars 120/240/480;
  P7 col3 clear of the Sätze divider, `Saint Nicolas.` clear; P8 keys end
  above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-23)

All from French text running longer than the Chinese it replaced (the
hand-rolled col-3 boxes' height formulas count wrapped lines, so the boxes
are correct — just taller — and push the content below them into
fixed-position sections). Fixed by shortening the French (trims, §3) + one
image height + boxtitle sizes:

1. **P1-headline** (run-fr-1 overflow, col 2 y=1769 need 102): numbers-box
   parentheticals trimmed (`(Saint-Nicolas, un jour)`,
   `(Dortmund mène, 24 points)`, `(budget 2027 : 560,92 milliards
   d'euros)`) + P1 quiz gap 6→3 → 1815/1828.
2. **P2-ex overflow** (run-fr-1, col 3 y=2083 need 527): Und Sie French →
   `As-tu un calendrier ? Qu'y avait-il derrière la porte 1 ? Écris deux
   phrases.` (2 lines) + instruction trims → P2-ex ends 2463/2560.
3. **P4-main overflow** (run-fr-1 and run-fr-2, col 2 y=888 need 217):
   P4 gloss trimmed to 4 lines (`vice-championne`, `capitaine`) →
   P4-main 1076/1080.
4. **P5-main overflow** (run-fr-1, col 2 y=852 need 247): P5 gloss trimmed
   to 5 lines (`artiste top`, dropped the Thanksgiving gloss tail) +
   vocab trims + image height 313→280 (slice crop) → P5-main 1069/1080,
   image ends 1728.93 (15px clear of the 1744 exercises hline).
5. **P8-battery HEAD TOO WIDE** (run-fr-1): `F　WÖRTER PAAREN　Associations`
   → `F　WÖRTER PAAREN　Associer` + E bodies →
   `(→ français)` / `(→ allemand.)` → battery 1409.445, core-identical.
6. **P8 keys**: W48 keys-flow geometry + note trims (longest notes
   shortened, e.g. Q150 key → `Exercice libre — voir encadré`) →
   2561/2560 (see §8 note).
7. **P7 Leserbriefe**: editor's-example note →
   `Exemple de la rédaction, pas une vraie lettre : rien n'était arrivé ;
   voir VOL.7. Envoyez vos travaux !` (5 lines → 4) → col3 ends 1538.0.
8. **Boxtitle** (4 patches, boxtitle-fr-4.log): `IN DIESER AUSGABE　Sommaire`
   24→22, `JUGENDWÖRTER　Mots des jeunes` 24→22, `DER WERKZEUGKASTEN　Outils`
   23→22, `MUSTER　Texte modèle (100 mots)` 23→22 (all OVER at CW−22=400.5).
9. **P1 band / topband**: right text and middle band trimmed (same class as
   en/es) → collisions 0, no overlap (verify).
10. **P6 caption overrun (F-fr-1, independent proofreader, 2026-11-24)**:
    caption ended 1894.4px, 32px past the 1862px right margin — the French
    parenthetical was the longest of the Latin editions. Shortened in
    `content56.py:221` to `(Petites portes ouvertes à ce jour.)` and
    re-rendered; the shared caption-builder fix (F-0: unkerned run placement
    + 1.5px ink gap, `svglib.py`) was applied at the same time. Caption now
    ends 1847.2px, `(` visible, all gates re-run green (`gates-fr.log`,
    `scratch-de-fix/`).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P3 col-3 ends 1550.07 (Und Sie French 5 lines, +58px vs core): no
  occlusion flag, no overlap — left as is.
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.
- P8-keys flow ends 2561/2560: the flow's internal end-y is 1px past the
  2560 bottom (it includes the trailing gap after the last line). The
  deepest drawn keys baseline is inside the bottom, the footer sits at
  y=2624, and the P8 card shows the keys ending clear above the footer
  rule — no visual impact. Same 1px accounting overrun as de-es; accepted.

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (522 bytes, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-fr-rerun.log`, FAILURES: none); visual card check 8/8.
