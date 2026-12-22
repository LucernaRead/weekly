# WEEKLY KIT — 2026-w53-pt-it (fan-out from core-pt, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; builder self-proofread round 1
done (see `proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json
(per brief; parent handles those).

Fan-out of core-pt (round-6 independent FINAL, zero findings, 2026-12-21).
Only the explanation layer was rewritten in Italian, natively; all
Portuguese target content (articles, headlines, stems, options, keys,
facts, model text, TO-FILL placeholders, P7 quote list) is unchanged —
registry keys 150/150 identical to core (p8.py compare keydiff=[]),
zero key changes, no translation-question key exception in this edition.
Built via the pt-en sibling's already-scoped explanation strings as the
intermediate layer (its same-string collisions were context-scoped there),
then English→Italian map (191 entries, 417 replacements) plus three
recorded fixes below; final freeze diff vs core adjudicated in full.
Reference editions: 2026-w53-pt-en (scope/furniture), 2026-w53-es-it
(Italian type/instruction names, furniture).

## Core reference (recomputed read-only at start, matches core KIT)

- text `2026-w53-pt-pt.text.md` 52,161 B · sha256 `2a171e7997822e59ec742ca0adf1e23e86430944f2145cd4ff1094a517ddaa91`
- print `A-Lucerna-VOL10.pdf` 880,475 B · sha256 `e76e468194caca20554f454a088aa3859e19c84e320eac86629447c1166b5780`
- web `2026-w53-pt-pt.web.pdf` 382,043 B · sha256 `008da2f65459a74bfb7a369ba1682163b584de6a8f222e0573d8e7c93b9dbf4e`
- ABSTRACT `ABSTRACT.txt` 448 B · sha256 `244e9be1cb7442987d0c938e9ffae1dac9b8f21c18a2cbd97a76548c47eb3c40`

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin)
  + Noto Sans/Serif CJK SC embedded (no visible CJK);
  UnifrakturMaguntia masthead.
- Masthead: `A Lucerna` (Portuguese feminine article, SOP §1). Head
  lines: `VOL. 10　DECIMA EDIZIONE` / `OGNI SETTIMANA IN PORTOGHESE` /
  `DAL 28 DICEMBRE 2026 AL 3 GENNAIO 2027`; `SETTIMANALE PORTOGHESE
  VOL.10　IL RÉVEILLON　LA MEGA　LA COPINHA`; pairing badge (tables.py
  furniture it/pt, verbatim) `TESTI IN PORTOGHESE　SPIEGAZIONI IN
  ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI`. Footer (tables.py,
  verbatim): `A Lucerna　SETTIMANALE PORTOGHESE VOL.10　TESTI IN
  PORTOGHESE　SPIEGAZIONI IN ITALIANO`; page line `Pagina {n} di 8`;
  gloss prefix `Nota — `; P8 separator `— PAGINA {n} —`.
- 8-page ladder (§4) and contents identical to core-pt (see core KIT):
  P1 capa A2 ex.1–10 · P2 vida A2 11–28 · P3 cultura A2→B1 29–46 ·
  P4 esporte B1 47–64 · P5 jovens B1 65–82 · P6 aprofundamento B2
  83–100 · P7 língua A2/B1/B2 101–112 · P8 avaliação e respostas
  113–150.
- 150 exercises, continuous numbering, P8 answers generated from the
  registry; Q150 prints `150. ✓ Testo modello qui sopra (90 parole)`.
- Images: same PD/CC0 files as core (licences in core KIT); captions in
  Italian, credit lines unchanged, captions match the pictures
  (Copacabana beach P1, Ipanema/Leblon P2, Terreiro do Paço 1662
  painting P3, Washoe Theater auditorium P5, Copacabana at night P7,
  Copacabana 1927–1933 P8).
- Print PDF: CairoSVG full render + `flate_to_jpeg.py --quality 80`.
  Web PDF: `tools/webpdf.py` + same q80 pass; text layer present and
  byte-identical to print.
- Seed excerpt (pt family, fixed, exercises=150): «Na quinta, 31, o
  Brasil vira o ano de branco, na areia. Em Copacabana, no Rio, são 13
  palcos e mais de 70 shows gratuitos pela cidade.» Recorded here only;
  this builder does not publish.

## Translation scope (what is Italian, what stays Portuguese)

- Italian: masthead furniture, footer/page line, `Nota — ` gloss prefix
  and all gloss definitions (P1 bridge + P2–P6, 25 items) plus the P1
  vocabulary bridge, exercise instruction bridges and labels (Completa /
  Forma la frase / Riscrivi / Scrivi / Rispondi / Abbina alla
  definizione), type names (Completare frasi / Scelta multipla /
  Abbinare parole / Formare frasi / Vero o falso / Trasformare frasi /
  Scrivi), the three P7 teaching bridges, word-of-the-week definitions
  (P1+P7), `E tu?` prompt bodies (P2–P5; box heads stay Portuguese as in
  core/pt-en), photo captions (P1/P2/P3/P5/P7/P8), reader-letter label +
  editor's disclosure (P7), P8 answers head + open-question bridge, all
  150 answer notes, ABSTRACT.txt.
- Portuguese (unchanged): articles, headlines, section/box heads, band
  subtitles, bylines, stems and options, matching definitions (rights),
  keys (150/150), facts and fact boxes, error clinic, example letter,
  P7 quotes + their glosses, next-week preview, model text, all 14
  TO-FILL placeholders verbatim, in core order. One adjudicated
  explanation-layer citation: the P7 A2 bridge sentence «Réveillon no
  Brasil, passagem de ano em Portugal» is explanation layer and is
  rendered in Italian in the bridge; the P7 quote-list entry itself is
  verbatim Portuguese (same as pt-en).
- Map: 191 entries, 417 replacements
  (`scratch-fanout-pt-it/map.json`, generated by `gen_map.py`, applied
  by two-phase `apply_map.py` verifying every count on in-memory copies
  before writing, longest-string-first). Three post-map fixes, each a
  counted exec-Python replace: (1) P2/P4 gloss boxes shortened after
  FLOW OVERFLOW; (2) match instruction shortened to `Abbina alla
  definizione` (×3) after occlusion TEXTX on P8; (3) Q120 answer note
  English residue found in self-proofread, rewritten in Italian.
  Grammar-formula notes that are language-neutral (e.g. `eu vou + ver:
  vou ver`) unchanged.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-pt-it`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-pt-it`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

```
# sources copied from the pt-en sibling build (itself core-pt + scoped
# explanation layer), then:
python <scratch>/gen_map.py        # writes map.json (191 entries, counts)
python <scratch>/apply_map.py      # two-phase verify-then-write
# render (shared lock tools/render.lock.d, atomic mkdir + owner.txt
# verified own before rendering and before releasing, releases only its
# own lock, memory gate >=500MB; <scratch>/render_driver.sh)
sh <scratch>/render_driver.sh      # run.py + dump_reg + export_text +
                                   # render.py + webpdf.py + flate_to_jpeg q80 x2
# gates (from weekly-git/tools/)
python freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline
python freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
python p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python occlusion_audit.py <edition>/svg --core <core-pt>/svg
python boxtitle_check.py <edition>
python spill_sweep.py <edition>
python style_check.py <edition>/A-Lucerna-VOL10.pdf <edition>/svg
python pdf_edge_scan.py <edition>
```

Final render 2026-12-21: lock claimed 18:38:18Z (owner.txt verified
own, 1,629 MB available; 1,482 MB before render), released by owner;
print → 880,079 B after q80 (6 images re-encoded); web raw 1,320,873 B
(53,391 text bytes) → 381,663 B after q80. Two earlier renders the same
evening (18:31Z, 18:35Z) preceded the occlusion and Q120 fixes; each
held and released its own lock.

## Measurements

- Print PDF: `A-Lucerna-VOL10.pdf` · **880,079 B** (<1 MB) · 8 pp ·
  1462.5×2025 pt · sha256 `50e40d07e08295365c3de08d3b44db1da728229fcdec8b5333e1c591be30732e`
- Web PDF: `2026-w53-pt-it.web.pdf` · **381,663 B** (<7 MB) · 8 pp ·
  **53,391 text bytes** · sha256 `04c7068174f7479fb64642d25c52c7536cb8253c5c74607cdedf1db80f37674e`
- Text layer: print vs web `pdftotext` 53,391 B each, byte-identical
  (plain and `-layout`, 112,921 B each).
- text.md: `2026-w53-pt-it.text.md` · **52,346 B** ·
  sha256 `a38cb7a0d71171ad47b3c7797a8745b1c43a6b70889e351c31659fac4fbe02a4`
- ABSTRACT.txt: **473 B**, Italian, single line, no ASCII double
  quotes · sha256 `331ccb5ad221b192439158cf0019582a0f8815528e7db89592af8022058e29fd`
- Registry: TOTAL 150; A2 47 / B1 72 / B2 31; by page
  10/18/18/18/18/18/12/38; by type Completare frasi 74, Scelta multipla
  49, Abbinare parole 12, Formare frasi 7, Trasformare frasi 4, Vero o
  falso 3, Scrivi 1; model words 90 (80–100 asked).
- P8 answer min font **10.125 pt** (PyMuPDF on print PDF; floor
  9.75 pt, = core). P8 last answers baseline **1904.2 pt** (span
  `37. gratuito — gratuito = gratis, senza biglietto`).
- Arithmetic rechecked: 1.743−1.621=122 (≈7,5%); 49+32=81; 49−32=17;
  51,79+48,21=100,00. Weekdays rechecked `date -d` America/Sao_Paulo:
  28/12 Mon, 29 Tue, 30 Wed, 31 Thu, 1/1 Fri, 2 Sat, 3 Sun, 4 Mon,
  5 Tue, 11 Mon, 18 Mon — all printed weekdays agree.

## Gate results (final build)

- `run.py`: rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- `freeze.py baseline`: **8/8 SVGs byte-identical**.
- `freeze.py diff` (core vs edition): p1 +29/−26, p2 +32/−32,
  p3 +37/−36, p4 +28/−29, p5 +36/−36, p6 +24/−24, p7 +40/−40,
  p8 +186/−185; added CJK = 1 × U+3000 only (P1 masthead furniture).
  Removed strings adjudicated: all Portuguese explanation originals;
  no article/stem/key text removed.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, uncertain=[], keydiff=[]) — note-set equality.
- `occlusion_audit.py`: **0 flags** (selftest OK; core 0, NEW vs
  core 0).
- `boxtitle_check.py`: 20 titles, 228 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 31 boxes, **0 SPILL**, 61 OBSERVE (= core).
- `style_check.py`: rc 0, 8 pages, P8 min font 10.12pt, CJK visible
  chars 0, badge mismatches none.
- `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR**.
- `pdftotext` print vs web byte-identical (plain + layout);
  `pdffonts` both PDFs: Newsreader + UnifrakturMaguntia + Noto
  Sans/Serif CJK SC embedded (emb/sub/uni = yes).
- Gloss headwords all occur in the body text (aproveitar via
  «aproveite» in the P5 article, as in core); P7 quotes verbatim;
  TO-FILL in text = 14 = core; pairing badge on P1 + footer pairing
  ×8; English-residue grep on text.md = 0.
- Visual: all 8 cards viewed one by one; no overflow, overlap, footer
  intrusion or clipped caption; captions match images and credits.
- `gates_core.py` is the core's Portuguese checker (strings
  hard-coded); not applicable to this edition, left as inherited.

