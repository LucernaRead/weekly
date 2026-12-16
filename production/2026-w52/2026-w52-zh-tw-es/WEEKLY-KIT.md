# WEEKLY-KIT — W52 zh-tw-es (VOL.9, 2026-12-21–2026-12-27)

## Spec

- Target Traditional Chinese (`zh-tw`), reader Spanish (`es`): Traditional
  Chinese text byte-identical to core-zh-tw, explanation layer rewritten
  natively in Spanish (glosses, exercise notes, heads, band subtitles,
  badge, footers, photo credits, ABSTRACT). No Simplified conversion.
- Badge: `繁體中文正文　西班牙語講解　Texto en chino tradicional, notas en
  español`; footer `…繁體中文正文　西班牙語講解`; top strip centre
  `台灣　香港　TAIWÁN Y HONG KONG`; gloss prefix `Notas｜`; instr
  `Completar` / `Relacionar`; P8 separators `— Página N —`.
- 8 pages, 150 exercises (A2 44 / B1 74 / B2 32; by page
  10/18/18/18/18/18/12/38; MCQ keys A 27 / B 29 / C 23), same registry,
  images, charts and TO-FILL markers as the core.
- CJK font layering: Noto Serif/Sans CJK TC faces only (pdffonts:
  NotoSerifCJKtc / NotoSansCJKtc print, LucernaNoto*TC web; no SC/JP
  face), Latin in Newsreader. D2 trailing-space fix + 0.12em
  CJK<->Latin boundary pad inherited from core svglib.py; cards checked
  at CJK/Latin joins, no ink overlap or negative gap seen.

## Core (frozen, verified)

- text `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd` 49,446 B
- print `392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e` 1,137,577 B
- web `cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114` 905,689 B
- ABSTRACT `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04` 465 B

## Method

