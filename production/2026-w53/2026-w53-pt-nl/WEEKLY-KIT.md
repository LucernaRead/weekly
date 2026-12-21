# WEEKLY KIT — 2026-w53-pt-nl (fan-out from core-pt, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; builder self-proofread round 1
done (see `proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json
(per brief; parent handles those).

Fan-out of core-pt (round-6 independent FINAL, zero findings, 2026-12-21).
Only the explanation layer was rewritten in Dutch, natively (de/het, verb
position, Dutch decimal comma and time notation 11.00/20.45 uur); all
Portuguese target content (articles, headlines, stems, options, keys,
facts, model text, TO-FILL placeholders, P7 quote list) is unchanged —
registry keys 150/150 identical to core (p8.py compare keydiff=[]),
zero key changes, no translation-question key in this edition (Q150 key
stays `Texto modelo acima`; only its note is Dutch). Built via the pt-en
sibling's already-scoped explanation strings as the intermediate layer,
then English→Dutch map (191 entries, 417 replacements) plus recorded
fixes below; final freeze diff vs core adjudicated in full. Reference
editions: 2026-w53-pt-it (scope/furniture pattern), 2026-w53-it-nl /
es-nl (Dutch instruction/type names).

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
  lines: `VOL. 10　TIENDE EDITIE` / `ELKE WEEK IN HET PORTUGEES` /
  `28 DECEMBER 2026 TOT 3 JANUARI 2027`; `PORTUGEES WEEKBLAD　VOL.10
  DE RÉVEILLON　DE MEGA　DE COPINHA`; pairing badge (tables.py
  furniture nl --target pt, verbatim) `TEKSTEN IN HET PORTUGEES
  UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS`.
  Footer (tables.py, verbatim): `A Lucerna　PORTUGEES WEEKBLAD VOL.10
  TEKSTEN IN HET PORTUGEES　UITLEG IN HET NEDERLANDS`; page line
  `Pagina {n} van 8`; gloss prefix `Uitleg — `; P8 separator
  `— PAGINA {n} —` (Pagina is also the Dutch word).
- 8-page ladder (§4) and contents identical to core-pt (see core KIT):
  P1 capa A2 ex.1–10 · P2 vida A2 11–28 · P3 cultura A2→B1 29–46 ·
  P4 esporte B1 47–64 · P5 jovens B1 65–82 · P6 aprofundamento B2
  83–100 · P7 língua A2/B1/B2 101–112 · P8 avaliação e respostas
  113–150.
- 150 exercises, continuous numbering, P8 answers generated from the
  registry; Q150 prints `150. ✓ Modeltekst hierboven (90 woorden)`;
  open-question bridge reads `Open vraag (geen eenduidig antwoord);
  modeltekst: 90 woorden.`
- Images: same PD/CC0 files as core (licences in core KIT); captions in
  Dutch, credit lines unchanged, captions match the pictures
  (Copacabana beach P1, Ipanema/Leblon P2, Terreiro do Paço 1662
  painting P3, Washoe Theater auditorium P5, Copacabana at night P7,
  Copacabana 1927–1933 P8).
- Print PDF: CairoSVG full render + `flate_to_jpeg.py --quality 80`.
  Web PDF: `tools/webpdf.py` + same q80 pass; text layer present and
  byte-identical to print.
- Seed excerpt (pt family, fixed, exercises=150): «Na quinta, 31, o
  Brasil vira o ano de branco, na areia. Em Copacabana, no Rio, são 13
  palcos e mais de 70 shows gratuitos pela cidade.» Verified verbatim
  in the P1 source paragraph. Recorded here only; this builder does
  not publish.

## Translation scope (what is Dutch, what stays Portuguese)

- Dutch: masthead furniture, footer/page line, `Uitleg — ` gloss prefix
  and all gloss definitions (P1 bridge + P2–P6, 25 items) plus the P1
  vocabulary bridge, exercise instruction bridges and labels (Vul in /
  Maak de zin / Herschrijf / Schrijf / Antwoord / Koppel aan de
  definitie), type names (Zinnen aanvullen / Meerkeuze / Woorden
  koppelen / Zinnen bouwen / Waar of niet waar / Zinnen omvormen /
  Schrijven), the three P7 teaching bridges, word-of-the-week
  definitions (P1+P7), `En jij?` prompt bodies (P2–P5; box heads stay
  Portuguese as in core/pt-en), photo captions (P1/P2/P3/P5/P7/P8),
  reader-letter label + editor's disclosure (P7), P8 answers head +
  open-question bridge, all 150 answer notes, ABSTRACT.txt.
- Portuguese (unchanged): articles, headlines, section/box heads, band
  subtitles, bylines, stems and options, matching definitions (rights),
  keys (150/150), facts and fact boxes, error clinic, example letter,
  P7 quotes + their glosses, next-week preview, model text, all 14
  TO-FILL placeholders verbatim, in core order. One adjudicated
  explanation-layer citation: the P7 A2 bridge sentence «Réveillon no
  Brasil, passagem de ano em Portugal» is explanation layer and is
  rendered in Dutch in the bridge; the P7 quote-list entry itself is
  verbatim Portuguese (same as pt-en/pt-it).
- Map: 191 entries, 417 replacements
  (`scratch-fanout-pt-nl/map.json`, generated by `gen_map.py`, applied
  by two-phase `apply_map.py` verifying every count on in-memory copies
  before writing, longest-string-first). Post-map fixes, each a counted
  exec-Python replace: (1) P1 bridge + P4 gloss shortened after FLOW
  OVERFLOW, P1 caption shortened; (2) 26 answer notes shortened after
  P8-keys FLOW OVERFLOW; (3) Q120 answer note English residue found in
  self-proofread card inspection, rewritten in Dutch, whole issue
  re-rendered. Grammar-formula notes that are language-neutral (e.g.
  `eu vou + ver: vou ver`) unchanged.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-pt-nl`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-pt-nl`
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

Final render 2026-12-21: lock claimed 21:52:26Z after 62 waits
(owner.txt verified own, 1,048 MB available; 1,062 MB before render),
released by owner; print raw 4,927,715 B → 881,502 B after q80
(6 images re-encoded); web raw 1,322,301 B (53,231 text bytes) →
383,091 B after q80. One earlier render the same evening (21:38:30Z,
1,156/1,142 MB) preceded the Q120 fix; it held and released its own
lock.

## Measurements

- Print PDF: `A-Lucerna-VOL10.pdf` · **881,502 B** (<1 MB) · 8 pp ·
  sha256 `157ccf764105fb91df922bf390edb22f02411a2192782e88fc0bf8649824c04d`
- Web PDF: `2026-w53-pt-nl.web.pdf` · **383,091 B** (<7 MB) · 8 pp ·
  **53,231 text bytes** · sha256 `72f458e1c8180458a47474c2c0c344f8d211a4dbd7ae37fa5ce5fd6957cbbcba`
- Text layer: print vs web `pdftotext` 53,231 B each, byte-identical
  (plain and `-layout`, 113,530 B each).
- text.md: `2026-w53-pt-nl.text.md` · **52,211 B** ·
  sha256 `a651d5818818612289f51b7d6fdae072cc98503f6852d5e6600afc29bb202e56`
- ABSTRACT.txt: **552 B**, Dutch, single line, no ASCII double
  quotes, practice framing (`150 oefeningen bij de onderwerpen`) ·
  sha256 `d8e8253b936b28f295a4cc2dda83bc6778b34e828c1fad63b8ff21eb541599d3`
- Registry: TOTAL 150; A2 47 / B1 72 / B2 31; by page
  10/18/18/18/18/18/12/38; by type Zinnen aanvullen 74, Meerkeuze 49,
  Woorden koppelen 12, Zinnen bouwen 7, Zinnen omvormen 4, Waar of
  niet waar 3, Schrijven 1; model words 90 (80–100 asked).
- P8 answer min font **10.125 pt** (PyMuPDF on print PDF; floor
  9.75 pt, = core). P8 last answers span bottom **1918.5 pt**
  (span `37. gratuito — gratuito = gratis, geen kaartje nodig`;
  footer at 1968 pt).
- Arithmetic rechecked: 1.743−1.621=122 (≈7,5%); 49+32=81; 49−32=17;
  51,79+48,21=100,00. Weekdays rechecked `date -d` America/Sao_Paulo:
  28/12 Mon, 29 Tue, 30 Wed, 31 Thu, 1/1 Fri, 2 Sat, 3 Sun, 4 Mon,
  5 Tue, 11 Mon, 18 Mon — all printed weekdays agree.

## Gate results (final build)

- `run.py`: rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE (P1-headline y=1822/1828, P4-main y=1069/1105,
  P8-keys y=2518/2560).
- `freeze.py baseline`: **8/8 SVGs byte-identical**.
- `freeze.py diff` (core vs edition): p1 +28/−26, p2 +34/−32,
  p3 +38/−37, p4 +30/−31, p5 +37/−36, p6 +25/−25, p7 +42/−40,
  p8 +190/−188; added CJK = 1 × U+3000 only (P1 masthead furniture),
  visible CJK = 0. Removed strings adjudicated: all Portuguese
  explanation originals; no article/stem/key text removed.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, uncertain=[], keydiff=[]) — note-set equality.
- `occlusion_audit.py`: **0 flags** (selftest OK; core 0, NEW vs
  core 0).
- `boxtitle_check.py`: 20 titles, 229 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 31 boxes, **0 SPILL**, 63 OBSERVE (core 61; the
  two extra are Dutch caption lines neighbouring boxes, adjudicated
  non-spill on the cards).
- `style_check.py`: rc 0, 8 pages, P8 min font 10.12pt, CJK visible
  chars 0, badge mismatches none.
- `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR**.
- `pdftotext` print vs web byte-identical (plain + layout);
  `pdffonts` both PDFs: Newsreader + UnifrakturMaguntia + Noto
  Sans/Serif CJK SC embedded (emb/sub/uni = yes).
- Gloss headwords all occur in the body text (aproveitar via
  «aproveite» in the P5 article, as in core); P7 quotes verbatim;
  TO-FILL in text = 14 = core; pairing badge on P1 + footer pairing
  ×8; English-residue grep on text.md = 0 (after Q120 fix).
- Visual: all 8 cards viewed one by one (P8 re-viewed after Q120
  fix); no overflow, overlap, footer intrusion or clipped caption;
  captions match images and credits.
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

- `2026-w53-pt-nl.text.md` (52,211 B) · `A-Lucerna-VOL10.pdf` (print) ·
  `2026-w53-pt-nl.web.pdf` (web, text layer) · `ABSTRACT.txt` (552 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `proofread-round1.md`
  (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/` (same as core), `content*.py`,
  `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `dump_reg.py`,
  `gates_core.py` (inherited core checker)
- Scratch (not in edition): map.json (191 entries), gen/apply scripts,
  export_text.py, render_driver.sh, run/gate/render logs, freeze diff
  JSON, pdftotext outputs, qc/.
