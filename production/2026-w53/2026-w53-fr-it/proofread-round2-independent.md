FINAL

# Proofread round 2 — independent (fr-it) — 2026-w53-fr-it

Independent full-round proofread (sceptical perspective; builder round 1 used
only as leads). Whole round zero issues. No source changed, no git, no publish.

## Four SHA recomputed (start and end, unchanged, match dispatch + KIT exactly)
- 2026-w53-fr-it.text.md — 48,118 B — 4bc4af60b0ad75e1e42430d9112fa122f72450b4709bad3043f33a2e7ce216f0
- La-Lucerna-VOL10-fr-it.pdf — 567,688 B — 4ec49e06af491c7c30608e6710df01e82f39714b8de7c1f0e0b8f6e53aa23bf9
- La-Lucerna-VOL10-fr-it.web.pdf — 314,772 B — 05d80eee87f2eaa7bff7f7669eaa3f3c1110fcf00c0feabfdcf27764f68eb85d
- ABSTRACT.txt — 327 B — e8ead9c7a01367ef45afb13c6862960babbf456bfdabed7d5bef1ae1eaf4090f

## Mechanical gates (self-run, tools/venv python; logs in scratch-proof-fr-it-ind/)
- freeze.py baseline (core-fr): 8/8 SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 29 chars, all U+3000 fullwidth furniture
  separators (p1 +4, p2 +3, p3 +2, p4 +4, p5 +4, p6 +3, p7 +1, p8 +8), no CJK glyphs;
  removed strings are the French explanation layer only.
- Source diff core vs edition: content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py
  byte-identical; only expl.py differs, plus svglib.py _D5_READER cjk→latin and
  render.py print-PDF name (one line each, verified by diff).
- expl.py: 309 keys both, same key set; exactly 17 values unchanged by design —
  note_wrap, head_zoom (ZOOM LA FÈVE), head_micro/head_micro6 (MICRO-DRILLS),
  stem_e1–e5 (frozen French reformulation stems, byte-identical), n_futur2/3/4,
  n_neg1/n_neg2, n_fill5d/n_fill5e (proper names), n_cl2. All other 292 values Italian.
- p8.py compare --total 150: CLEAN, noted 121/150 both, missing=[] extra=0
  uncertain=[], keydiff=[150] (translated writing label only).
- occlusion_audit.py: selftest OK (6 classes fired), 0 flags.
- boxtitle_check.py: 38 titles, 284 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 33 boxes, 0 SPILL / 104 OBSERVE (adjacent-column candidates,
  adjudicated on cards: no true spill).
- pdftotext print vs web: byte-identical, 48,704 B each (cmp clean, same sha256).
  Both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts (web + print): Newsreader / UnifrakturMaguntia / Noto Sans+Serif CJK SC /
  DejaVu Sans subsets all embedded (emb=yes, sub=yes, uni=yes); reader layer Latin,
  CJK faces only for U+3000 separators. No tofu on cards.

## Full-text independent check
- All visible text read page by page (text.md + 8 cards). French core layer frozen
  (above); no French spelling/accent/agreement issue introduced by the fan-out.
- Italian explanation layer fully native, no residual French explanation: furniture,
  badge (TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI
  ITALIANI, visible P1, verbatim vs tables.py furniture it --target fr), footer pairing
  + Pagina n di 8 on all 8 pages, gloss prefix Nota —, glosses g1–g6 (glossed terms all
  occur in the articles), bridges, heads, date box, zoom/dates/chiffres/sortir/cine/
  acheter notes, chart sub/note, commentator phrases, word lists, grammar points
  gp1–gp8, courrier comment + disclosure, clinic bridge, P8 section subtitles
  (Testo a buchi/Scelta multipla/Lettura/Frasi/Riformulazione/Parole/Dialogo/
  Scrittura/Modello/Scelte), writing instruction, and every printed answer note read
  in Italian and checked semantically against the core French value (309/309 keys).
  French remains only as target text, quoted terms, frozen stems e1–e5, core exercise
  labels (Vrai ou faux ? ×5), P8 section titles + pairing definitions (a–e French),
  MICRO-DRILLS, and French captions (core layer) — all as designed.
- ABSTRACT.txt: single line, no ASCII double quotes, Italian native; contains
  Le Lucerna, settimanale francese, lettori italiani, 150 esercizi, A2–B2,
  28 dicembre 2026 – 3 gennaio 2027, San Silvestro giovedì / Capodanno venerdì,
  galette before Epifania, Dry January, Ligue 1 / Top 14 ripresa — all true to issue.
- No internal semantics on the public face: no SOP/proofread/lint/scratch/fr-it/W53/
  cover strings in text.md; VOL.10 / VOL.11 only as issue numbering.

## 150 exercises, item by item
Answers 1–150 continuous (verified in answer key, 150 entries = 1..150), each checked
against its stem and the article/chart: dates/times (19 h, 23 h 50, 21 h 10, jeudi 31,
vendredi 1er, dimanche 3, mercredi 6, 15/28 janvier, 18 avril 2027), 46 % (25+21),
174 galettes, 39/15 euros, comparatives (moins vite / plus grand / moins longue /
plus long / moins simple / aussi importante), futur proche, ne…jamais/ne…pas,
si + imparfait → conditionnel, il est prévu que + indicatif, passé composé,
reformulations 135–139, pairings 22–25/49–52/73–76/85–88/140–144, dialogue
145–149, writing 150 open with model. All keys correct; p8 noted set matches core.

## Dates / weekdays (TZ='Europe/Paris' date -d, self-run)
2026-12-28 Mon, 29 Tue, 30 Wed, 31 Thu; 2027-01-01 Fri, 02 Sat, 03 Sun, 04 Mon,
06 Wed, 08 Fri, 09 Sat, 10 Sun, 15 Fri, 28 Thu; 2027-02-01 Mon; 2027-04-18 Sun.
All match print (incl. Boxing Day dimanche 27 décembre 2026, rentrée lundi 4,
Épiphanie/soldes mercredi 6, mercato closes lundi 1er février).

## TO-FILL
14 literal markers in text.md, pdftotext print and web (14/14/14), same positions/items
as core (11 items; budget promulgation ×2 incl. Italian chart_note
"Promulgazione del bilancio: [TO-FILL 2026-12-31]", P8 cloze repeats weekend-results).
None filled, no result pre-written. Reader-letters example disclosed as editorial
example in Italian; promise rolled to VOL.11 as core.

## Cards (8/8 viewed)
P1 Arc de Triomphe (CC0 credit), P2 Serre Chevalier (Domaine public credit retained),
P3 galette (Syced CC0), P4 Lens–PSG archive Sept 2020 (Supporterhéninois CC0);
captions French core layer and match images. No overflow, overlap, footer intrusion,
or tofu on any page; badge pairing visible P1, footer pairing every page; P8 answers
complete above the footer.

## Verdict
FINAL — one whole independent round, zero issues. No ambiguities requiring adjudication.
