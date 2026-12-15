# WEEKLY KIT — 2026-w52-pt-de (fan-out from core-pt, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** built, rendered, all gates green; builder self-proofread round 1
clean after fixes F1–F3 (`proofread-round1.md`, `FIX-LOG.md`);
independent round 2 found 1 gloss mistranslation, fixed as F4 and
re-rendered with all gates re-run; **not final** — a fresh independent
proofreading round follows (SOP §8.4). No insert, no commit, no push,
no index.json change (per brief; parent handles those).

Fan-out of core-pt (round-3 independent FINAL, whole round zero findings;
core four SHA re-verified before work — see SYNC-LOG.md). Only the
explanation layer was translated to German (map.json, 200 entries, 429
replacements, two-phase apply); all Portuguese target content is
byte-identical to the core — registry keys 150/150 match core, zero key
changes. Reference edition for German furniture/type names/commands:
W51 pt-de (`production/2026-w51/2026-w51-pt-de/WEEKLY-KIT.md`).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin) + Noto
  Serif/Sans CJK SC embedded (no visible CJK; full-width-space separators
  only). Masthead: `A Lucerna` (Portuguese feminine article, SOP §1).
  Head lines: `VOL. 9　NEUNTE AUSGABE` /
  `JEDE WOCHE AUF PORTUGIESISCH　TEXTE UND ERKLÄRUNGEN AUF DEUTSCH` /
  `21. BIS 27. DEZEMBER 2026` /
  `PORTUGIESISCHE WOCHENZEITUNG　VOL.9　DER SOMMER　WEIHNACHTEN　DIE MEGA DA VIRADA`.
  Foot line: `A Lucerna　PORTUGIESISCHE WOCHENZEITUNG VOL.9　TEXT AUF
  PORTUGIESISCH　ERKLÄRUNGEN AUF DEUTSCH`; page line: `Seite {n} von 8`.
- 8-page ladder (§4) and contents identical to core-pt (see core
  WEEKLY-KIT.md §2): P1 capa «Natal de chinelo» / P2 vida (ceia, panetone)
  / P3 cultura (Gramado, Lisboa, Multishow) / P4 esporte (férias no
  Brasil, Liga Portugal, São Silvestre) / P5 jovens (cinema, férias) /
  P6 aprofundamento (El Niño, varejo, Mega) / P7 língua (datas,
  ir+infinitivo, futuro do subjuntivo) / P8 avaliação e respostas.
- 150 exercises, unified numbering, P8 answers from the registry (§5);
  Q150 prints `150. ✓ Modelltext unten (86 Wörter)` by design.
- Images: same PD/CC0 files as core (credits/md5 in core KIT §7);
  captions in German, credit lines as core.
- Print PDF: CairoSVG render + `flate_to_jpeg.py --quality 80`.
  Web PDF: `tools/webpdf.py` + same JPEG pass; text layer byte-identical
  to print (plain and `-layout`).

## Translation scope

- German: masthead/foot/page furniture, gloss prefix `HINWEIS`, all
  glosses and bridges, exercise instructions and type names
  (Satz vervollständigen 74 / Mehrfachauswahl 49 / Wörter zuordnen 12 /
  Sätze bilden 7 / Richtig oder falsch 3 / Umschreiben 4 / Schreiben 1),
  all 150 answer-key notes, photo captions, word-of-the-week explanation,
  four «Und du?» prompts, P7 word box, reader-letter label/disclosure,
  ABSTRACT.txt.
- Portuguese (byte-identical): articles, headlines, stems, options,
  match definitions, keys, facts, box/section titles, P7 teaching
  paragraphs and error clinic, example letter, model text, next-week
  strip, both TO-FILL markers verbatim.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-de`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-de`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(driver in scratch: 5-s foreground poll, atomic mkdir claim, ≥500 MB
available gate, release only own lock).

```
./venv/bin/python run.py            # TOTAL 150, zero warnings
./venv/bin/python dump_reg.py
./venv/bin/python <scratch>/export_text.py   # -> 2026-w52-pt-de.text.md
sh <scratch>/render_driver.sh       # render.py + webpdf.py + flate q80 x2
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-pt \
  --core-svg ../production/2026-w52/core-pt/svg --out <scratch>/freeze-baseline
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-pt/svg \
  --edition-svg ../production/2026-w52/2026-w52-pt-de/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py extract --p8 ../production/2026-w52/2026-w52-pt-de/svg/p8-avaliacao.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-pt/svg/p8-avaliacao.svg \
  --edition-p8 ../production/2026-w52/2026-w52-pt-de/svg/p8-avaliacao.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-pt-de/svg \
  --core ../production/2026-w52/core-pt/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-pt-de
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-pt-de
```

## Measurements (2026-12-14, final build)

- Print PDF: `A-Lucerna-VOL9.pdf` · **963,172 B** · 8 pp · 1462.5×2025 pt ·
  sha256 `e8c20a20b65e31c70ecb64ff104f962c506887be0a9e999463197236df464547`
- Web PDF: `2026-w52-pt-de.web.pdf` · **403,113 B** · 8 pp ·
  **51,788 bytes of text** · sha256
  `cb9689a49e418709d91f460f5b783eda361bcf64e711ec3b88e6d783366f97c3`
