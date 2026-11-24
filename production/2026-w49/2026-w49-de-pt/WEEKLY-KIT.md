# WEEKLY-KIT — 2026-W49 · German fan-out, Portuguese reader edition

**Edition:** `2026-w49-de-pt` (German target text, Portuguese explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-23 23:10–23:14 UTC (lock acquired 23:10:15 after ~12 min
polling behind other lines; run.py / render.py / webpdf.py all rc=0;
lock released correctly, owner.txt removed, lock dir kept).
An earlier render 22:56 UTC passed every gate except the P1 teaser TEXTX
(see §7.7); the final 23:14 render is the shipped one.

**Fix round 2026-11-24 (independent proofreader F-pt-1):** P1 masthead line
overflowed BOTH margins (ink 22.9–1937.1px, 12.9px from the trim) — the
longest masthead line of all 11 editions. Shortened in `content12.py:18` to
`SEMANAL ALEMÃO　VOL.6　SÃO NICOLAU　2.º DOMINGO DO ADVENTO` and
re-rendered 06:19–06:24 UTC (lock 06:19:58; run.py rc=0 TOTAL 150; render.py
rc=0; webpdf.py rc=0). The shared caption-builder fix (F-0: unkerned run
placement + 1.5px ink gap, `svglib.py`) was applied at the same time. New
hashes in §6; all gates re-run green (`gates-pt.log` in `scratch-de-fix/`,
FAILURES: none). Masthead now 184.2–1766.1px, verified in the rendered PDF.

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

Core copied whole, then rewritten by a translation map (`map-pt.json`, 424 keys:
reuse 294 from W48 de-pt via v5 difflib line-alignment mining, fresh-filled 132
from `fresh-pt.json`, still-missing 65 no-CJK frozen/structural keys).
Trims: `trim-pt.json`, 16 entries, 19 replacements (value-keyed; trim wins over
reuse/fresh). Explanations written natively in Portuguese, never translated from
Simplified Chinese. German text frozen: body, stems, answers, golden sentences,
model text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-pt (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　SEMANAL ALEMÃO VOL.6　Texto alemão　Explicações em português`,
page line `Página {n} de {total}`, gloss prefix `Nota — `.
E-section instr positional: Q137–139 forward `Traduz para português`,
Q140 reverse `Traduz para alemão` (W48 pt pattern). P8 keys flow W48 geometry:
join `·`, size 13.25, lh 1.18, gap 4, separator 16. P1 quiz gap 6→3 (f.ex only).
Edition-line spacing 3.0. P1 subtitle: `TEXTO EM ALEMÃO · EXPLICAÇÕES EM
PORTUGUÊS — A EDIÇÃO PARA LEITORES DE LÍNGUA PORTUGUESA`. MUSTER label
`MUSTER　Texto modelo (100 palavras)`. Topband middle:
`WÖCHENTLICH AUF DEUTSCH　CADA SEMANA` (trimmed, §7.6).

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7.2). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-pt-5.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1322/1540, P2 col3 box4 1550.66 (rule 1554),
P2-ex 2463/2560, P3-main 1026/1560, P3 col3 1550.07, P3-ex 1798/2560,
P4-main 1076/1080 (4px margin), P4 col3 1154.49, P4-ex 2533/2560,
P5-main 1069/1080, P5 col3 image 1728.93, P5-ex 2543/2560,
P6-main 1060/1080, P6 col3 1196.82, P6-ex 2404/2560,
P7-A2 1274/1480, P7-B1 1342/1480, P7-B2 1367/1480, P7 col3 1539.5,
P8-battery 1520/1555, P8-keys 2561/2560 (see §8).
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(freeze in gates-pt-2.log); the core build reproduces 8/8 too.

## §6 Gates (all green, `gates-pt.log` in `scratch-de-fix/`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-pt.pdf`: 17,209,545 bytes,
  SHA-256 `77477c6c81c44e05ee6ec5436c6a50fe6a065580cf1c8de83be71076cbe61872`
  (was 17,209,437 B `b26aaf5ac47e…` before the 2026-11-24 F-pt-1 fix re-render)
- Web `Die-Lucerna-VOL6-de-pt-web.pdf`: 2,018,265 bytes (<7MB),
  SHA-256 `eafe3d47b0122ed7c0f48e5e3c04b836dbf3274165a500f2bc003470d61d50ec`
  (was 2,018,149 B `e7e60369e367…`)
- Text layers print/web: 52,707 bytes each, byte-identical, 8,350 words each.
- Text `2026-w49-de-pt.text.md`: 51,786 bytes, 1,197 lines,
  SHA-256 `c67e3986517e11e72284062f8aa5344e1161133493658d6547e2274bae56eab3`,
  entries 597, exercises 150, header slug `2026-w49-de-pt` correct.
  (was 51,796 B `41bb61418dbd…`; re-exported by gates — masthead line
  carries the shortened string.)
- Fix verification (`verify_fix.py pt`, RC=0): P1 masthead 184.2–1766.1px
  (was 22.9–1937.1px); P6 caption line 88.0–1813.5px; `(` visible; P6 chart
  heading 88.0–1170.1px (limit 1351.5); P7 col3 flow ends 1539.5 (unchanged;
  max span bottom 1531.2px); P8 keys 2562.9px, 33px clear of the 2596 footer
  rule; web PDF <7MB; text layers byte-identical.
- `verify.py` (in gates-pt.log, `scratch-de-fix/`): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　Texto modelo (100 palavras)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (in gates-pt.log, `scratch-de-fix/`): rc=0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- `tools/p8.py` (in gates-pt.log, `scratch-de-fix/`): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (in gates-pt.log, `scratch-de-fix/`): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/freeze.py diff` (in gates-pt.log, `scratch-de-fix/`): added CJK characters 0;
  added Latin strings 454 (the Portuguese explanations, expected).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero CJK in `<text>` (0 hits); no other-language
  fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 teaser band:
  German headline ends 1337.5, Portuguese `SÃO NICOLAU · NOITE DE DÉRBI`
  starts 1368.2 (30.7px clear, §7.7); P2 `Dritter Advent` line sits inside
  its box clear of the Rechnen hline; P5 1903-calendar caption + credit
  clear of the exercises; P7 col3 ends 1539.5, 8.5px clear of the 1548
  Sätze divider; P8 keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-23)

All from Portuguese text running longer than the Chinese it replaced.
Round history: run-pt-1: P1-headline +120, P5-main +247, P7 col3 1623.5,
P8-keys 2577, P2 box4 1608.66; run-pt-2: P1 +117, P7 1567.5 (numbers trims
had not dropped any lines); run-pt-3: P1 +13 still (see §7.1); run-pt-4:
zero overflow, verify RC=0; render 22:56 → gates failed on P1 TEXTX only;
run-pt-5: teaser fixed; render 23:14 → gates RC=0.

1. **P1 headline +120px**: numbers-box parentheticals trimmed in two rounds.
   Round 2 trims (`(São Nicolau e 2.º domingo do Advento, num só dia)`,
   `(o Dortmund lidera com 24 pontos)`) saved only 3px — both items still
   wrapped to 3 lines. Round 3: `(São Nicolau e 2.º domingo, num dia)` and
   `(Dortmund lidera: 24 pontos)` (each item 3 lines → 2, saves 55px) +
   P1 quiz gap 6→3 → ends 1815/1828. Mechanism worth knowing: the last
   quiz exercise (ex 6, 2-line body, needs 99px) did not fit at y=1754,
   so `_fit` clamped it to the 1828 bottom and it drew to 1945 (+117);
   once the numbers box shrank 55px, ex 6 fit naturally and the clamp
   artifact vanished — the 55px saving removed the whole 117px overflow.
2. **P5-main +247px**: main-flow gloss was 6 lines (247px box, clamped past
   the 1080 bottom). Trim: `das Wrapped = retrospectiva · das Wichteln =
   amigo secreto · das Schrottwichteln = amigo secreto de brincadeira ·
   der Top-Künstler = artista top · das Thanksgiving = Ação de Graças.`
   (6 lines → 5, box 247→217px, fits at y=852) → P5-main 1069/1080.
   Col-3 same round: vocab items → 1 line each (`das Wrapped —
   retrospectiva`, `der Top-Künstler — artista top`); Und Sie gloss →
   `Quem é o teu artista top de 2026? Fazem amigo secreto na escola ou no
   trabalho? Escreve duas frases em alemão!`; image height 313→280.
   Vocab ends 979.36, Und Sie 1325.48, image 1728.93 (core 1732.93).
3. **P7 Leserbriefe +75.5px** → col-3 ended 1623.5, past the 1548 Sätze
   divider. Two rounds: first trim →
   `Exemplo da redação: sem cartas até ao fecho — ver VOL.7. Enviem os
   vossos trabalhos!` (5 lines → 3, col-3 1567.5, still 19.5 over);
   second trim → `Exemplo da redação: sem cartas até ao fecho — ver VOL.7.
   Enviem trabalhos!` (3 lines → 2, saves 28px). Col-3 ends 1539.5
   (8.5px clear).
4. **P2 box4 1608.66** (worse than it round 1's 1579.66 — the pt Und Sie
   gloss was 4 lines, not 3). Same defect class as en/es/fr/it round 1.
   Trim: P2 Und Sie gloss → `Tens calendário? O que havia atrás da
   portinha 1? Escreve duas frases.` (4 lines → 2, saves 58px).
   Box3 ends 1197.48, box4 1550.66 — core-identical.
5. **P8-keys 2577/2560** (+17px): 5 longest keys notes trimmed
   (`viel → mehr (24 pontos do Dortmund > 22 do Bayern)`,
   `amigo secreto de brincadeira: engraçado e inútil`,
   `kalt → kälter (em Hochfilzen está mais frio)`,
   `Amigo secreto: cada um tira um nome e oferece algo`,
   `spät → später (17:30 é mais tarde do que 15:30)`) → 2561/2560,
   the known 1px accounting overrun (§8). Notes are only drawn in the
   P8 keys flow (not on the exercise pages), so the trims touch nothing else.
   (Ja-line note: pt P8-keys overflow was 29px there, 17px here; the
   `ambas saem`→`ambos saem` gender error does NOT occur in de-pt —
   grep 0 hits.)
6. **Topband overlap** (verify-pt-1.log RC=1): middle
   `WÖCHENTLICH AUF DEUTSCH　CADA SEMANA　O ALEMÃO DOS ALEMÃES` spanned
   595..1355, overlapping the right date line (starts 1338) by 17px.
   Same tail as it (`IL TEDESCO DEI TEDESCHI`). Trim → `WÖCHENTLICH AUF
   DEUTSCH　CADA SEMANA` → no overlap (verify RC=0).
7. **P1 teaser TEXTX** (gates-pt.log): Portuguese teaser
   `DIA DE SÃO NICOLAU ESTA SEMANA · NOITE DE DÉRBI` (44 chars, 789.8px
   wide, right-anchored) started at 1042.2 and overlapped the German
   headline (ends 1337.5) by ~295px. Trim → `SÃO NICOLAU · NOITE DE DÉRBI`
   (463.8px, starts 1368.2, 30.7px clear). Collisions 1 → 0 with it.
8. **Boxtitle**: `JUGENDWÖRTER　Palavras dos jovens` 24→20,
   `DER WERKZEUGKASTEN　Material` 23→21,
   `LESERBRIEFE　Cartas dos leitores` 23→22,
   `NOCH EIN WORT　Mais uma palavra` 22→21,
   `MUSTER　Texto modelo (100 palavras)` 23→20.
   (`IN DIESER AUSGABE　Sumário` fit unpatched.)
9. **P1 masthead overflowed both margins (F-pt-1, independent proofreader,
   2026-11-24)**: ink 22.9–1937.1px — left margin at 88px, right margin at
   1862px, both breached. Shortened in `content12.py:18` to
   `SEMANAL ALEMÃO　VOL.6　SÃO NICOLAU　2.º DOMINGO DO ADVENTO` and
   re-rendered 2026-11-24; the shared caption-builder fix (F-0, `svglib.py`)
   was applied at the same time. Masthead now 184.2–1766.1px, all gates
   re-run green (`gates-pt.log`, `scratch-de-fix/`).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P8-keys flow ends 2561/2560: the same 1px flow-accounting overrun as
  de-en / de-es / de-fr / de-it, no visual impact (keys end above the
  footer rule).
- P3 col-3 ends 1550.07 (as es/it, accepted — no flag, no overlap).
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.
- P7 col-3 clearance is 8.5px (ends 1539.5 vs the 1548 divider): the
  tightest of the it/pt pair, but gates-clean (occlusion 0 flags).

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (502 bytes, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-pt-2.log`, FAILURES: none); visual card check 8/8.
