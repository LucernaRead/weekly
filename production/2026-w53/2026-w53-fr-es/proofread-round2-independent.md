FINAL

# proofread-round2-independent — 2026-w53-fr-es (Le Lucerna VOL.10, fr target / es explanations)

Independent proofread, whole round, on the rendered edition. Zero issues.
Builder self-check (proofread-round1.md) used as clues only; every gate below
re-run independently, all 309 explanation values read against core-fr, all
150 exercises checked stem-by-stem against the articles and the printed keys,
8 cards viewed page by page.

## Four SHA (recomputed start and end, match dispatch and KIT exactly)
- 2026-w53-fr-es.text.md — 48,267 B — d47525f6d5d4b7a74bf0bdddf02aac31e6cf287522ba4f6aabed31920798707f
- La-Lucerna-VOL10-fr-es.pdf — 571,603 B — 1facc39ff00813cee90190454713a07ac2e3316225fe7e2065064c559063ac87
- La-Lucerna-VOL10-fr-es.web.pdf — 318,694 B — 06288f7a5573b0ea9787f1e2376036d968d8a6597fb57c21874d0a0f0a088027
- ABSTRACT.txt — 393 B — 803bad92428b9ed0deb79d86d0e7218addf588b172671fe67230e423328aae61

## Mechanical gates (self-run, scratch-proof-fr-es-ind/)
- freeze.py diff core-fr → fr-es: rc 0; added CJK = 23 chars, all U+3000
  fullwidth furniture separators (per page 4/3/2/2/4/2/1/5), no CJK glyphs;
  removed strings are the French explanation layer only, longest removals
  inspected per page — no core article/exercise string removed.
- Source freeze: content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py
  byte-identical to core (cmp); svglib.py differs only _D5_READER cjk→latin;
  render.py only the print PDF name. Only expl.py carries the Spanish layer.
- p8.py compare: CLEAN, noted 121/150 both sides, missing=[] extra=0
  uncertain=[], keydiff=[150] (translated writing label, by design).
