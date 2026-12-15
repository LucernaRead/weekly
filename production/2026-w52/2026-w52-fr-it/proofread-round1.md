# proofread-round1 — 2026-w52-fr-it (builder self-check, NOT FINAL)

Scope: full self-check of the rendered product (8 cards viewed), explanation layer
read against the French core, all mechanical gates. French core text is frozen
(content*.py byte-identical to core-fr FINAL round 3); this round checks the Italian
explanation layer, furniture, keys and layout only.

## Checks
- 8 cards viewed page by page: no overflow, overlap, footer intrusion or tofu;
  badge `TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO` on P1, footer + `Pagina N di 8`
  on all 8 pages; images credited as core (Colmar, Serre Chevalier, Strasbourg,
  Les Menuires).
- Italian layer: gloss boxes, bridges, word lists, grammar points, readers' corner
  comment/disclosure, P8 section labels and all 121 printed answer notes read in
  Italian; French terms kept as headwords, stem_e1–e5 frozen French verbatim.
  Dates/weekdays verified with `TZ='Europe/Paris' date -d` (21–27 Dec 2026 =
  Mon–Sun; sales Wed 6 Jan 2027; first round Sun 18 Apr 2027) and match the Italian
  date lines.
- Keys: registry vs core — only note fields + #150 writing label differ; answer keys
  1–149 identical, #150 is the translated writing label. p8.py compare CLEAN,
  noted 121/150 both, keydiff=[150].
- TO-FILL: 10 literal markers in SVG, text.md and pdftotext, same slots/dates as core.
- Gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8; freeze diff added CJK
  14×U+3000 only; occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  pdftotext print/web byte-identical (48,407 B); P8 min font 11.25 pt, last bbox
  bottom 1971.4/2025 pt; print q80 worst render diff 0.000137, web q85 worst 0.000141
  (web q80 was 0.000524, over the 0.0005 gate — see KIT).

## Fixes during build
- head_lire `LEGGERE LA LINEA DEL TEMPO` → `LEGGI LA CRONOLOGIA` and head_outils
  `BOÎTE À OUTILS　STRUMENTI` → `STRUMENTI` (HEAD TOO WIDE), expl.py only, then
  rebuilt and re-gated clean.

## Verdict
Builder self-check complete, no open issues found in this round. This is not a FINAL
certification; awaiting independent proofread.
