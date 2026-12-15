# WEEKLY KIT — 2026-w52-pt-nl (fan-out from core-pt, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** built, rendered, all gates green; builder self-proofread round 1
CLEAN after fixes (see `proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json
(per brief; parent handles those).

Fan-out of core-pt (round-3 independent FINAL, zero findings, 2026-12-14).
Only the explanation layer was translated to Dutch, written natively;
all Portuguese target content (articles, headlines, stems, keys, facts,
model text, TO-FILL placeholders) is unchanged — registry keys 150/150
match core, zero key changes.

## Core reference (recomputed read-only at start, matches dispatch + core KIT)

- text `2026-w52-pt-pt.text.md` 51,695 B · sha256 `9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0`
- print `A-Lucerna-VOL9.pdf` 960,965 B · sha256 `ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06`
- web `2026-w52-pt-pt.web.pdf` 400,870 B · sha256 `19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0`
- ABSTRACT `ABSTRACT.txt` 407 B · sha256 `76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d`

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin) + Noto
  Sans/Serif CJK SC embedded (no visible CJK); UnifrakturMaguntia masthead.
- Masthead: `A Lucerna` (Portuguese feminine article, SOP §1). Head lines:
  `VOL. 9　NEGENDE EDITIE` /
  `ELKE WEEK IN HET PORTUGEES　TEKSTEN IN HET PORTUGEES, UITLEG IN HET NEDERLANDS` /
  `21 TOT EN MET 27 DECEMBER 2026`;
  `PORTUGEES WEEKBLAD　VOL.9　DE ZOMER　KERST　DE MEGA DA VIRADA`;
  `TEKSTEN IN HET PORTUGEES　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR
  NEDERLANDSTALIGE LEZERS`. Footer: `A Lucerna　PORTUGEES WEEKBLAD VOL.9
  TEKSTEN IN HET PORTUGEES　UITLEG IN HET NEDERLANDS`;
  page line `Pagina {n} van 8`.
- 8-page ladder (§4) and contents identical to core-pt (see core KIT §2):
  P1 capa A2 ex.1–10 · P2 vida A2 11–28 · P3 cultura A2→B1 29–46 ·
  P4 esporte B1 47–64 · P5 jovens B1 65–82 · P6 aprofundamento B2 83–100 ·
  P7 língua A2/B1/B2 101–112 · P8 avaliação e respostas 113–150.
- 150 exercises, continuous numbering, P8 answers generated from the
  registry; Q150 prints `150. ✓ Voorbeeldtekst hieronder (86 woorden)`.
- Images: same PD/CC0 files as core (credits/md5 in core KIT §7);
  captions in Dutch, credit lines unchanged.
- Print PDF: CairoSVG full render + `flate_to_jpeg.py --quality 80`.
  Web PDF: `tools/webpdf.py` + same q80 pass; text layer present and
  byte-identical to print.

## Translation scope (what is Dutch, what stays Portuguese)

- Dutch: masthead furniture, footer/page line, `Uitleg — ` gloss prefix and
  all gloss definitions (25 items, P2–P6) plus the P1 vocabulary bridge,
  exercise instruction bridges and labels (Vul in / Bouw de zin / Herschrijf /
  Schrijf / Antwoord / Verbind woord–betekenis), type names
  (Zinnen aanvullen / Meerkeuze / Woordenschat / Zinnen bouwen /
  Waar of niet waar / Zinnen omvormen / Schrijven), the three
  P7 teaching bridges, word-of-the-week definitions (P1+P7), `En jij?`
  prompt bodies (P2–P5), photo captions (P1/P2/P3/P5/P7/P8), reader-letter
  label + editor's disclosure (P7), P8 answers head + open-question bridge,
  all 150 answer notes, ABSTRACT.txt.
- Portuguese (unchanged): articles, headlines, section/box heads, band
  subtitles, bylines, stems and options, matching definitions (rights),
  keys (150/150), facts and fact boxes, error clinic, example letter,
  quotes + their glosses, next-week preview, model text, both TO-FILL
  placeholders verbatim.
- Dutch conventions: `feriado prolongado` = `een lang weekend` (P1 bridge
  and P8 note agree); `ano letivo` = `het schooljaar`; `gratuito` =
  `zonder entreekaartje te betalen`; `aposta simples` = `een enkelvoudige
  inzet` (qualifier kept, not shortened away); inclusive end dates as
  `tot en met`; one string per tense/modal form (`tegenwoordige tijd`,
  `verleden tijd (pretérito perfeito)`, `ir + infinitief`,
  `futuro do subjuntivo`); Dutch numbers (decimal comma 44,6%,
  `55 duizend`, `R$ 103,7 miljard`, `1 op 50.063.860`).
- Map: 199 entries, 426 replacements (`scratch-fanout-pt-nl/map.json`,
  applied by two-phase `apply_map.py` which verifies every count on
  in-memory copies before writing). Two same-string collisions were
  context-scoped so the Portuguese originals survive: Q134's key
  `O Natal é na sexta, 25.` and the P5 fact-box line
  `Em Portugal, as aulas voltam na segunda, 4 de janeiro.`

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-nl`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-nl`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

```
# sources copied from core-pt (assets/svg/cards + *.py), then:
python <scratch>/apply_map.py      # two-phase verify-then-write
python run.py                      # TOTAL 150, zero warnings
python dump_reg.py
python <scratch>/export_text.py    # -> 2026-w52-pt-nl.text.md
# render (shared lock tools/render.lock.d, tight poll, memory gate >=500MB;
# <scratch>/render_driver.py claims atomically, releases only its own lock)
python <scratch>/render_driver.py  # render.py + webpdf.py + flate_to_jpeg q80 x2
# gates (from weekly-git/tools/)
python freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline-takeover2
python freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff-takeover2.json
python p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python occlusion_audit.py <edition>/svg --core <core-pt>/svg
python boxtitle_check.py <edition>
python spill_sweep.py <edition>
python <scratch>/three_way_check.py
```

Render 2026-12-14: lock claimed 22:18:42Z attempt 83115 (631 MB
available), released by owner 22:24:14Z; print raw 5,496,930 B →
961,830 B after q80; web raw 1,464,619 B → 401,755 B after q80.
Web q80 render diff vs raw (72 dpi grayscale mean/255): max p1
0.000370, all pages ≤0.0005, so q80 stands (no q85 needed).

## Measurements

- Print PDF: `A-Lucerna-VOL9.pdf` · **961,830 B** (<1 MB) · 8 pp ·
  1462.5×2025 pt · sha256 `6a1c525bf40f95edfb791b8688fb343c7fffa4e1f7550d5efbe325d199e25542`
- Web PDF: `2026-w52-pt-nl.web.pdf` · **401,755 B** (<7 MB) · 8 pp ·
  **53,072 text bytes** · sha256 `0fdf11fc85fdca410403d7a7d5d50a7910b6f347b5408718796b776a70af9adf`
- Text layer: print vs web `pdftotext` 53,072 B each, byte-identical
  (plain and `-layout`, 108,982 B each).
- text.md: `2026-w52-pt-nl.text.md` · **52,005 B** · 1,370 lines ·
  sha256 `8f30578bdf82fb9c67788d49f59dd403563074183b402dd053cb313ae97be9bd`
- ABSTRACT.txt: **428 B**, Dutch, single line, no ASCII double quotes ·
  sha256 `4ca1bc286ab5c03cbcc887fae789609ec97f95b3e0d54ed7a999231f209b5394`
- Registry: TOTAL 150; A2 48 / B1 71 / B2 31; by page 10/18/18/18/18/18/12/38;
  by type Zinnen aanvullen 74, Meerkeuze 49, Woordenschat 12,
  Zinnen bouwen 7, Waar of niet waar 3, Zinnen omvormen 4, Schrijven 1;
  model words 86 (80–100 asked).
- P8 answer min font **10.125 pt** (PyMuPDF on print PDF; floor 9.75 pt,
  = core). P8 last answers span `113. A — De zomer begint op maandag 21
  december.` ink bottom **1918.5 pt**, footer line 1947 pt — 28.5 pt
  clear. P8 keys flow ended y=2489 (bottom 2560).
- SVG sha256: p1 `5d0bdf892711a0ecae3ca2490f73974f4dffab5a9330cc7352030106285b91d3` ·
  p2 `4dba0026db4ce6e200f70baf5965732fc1883f1a337f78ca878c0ff03add86cc` ·
  p3 `d989f1d9e95f5898488d5e8ae293f98bc9af59c46a735657db85c89dcbf171e2` ·
  p4 `f174b528ddc3a9829aa6447c9a7f748e35eee76fd1bb8ab6173354b94481c27e` ·
  p5 `fe5b778387f744636d3125079508dd1e1973d4fd866767f740afba83506e1623` ·
  p6 `7814912daa4fe917016dd5fd92eab0465959d0e0bebda92c39571a8e6d7f8e2b` ·
  p7 `dc2c4f22f78c29dda0ab2f5a1f7dff181b9a7e9ecc0d30b8d0e10b4866a8ad1f` ·
  p8 `964edd2aa4b0560f30a54f3f51ca24ce64ed4de1b3c205a5f326cd44debc9d3b`.

## Gate results (final build)

- `run.py`: rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- `freeze.py baseline`: **8/8 SVGs byte-identical**.
- `freeze.py diff` (core vs edition): p1 +29/−27, p2 +33/−32, p3 +38/−36,
  p4 +32/−32, p5 +35/−35, p6 +25/−25, p7 +38/−37, p8 +189/−190;
  added CJK = 1 × U+3000 only (P1 masthead furniture).
  Removed strings eyeballed: all Portuguese explanation
  originals; no article/stem/key text removed.
- `p8.py compare`: **CLEAN** (core 150 noted, edition 150 noted,
  missing=[], extra=0, uncertain=[], keydiff=[]).
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired;
  core 0, NEW vs core 0).
- `boxtitle_check.py`: 20 titles, 224 body lines, **0 DEFECT / 0 OBSERVE /
  0 marginal**.
- `spill_sweep.py`: 31 boxes, **0 SPILL**, 62 OBSERVE (same count as core).
- Three-way check: registry keys vs core **150/150 identical**; gloss
  headwords 25/25 present in SVG text; TO-FILL in SVG = 2.
- `pdftotext` print vs web byte-identical (plain + layout); `pdffonts`
  (web): Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC embedded.
- Visual: all 8 cards viewed; P4 re-viewed after the matching-label fix
  (`Verbind woord en betekenis` → `Verbind woord–betekenis`, ×3, so the
  label no longer touches Q58 `menos)` on P4);
  no overflow, overlap, footer intrusion or clipped caption.
- `gates_core.py` is the core's Portuguese checker (footer/gloss strings
  hard-coded); not applicable to this edition, left as inherited.

## TO-FILL (carried from core, verbatim, 2 items)

1. P4: `[TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro]`
   (Paris Saint-Germain × Mamelodi Sundowns, Wed 16 Dec, after the
   14 Dec press time).
2. P4: `[TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]`
   (matches inside the issue week, after press time).
No exercise depends on either result.

## Files

- `2026-w52-pt-nl.text.md` (52,005 B) · `A-Lucerna-VOL9.pdf` (print) ·
  `2026-w52-pt-nl.web.pdf` (web, text layer) · `ABSTRACT.txt` (428 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `proofread-round1.md`
  (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/` (same as core), `content*.py`,
  `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `dump_reg.py`,
  `gates_core.py` (inherited core checker)
- Scratch (not in edition): map.json (199 entries), apply/fix scripts,
  export_text.py, render_driver.py, three_way_check.py, measure.py,
  run/gate/render logs, freeze diff JSON, pdftotext outputs,
  print-raw.pdf / web-raw.pdf.