- occlusion_audit.py: selftest OK (6 classes fired), 0 flags.
- boxtitle_check.py: 38 titles, 282 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 33 boxes, 0 SPILL / 102 OBSERVE (neighbouring heads/glosses,
  adjudicated non-spill by the tool's same-flow test; cards confirm).
- pdftotext print vs web: byte-identical, 48,867 B each,
  sha256 035f9cdb7bfe5d11d13af362c14fde3f4bcd50d57258f568891742734a666cd6, cmp clean.
- pdfinfo: both 8 pages, 1462.5×2025 pt. pdffonts: all embedded/subset/unicode;
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC (fullwidth
  separators) + DejaVu Sans; reader layer Latin, no tofu on cards.
  P8 minimum font 11.25 pt (PyMuPDF), answers clear of the footer.
- Registry (dump_reg.py run in scratch copies of edition and core, never in
  the edition dir): TOTAL 150 both; numbering 1–150 continuous, pages
  10/15/18/18/17/18/12/42, levels A2 51 / B1 76 / B2 23, identical to core;
  field diff vs core = note ×143 + key ×1 (#150 writing key in Spanish) only —
  every stem and answer key identical to core.

## Content checks
- Explanation layer: all 309 expl.py values read against core-fr values.
  16 unchanged by design (note_wrap, ZOOM LA FÈVE, MICRO-DRILLS ×2,
  stem_e1–e5 frozen French reformulation stems, nous/tu/vous → allons/vas/allez,
  jamais + ne ×2, Concarneau – PSG, Endoume – Lyon); the other 293 are
  native Spanish. Furniture matches tables.py es/fr exactly: badge
  TEXTOS EN FRANCÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES
  HISPANOHABLANTES, footer TEXTO EN FRANCÉS　EXPLICACIONES EN ESPAÑOL,
  Página {n} de 8, gloss prefix Nota —, VOL. 10　N.º 10. No residual French
  explanation anywhere (heads, bridges, gloss, instruction verbs
  Completa/Reescribe/Relaciona/Corrige, answer notes, chart note, abstract);
  French remaining is core layer (articles, stems, matching-option
  definitions, captions with credits, P8 A/B/E section heads
  TEXTE À TROUS / CHOIX MULTIPLE / REFORMULATION, MICRO-DRILLS) — verified
  as the stated design, matching fr-en/core.
- Glossed words all occur in their page's article (P1 Saint-Sylvestre, jour
  férié, compte à rebours, feu d'artifice, gratuit, vœux; P2 sans alcool,
  réduire, défi, retours, bouchon, soldes; P3 galette, frangipane, fève,
  couronne, sortie, comédie; P4 reprise, trêve hivernale, journée, derby,
  essai, en tête; P5 sortie, monde ouvert, mercato, tirage au sort, petit
  poucet, résolution; P6 timbre, Smic, retraite, barème, en vigueur,
  sondage). Spanish glosses are accurate (e.g. un essai = cinco puntos en
  rugby; les soldes = los precios bajan en las tiendas).
- 150 answers verified against stems/articles: dates, times (19 h, 23 h 50,
  21 h 10, 17 h, 20 h 45, 21 h), 46 % (25 + 21), prices (39 / 15 / 174),
  comparatives (moins vite, plus grand, moins longue, plus long, moins
  simple, aussi importante), futur proche, ne…jamais/ne…pas rewrites,
  matching sets 22–25 / 49–52 / 73–76 / 85–88 / 140–144, cloze 109–116,
  MCQ, reading 125–129, reformulations 135–139, dialogue 145–149 — all keys
  correct; printed notes in Spanish and consistent with the keys.
- Dates/weekdays verified with TZ='Europe/Paris' date -d: 2026-12-28 Mon,
  12-29 Tue, 12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-04 Mon, 01-06 Wed, 01-09 Sat, 01-10 Sun, 01-15 Fri, 01-28 Thu,
  02-01 Mon, 02-02 Tue, 04-18 Sun, 05-02 Sun; also 2026-12-16 Wed,
  12-18 Fri, 12-19 Sat, 12-20 Sun, 12-27 Sun — every printed weekday/date
  pair in French and Spanish agrees, including the P2 date table.
- TO-FILL: 14 literal markers in text.md and 14 in pdftotext print, same
  positions/dates as core (2026-12-27 ×2, 12-28, 12-30 ×2, 12-31 ×2 incl.
  chart_note Promulgación del presupuesto, 2027-01-03 ×2 incl. P8 cloze,
  01-04, 01-08, plus the three line-wrapped markers); none pre-filled,
  none translated away.
- ABSTRACT.txt: single line, no ASCII double quotes, Spanish, true to the
  issue (Nochevieja jueves, Año Nuevo viernes festivo, mes sin alcohol,
  galette antes de Reyes, Ligue 1/Top 14 el 2 y 3 de enero, juegos de
  enero, cambios del 1 de enero), 150 ejercicios, niveles A2 a B2,
  28 dic 2026 – 3 ene 2027.
- No internal semantics on the reader surface: no SOP/proofread/occlusion/
  scratch/freeze/slug terms in expl.py values, text.md or ABSTRACT (only
  TO-FILL markers, by design, and VOL.10/VOL.11 as printed furniture).
- 8 cards viewed: P1 badge pairing visible, footer pairing every page;
  no overflow, overlap, footer intrusion or clipped text; images match
  captions (Arc de Triomphe CC0, Serre Chevalier Domaine public, galette
  CC0 Syced, Lens–PSG archive Sept 2020 CC0 Supporterhéninois); P3
  PALABRAS DE LA GALETTE and P4 MOTS DU SPORT　DEPORTE sit inside their
  boxes; P8 answers legible and complete to #150 above the footer.

## Retained by design (verified, not issues)
P8 noted 121/150 (PRINT_NOTES), keydiff=[150], P8 A/B (and E) section heads
French-only, matching-option definitions in French, MICRO-DRILLS unchanged,
captions French (core layer, SOP §6), grammar-notation notes unchanged.

Verdict: FINAL — one whole independent round, zero issues.
