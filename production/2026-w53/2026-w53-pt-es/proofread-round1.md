# Proofread round 1 (builder self-check) — 2026-w53-pt-es

NOT FINAL. Builder self-proofread only; an independent round must
follow before any publish step.

Method: full read of `2026-w53-pt-es.text.md` (all 8 pages, Spanish
explanation layer against the Portuguese core), all 150 P8 answer
notes checked against stems/keys, dates/weekdays with `date -d`
(America/Sao_Paulo), 8 cards viewed (contact sheet, scratch qc/),
mechanical gates re-run on the final build (see WEEKLY-KIT.md).

Findings during the build, all fixed in source and re-rendered:
1. Build 1: FLOW OVERFLOW P4-main and P8-keys y=2564 > 2560 —
   Spanish gloss/prompt/notes too long. 15 strings shortened;
   final P4-main y=1069/1105, P8-keys y=2548/2560, zero warnings.
2. Q109–Q111 answer notes kept the Portuguese grammar name
   (`futuro do subjuntivo`, inherited unchanged from core/pt-en) —
   put in Spanish (`futuro del subjuntivo`); rebuilt, gates re-run.

Checks with no findings:
- Portuguese core frozen: 0 frozen string positions changed vs core
  (positional AST check); stems/options/matching rights/keys
  unchanged (p8 compare CLEAN, keydiff = []); TO-FILL 14/14 verbatim.
- Spanish layer: furniture/badge/footer match tables.json verbatim;
  qualifiers kept (se esperan unos 2,5 millones; premio estimado de
  más de 1000 millones de reales; búsqueda, todavía sin reserva);
  number format R$ 1743 in Spanish notes (frozen body keeps
  R$ 1.743), 1 entre 50 063 860, no `billón`.
- text.md: internal-semantics grep 0 (serif/sans standalone, colour
  values, font names, build-log fragments); stems, golden quotes
  with source page, and TOC page numbers Pág. 2–8 present.
- Geometry: occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL;
  cards show no overflow/overlap/footer intrusion; P8 min answer
  font 10.125 pt, last answers baseline 1905.7 pt.
- ABSTRACT: Spanish, single line, no ASCII double quotes, framework
  "150 ejercicios hechos a partir de los temas de esta semana".

Verdict: builder self-check clean after the two fixes above.
NOT FINAL — independent proofreading still required.