- Text layer: print vs web pdftotext 51,788 B each, diff 0 (plain);
  107,936 B each, diff 0 (`-layout`). TO-FILL in print text: exactly 2.
  Web flate q80 render diff vs uncompressed web PDF (PyMuPDF 72 dpi,
  mean abs diff): mean 0.000156, max page 0.000469 (P1) — within the
  0.0005 gate at q80, no q85 needed.
- text.md: **50,717 B**,
  sha256 `5606224db131da09f80f8723e1d6885b25be42c1f44a80e79fbcb4a55abd4afc`
- ABSTRACT.txt: **460 B** (German, single line, no ASCII double quotes),
  sha256 `3c123af193ea4200ab630e2760e5f0309876f1f0b9b51a80e0cd552032da3b17`
- Registry: TOTAL 150; A2 48 / B1 71 / B2 31; by page 10/18/18/18/18/18/12/38;
  model words 86.
- Flow ends (final): P1 headline 1728/1828, tv 2184/2300, quiz 2559/2560;
  P2 feature 1483/1540, ex 2338/2580; P3 main 1390/1560, ex 1765/2580;
  P4 main 1019/1080, ex 2066/2580; P5 main 1476/1560, ex 1802/2580;
  P6 main 1461/1520, ex 2421/2580; P7 a2 1315, b1 1190, b2 1246 (/1560);
  P8 ex 910/1252, keys col 3 y=2314/2560. Zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 answer min font **10.125 pt** (PyMuPDF print PDF p.8; floor 9.75 pt,
  = core). Lowest non-footer keys baseline 1899.1 pt (Q79, col 3 of keys);
  footer line at 1947 pt.
- Render (F4 final): lock claimed 2026-12-14T15:27:52Z (2,469 MB
  available, attempt 762 at 1.5-s poll), render.py rc 0 15:28:42Z,
  webpdf rc 0 15:29:40Z, flate q80 both rc 0, lock released 15:29:44Z.
  6 images re-encoded in each PDF. (Pre-F4 render: 14:54:43Z claim,
  released 14:56:36Z.)
- SVG sha256: p1 `c7f2655194412f594c574e8282b2d85681d7d147610b13a467e75be5a2a9ce96`
  · p2 `d37ba6be46fb122e0b842df7d3dadff9ff568f0a2e17adc487afa36c5b5f5222`
  · p3 `cceab65a0a95ba8be13f2ada505743025215d40b0619c95ab1be0996955cd782`
  · p4 `6c25c90f8140983e9203612a2b00135ca8fdaf9b995596b74f9dfbb2b94973b7`
  · p5 `1f01715045dbfe4033f86d4e572e2c0141a99c80aa3a70ebad6177802da4286f`
  · p6 `2cdf297354485719b5a64a2f73062e43572f8e7c7dc903d8483cbefd690a3f46`
  · p7 `cdb0840d837ed1edc61f0086baa5a34a18a15d8abdaf59f2abe6153fc009c004`
  · p8 `39ae6810381856d699e8e284517e97cb0fc96c1a54c7335bac50041add1066c0`

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150 (levels/pages/types above).
- `freeze.py baseline` (core): **8/8 SVGs byte-identical**, core integrity
  re-hash unchanged.
- `freeze.py diff` (core vs edition): added CJK = 6 × U+3000 only (one
  full-width-space separator per page P1–P6, after the HINWEIS label);
  added Latin strings 415, all German explanation layer / re-wrap
  fragments. Source string-multiset audit (scratch string-diff.log):
  every removed core string is furniture/gloss/bridge/instruction/note/
  caption — no article, stem, option or key string removed.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[]).
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired;
  core 0; NEW vs core 0).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE, 0 marginal (20 titles,
  230 body lines).
- `spill_sweep.py`: **0 SPILL**, 66 OBSERVE (below-threshold candidates,
  same class as core).
- pdftotext print vs web: byte-identical (above). pdffonts (web):
  Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK SC embedded.
- Visual: all 8 cards viewed after the pre-F4 render (P5 re-viewed after
  F3); P1 card re-viewed after F4 — gloss column fits, no overflow —
  no overflow, overlap, truncation or footer intrusion; images and
  German captions match; TO-FILL markers visible on P4 as in core.
- Leakage scan: TO-FILL exactly 2; no TODO/FIXME/VOL.7/W51; single VOL.8
  mention is the correct reader-letter disclosure.

## TO-FILL (carried from core, verbatim)

1. **P4 Intercontinental final result** (Paris Saint-Germain × Mamelodi
   Sundowns, Wed 16 December, after the 14 December press time):
   `[TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro]`
2. **P4 Liga Portugal results 21, 22 and 27 December**:
   `[TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]`
   No exercise depends on either result. Fill at closing review from
   official sources (FIFA / Liga Portugal).

## Files

- `2026-w52-pt-de.text.md` (50,717 B) · `A-Lucerna-VOL9.pdf` (print) ·
  `2026-w52-pt-de.web.pdf` (web, text layer) · `ABSTRACT.txt` (460 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `FIX-LOG.md` (F1–F4) ·
  `proofread-round1.md` (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/`, `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `gates_core.py`
  (core copy, Portuguese checks — not re-run for this fan-out)
- Scratch: map.json (200 entries), gen/apply scripts, build/gate/render
  logs, freeze/p8/occlusion/boxtitle/spill outputs, core-copies/
  (core text/web/proofreads moved out of the edition dir, not deleted).
