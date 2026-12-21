# SYNC-LOG — W53 nl-it fan-out (2026-12-21)

- Core copied from production/2026-w53/core-nl (FINAL round 6, four
  SHA verified before copying and at finish; see WEEKLY-KIT). Core
  copies of its proofread reports / KIT / nl-nl text / PDFs / ABSTRACT
  moved to builder scratch stale-core/, not deleted.
- Translation: scratch trans1–4.py + map.json (254 entries
  [old, new, count], 492 occurrences) + apply_map.py (two-phase: all
  counts verified on in-memory copies, abort without writing on
  mismatch; placeholder pass). Only explanation layer changed; Dutch
  articles, stems, keys, captions, TO-FILL markers untouched.
  Exceptions: keys 137/138 Italian, stems 139/140 Italian, key 150
  Italian. Masthead line replaced by the visible pairing badge
  (tables.py furniture it × nl). Furniture: footer SETTIMANALE
  OLANDESE VOL.10 / TESTI IN OLANDESE / SPIEGAZIONI IN ITALIANO,
  Pagina {n} di 8, gloss prefix Nota — .
- svglib.py: _D5_READER "cjk" → "latin"; D2 trailing-space fix ported
  verbatim from W52/nl-en precedent.
- F1: P1 bridge gloss shortened (FLOW OVERFLOW P1-headline).
- F2: P1 box/agenda/contents titles shortened (occlusion EDGE+TEXTX,
  boxtitle 5 DEFECT): In numeri / Appuntamenti / Indice / Trucco
  (via Promemoria, still DEFECT) / La parola.
- F3: P1 word-of-week gloss shortened to one line (second line sat on
  the row rule); P7 golden translations shortened (last translation
  clipped by VOLGENDE WEEK band); match instruction Abbina (P8
  overflow into next column). Italian wording polish: jaarwisseling
  gloss, IkPas student note, NOS Jaaroverzicht note, F1 golden
  translation. All mirrored into trans*.py + map.json.
- Render: atomic mkdir lock + owner.txt + memory gate ≥500 MB
  (claimed at 1606/1238/1900/1714/2060 MB; own lock released each
  time; foreign locks never touched). Print/web raw → flate_to_jpeg
  q80; pdftotext identical raw and slim; render diff ≤0.0005.
- Gates all re-run on final build: freeze baseline 8/8 + diff,
  p8 CLEAN, occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL,
  style_check rc=0, pdf_edge_scan 0 TOUCH/0 NEAR.
- Not published: no insert, no commit, no push, index.json untouched.
