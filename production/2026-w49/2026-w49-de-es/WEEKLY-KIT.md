# WEEKLY-KIT — 2026-W49 · German fan-out, Spanish reader edition

**Edition:** `2026-w49-de-es` (German target text, Spanish explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-23 18:10–18:13 UTC (lock acquired ~18:10 after ~18 min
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

Core copied whole, then rewritten by a translation map (`map-es.json`, 424 keys:
reuse 294 from W48 de-es via v5 difflib line-alignment mining, fresh-filled 132
from `fresh-es.json`, still-missing 65 no-CJK frozen/structural keys).
Trims: `trim-es.json`, 33 entries, 36 replacements (value-keyed; trim wins over
reuse/fresh). Explanations written natively in Spanish, never translated from
Simplified Chinese. German text frozen: body, stems, answers, golden sentences,
model text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-es (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　SEMANARIO ALEMÁN VOL.6　Texto alemán　Explicaciones en español`,
page line `Página {n} de {total}`, gloss prefix `Nota — `.
E-section instr positional: Q137–139 forward `Traduce al español`,
Q140 reverse `Traduce al alemán` (W48 es pattern, no trailing period on the
reverse — the reverse body carries `(→ alemán.)` with the period).
P8 keys flow W48 geometry: join `·`, size 13.25, lh 1.18,
gap 4, separator 16. P1 quiz gap 6→3 (f.ex only). Edition-line spacing 0.0
(W49 title is 71 chars; the W48 value 3.0 made the line 1968px wide and it
overflowed both page edges by 9.1px — see §7 item 12; 0.0 fits the content
area 95.9..1854.1).
P1 subtitle: `TEXTO EN ALEMÁN · EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA
LECTORES HISPANOHABLANTES`. MUSTER label `MUSTER　Texto modelo (100 palabras)`.
Pageline regex `Página \d de 8`.

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-es-6.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1322/1540, P2-ex 2514/2560, P3-main 1026/1560,
P3 col3 1550.07, P3-ex 1798/2560, P4-main 1076/1080 (4px margin),
P4 col3 1154.49, P4-ex 2533/2560, P5-main 1069/1080, P5 col3 image 1728.93,
P5-ex 2543/2560, P6-main 1060/1080, P6 col3 1169.13, P6-ex 2404/2560,
P7-A2 1274/1480, P7-B1 1342/1480, P7-B2 1367/1480, P7 col3 1536.5,
P7 image 1507.25, P8-battery 1409/1555 (identical to core), P8 image 140,
P8-keys 2561/2560 (see §8 note: 1px flow-accounting overrun, no visual impact).
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(freeze-es-2.log); the core build reproduces 8/8 too.

## §6 Gates (all green, `gates-es.json` / `gates-es.log`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-es.pdf`: 17,207,970 bytes,
  SHA-256 `9a3fcc77141bd4b072e1bdfaaf58e7ef7568696d4518fd452426d48d525d54ad`
- Web `Die-Lucerna-VOL6-de-es-web.pdf`: 2,016,712 bytes (<7MB),
  SHA-256 `f6354ae9bd057e4063bceac0aee9d1d29de77243d5b0603c7ab618734c56a0a2`
- Text layers print/web: 52,775 bytes each, byte-identical, 8,357 words each.
- Text `2026-w49-de-es.text.md`: 51,999 bytes, 1,197 lines,
  SHA-256 `502cfbe7ac30c6c4664248c306b46a0f697f7db73bbde47e096c37f726b2d0f8`,
  entries 597, exercises 150, header slug `2026-w49-de-es` correct.
- `verify.py` (verify-es-3.log): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　Texto modelo (100 palabras)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (checkcore-es-3.log): rc=0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- `tools/p8.py` (p8-es.json, p8cmp-es.json): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (occlusion-es-2.log): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
  First audit found 1 EDGE flag (edition line overflow, §7 item 12); fixed.
- `tools/freeze.py diff` (freeze-diff-es.json): added CJK characters 0;
  added Latin strings 456 (the Spanish explanations, expected);
  per page +31/−74 (p1) … +187/−1084 (p8, CJK 1495→24).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero CJK in `<text>` (0 hits); no other-language
  fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 topband middle clear
  of the date, edition line inside the page, band right text clear of the
  German title; P2 `Dritter Advent` inside its box clear of the Rechnen hline;
  P5 1903-calendar caption + credit clear of the exercises; P7 `San Nicolás.`
  clear of the Sätze divider; P8 keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-23)

All from Spanish text running longer than the Chinese it replaced (the
hand-rolled col-3 boxes' height formulas count wrapped lines, so the boxes
are correct — just taller — and push the content below them into
fixed-position sections). Fixed by shortening the Spanish (trims, §3) + one
image height + one spacing value:

1. **P1 headline +120px** (first build 1948/1828): numbers-box parentheticals
   trimmed (`(San Nicolás + 2.º Adviento, un día)`,
   `(el Dortmund lidera, 24 puntos)`,
   `(presupuesto 2027: 560,92 mil millones)`) + P1 quiz gap 6→3 → 1815/1828.
2. **P5 gloss 6 lines** (P5-main 1327/1080): trimmed to 5 lines
   (`amigo invisible (broma)`, `artista top`, dropped `(EE. UU.)`) → 1069/1080.
3. **P6 gloss 7 lines** (P6-main 1357/1080; the 7-line gloss total+gap 276.6
   vs 267.3 available made `Flow._fit` clamp y to the bottom, so the gloss
   box drew from 1080 and the apparent overflow was 277px): trimmed to
   6 lines (`deuda total`, `progresión fría`) → 1060/1080.
4. **P2 Und Sie +29px** → box4 crossed the Rechnen hline (1554):
   Und Sie Spanish → `¿Tienes calendario? ¿Qué había tras la ventanita 1?
   Escribe dos frases.` (2 lines, saves 29px). Box4 ends 1550.66,
   core-identical.
5. **P5 vocab +30.53px + Und Sie +88.53px** → image + caption pushed into
   the exercises (image ended 1821.46): `der Top-Künstler — artista más
   escuchado` → `artista top` (2 lines → 1, saves 30.53px); Und Sie Spanish
   → `¿Quién fue tu artista top en 2026? ¿Hacen amigo invisible en la
   escuela o el trabajo? Escribe dos frases en alemán.` (3 lines, saves
   29px); image height 313→280 (slice crop, saves 33px). Image ends
   1728.93 (core 1732.93; 15px clear of the 1744 exercises hline).
6. **P7 Leserbriefe +28px** → col-3 ended 1564.5 (past the 1548 divider):
   editor's-example note → `Ejemplo de la redacción, no es una carta real:
   hasta el cierre no llegó nada; véase VOL.7. Envíennos sus trabajos: los
   mejores se publicarán en VOL.7.` (5 lines → 4, saves 28px). Col-3 ends
   1536.5 (11.5px clear).
7. **P8 battery +111px** (E-section parentheticals): E bodies →
   `(→ español)` / `(→ alemán.)` → battery 1409.445, core-identical.
8. **P8 keys 2652/2560**: W48 keys-flow geometry + ~31 note trims
   (longest notes shortened, e.g. `viel → mehr (Dortmund 24 pts, Bayern 22)`,
   Q150 key → `Tarea libre — ver recuadro de escritura`, note → `(se corrige)`)
   → 2561/2560 (see §8 note).
9. **P1 band collision**: right text `DÍA DE SAN NICOLÁS ESTA SEMANA ·
   NOCHE DE DERBI` overlapped the German title by ~242px → `DÍA DE SAN
   NICOLÁS · DERBI` (starts 1412, 75px gap) → collisions 0.
10. **Topband overlap** (46px): middle `WÖCHENTLICH AUF DEUTSCH　CADA SEMANA
    EL ALEMÁN DE LOS ALEMANES` (566..1384) overlapped the date (1338..1862)
    → `WÖCHENTLICH AUF DEUTSCH　CADA SEMANA` → no overlap (verify).
11. **Boxtitle**: `JUGENDWÖRTER　Palabras jóvenes` 24→21,
    `MUSTER　Texto modelo (100 palabras)` 23→20 (both OVER at CW−22=400.5).
    Note: MUSTER at 20pt is below the 22pt detection floor, but verify.py's
    MUSTER check (label text + word counts) still passes — confirmed rc=0.
12. **Occlusion EDGE flag** (first audit, 1 flag): the P1 edition line at
    spacing 3.0 was 1968.3px wide and overflowed both page edges (ink box
    started at x=−9.1). Edition-line spacing 3.0→0.0 → line 1758.3px,
    spans 95.9..1854.1, inside the content area → occlusion 0 flags.
    (The W48 es spacing 3.0 fit because the W48 title was shorter; the W49
    title is 71 chars. Per-lang spacing must be re-measured each week.)

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P3 col-3 ends 1550.07 (Und Sie Spanish 5 lines, +58px vs core): no
  occlusion flag, no overlap — left as is.
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.
- P8-keys flow ends 2561/2560: the flow's internal end-y is 1px past the
  2560 bottom (it includes the trailing gap after the last line). The
  deepest drawn keys baseline is 2559.43 (inside the bottom), the footer
  sits at y=2624, and the P8 card shows the keys ending clear above the
  footer rule — no visual impact. Accepted; the `Flow.para` split path
  draws past the bottom silently on the last column, so this number alone
  is not an overflow signal.

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (511 chars, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-es.log`, FAILURES: none); visual card check 8/8.