## TO-FILL (carried from core, verbatim, 14 markers / 13 items, same order)

1. P1: Mega da Virada drawn numbers and winners (1 Jan).
2. P2: federal ponto facultativo start time, 31 Dec.
3. P3: substitute act for Jorge & Mateus in Salvador.
4. P3: Lisbon metro minimum services / transport plan, 31 Dec.
5. P4: São Silvestre champions and times, 31 Dec.
6. P4: Copinha scores, 2 and 3 Jan.
7. P4: Benfica × Sporting derby result, 29 Dec.
8. P4: VOL.9 leftovers — Intercontinental Cup final result (16 Dec)
   and Liga Portugal results (21, 22, 27 Dec) [two markers].
9. P5: exact Brazilian release date of «Angry Birds 3» (31 Dec or 1 Jan).
10. P6: minimum-wage decree in the Diário Oficial.
11. P6: STF judgment on the 42-hour week.
12. P6: official time/programme of the 5 Jan inauguration ceremony.
13. P4 note: summary of the 29/31 Dec and 2/3 Jan results (items 5–7).
No exercise depends on any of these results; nothing pre-written.

## Files

- `2026-w53-pt-it.text.md` (52,346 B) · `A-Lucerna-VOL10.pdf` (print) ·
  `2026-w53-pt-it.web.pdf` (web, text layer) · `ABSTRACT.txt` (473 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `proofread-round1.md`
  (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/` (same as core), `content*.py`,
  `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `dump_reg.py`,
  `gates_core.py` (inherited core checker)
- Scratch (not in edition): map.json (191 entries), gen/apply scripts,
  export_text.py, render_driver.sh, run/gate/render logs, freeze diff
  JSON, pdftotext outputs, qc/.
