# Independent proofread — round 3 — 2026-w51-es-zh-cn (build 3, Stranger Things reframe)

Proofreader: independent (did not build or fix this edition). Build 3 = build 2 +
the 7-item Stranger Things anniversary reframe (pattern: es-pt build 11,
es-zh-tw build 7). Build 2's round-2 FINAL does not stand — the reframe is
the substance of this round; everything below was re-run from scratch.
Scratch: `hidden_files/w51/scratch-proof-es-zh-cn-r3-dec08/` (all logs, JSONs,
fresh cards, per-page PDF text there).

## 1. SHAs — all match the brief exactly

| File | Bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-es-zh-cn.pdf` (print) | 530,173 | `8b84e193c357967efeddab7e60f9a1fa99e6a5622684e110cfc4e0b5d235b70e` |
| `La-Lucerna-VOL8-es-zh-cn-web.pdf` (web) | 658,431 | `96122cd379751482a960f18c3a96d35b3865973f532251f542a2ef96a643525e` |
| `2026-w51-es-zh-cn.text.md` | 51,118 / 1,383 lines | `2c57eedc5df5db1e5f04b5ac40824c85d10ecd64e379f184443d866ff32a6443` |
| `ABSTRACT.txt` (unchanged) | — | `0746c2143f1ed03aee2b8237b83a2a24afe16b477f3857be9e0e8bc8fba166ae` |

SVGs (re-run `run.py` reproduces all 8 byte-identical):
p1 `655b4f29…`, p2 `248b8ee5…`, p3 `f0ccf7c6…`, p4 `206c0831…`,
p5 `577cf6b0…`, p6 `eb77b149…`, p7 `a5cd0863…`, p8 `72ac7e6f…`.
Only p5/p8 changed vs build 2 (build-2 p5 `0c96f87d…`, p8 `9d5da80a…`,
verified against the builder's saved `build2-svg/` hashes); p1–p4/p6/p7
byte-identical. KIT §9 lists the same four SHAs and the p5/p8 SVG hashes.

## 2. The seven reframe items — verified in source, text.md, registry, cards, BOTH PDF text layers

Weekday ground truth (`date -d`, Europe/Madrid): Thu 2025-12-25, Wed
2025-12-31, Fri 2026-12-25, Wed 2025-11-26. Web-fresh-checked 2026-12-08:
Vol 1 Wed 26 Nov 2025 (4 eps); Vol 2 Thu 25 Dec 2025, eps 5–7
"Shock Jock", "Escape from Camazotz", "The Bridge"; finale Wed 31 Dec
2025, also in US cinemas (post-release guides agree; pre-release pages
that say 2026 are stale).

1. **Article para** — `content56.py:24`: "hace un año, el jueves 25 de
   diciembre de 2025, llegó a Netflix el volumen 2… El volumen 1 se
   había estrenado el 26 de noviembre… El capítulo final, el miércoles
   31 de diciembre, también en cines en Estados Unidos. La pregunta de
   la semana: ¿qué pasó con Once y con Vecna?" — text.md:603; P5 card
   col 1–2; both PDF text layers p5 (column-aware extraction, full
   sentence). No Chinese gloss line for the para, as specified; the
   glosses live in the fact box (item 2) and the Q68 note (item 5).
2. **Fact box** — `content56.py:29`: "25 — de diciembre, jueves:
   «Stranger Things», volumen 2, hace un año（12 月 25 日周四：《怪奇物语》
   第二卷，一年前）" — text.md:613; P5 card; both PDF p5 layers (gloss
   wraps across two lines in the PDF layer, "…一 / 年前）" — the SVG
   holds the exact string; freeze-diff added fragments confirm).
3. **shb** — `content56.py:39`: "…el viernes 25 vuelve «Stranger
   Things», un año después." — text.md:623; P5 card; both PDF p5
   layers. Dec 25, 2026 IS a Friday — rewatch framing is correct.
4. **etvous** — `content56.py:51-52,58`: "¿Vuelves a ver «Stranger
   Things» el 25 o esperas al final?…" + gloss "贝尼多姆音乐节你最喜欢
   哪首歌？《怪奇物语》你 25 号重看，还是等大结局？写两句寄来。"
   — text.md:631; P5 card; both PDF p5 layers. Both occurrences
   (string + gloss line) present.
5. **Q68** — `content56.py:75-76`: stem "El volumen 2 de «Stranger
   Things» se estrenó el…", key B unchanged, note "《怪奇物语》第二卷
   2025 年 12 月 25 日首播" — registry 68: key B, same note;
   text.md:649 (stem) + answer line 68; P5 card; P8 answers block
   "68. B — 《怪奇物语》第二卷 2025 年 12 月 25 日首播" in both PDFs.
6. **Q69** — `content56.py:77-78`: options/key C unchanged; note
   "大结局 2025 年 12 月 31 日周三，也在美国影院上映" (Wednesday,
   not Thursday) — registry 69: key C, same note; text.md:1221; P8
   answers block "69. C — …周三…" in both PDFs. Sweep of ALL Dec 25/31
   weekday notes: only Q68/Q69 carried one; Q120 note "《怪奇物语》
   12 月 25 日回归" has no weekday; Q74 note "capítulo final = 大结局"
   has none; P2 market Dec 31 notes have none. No other fix needed.
7. **Q78** — `content56.py:101`: "Todos estaban ___ el capítulo
   final. (esperar)" — key "esperando" + note "esperar → esperando"
   unchanged — registry 78: key `esperando`; text.md:679; P5 card;
   P8 "78. esperando — esperar → esperando" in both PDFs.

**Old strings 0× everywhere** (source `content*.py`, all 8 SVGs,
text.md, both PDF text layers, per-page): "el viernes 25 de diciembre
llega", "el jueves 31 de diciembre, también", "Todos están ___ el
capítulo final", "12 月 31 日周四", "12 月 25 日周五", "llega el
volumen 2", "¿qué pasará con Once", "¿Ves «Stranger".

**UNCHANGED, verified:** Q69 options/key C; Q76 gerund "viendo"
(`content56.py:97`, registry 76); D V/F Vol 1 Verdadero
(`content56.py:108`, registry 81); P8 Q120 key B "vuelve"
(`content8.py:31-32`, registry 120); notes 14/45/135 — Q14 "西班牙广场
Navideña 开到 1 月 7 日" (P8 "14. 7 — 西班牙广场…"), Q45 "主语 + 系动词 +
表语 + 时间", Q135 "时间状语 + 系动词 + 主语" (all visible on the P8 card).

**s2t probe:** 0 Traditional hits over all build sources
(`content*.py`, `bslib4.py`, `svglib.py`; probe set from FIX-LOG Pass 0).

## 3. Gates — all re-run by me, in my scratch dir

No `checks.py` exists in this edition dir (verified by `find`) — gates
were run with the shared `tools/` scripts plus the builder's checker
scripts copied into my scratch and re-run (three_way_check,
measure_junctions). No PASS is claimed for a tool that does not exist.

- `run.py`: rc=0, **TOTAL 150** (A2 48 / B1 74 / B2 28; by page
  10/18/18/18/18/18/12/38; MODELO 99 words), 0 FLOW OVERFLOW / HEAD TOO
  WIDE. P5 col3 ends 1433.28 (build 2: 1402.75 — one extra wrapped line
  from the longer etvous box); P7 col3 1963.89, P8-keys 2471/2560
  (identical to build 2). (`run-r3.log`)
- `freeze.py baseline` (core-es re-run): **8/8 SVGs byte-identical**,
  core SVGs unchanged. (`freeze-baseline-r3.log`)
- `freeze.py diff` build 2 → build 3 (build-2 SVGs from the builder's
  saved `build2-svg/`, hashes verified against FIX-LOG): rc=0;
  P1–P4/P6/P7 **0 diffs**; P5 **+24/−22**, P8 **+8/−2**; added CJK 12
  (P5 年/四/一/前/重/，, P8 年×2/首/播/三), added Latin 19 on P5.
  Every moved string inspected in `freeze-diff-b2-b3.json` — all are
  Stranger Things reframe fragments (e.g. removed "25 — de diciembre,
  viernes: «Stranger", "Todos están ___ el capítulo final. (esperar)",
  "¿qué pasará con Once y con"; added "25 — de diciembre, jueves:
  «Stranger", "Todos estaban ___ el capítulo final. (esperar)",
  "viernes 25 vuelve «Stranger Things»,"). P5 now differs from core
  by design — the core still carries the old error; do NOT re-fan from
  core until the core is reframed. (`freeze-diff-b2-b3.log/.json`)
- `freeze.py diff` core → build 3 (record): P5 same numbers, P8 +69/−15
  (build-2 P8 changes + the two note changes). (`freeze-diff-core-b3.log`)
- `p8.py extract --total 150`: **150/150** noted. (`p8-extract-r3.log`)
- `p8.py compare --total 150` (core P8 vs edition P8): **CLEAN**,
  missing=[] extra_count=0 uncertain=[] keydiff=[]. (`p8-compare-r3.log`)
- Three-way (re-run copy): (a) registry vs core **150/150**;
  (b) printed keys from P8 SVG **150/150**, registry vs printed
  **150/150** (Q150 prints "✓ 范文见本版 H 区（99 词）");
  (c) key-in-article **150 checked, 0 missing**. (`threeway-r3.log`)
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**. (`occlusion-r3.log`)
- `boxtitle_check.py`: 34 titles, 407 body lines, **0 DEFECT**,
  2 OBSERVE — both identical to core values (P2 +112.0px, P5 +17.7px,
  inherited). (`boxtitle-r3.log`)
- `spill_sweep.py`: 30 boxes, 99 candidates, **0 SPILL**, 99 OBSERVE.
  (`spill-r3.log`)
- Junctions on **freshly rendered cards** (all 8 SVGs re-rendered with
  cairosvg 1950×2700 into my scratch `cards-fresh/`, then
  `measure_junctions.py` re-run against them): **141 junctions,
  0 at ≤1 px**, 0 none-measured; min gap 4 px. (The builder's first
  run showed a false 0 px from stale build-2 cards; on fresh cards
  there is no 0 px — the P5 gloss line 'la escucha / 试听' measures
  9 px.) (`junctions-r3.log`)
- `style_check.py` on the shipped print PDF: rc=0; P8 min font
  10.12 pt; badges 138 (A2 42 / B1 71 / B2 25), no mismatches; paper
  #fbfaf6 present; VOL.4/VOL.5 count 0. (`style-shipped-r3.log`)
- `pdf_edge_scan.py` on the edition dir: 8 pages, **0 TOUCH, 0 NEAR**.
  (`edge-scan-r3.log`)
- Print/web text layers: position-sorted extraction **byte-identical
  per page, all 8 pages** (48,437 bytes each); old strings 0×, all
  seven new items present (column-aware extraction; the fact-box gloss
  wraps across two lines in the PDF layer). (`pdf-text-r3.log`)
- P8 last baseline **MEASURED from PDF span origins** (PyMuPDF,
  shipped print PDF): last content span origin 1903.53 pt = SVG y
  2538.04 (Q74 answer line, col 1); footer hline SVG y 2596 →
  **58.0 px clear**. Q150 baseline SVG y 2454.58. Flow cursor 2471 was
  not used as the measurement. (`pdf-text-r3.log`)

## 4. Full end-to-end read

- **All 150 keys vs registry:** three-way 150/150/150 (above) + text.md
  answer lines 1–150 all present, keys/types/notes match the registry
  exactly (0 mismatches, Q150 included). Registry: 150 entries, no
  empty key.
- **text.md vs source:** all 134 `EXERCISE:` stems verbatim in source;
  all 16 词汇配对 answer lines present (25–28, 34–37, 52–55, 141–144);
  all 8 P7 gloss lines verbatim in source; MODELO text byte-identical
  to `content8.py:103-109` (537 chars, 99 words as claimed); the
  "47 –52 días" export line is the P6 chart label
  (`content56.py:184`, value 47 + unit "–52 días"), article says
  "entre 47 y 52 días".
- **Weekday pairs:** 36 pairs swept across all sources with
  `datetime` + `date -d` spot checks; all 36 correct once the year is
  read from context (the 4 apparent mismatches in my first sweep were
  my script's year inference, verified one by one: "el miércoles 31
  de diciembre" is 2025 — Wed ✓; fact-box "1 月 30 日周六" is the
  2027 final — Sat ✓; "12 月 25 日周四" is 2025 — Thu ✓;
  content7 "12 月 17 日周四" is 2026, not 2027 — Thu ✓).
  Model-text weekdays lunes 14 → martes 22 all match Dec 2026.
  Vol 1 Wed 26 Nov 2025 ✓; Goya gala Sat 6 Feb 2027 ✓; Cortes Wed
  23 Dec 2026 ✓; RAE vote Thu 10 Dec ✓; Granada announcement Thu
  3 Dec ✓; Champions Tue 8 / Wed 9 Dec ✓; Copa Tue 15 – Thu 17 ✓.
- **Arithmetic:** 176 + 174 = 350 ✓; Nov 29 → Dec 23 = 24 days ✓;
  Nov 29 → Jan 15/20 = 47/52 days ✓; Dec 4–7 = 4 days ✓; 15 pts =
  5 wins, 12 pts = 4 wins ✓; 2,870M € = 28.7亿, +98M = +9800万 ✓;
  400,000 / 125,000 / 50,000 / 20 € per décimo ✓; 205 series,
  100,000 numbers, 1,807 prizes ✓; 18 songs, 896 submissions ✓.
- **All 8 rendered cards viewed in full** (fresh renders in my
  scratch): P1–P8 clean, no overflow/overlap/clipping. P5 reframe
  items all render correctly (para, fact box, shb, etvous + gloss,
  Q68/Q69/Q78 stems). P8 answers block complete, last line 58 px
  above the footer rule. P1 boxtitle "EL SORTEO EN CIFRAS　数字"
  unchanged.

## 5. Observations (systemic / known-outstanding — NOT defects, do not block)

- The `.text.md` export header (week slug, "production source
  manuscript", "## Page P1" headings) is the shared export template,
  byte-identical in every sibling — systemic, not a defect.
- `[TO-FILL]` placeholders remain in the edition (fill-number round's
  known outstanding work, present identically in build 2 which round 2
  passed FINAL; freeze diff confirms the reframe added none):
  P1 RAE director (`content12.py:147`); P3 Goya nominations + Forqué
  winners (`content34.py:39-40`); P4 Jornada 16 + Champions J6 results
  (`content34.py:123,126,134,137,168`); P6 29-N result box + pensions
  figure (`content56.py:128-131,155`). Owned by the fill round.

## Fix log / provenance

- Nothing was fixed in the edition; no commit/push/lint/Discord.
- Only `content56.py` changed build 2 → build 3 (9 replacements in
  `fix3.py`); all other sources byte-identical to build 2 (freeze diff
  P1–P4/P6/P7 = 0 diffs proves it).

**Verdict: FINAL — 0 issues.**
