# WEEKLY KIT — 2026-w53-pt-fr (fan-out from core-pt, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; builder self-proofread round 1
CLEAN after fixes (see `proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json
(per brief; parent handles those).

Fan-out of core-pt (round-6 independent FINAL, zero findings, 2026-12-21).
Only the explanation layer was translated to French, written natively;
all Portuguese target content (articles, headlines, stems, options, keys,
facts, model text, TO-FILL placeholders) is unchanged — registry keys and
stems identical to core (AST check), zero key changes.
Reference editions: 2026-w52-pt-fr KIT (French furniture/type names) and
2026-w53-pt-en (same core, same translation scope; donor for excerpt).
Excerpt for publication (from donor pt-en frontmatter, verbatim):
«Na quinta, 31, o Brasil vira o ano de branco, na areia. Em Copacabana, no
Rio, são 13 palcos e mais de 70 shows gratuitos pela cidade.» exercises=150.

## Core reference (recomputed read-only at start, matches core KIT)

- text `2026-w53-pt-pt.text.md` 52,161 B · sha256 `2a171e7997822e59ec742ca0adf1e23e86430944f2145cd4ff1094a517ddaa91`
- print `A-Lucerna-VOL10.pdf` 880,475 B · sha256 `e76e468194caca20554f454a088aa3859e19c84e320eac86629447c1166b5780`
- web `2026-w53-pt-pt.web.pdf` 382,043 B · sha256 `008da2f65459a74bfb7a369ba1682163b584de6a8f222e0573d8e7c93b9dbf4e`
- ABSTRACT `ABSTRACT.txt` 448 B · sha256 `244e9be1cb7442987d0c938e9ffae1dac9b8f21c18a2cbd97a76548c47eb3c40`

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin) + Noto
  Sans/Serif CJK SC embedded (no visible CJK); UnifrakturMaguntia masthead.
- Masthead: `A Lucerna` (Portuguese feminine article, SOP §1). Head lines:
  `VOL. 10　DIXIÈME ÉDITION` / `CHAQUE SEMAINE EN PORTUGAIS　TEXTES EN
  PORTUGAIS　EXPLICATIONS EN FRANÇAIS` / `28 DÉCEMBRE 2026 AU 3 JANVIER 2027`;
  `HEBDOMADAIRE PORTUGAIS　VOL.10　LE RÉVEILLON　LA MEGA　LA COPINHA`;
  `TEXTES EN PORTUGAIS　EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES
  LECTEURS FRANCOPHONES` (visible pairing badge). Footer: `A Lucerna
  HEBDOMADAIRE PORTUGAIS VOL.10　TEXTES EN PORTUGAIS　EXPLICATIONS EN
  FRANÇAIS`; page line `Page {n} sur 8`.
- 8-page ladder (§4) and contents identical to core-pt (see core KIT):
  P1 capa A2 ex.1–10 · P2 vida A2 11–28 · P3 cultura A2→B1 29–46 ·
  P4 esporte B1 47–64 · P5 jovens B1 65–82 · P6 aprofundamento B2 83–100 ·
  P7 língua A2/B1/B2 101–112 · P8 avaliação e respostas 113–150.
- 150 exercises, continuous numbering, P8 answers generated from the
  registry; Q150 prints `150. ✓ Texte modèle ci-dessus (90 mots)`.
- Images: same PD/CC0 files as core (licences in core KIT); captions in
  French, credit lines unchanged.
- Print PDF: CairoSVG full render + `flate_to_jpeg.py --quality 80`.
  Web PDF: `tools/webpdf.py` + same q80 pass; text layer present and
  byte-identical to print.
- French number style in the explanation layer: thousands with a space
  (`R$ 1 743`, `55 000`, `1 sur 50 063 860`), decimal comma (`R$ 6,00`,
  `2,5 millions`, `51,79 %`). Portuguese core keeps `R$ 1.743` verbatim.
- Qualifiers kept in French: P1 caption «la mairie attend environ
  2,5 millions de personnes»; Mega «Prix de la Mega estimé à plus d'un
  milliard de reais» (Q117, ABSTRACT); searches «des recherches, pas des
  réservations» (P2 gloss + Q13 note).

## Translation scope (what is French, what stays Portuguese)

- French: masthead furniture, footer/page line, `Note — ` gloss prefix and
  all gloss definitions (25 items, P2–P6) plus the P1 vocabulary bridge,
  exercise instruction bridges and labels (Complétez / Construisez /
  Réécrivez / Écrivez / Répondez / Associez les mots), type names
  (Complétez la phrase / Choix multiple / Vocabulaire / Construction de
  phrases / Vrai ou faux / Réécrivez / Écriture), the three P7 teaching
  bridges, word-of-the-week definitions (P1+P7), `Et vous ?` prompt bodies
  (P2–P5), photo captions (P1/P2/P3/P5/P7/P8), reader-letter label +
  editor's disclosure (P7), P8 answers head + open-question bridge,
  all 150 answer notes, ABSTRACT.txt.
- Portuguese (unchanged): articles, headlines, section/box heads, band
  subtitles, bylines, stems and options, matching/cloze stems and matching
  definitions (rights), keys (150/150), facts and fact boxes, error clinic,
  example letter, quotes + their glosses, next-week preview, model text,
  all 14 TO-FILL placeholders verbatim.
- Method: explanation-string inventory taken from the core→pt-en token diff
  (414 string tokens, 188 unique pairs, same scope as the donor), French
  written natively per pair (`scratch-fanout-pt-fr/fr_list.py`), applied by
  two-phase token splice (`apply_fr.py`: every old token verified at its
  position before any write) + 4 f-string lines. Grammar-formula notes that
  are already language-neutral (Q76–79, Q105–107, Q109–111) are unchanged,
  as in the donor.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-pt-fr`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-pt-fr`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

```
# sources copied from core-pt (assets/svg/cards + *.py), then:
python <scratch>/extract_tokens.py   # core vs pt-en token inventory
python <scratch>/apply_fr.py         # two-phase verify-then-write (414+4)
sh <scratch>/render_driver.sh        # lock + run.py + dump_reg +
                                     # export_text + render.py + webpdf.py
                                     # + flate_to_jpeg q80 x2
# gates (from weekly-git/tools/)
python freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline
python freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
python p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python occlusion_audit.py <edition>/svg --core <core-pt>/svg
python boxtitle_check.py <edition>
python spill_sweep.py <edition>
python <scratch>/three_way_check.py
```

Fixes during build (all in-map, rebuilt + re-rendered): (1) build 1
FLOW OVERFLOW P1-headline / P2-feature / P4-main + P8 image assert —
P1 bridge, P2/P4 gloss and `Et vous ?` prompts and the P8 bridge shortened;
(2) build 2 FLOW OVERFLOW [P8-keys] y=2589 > bottom 2560 — 15 French answer
notes shortened, keys flow ends y=2458.
Final render 2026-12-22: lock claimed 14:54:09Z (owner.txt verified own,
2,104,456 kB available; 1,842,100 kB before render), released by owner
14:57:05Z; print raw 4,928,160 B → 881,947 B after q80 (6 images
re-encoded); web raw 1,322,747 B (53,840 text bytes) → 383,537 B after q80.
Earlier attempts: 13:33Z build failed the P8 assert under a correctly held
lock (released by owner after verifying owner.txt); two drivers waited on
the shared lock queue without claiming (5 s poll, then 1 s poll).

## Measurements

- Print PDF: `A-Lucerna-VOL10.pdf` · **881,947 B** (<1 MB) · 8 pp ·
  1462.5×2025 pt · sha256 `37c00b509f98569d14e92a008ef987a10dd1bb1ddc4aeb35043abedb7fd2eb73`
- Web PDF: `2026-w53-pt-fr.web.pdf` · **383,537 B** (<7 MB) · 8 pp ·
  **53,840 text bytes** · sha256 `cab49a2236f5f9d636149ce9997333dcda4e2dc6a65a009aac81a769ee5f77a8`
- Text layer: print vs web `pdftotext` 53,840 B each, byte-identical
  (plain and `-layout`, 113,883 B each).
- text.md: `2026-w53-pt-fr.text.md` · **52,816 B** · 1,120 lines ·
  sha256 `a6ad8af3882e907deff4f0d999e4343221e3a667c8d473421fdc2de39231ad5e`
- ABSTRACT.txt: **604 B**, French, single line, no ASCII double quotes,
  framework «150 exercices à partir des thèmes de cette semaine» ·
  sha256 `fd9330656f7039859e55b86fb2745ad72dfc4d7cd66aa90d2cb0551a005f00b6`
- Registry: TOTAL 150; A2 47 / B1 72 / B2 31; by page 10/18/18/18/18/18/12/38;
  by type Complétez la phrase 74, Choix multiple 49, Vocabulaire 12,
  Construction de phrases 7, Vrai ou faux 3, Réécrivez 4, Écriture 1;
  model words 90 (80–100 asked).
- P8 answer min font **10.125 pt** (PyMuPDF on print PDF; floor 9.75 pt,
  = core). P8 last answers baseline **1914.4 pt** (span
  `113. A — Le réveillon a lieu le jeudi 31 décembre.`), ink to 1917.0 pt,
  footer baseline 1968 pt — clear. P8 keys flow ended y=2458 (bottom 2560).
- SVG sha256: p1 `ed1fc401ad9a9a39ec4eb30574c2c9c45b8a652148d79898aadf859697ad9110` ·
  p2 `454f18859d16ae1c20eaf57d0f95427d8062f757052683577026c3dad6e4f8d0` ·
  p3 `feb949d7bf603808258092c0a54409d2fbbcee358ce0c91906dfde71488e3d71` ·
  p4 `b67ef5cacb36604bec33ed931fdca363650cc1df9fb3ab8ae3f5b59778e84ce1` ·
  p5 `57ed17aab01479ce4f3f7531ad174135af0ba2477be874498b0890694e49b9e4` ·
  p6 `1dfac3a261ebb67e6c709ad934964586a231af50d0f2213f40c71701175cee58` ·
  p7 `9f4165f06d18bb3b73570ec8415630e55224e2a30ee7222131ad01e9b285c58d` ·
  p8 `8b4b497f44fb343334d816b327008ea45136ec8ef1e213bac305a88497d0b419`.

## Gate results (final build)

- `run.py`: rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- `freeze.py baseline`: **8/8 SVGs byte-identical**.
- `freeze.py diff` (core vs edition): p1 +32/−26, p2 +33/−32, p3 +36/−36,
  p4 +30/−30, p5 +36/−36, p6 +25/−25, p7 +41/−41, p8 +183/−187;
  added CJK = 3 × U+3000 only (P1 masthead furniture). Removed strings are
  the Portuguese explanation originals; no article/stem/key text removed
  (keys/stems AST-identical, three-way check).
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, uncertain=[], keydiff=[]) — note-set equality.
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired;
  core 0, NEW vs core 0).
- `boxtitle_check.py`: 20 titles, 228 body lines, **0 DEFECT / 0 OBSERVE /
  0 marginal**.
- `spill_sweep.py`: 31 boxes, **0 SPILL**, 62 OBSERVE (core 61).
- Three-way check: registry keys vs core identical, stems identical (AST);
  gloss headwords present; TO-FILL in SVG = 14 = core; Portuguese
  explanation residue = 0 (the two probe hits are frozen matching rights);
  pairing badge ×3 on P1 (head line, band, badge), footer pairing ×8.
- `.text.md` internal-semantics grep: no font names, no colour values, no
  build-log fragments; the only `sans` hits are the French word «sans»
  («sans bruit», «sans billet»); stems, quote sources and TOC page numbers
  present (Página 1/2/3/4/5/6/7).
- `pdftotext` print vs web byte-identical (plain + layout); `pdffonts`
  (web): Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC embedded
  (emb/sub/uni = yes).
- Dates/weekdays verified with `date -d` (America/Sao_Paulo): 28/12 Mon,
  29 Tue, 31 Thu, 1/1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 11 Mon, 18 Mon.
- Visual: all 8 cards viewed one by one; no overflow, overlap, footer
  intrusion or clipped caption.
- `gates_core.py` is the core's Portuguese checker (footer/gloss strings
  hard-coded); not applicable to this edition, left as inherited.

## TO-FILL (carried from core, verbatim, 14 markers / 13 items)

1. P1: Mega da Virada drawn numbers and winners (1 Jan).
2. P2: federal ponto facultativo start time, 31 Dec.
3. P3: substitute act for Jorge & Mateus in Salvador.
4. P3: Lisbon metro minimum services / transport plan, 31 Dec.
5. P4: São Silvestre champions and times, 31 Dec.
6. P4: Copinha scores, 2 and 3 Jan.
7. P4: Benfica × Sporting derby result, 29 Dec.
8. P4: VOL.9 leftovers — Intercontinental Cup final result (16 Dec) and
   Liga Portugal results (21, 22, 27 Dec) [two markers].
9. P5: exact Brazilian release date of «Angry Birds 3» (31 Dec or 1 Jan).
10. P6: minimum-wage decree in the Diário Oficial.
11. P6: STF judgment on the 42-hour week.
12. P6: official time/programme of the 5 Jan inauguration ceremony.
13. P4 note: summary of the 29/31 Dec and 2/3 Jan results (items 5–7).
No exercise depends on any of these results; nothing pre-written.

## Files

- `2026-w53-pt-fr.text.md` (52,816 B) · `A-Lucerna-VOL10.pdf` (print) ·
  `2026-w53-pt-fr.web.pdf` (web, text layer) · `ABSTRACT.txt` (604 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `proofread-round1.md`
  (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/` (same as core), `content*.py`,
  `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `dump_reg.py`,
  `gates_core.py` (inherited core checker)
- Scratch (not in edition): token inventory, fr_list.py, apply/export/render
  scripts, three_way_check.py, run/gate/render logs, freeze diff JSON,
  pdftotext outputs, qc/ (empty).