Copied core, applied map.json (246 [old,new,count] pairs, two-phase
count-verified apply_map.py) + 6 missed-variant fixes (Full moon Dec 24
9:28 / TRA New Year 139 / Marathon Dec 20 / Full moon Christmas Eve /
HK tree 22 m / P7 head shortened to `Billete/examen` (订票+考试 both kept) after HEAD TOO WIDE).
Scratch: `hidden_files/w52/scratch-fanout-zh-tw-es/` (map.json,
apply_map.py, logs). Spanish kept short to fit fixed layout; deadline
semantics kept (`antes de las 17:00 del 23 dic.`), order notes kept
(tangyuan, luces, concierto), error-clinic notes agree with corrections,
no answer key or fact box mistranslated (p8 keydiff []).

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB; claimed at
2,146 MB available, released cleanly).

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-es
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # TOTAL 150, zero warnings
$PY checks.py
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
# claim render lock, then:
$PY render.py              # cards/*.png + Lucerna-VOL9.pdf (raw print)
cp Lucerna-VOL9.pdf <scratch>/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release lock, then JPEG passthrough q80 + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL9-web.pdf
$PY export_zhtw_textmd.py svg 2026-w52-zh-tw-es.text.md "Lucerna — Semanario en chino tradicional, VOL.9"
```

## Measurements

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; checks.py PASS
  (8 quotes 2x, SIMP_ONLY_HITS [], P4 dots [188.0, 864.29, 1371.5],
  P6 bars [578.1, 782.6, 521.7, 980.0]).
- occlusion_audit 0 flags (positive control fired); boxtitle 46 titles,
  0 DEFECT / 0 OBSERVE / 0 marginal; spill_sweep 0 SPILL (158 OBSERVE).
- freeze baseline 8/8 core SVGs byte-identical; freeze diff
  --strict-cjk: added CJK only `西班牙語` (P1 x2 badge+footer, P2-P8 x1
  footer; 36 chars total) — reader-language name in furniture, same
  adjudication as W51 zh-tw-es. No other added CJK.
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing [],
  extra 0, keydiff [].
- TO-FILL in SVG: 19, same as core (P2 x2 2026-12-21, P3 x1
  2026-12-27, P4 8x 2026-12-20 + 5x 2026-12-27, P5 x3 2026-12-26).
- PDFs 8 pages, 1462.5 x 2025 pts. pdftotext -layout print vs web
  byte-identical, 108,853 bytes each. Slimming q80: print raw
  7,980,225 -> JPEG 5,750,933 -> font_dedup 1,142,321 B; web raw
  2,149,244 -> JPEG 1,668,650 -> font_dedup 910,437 B. Render diff vs
  raw (72 dpi mean abs/255): print max 0.000140, web max 0.000204,
  both ≤0.0005 at q80.
- Page min fonts (print = web): [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75] pt. P8 last baseline 1906.62 pt = SVG 2542.16 px
  (< 2560), item 39 note.
- Weekdays verified `date -d` Asia/Taipei (Dec 20 Sun, 22 Tue, 24 Thu,
  25 Fri, 26 Sat, 27 Sun, 31 Thu, Jan 1 Fri, Jan 3 Sun).
- 8 cards viewed in full: no overflow, overlap, footer intrusion or
  CJK/Latin join defect.
- SHA-256 / bytes:
  - `2026-w52-zh-tw-es.text.md` 36a62ca3ccda3702d4e558d6dc291b732961343b8f353ad6befc1bf37cfb97e7, 51,259 B
  - `Lucerna-VOL9.pdf` 7eee813d61a4ff6fe1397269579a547110b3bce7ad0490334ecd42f9ab8bed0e, 1,142,321 B
  - `Lucerna-VOL9-web.pdf` 4ce63585eeae6cdbeeaef72b60a41222ce78645ef49c63a526f3691df505cd5d, 910,437 B
  - `ABSTRACT.txt` 090a29d4cb32d628f7f06b3263b8bd7b210dd95b3b633a5301d6b97170cc59b5, 631 B

## TO-FILL carried over (19, never invented)

1. Daily weather Dec 21-27 `[TO-FILL 2026-12-21]` (P2 x2).
2. Taipei Marathon champions/finishers `[TO-FILL 2026-12-20]` (P4).
3. HBL boys' last eight `[TO-FILL 2026-12-20]` (P4).
4. HBL girls' progress `[TO-FILL 2026-12-27]` (P4).
5. Christmasland final attendance `[TO-FILL 2026-12-27]` (P3/P4).
6. Twin-dome first-night setlists `[TO-FILL 2026-12-26]` (P5 x3).

## Proofread record

Self-proofread round 1 complete, see `proofread-round1.md`. Not
self-certified FINAL; independent proofread to be assigned.

## Fix round (PROOFREAD-round2, 6 items + family sweep)

See `FIX-LOG.md`. Spanish layer only; Traditional Chinese core, keys,
numbers and 19 TO-FILL unchanged. Rebuilt SVG/text/cards/print/web,
all gates re-run (run TOTAL 150 zero warnings; checks PASS; occlusion
0 flags; boxtitle 46/0/0/0; spill 0 SPILL 158 OBSERVE; p8 CLEAN
150/150 keydiff []; freeze added CJK only 西班牙語 furniture 36;
pdftotext print=web 108,853 B; q80 diff print max 0.000140 / web max
0.000204, both ≤0.0005, no q85 needed; pdffonts TC only; 8 cards
viewed clean). Not self-certified FINAL; independent proofread again.

## Fix round (independent round3, 2 items)

See `FIX-LOG.md`. ABSTRACT Hong Kong holiday corrected to
`Navidad y el primer domingo después de Navidad, 27 dic.` (25+27,
not 26/Boxing Day); text.md eight page stubs re-exported in Spanish
(`Página 1 — Portada` … `Página 8 — Prueba y claves`, band names as
printed). Neither change is in SVG/PDF: print/web SHA re-verified
unchanged, no re-render. Spanish layer only; frozen Traditional
Chinese, 150 keys (keydiff []), 19 TO-FILL unchanged. Not
self-certified FINAL; independent proofread again.
